# Default stack

> An example. Replace it with yours. `architect` and developers read this file before choosing technology.

| Layer | Default |
|---|---|
| Interface | Vue 3 + TypeScript + Vite; design system CSS, no component library |
| Server | Python 3.12+ with FastAPI and Pydantic |
| Data | SQLite to start; PostgreSQL when there is a concrete need |
| Tests | pytest, Vitest, Playwright on critical flows |
| Delivery | GitHub Actions; Docker only when hosting requires it |

## Conventions
- Conventional Commits; `feat/<name>`, `fix/<name>` branches; SemVer.
- `.env` never versioned; `.env.example` versioned.
