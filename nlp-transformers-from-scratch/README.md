# Called It - European Football Predictions

Full-stack prediction tracking application built with FastAPI, Supabase, and a vanilla JavaScript frontend, themed around European football clubs and matches starting with FC Barcelona. Users submit predictions with confidence scores from 50 to 100 and check dates, receive a one-sentence AI plot-twist challenge, score outcomes as right or wrong, and track accuracy statistics.

Note: In this repository, Assignment 5: Called It is stored under the folder path nlp-transformers-from-scratch inside AI-assignments.

## Architecture

- Backend: FastAPI REST API in backend/main.py with Pydantic validation, CORS enabled for local port 5500, and Supabase service_role persistence.
- AI Challenger: backend/ai.py supports hosted OpenAI-compatible APIs (Groq by default) and local Ollama models (qwen2.5:0.5b on http://localhost:11434), failing safely so saves are never blocked.
- Frontend: Static web UI in frontend/index.html, frontend/app.js, and frontend/style.css communicating only with the FastAPI backend.
- Database: Supabase PostgreSQL table public.predictions defined in table.sql with check constraints, RLS enabled, and service_role grants.

## Repository Contents

- README.md: Assignment overview, setup steps, API summary, and verification notes.
- table.sql: SQL script to create public.predictions, enable RLS, grant service_role privileges, insert three initial European football predictions, and query them back.
- requirements.txt: Python dependencies (fastapi, uvicorn, supabase, python-dotenv, httpx, reportlab).
- backend/: FastAPI server (main.py), AI challenger (ai.py), and local .env configuration (keep secrets out of Git).
- frontend/: Static UI (index.html, app.js, style.css).
- screenshots/: Saved verification images (1_table.png and 2_error.png); frontend UI and Ollama terminal captures are included in Outputs.pdf.
- Outputs.pdf: Submission report covering Problems 1 to 4 and the local Ollama bonus.

## Database Setup

Run table.sql once in the Supabase SQL Editor to create public.predictions (including the team column, confidence check between 50 and 100, and outcome check in pending, right, wrong), enable RLS, grant access to service_role, and seed the Barcelona, Real Madrid, and Arsenal rows.

## Setup and Run

1. Create and activate a virtual environment in PowerShell, then install dependencies:

   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   pip install -r requirements.txt

2. Configure backend/.env with your Supabase credentials and AI provider settings (do not commit .env):

   SUPABASE_URL=your_supabase_project_url
   SUPABASE_SECRET_KEY=your_supabase_service_role_key
   AI_PROVIDER=ollama
   OLLAMA_MODEL=qwen2.5:0.5b

   For a hosted API instead of Ollama, set AI_PROVIDER=api along with AI_API_KEY, AI_BASE_URL, and AI_MODEL as needed.

3. Start the backend from the backend directory:

   uvicorn main:app --reload --host 127.0.0.1 --port 8000

4. Serve frontend/ on port 5500 to match CORS in backend/main.py:

   python -m http.server 5500 --directory frontend

## API Endpoints

- POST /predictions: Validates input (returns 422 if confidence is outside 50 to 100 or text is blank), inserts the row, requests an AI challenge, and persists ai_challenge.
- GET /predictions: Returns predictions ordered by created_at descending and id descending.
- PATCH /predictions/{prediction_id}: Updates outcome to right or wrong.
- DELETE /predictions/{prediction_id}: Deletes a prediction by ID.
- GET /stats: Returns total, pending, right, wrong, accuracy, and average_confidence across finished predictions.

## Verification and Results

- Database: public.predictions verified with 5 rows (IDs 4 to 8: 1 pending, 2 right, 2 wrong).
- Validation: POST /predictions with confidence 30 returned HTTP 422 with confidence: must be between 50 and 100.
- Stats snapshot: total 5, pending 1, right 2, wrong 2, accuracy 50.0, average_confidence 61.5.
- Local Ollama bonus: Verified qwen2.5:0.5b on http://localhost:11434 generating ai_challenge entries such as "Man City could have a key player returning from injury."
