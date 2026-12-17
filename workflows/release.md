---
name: release
description: Prepares a release: checks tests, security and docs, generates the changelog and proposes version and tag. Use when the person says /release or asks to publish a version.
---

# /release <project> [version]

1. Confirm with `git -C projects/<name> status` that the tree is clean and the branch is `main`.
2. Checklist, actually verified (not assumed):
   - Tests pass (run them).
   - A recent `docs/security-review-*.md` exists with no open critical or high finding; if not, run `/security-audit` first.
   - Acceptance criteria of the release cards are validated (`docs/validation-*.md`).
   - Standards for every product (`knowledge/preferences.md`) are met and the README is up to date.
3. Have `tech-writer` write `CHANGELOG.md` from `git log` since the last tag and the BOARD cards.
4. Propose the version (semver) with the reason and show what goes in.
5. **Stop and ask for approval.** Production deploy, published tags and push need an explicit request; never force push. The deploy itself belongs to `devops`.
6. Log the release in `BOARD.md`.
7. Reply in the format of `AGENTS.md`.
