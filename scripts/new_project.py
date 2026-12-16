#!/usr/bin/env python3
"""Scaffold the triple-flywheel layout in a project folder (GitHub mode).

Creates 01-blueprint/ 02-build/ 03-evolve/ plus AGENTS.md, CLAUDE.md, GEMINI.md, README.md, STATUS.md,
copying the templates from this repository. Existing files are never overwritten.

Usage:
  python scripts/new_project.py <project-folder> [--name "My project"] [--scale T1|T2|T3] [--agent-kit]

--agent-kit also installs the `evoloop` (guided journey) and `evoloop-builder` skills into the project's
.claude/skills/ (Claude Code, Grok Build, Muse Code), .agents/skills/ (Codex, Gemini CLI, Muse Code,
OpenClaw) and .workbuddy/skills/ (WorkBuddy), and writes .gemini/commands/evoloop.toml, so `/evoloop`
(Codex: `$evoloop`) continues the journey in a new session. For agents that keep skills in the home
folder (Hermes, OpenClaw, WorkBuddy), also see scripts/install_skills.py and docs/agents.md.

T1 gets a lite blueprint and a run record; T2/T3 get a full blueprint, a value hypothesis,
a run package, build questions and a receipts folder.
"""
from __future__ import annotations

import argparse
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
T = ROOT / "templates"

# destination (relative to the project) -> template (relative to templates/), per scale
COMMON = {
    "AGENTS.md": "project/AGENTS.md",
    "README.md": "project/README.md",
    "STATUS.md": "project/STATUS.md",
    "03-evolve/DECISION-RULES.md": "decision-rules.md",
    "03-evolve/ledger/LEDGER.md": "project/LEDGER.md",
    "03-evolve/templates/feedback-decision.md": "feedback-decision.md",
    "03-evolve/templates/change-request.md": "change-request.md",
    "03-evolve/templates/continuation-package.md": "continuation-package.md",
    "03-evolve/templates/asset-card.md": "asset-card.md",
    "03-evolve/templates/weekly-review.md": "weekly-review.md",
    "02-build/BUILD-QUESTIONS.md": "build-questions.md",
}
LITE = {
    "01-blueprint/BLUEPRINT.md": "blueprint-lite.md",
    "02-build/RUN-RECORD.md": "run-record.md",
}
FULL = {
    "01-blueprint/BLUEPRINT.md": "blueprint-full.md",
    "01-blueprint/VALUE-HYPOTHESIS.md": "value-hypothesis.md",
    "02-build/RUN-PACKAGE.md": "run-package.md",
    "02-build/receipts/TEMPLATE.md": "build-receipt.md",
}
EXTRA = {  # files written directly
    "CLAUDE.md": "@AGENTS.md\n",
    "GEMINI.md": "Read and follow AGENTS.md in this folder.\n",
    "03-evolve/inbox/README.md": (
        "# inbox\n\nOne folder per Evolve round, e.g. `2026-12-31/`: the feedback export "
        "(feedback.json, see schemas/feedback-export.schema.json in the EvoLoop repository), "
        "the latest build receipts and BUILD-QUESTIONS.md. No raw customer data, no secrets.\n"
    ),
}


AGENT_KIT_SKILLS = ["evoloop", "evoloop-builder"]
SKILL_DIRS = [".claude/skills", ".agents/skills", ".workbuddy/skills"]  # see docs/agents.md
GEMINI_COMMAND = "\n".join([
    'description = "AI Builder EvoLoop: guide me through the triple flywheel, or continue where we stopped"',
    'prompt = """',
    "Load and follow the evoloop skill (.agents/skills/evoloop/SKILL.md).",
    "Read STATUS.md first and continue from its current step; if there is no STATUS.md, start at Step 0.",
    "The user's words, if any: {{args}}",
    '"""',
    "",
])


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description="Scaffold the EvoLoop triple-flywheel layout in a project folder.")
    ap.add_argument("folder")
    ap.add_argument("--name", help="project name (default: folder name)")
    ap.add_argument("--scale", choices=["T1", "T2", "T3"], default="T2")
    ap.add_argument("--agent-kit", action="store_true",
                    help="also install the evoloop skills and the /evoloop command into the project")
    a = ap.parse_args(argv)

    dest = Path(a.folder).expanduser().resolve()
    name = a.name or dest.name
    if dest == ROOT or ROOT in dest.parents:
        print(f"{dest} is inside the EvoLoop method repository. Put your project somewhere else, "
              "so the method and your project stay separate.")
        return 2

    plan = dict(COMMON)
    plan.update(LITE if a.scale == "T1" else FULL)
    created, skipped = [], []

    def write(rel: str, text: str) -> None:
        p = dest / rel
        if p.exists():
            skipped.append(rel)
            return
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
        created.append(rel)

    # template file name -> where it lands in the project, so links between templates keep working
    where = {Path(tpl).name: rel for rel, tpl in plan.items() if "/" not in tpl}

    def relink(rel: str, text: str) -> str:
        def fix(m: re.Match) -> str:
            target = where.get(m.group(1))
            if not target:
                return m.group(0)
            return f"]({os.path.relpath(target, os.path.dirname(rel) or '.')}{m.group(2) or ''})"
        return re.sub(r"\]\(([a-z0-9-]+\.md)(#[^)]*)?\)", fix, text)

    for rel, tpl in plan.items():
        text = (T / tpl).read_text(encoding="utf-8")
        write(rel, relink(rel, text.replace("<project>", name).replace("<scale>", a.scale)))
    for rel, text in EXTRA.items():
        write(rel, text)
    if a.agent_kit:
        for skill in AGENT_KIT_SKILLS:
            src = ROOT / "skills" / skill
            for f in sorted(p for p in src.rglob("*") if p.is_file()):
                for base in SKILL_DIRS:
                    write(f"{base}/{skill}/{f.relative_to(src).as_posix()}", f.read_text(encoding="utf-8"))
        write(".gemini/commands/evoloop.toml", GEMINI_COMMAND)

    print(f"{dest}: created {len(created)} file(s), skipped {len(skipped)} existing.")
    for rel in sorted(created):
        print(f"  + {rel}")
    for rel in sorted(skipped):
        print(f"  = {rel} (exists, left unchanged)")
    if a.agent_kit:
        print("Next: in this folder, run /evoloop (Codex: $evoloop) or say \"继续 EvoLoop\"; the agent reads STATUS.md and guides you.")
    else:
        print("Next: fill 01-blueprint/BLUEPRINT.md and the three-sentence confirmation, then start your agent in this folder: "
              "\"Read AGENTS.md and STATUS.md, then help me with the blueprint.\"")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
