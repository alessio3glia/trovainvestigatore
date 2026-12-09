import Cornice from '@/components/Cornice'
import TestaPagina from '@/components/TestaPagina'
import { SITO_CONFIG as C } from '@/sito.config'
import { FOTO } from '@/lib/foto'
import { descrizione, titolo } from '@/lib/seo'

export const metadata = { title: titolo('Chiedi un preventivo'), description: descrizione(C.testoModulo), alternates: { canonical: '/contatti' } }

export default function Page() {
  const o = C.organizzazione
  return (
    <Cornice titoloModulo="Scrivici la tua richiesta">
      <TestaPagina titolo="Contatti" percorso="Contatti" foto={FOTO.notte} lead={C.testoModulo}>
        <dl className="recapiti">
          <div>
            <dt>Email</dt>
            <dd>
              <a href={`mailto:${o.email}`}>{o.email}</a>
            </dd>
          </div>
          <div>
            <dt>Sede</dt>
            <dd>{o.indirizzo}</dd>
          </div>
          <div>
            <dt>Società</dt>
            <dd>
              {o.ragioneSociale}, P.IVA {o.piva}
            </dd>
          </div>
        </dl>
      </TestaPagina>
    </Cornice>
  )
}
