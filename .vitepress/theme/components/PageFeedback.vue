<script setup lang="ts">
// "Did this page help?" at the foot of every doc page (hidden with `pageFeedback: false` in frontmatter).
import { computed, ref, watch } from 'vue'
import { useData, useRoute } from 'vitepress'
import { errorText, postJson, type Lang } from '../feedback-api'

const { lang: siteLang } = useData()
const route = useRoute()
const lang = computed<Lang>(() => (siteLang.value.startsWith('zh') ? 'zh' : 'en'))

const T = {
  zh: {
    q: '这一页帮到你了吗？', up: '有用', down: '没用', why: '哪里不行？',
    reasons: { unclear: '看不懂', broken_steps: '步骤走不通', ai_off_track: 'AI 没按说的做', missing: '缺我要的内容' },
    more: '补一句（可选，200 字以内，请勿写个人信息）', send: '提交', thanks: '谢谢，已收到。',
    board: '想多说几句？去留言板 →', boardLink: '/feedback',
  },
  en: {
    q: 'Did this page help?', up: 'Yes', down: 'No', why: 'What was wrong?',
    reasons: { unclear: 'Hard to follow', broken_steps: 'Steps did not work', ai_off_track: 'AI did not do what it says', missing: 'Missing what I need' },
    more: 'One more line (optional, up to 200 characters, no personal data)', send: 'Send', thanks: 'Thanks, received.',
    board: 'Want to say more? Message board →', boardLink: '/en/feedback',
  },
}
const t = computed(() => T[lang.value])

const step = ref<'ask' | 'why' | 'done'>('ask')
const reason = ref('')
const body = ref('')
const error = ref('')
const sending = ref(false)

function sentKey() {
  return `fb-page:${route.path}`
}
function alreadySent(): boolean {
  try {
    return sessionStorage.getItem(sentKey()) === '1'
  } catch {
    return false
  }
}
function markSent() {
  try {
    sessionStorage.setItem(sentKey(), '1')
  } catch {
    /* private mode: fine */
  }
}

watch(
  () => route.path,
  () => {
    step.value = typeof window !== 'undefined' && alreadySent() ? 'done' : 'ask'
    reason.value = ''
    body.value = ''
    error.value = ''
  },
  { immediate: true },
)

async function send(rating: 'up' | 'down') {
  sending.value = true
  const res = await postJson('/api/feedback', {
    kind: 'page', lang: lang.value, page: route.path, rating, reason: rating === 'down' ? reason.value : '', body: body.value,
  })
  sending.value = false
  if (res.ok) {
    markSent()
    step.value = 'done'
  } else error.value = errorText(lang.value, res.error)
}
</script>

<template>
  <section class="pf" :aria-label="t.q">
    <template v-if="step === 'ask'">
      <span class="pf-q">{{ t.q }}</span>
      <button type="button" class="pf-btn" :disabled="sending" @click="send('up')">👍 {{ t.up }}</button>
      <button type="button" class="pf-btn" @click="step = 'why'">👎 {{ t.down }}</button>
    </template>
    <form v-else-if="step === 'why'" class="pf-why" @submit.prevent="send('down')">
      <span class="pf-q">{{ t.why }}</span>
      <div class="pf-reasons">
        <label v-for="(l, v) in t.reasons" :key="v" :class="['pf-chip', { on: reason === v }]">
          <input v-model="reason" type="radio" name="pf-reason" :value="v" />{{ l }}
        </label>
      </div>
      <input v-model="body" class="pf-input" type="text" maxlength="200" :placeholder="t.more" :aria-label="t.more" />
      <button type="submit" class="pf-btn pf-send" :disabled="sending">{{ t.send }}</button>
    </form>
    <p v-else class="pf-done">{{ t.thanks }} <a :href="t.boardLink">{{ t.board }}</a></p>
    <p v-if="error" class="pf-err" role="alert">{{ error }}</p>
  </section>
</template>

<style scoped>
.pf { margin: 40px 0 8px; padding: 14px 18px; border: 1px solid var(--vp-c-divider); border-radius: 14px; background: var(--vp-c-bg-soft); display: flex; flex-wrap: wrap; align-items: center; gap: 10px; font-size: 14px; }
.pf-q { font-weight: 700; margin-right: 4px; }
.pf-btn { padding: 5px 14px; border-radius: 999px; border: 1px solid var(--vp-c-divider); background: var(--vp-c-bg); cursor: pointer; font-weight: 600; }
.pf-btn:hover { border-color: var(--vp-c-brand-1); color: var(--vp-c-brand-1); }
.pf-why { display: flex; flex-direction: column; gap: 10px; width: 100%; }
.pf-reasons { display: flex; flex-wrap: wrap; gap: 8px; }
.pf-chip { padding: 5px 12px; border-radius: 999px; border: 1px solid var(--vp-c-divider); background: var(--vp-c-bg); cursor: pointer; }
.pf-chip input { position: absolute; opacity: 0; pointer-events: none; }
.pf-chip.on { border-color: var(--vp-c-brand-1); background: var(--vp-c-brand-soft); color: var(--vp-c-brand-1); }
.pf-chip:focus-within { outline: 2px solid var(--vp-c-brand-1); outline-offset: 1px; }
.pf-input { font: inherit; padding: 8px 12px; border-radius: 10px; border: 1px solid var(--vp-c-divider); background: var(--vp-c-bg); color: var(--vp-c-text-1); }
.pf-send { align-self: flex-start; color: #fff; background: linear-gradient(120deg, #f08a12, #d9650b); border: none; }
.pf-send:hover { color: #fff; }
.pf-done { margin: 0; }
.pf-done a { font-weight: 600; }
.pf-err { width: 100%; margin: 0; color: var(--vp-c-danger-1); }
</style>
