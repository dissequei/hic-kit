---
name: branch
description: Creates a work branch in a project, named after the BOARD card. Use when the person says /branch or starts a task that deserves its own branch.
---

# /branch <project> <description or card>

1. Use `git -C projects/<name>`. Check the current branch and uncommitted changes; if there are any, warn before switching.
2. If on `main` or `demo` with no work branch, create one from the up-to-date local `main`.
3. Name: `type/<card>-<short-summary>`, lowercase with hyphens (e.g. `feat/T-12-export-report`, `fix/T-30-date-rounding`). Types: feat, fix, docs, refactor, chore.
4. Never work directly on `demo`: it only receives `main` when the person asks for "demo".
5. Log in the project's `BOARD.md` that the branch was opened for the card.
