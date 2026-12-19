#!/usr/bin/env python3
"""EvoLoop repository validator.

Checks:
  1. cases/<YYYY>-<slug>/  — schema (schemas/case.schema.json) + honesty rules that span fields
  2. skills/*/SKILL.md     — Agent Skills spec (agentskills.io) frontmatter + size limits
  3. template sync         — skills/*/assets copies must equal templates/
  4. evals/**/*.yaml       — parse check
  5. secret scan           — obvious credential patterns in cases/ and skills/

Usage:
  python scripts/validate.py                 # everything
  python scripts/validate.py cases/2026-x    # one or more case folders

Exit code 0 = no errors (warnings allowed), 1 = errors.
Requires: pyyaml, jsonschema (pip install pyyaml jsonschema).
"""
from __future__ import annotations

import datetime as _dt
import json
import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover
    sys.exit("Missing dependency: pip install pyyaml jsonschema")
try:
    import jsonschema
except ImportError:  # pragma: no cover
    jsonschema = None

ROOT = Path(__file__).resolve().parent.parent
CASES = ROOT / "cases"
SKILLS = ROOT / "skills"
TEMPLATES = ROOT / "templates"
STARTERS = ROOT / "starters"
EXPLORE = ROOT / "explore"
SITE_PUBLIC = ROOT / "site" / "public"
SCHEMA = ROOT / "schemas" / "case.schema.json"

REQUIRED_CASE_FILES = ["case.yaml", "BLUEPRINT.md", "BUILD.md", "EVOLVE.md"]
CASE_DIR_RE = re.compile(r"^[0-9]{4}-[a-z0-9]+(-[a-z0-9]+)*$")
SKILL_NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
SKILL_FIELDS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
EV_ORDER = {f"E{i}": i for i in range(6)}
CASE_LICENSE = "CC-BY-4.0"  # inbound = outbound for cases/ (see CONTRIBUTING.md)

# Starter blueprints (starters/*.md): ready-to-use prompts with a filled lite blueprint. See starters/README.md.
STARTER_SKIP = {"README.md", "TEMPLATE.md"}
STARTER_CATEGORIES = {"ai-work", "work-scene"}
STARTER_SECTIONS = [
    "## 它帮你做什么",
    "## 什么时候别用",
    "## 复制这段给你的 AI",
    "## 示例（合成）",
    "## 用过之后检查这 3 件事",
    "## 完整蓝图（给 AI 和进阶者）",
]
STARTER_RISKS = {"低", "中"}  # high-risk tasks are not turned into starters
STARTER_STATUS = {"candidate", "verified"}
CHECK_STATES = {"pass", "fail", "not_checked", "tool_error", "not_applicable"}
STARTER_VERIFIED_MIN_REUSE = 3

# Explore works (explore/<slug>/README.md): a working piece with a synthetic demo that others remix. See explore/TEMPLATE.md.
EXPLORE_SLUG_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
EXPLORE_CATEGORIES = {"personal-growth", "ai-work", "work-scene", "learning"}
EXPLORE_TEXT_FIELDS = ["title", "tagline", "kind", "version", "maker", "needs"]
EXPLORE_SECTIONS = ["## 你会得到什么", "## 改成我的", "## 边界", "## 用过之后", "## 版本与许可"]

