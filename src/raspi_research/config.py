"""Only settings needed by a small authenticated cloud Q&A gateway."""
import os


def token():
    value = os.environ.get("RESEARCH_API_TOKEN", "")
    if len(value) < 24 or value.startswith("REPLACE_WITH_"):
        raise RuntimeError("Configure RESEARCH_API_TOKEN (random, 24+ characters)")
    return value
