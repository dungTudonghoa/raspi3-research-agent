# Cài đặt Pi 3 Model B V1.2 — Human thực hiện

**Chưa có bằng chứng kiểm thử trên Pi thực.** Chuẩn bị microSD, nguồn micro-USB 5V/2.5A và mạng theo `docs/hardware.md`.

## 1. Xác minh Pi

```bash
uname -m
python3 --version
free -h
df -h
```

## 2. Cài project

```bash
# Repository private: authenticate GitHub first (SSH key or Git credential manager).
git clone git@github.com:dungTudonghoa/raspi3-research-agent.git
cd raspi3-research-agent
# Trong khi PR #1 chưa merge:
git fetch origin && git switch feat/cloud-qa-gateway
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -e .
PYTHONPATH=src python -m unittest discover -s tests -v
```

## 3. Cấu hình ở máy Pi

Tạo token ngẫu nhiên: `python3 -c 'import secrets; print(secrets.token_urlsafe(32))'`. Tạo Groq API key riêng tại https://console.groq.com/keys. Thiết lập `RESEARCH_API_TOKEN`, `AI_PROVIDER_API_KEY`, `AI_MODEL=openai/gpt-oss-20b`, `RESEARCH_BIND=127.0.0.1`, `RESEARCH_PORT=8765` trong môi trường ứng dụng. Đừng đưa key vào log, Git hay issue.

## 4. Chạy thử

```bash
python -m raspi_research.server
# Trong một terminal thứ hai trên Pi:
curl http://127.0.0.1:8765/health
curl -X POST http://127.0.0.1:8765/v1/chat \
  -H "Authorization: Bearer <LOCAL_PI_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"question":"GPIO là gì?"}'
```

Thay `<LOCAL_PI_TOKEN>` bằng token của Pi (không phải key Groq). Có thể dùng SSH port-forward nếu cần gọi từ PC; không mở HTTP ra Internet.

## 5. systemd — chỉ sau smoke test

Mẫu `deploy/raspi-research.service` chứa đường dẫn ví dụ: Human phải chỉnh `User`, `WorkingDirectory`, `ExecStart`. Dùng `/etc/raspi-research.env` với quyền đọc hạn chế (chẳng hạn chmod 600) để systemd tải secrets.

```bash
sudo systemctl status raspi-research
sudo journalctl -u raspi-research -n 60 --no-pager
```

Human ẩn secret trong log trước khi gửi ChatGPT. Kiểm tra CI không thay thế được kiểm tra RAM, nguồn và mạng trên Pi thật.

## Groq HTTP 403 troubleshooting

The Fedora probe reproduced Cloudflare 1010 with the default Python-urllib User-Agent. An honest application identifier returned Groq HTTP 401 for the same unauthenticated models request. The client now identifies itself as raspi-research-agent/0.2; verify an authenticated request on the Pi. If denied again, inspect provider permissions and contact support; do not bypass access restrictions.
