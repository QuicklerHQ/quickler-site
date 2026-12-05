# Shared parts of the Italian law guides (5 Dec 2026). Each guide: scripts/country_guides_it_<key>.py exposing GUIDE.
# Reviewed source notes: areas/website/country-notes/it-*.md, review log it-l1-review.md. Links on /it/ pages stay inside /it/
# (official sources outside quickler.co are fine).
from country_guides_texts import ul, p, a
def ol(items, start=1): return (f'<ol start="{start}">' if start != 1 else '<ol>') + ''.join(f'<li>{i}</li>' for i in items) + '</ol>'
def table(head, rows):  # max 4 short columns (batch 2, 5 Dec 2026); must not scroll sideways at 390 px
    assert len(head) <= 4 and all(len(r) == len(head) for r in rows)
    return ('<table><thead><tr>' + ''.join(f'<th>{h}</th>' for h in head) + '</tr></thead><tbody>'
            + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows) + '</tbody></table>')
def il(href, label): return f'<a href="{href}">{label}</a>'  # internal link, no rel

NRM = 'https://www.normattiva.it/uri-res/N2Ls?urn:nir:'
def nrm(urn, label): return a(NRM + urn, label)
def d81(n, label=None): return nrm(f'stato:decreto.legislativo:2008-04-09;81~art{n}', label or f'art. {n} D.Lgs. 81/2008')

# The live DVR guide plus the law guides (batches 2, 3, 4 and 5 added 5 Dec 2026, it-l2-review.md, it-l3-review.md) (slug -> link text). Cross-links use these only.
GUIDES = {
 'dvr-documento-valutazione-rischi': 'DVR, documento di valutazione dei rischi',
 'verifica-impianti-messa-a-terra-dpr-462': 'Verifica degli impianti di messa a terra (D.P.R. 462/2001)',
 'verifiche-attrezzature-di-lavoro-art-71': 'Controlli e verifiche delle attrezzature di lavoro (art. 71)',
 'primo-soccorso-aziendale-dm-388': 'Primo soccorso aziendale (D.M. 388/2003)',
 'duvri-appalti-art-26': 'DUVRI e appalti (art. 26)',
 'formazione-sicurezza-lavoratori-art-37': 'Formazione dei lavoratori sulla sicurezza (art. 37)',
 'antincendio-controllo-manutenzione-dm-1-settembre-2021': 'Controllo e manutenzione antincendio (D.M. 1 settembre 2021)',
 'gestione-emergenze-antincendio-dm-2-settembre-2021': 'Gestione delle emergenze e addetti antincendio (D.M. 2 settembre 2021)',
 'haccp-igiene-alimenti-reg-852-2004': 'HACCP e igiene degli alimenti (Reg. CE 852/2004)',
 'legionella-valutazione-rischio-linee-guida': 'Legionella: valutazione del rischio e Linee guida 2015',
 'cantiere-notifica-preliminare-psc-pos': 'Cantieri: notifica preliminare, PSC e POS (Titolo IV)',
 'abilitazione-operatori-carrelli-elevatori-accordo-stato-regioni': 'Abilitazione degli operatori di carrelli elevatori (Accordo 2025)',
 'sorveglianza-sanitaria-medico-competente-art-41': 'Sorveglianza sanitaria e medico competente (art. 41)',
 'denuncia-infortunio-inail-dpr-1124-art-53': 'Denuncia di infortunio all\'INAIL (D.P.R. 1124/1965, art. 53)',
 'veicoli-aziendali-revisione-controlli-codice-della-strada': 'Veicoli aziendali: revisione e controlli (Codice della strada)',
 'dpi-dispositivi-protezione-individuale-art-74-79': 'DPI, dispositivi di protezione individuale (art. 74-79)',
 'rumore-e-vibrazioni-art-187-205': 'Rumore e vibrazioni (art. 180-205)',
 'movimentazione-manuale-dei-carichi-art-167-171': 'Movimentazione manuale dei carichi (art. 167-171)',
 'videoterminali-art-172-178': 'Videoterminali (art. 172-178)',
 'rifiuti-registro-carico-scarico-fir-rentri': 'Rifiuti: registro di carico e scarico, FIR e RENTRI',
 'spazi-confinati-dpr-177-2011': 'Spazi confinati e ambienti sospetti di inquinamento (D.P.R. 177/2011)',
 'lavori-in-quota-ponteggi-pimus-art-107-140': 'Lavori in quota, scale e ponteggi: PiMUS e verifiche (art. 105-140)',
 'ascensori-verifica-biennale-dpr-162-1999': 'Ascensori e montacarichi: verifica biennale e libretto (D.P.R. 162/1999)',
 'impianti-termici-controllo-manutenzione-dpr-74-2013': 'Impianti termici: libretto, controlli e rapporto di efficienza (D.P.R. 74/2013)',
 'riunione-periodica-sicurezza-art-35': 'Riunione periodica di prevenzione e protezione (art. 35)',
}
def gl(slug, label=None): return il(f'/it/{slug}/', label or GUIDES[slug])
DVR = gl('dvr-documento-valutazione-rischi', 'la nostra guida al DVR')

