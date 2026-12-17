# Shared parts of the German law guides (5 Dec 2026). Each guide: scripts/country_guides_de_<key>.py exposing GUIDE.
# Reviewed source notes: areas/website/country-notes/de-*.md and de-l1-review.md. Links on /de/ pages stay inside /de/
# (official sources outside quickler.co are fine).
from country_guides_texts import ul, p, a
def ol(items, start=1): return (f'<ol start="{start}">' if start != 1 else '<ol>') + ''.join(f'<li>{i}</li>' for i in items) + '</ol>'
def il(href, label): return f'<a href="{href}">{label}</a>'  # internal link, no rel

GII = 'https://www.gesetze-im-internet.de'
def gii(path, label): return a(f'{GII}/{path}', label)

# The five guides (slug -> link text). Cross-links use these only.
GUIDES = {
 'gefaehrdungsbeurteilung': 'Gefährdungsbeurteilung nach Arbeitsschutzgesetz',
 'gefaehrdungsbeurteilung-gefahrstoffe-sicherheitsdatenblatt': 'Gefährdungsbeurteilung für Gefahrstoffe mit dem Sicherheitsdatenblatt',
 'gefahrstoffverzeichnis': 'Gefahrstoffverzeichnis',
 'dguv-v3-pruefung-elektrische-anlagen': 'Prüfung elektrischer Anlagen und Betriebsmittel nach DGUV Vorschrift 3',
 'ortsveraenderliche-elektrische-geraete-pruefen': 'Ortsveränderliche elektrische Geräte prüfen',
}
# Batch 2 (5 Dec 2026, review log de-l2-review.md). Kept apart so the batch 1 pages stay unchanged;
# batch 2 pages list all ten guides under "Mehr auf Deutsch".
GUIDES_L2 = {
 'unterweisung-arbeitsschutz': 'Unterweisung der Beschäftigten im Arbeitsschutz',
 'pruefung-von-arbeitsmitteln-betrsichv': 'Prüfung von Arbeitsmitteln nach Betriebssicherheitsverordnung',
 'brandschutz-checkliste': 'Brandschutz im Betrieb: Checkliste',
 'erste-hilfe-im-betrieb-ersthelfer': 'Erste Hilfe im Betrieb: Ersthelfer, Verbandkasten, Verbandbuch',
 'leitern-und-tritte-pruefen': 'Leitern und Tritte prüfen',
}
# Batch 3 (5 Dec 2026, review log de-l3-review.md).
GUIDES_L3 = {
 'gabelstapler-pruefung-flurfoerderzeuge': 'Gabelstapler und Flurförderzeuge prüfen',
 'fahrzeugpruefung-dguv-vorschrift-70': 'Fahrzeuge prüfen nach DGUV Vorschrift 70',
 'legionellenpruefung-trinkwasserverordnung': 'Legionellenprüfung nach Trinkwasserverordnung',
 'haccp-temperaturkontrolle-lebensmittelhygiene': 'HACCP und Temperaturkontrolle in der Lebensmittelhygiene',
 'belehrung-infektionsschutzgesetz-43': 'Belehrung nach § 43 Infektionsschutzgesetz',
}
# Batch 4 (5 Dec 2026, review log de-l4-review.md).
GUIDES_L4 = {
 'aufzugsanlagen-pruefung-betrsichv': 'Aufzugsanlagen prüfen nach Betriebssicherheitsverordnung',
 'mutterschutz-gefaehrdungsbeurteilung': 'Mutterschutz im Betrieb: Gefährdungsbeurteilung, Meldung und Fristen',
 'baustellenverordnung-sige-plan-vorankuendigung': 'Baustellenverordnung: Vorankündigung, SiGe-Plan und Koordinator',
 'regalpruefung-lagereinrichtungen': 'Regalprüfung: Regale und Lagereinrichtungen prüfen',
 'arbeitsmedizinische-vorsorge-arbmedvv': 'Arbeitsmedizinische Vorsorge nach ArbMedVV',
}
# Batch 5 (5 Dec 2026, review logs de-l5-review-*.md).
GUIDES_L5 = {
 'laerm-und-vibrationen-laermvibrationsarbschv': 'Lärm und Vibrationen am Arbeitsplatz: Messung, Gehörschutz, Lärmbereiche',
 'arbeitszeit-aufzeichnen-arbzg-milog': 'Arbeitszeit aufzeichnen: ArbZG, MiLoG und Zeiterfassung',
 'psa-persoenliche-schutzausruestung-bereitstellen': 'Persönliche Schutzausrüstung (PSA) im Betrieb: Auswahl, Bereitstellung, Unterweisung',
 'bildschirmarbeit-arbstaettv-anhang-6': 'Bildschirmarbeit und Büroarbeitsplätze nach ArbStättV',
 'betriebsarzt-fachkraft-arbeitssicherheit-asig-dguv-v2': 'Betriebsarzt und Fachkraft für Arbeitssicherheit: ASiG und DGUV Vorschrift 2',
}
# Batch 6 (5 Dec 2026, review logs de-l6-review-*.md).
GUIDES_L6 = {
 'jugendarbeitsschutz-jarbschg-nachweise': 'Jugendarbeitsschutz im Betrieb: Verzeichnis, Untersuchungsbescheinigungen, Unterweisung, Arbeitszeit, Aushang',
 'druckbehaelter-druckluft-pruefung-betrsichv': 'Druckbehälter und Druckluftanlagen prüfen: Zuständigkeit, Fristen, Bescheinigungen',
 'explosionsschutzdokument-gefstoffv': 'Explosionsschutzdokument: Inhalt, Zonen, Prüfung auf Explosionssicherheit, Fristen',
 'krane-anschlagmittel-pruefung': 'Krane, Lastaufnahmemittel und Anschlagmittel prüfen: Fristen, Zuständigkeit, Nachweis',
 'biostoffe-biostoffverordnung-betriebsanweisung': 'Biologische Arbeitsstoffe: Gefährdungsbeurteilung, Betriebsanweisung, Unterweisung, Vorsorge',
}
ALL_GUIDES = {**GUIDES, **GUIDES_L2, **GUIDES_L3, **GUIDES_L4, **GUIDES_L5, **GUIDES_L6}
def gl(slug, label=None): return il(f'/de/{slug}/', label or ALL_GUIDES[slug])

