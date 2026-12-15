---
layout: home
title: AI Builder X
titleTemplate: Build Intelligence. Create Value. Evolve Yourself.

hero:
  name: AI Builder X
  text: Build Intelligence. Create Value. Evolve Yourself.
  tagline: Turn your real problems and expert judgment into working, verifiable AI capabilities, then let real-world feedback evolve both the system and you. Open, non-profit, and for everyone.
  image:
    src: /logo.svg
    alt: AI Builder X triple-flywheel mark
  actions:
    - theme: brand
      text: Read the overview
      link: /en/overview
    - theme: alt
      text: Hand it to your AI agent
      link: /agents
    - theme: alt
      text: GitHub
      link: https://github.com/BruceAIBuilder/ai-builder-evoloop

features:
  - icon: 🧭
    title: ① Blueprint
    details: What's worth building, what counts as right, what must never happen? Write intent, acceptance and boundaries as a blueprint an AI can execute and a person can take over.
  - icon: 🛠️
    title: ② Build
    details: Build the simplest sufficient thing and run it for real, within bounds. Evals first; every check recorded honestly as pass, fail, not checked, tool error or not applicable.
  - icon: 🔁
    title: ③ Evolve
    details: What changed in reality, and was it worth it? Decide to continue, revise, roll back, freeze or stop, and turn verified experience into reusable assets.
  - icon: 🤖
    title: Works with any AI
    details: AGENTS.md plus open-standard Agent Skills. Claude Code, Codex, Gemini CLI, Hermes, or any chat assistant can build with you the EvoLoop way.
    link: /skills/evoloop-builder/
    linkText: See the skills
  - icon: 📚
    title: An honest case registry
    details: Share your practice with the triple-flywheel template, graded by evidence. CI rejects records that claim more than their evidence. Honest failures are welcome.
  - icon: 🌍
    title: Non-profit and open
    details: No commercial purpose. Docs and cases under CC BY 4.0, skills and templates under MIT. Use, adapt and contribute freely.
---

<div class="home-sections">

## Start now

```bash
git clone https://github.com/BruceAIBuilder/ai-builder-evoloop && cd ai-builder-evoloop
# start your coding agent (Claude Code · Codex · Gemini CLI) here, then say:
#   "Use evoloop-builder to help me <your real task>"
```

The agent reads [AGENTS.md](/agents) and loads [skills](/skills/evoloop-builder/) on demand. It replies in your language. With Hermes Agent or any Agent Skills–compatible agent, install the skills from the repository's `skills/` folder.

::: info Language
Most documentation is written in Chinese for now; the [overview](/en/overview), [AGENTS.md](/agents) and the skills are in English. English translations are among the most welcome contributions.
:::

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

## What we believe

- Human agency guides intelligence.
- Real-world value defines success.
- Evidence drives evolution.
- Simplicity enables scalability.
- Knowledge compounds through practice.

**The ultimate purpose of building intelligence is to expand human potential.**

::: info Status
v0.1 **candidate**. The methods here are engineering designs that have not yet been independently validated; see the [roadmap](/roadmap) for how we plan to test them.
:::

</div>
