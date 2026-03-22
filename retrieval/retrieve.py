from typing import List, Optional
from storage.store import load_db


def search(keyword: Optional[str] = None, domain: Optional[str] = None,
           outcome: Optional[str] = None, tag: Optional[str] = None,
           avoid: Optional[bool] = None) -> List[dict]:
    """
    Search experience units.

    Args:
        keyword: substring match against raw text
        domain: filter by domain (engineering | self | general)
        outcome: filter by outcome (success | failed | partial)
        tag: filter by tag
        avoid: if True, return only negative experiences (avoid=True)
    """
    db = load_db()
    results = []

    for item in db:
        if domain and item.get("domain") != domain:
            continue
        if outcome and item.get("outcome") != outcome:
            continue
        if avoid is not None and item.get("avoid") != avoid:
            continue
        if tag and tag not in item.get("tags", []):
            continue
        if keyword and keyword.lower() not in item.get("raw", "").lower():
            continue
        results.append(item)

    # sort by confidence desc
    results.sort(key=lambda x: x.get("confidence", 0.5), reverse=True)
    return results
