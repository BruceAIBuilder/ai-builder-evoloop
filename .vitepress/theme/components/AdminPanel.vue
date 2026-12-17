<script setup lang="ts">
// Maintainer page (/admin): review messages, read page feedback and receipts, see counters, export a week.
// The ADMIN_TOKEN is typed once and kept in sessionStorage for this tab only: never in the URL or a cookie.
import { computed, onMounted, ref } from 'vue'
import { getJson, postJson } from '../feedback-api'

const KEY = 'aibx-admin-token'
const token = ref('')
const tokenInput = ref('')
const authError = ref('')

type Tab = 'pending' | 'messages' | 'page' | 'receipt' | 'summary'
const tab = ref<Tab>('pending')
const TABS: [Tab, string][] = [
  ['pending', '待审留言'], ['messages', '全部留言'], ['page', '页面反馈'], ['receipt', '旅程反馈'], ['summary', '概览与导出'],
]
const STATUS_LABEL: Record<string, string> = { new: '新', pending: '待审', approved: '已通过', hidden: '已隐藏', spam: '垃圾', done: '已处理' }
const TYPE_LABEL: Record<string, string> = { suggestion: '建议', question: '问题', share: '分享成果', other: '其他' }
const REASON_LABEL: Record<string, string> = { unclear: '看不懂', broken_steps: '步骤走不通', ai_off_track: 'AI 没按说的做', missing: '缺内容' }

interface Item {
  id: number; day: string; kind: string; lang: string; page: string | null; rating: string | null; reason: string | null
  type: string | null; nickname: string | null; body: string | null; public_ok: number; data: string | null
  status: string; reply: string | null; reply_day: string | null
}
const items = ref<Item[]>([])
const loading = ref(false)
const note = ref('')
const replies = ref<Record<number, string>>({})
const summary = ref<{ since: string; byStatus: { kind: string; status: string; n: number }[]; counters: { name: string; n: number }[] } | null>(null)
const since = ref(new Date(Date.now() - 7 * 864e5).toISOString().slice(0, 10))

function saveToken(v: string) {
  token.value = v
  try {
    v ? sessionStorage.setItem(KEY, v) : sessionStorage.removeItem(KEY)
  } catch {
    /* keep it in memory only */
  }
}

async function call(path: string, method = 'GET', body?: unknown) {
  const res = method === 'POST' ? await postJson(path, body, token.value) : await getJson(path, token.value, method)
  if (res.error === 'unauthorized') {
    saveToken('')
    authError.value = '口令不对，或已更换。请重新输入。'
  } else if (res.error === 'admin_not_configured') {
    authError.value = '还没有设置 ADMIN_TOKEN：请在 Cloudflare 后台为 Worker aibuilderx 添加这个密钥（见 site/README.md）。'
  }
  return res
}

const query = computed(() => {
  switch (tab.value) {
    case 'pending': return '?kind=message&status=pending'
    case 'messages': return '?kind=message'
    case 'page': return '?kind=page'
    case 'receipt': return '?kind=receipt'
    default: return ''
  }
})

async function load() {
  note.value = ''
  loading.value = true
  if (tab.value === 'summary') {
    const res = await call('/api/admin/summary')
    if (res.ok) summary.value = res as never
  } else {
    const res = await call(`/api/admin/items${query.value}&limit=100`)
    if (res.ok) {
      items.value = (res.items as Item[]) || []
      replies.value = Object.fromEntries(items.value.map((i) => [i.id, i.reply || '']))
    }
  }
  loading.value = false
}

async function login() {
  authError.value = ''
  saveToken(tokenInput.value.trim())
  tokenInput.value = ''
  await load()
}

async function setStatus(it: Item, status: string) {
  const res = await call(`/api/admin/items/${it.id}`, 'POST', { status })
  if (res.ok) {
    it.status = status
    note.value = `#${it.id} → ${STATUS_LABEL[status]}`
    if (tab.value === 'pending' && status !== 'pending') items.value = items.value.filter((x) => x.id !== it.id)
  }
}
async function saveReply(it: Item) {
  const res = await call(`/api/admin/items/${it.id}`, 'POST', { reply: replies.value[it.id] || '' })
  if (res.ok) {
    it.reply = replies.value[it.id] || null
    note.value = `#${it.id} 回复已保存`
  }
}
async function remove(it: Item) {
  if (!window.confirm(`永久删除 #${it.id}？删除后无法恢复。`)) return
  const res = await call(`/api/admin/items/${it.id}`, 'DELETE')
  if (res.ok) {
    items.value = items.value.filter((x) => x.id !== it.id)
    note.value = `#${it.id} 已删除`
  }
}

