# HIC: the environment of a High-Impact Individual Contributor

One person decides; a team of AI agents prepares, executes and reviews the whole cycle of a product: discovery, design, architecture, code, tests, security, release and documentation.

It is just Markdown files, a basic CSS and one script. It works with any AI assistant that can read the files in the folder.

## Getting started
1. Clone this repository.

> A public fork exposes whatever you version. Do not put sensitive data in `knowledge/`.

2. Fill in `knowledge/preferences.md` and adjust `knowledge/stack.md`.
3. Generate the adapter for your tool (if needed):

| Tool | What to do |
|---|---|
| Reads `AGENTS.md` natively (e.g. Codex, Cursor) | Nothing |
| Claude Code | `python scripts/sync.py claude` |
| GitHub Copilot | `python scripts/sync.py copilot` |
| Gemini CLI | `python scripts/sync.py gemini` |
| Chat without file access, or a local model | Paste `AGENTS.md` and the agent you want into the conversation |

4. Ask: "Follow workflows/new-project.md to create project X".

## What is inside
| Folder | Content |
|---|---|
| `agents/` | 11 specialists, in a neutral format |
| `workflows/` | New project, import, project status, catch up, commit, branch, PR, validate, threat model, security audit, release, backlog |
| `knowledge/` | Preferences, layout, stack, design system, AI guardrails, decisions |
| `templates/` | PRD, design, ADR, threat model, runbook, brand, BOARD |

## Core ideas
- The person decides what matters; agents hand work over through documents, not memory.
- Security is a gate: real data only after an approved review.
- Short documents, small slices, recorded decisions.

## Customizing
Always edit `agents/` and `workflows/`, then run `sync.py` again. Generated folders are not versioned.

## Limits
Adapters change as tools evolve; check your tool's documentation. Agents make mistakes: review what they deliver, especially security and releases.

The force-push block generated for Claude Code is partial: protect the branch on the server. `capabilities` restrictions are only enforced by the Claude Code adapter.

## License
MIT.
