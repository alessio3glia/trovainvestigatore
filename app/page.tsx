import Link from "next/link";
import Cornice, { Richiesta } from "@/components/Cornice";
import Icona from "@/components/Icona";
import Foto from "@/components/Foto";
import { SITO_CONFIG as C } from "@/sito.config";
import { ld, tutti } from "@/lib/contenuti";
import { FOTO } from "@/lib/foto";

export const metadata = { alternates: { canonical: "/" } };
export const revalidate = 3600;

const VERIFICHE: { nome: string; riga: string; href: string }[] = [
  { nome: "Licenza del Prefetto", riga: "Senza, l’attività è vietata (art. 134 TULPS). Chiedi numero, data e Prefettura.", href: "/guide/licenza-investigatore-privato" },
  { nome: "Cosa è lecito", riga: "Osservare e documentare in luoghi pubblici sì; intercettazioni e accessi ai telefoni no.", href: "/guide/cosa-puo-fare-un-investigatore-privato" },
  { nome: "Incarico scritto", riga: "Con lo scopo, i fatti e un termine, come chiedono le regole del Garante.", href: "/guide/incarico-all-investigatore-e-privacy" },
  { nome: "Preventivo", riga: "Di solito 50–90 € l’ora più IVA per agente: ore, agenti, spese, relazione.", href: "/guide/quanto-costa-un-investigatore-privato" },
  { nome: "Prove utilizzabili", riga: "La relazione è una prova che il giudice valuta con le altre (Cass. 4038/2024).", href: "/guide/relazione-investigativa-come-prova" },
];

const PRINCIPALI = ["roma", "milano", "napoli", "torino", "palermo", "genova", "bologna", "firenze", "bari", "catania", "venezia", "verona", "padova", "brescia", "trieste", "cagliari"];

const FAQ = [
  { d: "Chi può fare l’investigatore privato?", r: "Solo chi ha la licenza del Prefetto per le investigazioni private (art. 134 del TULPS). È personale e copre le attività indicate." },
  { d: "Quanto costa un investigatore privato?", r: "Le tariffe sono libere: la fascia più comune è 50–90 euro l’ora più IVA per agente nei servizi diurni, 500–1.200 euro al giorno, più spese (BusinessOnline, 2025)." },
  { d: "Le prove dell’investigatore valgono in tribunale?", r: "Nel processo civile la relazione è una prova atipica che il giudice valuta con le altre; le foto valgono come riproduzioni meccaniche (Cassazione 4038/2024)." },
  { d: "Un investigatore può controllare il telefono di qualcuno?", r: "No: intercettazioni, accessi a telefoni, email o profili altrui sono vietati e possono costituire reato." },
];

const GUIDE_PRIME = ["come-scegliere-un-investigatore-privato", "quanto-costa-un-investigatore-privato", "licenza-investigatore-privato", "cosa-puo-fare-un-investigatore-privato", "relazione-investigativa-come-prova"];

// Le indagini divise per chi le chiede: privati da una parte, aziende e avvocati dall'altra.
const GRUPPI = [
  { titolo: "Per privati e famiglie", temi: ["famiglia", "persone"] },
  { titolo: "Per aziende e studi legali", temi: ["lavoro", "legge", "tecnica"] },
];

