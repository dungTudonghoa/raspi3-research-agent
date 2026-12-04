# Requirements and proposed acceptance criteria

## Confirmed MVP scope

- Pi 3 Model B V1.2 runs a **thin authenticated text Q&A API**, no local model.
- Pi forwards questions to a fixed external cloud AI API using provider key stored server-side.
- Caller uses distinct local bearer token; question max 4000 characters.
- `POST /v1/chat` returns answer/model; `GET /health` returns status.
- No PDF/YouTube, transcription, embedding or NotebookLM work on Pi.
- A separate future workstation workflow prepares YouTube transcript + timecodes and PDFs for human-approved upload to NotebookLM.
- ChatGPT Web proposes and reviews changes; human reviews PRs, deploys and checks device output.

## Suggested acceptance tests (not yet Pi-measured)

| Criterion | Threshold | Verifier |
|---|---|---|
| Unit tests | 100% pass | CI |
| Unauthorized POST | HTTP 401 | human/device |
| No on-device model process | None installed or running | human/device |
| Live Q&A | correct basic answer from selected cloud model | human/device |
| API key confidentiality | provider key absent from client responses and Git | code review |
| Average simple question latency | target under 15 s with healthy internet; cloud-dependent | human/device |
| Steady-state API RAM | target under 100 MiB, verify on device | human/device |
| Failure behavior | safe 502 when cloud unavailable | device test |

These are proposed **targets**, not achieved hardware measurements. Actual response time and model billing depend on provider and network.

## Explicit exclusions

No local inference. No automated Gemini NotebookLM import or retrieval. No internet-facing port without secured access. No autonomous deployment or PR merge without human review.
