#!/usr/bin/env python3
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
required = {"software-architect", "flutter", "postgresql", "python-fastapi"}
errors = []

def check(repo, mapping):
    repo = Path(repo)
    skills = repo / ".agents" / "skills"
    if not skills.is_dir(): errors.append(f"{repo}: submodule missing")
    for name in mapping:
        path = skills / name / "SKILL.md"
        if not path.is_file(): errors.append(f"{repo}: missing {name}/SKILL.md")
        elif not path.read_text().startswith("---\n"):
            errors.append(f"{repo}: invalid frontmatter in {name}")
    agents = repo / "AGENTS.md"
    if not agents.is_file(): errors.append(f"{repo}: AGENTS.md missing")
    else:
        text = agents.read_text()
        for name in mapping:
            if name not in text: errors.append(f"{repo}: {name} not mapped in AGENTS.md")

if len(sys.argv) < 2:
    print("usage: validate_repositories.py REPO [REPO ...]"); raise SystemExit(2)
for repo in sys.argv[1:]:
    check(repo, {"software-architect", "flutter"} if "mobile" in repo else {"software-architect", "postgresql", "python-fastapi"})
if errors:
    print("\n".join(errors)); raise SystemExit(1)
print("Repository skill mappings valid")
