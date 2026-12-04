# Architecture — Raspberry Pi as a thin Cloud AI Q&A gateway

```mermaid
flowchart TD
 U[Human asks basic question] --> C[Authorized local client]
 C --> P[Raspberry Pi 3: HTTP API + bearer token]
 P --> A[External AI cloud API]
 A --> P
 P --> C
 W[Separate workstation / research preparation] --> T[YouTube captions and PDF collection]
 T --> R[Human review]
 R --> N[Manual import into Gemini NotebookLM]
 N -. No direct NotebookLM API integration in MVP .- P
```

## WHY

Pi 3 Model B V1.2 has 1 GB RAM and modest CPU. It will **not** run model weights, tokenization engines, embedding models, speech recognition or NotebookLM processing. Its responsibility is minimal: accept a bounded question, authenticate caller, use configured provider API key for *cloud inference*, return plain text. Source-gathering is a separate workstation responsibility.

## Components

- `src/raspi_research/server.py` — local REST gateway; validates token and request length.
- `src/raspi_research/cloud.py` — fixed HTTPS OpenAI chat-completions endpoint with 30-second timeout.
- `tests/` — offline mocked tests; no billed network calls.
- `deploy/` — Raspberry Pi service unit, installed by Human only.
- PDF / YouTube preparatory modules are not part of Pi runtime; no exposed intake endpoints.

## Trust boundaries

Two **different** secrets: local caller bearer token and outbound provider API key, both configured in environment (not in Git). Calls to the cloud inherently share questions with the model provider. No direct consumer NotebookLM integration is assumed. No remote client access without tunnel or TLS proxy.

## Non-goals in current MVP

Full RAG, NotebookLM automatic query, offline AI, model runtime on Pi, web UI, direct PDF upload API, YouTube transcript download by Pi, voice interface, generic tools and agent loop.

## Knowledge retrieval boundary
NotebookLM can hold user-curated sources, but ChatGPT Web does not have a verified direct NotebookLM connector here. A Google Drive source archive and provenance manifest are therefore the interoperable bridge. Do not suggest the Pi can query NotebookLM in MVP.
