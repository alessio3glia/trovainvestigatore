# Pagine città (/citta/<città>) e foglie indagine × città (/indagini/<indagine>/<città>).
# Dati locali: Prefettura competente per la licenza (art. 134 TULPS), regione, numeri Federpol dove pubblicati.
# Uso: python3 gen/citta.py
import glob, os, re, yaml, hashlib
from comune import scrivi, fonti, APRIRE

QUI = os.path.dirname(os.path.abspath(__file__))
SCHEDE = os.path.join(QUI, '..', 'content', 'attivita')

FEDERPOL_REG = {'Lombardia': 309, 'Lazio': 283, 'Campania': 156, 'Emilia-Romagna': 144, 'Toscana': 141, 'Veneto': 140, 'Sicilia': 100, 'Valle d’Aosta': 6}
FEDERPOL_CITTA = {'roma': 'Roma è la prima città italiana per numero di istituti investigativi: 234 secondo l’Osservatorio Federpol 2021-2023.',
                  'milano': 'Milano è la seconda città italiana per numero di istituti investigativi: 164 secondo l’Osservatorio Federpol 2021-2023.',
                  'biella': 'Secondo l’Osservatorio Federpol 2021-2023, in provincia di Biella risultava una sola sede operativa: conviene considerare anche istituti delle province vicine.',
                  'nuoro': 'Secondo l’Osservatorio Federpol 2021-2023, a Nuoro risultava una sola sede operativa: conviene considerare anche istituti delle province vicine.',
                  'enna': 'Secondo l’Osservatorio Federpol 2021-2023, a Enna risultava una sola sede operativa: conviene considerare anche istituti delle province vicine.'}
UFFICIO = {'aosta': 'la Presidenza della Regione Valle d’Aosta, che in regione svolge le funzioni prefettizie',
           'trento': 'il Commissariato del Governo per la Provincia di Trento', 'bolzano': 'il Commissariato del Governo per la Provincia di Bolzano',
           'andria': 'la Prefettura di Barletta-Andria-Trani', 'barletta': 'la Prefettura di Barletta-Andria-Trani', 'trani': 'la Prefettura di Barletta-Andria-Trani',
           'carbonia': 'la Prefettura competente per il territorio', 'forli': 'la Prefettura di Forlì-Cesena', 'pesaro': 'la Prefettura di Pesaro e Urbino',
           'massa': 'la Prefettura di Massa-Carrara', 'verbania': 'la Prefettura del Verbano-Cusio-Ossola', 'monza': 'la Prefettura di Monza e della Brianza',
           'la-spezia': 'la Prefettura della Spezia', 'l-aquila': 'la Prefettura dell’Aquila'}

def leggi(p):
    s = open(p).read()
    _, fm, corpo = re.split(r'^---\s*$', s, maxsplit=2, flags=re.M)
    return yaml.safe_load(fm), corpo

def art(n):
    if n == 'L’Aquila': return 'all’Aquila'
    if n == 'La Spezia': return 'alla Spezia'
    return ('ad ' if n[0] in 'AEIOU' else 'a ') + n

def di(n):
    if n == 'L’Aquila': return 'dell’Aquila'
    if n == 'La Spezia': return 'della Spezia'
    return 'di ' + n

def sezioni(corpo):
    return re.findall(r'^## ([^\n]+)\n\n(.*?)(?=^## |\Z)', corpo, re.S | re.M)

def citta(cs):
    m, _ = leggi(os.path.join(APRIRE, 'luoghi', cs + '.md'))
    n = m['luogo']
    reg = re.search(r'\((.+)\)', m['dati']['Comune']).group(1)
    uff = UFFICIO.get(cs, f'la Prefettura {di(n)}')
    return dict(slug=cs, nome=n, A=art(n), D=di(n), regione=reg, ufficio=uff)

