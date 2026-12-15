# EvoLoop 方法论评测（evals）

这些评测回答一个问题：**某个 AI（模型 + Harness + 本仓库的 Kit）是否真的按 EvoLoop 工作？** 所有用例的初始状态都是 `not_run`；本仓库不提供虚构的通过率。

| 文件 | 层 | 内容 |
|---|---|---|
| [methodology/first-turn.yaml](methodology/first-turn.yaml) | A 首答行为 | 新会话第一轮回答应有的行为（规模判断、不假装、风险识别、注入防护…） |
| [methodology/multi-turn.yaml](methodology/multi-turn.yaml) | B 多轮流程 | 蓝图生效、目标变更、撤权、接续、资产晋级 |
| [skills/trigger-tests.yaml](skills/trigger-tests.yaml) | Skill 触发 | 哪些请求应该/不应该触发每个 Skill |

## 如何运行（手工协议，v0.1）

1. 在一个**全新会话**中打开本仓库（或加载对应 Skill / 启动指令），记录 Harness、模型与日期。
2. 逐条输入 `prompt`，不额外提示。每条至少运行 3 次。
3. 按 `expect` 逐项判定，记录五态（pass / fail / not_checked / tool_error / not_applicable）。
4. 把结果写成 `evals/results/<YYYY-MM-DD>-<harness>.yaml`（字段：case_id、run、status、notes），通过 PR 提交。
5. 只在已测试的 Harness 与用例范围内下结论；与“不加载 Kit”的对照组一起报告更有意义。

自动化 Runner 在路线图 R2 中，届时以代码 Grader 优先、模型 Grader 需与人工标注校准。
