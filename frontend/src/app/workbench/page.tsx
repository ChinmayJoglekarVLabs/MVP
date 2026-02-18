'use client'
import Layout from '@/components/Layout'
import { BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer } from 'recharts'

const data = [{ name: 'A', value: 12 }, { name: 'B', value: 18 }]

export default function WorkbenchPage() {
  return <Layout>
    <h2 className="text-xl font-semibold mb-4">Analytics Workbench</h2>
    <div className="bg-white border rounded p-4 h-80">
      <ResponsiveContainer width="100%" height="100%"><BarChart data={data}><XAxis dataKey="name" /><YAxis /><Tooltip /><Bar dataKey="value" fill="#0f172a" /></BarChart></ResponsiveContainer>
    </div>
  </Layout>
}
