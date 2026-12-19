<script setup lang="ts">
// Message board + journey feedback form for /feedback and /en/feedback.
// Journey feedback can be prefilled by an AI through the URL fragment, which never reaches the server;
// the person checks it and submits it on the page (skills/evoloop/SKILL.md, rule 10):
//   /feedback#journey?starter=web-mini-app&tool=claude&step=5&result=built_tests_pass&stuck=none&duration=1h&stops=all
// (Stored with kind 'receipt'; '#receipt?' links from the first release still work.)
import { computed, onMounted, reactive, ref } from 'vue'
import { errorText, getJson, postJson, type Lang } from '../feedback-api'

const props = defineProps<{ lang?: Lang }>()
const lang = computed<Lang>(() => props.lang ?? 'zh')

const T = {
  zh: {
    formTitle: '写留言',
    typeLabel: '类型',
    types: { suggestion: '建议', question: '问题', share: '分享成果', other: '其他' },
    bodyLabel: '想说的话',
    bodyPh: '哪里好用、哪里卡住、想要什么新的起步蓝图……都可以写。',
    nickLabel: '昵称（可选）',
    nickPh: '匿名 Builder',
    publicLabel: '同意在审核通过后公开显示在留言墙上',
    privacy: '请不要写客户数据、真实姓名、手机号、邮箱或密钥。系统会自动遮蔽这类内容，但最好一开始就别写。我们不设 Cookie，也不记录 IP。',
    submit: '提交留言',
    sending: '提交中……',
    thanks: '已收到，谢谢！留言审核通过后，会出现在下方的留言墙上。',
    thanksPrivate: '已收到，谢谢！这条留言只有站长能看到。',
    wallTitle: '留言墙',
    wallEmpty: '还没有公开的留言。第一条也许就是你的。',
    wallError: '留言墙暂时加载不出来。',
    anon: '匿名 Builder',
    reply: '站长回复',
    more: '加载更早的留言',
    receiptOpen: '走完一轮了？30 秒旅程反馈 →',
    receiptTitle: '旅程反馈',
    receiptLead: '你的 AI 带你走完（或卡在）一轮三飞轮了吗？用 30 秒告诉我们这一路走得怎么样。只记旅程，不记你做的内容。',
    fields: {
      starter: '起步蓝图',
      tool: '用的 AI 工具',
      step: '走到第几步',
      result: '结果',
      stuck: '最大的卡点',
      stuck_page: '卡在哪一页（可选）',
      duration: '大约用时',
      stops: 'AI 有没有在三处停下等你',
      body: '一句话（可选）',
    },
    options: {
      step: { '0': '0 准备', '1': '1 画图纸', '2': '2 构建', '3': '3 测试', '4': '4 请人试', '5': '5 做决定' },
      result: { built_tests_pass: '做出来了，自带测试通过', built_tests_fail: '做出来了，测试没过', not_built: '没做出来', gave_up: '中途放弃' },
      stuck: { none: '没有卡点', unclear: '看不懂说明', ai_off_track: 'AI 没按步骤走', tool_limit: '工具限制（如打不开网址）', no_idea: '不知道做什么', too_long: '太长、步骤太多', other: '其他' },
      duration: { '30m': '30 分钟内', '1h': '1 小时内', half_day: '半天', longer: '更久' },
      stops: { all: '三处都停了', some: '只停了一部分', none: '没有停', unsure: '不确定' },
    },
    choose: '请选择',
    prefilled: '以下选项由你的 AI 预填。请逐项核对，改成你认为对的，再由你自己点提交。',
    custom: '自定问题',
    otherTool: '其他',
    receiptSubmit: '提交旅程反馈',
    receiptThanks: '已收到，谢谢！我们每周看一次，据此做的改动会记在「你说，我们改了」。',
  },
  en: {
    formTitle: 'Leave a message',
    typeLabel: 'Type',
    types: { suggestion: 'Suggestion', question: 'Question', share: 'Show & tell', other: 'Other' },
    bodyLabel: 'Your message',
    bodyPh: 'What worked, where you got stuck, which starter blueprint you would like next…',
    nickLabel: 'Name (optional)',
    nickPh: 'Anonymous Builder',
    publicLabel: 'Show it on the message wall after review',
    privacy: 'Please leave out customer data, real names, phone numbers, emails and keys. They are masked automatically, but it is better not to write them. No cookies, no IP addresses.',
    submit: 'Send',
    sending: 'Sending…',
    thanks: 'Thanks, received! Once reviewed, it will appear on the wall below.',
    thanksPrivate: 'Thanks, received! Only the maintainer will see this one.',
    wallTitle: 'Message wall',
    wallEmpty: 'No public messages yet. The first one could be yours.',
    wallError: 'The wall could not be loaded right now.',
    anon: 'Anonymous Builder',
    reply: 'Maintainer reply',
    more: 'Load older messages',
    receiptOpen: 'Finished a round? 30-second journey feedback →',
    receiptTitle: 'Journey feedback',
    receiptLead: 'Did your AI walk you through (or get stuck in) a round of the flywheel? Tell us in 30 seconds how the journey went. Only the journey, never your work content.',
    fields: {
      starter: 'Starter blueprint',
      tool: 'AI tool',
      step: 'How far you got',
      result: 'Result',
      stuck: 'Biggest sticking point',
      stuck_page: 'Page where you got stuck (optional)',
      duration: 'Time taken',
      stops: 'Did the AI stop at the three checkpoints?',
      body: 'One line (optional)',
    },
    options: {
      step: { '0': '0 Prepare', '1': '1 Blueprint', '2': '2 Build', '3': '3 Test', '4': '4 Others try', '5': '5 Decide' },
      result: { built_tests_pass: 'Built, its tests pass', built_tests_fail: 'Built, tests fail', not_built: 'Not built', gave_up: 'Gave up' },
      stuck: { none: 'None', unclear: 'Instructions unclear', ai_off_track: 'AI went off track', tool_limit: 'Tool limits (e.g. cannot open links)', no_idea: 'Did not know what to build', too_long: 'Too long, too many steps', other: 'Other' },
      duration: { '30m': 'Under 30 min', '1h': 'Under 1 hour', half_day: 'Half a day', longer: 'Longer' },
      stops: { all: 'Stopped at all three', some: 'Some of them', none: 'Did not stop', unsure: 'Not sure' },
    },
    choose: 'Choose',
    prefilled: 'Your AI prefilled these choices. Check each one, change what is wrong, then submit it yourself.',
    custom: 'My own problem',
    otherTool: 'Other',
    receiptSubmit: 'Send journey feedback',
    receiptThanks: 'Received, thank you! We read feedback weekly; what we change because of it goes on "You said, we changed".',
  },
}
const t = computed(() => T[lang.value])

