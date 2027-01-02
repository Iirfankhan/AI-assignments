"""Called It backend: a small REST API on top of a Supabase table."""
import os
from datetime import date
from pathlib import Path
from typing import Literal

import httpx
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from postgrest.exceptions import APIError
from pydantic import BaseModel, field_validator
from supabase import create_client

import ai

load_dotenv(Path(__file__).with_name(".env"))

supabase = create_client(os.environ["SUPABASE_URL"], os.environ["SUPABASE_SECRET_KEY"])
TABLE = "predictions"

app = FastAPI(title="Called It")

# Lets the frontend (a different port) call this backend.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5500", "http://127.0.0.1:5500"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class NewPrediction(BaseModel):
    prediction: str
    confidence: int
    check_date: date
    team: str

    @field_validator("prediction", "team")
    @classmethod
    def not_empty(cls, value):
        if not value.strip():
            raise ValueError("cannot be empty")
        return value.strip()

    @field_validator("confidence")
    @classmethod
    def in_range(cls, value):
        if not 50 <= value <= 100:
            raise ValueError("must be between 50 and 100")
        return value


class Result(BaseModel):
    outcome: Literal["right", "wrong"]


# ---------- Clear error messages ----------

@app.exception_handler(RequestValidationError)
async def bad_input(request: Request, error: RequestValidationError):
    messages = []
    for item in error.errors():
        field = item["loc"][-1]
        text = item["msg"].removeprefix("Value error, ")
        messages.append(f"{field}: {text}")
    return JSONResponse(status_code=422, content={"detail": "; ".join(messages)})


@app.exception_handler(APIError)
@app.exception_handler(httpx.HTTPError)
async def database_problem(request: Request, error: Exception):
    print(f"Supabase error: {error}")
    return JSONResponse(
        status_code=502,
        content={"detail": "Database error. Check the backend terminal."},
    )


def not_found(prediction_id):
    return HTTPException(404, f"No prediction with id {prediction_id}")


# ---------- Routes ----------

@app.post("/predictions", status_code=201)
def add_prediction(new: NewPrediction):
    # Step 1: save first, so an AI failure cannot lose the prediction.
    row = supabase.table(TABLE).insert(new.model_dump(mode="json")).execute().data[0]

    # Step 2: ask the AI, then add its reply to the saved row.
    reply = ai.challenge(new.prediction, new.team, new.confidence, new.check_date)
    if reply:
        try:
            updated = (
                supabase.table(TABLE)
                .update({"ai_challenge": reply})
                .eq("id", row["id"])
                .execute()
            )
            if updated.data:
                row = updated.data[0]
        except Exception as error:
            print(f"Could not save the AI reply: {error}")
    return row


@app.get("/predictions")
def list_predictions():
    return (
        supabase.table(TABLE)
        .select("*")
        .order("created_at", desc=True)
        .order("id", desc=True)
        .execute()
        .data
    )


@app.patch("/predictions/{prediction_id}")
def set_outcome(prediction_id: int, result: Result):
    rows = (
        supabase.table(TABLE)
        .update({"outcome": result.outcome})
        .eq("id", prediction_id)
        .execute()
        .data
    )
    if not rows:
        raise not_found(prediction_id)
    return rows[0]


@app.delete("/predictions/{prediction_id}")
def delete_prediction(prediction_id: int):
    rows = supabase.table(TABLE).delete().eq("id", prediction_id).execute().data
    if not rows:
        raise not_found(prediction_id)
    return {"message": f"Prediction {prediction_id} deleted"}


@app.get("/stats")
def stats():
    rows = supabase.table(TABLE).select("outcome, confidence").execute().data
    finished = [row for row in rows if row["outcome"] != "pending"]
    right = sum(row["outcome"] == "right" for row in finished)

    accuracy = None
    average_confidence = None
    if finished:  # avoids dividing by zero
        accuracy = round(right / len(finished) * 100, 1)
        average_confidence = round(
            sum(row["confidence"] for row in finished) / len(finished), 1
        )

    return {
        "total": len(rows),
        "pending": len(rows) - len(finished),
        "right": right,
        "wrong": len(finished) - right,
        "accuracy": accuracy,
        "average_confidence": average_confidence,
    }
