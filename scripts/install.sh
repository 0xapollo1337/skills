#!/usr/bin/env bash
# Link every skill in skills/ into Claude Code and Codex.
# Usage: ./scripts/install.sh [claude|codex|all]   (default: all)
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
TARGET="${1:-all}"

link_into() {
  local dest="$1"
  mkdir -p "$dest"
  for dir in "$ROOT"/skills/*/; do
    name="$(basename "$dir")"
    ln -sfn "${dir%/}" "$dest/$name"
    echo "linked $name -> $dest/$name"
  done
}

case "$TARGET" in
  claude) link_into "$HOME/.claude/skills" ;;
  codex)  link_into "$HOME/.agents/skills" ;;
  all)    link_into "$HOME/.claude/skills"; link_into "$HOME/.agents/skills" ;;
  *) echo "usage: $0 [claude|codex|all]"; exit 1 ;;
esac
echo "Done. Restart Claude Code / Codex to load the skills."
