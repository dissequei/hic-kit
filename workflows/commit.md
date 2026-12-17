---
name: commit
description: Creates a commit in a project repository, with a Conventional Commits message. Use when the person says /commit or asks to commit changes.
---

# /commit [project]

1. Find the project (argument, or the folder in `projects/` with changes). Every command uses `git -C projects/<name>`.
2. Run `status` and `diff`. If there are no changes, say so and stop.
3. Make sure nothing sensitive goes in: `.env`, keys, tokens, real data, `local/`. If there is, stop and warn.
4. Add files by name (never a blind `git add -A`). If changes mix subjects, propose splitting them.
5. Message: `type(scope): short imperative summary` (types: feat, fix, docs, refactor, test, chore, ci). Add a body only to explain *why*. Cite the card ID when there is one.
6. Add the co-authorship line required by the environment, if any.
7. Never use `--no-verify`. If a hook fails, fix the cause and create a new commit.
8. **Do not push.** Show the hash and a summary of what went in.
