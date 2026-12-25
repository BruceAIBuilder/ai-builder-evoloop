# 厂商最佳实践 × 三飞轮映射

> 本文用**自己的话**概述各机构公开资料中与 EvoLoop 相关的工程实践，并标注它们落在三飞轮的哪个环节。请以原文为准；各机构的数据为其自身场景中的自报结果，不代表在其他项目中有同等收益。检索与核对日期：2026-12-14；第 8 节依据所有者提供的网页存档（2026-11-18 抓取），整理于 2026-12-24。

## 总览：同一结构的四种表述

| 机构 | 定义意图与验收（Blueprint） | 受控构建与评测（Build） | 现实反馈与复利（Evolve） |
|---|---|---|---|
| Anthropic | 用例准入两检查点、Agent 需求文档、书面验收标准先锁定 | 最简结构、为 Agent 设计工具、上下文工程、评测爬坡、影子模式 | go/no-go 签核、分阶段上线与回滚触发、负责人持续回归 |
| OpenAI | “人掌舵、Agent 执行”：人设计环境与意图；AGENTS.md 编码团队规范 | Harness 工程、分层护栏、评测驱动开发、trace grading | 记录一切以挖掘评测用例；把重复工作变成 Skill 和 CI 工作流 |
| Nous Research · Hermes Agent | —— | 开放标准 Skill、子代理、受控执行环境 | 闭环学习：复杂任务后自动沉淀 Skill、使用中修补、写入可设审批 |
| Google | 何时需要 Agent、身份与策略约束 | 轨迹评估、LLM-as-judge 与人工校准、sandbox → canary → production | Agent Quality 飞轮：内环（离线）+ 外环（生产诊断回灌） |

---

## 1. Anthropic

