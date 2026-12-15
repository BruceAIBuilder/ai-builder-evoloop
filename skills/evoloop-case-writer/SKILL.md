---
name: evoloop-case-writer
description: Turn a completed or in-progress AI building practice into an EvoLoop case submission (case.yaml + BLUEPRINT.md + BUILD.md + EVOLVE.md) that passes the repository validator, with honest evidence levels and rights checks. Use when the user wants to submit, write up, document or share a best-practice case, 提交案例, 写案例, 最佳实践案例, or open a case PR for the ai-builder-evoloop repo.
license: Pending — see repository README
metadata:
  version: "0.1.0"
  framework: "AI Builder EvoLoop v1.1-candidate"
  spec: "docs/case-protocol.md"
---

# EvoLoop Case Writer

Goal: a case that another person (or agent) can learn from and **trust exactly as much as its evidence allows**. Failures, zero results and "we found AI was the wrong tool" are valuable cases. Reply in the user's language.

## Procedure

1. **Rights & privacy first.** Ask (or confirm from context): does the user have the right to publish everything? Any customer raw data, personal data, credentials, employer-confidential material, or third-party text? If yes → remove, abstract, or replace with synthetic data before writing anything. De-identification is not permission. If rights are unclear, stop and say what must be confirmed.
2. **Gather the real story** from the conversation, notes, repo, traces. Separate: what was planned · what was actually run · what was observed · what is inferred. Ask only for missing facts that change the record (baseline, run scope, adoption, evidence location).
3. **Scaffold.** In the repo: `python scripts/new_case.py <YYYY>-<kebab-slug>`. Outside the repo: copy [assets/case/](assets/case/) into `cases/<YYYY>-<slug>/`.
4. **Fill `case.yaml` conservatively** using the honesty table below. When unsure, choose the lower state.
5. **Write the three narrative files** (`BLUEPRINT.md`, `BUILD.md`, `EVOLVE.md`, plus `README.md` summary). Keep sections marked ★; delete unused optional sections rather than padding. Put evidence (test reports, redacted traces, metric tables, screenshots) under `evidence/` and reference them by id.
6. **Validate.** `python scripts/validate.py cases/<slug>` and fix every error. Never "fix" an error by upgrading a claim without evidence — downgrade the claim instead.
7. **Disclose AI help** in `ai_disclosure`, set `publication_permission: true` only after the user confirms, and leave the `review` block untouched (maintainers set it).
8. **Open the PR** with the repository's PR template if the user asks; otherwise hand over the folder and the validator output.

## Honesty table (the validator enforces most of this)

| If reality was… | Then record |
|---|---|
| built but never run | `artifact_state: built`, `run_scope: none` |
| run only on synthetic/historical inputs | `trialed` + `offline_replay`; outcome_level 1; evidence ≤ E2 |
| run on live inputs without acting on outputs | `live_shadow`; adoption `none` |
| real users actually used it | `real_use` + `real_business` + adoption `pilot`/`formal`; outcome_level ≥ 2 |
| compared against a measured baseline | baseline `measured`; may claim E3 |
| users only said they liked it | E1 for that claim; not a value-gate pass |
| no decision made yet | `decision: pending`; practice gate `in_progress` |
| asset only tested by its author once | asset `candidate` |

Value gate `pass` needs: practice gate pass, real business run with adoption, outcome ≥ 3, known baseline, evidence ≥ E3, and a stated net value including added costs.

## Quality bar for a good case

- A stranger can reproduce the **approach** from BLUEPRINT + BUILD (not necessarily the data).
- The most useful lesson and the biggest pitfall are stated plainly in README.
- Numbers have a denominator, a source and a time window; small samples show raw counts.
- Reusable assets (skill, template, eval) are included or linked with their status.

Full protocol: `docs/case-protocol.md` in the repository.
