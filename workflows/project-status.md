---
name: project-status
description: Summarizes the state of all projects (or one) from their BOARD.md files. Use when the person says /project-status or asks how projects are doing.
---

# /project-status [project]

1. List the folders in `projects/`. If a project was given, use only that one.
2. Read each `BOARD.md` and extract: current goal, tasks in progress, blockers and pending decisions, and the last log entry.
3. Show a short summary per project with a link to its `BOARD.md`, with **pending decisions** highlighted at the top.
4. Suggest the highest-impact next action and which agent should do it.