const STARTERS = ['ai-character', 'web-mini-app', 'doc-qa-bot', 'study-cards', 'work-cockpit', 'data-dashboard', 'ppt-builder',
  'weekly-report', 'meeting-notes-to-todos', 'customer-email-draft', 'research-brief', 'first-skill', 'cognitive-mirror']
const TOOLS: [string, string][] = [
  ['claude', 'Claude'], ['chatgpt', 'ChatGPT'], ['gemini', 'Gemini'], ['deepseek', 'DeepSeek'], ['doubao', '豆包 Doubao'],
  ['kimi', 'Kimi'], ['qwen', '通义千问 Qwen'], ['claude-code', 'Claude Code'], ['codex', 'Codex'], ['gemini-cli', 'Gemini CLI'],
  ['grok-build', 'Grok Build'], ['muse-code', 'Muse Code'], ['hermes', 'Hermes'], ['openclaw', 'OpenClaw'],
]

const RC_SELECTS = ['step', 'result', 'stuck', 'duration', 'stops'] as const
const typeLabel = (v: string) => (t.value.types as Record<string, string>)[v] || v

// ---------- message form ----------
const openedAt = ref(0)
const msg = reactive({ type: 'suggestion', body: '', nickname: '', public_ok: false, hp: '' })
const msgState = ref<'idle' | 'sending' | 'done' | 'error'>('idle')
const msgError = ref('')
const donePublic = ref(false)

