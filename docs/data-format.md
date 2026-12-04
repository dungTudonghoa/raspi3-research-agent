# Data formats

## Runtime Q&A JSON

Request: `{"question":"Explain MQTT briefly"}`.
Response: `{"answer":"...","model":"gpt-4.1-mini"}`.
Failures: `{"error":"Cloud inference unavailable"}`.
The Pi stores no conversation history in MVP.

## External future research data

Transcript Markdown preserves video URL and VTT timecoded cues. PDFs retain original bytes and separate integrity hashes. Human-approved NotebookLM handoff uses explicit source metadata and a review gate. These external formats are **not** served by the Pi Q&A API.
