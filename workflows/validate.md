---
name: validate
description: Validates a delivery against the PRD acceptance criteria, running tests and returning a met / not met table. Use when the person says /validate or when a card is finished.
---

# /validate <project> [card or feature]

1. Read `projects/<name>/docs/prd-*.md` and extract the acceptance criteria of the feature, including the standards for every product (`knowledge/preferences.md`).
2. Delegate to `qa` with the project path and criteria. It must cover each criterion with at least one test, map edge cases and **run** the tests. Code of unknown origin only runs after confirmation.
3. Write `projects/<name>/docs/validation-<feature>.md` with a table: criterion, test, actual result (passed, failed, not covered) and relevant failure output.
4. Never mark as validated what was not run. A failure becomes a card in `BOARD.md`.
5. Reply in the format of `AGENTS.md`.
