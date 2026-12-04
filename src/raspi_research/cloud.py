"""OpenAI API client: inference stays in cloud, never on Raspberry Pi."""
import json
import os
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

CLOUD_ENDPOINT = "https://api.openai.com/v1/chat/completions"
DEFAULT_MODEL = "gpt-4.1-mini"

def ask(question, api_key=None, model=None):
    if not isinstance(question, str) or not 1 <= len(question.strip()) <= 4000:
        raise ValueError("Question must be between 1 and 4000 characters")
    key = api_key or os.environ.get("AI_PROVIDER_API_KEY", "")
    if not key:
        raise RuntimeError("AI_PROVIDER_API_KEY is not configured")
    selected = model or os.environ.get("AI_MODEL", DEFAULT_MODEL)
    if not selected or len(selected) > 100:
        raise ValueError("Invalid model configuration")
    payload = {"model": selected,
               "messages": [{"role": "system", "content":
                             "Answer the user's question clearly and concisely. "
                             "When uncertain, say so; do not invent sources."},
                            {"role": "user", "content": question}],
               "max_tokens": 500}
    body = json.dumps(payload).encode("utf-8")
    request = Request(CLOUD_ENDPOINT, data=body,
                      headers={"Authorization": "Bearer " + key,
                               "Content-Type": "application/json"},
                      method="POST")
    try:
        with urlopen(request, timeout=30) as response:
            result = json.load(response)
    except HTTPError as exc:
        raise RuntimeError(f"Cloud AI HTTP error {exc.code}") from exc
    except (URLError, TimeoutError) as exc:
        raise RuntimeError("Cloud AI request failed") from exc
    try:
        answer = result["choices"][0]["message"]["content"]
        if not isinstance(answer, str):
            raise ValueError("Cloud returned non-text answer")
        return {"answer": answer, "model": result.get("model", selected)}
    except (KeyError, IndexError, TypeError, ValueError) as exc:
        raise RuntimeError("Unexpected cloud AI response") from exc
