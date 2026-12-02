#!/usr/bin/env bash
# Check that every skill has a SKILL.md with name + description, and name matches the folder.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
fail=0
for dir in "$ROOT"/skills/*/; do
  name="$(basename "$dir")"; f="$dir/SKILL.md"
  if [[ ! -f "$f" ]]; then echo "FAIL $name: no SKILL.md"; fail=1; continue; fi
  fm_name="$(awk '/^---$/{n++; next} n==1 && /^name:/{sub(/^name:[ ]*/,""); print; exit}' "$f")"
  fm_desc="$(awk '/^---$/{n++; next} n==1 && /^description:/{print "ok"; exit}' "$f")"
  [[ "$fm_name" == "$name" ]] || { echo "FAIL $name: frontmatter name is '$fm_name'"; fail=1; }
  [[ "$fm_desc" == "ok" ]] || { echo "FAIL $name: no description"; fail=1; }
  [[ $fail -eq 0 ]] && echo "OK   $name"
done
exit $fail