async function exportSince() {
  const res = await call(`/api/admin/export?since=${since.value}`)
  if (!res.ok) return
  const blob = new Blob([JSON.stringify(res, null, 2)], { type: 'application/json' })
  const a = document.createElement('a')
  a.href = URL.createObjectURL(blob)
  a.download = `aibuilderx-feedback-${since.value}.json`
  a.click()
  URL.revokeObjectURL(a.href)
}

function receiptRows(it: Item): [string, string][] {
  try {
    return Object.entries(JSON.parse(it.data || '{}')) as [string, string][]
  } catch {
    return []
  }
}

function pick(t: Tab) {
  tab.value = t
  load()
}

onMounted(() => {
  try {
    token.value = sessionStorage.getItem(KEY) || ''
  } catch {
    token.value = ''
  }
  if (token.value) load()
})
</script>

<template>
  <div class="ad">
    <form v-if="!token" class="ad-login" @submit.prevent="login">
      <label>管理口令（ADMIN_TOKEN）
        <input v-model="tokenInput" type="password" autocomplete="current-password" required />
      </label>
      <button type="submit" class="ad-btn">进入</button>
      <p class="ad-fine">口令只保存在这个浏览器标签页里，关闭标签页即失效。</p>
      <p v-if="authError" class="ad-err" role="alert">{{ authError }}</p>
    </form>

    <template v-else>
      <nav class="ad-tabs">
        <button v-for="[k, l] in TABS" :key="k" type="button" :class="{ on: tab === k }" @click="pick(k)">{{ l }}</button>
        <button type="button" class="ad-out" @click="saveToken('')">退出</button>
      </nav>
      <p v-if="authError" class="ad-err" role="alert">{{ authError }}</p>
      <p v-if="note" class="ad-note" role="status">{{ note }}</p>
      <p v-if="loading" class="ad-fine">加载中……</p>

      <div v-else-if="tab === 'summary' && summary" class="ad-summary">
        <h3>按类型和状态</h3>
        <table><thead><tr><th>类型</th><th>状态</th><th>条数</th></tr></thead>
          <tbody><tr v-for="r in summary.byStatus" :key="r.kind + r.status"><td>{{ r.kind }}</td><td>{{ STATUS_LABEL[r.status] || r.status }}</td><td>{{ r.n }}</td></tr></tbody>
        </table>
        <h3>计数（{{ summary.since }} 起，近 30 天）</h3>
        <table><thead><tr><th>名称</th><th>次数</th></tr></thead>
          <tbody><tr v-for="c in summary.counters" :key="c.name"><td><code>{{ c.name }}</code></td><td>{{ c.n }}</td></tr></tbody>
        </table>
        <p class="ad-fine">copy_prompt = 首页「复制」启动指令；read:文件:来源 = AI 工具读取 llms.txt、llms-full.txt、start.md 或工具包，按工具类别计数，不含 IP。</p>
        <h3>导出给每周分诊</h3>
        <p class="ad-fine">下载后运行 <code>python scripts/export_feedback.py 下载的文件.json -o feedback.json</code>，再用 <code>python scripts/triage.py feedback.json</code> 出分诊草稿。</p>
        <label class="ad-inline">从 <input v-model="since" type="date" /> 起 <button type="button" class="ad-btn" @click="exportSince">下载 JSON</button></label>
      </div>

      <template v-else>
        <p v-if="!items.length" class="ad-fine">这里没有内容。</p>
        <article v-for="it in items" :key="it.id" class="ad-item">
          <header>
            <span class="ad-id">#{{ it.id }}</span>
            <span class="ad-pill">{{ STATUS_LABEL[it.status] || it.status }}</span>
            <span v-if="it.type">{{ TYPE_LABEL[it.type] || it.type }}</span>
            <span v-if="it.rating">{{ it.rating === 'up' ? '👍 有用' : '👎 没用' }}<template v-if="it.reason"> · {{ REASON_LABEL[it.reason] || it.reason }}</template></span>
            <span v-if="it.kind === 'message'">{{ it.public_ok ? '同意公开' : '不公开' }}</span>
            <span>{{ it.nickname || '' }}</span>
            <time>{{ it.day }} · {{ it.lang }}</time>
          </header>
          <p v-if="it.page" class="ad-fine"><a :href="it.page" target="_blank" rel="noopener">{{ it.page }}</a></p>
          <dl v-if="it.kind === 'receipt'" class="ad-receipt">
            <template v-for="[k, v] in receiptRows(it)" :key="k"><dt>{{ k }}</dt><dd>{{ v }}</dd></template>
          </dl>
          <p v-if="it.body" class="ad-body">{{ it.body }}</p>
          <div v-if="it.kind === 'message'" class="ad-actions">
            <button type="button" class="ad-btn" :disabled="!it.public_ok" :title="it.public_ok ? '' : '留言人没有同意公开'" @click="setStatus(it, 'approved')">通过并公开</button>
            <button type="button" @click="setStatus(it, 'hidden')">隐藏</button>
            <button type="button" @click="setStatus(it, 'spam')">垃圾</button>
            <button type="button" @click="setStatus(it, 'done')">已处理</button>
            <button type="button" class="ad-del" @click="remove(it)">删除</button>
          </div>
          <div v-if="it.kind === 'message'" class="ad-reply">
            <textarea v-model="replies[it.id]" rows="2" maxlength="1000" placeholder="站长回复：公开显示在这条留言下面" />
            <button type="button" @click="saveReply(it)">保存回复</button>
          </div>
          <div v-else class="ad-actions">
            <button type="button" @click="setStatus(it, 'done')">已处理</button>
            <button type="button" @click="setStatus(it, 'spam')">垃圾</button>
            <button type="button" class="ad-del" @click="remove(it)">删除</button>
          </div>
        </article>
      </template>
    </template>
  </div>
