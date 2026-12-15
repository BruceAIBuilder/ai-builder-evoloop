<script setup lang="ts">
// The AI Builder triple flywheel: three spinning wheels around the human at the centre.
import { computed } from 'vue'

const props = defineProps<{ lang?: 'zh' | 'en' }>()

const T = {
  zh: {
    wheels: [
      { no: '①', name: 'Blueprint', title: '共绘图纸', power: '驾驭力', hint: '让 AI 理解人的意图' },
      { no: '②', name: 'Build', title: 'AI 构建', power: '构建力', hint: '让思想成为真实能力' },
      { no: '③', name: 'Evolve', title: '反馈进化', power: '进化力', hint: '让实践推动认知成长' },
    ],
    links: ['运行包', '证据', '接续包'],
    center: ['人', '以人为主体'],
    input: '真实问题',
    output: '业务价值',
    aria: 'AI Builder 三飞轮：共绘图纸、AI 构建、反馈进化，围绕以人为主体循环，把真实问题转化为业务价值',
  },
  en: {
    wheels: [
      { no: '①', name: 'Blueprint', title: 'Co-design', power: 'Steering', hint: 'AI understands your intent' },
      { no: '②', name: 'Build', title: 'Build & run', power: 'Building', hint: 'ideas become real capability' },
      { no: '③', name: 'Evolve', title: 'Feedback', power: 'Evolving', hint: 'practice grows understanding' },
    ],
    links: ['run package', 'evidence', 'continuation'],
    center: ['Human', 'at the centre'],
    input: 'Real problem',
    output: 'Business value',
    aria: 'The AI Builder triple flywheel: Blueprint, Build and Evolve, cycling around the human at the centre, turning real problems into business value',
  },
}
const t = computed(() => T[props.lang ?? 'zh'])

// geometry (viewBox 0 0 760 620)
const R = 132
const C = [
  { x: 250, y: 222 }, // Blueprint
  { x: 510, y: 222 }, // Build
  { x: 380, y: 446 }, // Evolve
]
const centre = { x: 380, y: 297 }
const grads = ['fw-g0', 'fw-g1', 'fw-g2']
const circ = 2 * Math.PI * R
</script>

<template>
  <figure class="tri-flywheel" role="img" :aria-label="t.aria">
    <svg viewBox="0 0 760 620" xmlns="http://www.w3.org/2000/svg">
      <defs>
        <linearGradient id="fw-g0" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0" stop-color="#ffd27a" />
          <stop offset="1" stop-color="#f59e0b" />
        </linearGradient>
        <linearGradient id="fw-g1" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0" stop-color="#ffb35c" />
          <stop offset="1" stop-color="#ea580c" />
        </linearGradient>
        <linearGradient id="fw-g2" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0" stop-color="#fcd34d" />
          <stop offset="1" stop-color="#f97316" />
        </linearGradient>
        <radialGradient id="fw-core" cx="0.5" cy="0.45" r="0.6">
          <stop offset="0" stop-color="#fff7e6" />
          <stop offset="0.55" stop-color="#ffc163" />
          <stop offset="1" stop-color="#f08a0c" />
        </radialGradient>
        <radialGradient id="fw-halo" cx="0.5" cy="0.5" r="0.5">
          <stop offset="0" stop-color="#ffb347" stop-opacity="0.55" />
          <stop offset="1" stop-color="#ffb347" stop-opacity="0" />
        </radialGradient>
        <filter id="fw-glow" x="-50%" y="-50%" width="200%" height="200%">
          <feGaussianBlur stdDeviation="6" result="b" />
          <feMerge><feMergeNode in="b" /><feMergeNode in="SourceGraphic" /></feMerge>
        </filter>
        <path id="fw-orbit" d="M 380 297 m -300 0 a 300 270 0 1 0 600 0 a 300 270 0 1 0 -600 0" />
      </defs>

      <!-- outer orbit: real problems flow in, business value flows out -->
      <use href="#fw-orbit" class="fw-orbit" />
      <circle r="5" class="fw-particle"><animateMotion dur="14s" repeatCount="indefinite"><mpath href="#fw-orbit" /></animateMotion></circle>
      <circle r="4" class="fw-particle"><animateMotion dur="14s" begin="-4.7s" repeatCount="indefinite"><mpath href="#fw-orbit" /></animateMotion></circle>
      <circle r="3" class="fw-particle"><animateMotion dur="14s" begin="-9.3s" repeatCount="indefinite"><mpath href="#fw-orbit" /></animateMotion></circle>
      <g class="fw-io">
        <rect x="14" y="279" width="96" height="34" rx="17" />
        <text x="62" y="301">{{ t.input }} →</text>
        <rect x="650" y="279" width="100" height="34" rx="17" class="out" />
        <text x="700" y="301" class="out">→ {{ t.output }}</text>
      </g>

      <!-- three wheels -->
      <g v-for="(w, i) in t.wheels" :key="w.name">
        <circle :cx="C[i].x" :cy="C[i].y" :r="R" class="fw-track" />
        <circle :cx="C[i].x" :cy="C[i].y" :r="R - 16" class="fw-inner" />
        <g class="fw-spin" :style="{ transformOrigin: `${C[i].x}px ${C[i].y}px`, animationDuration: `${9 + i * 2}s` }">
          <circle
            :cx="C[i].x" :cy="C[i].y" :r="R"
            :stroke="`url(#${grads[i]})`" class="fw-arc" filter="url(#fw-glow)"
            :stroke-dasharray="`${circ * 0.62} ${circ * 0.38}`"
          />
          <circle :cx="C[i].x + R" :cy="C[i].y" r="9" :fill="`url(#${grads[i]})`" class="fw-head" />
        </g>
        <g class="fw-label" :transform="`translate(${C[i].x + (i === 2 ? 0 : i === 0 ? -14 : 14)}, ${C[i].y + (i === 2 ? 26 : -18)})`">
          <text y="-30" class="no">{{ w.no }} {{ w.name }}</text>
          <text y="-2" class="title">{{ w.title }}</text>
          <rect x="-46" y="14" width="92" height="28" rx="14" :fill="`url(#${grads[i]})`" />
          <text y="33" class="power">{{ w.power }}</text>
          <text y="62" class="hint">{{ w.hint }}</text>
        </g>
      </g>

      <!-- hand-offs where wheels meet -->
      <g class="fw-link">
        <text x="380" y="214">{{ t.links[0] }}</text>
        <text x="478" y="346">{{ t.links[1] }}</text>
        <text x="282" y="346">{{ t.links[2] }}</text>
      </g>

      <!-- the human at the centre -->
      <circle :cx="centre.x" :cy="centre.y" r="70" fill="url(#fw-halo)" class="fw-pulse" :style="{ transformOrigin: `${centre.x}px ${centre.y}px` }" />
      <circle :cx="centre.x" :cy="centre.y" r="36" fill="url(#fw-core)" filter="url(#fw-glow)" />
      <text :x="centre.x" :y="centre.y + 7" class="fw-core-text">{{ t.center[0] }}</text>
      <text :x="centre.x" :y="centre.y + 60" class="fw-core-sub">{{ t.center[1] }}</text>
    </svg>
  </figure>
