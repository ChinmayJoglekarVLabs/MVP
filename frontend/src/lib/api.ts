export type Dataset = { id: number; name: string; status: string; source_type: string; description: string }
const API = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'

export async function login(email: string, password: string) {
  const res = await fetch(`${API}/api/auth/login`, {
    method: 'POST', headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ email, password })
  })
  if (!res.ok) throw new Error('Login failed')
  return res.json()
}

export async function getDatasets(token: string): Promise<Dataset[]> {
  const res = await fetch(`${API}/api/datasets`, { headers: { Authorization: `Bearer ${token}` }, cache: 'no-store' })
  return res.json()
}

export async function analytics(token: string, datasetId: number, kind: string) {
  const res = await fetch(`${API}/api/analytics/${kind}/${datasetId}`, { headers: { Authorization: `Bearer ${token}` } })
  return res.json()
}
