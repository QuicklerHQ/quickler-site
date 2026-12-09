# Shared parts of the French law guides (9 Dec 2026). Each guide: scripts/country_guides_fr_<key>.py exposing GUIDE.
# Sources read on 9 Dec 2026: code.travail.gouv.fr (Code du travail, official text of the ministry), entreprendre.service-public.gouv.fr, inrs.fr.
# Links on /fr/ pages stay inside /fr/ (official sources outside quickler.co are fine).
from country_guides_texts import ul, p, a
def ol(items): return '<ol>' + ''.join(f'<li>{i}</li>' for i in items) + '</ol>'
def il(href, label): return f'<a href="{href}">{label}</a>'
def tbl(head, rows):
    return ('<table><thead><tr>' + ''.join(f'<th>{h}</th>' for h in head) + '</tr></thead><tbody>' +
            ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows) + '</tbody></table>')

CT = 'https://code.travail.gouv.fr/code-du-travail'
def ct(n, label=None): return a(f'{CT}/{n.lower()}', label or f'article {n}')
SP_ERP = a('https://entreprendre.service-public.gouv.fr/vosdroits/F31684', 'Service-Public Entreprendre, règles de sécurité d\'un ERP')
INRS_ELEC = a('https://www.inrs.fr/risques/electriques/reglementation-prevention-risque-electrique.html', 'INRS, réglementation de la prévention du risque électrique')
INRS_EVRP = a('https://www.inrs.fr/demarche/evaluation-risques-professionnels/ce-qu-il-faut-retenir.html', 'INRS, évaluation des risques professionnels')

GUIDES = {
 'document-unique-duerp-obligations': 'Document unique (DUERP) : qui doit le faire, mises à jour, conservation 40 ans',
 'verification-installations-electriques-code-du-travail': 'Vérification des installations électriques : rapports et registre (Code du travail)',
 'registre-securite-incendie-erp-entreprise': 'Registre de sécurité incendie : ERP et entreprise',
}
FEATURES = {
 'fonctionnalites-quickler': 'Toutes les fonctionnalités de Quickler',
 'anomalies-et-liste-de-taches': 'Anomalies et liste de tâches',
 'telecharger-fiches-pdf-word-excel-csv': 'Télécharger les fiches en PDF, Word, Excel ou CSV',
 'votre-propre-format-de-rapport': 'Votre propre format de rapport',
 'photos-placees-automatiquement-bonne-question': 'Photos placées automatiquement à la bonne question',
 'controles-programmes-envoi-immediat-rappels': 'Contrôles programmés, envoi immédiat et rappels',
}
def gl(slug, label=None): return il(f'/fr/{slug}/', label or GUIDES[slug])
def fl(slug, label=None): return il(f'/fr/{slug}/', label or FEATURES[slug])

PRICE = 'Essai gratuit de 14 jours, sans carte. Ensuite [[price:month]] par numéro de téléphone et par mois, ou [[price:year]] par an payés d\'avance (2 mois offerts). Sans engagement.'
NOTLAW = 'Ce guide est une aide pratique, pas un conseil juridique. Les textes changent : vérifiez la version en vigueur avant de vous y fier.'

def more(me):
    items = [il('/fr/', 'Retour à la page d\'accueil de Quickler'), il('/fr/guides/', 'Tous les guides en français')]
    items += [gl(s) for s in GUIDES if s != me]
    items += [fl(s) for s in FEATURES]
    return '<p>Pour aller plus loin :</p>' + ul(items)

def base(slug, **kw):
    d = dict(slug=slug, locale='fr_FR', htmllang='fr', home='/fr/', homeLabel='Retour à la page d\'accueil de Quickler',
        tg='/fr/', tgLabel='WhatsApp ou Telegram', day='Mis à jour le 9 décembre 2026', eyebrow='Guide · Santé et sécurité au travail',
        inshort='En bref', guide='Le guide complet', faqlabel='Questions fréquentes', ledeQ='La réponse',
        introQ='À propos de cette page', takeQ='À faire', modified='2026-12-09', published='2026-12-09')
    d['more'] = more(slug); d.update(kw); return d
