#!/usr/bin/env python3
"""Install the curated registry into the current user's Codex scope."""
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]
SKILL_DST = Path.home() / ".agents" / "skills"
AGENT_DST = Path.home() / ".codex" / "agents"

def main():
    SKILL_DST.mkdir(parents=True, exist_ok=True)
    AGENT_DST.mkdir(parents=True, exist_ok=True)
    for source in (ROOT / "software-architect", ROOT / "flutter", ROOT / "postgresql", ROOT / "python-fastapi"):
        target = SKILL_DST / source.name
        if target.exists():
            shutil.rmtree(target)
        shutil.copytree(source.parent, target)
    for source in (ROOT / ".codex" / "agents").glob("*.toml"):
        shutil.copy2(source, AGENT_DST / source.name)
    print(f"Installed skills to {SKILL_DST} and agents to {AGENT_DST}")

if __name__ == "__main__":
    main()
