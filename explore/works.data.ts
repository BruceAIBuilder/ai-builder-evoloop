// Build-time list of Explore works, read from the frontmatter of explore/<slug>/README.md.
// Used by the gallery on /explore/ and by the header of each work page.
import { createContentLoader } from 'vitepress'

export interface Work {
  slug: string
  url: string
  title: string
  tagline: string
  category: string
  kind: string
  risk: string
  status: 'candidate' | 'verified'
  version: string
  added: string
  maker: string
  derivedFrom: string | null
  demo: string
  cover: string | null
  reuse: number
}

declare const data: Work[]
export { data }

export default createContentLoader('explore/*/README.md', {
  transform(raw): Work[] {
    return raw
      .map(({ url, frontmatter: fm }) => {
        const page = url.replace(/\/README(\.html)?$/i, '/')
        const slug = page.split('/').filter(Boolean).pop() ?? ''
        return {
          slug,
          url: page,
          title: String(fm.title ?? slug),
          tagline: String(fm.tagline ?? ''),
          category: String(fm.category ?? ''),
          kind: String(fm.kind ?? ''),
          risk: String(fm.risk ?? ''),
          status: fm.status === 'verified' ? 'verified' : 'candidate',
          version: String(fm.version ?? ''),
          added: fm.added instanceof Date ? fm.added.toISOString().slice(0, 10) : String(fm.added ?? ''),
          maker: String(fm.maker ?? ''),
          derivedFrom: fm.derived_from ? String(fm.derived_from) : null,
          demo: String(fm.demo ?? ''),
          cover: fm.cover ? String(fm.cover) : null,
          reuse: Array.isArray(fm.reuse_records) ? fm.reuse_records.length : 0,
        } as Work
      })
      .sort((a, b) =>
        a.status !== b.status ? (a.status === 'verified' ? -1 : 1) : b.added.localeCompare(a.added),
      )
  },
})
