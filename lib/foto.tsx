// Fotografie del sito, scaricate da Wikimedia Commons e servite da public/foto (960 e 1920 px).
// Strade, portici e palazzi italiani: luoghi qualsiasi, non indagini o casi nostri.
// Ogni foto usata è accreditata nel piè di pagina, come chiede la licenza.
export type Foto = { id: string; alt: string; autore: string; licenza: string; pagina: string; pos?: string }

export const FOTO = {
  portici: {
    id: 'portici',
    alt: 'Il pavimento di un portico di Bologna, con la luce che entra a strisce tra le colonne',
    autore: 'Ввласенко',
    licenza: 'CC BY-SA 3.0',
    pagina: 'https://commons.wikimedia.org/wiki/File:Bologna_Arcades._Italy.jpg',
    pos: '50% 100%',
  },
  notturno: {
    id: 'notturno',
    alt: 'Un lungo portico di Bologna di notte, vuoto, illuminato dalle lanterne',
    autore: 'FrancescoLama',
    licenza: 'CC BY-SA 4.0',
    pagina: 'https://commons.wikimedia.org/wiki/File:Bologna_Portici_di_Piazza_Maggiore_di_notte.jpg',
    pos: '50% 50%',
  },
  vicolo: {
    id: 'vicolo',
    alt: 'Una strada stretta di Napoli tra palazzi alti, con i fili tesi tra i balconi',
    autore: 'Steven Chiefa',
    licenza: 'pubblico dominio',
    pagina: 'https://commons.wikimedia.org/wiki/File:Vicolo_Napoli.JPG',
    pos: '50% 40%',
  },
  palazzo: {
    id: 'palazzo',
    alt: 'Un palazzo di Bologna con i portici al piano terra',
    autore: 'FrancescoLama',
    licenza: 'CC BY-SA 4.0',
    pagina: 'https://commons.wikimedia.org/wiki/File:Bologna_Portici_di_Via_dei_Mille.jpg',
    pos: '60% 55%',
  },
  prefettura: {
    id: 'prefettura',
    alt: 'Il Palazzo della Prefettura di Napoli in piazza del Plebiscito, illuminato la sera',
    autore: 'Bernard Gagnon',
    licenza: 'CC BY 4.0',
    pagina: 'https://commons.wikimedia.org/wiki/File:Palazzo_della_Prefettura_(Naples).jpg',
    pos: '55% 55%',
  },
  sera: {
    id: 'sera',
    alt: 'Portici di Bologna la sera, con le vetrine accese e una bicicletta appoggiata',
    autore: 'FrancescoLama',
    licenza: 'CC BY-SA 4.0',
    pagina: 'https://commons.wikimedia.org/wiki/File:Bologna_Portici_di_notte.jpg',
    pos: '45% 55%',
  },
  lente: {
    id: 'lente',
    alt: 'Una lente d’ingrandimento e una penna su un libro aperto, accanto a un piccolo mappamondo',
    autore: 'João Silas',
    licenza: 'pubblico dominio',
    pagina: 'https://commons.wikimedia.org/wiki/File:Magnfying_glass_book_globe.jpg',
    pos: '40% 65%',
  },
  fascicolo: {
    id: 'fascicolo',
    alt: 'Fogli di un contratto sparsi sul tavolo, con una stilografica',
    autore: 'Blogtrepreneur',
    licenza: 'CC BY 2.0',
    pagina: 'https://commons.wikimedia.org/wiki/File:Legal_Contract_%26_Signature_-_Warm_Tones.jpg',
    pos: '50% 50%',
  },
  cassazione: {
    id: 'cassazione',
    alt: 'Il Palazzo di Giustizia di Roma, sede della Corte di Cassazione, visto dal ponte Umberto I',
    autore: 'Dietmar Rabich',
    licenza: 'CC BY-SA 4.0',
    pagina: 'https://commons.wikimedia.org/wiki/File:Rome_(IT),_Corte_Suprema_di_Cassazione_--_2013_--_3787.jpg',
    pos: '50% 45%',
  },
} satisfies Record<string, Foto>

export const src = (f: Foto) => `/foto/${f.id}-960.jpg`
export const srcSet = (f: Foto) => `/foto/${f.id}-960.jpg 960w, /foto/${f.id}-1920.jpg 1920w`

// La stessa foto come HTML, per le intestazioni scritte come testo (lib/html.ts).
export const fotoHtml = (f: Foto) =>
  `<img class="testa-foto" src="${src(f)}" srcset="${srcSet(f)}" sizes="100vw" alt="" fetchpriority="high" style="object-position:${f.pos}">`
export const conFoto = (html: string, f: Foto) => html.replace('<div class="testa-pagina-pannello">', `<div class="testa-pagina-pannello con-foto">${fotoHtml(f)}`)

export function Crediti() {
  return (
    <p className="crediti">
      Foto da Wikimedia Commons:{' '}
      {Object.values(FOTO).map((f, i) => (
        <span key={f.id}>
          {i > 0 && ', '}
          <a href={f.pagina} rel="nofollow noopener" target="_blank">
            {f.autore}
          </a>{' '}
          ({f.licenza})
        </span>
      ))}
      .
    </p>
  )
}
