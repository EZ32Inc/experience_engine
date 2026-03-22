from storage.store import load_db, save_db

CONFIDENCE_DELTA = 0.1
CONFIDENCE_MIN = 0.0
CONFIDENCE_MAX = 1.0


def apply_feedback(exp_id: str, feedback: str, outcome: str = None) -> bool:
    """
    Apply feedback to an experience unit.

    Args:
        exp_id: the experience id
        feedback: 'correct' | 'wrong' | 'adjust'
        outcome: optional outcome override (success | failed | partial)

    Returns:
        True if found and updated, False otherwise
    """
    db = load_db()
    updated = False

    for item in db:
        if item["id"] == exp_id:
            item["feedback"] = feedback

            if outcome:
                item["outcome"] = outcome

            if feedback == "correct":
                item["confidence"] = min(
                    CONFIDENCE_MAX,
                    item.get("confidence", 0.5) + CONFIDENCE_DELTA
                )
            elif feedback == "wrong":
                item["confidence"] = max(
                    CONFIDENCE_MIN,
                    item.get("confidence", 0.5) - CONFIDENCE_DELTA
                )
                if item.get("outcome") == "failed":
                    item["avoid"] = True

            updated = True
            break

    if updated:
        save_db(db)
    return updated
