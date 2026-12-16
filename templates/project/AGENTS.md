# AGENTS.md — <project>

This project is built with the **AI Builder EvoLoop** triple flywheel: **Blueprint → Build → Evolve** ([method](https://aibuilderx.org/start)). Reply in the user's language.

## Guided journey

If the user says 继续 / continue, runs `/evoloop` (Codex: `$evoloop`), or opens this folder without a task: load the `evoloop` skill (`.claude/skills/evoloop/` or `.agents/skills/evoloop/`; online https://aibuilderx.org/skills/evoloop/index.md), read `STATUS.md` and continue from its **当前步骤**. One step per turn; stop for the three-sentence confirmation, the user's own trial and the user's decision.

## Read first

1. `STATUS.md` — where the project stands, what the last decision was, what comes next.
2. `01-blueprint/BLUEPRINT.md` — what to build and why, the acceptance contract, the boundaries (B7), and the three-sentence confirmation at the end.
3. `02-build/RUN-PACKAGE.md` (if present) — your work order for this round: writable / read-only / forbidden areas, tools, evals, step order, budget, definition of done.

Method: load the `evoloop-builder` skill if your tool has it; otherwise read https://aibuilderx.org/start and https://aibuilderx.org/llms-full.txt. If you cannot read them, say so.

## Layout

| Folder | Flywheel | What lives here |
|---|---|---|
| `01-blueprint/` | ① Blueprint | blueprint, value hypothesis |
| `02-build/` | ② Build | run package, build questions, receipts (and your specs, evals, code as the run package says) |
| `03-evolve/` | ③ Evolve | decision rules, inbox for feedback, ledger of decisions and change requests, templates |

## Rules

1. **Gate:** if the three-sentence confirmation at the end of the blueprint is not filled in (who, when), only do read-only environment checks. Do not build.
2. **Stay in bounds:** follow the run package's writable / read-only / forbidden areas. Pushing, installing unapproved dependencies, touching real user data, network calls, sending, paying, deleting or publishing need the user's explicit approval for that exact action.
3. **Don't edit the blueprint to fit the code.** If the blueprint looks wrong or ambiguous, add a row to `02-build/BUILD-QUESTIONS.md`, continue with the most conservative reading, and tell the user.
4. **Evals first.** Write tests before implementation; read expected values from the eval files, don't retype them.
5. **Never fabricate.** Record every check as `pass | fail | not_checked | tool_error | not_applicable`. Built ≠ trialed ≠ real use ≠ valuable.
6. **End every session** with a receipt in `02-build/receipts/` and four lines to the user: what exists now · what was actually checked · what is still unknown · the smallest next step.
7. **Evolve:** feedback goes into `03-evolve/inbox/`. Draft a triage with `python <evoloop>/scripts/triage.py <feedback.json>`, apply `03-evolve/DECISION-RULES.md`, and let the user decide. Changes to the blueprint **or** to this build setup (this file, skills, run package, evals, scripts) are recorded as change requests.
