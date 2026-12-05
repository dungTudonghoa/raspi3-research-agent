# Architecture — Cloud Q&A gateway only

```mermaid
flowchart LR
  U[Human] --> C[Authorized client]
  C -->|Question and Bearer token| P[Raspberry Pi 3: Python HTTP API]
  P -->|HTTPS and Groq API key| A[Groq cloud model]
  A -->|Answer| P
  P -->|JSON| C
```

## Why

Raspberry Pi 3B có RAM 1 GB và không chạy model AI trong dự án này. Pi chỉ nhận câu hỏi văn bản đã xác thực, chuyển đến mô hình Groq đang chạy bên ngoài Pi rồi trả câu trả lời. Dùng `HTTPServer` tuần tự để giảm nhu cầu RAM cho demo một người.

## Components

- `src/raspi_research/server.py`: API `GET /health`, `POST /v1/chat` có Bearer auth.
- `src/raspi_research/cloud.py`: HTTPS Groq, `openai/gpt-oss-20b`, timeout 30 giây.
- `src/raspi_research/config.py`: đọc token server.
- `tests/`: offline tests, mock cloud, không dùng key thật.
- `deploy/`: systemd mẫu, Human chỉnh đường dẫn trên thiết bị trước khi dùng.

## Security

`RESEARCH_API_TOKEN` là mã client → Pi; `AI_PROVIDER_API_KEY` là mã Pi → Groq. Hai mã không được dùng thay thế nhau. Mặc định Pi chỉ lắng nghe `127.0.0.1:8765`; không phơi bày dịch vụ HTTP không mã hóa ra Internet.

## Out of scope

Không NotebookLM, không PDF/YouTube/transcript, không chạy mô hình local, không RAG, không voice, không gRPC, không web UI và không lưu lịch sử hội thoại.
