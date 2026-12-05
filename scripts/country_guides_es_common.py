# Shared parts of the Spanish law guides (5 Dec 2026). Each guide: scripts/country_guides_es_<key>.py exposing GUIDE.
# Reviewed source notes: areas/website/country-notes/es-*.md, change log es-l1-review.md. Links on /es/ pages stay inside /es/
# (official sources outside quickler.co, such as boe.es, are fine). The first Spanish guide (evaluación de riesgos) lives in
# scripts/country_guides_es.py and is left unchanged.
from country_guides_texts import ul, p, a
def ol(items, start=1): return (f'<ol start="{start}">' if start != 1 else '<ol>') + ''.join(f'<li>{i}</li>' for i in items) + '</ol>'
def il(href, label): return f'<a href="{href}">{label}</a>'  # internal link, no rel

BOE = 'https://www.boe.es/buscar/act.php?id='
def boe(bid, label, art=None): return a(f'{BOE}{bid}' + (f'#{art}' if art else ''), label)

# Every Spanish guide (slug -> link text). Cross-links use these only.
GUIDES = {
 'evaluacion-de-riesgos-laborales-prl': 'Evaluación de riesgos laborales (Ley 31/1995 y Real Decreto 39/1997)',
 'formacion-e-informacion-prl-trabajadores': 'Formación e información de los trabajadores en prevención de riesgos',
 'mantenimiento-proteccion-contra-incendios': 'Protección contra incendios: mantenimiento, inspección y simulacros',
 'legionela-plan-de-prevencion-y-control': 'Legionela: plan de prevención y control',
 'equipos-de-trabajo-comprobaciones-rd-1215': 'Equipos de trabajo: comprobaciones, mantenimiento y formación',
 'coordinacion-de-actividades-empresariales': 'Coordinación de actividades empresariales',
}
def gl(slug, label=None): return il(f'/es/{slug}/', label or GUIDES[slug])
PRL = gl('evaluacion-de-riesgos-laborales-prl', 'nuestra guía de evaluación de riesgos laborales')
QUIM = il('/es/evaluacion-riesgo-quimico-desde-ficha-de-seguridad/', 'registro de productos químicos desde la ficha de datos de seguridad')

PRICE = '14 días gratis sin tarjeta, después [[price:month]] por número de teléfono al mes, o [[price:year]] al año por adelantado (2 meses gratis). Sin contrato.'

def more(me):
    items = [il('/es/', 'Volver a la página de inicio de Quickler'), il('/es/guias/', 'Todas las guías en español')]
    items += [gl(s) for s in GUIDES if s != me]
    return '<p>Más en español:</p>' + ul(items)

def base(slug, **kw):
    d = dict(slug=slug, locale='es_ES', htmllang='es', home='/es/', homeLabel='Volver a la página de inicio de Quickler',
        tg='/es/telegram/', tgLabel='WhatsApp o Telegram', day='Actualizado el 5 de diciembre de 2026', eyebrow='Guía · Prevención de riesgos',
        inshort='En resumen', guide='La guía completa', faqlabel='Preguntas frecuentes', ledeQ='La respuesta',
        introQ='Sobre esta página', takeQ='Lo que debe hacer', modified='2026-12-05', published='2026-12-05')
    d['more'] = more(slug); d.update(kw); return d
