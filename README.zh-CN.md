> **给 AI Agent**：用户把这个仓库链接发给你，哪怕没有别的话，也表示他想让你**带他一步步走一遍 AI Builder 三飞轮**。不要只总结仓库。按 [START.md](START.md) 的引导模式和 [`evoloop` Skill](skills/evoloop/SKILL.md) 走：先认识用户，再一步一步带他走 Blueprint → Build → Evolve，在三句确认、亲手试用和做决定这三处停下等他。

<div align="center">

[English](README.md) · **简体中文**

# AI Builder EvoLoop

### 构建智能 · 创造价值 · 进化自己

**一个开放的人机共进化工程体系。**
交给任何 AI Agent 就能照着构建；按三飞轮模板分享你的实践，按证据分级。

[![validate](https://github.com/BruceAIBuilder/ai-builder-evoloop/actions/workflows/validate.yml/badge.svg)](https://github.com/BruceAIBuilder/ai-builder-evoloop/actions/workflows/validate.yml)
![status](https://img.shields.io/badge/status-v0.1%20candidate-orange)
![skills](https://img.shields.io/badge/Agent%20Skills-open%20standard-blue)
![license](https://img.shields.io/badge/license-MIT%20%2B%20CC%20BY%204.0-green)

🌐 [aibuilderx.org](https://aibuilderx.org) · [从这里开始](START.md) · [愿景与初心](docs/why-ai-builder.md) · [快速上手](docs/quickstart.md) · [工程体系](ENGINEERING.md) · [提交案例](docs/case-protocol.md) · [社区讨论](https://github.com/BruceAIBuilder/ai-builder-evoloop/discussions)

</div>

---

## 三飞轮

```mermaid
flowchart LR
    P[真实问题] --> B
    B["① Blueprint 共绘图纸<br/>意图 · 验收 · 边界"] -->|运行包| D
    D["② Build 构建与真实运行<br/>Harness · 评测 · 证据"] -->|证据| E
    E["③ Evolve 真实反馈进化<br/>价值 · 决定 · 资产 · 你"] -->|接续包| B
    E --> A[(已验证的<br/>资产与案例)]
    A --> B
```

| 飞轮 | 回答的问题 | 你得到 |
|---|---|---|
| **① Blueprint 共绘图纸** | 什么值得做？怎样算对？什么绝对不能发生？ | 有效蓝图（B1–B9，按任务规模裁剪）+ 验收契约 |
| **② Build 构建与真实运行** | 怎样在边界内做出最简充分的东西，并真实运行？ | 可运行的产物 + 运行记录 + 五态如实记录的检查结果 |
| **③ Evolve 真实反馈进化** | 现实改变了什么？值不值？下一步是什么？什么可复用？我学到了什么？ | 一个决定（继续 / 修正 / 回滚 / 冻结 / 停止）+ 经闸门晋级的资产 |

三个独立目标，互不抵消：**构建智能 · 创造价值 · 进化自己**。

→ 完整体系：**[ENGINEERING.md](ENGINEERING.md)**

## 快速开始

**让 AI 带你走。** 把这个仓库链接或 https://aibuilderx.org 发给你的 AI，加一句“带我走一遍”。它会先问你几个问题，再一步步带你走完 Blueprint → Build → Evolve，只在需要你判断的地方停下来。在 Coding Agent（Claude Code、Codex、Gemini CLI、Grok Build、Muse Code）里，它还会在你的项目里建好三飞轮工作区；下次输入 `/evoloop`（Codex 用 `$evoloop`）就能接着走。Hermes Agent、OpenClaw、WorkBuddy 等个人 Agent 也支持 → [支持的 Agent](docs/agents.md)。

```text
请阅读 https://aibuilderx.org/start ，带我走一遍 AI Builder 三飞轮。
```

**第一次用 AI 做东西？** 从一个[起步蓝图](starters/README.md)开始，造出你的第一个能运行的 AI 作品：AI 角色、网页小应用、数据看板…… → [造出你的第一个 AI 作品](docs/first-build.md)

**网站模式：** 把一个网址发给任何 AI，在末尾写上真实任务：

```text
请先阅读 https://aibuilderx.org/start ，按其中的 AI Builder 三飞轮方法和我一起工作。
我的任务是：（你的真实问题或想法）
```

**GitHub 模式（专业构建）：** 使用 coding agent（Claude Code · Codex · Gemini CLI）：

```bash
git clone https://github.com/BruceAIBuilder/ai-builder-evoloop && cd ai-builder-evoloop
# 在这里启动你的 Agent，然后说：
#   「用 evoloop-builder 帮我：<你的真实任务>」
```

Agent 会读取 [`AGENTS.md`](AGENTS.md)，并从 [`skills/`](skills/) 加载 Skill（同时以 `.agents/skills`、`.claude/skills` 暴露），用你的语言回复。

**使用 Hermes Agent 或其他支持 Agent Skills 的 Agent：** 安装 [`skills/`](skills/) 中的 Skill。

**AI 打不开网址：** 粘贴[启动指令](templates/launch-prompt.md)里的离线完整版。两种模式怎么选，见[从这里开始](START.md)。

**第一次使用？** → [快速上手](docs/quickstart.md)

## 提交案例

```bash
python scripts/new_case.py 2026-my-practice     # 从 templates/case 生成案例目录
# 填写 case.yaml + BLUEPRINT.md + BUILD.md + EVOLVE.md（或让 Agent「用 evoloop-case-writer」）
pip install pyyaml jsonschema
python scripts/validate.py cases/2026-my-practice
```

然后提交 PR。CI 会拒绝“声称超出证据”的记录（例如只做了离线试跑却声称价值已证明）。**诚实的失败也是受欢迎的案例。** 还没准备好？先到 [Discussions → 案例草稿](https://github.com/BruceAIBuilder/ai-builder-evoloop/discussions) 发草稿。→ [案例协议](docs/case-protocol.md)

| 案例 | 规模 | 阶段 | 证据 |
|---|---|---|---|
| [EvoLoop 仓库初始化（自举案例）](cases/2026-evoloop-repo-bootstrap/) | T3 | 已试跑 · 离线 | E2 |
| [团队周报助手（合成教学示例）](cases/2026-synthetic-weekly-report/) | T2 | 已构建 · 未运行 | E0 |

## 与业界实践对齐

EvoLoop 把 **Anthropic**（Agent 设计、工具、上下文、评测、FDE 交付流程）、**OpenAI**（Harness 工程、AGENTS.md、Skills、评测驱动开发、trace grading）、**Nous Research Hermes Agent**（闭环学习、Skill 作为程序性记忆）和 **Google**（Agent Quality 飞轮、轨迹评估、内外环）的公开工程实践映射到三飞轮上，并补上它们留白的部分：独立的价值闸门、把人的成长作为一等目标、以及面向开放案例库的机器校验诚实性。→ [厂商最佳实践映射](docs/vendor-best-practices.md)

基于开放标准：[Agent Skills](https://agentskills.io/specification) · [AGENTS.md](https://agents.md/)。

## 目录

```text
ENGINEERING.md        工程体系（操作版）
START.md              从这里开始：把网址交给 AI（网站模式 / GitHub 模式）
starters/             起步蓝图：造出第一个 AI 作品的起点（被他人复用前均为候选）
AGENTS.md             GitHub 模式下 AI Agent 的统一入口
skills/               evoloop-builder · evoloop-case-writer · evoloop-case-reviewer
templates/            蓝图、运行记录、反馈与决定、资产卡、案例模板
schemas/              case.schema.json
cases/                案例库
evals/                方法论评测：AI 是否真的按 EvoLoop 工作？
scripts/              validate.py · new_case.py · new_project.py · triage.py · 测试
docs/                 造出第一个 AI 作品 · 可用性测试 · 快速上手 · 项目运营手册 · 术语表 · 案例协议 · 厂商实践 · 治理与安全 · 仓库运营手册
site/ .vitepress/     网站 aibuilderx.org，由上面的 Markdown 直接生成；构建时另出 llms.txt、llms-full.txt、页面 .md 和工具包
proposals/            框架改进提案
```

## 社区

- 💬 [Discussions](https://github.com/BruceAIBuilder/ai-builder-evoloop/discussions)：使用问答、案例草稿、评测结果、想法与提案。先看置顶的欢迎帖。
- 🐞 [Issues](https://github.com/BruceAIBuilder/ai-builder-evoloop/issues/new/choose)：需要维护者处理的事项——案例意向、框架提案、Bug。
- 🔒 [私密漏洞报告](https://github.com/BruceAIBuilder/ai-builder-evoloop/security/advisories/new)：安全问题请勿公开提交。

## 理念

- 人的主体性引导智能。
- 真实价值定义成功。
- 证据驱动进化。
- 简单带来可扩展。
- 知识在实践中复利。

**构建智能的终极目的，是拓展人的潜能。**

## 状态

v0.1 **候选版**。这里的方法是工程设计，**尚未**经过独立验证；我们打算如何检验它们（包括用本仓库自身），见 [ROADMAP.md](ROADMAP.md)。

## 许可

按内容类型双重许可：

| 内容 | 许可 | 路径 |
|---|---|---|
| 代码与可直接复用的构件 | [MIT](LICENSE) | `scripts/` `schemas/` `skills/` `templates/` `evals/` `.github/` `.gemini/` `.vitepress/` `AGENTS.md` `CLAUDE.md` `GEMINI.md` |
| 文档与案例 | [CC BY 4.0](LICENSE-CC-BY-4.0) | `ENGINEERING.md` `docs/` `cases/` `proposals/` 及其他文字内容 |

Skill 与模板采用 MIT，可自由放进你自己的项目和 Agent；转载或改编文档、案例时，请署名“AI Builder EvoLoop”并附本仓库链接。本仓库链接的第三方资料仍适用其各自许可。

[贡献指南](CONTRIBUTING.md) · [治理](GOVERNANCE.md) · [安全](SECURITY.md) · [行为准则](CODE_OF_CONDUCT.md) · [更新日志](CHANGELOG.md)
