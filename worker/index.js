// aibuilderx.org Worker: static pages are served by Cloudflare assets; this script only runs for
// the paths in wrangler.jsonc "run_worker_first": the feedback API and a few files AI agents read.
//
// Privacy by design (see site/README.md, "Feedback"):
// - no cookies, no IP addresses, no full user agents are stored; dates are kept to the day;
// - free text is redacted on arrival (email, phone, ID numbers, likely secrets);
// - messages are private until the writer agreed to public display AND the maintainer approved them.

const SITE_ORIGINS = new Set(['https://aibuilderx.org', 'https://www.aibuilderx.org'])
const LOCAL_ORIGIN = /^http:\/\/(localhost|127\.0\.0\.1)(:\d+)?$/

const MESSAGE_TYPES = ['suggestion', 'question', 'share', 'other']
const PAGE_REASONS = ['unclear', 'broken_steps', 'ai_off_track', 'missing']
const EVENTS = new Set(['copy_prompt'])
const STATUSES = ['new', 'pending', 'approved', 'hidden', 'spam', 'done']

// Site receipt: only choices plus one optional line. Values are short codes; the page shows labels.
const RECEIPT_FIELDS = {
  starter: { max: 60, re: /^[a-z0-9-]+$/ },
  tool: { max: 40, re: /^[a-z0-9-]+$/ },
  step: { values: ['0', '1', '2', '3', '4', '5'] },
  result: { values: ['built_tests_pass', 'built_tests_fail', 'not_built', 'gave_up'] },
  stuck: { values: ['none', 'unclear', 'ai_off_track', 'tool_limit', 'no_idea', 'too_long', 'other'] },
  duration: { values: ['30m', '1h', 'half_day', 'longer'] },
  stops: { values: ['all', 'some', 'none', 'unsure'] },
}

