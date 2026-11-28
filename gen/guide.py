# Guide e schede per tipo di indagine di trovainvestigatore.com. Norme e sentenze citate con fonte.
# Il sito non svolge indagini: mette in contatto con istituti autorizzati dal Prefetto (art. 134 TULPS).
# Uso: python3 gen/guide.py
from comune import scrivi, fonti

G, S = [], []
def g(slug, titolo, descr, tema, breve, dati, faq, fnt, corpo, lista=G, **extra):
    lista.append(dict(slug=slug, titolo=titolo, descrizione=descr, tema=tema, breve=breve, dati=dati, faq=[{'d': d, 'r': r} for d, r in faq], fonti=fonti(*fnt), corpo=corpo, **extra))

PREZZI = '''| Tipo di servizio | All’ora, per agente | Al giorno, per agente |
|---|---|---|
| Diurno standard | 50–90 € + IVA | 500–1.000 € |
| Notturno o festivo | 70–120 € + IVA | 800–1.200 € |
| Aziendale o commerciale | 40–100 € + IVA | variabile |

Fonte: BusinessOnline, aggiornamento del 10 agosto 2025. A queste cifre si aggiungono di solito chilometri, trasferte, spese vive e la relazione finale.'''

# ------------------------------------------------------------------ guide generali
g('come-scegliere-un-investigatore-privato', 'Come scegliere un investigatore privato: licenza, incarico e preventivo',
  'Per scegliere un investigatore privato controlla prima la licenza del Prefetto (art. 134 TULPS), poi chiedi un incarico scritto con lo scopo dell’indagine e un preventivo dettagliato. Diffida di chi promette intercettazioni, accessi a conti o tabulati: sono reati.',
  'generale', 'Come sceglierlo',
  {'Licenza': 'del Prefetto, personale (art. 134 TULPS)', 'Incarico': 'scritto, con scopo e termine (Garante, regole deontologiche)', 'Preventivo': 'tariffe, spese, relazione finale', 'Campanello d’allarme': 'promesse di intercettazioni o accessi a banche dati'},
  [('Come verifico che un investigatore abbia la licenza?', 'Chiedi gli estremi della licenza rilasciata dalla Prefettura e verificali: molte Prefetture pubblicano l’elenco degli istituti autorizzati della provincia.'),
   ('Un investigatore può lavorare in tutta Italia?', 'La licenza è rilasciata dal Prefetto della provincia in cui ha sede l’istituto; l’ambito delle attività autorizzate è indicato nella licenza.'),
   ('Devo dare all’investigatore i dati della persona da controllare?', 'Sì, ma solo all’istituto e solo quelli necessari all’incarico, che deve essere scritto e indicare lo scopo. Non inserirli nei moduli di contatto dei siti.')],
  ['tulps134', 'dm269', 'garante', 'cp615bis'],
  '''
# Come scegliere un investigatore privato: licenza, incarico e preventivo

**Un investigatore privato può lavorare solo con la licenza del Prefetto (art. 134 del TULPS). È la prima cosa da verificare. Poi conta come lavora: un incarico scritto con lo scopo dell’indagine, un preventivo chiaro e il rispetto dei limiti di legge, perché una prova raccolta male può danneggiare proprio chi l’ha chiesta.**

## Le cinque verifiche

1. **Licenza del Prefetto**: chiedi gli estremi e controlla che copra il tipo di indagine. Vedi [licenza dell’investigatore](/guide/licenza-investigatore-privato).
2. **Incarico scritto**: deve indicare il diritto da tutelare o il procedimento, i fatti principali e un termine (regole deontologiche del Garante, art. 8).
3. **Preventivo dettagliato**: ore, agenti, spese, relazione finale. Le tariffe di mercato sono in [quanto costa](/guide/quanto-costa-un-investigatore-privato).
4. **Metodi leciti**: osservazione e documentazione in luoghi pubblici sì; intercettazioni, microspie in casa altrui o accessi a sistemi informatici no.
5. **Relazione finale** utilizzabile: con date, orari, luoghi e fotografie, pensata per un eventuale giudizio.

## I segnali che devono farti diffidare

- Promette **tabulati telefonici**, accessi a **conti correnti** o a **email** e profili altrui.
- Propone di mettere **localizzatori o microspie** su beni di altre persone.
- Non vuole firmare un **incarico scritto** o non rilascia fattura.

Queste attività possono integrare reati come le interferenze illecite nella vita privata (art. 615-bis c.p.) e coinvolgere anche chi le ha commissionate.

## Come ti aiutiamo

Noi non facciamo indagini: selezioniamo per te istituti con licenza del Prefetto verificata e adatti al tuo caso, e ti mettiamo in contatto. L’incarico lo firmi tu con l’istituto.
''')

g('quanto-costa-un-investigatore-privato', 'Quanto costa un investigatore privato: tariffe orarie, giornaliere e spese',
  'Un investigatore privato costa di solito tra 50 e 90 euro l’ora più IVA per agente nei servizi diurni, tra 500 e 1.200 euro al giorno, con spese di trasferta e relazione finale a parte. Una settimana impegnativa può arrivare a 2.000–3.500 euro (BusinessOnline, 2025).',
  'generale', 'Quanto costa',
  {'Tariffa oraria più comune': '50–90 € + IVA per agente', 'Notturno o festivo': '70–120 € + IVA', 'Al giorno': '500–1.200 € per agente', 'Una settimana impegnativa': '2.000–3.500 €'},
  [('Perché il costo cambia tanto da un caso all’altro?', 'Dipende da quanti agenti servono, per quante ore, in che fasce orarie, dagli spostamenti e dalla documentazione richiesta.'),
   ('Il preventivo deve essere scritto?', 'È buona regola: con tariffe, numero di agenti, spese previste e costo della relazione finale, insieme all’incarico scritto.')],
  ['prezzi'],
  f'''
# Quanto costa un investigatore privato: tariffe orarie, giornaliere e spese

**Le tariffe degli investigatori privati sono libere. Secondo BusinessOnline, la fascia più comune è di 50–90 euro l’ora più IVA per ogni agente impiegato, con giornate da 500 a 1.200 euro; una settimana di lavoro intenso può costare 2.000–3.500 euro.**

## Le tariffe di mercato

{PREZZI}

## Cosa fa salire il costo

- **Più agenti** contemporaneamente, per esempio nei pedinamenti.
- **Orari** notturni e festivi.
- **Trasferte** fuori città o all’estero.
- **Attrezzature** specialistiche, come nelle bonifiche da microspie.
- **Durata**: un’indagine mirata su pochi giorni costa meno di un monitoraggio lungo.

## Come contenere la spesa

Dai all’istituto le informazioni utili a concentrare il lavoro: giorni e orari più significativi, luoghi frequentati, obiettivo preciso. Un incarico chiaro evita ore inutili.
''')

