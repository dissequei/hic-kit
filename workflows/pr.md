---
name: pr
description: Opens a GitHub pull request from a project's current branch, with a description tied to the acceptance criteria. Use when the person says /pr or asks to open a pull request.
---

# /pr [project]

1. Use `git -C projects/<name>`. Confirm there are no uncommitted changes (if there are, suggest `/commit`) and the branch is not `main` or `demo`.
2. Read `git log main..HEAD` and the diff against `main` to understand the whole set, not just the last commit.
3. If the card has acceptance criteria (PRD in `docs/`, line in `BOARD.md`), list them and mark which are met.
4. Format:
   - **Summary**: what changes and why (2 to 4 lines).
   - **Acceptance criteria**: checklist.
   - **Test plan**: how to validate.
   - **Notes**: risks, decisions, what was left out.
5. Check that the diff carries no secrets or personal data. Push only with the person's confirmation; **never force push**.
6. Create the PR with `gh pr create` and return the link. Add the attribution line required by the environment, if any.
7. Add the PR link to the card in `BOARD.md`.
