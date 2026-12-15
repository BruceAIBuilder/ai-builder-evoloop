# Website · aibuilderx.org

The site is built with [VitePress](https://vitepress.dev) from the Markdown files **where they already live** in this repository. Only the two home pages are site-specific:

| File | Purpose |
|---|---|
| `site/index.md` | Chinese home page (`/`) |
| `site/en/index.md` | English home page (`/en/`) |
| `site/public/` | logo, share image |
| `.vitepress/config.mts` | which files become pages, URLs, navigation, sidebar, search |
| `.vitepress/markdown.ts` | resolves relative links like on GitHub; shows placeholders such as `<version>` as text |
| `.vitepress/theme/` | brand colours, lazy Mermaid rendering |
| `wrangler.jsonc` | Cloudflare Workers static-assets deployment |

## URL rules

- `README.zh-CN.md` → `/overview`, `README.md` → `/en/overview`
- a folder's `README.md` or `SKILL.md` → the folder URL (e.g. `/cases/`, `/skills/evoloop-builder/`)
- every other file → lower-case path without `.md` (e.g. `ENGINEERING.md` → `/engineering`)
- links to files that are not pages (YAML, JSON, scripts, licences, `skills/*/assets/`) open on GitHub

New cases and skills appear in the sidebar automatically.

At build time the Markdown, YAML and JSON under `AGENTS.md`, `ENGINEERING.md`, `docs/`, `skills/`, `templates/`, `cases/` and `schemas/` are also copied to `/raw/<repo path>` (e.g. `https://aibuilderx.org/raw/skills/evoloop-builder/SKILL.md`), a plain-text mirror for AI assistants that cannot reach GitHub. The launch prompt links to it.

## Local preview

```bash
npm ci
npm run docs:dev        # http://localhost:5173
npm run docs:build      # output: .vitepress/dist
```

## Deployment (Cloudflare)

`.github/workflows/deploy.yml` builds the site and runs `wrangler deploy` on every push to `main` (and on demand from the Actions tab). `wrangler.jsonc` holds everything else: the account, the Worker name `aibuilderx`, and the custom domains `aibuilderx.org` and `www.aibuilderx.org`, which Cloudflare creates on the first deploy.

One-time setup by the owner:

1. Cloudflare → **My Profile → API Tokens → Create Token** → template **Edit Cloudflare Workers**. Account resources: only this account. Zone resources: `aibuilderx.org`.
2. GitHub → repository **Settings → Secrets and variables → Actions → New repository secret**: name `CLOUDFLARE_API_TOKEN`, value = the token.
3. GitHub → **Actions → deploy → Run workflow**.

A custom domain cannot be created on a hostname that already has a CNAME record; delete such a record for `aibuilderx.org` or `www` first.
