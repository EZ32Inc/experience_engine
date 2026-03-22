def summarize(text: str) -> str:
    """V0.1: simple truncation. Future: LLM-based summary."""
    text = text.strip()
    if len(text) <= 100:
        return text
    return text[:97] + "..."