g('licenza-investigatore-privato', 'Licenza dell’investigatore privato: chi la rilascia e come verificarla',
  'Le investigazioni private richiedono la licenza del Prefetto (art. 134 TULPS). È personale e non si concede per attività che comportano l’esercizio di pubbliche funzioni o la limitazione della libertà personale. I requisiti degli istituti sono fissati dal D.M. 269/2010.',
  'legge', 'La licenza',
  {'Chi la rilascia': 'il Prefetto della provincia', 'Norma': 'art. 134 TULPS; D.M. 269/2010', 'Natura': 'personale', 'Dati Federpol': '1.791 titolari nel 2021-2023'},
  [('Un detective senza licenza può lavorare?', 'No: le investigazioni per conto di privati senza licenza sono vietate dall’art. 134 del TULPS.'),
   ('La licenza può essere intestata a una società?', 'La licenza è personale: negli istituti organizzati in società è intestata a una persona fisica con poteri di rappresentanza.')],
  ['tulps134', 'dm269', 'federpol', 'prefettura'],
  '''
# Licenza dell’investigatore privato: chi la rilascia e come verificarla

**Chi fa investigazioni, ricerche o raccoglie informazioni per conto di privati deve avere la licenza del Prefetto (art. 134 del Regio decreto 773/1931, il TULPS). Il D.M. 269/2010 fissa i requisiti degli istituti e dei loro titolari.**

## Cosa prevede la legge

- La licenza è rilasciata dal **Prefetto** e copre investigazioni, ricerche e raccolta di informazioni per conto di privati.
- **Non** si concede per attività che comportano l’esercizio di **pubbliche funzioni** o la limitazione della libertà individuale.
- Chi la chiede deve essere cittadino italiano o dell’Unione europea, capace di obbligarsi e senza condanne per delitti non colposi.
- È **personale**: in una società è intestata a una persona fisica con poteri di rappresentanza.

## Quanti sono

Secondo l’Osservatorio Federpol, nel triennio 2021-2023 i titolari di licenza erano 1.791 (1.898 nel 2019): 776 al Nord, 589 al Centro e 426 al Sud. Roma ne contava 234 e Milano 164.

## Come verificarla

1. Chiedi all’istituto **numero e data** della licenza e la **Prefettura** che l’ha rilasciata.
2. Controlla l’**elenco degli istituti** autorizzati, che molte Prefetture pubblicano sul proprio sito.
3. Verifica che la licenza copra il **tipo di indagine** che ti serve.
''')

g('cosa-puo-fare-un-investigatore-privato', 'Cosa può fare un investigatore privato e cosa no',
  'Un investigatore privato può osservare, pedinare e documentare con foto e video ciò che avviene in luoghi pubblici o aperti al pubblico, raccogliere informazioni lecite e redigere una relazione. Non può intercettare, mettere microspie in luoghi privati altrui, accedere a sistemi informatici o banche dati riservate.',
  'legge', 'Cosa può fare',
  {'Può': 'osservazione, pedinamento, foto e video in luoghi pubblici, relazione', 'Non può': 'intercettazioni, microspie in luoghi privati altrui, accessi abusivi', 'Regole privacy': 'Garante, provv. 512/2018', 'Reati collegati': 'artt. 615-bis, 615-ter, 617-bis c.p.'},
  [('Un investigatore può mettere un GPS sull’auto di qualcuno?', 'Installare strumenti per controllare un’altra persona senza titolo espone a reati e rende le prove inutilizzabili: un istituto serio non lo propone.'),
   ('Può ottenere i tabulati telefonici?', 'No: i tabulati li acquisisce l’autorità giudiziaria. Chi promette di procurarli propone una condotta illecita.')],
  ['garante', 'cp615bis', 'cp615ter', 'cp617', 'tulps134'],
  '''
# Cosa può fare un investigatore privato e cosa no

**L’investigatore privato non ha poteri pubblici: non è un agente di polizia. Può fare ciò che è lecito per chiunque, con metodo e professionalità: osservare, documentare, verificare informazioni accessibili. Ciò che è vietato a un privato resta vietato anche a lui.**

## Cosa può fare

- **Osservazione e pedinamento** in luoghi pubblici o aperti al pubblico.
- **Foto e video** di ciò che avviene in quei luoghi, con data e ora.
- **Raccolta di informazioni** da fonti lecite e pubbliche.
- **Relazione** utilizzabile in giudizio, come [spiegato qui](/guide/relazione-investigativa-come-prova).
- **Bonifiche** di ambienti e veicoli del cliente da microspie.

## Cosa non può fare

| Condotta | Perché no |
|---|---|
| Intercettare telefonate o conversazioni | installare apparecchiature per intercettare è reato (art. 617-bis c.p.) |
| Riprendere o registrare in casa altrui | interferenze illecite nella vita privata (art. 615-bis c.p.) |
| Entrare in email, profili, conti | accesso abusivo a sistemi informatici (art. 615-ter c.p.) |
| Procurare tabulati o dati bancari | sono acquisibili solo dall’autorità giudiziaria |

## Le regole sulla privacy

Il Garante ha fissato regole deontologiche per le investigazioni (provvedimento 512/2018): incarico scritto con lo scopo, dati pertinenti e non eccedenti, conservazione limitata al tempo dell’incarico.
''')

g('relazione-investigativa-come-prova', 'La relazione dell’investigatore come prova: cosa vale in tribunale',
  'Nel processo civile la relazione dell’investigatore è una prova atipica, valutata liberamente dal giudice (art. 116 c.p.c.) insieme alle altre prove; le fotografie valgono come riproduzioni meccaniche (art. 2712 c.c.). Lo ha ribadito la Cassazione con la sentenza 4038/2024.',
  'legge', 'La prova',
  {'Natura': 'prova atipica, valore indiziario', 'Fotografie': 'riproduzioni meccaniche (art. 2712 c.c.)', 'Riferimento': 'Cassazione n. 4038 del 14 febbraio 2024'},
  [('Serve che l’investigatore testimoni?', 'Secondo la Cassazione 4038/2024 la relazione può essere valutata dal giudice anche senza la testimonianza dell’investigatore, insieme agli altri elementi.'),
   ('E se l’altra parte disconosce le foto?', 'Il giudice può verificarne la veridicità con altri mezzi di prova, anche con presunzioni.')],
  ['cass4038', 'cpc116', 'cc2712'],
  '''
# La relazione dell’investigatore come prova: cosa vale in tribunale

**La relazione investigativa non è una prova legale con un valore fisso: nel processo civile è una prova atipica, che il giudice valuta liberamente insieme alle altre (art. 116 c.p.c.). Con la sentenza 4038 del 14 febbraio 2024 la Cassazione ha confermato che può fondare, con altri elementi, la decisione su un addebito di separazione.**

## Cosa ha detto la Cassazione nel 2024

- La relazione ha **valore indiziario** e il giudice può usarla insieme ad altri elementi.
- Le **fotografie** sono riproduzioni meccaniche (art. 2712 c.c.): se disconosciute, il giudice può verificarne la veridicità con altri mezzi di prova, anche presunzioni.

## Come deve essere fatta una relazione utile

- **Date, orari e luoghi** precisi per ogni osservazione.
- **Foto e video** collegati agli eventi descritti.
- **Metodi leciti**: una prova raccolta violando la legge rischia di essere inutilizzabile e di esporre a responsabilità.
- **Coerenza** con lo scopo dell’incarico scritto.
''')

