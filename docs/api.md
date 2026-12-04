# Implemented REST API v0.1

Base: `http://127.0.0.1:8765` (localhost only).

- `GET /health` -> HTTP 200 `{"status":"ok","inference":"cloud"}`
- `POST /v1/chat`; header `Authorization: Bearer <RESEARCH_API_TOKEN>`; JSON body `{"question":"..."}`; response HTTP 200 `{"answer":"...","model":"..."}`.

Status 400 invalid question/payload; 401 invalid token; 413 request body too large; 502 cloud error; 404 unknown route. Question limit: 4000 characters; payload limit: 8192 bytes. The model is configured through `AI_MODEL`; the outbound key through `AI_PROVIDER_API_KEY`. The provider URL is fixed by the code and is not caller-configurable.

The `proto/research.proto` file is a **future concept only**, not implemented. Do not assume gRPC server exists. Source intake modules are not exposed as HTTP endpoints.
