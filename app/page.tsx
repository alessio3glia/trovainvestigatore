import Link from "next/link";
import Cornice, { Richiesta } from "@/components/Cornice";
import Icona from "@/components/Icona";
import { SITO_CONFIG as C } from "@/sito.config";
import { ld, tutti } from "@/lib/contenuti";

export const metadata = { alternates: { canonical: "/" } };
export const revalidate = 3600;

const VERIFICHE: { nome: string; riga: string; ico: string; href: string }[] = [
  { nome: "Licenza del Prefetto", riga: "Senza, l’attività è vietata (art. 134 TULPS). Chiedi numero, data e Prefettura.", ico: "scudo", href: "/guide/licenza-investigatore-privato" },
  { nome: "Cosa è lecito", riga: "Osservare e documentare in luoghi pubblici sì; intercettazioni e accessi ai telefoni no.", ico: "lente", href: "/guide/cosa-puo-fare-un-investigatore-privato" },
  { nome: "Incarico scritto", riga: "Con lo scopo, i fatti e un termine, come chiedono le regole del Garante.", ico: "documento", href: "/guide/incarico-all-investigatore-e-privacy" },
  { nome: "Preventivo", riga: "Di solito 50–90 € l’ora più IVA per agente: ore, agenti, spese, relazione.", ico: "euro", href: "/guide/quanto-costa-un-investigatore-privato" },
  { nome: "Prove utilizzabili", riga: "La relazione è una prova che il giudice valuta con le altre (Cass. 4038/2024).", ico: "timbro", href: "/guide/relazione-investigativa-come-prova" },
];

const PRINCIPALI = ["roma", "milano", "napoli", "torino", "palermo", "genova", "bologna", "firenze", "bari", "catania", "venezia", "verona", "padova", "brescia", "trieste", "cagliari"];

const FAQ = [
  { d: "Chi può fare l’investigatore privato?", r: "Solo chi ha la licenza del Prefetto per le investigazioni private (art. 134 del TULPS). È personale e copre le attività indicate." },
  { d: "Quanto costa un investigatore privato?", r: "Le tariffe sono libere: la fascia più comune è 50–90 euro l’ora più IVA per agente nei servizi diurni, 500–1.200 euro al giorno, più spese (BusinessOnline, 2025)." },
  { d: "Le prove dell’investigatore valgono in tribunale?", r: "Nel processo civile la relazione è una prova atipica che il giudice valuta con le altre; le foto valgono come riproduzioni meccaniche (Cassazione 4038/2024)." },
  { d: "Un investigatore può controllare il telefono di qualcuno?", r: "No: intercettazioni, accessi a telefoni, email o profili altrui sono vietati e possono costituire reato." },
];

