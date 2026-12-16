#!/usr/bin/env python3
"""Install the EvoLoop guide skills into an agent's user-level skill folder.

Use this for personal agents that keep skills in the home folder rather than in each project
(Hermes Agent, OpenClaw, WorkBuddy), or when you want /evoloop available in every project.
For a single project, prefer `new_project.py <folder> --agent-kit`.

It copies `evoloop` (guided journey) and `evoloop-builder` (the method). Existing files are
never overwritten. See docs/agents.md for where each agent looks.

Usage:
  python scripts/install_skills.py --agent hermes|openclaw|workbuddy|agents|claude|muse|grok [--dest DIR]
"""
from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ["evoloop", "evoloop-builder"]


def target(agent: str, home: Path) -> Path:
    """User-level skill folder for an agent (see docs/agents.md for sources)."""
    if agent == "hermes":
        return Path(os.environ.get("HERMES_HOME", home / ".hermes")) / "skills"
    if agent == "openclaw":
        return home / ".openclaw" / "skills"
    if agent == "workbuddy":
        return home / ".workbuddy" / "skills"
    if agent == "claude":
        return home / ".claude" / "skills"
    # agents / muse / grok: the shared cross-tool folder (Muse Code, Grok Build, OpenClaw, Hermes read it)
    return home / ".agents" / "skills"


NEXT = {
    "hermes": "In Hermes, run /evoloop or say \"带我走一遍 AI Builder 三飞轮\". Check with: hermes skills list",
    "openclaw": "Start a new OpenClaw session, then run /evoloop or say \"带我走一遍 AI Builder 三飞轮\". Check with: openclaw skills list",
    "workbuddy": "Restart WorkBuddy; the skill appears in Skills. Then say \"带我走一遍 AI Builder 三飞轮\".",
}


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description="Install the EvoLoop guide skills for one agent, user-wide.")
    ap.add_argument("--agent", required=True,
                    choices=["hermes", "openclaw", "workbuddy", "agents", "claude", "muse", "grok"])
    ap.add_argument("--dest", help="install into this skills folder instead of the agent's default")
    ap.add_argument("--home", help=argparse.SUPPRESS)  # tests
    a = ap.parse_args(argv)

    home = Path(a.home).expanduser() if a.home else Path.home()
    dest = Path(a.dest).expanduser() if a.dest else target(a.agent, home)
    created, skipped = [], []
    for skill in SKILLS:
        src = ROOT / "skills" / skill
        for f in sorted(p for p in src.rglob("*") if p.is_file()):
            out = dest / skill / f.relative_to(src)
            if out.exists():
                skipped.append(out)
                continue
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_bytes(f.read_bytes())
            created.append(out)

    print(f"{dest}: installed {len(created)} file(s), left {len(skipped)} existing file(s) unchanged.")
    if skipped:
        print("  Existing files were not overwritten. To update, remove the old skill folder first.")
    print("Next: " + NEXT.get(a.agent, "Start a new session in your agent, then run /evoloop or say \"带我走一遍 AI Builder 三飞轮\"."))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
