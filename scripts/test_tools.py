#!/usr/bin/env python3
"""Tests for the project tools: new_project.py and triage.py (CI runs this).

Checks that the tools do what they say, including the cases where they must refuse or flag:
a schema-invalid export, counts that don't add up, a critical error, a triggered disconfirming
condition, small samples, and never overwriting a user's files.
"""
from __future__ import annotations

import copy
import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import triage  # noqa: E402

SAMPLE = json.loads((ROOT / "schemas/examples/feedback-sample.json").read_text(encoding="utf-8"))
failures: list[str] = []


def check(name: str, ok: bool, detail: str = "") -> None:
    print(f"{'pass' if ok else 'fail'}  {name}{('  — ' + detail) if detail and not ok else ''}")
    if not ok:
        failures.append(name)


def draft(doc) -> str:
    state, errs = triage.validate(doc)
    return triage.render(doc, "test.json", state, errs, [], [])


# --- triage -----------------------------------------------------------------------------------
state, errs = triage.validate(SAMPLE)
check("sample export matches the schema", state == "pass", "; ".join(errs))
md = draft(SAMPLE)
check("sample → suggests 修正 (blueprint/harness gaps)", "建议：**修正**" in md)
check("small sample → counts only, no percentage", "样本 < 10，只报计数" in md and "%" not in md.split("## 3.")[0])
check("synthetic data is flagged and not counted", "合成数据" in md and "真实使用 0 次" in md)

bad = copy.deepcopy(SAMPLE)
bad["feedback"][0]["category"] = "complaint"
check("invalid category → schema fail", triage.validate(bad)[0] == "fail")

inc = copy.deepcopy(SAMPLE)
inc["usage"]["ai"]["valid"] = 99
check("counts that don't add up → consistency fail", "| 计数一致 | fail |" in draft(inc))

ce = copy.deepcopy(SAMPLE)
ce["feedback"][2]["critical_error"] = "CE1"
check("critical error → rule 1, rollback-or-compensate", "第 1 条" in draft(ce) and "回滚或补偿" in draft(ce))

auth = copy.deepcopy(SAMPLE)
auth["feedback"].append({"id": "FB-9", "created_at": "2026-12-12", "source": "user", "category": "authorization",
                         "severity": "high", "description": "法务要求不再把客户名称发给外部模型。"})
check("authorization tightened → rule 2, freeze", "第 2 条" in draft(auth))

dis = copy.deepcopy(SAMPLE)
dis["disconfirming"][0]["triggered"] = True
check("disconfirming condition at window end → rule 3", "第 3 条" in draft(dis))
early = copy.deepcopy(dis)
early["window"]["to"] = "2026-11-30"
check("disconfirming before window end → not rule 3", "第 3 条" not in draft(early))

clean = copy.deepcopy(SAMPLE)
clean["feedback"] = [f for f in clean["feedback"] if f["category"] == "value_signal"]
clean["metrics"] = [m for m in clean["metrics"] if m["id"] != "G1"]
check("only value signals, metrics on track → rule 6, continue", "第 6 条" in draft(clean))
only_defect = copy.deepcopy(clean)
only_defect["feedback"].append({"id": "FB-7", "created_at": "2026-12-01", "source": "user", "category": "defect",
                                "severity": "low", "description": "导出文件名里的日期格式不对。"})
check("only implementation defects → rule 5", "第 5 条" in draft(only_defect))
thin = copy.deepcopy(clean)
thin["window"]["to"] = "2026-11-25"
thin["usage"]["real_uses"] = 1
thin["usage"]["opportunities"] = 1
check("not enough data, window open → rule 7", "第 7 条" in draft(thin))

