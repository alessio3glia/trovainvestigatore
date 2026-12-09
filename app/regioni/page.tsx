import type { Metadata } from 'next'
import Cornice from '@/components/Cornice'
import { tutti } from '@/lib/contenuti'
import { paginaElenco } from '@/lib/html'
import { FOTO, conFoto } from '@/lib/foto'
import { descrizione, titolo } from '@/lib/seo'

export const revalidate = 3600

export const metadata: Metadata = {
  title: titolo('Investigatori privati regione per regione: licenze e Prefetture'),
  description: descrizione('Investigatori privati in ogni regione italiana: quali Prefetture rilasciano le licenze, quanti istituti risultano dove i dati sono pubblici e le città con le pagine per tipo di indagine.'),
  alternates: { canonical: '/regioni' },
}

export default function Page() {
  return (
    <Cornice
      html={conFoto(paginaElenco({
        eyb: 'Regioni',
        titolo: 'Investigatori privati, regione per regione',
        sotto: 'La legge è nazionale, ma la licenza la rilascia la Prefettura della provincia. Per ogni regione: le Prefetture competenti, i numeri del settore dove pubblicati e le città.',
        voci: tutti('regione'),
        percorso: [{ nome: 'Regioni' }],
      }), FOTO.palazzo)}
    />
  )
}
