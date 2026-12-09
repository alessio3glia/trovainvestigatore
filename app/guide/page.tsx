import { notFound } from 'next/navigation'
import Cornice from '@/components/Cornice'
import { FOTO, conFoto } from '@/lib/foto'
import { SITO_CONFIG as C } from '@/sito.config'
import { tutti } from '@/lib/contenuti'
import { filtriBlog, paginaElenco } from '@/lib/html'
import { titolo } from '@/lib/seo'

export const revalidate = 3600
export const metadata = { title: titolo('Guide sugli investigatori privati'), description: 'Come scegliere un investigatore privato, quanto costa, la licenza del Prefetto, cosa può fare per legge, l’incarico scritto e il valore delle prove.', alternates: { canonical: '/guide' } }

export default function Page() {
  const voci = tutti('guida')
  if (!voci.length) notFound()
  return <Cornice html={conFoto(paginaElenco({ eyb: C.nome, titolo: 'Guide complete', sotto: 'Tutto quello che serve sapere, passo per passo.', voci, filtri: filtriBlog('guide') }), FOTO.lente)} />
}
