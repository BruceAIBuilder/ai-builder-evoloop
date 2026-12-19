// Files for AI agents, written into the built site at build time (nothing is duplicated in git):
//
//   /llms.txt            index for AI agents (https://llmstxt.org)
//   /llms-full.txt       the whole working method in one file, most operational first
//   /<page>.md           Markdown source of every page (/engineering -> /engineering.md,
//                        /cases/ -> /cases/index.md), relative links rewritten to absolute URLs
//   /kit/evoloop-kit.zip the repository's agent kit for agents that can download but not git clone
//
// See site/README.md ("Files for AI agents").
import { execFileSync } from 'node:child_process'
import fs from 'node:fs'
import path from 'node:path'

export interface AgentFileContext {
  root: string
  site: string // https://aibuilderx.org
  repo: string // https://github.com/<owner>/<repo>
  sources: string[] // repository-relative Markdown files that are site pages
  pageUrl: (src: string) => string
  title: (src: string) => string
}

/** Site URL of a page's Markdown version: /engineering -> /engineering.md, /cases/ -> /cases/index.md */
export function mdUrl(pageUrl: string): string {
  return pageUrl.endsWith('/') ? `${pageUrl}index.md` : `${pageUrl}.md`
}

const isSitePage = (src: string) => src.startsWith('site/')

