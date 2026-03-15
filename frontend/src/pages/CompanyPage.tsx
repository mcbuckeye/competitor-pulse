import { useEffect, useMemo, useState } from 'react'
import { useParams } from 'react-router-dom'
import { FeedList } from '../components/FeedList'
import { api } from '../lib/api'
import type { Company, FeedItem } from '../types'

export function CompanyPage() {
  const { companyId } = useParams()
  const [company, setCompany] = useState<Company | null>(null)
  const [items, setItems] = useState<FeedItem[]>([])
  const [tab, setTab] = useState<'all' | 'news' | 'sec' | 'trial'>('all')

  useEffect(() => {
    if (!companyId) return
    void Promise.all([api.companies(), api.companyFeed(Number(companyId))]).then(([companies, feed]) => {
      setCompany(companies.find((entry) => entry.id === Number(companyId)) ?? null)
      setItems(feed)
    })
  }, [companyId])

  const filtered = useMemo(() => items.filter((item) => tab === 'all' ? true : item.item_type === tab), [items, tab])

  return (
    <div className="space-y-6">
      <div>
        <h2 className="text-2xl font-semibold">{company?.name ?? 'Company detail'}</h2>
        <p className="text-slate-400">{company?.ticker}</p>
      </div>
      <div className="flex flex-wrap gap-2">
        {(['all', 'news', 'sec', 'trial'] as const).map((value) => (
          <button key={value} className={`rounded-full px-3 py-2 ${tab === value ? 'bg-cyan-500 text-slate-950' : 'bg-slate-800 text-slate-200'}`} onClick={() => setTab(value)}>{value}</button>
        ))}
      </div>
      <FeedList items={filtered} />
    </div>
  )
}
