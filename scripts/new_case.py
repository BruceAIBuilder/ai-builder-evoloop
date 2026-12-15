#!/usr/bin/env python3
"""Scaffold a new EvoLoop case folder from templates/case.

Usage:
  python scripts/new_case.py 2026-my-case-slug
"""
from __future__ import annotations

import datetime as dt
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = ROOT / "templates" / "case"
CASES = ROOT / "cases"
SLUG_RE = re.compile(r"^[0-9]{4}-[a-z0-9]+(-[a-z0-9]+)*$")


def main(argv: list[str]) -> int:
    if len(argv) != 1 or not SLUG_RE.match(argv[0]):
        print("Usage: python scripts/new_case.py <YYYY>-<kebab-slug>   e.g. 2026-weekly-report-agent")
        return 2
    slug = argv[0]
    dest = CASES / slug
    if dest.exists():
        print(f"{dest.relative_to(ROOT)} already exists — refusing to overwrite.")
        return 1
    shutil.copytree(TEMPLATE, dest)
    (dest / "evidence").mkdir(exist_ok=True)
    (dest / "evidence" / ".gitkeep").write_text("", encoding="utf-8")
    yml = dest / "case.yaml"
    text = yml.read_text(encoding="utf-8")
    text = text.replace("case_id: 2026-your-case-slug", f"case_id: {slug}", 1)
    text = text.replace("submitted_at: 2026-01-01", f"submitted_at: {dt.date.today().isoformat()}", 1)
    yml.write_text(text, encoding="utf-8")
    print(f"Created {dest.relative_to(ROOT)}/")
    print("Next: fill case.yaml, BLUEPRINT.md, BUILD.md, EVOLVE.md (and README.md), put evidence in evidence/,")
    print(f"then run: python scripts/validate.py cases/{slug}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
