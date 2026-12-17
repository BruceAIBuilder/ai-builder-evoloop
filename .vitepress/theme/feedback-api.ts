// Browser side of the feedback API in worker/index.js. No cookies; nothing is sent until the visitor submits.

export type Lang = 'zh' | 'en'

export interface ApiResult {
  ok: boolean
  error?: string
  [key: string]: unknown
}

export async function postJson(path: string, body: unknown, token?: string): Promise<ApiResult> {
  try {
    const res = await fetch(path, {
      method: 'POST',
      headers: { 'content-type': 'application/json', ...(token ? { authorization: `Bearer ${token}` } : {}) },
      body: JSON.stringify(body),
    })
    return await readResult(res)
  } catch {
    return { ok: false, error: 'network' }
  }
}

export async function getJson(path: string, token?: string, method = 'GET'): Promise<ApiResult> {
  try {
    const res = await fetch(path, { method, headers: token ? { authorization: `Bearer ${token}` } : {} })
    return await readResult(res)
  } catch {
    return { ok: false, error: 'network' }
  }
}

async function readResult(res: Response): Promise<ApiResult> {
  try {
    return (await res.json()) as ApiResult
  } catch {
    // The local dev server (npm run docs:dev) has no Worker behind it.
    return { ok: false, error: res.status === 404 ? 'no_api' : 'server_error' }
  }
}

/** Fire-and-forget counter, e.g. when the start prompt is copied. */
export function countEvent(name: string): void {
  try {
    fetch('/api/event', { method: 'POST', body: JSON.stringify({ name }), keepalive: true }).catch(() => {})
  } catch {
    /* counting must never break the page */
  }
}

const ERRORS: Record<Lang, Record<string, string>> = {
  zh: {
    too_short: '再多写几个字吧（至少 10 个字）。',
    too_long: '内容太长了，请精简一些。',
    nickname_too_long: '昵称最多 20 个字。',
    too_fast: '提交得太快了，请稍等几秒再试。',
    slow_down: '提交太频繁了，请一分钟后再试。',
    bad_type: '请选择留言类型。',
    bad_result: '请选择结果。',
    network: '网络出了问题，请稍后再试。',
    no_api: '本地预览没有反馈接口，上线后可用。',
    storage_not_ready: '留言系统正在初始化，请稍后再试。',
    storage_unavailable: '留言系统暂时不可用，请稍后再试。',
  },
  en: {
    too_short: 'Please write a little more (at least 10 characters).',
    too_long: 'That is too long; please shorten it.',
    nickname_too_long: 'Names can be at most 20 characters.',
    too_fast: 'That was very fast; please wait a few seconds and try again.',
    slow_down: 'Too many submissions; please try again in a minute.',
    bad_type: 'Please choose a type.',
    bad_result: 'Please choose a result.',
    network: 'Network problem; please try again later.',
    no_api: 'The local preview has no feedback API; it works on the live site.',
    storage_not_ready: 'The message board is starting up; please try again shortly.',
    storage_unavailable: 'The message board is unavailable right now; please try again later.',
  },
}

export function errorText(lang: Lang, code?: string): string {
  const table = ERRORS[lang]
  return (code && table[code]) || (lang === 'zh' ? '提交没有成功，请稍后再试。' : 'That did not go through; please try again later.')
}
