import type { Company, Digest, FeedItem, Stats } from '../types'

async function request<T>(path: string, init?: RequestInit): Promise<T> {
  const response = await fetch(path, {
    headers: { 'Content-Type': 'application/json' },
    ...init,
  })
  if (!response.ok) throw new Error(`Request failed: ${response.status}`)
  return response.json() as Promise<T>
}

export const api = {
  companies: () => request<Company[]>('/api/companies'),
  addCompany: (company: Partial<Company>) => request<Company>('/api/companies', { method: 'POST', body: JSON.stringify(company) }),
  removeCompany: (id: number) => request<{ status: string }>(`/api/companies/${id}`, { method: 'DELETE' }),
  feed: (params?: URLSearchParams) => request<FeedItem[]>(`/api/feed${params ? `?${params.toString()}` : ''}`),
  companyFeed: (id: number) => request<FeedItem[]>(`/api/feed/${id}`),
  stats: () => request<Stats>('/api/stats'),
  digests: () => request<Digest[]>('/api/digests'),
}
