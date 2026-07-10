#!/usr/bin/env python3
"""Validate repository structure, skill frontmatter, links, and knowledge quality."""
from __future__ import annotations
from pathlib import Path
import json
import re
import sys
from datetime import date, datetime

ROOT = Path(__file__).resolve().parents[1]
errors: list[str] = []
warnings: list[str] = []

def error(msg: str) -> None:
    errors.append(msg)

def warn(msg: str) -> None:
    warnings.append(msg)

# Required repository files
for rel in [
    "README.md", "LICENSE", "SECURITY.md", "CONTRIBUTING.md", "CODE_OF_CONDUCT.md",
    "CLAUDE.md", "VERSION", "REPOSITORY_MAP.md",
    "reasoning/README.md", "quality/QUALITY_STANDARD.md"
]:
    if not (ROOT / rel).exists():
        error(f"Missing required file: {rel}")

# Skill validation
skills_root = ROOT / ".claude" / "skills"
if not skills_root.exists():
    error("Missing .claude/skills")
else:
    for skill in sorted(p for p in skills_root.iterdir() if p.is_dir()):
        skill_md = skill / "SKILL.md"
        if not skill_md.exists():
            error(f"{skill.name}: missing SKILL.md")
            continue
        text = skill_md.read_text(encoding="utf-8")
        if not text.startswith("---"):
            error(f"{skill.name}: SKILL.md missing YAML frontmatter")
        if len(text.splitlines()) > 500:
            error(f"{skill.name}: SKILL.md exceeds 500 lines")
        if "description:" not in text:
            error(f"{skill.name}: missing description")
        for phrase in ["always 100% correct", "guaranteed to solve every problem"]:
            if phrase.lower() in text.lower():
                error(f"{skill.name}: forbidden certainty phrase: {phrase}")

# Markdown local-link validation
link_pattern = re.compile(r"\[[^\]]+\]\((?!https?://|mailto:|#)([^)]+)\)")
for md in ROOT.rglob("*.md"):
    text = md.read_text(encoding="utf-8", errors="ignore")
    for target in link_pattern.findall(text):
        clean = target.split("#", 1)[0]
        if not clean:
            continue
        dest = (md.parent / clean).resolve()
        if not dest.exists():
            warn(f"Broken local link: {md.relative_to(ROOT)} -> {target}")

# Placeholder/stub detection
for md in ROOT.rglob("*.md"):
    text = md.read_text(encoding="utf-8", errors="ignore")
    if len(text.strip()) < 120 and md.name not in {"LICENSE.md"}:
        warn(f"Very short Markdown file: {md.relative_to(ROOT)}")
    if re.search(r"^## Purpose\s*$", text, flags=re.M) and len(text.splitlines()) < 20:
        warn(f"Likely scaffold-only file: {md.relative_to(ROOT)}")

# Inventory validation
inventory = ROOT / "FILE_INVENTORY.json"
if inventory.exists():
    try:
        data = json.loads(inventory.read_text(encoding="utf-8"))
        if not isinstance(data, list):
            error("FILE_INVENTORY.json must be a list")
    except Exception as exc:
        error(f"Invalid FILE_INVENTORY.json: {exc}")

print(f"Validation complete: {len(errors)} error(s), {len(warnings)} warning(s)")
for item in errors:
    print(f"ERROR: {item}")
for item in warnings[:100]:
    print(f"WARNING: {item}")
if len(warnings) > 100:
    print(f"WARNING: {len(warnings)-100} additional warning(s) omitted")

sys.exit(1 if errors else 0)
