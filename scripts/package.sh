#!/usr/bin/env bash
# Build one .zip per skill in dist/ for upload to claude.ai (Settings > Capabilities > Skills).
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
mkdir -p "$ROOT/dist"
cd "$ROOT/skills"
for dir in */; do
  name="${dir%/}"
  rm -f "$ROOT/dist/$name.zip"
  zip -qr "$ROOT/dist/$name.zip" "$name"
  echo "built dist/$name.zip"
done
