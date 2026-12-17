---
name: security-audit
description: Reviews the security of a project's delivered code (OWASP, secrets, dependencies, configuration) and saves the report in docs/. Use when the person says /security-audit or before any release.
---

# /security-audit <project> [scope]

1. Scope: the diff of the current branch against `main` (`git -C projects/<name> diff main...HEAD`) or the given scope. With neither, review the whole project.
2. Delegate to `security` in **Review** mode with the project path, scope and `docs/threat-model.md` (if any), to check that mitigations were implemented.
3. Ask it to run available audits (`npm audit`, `pip-audit` or equivalent) and look for secrets in code and recent history.
4. The report goes to `projects/<name>/docs/security-review-YYYY-MM-DD.md`, with a `Status:` line. Each finding: severity, file:line, exploitation scenario and fix, most severe first.
5. Critical and high findings become cards in `BOARD.md` and **block the release**. The agent does not change code on its own. Only the person confirms `Status: approved`.
6. Reply in the format of `AGENTS.md`.
