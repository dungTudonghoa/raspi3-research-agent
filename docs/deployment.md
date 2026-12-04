# Deploy on Raspberry Pi 3 Model B V1.2

All hardware actions below must be done by Human; CI on x86 Linux is not proof of Pi compatibility.

1. Install a supported Raspberry Pi OS Lite. Run `uname -m; python3 --version; free -h; df -h` and keep the outputs.
2. Clone the repository on Pi and run `python3 -m venv .venv && . .venv/bin/activate && pip install -e .`.
3. Generate a unique local token: `python3 -c 'import secrets; print(secrets.token_urlsafe(32))'`.
4. Create `/etc/raspi-research.env` with `RESEARCH_API_TOKEN`, `AI_PROVIDER_API_KEY`, `AI_MODEL`, `RESEARCH_BIND=127.0.0.1`, `RESEARCH_PORT=8765`; restrict access: `sudo chmod 600 /etc/raspi-research.env`.
5. First run a local shell test with environment loaded; verify `curl http://127.0.0.1:8765/health`.
6. Use `curl -X POST http://127.0.0.1:8765/v1/chat -H "Authorization: Bearer $RESEARCH_API_TOKEN" -H 'Content-Type: application/json' -d '{"question":"Xin chào"}'` from an environment that has the local token.
7. If working, adjust `deploy/raspi-research.service` paths and user to the actual Pi account, then install as systemd service. The provided unit contains example paths; do not copy blindly.
8. Obtain sanitized diagnostics: `sudo systemctl status raspi-research; journalctl -u raspi-research -n 60 --no-pager; free -h`.
9. Never open port 8765 directly to the public internet. For remote access use a verified encrypted tunnel or TLS proxy and authentication.

Cloud API usage costs money and needs internet. Provider key remains on Pi; do not paste it into issue trackers or chat logs. No Whisper, llama.cpp, Ollama, or NotebookLM SDK is needed on Pi.
