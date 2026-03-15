import { Link } from 'react-router-dom'
import type { FeedItem } from '../types'

const typeLabels = { news: '📰 News', sec: '📄 SEC', trial: '🧪 Trial' }

export function FeedList({ items }: { items: FeedItem[] }) {
  return (
    <div className="space-y-3">
      {items.map((item, idx) => (
        <article key={`${item.item_type}-${idx}`} className="rounded-xl border border-slate-800 bg-slate-900 p-4">
          <div className="mb-2 flex flex-wrap items-center gap-2 text-sm">
            <span className="rounded-full bg-slate-800 px-2 py-1 text-cyan-300">{item.company.ticker}</span>
            <span className="text-slate-400">{typeLabels[item.item_type]}</span>
            <span className="text-slate-500">{new Date(item.item_date).toLocaleString()}</span>
          </div>
          <div className="space-y-2">
            <div className="text-lg font-medium">{String(item.payload.title ?? item.payload.filing_type ?? item.payload.trial_id)}</div>
            <div className="text-sm text-slate-300">{String(item.payload.summary ?? item.payload.description ?? item.payload.status ?? '')}</div>
            <div className="flex gap-4 text-sm">
              <Link className="text-cyan-300" to={`/companies/${item.company.id}`}>View company</Link>
              {'url' in item.payload && item.payload.url ? <a className="text-cyan-300" href={String(item.payload.url)} target="_blank">Source</a> : null}
            </div>
          </div>
        </article>
      ))}
    </div>
  )
}