# (copy in skill assets) -> (canonical template)
SYNC_PAIRS = [
    ("skills/evoloop-builder/assets/blueprint-lite.md", "templates/blueprint-lite.md"),
    ("skills/evoloop-builder/assets/blueprint-full.md", "templates/blueprint-full.md"),
    ("skills/evoloop-builder/assets/run-record.md", "templates/run-record.md"),
    ("skills/evoloop-builder/assets/feedback-decision.md", "templates/feedback-decision.md"),
    ("skills/evoloop-builder/assets/value-hypothesis.md", "templates/value-hypothesis.md"),
    ("skills/evoloop-builder/assets/asset-card.md", "templates/asset-card.md"),
    ("skills/evoloop-builder/assets/continuation-package.md", "templates/continuation-package.md"),
    ("skills/evoloop/assets/continuation-package.md", "templates/continuation-package.md"),
    ("skills/evoloop-builder/assets/run-package.md", "templates/run-package.md"),
    ("skills/evoloop-builder/assets/build-receipt.md", "templates/build-receipt.md"),
    ("skills/evoloop-builder/assets/build-questions.md", "templates/build-questions.md"),
    ("skills/evoloop-builder/assets/change-request.md", "templates/change-request.md"),
    ("skills/evoloop-builder/assets/decision-rules.md", "templates/decision-rules.md"),
    ("skills/evoloop-builder/assets/weekly-review.md", "templates/weekly-review.md"),
    ("skills/evoloop-case-writer/assets/case/case.yaml", "templates/case/case.yaml"),
    ("skills/evoloop-case-writer/assets/case/README.md", "templates/case/README.md"),
    ("skills/evoloop-case-writer/assets/case/BLUEPRINT.md", "templates/case/BLUEPRINT.md"),
    ("skills/evoloop-case-writer/assets/case/BUILD.md", "templates/case/BUILD.md"),
    ("skills/evoloop-case-writer/assets/case/EVOLVE.md", "templates/case/EVOLVE.md"),
]

