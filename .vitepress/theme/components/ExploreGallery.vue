<script setup lang="ts">
// The gallery on /explore/: one card per work in explore/<slug>/README.md (see explore/works.data.ts).
import { computed, ref } from 'vue'
import { data as works } from '../../../explore/works.data'
import { CATEGORY, STATUS } from './explore-labels'

const active = ref('all')
const categories = computed(() => [...new Set(works.map((w) => w.category))])
const shown = computed(() => (active.value === 'all' ? works : works.filter((w) => w.category === active.value)))
const titleOf = (slug: string) => works.find((w) => w.slug === slug)?.title ?? slug
const urlOf = (slug: string) => works.find((w) => w.slug === slug)?.url ?? '/explore/'
</script>

<template>
  <section class="xg" aria-label="快速构建作品">
    <div v-if="categories.length > 1" class="xg-filters" role="group" aria-label="按类别筛选">
      <button type="button" :class="{ on: active === 'all' }" :aria-pressed="active === 'all'" @click="active = 'all'">全部</button>
      <button
        v-for="c in categories"
        :key="c"
        type="button"
        :class="{ on: active === c }"
        :aria-pressed="active === c"
        @click="active = c"
      >{{ CATEGORY[c] ?? c }}</button>
    </div>

    <div class="xg-grid">
      <article v-for="w in shown" :key="w.slug" class="xg-card">
        <a class="xg-cover" :href="w.url" tabindex="-1" aria-hidden="true">
          <img v-if="w.cover" :src="w.cover" alt="" loading="lazy" width="640" height="400" />
          <span v-else class="xg-cover-fallback">{{ w.title }}</span>
          <span class="xg-flag">虚构示范</span>
        </a>
        <div class="xg-body">
          <p class="xg-kicker">{{ CATEGORY[w.category] ?? w.category }}<template v-if="w.kind"> · {{ w.kind }}</template></p>
          <h3 class="xg-title"><a :href="w.url">{{ w.title }}</a></h3>
          <p class="xg-tagline">{{ w.tagline }}</p>
          <p class="xg-meta">
            <span class="xg-badge" :class="w.status">{{ STATUS[w.status] }}</span>
            <span>风险 {{ w.risk }}</span>
            <span>使用记录 {{ w.reuse }}</span>
            <span v-if="w.derivedFrom">改编自 <a :href="urlOf(w.derivedFrom)">{{ titleOf(w.derivedFrom) }}</a></span>
          </p>
          <div class="xg-actions">
            <a class="xg-btn ghost no-icon" :href="w.demo" target="_blank" rel="noopener">试一试 ↗</a>
            <a class="xg-btn" :href="w.url + '#改成我的'">改成我的</a>
          </div>
        </div>
      </article>

      <a class="xg-card xg-next" href="/explore/template">
        <span class="xg-plus" aria-hidden="true">+</span>
        <span class="xg-title">下一个作品，可能是你做的</span>
        <span class="xg-tagline">一个虚构示范、一份蓝图、一页说明，就能上架。</span>
        <span class="xg-link">上架你的作品 →</span>
      </a>
    </div>
  </section>
</template>

<style scoped>
.xg { margin: 28px 0 8px; }
.xg-filters { display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 18px; }
.xg-filters button {
  border: 1px solid var(--vp-c-divider); border-radius: 999px; padding: 4px 14px;
  font-size: 14px; color: var(--vp-c-text-2); background: var(--vp-c-bg);
}
.xg-filters button.on { border-color: var(--vp-c-brand-1); color: var(--vp-c-brand-1); background: var(--vp-c-brand-soft); }
.xg-grid { display: grid; gap: 20px; grid-template-columns: 1fr; }
@media (min-width: 720px) { .xg-grid { grid-template-columns: repeat(2, 1fr); } }
.xg-card {
  display: flex; flex-direction: column; min-width: 0; overflow: hidden;
  border: 1px solid var(--vp-c-divider); border-radius: 14px; background: var(--vp-c-bg-soft);
  transition: border-color .2s, box-shadow .2s;
}
.xg-card:hover { border-color: var(--vp-c-brand-2); box-shadow: 0 6px 24px rgba(0, 0, 0, .06); }
.xg-cover { position: relative; display: block; aspect-ratio: 16 / 10; background: #123f39; overflow: hidden; }
.xg-cover img { width: 100%; height: 100%; object-fit: cover; object-position: top center; display: block; transition: transform .4s; }
.xg-card:hover .xg-cover img { transform: scale(1.02); }
.xg-cover-fallback { display: grid; place-items: center; height: 100%; color: #fffaf0; font-size: 22px; font-weight: 600; }
.xg-flag {
  position: absolute; left: 12px; top: 12px; padding: 2px 10px; border-radius: 999px;
  font-size: 12px; font-weight: 600; color: #7a3d12; background: #fae5c6ee;
}
.xg-body { display: flex; flex-direction: column; gap: 6px; padding: 16px 20px 20px; flex: 1; }
.xg-kicker { margin: 0; font-size: 13px; font-weight: 700; letter-spacing: .04em; color: var(--vp-c-brand-1); }
.xg-title { margin: 0; font-size: 20px; font-weight: 700; line-height: 1.4; border: 0; padding: 0; }
.xg-title a { color: var(--vp-c-text-1); text-decoration: none; }
.xg-title a:hover { color: var(--vp-c-brand-1); }
.xg-tagline { margin: 0; font-size: 14px; line-height: 1.7; color: var(--vp-c-text-2); }
.xg-meta { display: flex; flex-wrap: wrap; gap: 6px 14px; margin: 6px 0 0; font-size: 13px; color: var(--vp-c-text-2); }
.xg-badge { padding: 0 9px; border-radius: 6px; font-weight: 600; }
.xg-badge.candidate { color: #8a5a00; background: rgba(245, 179, 53, .18); }
.xg-badge.verified { color: #1d6b48; background: rgba(46, 160, 110, .16); }
.dark .xg-badge.candidate { color: #f5c96b; }
.dark .xg-badge.verified { color: #7fd6ad; }
.xg-actions { display: flex; gap: 10px; margin-top: auto; padding-top: 14px; }
.xg-btn {
  display: inline-block; padding: 7px 18px; border-radius: 999px; font-size: 14px; font-weight: 600;
  text-decoration: none !important; color: #fff !important; background: var(--vp-c-brand-3);
}
.xg-btn:hover { background: var(--vp-c-brand-2); }
.xg-btn.ghost { color: var(--vp-c-brand-1) !important; background: transparent; border: 1px solid var(--vp-c-brand-1); }
.xg-btn.ghost:hover { background: var(--vp-c-brand-soft); }
.xg-next {
  align-items: flex-start; justify-content: center; gap: 8px; padding: 28px 24px; min-height: 220px;
  border-style: dashed; background: transparent; text-decoration: none !important;
}
.xg-plus {
  display: grid; place-items: center; width: 40px; height: 40px; border-radius: 50%;
  font-size: 24px; color: var(--vp-c-brand-1); background: var(--vp-c-brand-soft);
}
.xg-next .xg-title { color: var(--vp-c-text-1); }
.xg-link { font-size: 14px; font-weight: 600; color: var(--vp-c-brand-1); }
</style>
