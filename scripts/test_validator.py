#!/usr/bin/env python3
"""Negative tests: the validator must REJECT dishonest or unsafe case records.

Each test copies a known-good case into a temp folder, applies one mutation,
and expects at least one error containing the given fragment.

Usage: python scripts/test_validator.py
"""
from __future__ import annotations

import copy
import shutil
import sys
import tempfile
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import validate  # noqa: E402

BASE = validate.ROOT / "cases" / "2026-evoloop-repo-bootstrap"


def mutate(d, path, value):
    keys = path.split(".")
    for k in keys[:-1]:
        d = d[int(k)] if isinstance(d, list) else d[k]
    last = keys[-1]
    if isinstance(d, list):
        d[int(last)] = value
    else:
        d[last] = value


CASES = [
    ("value gate on offline trial", {"evolve.gates.value": "pass"}, "value gate 'pass' is not supported"),
    ("E3 without real business run", {"evolve.evidence_level_claimed": "E3"}, "requires run_scope 'real_business'"),
    ("adoption claimed on offline replay", {"build.adoption": "pilot"}, "requires run_scope 'real_business'"),
    ("built but has run scope", {"build.artifact_state": "built"}, "inconsistent with run_scope"),
    ("usage outcome without adoption", {"evolve.outcome_level": 2}, "requires real adoption"),
    ("pass check without evidence", {"build.checks.3.status": "pass"}, "lists no evidence ids"),
    ("reusable asset without tests", {"assets.0.status": "reusable"}, "requires new_input_test"),
    ("asset gate without reusable asset", {"evolve.gates.asset": "pass"}, "asset gate 'pass' requires"),
    ("practice gate on offline trial", {"evolve.gates.practice": "pass"}, "practice gate 'pass' requires a real run"),
    ("no publication permission", {"rights.publication_permission": False}, "publication_permission must be true"),
    ("personal data flagged", {"rights.contains_personal_data": True}, "contains_personal_data"),
    ("case under a different license", {"rights.content_license": "All rights reserved"}, "content_license must be"),
    ("example with non-synthetic data", {"example": True}, "data_source: [synthetic]"),
    ("verified without assessment", {"review.status": "verified"}, "requires evidence_level_assessed"),
    ("unknown enum", {"build.run_scope": "production"}, "schema:"),
    ("missing evidence file", {"evidence.0.path_or_url": "evidence/nope.txt"}, "not found in case folder"),
    ("E4 without measured baseline", {"evolve.evidence_level_claimed": "E4", "build.run_scope": "real_business",
                                      "build.artifact_state": "real_use"}, "requires a measured baseline"),
]


def run_one(name, muts, expect) -> bool:
    with tempfile.TemporaryDirectory() as tmp:
        dest = Path(tmp) / BASE.name
        shutil.copytree(BASE, dest)
        data = yaml.safe_load((dest / "case.yaml").read_text(encoding="utf-8"))
        data = copy.deepcopy(data)
        for k, v in muts.items():
            mutate(data, k, v)
        (dest / "case.yaml").write_text(yaml.safe_dump(data, allow_unicode=True, sort_keys=False), encoding="utf-8")
        r = validate.Report()
        import json
        schema = json.loads(validate.SCHEMA.read_text(encoding="utf-8"))
        validate.validate_case(dest, schema, r)
        hit = any(expect in e for e in r.errors)
        print(f"{'PASS' if hit else 'FAIL'}  rejects: {name}")
        if not hit:
            print("      errors were:", r.errors or "(none)")
        return hit


def secret_scan_test() -> bool:
    with tempfile.TemporaryDirectory() as tmp:
        f = Path(tmp) / "leak.md"
        f.write_text("token: ghp_" + "A" * 36 + "\n", encoding="utf-8")
        r = validate.Report()
        validate.scan_secrets([f], r)
        hit = any("possible secret" in e for e in r.errors)
        print(f"{'PASS' if hit else 'FAIL'}  rejects: GitHub token in a case file")
        return hit


STARTER_BASE = validate.ROOT / "starters" / "meeting-notes-to-todos.md"

