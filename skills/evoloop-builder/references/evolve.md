# Evolve reference — 真实反馈进化

## Two loops

- **Inner (offline)**: run → grade → fix → compare to baseline, before launch and on every change (prompt, skill, tool, model upgrade).
- **Outer (production)**: sample real sessions → cluster failures → verify against full transcripts → track as new / recurring / resolved → root cause → add failing cases back to the eval set. Static replay cannot recreate external state; replayed cases may diverge.

## Outcome levels (one does not imply the next)

1 output · 2 usage (real adoption) · 3 process effect (time, cost, quality vs baseline) · 4 target result · 5 long-term value.

## Evidence levels (per claim)

E0 plan · E1 self-report · E2 process evidence (traces, test reports) · E3 real result vs baseline · E4 causal & sustained (controls, staged pilots, observation window) · E5 scale & compounding.

## Three independent gates

- **Practice**: human co-defined the problem; ran for real within authorization; real evidence collected; decision made from evidence. Zero or negative results can still pass.
- **Value**: verified positive net value; added cost, risk and side effects acceptable.
- **Asset**: provenance, applicability and rights clear + new-input test passed + real or representative reuse + owner approval.

## Attribution

Baseline from reviewable records or proper measurement; define comparison, sample and window in advance. Prefer paired tasks, staged pilots or randomization when feasible. Otherwise keep competing explanations (seasonality, skill, concurrent changes, selection). With only before/after data, say "observed a change", not "AI caused it". Show raw counts and failures for small samples.

## Net value

`C_total = intent + context + execution + verification + coordination + maintenance + risk`. Unit cost of a qualified task = all related cost in the window ÷ qualified completions ("not computable" if zero). Keep failed-task cost in the numerator. Freed hours ≠ cash saved. Define what counts as one finished item before counting; read saved hours together with rework, rollbacks and incidents (if those rise, the time only moved). Usage and token counts show activity, not value. Unacceptable risk is a constraint, not a number to offset.

## Deviation → where to look

Correct output nobody wants → B1/B2 · symptom fixed, root cause not → B3 · inconsistent business judgment → B4 · stale or wrong sources → B5 · tool can't execute → B6/Harness · overreach or no stop → B7 (stop first) · slow, lost handoffs → B8 · errors not caught → B9 · same patch keeps failing → shared premise, environment, or measurement.

## Five decisions

continue · revise · rollback-or-compensate · freeze · stop. Not sunk cost. Changing goal, data use, permissions or evaluation rules is a major change → re-confirm.

**Default decision table (overridable; suggests, a person decides).** Check in order, first match wins: (1) a critical error confirmed → rollback-or-compensate, stop the loss first · (2) authorization, red lines or data use tightened → freeze the affected part · (3) observation window over and a disconfirming condition holds → freeze or stop · (4) a blueprint or build-mechanism gap affects the next round → revise (change request + new run package) · (5) only implementation defects → continue with fixes · (6) metrics and guardrails on track → continue · (7) not enough data yet → continue without expanding. Stop-loss: two rounds without an improvement the user actually uses → back to B1; a feature that never changed a decision and is reported as a burden → make optional or remove. Template: [assets/decision-rules.md](../assets/decision-rules.md).

**Triage categories.** implementation defect → fix + add a test that catches it · blueprint gap → change request on a B element · new need → CP1 first · content → new content version · build-mechanism gap (agent keeps asking the same thing, drifts, oversteps; evals missed it) → change request on AGENTS.md / skill / run package / evals / scripts · measurement → fix the metric, mark affected judgments `not_checked`.

**Meta loop.** Decisions become change requests on either the blueprint or the build mechanism, through the same path: change → rerun self-checks → bump the version only if all pass → new run package and continuation package. Template: [assets/change-request.md](../assets/change-request.md).

**Feedback and small samples.** Export only what the user wrote plus aggregate counts (no task content, raw AI output or customer data); a script can then compute metrics and draft the triage (`scripts/triage.py` in the EvoLoop repository, schema `schemas/feedback-export.schema.json`). No baseline? Back-fill the last 5 similar tasks in week one and label them E1. Denominator under 10 → report raw counts, no percentages. Weekly 15-minute review: [assets/weekly-review.md](../assets/weekly-review.md).

## Gated learning loop for assets

After a complex task, a tricky fix, or a non-trivial workflow → propose a **candidate** asset (skill, template, knowledge unit, eval, counter-example) → human approves the write → new-input test → **validated** → real/representative reuse + owner approval → **reusable** (scoped). Prefer targeted patches over rewrites; keep versions. Treat third-party skills as supply chain (review, pin, isolate, scan). Rerun regression evals on every model upgrade. Never let an agent widen permissions or change evaluation rules on its own.

**Turning feedback into edits (on trial).** Capture feedback where the work happens, in the person's words, with the *why*; a thumbs-down alone doesn't say what to change. On a regular schedule, draft one minimal edit as a change request that cites the feedback behind it; a person reviews before it lands. Feedback can be wrong: check it against sources and earlier decisions. Name who may change lasting rules; everyone else's feedback applies to the task at hand. When tidying memory: keep source and date, never auto-edit the owner's decisions, cap how much one pass removes, archive what is taken out, and make wrong memories removable.

## Evolve yourself (optional, consent-based)

Evidence of growth: explain (own words), judge (spot wrong plans, separate evidence/unknown), take over (when AI is unavailable), transfer (apply to an unseen similar task). Light moves: 1–3 reverse questions, predict before seeing the AI answer, a takeover drill. Respect users who just want the result.