export default function Home() {
  const indagini = tutti("attivita");
  const citta = tutti("luogo");
  const guide = tutti("guida");
  const faqLd = ld({ "@context": "https://schema.org", "@type": "FAQPage", mainEntity: FAQ.map((f) => ({ "@type": "Question", name: f.d, acceptedAnswer: { "@type": "Answer", text: f.r } })) });
  return (
    <Cornice modulo={false}>
      <div dangerouslySetInnerHTML={{ __html: faqLd }} />
      <section className="ap-apertura">
        <div className="w ap-griglia">
          <div className="ap-testo">
            <span className="occhiello">Solo istituti con licenza del Prefetto</span>
            <h1>
              L’investigatore giusto,
              <br />
              <span className="verde">con la licenza giusta.</span>
            </h1>
            <p className="sotto">{C.sottotitolo}</p>
            <div className="azioni">
              <a href="#preventivo" className="btn btn-pieno">
                Trova un investigatore <Icona n="freccia" size={18} />
              </a>
              <Link href="/indagini" className="btn btn-contorno">
                Tipi di indagine
              </Link>
            </div>
            <ul className="ap-fiducia">
              <li>
                <Icona n="documento" size={18} /> Norme e sentenze citate
              </li>
              <li>
                <Icona n="scudo" size={18} /> Nel modulo solo i tuoi dati
              </li>
            </ul>
          </div>
          <div className="checklist" aria-label="Prima di dare l’incarico">
            <div className="checklist-testa">
              <b>Prima di dare l’incarico</b>
              <span>{VERIFICHE.length} verifiche</span>
            </div>
            <ol className="passi-lista">
              {VERIFICHE.map((x, i) => (
                <li key={x.nome}>
                  <Link href={x.href}>
                    <span className="num">{i + 1}</span>
                    <span className="nome">{x.nome}</span>
                  </Link>
                </li>
              ))}
            </ol>
            <p className="checklist-nota">
              <Icona n="lampo" size={15} />
              <span>
                Chi promette tabulati o accessi a telefoni propone un reato: <Link href="/guide/cosa-puo-fare-un-investigatore-privato">i limiti</Link>.
              </span>
            </p>
          </div>
        </div>
      </section>

      <section className="sezione" id="indagini">
        <div className="w">
          <div className="testa testa-split">
            <div>
              <span className="occhiello">Per tipo di indagine</span>
              <h2>Di cosa hai bisogno?</h2>
            </div>
            <p>Per ogni indagine: cosa può fare l’investigatore, cosa no, come si usano le prove e quanto costa.</p>
          </div>
          <div className="ademp-griglia">
            {indagini.map((x, i) => (
              <Link href={x.url} className="ademp rv" key={x.url} style={{ ["--d" as string]: i % 4 }}>
                <span className="ademp-testa">
                  <span className="ico"><Icona n={x.icona ?? "lente"} /></span>
                </span>
                <h3>{x.breve}</h3>
                <p>{x.dati[0]?.[1]}</p>
              </Link>
            ))}
          </div>
        </div>
      </section>

      <section className="sezione sezione-cielo" id="verifiche">
        <div className="w">
          <div className="testa testa-split">
            <div>
              <span className="occhiello">Come scegliere</span>
              <h2>Cinque verifiche prima di firmare.</h2>
            </div>
            <p>Una prova raccolta male danneggia proprio chi l’ha chiesta. Ecco cosa controllare.</p>
          </div>
          <div className="ademp-griglia">
            {VERIFICHE.map((x, i) => (
              <Link href={x.href} className="ademp rv" key={x.nome} style={{ ["--d" as string]: i % 4 }}>
                <span className="ademp-testa">
                  <span className="ico"><Icona n={x.ico} /></span>
                  <span className="ademp-num">{String(i + 1).padStart(2, "0")}</span>
                </span>
                <h3>{x.nome}</h3>
                <p>{x.riga}</p>
              </Link>
            ))}
          </div>
        </div>
      </section>

      <section className="sezione" id="citta">
        <div className="w">
          <div className="testa testa-split">
            <div>
              <span className="occhiello">Città per città</span>
              <h2>Investigatori nella tua città.</h2>
            </div>
            <p>Chi rilascia la licenza nella tua provincia e le pagine per ogni tipo di indagine.</p>
          </div>
          <div className="attivita-chip">
            {PRINCIPALI.map((s) => citta.find((c) => c.slug === s))
              .filter((c): c is NonNullable<typeof c> => Boolean(c))
              .map((c) => (
                <Link href={c.url} key={c.url}>{c.luogo}</Link>
              ))}
            <Link href={`/${C.luoghi.base}`} className="chip-tutte">
              Tutte le {citta.length} città
            </Link>
            <Link href="/regioni" className="chip-tutte">
              Le 20 regioni
            </Link>
          </div>
        </div>
      </section>

      <section className="sezione sezione-cielo" id="guide">
        <div className="w faq-griglia">
          <div className="testa">
            <span className="occhiello">Domande frequenti</span>
            <h2>Prima di chiamare un investigatore.</h2>
            <p>
              Le guide complete: {guide.map((g, i) => (
                <span key={g.url}>{i ? ", " : ""}<Link href={g.url}>{g.breve}</Link></span>
              ))}.
            </p>
          </div>
          <div className="faq-lista">
            {FAQ.map((f) => (
              <details key={f.d}>
                <summary>{f.d}</summary>
                <p>{f.r}</p>
              </details>
            ))}
          </div>
        </div>
      </section>

      <Richiesta />
    </Cornice>
  );
}
