'use client'
import { useState } from 'react'
import { login } from '@/lib/api'
import { useRouter } from 'next/navigation'

export default function LoginPage() {
  const [email, setEmail] = useState('admin@openlake.local')
  const [password, setPassword] = useState('admin123')
  const [error, setError] = useState('')
  const router = useRouter()
  return <div className="min-h-screen grid place-items-center">
    <div className="bg-white p-8 rounded-xl border w-96 space-y-4">
      <h2 className="text-2xl font-semibold">Sign in</h2>
      <input className="w-full border rounded px-3 py-2" value={email} onChange={e => setEmail(e.target.value)} />
      <input className="w-full border rounded px-3 py-2" type="password" value={password} onChange={e => setPassword(e.target.value)} />
      {error && <p className="text-red-500 text-sm">{error}</p>}
      <button className="w-full bg-slate-900 text-white rounded py-2" onClick={async () => {
        try { const t = await login(email, password); localStorage.setItem('token', t.access_token); router.push('/catalog') }
        catch { setError('Invalid credentials') }
      }}>Login</button>
    </div>
  </div>
}
