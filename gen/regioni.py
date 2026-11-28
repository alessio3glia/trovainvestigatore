# Pagine regione (/regioni/<regione>): Prefetture competenti, numeri Federpol dove pubblicati,
# elenchi ufficiali delle Prefetture, città con le pagine per tipo di indagine. Uso: python3 gen/regioni.py
import glob, os, re, hashlib
from comune import scrivi, fonti, APRIRE
from citta import citta, FEDERPOL_REG, FEDERPOL_CITTA, ELENCHI, leggi, SCHEDE

SLUG = lambda r: re.sub(r'[^a-z]+', '-', r.lower().replace('’', '-')).strip('-')
PREP = {'Lazio': 'nel Lazio', 'Veneto': 'in Veneto', 'Piemonte': 'in Piemonte', 'Molise': 'in Molise', 'Trentino-Alto Adige': 'in Trentino-Alto Adige',
        'Friuli-Venezia Giulia': 'in Friuli-Venezia Giulia', 'Marche': 'nelle Marche', 'Abruzzo': 'in Abruzzo', 'Valle d’Aosta': 'in Valle d’Aosta'}
SPECIALE = {'Valle d’Aosta': 'In Valle d’Aosta le funzioni del Prefetto le svolge il Presidente della Regione: è la Presidenza della Regione a rilasciare la licenza agli istituti di investigazione.',
            'Trentino-Alto Adige': 'In Trentino-Alto Adige non ci sono Prefetture: le funzioni prefettizie, compresa la licenza agli investigatori, spettano ai Commissariati del Governo di Trento e di Bolzano.'}

