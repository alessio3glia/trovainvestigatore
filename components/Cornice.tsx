import Link from 'next/link'
import { SITO_CONFIG as C } from '@/sito.config'
import { tutti } from '@/lib/contenuti'
import Icona from './Icona'
import Modulo from './Modulo'
import MenuMobile from './MenuMobile'
import { CREDITI } from '@/lib/foto'

// Il segno del marchio: un sigillo con la serratura. Disegnato qui, non è un'icona generica.
export function Sigillo({ size = 34 }: { size?: number }) {
  return (
    <svg className="sigillo" width={size} height={size} viewBox="0 0 40 40" aria-hidden="true">
      <circle cx="20" cy="20" r="18.5" fill="none" stroke="currentColor" strokeWidth="1.5" />
      <circle cx="20" cy="20" r="14.5" fill="none" stroke="currentColor" strokeWidth="1" strokeDasharray="1.2 2.2" />
      <circle cx="20" cy="17" r="4" fill="currentColor" />
      <path d="M18.2 19.5h3.6l1.4 8.5h-6.4z" fill="currentColor" />
    </svg>
  )
}

// La richiesta di contatto: in fondo alle pagine e nella home. Il modulo (logica e campi) è in Modulo.tsx.
export function Richiesta({ titolo }: { titolo?: string }) {
  const o = C.organizzazione
  return (
    <section className="richiesta" id="preventivo" aria-labelledby="richiesta-titolo">
      <div className="w richiesta-griglia">
        <div className="richiesta-testo">
          <h2 id="richiesta-titolo">{titolo ?? 'Raccontaci di cosa hai bisogno. Il resto lo facciamo noi.'}</h2>
          <p className="sotto">{C.testoModulo}</p>
          <ul className="garanzie">
            <li>
              <Icona n="scudo" /> <span>Solo istituti con licenza del Prefetto verificata, adatti al tuo caso.</span>
            </li>
            <li>
              <Icona n="lucchetto" /> <span>Nel modulo scrivi solo i tuoi dati, mai quelli della persona da controllare.</span>
            </li>
            <li>
              <Icona n="penna" /> <span>La richiesta è gratuita. L’incarico lo firmi tu, per iscritto, con l’istituto.</span>
            </li>
          </ul>
          {o.email && (
            <p className="contatto-riga">
              Preferisci scrivere? <a href={`mailto:${o.email}`}>{o.email}</a>
            </p>
          )}
        </div>
        <div className="richiesta-foglio">
          <div className="foglio-testa">
            <Sigillo size={30} />
            <div>
              <b>Richiesta riservata</b>
              <small>Letta solo da chi seleziona gli istituti</small>
            </div>
          </div>
          <Modulo />
        </div>
      </div>
    </section>
  )
}

// Intestazione, piede e (se richiesto) la richiesta di preventivo in fondo alla pagina.
export default function Cornice({ html, children, modulo = true, titoloModulo }: { html?: string; children?: React.ReactNode; modulo?: boolean; titoloModulo?: string }) {
  const haLuoghi = tutti('luogo').length > 0
  const haGuide = tutti('guida').length > 0
  const haArticoli = tutti('articolo').length > 0
  const o = C.organizzazione
  return (
    <>
      <a href="#contenuto" className="skip">
        Vai al contenuto
      </a>
      <header className="testata">
        <div className="w">
          <Link href="/" className="marchio" aria-label={`${C.nome}, pagina iniziale`}>
            <Sigillo />
            <span>{C.nome}</span>
          </Link>
          <nav aria-label="Menu principale" className="menu">
            <Link href="/indagini">Indagini</Link>
            <Link href="/guide">Guide</Link>
            <Link href="/guide/quanto-costa-un-investigatore-privato">Costi</Link>
            {haLuoghi && <Link href={`/${C.luoghi.base}`}>Città</Link>}
            <a href="#preventivo" className="btn btn-pieno btn-piccolo">
              <span className="solo-largo">Richiedi un contatto</span>
              <span className="solo-stretto">Contatto</span>
            </a>
          </nav>
          <MenuMobile
            voci={[
              { href: '/indagini', nome: 'Tipi di indagine' },
              { href: '/guide', nome: 'Guide' },
              { href: '/guide/come-scegliere-un-investigatore-privato', nome: 'Come scegliere' },
              { href: '/guide/quanto-costa-un-investigatore-privato', nome: 'Quanto costa' },
              { href: '/guide/licenza-investigatore-privato', nome: 'La licenza' },
              ...(haLuoghi ? [{ href: `/${C.luoghi.base}`, nome: 'Città' }, { href: '/regioni', nome: 'Regioni' }] : []),
            ]}
          />
        </div>
      </header>
      <main id="contenuto">
        {html && <div dangerouslySetInnerHTML={{ __html: html }} />}
        {children}
        {modulo && <Richiesta titolo={titoloModulo} />}
      </main>
      <footer className="piede">
        <div className="w">
          <div className="piede-griglia">
            <div>
              <Link href="/" className="marchio">
                <Sigillo />
                <span>{C.nome}</span>
              </Link>
              <p>{C.descrizione}</p>
            </div>
            <div>
              <h2 className="piede-h">Il sito</h2>
              <ul>
                <li>
                  <Link href="/indagini">Tipi di indagine</Link>
                </li>
                <li>
                  <Link href="/guide/come-scegliere-un-investigatore-privato">Come scegliere un investigatore</Link>
                </li>
                <li>
                  <Link href="/guide/cosa-puo-fare-un-investigatore-privato">Cosa può fare e cosa no</Link>
                </li>
                <li>
                  <Link href="/guide/licenza-investigatore-privato">La licenza del Prefetto</Link>
                </li>
                {C.servizi.map((s) => (
                  <li key={s.slug}>
                    <Link href={`/${s.slug}`}>{s.nome}</Link>
                  </li>
                ))}
                {haLuoghi && (
                  <li>
                    <Link href={`/${C.luoghi.base}`}>{C.luoghi.titoloElenco}</Link>
                  </li>
                )}
                {haGuide && (
                  <li>
                    <Link href="/guide">Guide</Link>
                  </li>
                )}
                {haArticoli && (
                  <li>
                    <Link href="/blog">Domande frequenti</Link>
                  </li>
                )}
              </ul>
            </div>
            <div>
              <h2 className="piede-h">Contatti</h2>
              <ul>
                {o.email && (
                  <li>
                    <a href={`mailto:${o.email}`}>{o.email}</a>
                  </li>
                )}
                <li>{o.indirizzo}</li>
                <li>
                  <Link href="/contatti">Modulo di contatto</Link>
                </li>
              </ul>
            </div>
          </div>
          <div className="piede-legale">
            <span>
              {o.ragioneSociale}
              {o.piva && <>, P.IVA {o.piva}</>}
            </span>
            <span>
              <Link href="/privacy">Privacy</Link>
              <a href="/llms.txt">llms.txt</a>
            </span>
          </div>
          <p className="piede-crediti">
            Fotografie:{' '}
            {CREDITI.map((f, i) => (
              <span key={f.id}>
                {i ? ', ' : ''}
                <a href={f.pagina} target="_blank" rel="noopener">
                  {f.autore}
                </a>{' '}
                ({f.licenza})
              </span>
            ))}
            , da Wikimedia Commons.
          </p>
        </div>
      </footer>
      <div className="barra-mobile">
        <span>Richiesta riservata e gratuita</span>
        <a href="#preventivo" className="btn btn-pieno">
          Richiedi
        </a>
      </div>
    </>
  )
}