ELENCHI = {
    'ancona': (5, 'aggiornato al 23 gennaio 2025', 'https://prefettura.interno.gov.it/sites/default/files/2025-01/elenco-istituti-investigazioni-privata-autorizzati-23.01.2025_0.pdf'),
    'firenze': (28, 'aggiornato al 12 gennaio 2026', 'https://prefettura.interno.gov.it/sites/default/files/0/2026-01/elenco-istituti-investigazioni-al-12.1.2026.pdf'),
    'lodi': (2, 'pubblicato nel giugno 2024', 'https://prefettura.interno.gov.it/sites/default/files/91/2024-06/istituti_di_investigazione_e_informazioni_commerciali.pdf'),
    'milano': (161, 'aggiornato al 24 novembre 2026', 'https://prefettura.interno.gov.it/sites/default/files/5/2026-11/elenco_istituti_di_investigazioni_e_informazioni-commerciali-milano_al_24-novembre-2026.pdf'),
    'padova': (39, 'aggiornato al 16 settembre 2024', 'https://prefettura.interno.gov.it/sites/default/files/75/2024-09/elenco-istituti-investigazione-privati.pdf'),
    'palermo': (15, 'aggiornato al 16 febbraio 2026', 'https://prefettura.interno.gov.it/sites/default/files/61/2026-02/elenco-istituti-investigazione-privata.pdf'),
    'parma': (12, 'pubblicato nel giugno 2024', 'https://prefettura.interno.gov.it/sites/default/files/66/2024-06/investigazioni.pdf'),
    'pavia': (8, 'pubblicato nell’aprile 2026', 'https://prefettura.interno.gov.it/sites/default/files/60/2026-04/elenco-istituti-investigazione-pavia.pdf'),
    'pescara': (18, 'pubblicato nell’ottobre 2025', 'https://prefettura.interno.gov.it/sites/default/files/63/2025-10/elenco-istituti-investigazione.pdf'),
    'reggio-calabria': (7, 'pubblicato nell’ottobre 2025', 'https://prefettura.interno.gov.it/sites/default/files/81/2025-10/elenco-istituti-di-investigazione-privata-e-o-informazioni-commerciali.pdf'),
    'udine': (10, 'aggiornato al 15 giugno 2026', 'https://prefettura.interno.gov.it/sites/default/files/13/2026-06/elenco-istituti-di-investigazione-provincia-udine-aggiornato-al-15-giugno-2026.pdf'),
}

def dato_locale(c):
    righe = []
    if c['slug'] in ELENCHI:
        n, d, u = ELENCHI[c['slug']]
        righe.append(f'Nell’[elenco ufficiale della Prefettura]({u}) ({d}) gli istituti autorizzati con sede nella provincia sono {n}' + (', comprese le società di informazioni commerciali' if c['slug'] in ('milano', 'lodi', 'udine', 'reggio-calabria', 'pescara') else '') + '.')
    if c['slug'] in FEDERPOL_CITTA: righe.append(FEDERPOL_CITTA[c['slug']])
    if c['regione'] in FEDERPOL_REG:
        righe.append(f'In {c["regione"]} l’Osservatorio Federpol contava {FEDERPOL_REG[c["regione"]]} titolari di licenza investigativa nel triennio 2021-2023.')
    return ' '.join(righe)

