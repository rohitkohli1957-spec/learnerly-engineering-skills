#!/usr/bin/env python3
from pathlib import Path
try:
    import tomllib
except ModuleNotFoundError:
    tomllib = None

ROOT = Path(__file__).resolve().parents[1]
errors = []
for path in (ROOT / "software-architect", ROOT / "flutter", ROOT / "postgresql", ROOT / "python-fastapi"):
    path = path / "SKILL.md"
    text = path.read_text()
    if not text.startswith("---\n") or "name:" not in text.split("---\n", 2)[1]:
        errors.append(f"invalid frontmatter: {path}")
for path in (ROOT / ".codex" / "agents").glob("*.toml"):
    try:
        if tomllib:
            data = tomllib.loads(path.read_text())
        else:
            data = {line.split(" = ", 1)[0]: line for line in path.read_text().splitlines() if " = " in line}
    except Exception as exc: errors.append(f"invalid TOML {path}: {exc}"); continue
    for key in ("name", "description", "developer_instructions"):
        if not data.get(key): errors.append(f"missing {key}: {path}")
if errors:
    print("\n".join(errors)); raise SystemExit(1)
print("Registry valid: skills and agent TOMLs passed basic checks")
