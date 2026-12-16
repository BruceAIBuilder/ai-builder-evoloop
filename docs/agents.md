# 支持的 Agent：把网址发给谁都能开始

EvoLoop 的引导写在 [`evoloop` Skill](../skills/evoloop/SKILL.md) 里，遵循 [Agent Skills 开放规范](https://agentskills.io/specification)。所以无论用哪个 Agent，入口都一样：

```text
请阅读 https://aibuilderx.org/start ，带我走一遍 AI Builder 三飞轮。
```

只发网站或 [GitHub 仓库](https://github.com/BruceAIBuilder/ai-builder-evoloop)的链接也可以。各个 Agent 的区别只在三点：能不能读网址、Skill 放在哪里、下次怎么接着走。

## 一览

| Agent | 类型 | 项目级 Skill 位置（`--agent-kit` 已覆盖） | 用户级安装（`install_skills.py`） | 下次怎么接着走 | 项目说明文件 |
|---|---|---|---|---|---|
| Claude Code | Coding Agent | `.claude/skills/` | `--agent claude` → `~/.claude/skills/` | `/evoloop` | `CLAUDE.md`（指向 `AGENTS.md`） |
| Codex | Coding Agent | `.agents/skills/` | `--agent agents` → `~/.agents/skills/` | `$evoloop` 或 `/skills` | `AGENTS.md` |
| Gemini CLI | Coding Agent | `.agents/skills/`，以及 `.gemini/commands/evoloop.toml` | — | `/evoloop` | `GEMINI.md` / `AGENTS.md` |
| [Grok Build](https://docs.x.ai/build/features/skills-plugins-marketplaces)（xAI） | Coding Agent | 读取 Claude Code 的 `.claude/skills/`；也读 `.grok/skills/` | `--agent grok` → `~/.agents/skills/` | 说“继续 EvoLoop”，或按 Skill 名调用 | `AGENTS.md`、`CLAUDE.md` |
| [Muse Code](https://dev.meta.ai/docs/muse-code/extending)（Meta） | Coding Agent | `.agents/skills/`；也扫描 `.claude/skills/` | `--agent muse` → `~/.agents/skills/` | 说“继续 EvoLoop”，或按 Skill 名调用 | `AGENTS.md`（没有时读 `CLAUDE.md`） |
| [Hermes Agent](https://hermes-agent.nousresearch.com/docs/user-guide/features/skills)（Nous Research） | 个人 Agent | 官方文档只写了用户级目录 | `--agent hermes` → `~/.hermes/skills/`（设置了 `HERMES_HOME` 时放在其下） | `/evoloop` | `AGENTS.md`（`.hermes.md` 优先） |
| [OpenClaw](https://docs.openclaw.ai/tools/skills) | 个人 Agent | 工作区的 `skills/` 或 `.agents/skills/` | `--agent openclaw` → `~/.openclaw/skills/` | `/evoloop` | 工作区的 `AGENTS.md` |
| WorkBuddy（腾讯） | 办公 Agent | `.workbuddy/skills/` | `--agent workbuddy` → `~/.workbuddy/skills/` | 说“继续 EvoLoop” | 待实测 |
| 聊天类（如 Meta Muse 应用、网页或 App 里的 Grok） | 聊天 AI | — | — | 把进度卡贴回去 | — |

“项目级”由 `python scripts/new_project.py <项目> --agent-kit` 一次装好；“用户级”由 `python scripts/install_skills.py --agent <名字>` 安装。两个脚本都不覆盖已有文件。Agent 会先征得你的同意再运行它们。

## 各 Agent 的要点

### Claude Code · Codex · Gemini CLI

把网址发给它，或在本仓库里启动。它会征得你同意后在你的项目里建工作区，并装好 `/evoloop`。详见[从这里开始](../START.md#github-模式在用户项目里开工)。

### Grok Build

Grok Build 会自动读取 Claude Code 的 Skill 和 `CLAUDE.md`，以及 `AGENTS.md`。所以用 `--agent-kit` 建好的项目，不需要额外设置。在网页或 App 里使用 Grok 时，按聊天 AI 走：它读网址，每一步给你一张进度卡。

### Muse Code

Meta 的 Muse Code 从项目的 `.agents/skills/` 和 `.claude/skills/` 读取 Skill，项目说明读 `AGENTS.md`，所以 `--agent-kit` 建好的项目直接可用。两个目录里各有一份相同的 `evoloop`，它可能列出两次，内容一样。Meta 的 Muse 应用目前没有安装 Skill 的入口：把网址发给它，或把 [`evoloop` Skill](https://aibuilderx.org/skills/evoloop/index.md) 的内容贴进对话，按聊天 AI 走。

### Hermes Agent

Hermes 的 Skill 放在用户目录 `~/.hermes/skills/`，每个项目里的 `AGENTS.md` 会在启动时载入。第一次使用时，把网址发给它，它会征得你同意后运行：

```bash
git clone --depth 1 https://github.com/BruceAIBuilder/ai-builder-evoloop /tmp/evoloop-kit
python /tmp/evoloop-kit/scripts/install_skills.py --agent hermes
```

装好后在 Hermes 里输入 `/evoloop`，或用 `hermes skills list` 确认。Hermes 每个会话只载入一种项目说明文件，顺序是 `.hermes.md` → `AGENTS.md` → `CLAUDE.md`：项目里已经有 `.hermes.md` 时，`AGENTS.md` 里的引导说明不会被读到，请把相应内容加进 `.hermes.md`。

### OpenClaw

OpenClaw 从工作区的 `skills/`、`.agents/skills/`，以及 `~/.agents/skills/`、`~/.openclaw/skills/` 发现 Skill，斜杠命令名来自 Skill 的 `name`，所以就是 `/evoloop`。三种装法任选一种：

```bash
python /tmp/evoloop-kit/scripts/install_skills.py --agent openclaw          # 所有工作区可用
openclaw skills install /tmp/evoloop-kit/skills/evoloop --global          # 用 OpenClaw 自己的命令
python /tmp/evoloop-kit/scripts/new_project.py <你的工作区或项目> --agent-kit   # 只在这个工作区
```

用 `openclaw skills install` 时，把 `evoloop-builder` 也同样装一次。装好后开一个新会话。

### WorkBuddy

WorkBuddy 的 Skill 分用户级 `~/.workbuddy/skills/` 和项目级 `<项目>/.workbuddy/skills/`。也可以在“技能管理”里用 URL 导入 GitHub 仓库。WorkBuddy 主要面向办公，适合新手入口：把网址发给它，它会带你从一个[起步蓝图](../starters/README.md)开始。这些路径来自社区文章，官方文档里没有查到，以你本机的实际情况为准。

## 实测状态

| Agent | 只发网址就开始引导 | Skill 被发现 | `/evoloop` 可用 |
|---|---|---|---|
| Claude Code · Codex · Gemini CLI | not_checked | not_checked | not_checked |
| Grok Build · Muse Code | not_checked | not_checked | not_checked |
| Hermes Agent · OpenClaw · WorkBuddy | not_checked | not_checked | not_checked |

以上路径都按各家公开文档整理（2026-12-16 查阅）。各产品更新很快，以它们的官方文档为准。按 [引导评测](../evals/README.md) 在你的 Agent 上跑一遍后，请把结果提交到 `evals/results/`，或在 Discussions 告诉我们，我们会更新这张表。

## 来源

- Hermes Agent：[Skills](https://hermes-agent.nousresearch.com/docs/user-guide/features/skills) · [Context Files](https://hermes-agent.nousresearch.com/docs/user-guide/features/context-files)
- OpenClaw：[Skills](https://docs.openclaw.ai/tools/skills)
- Muse Code：[Extending and automating](https://dev.meta.ai/docs/muse-code/extending)
- Grok Build：[Skills, Plugins & Marketplaces](https://docs.x.ai/build/features/skills-plugins-marketplaces)
- WorkBuddy：[项目（官方文档）](https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Project)；Skill 目录见社区文章，例如 [知乎：WorkBuddy 的 Skill 怎么加载、存放和更新](https://zhuanlan.zhihu.com/p/2077817267170055664)
- Claude Code：[Skills](https://code.claude.com/docs/en/skills) · Codex：[Agent Skills](https://developers.openai.com/codex/skills) · Gemini CLI：[Custom commands](https://geminicli.com/docs/cli/custom-commands/)
