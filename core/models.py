from dataclasses import dataclass, field
from typing import List, Dict, Optional
import time
import uuid


def generate_id():
    return str(uuid.uuid4())


@dataclass
class Experience:
    id: str = field(default_factory=generate_id)
    schema_version: str = "v1"

    # domain
    domain: str = "general"  # engineering | self
    type: str = ""

    # intent
    intent: Optional[str] = None

    # content
    raw: str = ""
    summary: Optional[str] = None

    # structure
    context: Dict = field(default_factory=dict)
    tags: List[str] = field(default_factory=list)
    entities: List[str] = field(default_factory=list)

    # action/result
    actions: List[str] = field(default_factory=list)
    outcome: Optional[str] = None  # success | failed | partial
    confidence: float = 0.5

    # relations
    related_experience: List[str] = field(default_factory=list)
    derived_from: List[str] = field(default_factory=list)

    # metadata
    timestamp: float = field(default_factory=time.time)
    source: Optional[str] = None

    # feedback
    feedback: Optional[str] = None

    # v0.1 design埋点：scope / decay（预留，后续激活）
    scope: Optional[str] = None        # task | project | long_term
    last_used: Optional[float] = None
    decay_score: float = 1.0
    avoid: bool = False
