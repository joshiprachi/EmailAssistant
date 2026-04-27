def personalize(draft: str, user_profile: dict[str, str]) -> str:
    name = user_profile.get("name", "")
    return draft.replace("[Your Name]", name)
