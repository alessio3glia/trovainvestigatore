import Link from 'next/link'
import Foto from './Foto'
import type { Foto as TFoto } from '@/lib/foto'

// Intestazione delle pagine del menu: testo a sinistra, fotografia a destra.
export default function TestaPagina({ titolo, lead, percorso, foto, children }: { titolo: string; lead: React.ReactNode; percorso?: string; foto: TFoto; children?: React.ReactNode }) {
  return (
    <div className="testa-pagina con-foto">
      <div className="w testa-pagina-griglia">
        <div className="testa-pagina-pannello">
          {percorso && (
            <nav className="percorso" aria-label="Percorso">
              <Link href="/">Home</Link>
              <span>/</span>
              <span>{percorso}</span>
            </nav>
          )}
          <h1>{titolo}</h1>
          <p className="lead">{lead}</p>
          {children}
        </div>
        <figure className="testa-foto">
          <Foto f={foto} sizes="(max-width: 880px) 100vw, 45vw" prima />
        </figure>
      </div>
    </div>
  )
}