| 资料 | 核心实践（转述） | EvoLoop 落点 |
|---|---|---|
| [Building effective agents](https://www.anthropic.com/research/building-effective-agents)（2024-12-19） | 区分 Workflow（预定义代码路径）与 Agent（模型动态决定流程与工具）；先找最简单的方案，只在需要时增加复杂度，可能根本不需要 Agent | B8 最简充分；Build 结构阶梯 S0–S3 |
| [How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system)（2025-06-13） | 派给子代理的任务要写清目标、输出格式、可用工具与来源、任务边界，写得含糊会重复劳动；多 Agent 的 token 用量约为普通聊天的 15 倍；多数编码任务可真正并行的部分较少 | Build §3.2 S3 并行构建：每个工人一份运行包；先证明值得并行 |
| [Writing effective tools for agents](https://www.anthropic.com/engineering/writing-tools-for-agents)（2025-09-11） | 工具是确定性系统与非确定性 Agent 之间的契约；选对要实现的工具、命名空间划界、返回有意义的上下文、控制 token、把工具描述当提示词来写；用评测和 Agent 自身来迭代工具 | Build §3.4 工具工程；B6 |
| [Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)（2025-09-29） | 上下文是有限资源；追求“最小的高信号 token 集合”；按需探索、压缩、结构化笔记与子代理隔离上下文 | Blueprint §2.6 四层上下文架构 |
| Agent Skills（2025-10 发布，2025-12-18 作为开放标准，见 [agentskills.io](https://agentskills.io/specification)） | 一个文件夹 + `SKILL.md`；渐进披露：元数据 → 正文 → 资源 | Kit 的 Skill 格式；资产化载体 |
| [Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)（2025-11-26） | 用初始化代理拆解任务清单、编码代理逐项增量实现，并通过交接工件跨会话延续 | Build §3.10；接续包 |
| [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)（2026-01-09） | 多轮 Agent 评测：任务、环境、Grader、多次试验；Agent 的错误会传播累积 | Build §3.7 Eval 工程 |
| [How AI assistance impacts the formation of coding skills](https://www.anthropic.com/research/AI-assistance-coding-skills)（2026-01-29） | 在特定的新库学习任务中，AI 辅助组的后测理解可能更低，使用方式影响学习结果 | Evolve Yourself 的竞争证据 |
| [How Claude Code is used in practice](https://www.anthropic.com/research/claude-code-expertise)（2026-06-16） | 约 40 万会话分析：人主要做规划决策、Claude 主要做执行决策；专长越高委托越多、验证成功率与问题恢复率越高；专长体现在表述、验证要求与纠错方式 | Evolve Yourself：“驾驭力”可测且有回报 |
| [When to fold subagents into your main agent loop](https://claude.com/resources/articles/building-agents-when-to-fold-subagents-into-your-main-agent-loop)（2026-10-22） | 上下文膨胀、真正并行或工具选择混乱时保留子代理；交接丢细节、渐进披露已足够时折叠回主循环；先建约 10 个黄金样例的小评测，一次折叠一个并逐任务对比 | Build 结构阶梯的“反向审视” |
| [Building always-on agents](https://claude.com/resources/articles/building-always-on-agents)（2026-11-13） | 事件收件箱 + 单一工作者；记忆单独持久化，只存查不到的东西；凭据通过代理注入、不进 Agent 环境；高风险调用延迟到人回应；先安静再逐步获得注意力 | T3 运行、B7 权限、§3.10 |
| [How Anthropic's engineers turn ideas into AI agents](https://claude.com/resources/articles/how-anthropics-engineers-turn-ideas-into-ai-agents)（2026-12-07） | FDE 五阶段：准入（是否适合 Agent / 是否准备好）→ 设计（基线测量、需求文档、验收标准书面锁定）→ 构建与评测（来自生产快照的黄金集、保留集、代码优先的 Grader、按错误代价加权、爬坡、影子模式）→ 签核 → 分阶段上线、回滚触发、明确负责人 | Blueprint CP1/CP2 与验收契约；Build 评测与发布阶梯；Evolve 决定与运营 |

## 2. OpenAI

| 资料 | 核心实践（转述） | EvoLoop 落点 |
|---|---|---|
| [A practical guide to building agents](https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/) | Agent = 模型 + 工具 + 指令；先判断确定性方案是否足够；从单 Agent 起步；护栏是分层防御；超过失败阈值或高风险动作时转人工 | CP1；B7；Build §3.8 |
| [Harness engineering](https://openai.com/index/harness-engineering/)（2026-02-11） | 团队以“零手写代码”为约束构建产品，工程师的主要工作变成设计环境、明确意图、建立反馈回路；人的时间与注意力是唯一稀缺资源；代码产出变快后，瓶颈转到人的质量检查。该团队的应对是让 Agent 多做自查和互审，人的审查可选 | 三飞轮总体定位：人负责 Blueprint 与 Evolve 的判断，Agent 负责 Build 的执行；§3.2 并行数量由审查能力决定（EvoLoop 的取舍不同：保留独立检查） |
| [Evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices) | 评测驱动开发；任务特定评测；记录一切以挖掘评测用例；尽量自动化；用人工评估校准自动指标；警惕“感觉评测”与有偏数据集。注：该页面同时说明其托管 Evals 平台已在 2026-11 关停——评测资产应保持可移植 | Build §3.7；“评测资产可移植”原则 |
| [Evaluate agent workflows · Trace grading](https://developers.openai.com/api/docs/guides/agent-evals/) | 用结构化标准给端到端轨迹（模型调用、工具调用、护栏、交接）打分，回答“是否选对工具/该交接时交接/是否违反策略” | 轨迹评估；Evolve 偏差回溯 |
| [Codex best practices](https://developers.openai.com/codex/learn/best-practices) | AGENTS.md 是给 Agent 的开放 README，应短而准；只有同样错误重复出现才加规则；把重复工作变成 Skill；稳定后自动化 | 常驻层设计；AGENTS.md |
| [Using skills to accelerate OSS maintenance](https://developers.openai.com/blog/skills-agents-sdk)（2026-03-09） | 仓库政策放 AGENTS.md，仓库内 Skill 放 `.agents/skills/`，必要时 Skill 内带脚本与参考资料，同样的工作流放进 CI | 本仓库 Kit 的目录结构 |
| [Rethinking skills and prompts for GPT-6 Astra](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra)（2026-09-11） | 模型更强后：Skill 描述要短并写清何时使用；根文档做路由；去掉过细的逐步菜谱；定期清理 AGENTS.md；预先定义“完成”；适当软化过强的“先问”措辞 | Skill 工程；完成定义前置；母本“模型变强后重审旧约束” |
| [AGENTS.md](https://agents.md/) 捐赠给 Linux Foundation 旗下 [Agentic AI Foundation](https://www.linuxfoundation.org/press/linux-foundation-announces-the-formation-of-the-agentic-ai-foundation)（2025-12-09） | 与 MCP、goose 一起成为 AAIF 首批项目 | 本仓库采用 AGENTS.md 作为统一入口 |

## 3. Nous Research · Hermes Agent

| 资料 | 核心实践（转述） | EvoLoop 落点 |
|---|---|---|
| [Hermes Agent 文档](https://hermes-agent.nousresearch.com/docs/) · [GitHub](https://github.com/NousResearch/hermes-agent)（MIT） | 开源、自托管的个人 Agent；内置“闭环学习”：从经验创建 Skill、使用中改进 Skill、提醒自己持久化知识、跨会话检索、构建用户模型 | Evolve 资产化与复利 |
| Skills 系统（官方文档） | Skill 是“程序性记忆”：记录一类任务的做法；与存放事实与偏好的记忆分开；完成复杂任务后可提议保存为 Skill，使用中发现过时则修补；兼容 agentskills.io 标准；可从社区 Hub 安装，并有安全扫描与隔离 | 资产生命周期；Skill ≠ 记忆；第三方 Skill 视同供应链 |
| 写入审批（社区与文档资料） | Agent 管理 Skill 的写操作可配置为先暂存、经人审查再落地 | EvoLoop“候选 → 人确认 → 已验证 → 可复用”的闸门 |

> EvoLoop 的取舍：吸收“经验自动沉淀为 Skill”的复利机制，但不允许 Agent 自动扩大权限、修改评价规则或把一次成功直接晋级为可复用资产。

## 4. Google

| 资料 | 核心实践（转述） | EvoLoop 落点 |
|---|---|---|
| [Kaggle 5-Day AI Agents Intensive 白皮书](https://cloud.google.com/blog/products/ai-machine-learning/a-devs-guide-to-production-ready-ai-agents)（2025-11 课程，2026-02-26 作为指南公开）| Introduction to Agents（思考-行动-观察循环、编排层、安全框架）· Tools & MCP（标准化工具连接、A2A）· Context Engineering: Sessions & Memory · Agent Quality（评估轨迹而非只看答案；单元测试 + 轨迹分析 + 分阶段上线）· Prototype to Production（会话、长期记忆、认证与权限、实时日志，sandbox → canary → production） | 全体系对应；尤其 B7、§3.9、§3.11 |
| Agent Quality 白皮书 | 可观测性三支柱：日志、追踪、指标；“由外而内”评估层级；LLM-as-a-Judge 与人在回路评估；“Agent Quality Flywheel” | Build §3.7、§3.11 |
| [A methodical approach to agent evaluation](https://cloud.google.com/blog/topics/developers-practitioners/a-methodical-approach-to-agent-evaluation)（2025-11-17） | 以人工评估建立事实基准，再用 LLM 评分扩展，部署前把评委与人工结果对齐；把有价值的交互会话保存为永久测试用例 | Grader 校准；外环回灌 |
| [Driving the Agent Quality Flywheel from Your Coding Agent](https://developers.googleblog.com/driving-the-agent-quality-flywheel-from-your-coding-agent/)（2026-06-30） | 三阶段飞轮 Build & Test → Ship & Monitor → Learn & Refine；由 coding agent 通过一个 Skill 驱动：准备数据 → 运行 → 评分 → … → 定点修复并与基线对比；强调“提议由人批准”，评委不是事实来源 | Build 内环；评测由 Agent 执行、人批准 |
| [The Outer Loop, Insights First](https://developers.googleblog.com/en/the-outer-loop-insights-first-an-ambient-quality-agent-that-diagnoses-your-production-agent/)（2026-10-08） | 上线后真实流量偏离评测集、变更可能悄悄退化；抽样生产会话 → 聚类失败 → 对照完整记录核实 → 新/复发/已解决跟踪 → 根因 → 回灌内环；静态回放无法复现外部状态 | Evolve §4.2 外环 |
| [Gemini CLI Agent Skills](https://geminicli.com/docs/cli/skills/) | 支持 Agent Skills 开放标准；工作区 Skill 可放在 `.gemini/skills/` 或 `.agents/skills/`；GEMINI.md 是常驻上下文，可配置读取 AGENTS.md | Kit 兼容性 |

## 5. 共识与 EvoLoop 的差异化

**共识（四家都在说的事）**：最简结构优先 · 上下文要少而准 · 工具/Skill 是为 Agent 设计的接口 · 评测先行且看轨迹 · 人在回路处理高风险 · 分阶段上线 · 生产反馈回灌。

**EvoLoop 额外坚持的事**：
1. **价值与运行分开**：跑通 ≠ 被采用 ≠ 有净价值，并用三道门分别判断。
2. **人的进化**作为与系统进化并列的目标，并要求证据。
3. **诚实性写进机器校验**，用于开放案例库。
4. **厂商中立**：同一套蓝图、Skill、评测可以跨 Harness 迁移。

## 6. 竞争证据与边界

- [METR](https://metr.org/blog/2026-02-24-uplift-update/)（2026-02-24）指出：随着 AI 工具普及，愿意参与“禁用 AI”对照的开发者变少、任务选择也会偏移，任务级生产力更难测量——这正是 EvoLoop 要求基线、观察窗与竞争解释的原因。
- 安全：[OWASP Top 10 for Agentic Applications 2026](https://genai.owasp.org/top-10-for-agentic-applications-2026/) 是威胁建模参考，不构成认证。

## 7. 开源工具实践：Orca

[Orca](https://github.com/stablyai/orca)（MIT）是并行运行多个编码 Agent 的桌面应用。以下依据 2026-12-23 的源码与内置指南（提交 `ea4c01c`），只读了代码，没有安装运行。

| 做法（转述） | EvoLoop 的取舍 |
|---|---|
| 每个任务可用独立的 git 工作区；派工说明要写清目标、改动、约束、可编辑范围和完成证据；任务编号与每次派发的编号分开 | 采纳：并入运行包和 run_id，不新增模板 |
| 工人做完就报成功，即使测试发现了缺陷；依赖它的任务随即解锁。指南提醒：需要好结果才能继续的任务，应读过报告后再启动 | 只采纳提醒：后续任务看检查结果，不看“完成” |
| 指南建议同时约 4 个工人 | 不采用固定数字，由人的审查能力决定 |
| 新启动的 Agent 默认带跳过权限确认的参数 | 不采纳：使用前先改为需要确认 |

Orca 是可选工具，不是使用 EvoLoop 的前提；编排功能目前标为实验性。

## 8. v1.3 新增：Anthropic 与其客户的公开做法

下面都是转述。除 Orca 外，资料全部由 Anthropic 发布，客户案例也经它挑选，数字是各家自报，**不能当作互相独立的证据**。

| 做法 | 来源 | EvoLoop 落点 |
|---|---|---|
| 先出多个方向的低保真草样，再混合、细化；规格写得越细，不同投入档位的结果越接近 | [Claude Design 设计师的用法](https://claude.com/resources/articles/how-the-product-designer-who-built-claude-design-uses-it-to-explore-ideas-before-building-them)（2026-07-24）· [Spending your effort](https://claude.dev/blog/spending-your-effort/)（2026-09-25） | §2.2 先看粗样 |
| 换用新模型后逐个拆掉运行环境里的部件，看哪些仍然有用；Claude Code 对新一代模型删掉八成以上系统提示词，自家编码评测没有可测的下降 | [Harness design](https://www.anthropic.com/engineering/harness-design-long-running-apps)（2026-03-24）· [New rules of context engineering](https://claude.dev/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models/)（2026-07-24）· [Harnessing Claude's intelligence](https://claude.com/resources/articles/harnessing-claudes-intelligence)（2026-04-02） | §3.2 减法 |
| 审查三轮后请作者重新考虑做法；几轮之后只看新差异；按问题类别报告。审查标准含糊时，核验者容易直接放行 | [Claude Code 团队的代码审查](https://claude.dev/blog/solving-code-review-at-anthropic/)（2026-10-16）· [Multi-agent coordination patterns](https://claude.com/resources/articles/multi-agent-coordination-patterns)（2026-04-10） | §3.6 审查收敛 |
| 修缺陷先写会失败的测试，修的时候不许改测试 | [AI-native SDLC playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook)（2026-08-21） | §3.6 第 4 条 |
| 爬坡前先确认评测噪声小于想要的改进；每轮一处改动；训练集变好而测试集不变就撤回 | [Automating eval design and hillclimbing](https://claude.dev/blog/automating-eval-design-and-hillclimbing/)（2026-10-07） | §3.7 爬坡 |
| ABC Legal：智能体先给建议、由人决定，证明不逊于人之后才自动执行，并继续测量 | [ABC Legal 案例](https://claude.com/resources/articles/how-abc-legal-turned-every-employee-into-a-builder-with-claude-managed-agents)（2026-08-17） | §3.8 逐级放权 |
| Curative：超出标准的报价起初全由人审批，后来逐步放宽，并加了一个审核智能体，它放不过的再由人批 | [Curative 案例](https://claude.com/resources/articles/how-curative-is-building-a-national-provider-network-with-agents-on-claude)（2026-11-10） | §3.8 逐级放权 |
| Balyasny：更强的模型不因此得到更大权限 | [Balyasny 案例](https://claude.com/resources/articles/working-at-the-frontier-how-balyasny-asset-management-evaluates-and-governs-claude-fable-5)（2026-09-17） | §3.8 看风险不看模型 |
| 新的 AI 审查者先走影子模式，自动批准要抽查；智能体的批准不算人的批准，批准只对应一个具体提交 | [Anthropic 的开发安全](https://claude.com/resources/articles/how-anthropic-secures-its-ai-native-software-development-lifecycle)（2026-07-21）· 上面的代码审查一文 | §3.8 抽查与批准 |
| 读不可信内容的智能体不给高权限，动作交给另一个智能体 | [Dynamic workflows](https://claude.dev/blog/a-harness-for-every-task-dynamic-workflows-in-claude-code/)（2026-06-02） | §3.8 读写分开 |
| 定时任务用书签续读、读取失败要写明、发送得到确认再记账、偏好对智能体只读 | [Building effective agent automations](https://claude.dev/blog/building-effective-agent-automations/)（2026-10-08） | §3.10 第 2–5 条 |
| 异常检测用确定性脚本，越过阈值才调用模型 | 上面的 SDLC playbook；[Orca](https://github.com/stablyai/orca) 的定时预检是另一个来源 | §3.10 第 1 条 |
| Warp：改进用的 Skill 定期汇总人的反馈，提一处小修改，走 PR 由人合并 | [Warp 案例](https://claude.com/resources/articles/how-warp-builds-self-improving-agents-on-claude)（2026-08-26）；ABC Legal 的做法相近 | §4.6 反馈变修改 |
| Asana：人人能对当次任务给反馈，只有管理员和编辑能写进长期记忆 | [Asana 案例](https://claude.com/resources/articles/agents-you-can-coach-how-asana-builds-human-agent-teams-with-claude)（2026-09-29） | §4.6 谁能改长期规则 |
| 省下的人工审查时间，用回滚率和事故率作护栏；用量只看作活跃信号 | 上面的代码审查一文 · [Slack 案例](https://claude.com/resources/articles/turning-conversation-into-knowledge-how-slack-builds-human-agent-teams)（2026-08-19）· [Claude Code 成本与 ROI](https://claude.com/resources/articles/how-to-manage-costs-and-demonstrate-roi-for-claude-code-on-google-cloud)（2026-10-27） | §5 省时与护栏 |

**没有采纳，或做法不同的：**

- Claude Code 团队让一部分低风险改动在自动检查全绿后直接合并，不要人批准。那里有合并队列、功能开关和快速回滚；多数个人和小团队没有，所以 EvoLoop 不设为默认。
- 该团队认为没有人需要在脑中保有整个代码库的完整模型，需要时请 AI 现写讲解。这和 EvoLoop 要求人能接管的取向有张力，列为竞争证据。“改哪一块，先请 AI 讲清哪一块”可以作为学习办法。
- Curative 由审核智能体放行大部分加价申请。EvoLoop 允许用 AI 先筛，但凡是规定要人批准的地方，AI 的同意不能代替。
- 用合并数量、代码行数证明价值：不采纳，那是产出，不是净价值。
- 上千智能体协作、自建版本系统、各档模型的价格与选型：与本体系的使用者关系不大，或变化太快，不写进规则。
