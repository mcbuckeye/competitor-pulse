export type Company = {
  id: number
  name: string
  ticker: string
  sector?: string | null
  description?: string | null
  website?: string | null
  is_tracked: boolean
  added_at: string
}

export type FeedItem = {
  item_type: 'news' | 'sec' | 'trial'
  item_date: string
  company: Company
  payload: Record<string, string | number | null>
}

export type Stats = {
  companies_tracked: number
  items_today: number
  items_this_week: number
  total_items: number
  last_update: string | null
}

export type Digest = {
  id: number
  date: string
  content: string
  generated_at: string
  sent: boolean
}
