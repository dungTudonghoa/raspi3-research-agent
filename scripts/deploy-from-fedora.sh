#!/usr/bin/env bash
# One SSH password prompt; release package contains no credentials.
set -euo pipefail
archive="${1:?Usage: bash deploy-from-fedora.sh /absolute/path/to/raspi3-qa-commit.tar.gz}"
target="${2:-dungna@192.168.1.132}"
[[ -f "$archive" && -f "$archive.sha256" ]] || { echo "Release and checksum files required"; exit 1; }
(cd "$(dirname "$archive")" && sha256sum -c "$(basename "$archive").sha256")
tmp="$(mktemp -d)"
control="$tmp/ssh"
cleanup() {
  ssh -S "$control" -O exit "$target" >/dev/null 2>&1 || true
  rmdir "$tmp" 2>/dev/null || true
}
trap cleanup EXIT
echo "Enter Pi SSH password in this terminal when prompted."
ssh -M -N -f -o "ControlPath=$control" -o StrictHostKeyChecking=yes -o ConnectTimeout=10 "$target"
ssh -S "$control" "$target" 'test "$(hostname)" = raspberrypi && mkdir -p "$HOME/.cache/raspi3-qa-package"'
scp -o "ControlPath=$control" "$archive" "$archive.sha256" "$target:.cache/raspi3-qa-package/"
name="$(basename "$archive")"
ssh -S "$control" "$target" "cd .cache/raspi3-qa-package && sha256sum -c '$name.sha256' && mkdir -p extracted && tar -xzf '$name' -C extracted"
# Keep SSH standard input attached to the terminal for an optional sudo password.
ssh -tt -S "$control" "$target" 'bash "$HOME/.cache/raspi3-qa-package/extracted/raspi3-qa/scripts/install-user.sh"'
echo "Release installed and verified on Raspberry Pi."
