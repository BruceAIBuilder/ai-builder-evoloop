#!/usr/bin/env python3
"""Turn a website feedback download (aibuilderx.org/admin → 概览与导出) into a feedback export
(schemas/feedback-export.schema.json) that scripts/triage.py reads.

The site itself is the project: journey feedback counts as uses, home-page prompt copies are the
opportunities (the denominator), and every message, "this page did not help" and journey feedback
item becomes one feedback entry routed to a triage category. Nothing is invented: page "helped"
votes are only counted, spam and hidden items are left out.

Usage:
  python scripts/export_feedback.py aibuilderx-feedback-2026-12-10.json [-o feedback.json]

Keep both files out of this public repository: they contain what visitors wrote.
Exit codes: 0 ok · 2 the input is not a site feedback download.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

PROJECT = "aibuilderx.org"
SITE_VERSION = "site-v0.1"

PAGE_REASON = {  # reason -> (category, element)
    "unclear": ("content", None),
    "broken_steps": ("defect", None),
    "ai_off_track": ("harness", "harness"),
    "missing": ("new_need", None),
}
MESSAGE_TYPE = {"suggestion": "new_need", "question": "content", "share": "value_signal", "other": "other"}
JOURNEY_STUCK = {  # sticking point -> (category, element)
    "unclear": ("content", None),
    "ai_off_track": ("harness", "harness"),
    "tool_limit": ("harness", "environment"),
    "no_idea": ("blueprint_gap", None),
    "too_long": ("burden", None),
    "other": ("other", None),
}
LABEL = {
    "result": {"built_tests_pass": "做出来了，自带测试通过", "built_tests_fail": "做出来了，测试没过",
               "not_built": "没做出来", "gave_up": "中途放弃"},
    "stops": {"all": "AI 三处都停了", "some": "AI 只停了一部分", "none": "AI 没有停", "unsure": "不确定 AI 是否停下"},
    "reason": {"unclear": "看不懂", "broken_steps": "步骤走不通", "ai_off_track": "AI 没按说的做", "missing": "缺内容"},
}
SKIP_STATUS = {"spam", "hidden"}


def entry(item: dict, n: int, category: str, severity: str, description: str, element: str | None = None) -> dict:
    out = {
        # FB-<site id>; a second entry from the same item gets FB-<1000000 + site id>
        "id": f"FB-{item['id'] + 1000000 * n}",
        "created_at": item["day"],
        "source": "user",
        "category": category,
        "severity": severity,
        "description": description[:2000],
    }
    if element:
        out["element"] = element
    return out


def convert(download: dict) -> dict:
    items = [i for i in download.get("items", []) if i.get("status") not in SKIP_STATUS]
    counters = download.get("counters", [])
    days = sorted({i["day"] for i in items} | {c["day"] for c in counters})
    since = download.get("since") if str(download.get("since", "")).count("-") == 2 and download.get("since") != "0000-00-00" else None

    feedback, journeys, page_up, page_down = [], 0, 0, 0
    for it in items:
        where = f"（{it['page']}）" if it.get("page") else ""
        note = (it.get("body") or "").strip()
        if it["kind"] == "page":
            if it.get("rating") == "up":
                page_up += 1
                continue
            page_down += 1
            category, element = PAGE_REASON.get(it.get("reason") or "", ("other", None))
            text = f"页面没帮上忙{where}：{LABEL['reason'].get(it.get('reason') or '', '未选原因')}"
            feedback.append(entry(it, 0, category, "low", text + (f"。补充：{note}" if note else ""), element))
        elif it["kind"] == "message":
            text = f"留言{where}：{note}" if note else f"留言{where}（无内容）"
            feedback.append(entry(it, 0, MESSAGE_TYPE.get(it.get("type") or "", "other"), "low", text))
        elif it["kind"] == "receipt":  # journey feedback
            journeys += 1
            data = json.loads(it.get("data") or "{}")
            result = data.get("result", "")
            stuck = data.get("stuck", "none")
            facts = "；".join(f"{k}={v}" for k, v in data.items())
            summary = f"旅程反馈：{LABEL['result'].get(result, result)}；{LABEL['stops'].get(data.get('stops', ''), '未说明 AI 是否停下')}"
            if result == "built_tests_pass" and stuck in ("none", ""):
                feedback.append(entry(it, 0, "value_signal", "low", f"{summary}（{facts}）" + (f"。补充：{note}" if note else "")))
            else:
                category, element = JOURNEY_STUCK.get(stuck, ("defect", None))
                severity = "medium" if result in ("not_built", "gave_up") else "low"
                feedback.append(entry(it, 0, category, severity, f"{summary}；卡点={stuck}（{facts}）" + (f"。补充：{note}" if note else ""), element))
            if data.get("stops") == "none":
                feedback.append(entry(it, 1, "harness", "medium", f"旅程反馈：AI 没有在三处停下等用户（{facts}）", "harness"))

    copies = sum(c["n"] for c in counters if c.get("name") == "copy_prompt")
    reads = {}
    for c in counters:
        if str(c.get("name", "")).startswith("read:"):
            reads[c["name"]] = reads.get(c["name"], 0) + c["n"]

    exported = download.get("exported") or (days[-1] if days else "1970-01-01")
    return {
        "export_version": "0.1",
        "exported_at": exported,
        "project": PROJECT,
        "blueprint_version": SITE_VERSION,
        "example": bool(download.get("example", False)),
        "window": {"from": since or (days[0] if days else exported), "to": exported},
        "feedback": feedback,
        "usage": {
            "real_uses": journeys,
            "opportunities": copies or None,
            "synthetic_uses": 0,
        },
        "extensions": {
            "page_helped": page_up,
            "page_not_helped": page_down,
            "agent_reads": reads,
            "note": "real_uses = journey feedback received; opportunities = home-page prompt copies. Both are self-selected signals, not outcome evidence.",
        },
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("download", type=Path, help="JSON downloaded from /admin → 概览与导出")
    ap.add_argument("-o", "--output", type=Path, help="write here instead of stdout")
    args = ap.parse_args(argv)
    try:
        download = json.loads(args.download.read_text(encoding="utf-8"))
        if not isinstance(download.get("items"), list):
            raise ValueError("no items list")
    except (OSError, ValueError) as err:
        print(f"export_feedback: {args.download} is not a site feedback download ({err})", file=sys.stderr)
        return 2
    text = json.dumps(convert(download), ensure_ascii=False, indent=2) + "\n"
    if args.output:
        args.output.write_text(text, encoding="utf-8")
        print(f"wrote {args.output}")
    else:
        sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
