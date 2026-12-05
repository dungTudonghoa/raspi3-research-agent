#!/usr/bin/env bash
# Roll back only the release pointer; never alter saved keys.
set -euo pipefail
base="$HOME/.local/share/raspi3-research-agent"
current="$(readlink -f "$base/current" || true)"
prior="$(readlink -f "$base/previous" || true)"
[[ -n "$prior" && -d "$prior" ]] || { echo "No previous release to roll back to"; exit 1; }
ln -sfn "$prior" "$base/current.rollback"
mv -Tf "$base/current.rollback" "$base/current"
systemctl --user restart raspi-research-demo.service
if [[ -n "$current" && -f "$current/scripts/verify.sh" ]]; then
  bash "$current/scripts/verify.sh" --no-live
else
  systemctl --user is-active --quiet raspi-research-demo.service
fi
echo "Rolled back to $prior"