export default function Home() {
  const indagini = tutti("attivita");
  const citta = tutti("luogo");
  const guide = tutti("guida");
  const faqLd = ld({ "@context": "https://schema.org", "@type": "FAQPage", mainEntity: FAQ.map((f) => ({ "@type": "Question", name: f.d, acceptedAnswer: { "@type": "Answer", text: f.r } })) });
  return (
    <Cornice modulo={false}>
      <div dangerouslySetInnerHTML={{ __html: faqLd }} />

      <section className="apertura" aria-labelledby="apertura-titolo">
        <div className="w apertura-griglia">
          <div className="apertura-testo">
            <p className="apertura-nota">
              <Icona n="scudo" size={18} /> Solo istituti con licenza del Prefetto
            </p>
            <h1 id="apertura-titolo">Un investigatore autorizzato, scelto con discrezione.</h1>
            <p className="sotto">
              Ci dici di che indagine hai bisogno e in che città. Selezioniamo gli istituti autorizzati più adatti al tuo caso e ti mettiamo in contatto, gratis e senza impegno.
            </p>
            <div className="azioni">
              <a href="#preventivo" className="btn btn-pieno">
                Richiedi un contatto riservato
              </a>
              <Link href="/indagini" className="btn btn-linea">
                Vedi i tipi di indagine
              </Link>
            </div>
          </div>
          <div className="apertura-foto">
            <Foto f={FOTO.notte} sizes="(max-width: 880px) 100vw, 40vw" prima className="foto" />
            <ol className="pratica" aria-label="Come funziona">
              <li className="pratica-testa">Come funziona</li>
              {C.home.passi.map((p) => (
                <li key={p.titolo}>
                  <b>{p.titolo}</b>
                  <span>{p.testo}</span>
                </li>
              ))}
            </ol>
          </div>
        </div>
      </section>

      <section className="registro" aria-label="Il settore in numeri">
        <div className="w">
          <dl className="registro-griglia">
            {C.home.fatti.map((f) => (
              <div key={f.valore}>
                <dt>{f.valore}</dt>
                <dd>{f.testo}</dd>
              </div>
            ))}
          </dl>
        </div>
      </section>

      <section className="sezione" id="indagini" aria-labelledby="indagini-titolo">
        <div className="w">
          <div className="testa testa-larga">
            <h2 id="indagini-titolo">Di che indagine hai bisogno?</h2>
            <p>Per ogni indagine: cosa può fare l’investigatore, cosa no, come si usano le prove e quanto costa.</p>
          </div>
          <div className="indice">
            {GRUPPI.map((g) => (
              <div className="indice-gruppo" key={g.titolo}>
                <h3>{g.titolo}</h3>
                <ul>
                  {indagini
                    .filter((x) => g.temi.includes(x.tema))
                    .map((x) => (
                      <li key={x.url}>
                        <Link href={x.url}>
                          <span className="indice-nome">{x.breve}</span>
                          <span className="indice-riga">{x.dati[0]?.[1]}</span>
                          <Icona n="freccia" size={18} className="indice-vai" />
                        </Link>
                      </li>
                    ))}
                </ul>
              </div>
            ))}
          </div>
        </div>
      </section>

      <section className="riserbo" aria-labelledby="riserbo-titolo">
        <div className="riserbo-foto">
          <Foto f={FOTO.archivio} sizes="(max-width: 880px) 100vw, 50vw" />
        </div>
        <div className="riserbo-testo">
          <h2 id="riserbo-titolo">Quello che ci racconti resta chiuso.</h2>
          <p>
            Chi cerca un investigatore spesso vive una situazione delicata: un sospetto in famiglia, un dipendente che non si presenta, un debitore sparito. Per questo ti chiediamo il minimo indispensabile.
          </p>
          <ul className="riserbo-punti">
            <li>
              <Icona n="lucchetto" />
              <span>
                <b>Solo i tuoi dati.</b> Nel modulo non scrivi nomi o recapiti della persona da controllare.
              </span>
            </li>
            <li>
              <Icona n="scudo" />
              <span>
                <b>Solo istituti autorizzati.</b> Con licenza del Prefetto verificata, adatti al tuo caso.
              </span>
            </li>
            <li>
              <Icona n="penna" />
              <span>
                <b>Decidi tu.</b> L’istituto ti spiega cosa si può fare e ti dà un preventivo; l’incarico lo firmi tu, per iscritto.
              </span>
            </li>
          </ul>
        </div>
      </section>

      <section className="sezione" id="verifiche" aria-labelledby="verifiche-titolo">
        <div className="w verifiche-griglia">
          <div className="testa">
            <h2 id="verifiche-titolo">Cinque verifiche prima di firmare.</h2>
            <p>Una prova raccolta male danneggia proprio chi l’ha chiesta. Prima di dare l’incarico, controlla questi punti. Chi promette tabulati o accessi a telefoni propone un reato.</p>
          </div>
          <ul className="controllo">
            {VERIFICHE.map((x) => (
              <li key={x.nome}>
                <span className="casella" aria-hidden="true" />
                <div>
                  <h3>{x.nome}</h3>
                  <p>{x.riga}</p>
                  <Link href={x.href} className="collegamento">
                    Leggi la guida<span className="visually-hidden">: {x.nome}</span>
                  </Link>
                </div>
              </li>
            ))}
          </ul>
        </div>
      </section>

      <section className="citta-banda" id="citta" aria-labelledby="citta-titolo">
        <figure className="citta-foto">
          <Foto f={FOTO.roma} sizes="100vw" />
        </figure>
        <div className="w citta-corpo">
          <div className="testa">
            <h2 id="citta-titolo">In tutta Italia, città per città.</h2>
            <p>La legge è nazionale, ma la licenza la rilascia la Prefettura della provincia. Per ogni città: chi la rilascia e le pagine per ogni tipo di indagine.</p>
          </div>
          <ul className="citta-elenco">
            {PRINCIPALI.map((s) => citta.find((c) => c.slug === s))
              .filter((c): c is NonNullable<typeof c> => Boolean(c))
              .map((c) => (
                <li key={c.url}>
                  <Link href={c.url}>{c.luogo}</Link>
                </li>
              ))}
          </ul>
          <div className="testa-azioni">
            <Link href={`/${C.luoghi.base}`} className="btn btn-linea">
              Tutte le {citta.length} città
            </Link>
            <Link href="/regioni" className="btn btn-linea">
              Le 20 regioni
            </Link>
          </div>
        </div>
      </section>

      <section className="sezione" id="guide" aria-labelledby="guide-titolo">
        <div className="w faq-griglia">
          <div>
            <h2 id="guide-titolo">Prima di chiamare un investigatore.</h2>
            <p className="guide-testo">Le guide si basano su norme, sentenze e fonti ufficiali. Da dove cominciare:</p>
            <ul className="guide-elenco">
              {GUIDE_PRIME.map((s) => guide.find((g) => g.slug === s))
                .filter((g): g is NonNullable<typeof g> => Boolean(g))
                .map((g) => (
                  <li key={g.url}>
                    <Link href={g.url}>{g.titolo.split(/[:?]/)[0]}</Link>
                  </li>
                ))}
            </ul>
            <Link href="/guide" className="guide-tutte">
              Tutte le {guide.length} guide
            </Link>
          </div>
          <div>
            <figure className="guide-foto">
              <Foto f={FOTO.cassazione} sizes="(max-width: 880px) 100vw, 50vw" />
            </figure>
            <div className="faq-lista">
              {FAQ.map((f) => (
                <details key={f.d}>
                  <summary>{f.d}</summary>
                  <p>{f.r}</p>
                </details>
              ))}
            </div>
          </div>
        </div>
      </section>

      <Richiesta />
    </Cornice>
  );
}