STARTER_CASES = [
    ("starter 'verified' without reuse records", ("status: candidate", "status: verified"), "requires at least 3 reuse_records"),
    ("high-risk starter", ("risk: 低", "risk: 高"), "high-risk tasks are not starters"),
    ("starter without the copy-paste section", ("## 复制这段给你的 AI", "## 指令"), "missing section '## 复制这段给你的 AI'"),
    ("starter test record without a five-state result", ("tested_on: []", "tested_on:\n  - {tool: some-ai, date: 2026-12-15, result: great}"), "tested_on[0] needs"),
    ("starter with an unknown category", ("category: work-scene", "category: misc"), "category must be one of"),
]


def run_starter(name, change, expect) -> bool:
    with tempfile.TemporaryDirectory() as tmp:
        f = Path(tmp) / STARTER_BASE.name
        text = STARTER_BASE.read_text(encoding="utf-8")
        assert change[0] in text, f"mutation anchor not found: {change[0]!r}"
        f.write_text(text.replace(change[0], change[1], 1), encoding="utf-8")
        r = validate.Report()
        validate.validate_starter_file(f, r)
        hit = any(expect in e for e in r.errors)
        print(f"{'PASS' if hit else 'FAIL'}  rejects: {name}")
        if not hit:
            print("      errors were:", r.errors or "(none)")
        return hit


EXPLORE_BASE = validate.ROOT / "explore" / "cognitive-mirror"

EXPLORE_CASES = [
    ("Explore work 'verified' without reuse records", ("status: candidate", "status: verified"), "requires at least 3 reuse_records"),
    ("Explore work with a real-data demo", ("demo_synthetic: true", "demo_synthetic: false"), "demo_synthetic must be true"),
    ("Explore work whose demo file is missing", ("demo: /explore/cognitive-mirror/demo.html", "demo: /explore/cognitive-mirror/missing.html"), "does not exist"),
    ("high-risk Explore work", ("risk: 中", "risk: 高"), "high-risk works are not listed"),
    ("Explore work remixed from an unknown work", ("derived_from: null", "derived_from: no-such-work"), "is not an Explore work"),
    ("Explore work without the remix section", ("## 改成我的", "## 怎么用"), "missing section '## 改成我的'"),
]


def run_explore(name, change, expect) -> bool:
    with tempfile.TemporaryDirectory() as tmp:
        d = Path(tmp) / EXPLORE_BASE.name
        d.mkdir()
        (d / "blueprint.md").write_text((EXPLORE_BASE / "blueprint.md").read_text(encoding="utf-8"), encoding="utf-8")
        text = (EXPLORE_BASE / "README.md").read_text(encoding="utf-8")
        assert change[0] in text, f"mutation anchor not found: {change[0]!r}"
        (d / "README.md").write_text(text.replace(change[0], change[1], 1), encoding="utf-8")
        r = validate.Report()
        validate.validate_explore_work(d, {EXPLORE_BASE.name}, r)
        hit = any(expect in e for e in r.errors)
        print(f"{'PASS' if hit else 'FAIL'}  rejects: {name}")
        if not hit:
            print("      errors were:", r.errors or "(none)")
        return hit


def main() -> int:
    # sanity: the base case itself must be valid
    r = validate.Report()
    import json
    validate.validate_case(BASE, json.loads(validate.SCHEMA.read_text(encoding="utf-8")), r)
    if r.errors:
        print("Base case is not valid; fix it first:", *r.errors, sep="\n  ")
        return 1
    r = validate.Report()
    validate.validate_starter_file(STARTER_BASE, r)
    if r.errors:
        print("Base starter is not valid; fix it first:", *r.errors, sep="\n  ")
        return 1
    r = validate.Report()
    validate.validate_explore_work(EXPLORE_BASE, {EXPLORE_BASE.name}, r)
    if r.errors:
        print("Base Explore work is not valid; fix it first:", *r.errors, sep="\n  ")
        return 1
    results = [run_one(*c) for c in CASES] + [secret_scan_test()] + [run_starter(*c) for c in STARTER_CASES] + [run_explore(*c) for c in EXPLORE_CASES]
    ok = sum(results)
    print(f"\n{ok}/{len(results)} negative tests passed")
    return 0 if ok == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