g('incarico-all-investigatore-e-privacy', 'L’incarico all’investigatore privato: cosa scrivere e come vengono trattati i dati',
  'Le regole deontologiche del Garante (provv. 512/2018) prevedono che l’investigatore lavori solo su incarico scritto, che indichi il diritto da far valere o il procedimento, i fatti principali e un termine. Finita l’indagine, i dati non vanno conservati oltre lo stretto necessario.',
  'legge', 'Incarico e privacy',
  {'Forma': 'scritta', 'Contenuto': 'diritto o procedimento, fatti principali, termine', 'Esecuzione': 'personale; collaboratori indicati nell’incarico', 'Dati': 'conservati solo per il tempo necessario'},
  [('L’investigatore può indagare di sua iniziativa?', 'No: le regole deontologiche vietano di avviare indagini o raccolte di dati di propria iniziativa, senza incarico.'),
   ('Cosa succede ai dati alla fine?', 'Il trattamento cessa con la consegna al committente o al difensore; la sola pendenza della causa non giustifica la conservazione.')],
  ['garante', 'gdpr'],
  '''
# L’incarico all’investigatore privato: cosa scrivere e come vengono trattati i dati

**L’incarico scritto non è una formalità: è ciò che rende lecito il lavoro dell’investigatore. Le regole deontologiche del Garante (provvedimento 512 del 19 dicembre 2018, art. 8) chiedono che indichi il diritto da far valere o il procedimento collegato, i fatti principali e un termine ragionevole.**

## Cosa deve contenere

- **Chi** conferisce l’incarico e a quale istituto.
- **Lo scopo**: il diritto da far valere in giudizio o il procedimento.
- **I fatti** principali che giustificano l’indagine.
- **Il termine** entro cui concluderla.
- Gli eventuali **collaboratori**, indicati per nome.

## Come vengono trattati i dati

- Solo i dati **pertinenti e non eccedenti** rispetto allo scopo.
- **Aggiornamenti periodici** al committente o al difensore.
- Alla fine, il trattamento **cessa**: i dati non si conservano oltre lo stretto necessario (art. 10).

## Cosa puoi chiedere

Un incarico chiaro, un preventivo, la relazione finale e la conferma della cancellazione dei dati a fine lavoro.
''')

# ------------------------------------------------------------------ schede per tipo di indagine (/indagini/<slug>)
def s(slug, *a, **k):
    g(slug, *a, lista=S, **k)

s('investigatore-per-infedelta-coniugale', 'Investigatore privato per infedeltà coniugale: prove, limiti e costi',
  'Un investigatore può documentare con relazione e fotografie gli incontri in luoghi pubblici del coniuge sospettato di infedeltà. Nella separazione la relazione è una prova atipica che il giudice valuta con le altre (Cassazione 4038/2024) ai fini dell’addebito (art. 151 c.c.).',
  'famiglia', 'Infedeltà coniugale',
  {'Cosa documenta': 'incontri e frequentazioni in luoghi pubblici', 'Uso in causa': 'addebito della separazione (art. 151 c.c.)', 'Valore': 'prova atipica, con foto (Cass. 4038/2024)', 'Costo': 'di solito 50–90 € l’ora + IVA per agente'},
  [('Le prove dell’investigatore servono per l’addebito?', 'Possono servire: il giudice valuta la relazione e le foto insieme agli altri elementi, come ha confermato la Cassazione con la sentenza 4038/2024.'),
   ('Posso controllare il telefono del coniuge?', 'No: accedere al telefono, alle email o ai profili di un’altra persona senza consenso può essere reato e rende le prove inutilizzabili.'),
   ('Quanto dura un’indagine per infedeltà?', 'Dipende da quanto sono prevedibili gli incontri: indicare giorni e orari sospetti all’investigatore riduce i tempi e i costi.')],
  ['cass4038', 'cc151', 'cp615bis', 'garante', 'prezzi'],
  '''
# Investigatore privato per infedeltà coniugale: prove, limiti e costi

**Nelle cause di separazione l’infedeltà può portare all’addebito, se ha causato la crisi del matrimonio (art. 151 c.c.). L’investigatore documenta comportamenti e incontri in luoghi pubblici; la sua relazione, con le fotografie, è una prova che il giudice valuta insieme alle altre, come ha ribadito la Cassazione con la sentenza 4038 del 2024.**

## Cosa può fare l’investigatore

- **Osservare e seguire** la persona in luoghi pubblici o aperti al pubblico.
- **Fotografare e filmare** incontri e comportamenti in quei luoghi, con data e ora.
- **Redigere una relazione** ordinata, utilizzabile dall’avvocato.

## Cosa non deve fare

- Entrare nel **telefono**, nelle **email** o nei **profili social** del coniuge.
- Mettere **microspie** o registratori in casa o in auto per ascoltare conversazioni altrui.
- Riprendere l’interno di **abitazioni** private.

Sono condotte che possono costituire reato (art. 615-bis c.p.) e rendere le prove inutilizzabili.

## Prima di dare l’incarico

1. Parla con il tuo **avvocato**: ti dirà se e come le prove servono nella tua causa.
2. Raccogli le informazioni utili: **giorni, orari e luoghi** sospetti.
3. Chiedi un **incarico scritto** e un preventivo: [cosa scrivere](/guide/incarico-all-investigatore-e-privacy).
''')

s('investigatore-per-controllo-dipendenti', 'Investigatore privato per controllare i dipendenti: quando è legittimo',
  'Il datore di lavoro può incaricare un investigatore per accertare illeciti o frodi del dipendente, anche solo sospettati, fuori dalla prestazione lavorativa: assenze ingiustificate, false timbrature, uso privato dei mezzi aziendali. Non può usarlo per controllare come lavora (Statuto dei lavoratori, artt. 2-3; Cassazione, ordinanze 2565 e 3607 del 2025).',
  'lavoro', 'Controllo dipendenti',
  {'Legittimo': 'per accertare illeciti o frodi, anche solo sospettati', 'Non legittimo': 'per verificare l’adempimento della prestazione (artt. 2-3 Statuto)', 'Riferimenti': 'Cass. ord. 2565/2025 e 3607/2025', 'Dove': 'luoghi pubblici'},
  [('Basta un sospetto per incaricare un investigatore?', 'Secondo la Cassazione (ordinanze 2565 e 3607 del 2025) è sufficiente il sospetto o l’ipotesi che illeciti siano in corso.'),
   ('Il dipendente in malattia può essere seguito?', 'Il controllo è ammesso per verificare comportamenti fraudolenti o incompatibili con la malattia; non per controllare la prestazione lavorativa.')],
  ['statuto', 'edotto_lav', 'cass17004', 'garante', 'prezzi'],
  '''
# Investigatore privato per controllare i dipendenti: quando è legittimo

**Lo Statuto dei lavoratori (artt. 2 e 3) vieta di usare guardie o personale di vigilanza per controllare come il dipendente svolge il lavoro. La Cassazione però ammette l’investigatore quando serve ad accertare illeciti o frodi, anche solo sospettati: nel 2025 lo ha ribadito con le ordinanze 2565 e 3607.**

## Quando è legittimo

| Caso | Controllo con investigatore |
|---|---|
| False timbrature, assenze durante l’orario | sì, è un illecito |
| Uso privato del mezzo aziendale | sì |
| Attività incompatibili con la malattia | sì, se si sospetta una frode |
| Lavoro per un concorrente | sì |
| Qualità o velocità del lavoro | no: è controllo della prestazione |

## Come deve avvenire

- **Luoghi pubblici**: nel caso dell’ordinanza 3607/2025 la Cassazione ha escluso violazioni della privacy proprio perché il monitoraggio era avvenuto in luoghi pubblici.
- **Fatti, non prestazione**: con l’ordinanza 17004 del 20 giugno 2024 la Cassazione ha precisato che anche il semplice inadempimento della prestazione resta fuori dal controllo dell’agenzia: lo verifica il datore con la propria organizzazione.
- **Incarico scritto** con lo scopo e i fatti che lo giustificano.
- **Relazione** con date, orari e foto, da usare nel procedimento disciplinare.

## Prima di partire

Coinvolgi il consulente del lavoro o l’avvocato: il procedimento disciplinare ha tempi e forme precise.
''')