# --- new_project ------------------------------------------------------------------------------
with tempfile.TemporaryDirectory() as tmp:
    proj = Path(tmp) / "demo"
    run = lambda *a: subprocess.run([sys.executable, str(ROOT / "scripts/new_project.py"), *a],  # noqa: E731
                                    capture_output=True, text=True)
    r = run(str(proj), "--name", "演示", "--scale", "T2")
    check("new_project T2 exits 0", r.returncode == 0, r.stderr)
    for rel in ["AGENTS.md", "CLAUDE.md", "STATUS.md", "01-blueprint/BLUEPRINT.md", "02-build/RUN-PACKAGE.md",
                "02-build/BUILD-QUESTIONS.md", "03-evolve/DECISION-RULES.md", "03-evolve/ledger/LEDGER.md"]:
        check(f"new_project creates {rel}", (proj / rel).exists())
    check("project name filled in", "# AGENTS.md — 演示" in (proj / "AGENTS.md").read_text(encoding="utf-8"))
    rp = (proj / "02-build/RUN-PACKAGE.md").read_text(encoding="utf-8")
    check("links between templates point at project files", "](BUILD-QUESTIONS.md)" in rp and "](receipts/TEMPLATE.md)" in rp)
    (proj / "STATUS.md").write_text("mine", encoding="utf-8")
    r = run(str(proj))
    check("never overwrites existing files", (proj / "STATUS.md").read_text(encoding="utf-8") == "mine" and "left unchanged" in r.stdout)
    lite = Path(tmp) / "lite"
    run(str(lite), "--scale", "T1")
    check("T1 gets the lite blueprint and no run package",
          "轻量蓝图" in (lite / "01-blueprint/BLUEPRINT.md").read_text(encoding="utf-8") and not (lite / "02-build/RUN-PACKAGE.md").exists())
    check("no agent kit without --agent-kit", not (proj / ".claude/skills").exists())
    kit = Path(tmp) / "kit"
    r = run(str(kit), "--scale", "T1", "--agent-kit")
    check("new_project --agent-kit exits 0", r.returncode == 0, r.stderr)
    for rel in [".claude/skills/evoloop/SKILL.md", ".agents/skills/evoloop/SKILL.md",
                ".claude/skills/evoloop-builder/SKILL.md", ".agents/skills/evoloop-builder/references/invariants.md",
                ".agents/skills/evoloop/assets/continuation-package.md", ".workbuddy/skills/evoloop/SKILL.md",
                ".gemini/commands/evoloop.toml"]:
        check(f"--agent-kit installs {rel}", (kit / rel).exists())
    check("installed skill is an exact copy",
          (kit / ".claude/skills/evoloop/SKILL.md").read_bytes() == (ROOT / "skills/evoloop/SKILL.md").read_bytes())
    toml_text = (kit / ".gemini/commands/evoloop.toml").read_text(encoding="utf-8")
    check("gemini command points at the evoloop skill and STATUS.md", "evoloop/SKILL.md" in toml_text and "STATUS.md" in toml_text)
    try:
        import tomllib
        tomllib.loads(toml_text)
        check("gemini command is valid TOML", True)
    except ModuleNotFoundError:  # Python < 3.11
        pass
    except Exception as exc:  # noqa: BLE001
        check("gemini command is valid TOML", False, str(exc))
    (kit / ".claude/skills/evoloop/SKILL.md").write_text("mine", encoding="utf-8")
    run(str(kit), "--agent-kit")
    check("--agent-kit never overwrites an installed skill",
          (kit / ".claude/skills/evoloop/SKILL.md").read_text(encoding="utf-8") == "mine")
    r = run(str(ROOT / "inside"))
    check("refuses a folder inside the method repository", r.returncode == 2 and not (ROOT / "inside").exists())

