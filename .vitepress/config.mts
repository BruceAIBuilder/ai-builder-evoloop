// Site config for https://aibuilderx.org
// The repository Markdown is the single source of truth: pages are built from the
// files where they live. Only the home pages live in site/.
import fs from 'node:fs'
import path from 'node:path'
import { defineConfig, type DefaultTheme } from 'vitepress'
import { slug as githubSlug } from 'github-slugger'
import { mermaidFence, repoLinks, unknownHtmlAsText } from './markdown'
import { mdUrl, writeAgentFiles } from './agent-files'

const ROOT = path.resolve(__dirname, '..')
const REPO = 'https://github.com/BruceAIBuilder/ai-builder-evoloop'
const SITE = 'https://aibuilderx.org'

// ---------------------------------------------------------------------------
// Which files become pages
// ---------------------------------------------------------------------------
const EXCLUDE_DIRS = new Set([
  'node_modules', '.git', '.vitepress', '.github', '.agents', '.claude', '.gemini', 'public',
])
const EXCLUDE_FILES = new Set(['CLAUDE.md', 'GEMINI.md', 'site/README.md'])
const EXCLUDE_PREFIX = [/^skills\/[^/]+\/assets\//] // copies of templates/ (validator keeps them in sync)

function walk(dir: string, out: string[] = []): string[] {
  for (const e of fs.readdirSync(path.join(ROOT, dir), { withFileTypes: true })) {
    const rel = dir ? `${dir}/${e.name}` : e.name
    if (e.isDirectory()) {
      if (!EXCLUDE_DIRS.has(e.name)) walk(rel, out)
    } else if (e.isFile() && e.name.endsWith('.md')) {
      if (!EXCLUDE_FILES.has(rel) && !EXCLUDE_PREFIX.some((re) => re.test(rel))) out.push(rel)
    }
  }
  return out
}
const SOURCES = walk('')

// Source path -> output path (lower-case, folder READMEs become folder index pages).
function outPath(src: string): string {
  if (src === 'site/index.md') return 'index.md'
  if (src.startsWith('site/')) return src.slice('site/'.length)
  if (src === 'README.zh-CN.md') return 'overview.md'
  if (src === 'README.md') return 'en/overview.md'
  const dir = path.posix.dirname(src)
  const base = path.posix.basename(src)
  if (dir !== '.' && (base === 'README.md' || base === 'SKILL.md')) return `${dir}/index.md`
  return (dir === '.' ? base : `${dir}/${base}`).toLowerCase()
}
const REWRITES: Record<string, string> = {}
for (const s of SOURCES) {
  const o = outPath(s)
  if (o !== s) REWRITES[s] = o
}
/** Site URL for a source Markdown file, e.g. docs/README.md -> /docs/ */
export function pageUrl(src: string): string {
  const o = REWRITES[src] ?? src
  return '/' + o.replace(/(^|\/)index\.md$/, '$1').replace(/\.md$/, '')
}
const PAGE_SET = new Set(SOURCES)

// ---------------------------------------------------------------------------
// Sidebar helpers: titles come from each file's first "# " heading
// ---------------------------------------------------------------------------
function title(src: string): string {
  const text = fs.readFileSync(path.join(ROOT, src), 'utf8')
  const fm = text.match(/^---[\s\S]*?\ntitle:\s*(.+)\n[\s\S]*?---/)
  if (fm) return fm[1].trim()
  const h = text.match(/^#\s+(.+)$/m)
  // Sidebar text is rendered as HTML: escape placeholders such as <asset_id> so they stay visible.
  return (h ? h[1] : path.posix.basename(src, '.md'))
    .replace(/[`*]/g, '')
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .trim()
}
const item = (src: string, text?: string): DefaultTheme.SidebarItem => ({
  text: text ?? title(src),
  link: pageUrl(src),
})
const exists = (src: string) => PAGE_SET.has(src)

function caseItems(): DefaultTheme.SidebarItem[] {
  return fs
    .readdirSync(path.join(ROOT, 'cases'), { withFileTypes: true })
    .filter((d) => d.isDirectory())
    .map((d) => d.name)
    .sort()
    .reverse()
    .map((name) => {
      const base = `cases/${name}`
      const parts = ['BLUEPRINT.md', 'BUILD.md', 'EVOLVE.md']
        .map((f) => `${base}/${f}`)
        .filter(exists)
        .map((s) => item(s))
      return {
        text: exists(`${base}/README.md`) ? title(`${base}/README.md`) : name,
        link: exists(`${base}/README.md`) ? pageUrl(`${base}/README.md`) : undefined,
        collapsed: true,
        items: parts,
      }
    })
}

function skillItems(): DefaultTheme.SidebarItem[] {
  return fs
    .readdirSync(path.join(ROOT, 'skills'), { withFileTypes: true })
    .filter((d) => d.isDirectory())
    .map((d) => d.name)
    .sort()
    .map((name) => {
      const refs = fs.existsSync(path.join(ROOT, 'skills', name, 'references'))
        ? fs
            .readdirSync(path.join(ROOT, 'skills', name, 'references'))
            .filter((f) => f.endsWith('.md'))
            .sort()
            .map((f) => item(`skills/${name}/references/${f}`, `references/${f}`))
        : []
      return {
        text: name,
        link: pageUrl(`skills/${name}/SKILL.md`),
        collapsed: refs.length ? true : undefined,
        items: refs.length ? refs : undefined,
      }
    })
}

// Starter blueprints, grouped by the `category` in their frontmatter (ai-work | work-scene).
function starterItems(category: string): DefaultTheme.SidebarItem[] {
  return SOURCES.filter((s) => /^starters\/[^/]+\.md$/.test(s) && !/\/(README|TEMPLATE)\.md$/.test(s))
    .filter((s) => new RegExp(`^category:\\s*${category}\\s*$`, 'm').test(fs.readFileSync(path.join(ROOT, s), 'utf8')))
    .sort()
    .map((s) => item(s))
}

// Explore works (快速构建): one folder per work, explore/<slug>/README.md (+ optional blueprint.md).
function exploreItems(): DefaultTheme.SidebarItem[] {
  return fs
    .readdirSync(path.join(ROOT, 'explore'), { withFileTypes: true })
    .filter((d) => d.isDirectory() && exists(`explore/${d.name}/README.md`))
    .map((d) => d.name)
    .sort()
    .map((name) => {
      const base = `explore/${name}`
      const subs = exists(`${base}/blueprint.md`) ? [item(`${base}/blueprint.md`, '蓝图全文')] : []
      return { text: title(`${base}/README.md`), link: pageUrl(`${base}/README.md`), collapsed: subs.length ? true : undefined, items: subs.length ? subs : undefined }
    })
}

function templateItems(): DefaultTheme.SidebarItem[] {
  return SOURCES.filter((s) => /^templates\/[^/]+\.md$/.test(s))
    .sort()
    .map((s) => item(s))
}

const zhSidebar: DefaultTheme.Sidebar = [
  {
    text: '开始',
    items: [
      item('docs/first-build.md', 'AI 新手 · 造出第一个 AI 作品'),
      item('START.md', 'AI Builder · 让 AI 带你跑三飞轮'),
      item('skills/evoloop/SKILL.md', 'evoloop 引导 Skill'),
      item('docs/agents.md', '支持的 Agent'),
      item('docs/quickstart.md', '快速上手'),
      item('templates/launch-prompt.md', '启动指令（复制给任意 AI）'),
      item('AGENTS.md', 'AGENTS.md（GitHub 模式入口）'),
      item('README.zh-CN.md', '概览'),
    ],
  },
  {
    text: '快速构建',
    collapsed: false,
    items: [item('explore/README.md', '全部作品'), ...exploreItems(), item('explore/TEMPLATE.md', '上架你的作品')],
  },
  {
    text: '起步蓝图',
    collapsed: false,
    items: [
      item('starters/README.md', '全部起步蓝图'),
      { text: 'AI 作品', items: starterItems('ai-work') },
      { text: '工作场景', collapsed: true, items: starterItems('work-scene') },
    ],
  },
  {
    text: '愿景与初心',
    items: [item('docs/why-ai-builder.md', '愿景与初心')],
  },
  {
    text: '工程体系',
    items: [
      item('ENGINEERING.md', '三飞轮工程体系'),
      item('docs/project-operations.md', '项目运营手册'),
      item('docs/governance-and-safety.md'),
      item('docs/glossary.md', '术语、编号与状态词表'),
      item('docs/vendor-best-practices.md'),
      item('docs/framework/README.md', '工程母本说明'),
      item('docs/README.md', '文档索引'),
    ],
  },
  {
    text: '案例',
    items: [item('cases/README.md', '案例库'), item('docs/case-protocol.md'), ...caseItems()],
  },
  {
    text: '工具包 Kit',
    items: [
      { text: 'Agent Skills', collapsed: false, items: skillItems() },
      { text: '模板', collapsed: true, items: templateItems() },
      item('evals/README.md', '方法论评测'),
    ],
  },
  {
    text: '社区',
    items: [
      item('CONTRIBUTING.md', '贡献指南'),
      item('proposals/README.md', '提案'),
      item('ROADMAP.md', '路线图'),
      item('GOVERNANCE.md', '治理'),
      item('docs/usability-test.md', '新手可用性测试'),
      item('docs/operations-playbook.md', '运营手册'),
      item('CODE_OF_CONDUCT.md', '行为准则'),
      item('SECURITY.md', '安全'),
      item('CHANGELOG.md', '更新日志'),
    ],
  },
]

const enSidebar: DefaultTheme.Sidebar = [
  {
    text: 'Start',
    items: [
      item('START.md', 'Start here (give your AI one URL)'),
      item('README.md', 'Overview'),
      item('AGENTS.md', 'AGENTS.md (entry for AI agents)'),
    ],
  },
  { text: 'Agent Skills (English)', items: skillItems() },
  {
    text: 'Chinese documentation',
    items: [
      item('docs/first-build.md', 'Build your first AI piece (zh)'),
      item('explore/README.md', 'Explore: remix a working piece (zh)'),
      item('starters/README.md', 'Starter blueprints (zh)'),
      item('docs/why-ai-builder.md', 'Vision and origins (zh)'),
      item('docs/quickstart.md', 'Quickstart (zh)'),
      item('ENGINEERING.md', 'Engineering system (zh)'),
      item('docs/case-protocol.md', 'Case protocol (zh)'),
      item('templates/launch-prompt.md', 'Launch prompt (zh)'),
    ],
  },
]

// ---------------------------------------------------------------------------
// Search: index Chinese as overlapping two-character tokens so CJK queries match.
// VitePress serialises this function into the browser, so it must be self-contained.
// ---------------------------------------------------------------------------
function tokenize(text: string): string[] {
  const out: string[] = []
  const parts = text.toLowerCase().match(/[\u3400-\u9fff\uf900-\ufaff]+|[\p{L}\p{N}_]+/gu) || []
  for (const w of parts) {
    if (/^[\u3400-\u9fff\uf900-\ufaff]+$/.test(w)) {
      if (w.length === 1) out.push(w)
      for (let i = 0; i < w.length - 1; i++) out.push(w.slice(i, i + 2))
    } else out.push(w)
  }
  return out
}

const SHARED_FOOTER = 'AI Builder X · 公益开放项目，不以商业为目的 · 文档与案例 CC BY 4.0 · 代码与构件 MIT'

const plainTitle = (src: string) =>
  title(src).replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&')

export default defineConfig({
    // Files for AI agents: llms.txt, llms-full.txt, a .md version of every page, the kit zip.
    buildEnd(siteConfig) {
      writeAgentFiles(siteConfig.outDir, {
        root: ROOT, site: SITE, repo: REPO, sources: SOURCES, pageUrl, title: plainTitle,
      })
    },
    // Point every page at its Markdown version and the site index for AI agents.
    transformHead({ pageData }) {
      const head: [string, Record<string, string>][] = [
        ['link', { rel: 'alternate', type: 'text/plain', title: 'llms.txt', href: '/llms.txt' }],
      ]
      const src = pageData.filePath
      if (PAGE_SET.has(src) && !src.startsWith('site/')) {
        head.push(['link', { rel: 'alternate', type: 'text/markdown', href: mdUrl(pageUrl(src)) }])
      }
      return head
    },
    title: 'AI Builder X',
    titleTemplate: ':title · AI Builder X',
    description: '构建智能 · 创造价值 · 进化自己 —— AI Builder EvoLoop 三飞轮：开放、公益的人机共进化工程体系。',
    cleanUrls: true,
    lastUpdated: false,
    srcExclude: [
      '**/node_modules/**',
      '.agents/**',
      '.claude/**',
      'CLAUDE.md',
      'GEMINI.md',
      'site/README.md',
      'skills/*/assets/**',
      '.github/**',
    ],
    rewrites: REWRITES,
    // The maintainer page stays out of the sitemap (it is also marked noindex).
    sitemap: { hostname: SITE, transformItems: (items) => items.filter((i) => !/^admin(\.html)?$/.test(i.url)) },
    vite: { publicDir: path.join(ROOT, 'site/public') },
    head: [
      ['link', { rel: 'icon', type: 'image/png', href: '/favicon.png' }],
      ['link', { rel: 'apple-touch-icon', href: '/apple-touch-icon.png' }],
      ['meta', { name: 'theme-color', content: '#f28a12' }],
      ['meta', { property: 'og:type', content: 'website' }],
      ['meta', { property: 'og:site_name', content: 'AI Builder X' }],
      ['meta', { property: 'og:image', content: `${SITE}/og.png` }],
      ['meta', { name: 'twitter:card', content: 'summary_large_image' }],
    ],
    markdown: {
      anchor: { slugify: (s: string) => githubSlug(s) },
      config(md) {
        md.use(unknownHtmlAsText)
        md.use(mermaidFence)
        md.use(repoLinks, { root: ROOT, repo: REPO, pages: PAGE_SET, pageUrl })
      },
    },
    locales: {
      root: {
        label: '简体中文',
        lang: 'zh-CN',
        themeConfig: {
          nav: [
            { text: 'AI 新手', link: '/docs/first-build' },
            { text: 'AI Builder', link: '/start' },
            { text: '快速构建', link: '/explore/' },
            { text: '起步蓝图', link: '/starters/' },
            { text: '工程体系', link: '/engineering' },
            { text: '工具包', link: '/skills/evoloop-builder/' },
            { text: '案例', link: '/cases/' },
            { text: '愿景与初心', link: '/docs/why-ai-builder' },
            { text: '参与贡献', link: '/contributing' },
            { text: '留言', link: '/feedback' },
          ],
          sidebar: zhSidebar,
          editLink: { pattern: `${REPO}/edit/main/:path`, text: '在 GitHub 上改进此页' },
          docFooter: { prev: '上一页', next: '下一页' },
          outline: { label: '本页目录', level: [2, 3] },
          returnToTopLabel: '回到顶部',
          sidebarMenuLabel: '目录',
          darkModeSwitchLabel: '外观',
          langMenuLabel: '语言',
          footer: { message: SHARED_FOOTER, copyright: 'AI Builder EvoLoop contributors' },
        },
      },
      en: {
        label: 'English',
        lang: 'en',
        link: '/en/',
        description: 'Build Intelligence. Create Value. Evolve Yourself. — AI Builder EvoLoop, an open, non-profit engineering system for human–AI co-evolution.',
        themeConfig: {
          nav: [
            { text: 'Start', link: '/start' },
            { text: 'Overview', link: '/en/overview' },
            { text: 'For coding agents', link: '/agents' },
            { text: 'Vision (zh)', link: '/docs/why-ai-builder' },
            { text: 'Skills', link: '/skills/evoloop-builder/' },
            { text: 'Feedback', link: '/en/feedback' },
          ],
          sidebar: { '/en/': enSidebar },
          editLink: { pattern: `${REPO}/edit/main/:path`, text: 'Improve this page on GitHub' },
          footer: {
            message: 'AI Builder X · a non-profit open project · Docs & cases CC BY 4.0 · Code & building blocks MIT',
            copyright: 'AI Builder EvoLoop contributors',
          },
        },
      },
    },
    themeConfig: {
      logo: { light: '/logo-nav.png', dark: '/logo-nav-dark.png', alt: 'AI Builder X' },
      siteTitle: 'AI Builder X',
      i18nRouting: false,
      socialLinks: [{ icon: 'github', link: REPO }],
      externalLinkIcon: true,
      search: {
        provider: 'local',
        options: {
          miniSearch: {
            options: { tokenize },
            searchOptions: { prefix: true, fuzzy: 0.1, combineWith: 'AND', tokenize },
          },
          locales: {
            root: {
              translations: {
                button: { buttonText: '搜索', buttonAriaLabel: '搜索' },
                modal: {
                  noResultsText: '没有找到结果',
                  resetButtonTitle: '清除',
                  displayDetails: '显示详情',
                  footer: { selectText: '打开', navigateText: '切换', closeText: '关闭' },
                },
              },
            },
          },
        },
      },
    },
})