s('investigatore-per-malattia-e-permessi-104', 'Investigatore per finta malattia e abuso dei permessi 104',
  'Il datore di lavoro può incaricare un investigatore per verificare se un dipendente in malattia svolge attività incompatibili con la guarigione o usa i permessi della legge 104 per altri scopi: sono comportamenti fuori dalla prestazione lavorativa, che la Cassazione ammette di accertare con investigatori.',
  'lavoro', 'Malattia e permessi 104',
  {'Cosa si verifica': 'attività incompatibili con la malattia, uso dei permessi per altri scopi', 'Limiti': 'non il controllo della prestazione (artt. 2-3 Statuto)', 'Dove': 'luoghi pubblici'},
  [('Le visite fiscali non bastano?', 'La visita fiscale verifica la presenza nelle fasce di reperibilità; l’investigatore documenta cosa fa il dipendente fuori da quelle fasce.'),
   ('Cosa deve risultare per un licenziamento?', 'Comportamenti documentati che dimostrano una frode o un uso dei permessi estraneo all’assistenza: la valutazione spetta al giudice.')],
  ['statuto', 'edotto_lav', 'garante'],
  '''
# Investigatore per finta malattia e abuso dei permessi 104

**Malattia e permessi della legge 104 sono diritti del lavoratore, ma il loro uso fraudolento è un illecito. Per questo la Cassazione ammette che il datore di lavoro li verifichi con un investigatore: non si controlla la prestazione lavorativa, vietata dallo Statuto, ma comportamenti fuori dal lavoro.**

## Cosa documenta l’investigatore

- In **malattia**: attività incompatibili con la patologia dichiarata o che ne ritardano la guarigione, come un secondo lavoro.
- Nei **permessi 104**: se il tempo è dedicato all’assistenza del familiare o ad altro.

## Come si lavora

1. **Incarico scritto** con i fatti che fanno sospettare l’abuso.
2. **Osservazione in luoghi pubblici** nei giorni di assenza.
3. **Relazione** con orari, luoghi e foto.

## I limiti

- Niente accessi a **dati sanitari**.
- Niente riprese **dentro** abitazioni o luoghi privati.
- Valutazione caso per caso: serve il consulente del lavoro o un avvocato.
''')

s('investigatore-per-concorrenza-sleale', 'Investigatore privato per concorrenza sleale e dipendenti infedeli',
  'Un investigatore può aiutare un’azienda a documentare casi di concorrenza sleale: dipendenti o ex dipendenti che lavorano per concorrenti, sviamento di clienti, uso di informazioni aziendali. Le prove servono all’avvocato per diffide e cause.',
  'lavoro', 'Concorrenza sleale',
  {'Casi tipici': 'dipendente che lavora per un concorrente, sviamento di clienti, patti di non concorrenza violati', 'Uso': 'diffide, cause civili, procedimenti disciplinari'},
  [('Si può controllare un ex dipendente con patto di non concorrenza?', 'Si può documentare in luoghi pubblici se svolge l’attività vietata dal patto, per far valere il diritto in giudizio.')],
  ['garante', 'edotto_lav', 'prezzi'],
  '''
# Investigatore privato per concorrenza sleale e dipendenti infedeli

**Quando un’azienda sospetta che un dipendente lavori per un concorrente o che clienti e informazioni vengano sviati, l’investigatore raccoglie elementi utili all’avvocato: dove va, per chi lavora, con chi si incontra, sempre con metodi leciti.**

## I casi più frequenti

- **Dipendente** che durante l’orario o in malattia lavora per un concorrente.
- **Ex dipendente** che viola un patto di non concorrenza.
- **Sviamento di clienti** o fornitori.
- **Prodotti contraffatti** o venduti fuori dai canali autorizzati.

## Cosa può fare l’investigatore

- **Osservazione** in luoghi pubblici e presso sedi aperte al pubblico.
- **Verifiche** su società e attività da fonti pubbliche, come il Registro delle imprese.
- **Acquisti di prova** documentati.
- **Relazione** per diffide, cause e procedimenti disciplinari.

## Cosa no

Accedere a email, computer o archivi altrui, o registrare conversazioni a cui non si partecipa: sono condotte illecite e le prove sarebbero inutilizzabili.
''')

s('investigatore-per-rintraccio-persone-e-debitori', 'Investigatore per rintracciare persone e debitori irreperibili',
  'Un investigatore può aiutare a rintracciare una persona irreperibile o un debitore, partendo da fonti lecite e pubbliche e da sopralluoghi: serve, per esempio, a notificare un atto o a recuperare un credito. Non può ottenere dati riservati come tabulati o conti.',
  'persone', 'Rintraccio persone',
  {'Fonti': 'pubbliche e lecite, sopralluoghi', 'Scopi tipici': 'notificare atti, recuperare crediti, ritrovare contatti', 'Limiti': 'niente tabulati, conti o banche dati riservate'},
  [('Serve un motivo per cercare una persona?', 'Sì: l’incarico deve indicare lo scopo lecito, per esempio far valere un credito o notificare un atto.'),
   ('L’investigatore può darmi l’indirizzo di chiunque?', 'Solo se c’è un interesse legittimo e i dati sono raccolti in modo lecito e pertinente allo scopo.')],
  ['garante', 'gdpr', 'tulps134'],
  '''
# Investigatore per rintracciare persone e debitori irreperibili

**Rintracciare un debitore che ha cambiato indirizzo, o una persona da raggiungere per una notifica, è uno degli incarichi più comuni. L’investigatore incrocia fonti pubbliche e lecite e fa verifiche sul posto, sempre per uno scopo legittimo indicato nell’incarico.**

## Quando serve

- **Recupero di un credito**: trovare dove vive o lavora il debitore.
- **Notifica** di un atto giudiziario.
- **Eredità**: rintracciare eredi o parenti.

## Come lavora

1. Parte dai **dati che hai**: ultimo indirizzo, lavoro, contatti.
2. Consulta **fonti pubbliche** e fa **sopralluoghi**.
3. Consegna una **relazione** con il risultato e le fonti.

## I limiti

Nessun accesso a tabulati, conti correnti o banche dati riservate. Per i beni del debitore vedi [indagini patrimoniali](/indagini/investigatore-per-indagini-patrimoniali).
''')

