# Changelog

## Unreleased

### Added
- Launch prompt v2 (`templates/launch-prompt.md`): quick start with the repository URL and raw-file links, six scenario cards (personal first build, team value stream, building skills/agents, reviewing an existing AI solution, writing a case, learning and mentoring), an offline full version, and an English quick start.
- Website: plain Markdown mirror at `/raw/<repo path>` for AI assistants that cannot reach GitHub.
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
