from ingestion.ingest import ingest
from retrieval.retrieve import search
from feedback.feedback import apply_feedback
from storage.store import get_by_id


class ExperienceAPI:

    @staticmethod
    def add(raw: str, domain: str = "general", intent: str = None,
            source: str = None, actions: list = None,
            outcome: str = None, scope: str = None):
        """Record a new experience."""
        return ingest(raw, domain=domain, intent=intent, source=source,
                      actions=actions, outcome=outcome, scope=scope)

    @staticmethod
    def query(keyword: str = None, domain: str = None,
              outcome: str = None, tag: str = None,
              avoid: bool = None):
        """Search stored experiences."""
        return search(keyword=keyword, domain=domain,
                      outcome=outcome, tag=tag, avoid=avoid)

    @staticmethod
    def feedback(exp_id: str, feedback: str, outcome: str = None):
        """Apply feedback to an experience (correct | wrong | adjust)."""
        return apply_feedback(exp_id, feedback, outcome)

    @staticmethod
    def get(exp_id: str):
        """Get a single experience by id."""
        return get_by_id(exp_id)