</template>

<style scoped>
.ad { margin-top: 16px; font-size: 14px; }
.ad-login { display: flex; flex-direction: column; gap: 10px; max-width: 360px; }
.ad-login label { display: flex; flex-direction: column; gap: 6px; font-weight: 600; }
.ad input, .ad textarea { font: inherit; padding: 8px 10px; border-radius: 8px; border: 1px solid var(--vp-c-divider); background: var(--vp-c-bg); color: var(--vp-c-text-1); }
.ad button { padding: 5px 12px; border-radius: 8px; border: 1px solid var(--vp-c-divider); background: var(--vp-c-bg); cursor: pointer; font-weight: 600; }
.ad button:disabled { opacity: 0.45; cursor: default; }
.ad .ad-btn { color: #fff; background: #d9650b; border-color: transparent; }
.ad .ad-del { color: var(--vp-c-danger-1); }
.ad-tabs { display: flex; flex-wrap: wrap; gap: 6px; margin-bottom: 12px; }
.ad-tabs .on { border-color: var(--vp-c-brand-1); color: var(--vp-c-brand-1); background: var(--vp-c-brand-soft); }
.ad-tabs .ad-out { margin-left: auto; }
.ad-fine { color: var(--vp-c-text-2); margin: 6px 0; }
.ad-err { color: var(--vp-c-danger-1); }
.ad-note { padding: 6px 10px; border-radius: 8px; background: var(--vp-c-brand-soft); }
.ad-item { padding: 12px 0; border-bottom: 1px solid var(--vp-c-divider); }
.ad-item header { display: flex; flex-wrap: wrap; align-items: center; gap: 10px; }
.ad-item time { margin-left: auto; color: var(--vp-c-text-3); }
.ad-id { font-weight: 700; }
.ad-pill { padding: 1px 8px; border-radius: 999px; background: var(--vp-c-bg-soft); border: 1px solid var(--vp-c-divider); }
.ad-body { white-space: pre-wrap; word-break: break-word; margin: 8px 0; }
.ad-actions, .ad-reply { display: flex; flex-wrap: wrap; gap: 6px; margin-top: 8px; }
.ad-reply textarea { flex: 1 1 320px; }
.ad-receipt { display: grid; grid-template-columns: max-content 1fr; gap: 2px 12px; margin: 8px 0; }
.ad-receipt dt { color: var(--vp-c-text-2); }
.ad-receipt dd { margin: 0; }
.ad-summary table { display: table; margin: 8px 0 16px; }
.ad-inline { display: flex; align-items: center; gap: 8px; }
</style>
