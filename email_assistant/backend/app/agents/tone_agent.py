from app.schemas import ToneValue

TONE_INSTRUCTIONS: dict[ToneValue, str] = {
    "formal": "Use professional, polished, and polite language.",
    "casual": "Use warm, natural, and conversational language.",
    "assertive": "Use direct, confident, and concise language.",
}


def apply_tone(tone: ToneValue) -> str:
    return TONE_INSTRUCTIONS[tone]
