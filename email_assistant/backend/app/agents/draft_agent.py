from app.services.llm_client import generate


def generate_draft(context: str, tone_instruction: str, recipient: str) -> str:
    recipient_line = recipient or "the intended recipient"
    prompt = f"""
    Write an email draft that fits the request below.

    Context: {context}
    Recipient: {recipient_line}
    Tone: {tone_instruction}

    Return a complete draft with a clear subject line and body.
    """
    return generate(prompt, temperature=0.4).strip()