</template>

<style scoped>
.tri-flywheel { margin: 8px auto 0; max-width: 760px; }
.tri-flywheel svg { width: 100%; height: auto; display: block; overflow: visible; }

.fw-orbit { fill: none; stroke: var(--vp-c-divider); stroke-width: 1.5; stroke-dasharray: 3 7; }
.fw-particle { fill: #f59e0b; filter: drop-shadow(0 0 6px #ffb347); }

.fw-io rect { fill: var(--vp-c-bg-soft); stroke: var(--vp-c-divider); }
.fw-io rect.out { fill: rgba(245, 158, 11, 0.14); stroke: #f59e0b; }
.fw-io text { font-size: 14px; font-weight: 600; text-anchor: middle; fill: var(--vp-c-text-2); }
.fw-io text.out { fill: var(--vp-c-brand-1); }

.fw-track { fill: none; stroke: var(--vp-c-divider); stroke-width: 18; opacity: 0.55; }
.fw-inner { fill: var(--vp-c-bg); fill-opacity: 0.72; stroke: var(--vp-c-divider); stroke-width: 1; stroke-dasharray: 2 6; }
.fw-arc { fill: none; stroke-width: 12; stroke-linecap: round; }
.fw-head { filter: drop-shadow(0 0 8px #ffb347); }
.fw-spin { animation: fw-rot 10s linear infinite; transform-box: view-box; }
@keyframes fw-rot { to { transform: rotate(360deg); } }

.fw-label text { text-anchor: middle; }
.fw-label .no { font-size: 15px; font-weight: 600; fill: var(--vp-c-text-2); letter-spacing: 0.02em; }
.fw-label .title { font-size: 24px; font-weight: 700; fill: var(--vp-c-text-1); }
.fw-label .power { font-size: 15px; font-weight: 700; fill: #3a2a12; }
.fw-label .hint { font-size: 12.5px; fill: var(--vp-c-text-2); }

.fw-link text { font-size: 12.5px; font-weight: 600; text-anchor: middle; fill: var(--vp-c-text-2);
  paint-order: stroke; stroke: var(--vp-c-bg); stroke-width: 5px; stroke-linejoin: round; }

.fw-core-text { font-size: 22px; font-weight: 800; text-anchor: middle; fill: #3a2a12; }
.fw-core-sub { font-size: 13px; font-weight: 600; text-anchor: middle; fill: var(--vp-c-brand-1); }
.fw-pulse { animation: fw-pulse 3.2s ease-in-out infinite; transform-box: view-box; }
@keyframes fw-pulse { 0%, 100% { transform: scale(0.9); opacity: 0.75; } 50% { transform: scale(1.12); opacity: 1; } }

@media (prefers-reduced-motion: reduce) {
  .fw-spin, .fw-pulse { animation: none; }
  .fw-particle { display: none; }
}
</style>
