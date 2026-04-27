"""Shared request and response schemas."""

from typing import Literal

from pydantic import BaseModel, Field

ToneValue = Literal["formal", "casual", "assertive"]


class EmailRequest(BaseModel):
    message: str = Field(..., min_length=1, description="Source email or prompt.")
    tone: ToneValue = "formal"
    recipient: str = ""


class EmailResponse(BaseModel):
    draft: str
    tone: ToneValue
    intent: str
