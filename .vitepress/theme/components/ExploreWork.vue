<script setup lang="ts">
// Header of an Explore work page: facts from its frontmatter, the live demo, and the two main actions.
import { computed } from 'vue'
import { useData, useRoute } from 'vitepress'
import { data as works } from '../../../explore/works.data'
import { CATEGORY, STATUS } from './explore-labels'

const { frontmatter: fm } = useData()
const route = useRoute()

const base = computed(() => (route.path.endsWith('/') ? route.path : route.path.replace(/[^/]*$/, '')))
const blueprintMd = computed(() => (fm.value.blueprint ? base.value + String(fm.value.blueprint) : null))
const source = computed(() => {
  const slug = fm.value.derived_from
  if (!slug) return null
  const w = works.find((x) => x.slug === slug)
  return { title: w?.title ?? slug, url: w?.url ?? '/explore/' }
})
const reuse = computed(() => (Array.isArray(fm.value.reuse_records) ? fm.value.reuse_records.length : 0))
</script>

<template>
  <div class="xw">
    <p class="xw-crumb"><a href="/explore/">快速构建</a><span aria-hidden="true"> / </span>{{ CATEGORY[fm.category] ?? fm.category }}</p>
    <p class="xw-tagline">{{ fm.tagline }}</p>
    <ul class="xw-facts">
      <li><span class="xw-badge" :class="fm.status">{{ STATUS[fm.status] ?? fm.status }}</span></li>
      <li>风险 {{ fm.risk }}</li>
      <li v-if="fm.version">{{ fm.version }}</li>
      <li v-if="fm.kind">{{ fm.kind }}</li>
      <li v-if="fm.minutes_to_first_use">第一次约 {{ fm.minutes_to_first_use }} 分钟</li>
      <li>使用记录 {{ reuse }}</li>
      <li v-if="fm.maker">作者 {{ fm.maker }}</li>
      <li v-if="source">改编自 <a :href="source.url">{{ source.title }}</a></li>
    </ul>
    <p v-if="fm.needs" class="xw-needs"><b>开始前需要</b>{{ fm.needs }}</p>

    <figure v-if="fm.demo" class="xw-stage">
      <figcaption class="xw-bar">
        <span class="xw-dots" aria-hidden="true"><i /><i /><i /></span>
        <span class="xw-bar-text">{{ fm.demo_synthetic ? '虚构示范 · 可以直接点、直接写' : '示范' }}</span>
        <a class="no-icon" :href="fm.demo" target="_blank" rel="noopener">新窗口打开 ↗</a>
      </figcaption>
      <iframe
        :src="fm.demo"
        :title="fm.title + ' 示范'"
        sandbox="allow-scripts allow-downloads"
        referrerpolicy="no-referrer"
        loading="lazy"
      />
    </figure>

    <div class="xw-actions">
      <a class="xw-btn" href="#改成我的">改成我的 ↓</a>
      <a v-if="blueprintMd" class="xw-btn ghost no-icon" :href="blueprintMd" :download="fm.title + '-' + (fm.version || '蓝图') + '.md'" target="_blank">下载蓝图</a>
    </div>
  </div>
</template>

<style scoped>
.xw { margin: 8px 0 28px; }
.xw-crumb { margin: 0 0 6px; font-size: 13px; color: var(--vp-c-text-2); }
.xw-crumb a { color: var(--vp-c-brand-1); text-decoration: none; }
.xw-tagline { margin: 0 0 12px; font-size: 18px; line-height: 1.7; color: var(--vp-c-text-1); }
.xw-facts { display: flex; flex-wrap: wrap; gap: 6px 16px; margin: 0; padding: 0; list-style: none; font-size: 13px; color: var(--vp-c-text-2); }
.xw-facts li { margin: 0; }
.xw-badge { padding: 1px 9px; border-radius: 6px; font-weight: 600; }
.xw-badge.candidate { color: #8a5a00; background: rgba(245, 179, 53, .18); }
.xw-badge.verified { color: #1d6b48; background: rgba(46, 160, 110, .16); }
.dark .xw-badge.candidate { color: #f5c96b; }
.dark .xw-badge.verified { color: #7fd6ad; }
.xw-needs { margin: 10px 0 0; font-size: 14px; color: var(--vp-c-text-2); }
.xw-needs b { margin-right: 10px; color: var(--vp-c-text-1); }
.xw-stage { margin: 22px 0 0; border: 1px solid var(--vp-c-divider); border-radius: 14px; overflow: hidden; background: #f7f5ee; }
.xw-bar {
  display: flex; align-items: center; gap: 12px; padding: 8px 14px;
  font-size: 13px; color: var(--vp-c-text-2); background: var(--vp-c-bg-soft); border-bottom: 1px solid var(--vp-c-divider);
}
.xw-dots { display: flex; gap: 6px; }
.xw-dots i { width: 10px; height: 10px; border-radius: 50%; background: var(--vp-c-divider); }
.xw-bar-text { flex: 1; }
.xw-bar a { color: var(--vp-c-brand-1); font-weight: 600; text-decoration: none; }
.xw-stage iframe { display: block; width: 100%; height: min(78vh, 760px); border: 0; background: #f7f5ee; }
.xw-actions { display: flex; flex-wrap: wrap; gap: 10px; margin-top: 18px; }
.xw-btn {
  display: inline-block; padding: 9px 22px; border-radius: 999px; font-size: 15px; font-weight: 600;
  text-decoration: none !important; color: #fff !important; background: var(--vp-c-brand-3);
}
.xw-btn:hover { background: var(--vp-c-brand-2); }
.xw-btn.ghost { color: var(--vp-c-brand-1) !important; background: transparent; border: 1px solid var(--vp-c-brand-1); }
.xw-btn.ghost:hover { background: var(--vp-c-brand-soft); }
@media (max-width: 640px) {
  .xw-stage iframe { height: 72vh; }
  .xw-tagline { font-size: 16px; }
}
</style>
