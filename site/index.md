---
layout: home
title: AI Builder X
titleTemplate: 构建智能 · 创造价值 · 进化自己

hero:
  name: AI Builder X
  text: 构建智能 · 创造价值 · 进化自己
  tagline: 把你的真实问题和专业判断，交给 AI 一起构建成可运行、可验证的能力，再让现实反馈带着系统和你一起进化。开放、公益，人人可用。
  image:
    src: /logo.svg
    alt: AI Builder X 三飞轮标志
  actions:
    - theme: brand
      text: 15 分钟开始构建
      link: /docs/quickstart
    - theme: alt
      text: 复制启动指令给你的 AI
      link: /templates/launch-prompt
    - theme: alt
      text: GitHub
      link: https://github.com/BruceAIBuilder/ai-builder-evoloop

features:
  - icon: 🧭
    title: ① Blueprint 共绘图纸
    details: 什么值得做？怎样算对？什么绝对不能发生？把意图、验收和边界写成 AI 能执行、别人能接手的图纸。
    link: /engineering#2
    linkText: 了解 Blueprint
  - icon: 🛠️
    title: ② Build 构建与真实运行
    details: 在边界内做出最简充分的东西并真实运行。评测先行，每项检查如实记录为通过、不通过、未检查、工具故障或不适用。
    link: /engineering#3
    linkText: 了解 Build
  - icon: 🔁
    title: ③ Evolve 真实反馈进化
    details: 现实改变了什么？值不值？下一步是继续、修正、回滚、冻结还是停止？把验证过的经验沉淀为可复用的资产。
    link: /engineering#4
    linkText: 了解 Evolve
  - icon: 🤖
    title: 交给任何 AI 都能照着做
    details: AGENTS.md 加上开放标准 Agent Skills。Claude Code、Codex、Gemini CLI、Hermes，或任意网页聊天 AI 都能按三飞轮帮你构建。
    link: /agents
    linkText: 看 AI 读到的入口
  - icon: 📚
    title: 诚实的开放案例库
    details: 按三飞轮模板分享你的实践，按证据分级，CI 拒绝“声称超出证据”的记录。诚实的失败也是好案例。
    link: /cases/
    linkText: 浏览案例
  - icon: 🌍
    title: 公益、开放、属于所有人
    details: 不以商业为目的。文档与案例 CC BY 4.0，Skill 与模板 MIT，任何人都可以使用、改编和贡献。
    link: /contributing
    linkText: 参与贡献
---

<div class="home-sections">

## 现在就开始，选一种方式

<div class="start-grid">
<div class="start-card">

### 用 coding agent

Claude Code · Codex · Gemini CLI

```bash
git clone https://github.com/BruceAIBuilder/ai-builder-evoloop
cd ai-builder-evoloop
# 启动你的 Agent，然后说：
# 「用 evoloop-builder 帮我：（你的真实任务）」
```

Agent 会读取 [AGENTS.md](/agents)，按需加载 [Skills](/skills/evoloop-builder/)。

</div>
<div class="start-card">

### 用支持 Agent Skills 的 Agent

Hermes Agent 等兼容 [Agent Skills 开放标准](https://agentskills.io/specification) 的 Agent

安装仓库 `skills/` 目录中的三个 Skill：

- [evoloop-builder](/skills/evoloop-builder/)：按三飞轮构建
- [evoloop-case-writer](/skills/evoloop-case-writer/)：整理成案例
- [evoloop-case-reviewer](/skills/evoloop-case-reviewer/)：评审案例

</div>
<div class="start-card">

### 用网页版聊天 AI

任何能聊天的 AI 都可以

1. 打开[启动指令](/templates/launch-prompt)，整段复制
2. 粘贴给你的 AI，在末尾写上你的真实任务
3. 跟着 AI 走一遍 Blueprint → Build → Evolve

第一次？先看 [15 分钟跑通第一轮](/docs/quickstart)。

</div>
</div>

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

三个独立的目标，互不抵消：**构建智能 · 创造价值 · 进化自己**。完整体系见[三飞轮工程体系](/engineering)。

## 我们相信

- 人的主体性引导智能。
- 真实价值定义成功。
- 证据驱动进化。
- 简单带来可扩展。
- 知识在实践中复利。

**构建智能的终极目的，是拓展人的潜能。**

## 一起让它走向世界

AI Builder X 是公益、开放的项目。每一位构建者的真实实践，都会让这套方法更可靠，也让更多人和组织能迈出 AI 转型的第一步。

- 做完一次实践？[提交你的案例](/docs/case-protocol)，成功和失败都欢迎。
- 有问题或想法？到 [GitHub Discussions](https://github.com/BruceAIBuilder/ai-builder-evoloop/discussions) 来聊。
- 会英文或其他语言？帮忙翻译文档，让更多人读到。

::: info 当前状态
v0.1 **候选版**。这里的方法是工程设计，尚未经过独立验证。我们打算如何检验它们（包括用本仓库自身），见[路线图](/roadmap)。
:::

</div>