s('investigatore-per-indagini-patrimoniali', 'Indagini patrimoniali: cosa può scoprire un investigatore sui beni di un debitore',
  'Prima di una causa o di un pignoramento, un investigatore può verificare da fonti lecite i beni di un debitore: immobili, partecipazioni in società, attività lavorative e commerciali. Non può accedere a conti correnti o dati bancari riservati.',
  'persone', 'Indagini patrimoniali',
  {'Fonti': 'registri pubblici (immobili, imprese), verifiche sul posto', 'Utilità': 'decidere se fare causa o un pignoramento', 'Limiti': 'nessun accesso a dati bancari'},
  [('Un investigatore può dirmi quanto ha sul conto un debitore?', 'No: i dati bancari sono riservati e non accessibili a un investigatore privato.')],
  ['garante', 'gdpr'],
  '''
# Indagini patrimoniali: cosa può scoprire un investigatore sui beni di un debitore

**Fare causa a chi non ha nulla costa e non porta a niente. L’indagine patrimoniale serve a capire prima se il debitore ha beni aggredibili, partendo da registri pubblici e verifiche sul posto.**

## Cosa si verifica

- **Immobili** intestati, dai registri pubblici.
- **Partecipazioni** e cariche in società, dal Registro delle imprese.
- **Attività lavorativa** o commerciale, con verifiche sul posto.
- **Veicoli** e altri beni registrati, dove la consultazione è lecita.

## Cosa no

Conti correnti, saldi e movimenti bancari: sono dati riservati.

## A cosa serve

L’avvocato usa la relazione per decidere se avviare la causa, chiedere un decreto ingiuntivo o un pignoramento, e su quali beni.
''')

s('bonifica-microspie', 'Bonifica da microspie e localizzatori: ufficio, auto e telefono',
  'La bonifica ambientale cerca microspie, telecamere nascoste e localizzatori in uffici, auto e case, con strumenti di rilevazione. Secondo un titolare di agenzia intervistato da AGI nel 2026, è tra i servizi più richiesti, più spesso in auto e uffici che nelle case.',
  'tecnica', 'Bonifica microspie',
  {'Dove': 'uffici, sale riunioni, auto, abitazioni', 'Cosa si cerca': 'microspie, telecamere nascoste, localizzatori', 'Se si trova qualcosa': 'non toccarlo e valutare la denuncia'},
  [('Cosa faccio se trovo una microspia?', 'Non rimuoverla da solo: documentala e valuta con un avvocato la denuncia, perché installare apparecchiature per intercettare è reato (art. 617-bis c.p.).')],
  ['cp617', 'cp615bis', 'federpol', 'prezzi'],
  '''
# Bonifica da microspie e localizzatori: ufficio, auto e telefono

**Se pensi che qualcuno ascolti le tue conversazioni o segua i tuoi spostamenti, la bonifica è il controllo tecnico che lo verifica. Secondo un titolare di agenzia intervistato da AGI a febbraio 2026, è tra gli incarichi più frequenti, più in auto e uffici che nelle case.**

## Dove si fa

- **Uffici e sale riunioni**, soprattutto prima di trattative riservate.
- **Auto**, per localizzatori e microfoni.
- **Abitazioni**.
- **Telefoni**, per verificare app e configurazioni sospette.

## Come funziona

1. **Sopralluogo** e raccolta delle informazioni.
2. **Rilevazione** con strumenti per segnali radio, ottiche e dispositivi.
3. **Rapporto** con quanto trovato.

## Se si trova qualcosa

Installare apparecchiature per intercettare comunicazioni altrui è reato (art. 617-bis c.p.). Non rimuovere il dispositivo da solo: documentalo e valuta la denuncia con un avvocato.
''')

s('indagini-difensive', 'Indagini difensive: l’investigatore al servizio dell’avvocato nel processo penale',
  'Nel processo penale il difensore può svolgere investigazioni per cercare elementi a favore del proprio assistito, anche tramite investigatori privati autorizzati (art. 327-bis c.p.p.). Il Garante ha fissato regole deontologiche specifiche per queste attività.',
  'legge', 'Indagini difensive',
  {'Chi incarica': 'l’avvocato difensore', 'Norma': 'art. 327-bis c.p.p.', 'Privacy': 'regole deontologiche del Garante (provv. 512/2018)'},
  [('Posso incaricare io l’investigatore per le indagini difensive?', 'Le indagini difensive nel processo penale le conduce il difensore, che può avvalersi di un investigatore privato autorizzato.')],
  ['cpp327bis', 'garante', 'tulps134'],
  '''
# Indagini difensive: l’investigatore al servizio dell’avvocato nel processo penale

**Nel processo penale anche la difesa può cercare prove. L’art. 327-bis del codice di procedura penale consente al difensore di svolgere investigazioni a favore dell’assistito, anche tramite investigatori privati autorizzati.**

## Cosa può fare

- **Ricercare testimoni** e raccogliere informazioni utili alla difesa.
- **Sopralluoghi** e documentazione dei luoghi.
- **Ricostruzioni** di fatti e tempi.

## Chi decide

È il **difensore** che conferisce l’incarico e decide come usare i risultati. L’investigatore lavora secondo le regole deontologiche del Garante.

## Se sei indagato o imputato

Parla con il tuo avvocato: sarà lui a valutare se servono indagini difensive e a incaricare l’investigatore.
''')

s('investigatore-per-affidamento-dei-figli', 'Investigatore privato per l’affidamento dei figli',
  'Nelle cause di separazione o divorzio, un investigatore può documentare comportamenti dell’altro genitore rilevanti per l’interesse dei figli, come trascuratezza o frequentazioni pericolose, sempre in luoghi pubblici e senza coinvolgere i minori.',
  'famiglia', 'Affidamento figli',
  {'Cosa documenta': 'comportamenti del genitore rilevanti per i figli', 'Limiti': 'luoghi pubblici, nessuna ripresa dei minori in situazioni private', 'Uso': 'nella causa, con l’avvocato'},
  [('Le prove dell’investigatore contano per l’affidamento?', 'Il giudice decide nell’interesse dei figli e valuta tutti gli elementi: una relazione ben fatta può essere uno di questi.')],
  ['cass4038', 'garante', 'cp615bis'],
  '''
# Investigatore privato per l’affidamento dei figli

**Nelle decisioni sull’affidamento il giudice guarda all’interesse dei figli. Se un genitore teme comportamenti dell’altro che mettono a rischio i bambini, l’investigatore può documentarli con metodi leciti; la sua relazione è una prova che il giudice valuta con le altre.**

## Cosa si può documentare

- **Trascuratezza**: figli lasciati soli, ritardi o assenze negli orari concordati.
- **Frequentazioni** o luoghi pericolosi.
- **Comportamenti** in pubblico rilevanti per la cura dei figli.

## Con quali cautele

- Solo in **luoghi pubblici** o aperti al pubblico.
- **Tutela dei minori**: nessuna esposizione dei bambini oltre lo stretto necessario.
- Sempre d’accordo con l’**avvocato**, che sa cosa serve nella causa.
''')

