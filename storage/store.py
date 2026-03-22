import json
import os
from dataclasses import asdict
from core.models import Experience
from core.schema import migrate

DB_FILE = os.path.join(os.path.dirname(__file__), "memory.json")


def load_db() -> list:
    if not os.path.exists(DB_FILE):
        return []
    try:
        with open(DB_FILE, "r") as f:
            data = json.load(f)
        return [migrate(item) for item in data]
    except (json.JSONDecodeError, IOError):
        return []


def save_db(data: list) -> None:
    with open(DB_FILE, "w") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def save_experience(exp: Experience) -> None:
    db = load_db()
    db.append(asdict(exp))
    save_db(db)


def get_by_id(exp_id: str) -> dict | None:
    db = load_db()
    for item in db:
        if item["id"] == exp_id:
            return item
    return None
