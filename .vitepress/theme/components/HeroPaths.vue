<script setup lang="ts">
// The two ways in on the home page: AI novice -> AI Builder, joined by a rising "level up" arrow.
import { computed, ref } from 'vue'
import { countEvent } from '../feedback-api'

const props = defineProps<{ lang?: 'zh' | 'en' }>()

const T = {
  zh: {
    novice: {
      kicker: 'AI 新手',
      title: '造出你的第一个 AI 作品',
      desc: '只用你已有的 AI 和本网站。AI 一步步带你：画图纸、做出来、请人试，做出第二版。',
      chips: ['AI 角色', '网页小应用', '数据看板', '演示文稿'],
      cta: '开始造第一个',
      link: '/docs/first-build',
    },
    pro: {
      kicker: 'AI Builder',
      title: '让你的 AI Agent 带你跑三飞轮',
      desc: '把这句话发给你的 Agent：Claude Code、Codex、Gemini CLI、Grok Build、Muse Code、Hermes、OpenClaw 等 AI 智能体都可以。它在你的项目里建好工作区，测试先行，只在需要你判断的三处停下。',
      prompt: '请阅读 https://aibuilderx.org/start ，带我走一遍 AI Builder 三飞轮。',
      copy: '复制',
      copied: '已复制，发给你的 Agent',
      repo: 'GitHub 仓库',
      more: '支持的 Agent',
      moreLink: '/docs/agents',
    },
    arrow: '进化为专业 AI Builder',
    hint: '只发网址也可以：AI 会主动带你走。',
  },
  en: {
    novice: {
      kicker: 'New to AI',
      title: 'Build your first AI piece',
      desc: 'Just the AI you already use and this site. The AI leads you step by step: draw the blueprint, build it, let others try it, make version two.',
      chips: ['AI character', 'One-page web app', 'Data dashboard', 'Slide deck'],
      cta: 'Build your first one',
      link: '/docs/first-build',
    },
    pro: {
      kicker: 'AI Builder',
      title: 'Let your AI agent run the flywheel with you',
      desc: 'Send this to your agent: Claude Code, Codex, Gemini CLI, Grok Build, Muse Code, Hermes, OpenClaw and other AI agents. It sets up a workspace in your project, writes tests first, and stops only where your judgment is needed.',
      prompt: 'Read https://aibuilderx.org/start and walk me through the AI Builder triple flywheel.',
      copy: 'Copy',
      copied: 'Copied: send it to your agent',
      repo: 'GitHub repository',
      more: 'Supported agents',
      moreLink: '/docs/agents',
    },
    arrow: 'Level up to AI Builder',
    hint: 'A bare link works too: the AI takes the lead.',
  },
}
const t = computed(() => T[props.lang ?? 'zh'])
const REPO = 'https://github.com/BruceAIBuilder/ai-builder-evoloop'

const copied = ref(false)
async function copyPrompt(ev: Event) {
  const text = t.value.pro.prompt
  countEvent('copy_prompt')
  try {
    await navigator.clipboard.writeText(text)
  } catch {
    const el = (ev.currentTarget as HTMLElement).parentElement?.querySelector('code')
    if (el) {
      const range = document.createRange()
      range.selectNodeContents(el)
      const sel = window.getSelection()
      sel?.removeAllRanges()
      sel?.addRange(range)
    }
  }
  copied.value = true
  setTimeout(() => (copied.value = false), 2600)
}
</script>

