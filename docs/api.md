# REST API v0.2

Local base: `http://127.0.0.1:8765` (mặc định).

- `GET /health` trả HTTP 200 `{"status":"ok","inference":"cloud"}`.
- `POST /v1/chat` với header `Authorization: Bearer <RESEARCH_API_TOKEN>`, JSON `{"question":"Xin chào"}`.
- Thành công HTTP 200: `{"answer":"...","model":"openai/gpt-oss-20b"}` (model thật có thể trả nội dung khác).
- Lỗi: 400 (dữ liệu không hợp lệ), 401 (không xác thực), 413 (body quá 8192 bytes), 502 (cloud lỗi), 404 (không tìm thấy endpoint).

Question 1–4000 ký tự; chỉ nhận dạng JSON object. `RESEARCH_BIND` chọn IP lắng nghe; `RESEARCH_PORT` chọn cổng TCP. Pi giữ `AI_PROVIDER_API_KEY` bí mật, chỉ client token mới được gửi tới Pi. Endpoint Groq cố định, không do client chọn. Không có endpoint tài liệu hoặc gRPC.
