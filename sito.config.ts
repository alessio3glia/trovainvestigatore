// Configurazione di vendiattivita.com. Il resto del codice viene da aprireattivita.com (modello geo-sito).

export type Tema = { nome: string; descrizione: string }
export type Servizio = { slug: string; nome: string; breve: string }
export type Campo = { nome: string; etichetta: string; tipo?: 'text' | 'select' | 'textarea'; opzioni?: string[]; obbligatorio?: boolean; inApertura?: boolean }

export const SITO_CONFIG = {
  nome: 'Trova Investigatore',
  dominio: 'www.trovainvestigatore.com',
  descrizione:
    'Investigatori privati in Italia: cosa possono fare per legge, quanto costano, come verificare la licenza del Prefetto e come usare le prove. Guide per tipo di indagine e città per città, e un contatto con istituti autorizzati.',
  claim: 'L’investigatore giusto, con la licenza giusta',
  sottotitolo:
    'Infedeltà, dipendenti, debitori, microspie: cosa può fare un investigatore, cosa no e quanto costa. Poi, se vuoi, selezioniamo per te gli istituti autorizzati più adatti al tuo caso.',
  inCostruzione: false,
  stile: { font: 'public-sans' as 'archivo' | 'public-sans', inchiostro: '#14202B', accento: '#1E5A73', segnale: '#F2B134', superficie: '#F3F6F7', linea: '#DCE4E7' },
  decoro: 'checklist' as 'rotta' | 'checklist',
  home: {
    fatti: [
      { valore: '1.791', testo: 'titolari di licenza investigativa in Italia nel 2021-2023 (Federpol)' },
      { valore: 'Prefetto', testo: 'rilascia la licenza: senza, l’attività è vietata (art. 134 TULPS)' },
      { valore: '50–90 €', testo: 'l’ora più IVA, la tariffa più comune per agente (BusinessOnline)' },
      { valore: 'Gratis', testo: 'la richiesta: ti mettiamo in contatto, senza impegno' },
    ],
    passi: [
      { titolo: 'Ci dici di cosa hai bisogno', testo: 'Tipo di indagine e città. Solo i tuoi dati, mai quelli di altri.' },
      { titolo: 'Selezioniamo gli istituti', testo: 'Solo con licenza del Prefetto verificata, adatti al tuo caso.' },
      { titolo: 'Ricevi il contatto', testo: 'L’istituto ti spiega cosa si può fare e ti dà un preventivo.' },
      { titolo: 'Decidi tu', testo: 'L’incarico lo firmi con l’istituto, per iscritto.' },
    ],
    prezzi: null as null | { titolo: string; righe: [string, string][]; nota: string },
    checklist: ['Licenza del Prefetto', 'Incarico scritto', 'Preventivo dettagliato', 'Relazione finale', 'Dati cancellati a fine incarico'] as string[],
  },
  autore: { nome: 'Redazione Trova Investigatore', ruolo: 'Guide basate su norme, sentenze e fonti ufficiali' },
  organizzazione: { ragioneSociale: 'AJA Consulting S.r.l.', piva: '17991931001', indirizzo: 'Via Muzio Scevola 119, 00181 Roma', citta: 'Roma', email: 'info@trovainvestigatore.com', telefono: '', whatsapp: '', areaServita: 'IT' },
  crm: { pipeline: 'Investigazioni', fonte: 'Sito trovainvestigatore.com' },
  luoghi: { base: 'citta', nome: 'Città', titoloElenco: 'Investigatori privati, città per città' },
  temi: {
    generale: { nome: 'Per iniziare', descrizione: 'Come scegliere un investigatore, quanto costa, come verificare la licenza.' },
    legge: { nome: 'Legge e privacy', descrizione: 'Cosa può fare un investigatore, cosa no, e come si usano le prove.' },
    famiglia: { nome: 'Famiglia', descrizione: 'Infedeltà, separazione, affidamento dei figli.' },
    lavoro: { nome: 'Aziende e lavoro', descrizione: 'Dipendenti, malattia, permessi, concorrenza sleale.' },
  } as Record<string, Tema>,
  servizi: [] as Servizio[],
  campiModulo: [
    { nome: 'indagine', etichetta: 'Di che indagine hai bisogno', tipo: 'select', opzioni: ['Infedeltà o separazione', 'Affidamento dei figli', 'Controllo di un dipendente', 'Concorrenza sleale', 'Rintraccio di una persona o di un debitore', 'Indagine patrimoniale', 'Bonifica da microspie', 'Indagini difensive', 'Altro'], obbligatorio: true, inApertura: true },
    { nome: 'citta', etichetta: 'Città', obbligatorio: true, inApertura: true },
    { nome: 'chi', etichetta: 'Chi fa la richiesta', tipo: 'select', opzioni: ['Privato', 'Azienda', 'Avvocato'], obbligatorio: false },
    { nome: 'quando', etichetta: 'Quando ti serve', tipo: 'select', opzioni: ['Subito', 'Entro un mese', 'Sto solo valutando'], obbligatorio: false },
    { nome: 'note', etichetta: 'Descrivi la situazione in breve (senza dati della persona da controllare)', tipo: 'textarea', obbligatorio: false },
  ] as Campo[],
  testoModulo: 'Dicci di che indagine hai bisogno e in che città: ti mettiamo in contatto con istituti autorizzati dal Prefetto. Inserisci solo i tuoi dati.',
}

export const URL_SITO = `https://${SITO_CONFIG.dominio}`