PRICE = '14 giorni gratis, nessuna carta necessaria. Poi [[price:month]] al mese per numero di telefono, oppure [[price:year]] all\'anno in anticipo (2 mesi gratis). Account dashboard gratuiti illimitati per tutti gli altri.'

def more(me):
    items = [il('/it/', 'Torna alla pagina iniziale di Quickler'), il('/it/guide/', 'Tutte le guide in italiano')]
    items += [gl(s) for s in GUIDES if s != me]
    return '<p>Altre guide in italiano:</p>' + ul(items)

def base(slug, **kw):
    d = dict(slug=slug, locale='it_IT', htmllang='it', home='/it/', homeLabel='Torna alla pagina iniziale di Quickler',
        tg='/it/telegram/', tgLabel='WhatsApp o Telegram', day='Aggiornato il 5 dicembre 2026', eyebrow='Guida · Sicurezza sul lavoro',
        inshort='In breve', guide='La guida completa', faqlabel='Domande frequenti', ledeQ='La risposta',
        introQ='Su questa pagina', takeQ='Da fare', modified='2026-12-05', published='2026-12-05')
    d['more'] = more(slug); d.update(kw); return d

# Sanction amounts (checked by the gate, 5 Dec 2026, it-l1-review.md): the texts on Normattiva print base amounts. For violations
# committed from 6 Oct 2023 the Ispettorato applies base +10% (L. 145/2018 art. 1 c. 445 lett. d n. 2), then the art. 306 c.4-bis ISTAT
# revaluations 9,6% (2013), 1,9% (D.D. INL n. 12/2018) and 15,9% (D.D. n. 111 of 20 Sep 2023), rounding to the cent at each step:
# INL nota prot. 724 of 30 Oct 2023 and prot. 1201 of 10 Nov 2023 (full table), both on ispettorato.gov.it. riv() reproduces the 1201 table;
# 724's own short table differs by a few euro on some rows (e.g. 2.500-6.400: 3.561,44-9.117,29 vs 1201 3.559,60-9.112,57; gate, it-l3-review.md).
# Use RIVAL once in each sanctions panel and RIVAL_SHORT next to any base amount quoted elsewhere (FAQ, worked example).
from decimal import Decimal as _D, ROUND_HALF_UP as _H
def riv(x):
    x = _D(x)
    for f in ('1.096', '1.019', '1.10', '1.159'): x = (x * _D(f)).quantize(_D('0.01'), _H)
    return x
def eur(x):  # Italian format: 1.708,61
    s = f'{_D(x):,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.')
    return s[:-3] if s.endswith(',00') else s
INL724 = a('https://www.ispettorato.gov.it/files/2023/10/inlavoro.INL-DCVIG.REGISTRO-UFFICIALEU.0000724.30-10-2023.pdf', 'nota n. 724 del 30 ottobre 2023')
INL1201 = a('https://www.ispettorato.gov.it/files/2023/11/inlavoro.INL-DCVIG.REGISTRO-UFFICIALEU.0001201.10-11-2023.pdf', 'nota n. 1201 del 10 novembre 2023')
RIVAL = ('Attenzione: gli importi scritti nel decreto sono importi base, non quelli che pagate oggi. La legge di bilancio 2019 li ha aumentati del 10% e l\'' +
         d81(306, 'art. 306, comma 4-bis') + ' li rivaluta ogni cinque anni secondo l\'indice ISTAT: 9,6% dal 2013, 1,9% dal 2018 e 15,9% con il decreto direttoriale n. 111 del 20 settembre 2023. '
         'Per le violazioni commesse dal 6 ottobre 2023 l\'Ispettorato nazionale del lavoro applica gli importi rivalutati (' + INL724 + ' e ' + INL1201 +
         '; le cifre di questa guida sono quelle della tabella completa allegata alla nota n. 1201, mentre la nota n. 724 riportava per alcune voci importi diversi di pochi euro): in pratica circa il 42% in più. Per esempio, un\'ammenda base da 1.200 a 5.200 euro oggi va da ' + eur(riv(1200)) + ' a ' + eur(riv(5200)) + ' euro.')
RIVAL_SHORT = 'importi base del decreto: quelli applicati oggi sono più alti di circa il 42%, vedete il capitolo sulle sanzioni'
