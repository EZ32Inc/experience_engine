CURRENT_VERSION = "v1"

SCHEMA_VERSIONS = ["v1"]


def is_compatible(version: str) -> bool:
    return version in SCHEMA_VERSIONS


def migrate(exp_dict: dict) -> dict:
    """Migrate an experience dict to the current schema version if needed."""
    version = exp_dict.get("schema_version", "v1")
    if version == CURRENT_VERSION:
        return exp_dict
    # Future migrations go here
    return exp_dict
