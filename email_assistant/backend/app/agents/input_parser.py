from app.schemas import ToneValue


def parse_input(data: dict[str, str]) -> dict[str, str]:
    message = data.get("message", "").strip()
    recipient = data.get("recipient", "").strip()
    tone = data.get("tone", "formal")

    normalized_tone: ToneValue = tone if tone in {"formal", "casual", "assertive"} else "formal"

    return {
        "message": message,
        "tone": normalized_tone,
        "recipient": recipient,
        "context": message,
    }
