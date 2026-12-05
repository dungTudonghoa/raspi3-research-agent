# Use cases

## UC1 — Hỏi đáp
Human gửi câu hỏi cho Pi kèm Bearer token; Pi gọi Groq cloud qua HTTPS và trả câu trả lời JSON, không chạy model local.

## UC2 — Thiếu token
Pi trả HTTP 401; không gọi Groq.

## UC3 — Cloud/quota/key không hợp lệ
Pi trả HTTP 502 không lộ key; Human kiểm tra log, tài khoản Groq và giới hạn đang áp dụng.

## UC4 — Chưa có microSD
Human đọc `docs/hardware.md` để chuẩn bị thẻ, nguồn và mạng; có thể thử dự án trên PC ngay trước khi deploy Pi.

## UC5 — Review
ChatGPT thay đổi branch PR và ghi bằng chứng CI; Human duyệt/merge, chạy thật trên Pi và cung cấp log đã ẩn secrets.
