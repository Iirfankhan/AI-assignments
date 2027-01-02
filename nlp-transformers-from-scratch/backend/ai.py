"""The AI challenger: asks a model why a prediction might be wrong."""
import os

import httpx

INSTRUCTIONS = (
    "You challenge predictions about European football clubs and matches. "
    "Reply with exactly one short sentence giving one reason why the prediction "
    "might be wrong. No greeting and no preamble."
)


def build_messages(prediction, team, confidence, check_date):
    question = (
        f"Team: {team}\n"
        f"Prediction: {prediction}\n"
        f"Confidence: {confidence}%\n"
        f"Result known on: {check_date}"
    )
    return [
        {"role": "system", "content": INSTRUCTIONS},
        {"role": "user", "content": question},
    ]


def ask_api(messages):
    """Hosted AI API (any OpenAI-compatible provider, Groq by default)."""
    base_url = os.getenv("AI_BASE_URL") or "https://api.groq.com/openai/v1"
    response = httpx.post(
        f"{base_url.rstrip('/')}/chat/completions",
        headers={"Authorization": f"Bearer {os.getenv('AI_API_KEY')}"},
        json={
            "model": os.getenv("AI_MODEL") or "openai/gpt-oss-20b",
            "messages": messages,
        },
        timeout=30,
    )
    response.raise_for_status()
    return response.json()["choices"][0]["message"]["content"]


def ask_ollama(messages):
    """Local model running on this computer (bonus)."""
    response = httpx.post(
        "http://localhost:11434/api/chat",
        json={
            "model": os.getenv("OLLAMA_MODEL") or "qwen2.5:0.5b",
            "messages": messages,
            "stream": False,
        },
        timeout=120,
    )
    response.raise_for_status()
    return response.json()["message"]["content"]


def challenge(prediction, team, confidence, check_date):
    """Return the AI's reason, or None if the AI call fails for any reason."""
    messages = build_messages(prediction, team, confidence, check_date)
    provider = (os.getenv("AI_PROVIDER") or "api").strip().lower()
    try:
        reply = ask_ollama(messages) if provider == "ollama" else ask_api(messages)
        return reply.replace("\u2011", "-").strip() or None
    except Exception as error:  # an AI failure must never block saving
        print(f"AI challenger failed ({provider}): {error}")
        return None
