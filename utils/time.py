import time
from datetime import datetime


def now() -> float:
    return time.time()


def now_iso() -> str:
    return datetime.utcnow().isoformat() + "Z"


def from_timestamp(ts: float) -> str:
    return datetime.utcfromtimestamp(ts).isoformat() + "Z"
