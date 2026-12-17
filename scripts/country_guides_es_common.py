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
 'obras-de-construccion-libro-de-incidencias-rd-1627': 'Obras de construcción: plan de seguridad, libro de incidencias y libro de subcontratación',
 'lugares-de-trabajo-rd-486-orden-limpieza-botiquin': 'Lugares de trabajo: orden, limpieza, iluminación, temperatura y botiquín',
 'itv-vehiculos-de-empresa-rd-920-2017': 'ITV de vehículos de empresa y furgonetas: frecuencia, defectos y plazos',
 'inspeccion-instalacion-electrica-baja-tension': 'Instalación eléctrica de baja tensión: mantenimiento e inspección',
 'higiene-alimentaria-comercio-minorista-rd-1021-2022': 'Higiene alimentaria en comercio minorista y hostelería: temperaturas, congelación y registros',
 'accidentes-de-trabajo-parte-delta-orden-tas-2926-2002': 'Accidentes de trabajo: parte, Delt@, plazos y registro (Orden TAS/2926/2002 y Orden de 1987)',
 'ascensores-inspecciones-rd-355-2024': 'Ascensores: mantenimiento, inspecciones periódicas y registros (Real Decreto 355/2024)',
 'equipos-a-presion-inspecciones-rd-809-2021': 'Equipos a presión: inspecciones periódicas, niveles A, B y C, y registros (Real Decreto 809/2021)',
 'senalizacion-de-seguridad-rd-485-1997': 'Señalización de seguridad y salud: colores, paneles y vías de evacuación (Real Decreto 485/1997)',
 'epi-equipos-de-proteccion-individual-rd-773-1997': 'Equipos de protección individual (EPI): elegir, entregar, formar y mantener (Real Decreto 773/1997)',
 'ruido-en-el-trabajo-rd-286-2006': 'Ruido en el trabajo: evaluación con medición, protectores auditivos y audiometrías (Real Decreto 286/2006)',
 'agentes-quimicos-peligrosos-rd-374-2001': 'Agentes químicos peligrosos: evaluar, medir, vigilar la salud y preparar emergencias (Real Decreto 374/2001)',
 'manipulacion-manual-de-cargas-rd-487-1997': 'Manipulación manual de cargas: evitar, evaluar, formar y vigilar la salud (Real Decreto 487/1997)',
 'pantallas-de-visualizacion-rd-488-1997': 'Pantallas de visualización: evaluar el puesto, pausas, vigilancia de la salud y formación (Real Decreto 488/1997)',
 'riesgo-electrico-trabajos-rd-614-2001': 'Riesgo eléctrico en el trabajo: trabajo sin tensión, autorizados y cualificados (Real Decreto 614/2001)',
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

# Batch 2 (17 Dec 2026): notes es-obras-*, es-lugares-de-trabajo-*, es-itv-*, es-inspeccion-instalacion-electrica-*, es-higiene-alimentaria-*;
# review es-l1-review-batch2.md.
PRICE_T = '14 días gratis sin tarjeta, después [[price:month]] por número de teléfono al mes, o [[price:year]] al año por adelantado (2 meses gratis). Sin contrato.'  # tokens, filled per language at build
B2 = dict(day='Actualizado el 17 de diciembre de 2026', modified='2026-12-17', published='2026-12-17')

def table(head, rows):
    return ('<table><thead><tr>' + ''.join(f'<th>{h}</th>' for h in head) + '</tr></thead><tbody>'
            + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows) + '</tbody></table>')

def fuentes(items):
    """Panel 'Texto legal y fecha': items = [(boe link html, 'dd/mm/aaaa')]. The date is the BOE's own 'última actualización'."""
    return ('Texto legal consultado y fecha de actualización',
        p('Esta guía se basa en los textos consolidados del BOE, leídos el 17 de diciembre de 2026. La fecha de cada uno es la que el BOE muestra como última actualización; compruebe en el BOE si el texto ha cambiado desde entonces.'),
        ul([f'{l}: texto consolidado, última actualización publicada en el BOE el {d}.' for l, d in items]))

# Batch 3 (17 Dec 2026): notes es-accidentes-de-trabajo-*, es-ascensores-*, es-equipos-a-presion-*, es-senalizacion-*, es-epi-*; review es-l1-review-batch3.md.
SANC = table(['Grado', 'Leves', 'Graves'], [  # LISOS art. 40.2 with art. 39.3 grades, as on the lugares page
 ['Mínimo', '45 a 485 euros', '2.451 a 9.830 euros'],
 ['Medio', '486 a 975 euros', '9.831 a 24.585 euros'],
 ['Máximo', '976 a 2.450 euros', '24.586 a 49.180 euros'],
])

# Batch 4 (17 Dec 2026): notes es-ruido-*, es-agentes-quimicos-*, es-manipulacion-manual-cargas-*, es-pantallas-*, es-riesgo-electrico-*; review es-l1-review-batch4.md.
SANC_MG = table(['Grado', 'Muy graves'], [  # LISOS art. 40.2, muy graves
 ['Mínimo', '49.181 a 196.745 euros'],
 ['Medio', '196.746 a 491.865 euros'],
 ['Máximo', '491.866 a 983.736 euros'],
])

# "El problema" and "Cómo lo resuelve Quickler" panels (17 Dec 2026, Philip 11:52 and 12:10). Fixed sentences are translations of the
# English standard (areas/website/plans/guide-solution-standard.md); each page supplies its own problem and its own five steps.
CHASE_ES = 'A quien no ha respondido se le insiste por WhatsApp, y sus responsables reciben un correo electrónico cuando sale ese aviso.'
DONE_ES = 'Tras cada mensaje, Quickler muestra lo que aún no ha mencionado. Nada se archiva hasta que dice que ha terminado.'
SAVE_ES = ('Lo que ahorra es la redacción. Un cliente midió la suya tras una visita: bajó de entre 1 y 2 horas en una mesa a entre 12 y 22 minutos para revisar y enviar. '
           'Quickler registra lo que su equipo le cuenta.')
def es_panels(ph, pt, sh, s1, s2, s3, s4, s5, no):
    """Return {'problem': ..., 'solve': ...} for a guide. s1..s5 are the page's own step texts; steps 2 and 3 get the fixed sentences."""
    steps = [('Prepare el Check una vez.', s1), ('Envíelo a la persona adecuada.', s2 + ' ' + CHASE_ES),
             ('La persona que hace el trabajo responde por WhatsApp o Telegram.', s3 + ' ' + DONE_ES),
             ('El Registro guarda las respuestas.', s4), ('Entréguelo.', s5)]
    html = '<ol>' + ''.join(f'<li><strong>{t}</strong> {x}</li>' for t, x in steps) + '</ol><p>' + SAVE_ES + ' ' + no + '</p>'
    return {'problem': {'eyebrow': 'El problema', 'heading': ph, 'html': f'<p>{pt}</p>'},
            'solve': {'eyebrow': 'Cómo lo resuelve Quickler', 'heading': sh, 'html': html}}
