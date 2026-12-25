"""Health check tests. Ollama is faked, so they run without it."""

import httpx
import pytest
from fastapi.testclient import TestClient

from app import main

client = TestClient(main.app)


@pytest.fixture(autouse=True)
def fixed_model(monkeypatch):
    # Do not depend on whatever is in the developer's own .env file.
    monkeypatch.setattr(main.settings, "chat_model", "qwen3.5:9b")


def test_ollama_up_and_model_ready(monkeypatch):
    monkeypatch.setattr(main, "installed_models", lambda: ["qwen3.5:9b"])
    reply = client.get("/health")
    assert reply.status_code == 200
    assert reply.json() == {
        "api": "up",
        "ollama": "up",
        "model": "qwen3.5:9b",
        "model_ready": True,
    }


def test_model_not_downloaded(monkeypatch):
    monkeypatch.setattr(main, "installed_models", lambda: ["qwen3.5:4b"])
    body = client.get("/health").json()
    assert body["ollama"] == "up"
    assert body["model_ready"] is False


def test_ollama_down_still_answers_200(monkeypatch):
    def ollama_is_off():
        raise httpx.ConnectError("refused")

    monkeypatch.setattr(main, "installed_models", ollama_is_off)
    reply = client.get("/health")
    assert reply.status_code == 200
    assert reply.json()["ollama"] == "down"
    assert reply.json()["model_ready"] is False


@pytest.mark.parametrize("body", ["<html>not Ollama</html>", '{"other": 1}', "[]"])
def test_strange_reply_counts_as_down(monkeypatch, body):
    def strange_reply(url, timeout):
        return httpx.Response(200, text=body, request=httpx.Request("GET", url))

    monkeypatch.setattr(main.httpx, "get", strange_reply)
    reply = client.get("/health")
    assert reply.status_code == 200
    assert reply.json()["ollama"] == "down"


def test_slash_at_end_of_ollama_address(monkeypatch):
    asked = []

    def fake_get(url, timeout):
        asked.append(url)
        return httpx.Response(
            200, json={"models": []}, request=httpx.Request("GET", url)
        )

    monkeypatch.setattr(main.httpx, "get", fake_get)
    monkeypatch.setattr(main.settings, "ollama_base_url", "http://127.0.0.1:11434/")
    assert client.get("/health").json()["ollama"] == "up"
    assert asked == ["http://127.0.0.1:11434/api/tags"]
