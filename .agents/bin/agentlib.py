"""Shared helpers for the scripts in .agents/bin. Standard library only."""
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CONFIG = ROOT / ".agents" / "project.json"
SECRET_FILE = r"(^|/)\.env($|\.)"
REQUIREMENT = re.compile(r"\bN?FR-[A-Z]*\d+\b")  # FR-03, NFR-01, FR-D71
SECRET_ALLOWED = r"\.env\.(example|schema|sample)$"


LOOP = {
    # models: names to look for in the client's model list, best first. usage: flag of the quota command, or a whole command.
    "workers": [{"name": "gemini", "models": ["Orchestrator (Gemini Neon)", "Gemini Neon"], "usage": "agy usage"},
                {"name": "gpt", "models": ["GPT-6.3 Astra"], "usage": "--codex"}],
    "max_active": 2, "check_minutes": 30, "attempts": 3,
    "claude_reserve": 15,  # percent of Claude's week the loop leaves for the owner
}


def loop_settings(cfg):
    """The build loop's settings; projects set up before it existed get the defaults."""
    return {**LOOP, **cfg.get("loop", {})}


def loop_state_file():
    """In the Git folder all worktrees share, so every session sees the same loop."""
    return Path(git("rev-parse", "--path-format=absolute", "--git-common-dir", cwd=ROOT)) / "agent-loop.json"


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
