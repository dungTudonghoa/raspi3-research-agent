"""Send text to Groq; Raspberry Pi does not run the language model."""
import json
import os
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

CLOUD_ENDPOINT = "https://api.groq.com/openai/v1/chat/completions"
DEFAULT_MODEL = "openai/gpt-oss-20b"


def ask(question, api_key=None, model=None):
    if not isinstance(question, str) or not 1 <= len(question.strip()) <= 4000:
        raise ValueError("Question must contain 1–4000 characters")
    key = api_key or os.environ.get("AI_PROVIDER_API_KEY", "")
    if not key or key.startswith("REPLACE_WITH_"):
        raise RuntimeError("Configure AI_PROVIDER_API_KEY with a valid Groq key")
    selected = model or os.environ.get("AI_MODEL", DEFAULT_MODEL)
    if not isinstance(selected, str) or not 1 <= len(selected) <= 100:
        raise ValueError("Invalid model identifier")
    payload = {
        "model": selected,
        "messages": [
            {"role": "system", "content": "Answer briefly and clearly. Say when unsure."},
            {"role": "user", "content": question.strip()},
        ],
        "max_completion_tokens": 500,
    }
    request = Request(CLOUD_ENDPOINT,
                      data=json.dumps(payload).encode("utf-8"),
                      headers={"Authorization": "Bearer " + key,
                               "Content-Type": "application/json",
                               # Identify our application rather than generic urllib.
                               "User-Agent": "raspi-research-agent/0.2"},
                      method="POST")
    try:
        with urlopen(request, timeout=30) as response:
            data = json.load(response)
    except HTTPError as exc:
        raise RuntimeError(f"Groq API returned HTTP {exc.code}") from exc
    except (URLError, TimeoutError, ValueError, UnicodeError) as exc:
        raise RuntimeError("Cloud request failed or returned invalid JSON") from exc
    try:
        answer = data["choices"][0]["message"]["content"]
        if not isinstance(answer, str) or not answer.strip():
            raise ValueError("Empty answer")
        return {"answer": answer, "model": data.get("model", selected)}
    except (KeyError, IndexError, TypeError, ValueError) as exc:
        raise RuntimeError("Unexpected cloud API response") from exc
