---
title: You said, we changed
pageFeedback: false
aside: false
prev: false
next: false
---

# You said, we changed

This site evolves with the triple flywheel too. What you say on the [message board](/en/feedback), at the foot of a page or in journey feedback is read weekly, and every change made because of it is listed here, newest first, each linked to the change itself.

No visitor feedback yet. The log starts with the first one.

| Date | From | What changed | Change |
|---|---|---|---|
| 2026-12-24 | Maintainer review | Engineering system v1.3 candidate (on trial): when you can't say what you want, the AI shows 2–3 rough versions to pick from; AI-to-AI review stops after three rounds; more autonomy depends on a track record; a scheduled task that can't read a source says so instead of reporting "nothing new"; feedback becomes one small edit at a time, reviewed by a person | [PR #25](https://github.com/BruceAIBuilder/ai-builder-evoloop/pull/25) |
| 2026-12-23 | Maintainer review | Engineering system v1.2 candidate: when several AIs build in parallel, "done" is not "passed", each AI gets its own run package, and a person's review capacity sets how many run at once (on trial) | [PR #24](https://github.com/BruceAIBuilder/ai-builder-evoloop/pull/24) |
| 2026-12-17 | Maintainer review | The site's "build receipt" is renamed "journey feedback", so it is not confused with the method's build receipt template; after a round, a give-up or being stuck twice, the AI asks once whether you want to leave journey feedback, gives you only a prefilled link, and you submit it yourself; this page added | [PR #21](https://github.com/BruceAIBuilder/ai-builder-evoloop/pull/21) |
| 2026-12-16 | Maintainer review | Home page closes with "Build, feed back, evolve, round after round"; message board, page feedback, journey feedback and maintainer page added; home-page agent list trimmed | [PR #20](https://github.com/BruceAIBuilder/ai-builder-evoloop/pull/20) |

## How feedback is handled

1. Exported weekly and triaged by kind: broken links, unclear instructions, the AI not following the steps, too many steps, a starter blueprint people want, and so on.
2. One decision per kind: continue, revise, roll back, freeze or stop. Raw feedback is never published or committed to the public repository.
3. A change is a public pull request naming the feedback it answers, plus a row on this page.
4. A sticking point seen 3 times or more becomes an eval case that every AI tool must pass.