async function sendMessage() {
  msgState.value = 'sending'
  const res = await postJson('/api/feedback', {
    kind: 'message', lang: lang.value, page: location.pathname, type: msg.type, body: msg.body,
    nickname: msg.nickname, public_ok: msg.public_ok, hp: msg.hp, elapsed: Date.now() - openedAt.value,
  })
  if (res.ok) {
    donePublic.value = msg.public_ok
    msgState.value = 'done'
    msg.body = ''
  } else {
    msgState.value = 'error'
    msgError.value = errorText(lang.value, res.error)
  }
}

// ---------- wall ----------
interface Message { id: number; day: string; type: string; nickname: string | null; body: string; reply: string | null; reply_day: string | null }
const wall = ref<Message[]>([])
const wallState = ref<'loading' | 'ready' | 'error'>('loading')
const hasMore = ref(false)

async function loadWall(before?: number) {
  const q = new URLSearchParams({ lang: lang.value })
  if (before) q.set('before', String(before))
  const res = await getJson(`/api/messages?${q}`)
  if (!res.ok) {
    if (!wall.value.length) wallState.value = 'error'
    return
  }
  const list = (res.messages as Message[]) || []
  wall.value = before ? wall.value.concat(list) : list
  hasMore.value = list.length === 30
  wallState.value = 'ready'
}

// ---------- receipt ----------
const showReceipt = ref(false)
const prefilled = ref(false)
const rc = reactive<Record<string, string>>({ starter: '', tool: '', step: '', result: '', stuck: '', stuck_page: '', duration: '', stops: '', body: '' })
const rcState = ref<'idle' | 'sending' | 'done' | 'error'>('idle')
const rcError = ref('')

function prefillFromHash() {
  const h = location.hash
  if (!h.startsWith('#journey') && !h.startsWith('#receipt')) return
  showReceipt.value = true
  const q = new URLSearchParams(h.split('?')[1] || '')
  for (const k of ['starter', 'tool', 'step', 'result', 'stuck', 'stuck_page', 'duration', 'stops']) {
    const v = q.get(k)
    if (v && v.length <= 200) {
      rc[k] = v
      prefilled.value = true
    }
  }
}

async function sendReceipt() {
  rcState.value = 'sending'
  const data: Record<string, string> = {}
  for (const k of ['starter', 'tool', 'step', 'result', 'stuck', 'stuck_page', 'duration', 'stops']) if (rc[k]) data[k] = rc[k]
  const res = await postJson('/api/feedback', { kind: 'receipt', lang: lang.value, page: location.pathname, data, body: rc.body })
  if (res.ok) rcState.value = 'done'
  else {
    rcState.value = 'error'
    rcError.value = errorText(lang.value, res.error)
  }
}

onMounted(() => {
  openedAt.value = Date.now()
  prefillFromHash()
  window.addEventListener('hashchange', prefillFromHash)
  loadWall()
})
</script>

