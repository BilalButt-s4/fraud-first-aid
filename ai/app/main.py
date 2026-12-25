"""The web address (route) that the Next.js server calls."""

import httpx
from fastapi import FastAPI

from app.config import settings

app = FastAPI(title="Fraud First Aid AI service")


def installed_models() -> list[str]:
    """Asks Ollama which models are downloaded. Raises an error if it is off."""
    base_url = settings.ollama_base_url.rstrip("/")
    reply = httpx.get(f"{base_url}/api/tags", timeout=2)
    reply.raise_for_status()
    return [model["name"] for model in reply.json()["models"]]


@app.get("/health")
def health() -> dict:
    # Always answers 200: "Ollama is off" is a report, not a crash.
    try:
        models = installed_models()
        ollama = "up"
    except (httpx.HTTPError, ValueError, KeyError, TypeError):
        # No answer, or an answer that does not look like Ollama.
        models = []
        ollama = "down"

    return {
        "api": "up",
        "ollama": ollama,
        "model": settings.chat_model,
        "model_ready": settings.chat_model in models,
    }