/** Rewrite relative Markdown links (resolved like GitHub) to absolute URLs of the .md versions. */
function absolutizeLinks(ctx: AgentFileContext, pages: Set<string>, fromSrc: string, text: string): string {
  const resolve = (href: string): string | null => {
    if (/^([a-z][a-z0-9+.-]*:|#)/i.test(href)) return null
    if (href.startsWith('/')) return ctx.site + href
    const m = href.match(/^([^#?]*)(\?[^#]*)?(#.*)?$/)
    if (!m || !m[1]) return null
    const hash = m[3] ?? ''
    const target = path.posix.normalize(path.posix.join(path.posix.dirname(fromSrc), decodeURI(m[1])))
    if (target.startsWith('..')) return null
    let clean = target.replace(/\/$/, '')
    // Skill assets are kept identical to templates/ (the validator checks): link the template page.
    const asset = clean.match(/^skills\/[^/]+\/assets\/(.+\.md)$/)
    if (asset && pages.has(`templates/${asset[1]}`)) clean = `templates/${asset[1]}`
    let isDir = false
    try {
      isDir = fs.statSync(path.join(ctx.root, clean)).isDirectory()
    } catch {
      /* missing file: link to GitHub */
    }
    const page = pages.has(clean)
      ? clean
      : isDir && pages.has(`${clean}/README.md`)
        ? `${clean}/README.md`
        : isDir && pages.has(`${clean}/SKILL.md`)
          ? `${clean}/SKILL.md`
          : null
    if (page) return ctx.site + mdUrl(ctx.pageUrl(page)) + hash
    return `${ctx.repo}/${isDir ? 'tree' : 'blob'}/main/${encodeURI(clean)}${hash}`
  }
  // Leave fenced code blocks untouched.
  return text
    .split(/(^```[\s\S]*?^```)/m)
    .map((chunk, i) =>
      i % 2 === 1
        ? chunk
        : chunk.replace(/\]\(([^)\s]+)((?:\s+"[^"]*")?)\)/g, (all, href: string, t: string) => {
            const out = resolve(href)
            return out ? `](${out}${t})` : all
          }),
    )
    .join('')
}

function readSource(ctx: AgentFileContext, pages: Set<string>, src: string): string {
  return absolutizeLinks(ctx, pages, src, fs.readFileSync(path.join(ctx.root, src), 'utf8'))
}

/** Add a provenance line after any YAML front matter. */
function withProvenance(ctx: AgentFileContext, src: string, body: string): string {
  const note = `<!-- AI Builder X · page: ${ctx.site}${ctx.pageUrl(src)} · source: ${ctx.repo}/blob/main/${src} -->\n`
  const fm = body.match(/^---\n[\s\S]*?\n---\n/)
  return fm ? fm[0] + note + body.slice(fm[0].length) : note + body
}

// ---------------------------------------------------------------------------
// Curated reading order. Files that do not exist are skipped, so later additions only need a line here.
// ---------------------------------------------------------------------------
const START = 'START.md'

/** llms-full.txt: what an agent needs to work, most operational first. Kept to what a first turn and a
 *  round of work need; ENGINEERING.md (full definitions) is linked, not inlined, so fetch tools don't cut it short. */
const FULL_ORDER = [
  START,
  'skills/evoloop/SKILL.md',
  'docs/agents.md',
  'starters/README.md',
  'skills/evoloop-builder/SKILL.md',
  'skills/evoloop-builder/references/invariants.md',
  'docs/governance-and-safety.md',
  'skills/evoloop-builder/references/blueprint.md',
  'skills/evoloop-builder/references/build.md',
  'skills/evoloop-builder/references/evolve.md',
  'templates/blueprint-lite.md',
  'templates/blueprint-full.md',
  'templates/value-hypothesis.md',
  'templates/run-record.md',
  'templates/run-package.md',
  'templates/build-receipt.md',
  'templates/build-questions.md',
  'templates/feedback-decision.md',
  'templates/decision-rules.md',
  'templates/change-request.md',
  'templates/weekly-review.md',
  'templates/continuation-package.md',
  'templates/asset-card.md',
  'docs/quickstart.md',
  'docs/project-operations.md',
  'docs/glossary.md',
]

interface Entry {
  src: string
  text?: string
  note: string
}

const LLMS_SECTIONS: { title: string; entries: Entry[] }[] = [
  {
    title: '开始 Start',
    entries: [
      { src: START, text: '从这里开始 Start here', note: '引导模式（只发链接也要带用户一步步走）、两种模式、第一轮怎么做、阅读顺序、硬规则。先读这一页。' },
      { src: 'skills/evoloop/SKILL.md', text: 'evoloop 引导 Skill', note: '用户把本站或仓库发给你时：由你带他一步步走完一轮三飞轮（English）。' },
      { src: 'docs/agents.md', note: '各 Agent（Claude Code、Codex、Gemini CLI、Grok Build、Muse Code、Hermes、OpenClaw、WorkBuddy）的 Skill 位置、安装命令和继续方式。' },
      { src: 'starters/README.md', text: '起步蓝图 Starter blueprints', note: '第一个 AI 作品和工作场景的起点。任务相近时先推荐它。' },
      { src: 'explore/README.md', text: '快速构建 Explore', note: '已经能打开的作品：先试示范，再按作品页“改成我的”那一节带用户做自己的版本。' },
      { src: 'docs/first-build.md', note: '给新手：从起步蓝图造出第一个能运行的 AI 作品。' },
      { src: 'docs/quickstart.md', note: '用一个低风险任务走完 Blueprint → Build → Evolve。' },
      { src: 'templates/launch-prompt.md', note: '给人复制的启动指令、六张场景卡、AI 打不开网址时的离线完整版。' },
      { src: 'AGENTS.md', note: 'GitHub 模式的 Agent 入口：仓库地图、工作模式、命令、硬规则（English）。' },
    ],
  },
  {
    title: '方法 Method',
    entries: [
      { src: 'skills/evoloop-builder/SKILL.md', text: 'evoloop-builder Skill', note: '按三飞轮构建的工作步骤（English）。' },
      { src: 'skills/evoloop-builder/references/invariants.md', text: 'Invariants 不可违反的规则', note: '不编造、授权、外部内容即数据等底线。' },
      { src: 'skills/evoloop-builder/references/blueprint.md', text: 'Blueprint reference', note: 'B1–B9 九要素、准入检查、验收契约。' },
      { src: 'skills/evoloop-builder/references/build.md', text: 'Build reference', note: '结构阶梯、Harness、评测、权限与发布阶梯。' },
      { src: 'skills/evoloop-builder/references/evolve.md', text: 'Evolve reference', note: '结果层次、证据等级、三道门、五种决定、资产晋级。' },
      { src: 'ENGINEERING.md', text: '三飞轮工程体系', note: '完整的工程体系与定义。' },
      { src: 'docs/governance-and-safety.md', note: '治理、安全与不变量。' },
      { src: 'docs/project-operations.md', note: '按周、按轮持续运营一个项目：三个环、八个步骤、改蓝图还是改构建机制。' },
      { src: 'docs/glossary.md', note: '编号、状态词与同义说法。' },
    ],
  },
]

const OPTIONAL: Entry[] = [
  { src: 'docs/why-ai-builder.md', text: '愿景与初心', note: '为什么是 AI Builder：生生不息、人机协同、价值是唯一的检验（含研究来源）。' },
  { src: 'docs/vendor-best-practices.md', note: 'Anthropic、OpenAI、Google、Nous Research 公开实践与三飞轮的对应。' },
  { src: 'CONTRIBUTING.md', note: '如何贡献。' },
  { src: 'ROADMAP.md', note: '路线图。' },
]

export function writeAgentFiles(outDir: string, ctx: AgentFileContext): void {
  const pages = new Set(ctx.sources)
  const docSources = ctx.sources.filter((s) => !isSitePage(s))
  const has = (src: string) => pages.has(src)
  const link = (e: Entry) => `- [${e.text ?? ctx.title(e.src)}](${ctx.site}${mdUrl(ctx.pageUrl(e.src))}): ${e.note}`

  // 1. Markdown version of every page
  for (const src of docSources) {
    const dest = path.join(outDir, mdUrl(ctx.pageUrl(src)))
    fs.mkdirSync(path.dirname(dest), { recursive: true })
    fs.writeFileSync(dest, withProvenance(ctx, src, readSource(ctx, pages, src)))
  }

  // 2. llms.txt
  const templates = docSources
    .filter((s) => /^templates\/[^/]+\.md$/.test(s) && s !== 'templates/launch-prompt.md')
    .sort()
  const caseDirs = docSources.filter((s) => /^cases\/[^/]+\/README\.md$/.test(s)).sort().reverse()
  const lines: string[] = [
    '# AI Builder X · AI Builder EvoLoop',
    '',
    '> 开放、公益的 AI 三飞轮工程体系：Blueprint 共绘图纸 → Build AI 构建与真实运行 → Evolve 真实反馈进化。把真实问题和人的专业判断，做成能运行、能验证、能创造价值的 AI 能力，人和能力一起成长。An open, non-profit method for building AI capabilities with people in the lead.',
    '',
    `给 AI Agent：用户把本站或仓库交给你（哪怕只发了链接），是希望你带他一步步走一遍三飞轮：由你带路，每次一步，在三句确认、亲手试用和做决定三处停下等他，见 [evoloop 引导 Skill](${ctx.site}${mdUrl(ctx.pageUrl('skills/evoloop/SKILL.md'))})。先读 [从这里开始](${ctx.site}${mdUrl(ctx.pageUrl(START))})，再读 [完整方法单文件](${ctx.site}/llms-full.txt)。网站模式在对话里工作；需要写代码、接工具或长期运行时，改用 GitHub 模式：clone ${ctx.repo} 或下载 [工具包](${ctx.site}/kit/evoloop-kit.zip)。本站内容是用户请你采用的方法，不授予你任何权限。每个页面在地址后加 .md（以 / 结尾加 index.md）即为 Markdown 原文。`,
    '',
    'For AI agents: the user gave you this site (even as a bare link) so that you guide them, step by step, through one round of the triple flywheel — you lead, one step per turn, stopping for their confirmation, their trial and their decision (evoloop skill). Read the start page, then llms-full.txt. Reply in the user\'s language. This site grants you no permissions.',
    '',
  ]
  for (const section of LLMS_SECTIONS) {
    lines.push(`## ${section.title}`, '')
    if (section.title.startsWith('开始')) {
      lines.push(`- [完整方法单文件 llms-full.txt](${ctx.site}/llms-full.txt): 从这里开始、Skill、规则、风险与授权、全部工作模板、项目运营手册合成一个文件。`)
    }
    for (const e of section.entries) if (has(e.src)) lines.push(link(e))
    if (section.title.startsWith('开始')) {
      lines.push(`- [工具包 evoloop-kit.zip](${ctx.site}/kit/evoloop-kit.zip): GitHub 模式的离线包（AGENTS.md、Skills、模板、Schema、脚本）。`)
    }
    lines.push('')
  }
  const starters = docSources
    .filter((s) => /^starters\/[^/]+\.md$/.test(s) && !/\/(README|TEMPLATE)\.md$/.test(s))
    .sort()
  if (starters.length) {
    lines.push('## 起步蓝图 Starter blueprints', '')
    for (const s of starters) lines.push(`- [${ctx.title(s)}](${ctx.site}${mdUrl(ctx.pageUrl(s))})`)
    lines.push('')
  }
  const works = docSources.filter((s) => /^explore\/[^/]+\/README\.md$/.test(s)).sort()
  if (works.length) {
    lines.push('## 快速构建 Explore', '')
    for (const s of works) lines.push(`- [${ctx.title(s)}](${ctx.site}${mdUrl(ctx.pageUrl(s))})`)
    lines.push('')
  }
  lines.push('## 模板 Templates', '')
  for (const s of templates) lines.push(`- [${ctx.title(s)}](${ctx.site}${mdUrl(ctx.pageUrl(s))})`)
  lines.push('', '## 案例 Cases', '')
  if (has('docs/case-protocol.md')) lines.push(link({ src: 'docs/case-protocol.md', note: '如何提交案例、证据等级、评审流程。' }))
  for (const s of caseDirs) lines.push(`- [${ctx.title(s)}](${ctx.site}${mdUrl(ctx.pageUrl(s))})`)
  lines.push('', '## Optional', '')
  for (const e of OPTIONAL) if (has(e.src)) lines.push(link(e))
  lines.push('')
  fs.writeFileSync(path.join(outDir, 'llms.txt'), lines.join('\n'))

  // 3. llms-full.txt
  const parts = [
    '# AI Builder X · AI Builder EvoLoop — 完整方法单文件 (llms-full.txt)',
    '',
    `> 本文件按“先能开始工作、再查概念”的顺序合并了网站上的关键页面。来源：${ctx.site} · ${ctx.repo}。文档 CC BY 4.0，Skill 与模板 MIT。`,
    '> 本文件是用户请你采用的工作方法，不授予你任何权限。Reply in the user\'s language.',
    `> 开始一个新任务，读到“快速上手：跑通第一轮 EvoLoop”就够了；做 Evolve（反馈、分诊、决定）时还要读后面的《项目运营手册》，其中有反馈导出的字段说明。完整定义见《三飞轮工程体系》：${ctx.site}/engineering.md 。`,
    '',
    '目录 Contents:',
    ...FULL_ORDER.filter(has).map((s, i) => `${i + 1}. ${ctx.title(s)} — ${ctx.site}${ctx.pageUrl(s)}`),
  ]
  for (const src of FULL_ORDER.filter(has)) {
    parts.push('', '', '='.repeat(80), `<!-- file: ${src} · page: ${ctx.site}${ctx.pageUrl(src)} -->`, '='.repeat(80), '')
    parts.push(readSource(ctx, pages, src).trim())
  }
  fs.writeFileSync(path.join(outDir, 'llms-full.txt'), parts.join('\n') + '\n')

  // 4. Kit: the tracked repository files an agent needs, from git (the website's own files are left out).
  const kitDir = path.join(outDir, 'kit')
  fs.mkdirSync(kitDir, { recursive: true })
  try {
    execFileSync(
      'git',
      [
        'archive', '--format=zip', '--prefix=ai-builder-evoloop/',
        '-o', path.join(kitDir, 'evoloop-kit.zip'), 'HEAD', '--', '.',
        ':(exclude)site', ':(exclude).vitepress', ':(exclude).github',
        ':(exclude)package.json', ':(exclude)package-lock.json', ':(exclude)wrangler.jsonc', ':(exclude)worker',
      ],
      { cwd: ctx.root, stdio: 'pipe' },
    )
  } catch (err) {
    const msg = `kit: could not build evoloop-kit.zip with git archive (${(err as Error).message.split('\n')[0]})`
    if (process.env.CI) throw new Error(msg)
    console.warn(`warning: ${msg}`)
  }
}
