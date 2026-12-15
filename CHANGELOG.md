# Changelog

## v0.1.0-candidate — 2026-12-14 (initialization, pending owner review)

### Added
- `ENGINEERING.md` — AI 三飞轮工程体系 Operational Edition v1.1-candidate (based on Engineering Framework v1.0 Candidate; definitions unchanged).
- `AGENTS.md` + `CLAUDE.md`, `GEMINI.md`, `.gemini/settings.json` pointers.
- Agent Skills: `evoloop-builder`, `evoloop-case-writer`, `evoloop-case-reviewer` (exposed via `.agents/skills`, `.claude/skills`).
- Templates: blueprint lite/full, value hypothesis, run record, feedback & decision, asset card, continuation package, launch prompt, case template.
- `schemas/case.schema.json`; `scripts/validate.py` (schema + honesty rules + skill spec + template sync + secret scan); `scripts/test_validator.py` (17 negative tests); `scripts/new_case.py`.
- Case protocol, vendor best-practice mapping (Anthropic, OpenAI, Nous Research Hermes, Google), governance & safety, operations playbook, quickstart.
- Methodology evals (first-turn, multi-turn) and skill trigger tests — all `not_run`.
- Cases: `2026-evoloop-repo-bootstrap` (dogfooding), `2026-synthetic-weekly-report` (synthetic teaching example).
- GitHub: CI workflow, PR template, issue forms, label definitions.

### Not included (owner decisions)
- License.
- Full text of the Engineering Framework v1.0 Candidate (pending the publication review in its Appendix E1).
- Third-party research texts (linked and paraphrased only).
