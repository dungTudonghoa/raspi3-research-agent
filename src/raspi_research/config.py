import os
from pathlib import Path

def root():
    return Path(os.getenv("RESEARCH_DATA_DIR", "./data")).resolve()

def token():
    value = os.getenv("RESEARCH_API_TOKEN", "")
    if len(value) < 24:
        raise RuntimeError("Set RESEARCH_API_TOKEN to a random 24+ character string")
    return value