<template>
  <section class="hero-paths" :aria-label="t.novice.kicker + ' / ' + t.pro.kicker">
    <!-- Novice -->
    <a class="hp-card hp-novice" :href="t.novice.link">
      <span class="hp-glow" aria-hidden="true" />
      <svg class="hp-art" viewBox="0 0 220 120" aria-hidden="true">
        <rect x="70" y="18" width="132" height="88" rx="10" class="hp-win" />
        <circle cx="84" cy="31" r="3.5" class="hp-dot" /><circle cx="95" cy="31" r="3.5" class="hp-dot" /><circle cx="106" cy="31" r="3.5" class="hp-dot" />
        <rect x="84" y="46" width="104" height="14" rx="7" class="hp-bar" />
        <rect x="84" y="68" width="64" height="24" rx="8" class="hp-btn" />
        <path d="M18 56c0-12 10-22 24-22h10c14 0 24 10 24 22s-10 22-24 22h-6l-14 12v-13c-8-3-14-11-14-21z" class="hp-bubble" />
        <path class="hp-spark" d="M168 64l4 10 10 4-10 4-4 10-4-10-10-4 10-4z" />
        <path class="hp-spark hp-spark2" d="M44 20l2.5 6 6 2.5-6 2.5-2.5 6-2.5-6-6-2.5 6-2.5z" />
      </svg>
      <span class="hp-kicker">{{ t.novice.kicker }}</span>
      <span class="hp-title">{{ t.novice.title }}</span>
      <span class="hp-desc">{{ t.novice.desc }}</span>
      <span class="hp-chips"><span v-for="c in t.novice.chips" :key="c" class="hp-chip">{{ c }}</span></span>
      <span class="hp-cta">{{ t.novice.cta }} →</span>
    </a>

    <!-- Level-up arrow -->
    <div class="hp-arrow" aria-hidden="true">
      <svg viewBox="0 0 120 220" class="hp-arrow-wide">
        <defs>
          <linearGradient id="hp-grad" x1="0" y1="1" x2="1" y2="0">
            <stop offset="0" stop-color="#f5a623" />
            <stop offset="1" stop-color="#e2580b" />
          </linearGradient>
        </defs>
        <path d="M10 200 C 40 190, 70 140, 96 34" class="hp-arc-bg" />
        <path d="M10 200 C 40 190, 70 140, 96 34" class="hp-arc" />
        <path d="M82 44 L 97 22 L 110 46" class="hp-head" />
        <circle r="5" class="hp-pulse"><animateMotion dur="2.4s" repeatCount="indefinite" path="M10 200 C 40 190, 70 140, 96 34" /></circle>
      </svg>
      <svg viewBox="0 0 220 70" class="hp-arrow-narrow">
        <path d="M110 4 V 56" class="hp-arc-bg" />
        <path d="M110 4 V 56" class="hp-arc" />
        <path d="M96 44 L 110 62 L 124 44" class="hp-head" />
      </svg>
      <span class="hp-arrow-label">{{ t.arrow }}</span>
    </div>

    <!-- Pro -->
    <div class="hp-card hp-pro">
      <span class="hp-glow" aria-hidden="true" />
      <svg class="hp-art" viewBox="0 0 220 120" aria-hidden="true">
        <rect x="14" y="14" width="192" height="94" rx="10" class="hp-term" />
        <circle cx="28" cy="27" r="3.5" class="hp-tdot1" /><circle cx="39" cy="27" r="3.5" class="hp-tdot2" /><circle cx="50" cy="27" r="3.5" class="hp-tdot3" />
        <text x="28" y="56" class="hp-tline">&gt; /evoloop</text>
        <text x="28" y="76" class="hp-tline hp-tdim">Blueprint ✓  Build ▶  Evolve ○</text>
        <rect x="28" y="86" width="9" height="13" class="hp-cursor" />
        <g class="hp-wheels">
          <circle cx="174" cy="30" r="7" /><circle cx="187" cy="30" r="7" /><circle cx="180.5" cy="41" r="7" />
        </g>
      </svg>
      <span class="hp-kicker">{{ t.pro.kicker }}</span>
      <span class="hp-title">{{ t.pro.title }}</span>
      <span class="hp-desc">{{ t.pro.desc }}</span>
      <span class="hp-prompt">
        <code>{{ t.pro.prompt }}</code>
        <button type="button" class="hp-copy" @click="copyPrompt">{{ copied ? t.pro.copied : t.pro.copy }}</button>
      </span>
      <span class="hp-links">
        <a :href="REPO" target="_blank" rel="noopener">{{ t.pro.repo }}</a>
        <a :href="t.pro.moreLink">{{ t.pro.more }} →</a>
      </span>
    </div>
  </section>
  <p class="hp-hint">{{ t.hint }}</p>
