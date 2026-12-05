# MVP requirements and acceptance criteria

## Confirmed scope

- Pi 3 Model B V1.2 chạy Python HTTP API hỏi–đáp cơ bản, **không chạy mô hình AI local**.
- Pi gửi văn bản lên Groq cloud bằng API key nằm phía server.
- Dùng Groq Free Plan cho demo trong hạn mức tài khoản; không hứa miễn phí vô hạn.
- Có Bearer token riêng để ứng dụng gọi Pi, hai endpoint `GET /health` và `POST /v1/chat`.
- Không dùng PDF, YouTube transcript, NotebookLM, RAG, gRPC, voice hay web UI.

## Acceptance (proposed)

| Hạng mục | Điều kiện | Người kiểm tra |
|---|---|---|
| Unit + HTTP tests | 100% pass, không cần key thật | CI |
| Auth | Không có token thì 401, không gọi cloud | CI |
| Cloud demo | Câu hỏi thật nhận đáp án JSON | Human |
| Key safety | Key không xuất hiện trong Git, response, log | Review |
| Boot | Pi đủ nguồn, có OS và mạng | Human |
| RAM | Mục tiêu API dưới 100 MiB | Human đo thực tế |
| Cloud failure | Trả 502 an toàn | CI/Human |

**Không được coi x86 CI là bằng chứng hiệu năng trên Pi.** Human review rồi mới merge/deploy.