SECRET_PATTERNS = [
    ("AWS access key", re.compile(r"AKIA[0-9A-Z]{16}")),
    ("OpenAI-style key", re.compile(r"\bsk-(?:proj-|ant-)?[A-Za-z0-9_\-]{24,}")),
    ("GitHub token", re.compile(r"\b(?:ghp|gho|ghu|ghs|github_pat)_[A-Za-z0-9_]{30,}")),
    ("Slack token", re.compile(r"\bxox[abprs]-[A-Za-z0-9-]{10,}")),
    ("Google API key", re.compile(r"\bAIza[0-9A-Za-z_\-]{35}\b")),
    ("Private key block", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
]
EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
EMAIL_ALLOW = ("noreply", "no-reply", "example.com", "example.org", "users.noreply.github.com")


class Report:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []

    def err(self, where: str, msg: str) -> None:
        self.errors.append(f"ERROR   {where}: {msg}")

    def warn(self, where: str, msg: str) -> None:
        self.warnings.append(f"WARN    {where}: {msg}")


def _normalize(obj):
    """YAML may parse dates into date objects; JSON Schema expects strings."""
    if isinstance(obj, dict):
        return {k: _normalize(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [_normalize(v) for v in obj]
    if isinstance(obj, (_dt.date, _dt.datetime)):
        return obj.isoformat()[:10]
    return obj


def rel(p: Path) -> str:
    try:
        return str(p.relative_to(ROOT))
    except ValueError:
        return str(p)


# --------------------------------------------------------------------------- cases
def honesty_rules(c: dict, where: str, case_dir: Path, r: Report) -> None:
    """Cross-field rules derived from the EvoLoop invariants (EL-INV-01, EL-INV-09)."""
    b, e, rights = c["build"], c["evolve"], c["rights"]
    state, scope, adoption = b["artifact_state"], b["run_scope"], b["adoption"]
    gates = e["gates"]
    ev_ids = {x["id"] for x in c["evidence"]}
    ev_level = EV_ORDER[e["evidence_level_claimed"]]

    # identity
    if c["case_id"] != case_dir.name:
        r.err(where, f"case_id '{c['case_id']}' must equal folder name '{case_dir.name}'")

    # rights — hard requirements for anything merged into a public repo
    if not rights["publication_permission"]:
        r.err(where, "rights.publication_permission must be true (you must have the right to publish this case)")
    if rights["contains_personal_data"]:
        r.err(where, "rights.contains_personal_data is true — remove identifiable personal data before submitting")
    if rights["contains_secrets"]:
        r.err(where, "rights.contains_secrets is true — remove secrets before submitting")
    if rights["content_license"] != CASE_LICENSE:
        r.err(where, f"rights.content_license must be '{CASE_LICENSE}' (cases are published under CC BY 4.0; "
                     "see CONTRIBUTING.md)")
    if c["example"] and rights["data_source"] != ["synthetic"]:
        r.err(where, "example: true cases must use data_source: [synthetic] only")

    # stage separation (EL-INV-09)
    allowed_scope = {
        "built": {"none"},
        "trialed": {"offline_replay", "live_shadow"},
        "real_use": {"live_shadow", "real_business"},
        "reusable": {"live_shadow", "real_business"},
    }
    if scope not in allowed_scope[state]:
        r.err(where, f"artifact_state '{state}' is inconsistent with run_scope '{scope}' "
                     f"(allowed: {sorted(allowed_scope[state])})")
    if adoption != "none" and scope != "real_business":
        r.err(where, f"adoption '{adoption}' requires run_scope 'real_business' (shadow/replay runs are not adoption)")
    if e["outcome_level"] >= 2 and adoption == "none":
        r.err(where, "outcome_level >= 2 (usage) requires real adoption (pilot or formal)")
    if e["outcome_level"] >= 3 and b["checks"] == []:
        r.warn(where, "outcome_level >= 3 claimed without any recorded checks")

    # checks: pass/fail must point to evidence that exists
    for chk in b["checks"]:
        if chk["status"] in ("pass", "fail"):
            if not chk["evidence"]:
                r.err(where, f"check '{chk['id']}' is '{chk['status']}' but lists no evidence ids")
            for ref in chk["evidence"]:
                if ref not in ev_ids:
                    r.err(where, f"check '{chk['id']}' references unknown evidence id '{ref}'")

    # evidence levels
    if ev_level >= 2 and not c["evidence"]:
        r.err(where, f"evidence_level_claimed {e['evidence_level_claimed']} requires at least one evidence entry")
    if ev_level >= 3 and scope != "real_business":
        r.err(where, "evidence_level_claimed >= E3 (real result) requires run_scope 'real_business'")
    if ev_level >= 4 and c["blueprint"]["baseline"]["status"] != "measured":
        r.err(where, "evidence_level_claimed >= E4 (causal & sustained) requires a measured baseline")
    assessed = c["review"]["evidence_level_assessed"]
    if assessed and EV_ORDER[assessed] > ev_level:
        r.warn(where, "reviewer-assessed evidence level is higher than the claimed level — double-check")

    # gates
    if gates["practice"] == "pass":
        if scope not in ("live_shadow", "real_business"):
            r.err(where, "practice gate 'pass' requires a real run (run_scope live_shadow or real_business)")
        if e["decision"] == "pending":
            r.err(where, "practice gate 'pass' requires an evidence-based decision (decision != pending)")
        if not c["evidence"]:
            r.err(where, "practice gate 'pass' requires evidence")
    if gates["value"] == "pass":
        problems = []
        if gates["practice"] != "pass":
            problems.append("practice gate not passed")
        if scope != "real_business" or adoption == "none":
            problems.append("needs real_business run with adoption")
        if e["outcome_level"] < 3:
            problems.append("outcome_level < 3")
        if c["blueprint"]["baseline"]["status"] == "unknown":
            problems.append("baseline unknown")
        if ev_level < 3:
            problems.append("evidence_level_claimed < E3")
        if not e["net_value"].strip():
            problems.append("net_value empty")
        if problems:
            r.err(where, "value gate 'pass' is not supported: " + "; ".join(problems))
    if gates["asset"] == "pass" and not any(a["status"] == "reusable" for a in c["assets"]):
        r.err(where, "asset gate 'pass' requires at least one asset with status 'reusable'")

    # asset lifecycle: three separate events
    for a in c["assets"]:
        aw = f"{where} asset '{a['name']}'"
        if a["status"] in ("validated", "reusable") and not a["new_input_test"]:
            r.err(aw, f"status '{a['status']}' requires new_input_test records")
        if a["status"] == "reusable":
            if not a["reuse_records"]:
                r.err(aw, "status 'reusable' requires reuse_records")
            if not a["approved_by"]:
                r.err(aw, "status 'reusable' requires approved_by")
        p = a["path"]
        if p and not re.match(r"^https?://", p) and not (case_dir / p).exists():
            r.err(aw, f"path '{p}' not found in case folder")

    # evidence files exist
    for ev in c["evidence"]:
        p = ev["path_or_url"]
        if not re.match(r"^https?://", p) and not (case_dir / p).exists():
            r.err(where, f"evidence '{ev['id']}' path '{p}' not found in case folder")

    # review status hygiene
    if c["review"]["status"] in ("verified", "featured") and not assessed:
        r.err(where, f"review.status '{c['review']['status']}' requires evidence_level_assessed")
    if not c["ai_disclosure"].strip():
        r.warn(where, "ai_disclosure is empty — say how AI helped produce this case (or 'none')")


def validate_case(case_dir: Path, schema: dict | None, r: Report) -> None:
    where = rel(case_dir)
    if not CASE_DIR_RE.match(case_dir.name):
        r.err(where, "folder name must match <YYYY>-<kebab-slug>")
    for f in REQUIRED_CASE_FILES:
        if not (case_dir / f).is_file():
            r.err(where, f"missing required file {f}")
    yml = case_dir / "case.yaml"
    if not yml.is_file():
        return
    try:
        data = _normalize(yaml.safe_load(yml.read_text(encoding="utf-8")))
    except yaml.YAMLError as exc:
        r.err(where, f"case.yaml is not valid YAML: {exc}")
        return
    if not isinstance(data, dict):
        r.err(where, "case.yaml must be a mapping")
        return
    if schema is not None and jsonschema is not None:
        v = jsonschema.Draft202012Validator(schema)
        errs = sorted(v.iter_errors(data), key=lambda x: list(x.path))
        for x in errs:
            path = "/".join(str(p) for p in x.path) or "(root)"
            r.err(where, f"schema: {path}: {x.message}")
        if errs:
            return  # honesty rules assume a structurally valid record
    elif jsonschema is None:
        r.warn(where, "jsonschema not installed — structural validation skipped")
    try:
        honesty_rules(data, where, case_dir, r)
    except (KeyError, TypeError) as exc:
        r.err(where, f"could not apply honesty rules (malformed record): {exc!r}")


# --------------------------------------------------------------------------- skills
def parse_frontmatter(text: str):
    if not text.startswith("---"):
        return None, text
    parts = text.split("---", 2)
    if len(parts) < 3:
        return None, text
    try:
        return yaml.safe_load(parts[1]) or {}, parts[2]
    except yaml.YAMLError:
        return None, parts[2]


def validate_skills(r: Report) -> None:
    if not SKILLS.is_dir():
        return
    for d in sorted(p for p in SKILLS.iterdir() if p.is_dir()):
        where = rel(d)
        md = d / "SKILL.md"
        if not md.is_file():
            r.err(where, "missing SKILL.md")
            continue
        fm, body = parse_frontmatter(md.read_text(encoding="utf-8"))
        if fm is None:
            r.err(where, "SKILL.md must start with valid YAML frontmatter")
            continue
        extra = set(fm) - SKILL_FIELDS
        if extra:
            r.err(where, f"non-standard frontmatter fields {sorted(extra)} (put custom keys under metadata)")
        name, desc = fm.get("name"), fm.get("description")
        if not isinstance(name, str) or not SKILL_NAME_RE.match(name) or len(name) > 64:
            r.err(where, "name must be 1–64 chars of lowercase letters, digits and single hyphens")
        elif name != d.name:
            r.err(where, f"name '{name}' must equal folder name '{d.name}'")
        if not isinstance(desc, str) or not desc.strip() or len(desc) > 1024:
            r.err(where, "description must be a non-empty string of at most 1024 characters")
        meta = fm.get("metadata")
        if meta is not None and (not isinstance(meta, dict) or not all(isinstance(v, str) for v in meta.values())):
            r.err(where, "metadata must map string keys to string values")
        n_lines = body.count("\n")
        if n_lines > 500:
            r.err(where, f"SKILL.md body has {n_lines} lines; keep it under 500 and move detail to references/")
        for link in re.findall(r"\]\(([^)#]+)\)", body):
            if re.match(r"^[a-z]+://", link):
                continue
            if not (d / link).exists():
                r.err(where, f"broken relative link '{link}'")


def validate_starter_file(f: Path, r: Report) -> None:
    where = rel(f)
    fm, body = parse_frontmatter(f.read_text(encoding="utf-8"))
    if not isinstance(fm, dict):
        r.err(where, "starter must start with valid YAML frontmatter (see starters/TEMPLATE.md)")
        return
    if not isinstance(fm.get("title"), str) or not fm["title"].strip():
        r.err(where, "title must be a non-empty string")
    roles = fm.get("roles")
    if not isinstance(roles, list) or not roles:
        r.err(where, "roles must be a non-empty list")
    if not isinstance(fm.get("minutes_to_first_use"), int):
        r.err(where, "minutes_to_first_use must be an integer")
    if fm.get("category") not in STARTER_CATEGORIES:
        r.err(where, f"category must be one of {sorted(STARTER_CATEGORIES)}")
    if fm.get("risk") not in STARTER_RISKS:
        r.err(where, f"risk must be one of {sorted(STARTER_RISKS)}; high-risk tasks are not starters")
    status = fm.get("status")
    if status not in STARTER_STATUS:
        r.err(where, f"status must be one of {sorted(STARTER_STATUS)}")
    tested = fm.get("tested_on")
    reuse = fm.get("reuse_records")
    if not isinstance(tested, list):
        r.err(where, "tested_on must be a list (empty = not tested yet)")
        tested = []
    if not isinstance(reuse, list):
        r.err(where, "reuse_records must be a list (empty = no reuse yet)")
        reuse = []
    for i, t in enumerate(tested):
        if not isinstance(t, dict) or not t.get("tool") or not t.get("date") or t.get("result") not in CHECK_STATES:
            r.err(where, f"tested_on[{i}] needs tool, date and a result in {sorted(CHECK_STATES)}")
    for i, u in enumerate(reuse):
        if not isinstance(u, dict) or not u.get("by") or not u.get("date") or not u.get("result") or not u.get("link"):
            r.err(where, f"reuse_records[{i}] needs by, date, result and link")
    # Honesty: "verified" is the asset gate for starters — real reuse by others, with records.
    if status == "verified":
        if len(reuse) < STARTER_VERIFIED_MIN_REUSE:
            r.err(where, f"status 'verified' requires at least {STARTER_VERIFIED_MIN_REUSE} reuse_records by others")
        if not any(isinstance(t, dict) and t.get("result") == "pass" for t in tested):
            r.err(where, "status 'verified' requires at least one tested_on record with result 'pass'")
    for sec in STARTER_SECTIONS:
        if not re.search(rf"^{re.escape(sec)}\s*$", body, re.M):
            r.err(where, f"missing section '{sec}'")
    m = re.search(r"^## 复制这段给你的 AI\s*$(.*?)(?=^## )", body, re.M | re.S)
    if m and "```text" not in m.group(1):
        r.err(where, "section '复制这段给你的 AI' must contain a ```text block to copy")


def validate_reuse_fields(fm: dict, where: str, r: Report) -> None:
    """tested_on / reuse_records and the 'verified' gate, shared by starters and Explore works."""
    tested = fm.get("tested_on")
    reuse = fm.get("reuse_records")
    if not isinstance(tested, list):
        r.err(where, "tested_on must be a list (empty = not tested yet)")
        tested = []
    if not isinstance(reuse, list):
        r.err(where, "reuse_records must be a list (empty = no reuse yet)")
        reuse = []
    for i, t in enumerate(tested):
        if not isinstance(t, dict) or not t.get("tool") or not t.get("date") or t.get("result") not in CHECK_STATES:
            r.err(where, f"tested_on[{i}] needs tool, date and a result in {sorted(CHECK_STATES)}")
    for i, u in enumerate(reuse):
        if not isinstance(u, dict) or not u.get("by") or not u.get("date") or not u.get("result") or not u.get("link"):
            r.err(where, f"reuse_records[{i}] needs by, date, result and link")
    if fm.get("status") == "verified":
        if len(reuse) < STARTER_VERIFIED_MIN_REUSE:
            r.err(where, f"status 'verified' requires at least {STARTER_VERIFIED_MIN_REUSE} reuse_records by others")
        if not any(isinstance(t, dict) and t.get("result") == "pass" for t in tested):
            r.err(where, "status 'verified' requires at least one tested_on record with result 'pass'")


def validate_explore_work(d: Path, slugs: set[str], r: Report) -> None:
    f = d / "README.md"
    where = rel(f)
    if not EXPLORE_SLUG_RE.match(d.name):
        r.err(rel(d), "Explore folder name must be lower-case letters, digits and hyphens")
    fm, body = parse_frontmatter(f.read_text(encoding="utf-8"))
    if not isinstance(fm, dict):
        r.err(where, "Explore work must start with valid YAML frontmatter (see explore/TEMPLATE.md)")
        return
    for k in EXPLORE_TEXT_FIELDS:
        if not isinstance(fm.get(k), str) or not fm[k].strip():
            r.err(where, f"{k} must be a non-empty string")
    if fm.get("category") not in EXPLORE_CATEGORIES:
        r.err(where, f"category must be one of {sorted(EXPLORE_CATEGORIES)}")
    if fm.get("risk") not in STARTER_RISKS:
        r.err(where, f"risk must be one of {sorted(STARTER_RISKS)}; high-risk works are not listed")
    if fm.get("status") not in STARTER_STATUS:
        r.err(where, f"status must be one of {sorted(STARTER_STATUS)}")
    if not isinstance(fm.get("minutes_to_first_use"), int):
        r.err(where, "minutes_to_first_use must be an integer")
    added = fm.get("added")
    if not (hasattr(added, "isoformat") or (isinstance(added, str) and re.match(r"^\d{4}-\d{2}-\d{2}$", added))):
        r.err(where, "added must be a date YYYY-MM-DD")
    # The demo is public: it must exist in site/public and be synthetic.
    demo = fm.get("demo")
    if not isinstance(demo, str) or not demo.startswith(f"/explore/{d.name}/"):
        r.err(where, f"demo must be a path under /explore/{d.name}/ (a file in site/public)")
    elif not (SITE_PUBLIC / demo.lstrip("/")).is_file():
        r.err(where, f"demo file site/public{demo} does not exist")
    if fm.get("demo_synthetic") is not True:
        r.err(where, "demo_synthetic must be true: public demos use made-up people and data only")
    cover = fm.get("cover")
    if cover and not (SITE_PUBLIC / str(cover).lstrip("/")).is_file():
        r.err(where, f"cover file site/public{cover} does not exist")
    bp = fm.get("blueprint")
    if bp and not (d / str(bp)).is_file():
        r.err(where, f"blueprint file '{bp}' does not exist next to README.md")
    src = fm.get("derived_from")
    if src and src not in slugs:
        r.err(where, f"derived_from '{src}' is not an Explore work in this repository")
    validate_reuse_fields(fm, where, r)
    if "<ExploreWork />" not in body:
        r.err(where, "add <ExploreWork /> under the title (the demo and the two buttons)")
    for sec in EXPLORE_SECTIONS:
        if not re.search(rf"^{re.escape(sec)}\s*$", body, re.M):
            r.err(where, f"missing section '{sec}'")
    m = re.search(r"^## 改成我的\s*$(.*?)(?=^## [^#])", body, re.M | re.S)
    if m and "```text" not in m.group(1):
        r.err(where, "section '改成我的' must contain a ```text block to copy")


def validate_explore(r: Report) -> int:
    if not EXPLORE.is_dir():
        return 0
    dirs = sorted(p for p in EXPLORE.iterdir() if p.is_dir() and (p / "README.md").is_file())
    slugs = {p.name for p in dirs}
    for d in dirs:
        validate_explore_work(d, slugs, r)
    return len(dirs)


def validate_starters(r: Report) -> int:
    if not STARTERS.is_dir():
        return 0
    files = sorted(f for f in STARTERS.glob("*.md") if f.name not in STARTER_SKIP)
    for f in files:
        validate_starter_file(f, r)
    return len(files)


def validate_sync(r: Report) -> None:
    for copy, canon in SYNC_PAIRS:
        a, b = ROOT / copy, ROOT / canon
        if not a.is_file() or not b.is_file():
            r.err(copy, f"sync pair missing ({'copy' if not a.is_file() else 'canonical'} file)")
        elif a.read_bytes() != b.read_bytes():
            r.err(copy, f"out of sync with {canon} — copy the canonical template over it")


def validate_evals(r: Report) -> None:
    for f in sorted((ROOT / "evals").rglob("*.yaml")):
        try:
            yaml.safe_load(f.read_text(encoding="utf-8"))
        except yaml.YAMLError as exc:
            r.err(rel(f), f"invalid YAML: {exc}")


def scan_secrets(paths: list[Path], r: Report) -> None:
    for base in paths:
        if not base.exists():
            continue
        files = [base] if base.is_file() else [p for p in base.rglob("*") if p.is_file()]
        for f in files:
            if f.suffix.lower() in {".png", ".jpg", ".jpeg", ".gif", ".pdf", ".zip"}:
                continue
            try:
                text = f.read_text(encoding="utf-8")
            except (UnicodeDecodeError, OSError):
                continue
            for label, pat in SECRET_PATTERNS:
                if pat.search(text):
                    r.err(rel(f), f"possible secret ({label}) — remove it and rotate the credential")
            for m in EMAIL_RE.findall(text):
                if not any(a in m for a in EMAIL_ALLOW):
                    r.warn(rel(f), f"email address '{m}' — make sure publishing it is intended")


# --------------------------------------------------------------------------- main
def main(argv: list[str]) -> int:
    r = Report()
    schema = json.loads(SCHEMA.read_text(encoding="utf-8")) if SCHEMA.is_file() else None
    if schema is None:
        r.err("schemas/case.schema.json", "missing")

    if argv:
        targets = [(ROOT / a).resolve() if not Path(a).is_absolute() else Path(a) for a in argv]
        for t in targets:
            validate_case(t, schema, r)
        scan_secrets(targets, r)
    else:
        case_dirs = sorted(p for p in CASES.iterdir() if p.is_dir()) if CASES.is_dir() else []
        for d in case_dirs:
            validate_case(d, schema, r)
        validate_skills(r)
        n_starters = validate_starters(r)
        n_explore = validate_explore(r)
        validate_sync(r)
        validate_evals(r)
        scan_secrets([CASES, SKILLS, STARTERS, EXPLORE, SITE_PUBLIC / "explore"], r)
        print(f"Checked {len(case_dirs)} case(s), {n_starters} starter blueprint(s), {n_explore} Explore work(s), skills, template sync, evals.")

    for line in r.warnings + r.errors:
        print(line)
    if r.errors:
        print(f"\n✗ {len(r.errors)} error(s), {len(r.warnings)} warning(s)")
        return 1
    print(f"\n✓ OK ({len(r.warnings)} warning(s))")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
