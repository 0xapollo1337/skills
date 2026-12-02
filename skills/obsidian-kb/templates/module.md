---
type: module
project: "[[<Project>]]"
status: draft
tags: [module, <project-slug>]
updated: YYYY-MM-DD
sources: [<repo>/<path>@<commit>]
---
# <Module>

Part of [[<Project> MOC]] · Repo: `<repo>` · Path: `<path/>`

## Purpose
<1–2 sentences: what this module does and why it exists.>

## Key files
| File | Role |
| --- | --- |
| `<path/file.py>` | <role> |

## Public interface
- `<function/class/endpoint>` — <what it does> (`<file>:L<n>`)

## Data flow
```mermaid
flowchart LR
  A[Input] --> B[<Module>] --> C[Output]
```

## Depends on
- [[<Other Module>]] — <why>

## Used by
- [[<Other Module>]]

## Run / test
```bash
<command>
```

## Gotchas
- <non-obvious behaviour, known bugs, traps>

> [!question] Unverified
> <claim> — verify by <how>
