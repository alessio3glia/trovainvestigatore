# Strumenti comuni ai generatori di trovainvestigatore.com: scrittura dei file Markdown e fonti.
import os, yaml
QUI = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.join(QUI, '..', 'content')
OGGI = '2026-11-28'
APRIRE = os.path.join(QUI, '..', '..', 'aprireattivita', 'content')

def scrivi(cartella, slug, meta, corpo):
    os.makedirs(os.path.join(CONTENT, cartella), exist_ok=True)
    meta = dict(meta)
    meta.setdefault('pubblicato', OGGI)
    meta.setdefault('aggiornato', OGGI)
    fm = yaml.safe_dump(meta, allow_unicode=True, sort_keys=False, width=1000)
    with open(os.path.join(CONTENT, cartella, slug + '.md'), 'w') as f:
        f.write('---\n' + fm + '---\n\n' + corpo.strip() + '\n')

NT = 'https://www.normattiva.it/uri-res/N2Ls?urn:nir:'
F = {
    'tulps134': ('R.D. 18 giugno 1931, n. 773 (TULPS), art. 134', NT + 'stato:regio.decreto:1931-06-18;773~art134'),
    'dm269': ('D.M. 1 dicembre 2010, n. 269 (requisiti degli istituti di investigazione privata)', 'https://prefettura.interno.gov.it/sites/default/files/57/2024-01/d.m._n._269_2010_emendato.pdf'),
    'garante': ('Garante privacy, regole deontologiche per investigazioni difensive o per far valere un diritto in sede giudiziaria (provv. 512/2018)', 'https://garanteprivacy.it/garante/doc.jsp?ID=9069653'),
    'statuto': ('Legge 20 maggio 1970, n. 300 (Statuto dei lavoratori), artt. 2-3', NT + 'stato:legge:1970-05-20;300'),
    'cass4038': ('Studio Cataldi, Cassazione n. 4038/2024 sulle foto dell’investigatore come prova', 'https://www.studiocataldi.it/articoli/46470-le-foto-dell-investigatore-privato-sono-prova-dell-infedelta-coniugale.asp'),
    'edotto_lav': ('Edotto, Cassazione ordinanze 2565 e 3607 del 2025 sui controlli investigativi sul lavoro', 'https://edotto.com/articolo/controlli-investigativi-sul-lavoro-la-cassazione-chiarisce-quando-sono-legittimi'),
    'cp615bis': ('Codice penale, art. 615-bis (interferenze illecite nella vita privata)', NT + 'stato:regio.decreto:1930-10-19;1398~art615bis'),
    'cp617': ('Codice penale, art. 617-bis (installazione di apparecchiature per intercettare)', NT + 'stato:regio.decreto:1930-10-19;1398~art617bis'),
    'cp615ter': ('Codice penale, art. 615-ter (accesso abusivo a un sistema informatico)', NT + 'stato:regio.decreto:1930-10-19;1398~art615ter'),
    'cpp327bis': ('Codice di procedura penale, art. 327-bis (attività investigativa del difensore)', NT + 'stato:decreto.del.presidente.della.repubblica:1988-09-22;447~art327bis'),
    'cpc116': ('Codice di procedura civile, art. 116 (valutazione delle prove)', NT + 'stato:regio.decreto:1940-10-28;1443~art116'),
    'cc2712': ('Codice civile, art. 2712 (riproduzioni meccaniche)', NT + 'stato:regio.decreto:1942-03-16;262~art2712'),
    'cc151': ('Codice civile, art. 151 (separazione e addebito)', NT + 'stato:regio.decreto:1942-03-16;262~art151'),
    'gdpr': ('Regolamento (UE) 2016/679 (GDPR)', 'https://eur-lex.europa.eu/legal-content/IT/TXT/?uri=CELEX:32016R0679'),
    'cp612bis': ('Codice penale, art. 612-bis (atti persecutori)', NT + 'stato:regio.decreto:1930-10-19;1398~art612bis'),
    'cp642': ('Codice penale, art. 642 (fraudolento danneggiamento dei beni assicurati)', NT + 'stato:regio.decreto:1930-10-19;1398~art642'),
    'su32198': ('Studio Cataldi, Cassazione Sezioni Unite n. 32198/2021 su nuova convivenza e assegno di divorzio', 'https://www.studiocataldi.it/articoli/43170-cassazione-si-all-assegno-di-divorzio-anche-se-l-ex-convive-con-un-altro.asp'),
    'su36747': ('Cassazione penale, Sezioni Unite, sentenza n. 36747 del 24 settembre 2003 (massima)', 'https://brocardi.it/massimario/13065.html'),
    'cass17004': ('Edotto, Cassazione ord. n. 17004 del 20 giugno 2024: agenzie investigative e controllo del lavoratore', 'https://edotto.com/articolo/no-a-agenzie-investigative-per-controllare-ladempimento-del-lavoratore'),
    'cp494': ('Codice penale, art. 494 (sostituzione di persona)', NT + 'stato:regio.decreto:1930-10-19;1398~art494'),
    'cp617b': ('Codice penale, art. 617 (cognizione, interruzione o impedimento illeciti di comunicazioni)', NT + 'stato:regio.decreto:1930-10-19;1398~art617'),
    'prezzi': ('BusinessOnline, quanto costa un investigatore privato (aggiornato 10/08/2025)', 'https://www.businessonline.it/articoli/quanto-costa-un-investigatore-privato-spesa-media-e-costi-al-giorno-o-a-settimana.html'),
    'federpol': ('AGI, dati dell’Osservatorio Federpol 2021-2023 (26/02/2026)', 'https://www.agi.it/cronaca/news/2026-02-26/perche-italiani-contattano-detective-35807388/'),
    'prefettura': ('Ministero dell’Interno, Prefetture: istituti di investigazione privata', 'https://prefettura.interno.gov.it/'),
}

def fonti(*k):
    return [{'nome': F[x][0], 'url': F[x][1]} for x in k]