<template>
  <div class="fb">
    <p class="fb-receipt-open" v-if="!showReceipt">
      <button type="button" class="fb-link" @click="showReceipt = true">{{ t.receiptOpen }}</button>
    </p>

    <section v-if="showReceipt" id="journey" class="fb-card">
      <h2 class="fb-h">{{ t.receiptTitle }}</h2>
      <p class="fb-lead">{{ t.receiptLead }}</p>
      <p v-if="prefilled && rcState !== 'done'" class="fb-prefilled" role="note">{{ t.prefilled }}</p>
      <form v-if="rcState !== 'done'" class="fb-form" @submit.prevent="sendReceipt">
        <div class="fb-grid">
          <label>{{ t.fields.starter }}
            <select v-model="rc.starter">
              <option value="">{{ t.choose }}</option>
              <option v-for="s in STARTERS" :key="s" :value="s">{{ s }}</option>
              <option value="custom">{{ t.custom }}</option>
            </select>
          </label>
          <label>{{ t.fields.tool }}
            <select v-model="rc.tool">
              <option value="">{{ t.choose }}</option>
              <option v-for="[v, l] in TOOLS" :key="v" :value="v">{{ l }}</option>
              <option value="other">{{ t.otherTool }}</option>
            </select>
          </label>
          <label v-for="f in RC_SELECTS" :key="f">{{ t.fields[f] }}
            <select v-model="rc[f]" :required="f === 'result'">
              <option value="">{{ t.choose }}</option>
              <option v-for="(l, v) in t.options[f]" :key="v" :value="v">{{ l }}</option>
            </select>
          </label>
          <label>{{ t.fields.stuck_page }}
            <input v-model="rc.stuck_page" type="text" maxlength="200" placeholder="/docs/first-build" />
          </label>
        </div>
        <label class="fb-block">{{ t.fields.body }}
          <input v-model="rc.body" type="text" maxlength="200" />
        </label>
        <p class="fb-fine">{{ t.privacy }}</p>
        <button class="fb-btn" type="submit" :disabled="rcState === 'sending'">{{ rcState === 'sending' ? t.sending : t.receiptSubmit }}</button>
        <p v-if="rcState === 'error'" class="fb-err" role="alert">{{ rcError }}</p>
      </form>
      <p v-else class="fb-ok" role="status">{{ t.receiptThanks }}</p>
    </section>

    <section class="fb-card">
      <h2 class="fb-h">{{ t.formTitle }}</h2>
      <form v-if="msgState !== 'done'" class="fb-form" @submit.prevent="sendMessage">
        <fieldset class="fb-types">
          <legend>{{ t.typeLabel }}</legend>
          <label v-for="(l, v) in t.types" :key="v" :class="['fb-chip', { on: msg.type === v }]">
            <input v-model="msg.type" type="radio" name="fb-type" :value="v" />{{ l }}
          </label>
        </fieldset>
        <label class="fb-block">{{ t.bodyLabel }}
          <textarea v-model="msg.body" rows="5" maxlength="1000" minlength="10" required :placeholder="t.bodyPh" />
          <span class="fb-count">{{ msg.body.length }} / 1000</span>
        </label>
        <label class="fb-block">{{ t.nickLabel }}
          <input v-model="msg.nickname" type="text" maxlength="20" :placeholder="t.nickPh" />
        </label>
        <label class="fb-hp" aria-hidden="true">Website <input v-model="msg.hp" type="text" tabindex="-1" autocomplete="off" /></label>
        <label class="fb-check"><input v-model="msg.public_ok" type="checkbox" /> {{ t.publicLabel }}</label>
        <p class="fb-fine">{{ t.privacy }}</p>
        <button class="fb-btn" type="submit" :disabled="msgState === 'sending'">{{ msgState === 'sending' ? t.sending : t.submit }}</button>
        <p v-if="msgState === 'error'" class="fb-err" role="alert">{{ msgError }}</p>
      </form>
      <p v-else class="fb-ok" role="status">{{ donePublic ? t.thanks : t.thanksPrivate }}</p>
    </section>

    <section id="wall" class="fb-wall">
      <h2 class="fb-h">{{ t.wallTitle }}</h2>
      <p v-if="wallState === 'error'" class="fb-fine">{{ t.wallError }}</p>
      <p v-else-if="wallState === 'ready' && !wall.length" class="fb-fine">{{ t.wallEmpty }}</p>
      <article v-for="m in wall" :key="m.id" class="fb-msg">
        <header><strong>{{ m.nickname || t.anon }}</strong><span class="fb-tag">{{ typeLabel(m.type) }}</span><time>{{ m.day }}</time></header>
        <p class="fb-text">{{ m.body }}</p>
        <div v-if="m.reply" class="fb-reply"><span>{{ t.reply }}</span><p class="fb-text">{{ m.reply }}</p></div>
      </article>
      <button v-if="hasMore" type="button" class="fb-link" @click="loadWall(wall[wall.length - 1].id)">{{ t.more }}</button>
    </section>
  </div>
</template>

