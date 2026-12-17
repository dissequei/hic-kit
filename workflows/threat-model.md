---
name: threat-model
description: Produces the STRIDE threat model of a solution before implementation, in the project's docs/threat-model.md. Use when the person says /threat-model or before building anything with auth, personal data, payments or public exposure.
---

# /threat-model <project> [feature]

1. Read the PRD, design and relevant ADRs in `projects/<name>/docs/`. If there is no technical solution yet, say so and suggest `architect` first.
2. Delegate to `security` in **Design** mode with the project path, the artifacts read and `templates/threat-model.md`.
3. Output goes to `projects/<name>/docs/threat-model.md` (or `threat-model-<feature>.md` if one exists): assets, trust boundaries, STRIDE threats with concrete scenarios and mitigations.
4. Each mitigation that needs work becomes a card in `BOARD.md`.
5. Reply in the format of `AGENTS.md`.
