from app.services.llm_client import generate


def review_email(draft: str) -> str:
    prompt = (
        "Improve the email for grammar, clarity, and flow while preserving intent "
        "and the requested tone. Return only the revised email.\n\n"
        f"{draft}"
    )
    return generate(prompt, temperature=0.2).strip()