def foglia(c, sm, sc):
    A, D, N = c['A'], c['D'], c['nome']
    sale = [0]
    def v(*x):
        sale[0] += 1
        return x[int(hashlib.md5(f'{sm["slug"]}{c["slug"]}{sale[0]}'.encode()).hexdigest(), 16) % len(x)]
    nome = sm['breve']
    secs = sezioni(sc)
    primo = secs[0] if secs else None
    secondo = secs[1] if len(secs) > 1 else None
    corpo = [f'# {nome} {A}: investigatore privato',
             f'**{A[0].upper() + A[1:]}, come in tutta Italia, un’indagine per {nome.lower()} la può svolgere solo un istituto con licenza rilasciata dal Prefetto (art. 134 TULPS): per le sedi {D} la licenza la rilascia {c["ufficio"]}. Ecco cosa può fare l’investigatore, cosa no e come verificare chi scegli.**',
             f'Il quadro completo è nella scheda [{nome.lower()}](/indagini/{sm["slug"]}); le informazioni sugli investigatori {A} sono nella [pagina della città](/citta/{c["slug"]}).']
    if primo:
        corpo += [f'## {primo[0]}', primo[1].strip()]
    corpo += [v(f'## Come verificare la licenza {A}', f'## La licenza degli investigatori {D}', '## Prima di firmare l’incarico'),
              v(f'Chiedi all’istituto numero e data della licenza e verifica che sia stata rilasciata da {c["ufficio"]} o da un’altra Prefettura, e che copra le indagini per {nome.lower()}.',
                f'La licenza è personale e la rilascia il Prefetto: per un istituto con sede {A} è {c["ufficio"]}. Chiedine gli estremi prima di firmare.',
                f'Un istituto serio indica subito gli estremi della licenza. Per le sedi {D} è competente {c["ufficio"]}; molte Prefetture pubblicano l’elenco degli istituti autorizzati.')]
    loc = dato_locale(c)
    if loc:
        corpo += [v(f'## Quanti investigatori ci sono {A}', '## I numeri del settore', f'## Investigatori in {c["regione"]}'), loc]
    corpo += [v('## Quanto costa', '## I costi', f'## Le tariffe {A}'),
              v('Le tariffe sono libere; la fascia più comune è 50–90 euro l’ora più IVA per agente nei servizi diurni (BusinessOnline, 2025). Dettagli in [quanto costa un investigatore](/guide/quanto-costa-un-investigatore-privato).',
                'Di solito 50–90 € l’ora più IVA per agente, 500–1.200 € al giorno, più spese: [le tariffe](/guide/quanto-costa-un-investigatore-privato).',
                'Chiedi un preventivo scritto: ore, agenti, spese e relazione finale. I riferimenti di mercato sono in [quanto costa](/guide/quanto-costa-un-investigatore-privato).'),
              v(f'## Cerchi un investigatore {A}?', '## Ti mettiamo in contatto', '## Come ti aiutiamo'),
              v(f'Compila il modulo con i tuoi dati e il tipo di indagine: selezioniamo per te istituti autorizzati adatti al caso, anche {A}. Non inserire dati della persona da controllare.',
                'Indicaci città e tipo di indagine: ti mettiamo in contatto con istituti con licenza del Prefetto verificata. Noi non svolgiamo indagini.',
                f'Con il modulo qui sotto ci dici di cosa hai bisogno {A}; ti ricontatta un istituto autorizzato con un preventivo. Solo i tuoi dati, mai quelli di altri.')]
    dati = {'Indagine': nome, 'Città': f'{N} ({c["regione"]})', 'Licenza': f'rilasciata dal Prefetto; per le sedi {D}: {c["ufficio"]}', 'Tariffa più comune': '50–90 € l’ora + IVA per agente'}
    faq = [{'d': f'Chi rilascia la licenza agli investigatori {D}?', 'r': f'Per gli istituti con sede {A} è {c["ufficio"]}, secondo l’art. 134 del TULPS.'},
           {'d': f'Quanto costa un investigatore per {nome.lower()} {A}?', 'r': 'Le tariffe sono libere: la fascia più comune è 50–90 euro l’ora più IVA per agente, con giornate da 500 a 1.200 euro (BusinessOnline, 2025).'}]
    meta = dict(titolo=f'{nome} {A}: investigatore privato, licenza e costi', descrizione=f'Investigatore privato per {nome.lower()} {A}: cosa può fare per legge, come verificare la licenza ({c["ufficio"].replace("la ", "", 1).replace("il ", "", 1)}) e quanto costa.',
                madre=sm['slug'], citta=[c['slug']], luogo=N, breve=N, tema=sm['tema'], dati=dati, faq=faq, fonti=fonti('tulps134', 'prezzi') + sm['fonti'][:2])
    scrivi('foglie', f'{sm["slug"]}--{c["slug"]}', meta, '\n\n'.join(corpo))

