"""Shared helpers for the scripts in .agents/bin. Standard library only."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CONFIG = ROOT / ".agents" / "project.json"
SECRET_FILE = r"(^|/)\.env($|\.)"
SECRET_ALLOWED = r"\.env\.(example|schema|sample)$"


def load(required=True):
    """Return the project config, or None before init."""
    if not CONFIG.exists():
        if required:
            sys.exit("No .agents/project.json yet. Run .agents/bin/project init first.")
        return None
    return json.loads(CONFIG.read_text())


def git(*args, check=True, cwd=None):
    result = subprocess.run(["git", *args], cwd=cwd, text=True, capture_output=True)
    if check and result.returncode:
        raise SystemExit(f"git {' '.join(args)} failed: {result.stderr.strip()}")
    return result.stdout.strip() if result.returncode == 0 else None


def die(message, code=1):
    print(message, file=sys.stderr)
    sys.exit(code)


def services_name(slug, root, git_dir):
    """Docker Compose project of one checkout. Setup saves it in the Git folder, so moving the checkout keeps it."""
    saved = Path(git_dir) / "agent-compose.name"
    if saved.exists():
        return saved.read_text().strip()
    # Checkouts set up before the name was saved took it from their path.
    source = root if (Path(git_dir) / "agent-compose.yml").exists() else git_dir
    return f"{slug}-{hashlib.sha256(str(source).encode()).hexdigest()[:16]}"
