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

## Local preview

```bash
npm ci
npm run docs:dev        # http://localhost:5173
npm run docs:build      # output: .vitepress/dist
```

## Deployment (Cloudflare)

Cloudflare Workers Builds is connected to this repository: every push to `main` builds and deploys; pull requests get a preview URL.

- Build command: `npm ci && npm run docs:build`
- Deploy command: `npx wrangler deploy`
- Custom domains: `aibuilderx.org`, `www.aibuilderx.org`
