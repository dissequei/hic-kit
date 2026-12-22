# Repository layout

Before creating a file, find its place here. If there is none, update this guide first.

## Rules
1. Each thing has one place only.
2. Plain text becomes a prefixed file; a topic with attachments becomes a folder with a `README.md`.
3. `docs/` is documentation and is never served by the app.

## Kit root
`site/` holds the landing page of the HIC kit itself (HTML using the CSS in `knowledge/design-system/`).

## Project
```
projects/<name>/
├── README.md     what it is, how to run, links to docs/
├── BOARD.md      work in progress
├── BACKLOG.md    ideas and future items (id, status, description)
├── .gitignore
├── <code>        according to the stack (ADR)
├── tests/
├── local/        secrets and machine data; kept out of git
└── docs/
```
Secrets in files go to `local/` or `.env`, never to the versioned root.

## docs/
| Path | Content | Owner |
|---|---|---|
| `prd-<topic>.md` | Problem, scope, criteria | product-manager |
| `design-<topic>.md` | Flows and screens | ux-designer |
| `architecture.md` | Current state | architect |
| `adr/NNNN-<topic>.md` | Technical decisions | architect |
| `data.md` | Model and tracking | data-engineer |
| `threat-model*.md`, `security-review-*.md` | Security | security |
| `validation-<topic>.md` | Validated criteria | qa |
| `runbooks/<topic>.md` | Operations | devops |
| `brand/` | App identity | brand-designer |
| `archive/` | Replaced documents and finished blocks | whoever replaced them |

A replaced document is marked at the top or moved to `archive/`.
