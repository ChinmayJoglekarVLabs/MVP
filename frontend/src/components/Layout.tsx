import Link from 'next/link'

const nav = [
  ['Catalog', '/catalog'],
  ['Ingest', '/ingest'],
  ['Workbench', '/workbench'],
  ['Dashboards', '/dashboards'],
  ['Admin', '/admin'],
]

export default function Layout({ children }: { children: React.ReactNode }) {
  return (
    <div className="min-h-screen flex">
      <aside className="w-56 bg-white border-r p-4 space-y-2">
        <h1 className="text-xl font-semibold">OpenLake</h1>
        {nav.map(([label, href]) => (
          <Link className="block py-2 px-3 rounded hover:bg-slate-100" key={href} href={href}>{label}</Link>
        ))}
      </aside>
      <main className="flex-1">
        <header className="bg-white border-b p-4">Dataset picker / search</header>
        <section className="p-6">{children}</section>
      </main>
    </div>
  )
}
