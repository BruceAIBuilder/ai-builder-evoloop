import DefaultTheme from 'vitepress/theme'
import { useData, useRoute } from 'vitepress'
import { h, nextTick, onMounted, watch } from 'vue'
import './custom.css'
import TriFlywheel from './components/TriFlywheel.vue'
import HeroPaths from './components/HeroPaths.vue'
import FeedbackBoard from './components/FeedbackBoard.vue'
import AdminPanel from './components/AdminPanel.vue'
import PageFeedback from './components/PageFeedback.vue'
import ExploreGallery from './components/ExploreGallery.vue'
import ExploreWork from './components/ExploreWork.vue'

let counter = 0

// Render ```mermaid blocks. Mermaid is only downloaded on pages that have a diagram.
async function renderMermaid(isDark: boolean) {
  const nodes = Array.from(document.querySelectorAll<HTMLElement>('.mermaid-diagram'))
  if (!nodes.length) return
  const { default: mermaid } = await import('mermaid')
  mermaid.initialize({ startOnLoad: false, securityLevel: 'strict', theme: isDark ? 'dark' : 'default' })
  for (const el of nodes) {
    const code = decodeURIComponent(el.dataset.code || '')
    try {
      const { svg } = await mermaid.render(`mermaid-${++counter}`, code)
      el.innerHTML = svg
      el.classList.add('rendered')
    } catch {
      /* keep the source text visible */
    }
  }
}

export default {
  extends: DefaultTheme,
  // "Did this page help?" under every doc page, unless its frontmatter says `pageFeedback: false`.
  Layout: () =>
    h(DefaultTheme.Layout, null, {
      'doc-footer-before': () => {
        const { frontmatter } = useData()
        return frontmatter.value.pageFeedback === false ? null : h(PageFeedback)
      },
    }),
  enhanceApp({ app }) {
    app.component('TriFlywheel', TriFlywheel)
    app.component('HeroPaths', HeroPaths)
    app.component('FeedbackBoard', FeedbackBoard)
    app.component('AdminPanel', AdminPanel)
    app.component('ExploreGallery', ExploreGallery)
    app.component('ExploreWork', ExploreWork)
  },
  setup() {
    const route = useRoute()
    const { isDark } = useData()
    const run = () => nextTick(() => renderMermaid(isDark.value))
    onMounted(run)
    watch(() => route.path, run)
    watch(isDark, run)
  },
}
