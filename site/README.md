# Website · aibuilderx.org

The site is built with [VitePress](https://vitepress.dev) from the Markdown files **where they already live** in this repository. Only the two home pages are site-specific:

| File | Purpose |
|---|---|
| `site/index.md` | Chinese home page (`/`) |
| `site/en/index.md` | English home page (`/en/`) |
| `site/public/` | logo, share image, `robots.txt`, `_headers` |
| `.vitepress/config.mts` | which files become pages, URLs, navigation, sidebar, search |
| `.vitepress/agent-files.ts` | files for AI agents written at build time (see below) |
| `.vitepress/markdown.ts` | resolves relative links like on GitHub; shows placeholders such as `<version>` as text |
| `.vitepress/theme/` | brand colours, lazy Mermaid rendering |
| `site/feedback.md`, `site/en/feedback.md`, `site/admin.md` | message board and journey feedback (`/feedback`), maintainer review page (`/admin`) |
| `worker/` | the small Worker behind `/api/*`: feedback, messages, counters (`worker/migrations/` = D1 schema) |
| `wrangler.jsonc` | Cloudflare deployment: static assets, the Worker, the D1 database and the rate limiter |

## URL rules

- `README.zh-CN.md` → `/overview`, `README.md` → `/en/overview`
- a folder's `README.md` or `SKILL.md` → the folder URL (e.g. `/cases/`, `/skills/evoloop-builder/`)
- every other file → lower-case path without `.md` (e.g. `ENGINEERING.md` → `/engineering`)
- links to files that are not pages (YAML, JSON, scripts, licences, `skills/*/assets/`) open on GitHub

New cases and skills appear in the sidebar automatically.

## Files for AI agents

The site has one entry point for people and AI agents alike: **`/start`** (from `START.md`). It explains the two modes, website mode (any AI that can read web pages, working in the conversation) and GitHub mode (coding agents working in a clone of this repository), and what an agent should do in its first turn.

At build time `.vitepress/agent-files.ts` also writes, into the build output only (nothing is duplicated in git):

| URL | Content |
|---|---|
| `/llms.txt` | index for AI agents ([llmstxt.org](https://llmstxt.org)) |
| `/llms-full.txt` | the working method in one file: start page, `evoloop-builder` skill and references, governance, working templates, quickstart, project operations, glossary. `ENGINEERING.md` is linked, not inlined, to keep it short enough for fetch tools |
| `/<page>.md` | Markdown source of every page: append `.md` to the page URL, or `index.md` when it ends in `/` (`/engineering.md`, `/cases/index.md`). Relative links are rewritten to absolute `.md` URLs; links to non-page files go to GitHub |
| `/kit/evoloop-kit.zip` | `git archive` of the repository without the website files, for agents that can download but not clone |

Every page's `<head>` links to its Markdown version and to `/llms.txt`. To add a file to `llms.txt` or `llms-full.txt`, edit the lists at the top of `agent-files.ts`.

`site/public/robots.txt` sets the content signals `search=yes, ai-input=yes, ai-train=no`: assistants and agents may read the site for a user; pages may not be used to train models, and known training-only crawlers are asked not to crawl. `site/public/_headers` serves `.md` and `llms*.txt` as UTF-8 text with CORS. If Cloudflare's *managed robots.txt* or *AI crawl control* is switched on for the zone, check in the dashboard that it does not block assistants and agents reading pages for a user.

## Local preview

```bash
npm ci
npm run docs:dev        # http://localhost:5173
npm run docs:build      # output: .vitepress/dist
```

## Deployment (Cloudflare)

`.github/workflows/deploy.yml` builds the site and runs `wrangler deploy` on every push to `main` (and on demand from the Actions tab). `wrangler.jsonc` holds everything else: the account, the Worker name `aibuilderx`, and the custom domains `aibuilderx.org` and `www.aibuilderx.org`, which Cloudflare creates on the first deploy.

One-time setup by the owner:

1. Cloudflare → **My Profile → API Tokens → Create Token** → template **Edit Cloudflare Workers**, then **add Account → D1 → Edit** (the feedback database). Account resources: only this account. Zone resources: `aibuilderx.org`. An existing token can be edited to add D1 instead.
2. GitHub → repository **Settings → Secrets and variables → Actions → New repository secret**: name `CLOUDFLARE_API_TOKEN`, value = the token.
3. GitHub → **Actions → deploy → Run workflow**.

A custom domain cannot be created on a hostname that already has a CNAME record; delete such a record for `aibuilderx.org` or `www` first.

## Feedback (the site's own Evolve flywheel)

The site collects feedback so that it can evolve like any EvoLoop project. Everything goes through `worker/index.js`; static pages never touch it.

| Channel | Where | What is stored |
|---|---|---|
| Page feedback | foot of every doc page (`PageFeedback.vue`; hide with `pageFeedback: false`) | page, up/down, one of four reasons, optional line ≤ 200 |
| Message board | `/feedback`, `/en/feedback` (`FeedbackBoard.vue`) | type, message 10–1000, optional nickname, consent to public display |
| Journey feedback | `/feedback#journey?…` (an AI prefills it through the URL fragment, which never reaches the server; the person checks and submits it; stored as kind `receipt`) | choices only: starter, tool, step, result, sticking point, time, whether the AI stopped; optional line ≤ 200 |
| Counters | `copy_prompt` (home page copy button); reads of `/llms.txt`, `/llms-full.txt`, `/start.md`, `/kit/*` by tool family | day, name, count |

Privacy rules, enforced in the Worker: no cookies, no IP addresses, no full user agents, dates to the day (UTC); free text is masked on arrival (emails, phone and ID numbers, likely keys); at most 5 submissions per minute per address via the rate-limit binding (nothing stored); a hidden honeypot field and a 3-second minimum for messages. Raw feedback is never committed to this public repository; only weekly decisions and aggregate counts are.

A message appears on the wall only when its writer ticked "show publicly" **and** the maintainer approved it at `/admin`. The maintainer reply is shown under it. Messages are rendered as plain text.

**One-time setup by the owner**

1. Give the deploy token **Account → D1 → Edit** (step 1 above). The next deploy creates the database `aibuilderx-feedback` (Wrangler automatic provisioning) and the workflow then applies `worker/migrations/`.
2. Cloudflare → **Workers & Pages → aibuilderx → Settings → Variables and Secrets → Add → Secret**: name `ADMIN_TOKEN`, value = a long random password only you know. Open `/admin` and type it there; it is kept for that browser tab only. To rotate it, change the secret.
3. Cloudflare → **Web Analytics → Add a site → aibuilderx.org** with automatic setup: cookie-less, aggregate page-view statistics, injected by Cloudflare (no code in this repository).

**Local test**

```bash
npm run docs:build
printf 'ADMIN_TOKEN=local-test-token\n' > .dev.vars        # git-ignored
npx wrangler d1 migrations apply DB --local
npx wrangler dev                                         # http://localhost:8787, site + API
```

**Weekly triage** (15 minutes):

1. `/admin → 概览与导出`: download the week as JSON (keep it out of this repository).
2. `python scripts/export_feedback.py aibuilderx-feedback-<date>.json -o feedback.json`: converts it to the [feedback export](../schemas/feedback-export.schema.json) format. Journey feedback counts as uses; home-page prompt copies are the opportunities.
3. `python scripts/triage.py feedback.json -o TRIAGE.md`: a draft triage and a suggested decision; a person decides, as in [project operations](../docs/project-operations.md).
4. Each change is a PR that names the feedback IDs it answers (`FB-<id>`) and adds a row to `site/evolve.md` (and `site/en/evolve.md`): the public "You said, we changed" page.
5. A sticking point seen 3 times or more becomes a guided-journey eval case in `evals/methodology/guided-journey.yaml`.
