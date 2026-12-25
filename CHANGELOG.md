# Changelog

## Unreleased

### Added
- **Engineering system v1.3-candidate** (owner request of 2026-12-24, [proposal](proposals/2026-feedback-and-autonomy.md), on trial): rough drafts before locking acceptance (§2.2); trimming rules after a model upgrade (§3.2); reviews that converge (§3.6); autonomy raised per task type from a record, and approvals that cover one version (§3.8); five rules for scheduled runs (§3.10); feedback turned into one reviewed edit at a time (§4.6). Two small additions: score noise in hillclimbing (§3.7) and saved hours read with rework and rollbacks (§5). Optional lines in `templates/run-package.md` and `templates/change-request.md`; `evoloop` and `evoloop-builder` 0.3.0; eval cases M12–M18 and J12 (`not_run`); sources in `docs/vendor-best-practices.md` §8. No new framework term, numbered concept or required field; definitions, B1–B9, gates, decisions and invariants unchanged.
- **Engineering system v1.2-candidate** (owner request of 2026-12-23, [proposal](proposals/2026-parallel-build.md), on trial): three rules for S3 parallel building in `ENGINEERING.md` §3.2 — done is not passed; one run package per worker; a person's review capacity sets the parallel limit. Optional block in `templates/run-package.md`; `evoloop-builder` 0.2.0; eval cases M09–M11 (`not_run`); Orca and two vendor sources in `docs/vendor-best-practices.md`. No new framework term, numbered concept or required field; definitions, B1–B9, gates and decisions unchanged.
- **快速构建 Explore** (owner request of 2026-12-19, [proposal](proposals/2026-explore-quick-build.md)): a second way in, next to starter blueprints — try a working piece first, then copy one paragraph to your AI to make your own version.
  - `/explore/` (`explore/README.md`): gallery of works with live synthetic demos; nav item "快速构建", sidebar group, a home-page section; `explore/TEMPLATE.md` explains how to list a work.
  - First work: **认知之镜 V5.0** (`explore/cognitive-mirror/`): the blueprint in full (also served as `/explore/cognitive-mirror/blueprint.md` for agents), a work page with two remix paths (use it on yourself / adapt the method), boundaries and status (candidate). The public demo (`site/public/explore/cognitive-mirror/demo.html`) is a made-up team lead, not the author's own page.
  - `ExploreGallery.vue` and `ExploreWork.vue` (demo in a sandboxed iframe: scripts and downloads only), data from `explore/works.data.ts`.
  - `scripts/validate.py` checks Explore works (fields, demo file exists, `demo_synthetic: true`, `derived_from` exists, the same "verified needs ≥3 reuse records" gate as starters); 6 negative tests in `scripts/test_validator.py`. `llms.txt` lists Explore works; journey feedback accepts `starter=cognitive-mirror`.