s('investigatore-per-stalking', 'Investigatore privato per stalking: raccogliere le prove degli atti persecutori',
  'Lo stalking è reato (art. 612-bis c.p., reclusione da uno a sei anni e sei mesi) e di regola si procede a querela, da presentare entro sei mesi. Un investigatore può documentare appostamenti, pedinamenti e presenze ripetute della persona molesta in luoghi pubblici, utili alla denuncia o all’ammonimento del Questore.',
  'persone', 'Stalking',
  {'Reato': 'atti persecutori, art. 612-bis c.p.', 'Pena': 'reclusione da 1 anno a 6 anni e 6 mesi', 'Querela': 'entro sei mesi; d’ufficio se la vittima è minore o con disabilità', 'Cosa documenta': 'presenze, appostamenti, inseguimenti in luoghi pubblici'},
  [('Serve un investigatore per denunciare lo stalking?', 'No: la denuncia si presenta a Polizia o Carabinieri. L’investigatore serve a raccogliere in modo ordinato prove di condotte ripetute, che l’avvocato può allegare.'),
   ('Entro quando si presenta la querela per stalking?', 'Entro sei mesi, secondo l’art. 612-bis del codice penale. Si procede d’ufficio se la vittima è minore o persona con disabilità, o se il fatto è connesso a un altro reato procedibile d’ufficio.'),
   ('Se sono in pericolo cosa faccio?', 'Chiama subito il 112. Il numero antiviolenza e stalking 1522 è gratuito e attivo 24 ore su 24. L’investigatore non sostituisce le forze dell’ordine.')],
  ['cp612bis', 'tulps134', 'garante', 'prezzi'],
  '''
# Investigatore privato per stalking: raccogliere le prove degli atti persecutori

**Chi con condotte ripetute minaccia o molesta qualcuno fino a causargli ansia o paura, o a costringerlo a cambiare abitudini, commette il reato di atti persecutori (art. 612-bis c.p.): la pena è la reclusione da uno a sei anni e sei mesi. Le prove contano, perché il reato si fonda sulla ripetizione: un investigatore può documentarla.**

## Prima di tutto: la sicurezza

Se sei in pericolo chiama il **112**. Il **1522**, numero antiviolenza e stalking, è gratuito e attivo giorno e notte. L’investigatore raccoglie prove: non protegge e non sostituisce le forze dell’ordine.

## Cosa può documentare l’investigatore

- **Presenze ripetute** della persona sotto casa, al lavoro, nei luoghi che frequenti.
- **Pedinamenti** e appostamenti, con date, orari e fotografie in luoghi pubblici.
- Una **relazione** cronologica che l’avvocato può allegare alla querela o alla richiesta di ammonimento al Questore.

## Cosa conservi tu

Messaggi, email, chiamate, regali indesiderati: salvali senza cancellare nulla. Sono tuoi e puoi consegnarli all’avvocato. Non serve, e non è lecito, entrare nel telefono o negli account dell’altra persona.

## I tempi

Di regola si procede **a querela**, da presentare **entro sei mesi**; la remissione può essere solo processuale e la querela diventa irrevocabile se ci sono state minacce gravi ripetute. Si procede d’ufficio se la vittima è un minore o una persona con disabilità.
''')

s('investigatore-per-frodi-assicurative', 'Investigatore privato per frodi assicurative: sinistri falsi e danni simulati',
  'Denunciare un sinistro mai accaduto, gonfiare un infortunio o danneggiare i propri beni per incassare l’indennizzo è reato (art. 642 c.p., reclusione da uno a cinque anni, a querela). Le indagini in ambito assicurativo sono una delle attività che la licenza del Prefetto può autorizzare (D.M. 269/2010).',
  'legge', 'Frodi assicurative',
  {'Reato': 'art. 642 c.p.', 'Pena': 'reclusione da 1 a 5 anni, aumentata se la frode riesce', 'Procedibilità': 'a querela dell’assicuratore', 'Licenza': 'indagini in ambito assicurativo (D.M. 269/2010)'},
  [('Chi incarica l’investigatore per una frode assicurativa?', 'Di solito la compagnia o il suo liquidatore; può farlo anche chi subisce una richiesta di risarcimento sospetta, tramite il proprio avvocato.'),
   ('Cosa può verificare l’investigatore?', 'La dinamica del sinistro, i testimoni, i luoghi, e se chi dichiara lesioni gravi svolge in pubblico attività incompatibili. Non può accedere a cartelle cliniche o banche dati riservate.'),
   ('La frode assicurativa si persegue d’ufficio?', 'No: secondo l’art. 642 c.p. il delitto è punibile a querela della persona offesa, cioè dell’assicuratore.')],
  ['cp642', 'dm269', 'garante', 'prezzi'],
  '''
# Investigatore privato per frodi assicurative: sinistri falsi e danni simulati

**L’art. 642 del codice penale punisce con la reclusione da uno a cinque anni chi, per incassare un indennizzo, danneggia o nasconde i propri beni, falsifica una polizza, si procura o aggrava una lesione, denuncia un sinistro mai avvenuto o altera le prove di un sinistro. Se l’indennizzo viene ottenuto, la pena aumenta.**

## Cosa verifica l’investigatore

| Verifica | Come |
|---|---|
| Dinamica del sinistro | sopralluogo, rilievi, ricostruzione |
| Testimoni | identità, rapporti con le parti, coerenza delle versioni |
| Lesioni dichiarate | osservazione in luoghi pubblici di attività incompatibili |
| Precedenti | ricorrenza di nomi, veicoli, officine nei sinistri |

## La licenza giusta

Il D.M. 269/2010 distingue i tipi di indagine che la licenza può autorizzare: quelle in **ambito assicurativo** sono una voce a sé. Chiedi all’istituto di mostrarti la licenza e controlla che la comprenda.

## I limiti

Niente accessi a **cartelle cliniche**, conti o banche dati riservate, niente riprese dentro le abitazioni: le prove raccolte così sono inutilizzabili e espongono a responsabilità penali.
''')

s('investigatore-per-assegno-di-mantenimento', 'Investigatore privato per l’assegno di mantenimento: convivenza e redditi dell’ex',
  'Se l’ex coniuge che riceve l’assegno di divorzio avvia una convivenza stabile, perde la parte assistenziale dell’assegno ma può conservare quella compensativa (Cassazione, Sezioni Unite, 32198/2021). Un investigatore può documentare la convivenza e il tenore di vita in luoghi pubblici, per chiedere la revisione al giudice.',
  'famiglia', 'Assegno di mantenimento',
  {'Cosa documenta': 'convivenza stabile, tenore di vita, attività lavorative', 'Effetto della convivenza': 'cade la parte assistenziale, resta quella compensativa', 'Riferimento': 'Cass. Sezioni Unite 32198/2021', 'Dove': 'luoghi pubblici'},
  [('Se l’ex convive con un’altra persona smetto di pagare l’assegno?', 'No, non automaticamente. Va chiesta la revisione al giudice: secondo le Sezioni Unite (32198/2021) una convivenza stabile fa venire meno la componente assistenziale, non quella compensativa.'),
   ('Come si prova la convivenza?', 'Con elementi che mostrino una relazione stabile: presenza abituale nella stessa casa, vita comune, spese condivise. L’investigatore li documenta in luoghi pubblici con relazione e fotografie.'),
   ('L’investigatore può controllare i conti dell’ex?', 'No. Può raccogliere informazioni lecite su attività e tenore di vita; i dati bancari si chiedono al giudice tramite l’avvocato.')],
  ['su32198', 'cc151', 'garante', 'prezzi'],
  '''
# Investigatore privato per l’assegno di mantenimento: convivenza e redditi dell’ex

**L’assegno di divorzio non si sospende da solo. Se le condizioni cambiano, per esempio perché l’ex coniuge inizia una convivenza stabile o ha redditi non dichiarati, si chiede al giudice di rivederlo. Con la sentenza 32198 del 5 novembre 2021 le Sezioni Unite hanno stabilito che la nuova convivenza stabile fa cadere la parte assistenziale dell’assegno, ma non quella compensativa.**

## Cosa serve dimostrare

- **Convivenza stabile**: una vita comune continuativa, non frequentazioni occasionali.
- **Redditi o attività** non dichiarati: un lavoro svolto in modo visibile, un’attività commerciale.
- **Tenore di vita** incompatibile con quanto dichiarato in causa.

## Cosa fa l’investigatore

Osserva e documenta in **luoghi pubblici**: ingressi e uscite abituali dalla stessa abitazione, spostamenti comuni, presenza su un luogo di lavoro. Consegna una **relazione** con date, orari e fotografie, che l’avvocato valuta per il ricorso.

## Cosa non fa

Non accede a conti correnti, dichiarazioni dei redditi o dati riservati: quelli si ottengono tramite il giudice. Non riprende l’interno delle abitazioni.
''')

