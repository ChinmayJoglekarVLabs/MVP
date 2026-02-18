'use client'
import { useEffect, useState } from 'react'
import Layout from '@/components/Layout'
import { getDatasets, Dataset } from '@/lib/api'

export default function CatalogPage() {
  const [datasets, setDatasets] = useState<Dataset[]>([])
  useEffect(() => { getDatasets(localStorage.getItem('token') || '').then(setDatasets) }, [])
  return <Layout>
    <h2 className="text-xl font-semibold mb-4">Data Catalog</h2>
    {datasets.length === 0 ? <div className="p-8 border rounded bg-white">No datasets yet.</div> :
      <div className="grid gap-3">{datasets.map(d => <div key={d.id} className="bg-white border rounded p-4"><b>{d.name}</b> <span className="text-sm">{d.status}</span></div>)}</div>}
  </Layout>
}
