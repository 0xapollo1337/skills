---
name: obsidian-kb
description: Build and maintain an Obsidian knowledge base (vault) about a company, its projects and codebases. Use when asked to document a repo, module, concept, meeting, task or decision as Obsidian notes, to "add this to my vault / KB / Obsidian", to explain a complex task by writing notes, or to check the vault for broken links and orphan notes. Not for general Markdown docs that live inside a code repo.
---

# Obsidian knowledge base

Goal: a vault where every important thing (module, concept, person, meeting, task, decision) has exactly one note, every note is linked, and every claim about code points to its source. The user reads these notes to understand complex work quickly.

## 1. Vault layout

Create missing folders on first use. Never rename existing folders without asking.

```
<Vault>/
  00-Inbox/        quick captures, not yet sorted
  01-MOCs/         maps of content: Home.md + one per project
  02-Projects/     one note per project or product
  03-Codebase/     <repo>/<module>.md — one note per module/package/service
  04-Concepts/     domain and technical concepts (one per concept)
  05-People/       colleagues: role, team, what to ask them about
  06-Meetings/     YYYY-MM-DD <topic>.md
  07-Tasks/        one note per non-trivial task or ticket
  08-Decisions/    YYYY-MM-DD <decision>.md (lightweight ADRs)
  99-Templates/    copies of the templates in this skill
```

## 2. Rules for every note

1. **One note per thing.** Before creating a note, search the vault (`grep -ril "<name>" <Vault>`, and check file names). If a note exists, update it instead of creating a duplicate.
2. **File name = note title**, Title Case, no `/ \ : * ? " < > | # ^ [ ]`. Example: `Agent Loop.md`, `2026-12-02 Harness Sync.md`.
3. **Frontmatter on every note** (Obsidian properties):
   ```yaml
   ---
   type: module | concept | project | person | meeting | task | decision | moc
   project: "[[<Project>]]"
   status: draft | stable | outdated
   tags: [<type>, <project-slug>]
   updated: YYYY-MM-DD
   sources: [<repo>/<path>@<short-commit>, <doc URL>, <meeting note>]
   ---
   ```
4. **Link, don't repeat.** Mention another note with `[[Note Name]]` (or `[[Note Name|label]]`). Explain a concept once, in its concept note, and link to it everywhere else.
5. **Every note links up** to at least one MOC or project note, so there are no orphans.
6. **Cite code precisely.** Any claim about code gives `path/to/file.py:L10-L42` and the commit (`git rev-parse --short HEAD`). Never describe code you did not read.
7. **Mark uncertainty.** Things you inferred but did not verify go in a callout:
   `> [!question] Unverified` followed by the claim and how to verify it.
8. **Short code only.** Quote at most ~15 lines per snippet; link to the file for the rest.
9. **No secrets.** Never write tokens, passwords, keys, internal URLs with credentials, or customer data into notes. Replace with `<REDACTED>`.
10. **Diagrams** use Mermaid code blocks (Obsidian renders them): `flowchart`, `sequenceDiagram`, `classDiagram`.
11. Set `updated:` to today on every edit. Set `status: outdated` (do not delete) when code has changed and the note was not re-checked.

## 3. Workflows

Pick the workflow that matches the request. Each ends with step "Link and check".

### A. Document a codebase / module (most common)
1. Read the repo's README, entry points, and directory tree (`tree -L 2` or `find -maxdepth 2`).
2. Create or update `02-Projects/<Project>.md` and `01-MOCs/<Project> MOC.md`.
3. For each top-level module/package/service: create `03-Codebase/<repo>/<Module>.md` from `templates/module.md`. Fill: purpose (1–2 sentences), key files, public interfaces, data flow, dependencies (links to other module notes), how to run/test it, gotchas.
4. Add one Mermaid diagram of how the modules connect to the project note.
5. Every domain/technical term that needs explaining becomes a `04-Concepts/` note.
6. Link and check.

### B. Explain a complex task
1. Create `07-Tasks/<Task>.md` from `templates/task.md`.
2. Fill: goal, definition of done, relevant code (links to module notes + file paths), people involved, numbered plan, open questions, and a dated log.
3. If needed module/concept notes are missing, create them (workflow A/C).
4. Link and check.

### C. Concept note
Use `templates/concept.md`: one-sentence definition, why it matters here, how it is implemented here (file paths), related concepts, external references.

### D. Meeting note
Use `templates/meeting.md`: date, attendees (`[[People]]` links), agenda, decisions (each also linked to a `08-Decisions/` note if significant), action items as checkboxes `- [ ] owner — action — due date`, open questions.

### E. Decision note
Use `templates/decision.md`: context, options considered, decision, consequences, date, who decided.

### F. Person note
Use `templates/person.md`: role, team, what they own, what to ask them about. Work facts only — nothing personal.

### Link and check (always last)
1. Add the new/updated notes to the relevant MOC under the right heading.
2. Run `python3 <skill-dir>/scripts/check_vault.py <Vault>`. Fix every broken link and orphan it reports for notes you touched.
3. Report to the user: notes created, notes updated, open questions found (one line each).

## 4. First-time setup
1. Ask for the vault path only if it is unknown.
2. Create the folder layout (section 1).
3. Copy `templates/*.md` into `99-Templates/`.
4. Create `01-MOCs/Home.md` from `templates/moc.md` that links all project MOCs.
5. Optional plugins the templates work with but do not require: Dataview, Templater. Do not install plugins yourself.

## 5. Output format
- Notes are written as Markdown files directly into the vault.
- Final reply: numbered lists of created notes, updated notes, and open questions. No other commentary.
