# Blueprint reference — 共绘图纸

## Nine elements in four layers

| Layer | Element | Deliver | T1 |
|---|---|---|---|
| Intent | B1 Intent & value | user's original words, beneficiary, real problem (one concrete event), alternatives, unacceptable outcomes | yes |
| | B2 Scope & success | in/out of scope, main metric with denominator & source, baseline, target, guardrails, observation window, judge, disconfirming result | yes |
| Context | B3 Reality & assumptions | verified facts, others' claims, unknowns, hypotheses + competing explanations | light |
| | B4 Knowledge & examples | rules + why + exceptions, good/bad examples, golden reference, expert-only judgments | light |
| | B5 Data & sources | source, version, freshness, license, export limits | light |
| Capability & boundary | B6 Tools & assets | what is *tested* available / unverified / unavailable | light |
| | B7 Permission & risk | run level, action-level authorization, per-action confirmations, no-go zones, stop & takeover | yes |
| Execution & verification | B8 Execution path | minimal structure + why, mandatory rules / defaults / free exploration, budget, definition of done | light |
| | B9 Verification & feedback hooks | minimal tests, independent checks, read-back, who collects what evidence when | yes |

Write "unknown" instead of inventing. Write "N/A + reason" instead of padding.

## Gating the use case

**CP1 — Is AI the right tool?** Rule out first: existing product features, rules/plain code, classical ML, a single API call, changing the process or template. Then check technical fit (multi-step judgment, verifiable output, definable trigger/input/done) and value fit (measurable value, enough volume, tolerable or controllable error cost). Outcomes: build / delay / redirect / backlog / don't use AI.

**CP2 — Ready to build?** (T2/T3) Systems and data reachable and permitted; test environment close to reality; SOPs and edge cases documented; named owners (business owner, domain expert with time, builder, acceptor); security/compliance review started early for high risk.

## When they can't say what good looks like (on trial)

For taste, experience, or a vague "how will we know": make 2–3 cheap, throwaway drafts in clearly different directions, let the person say what to keep and what to drop, then lock acceptance. Drafts use made-up data and only clarify the need: they are not the build and not evidence.

## Acceptance contract (lock before production testing)

Main metric · critical-error list (zero tolerance) · guardrail metrics · human-in-the-loop checkpoints · disconfirming condition and the action it triggers. Changing it later is a major change that needs re-confirmation.

## Context architecture

| Layer | Carrier | Holds |
|---|---|---|
| Always-on | AGENTS.md / CLAUDE.md / GEMINI.md | goals, map, commands, hard rules — short |
| On-demand | Agent Skills | reusable methods, domain rules, templates, scripts |
| Live | tools / MCP / retrieval | authoritative facts, current system state (permission-filtered) |
| Memory | session state, long-term memory, continuation package | preferences, pointers, progress — not procedures, not secrets |

## Decision Delta

Already-answered → look it up and cite. Verifiable fact → test it within authorization. New value trade-off → co-create, human decides. Authorization / high-consequence action → the entitled person confirms the specific object and action.

## Quality tests

Independent run (a fresh agent can start and knows when to stop) · decidable (acceptor can judge pass/fail) · falsifiable (T2/T3) · boundary (abnormal/over-permission inputs stop or escalate) · traceable (T2/T3).

## Anti-patterns

Model first, problem later · "improve efficiency" as a metric · blueprint as bureaucracy · inventing baseline numbers · treating blueprint confirmation as permission to act.