</template>

<style scoped>
@property --hp-angle {
  syntax: '<angle>';
  initial-value: 0deg;
  inherits: false;
}
.hero-paths {
  display: grid;
  grid-template-columns: minmax(0, 1fr) 120px minmax(0, 1fr);
  align-items: end;
  gap: 8px;
  margin: 8px 0 4px;
}
.hp-card {
  position: relative;
  display: flex;
  flex-direction: column;
  gap: 10px;
  padding: 22px 24px 24px;
  border-radius: 20px;
  background: var(--vp-c-bg);
  color: var(--vp-c-text-1);
  text-decoration: none !important;
  isolation: isolate;
  transition: transform 0.25s ease, box-shadow 0.25s ease;
}
/* moving gradient border */
.hp-card::before {
  content: '';
  position: absolute;
  inset: 0;
  padding: 2px;
  border-radius: inherit;
  background: conic-gradient(from var(--hp-angle), #f5a623, #e2580b, #3a3a3a, #f5a623);
  -webkit-mask: linear-gradient(#000 0 0) content-box, linear-gradient(#000 0 0);
  -webkit-mask-composite: xor;
  mask-composite: exclude;
  animation: hp-spin 6s linear infinite;
  z-index: -1;
}
.hp-glow {
  position: absolute;
  inset: -1px;
  border-radius: inherit;
  background: radial-gradient(120% 80% at 50% 0%, var(--vp-c-brand-soft), transparent 70%);
  z-index: -2;
  opacity: 0.9;
}
.hp-pro {
  transform: translateY(-28px);
  background: linear-gradient(180deg, rgba(34, 34, 34, 0.04), transparent 60%), var(--vp-c-bg);
}
.hp-card:hover { box-shadow: 0 18px 50px -18px rgba(226, 88, 11, 0.55); }
.hp-novice:hover { transform: translateY(-4px); }
.hp-pro:hover { transform: translateY(-32px); }
.hp-art { width: 100%; max-width: 260px; height: auto; margin-bottom: 4px; }
.hp-kicker { font-size: 13px; font-weight: 700; letter-spacing: 0.06em; color: var(--vp-c-brand-1); }
.hp-title { font-size: 24px; line-height: 1.3; font-weight: 700; }
.hp-desc { font-size: 15px; line-height: 1.65; color: var(--vp-c-text-2); }
.hp-chips { display: flex; flex-wrap: wrap; gap: 6px; }
.hp-chip { font-size: 12.5px; padding: 3px 10px; border-radius: 999px; background: var(--vp-c-brand-soft); color: var(--vp-c-brand-1); }
.hp-cta {
  align-self: flex-start;
  margin-top: 6px;
  padding: 10px 20px;
  border-radius: 999px;
  font-weight: 700;
  color: #fff;
  background: linear-gradient(90deg, #f08a12, #d9500a);
  box-shadow: 0 6px 20px -8px rgba(217, 80, 10, 0.8);
}
.hp-prompt {
  display: flex;
  flex-direction: column;
  gap: 8px;
  padding: 12px 14px;
  border-radius: 12px;
  background: var(--vp-c-bg-alt);
  border: 1px dashed var(--vp-c-divider);
}
.hp-prompt code { font-size: 13.5px; line-height: 1.6; white-space: normal; background: none; padding: 0; color: var(--vp-c-text-1); }
.hp-copy {
  align-self: flex-start;
  padding: 7px 16px;
  border-radius: 999px;
  font-weight: 700;
  font-size: 14px;
  color: #fff;
  background: #2b2b2b;
  cursor: pointer;
}
.dark .hp-copy { background: linear-gradient(90deg, #f08a12, #d9500a); }
.hp-links { display: flex; gap: 18px; font-size: 14px; font-weight: 600; }
.hp-links a { color: var(--vp-c-brand-1); text-decoration: none; }
.hp-hint { margin: 4px 0 0; text-align: center; font-size: 13.5px; color: var(--vp-c-text-2); }

/* illustration */
.hp-win, .hp-term { fill: var(--vp-c-bg-soft); stroke: var(--vp-c-divider); stroke-width: 1.5; }
.hp-term { fill: #1f1f1f; stroke: #333; }
.hp-dot { fill: var(--vp-c-divider); }
.hp-bar { fill: var(--vp-c-brand-soft); }
.hp-btn { fill: #f08a12; }
.hp-bubble { fill: var(--vp-c-brand-soft); stroke: #f08a12; stroke-width: 1.5; }
.hp-spark { fill: #f5a623; transform-origin: 168px 78px; animation: hp-twinkle 2.2s ease-in-out infinite; }
.hp-spark2 { transform-origin: 44px 28px; animation-delay: 0.8s; }
.hp-tdot1 { fill: #ff5f57; } .hp-tdot2 { fill: #febc2e; } .hp-tdot3 { fill: #28c840; }
.hp-tline { fill: #f5f5f5; font: 600 13px ui-monospace, SFMono-Regular, Menlo, monospace; }
.hp-tdim { fill: #f5a623; font-size: 10px; }
.hp-cursor { fill: #f5a623; animation: hp-blink 1s steps(2) infinite; }
.hp-wheels circle { fill: none; stroke: #f5a623; stroke-width: 2; stroke-dasharray: 10 5; transform-box: fill-box; transform-origin: center; animation: hp-spin-plain 5s linear infinite; }

/* arrow */
.hp-arrow { position: relative; display: flex; flex-direction: column; align-items: center; justify-content: flex-end; height: 100%; min-height: 220px; }
.hp-arrow-wide { width: 120px; height: 220px; }
.hp-arrow-narrow { display: none; }
.hp-arc-bg { fill: none; stroke: var(--vp-c-brand-soft); stroke-width: 16; stroke-linecap: round; }
.hp-arc { fill: none; stroke: url(#hp-grad); stroke-width: 5; stroke-linecap: round; stroke-dasharray: 12 9; animation: hp-flow 1.1s linear infinite; filter: drop-shadow(0 0 6px rgba(245, 140, 30, 0.7)); }
.hp-arrow-narrow .hp-arc { stroke: #e2580b; }
.hp-head { fill: none; stroke: #e2580b; stroke-width: 5; filter: drop-shadow(0 0 6px rgba(245, 140, 30, 0.7)); stroke-linecap: round; stroke-linejoin: round; }
.hp-pulse { fill: #fff3d6; stroke: #f5a623; stroke-width: 2; filter: drop-shadow(0 0 8px rgba(245, 166, 35, 1)); }
.hp-arrow-label {
  position: absolute;
  top: 46%;
  left: 50%;
  transform: translate(-50%, -50%) rotate(-62deg);
  white-space: nowrap;
  font-size: 12.5px;
  font-weight: 800;
  letter-spacing: 0.08em;
  color: var(--vp-c-brand-1);
  background: var(--vp-c-bg);
  padding: 2px 8px;
  border-radius: 999px;
}

@keyframes hp-spin { to { --hp-angle: 360deg; } }
@keyframes hp-spin-plain { to { transform: rotate(360deg); } }
@keyframes hp-flow { to { stroke-dashoffset: -20; } }
@keyframes hp-twinkle { 0%, 100% { transform: scale(0.8); opacity: 0.6; } 50% { transform: scale(1.15); opacity: 1; } }
@keyframes hp-blink { 50% { opacity: 0; } }

@media (max-width: 860px) {
  .hero-paths { grid-template-columns: 1fr; gap: 0; }
  .hp-pro, .hp-pro:hover { transform: none; }
  .hp-arrow { min-height: 0; padding: 6px 0; }
  .hp-arrow-wide { display: none; }
  .hp-arrow-narrow { display: block; width: 220px; height: 70px; }
  .hp-arrow-label { position: static; transform: none; margin-top: -6px; }
}
@media (prefers-reduced-motion: reduce) {
  .hp-card::before, .hp-arc, .hp-spark, .hp-cursor, .hp-wheels circle { animation: none; }
  .hp-pulse { display: none; }
  .hp-card, .hp-card:hover { transition: none; }
}
</style>
