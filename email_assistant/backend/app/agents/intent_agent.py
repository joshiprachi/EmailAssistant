from app.services.llm_client import generate


def detect_intent(context: str) -> str:
    prompt = (
        "Classify the email intent using exactly one label from this list: "
        "outreach, follow-up, apology, update, request, scheduling.\n\n"
        f"Email:\n{context}"
    )
    return generate(prompt, temperature=0.0).strip().lower()
