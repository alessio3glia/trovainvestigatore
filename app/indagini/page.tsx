import type { Metadata } from 'next'
import Link from 'next/link'
import Cornice from '@/components/Cornice'
import Icona from '@/components/Icona'
import TestaPagina from '@/components/TestaPagina'
import { tutti } from '@/lib/contenuti'
import { CATEGORIE } from '@/lib/html'
import { FOTO } from '@/lib/foto'
import { descrizione, titolo } from '@/lib/seo'

export const revalidate = 3600

export const metadata: Metadata = {
  title: titolo('Tipi di indagine: cosa può fare un investigatore privato, caso per caso'),
  description: descrizione('Infedeltà, dipendenti, malattia e permessi 104, concorrenza sleale, debitori, indagini patrimoniali, microspie, indagini difensive, affidamento dei figli: cosa è lecito, come si usano le prove e quanto costa.'),
  alternates: { canonical: '/indagini' },
}

const nome = (s?: string) => (s ?? '').replace(/^(una|uno|un’|un)\s*/i, '').replace(/^./, (x) => x.toUpperCase())

export default function Page() {
  const voci = tutti('attivita')
  const gruppi = Object.entries(CATEGORIE)
    .map(([k, t]) => ({ k, t, voci: voci.filter((v) => v.tema === k) }))
    .filter((g) => g.voci.length)
  return (
    <Cornice>
      <TestaPagina
        titolo="Di che indagine hai bisogno?"
        percorso="Indagini"
        foto={FOTO.archivio2}
        lead="Ogni indagine ha i suoi limiti di legge e il suo modo di diventare prova. Scegli la tua: cosa può fare l’investigatore, cosa no, e quanto costa."
      >
        <nav className="salti" aria-label="Categorie">
          {gruppi.map((g) => (
            <a key={g.k} href={`#${g.k}`}>
              {g.t}
            </a>
          ))}
        </nav>
      </TestaPagina>
      <section className="w elenco-sezione">
        {gruppi.map((g) => (
          <div className="cat-blocco indice-categoria" key={g.k} id={g.k}>
            <h2>{g.t}</h2>
            <ul className="indice-righe">
              {g.voci.map((a) => (
                <li key={a.url}>
                  <Link href={a.url}>
                    <span className="indice-nome">{a.breve ?? nome(a.luogo)}</span>
                    <span className="indice-riga">{a.dati[0] && `${a.dati[0][0]}: ${a.dati[0][1]}`}</span>
                    <Icona n="freccia" size={18} className="indice-vai" />
                  </Link>
                </li>
              ))}
            </ul>
          </div>
        ))}
      </section>
    </Cornice>
  )
}
