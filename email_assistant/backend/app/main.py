import os
import logging

from fastapi import FastAPI
from fastapi import HTTPException
from fastapi.middleware.cors import CORSMiddleware

from app.schemas import EmailRequest, EmailResponse
from app.workflow.pipeline import run_pipeline

logger = logging.getLogger(__name__)

app = FastAPI(title="AI Email Assistant API")


def get_allowed_origins() -> list[str]:
    configured_origins = os.getenv(
        "FRONTEND_ORIGINS",
        "http://localhost:8080,http://127.0.0.1:8080,http://localhost:5173,http://127.0.0.1:5173",
    )
    return [origin.strip() for origin in configured_origins.split(",") if origin.strip()]

app.add_middleware(
    CORSMiddleware,
    allow_origins=get_allowed_origins(),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.post("/generate", response_model=EmailResponse)
def generate_email(req: EmailRequest):
    try:
        result = run_pipeline(req.model_dump())
        return EmailResponse(**result)
    except RuntimeError as exc:
        logger.exception("Runtime error while generating email draft")
        raise HTTPException(status_code=500, detail=str(exc)) from exc
    except Exception as exc:
        logger.exception("Unexpected error while generating email draft")
        raise HTTPException(status_code=500, detail=f"Unexpected backend error: {exc}") from exc
