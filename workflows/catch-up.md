---
name: catch-up
description: Picks up work on a project: reads BOARD, docs and git and says where it stopped and what comes next. Use when the person says /catch-up or opens a new session on an ongoing project.
---

# /catch-up <project>

1. Read `projects/<name>/BOARD.md` (cards in progress, blockers, last log) and list `docs/` by date, ignoring documents marked as replaced.
2. Run `git -C projects/<name> status`, `branch` and `log -5`.
3. Cross-check and point out mismatches (card done without commit, change without card, branch without PR, BOARD step done but not ticked or ticked but not done).
4. Reply in the format of `AGENTS.md`: pending decisions first, then where it stopped, then the highest-impact next step and its agent, the `BOARD.md` link and the IDs at the end.
5. Change nothing; only read and summarize.