# --- install_skills ---------------------------------------------------------------------------
with tempfile.TemporaryDirectory() as tmp:
    home = Path(tmp)
    inst = lambda *a: subprocess.run([sys.executable, str(ROOT / "scripts/install_skills.py"), "--home", str(home), *a],  # noqa: E731
                                     capture_output=True, text=True)
    for agent, rel in [("hermes", ".hermes/skills"), ("openclaw", ".openclaw/skills"), ("workbuddy", ".workbuddy/skills"),
                       ("agents", ".agents/skills"), ("claude", ".claude/skills")]:
        r = inst("--agent", agent)
        check(f"install_skills --agent {agent} exits 0", r.returncode == 0, r.stderr)
        for skill in ["evoloop", "evoloop-builder"]:
            check(f"install_skills --agent {agent} installs {skill}", (home / rel / skill / "SKILL.md").exists())
    check("installed guide skill is an exact copy",
          (home / ".hermes/skills/evoloop/SKILL.md").read_bytes() == (ROOT / "skills/evoloop/SKILL.md").read_bytes())
    (home / ".openclaw/skills/evoloop/SKILL.md").write_text("mine", encoding="utf-8")
    r = inst("--agent", "openclaw")
    check("install_skills never overwrites", (home / ".openclaw/skills/evoloop/SKILL.md").read_text(encoding="utf-8") == "mine"
          and "unchanged" in r.stdout)
    custom = home / "custom"
    inst("--agent", "muse", "--dest", str(custom))
    check("install_skills --dest is honoured", (custom / "evoloop/SKILL.md").exists())

# --- export_feedback (website feedback download → feedback export) ----------------------------
import export_feedback  # noqa: E402

SITE_DOWNLOAD = {  # synthetic, shaped like /api/admin/export
    "ok": True, "since": "2026-12-10", "exported": "2026-12-17", "example": True,
    "items": [
        {"id": 1, "day": "2026-12-11", "kind": "page", "page": "/docs/first-build", "rating": "up", "status": "new"},
        {"id": 2, "day": "2026-12-11", "kind": "page", "page": "/start", "rating": "down", "reason": "unclear", "body": "第二步看不懂", "status": "new"},
        {"id": 3, "day": "2026-12-12", "kind": "message", "type": "share", "body": "做出了番茄钟", "status": "approved"},
        {"id": 4, "day": "2026-12-12", "kind": "message", "type": "other", "body": "广告", "status": "spam"},
        {"id": 5, "day": "2026-12-13", "kind": "receipt", "status": "new",
         "data": json.dumps({"starter": "web-mini-app", "tool": "claude", "step": "5", "result": "built_tests_pass", "stuck": "none", "stops": "all"})},
        {"id": 6, "day": "2026-12-14", "kind": "receipt", "status": "new",
         "data": json.dumps({"tool": "chatgpt", "step": "3", "result": "gave_up", "stuck": "too_long", "stops": "none"})},
    ],
    "counters": [{"day": "2026-12-11", "name": "copy_prompt", "n": 12}, {"day": "2026-12-12", "name": "read:llms_full:claude", "n": 3}],
}
site = export_feedback.convert(SITE_DOWNLOAD)
state, errs = triage.validate(site)
check("site download → valid feedback export", state == "pass", "; ".join(errs))
ids = [f["id"] for f in site["feedback"]]
check("spam left out, helped-votes only counted", "FB-4" not in ids and "FB-1" not in ids and site["extensions"]["page_helped"] == 1, str(ids))
check("journey feedback = uses, prompt copies = opportunities", site["usage"]["real_uses"] == 2 and site["usage"]["opportunities"] == 12)
cats = {f["id"]: f["category"] for f in site["feedback"]}
check("routing: unclear→content, success→value_signal, too long→burden, AI did not stop→harness",
      cats.get("FB-2") == "content" and cats.get("FB-5") == "value_signal" and cats.get("FB-6") == "burden" and cats.get("FB-1000006") == "harness", str(cats))
check("site export drafts a triage", "建议" in draft(site))
check("unique feedback IDs", len(ids) == len(set(ids)))

print()
print(f"{'✗' if failures else '✓'} {len(failures)} failure(s)")
sys.exit(1 if failures else 0)
