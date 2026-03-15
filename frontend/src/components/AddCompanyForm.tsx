import { useState } from 'react'

const initialState = { name: '', ticker: '', sector: '', description: '', website: '' }

export function AddCompanyForm({ onSubmit }: { onSubmit: (payload: typeof initialState) => Promise<void> }) {
  const [form, setForm] = useState(initialState)
  const [loading, setLoading] = useState(false)

  return (
    <form className="grid gap-3 rounded-xl border border-slate-800 bg-slate-900 p-4" onSubmit={async (e) => {
      e.preventDefault()
      setLoading(true)
      try {
        await onSubmit(form)
        setForm(initialState)
      } finally {
        setLoading(false)
      }
    }}>
      <div className="text-sm font-semibold text-slate-200">Add tracked company</div>
      {Object.entries(form).map(([key, value]) => (
        <input key={key} className="rounded bg-slate-800 p-3" placeholder={key} value={value} onChange={(e) => setForm({ ...form, [key]: e.target.value })} />
      ))}
      <button className="rounded bg-cyan-500 px-4 py-3 font-medium text-slate-950" disabled={loading}>{loading ? 'Saving...' : 'Add company'}</button>
    </form>
  )
}
