from typing import List

KEYWORD_TAG_MAP = {
    "error": "error",
    "exception": "error",
    "traceback": "error",
    "failed": "failure",
    "fail": "failure",
    "fix": "fix",
    "fixed": "fix",
    "workaround": "fix",
    "migrate": "migration",
    "migration": "migration",
    "upgrade": "migration",
    "debug": "debug",
    "conflict": "conflict",
    "timeout": "timeout",
    "crash": "crash",
    "install": "install",
    "config": "config",
    "setup": "setup",
    "decision": "decision",
    "reflection": "reflection",
    "interest": "interest",
}


def classify(text: str) -> List[str]:
    """V0.1: keyword-based tagging. Future: LLM/embedding classifier."""
    lower = text.lower()
    tags = []
    seen = set()
    for keyword, tag in KEYWORD_TAG_MAP.items():
        if keyword in lower and tag not in seen:
            tags.append(tag)
            seen.add(tag)
    return tags
