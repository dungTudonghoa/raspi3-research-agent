# Raspberry Pi 3 — Cloud AI Q&A Gateway

A minimal authenticated Python API for **Raspberry Pi 3 Model B V1.2**. Pi receives a text question, forwards it to an external AI model using a provider API key stored on the Pi, and returns an answer. **No AI model is installed or executed on the Pi.**

## Quick start

```bash
python3 -m venv .venv
. .venv/bin/activate
pip install -e .
export RESEARCH_API_TOKEN="$(python3 -c 'import secrets; print(secrets.token_urlsafe(32))')"
export AI_PROVIDER_API_KEY="YOUR_PROVIDER_KEY"
python3 -m raspi_research.server
```

In another terminal:

```bash
curl -X POST http://127.0.0.1:8765/v1/chat \
  -H "Authorization: Bearer $RESEARCH_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"question":"Giải thích API là gì trong hai câu."}'
```

`GET /health` requires no token. `POST /v1/chat` requires the *separate, local* `RESEARCH_API_TOKEN`. Pi keeps `AI_PROVIDER_API_KEY` server-side and forwards questions to `https://api.openai.com/v1/chat/completions`. Cloud API usage may incur provider charges. Do not send private material unless you accept the provider's handling policies.

## External research preparation

Future separate workstation-side tooling may collect YouTube caption transcripts (with timestamps) and PDFs for **manual, human-approved Gemini NotebookLM import**. Raspberry Pi does **not** perform transcription, OCR, file preparation, NotebookLM syncing, or NotebookLM retrieval. Workstation-only preparatory utilities live under `tools/research_preparation/`; they are not imported by the Pi API. Save approved source copies to Google Drive for ChatGPT Web and optionally into NotebookLM. Direct ChatGPT-to-NotebookLM querying is not implemented.

## Tests and docs

```bash
PYTHONPATH=src python3 -m unittest discover -s tests -v
```

Read [AGENT.md](AGENT.md) then [architecture](docs/architect.md), source, tests, decisions, API, formats, use cases, deployment. All decisions need rationale.

**Network safety:** localhost by default. For other clients use a secured tunnel or TLS proxy and protect both secrets. Never publish the unencrypted development endpoint to the internet.
