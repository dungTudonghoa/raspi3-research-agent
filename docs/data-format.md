# Data format — text Q&A JSON only

Request:
```json
{"question":"GPIO trên Pi là gì?"}
```

Example success:
```json
{"answer":"GPIO là các chân vào/ra đa dụng...", "model":"openai/gpt-oss-20b"}
```

Example error:
```json
{"error":"Cloud inference unavailable"}
```

Không có cơ sở dữ liệu, transcript, PDF, sự kiện trung gian hoặc NotebookLM trong bản demo này.
