#!/usr/bin/env python3
"""Check an Obsidian vault for broken wikilinks, orphan notes and missing frontmatter.

Usage: python3 check_vault.py <vault-path> [--ignore-dir 99-Templates]
Exit code 0 = no problems, 1 = problems found.
"""
import argparse
import re
import sys
from pathlib import Path

LINK_RE = re.compile(r"(?<!!)\[\[([^\]|#^]+)(?:[#^][^\]|]*)?(?:\|[^\]]*)?\]\]")
EMBED_RE = re.compile(r"!\[\[([^\]|#^]+)")
CODE_RE = re.compile(r"```.*?```|`[^`\n]*`", re.S)
REQUIRED = ("type", "updated")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("vault")
    ap.add_argument("--ignore-dir", action="append", default=["99-Templates", ".obsidian", ".trash"])
    args = ap.parse_args()
    root = Path(args.vault).expanduser()
    if not root.is_dir():
        print(f"not a directory: {root}")
        return 2

    notes = [p for p in root.rglob("*.md")
             if not any(part in args.ignore_dir for part in p.relative_to(root).parts)]
    all_files = {p.name.lower() for p in root.rglob("*") if p.is_file()}
    by_stem = {p.stem.lower(): p for p in notes}
    by_relpath = {str(p.relative_to(root).with_suffix("")).lower(): p for p in notes}

    inbound = {p: 0 for p in notes}
    broken, no_fm = [], []

    for note in notes:
        text = note.read_text(encoding="utf-8", errors="replace")
        if not text.startswith("---"):
            no_fm.append((note, "no frontmatter"))
        else:
            fm = text.split("---", 2)[1] if text.count("---") >= 2 else ""
            missing = [k for k in REQUIRED if not re.search(rf"^{k}\s*:", fm, re.M)]
            if missing:
                no_fm.append((note, "missing " + ", ".join(missing)))
        body = CODE_RE.sub("", text)
        for target in LINK_RE.findall(body):
            t = target.strip().lower().removesuffix(".md")
            hit = by_relpath.get(t) or by_stem.get(t.split("/")[-1])
            if hit:
                if hit != note:
                    inbound[hit] += 1
            else:
                broken.append((note, target.strip()))
        for target in EMBED_RE.findall(body):
            name = target.strip().split("/")[-1].lower()
            if name not in all_files and name + ".md" not in all_files:
                broken.append((note, "embed: " + target.strip()))

    orphans = [p for p, n in inbound.items()
               if n == 0 and p.stem.lower() != "home" and "00-Inbox" not in p.parts]

    rel = lambda p: p.relative_to(root)
    print(f"Notes checked: {len(notes)}")
    print(f"Broken links: {len(broken)}")
    for n, t in broken:
        print(f"  {rel(n)} -> [[{t}]]")
    print(f"Orphan notes (no inbound links): {len(orphans)}")
    for n in sorted(orphans):
        print(f"  {rel(n)}")
    print(f"Frontmatter problems: {len(no_fm)}")
    for n, why in no_fm:
        print(f"  {rel(n)}: {why}")
    return 1 if (broken or orphans or no_fm) else 0


if __name__ == "__main__":
    sys.exit(main())