def main():
    tutte = sorted(os.path.basename(p)[:-3] for p in glob.glob(os.path.join(APRIRE, 'luoghi', '*.md')))
    schede = sorted((leggi(p)[0] for p in glob.glob(os.path.join(SCHEDE, '*.md'))), key=lambda m: m['breve'])
    per = {}
    for cs in tutte:
        c = citta(cs)
        per.setdefault(c['regione'], []).append(c)
    for R, cc in sorted(per.items()):
        rs = SLUG(R)
        P = PREP.get(R, 'in ' + R)
        sale = [0]
        def v(*x):
            sale[0] += 1
            return x[int(hashlib.md5(f'{rs}{sale[0]}'.encode()).hexdigest(), 16) % len(x)]
        uffici = sorted({c['ufficio'] for c in cc})
        el = [(c, ELENCHI[c['slug']]) for c in cc if c['slug'] in ELENCHI]
        corpo = [f'# Investigatore privato {P}',
                 f'**Per lavorare {P} un investigatore privato ha bisogno della licenza del Prefetto (art. 134 TULPS), rilasciata dalla Prefettura della provincia in cui ha sede l’istituto. '
                 + (f'Il D.M. 269/2010 stabilisce requisiti e tipi di indagine autorizzabili, uguali in tutta Italia.**' if R not in SPECIALE else SPECIALE[R] + '**')]
        if R in FEDERPOL_REG:
            corpo += [v(f'## Quanti investigatori ci sono {P}', '## I numeri del settore', f'## Il settore {P} in cifre'),
                      f'Secondo l’Osservatorio Federpol, nel triennio 2021-2023 i titolari di licenza investigativa {P} erano {FEDERPOL_REG[R]}.'
                      + ''.join(' ' + FEDERPOL_CITTA[c['slug']] for c in cc if c['slug'] in FEDERPOL_CITTA)]
        if el:
            righe = '\n'.join(f'| [{c["nome"]}](/citta/{c["slug"]}) | {n} | [elenco della Prefettura]({u}), {d} |' for c, (n, d, u) in el)
            corpo += [v('## Gli elenchi ufficiali delle Prefetture', f'## Gli istituti autorizzati {P}', '## Quanti istituti risultano negli elenchi'),
                      v('Alcune Prefetture pubblicano l’elenco degli istituti autorizzati della provincia. Questi sono i numeri che risultano:',
                        'Dove la Prefettura pubblica l’elenco degli istituti autorizzati, il numero è questo:',
                        'Gli elenchi pubblicati dalle Prefetture della regione riportano:'),
                      '| Provincia | Istituti | Fonte |\n|---|---|---|\n' + righe]
        corpo += [v(f'## Chi rilascia la licenza {P}', '## Le Prefetture competenti', '## Dove si verifica la licenza'),
                  v('La licenza va chiesta alla Prefettura della provincia della sede. Per le città di questa regione:',
                    'Ogni istituto dipende dalla Prefettura della provincia in cui ha la sede. Nelle città della regione:',
                    'Per verificare un istituto chiedi gli estremi della licenza e controlla che sia stata rilasciata da:'),
                  '\n'.join(f'- [{c["nome"]}](/citta/{c["slug"]}): {c["ufficio"]}' for c in cc)]
        corpo += [v('## Per tipo di indagine', '## Le indagini più richieste', '## Cosa può fare un investigatore'),
                  v(f'Le regole su cosa è lecito sono nazionali e valgono anche {P}:', 'Ogni tipo di indagine ha limiti precisi, uguali in tutta Italia:', 'Le schede con norme, prove e limiti:'),
                  '\n'.join(f'- [{m["breve"]} {cc[i % len(cc)]["A"]}](/indagini/{m["slug"]}/{cc[i % len(cc)]["slug"]})' for i, m in enumerate(sorted(schede, key=lambda m: hashlib.md5((rs + m['slug']).encode()).hexdigest()))),
                  v(f'## Cerchi un investigatore {P}?', '## Ti mettiamo in contatto', '## Come funziona'),
                  v(f'Noi non svolgiamo indagini: indicaci città e tipo di indagine e selezioniamo per te istituti autorizzati che operano {P}. Nel modulo solo i tuoi dati.',
                    'Il contatto è gratuito e senza impegno: ti ricontatta un istituto con licenza del Prefetto verificata, con un preventivo. L’incarico lo firmi direttamente con l’istituto.',
                    'Compila il modulo con i tuoi dati e il tipo di indagine. Non inserire dati della persona da controllare: servono solo all’istituto, con un incarico scritto.')]
        dati = {'Regione': R, 'Città con pagina': str(len(cc)), 'Licenza': 'Prefetto della provincia (art. 134 TULPS)' if R not in SPECIALE else ('Presidente della Regione' if 'Aosta' in R else 'Commissariati del Governo di Trento e Bolzano')}
        if R in FEDERPOL_REG: dati['Titolari di licenza (Federpol 2021-2023)'] = str(FEDERPOL_REG[R])
        faq = [{'d': f'Chi rilascia la licenza agli investigatori privati {P}?', 'r': (SPECIALE[R] if R in SPECIALE else 'La Prefettura della provincia in cui ha sede l’istituto, secondo l’art. 134 del TULPS.')}]
        if R in FEDERPOL_REG:
            faq.append({'d': f'Quanti investigatori privati ci sono {P}?', 'r': f'Secondo l’Osservatorio Federpol, nel triennio 2021-2023 erano {FEDERPOL_REG[R]} i titolari di licenza investigativa {P}.'})
        fnt = fonti('tulps134', 'dm269') + (fonti('federpol') if R in FEDERPOL_REG else []) + [{'nome': f'Prefettura, elenco istituti di investigazione: {c["nome"]}', 'url': u} for c, (_, _, u) in el]
        meta = dict(titolo=f'Investigatore privato {P}: licenze, Prefetture e città', descrizione=f'Investigatori privati {P}: chi rilascia la licenza, ' + ('quanti sono secondo Federpol, ' if R in FEDERPOL_REG else '') + f'le Prefetture competenti e le pagine per {len(cc)} città.',
                    luogo=R, breve=P, tema='regione', dati=dati, faq=faq, fonti=fnt, citta=[c['slug'] for c in cc])
        scrivi('regioni', rs, meta, '\n\n'.join(corpo))
    print(len(per), 'regioni')

if __name__ == '__main__':
    main()
