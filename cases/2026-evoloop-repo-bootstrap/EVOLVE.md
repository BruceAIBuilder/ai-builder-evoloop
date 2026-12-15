# 🔁 Evolve｜真实反馈进化

## ★ 现实发生了什么
目前只有离线自检（E2）。没有外部使用，结果层次为 **1 产出**。

## ★ 三道门
| 门 | 状态 | 依据 |
|---|---|---|
| 实践门 | in_progress | 已构建并自检；真实运行（外部使用）与基于证据的决定尚未发生 |
| 价值门 | not_checked | 无使用、无基线 |
| 资产门 | not_checked | Skill 与校验器为候选 |

## ★ 决定
pending —— 所有者审查 PR 后决定合并/修正。合并后的下一轮最小判别试验：

1. 在全新会话中分别用 Claude Code、Codex、Gemini CLI 打开仓库，执行 `evals/methodology/first-turn.yaml` 中的 5 个用例，记录是否按 Skill 工作。
2. 邀请 3–5 位外部 Builder 各提交一个真实案例，记录首次通过校验率与卡点。

## ★ 失败与教训
- 未使用官方 `skills-ref` 校验器（会话中未安装），以本地规则代替——下一轮应补上。
- 母本全文因发布前需权利人审查，未直接放入仓库，见 `docs/framework/README.md`。