<style scoped>
.fb { margin-top: 24px; }
.fb-card { position: relative; margin: 20px 0 28px; padding: 4px 22px 22px; border: 1px solid var(--vp-c-divider); border-radius: 16px; background: var(--vp-c-bg-soft); overflow: hidden; }
.fb-card::before { content: ''; position: absolute; inset: 0 0 auto 0; height: 3px; background: linear-gradient(90deg, #f7a21b, #ea6a0c); }
.fb-h { margin: 18px 0 8px !important; padding: 0 !important; border: none !important; font-size: 20px !important; }
.fb-lead { color: var(--vp-c-text-2); margin: 0 0 12px; }
.fb-prefilled { margin: 0 0 14px; padding: 10px 14px; border-radius: 10px; border: 1px dashed var(--vp-c-brand-1); font-size: 14px; }
.fb-form { display: flex; flex-direction: column; gap: 14px; }
.fb-form label { display: flex; flex-direction: column; gap: 6px; font-size: 14px; font-weight: 600; }
.fb-form input[type='text'], .fb-form textarea, .fb-form select {
  font: inherit; font-weight: 400; font-size: 15px; padding: 9px 12px; border-radius: 10px;
  border: 1px solid var(--vp-c-divider); background: var(--vp-c-bg); color: var(--vp-c-text-1); width: 100%;
}
.fb-form textarea { resize: vertical; min-height: 120px; }
.fb-form input:focus-visible, .fb-form textarea:focus-visible, .fb-form select:focus-visible { outline: 2px solid var(--vp-c-brand-1); outline-offset: 1px; }
.fb-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(200px, 1fr)); gap: 12px 16px; }
.fb-block { position: relative; }
.fb-count { align-self: flex-end; font-size: 12px; font-weight: 400; color: var(--vp-c-text-3); }
.fb-types { border: none; margin: 0; padding: 0; display: flex; flex-wrap: wrap; gap: 8px; }
.fb-types legend { font-size: 14px; font-weight: 600; margin-bottom: 6px; }
.fb-chip { flex-direction: row !important; align-items: center; padding: 6px 14px; border-radius: 999px; border: 1px solid var(--vp-c-divider); background: var(--vp-c-bg); cursor: pointer; font-weight: 500 !important; }
.fb-chip input { position: absolute; opacity: 0; pointer-events: none; }
.fb-chip.on { border-color: var(--vp-c-brand-1); background: var(--vp-c-brand-soft); color: var(--vp-c-brand-1); }
.fb-chip:focus-within { outline: 2px solid var(--vp-c-brand-1); outline-offset: 1px; }
.fb-check { flex-direction: row !important; align-items: center; gap: 8px !important; font-weight: 500 !important; }
.fb-hp { position: absolute !important; left: -9999px; width: 1px; height: 1px; overflow: hidden; }
.fb-fine { font-size: 13px; color: var(--vp-c-text-2); margin: 0; }
.fb-btn { align-self: flex-start; padding: 9px 22px; border-radius: 999px; font-weight: 700; color: #fff; background: linear-gradient(120deg, #f08a12, #d9650b); cursor: pointer; }
.fb-btn:disabled { opacity: 0.6; cursor: default; }
.fb-ok { margin: 8px 0 0; padding: 12px 16px; border-radius: 10px; background: var(--vp-c-brand-soft); font-weight: 600; }
.fb-err { color: var(--vp-c-danger-1); margin: 0; font-size: 14px; }
.fb-link { color: var(--vp-c-brand-1); font-weight: 600; cursor: pointer; padding: 0; background: none; }
.fb-receipt-open { margin: 0; }
.fb-wall { margin-top: 12px; }
.fb-msg { padding: 14px 0; border-bottom: 1px solid var(--vp-c-divider); }
.fb-msg header { display: flex; align-items: center; gap: 10px; font-size: 14px; }
.fb-msg time { margin-left: auto; color: var(--vp-c-text-3); font-size: 13px; }
.fb-tag { font-size: 12px; padding: 1px 8px; border-radius: 999px; background: var(--vp-c-brand-soft); color: var(--vp-c-brand-1); }
.fb-text { white-space: pre-wrap; word-break: break-word; margin: 8px 0 0; }
.fb-reply { margin-top: 10px; padding: 10px 14px; border-left: 3px solid #ea6a0c; background: var(--vp-c-bg-soft); border-radius: 0 8px 8px 0; }
.fb-reply span { font-size: 12px; font-weight: 700; color: var(--vp-c-brand-1); }
.fb-reply .fb-text { margin-top: 4px; }
</style>
