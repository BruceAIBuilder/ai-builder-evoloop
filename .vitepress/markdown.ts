// markdown-it plugins that let the repository's GitHub-flavoured Markdown build as a site
// without changing the source files.
import fs from 'node:fs'
import path from 'node:path'
import type MarkdownIt from 'markdown-it'

interface RepoLinkOptions {
  root: string
  repo: string
  pages: Set<string>
  pageUrl: (src: string) => string
}

/**
 * Resolve every relative link against the *source* file's folder (as on GitHub):
 * - a Markdown file that is a site page  -> its site URL
 * - a folder with a README.md page       -> that page
 * - anything else (code, YAML, licences) -> the file or folder on GitHub
 */
export function repoLinks(md: MarkdownIt, opts: RepoLinkOptions) {
  const { root, repo, pages, pageUrl } = opts

  const resolve = (fromSrc: string, href: string): string | null => {
    if (/^([a-z][a-z0-9+.-]*:|#|\/)/i.test(href)) return null
    const m = href.match(/^([^#?]*)(\?[^#]*)?(#.*)?$/)
    if (!m) return null
    const [, rawPath, , hash = ''] = m
    if (!rawPath) return null
    const target = path.posix.normalize(path.posix.join(path.posix.dirname(fromSrc), decodeURI(rawPath)))
    if (target.startsWith('..')) return null
    let clean = target.replace(/\/$/, '')
    // Skill assets are kept identical to templates/ (the validator checks): link the template page.
    const asset = clean.match(/^skills\/[^/]+\/assets\/(.+\.md)$/)
    if (asset && pages.has(`templates/${asset[1]}`)) clean = `templates/${asset[1]}`
    const abs = path.join(root, clean)
    let isDir = false
    try {
      isDir = fs.statSync(abs).isDirectory()
    } catch {
      /* missing: fall through to GitHub link */
    }
    if (pages.has(clean)) return pageUrl(clean) + hash
    if (isDir && pages.has(`${clean}/README.md`)) return pageUrl(`${clean}/README.md`) + hash
    if (isDir && pages.has(`${clean}/SKILL.md`)) return pageUrl(`${clean}/SKILL.md`) + hash
    const kind = isDir ? 'tree' : 'blob'
    return `${repo}/${kind}/main/${encodeURI(clean)}${hash}`
  }

  md.core.ruler.push('repo_links', (state) => {
    // realPath is the source file when a page is rewritten (e.g. README.md -> en/overview.md)
    const env = state.env as any
    const envPath: string | undefined = env?.realPath ?? env?.path
    if (!envPath) return
    const src = path.relative(root, envPath).split(path.sep).join('/')
    for (const block of state.tokens) {
      if (!block.children) continue
      for (const t of block.children) {
        if (t.type !== 'link_open') continue
        const href = t.attrGet('href')
        if (!href) continue
        const out = resolve(src, href)
        if (out) t.attrSet('href', out)
      }
    }
  })
}

// Tags we let through as real HTML. Anything else that looks like a tag
// (e.g. "<asset_id>", "<version>" used as placeholders) is shown as text,
// otherwise Vue would try to compile it as a component.
const HTML_TAGS = new Set(
  (
    'a abbr b blockquote br code dd del details div dl dt em h1 h2 h3 h4 h5 h6 hr i img ins kbd li ' +
    'mark ol p picture pre q s samp section small source span strong sub summary sup table tbody td ' +
    'tfoot th thead tr u ul video'
  ).split(' '),
)

export function unknownHtmlAsText(md: MarkdownIt) {
  const tagName = (html: string) => html.match(/^<\/?([A-Za-z][A-Za-z0-9-]*)/)?.[1]?.toLowerCase()
  const isComment = (html: string) => html.startsWith('<!--')
  md.core.ruler.after('inline', 'unknown_html_as_text', (state) => {
    for (const block of state.tokens) {
      if (block.type === 'html_block' && !isComment(block.content)) {
        const name = tagName(block.content.trim())
        if (!name || !HTML_TAGS.has(name)) {
          block.type = 'paragraph_text'
        }
      }
      if (!block.children) continue
      for (const t of block.children) {
        if (t.type === 'html_inline' && !isComment(t.content)) {
          const name = tagName(t.content)
          if (!name || !HTML_TAGS.has(name)) t.type = 'text'
        }
      }
    }
  })
  md.renderer.rules.paragraph_text = (tokens, idx) =>
    `<p>${md.utils.escapeHtml(tokens[idx].content.trim())}</p>\n`
}

/** ```mermaid fences -> a placeholder that the theme renders on the client (mermaid is loaded lazily). */
export function mermaidFence(md: MarkdownIt) {
  const fence = md.renderer.rules.fence!
  md.renderer.rules.fence = (tokens, idx, options, env, self) => {
    const t = tokens[idx]
    if (t.info.trim() === 'mermaid') {
      const code = encodeURIComponent(t.content)
      return `<div class="mermaid-diagram" data-code="${code}"><pre class="mermaid-fallback">${md.utils.escapeHtml(t.content)}</pre></div>\n`
    }
    return fence(tokens, idx, options, env, self)
  }
}
