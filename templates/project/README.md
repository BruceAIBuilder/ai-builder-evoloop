# <project>

按 [AI Builder 三飞轮](https://aibuilderx.org/start) 组织的项目：Blueprint 共绘图纸 → Build AI 构建 → Evolve 反馈进化。

| 目录 | 飞轮 | 放什么 |
|---|---|---|
| `01-blueprint/` | ① Blueprint | 蓝图（含验收契约和三句确认）、价值假设卡 |
| `02-build/` | ② Build | 运行包（给构建者的工作单）、构建问题单、构建回执；规格、评测和代码按运行包的约定放 |
| `03-evolve/` | ③ Evolve | 分诊与决定规则、`inbox/`（每轮的反馈与回执）、`ledger/`（决定和变更单，只追加）、模板 |

## 一轮怎么转

1. 填写 `01-blueprint/BLUEPRINT.md`，在文末完成三句确认。
2. 填写 `02-build/RUN-PACKAGE.md`，然后在本目录启动 coding agent：“先读 AGENTS.md 和 STATUS.md，按运行包开始。”
3. 构建者每个会话结束写一份回执到 `02-build/receipts/`。
4. 真实使用一段时间后，把反馈导出（格式见 [feedback-export Schema](https://github.com/BruceAIBuilder/ai-builder-evoloop/blob/main/schemas/feedback-export.schema.json)）放进 `03-evolve/inbox/<日期>/`，用 `triage.py` 生成分诊草稿，按 `03-evolve/DECISION-RULES.md` 做决定，记入 `03-evolve/ledger/DECISIONS.md`。
5. 决定落成变更单（改蓝图或改构建机制），写接续包，更新 `STATUS.md`，进入下一轮。

完整做法见[项目运营手册](https://aibuilderx.org/docs/project-operations)。