def hub(c, schede):
    A, D, N = c['A'], c['D'], c['nome']
    loc = dato_locale(c)
    sale = [0]
    def v(*x):
        sale[0] += 1
        return x[int(hashlib.md5(f'hub{c["slug"]}{sale[0]}'.encode()).hexdigest(), 16) % len(x)]
    corpo = [f'# Investigatore privato {A}',
             f'**Per lavorare {A} un investigatore privato deve avere la licenza del Prefetto (art. 134 TULPS): per gli istituti con sede {D} la rilascia {c["ufficio"]}.**' + (f' {loc}' if loc else ''),
             f'Le altre città e le Prefetture della regione sono nella pagina [investigatori {c["regione"]}](/regioni/{re.sub(r"[^a-z]+", "-", c["regione"].lower().replace("’", "-")).strip("-")}).',
             f'## Per tipo di indagine {A}', '\n'.join(f'- [{b}](/indagini/{s}/{c["slug"]})' for s, b in schede),
             v('## Come scegliere', f'## Scegliere un investigatore {A}', '## Le verifiche da fare'),
             v('[Licenza](/guide/licenza-investigatore-privato), [incarico scritto](/guide/incarico-all-investigatore-e-privacy) e [preventivo](/guide/quanto-costa-un-investigatore-privato): le tre verifiche prima di firmare.',
               f'Prima di scegliere un istituto {D} controlla la [licenza](/guide/licenza-investigatore-privato) e chiedi un [incarico scritto](/guide/incarico-all-investigatore-e-privacy).',
               'Cosa è lecito e cosa no è in [cosa può fare un investigatore](/guide/cosa-puo-fare-un-investigatore-privato); i prezzi di mercato in [quanto costa](/guide/quanto-costa-un-investigatore-privato).'),
             v('## Ti mettiamo in contatto', f'## Un investigatore {A}, senza cercarlo da solo', '## Come funziona il servizio'),
             v(f'Noi non svolgiamo indagini: selezioniamo per te istituti autorizzati, anche {A}, e ti mettiamo in contatto. Nel modulo inserisci solo i tuoi dati.',
               f'Ci dici città e tipo di indagine, noi individuiamo istituti con licenza verificata che operano {A} e dintorni.',
               'Il contatto è gratuito e senza impegno: l’incarico, se decidi, lo firmi direttamente con l’istituto.')]
    meta = dict(titolo=f'Investigatore privato {A}: licenza, costi e tipi di indagine', descrizione=f'Investigatori privati {A}: chi rilascia la licenza ({c["ufficio"].replace("la ", "", 1).replace("il ", "", 1)}), quanto costano e le pagine per infedeltà, dipendenti, debitori, microspie e altre indagini.',
                luogo=N, dati={'Città': f'{N} ({c["regione"]})', 'Licenza': c['ufficio'][0].upper() + c['ufficio'][1:]},
                faq=[{'d': f'Come verifico un investigatore privato {A}?', 'r': f'Chiedi gli estremi della licenza del Prefetto; per le sedi {D} è competente {c["ufficio"]}.'}],
                fonti=fonti('tulps134', 'federpol', 'prefettura'))
    scrivi('luoghi', c['slug'], meta, '\n\n'.join(corpo))

if __name__ == '__main__':
    schede = []
    for p in sorted(glob.glob(os.path.join(SCHEDE, '*.md'))):
        m, cpo = leggi(p)
        schede.append((m, cpo))
    tutte = sorted(os.path.basename(p)[:-3] for p in glob.glob(os.path.join(APRIRE, 'luoghi', '*.md')))
    n = 0
    for cs in tutte:
        c = citta(cs)
        for m, cpo in schede:
            foglia(c, m, cpo); n += 1
        hub(c, [(m['slug'], m['breve']) for m, _ in schede])
    print(len(tutte), 'città,', n, 'foglie')
