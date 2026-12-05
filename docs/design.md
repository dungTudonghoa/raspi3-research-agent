# Design rationale

- **Python standard library**: Pi 3 cần footprint nhỏ; không phải cài thư viện AI, Ollama hay model.
- **HTTPServer tuần tự**: chỉ demo một người, tránh tạo nhiều thread khi RAM giới hạn.
- **Groq cloud**: model ở cloud; dùng endpoint HTTPS tương thích chat/completions, có Free Plan theo hạn mức.
- **Fixed endpoint**: client không tự chọn upstream nên giảm nguy cơ lộ API key.
- **Two separate tokens**: client token của Pi khác với API key Groq.
- **Bounded work**: input tối đa 4000 ký tự, HTTP body tối đa 8192 bytes, timeout cloud 30 giây.
- **No history**: chỉ trả answer/model, không ghi dữ liệu người dùng.

Chỉ dùng localhost khi thử nghiệm. Nếu truy cập từ thiết bị khác thì cần tunnel mã hóa/TLS và xác thực. Khi Groq báo hết quota hoặc lỗi API, trả lỗi an toàn thay vì tự thay model hoặc bỏ qua giới hạn.
