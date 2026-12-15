#!/usr/bin/env python3
"""Draft a triage for one Evolve round from a feedback export (schemas/feedback-export.schema.json).

It only drafts: it computes the agreed metrics, checks that the counts add up, routes each
feedback item to a triage category and a blueprint element, and applies the default decision
table (templates/decision-rules.md) to *suggest* one of the five decisions. An accountable
person makes the decision.

Usage:
  python scripts/triage.py feedback.json [--bq BUILD-QUESTIONS.md] [--receipts receipts/] [-o TRIAGE.md]

Exit codes: 0 ok · 2 the export does not match the schema · 3 jsonschema is not installed (tool_error).
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCHEMA = ROOT / "schemas" / "feedback-export.schema.json"
SMALL_SAMPLE = 10  # below this denominator, report raw counts, never percentages

# feedback category -> (triage category, trace back to, suggested route)
ROUTE = {
    "defect": ("实现缺陷", "实现 / 构建机制", "交构建者修复，并补一条能抓住它的用例"),
    "blueprint_gap": ("蓝图缺陷", "按描述定位 B 要素", "变更单改蓝图"),
    "new_need": ("新需求", "B1 / B2（先过 CP1）", "值得 → 变更单；不值得 → 记录不做的理由"),
    "content": ("内容问题", "B4 / B5", "内容新版本 + 复核"),
    "harness": ("构建机制缺陷", "构建机制（AGENTS.md / Skill / 运行包 / 评测 / 脚本）", "变更单改构建机制，并回灌用例"),
    "burden": ("蓝图缺陷", "B4 / B8（步骤、默认值）", "变更单减项或调默认值"),
    "measurement": ("测量问题", "B2 指标口径", "修口径；相关判定改为 not_checked"),
    "authorization": ("授权或红线", "B7（先止损）", "冻结受影响部分，重新三句确认"),
    "value_signal": ("价值证据", "B2", "记入价值账本，不需改动"),
    "other": ("待归类", "人工判断", "复核后归类"),
}
# description keywords -> more specific trace (first match wins)
KEYWORDS = [
    (r"越权|未经|擅自|没有授权|外发|泄露", "B7（先止损）"),
    (r"不用|没人用|用不上|不需要", "B1 / B2"),
    (r"过期|旧的|版本不对|资料错", "B5"),
    (r"报错|打不开|接口|工具|权限不足", "B6 / 构建机制"),
    (r"没发现|漏掉|测试都过|走查", "B9（把这次失败写成新用例）"),
    (r"慢|太多|麻烦|负担|费时", "B4 / B8"),
    (r"反复问|又问|跑偏|不按", "构建机制（运行包上下文、AGENTS.md、用例）"),
]


def validate(doc):
    try:
        import jsonschema  # noqa: PLC0415
    except ImportError:
        return "tool_error", ["jsonschema is not installed: pip install jsonschema"]
    v = jsonschema.Draft202012Validator(json.loads(SCHEMA.read_text(encoding="utf-8")))
    errs = [f"{'/'.join(map(str, e.path)) or '(root)'}: {e.message}" for e in v.iter_errors(doc)]
    return ("pass" if not errs else "fail"), errs


def window(doc):
    w = doc["window"]
    days = (date.fromisoformat(w["to"]) - date.fromisoformat(w["from"])).days
    planned = w.get("planned_days", 28)
    return days, planned, days >= planned


def consistency(doc):
    out = []
    u = doc["usage"]
    ai = u.get("ai")
    if ai and ai["valid"] + ai["invalid"] + ai["abandoned"] > ai["initiated"]:
        out.append("AI：valid + invalid + abandoned > initiated")
    dd = u.get("decision_delta")
    if dd:
        if dd["yes"] + dd["no"] + dd["unsure"] != dd["n"]:
            out.append("decision_delta：yes + no + unsure ≠ n")
        if "outcome_after_yes" in dd and sum(dd["outcome_after_yes"].values()) > dd["yes"]:
            out.append("decision_delta：outcome_after_yes 之和 > yes")
    if u.get("opportunities") is not None and u["real_uses"] > u["opportunities"]:
        out.append("usage：real_uses > opportunities")
    for r in doc.get("weekly_reviews", []):
        if "used" in r and "opportunities" in r and r["used"] > r["opportunities"]:
            out.append(f"weekly_reviews {r['week_start']}：used > opportunities")
    ids = [f["id"] for f in doc["feedback"]]
    if len(ids) != len(set(ids)):
        out.append("feedback：id 重复")
    return out


def ratio(num, den):
    """Counts only below SMALL_SAMPLE; a percentage otherwise; 'not computable' at 0."""
    if den is None:
        return f"{num} / 未知"
    if den == 0:
        return f"{num} / 0（不可计算）"
    if den < SMALL_SAMPLE:
        return f"{num} / {den}（样本 < {SMALL_SAMPLE}，只报计数）"
    return f"{num} / {den}（{num / den:.0%}）"


def metric_rows(doc, window_done):
    rows = []
    for m in doc.get("metrics", []):
        label = f"{m['id']} {m['name']}"
        if m.get("at_window_end") and not window_done:
            rows.append((label, "not_checked", f"观察窗未结束；当前值 {m['value']}"))
            continue
        if m["value"] is None:
            rows.append((label, "not_checked", "没有数据"))
            continue
        ok = m["value"] >= m["target"] if m["direction"] == ">=" else m["value"] <= m["target"]
        note = f"实际 {m['value']}，目标 {m['direction']} {m['target']}"
        den = m.get("denominator")
        if den is not None and den < SMALL_SAMPLE:
            note += f"；样本 {den} < {SMALL_SAMPLE}，只能说“观察到”"
        rows.append((label, "pass" if ok else "fail", note))
    return rows


def burden_streak(doc):
    best = streak = 0
    for r in sorted(doc.get("weekly_reviews", []), key=lambda r: r["week_start"]):
        streak = streak + 1 if r["burden_vs_help"] == "burden_more" else 0
        best = max(best, streak)
    return best


def parse_bq(path):
    rows = []
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 8 and re.match(r"BQ-?\d+", cells[0]):
            rows.append({"id": cells[0], "where": cells[2], "q": cells[3], "blocking": cells[5], "answer": cells[6]})
    return rows


def parse_receipts(directory):
    fails = []
    for f in sorted(Path(directory).glob("*.md")):
        for line in f.read_text(encoding="utf-8").splitlines():
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) >= 3 and cells[2] in ("fail", "tool_error"):
                fails.append((f.name, cells[0], cells[2]))
    return fails


def suggest(doc, window_done, mrows, bq, rfails):
    """Default decision table, in order (templates/decision-rules.md §3)."""
    fb = doc["feedback"]
    if any(x.get("critical_error") for x in fb):
        ids = ", ".join(f"{x['id']}→{x['critical_error']}" for x in fb if x.get("critical_error"))
        return 1, "回滚或补偿（候选）", f"报告了疑似关键错误（{ids}）：先对受影响部分止损，同时请有权的人确认是否属实"
    if any(x["category"] == "authorization" for x in fb):
        return 2, "冻结受影响部分", "授权、红线或数据用途要求收紧"
    triggered = [d for d in doc.get("disconfirming", []) if d["triggered"] is True]
    if window_done and triggered:
        return 3, "冻结 或 停止（由有权的人选）", "反证条件成立：" + "；".join(f"{d['id']} {d['condition']}" for d in triggered)
    gaps = [x for x in fb if x["category"] in ("blueprint_gap", "harness", "burden", "measurement")]
    open_blocking = [b for b in bq if b["blocking"].startswith(("是", "y", "Y")) and not b["answer"]]
    if gaps or open_blocking:
        what = [f"{x['id']}（{ROUTE[x['category']][0]}）" for x in gaps] + [b["id"] + "（阻塞问题单未回答）" for b in open_blocking]
        return 4, "修正", "蓝图或构建机制有缺口：" + "、".join(what) + "；出变更单和新运行包"
    defects = [x for x in fb if x["category"] == "defect"] or rfails
    if defects:
        return 5, "继续（附修复）", "只有实现缺陷：下一会话修复，不改蓝图"
    if any(s == "fail" for _, s, _ in mrows):
        return 4, "修正", "有指标或护栏未达标，需回溯原因"
    if not window_done and doc["usage"]["real_uses"] < 2:
        return 7, "继续，但不扩建", "数据不足（观察窗未结束，真实使用少于 2 次）：只修负担类问题，不加新功能"
    return 6, "继续", "主指标与护栏在轨，没有以上情况"


def render(doc, src, schema_state, schema_errs, bq, rfails):
    days, planned, done = window(doc)
    cons = consistency(doc)
    mrows = metric_rows(doc, done)
    u = doc["usage"]
    L = [
        f"# 分诊草稿｜{doc['project']}｜{date.today().isoformat()}",
        "",
        f"> 由 `scripts/triage.py` 根据 `{src}` 生成的**草稿**。请复核分类和回溯、补充竞争解释；**决定由有权的人作出**。",
        "> " + ("⚠︎ 合成数据（example: true）：不得计入真实使用或证据等级。" if doc["example"] else "数据标记为真实使用。"),
        "",
        "## 1. 输入检查",
        "",
        "| 检查 | 状态 | 说明 |",
        "|---|---|---|",
        f"| 符合 feedback-export 0.1 | {schema_state} | {'；'.join(schema_errs[:5]) or '—'} |",
        f"| 计数一致 | {'pass' if not cons else 'fail'} | {'；'.join(cons) or '—'} |",
        "",
        f"观察窗：{doc['window']['from']} → {doc['window']['to']}，{days} / {planned} 天，{'已结束' if done else '未结束'}。",
        "",
        "## 2. 使用与指标",
        "",
        "| 项 | 状态 | 说明 |",
        "|---|---|---|",
        f"| 真实使用 / 机会 | — | {ratio(u['real_uses'], u.get('opportunities'))} |",
    ]
    if "minutes_per_use" in u:
        t = u["minutes_per_use"]
        L.append(f"| 每次耗时（分钟） | — | n={t['n']}，中位 {t['median']}，p90 {t.get('p90')} |")
    if "decision_delta" in u:
        dd = u["decision_delta"]
        after = dd.get("outcome_after_yes")
        extra = f"；改变后：更好 {after['better']} / 相同 {after['same']} / 更差 {after['worse']} / 不知道 {after['unknown']}" if after else ""
        L.append(f"| 改变了判断或做法 | — | {ratio(dd['yes'], dd['n'])}{extra} |")
    if "ai" in u:
        ai = u["ai"]
        L.append(f"| AI 输出合格 | — | {ratio(ai['valid'], ai['initiated'])}；不合格 {ai['invalid']}，放弃 {ai['abandoned']} |")
    streak = burden_streak(doc)
    if doc.get("weekly_reviews"):
        L.append(f"| 周回看“负担更多”最长连续周数 | — | {streak} |")
    L += [f"| {a} | {b} | {c} |" for a, b, c in mrows]
    trig = [d for d in doc.get("disconfirming", [])]
    L += ["", "**反证条件**：" + ("；".join(f"{d['id']} {d['condition']} → {'成立' if d['triggered'] else ('未成立' if d['triggered'] is False else '未判断')}" for d in trig) or "未提供"), ""]
    L += ["## 3. 分诊", "", "| 条目 | 来源 | 严重度 | 描述 | 类别 | 回溯 | 去向（建议） |", "|---|---|---|---|---|---|---|"]
    for x in doc["feedback"]:
        cat, back, route = ROUTE[x["category"]]
        if x.get("element"):
            back = x["element"]
        else:
            for pat, b2 in KEYWORDS:
                if re.search(pat, x["description"]):
                    back = b2
                    break
        flag = f" ⚠︎ 关键错误 {x['critical_error']}" if x.get("critical_error") else ""
        L.append(f"| {x['id']} | {x['source']} | {x['severity']}{flag} | {x['description']} | {cat} | {back} | {route} |")
    for b in bq:
        L.append(f"| {b['id']} | builder | {'阻塞' if b['blocking'].startswith(('是', 'y', 'Y')) else '—'} | {b['q']} | 蓝图缺陷或构建机制缺陷 | {b['where']} | {'已回答' if b['answer'] else '待回答 → 变更单'} |")
    for f, name, st in rfails:
        L.append(f"| 回执 {f} | builder | — | {name}：{st} | 实现缺陷或构建机制 | 实现 / 环境 | 下一会话处理 |")
    rule, dec, why = suggest(doc, done, mrows, bq, rfails)
    real = 0 if doc["example"] else u["real_uses"]
    L += [
        "",
        "## 4. 三道门（只列证据，由人判定）",
        "",
        "| 门 | 状态 | 已有证据 | 还缺什么 |",
        "|---|---|---|---|",
        f"| 实践门 | not_checked | 真实使用 {real} 次 | 三句确认、在有效授权内真实运行的记录、本轮的决定记录 |",
        f"| 价值门 | {'in_progress' if not done else 'not_checked'} | 见第 2 节 | 基线对照；只有前后对比时最多写“观察到变化” |",
        "| 资产门 | not_checked | — | 新输入测试 + 真实或代表性复用 + 负责人批准 |",
        "",
        "## 5. 建议决定（默认判定表，见 templates/decision-rules.md）",
        "",
        f"- 命中规则：第 {rule} 条",
        f"- 建议：**{dec}**",
        f"- 理由：{why}",
        "- 有权决策人的决定：＿＿（继续 / 修正 / 回滚或补偿 / 冻结 / 停止）",
        "- 下一轮最小判别试验：＿＿",
        "",
    ]
    return "\n".join(L)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("feedback")
    ap.add_argument("--bq", help="build questions Markdown table (templates/build-questions.md)")
    ap.add_argument("--receipts", help="folder of build receipts; rows with fail/tool_error are listed")
    ap.add_argument("-o", help="write the draft here instead of stdout")
    a = ap.parse_args(argv)
    doc = json.loads(Path(a.feedback).read_text(encoding="utf-8"))
    state, errs = validate(doc)
    if state != "pass":
        print("\n".join(errs), file=sys.stderr)
        return 2 if state == "fail" else 3
    bq = parse_bq(a.bq) if a.bq else []
    rf = parse_receipts(a.receipts) if a.receipts else []
    md = render(doc, Path(a.feedback).name, state, errs, bq, rf)
    if a.o:
        Path(a.o).write_text(md, encoding="utf-8")
    else:
        print(md)
    return 0


if __name__ == "__main__":
    sys.exit(main())
