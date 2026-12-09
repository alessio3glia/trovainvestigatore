import { notFound } from 'next/navigation'
import Cornice from '@/components/Cornice'
import { FOTO } from '@/lib/foto'
import { SITO_CONFIG as C } from '@/sito.config'
import { tutti } from '@/lib/contenuti'
import { filtriBlog, paginaElenco } from '@/lib/html'
import { titolo } from '@/lib/seo'

export const revalidate = 3600
export const metadata = { title: titolo('Guide sugli investigatori privati'), description: 'Come scegliere un investigatore privato, quanto costa, la licenza del Prefetto, cosa può fare per legge, l’incarico scritto e il valore delle prove.', alternates: { canonical: '/guide' } }

export default function Page() {
  const voci = tutti('guida')
  if (!voci.length) notFound()
  return <Cornice html={paginaElenco({ eyb: C.nome, titolo: 'Guide: la legge, i costi, le prove', sotto: 'Cosa può fare un investigatore privato e cosa no, quanto costa, come si verifica la licenza e come si usano le prove. Scritte a partire da norme, sentenze e fonti ufficiali.', voci, filtri: filtriBlog('guide'), percorso: [{ nome: 'Guide' }], foto: FOTO.cassazione })} />
}
