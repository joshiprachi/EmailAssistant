import pytest
from fastapi import HTTPException
from pydantic import ValidationError

import app.main as main_module
from app.main import generate_email, health_check
from app.schemas import EmailRequest


def test_health_check_returns_ok():
    assert health_check() == {"status": "ok"}


def test_generate_returns_structured_response(monkeypatch):
    def fake_run_pipeline(payload):
        assert payload == {
            "message": "Need a follow-up note",
            "tone": "casual",
            "recipient": "Hiring manager",
        }
        return {
            "draft": "Subject: Checking in\n\nHi there...",
            "tone": "casual",
            "intent": "follow-up",
        }

    monkeypatch.setattr(main_module, "run_pipeline", fake_run_pipeline)

    request = EmailRequest(
        message="Need a follow-up note",
        tone="casual",
        recipient="Hiring manager",
    )
    response = generate_email(request)

    assert response.model_dump() == {
        "draft": "Subject: Checking in\n\nHi there...",
        "tone": "casual",
        "intent": "follow-up",
    }


def test_generate_rejects_invalid_tone():
    with pytest.raises(ValidationError):
        EmailRequest(message="Hello", tone="playful")


def test_generate_rejects_blank_message():
    with pytest.raises(ValidationError):
        EmailRequest(message="", tone="formal")


def test_generate_surfaces_runtime_errors(monkeypatch):
    def fake_run_pipeline(payload):
        raise RuntimeError("OPENAI_API_KEY is not set.")

    monkeypatch.setattr(main_module, "run_pipeline", fake_run_pipeline)

    request = EmailRequest(message="Hello", tone="formal")

    with pytest.raises(HTTPException) as exc_info:
        generate_email(request)

    assert exc_info.value.status_code == 500
    assert exc_info.value.detail == "OPENAI_API_KEY is not set."
