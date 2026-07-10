#!/usr/bin/env python3
"""Report review dates in knowledge Markdown front-matter-like metadata."""
from pathlib import Path
from datetime import date, datetime, timedelta
import re

ROOT = Path(__file__).resolve().parents[1]
today = date.today()
thresholds = {
    "ai": 45,
    "cloud": 90,
    "kubernetes": 120,
    "security": 30,
    "default": 180,
}
stale = []
for path in (ROOT / "knowledge").rglob("*.md"):
    text = path.read_text(encoding="utf-8", errors="ignore")
    m = re.search(r"Last reviewed:\s*(\d{4}-\d{2}-\d{2})", text, re.I)
    if not m:
        continue
    reviewed = datetime.strptime(m.group(1), "%Y-%m-%d").date()
    rel = str(path.relative_to(ROOT)).lower()
    days = next((v for k,v in thresholds.items() if k != "default" and k in rel), thresholds["default"])
    if today - reviewed > timedelta(days=days):
        stale.append((str(path.relative_to(ROOT)), reviewed.isoformat(), days))

print(f"Stale assets: {len(stale)}")
for path, reviewed, days in stale:
    print(f"{path}: reviewed {reviewed}; threshold {days} days")
