from core.models import Experience
from processing.pipeline import process_experience
from storage.store import save_experience


def ingest(raw_input: str, domain: str = "general", intent: str = None,
           source: str = None, actions: list = None,
           outcome: str = None, scope: str = None) -> Experience:
    """
    Ingest a new experience.

    Args:
        raw_input: raw text describing the experience
        domain: 'engineering' | 'self' | 'general'
        intent: what the actor was trying to do
        source: origin system (e.g. 'AEL', 'KnowThyself')
        actions: list of actions taken
        outcome: 'success' | 'failed' | 'partial'
        scope: 'task' | 'project' | 'long_term'

    Returns:
        The stored Experience object
    """
    exp = Experience(
        raw=raw_input,
        domain=domain,
        intent=intent,
        source=source,
        actions=actions or [],
        outcome=outcome,
        scope=scope,
    )

    exp = process_experience(exp)
    save_experience(exp)

    return exp
