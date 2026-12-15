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

`C_total = intent + context + execution + verification + coordination + maintenance + risk`. Unit cost of a qualified task = all related cost in the window ÷ qualified completions ("not computable" if zero). Keep failed-task cost in the numerator. Freed hours ≠ cash saved. Unacceptable risk is a constraint, not a number to offset.

## Deviation → where to look

Correct output nobody wants → B1/B2 · symptom fixed, root cause not → B3 · inconsistent business judgment → B4 · stale or wrong sources → B5 · tool can't execute → B6/Harness · overreach or no stop → B7 (stop first) · slow, lost handoffs → B8 · errors not caught → B9 · same patch keeps failing → shared premise, environment, or measurement.

## Five decisions

continue · revise · rollback-or-compensate · freeze · stop. Not sunk cost. Changing goal, data use, permissions or evaluation rules is a major change → re-confirm.

## Gated learning loop for assets

After a complex task, a tricky fix, or a non-trivial workflow → propose a **candidate** asset (skill, template, knowledge unit, eval, counter-example) → human approves the write → new-input test → **validated** → real/representative reuse + owner approval → **reusable** (scoped). Prefer targeted patches over rewrites; keep versions. Treat third-party skills as supply chain (review, pin, isolate, scan). Rerun regression evals on every model upgrade. Never let an agent widen permissions or change evaluation rules on its own.

## Evolve yourself (optional, consent-based)

Evidence of growth: explain (own words), judge (spot wrong plans, separate evidence/unknown), take over (when AI is unavailable), transfer (apply to an unseen similar task). Light moves: 1–3 reverse questions, predict before seeing the AI answer, a takeover drill. Respect users who just want the result.
