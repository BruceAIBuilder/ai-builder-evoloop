# Build reference — 构建与真实运行

## Simplest sufficient structure

| Level | Structure | Escalate when | Evidence needed |
|---|---|---|---|
| S0 | single call + good context | output still fails acceptance after adding knowledge/examples | comparison test |
| S1 | deterministic workflow (chain, router, parallel) | path cannot be enumerated in advance | failing fixed-path cases |
| S2 | bounded single agent (Goal + Boundary + Eval + Loop) | measurable context-bloat degradation, true parallelism, tool confusion | with/without eval |
| S3 | sub-agents / multi-agent | — | measurable gain from parallelism, isolation, or independent verification |

Also review in reverse when models improve: fold a sub-agent back (prompts → skills, API calls → tools), one at a time, comparing evals per task over multiple runs. Same for rules, skills and check steps (on trial): after a model upgrade, remove one at a time and keep it out if the evals hold. Never trim safety, permission or honest-record rules.

**Parallel building (S3 only, on trial):**
- *Done is not passed.* A worker's "completed" is progress, never a check result. Start dependent work only when the required checks are `pass`; `not_checked` and `tool_error` do not unblock. Checks come from executable tests or someone who did not build that slice.
- *One run package per worker*, for its slice only, readable without the earlier conversation. Writable areas must not overlap. A retry keeps the run package and gets a new run_id.
- *A person's review capacity sets the parallel limit.* When results wait for review, stop dispatching. Count review, merge and rework time as cost.
- Agreement between AIs is not a check; disagreement marks where a person may need to decide.

## Tools for agents

Few and task-shaped (not one tool per endpoint) · clear namespaced names · high-signal responses with sensible truncation and a concise/detailed mode · actionable errors (expected format, example) · "no result" distinct from "query failed" · read before write; split side effects into prepare → authorized execute → query status · identity/tenant injected by the trusted runtime, never by the model · improve tools with evals and trace reading.

## Skills

One folder + `SKILL.md` (frontmatter `name`, `description`). Description = trigger: what it does + when to use + when not. Body = router (< 500 lines); details in `references/`, deterministic work in `scripts/`. Prefer goals, boundaries and checks over brittle step-by-step recipes. Skills hold procedures; memory holds facts.

## Evals

- Eval-driven: test early and at every stage; no "vibe checks".
- Golden set from real (permitted, de-identified) snapshots in real proportions; freeze inputs as the agent sees them; keep label rationale; version it; keep a **held-out** set.
- Grade outcome **and** trajectory (tool choice, parameters, recovery, whether it should have asked).
- Code graders first; model rubric graders calibrated against human expert labels; weight by error cost.
- Multiple trials per case; report variance, not the best run.
- Hillclimb: run all → read traces → cluster failures by root cause → fix the most common → rerun for regressions; set a budget and stop rule; version releases. Repeat the baseline first to see how much the score moves by itself; change one thing per round; a gain smaller than that movement is not a gain; if the tuning cases improve and the held-out set does not, revert.
- Keep eval sets and graders in portable files in the repo, not locked to one vendor platform.
- **Test the testers**: if tests and code share a mistake, "all green" means nothing. Copy expected values from an authoritative source and cite it; recompute with an independent reference implementation where you can; mutation-test the checker once (break one expectation or inject one error and confirm it fails).

## Reviews that converge (on trial)

Give the reviewer written criteria; "is it good?" gets rubber-stamped. First pass covers everything, later passes only the new changes and open findings. Report the class of problem, not one instance. Default cap: 3 rounds, then stop, rethink the approach or the blueprint, and let a person decide. Running out of rounds is not a pass; an open critical error always blocks. Once tests and grading rules are set, the builder may not edit them while fixing the implementation; if a test looks wrong, log it as a build question for a person.

## Guardrails & permissions

Layered guardrails (privacy and content safety first, then add from real failures). Human intervention when failure thresholds are exceeded or for high-risk (sensitive, irreversible, costly) actions. Credentials stay outside the agent's environment (inject via proxy). Risky calls can be deferred until a human responds. Run levels: RUN-L0 observe · L1 advise · L2 prepare for approval · L3 bounded execution · L4 continuous agent — most first business practices start at L1.

**Raising autonomy (on trial).** Per task type, by record, decided by the entitled person: log the AI's recommendation next to the human decision; raise one level only after the agreed count and agreement standard with zero critical errors; keep sampling afterwards; on a critical error or a drop below the standard, step back down first. Judge the action's risk, not the model's strength: a stronger model gets no extra authority. An approval comes from an entitled person and covers one version; changed content needs a new approval; another AI's "OK" is not an approval. A step that reads untrusted external content does not also hold high-privilege actions.

## Release ladder

local build → synthetic tests → representative historical replay → live shadow (run on real inputs without acting; experts grade with the same rubric; measure cost & latency) → small real pilot → phased expansion with a concrete rollback trigger. Record run scope, adoption and value maturity separately.

## Long-running (T3)

Runs within sessions; an event inbox (durable table + handler + single worker) for webhooks, schedules and messages; memory stores only what can't be looked up elsewhere; checkpoints; on resume re-verify blueprint and authorization and read back pending external actions; unknown state → query, don't retry blindly; start quiet and earn the user's attention.

**Scheduled runs (on trial):** (1) a cheap scripted precheck decides whether to run; log skips with the reason · (2) read each source from a bookmark, not a fixed time window · (3) a failed read is `tool_error`: name the missing source in the output, don't move its bookmark, never report "nothing new" · (4) mark something sent or written only after a receipt; unclear result → query first, don't resend · (5) the user's preferences are read-only to the agent and re-read every run; if unreadable, stop and say so.

## Minimal trace events

run.start · context.resolved · action.proposed/authorized · action.completed/unknown · eval.completed · run.stopped/completed · feedback.recorded · decision.recorded. Never log secrets or unrelated personal data.

## Run package for coding agents

When a coding agent writes the code, extend the run package (goal, boundary, context refs, tool allowlist, eval plan, budget) with: writable / read-only / forbidden areas · executable specs (schemas, state tables, output schemas, tokens) with one source of truth each · a requirement ↔ test ↔ data ↔ interface trace table · a step order with an exit check per step · a build-questions log with the rule "write the question, continue with the most conservative reading, never edit the blueprint to fit the code" · a receipt at the end of every session · a walkthrough script for the user. Templates: [assets/run-package.md](../assets/run-package.md), [assets/build-receipt.md](../assets/build-receipt.md), [assets/build-questions.md](../assets/build-questions.md). The number of design questions in the log is a measure of blueprint quality.
