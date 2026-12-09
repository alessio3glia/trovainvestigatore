import type { Metadata } from 'next'
import { notFound } from 'next/navigation'
import Cornice from '@/components/Cornice'
import { FOTO, conFoto } from '@/lib/foto'
import { SITO_CONFIG as C } from '@/sito.config'
import { trova, tutti } from '@/lib/contenuti'
import { paginaElenco, paginaServizio } from '@/lib/html'
import { descrizione, titolo } from '@/lib/seo'

export const revalidate = 3600
export const dynamicParams = false

// Primo livello dell'indirizzo: o l'elenco dei luoghi (/citta) o una pagina servizio (/<slug>).
export function generateStaticParams() {
  return [{ sezione: C.luoghi.base }, ...tutti('pagina').filter((p) => p.slug !== 'home').map((p) => ({ sezione: p.slug }))]
}

export async function generateMetadata({ params }: { params: Promise<{ sezione: string }> }): Promise<Metadata> {
  const { sezione } = await params
  if (sezione === C.luoghi.base) return { title: titolo(C.luoghi.titoloElenco), description: 'Investigatori privati città per città: chi rilascia la licenza, quanto costano e le pagine per ogni tipo di indagine.', alternates: { canonical: `/${sezione}` } }
  const p = trova('pagina', sezione)
  return p ? { title: titolo(p.titolo), description: descrizione(p.descrizione), alternates: { canonical: p.url } } : {}
}

export default async function Page({ params }: { params: Promise<{ sezione: string }> }) {
  const { sezione } = await params
  if (sezione === C.luoghi.base) {
    const voci = tutti('luogo')
    if (!voci.length) notFound()
    return <Cornice html={conFoto(paginaElenco({ eyb: C.nome, titolo: C.luoghi.titoloElenco, sotto: 'Le regole sono nazionali, ma la licenza la rilascia la Prefettura della provincia. Scegli la tua città.', voci, percorso: [{ nome: 'Città' }] }), FOTO.vicolo)} />
  }
  const p = trova('pagina', sezione)
  if (!p || p.slug === 'home') notFound()
  return <Cornice html={paginaServizio(p)} />
}
