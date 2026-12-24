# 术语、编号与状态词表

> 三飞轮用到的编号和状态词比较多，这里集中说明每套词的含义、适用范围和相互关系，避免混用。定义以[工程体系](../ENGINEERING.md)为准；本页只做索引，不新增定义。

## 1. 框架编号

| 编号 | 含义 | 出处 |
|---|---|---|
| TASK-T0…T3 | 任务规模：T0 直达、T1 首次构建、T2 标准构建、T3 持续系统 | [治理与安全 §1](governance-and-safety.md) |
| 风险 低 / 中 / 高 / 暂停升级 / 拒绝 | 与规模独立判断的另一个轴 | 同上 |
| CP1 / CP2 | 准入检查点：值得用 AI 构建吗 / 准备好构建了吗 | 工程体系 §2.3 |
| B1…B9 | 蓝图九要素（意图层、上下文层、能力与边界层、执行与验证层） | 工程体系 §2.4 |
| S0…S3 | 结构阶梯：单次调用、工作流、单 Agent 有界循环、多 Agent | 工程体系 §3.2 |
| RUN-L0…L4 | 运行级别：观察整理、分析建议、准备待确认、边界内执行、持续代理。描述工作方式，不是权限令牌 | 治理与安全 §2 |
| E0…E5 | 证据等级，逐条主张评价 | 工程体系 §4.3 |
| EL-INV-01…12 | 工程不变量 | 治理与安全 |

**和项目自己的编号撞名时**（例如项目也把切片叫 S0、S1），在项目文档里给框架编号加前缀书写，如 `EL-S2`、`EL-E3`，把不带前缀的名字留给项目。是否把前缀定为正式写法，见提案 [2026-practice-feedback-r1](../proposals/2026-practice-feedback-r1.md)。

## 2. 状态词：四套，各管一件事

| 词表 | 取值 | 用在哪里 | 不要用在哪里 |
|---|---|---|---|
| **检查五态** | `pass` 通过 · `fail` 不通过 · `not_checked` 未检查 · `tool_error` 工具故障 · `not_applicable` 不适用 | 每一项检查：测试、评测、走查、质量测试、指标是否达标 | 三道门、进度 |
| **三道门状态** | `pass` · `fail` · `not_checked` · `in_progress`（观察窗或证据收集还在进行） | 实践门、价值门、资产门 | 单项检查 |
| **进度** | `in_progress` · `completed` · `stopped` · `blocked` · `unknown` | 一次运行、一个会话、一轮工作的进度 | 检查结果 |
| **阶段（分开记录）** | 运行物：`built` / `trialed` / `real_use` / `reusable`；运行范围：`none` / `offline_replay` / `live_shadow` / `real_business`；采用：`none` / `pilot` / `formal` | 运行记录、回执、案例 | — |

规则：`not_checked`、`tool_error` 都不是 `pass`；进度的 `completed` 也不是 `pass`；`in_progress` 只用于门和进度，不用于单项检查。门的 `in_progress` 只在观察窗或证据收集还在进行时使用；观察窗已经结束、证据仍不够判断时写 `not_checked`，证据显示不满足条件时写 `fail`。

## 3. 同一概念的不同说法

| 标准说法 | 也会看到 |
|---|---|
| 三句确认：真实目标 · 绝对不做的事 · 什么结果说明我们错了 | 目标 / 绝对不做 / 错误信号；goal · never do · what proves us wrong |
| 五种决定：继续 · 修正 · 回滚或补偿 · 冻结 · 停止 | “回滚”是“回滚或补偿”的简写；continue · revise · rollback-or-compensate · freeze · stop |
| 构建机制 | Harness（运行环境）；在 Evolve 中指 `AGENTS.md`、Skill、运行包、评测集、脚本、模板 |
| 运行包 | Run Package：蓝图“编译”成的工作单 |
| 接续包 | Continuation Package：多轮交接用，不携带授权 |
| 元环 | Evolve 中把决定落实为修改蓝图或构建机制的那一环 |

## 4. 项目里常用的编号（建议写法）

| 编号 | 含义 | 模板 |
|---|---|---|
| FB-n | 一条反馈 | [feedback-export Schema](../schemas/feedback-export.schema.json) |
| BQ-n | 一条构建问题 | [构建问题单](../templates/build-questions.md) |
| CR-n | 一张变更单 | [变更单](../templates/change-request.md) |
| H01… | 待验假设（B3） | [完整蓝图](../templates/blueprint-full.md) |
| M / G / D | 主指标 / 护栏 / 反证条件（B2） | 同上 |
