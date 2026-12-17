---
name: new-project
description: Creates a new project as its own git repository with the standard structure and starts discovery with the product-manager. Use when the person says /new-project or asks to start a project.
---

# /new-project <name> [description]

1. Normalize the name to kebab-case. If there is no name, ask.
2. Check whether `projects/<name>/` exists; if so, stop and suggest `/import-project`.
3. Create the structure (see `knowledge/repository-layout.md`; `docs/brand/` is created by `brand-designer` when the app gets an identity):
   ```
   projects/<name>/
   ├── README.md          (name, one-line description, links to docs/)
   ├── BOARD.md           (copied from templates/BOARD.md, name and date filled in)
   ├── BACKLOG.md         (table: ID, Status, Item, Notes)
   ├── .gitignore         (.env, .env.*, node_modules/, .venv/, dist/, build/, *.log, .DS_Store)
   └── docs/
       ├── adr/.gitkeep
       └── runbooks/.gitkeep
   ```
4. Initialize: `git -C projects/<name> init -b main` and make the first commit (`chore: initial project structure`).
5. If there is a description, have `product-manager` write the first PRD in `projects/<name>/docs/prd-mvp.md`.
6. Log in the BOARD: "Project created".
7. Show the structure and suggest the next step (usually: review the PRD, then `architect`). Do not create a remote or push; offer `gh repo create` only if the person wants a GitHub repository.
