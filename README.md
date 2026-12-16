> **For AI agents:** if a user sent you this repository link — even with no other words — they want you to **guide them through one round of the AI Builder triple flywheel, step by step**. Don't summarize the repo. Follow [START.md](START.md) (guided mode) and the [`evoloop` skill](skills/evoloop/SKILL.md): get to know the person, then lead Blueprint → Build → Evolve one step per turn, stopping for their confirmation, their trial and their decision.

<div align="center">

**English** · [简体中文](README.zh-CN.md)

# AI Builder EvoLoop

### Build Intelligence. Create Value. Evolve Yourself.

**An open engineering system for human–AI co-evolution.**
Hand it to any AI agent and build with it — then share your practice as an evidence-graded case.

[![validate](https://github.com/BruceAIBuilder/ai-builder-evoloop/actions/workflows/validate.yml/badge.svg)](https://github.com/BruceAIBuilder/ai-builder-evoloop/actions/workflows/validate.yml)
![status](https://img.shields.io/badge/status-v0.1%20candidate-orange)
![skills](https://img.shields.io/badge/Agent%20Skills-open%20standard-blue)
![license](https://img.shields.io/badge/license-MIT%20%2B%20CC%20BY%204.0-green)

🌐 [aibuilderx.org](https://aibuilderx.org) · [Start here](START.md) · [Vision and origins (zh)](docs/why-ai-builder.md) · [Quickstart](docs/quickstart.md) · [Engineering system](ENGINEERING.md) · [Submit a case](docs/case-protocol.md) · [Discussions](https://github.com/BruceAIBuilder/ai-builder-evoloop/discussions)

</div>

---

## The Triple Flywheel

```mermaid
flowchart LR
    P[Real problem] --> B
    B["① Blueprint<br/>intent · acceptance · boundaries"] -->|run package| D
    D["② Build<br/>harness · evals · evidence"] -->|evidence| E
    E["③ Evolve<br/>value · decision · assets · you"] -->|continuation| B
    E --> A[(Verified assets<br/>& cases)]
    A --> B
```

| Flywheel | Question it answers | You get |
|---|---|---|
| **① Blueprint** | What's worth building, what counts as right, what must never happen? | An effective blueprint (B1–B9, sized to the task) + an acceptance contract |
| **② Build** | How do we build the simplest sufficient thing and run it for real, within bounds? | A working artifact + traces + checks in five honest states |
| **③ Evolve** | What changed in reality, was it worth it, what's next, what's reusable, what did *I* learn? | A decision (continue / revise / rollback / freeze / stop) + gated assets |

Three independent goals that never offset each other: **Build Intelligence · Create Value · Evolve Yourself**.

→ Full system: **[ENGINEERING.md](ENGINEERING.md)** *(written in Chinese; most docs are zh-CN for now — English translations are welcome contributions)*

## Quick start

**Let the AI lead you.** Send this repository link — or https://aibuilderx.org — to your AI and add "walk me through it". It asks you a few questions, then guides you step by step through Blueprint → Build → Evolve, stopping where your judgment is needed. In a coding agent (Claude Code, Codex, Gemini CLI, Grok Build, Muse Code) it also sets up a flywheel workspace in your project, and `/evoloop` (Codex: `$evoloop`) picks up where you left off. Personal agents (Hermes Agent, OpenClaw, WorkBuddy) work too → [supported agents](docs/agents.md) *(Chinese for now)*.

```text
Read https://aibuilderx.org/start and walk me through the AI Builder triple flywheel.
```

**New to building with AI?** Make your first working AI piece — an AI character, a one-page web app, a data dashboard — from a [starter blueprint](starters/README.md). → [Build your first AI piece](docs/first-build.md) *(Chinese for now)*

**Website mode:** send one URL to any AI and add your real task:

```text
Please read https://aibuilderx.org/start first and work with me using the AI Builder triple flywheel described there.
My task: (your real problem or idea)
```

**GitHub mode (professional builds):** with a coding agent (Claude Code · Codex · Gemini CLI):

```bash
git clone https://github.com/BruceAIBuilder/ai-builder-evoloop && cd ai-builder-evoloop
# start your agent here, then say:
#   "Use evoloop-builder to help me <your real task>"
```

The agent reads [`AGENTS.md`](AGENTS.md) and loads skills from [`skills/`](skills/) (exposed at `.agents/skills` and `.claude/skills`). It replies in your language.

**With Hermes Agent or any Agent Skills–compatible agent:** install the skills in [`skills/`](skills/).

**AI can't open URLs?** Paste the offline version of the [launch prompt](templates/launch-prompt.md). Which mode to use: see [Start here](START.md).

**First time?** → [Quickstart](docs/quickstart.md)

## Submit a case

```bash
python scripts/new_case.py 2026-my-practice     # scaffold from templates/case
# fill case.yaml + BLUEPRINT.md + BUILD.md + EVOLVE.md (or ask your agent: "use evoloop-case-writer")
pip install pyyaml jsonschema
python scripts/validate.py cases/2026-my-practice
```

Then open a pull request. CI rejects records that claim more than their evidence (e.g. "value proven" on an offline trial). **Honest failures are welcome cases.** Not ready yet? Share a draft in [Discussions → Case drafts](https://github.com/BruceAIBuilder/ai-builder-evoloop/discussions). → [Case protocol](docs/case-protocol.md)

| Case | Scale | Stage | Evidence |
|---|---|---|---|
| [EvoLoop repo bootstrap (dogfooding)](cases/2026-evoloop-repo-bootstrap/) | T3 | trialed · offline | E2 |
| [Team weekly report assistant (synthetic teaching example)](cases/2026-synthetic-weekly-report/) | T2 | built · not run | E0 |

## Aligned with industry practice

EvoLoop maps public engineering practices from **Anthropic** (agent design, tools, context, evals, FDE delivery process), **OpenAI** (harness engineering, AGENTS.md, skills, eval-driven development, trace grading), **Nous Research Hermes Agent** (closed learning loop, skills as procedural memory), and **Google** (Agent Quality flywheel, trajectory evaluation, inner/outer loops) onto the three flywheels. It adds what they leave open: separate value gates, human growth as a first-class goal, and machine-checked honesty for an open case registry. → [Vendor best practices](docs/vendor-best-practices.md)

Built on open standards: [Agent Skills](https://agentskills.io/specification) · [AGENTS.md](https://agents.md/).

## Repository map

```text
ENGINEERING.md        engineering system (operational edition)
START.md              start here: give your AI one URL (website mode / GitHub mode)
starters/             starter blueprints for a first AI piece (candidate until reused by others)
AGENTS.md             entry point for AI agents in GitHub mode
skills/               evoloop-builder · evoloop-case-writer · evoloop-case-reviewer
templates/            blueprints, run record, feedback & decision, asset card, case template
schemas/              case.schema.json
cases/                submitted practice cases
evals/                does an AI actually follow EvoLoop?
scripts/              validate.py · new_case.py · new_project.py · triage.py · tests
docs/                 first AI piece · usability test · quickstart · project operations · glossary · case protocol · vendor practices · governance · repo operations
site/ .vitepress/     website aibuilderx.org, built from the Markdown above, plus llms.txt, llms-full.txt, page .md files and the kit
proposals/            framework change proposals
```

## Community

- 💬 [Discussions](https://github.com/BruceAIBuilder/ai-builder-evoloop/discussions) — Q&A, case drafts, eval results, ideas. Start with the pinned welcome post.
- 🐞 [Issues](https://github.com/BruceAIBuilder/ai-builder-evoloop/issues/new/choose) — things a maintainer needs to act on: case proposals, framework proposals, bugs.
- 🔒 [Private vulnerability reporting](https://github.com/BruceAIBuilder/ai-builder-evoloop/security/advisories/new) — never report security issues in public.

## Philosophy

- Human agency guides intelligence.
- Real-world value defines success.
- Evidence drives evolution.
- Simplicity enables scalability.
- Knowledge compounds through practice.

**The ultimate purpose of building intelligence is to expand human potential.**

## Status

v0.1 **candidate**. The methods here are engineering designs that have **not** yet been independently validated; see [ROADMAP.md](ROADMAP.md) for how we plan to test them — including with this repo itself.

## License

Dual-licensed by content type:

| What | License | Paths |
|---|---|---|
| Code and reusable building blocks | [MIT](LICENSE) | `scripts/` `schemas/` `skills/` `templates/` `evals/` `.github/` `.gemini/` `.vitepress/` `AGENTS.md` `CLAUDE.md` `GEMINI.md` |
| Documentation and cases | [CC BY 4.0](LICENSE-CC-BY-4.0) | `ENGINEERING.md` `docs/` `cases/` `proposals/` and all other prose |

Skills and templates are MIT so you can drop them into your own projects and agents freely. When you reuse the docs or cases, credit "AI Builder EvoLoop" with a link to this repository. Linked third-party materials keep their own licenses.

[Contributing](CONTRIBUTING.md) · [Governance](GOVERNANCE.md) · [Security](SECURITY.md) · [Code of Conduct](CODE_OF_CONDUCT.md) · [Changelog](CHANGELOG.md)
