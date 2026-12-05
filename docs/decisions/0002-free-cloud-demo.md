# ADR 0002 — Groq Free Plan for demo

Status: Accepted as PR review implementation choice, 2026-12-05.

## Decision
Mặc định Groq chat/completions HTTPS với model `openai/gpt-oss-20b`; Pi giữ `AI_PROVIDER_API_KEY` và không chạy model.

## Why
Người dùng ưu tiên API miễn phí để chạy demo. Groq có Free Plan giới hạn theo tổ chức và model; endpoint chat tương thích OpenAI nên dùng Python standard library đơn giản. Tránh dùng model Groq có thông báo deprecation.

## Considered
Gemini Developer API có Free Tier cho model/tài khoản đủ điều kiện, nhưng endpoint khác; chưa tích hợp để giữ scope MVP gọn.

## Risks
Model/giới hạn miễn phí có thể thay đổi; phải kiểm tra trong tài khoản trước khi sử dụng. Không lưu key vào GitHub.

## Official sources
- https://console.groq.com/docs/rate-limits
- https://console.groq.com/docs/deprecations
- https://console.groq.com/docs/model/openai/gpt-oss-20b
- https://ai.google.dev/gemini-api/docs/pricing
