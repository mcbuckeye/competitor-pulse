import type { Company } from '../types'

export type Filters = {
  companyId: string
  itemType: string
}

export function FilterBar({ companies, filters, onChange }: { companies: Company[]; filters: Filters; onChange: (filters: Filters) => void }) {
  return (
    <div className="grid gap-3 rounded-xl border border-slate-800 bg-slate-900 p-4 md:grid-cols-2">
      <select className="rounded bg-slate-800 p-3" value={filters.companyId} onChange={(e) => onChange({ ...filters, companyId: e.target.value })}>
        <option value="">All companies</option>
        {companies.map((company) => <option key={company.id} value={String(company.id)}>{company.name}</option>)}
      </select>
      <select className="rounded bg-slate-800 p-3" value={filters.itemType} onChange={(e) => onChange({ ...filters, itemType: e.target.value })}>
        <option value="">All types</option>
        <option value="news">News</option>
        <option value="sec">SEC</option>
        <option value="trial">Trials</option>
      </select>
    </div>
  )
}
