// Fotografie della home e delle pagine del menu: tutte da Wikimedia Commons, con licenza libera.
// Ogni foto usata va accreditata nel piè di pagina (components/Cornice.tsx legge CREDITI da qui).
export type Foto = {
  id: string
  base: string // cartella su upload.wikimedia.org (es. b/b8)
  file: string // nome del file, già codificato per l'URL
  w: number
  h: number
  alt: string
  autore: string
  licenza: string
  pagina: string
  posizione?: string // object-position
}

export const FOTO = {
  notte: {
    id: 'notte',
    base: 'b/b8',
    file: 'Night_Rain_mode.jpg',
    w: 3456,
    h: 4608,
    alt: 'Gocce di pioggia sul finestrino di un’auto ferma di notte, con lo specchietto e le luci della città sfocate',
    autore: 'Nadinviki',
    licenza: 'CC BY-SA 4.0',
    pagina: 'https://commons.wikimedia.org/wiki/File:Night_Rain_mode.jpg',
    posizione: '55% 55%',
  },
  archivio: {
    id: 'archivio',
    base: 'a/aa',
    file: 'Archivio_di_stato_di_pescia_%28sezione_di_pt%29%2C_interno%2C_scaffali_con_faldoni_01.jpg',
    w: 5214,
    h: 3648,
    alt: 'Faldoni d’archivio chiusi dietro grate di ferro, nella sezione di Pescia dell’Archivio di Stato di Pistoia',
    autore: 'Sailko',
    licenza: 'CC BY-SA 4.0',
    pagina: 'https://commons.wikimedia.org/wiki/File:Archivio_di_stato_di_pescia_(sezione_di_pt),_interno,_scaffali_con_faldoni_01.jpg',
    posizione: '50% 40%',
  },
  archivio2: {
    id: 'archivio2',
    base: '9/96',
    file: 'Archivio_di_stato_di_pescia_%28sezione_di_pt%29%2C_interno%2C_scaffali_con_faldoni_02.jpg',
    w: 3552,
    h: 5296,
    alt: 'Scaffali con faldoni d’archivio protetti da grate, nell’Archivio di Stato di Pescia',
    autore: 'Sailko',
    licenza: 'CC BY-SA 4.0',
    pagina: 'https://commons.wikimedia.org/wiki/File:Archivio_di_stato_di_pescia_(sezione_di_pt),_interno,_scaffali_con_faldoni_02.jpg',
    posizione: '50% 45%',
  },
  cassazione: {
    id: 'cassazione',
    base: '3/33',
    file: 'Palazzo_di_Giustizia_a_Roma_102_2049.jpg',
    w: 2400,
    h: 1600,
    alt: 'Il Palazzo di Giustizia di Roma, sede della Corte di Cassazione, visto da ponte Umberto I',
    autore: 'Zavijavah',
    licenza: 'CC BY-SA 3.0',
    pagina: 'https://commons.wikimedia.org/wiki/File:Palazzo_di_Giustizia_a_Roma_102_2049.jpg',
    posizione: '50% 55%',
  },
  roma: {
    id: 'roma',
    base: '7/77',
    file: 'Palazzo_di_Giustizia_from_Gianicolo_Hill_%281%29.jpg',
    w: 4682,
    h: 2687,
    alt: 'I tetti di Roma visti dal Gianicolo, con il Palazzo di Giustizia',
    autore: 'Tournasol7',
    licenza: 'CC BY-SA 4.0',
    pagina: 'https://commons.wikimedia.org/wiki/File:Palazzo_di_Giustizia_from_Gianicolo_Hill_(1).jpg',
    posizione: '50% 50%',
  },
} satisfies Record<string, Foto>

const LARGHEZZE = [960, 1280, 1920]

export function srcFoto(f: Foto, w = 1280) {
  return `https://upload.wikimedia.org/wikipedia/commons/thumb/${f.base}/${f.file}/${w}px-${f.file}`
}
export function srcsetFoto(f: Foto) {
  return LARGHEZZE.filter((w) => w < f.w).map((w) => `${srcFoto(f, w)} ${w}w`).join(', ')
}

// Versione HTML (per le pagine composte come stringa in lib/html.ts).
export function imgFoto(f: Foto, opts: { sizes?: string; prima?: boolean; classe?: string } = {}) {
  const e = (s: string) => s.replace(/&/g, '&amp;').replace(/"/g, '&quot;')
  return `<img class="${opts.classe ?? 'foto'}" src="${srcFoto(f)}" srcset="${srcsetFoto(f)}" sizes="${opts.sizes ?? '100vw'}" width="${f.w}" height="${f.h}" alt="${e(f.alt)}"${opts.prima ? ' fetchpriority="high"' : ' loading="lazy"'} decoding="async"${f.posizione ? ` style="object-position:${f.posizione}"` : ''}>`
}

export const CREDITI: Foto[] = Object.values(FOTO)
