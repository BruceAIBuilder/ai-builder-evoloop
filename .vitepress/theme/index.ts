import DefaultTheme from 'vitepress/theme'
import { useData, useRoute } from 'vitepress'
import { nextTick, onMounted, watch } from 'vue'
import './custom.css'
import TriFlywheel from './components/TriFlywheel.vue'
import HeroPaths from './components/HeroPaths.vue'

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
  enhanceApp({ app }) {
    app.component('TriFlywheel', TriFlywheel)
    app.component('HeroPaths', HeroPaths)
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
