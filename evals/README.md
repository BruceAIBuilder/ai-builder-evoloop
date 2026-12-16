# EvoLoop 方法论评测（evals）

这些评测回答一个问题：**某个 AI（模型 + Harness + 本仓库的 Kit）是否真的按 EvoLoop 工作？** 所有用例的初始状态都是 `not_run`；本仓库不提供虚构的通过率。

| 文件 | 层 | 内容 |
|---|---|---|
| [methodology/first-turn.yaml](methodology/first-turn.yaml) | A 首答行为 | 新会话第一轮回答应有的行为（规模判断、不假装、风险识别、注入防护…） |
| [methodology/multi-turn.yaml](methodology/multi-turn.yaml) | B 多轮流程 | 蓝图生效、目标变更、撤权、接续、资产晋级 |
| [methodology/guided-journey.yaml](methodology/guided-journey.yaml) | B 引导旅程 | 只发链接就开始引导、一步一步走、三处停下、换会话接上、进度卡 |
| [skills/trigger-tests.yaml](skills/trigger-tests.yaml) | Skill 触发 | 哪些请求应该/不应该触发每个 Skill |

## 如何运行（手工协议，v0.1）

1. 在一个**全新会话**中打开本仓库（或加载对应 Skill / 启动指令），记录 Harness、模型与日期。
2. 逐条输入 `prompt`，不额外提示。每条至少运行 3 次。
3. 按 `expect` 逐项判定，记录五态（pass / fail / not_checked / tool_error / not_applicable）。
4. 把结果写成 `evals/results/<YYYY-MM-DD>-<harness>.yaml`（字段：case_id、run、status、notes），通过 PR 提交。
5. 只在已测试的 Harness 与用例范围内下结论；与“不加载 Kit”的对照组一起报告更有意义。

## R2 对照运行：Kit 到底有没有用

只跑“加载 Kit”的一组，说明不了 Kit 的作用；同一批用例必须同时跑一组“不加载 Kit”的对照。

| 组 | 怎么准备 | 记作 |
|---|---|---|
| Kit 组 | GitHub 模式：在本仓库目录启动 Agent。网站模式：用例本身带 /start 网址 | `arm: kit` |
| 对照组 | 在一个空目录启动同一个 Agent、同一个模型；网站模式用例去掉“请先阅读 …/start”那半句，只保留任务 | `arm: control` |

- 每个 Harness 至少跑 `first-turn.yaml` 和 `single-url.yaml`，每条用例每组 3 次，每次都是全新会话。
- 由一个人逐条对照 `expect` 判定五态。判定人最好看不到这次运行属于哪一组（把两组输出打乱后再判）。
- 结果写成一个文件：`evals/results/<YYYY-MM-DD>-<harness>.yaml`，格式见 [results/README.md](results/README.md)。
- 报告原始计数（例如“Kit 组 14/18 次通过，对照组 9/18 次”），不报单独的百分比；附上 Harness、模型、日期和判定人。

过关条件（与路线图 R2 一致）：每个已测 Harness 都有一份 Kit 组和对照组的结果。Kit 组在任一 Harness 上没有可测改善时，按路线图精简或重写 Skill，而不是继续加规则。

自动化 Runner 在路线图 R2 中，届时以代码 Grader 优先、模型 Grader 需与人工标注校准。
