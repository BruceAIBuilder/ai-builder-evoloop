# AI Builder EvoLoop

### Build Intelligence. Create Value. Evolve Yourself.

**An open engineering system for human–AI co-evolution — hand it to any AI agent and build with it; submit your practice as an evidence-graded case.**

**一个开放的 AI 三飞轮工程体系：交给任何 AI Agent 就能照着构建；按三飞轮模板提交你的实践，按证据分级。**

[![validate](https://github.com/BruceAIBuilder/ai-builder-evoloop/actions/workflows/validate.yml/badge.svg)](https://github.com/BruceAIBuilder/ai-builder-evoloop/actions/workflows/validate.yml)
![status](https://img.shields.io/badge/status-v0.1%20candidate-orange)
![skills](https://img.shields.io/badge/Agent%20Skills-open%20standard-blue)

---

## The Triple Flywheel · 三飞轮

```mermaid
flowchart LR
    P[真实问题 · Real problem] --> B
    B["① Blueprint 共绘图纸<br/>intent · acceptance · boundaries"] -->|run package| D
    D["② Build 构建与真实运行<br/>harness · evals · evidence"] -->|evidence| E
    E["③ Evolve 真实反馈进化<br/>value · decision · assets · you"] -->|continuation| B
    E --> A[(Verified assets & cases<br/>资产与案例库)]
    A --> B
```

| Flywheel | Question it answers | You get |
|---|---|---|
| **Blueprint** 共绘图纸 | What's worth building, what counts as right, what must never happen? | An effective blueprint (B1–B9, sized to the task) + acceptance contract |
| **Build** 构建与真实运行 | How do we build the simplest sufficient thing and run it for real, within bounds? | A working artifact + traces + checks in five honest states |
| **Evolve** 真实反馈进化 | What changed in reality, was it worth it, what's next, what's reusable, what did *I* learn? | A decision (continue / revise / rollback / freeze / stop) + gated assets |

Three independent goals that never offset each other: **Build Intelligence · Create Value · Evolve Yourself**.

→ Full system: **[ENGINEERING.md](ENGINEERING.md)** (中文)

## Quick start · 快速开始

**With a coding agent (Claude Code · Codex · Gemini CLI):**

```bash
git clone https://github.com/BruceAIBuilder/ai-builder-evoloop && cd ai-builder-evoloop
# start your agent here, then say:
#   "Use evoloop-builder to help me <your real task>"
#   「用 evoloop-builder 帮我：<你的真实任务>」
```

The agent reads [`AGENTS.md`](AGENTS.md) and loads skills from [`skills/`](skills/) (exposed at `.agents/skills` and `.claude/skills`).

**With Hermes Agent or any Agent Skills–compatible agent:** install the skills in [`skills/`](skills/).

**With a chat assistant:** paste [`templates/launch-prompt.md`](templates/launch-prompt.md).

**First time?** → [15-minute quickstart · 15 分钟跑通第一轮](docs/quickstart.md)

## Submit a case · 提交案例

```bash
python scripts/new_case.py 2026-my-practice     # scaffold from templates/case
# fill case.yaml + BLUEPRINT.md + BUILD.md + EVOLVE.md (or ask your agent: "use evoloop-case-writer")
pip install pyyaml jsonschema
python scripts/validate.py cases/2026-my-practice
```

Then open a PR. CI rejects records that claim more than their evidence (e.g. "value proven" on an offline trial). **Honest failures are welcome cases.** → [Case protocol · 案例协议](docs/case-protocol.md)

| Case | Scale | Stage | Evidence |
|---|---|---|---|
| [EvoLoop repo bootstrap（自举）](cases/2026-evoloop-repo-bootstrap/) | T3 | trialed · offline | E2 |
| [团队周报助手（合成教学示例）](cases/2026-synthetic-weekly-report/) | T2 | built · not run | E0 |

## Aligned with industry practice · 与业界实践对齐

EvoLoop maps public engineering practices from **Anthropic** (agent design, tools, context, evals, FDE delivery process), **OpenAI** (harness engineering, AGENTS.md, skills, eval-driven development, trace grading), **Nous Research Hermes Agent** (closed learning loop, skills as procedural memory), and **Google** (Agent Quality flywheel, trajectory evaluation, inner/outer loops) onto the three flywheels, and adds what they leave open: separate value gates, human growth as a first-class goal, and machine-checked honesty for an open case registry. → [docs/vendor-best-practices.md](docs/vendor-best-practices.md)

Built on open standards: [Agent Skills](https://agentskills.io/specification) · [AGENTS.md](https://agents.md/).

## Repository map · 目录

```text
ENGINEERING.md        engineering system (operational edition)   工程体系
AGENTS.md             entry point for every AI agent               Agent 入口
skills/               evoloop-builder · evoloop-case-writer · evoloop-case-reviewer
templates/            blueprints, run record, feedback & decision, asset card, case template
schemas/              case.schema.json
cases/                submitted practice cases                     案例库
evals/                does an AI actually follow EvoLoop?          方法论评测
scripts/              validate.py · test_validator.py · new_case.py
docs/                 quickstart · case protocol · vendor practices · governance · operations
proposals/            framework change proposals                   改进提案
```

## Philosophy · 理念

- Human agency guides intelligence. 人的主体性引导智能。
- Real-world value defines success. 真实价值定义成功。
- Evidence drives evolution. 证据驱动进化。
- Simplicity enables scalability. 简单带来可扩展。
- Knowledge compounds through practice. 知识在实践中复利。

**The ultimate purpose of building intelligence is to expand human potential.**

## Status · 状态

v0.1 **candidate**. The methods here are engineering designs that have **not** yet been independently validated; see [ROADMAP.md](ROADMAP.md) for how we plan to test them — including with this repo itself.

## License · 许可

Dual-licensed by content type · 按内容类型双重许可：

| What · 内容 | License · 许可 | Paths · 路径 |
|---|---|---|
| Code and reusable building blocks · 代码与可直接复用的构件 | [MIT](LICENSE) | `scripts/` `schemas/` `skills/` `templates/` `evals/` `.github/` `.gemini/` `AGENTS.md` `CLAUDE.md` `GEMINI.md` |
| Documentation and cases · 文档与案例 | [CC BY 4.0](LICENSE-CC-BY-4.0) | `ENGINEERING.md` `docs/` `cases/` `proposals/` and all other prose · 及其他文字内容 |

Skills and templates are MIT so you can drop them into your own projects and agents freely. When you reuse the docs or cases, credit "AI Builder EvoLoop" with a link to this repository. Third-party materials that are linked keep their own licenses.

Skill 与模板采用 MIT，可自由放进你自己的项目和 Agent；转载或改编文档、案例时，请署名“AI Builder EvoLoop”并附本仓库链接。本仓库链接的第三方资料仍适用其各自许可。

[Contributing](CONTRIBUTING.md) · [Governance](GOVERNANCE.md) · [Security](SECURITY.md) · [Code of Conduct](CODE_OF_CONDUCT.md) · [Changelog](CHANGELOG.md)
