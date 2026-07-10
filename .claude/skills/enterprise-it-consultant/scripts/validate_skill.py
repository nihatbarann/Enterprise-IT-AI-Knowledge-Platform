#!/usr/bin/env python3
from pathlib import Path
import sys

skill_dir = Path(__file__).resolve().parents[1]
required = [
    skill_dir / "SKILL.md",
    skill_dir / "core" / "operating-principles.md",
    skill_dir / "frameworks" / "quality-gate.md",
    skill_dir / "references" / "domain-map.md",
]
missing = [str(p) for p in required if not p.exists()]
if missing:
    print("Missing required files:")
    print("\n".join(missing))
    sys.exit(1)

text = (skill_dir / "SKILL.md").read_text(encoding="utf-8")
if not text.startswith("---"):
    print("SKILL.md is missing YAML frontmatter.")
    sys.exit(1)
if len(text.splitlines()) > 500:
    print("SKILL.md exceeds the recommended 500-line limit.")
    sys.exit(1)

print("Skill structure validation passed.")
