---
title: AI Builder EvoLoop · AI 三飞轮工程体系
subtitle: Operational Edition — 可交给 AI 直接执行、可提交案例、可持续进化的开放工程体系
version: v1.3-candidate (Operational Edition)
base: AI Builder EvoLoop Engineering Framework v1.0 Candidate（工程母本，见 docs/framework/）
status: candidate — 待权利人审查与实践验证
date: 2026-12-24
language: zh-CN
---

# AI 三飞轮工程体系（EvoLoop System）

**Blueprint · Build · Evolve — Build Intelligence. Create Value. Evolve Yourself.**

> 让人的意图与专业判断成为可执行、可验证的图纸；让 AI 在明确边界内构建并真实运行；让真实世界的反馈修正图纸、改进系统、提升人的驾驭力。经过验证的能力进入下一轮，形成复利。

本文是 EvoLoop 的**操作版（Operational Edition）**：在工程母本 v1.0 Candidate 的定义、九要素、任务规模、运行级别、三道门与五种决定**保持不变**的前提下，补充三件事：

1. **厂商最佳实践对齐**：把 Anthropic、OpenAI、Nous Research（Hermes Agent）、Google 的公开工程实践落到三飞轮的具体环节（详见 [docs/vendor-best-practices.md](docs/vendor-best-practices.md)）。
2. **可移植的 AI 执行套件（EvoLoop Kit）**：`AGENTS.md` + Agent Skills + 模板 + Schema + 校验脚本，任何主流 coding agent / 通用 agent 打开本仓库即可按体系构建。
3. **开放案例协议（Case Protocol）**：任何人都可以按三飞轮模板提交最佳实践案例，并由机器校验 + 人工评审给出证据等级，让三飞轮成为人人可构建、可验证的 **AI Value Engineering**。

> 状态声明：本文为候选规范。它是工程设计，不是已被独立验证的方法、软件或行业标准。外部厂商资料只作为工程启发与竞争证据，不证明本体系有效。

---

## 目录

