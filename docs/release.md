# Release, deployment and rollback

## Scope

Raspberry Pi 3 Model B V1.2 runs **only** the authenticated HTTP text Q&A gateway. Groq cloud performs all inference. This release includes no NotebookLM, PDF, YouTube, RAG, audio or local models.

## Package on Fedora

The source tree must be a checked-out commit, without private environment files staged.

```bash
bash scripts/package.sh ~/Downloads/raspi3-release
ls -lh ~/Downloads/raspi3-release/
```

Creates `raspi3-qa-<commit>.tar.gz` and `.tar.gz.sha256`; archives tracked Git content and a `RELEASE_COMMIT` manifest. Neither Groq key nor local bearer token is included.

## Install to Pi from Fedora

```bash
bash scripts/deploy-from-fedora.sh \
  ~/Downloads/raspi3-release/raspi3-qa-<commit>.tar.gz \
  dungna@192.168.1.132
```

Check SSH host identity, then enter the Pi account password in the interactive terminal. If linger is disabled, the installer first tries enabling it for the current user without sudo and falls back to sudo only if required. Existing `~/.config/raspi-research-demo/demo.env` is retained and restricted to mode 0600. Never copy this file into the package.

The installer runs offline tests, copies source to `~/.local/share/raspi3-research-agent/releases/<commit>`, adjusts `current` and `previous` symlinks, installs a **user-level systemd** service and verifies the local API and one real Groq request. It requires no globally installed Python packages. The app binds only to `127.0.0.1:8765`.

## Operate after SSH login

```bash
systemctl --user status raspi-research-demo.service
loginctl show-user dungna -p Linger
bash ~/.local/share/raspi3-research-agent/current/scripts/verify.sh
bash ~/.local/share/raspi3-research-agent/current/scripts/ask.sh "Giải thích MQTT ngắn gọn"
```

The service must show `active`, linger must show `yes` for persistence after logout, and live Groq must return a nonempty answer. To inspect without a billable Groq call, use `verify.sh --no-live`. A **reboot persistence test** requires the Human to approve a reboot; do not claim it happened before recording new evidence.

## Roll back safely

```bash
bash ~/.local/share/raspi3-research-agent/current/scripts/rollback.sh
```

This repoints `current` to `previous`, restarts only the user service, and runs health/auth checks. It preserves the API key. Prior releases remain on disk until Human approves cleanup.

## Use from Fedora

Since the service intentionally binds only to localhost on Pi, execute `ask.sh` over SSH or use an encrypted SSH port forward. Do not change `RESEARCH_BIND` to `0.0.0.0` for a demo.

```bash
ssh dungna@192.168.1.132 \
  'bash ~/.local/share/raspi3-research-agent/current/scripts/ask.sh "2+2 là bao nhiêu?"'
```

## Acceptance evidence

- 11 unit/HTTP tests pass on aarch64 Pi Python 3.13.5.
- `/health` returns `ok`, unauthorized `/v1/chat` returns 401.
- Live Groq cloud returned `4` before packaging (2026-12-05).
- New release must repeat these checks and confirm linger state.
- RAM use must be reported as a measured process RSS, not inferred from system total.

## Caveats

Provider quotas, key status, connectivity, hostname/IP and Raspberry Pi OS lifecycle can change. Avoid logging or transmitting credentials. User-level services are not guaranteed to start without session unless linger is enabled.
