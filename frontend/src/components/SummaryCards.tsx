import type { Stats } from '../types'

export function SummaryCards({ stats }: { stats: Stats | null }) {
  const cards = [
    ['Companies tracked', stats?.companies_tracked ?? 0],
    ['Items today', stats?.items_today ?? 0],
    ['Items this week', stats?.items_this_week ?? 0],
  ]
  return (
    <div className="grid gap-4 md:grid-cols-3">
      {cards.map(([label, value]) => (
        <div key={label} className="rounded-xl border border-slate-800 bg-slate-900 p-4">
          <div className="text-sm text-slate-400">{label}</div>
          <div className="mt-2 text-3xl font-semibold">{value}</div>
        </div>
      ))}
    </div>
  )
}
