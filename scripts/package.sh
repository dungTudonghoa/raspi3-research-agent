#!/usr/bin/env bash
# Produce a reproducible source snapshot, never an env file or private key.
set -euo pipefail
root="$(git rev-parse --show-toplevel)"
cd "$root"
sha="$(git rev-parse HEAD)"
output="${1:-$HOME/Downloads/raspi3-release}"
mkdir -p "$output"
output="$(cd "$output" && pwd)"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
mkdir -p "$tmp/raspi3-qa"
git archive HEAD | tar -xf - -C "$tmp/raspi3-qa"
printf '%s\n' "$sha" > "$tmp/raspi3-qa/RELEASE_COMMIT"
archive="$output/raspi3-qa-${sha:0:8}.tar.gz"
tar -C "$tmp" -czf "$archive" raspi3-qa
(cd "$output" && sha256sum "$(basename "$archive")" > "$(basename "$archive").sha256")
echo "RELEASE=$archive"
echo "SHA256=$archive.sha256"
echo "VERSION=$sha"