// Which agent-facing files are counted when read, and how readers are grouped.
const COUNTED_READS = {
  '/llms.txt': 'llms',
  '/llms-full.txt': 'llms_full',
  '/start.md': 'start_md',
  '/kit/evoloop-kit.zip': 'kit',
}
const READER_FAMILIES = [
  ['claude', /claude|anthropic/i],
  ['openai', /chatgpt|openai|gptbot|oai-/i],
  ['google', /gemini|google/i],
  ['perplexity', /perplexity/i],
  ['bytedance', /bytespider|doubao|bytedance/i],
  ['deepseek', /deepseek/i],
  ['kimi', /kimi|moonshot/i],
  ['script', /curl|wget|python|node|axios|go-http|httpx|undici|okhttp|java\//i],
  ['browser', /mozilla/i],
]

const today = () => new Date().toISOString().slice(0, 10)

function json(data, status = 200, extra = {}) {
  return new Response(JSON.stringify(data), {
    status,
    headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store', ...extra },
  })
}
const fail = (status, error) => json({ ok: false, error }, status)

/** Mask things that must never be stored: emails, phone numbers, ID numbers, likely keys and tokens. */
export function redact(text) {
  return String(text)
    .replace(/[\w.+-]+@[\w-]+(\.[\w-]+)+/g, '[已遮蔽]')
    .replace(/\b(sk|pk|rk|ghp|gho|ghs|github_pat|xox[abpr]|AKIA)[-_A-Za-z0-9]{12,}\b/g, '[已遮蔽]')
    .replace(/\b[1-9]\d{5}(19|20)\d{2}(0[1-9]|1[0-2])(0[1-9]|[12]\d|3[01])\d{3}[\dXx]\b/g, '[已遮蔽]')
    .replace(/(\+?\d[\d -]{8,}\d)/g, (m) => (m.replace(/\D/g, '').length >= 9 ? '[已遮蔽]' : m))
    .replace(/\b[A-Za-z0-9_\-]{40,}\b/g, '[已遮蔽]')
}

function cleanText(value, max) {
  if (value == null) return ''
  // Drop control characters except newlines and tabs; collapse long blank runs.
  const s = String(value).replace(/[\u0000-\u0008\u000b-\u001f\u007f]/g, '').replace(/\n{3,}/g, '\n\n').trim()
  return s.length > max ? null : redact(s)
}

function cleanPath(value) {
  if (value == null || value === '') return null
  const s = String(value)
  if (s.length > 200 || !s.startsWith('/') || /[\s<>"']/.test(s)) return undefined
  return s
}

const pick = (value, allowed) => (allowed.includes(value) ? value : undefined)

// Browsers send Origin on POST: accept our own site (same origin, or the other of www / bare domain).
function originAllowed(request) {
  const origin = request.headers.get('origin')
  if (!origin) return true // scripts such as scripts/send_receipt.py send no Origin
  if (SITE_ORIGINS.has(origin) || LOCAL_ORIGIN.test(origin)) return true
  try {
    return new URL(origin).host === new URL(request.url).host
  } catch {
    return false
  }
}

async function limited(env, key) {
  if (!env.FEEDBACK_LIMITER) return false
  try {
    const { success } = await env.FEEDBACK_LIMITER.limit({ key })
    return !success
  } catch {
    return false
  }
}

const clientKey = (request) => request.headers.get('cf-connecting-ip') || 'unknown'

async function bump(env, name, day = today()) {
  if (!env.DB) return
  await env.DB.prepare(
    'INSERT INTO counters (day, name, n) VALUES (?1, ?2, 1) ON CONFLICT (day, name) DO UPDATE SET n = n + 1',
  )
    .bind(day, name)
    .run()
}

// ---------------------------------------------------------------------------
// Public API
// ---------------------------------------------------------------------------

/** Validate a submission. Returns { row } or { error }. */
export function validateSubmission(input) {
  if (!input || typeof input !== 'object') return { error: 'bad_json' }
  if (input.hp) return { error: 'rejected' } // honeypot filled in: a bot
  const lang = input.lang === 'en' ? 'en' : 'zh'
  const page = cleanPath(input.page)
  if (page === undefined) return { error: 'bad_page' }
  const row = { kind: input.kind, lang, page, rating: null, reason: null, type: null, nickname: null,
    body: null, public_ok: 0, data: null, status: 'new' }

  if (input.kind === 'page') {
    row.rating = pick(input.rating, ['up', 'down'])
    if (!row.rating) return { error: 'bad_rating' }
    if (input.reason != null && input.reason !== '') {
      row.reason = pick(input.reason, PAGE_REASONS)
      if (!row.reason) return { error: 'bad_reason' }
    }
    const body = cleanText(input.body, 200)
    if (body === null) return { error: 'too_long' }
    row.body = body || null
    if (!page) return { error: 'bad_page' }
    return { row }
  }

  if (input.kind === 'message') {
    if (!(Number(input.elapsed) >= 3000)) return { error: 'too_fast' }
    row.type = pick(input.type, MESSAGE_TYPES)
    if (!row.type) return { error: 'bad_type' }
    const body = cleanText(input.body, 1000)
    if (body === null) return { error: 'too_long' }
    if (body.length < 10) return { error: 'too_short' }
    const nickname = cleanText(input.nickname, 20)
    if (nickname === null) return { error: 'nickname_too_long' }
    row.body = body
    row.nickname = nickname || null
    row.public_ok = input.public_ok === true ? 1 : 0
    row.status = 'pending'
    return { row }
  }

  if (input.kind === 'receipt') {
    const src = input.data && typeof input.data === 'object' ? input.data : {}
    const data = {}
    for (const [key, rule] of Object.entries(RECEIPT_FIELDS)) {
      const v = src[key]
      if (v == null || v === '') continue
      const s = String(v)
      if (rule.values ? !rule.values.includes(s) : s.length > rule.max || !rule.re.test(s)) return { error: `bad_${key}` }
      data[key] = s
    }
    if (!data.result) return { error: 'bad_result' }
    const stuckPage = cleanPath(src.stuck_page)
    if (stuckPage === undefined) return { error: 'bad_stuck_page' }
    if (stuckPage) data.stuck_page = stuckPage
    const body = cleanText(input.body, 200)
    if (body === null) return { error: 'too_long' }
    row.body = body || null
    row.data = JSON.stringify(data)
    return { row }
  }

  return { error: 'bad_kind' }
}

async function submit(request, env) {
  if (!originAllowed(request)) return fail(403, 'origin')
  if (await limited(env, `w:${clientKey(request)}`)) return fail(429, 'slow_down')
  let input
  try {
    input = await request.json()
  } catch {
    return fail(400, 'bad_json')
  }
  const { row, error } = validateSubmission(input)
  if (error) return fail(400, error)
  const res = await env.DB.prepare(
    `INSERT INTO feedback (day, kind, lang, page, rating, reason, type, nickname, body, public_ok, data, status)
     VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7, ?8, ?9, ?10, ?11, ?12)`,
  )
    .bind(today(), row.kind, row.lang, row.page, row.rating, row.reason, row.type, row.nickname, row.body,
      row.public_ok, row.data, row.status)
    .run()
  return json({ ok: true, id: res.meta?.last_row_id ?? null }, 201)
}

async function listMessages(url, env) {
  const lang = url.searchParams.get('lang')
  const before = Number(url.searchParams.get('before')) || 2 ** 53
  const where = ["kind = 'message'", "status = 'approved'", 'public_ok = 1', 'id < ?1']
  const args = [before]
  if (lang === 'zh' || lang === 'en') {
    where.push('lang = ?2')
    args.push(lang)
  }
  const { results } = await env.DB.prepare(
    `SELECT id, day, type, nickname, body, reply, reply_day FROM feedback WHERE ${where.join(' AND ')}
     ORDER BY id DESC LIMIT 30`,
  )
    .bind(...args)
    .all()
  return json({ ok: true, messages: results }, 200, { 'cache-control': 'public, max-age=60' })
}

async function event(request, env) {
  if (!originAllowed(request)) return fail(403, 'origin')
  if (await limited(env, `e:${clientKey(request)}`)) return fail(429, 'slow_down')
  let input
  try {
    input = JSON.parse(await request.text())
  } catch {
    return fail(400, 'bad_json')
  }
  if (!EVENTS.has(input?.name)) return fail(400, 'bad_event')
  await bump(env, input.name)
  return json({ ok: true })
}

// ---------------------------------------------------------------------------
// Maintainer API (Authorization: Bearer <ADMIN_TOKEN>)
// ---------------------------------------------------------------------------

async function sameSecret(a, b) {
  const enc = new TextEncoder()
  const [x, y] = await Promise.all([crypto.subtle.digest('SHA-256', enc.encode(a)), crypto.subtle.digest('SHA-256', enc.encode(b))])
  return crypto.subtle.timingSafeEqual ? crypto.subtle.timingSafeEqual(x, y) : bytesEqual(new Uint8Array(x), new Uint8Array(y))
}
function bytesEqual(a, b) {
  let d = 0
  for (let i = 0; i < a.length; i++) d |= a[i] ^ b[i]
  return d === 0 && a.length === b.length
}

async function authorized(request, env) {
  if (!env.ADMIN_TOKEN) return 'not_configured'
  const header = request.headers.get('authorization') || ''
  const token = header.startsWith('Bearer ') ? header.slice(7) : ''
  if (token && (await sameSecret(token, env.ADMIN_TOKEN))) return 'ok'
  return 'denied'
}

async function admin(request, url, env) {
  const auth = await authorized(request, env)
  if (auth === 'not_configured') return fail(503, 'admin_not_configured')
  if (auth !== 'ok') {
    if (await limited(env, `a:${clientKey(request)}`)) return fail(429, 'slow_down')
    return fail(401, 'unauthorized')
  }
  const path = url.pathname.replace(/^\/api\/admin/, '')

  if (request.method === 'GET' && path === '/items') {
    const kind = url.searchParams.get('kind')
    const status = url.searchParams.get('status')
    const limit = Math.min(Number(url.searchParams.get('limit')) || 50, 200)
    const offset = Math.max(Number(url.searchParams.get('offset')) || 0, 0)
    const where = []
    const args = []
    if (['page', 'message', 'receipt'].includes(kind)) {
      args.push(kind)
      where.push(`kind = ?${args.length}`)
    }
    if (STATUSES.includes(status)) {
      args.push(status)
      where.push(`status = ?${args.length}`)
    }
    args.push(limit, offset)
    const { results } = await env.DB.prepare(
      `SELECT * FROM feedback ${where.length ? 'WHERE ' + where.join(' AND ') : ''}
       ORDER BY id DESC LIMIT ?${args.length - 1} OFFSET ?${args.length}`,
    )
      .bind(...args)
      .all()
    return json({ ok: true, items: results })
  }

  const one = path.match(/^\/items\/(\d+)$/)
  if (one && request.method === 'POST') {
    let input
    try {
      input = await request.json()
    } catch {
      return fail(400, 'bad_json')
    }
    const sets = []
    const args = []
    if (input.status != null) {
      if (!STATUSES.includes(input.status)) return fail(400, 'bad_status')
      args.push(input.status)
      sets.push(`status = ?${args.length}`)
    }
    if (input.reply != null) {
      const reply = String(input.reply).trim()
      if (reply.length > 1000) return fail(400, 'too_long')
      args.push(reply || null, reply ? today() : null)
      sets.push(`reply = ?${args.length - 1}`, `reply_day = ?${args.length}`)
    }
    if (!sets.length) return fail(400, 'nothing_to_change')
    args.push(Number(one[1]))
    const res = await env.DB.prepare(`UPDATE feedback SET ${sets.join(', ')} WHERE id = ?${args.length}`)
      .bind(...args)
      .run()
    return res.meta?.changes ? json({ ok: true }) : fail(404, 'not_found')
  }
  if (one && request.method === 'DELETE') {
    const res = await env.DB.prepare('DELETE FROM feedback WHERE id = ?1').bind(Number(one[1])).run()
    return res.meta?.changes ? json({ ok: true }) : fail(404, 'not_found')
  }

  if (request.method === 'GET' && path === '/summary') {
    const since = new Date(Date.now() - 30 * 864e5).toISOString().slice(0, 10)
    const [byStatus, counters] = await env.DB.batch([
      env.DB.prepare('SELECT kind, status, COUNT(*) AS n FROM feedback GROUP BY kind, status'),
      env.DB.prepare('SELECT name, SUM(n) AS n FROM counters WHERE day >= ?1 GROUP BY name ORDER BY n DESC').bind(since),
    ])
    return json({ ok: true, since, byStatus: byStatus.results, counters: counters.results })
  }

  if (request.method === 'GET' && path === '/export') {
    const since = /^\d{4}-\d{2}-\d{2}$/.test(url.searchParams.get('since') || '') ? url.searchParams.get('since') : '0000-00-00'
    const [items, counters] = await env.DB.batch([
      env.DB.prepare('SELECT * FROM feedback WHERE day >= ?1 ORDER BY id').bind(since),
      env.DB.prepare('SELECT * FROM counters WHERE day >= ?1 ORDER BY day, name').bind(since),
    ])
    return json({ ok: true, since, exported: today(), items: items.results, counters: counters.results })
  }

  return fail(404, 'not_found')
}

// ---------------------------------------------------------------------------
// Entry point
// ---------------------------------------------------------------------------

function readerFamily(ua) {
  for (const [name, re] of READER_FAMILIES) if (re.test(ua)) return name
  return 'other'
}

export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url)

    const counted = COUNTED_READS[url.pathname]
    if (counted) {
      if (request.method === 'GET') {
        const name = `read:${counted}:${readerFamily(request.headers.get('user-agent') || '')}`
        ctx.waitUntil(bump(env, name).catch(() => {}))
      }
      return env.ASSETS.fetch(request)
    }

    if (!url.pathname.startsWith('/api/')) return env.ASSETS.fetch(request)
    if (!env.DB) return fail(503, 'storage_unavailable')

    try {
      if (url.pathname === '/api/feedback' && request.method === 'POST') return await submit(request, env)
      if (url.pathname === '/api/messages' && request.method === 'GET') return await listMessages(url, env)
      if (url.pathname === '/api/event' && request.method === 'POST') return await event(request, env)
      if (url.pathname.startsWith('/api/admin/')) return await admin(request, url, env)
      return fail(404, 'not_found')
    } catch (err) {
      // A missing table means the migrations have not run yet (see .github/workflows/deploy.yml).
      const msg = String(err && err.message)
      if (/no such table/i.test(msg)) return fail(503, 'storage_not_ready')
      console.error(msg)
      return fail(500, 'server_error')
    }
  },
}
