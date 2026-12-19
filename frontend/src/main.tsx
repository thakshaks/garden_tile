import { createRoot } from 'react-dom/client'
import './style.css'
import Account from './Account'

createRoot(document.getElementById('root')!).render(
  <main className="min-h-screen bg-[#f6f6ed] text-emerald-950 px-8 py-24">
    <section className="mx-auto max-w-xl">
      <h1 className="font-serif text-5xl mb-8">Garden Tile</h1>
      <Account />
      <details className="mt-12"><summary>Development checks</summary>
      <p>Open a service to check its database connection.</p>
      <nav className="grid mt-8 divide-y divide-emerald-900/20">
        {['core', 'feed', 'location', 'marketplace', 'events'].map(name =>
          <a key={name} className="capitalize py-4 hover:underline" href={`/api/${name}/health/`}>{name} ↗</a>
        )}
      </nav>
      </details>
    </section>
  </main>
)
