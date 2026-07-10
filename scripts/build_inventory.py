#!/usr/bin/env python3
from pathlib import Path
import json
import hashlib

ROOT = Path(__file__).resolve().parents[1]
items = []
for path in sorted(ROOT.rglob("*")):
    if not path.is_file() or path.name == "FILE_INVENTORY.json" or ".git" in path.parts:
        continue
    raw = path.read_bytes()
    items.append({
        "path": str(path.relative_to(ROOT)).replace("\\", "/"),
        "bytes": len(raw),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "lines": raw.count(b"\n") + (1 if raw else 0)
    })
(ROOT / "FILE_INVENTORY.json").write_text(
    json.dumps(items, indent=2, ensure_ascii=False), encoding="utf-8"
)
print(f"Wrote inventory for {len(items)} files")
