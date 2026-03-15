import { useEffect, useMemo, useState } from 'react'
import { AddCompanyForm } from '../components/AddCompanyForm'
import { FeedList } from '../components/FeedList'
import { FilterBar, type Filters } from '../components/FilterBar'
import { SummaryCards } from '../components/SummaryCards'
import { api } from '../lib/api'
import type { Company, FeedItem, Stats } from '../types'

export function DashboardPage() {
  const [companies, setCompanies] = useState<Company[]>([])
  const [items, setItems] = useState<FeedItem[]>([])
  const [stats, setStats] = useState<Stats | null>(null)
  const [filters, setFilters] = useState<Filters>({ companyId: '', itemType: '' })

  async function load() {
    const [companiesData, itemsData, statsData] = await Promise.all([api.companies(), api.feed(), api.stats()])
    setCompanies(companiesData)
    setItems(itemsData)
    setStats(statsData)
  }

  useEffect(() => { void load() }, [])

  const filteredItems = useMemo(() => items.filter((item) => {
    if (filters.companyId && item.company.id !== Number(filters.companyId)) return false
    if (filters.itemType && item.item_type !== filters.itemType) return false
    return true
  }), [items, filters])

  return (
    <div className="space-y-6">
      <SummaryCards stats={stats} />
      <div className="grid gap-6 lg:grid-cols-[2fr,1fr]">
        <div className="space-y-4">
          <FilterBar companies={companies} filters={filters} onChange={setFilters} />
          <FeedList items={filteredItems} />
        </div>
        <AddCompanyForm onSubmit={async (payload) => {
          await api.addCompany(payload)
          await load()
        }} />
      </div>
    </div>
  )
}