s('verifiche-su-soci-e-aziende', 'Verifiche su soci, clienti e aziende: informazioni commerciali e due diligence',
  'Prima di un affare, di una fornitura importante o dell’ingresso di un socio si può incaricare un istituto autorizzato di raccogliere informazioni commerciali: solidità, protesti, procedure, cariche, reputazione. È un’attività distinta dalle indagini, che la licenza del Prefetto deve prevedere (D.M. 269/2010).',
  'lavoro', 'Verifiche aziendali',
  {'Attività': 'informazioni commerciali (D.M. 269/2010)', 'Su chi': 'imprese, soci, amministratori, clienti e fornitori', 'Cosa': 'cariche, bilanci, protesti, procedure, reputazione', 'Licenza': 'del Prefetto, art. 134 TULPS'},
  [('Un’agenzia di informazioni commerciali deve avere la licenza?', 'Sì: anche la raccolta di informazioni commerciali per conto di terzi è soggetta alla licenza del Prefetto (art. 134 TULPS) ed è regolata dal D.M. 269/2010.'),
   ('Che differenza c’è con un’indagine aziendale?', 'Le informazioni commerciali raccolgono e valutano dati economici e reputazionali; l’indagine aziendale accerta fatti specifici, come furti interni o concorrenza sleale. Sono voci diverse della licenza.'),
   ('Posso fare queste verifiche da solo?', 'In parte sì: visure camerali e bilanci sono pubblici. L’istituto aggiunge la ricerca sul territorio, l’analisi dei collegamenti e una valutazione scritta.')],
  ['dm269', 'tulps134', 'gdpr', 'prezzi'],
  '''
# Verifiche su soci, clienti e aziende: informazioni commerciali e due diligence

**Prima di firmare con un nuovo socio, concedere una dilazione importante a un cliente o affidare una fornitura, conviene sapere con chi si tratta. La raccolta di informazioni commerciali per conto di terzi è un’attività autorizzata dal Prefetto (art. 134 TULPS) e regolata dal D.M. 269/2010, distinta dalle indagini vere e proprie.**

## Cosa si verifica

| Ambito | Esempi |
|---|---|
| Impresa | sede reale, attività effettiva, bilanci, dipendenti |
| Persone | cariche attuali e passate, partecipazioni, collegamenti |
| Affidabilità | protesti, pregiudizievoli, procedure concorsuali |
| Reputazione | contenziosi noti, notizie di stampa, rapporti con il territorio |

## Quando serve

- Ingresso di un **socio** o cessione di quote.
- **Clienti** con fidi o pagamenti dilazionati elevati.
- **Fornitori** strategici o esteri.
- **Acquisizione** di un’azienda o di un ramo.

## I limiti

Le informazioni devono essere lecite e pertinenti allo scopo (GDPR): niente dati sanitari, giudiziari ottenuti illecitamente o accessi a banche dati riservate.
''')

g('registrare-una-conversazione-e-legale', 'Registrare una conversazione di nascosto è legale? Le regole e le prove',
  'Chi partecipa a una conversazione può registrarla anche senza avvisare gli altri: non è un’intercettazione (Cassazione, Sezioni Unite, 36747/2003). È reato invece registrare conversazioni a cui non si partecipa o riprendere la vita privata altrui in casa (artt. 615-bis e 617 c.p.). Diffondere la registrazione ha altri limiti.',
  'legge', 'Registrare una conversazione',
  {'Se partecipi': 'puoi registrare anche senza avvisare', 'Se non partecipi': 'è intercettazione illecita (art. 617 c.p.)', 'Nelle abitazioni altrui': 'interferenze illecite nella vita privata (art. 615-bis c.p.)', 'Riferimento': 'Cass. Sezioni Unite 36747/2003'},
  [('Posso registrare una telefonata con il mio ex senza dirglielo?', 'Sì, se partecipi alla conversazione: secondo le Sezioni Unite (36747/2003) non è un’intercettazione. La registrazione si può consegnare all’avvocato per farla valere in giudizio.'),
   ('Posso lasciare il telefono acceso in una stanza per registrare gli altri?', 'No: se non partecipi alla conversazione è un’intercettazione, che il codice penale punisce (art. 617). In casa altrui è anche interferenza illecita nella vita privata (art. 615-bis).'),
   ('Posso pubblicare la registrazione?', 'Usarla per difendere un diritto in giudizio è una cosa; diffonderla è un’altra e può violare la privacy. Prima chiedi all’avvocato.')],
  ['su36747', 'cp617b', 'cp617', 'cp615bis', 'garante'],
  '''
# Registrare una conversazione di nascosto è legale? Le regole e le prove

**È una delle domande più frequenti di chi pensa di rivolgersi a un investigatore. La risposta dipende da una cosa sola: se partecipi alla conversazione oppure no. Con la sentenza 36747 del 2003 le Sezioni Unite della Cassazione hanno stabilito che la registrazione fatta da uno degli interlocutori non è un’intercettazione, anche se gli altri non lo sanno.**

## Cosa puoi fare e cosa no

| Situazione | È lecito? |
|---|---|
| Registri una telefonata o un incontro a cui partecipi | sì |
| Registri una riunione di lavoro in cui sei presente | sì, ma attenzione a come la usi |
| Lasci un registratore acceso dove non sei | no, è intercettazione (art. 617 c.p.) |
| Nascondi microfoni o telecamere in casa altrui | no, è interferenza illecita (art. 615-bis c.p.) |
| Entri nel telefono di un altro per leggere i messaggi | no, è accesso abusivo (art. 615-ter c.p.) |

## E l’investigatore?

Anche l’investigatore privato **non può intercettare**: la licenza non gli dà nessun potere in più su conversazioni e comunicazioni altrui. Può osservare e documentare in luoghi pubblici, e farlo in modo che le prove reggano in giudizio. Chi propone intercettazioni o microspie sta proponendo un reato.

## Come usare una registrazione

Conserva il **file originale**, senza tagli o modifiche, con data e dispositivo. Consegnalo all’avvocato: è lui a valutare se e come produrlo. Diffonderla, per esempio sui social, è un’altra cosa e può esporti a responsabilità per violazione della privacy.
''')