- **Journey feedback in the guided journey** (phase 2 of the site's Evolve flywheel): `evoloop` skill 0.2.0, rule 9 — after a round, a give-up or being stuck twice on one step, the AI asks once whether the person wants to leave journey feedback, lets them correct the choices, and gives only a prefilled link to `/feedback#journey?…`; the person submits it. Same note in `START.md` and `docs/first-build.md`. Eval cases J09–J11 (show first, link only, never submit; once only; not mid-journey).
- `scripts/export_feedback.py`: turns the `/admin` download into a [feedback export](schemas/feedback-export.schema.json) for `scripts/triage.py` (journey feedback = uses, prompt copies = opportunities; spam and hidden items left out). Tests in `scripts/test_tools.py`.
- `/evolve` and `/en/evolve` — "你说，我们改了 / You said, we changed": a dated public log of changes made because of feedback, linked from the home-page closing block; weekly triage steps in `site/README.md`.

### Changed
- The site's "构建回执 / build receipt" is renamed **旅程反馈 / journey feedback** so it is not confused with the method's [build receipt](templates/build-receipt.md) template (no new framework term). Prefill links use `#journey?`; `#receipt?` still works. A prefilled form now says the AI filled it and the person should check it.
- Planned `send_receipt.py` dropped: the person always submits on the page, so no agent ever sends feedback.

### Added (feedback system, first release)
- **The site's own Evolve flywheel** (owner decisions of 2026-12-16): the website now collects feedback so it can evolve like any EvoLoop project.
  - `worker/` + `wrangler.jsonc`: a small Worker behind `/api/*` with a D1 database (`aibuilderx-feedback`, created on first deploy) and a rate-limit binding; `deploy.yml` applies `worker/migrations/` after each deploy. Static pages are still served directly as assets.
  - `/feedback` and `/en/feedback`: a message board (reviewed before it is shown; public only with the writer's consent and the maintainer's approval; maintainer replies) and a 30-second build receipt that an AI can prefill through the URL fragment.
  - "Did this page help?" under every doc page; `/admin` review page (noindex, behind the `ADMIN_TOKEN` secret) with moderation, replies, a 30-day summary and a JSON export for weekly triage.
  - Aggregate counters only: home-page prompt copies and reads of `llms.txt`, `llms-full.txt`, `start.md` and the kit by tool family. No cookies, no IP addresses, dates to the day, free text masked on arrival. Cookie-less Cloudflare Web Analytics is switched on in the dashboard (see `site/README.md`).

### Changed
- Home pages: the closing line becomes the site's flywheel ("构建、反馈、进化，一圈一圈，生生不息。" / "Build, feed back, evolve, round after round.") above a feedback block; the "For AI agents" note moves to the end as fine print; the status note names both versions (site and kit v0.1, engineering system v1.1); YonWork and WorkBuddy are no longer listed on the home page (WorkBuddy support in `docs/agents.md` and the scripts is unchanged).

### Added (earlier, same release)
- **More agents** (owner request of 2026-12-16): `docs/agents.md` maps where Grok Build, Muse Code, Hermes Agent, OpenClaw and WorkBuddy (plus Claude Code, Codex, Gemini CLI) look for skills and project instructions, how each installs, and how to resume. `scripts/install_skills.py --agent hermes|openclaw|workbuddy|agents|claude|muse|grok` installs the two guide skills user-wide (never overwrites; tests added). `new_project.py --agent-kit` also writes `.workbuddy/skills/`. Real-agent discovery is not yet checked.
- **Guided journey — a bare link starts it** (owner decisions of 2026-12-16, recorded in `proposals/2026-first-success.md`):
  - `skills/evoloop`: the AI leads one round step by step (0 know the person → 1 real problem → 2 blueprint → 3 build → 4 real use → 5 evolve → 6 keep and next round), one step per turn, stopping for the three-sentence confirmation, the person's own trial and their decision. `STATUS.md` (coding agents) or a progress card (chat AIs) is the bookmark.
  - `START.md`, both READMEs, `AGENTS.md`, the home pages and `llms.txt`: a link to the site or the repository, even with no other words, means "guide me".
  - `scripts/new_project.py --agent-kit`: installs `evoloop` and `evoloop-builder` into the project's `.claude/skills/` and `.agents/skills/` and writes `.gemini/commands/evoloop.toml`, so `/evoloop` (Codex: `$evoloop`) resumes; never overwrites. Tests added.
  - `templates/continuation-package.md`: a chat progress card; `templates/project/STATUS.md`: current step and open question.
  - `evals/methodology/guided-journey.yaml` (J01–J08) and trigger tests for `evoloop`.
  - Starter blueprints for a first AI piece (`ai-character`, `web-mini-app`, `doc-qa-bot`, `first-skill`) and runnable work scenes (`work-cockpit`, `data-dashboard`, `ppt-builder`). All `candidate`, examples synthetic.
  - Home page: two large entry cards (AI novice → AI Builder) joined by an animated "level up" arrow (`HeroPaths.vue`; respects reduced motion).

### Changed
- `recipes/` renamed `starters/` (起步蓝图) with `category: ai-work | work-scene`; validator checks the category; `/recipes/*` redirects to `/starters/*` (`site/public/_redirects`).
- `docs/first-build.md` rewritten for AI novices; `docs/quickstart.md` and `docs/usability-test.md` drop the 15-minute promise; the usability test now covers both entries.
- ROADMAP 90-day plan updated.

### Removed
- `docs/team.md` and every team entry; `/docs/team` redirects to the novice page.

### Earlier in this release
- First success before everything else (proposal `proposals/2026-first-success.md`, approved by the owner on 2026-12-15 except the localized tool chain):
  - `recipes/`: five ready-to-use recipes (meeting notes → to-dos, notes → weekly report, points → customer email draft, public sources → brief, notes → study cards), a template and an index. All `candidate`; examples are synthetic. `scripts/validate.py` checks recipes and refuses `verified` without ≥3 reuse records and a passing test, and refuses high-risk recipes; 4 new negative tests.
  - `docs/first-build.md` (build one now, one screen) and `docs/team.md` (bring it to your team in two weeks).
  - `docs/usability-test.md`: the 15-minute usability test protocol (10 non-technical participants, pass = ≥7 usable within 15 minutes, day-7 follow-up).
  - `evals/`: R2 control-arm protocol (`kit` vs `control`, 3 runs each, blind judging, raw counts) and `evals/results/README.md`; cases A30, A31, U07 (plain language, recipe first, codes only when the user uses them).
  - Concept budget in `AGENTS.md` mode D; 90-day plan in `ROADMAP.md`.
- Evolve you can operate, from the first T2 practice: overridable default decision table (`templates/decision-rules.md`), change requests for the blueprint **or** the build mechanism (`templates/change-request.md`, ENGINEERING §4.9 meta loop), weekly review, privacy-first `schemas/feedback-export.schema.json` with a synthetic example, and `scripts/triage.py` (metrics, count consistency, small-sample rule, routing, suggested decision; a person decides).
- Build for coding agents: `templates/run-package.md` (writable / read-only / forbidden areas, executable specs, trace table, step order with exit checks, walkthrough), `templates/build-receipt.md`, `templates/build-questions.md` ("write the question, continue on the most conservative reading"); "test the testers" in ENGINEERING §3.7 and the Build reference.
- `scripts/new_project.py` + `templates/project/`: the triple-flywheel layout (01-blueprint / 02-build / 03-evolve, AGENTS.md, STATUS.md, ledger) in a user's project; never overwrites.
- `docs/project-operations.md` (three loops, eight steps per round, what feedback changes, no-baseline and small-sample rules), `docs/glossary.md` (numbering, the four status vocabularies, synonyms), checkable rights rules in governance §7.
- T3 section in the full blueprint; no-baseline back-fill protocol in ENGINEERING §4.4.
- `scripts/test_tools.py` (27 checks, run in CI) for the project tools.
- Proposal `proposals/2026-practice-feedback-r1.md`: `EL-` prefixes, two AI subjects in system products, mixed scale notation, domain-method overlay, case series.
- One URL for AI agents: `START.md` (`/start`) explains website mode (any AI that reads web pages, for most building tasks) and GitHub mode (coding agents, for professional builds), the first turn, the reading order and the hard rules. The launch prompt, quickstart and READMEs now start from it.
- Website files for AI agents, generated at build time: `/llms.txt`, `/llms-full.txt` (the working method in one file), a `.md` version of every page with absolute links, and `/kit/evoloop-kit.zip`; `<link rel="alternate">` on every page; `robots.txt` with content signals `search=yes, ai-input=yes, ai-train=no`; `_headers` for UTF-8 text and CORS.
- `evals/methodology/single-url.yaml`: first-turn tests for an agent given only the website URL.

### Changed
- Home page (zh/en): three entries (build one now · bring it to your team · professional build) and the recipes lead; "每个人都可以成为 AI Builder" is kept unchanged; the two-modes and "what one turn gives you" sections move out (the start page keeps both). Navigation adds 马上做一个 · 配方 · 带团队 · 专业构建.
- `evoloop-builder` Skill and `START.md`: offer a matching recipe first; with T0/T1 and new users, apply every rule but speak plainly, without framework codes or jargon.
- `docs/quickstart.md`: ends with a usable assistant and a one-week decision instead of a case draft; plain language; case submission optional.
- Proposal `2026-practice-feedback-r1`: items 1–3 deferred until ≥2 external T2/T3 cases; item 5 kept as optional.
- Home page (zh/en) leads with the one-URL start, keeps "每个人都可以成为 AI Builder" unchanged, adds website mode vs GitHub mode and what one turn of the flywheel produces. "Why now", "endless renewal", "value is the only test" and "three propositions" move to the vision page, renamed **愿景与初心** (Vision and origins) in the navigation; its URL is unchanged.
- Site links to `skills/*/assets/*.md` now open the identical template page.
- Launch prompt v2 (`templates/launch-prompt.md`): quick start that gives the AI one entry point, the repository URL; six scenario cards (personal first build, team value stream, building skills/agents, reviewing an existing AI solution, writing a case, learning and mentoring), an offline full version, and an English quick start.
- `docs/why-ai-builder.md` — philosophy page: endless renewal (生生不息), human–AI collaboration, AI Builder triple flywheel and the three capabilities (steering, building, evolving), value as the only test; 7 public research sources cited and paraphrased.
- Website: new AI Builder X logo (owner-provided) with light/dark variants, warm orange brand palette, animated triple-flywheel diagram, rewritten zh/en home pages around the philosophy.
- Website https://aibuilderx.org (VitePress): built directly from the repository Markdown, zh-CN + English home pages, Chinese-aware local search, lazily loaded Mermaid diagrams, links to non-page files resolved to GitHub. Deploys to Cloudflare Workers static assets (`wrangler.jsonc`); CI builds the site on every PR. Brand: AI Builder X.
- `deploy` workflow: GitHub Actions deploys the site to Cloudflare on every push to `main`; custom domains `aibuilderx.org` and `www.aibuilderx.org` are declared in `wrangler.jsonc`.

### Changed
- Homepage is now bilingual: `README.md` (English, default) and `README.zh-CN.md` (Chinese), with a language switcher; adds a Community section (Discussions, Issues, private vulnerability reporting).
- `AGENTS.md`: both READMEs must be changed together.

## v0.1.0-candidate — 2026-12-14 (initialization, pending owner review)

### Added
- `ENGINEERING.md` — AI 三飞轮工程体系 Operational Edition v1.1-candidate (based on Engineering Framework v1.0 Candidate; definitions unchanged).
- `AGENTS.md` + `CLAUDE.md`, `GEMINI.md`, `.gemini/settings.json` pointers.
- Agent Skills: `evoloop-builder`, `evoloop-case-writer`, `evoloop-case-reviewer` (exposed via `.agents/skills`, `.claude/skills`).
- Templates: blueprint lite/full, value hypothesis, run record, feedback & decision, asset card, continuation package, launch prompt, case template.
- `schemas/case.schema.json`; `scripts/validate.py` (schema + honesty rules + skill spec + template sync + secret scan); `scripts/test_validator.py` (18 negative tests); `scripts/new_case.py`.
- Case protocol, vendor best-practice mapping (Anthropic, OpenAI, Nous Research Hermes, Google), governance & safety, operations playbook, quickstart.
- Methodology evals (first-turn, multi-turn) and skill trigger tests — all `not_run`.
- Cases: `2026-evoloop-repo-bootstrap` (dogfooding), `2026-synthetic-weekly-report` (synthetic teaching example).
- GitHub: CI workflow, PR template, issue forms, label definitions.

### Licensing (owner decision, 2026-12-14)
- Dual license by content type: `LICENSE` (MIT) for code and reusable building blocks (`scripts/`, `schemas/`, `skills/`, `templates/`, `evals/`, `.github/`, agent entry files); `LICENSE-CC-BY-4.0` for documentation and cases (`ENGINEERING.md`, `docs/`, `cases/`, `proposals/`, other prose).
- Inbound = outbound contribution terms in `CONTRIBUTING.md`; skills declare `license: MIT`; cases must declare `content_license: CC-BY-4.0` (enforced by the validator, with a negative test).
- Owner confirmed publication permission for `cases/2026-evoloop-repo-bootstrap`.

### Not included (owner decisions)
- Full text of the Engineering Framework v1.0 Candidate (pending the publication review in its Appendix E1).
- Third-party research texts (linked and paraphrased only).
