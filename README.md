# skills

Personal agent skills by Zakariae Mrabet. Each skill is a folder with a `SKILL.md`
(the open Agent Skills format), so the same files work in **Claude** and **Codex**.

## Skills

| Skill | What it does |
| --- | --- |
| [`i-have-autism`](skills/i-have-autism/SKILL.md) | Literal, direct, structured communication; help decoding and drafting social messages. |
| [`obsidian-kb`](skills/obsidian-kb/SKILL.md) | Build and maintain an Obsidian knowledge base about projects and codebases: fixed layout, templates, link checker. |
| [`no-ai-attribution`](skills/no-ai-attribution/SKILL.md) | Never credit an AI tool in commits, pull requests, comments, or changelogs. |

## Repository layout

```
skills/<skill-name>/SKILL.md   # one folder per skill (+ optional reference/, scripts/)
.claude-plugin/                # makes this repo a Claude Code plugin marketplace
scripts/install.sh             # symlink skills into Claude Code and/or Codex
scripts/package.sh             # build .zip files for claude.ai upload
scripts/validate.sh            # check every SKILL.md has a valid name + description
```

## Install

### Claude Code — option A: plugin marketplace (2 commands)

```
/plugin marketplace add zakarm/skills
/plugin install zakarm-skills@zakarm-skills
```

### Claude Code and Codex — option B: symlinks (3 steps)

1. `git clone https://github.com/zakarm/skills.git && cd skills`
2. `./scripts/install.sh` — links into `~/.claude/skills` (Claude Code) and `~/.agents/skills` + `~/.codex/skills` (Codex).
   Use `./scripts/install.sh claude` or `./scripts/install.sh codex` for one tool only.
3. Restart Claude Code / Codex. `git pull` updates the skills because they are symlinks.

### claude.ai (web, desktop, mobile) (3 steps)

1. `./scripts/package.sh` — builds `dist/<skill-name>.zip`.
2. In claude.ai, open Settings → Capabilities → Skills, and upload each zip.
3. Re-upload after you change a skill.

## Add a new skill (4 steps)

1. Create `skills/<skill-name>/SKILL.md`:
   ```md
   ---
   name: <skill-name>
   description: <what it does and exactly when it should trigger>
   ---

   <instructions>
   ```
2. Run `./scripts/validate.sh`.
3. Add a row to the table above.
4. Commit and push.

## License

MIT — see [LICENSE](LICENSE).