g('indagini-online-cosa-e-lecito', 'Indagini online e social: cosa è lecito cercare su una persona',
  'Le informazioni che una persona pubblica liberamente online si possono consultare. Entrare in account altrui è accesso abusivo (art. 615-ter c.p.), creare un profilo falso per ingannare qualcuno può essere sostituzione di persona (art. 494 c.p.), e raccogliere dati personali senza una finalità lecita viola il GDPR.',
  'legge', 'Indagini online',
  {'Lecito': 'consultare contenuti pubblici, registri pubblici, notizie', 'Reato': 'accedere ad account altrui (art. 615-ter c.p.)', 'Profili falsi': 'possibile sostituzione di persona (art. 494 c.p.)', 'Dati personali': 'solo per finalità lecite e pertinenti (GDPR)'},
  [('Un investigatore può accedere ai profili privati di una persona?', 'No. Può consultare solo quello che è pubblico. Entrare in un account con credenziali altrui o aggirando le protezioni è accesso abusivo a un sistema informatico.'),
   ('Le foto pubblicate su Instagram valgono come prova?', 'Possono essere utili, se raccolte correttamente: data, link, autore. L’investigatore le documenta in modo che l’avvocato possa produrle; la valutazione spetta al giudice.'),
   ('Posso chiedere a un investigatore di scoprire chi c’è dietro un profilo falso?', 'Può raccogliere elementi leciti; per identificare l’utente di solito servono una denuncia e le richieste dell’autorità giudiziaria alla piattaforma.')],
  ['cp615ter', 'cp494', 'gdpr', 'garante'],
  '''
# Indagini online e social: cosa è lecito cercare su una persona

**Molte indagini oggi partono da internet: profili social, siti, annunci, registri pubblici. Una parte di questo lavoro è lecita e utile; un’altra parte è reato, anche se tecnicamente facile. La linea passa tra ciò che una persona ha reso pubblico e ciò che ha protetto.**

## Cosa si può fare

- Consultare **contenuti pubblici**: post, foto, commenti visibili a tutti.
- Consultare **registri pubblici**: Camera di Commercio, catasto e conservatoria, albi professionali.
- Cercare **notizie** e pubblicazioni.
- Documentare quanto trovato con data, indirizzo della pagina e acquisizione completa.

## Cosa non si può fare

| Condotta | Norma |
|---|---|
| Accedere a un account con password altrui o aggirando protezioni | art. 615-ter c.p., accesso abusivo |
| Creare un profilo fingendosi un’altra persona per ottenere informazioni | art. 494 c.p., sostituzione di persona |
| Installare app spia sul telefono di qualcuno | artt. 615-ter e 617-bis c.p. |
| Raccogliere e conservare dati senza una finalità lecita | GDPR |

## Il valore delle prove online

Una schermata da sola si contesta facilmente. L’investigatore acquisisce le pagine in modo **verificabile**, con data e indirizzo, e le inserisce nella relazione. L’avvocato decide come usarle.

## Quando serve l’autorità

Per sapere chi c’è dietro un profilo anonimo, o per ottenere dati dalle piattaforme, serve quasi sempre una **denuncia**: le piattaforme rispondono alle richieste dell’autorità giudiziaria, non a quelle dei privati.
''')

g('investigatore-privato-e-forze-dell-ordine', 'Investigatore privato o forze dell’ordine: a chi rivolgersi e quando',
  'L’investigatore privato raccoglie prove per un interesse privato, con licenza del Prefetto (art. 134 TULPS), ma non ha poteri di polizia: non perquisisce, non accede alle banche dati delle forze dell’ordine, non intercetta. Per un reato in corso o un pericolo si chiamano Polizia o Carabinieri.',
  'generale', 'Investigatore o polizia',
  {'Investigatore': 'prove per un interesse privato, con incarico scritto', 'Poteri di polizia': 'nessuno', 'Banche dati delle forze dell’ordine': 'non accessibili', 'Pericolo o reato in corso': '112'},
  [('Posso rivolgermi a un investigatore invece di denunciare?', 'Le due cose non si escludono: l’investigatore può raccogliere elementi utili, ma la denuncia la ricevono Polizia, Carabinieri o Procura. Se c’è un pericolo, chiama subito il 112.'),
   ('L’investigatore può fare indagini durante un processo penale?', 'Sì, se lo incarica l’avvocato della difesa: sono le indagini difensive previste dal codice di procedura penale (art. 327-bis).'),
   ('L’investigatore può fermare qualcuno?', 'No: non ha poteri di polizia. Come qualsiasi cittadino può solo, nei casi di flagranza previsti dalla legge, intervenire nei limiti dell’arresto da parte dei privati.')],
  ['tulps134', 'cpp327bis', 'garante'],
  '''
# Investigatore privato o forze dell’ordine: a chi rivolgersi e quando

**Investigatore privato e forze dell’ordine non fanno lo stesso lavoro. Polizia e Carabinieri indagano sui reati per conto dello Stato, con poteri che nessun privato ha. L’investigatore, autorizzato dal Prefetto (art. 134 TULPS), raccoglie informazioni e prove per un interesse privato: tuo, della tua azienda o del tuo avvocato.**

## Le differenze

| | Forze dell’ordine | Investigatore privato |
|---|---|---|
| Per chi lavora | lo Stato, la Procura | un cliente, con incarico scritto |
| Poteri | perquisizioni, sequestri, intercettazioni autorizzate | nessuno |
| Banche dati riservate | sì | no |
| Costo | nessuno | a preventivo |
| Quando | reati, pericolo | prove per cause civili, lavoro, famiglia, difesa |

## Quando chiamare il 112

Se c’è un **pericolo** per te o per altri, un reato in corso, una persona scomparsa: non serve un investigatore, serve il 112. La denuncia di un reato si presenta a Polizia, Carabinieri o in Procura.

## Quando serve l’investigatore

- Per raccogliere prove in una **causa civile**: separazione, affidamento, assegno.
- Per accertare **illeciti di dipendenti** o concorrenti.
- Per **rintracciare** un debitore o verificare un’azienda.
- Per le **indagini difensive** in un processo penale, su incarico dell’avvocato.

## Insieme

Spesso le due strade si incrociano: l’investigatore documenta, l’avvocato valuta e, se ci sono reati, presenta la denuncia con gli elementi raccolti.
''')

if __name__ == '__main__':
    for x in G:
        meta = {k: x[k] for k in ('titolo', 'descrizione', 'tema', 'breve', 'dati', 'faq', 'fonti')}
        meta['slug'] = x['slug']
        scrivi('guide', x['slug'], meta, x['corpo'])
    for x in S:
        meta = {k: x[k] for k in ('titolo', 'descrizione', 'tema', 'breve', 'dati', 'faq', 'fonti')}
        meta['slug'] = x['slug']
        meta['icona'] = {'famiglia': 'persona', 'lavoro': 'edificio', 'persone': 'mappa', 'tecnica': 'scudo', 'legge': 'documento'}[x['tema']]
        meta['luogo'] = x['breve'].lower()
        scrivi('attivita', x['slug'], meta, x['corpo'])
    print(len(G), 'guide,', len(S), 'schede')