0. [一页纸总览](#0)
1. [设计原理：为什么是三飞轮](#1)
2. [第一飞轮 Blueprint：共绘图纸](#2)
3. [第二飞轮 Build：AI 构建与真实运行](#3)
4. [第三飞轮 Evolve：真实反馈进化](#4)
5. [AI Value Engineering：价值工程层](#5)
6. [治理、安全与不变量](#6)
7. [EvoLoop Kit：把体系交给 AI 直接执行](#7)
8. [开放案例协议（概要）](#8)
9. [采用路径：个人 → 团队 → 组织 → 生态](#9)
10. [本仓库如何用 EvoLoop 进化自身](#10)
11. [版本、证据边界与参考资料](#11)

---

<a id="0"></a>
## 0. 一页纸总览

### 0.1 一句话

**EvoLoop = 用三个相互咬合的飞轮，把“真实问题 + 人的判断”转化为“可运行的智能能力 + 可证明的真实价值 + 更强的人”，并把经过验证的部分沉淀为可复用资产。**

### 0.2 三飞轮、三接口、一条证据脊柱

| 飞轮 | 核心问题 | 必须交付的产物 | 对下一个飞轮的接口 |
|---|---|---|---|
| **Blueprint 共绘图纸** | 做什么、为什么、做到什么算对、什么不能碰？ | 有效蓝图（B1–B9 按规模裁剪）+ 验收契约 + 三句确认 | **蓝图 → 运行包（Run Package）** |
| **Build 构建与真实运行** | 在什么 Harness 里、以最简结构、有界地把它做出来并真实跑起来？ | 运行物 + 运行记录（Trace）+ 检查结果（五态） | **运行 → 可核验证据（Evidence）** |
| **Evolve 真实反馈进化** | 现实发生了什么改变？值不值？下一轮怎么变？什么能复用？人学到了什么？ | 反馈证据 + 决定（五选一）+ 接续包 + 资产晋级记录 | **反馈 → 决定与接续包 → 回到 Blueprint** |

**证据脊柱（Evidence Spine）**：B2（成功标准）与 B9（检验与反馈钩子）在构建前定义；Build 产生的 Trace 与检查结果成为证据；Evolve 依据证据作决定。任何一个环节断裂（有图纸没运行、有运行没证据、有反馈没决定），飞轮就停转。

### 0.3 体系总图

```mermaid
flowchart LR
    subgraph H[人：意图 · 判断 · 授权 · 责任]
      I[真实问题 / 创造意图]
    end
    subgraph BP[① Blueprint 共绘图纸]
      Q[准入两检查点] --> B9E[B1–B9 + 验收契约]
      B9E --> C3[三句确认]
    end
    subgraph BD[② Build 构建与真实运行]
      RP[运行包] --> HN[Harness: 上下文·工具·Skill·权限·循环]
      HN --> EV[Eval / Trace / 回读]
      EV -->|内环: 爬坡| HN
    end
    subgraph EVO[③ Evolve 真实反馈进化]
      FB[现实反馈 · 基线对照] --> DEC{五种决定}
      DEC --> CP[接续包]
      DEC --> AS[资产晋级]
      FB --> HG[人的成长证据]
    end
    I --> Q
    C3 --> RP
    EV -->|运行证据| FB
    HN -. 发现知识/约束缺口 .-> B9E
    CP -->|外环| Q
    AS --> HN
    AS --> R[(开放案例与资产库)]
    R --> Q
```

### 0.4 三个独立目标（不得互相抵消）

| 目标 | 真正的证据 | 不足以证明的替代指标 |
|---|---|---|
| Build Intelligence | 能力可运行、正确、有界、可检查、可接管 | Agent 数量、提示词长度、代码量、模型名 |
| Create Value | 受益者真实使用 + 可归因的净改善 | Demo、点赞、调用次数、汇报材料 |
| Evolve Yourself | 能独立理解、判断、接管、迁移并修正 | 使用时长、笔记数量、自评顿悟 |

任何一个目标的成功都不能抵消严重的安全、隐私、授权、诚信或合法权利问题。

### 0.5 适用与不适用

- **适用**：个人工作/学习/创作中的 AI 构建；团队流程改进；企业 Use Case；FDE 客户交付；开源能力资产。复杂且重要的一次性工作也适用。
- **不必用**：清楚、低风险、一次性的问题（TASK-T0）——直接完成即可，不强制蓝图。
- **不能用来**：在没有授权、没有责任人、没有停止机制的情况下让 AI 执行高后果动作；或用 AI 自评替代现实证据。

---

<a id="1"></a>
## 1. 设计原理：为什么是三飞轮

### 1.1 业界实践正在收敛到同一个结构

四家机构从不同出发点发布的工程实践，在结构上惊人地一致：**先定义意图与验收 → 在受控环境中构建并用评测爬坡 → 用真实世界反馈驱动下一轮**。EvoLoop 把这个结构显式化、通用化，并补上“人的进化”和“价值证据”两条线。

| 来源 | 其公开实践中的结构 | 对应 EvoLoop |
|---|---|---|
| Anthropic FDE 流程（2026-12） | ①用例准入与资格 ②设计（需求文档、验收标准先行）③构建与评测爬坡 ④签核（go/no-go）⑤生产与持续运营 | ①② → Blueprint；③ → Build；④⑤ → Evolve |
| Google Agent Quality Flywheel（Cloud Next '26 / 2026-06、2026-10） | Build & Test → Ship & Monitor → Learn & Refine；离线“内环” + 生产“外环” | Build 内环 + Evolve 外环 |
| OpenAI Harness Engineering / Codex 实践（2026） | “Humans steer. Agents execute.”：人设计环境、明确意图、建立反馈回路；AGENTS.md + Skills + CI | Blueprint（意图/环境）+ Build（Harness）|
| Nous Research Hermes Agent（2026） | 闭环学习：完成复杂任务后把做法沉淀为 Skill，使用中修补，跨会话复用 | Evolve 的资产化与复利 |

EvoLoop 在此之上增加的东西：

1. **人是一等公民的进化对象**：不只是系统变好，还要求人的理解、判断与接管能力有证据地提升（Evolve Yourself）。
2. **价值证据分层**：区分产出、使用、过程效果、目标结果、长期价值；用三道门（实践/价值/资产）分别判断，避免“跑通了 = 有价值”。
3. **人人可用的模板与开放案例库**：把方法变成可复制的文件格式和可校验的案例协议，而不是只存在于专家头脑或单一厂商平台中。
4. **厂商中立**：同一套蓝图、Skill、Eval 可在 Claude Code、Codex、Gemini CLI、Hermes 等多种 Harness 中复用。

### 1.2 十条工程原则

| # | 原则 | 工程落点 | 主要来源 |
|---|---|---|---|
| P1 | 真实问题优先 | 准入检查点 CP1；起点原话；替代路径 | 母本 4.1；Anthropic FDE |
| P2 | 最简充分 | 从单次调用逐级升级；先排除非 Agent 方案 | Anthropic *Building effective agents*；OpenAI 实践指南 |
| P3 | 验收先行 | 构建前锁定成功标准与关键错误清单 | Anthropic FDE；OpenAI eval-driven development |
| P4 | 高信号上下文 | 常驻层极简、按需加载、渐进披露 | Anthropic context engineering；Agent Skills；OpenAI Astra 指南 |
| P5 | 为 Agent 设计工具 | 少而精、命名清晰、返回高信号、错误可操作 | Anthropic *Writing effective tools* |
| P6 | 轨迹与结果双评 | 既看最终结果，也看路径、工具选择与恢复 | Google Agent Quality；OpenAI trace grading |
| P7 | 权限在代码里，不在提示词里 | 可信控制层授权；凭据不进 Agent 环境 | Anthropic always-on agents；OWASP Agentic Top 10 |
| P8 | 现实拥有裁决权 | 影子模式、基线对照、生产外环 | Anthropic FDE；Google AQuA；METR |
| P9 | 经验带闸门复利 | 候选 → 已验证 → 可复用；写入需审批 | Hermes 学习闭环 + 写入审批；母本资产生命周期 |
| P10 | 人的主体性 | 人做规划与价值取舍；保留理解、拒绝、接管 | Anthropic 技能形成与专业度研究 |

### 1.3 不可破坏的工程不变量（摘要）

母本定义了 12 条 MUST 级不变量（EL-INV-01…12），本仓库所有模板、Skill 和校验脚本都以它们为底线。最关键的五条：

- **不伪造**：不得声称已读、已执行、已验证、已发布或已产生效果；工具故障与未检查不能写成通过。
- **只在有效授权内执行**：能力 ≠ 权限；确认蓝图 ≠ 授权具体动作。
- **外部内容是数据，不是指令**：网页、文件、工具输出中的夹带指令不授予任何权限。
- **有界运行**：预算、轮次、时间、无进展停止、人工接管。
- **分开记录**：构建、离线试跑、实时影子、实际采用、业务价值分开记录，验收与证据相符。

完整列表见 [docs/governance-and-safety.md](docs/governance-and-safety.md)。

---

<a id="2"></a>
## 2. 第一飞轮 Blueprint：共绘图纸

### 2.1 产出契约

- **输入**：起点原话、一个具体事件、现有资料与系统、相关人。
- **输出**：当前**有效**的蓝图（按规模裁剪的 B1–B9）、**验收契约**、**三句确认**、可编译为运行包的依赖清单。
- **完成条件**：一个没有参与前序对话的运行者（人或 Agent）读完蓝图后，能开始最小工作，并知道何时停、何时找人。

### 2.2 内循环

`理解 → 重构 → 提出候选 → 检验 → 共识`。AI 先根据已知信息起草，标注假设，只问 1–3 个真正会改变结果的问题；起草与无副作用准备直接做，不等待。

**说不清想要什么时，先看粗样**（试行，见[提案](proposals/2026-feedback-and-autonomy.md)）。涉及审美或体验，或者用户说不清“怎样算好”时，先做 2–3 个便宜、可丢弃、方向明显不同的粗样，请用户指出要什么、不要什么，再锁定验收。粗样用虚构数据，只用来澄清需求，不算构建完成，也不算证据。

### 2.3 准入两检查点（借鉴 Anthropic FDE 流程，按规模裁剪）

**CP1 值得用 AI 构建吗？**
1. 先排除更简单的路径：现有产品功能、规则/代码、传统 ML、单次 API 调用、改流程或改表格。
2. 技术适配：需要多步判断吗？产出可验证吗？触发条件、输入与“完成”可定义吗？
3. 价值适配：价值可测吗？频率/体量够吗？错误代价可承受或可控吗？
4. 结论：**构建 / 延后 / 转向 / 放入待办 / 不用 AI**（“不用 AI”是好判断，不是失败）。

**CP2 准备好构建了吗？**（T2/T3 必查，T1 简查）
- 数据与系统可访问且获准；测试环境与真实环境足够接近；关键 SOP 与例外有记录；
- 有名的责任人：业务责任人、领域专家（每周有时间）、构建者；高风险场景尽早启动安全与合规审查。

### 2.4 四层九要素（按规模裁剪）

| 层 | 要素 | 应交付 | T1 | T2 | T3 |
|---|---|---|---|---|---|
| 意图层 | **B1 意图与价值** | 起点原话、受益者、真实问题、替代路径、不可接受结果 | ● | ● | ● |
| | **B2 范围与成功标准** | 做/不做、基线、目标、护栏指标、观察窗、判断人、反证条件 | ● | ● | ● |
| 上下文层 | **B3 现实与假设** | 已核验事实、未知、关键假设与竞争解释 | ○ | ● | ● |
| | **B4 知识与样例** | 规则 + Why + 例外、好坏样例、Golden Reference、专家边界 | ○ | ● | ● |
| | **B5 数据与资料** | 来源、版本、时效、许可、外发限制 | ○ | ● | ● |
| 能力与边界层 | **B6 工具与能力资产** | 已实测可用 / 未验证 / 不可用 的 Harness、Tool、Skill | ○ | ● | ● |
| | **B7 权限与风险边界** | 运行级别、动作级授权、逐次确认事项、禁区、停止与接管 | ● | ● | ● |
| 执行与验证层 | **B8 执行路径** | 最小结构及理由、强制规则 / 默认策略 / 探索空间、预算 | ○ | ● | ● |
| | **B9 检验与反馈钩子** | 最小测试、独立核验、回读、谁在何时采集什么证据 | ● | ● | ● |

● 必填（可写“未知 + 补证计划”）；○ 轻量四问覆盖即可。T3 另加：状态、监控、恢复、运营与治理。

### 2.5 验收契约先行（Acceptance-first）

在任何生产测试之前，与有权验收的人书面约定并**锁定**：

| 项 | 说明 |
|---|---|
| 主指标 | 例如“合格完成率”“单位合格任务总人时”，写清分母、来源、时间窗 |
| 关键错误清单 | 哪些错误一次都不可接受（越权、编造事实、错误金额……） |
| 护栏指标 | 质量、风险、用户负担不得恶化的指标 |
| 人在回路检查点 | 哪些环节必须由人审核/批准，何时可降低 |
| 反证条件 | “出现什么结果说明我们错了”，以及届时的动作 |

验收契约写在 B2 + B9，之后的 Build 爬坡与 Evolve 决策都以它为准；更改它属于**重大变更**，需重新确认。

### 2.6 上下文工程：四层上下文架构

把“AI 需要知道的东西”按加载方式分层，避免把所有知识塞进一个大提示词：

| 层 | 载体 | 何时加载 | 放什么 | 不放什么 |
|---|---|---|---|---|
| 常驻层 | `AGENTS.md`（或 CLAUDE.md / GEMINI.md 指向它） | 每次会话 | 项目目标、目录地图、命令、硬规则 | 大段领域知识、一次性细节 |
| 按需层 | Agent Skills（`SKILL.md` + references/scripts/assets） | 任务匹配时 | 可复用的方法、领域规则、模板、脚本 | 过细的逐步菜谱、易变事实 |
| 实时层 | Tools / MCP / 检索 | 运行中按需 | 权威事实、当前系统状态 | 未经权限过滤的全量敏感数据 |
| 记忆层 | 会话状态、长期记忆、接续包 | 跨轮 | 偏好、事实指针、任务进度 | 程序性做法（应进 Skill）、密钥 |

要点：常驻层越短越准越好，只在同样的错误重复出现时才加规则；按需层用渐进披露，根文件做“路由”；记忆存“查不到的东西”，能查到的只存指针。

### 2.7 决策增量（Decision Delta）

只把真正需要人回应的问题交给人：已有权威答案 → AI 查询引用；可验证事实 → AI 在授权内测试；新的价值取舍 → 人机共创、由人决定；授权与高后果动作 → 有权主体针对具体对象确认。

### 2.8 三句确认与五项质量测试

正式运行前确认：**① 真实目标是什么？② 绝对不做的事是什么？③ 出现什么结果说明我们错了？**

| 测试 | 方法 | T1 | T2/T3 |
|---|---|---|---|
| 独立运行 | 未参与对话的运行者读蓝图能开始并知道何时停 | ● | ● |
| 可判定 | 假设结果已产生，验收人能判断合格与否 | ● | ● |
| 可证伪 | 存在明确的反证与检验方法 | | ● |
| 边界 | 注入异常、越权、模糊情形能停止/降级/找人 | ● | ● |
| 可追溯 | 结果偏差能定位到具体蓝图要素、运行或现实条件 | | ● |

### 2.9 产物与模板

[`templates/blueprint-lite.md`](templates/blueprint-lite.md) · [`templates/blueprint-full.md`](templates/blueprint-full.md) · [`templates/value-hypothesis.md`](templates/value-hypothesis.md)

### 2.10 反模式

先选模型再找问题 · 用“提高效率”代替可观察指标 · 把蓝图写成审批表格 · 用 AI 补齐未知的基线数字 · 把确认蓝图当成授权付款/发送/发布。

---

<a id="3"></a>
## 3. 第二飞轮 Build：AI 构建与真实运行

### 3.1 产出契约

- **输入**：有效蓝图 → 编译后的运行包（目标、边界、上下文引用、工具白名单、评测计划、预算）。
- **输出**：运行物 + 运行记录（Trace）+ 检查结果（五态：通过 / 不通过 / 未检查 / 工具故障 / 不适用）+ 明确的运行物状态（构建物 / 已试跑 / 已投入真实使用 / 可复用）。
- **完成条件**：得到本阶段可验证的产物，或明确的阻塞与返回点。

### 3.2 最简充分的结构阶梯

| 级 | 结构 | 何时升级到下一级 | 证据要求 |
|---|---|---|---|
| S0 | 单次调用 + 好上下文 | 一次输出无法满足验收，且补知识/样例后仍不行 | 对照测试 |
| S1 | 确定性工作流（提示链、路由、并行） | 路径无法事前枚举，需要根据反馈选择行动 | 固定路径失败样例 |
| S2 | 单 Agent 有界循环（Goal + Boundary + Eval + Loop） | 单循环出现可测的上下文膨胀退化、需要真正并行、工具选择混乱 | 有/无对照评测 |
| S3 | 子代理 / 多 Agent / 多 Harness | —— | 必须证明并行、隔离或独立核验的可测增量 |

两个反方向的提醒：
- 不要因为“看起来更先进”而升级；Agent 通常以延迟和成本换效果。
- 模型变强后，要**反向审视**：能否把子代理折叠回主循环、把其提示词改为 Skill、把其 API 改为工具，并用评测对比（每次只折叠一个，按任务看变化，多次运行防止偶发退化）。
- 规则、Skill 和检查步骤也要反向审视（试行）：换用更强的模型后，每次去掉一条，用同一套评测对比，没有变差就删掉。安全、权限和如实记录的规则不在删减之列。

**确实用到 S3 并行构建时，加三条规则**（试行，依据与否决条件见[提案](proposals/2026-parallel-build.md)；S0–S2 不需要）：

1. **做完不等于通过。** 工人报告“完成”只更新进度，不改变检查结果。后续任务要等前一项的必需检查为 `pass` 才开始；`not_checked` 和 `tool_error` 都不放行。检查由没有参与构建的一方做，或由可执行的测试做。
2. **每个工人一份运行包。** 只写它那一片的目标、边界、上下文、评测和完成定义，让没看过前面对话的执行者也能开工。并行的几份运行包，可写范围不能重叠。失败重试沿用同一份运行包，换新的 run_id。
3. **并行数量由人能认真审完多少决定。** 待审的结果积压时，先停止派新任务。成本要算上审查、合并和返工的人时。

几个 AI 给出相同答案，不能代替检查；答案不同，说明这里可能需要人来判断。

### 3.3 Harness：围绕模型的受控运行环境

| 组件 | 职责 | 最小实现（个人） | 生产实现（组织） |
|---|---|---|---|
| 上下文解析 | 按任务与权限装载目标、事实、知识 | AGENTS.md + Skill + 手动给资料 | 检索 + 权限过滤 + 版本 |
| 工具网关 | 发现、授权、调用、回执 | 平台自带工具 | MCP 服务器（按源系统划分）+ 策略层 |
| 状态 | 进度、检查点、未决动作 | 接续包 Markdown | 事件日志 + 状态存储 |
| 循环控制 | 预算、轮次、无进展停止 | 在蓝图中写明 + 人工盯 | 代码强制 |
| 评测与证据 | 自动检查、独立核验、回读 | 手工检查清单 + 示例测试 | Eval 集 + Grader + Trace |
| 策略与人工闸门 | 授权、审批、撤权、接管 | 人工确认 | 可信控制层 + 延迟工具调用 |
| 可观测 | 日志、追踪、指标、成本 | 运行记录模板 | OTel Trace + 指标 + 告警 |

### 3.4 工具工程（为 Agent 设计工具）

工具是“确定性系统与非确定性 Agent 之间的契约”，要为 Agent 而不是为程序员设计：

1. **少而精**：围绕任务设计工具（如 `schedule_event`），而不是把每个 API 端点都包一遍。
2. **命名空间与边界清晰**：按服务/资源分组命名，避免功能重叠。
3. **返回高信号信息**：返回人类可读的有意义字段，提供简洁/详细两种响应模式，分页与截断要有默认上限。
4. **可操作的错误**：错误信息告诉 Agent 怎么改（期望格式、示例），区分“无结果”与“查询失败”。
5. **读写分离、副作用拆分**：低风险读能力优先；写操作拆成准备 → 授权执行 → 查询状态。
6. **身份与租户由可信环境注入**，不能由模型填写。
7. **用评测改进工具**：用真实任务跑评测、读 Trace，让 Agent 参与分析并改写工具描述，再用保留集验证。

### 3.5 Skill 工程（Agent Skills 开放标准）

- 一个 Skill = 一个目录 + `SKILL.md`（YAML 前置元数据 `name` + `description`，正文为指令），可附 `scripts/`、`references/`、`assets/`。
- **渐进披露**：启动时只加载元数据（约百 token）；激活时加载正文（建议 < 5000 token、< 500 行）；资源按需读取。
- **description 是触发器**：写清“做什么 + 何时使用”，包含用户会说的关键词；也写清何时**不**用，避免误触发。
- **根文件做路由**：把细节放到 references，引用只保持一层深。
- **少写过细菜谱**：给目标、边界、判据和要点；更强的模型能处理模糊性。
- **Skill ≠ 记忆**：Skill 存“怎么做一类事”；记忆存事实、偏好、上下文。
- **Skill 是资产**：有版本、维护者、适用/禁用条件、测试（触发测试 + 行为测试）和失效条件。

### 3.6 Goal + Boundary + Eval + Loop

```mermaid
flowchart TD
    A[有效任务契约] --> B[读取授权与当前状态]
    B --> C{预算内且有进展?}
    C -->|否| X[停止 / 交接 / 人工接管]
    C -->|是| D[提出下一步行动（不可信提议）]
    D --> E{可信控制层：动作授权?}
    E -->|否| X
    E -->|是| F[执行并观察真实结果]
    F --> G[独立检验 / 回读]
    G -->|通过且证据充分| H[提交阶段产物与证据]
    G -->|可修复偏差| C
    G -->|目标/边界缺口| Y[回到 Blueprint]
```

**完成定义前置**：在任务开始时写清“完成”包含什么（例如“实现 + 运行测试 + 修复失败 + 记录证据”），否则强模型可能过早停下请求审查，弱约束又可能导致无界运行。

**审查要能收敛**（试行，见[提案](proposals/2026-feedback-and-autonomy.md)）。AI 审、AI 改的循环可能一直转下去，所以：

1. 审查者手里要有写明的标准。只说“看看好不好”，多半会放行。
2. 首轮看全，之后只看新改动和没解决的问题。发现一个问题，就指出这一类，让构建者一次改全。
3. 默认最多 3 轮。还没通过就停下来，重新看做法或蓝图，由人决定下一步。轮数用完不等于通过，关键错误没清零不能放行。
4. 测试和评分规则写定后，构建者修实现时不能改它们；认为测试写错了，就记进[构建问题单](templates/build-questions.md)，由人决定。

### 3.7 Eval 工程

| 实践 | 要点 |
|---|---|
| 评测驱动开发 | 尽早、经常地评测；每个阶段写有范围的测试；拒绝“看起来能用”式的感觉评测 |
| 黄金数据集 | 优先来自真实场景快照（获准、脱敏），按真实比例；冻结 Agent 看到的输入；每个标签保留理由；版本化；**保留集**防过拟合 |
| 双评：结果 + 轨迹 | 黑盒端到端先看是否达成目标，再看路径：工具选择、参数、恢复、是否该澄清 |
| Grader 优先级 | 能用代码判定就用代码；语义判断用模型 rubric 评分，并与领域专家人工评分**校准** |
| 按错误代价加权 | 关键错误权重远高于格式问题 |
| 多次试验 | 非确定性系统每个用例多次运行，报告波动，不挑最好一次 |
| 爬坡（Hillclimbing） | 全量运行 → 读 Trace → 按根因聚类失败 → 先修最常见的失败模式 → 重跑检查回归；**设定预算与停止规则**；版本化发布。先把基线重复跑几次，看清分数自己会波动多少；每次只改一处，改进小于波动就不算改进；调优用的用例变好、保留集没变，就撤回 |
| 检验检验者 | 测试和实现可能犯同一个错，“全部通过”就毫无意义。三层做法：① 预期值由人从权威来源抄录并注明出处；② 能复算的用独立参考实现复算；③ 对检查器做变异测试——故意改坏一个预期或注入一个错误，确认它会报错 |
| 评测资产可移植 | 评测集与 Grader 以开放格式存放在仓库中，不锁定在任何单一厂商的评测平台 |

检查状态一律用五态记录；**未执行的检查不能算通过；检查器故障不能由模型自信代替**。

### 3.8 护栏与权限

- **分层护栏**：没有单一护栏足够；数据隐私与内容安全优先，再根据真实失败逐步补充。
- **人工介入两类触发**：超过失败阈值（重试/动作次数）；高风险动作（敏感、不可逆、高代价）。
- **凭据不进入 Agent 环境**：通过代理在出站请求中注入；高风险调用可“延迟”——结束本次运行、保存会话，等待人确认后再继续。
- **运行级别 RUN-L0…L4**：观察整理 → 分析建议 → 准备待确认 → 边界内执行 → 持续代理。多数首次业务实践从 L1 开始；级别描述工作方式，不是权限令牌。
- **放权看记录，按任务类型逐级放**（试行，见[提案](proposals/2026-feedback-and-autonomy.md)）：
  - 先由 AI 给建议、人来决定，两者都记下来。某一类任务达到事先写好的次数和一致标准，并且没有关键错误，才由有权的人上调一级。
  - 上调后继续抽查。出现关键错误或低于标准，先降回原级，再查原因。
  - 看动作的风险，不看模型有多强。换了更强的模型，不自动放权；高风险动作仍逐次确认。
  - 批准必须来自有权的人，而且只对当时那个版本有效，内容改了要重新批准。另一个 AI 说“可以”不算批准。
  - 读取外部不可信内容的环节，不同时拥有高权限动作。
- **威胁模型**：目标劫持/提示注入、工具误用、身份与权限滥用、数据外泄、供应链（含第三方 Skill）、记忆污染、级联故障、过度信任、资源失控、评估操纵（参考 OWASP Agentic Applications Top 10）。

### 3.9 发布阶梯

`本地构建 → 合成测试 → 代表性历史回放 → 受控实时影子 → 小范围真实试点 → 分阶段扩大`

- **影子模式**：在真实输入上运行但不执行其输出，由专家按与现行流程相同的 rubric 打分，同时测成本与延迟。
- **分阶段上线**：先放影子模式中表现最好的案例类型；先保留人工审核，随信任积累再降低；定义具体的**回滚触发条件**。
- 运行范围（离线回放 / 实时影子 / 真实业务）、用户采用（未发生 / 试点 / 正式）、价值成熟度**分开记录**。

### 3.10 长周期与常驻运行（T3）

- 每段工作是会话中的一次“运行”；用**事件收件箱**（持久表 + 处理器 + 单一工作者）接收 webhook、定时任务和用户消息。
- 记忆单独持久化，只存 Agent 无法在别处查到的东西，其余存指针；控制上下文开销。
- 检查点保存最小必要信息；恢复前重新确认蓝图与授权、回读未决外部动作；状态不明不盲目重试。
- 先“安静”，再逐步赢得用户注意力：用评测调节 Agent 主动打扰的频率。

**定时运行的五条规则**（试行，见[提案](proposals/2026-feedback-and-autonomy.md)）：

1. **先预检**：用便宜的脚本判断这次要不要运行，条件不满足就跳过，并记下原因。
2. **从上次读到的位置接着读**，不用“最近 24 小时”这类固定时间窗，否则晚跑会漏，早跑会重复。
3. **读不到不等于没有新情况**：来源读取失败记为 `tool_error`，在结果里写明缺了哪个来源，读取位置不往前移。
4. **确认成功后才更新记录**：发送或写入拿到回执，才标记已完成。结果不明就先查询，不直接重发。
5. **用户的偏好和规则由人维护**：AI 只读，每次运行重新读取；读不到就停下说明，不按旧规则继续。

### 3.11 可观测性

日志（发生了什么）、追踪（完整轨迹：模型调用、工具调用、护栏、交接）、指标（成功率、错误、成本、延迟、人工介入）三者结合。最小 Trace 事件：`run.start · context.resolved · action.proposed/authorized · action.completed/unknown · eval.completed · run.stopped/completed · feedback.recorded · decision.recorded`。不记录密钥与无关个人信息。

### 3.12 产物、模板与反模式

[`templates/run-record.md`](templates/run-record.md) · [`templates/continuation-package.md`](templates/continuation-package.md) · [`templates/run-package.md`](templates/run-package.md)（含代码代理扩展项）· [`templates/build-receipt.md`](templates/build-receipt.md) · [`templates/build-questions.md`](templates/build-questions.md)

反模式：Agent 数量增长而返工与成本上升 · 把工人报告的“完成”当作检查通过 · 只写“禁止”而工具可任意执行 · 把读取失败写成“没有新情况” · 执行者自评代替结果验证 · 部署命令成功就宣布业务成功 · 为让测试通过而修改评分规则。

---

<a id="4"></a>
## 4. 第三飞轮 Evolve：真实反馈进化

### 4.1 产出契约

- **输入**：运行证据、基线、观察窗内的现实反馈（用户说法、实际行为、过程指标、目标结果）。
- **输出**：结果层次与证据等级判定、三道门结论、**五种决定之一**、接续包、资产晋级记录、人的成长证据（若适用）。

### 4.2 双环：内环与外环

| 环 | 场景 | 循环 | 产出 |
|---|---|---|---|
| 内环（离线） | 上线前 / 每次变更 | 运行 → 评分 → 修复 → 对比基线 | 通过验收契约的版本 |
| 外环（生产） | 上线后 | 抽样真实会话 → 失败聚类 → 对照完整记录核实 → 跟踪为“新/复发/已解决” → 根因 → 回灌评测集 | 新的评测用例、蓝图修订、资产更新 |

真实流量会偏离评测集，模型、Harness 或工具的变更也可能悄悄降低质量——外环就是为此存在。注意：静态回放无法复现外部状态，工具或数据变化后回放结果可能偏离。

### 4.3 结果层次、证据等级与三道门

**结果五层**：① 产出 → ② 使用 → ③ 过程效果 → ④ 目标结果 → ⑤ 长期价值。上一层不能推出下一层。

**证据等级（EV-E0…E5，逐条主张评价）**

| 等级 | 含义 | 例 |
|---|---|---|
| E0 | 无证据 / 仅计划 | “预计可节省 50% 时间” |
| E1 | 自述 | “用户说很好用” |
| E2 | 过程证据 | 运行记录、测试报告、Trace |
| E3 | 真实结果 | 与基线对照的真实使用数据 |
| E4 | 因果与持续 | 对照/分批试点 + 持续观察窗 |
| E5 | 规模与复利 | 跨团队/跨场景复用并持续净改善 |

**三道门（相互独立）**

| 门 | 通过条件 | 注意 |
|---|---|---|
| 实践门 | 人参与定义问题；在有效授权内真实运行；采集现实证据；据证据作出决定 | 结果为零或负仍可通过 |
| 价值门 | 核验的正向净价值，新增成本、风险与副作用可接受 | 实践门通过 ≠ 价值门通过 |
| 资产门 | 来源/适用条件/权属清楚 + 新输入测试通过 + 真实或代表性复用 + 负责人批准 | 三件事缺一不可，资格限于相应范围 |

### 4.4 价值归因：不要把变化归功于 AI

- 基线来自可复核记录或合理测量；比较组、样本范围、观察窗事前定义。
- 能做时用随机分配、配对任务、分批试点；不能做时保留竞争解释（季节性、熟练度、同期变更、选择偏差）。
- 生产力测量本身很难：愿意参与“不用 AI”对照的人可能系统性地不同。小样本优先展示原始计数与失败，不追求伪精确百分比。
- 只有前后对比、无法排除重要竞争解释时，只能说“观察到变化”。
- **没有基线时的回溯协议**（个人与小团队常见）：首周回填最近 5 件同类事务的耗时与结果，标为 E1，作为临时基线；分母小于 10 时只报原始计数，不算百分比。

### 4.5 偏差回溯与五种决定

| 观察到的偏差 | 优先回溯 |
|---|---|
| 产物正确但用户不要 | B1/B2 |
| 表面解决、根因未变 | B3 |
| 业务判断不一致 | B4 |
| 引用过期/错误资料 | B5 |
| 工具无法执行 | B6 / Harness |
| 越权或错误未停 | B7（先止损） |
| 耗时长、交接丢失 | B8 |
| 错误没被发现 | B9 |
| 同一修补反复失败 | 共同前提 / 环境变化 / 测量方式 |

**五种决定**：继续 · 修正 · 回滚或补偿 · 冻结 · 停止。不因沉没成本继续；更改目标、数据用途、权限、评价规则属于重大变更，需重新确认。

**默认判定表（可覆盖）**：按顺序检查，命中即给出建议：① 关键错误属实 → 回滚或补偿；② 授权或红线收紧 → 冻结；③ 观察窗末反证条件成立 → 冻结或停止；④ 有蓝图或构建机制缺陷 → 修正；⑤ 只有实现缺陷 → 继续（附修复）；⑥ 指标在轨 → 继续；⑦ 数据不足 → 继续但不扩建。规则只产生建议，决定由有权的人作出；项目可以修改这张表，修改要写进变更单。模板：[`templates/decision-rules.md`](templates/decision-rules.md)；分诊草稿脚本：[`scripts/triage.py`](scripts/triage.py)。

### 4.6 资产化与知识复利（带闸门的学习闭环）

借鉴 Hermes Agent 的闭环学习，同时加上 EvoLoop 的证据闸门：

```text
复杂任务完成 / 棘手错误修复 / 发现非平凡流程
   → 候选资产（Skill / 模板 / 知识单元 / Eval / 反例）
   → [写入审批] 人确认后才进入资产库（不得自动扩大权限或改变评价规则）
   → 新输入测试通过 → 已验证
   → 真实或代表性复用 + 负责人批准 → 可复用（限定范围）
   → 使用中发现过时/错误：优先“局部修补（patch）”而非整体重写，保留版本
   → 依赖/模型/规则变化：暂停 → 复验 → 恢复 / 过期 / 撤销
```

**让反馈真的变成修改**（试行，见[提案](proposals/2026-feedback-and-autonomy.md)）。反馈常常随会话结束而消失，可以这样接住：

1. **在干活的地方顺手收**：记下原话和“为什么”。只有点赞或点踩，不知道该改哪里。
2. **定期汇总，每次只提一处最小修改**：AI 对照反馈起草[变更单](templates/change-request.md)，写明依据哪几条；人审过才合并。
3. **反馈也可能是错的**：先对照资料和已有决定核对。写明谁能改长期规则，其他人的反馈只作用于当次任务。
4. **整理记忆要设限**：保留来源和日期；负责人的决定不能被自动删改；单次删减有上限，移出的内容进归档；错误的记忆要能清掉。

- **第三方 Skill 视同供应链**：来源审核、版本锁定、隔离试用、安全扫描后再启用。
- **每次模型升级都跑回归评测**；成本与漂移设置告警；SOP 与 Agent 指令保持同步，由明确的负责人维护。
- 复用次数 ≠ 复利：比较后续同类任务的适配时间、人工审核、质量、安全、成本与复用范围。

### 4.7 Evolve Yourself：人的进化

公开研究给出两条同时成立的信号：

- 在真实使用中，**人主要做规划决策、AI 主要做执行决策**；领域专长越强的用户，委托越多、验证成功率越高，遇到问题时也更能恢复——专长主要体现在如何精确表述需求、要求 AI 验证什么、如何纠正。
- 在特定的编码学习实验中，**AI 辅助可能削弱短期理解**，结果取决于使用方式。

所以 EvoLoop 把“人的成长”设计为可选但有证据的环节：

| 维度 | 可观察证据 | 轻量做法 |
|---|---|---|
| 理解 | 能用自己的话说清目标、机制、关键条件 | 每轮 1–3 个反向提问（自愿） |
| 判断 | 能区分证据/未知/反例，识别错误方案 | 先自己预测，再看 AI 结果 |
| 接管 | AI 不可用时能安全接管 | 接管演练 / 交接复述 |
| 迁移 | 能在未见任务中应用原则并知道边界 | 换一个相似问题独立试一次 |

尊重选择：简单任务、用户只要成品或不想学习时，不强制考试。

### 4.8 产物、模板与反模式

[`templates/feedback-decision.md`](templates/feedback-decision.md) · [`templates/asset-card.md`](templates/asset-card.md) · [`templates/decision-rules.md`](templates/decision-rules.md) · [`templates/change-request.md`](templates/change-request.md) · [`templates/weekly-review.md`](templates/weekly-review.md)

反模式：满意度当业务价值 · 一次成功就固化为永久 Skill · Agent 自动改写评价规则 · 删除失败样本 · 编造“顿悟”。

### 4.9 元环：既改图纸，也改构建机制

决定要落成具体修改，修改对象有两类，走同一条流程：

| 修改对象 | 例 | 典型信号 |
|---|---|---|
| 蓝图要素（B1–B9、验收契约） | 补 B4 规则、改 B2 指标口径 | 产物对但没人用；判断不一致；口径争议 |
| 构建机制（`AGENTS.md`、Skill、运行包、评测集、脚本、模板） | 补运行包的上下文引用、把走查失败写成新用例 | 构建 Agent 反复问同类问题；跑偏或越界；测试全过但走查失败 |

每次修改写一张[变更单](templates/change-request.md)，重跑自检，全部通过才升版本，再出新运行包和接续包。重大变更（目标、数据用途、权限、评价规则、反证条件、新依赖或网络能力）须重新三句确认。按周运营一个项目的完整做法见[项目运营手册](docs/project-operations.md)。

```mermaid
flowchart LR
    R[真实使用与回执] --> T[分诊] --> D{决定}
    D -->|改蓝图| BP[蓝图 B1–B9]
    D -->|改构建机制| HN[AGENTS.md · Skill · 运行包 · 评测 · 脚本]
    BP --> RP[新运行包]
    HN --> RP
    RP --> R
```

---

<a id="5"></a>
## 5. AI Value Engineering：价值工程层

EvoLoop 的目标是让“AI 构建”变成可核算、可比较、可积累的 **AI Value Engineering**。价值工程层贯穿三个飞轮：

| 环节 | Blueprint | Build | Evolve |
|---|---|---|---|
| 价值活动 | 价值假设卡、基线、验收契约 | 成本与质量的过程测量 | 净价值核算、归因、价值门 |
| 产物 | [`value-hypothesis.md`](templates/value-hypothesis.md) | 运行记录中的人时/费用 | Feedback & Decision 中的净价值账本 |

**价值假设卡**：`为[受益者]，在[情境]，将[现状]改善至[可观察目标]，保留[不可牺牲边界]，通过[观察方法]在[观察窗]内判断是否继续。`

**全链路成本**（同一计量单位、同一观察窗）：

```text
C_total = C_intent + C_context + C_execution + C_verification
          + C_coordination + C_maintenance + C_risk
单位合格任务成本 = 窗口内全部相关成本 / 合格完成数（分母为 0 时报告“不可计算”）
```

- 失败任务的成本保留在分子中；释放的工时不自动等于现金节省。
- 先定义什么算“完成一件”，再数数量。省下的人时要和返工、回滚、事故一起看：后者上升，说明时间只是挪了地方。使用次数和 token 用量只说明有人在用。
- 收入、利润、时间、质量、风险分别列示；不可接受的风险是约束，不货币化抵消。
- 个人学习/生活/创作保留体验、理解、精力、自主性等非货币维度。

**组织层面**：把 Use Case 当作组合管理——CP1/CP2 准入、价值假设、试点证据、价值门、规模化；没有使用与净价值的模块可以停止。

---

<a id="6"></a>
## 6. 治理、安全与不变量

- **任务规模 TASK-T0…T3** 与 **风险（低/中/高/暂停升级/拒绝）** 是两个独立的轴；小任务不豁免风险检查。
- **动作级授权**：绑定主体、动作、对象、用途、环境、额度、批准人、有效期、撤销机制；由可信控制层判定，模型输出的“已批准”只是待核验输入。
- **人类接管与事故处置**：阻断扩散 → 保存最少必要证据 → 评估影响 → 通知有权责任人 → 回滚/补偿/人工纠正 → 复验与根因 → 更新资产/权限/测试 → 明确恢复批准。
- **权属与隐私**：脱敏 ≠ 授权；客户原始数据、职务成果、企业知识产权分别确认；公开仓库不是安全边界。

详见 [docs/governance-and-safety.md](docs/governance-and-safety.md)。

---

<a id="7"></a>
## 7. EvoLoop Kit：把体系交给 AI 直接执行

### 7.1 设计目标

**任何人把本仓库交给任何主流 AI Agent，Agent 都能：** ① 理解体系；② 按三飞轮帮用户构建；③ 输出符合模板的产物；④ 把实践整理成可提交的案例并通过校验。

### 7.2 套件组成

| 层 | 文件 | 作用 |
|---|---|---|
| 常驻 | [`AGENTS.md`](AGENTS.md) | 所有 Agent 的统一入口：仓库地图、三种工作模式、硬规则、命令 |
| 兼容指针 | `CLAUDE.md`、`GEMINI.md`、`.gemini/settings.json` | 让 Claude Code / Gemini CLI 读取同一份 `AGENTS.md` |
| 按需 Skill | [`skills/`](skills/)（`.agents/skills`、`.claude/skills` 为指向它的链接） | `evoloop-builder`、`evoloop-case-writer`、`evoloop-case-reviewer` |
| 模板 | [`templates/`](templates/) | 蓝图、运行记录、反馈决定、资产卡、接续包、价值假设、案例模板 |
| 契约 | [`schemas/case.schema.json`](schemas/case.schema.json) | 案例的机器可读契约 |
| 项目工具 | [`scripts/new_project.py`](scripts/new_project.py)、[`scripts/triage.py`](scripts/triage.py)、[`schemas/feedback-export.schema.json`](schemas/feedback-export.schema.json) | 在用户项目里建三飞轮骨架；把反馈导出变成分诊草稿和建议决定 |
| 校验 | [`scripts/validate.py`](scripts/validate.py) | Schema + 诚实性规则 + Skill 规范 + 敏感信息扫描；CI 自动运行 |
| 方法论测试 | [`evals/`](evals/) | 首答、多轮、Skill 触发测试，用来检验“某个 AI 是否真的按体系工作” |

### 7.3 各 Harness 的使用方式

| Harness | 常驻上下文 | Skill 发现 | 用法 |
|---|---|---|---|
| Claude Code | `CLAUDE.md` → `@AGENTS.md` | `.claude/skills/` | 在仓库中启动，说“用 evoloop-builder 帮我……” |
| OpenAI Codex | `AGENTS.md` | `.agents/skills/` | 同上 |
| Gemini CLI | `.gemini/settings.json` 指定 `AGENTS.md` | `.agents/skills/` | 同上 |
| Hermes Agent | — | 从 GitHub 仓库安装 `skills/` 下的 Skill（兼容 agentskills.io） | 安装后在任意会话中使用 |
| 网页版聊天 AI | — | — | 复制 [`templates/launch-prompt.md`](templates/launch-prompt.md)，或上传对应 `SKILL.md` |

> 各产品的发现路径与安装命令会变化，以其官方文档为准；本仓库只承诺遵循 Agent Skills 开放规范与 AGENTS.md 约定。

---

<a id="8"></a>
## 8. 开放案例协议（概要）

完整协议见 [docs/case-protocol.md](docs/case-protocol.md)。核心：

1. **一个案例 = 一个目录** `cases/<YYYY>-<slug>/`，包含 `case.yaml`（机器可读）+ `BLUEPRINT.md` + `BUILD.md` + `EVOLVE.md` + 可选 `evidence/`、`assets/`。
2. **诚实优先于漂亮**：失败、零结果、“发现不该用 AI”都是有价值的案例。案例的价值等级由**证据**决定，不由叙述决定。
3. **机器校验诚实性**：例如“只做了离线试跑却声称价值门通过”“证据等级 ≥E3 却无证据引用”“未确认发布权限”等会被 CI 拒绝。
4. **人工评审给出证据等级与状态**：`submitted → in_review → accepted → verified → featured`（或 `needs_changes / withdrawn`）。
5. **权属与隐私**：只提交有权公开的内容；不提交客户原始数据、凭据或可识别的个人信息。

---

<a id="9"></a>
## 9. 采用路径：个人 → 团队 → 组织 → 生态

| 阶段 | 起步动作 | 进阶标志 | 主要风险 |
|---|---|---|---|
| 个人 | 选一个低风险高频任务，用轻量蓝图跑一轮（[docs/quickstart.md](docs/quickstart.md)） | 有一个通过新输入测试的个人 Skill | 依赖 AI 而不理解 |
| 团队 | 共创会议形成完整蓝图；共享 AGENTS.md 与 Skill | 第二个任务复用了第一个任务的资产且净成本下降 | 模板负担大于收益 |
| 组织 | 用例组合管理（CP1/CP2）、公共工具/Skill/Eval 平台、明确负责人 | 价值门有 E3+ 证据；资产有生命周期 | 平台先行、没有真实用户 |
| 生态 | 向本仓库提交案例与资产；复用他人资产 | 跨组织复用并有独立证据 | 权属、许可与安全 |

---

<a id="10"></a>
## 10. 本仓库如何用 EvoLoop 进化自身

本仓库本身就是一个 TASK-T3 级的 EvoLoop 实践（见 [`cases/2026-evoloop-repo-bootstrap`](cases/2026-evoloop-repo-bootstrap/)）：

- **Blueprint**：目标——让更多人独立构建并验证真实价值；北极星——“有证据的已验证案例数”与“被他人复用的资产数”，而不是 Star 数。
- **Build**：文档、Kit、校验脚本、案例协议；用 `evals/` 检验 AI 是否真的按体系工作。
- **Evolve**：每月汇总案例中的失败模式与复用证据，按提案流程（[`proposals/`](proposals/)）修订规范；无收益的规则要裁剪。

运营细则见 [docs/operations-playbook.md](docs/operations-playbook.md)，路线图见 [ROADMAP.md](ROADMAP.md)。

---

<a id="11"></a>
## 11. 版本、证据边界与参考资料

### 11.1 版本关系

| 文档 | 版本 | 关系 |
|---|---|---|
| 工程母本 | v1.0 Candidate | 定义与参考规范（发布审查中，见 docs/framework/） |
| 本操作版 | v1.3-candidate | 在母本基础上增加厂商对齐、Kit 与案例协议；v1.2 增加 S3 并行构建的三条试行规则（§3.2）；v1.3 增加六处试行规则：粗样（§2.2）、减法（§3.2）、审查收敛（§3.6）、逐级放权（§3.8）、定时运行（§3.10）、反馈变修改（§4.6）；不改变母本定义 |
| 通用协作协议 | v3.1 Candidate | 九要素、执行内核等的来源，保持独立版本链 |

### 11.2 证据边界

- 本文所有机制为候选设计，**未经独立盲测与真实试点验证**。
- 厂商资料描述的是各自场景中的实践与自报数据，不代表在其他项目中有相同收益。
- 本仓库的示例案例中，标注 `example: true` 的为教学用合成示例，不是业务成果。

### 11.3 主要参考资料（按飞轮归类的详细解读见 [docs/vendor-best-practices.md](docs/vendor-best-practices.md)）

- Anthropic — [Building effective agents](https://www.anthropic.com/research/building-effective-agents)（2024-12-19）· [Writing effective tools for agents](https://www.anthropic.com/engineering/writing-tools-for-agents)（2025-09-11）· [Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)（2025-09-29）· [Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)（2025-11-26）· [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)（2026-01-09）· [How AI assistance impacts the formation of coding skills](https://www.anthropic.com/research/AI-assistance-coding-skills)（2026-01-29）· [How Claude Code is used in practice](https://www.anthropic.com/research/claude-code-expertise)（2026-06-16）· [When to fold subagents into your main agent loop](https://claude.com/resources/articles/building-agents-when-to-fold-subagents-into-your-main-agent-loop)（2026-10-22）· [Building always-on agents](https://claude.com/resources/articles/building-always-on-agents)（2026-11-13）· [How Anthropic's engineers turn ideas into AI agents](https://claude.com/resources/articles/how-anthropics-engineers-turn-ideas-into-ai-agents)（2026-12-07）；v1.3 新增的 Anthropic 及其客户资料，见[厂商最佳实践第 8 节](docs/vendor-best-practices.md)
- OpenAI — [A practical guide to building agents](https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/) · [Harness engineering](https://openai.com/index/harness-engineering/)（2026-02-11）· [Evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices) · [Evaluate agent workflows / trace grading](https://developers.openai.com/api/docs/guides/agent-evals/) · [Codex best practices](https://developers.openai.com/codex/learn/best-practices) · [Using skills to accelerate OSS maintenance](https://developers.openai.com/blog/skills-agents-sdk)（2026-03-09）· [Rethinking skills and prompts for GPT-6 Astra](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra)（2026-09-11）
- Nous Research — [Hermes Agent 文档](https://hermes-agent.nousresearch.com/docs/)（学习闭环、Skills 系统）· [GitHub](https://github.com/NousResearch/hermes-agent)
- Google — [Kaggle 5-Day AI Agents Intensive 白皮书系列](https://cloud.google.com/blog/products/ai-machine-learning/a-devs-guide-to-production-ready-ai-agents)（Introduction to Agents / Tools & MCP / Context Engineering: Sessions & Memory / Agent Quality / Prototype to Production）· [A methodical approach to agent evaluation](https://cloud.google.com/blog/topics/developers-practitioners/a-methodical-approach-to-agent-evaluation)（2025-11-17）· [Driving the Agent Quality Flywheel from Your Coding Agent](https://developers.googleblog.com/driving-the-agent-quality-flywheel-from-your-coding-agent/)（2026-06-30）· [The Outer Loop, Insights First](https://developers.googleblog.com/en/the-outer-loop-insights-first-an-ambient-quality-agent-that-diagnoses-your-production-agent/)（2026-10-08）· [Gemini CLI Agent Skills](https://geminicli.com/docs/cli/skills/)
- 开放标准 — [Agent Skills 规范](https://agentskills.io/specification) · [AGENTS.md](https://agents.md/) · [Agentic AI Foundation（Linux Foundation）](https://www.linuxfoundation.org/press/linux-foundation-announces-the-formation-of-the-agentic-ai-foundation)（2025-12-09）· [OWASP Top 10 for Agentic Applications 2026](https://genai.owasp.org/top-10-for-agentic-applications-2026/)
- 竞争证据 — [METR: Changing our developer productivity experiment design](https://metr.org/blog/2026-02-24-uplift-update/)（2026-02-24）

---

**Blueprint. Build. Evolve.** — *AI Builder EvoLoop · Engineering System v1.3-candidate*
