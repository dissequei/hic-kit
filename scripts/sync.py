"""Generate tool-specific adapters from the neutral agents/ and workflows/ folders.

Usage: python scripts/sync.py [claude|copilot|gemini|all]
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CLAUDE_TOOLS = {
    "read": ["Read", "Glob", "Grep"],
    "write": ["Write", "Edit"],
    "shell": ["Bash"],
    "web": ["WebSearch", "WebFetch"],
}


def load(path):
    text = path.read_text(encoding="utf-8-sig").replace("\r\n", "\n")
    if not text.startswith("---\n"):
        raise SystemExit(f"{path}: missing frontmatter")
    head, body = text[4:].split("\n---\n", 1)
    meta = dict(line.split(": ", 1) for line in head.splitlines() if ": " in line)
    for key in ("name", "description"):
        if key not in meta:
            raise SystemExit(f"{path}: missing '{key}'")
    # The name becomes a file path: never let it leave the target folder.
    if not re.fullmatch(r"[a-z0-9-]+", meta["name"]) or meta["name"] != path.stem:
        raise SystemExit(f"{path}: 'name' must be kebab-case and match the file name")
    if path.parent.name == "agents" and not meta.get("capabilities"):
        raise SystemExit(f"{path}: missing 'capabilities'")
    return meta, body.strip() + "\n"


def save(relative, text):
    target = ROOT / relative
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8", newline="\n")
    print(relative)


def frontmatter(fields, body):
    # JSON strings are valid YAML, so colons in descriptions stay safe.
    lines = [f"{key}: {json.dumps(value, ensure_ascii=False)}" for key, value in fields.items()]
    return "---\n" + "\n".join(lines) + "\n---\n\n" + body


def claude(agents, workflows):
    for meta, body in agents:
        fields = {"name": meta["name"], "description": meta["description"]}
        caps = [c.strip() for c in meta.get("capabilities", "").split(",") if c.strip()]
        if caps:
            fields["tools"] = ", ".join(t for c in caps for t in CLAUDE_TOOLS[c])
        save(f".claude/agents/{meta['name']}.md", frontmatter(fields, body))
    for meta, body in workflows:
        fields = {"name": meta["name"], "description": meta["description"]}
        save(f".claude/skills/{meta['name']}/SKILL.md", frontmatter(fields, body))
    settings = ROOT / ".claude/settings.json"
    if not settings.exists():
        deny = [f"{shell}(git push {flag}:*)" for shell in ("Bash", "PowerShell") for flag in ("--force", "-f")]
        save(".claude/settings.json", json.dumps({"permissions": {"deny": deny}}, indent=2) + "\n")


def copilot(agents, workflows):
    for meta, body in agents:
        save(f".github/agents/{meta['name']}.agent.md",
             frontmatter({"name": meta["name"], "description": meta["description"]}, body))
    for meta, body in workflows:
        save(f".github/prompts/{meta['name']}.prompt.md",
             frontmatter({"description": meta["description"]}, body))


def gemini(agents, workflows):
    settings = ROOT / ".gemini/settings.json"
    if settings.exists():
        print(".gemini/settings.json exists, left untouched")
    else:
        save(".gemini/settings.json", json.dumps({"context": {"fileName": ["AGENTS.md"]}}, indent=2) + "\n")
    for meta, _ in workflows:
        prompt = f"Read and follow workflows/{meta['name']}.md. Arguments: {{{{args}}}}"
        save(f".gemini/commands/{meta['name']}.toml",
             f"description = {json.dumps(meta['description'], ensure_ascii=False)}\n"
             f"prompt = {json.dumps(prompt)}\n")


TARGETS = {"claude": claude, "copilot": copilot, "gemini": gemini}


def main():
    choice = sys.argv[1] if len(sys.argv) == 2 else ""
    if choice != "all" and choice not in TARGETS:
        raise SystemExit(__doc__)
    agents = [load(p) for p in sorted((ROOT / "agents").glob("*.md"))]
    workflows = [load(p) for p in sorted((ROOT / "workflows").glob("*.md"))]
    for name, build in TARGETS.items():
        if choice in (name, "all"):
            build(agents, workflows)


if __name__ == "__main__":
    main()
