# Shared parts of the Dutch generic [G] guides (4 Dec 2026). No law is stated here; Dutch law only via the RI&E guide.
from country_guides_texts import ul, p, a
def ol(items): return '<ol>' + ''.join(f'<li>{i}</li>' for i in items) + '</ol>'
RIE = '/nl/rie-risico-inventarisatie-en-evaluatie/'
PAGES = {
 'inspectierapport-sjabloon': 'Inspectierapport sjabloon',
 'vgm-veiligheidsrondgang-checklist': 'VGM veiligheidsrondgang checklist',
 'dagrapport-bouwplaats': 'Dagrapport bouwplaats',
 'opleverpuntenlijst': 'Opleverpuntenlijst',
 'voertuigcontrole-bedrijfsauto-sjabloon': 'Voertuigcontrole bedrijfsauto sjabloon',
}
def lnk(slug): return a(f'/nl/{slug}/', PAGES[slug]).replace(' rel="noopener"', '')
PRICE = '<p>14 dagen gratis, zonder kaart. Daarna [[price:month]] per telefoonnummer per maand, of [[price:year]] per jaar vooruit (2 maanden gratis). Geen contract.</p>'
def more(me):
    items = [f'<a href="/nl/">Terug naar de startpagina van Quickler</a>', f'<a href="{RIE}">RI&E: de complete gids voor kleine werkgevers</a>']
    items += [lnk(s) for s in PAGES if s != me]
    return '<p>Meer in het Nederlands:</p>' + ul(items)
def base(slug, **kw):
    d = dict(slug=slug, locale='nl_NL', htmllang='nl', home='/nl/', homeLabel='Terug naar de startpagina van Quickler',
        tg='/nl/', tgLabel='WhatsApp of Telegram', day='Bijgewerkt op 4 december 2026', inshort='Kort samengevat', guide='De volledige gids',
        faqlabel='Veelgestelde vragen', ledeQ='Het antwoord', introQ='Over deze pagina', takeQ='Te doen')
    d['more'] = more(slug); d.update(kw); return d
RIEL = a(RIE, 'de gids over de RI&E').replace(' rel="noopener"', '')
