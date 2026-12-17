# Contributing
- Agents and workflows stay neutral: no tool names, model names or personal data.
- Everything is written in English.
- Frontmatter: `name`, `description` (one line) and, for agents, `capabilities` (`read`, `write`, `shell`, `web`).
- Run `python scripts/sync.py all` before a pull request.
- Never version `.claude/`, `.gemini/`, `.github/agents/` or `.github/prompts/`: they can contain commands that run on the machine of whoever clones.
- Conventional Commits.
