#!/usr/bin/env bash
# User-level install: no secrets are shipped in the release bundle.
set -euo pipefail
umask 077
package="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
version="$(cat "$package/RELEASE_COMMIT")"
case "$version" in *[!a-f0-9]*|"") echo "Invalid release ID"; exit 1;; esac
base="$HOME/.local/share/raspi3-research-agent"
release="$base/releases/$version"
unitdir="$HOME/.config/systemd/user"
unit="$unitdir/raspi-research-demo.service"
envdir="$HOME/.config/raspi-research-demo"
envfile="$envdir/demo.env"

if [[ -f "$unit" ]] && ! grep -Eq '^# Managed by raspi3 (demo installer|release package)$' "$unit"; then
  echo "Refusing to overwrite an unmanaged systemd unit." >&2
  exit 1
fi
mkdir -p "$release" "$unitdir" "$envdir"
chmod 700 "$envdir"
cp -a "$package/." "$release/"
cd "$release"
echo "[1/5] Run Raspberry Pi tests"
PYTHONPATH=src python3 -m unittest discover -s tests -v

if [[ ! -f "$envfile" ]]; then
  echo "[2/5] Create local client token (cloud key entered separately)"
  python3 - "$envfile" <<'PY'
import pathlib, secrets, sys
p=pathlib.Path(sys.argv[1])
p.write_text("RESEARCH_BIND=127.0.0.1\nRESEARCH_PORT=8765\nRESEARCH_API_TOKEN="+secrets.token_urlsafe(32)+"\nAI_MODEL=openai/gpt-oss-20b\n")
p.chmod(0o600)
PY
fi
chmod 600 "$envfile"
if ! grep -Eq '^AI_PROVIDER_API_KEY=gsk_[A-Za-z0-9_-]+$' "$envfile"; then
  read -rsp "Groq API key (input hidden; Enter to skip): " groq || true
  echo
  if [[ -n "${groq:-}" ]]; then
    [[ "$groq" =~ ^gsk_[A-Za-z0-9_-]+$ ]] || { echo "Invalid Groq key shape."; exit 1; }
    printf 'AI_PROVIDER_API_KEY=%s\n' "$groq" >> "$envfile"
    unset groq
  fi
fi

prior=""
if [[ -L "$base/current" ]]; then
  prior="$(readlink -f "$base/current")"
elif [[ -f "$unit" ]]; then
  candidate="$(sed -n 's/^WorkingDirectory=//p' "$unit" | head -1)"
  if [[ -d "$candidate" && "$candidate" == "$base/releases/"* ]]; then
    prior="$candidate"
  fi
fi
if [[ -n "$prior" && "$prior" != "$release" ]]; then
  ln -sfn "$prior" "$base/previous"
fi
ln -sfn "$release" "$base/current.new"
mv -Tf "$base/current.new" "$base/current"

echo "[3/5] Register local-only user systemd service"
cat > "$unit" <<UNIT
# Managed by raspi3 release package
[Unit]
Description=Raspberry Pi 3 cloud question-answering gateway
After=network-online.target
Wants=network-online.target

[Service]
Type=simple
WorkingDirectory=$base/current
EnvironmentFile=$envfile
Environment=PYTHONPATH=$base/current/src
ExecStart=/usr/bin/python3 -m raspi_research.server
Restart=on-failure
RestartSec=5
NoNewPrivileges=true
PrivateTmp=true

[Install]
WantedBy=default.target
UNIT
systemctl --user daemon-reload
systemctl --user enable --now raspi-research-demo.service
systemctl --user restart raspi-research-demo.service

echo "[4/5] Enable service persistence across SSH logout"
if ! loginctl show-user "$USER" -p Linger 2>/dev/null | grep -qx 'Linger=yes'; then
  # systemd-logind can authorize owners to enable their own linger without sudo.
  if ! loginctl enable-linger "$USER"; then
    echo "Self-service linger denied; sudo may ask for your Pi password."
    sudo loginctl enable-linger "$USER"
  fi
fi
loginctl show-user "$USER" -p Linger
echo "[5/5] Run smoke and live-cloud checks"
bash "$release/scripts/verify.sh"
echo "INSTALL_OK commit=$version"
