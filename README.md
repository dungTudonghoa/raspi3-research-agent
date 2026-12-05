# Raspberry Pi 3 — Cloud AI Q&A Demo

**Mục tiêu:** Raspberry Pi 3 Model B V1.2 nhận câu hỏi văn bản qua API Python, xác thực client rồi gọi AI cloud để trả lời. **Pi không cài hoặc chạy mô hình AI, không cần NotebookLM, PDF, transcript hay RAG.**

**Minimal authenticated Python API**: dịch vụ Python nhỏ xác nhận token của người gọi, chuyển câu hỏi từ Pi đến AI cloud và trả lại đáp án.

## API AI miễn phí để demo

- **Đã tích hợp:** [Groq Free Plan](https://console.groq.com/docs/rate-limits), model `openai/gpt-oss-20b`; lấy API key tại [Groq Console](https://console.groq.com/keys).
- **Tham khảo:** [Gemini API Free Tier](https://ai.google.dev/gemini-api/docs/pricing) cũng có mô hình miễn phí tùy tài khoản/khu vực, **chưa được hỗ trợ trong code này**.
- Kiểm tra hạn mức trong console; Free Plan không bảo đảm miễn phí vô hạn. Không dùng API key Gemini với endpoint Groq.

## Giải thích môi trường

| Biến | Giải thích một dòng |
|---|---|
| `RESEARCH_BIND` | IP mà Python API trên Pi lắng nghe; `127.0.0.1` chỉ truy cập trên chính Pi. |
| `RESEARCH_PORT` | Cổng TCP của Python API, mặc định `8765`. |
| `RESEARCH_API_TOKEN` | Mã Bearer bí mật để ứng dụng client được phép gọi API của Pi, không phải API key Groq. |
| `AI_PROVIDER_API_KEY` | API key Groq được giữ trên Pi để gọi mô hình cloud. |
| `AI_MODEL` | Model chạy trên Groq cloud (mặc định `openai/gpt-oss-20b`). |

## Chạy thử trên máy tính (không cần Pi)

Máy cần Python 3.9+ và Groq API key (lưu ý chính sách quota):

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -e .
export RESEARCH_API_TOKEN="$(python -c 'import secrets; print(secrets.token_urlsafe(32))')"
export AI_PROVIDER_API_KEY="YOUR_GROQ_KEY"
python -m raspi_research.server &
curl http://127.0.0.1:8765/health
curl -X POST http://127.0.0.1:8765/v1/chat \
  -H "Authorization: Bearer $RESEARCH_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"question":"Giải thích API là gì trong hai câu."}'
kill %1
```

Tuyệt đối không commit hoặc chia sẻ API key thật. Câu hỏi được gửi từ Pi đến nhà cung cấp cloud qua HTTPS.

## Cần gì để bắt đầu với Pi 3?

**HDMI chỉ xuất hình ảnh, không cấp nguồn và không cài OS.** Với lần khởi động thông thường bạn cần microSD (khuyên dùng 16–32 GB), đầu đọc thẻ trên PC, nguồn **micro-USB 5V/2.5A** và mạng Wi-Fi/Ethernet. Không nhất thiết cần màn hình/bàn phím nếu cấu hình SSH headless trong Raspberry Pi Imager. [Checklist phần cứng](docs/hardware.md).

## Kiểm thử và tài liệu

```bash
PYTHONPATH=src python3 -m unittest discover -s tests -v
```

Đọc [AGENT.md](AGENT.md), [kiến trúc](docs/architect.md), [triển khai](docs/deployment.md). [Video bạn gửi](docs/references.md) được lưu làm tư liệu; **không cần chuyển thành transcript** chỉ để triển khai demo đơn giản. Mặc định chỉ lắng nghe localhost; không mở HTTP trực tiếp ra Internet.

## Bản phát hành chạy trên Raspberry Pi

Sau khi clone repository, đóng gói và triển khai từ Fedora bằng:

```bash
bash scripts/package.sh ~/Downloads/raspi3-release
bash scripts/deploy-from-fedora.sh ~/Downloads/raspi3-release/raspi3-qa-<commit>.tar.gz dungna@192.168.1.132
```

Thay `<commit>` bằng 8 ký tự commit được in ra. Script chạy offline tests trên Pi, cài user systemd service, kích hoạt linger, kiểm tra cloud API và lưu `previous` để rollback; không đóng gói Groq key. Xem [hướng dẫn phát hành và rollback](docs/release.md). Không tự reboot Pi trước khi Human đồng ý.

## Báo cáo nghiệm thu và benchmark

Báo cáo cho trưởng nhóm ngày 06/12/2026: [reports/BAO_CAO_DEMO_2026-12-06.md](reports/BAO_CAO_DEMO_2026-12-06.md).

File dữ liệu thô từ **9 lần thử thực tế trên Raspberry Pi 3**: [reports/benchmark-2026-12-05.json](reports/benchmark-2026-12-05.json). Chạy lại trên Pi (có thể tiêu thụ quota Groq):

```bash
python3 scripts/benchmark_pi.py --repeats 3 --output /tmp/pi3-benchmark.json
```

Bản PDF dành cho buổi trình bày được đóng kèm gói bàn giao ZIP trên Fedora; không lưu API key vào Git hoặc ZIP. Số liệu đo là mẫu nhỏ, không đại diện SLA hoặc benchmark tải đồng thời.
