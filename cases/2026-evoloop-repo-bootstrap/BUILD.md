# 🛠 Build｜构建与真实运行

## ★ 构建了什么
- `ENGINEERING.md`：工程体系操作版（三飞轮 + 价值工程层 + Kit + 案例协议概要）。
- `AGENTS.md`（及 `CLAUDE.md`、`GEMINI.md`、`.gemini/settings.json` 指针）。
- 三个 Agent Skills：`evoloop-builder`、`evoloop-case-writer`、`evoloop-case-reviewer`。
- 模板、案例 Schema、`scripts/validate.py`、`scripts/new_case.py`、GitHub 模板与 CI、治理与运营文档、方法论 evals。

## ★ 运行发生在哪里
| 维度 | 取值 | 说明 |
|---|---|---|
| 运行物状态 | trialed | 只在作者环境中自检 |
| 运行范围 | offline_replay | 校验器在本仓库文件与构造负例上运行 |
| 用户采用 | none | 尚无外部用户 |

## ★ 检查结果
| 检查 | 类型 | 状态 | 证据 |
|---|---|---|---|
| 全仓库校验通过 | rule | pass | EV1 |
| 校验器拒绝不诚实记录 | rule | pass | EV2 |
| Skill 规范（本地规则） | rule | pass | EV1 |
| 全新 Agent 按 Kit 工作 | real_effect | not_checked | — |
| 外部贡献者提交案例 | real_effect | not_checked | — |

## 安全与权限
- 研究资料中的第三方文章全文未进入仓库，仅以链接与转述引用。
- 以分支 + PR 交付，所有者审查后合并。