PRICE = '14 Tage kostenlos testen, ohne Karte. Danach [[price:month]] pro Telefonnummer und Monat oder [[price:year]] pro Jahr im Voraus (2 Monate geschenkt). Kein Vertrag.'

def more(me):
    items = [il('/de/', 'Zurück zur Startseite von Quickler'), il('/de/leitfaeden/', 'Alle Leitfäden auf Deutsch')]
    items += [gl(s) for s in ALL_GUIDES if s != me]
    return '<p>Mehr auf Deutsch:</p>' + ul(items)

def base(slug, **kw):
    d = dict(slug=slug, locale='de_DE', htmllang='de', home='/de/', homeLabel='Zurück zur Startseite von Quickler',
        tg='/de/', tgLabel='WhatsApp oder Telegram', day='Aktualisiert am 5. Dezember 2026', eyebrow='Leitfaden · Arbeitsschutz',
        inshort='Kurz gesagt', guide='Der ausführliche Leitfaden', faqlabel='Häufige Fragen', ledeQ='Die Antwort',
        introQ='Über diese Seite', takeQ='Zu erledigen', modified='2026-12-05', published='2026-12-05')
    d['more'] = more(slug); d.update(kw); return d

# "Das Problem" and "So löst Quickler das" panels (17 Dec 2026, Philip 11:52 and 12:10). Rules: areas/website/plans/guide-solution-standard.md.
# s1 and s4 are written per page; s2, s3, s5 take a page-specific first part and the fixed Quickler sentences after it.
def solve(G, ptitle, ptext, stitle, s1, s2, s3, s4, s5, closing):
    G['problem'] = {'eyebrow': 'Das Problem', 'heading': ptitle, 'html': '<p>' + ptext + '</p>'}
    steps = [
      '<strong>Den Check einmal einrichten.</strong> ' + s1,
      '<strong>An die richtige Person senden.</strong> ' + s2 + ' Wer nicht geantwortet hat, wird auf WhatsApp nachgefasst, und Ihre Vorgesetzten bekommen eine E-Mail, wenn das Nachfassen rausgeht.',
      '<strong>Die Person vor Ort antwortet in WhatsApp oder Telegram.</strong> ' + s3 + ' Nach jeder Nachricht zeigt Quickler, was noch nicht erwähnt wurde. Nichts wird abgelegt, bis die Person „fertig“ sagt.',
      '<strong>Das Protokoll hält die Antworten fest.</strong> ' + s4,
      '<strong>Übergeben.</strong> ' + s5]
    G['solve'] = {'eyebrow': 'So löst Quickler das', 'heading': stitle, 'html': ol(steps) +
      '<p>Was es spart, ist das Schreiben des Berichts. Ein Kunde hat gemessen, dass sein Aufwand nach einem Betriebsbesuch von 1 bis 2 Stunden am Schreibtisch auf 12 bis 22 Minuten zum Durchsehen und Abschicken gesunken ist. Quickler hält fest, was Ihr Team ihm sagt. ' + closing + '</p>'}
    return G
