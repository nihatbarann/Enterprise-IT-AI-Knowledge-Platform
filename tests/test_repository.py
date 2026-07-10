from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]

def test_validator_passes():
    result = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "validate_repository.py")],
        cwd=ROOT, capture_output=True, text=True
    )
    assert result.returncode == 0, result.stdout + result.stderr

def test_reasoning_engines_exist():
    expected = [
        "ROOT_CAUSE_ENGINE.md", "ARCHITECTURE_ENGINE.md", "DECISION_ENGINE.md",
        "MIGRATION_ENGINE.md", "SECURITY_ENGINE.md", "VALIDATION_ENGINE.md"
    ]
    for name in expected:
        assert (ROOT / "reasoning" / "engines" / name).exists()

def test_production_incidents_exist():
    incidents = list((ROOT / "knowledge" / "production-incidents").rglob("*.md"))
    assert len(incidents) >= 12
