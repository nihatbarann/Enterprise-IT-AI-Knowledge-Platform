# Contributing

1. Keep `SKILL.md` concise and use supporting files for detail.
2. Prefer official and primary technical sources.
3. Do not copy large sections of vendor documentation.
4. Separate stable guidance from version-sensitive facts.
5. Every operational procedure must include validation.
6. High-impact changes must include risk and rollback.
7. New modules must include:
   - IDENTITY.md
   - THINKING.md
   - ARCHITECTURE.md
   - TROUBLESHOOTING.md
   - PROFESSOR.md
   - BEST_PRACTICES.md
   - PLAYBOOKS.md
   - LABS.md
   - ROADMAP.md
   - OFFICIAL_SOURCES.md
8. Use clear English in skill internals; user-facing output may follow the user's language.

## Required validation

Before opening a pull request:

```bash
python scripts/validate_repository.py
python -m pytest -q
python scripts/build_inventory.py
```

New knowledge assets must follow
`docs/contributing/KNOWLEDGE_ASSET_GUIDE.md` and must not include confidential
production data.
