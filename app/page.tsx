import Link from "next/link";
import Cornice, { Richiesta } from "@/components/Cornice";
import Icona from "@/components/Icona";
import Lente3D from "@/components/Lente3D";
import { FOTO, src, srcSet, type Foto } from "@/lib/foto";
import { SITO_CONFIG as C } from "@/sito.config";
import { ld, tutti } from "@/lib/contenuti";

export const metadata = { alternates: { canonical: "/" } };
export const revalidate = 3600;

const VERIFICHE: { nome: string; riga: string; ico: string; href: string; foto: Foto }[] = [
  { nome: "Licenza del Prefetto", riga: "Senza, l’attività è vietata (art. 134 TULPS). Chiedi numero, data e Prefettura.", ico: "scudo", href: "/guide/licenza-investigatore-privato", foto: FOTO.prefettura },
  { nome: "Cosa è lecito", riga: "Osservare e documentare in luoghi pubblici sì; intercettazioni e accessi ai telefoni no.", ico: "lente", href: "/guide/cosa-puo-fare-un-investigatore-privato", foto: FOTO.sera },
  { nome: "Incarico scritto", riga: "Con lo scopo, i fatti e un termine, come chiedono le regole del Garante.", ico: "documento", href: "/guide/incarico-all-investigatore-e-privacy", foto: FOTO.lente },
  { nome: "Preventivo", riga: "Di solito 50–90 € l’ora più IVA per agente: ore, agenti, spese, relazione.", ico: "euro", href: "/guide/quanto-costa-un-investigatore-privato", foto: FOTO.portici },
  { nome: "Prove utilizzabili", riga: "La relazione è una prova che il giudice valuta con le altre (Cass. 4038/2024).", ico: "timbro", href: "/guide/relazione-investigativa-come-prova", foto: FOTO.cassazione },
];

const PRINCIPALI = ["roma", "milano", "napoli", "torino", "palermo", "genova", "bologna", "firenze", "bari", "catania", "venezia", "verona", "padova", "brescia", "trieste", "cagliari"];

// Tre indagini in grande, con la foto: i dati vengono dalle loro pagine.
const IN_GRANDE: { slug: string; foto: Foto }[] = [
  { slug: "investigatore-per-infedelta-coniugale", foto: FOTO.notturno },
  { slug: "investigatore-per-rintraccio-persone-e-debitori", foto: FOTO.vicolo },
  { slug: "investigatore-per-indagini-patrimoniali", foto: FOTO.fascicolo },
];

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
  const grandi = IN_GRANDE.map((g) => ({ ...g, x: indagini.find((x) => x.slug === g.slug) })).filter((g): g is typeof g & { x: NonNullable<typeof g.x> } => Boolean(g.x));
  const nomiCitta = [...PRINCIPALI.map((s) => citta.find((c) => c.slug === s)?.luogo), ...citta.filter((c) => !PRINCIPALI.includes(c.slug)).map((c) => c.luogo)].filter((n): n is string => Boolean(n)).slice(0, 48);
  const faqLd = ld({ "@context": "https://schema.org", "@type": "FAQPage", mainEntity: FAQ.map((f) => ({ "@type": "Question", name: f.d, acceptedAnswer: { "@type": "Answer", text: f.r } })) });
  return (
    <Cornice modulo={false}>
      <div dangerouslySetInnerHTML={{ __html: faqLd }} />
      <section className="ap-apertura">
        <img className="apertura-foto" data-parallax="0.1" src={src(FOTO.palazzo)} srcSet={srcSet(FOTO.palazzo)} sizes="100vw" alt="" fetchPriority="high" style={{ objectPosition: FOTO.palazzo.pos }} />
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
          <div className="ap-visivo" data-tilt="6">
          <Lente3D size={170} />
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
        </div>
      </section>

      {grandi.length === 3 && (
        <section className="indagini-grandi" aria-labelledby="grandi-titolo">
          <div className="w">
            <div className="testa testa-split">
              <div>
                <span className="occhiello">Le indagini più richieste</span>
                <h2 id="grandi-titolo">Cosa documenta, e con quali limiti.</h2>
              </div>
              <p>Dalle schede di ogni indagine: cosa può documentare l’investigatore, con quali fonti e dove si ferma la legge.</p>
            </div>
            <div className="grandi-griglia">
              {grandi.map(({ x, foto }, i) => (
                <Link href={x.url} className="indagine-tile rv" data-tilt="7" key={x.url} style={{ ["--d" as string]: i }}>
                  <img src={src(foto)} srcSet={srcSet(foto)} sizes="(max-width: 900px) 100vw, 480px" alt={foto.alt} loading="lazy" style={{ objectPosition: foto.pos }} />
                  <span className="tile-testo">
                    <span className="ico"><Icona n={x.icona ?? "lente"} /></span>
                    <h3>{x.breve}</h3>
                    <dl>
                      {x.dati.slice(0, 2).map(([k, v]) => (
                        <div key={k}><dt>{k}</dt><dd>{v}</dd></div>
                      ))}
                    </dl>
                  </span>
                </Link>
              ))}
            </div>
          </div>
        </section>
      )}

      {nomiCitta.length > 8 && (
        <section className="nastro" aria-label="Alcune delle città con le nostre pagine">
          <div className="nastro-scorre">
            {[0, 1].map((k) => (
              <ul key={k} aria-hidden={k === 1 ? true : undefined}>
                {nomiCitta.map((n) => (
                  <li key={n}>
                    <Icona n="pin" size={16} /> {n}
                  </li>
                ))}
              </ul>
            ))}
          </div>
        </section>
      )}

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
          <div className="verifiche-griglia">
            {VERIFICHE.map((x, i) => (
              <Link href={x.href} className={`ademp verifica-foto rv${i === 0 ? " principale" : ""}`} key={x.nome} style={{ ["--d" as string]: i % 4 }}>
                <span className="carta-img">
                  <img src={src(x.foto)} srcSet={srcSet(x.foto)} sizes={i === 0 ? "(max-width: 900px) 100vw, 420px" : "(max-width: 600px) 100vw, 400px"} alt={i === 0 ? "" : x.foto.alt} loading="lazy" style={{ objectPosition: x.foto.pos }} />
                  <span className="ico"><Icona n={x.ico} /></span>
                </span>
                <span className="carta-corpo">
                  <span className="ademp-num">{String(i + 1).padStart(2, "0")}</span>
                  <h3>{x.nome}</h3>
                  <p>{x.riga}</p>
                </span>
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
