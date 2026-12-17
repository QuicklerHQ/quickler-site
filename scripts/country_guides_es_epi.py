# Spanish law guide: equipos de proteccion individual, elegir, entregar, formar y mantener (Real Decreto 773/1997), 17 Dec 2026.
# Reviewed note: areas/website/country-notes/es-epi-rd-773-1997.md, review es-l1-review-batch3.md.
# Sources as on boe.es on 17 Dec 2026: RD 773/1997 (consolidated, 08/12/2021), Ley 31/1995 (09/04/2026), LISOS (18/11/2026).
# Conditions: the law sets NO review/replacement interval and NO delivery register; a signed delivery log is good practice only; no lifespans or
# figures for helmets, harnesses, filters; marketing rules (Reglamento UE 2016/425) and UNE standards not described; sector rules via convenio.
from country_guides_es_common import base, gl, il, boe, PRICE_T, ol, ul, p, a, table, fuentes, SANC, B2

RD = boe('BOE-A-1997-12735', 'Real Decreto 773/1997')
LPRL = boe('BOE-A-1995-24292', 'Ley 31/1995, de Prevención de Riesgos Laborales')
LISOS = boe('BOE-A-2000-15060', 'Ley sobre Infracciones y Sanciones en el Orden Social (Real Decreto Legislativo 5/2000)')
GEVAL = gl('evaluacion-de-riesgos-laborales-prl', 'nuestra guía de evaluación de riesgos laborales')
GFORM = gl('formacion-e-informacion-prl-trabajadores', 'nuestra guía de formación e información de los trabajadores')
GEQ = gl('equipos-de-trabajo-comprobaciones-rd-1215', 'nuestra guía de equipos de trabajo')
GSEN = gl('senalizacion-de-seguridad-rd-485-1997', 'nuestra guía de señalización de seguridad')

GUIDE = base('epi-equipos-de-proteccion-individual-rd-773-1997', **B2,
 eyebrow='Guía · Equipos de protección individual',
 title='EPI: elegir, entregar, formar y mantener los equipos de protección individual | Quickler',
 desc='Qué exige el Real Decreto 773/1997 sobre equipos de protección individual: determinar los puestos, elegir el EPI, entregarlo gratis, informar y formar, y mantenerlo. Con sanciones de la LISOS y preguntas frecuentes.',
 h1='Equipos de protección individual: qué debe hacer el empresario al determinar, elegir, entregar y mantener los EPI.',
 lede='El Real Decreto 773/1997 fija las disposiciones mínimas para la elección, la utilización por los trabajadores y el mantenimiento de los equipos de protección individual (EPI). Los EPI son el último recurso: se usan cuando los riesgos no se han podido evitar o limitar suficientemente con protección colectiva o con medidas de organización del trabajo. Esta guía recoge, con el artículo en cada caso, qué debe hacer el empresario, cómo se elige un EPI, quién lo paga, qué información y formación hay que dar y qué deberes tiene el trabajador. El real decreto no fija un intervalo de revisión o sustitución de los EPI ni obliga a llevar un registro de entregas: un registro de entregas firmado es una buena práctica, no un requisito del texto. Esto es una guía práctica, no asesoramiento jurídico.',
 take=['Determine los puestos de trabajo en los que deba recurrirse a la protección individual y precise, para cada uno, el riesgo, la parte del cuerpo y el tipo de EPI (artículo 3.a).',
  'Use el EPI solo cuando el riesgo no se haya podido evitar o limitar con protección colectiva o con organización del trabajo, y deje constancia en la documentación del artículo 23 de la Ley 31/1995 (artículo 4).',
  'Proporcione los EPI gratuitamente y repóngalos cuando resulte necesario (artículo 3.c).',
  'Informe a los trabajadores antes del uso, con instrucciones preferentemente por escrito, y forme a quien lo necesite (artículo 8).',
  'Siga las instrucciones del fabricante para la utilización, el almacenamiento, el mantenimiento, la limpieza y la reparación (artículo 7.1).',
  'Anote las entregas con Quickler por WhatsApp o Telegram; la obligación y la responsabilidad siguen siendo del empresario.'],
 panels=[
  ('Qué exige la norma', ul([
    'El real decreto establece las disposiciones mínimas para "la elección, utilización por los trabajadores en el trabajo y mantenimiento" de los EPI (artículo 1.1). EPI es "cualquier equipo destinado a ser llevado o sujetado por el trabajador para que le proteja de uno o varios riesgos que puedan amenazar su seguridad o su salud, así como cualquier complemento o accesorio destinado a tal fin" (artículo 2.1).',
    'Quedan fuera de la definición, entre otros: la ropa de trabajo corriente y los uniformes no destinados específicamente a proteger la salud o la integridad física; los equipos de los servicios de socorro y salvamento; los de militares, policías y mantenimiento del orden; los de los medios de transporte por carretera; el material de deporte; el de autodefensa o disuasión; y los aparatos portátiles de detección y señalización de riesgos (artículo 2.2).',
    'Los EPI deben utilizarse "cuando existan riesgos ... que no hayan podido evitarse o limitarse suficientemente por medios técnicos de protección colectiva o mediante medidas, métodos o procedimientos de organización del trabajo" (artículo 4; también el artículo 17.2 de la Ley 31/1995). Esa circunstancia "se hará constar en la documentación prevista en el artículo 23 de la Ley de Prevención de Riesgos Laborales" (artículo 4, último párrafo).']),
    p('Fuentes: ' + RD + ' (artículos 1, 2 y 4) y ' + LPRL + ' (artículo 17.2).')),
  ('Qué debe hacer el empresario (artículo 3)', ol([
    'Determinar los puestos de trabajo en los que deba recurrirse a la protección individual y precisar, para cada puesto, el riesgo, las partes del cuerpo a proteger y el tipo de EPI.',
    'Elegir los EPI conforme a los artículos 5 y 6, manteniendo disponible en la empresa o centro de trabajo la información pertinente y facilitando información sobre cada equipo.',
    'Proporcionar gratuitamente a los trabajadores los EPI que deban utilizar, reponiéndolos cuando resulte necesario.',
    'Velar por que la utilización sea conforme al artículo 7.',
    'Asegurar que el mantenimiento sea conforme al artículo 7.']),
    p('Fuentes: ' + RD + ' (artículo 3). Evaluación de riesgos: ' + GEVAL + '.')),
  ('Cómo se elige un EPI (artículos 5 y 6)', ul([
    'Primero se analizan y evalúan los riesgos que no puedan evitarse por otros medios; después se definen las características que debe reunir el EPI según la naturaleza y la magnitud del riesgo y los riesgos adicionales del propio equipo, y se compara con los equipos del mercado (artículo 6.1). Después se verifica que el equipo elegido cumple el artículo 5 (artículo 6.2).',
    'El EPI debe proteger eficazmente sin riesgos adicionales ni molestias innecesarias, responder a las condiciones del lugar, tener en cuenta las condiciones anatómicas y fisiológicas y el estado de salud del trabajador, y adecuarse al portador tras los ajustes necesarios (artículo 5.1).',
    'Si hay que llevar varios EPI a la vez, deben ser compatibles entre sí y mantener su eficacia (artículo 5.2).',
    'Deben reunir además los requisitos de cualquier norma que les sea aplicable, en particular en lo relativo a su diseño y fabricación (artículo 5.3). Esta guía no describe esas normas.',
    '"La determinación de las características ... deberá revisarse" cuando cambien las circunstancias que motivaron la elección, incluida la evolución de la técnica, las medidas técnicas y organizativas y las prestaciones de los equipos (artículo 6.3). El texto no fija un plazo de revisión.']),
    p('Fuentes: ' + RD + ' (artículos 5 y 6).')),
  ('Utilización, mantenimiento, información y formación', ul([
    '<strong>Instrucciones del fabricante (artículo 7.1):</strong> la utilización, el almacenamiento, el mantenimiento, la limpieza, la desinfección cuando proceda y la reparación se hacen de acuerdo con las instrucciones del fabricante; salvo casos excepcionales, solo para los usos previstos.',
    '<strong>Condiciones de uso (artículo 7.2):</strong> en particular el tiempo que haya de llevarse, se determinan por la gravedad del riesgo, el tiempo o la frecuencia de exposición, las condiciones del puesto, las prestaciones del equipo y los riesgos adicionales de su uso.',
    '<strong>Uso personal (artículo 7.3):</strong> en principio el uso es personal; si lo usan varias personas, hay que tomar medidas para evitar problemas de salud o higiene.',
    '<strong>Información (artículo 8.2):</strong> "previamente al uso de los equipos", se informa a los trabajadores de los riesgos de los que protegen y de cuándo deben usarse; se dan instrucciones de uso y mantenimiento, "preferentemente por escrito"; el manual del fabricante está a su disposición; y la información es comprensible para los trabajadores.',
    '<strong>Formación (artículos 8.1 y 8.3):</strong> según los artículos 18 y 19 de la Ley 31/1995 y, en su caso, con sesiones de entrenamiento, sobre todo con varios EPI simultáneos y complejos. La consulta y participación están en el artículo 9. Véase ' + GFORM + '.',
    '<strong>Deberes del trabajador (artículo 10):</strong> utilizar y cuidar correctamente los EPI, colocarlos después del uso en el lugar indicado e "informar de inmediato a su superior jerárquico directo de cualquier defecto, anomalía o daño" que pueda restar eficacia. El artículo 29.2.2.º de la Ley 31/1995 pide usar correctamente los medios y equipos de protección según las instrucciones.']),
    p('Fuentes: ' + RD + ' (artículos 7 a 10) y ' + LPRL + ' (artículo 29.2).')),
  ('Cada cuánto y qué registro: lo que el texto no dice', p(
    'El real decreto no fija una periodicidad en meses o años para revisar, sustituir o dar por caducado un EPI: depende de las instrucciones del fabricante (artículo 7.1) y de las circunstancias (artículos 6.3 y 7.2). Tampoco impone un registro de entregas ni un modelo de ficha: dice "reponiéndolos cuando resulte necesario" y "manteniendo disponible ... la información pertinente" (artículo 3, letras b y c). Esta guía no da cifras de vida útil de cascos, arneses, filtros u otros equipos.',
    'Un registro de entregas firmado es una práctica útil para poder demostrar que se cumplió el artículo 3.c y el artículo 8.2, pero es una buena práctica de empresa, no un requisito escrito en este texto.',
    'Fuentes: ' + RD + ' (artículos 3, 6 y 7).')),
  ('Qué conviene anotar', p('Estas anotaciones son una práctica útil; el texto no impone un modelo:'),
    ul(['Por puesto de trabajo: el riesgo, la parte del cuerpo, el EPI previsto (artículo 3.a) y por qué no bastan las medidas colectivas (artículo 4).',
      'Por persona y EPI: tipo y modelo, talla o ajuste, fecha de entrega y de reposición, y fecha en que se dio la información y las instrucciones (artículo 8.2).',
      'Por equipo: instrucciones del fabricante disponibles, fecha de la última limpieza o revisión hecha según ellas, defectos comunicados por el trabajador (artículo 10) y sustitución.',
      'Revisión de la elección cuando cambia el riesgo, el proceso o el equipo, con fecha (artículo 6.3).',
      'Formación o sesiones de entrenamiento, con fecha (artículo 8.3).'])),
  ('Convenios y normativa sectorial', p(
    'El real decreto no reparte competencias entre administraciones: la Inspección de Trabajo y la autoridad laboral actúan en cada comunidad. Los convenios colectivos y la normativa sectorial pueden añadir exigencias de EPI. Consulte su convenio y, si procede, en su comunidad autónoma.')),
  ('Sanciones', p(
    'Las infracciones las recoge la ' + LISOS + '. Las relacionadas con esta guía son:'),
    ul(['<strong>Leves (artículo 11):</strong> los incumplimientos de la normativa de prevención que carezcan de trascendencia grave para la integridad física o la salud (11.4) y las obligaciones formales o documentales no tipificadas como graves o muy graves (11.5).',
      '<strong>Graves (artículo 12):</strong> el incumplimiento que cree un riesgo grave para la integridad física o la salud, en especial en materia de medidas de protección colectiva o individual (12.16.f); y el incumplimiento de los derechos de información, consulta y participación (12.11).']),
    p('Escala del artículo 40.2, con grados mínimo, medio y máximo (se gradúa conforme al artículo 39.3):'),
    SANC,
    p('La calificación de cada caso la decide la Inspección; estas cifras son el marco de la escala, no el importe de un caso.',
    'Fuentes: ' + LISOS + ' (artículos 11, 12, 39 y 40.2).')),
  ('Errores frecuentes', ol([
    'Dar EPI sin haber determinado los puestos ni el riesgo (artículo 3.a; artículo 6.1).',
    'Cobrar el EPI al trabajador o descontarlo: el texto dice "gratuitamente" (artículo 3.c).',
    'Entregar un EPI no adecuado a la persona (talla, ajuste, estado de salud) o incompatible con otro (artículo 5).',
    'No dar instrucciones antes del uso ni tener a la vista el manual del fabricante (artículo 8.2).',
    'Usar el EPI para fines distintos de los previstos por el fabricante (artículo 7.1).',
    'No reponer el EPI dañado o no hacer caso del aviso del trabajador (artículos 3.c y 10).',
    'No revisar la elección cuando cambian el riesgo o los medios (artículo 6.3).',
    'Dar el EPI como sustituto de una medida colectiva posible (artículo 4).'])),
  fuentes([(RD, '08/12/2021'), (LPRL, '09/04/2026'), (LISOS, '18/11/2026')]),
  ('Normas relacionadas', ul([
    '<strong>Evaluación de riesgos:</strong> ' + GEVAL + '.',
    '<strong>Formación e información:</strong> ' + GFORM + '.',
    '<strong>Equipos de trabajo:</strong> ' + GEQ + '.',
    '<strong>Señalización:</strong> ' + GSEN + ' (la obligación de usar un EPI se señaliza con la señal azul de obligación).'])),
  ('Lista de preguntas para los EPI', p('Estas preguntas sirven para la ficha de cada puesto y de cada persona. En cada pregunta de Sí o No, Sí es la buena respuesta; elija N/A si no aplica.'),
    p('<strong>El puesto</strong>'),
    ol(['Puesto, riesgo y parte del cuerpo a proteger.',
      'EPI previsto y motivo por el que no bastan las medidas colectivas.'], 1),
    p('<strong>La entrega</strong>'),
    ol(['Persona, tipo y modelo de EPI, talla o ajuste.',
      '¿Entregado gratuitamente? Fecha de entrega.',
      '¿Compatible con los demás EPI que lleva la persona?'], 3),
    p('<strong>Información y mantenimiento</strong>'),
    ol(['¿Información e instrucciones dadas antes del uso, preferentemente por escrito? Fecha.',
      '¿Manual del fabricante disponible?',
      '¿Formación o entrenamiento hechos, con fecha?',
      'Fecha de la última limpieza o revisión según las instrucciones del fabricante.',
      '¿Defectos comunicados por la persona y EPI repuesto?'], 6)),
  ('Hacerlo desde el móvil con Quickler', p(
    'Lo lento no es la ley, es llevar la cuenta de qué EPI tiene cada persona. Con Quickler responde a las preguntas por WhatsApp o Telegram, con notas de voz, texto o fotos. Quickler coloca cada cosa en su sitio y usted recibe el informe en su formato, en PDF o Word. Vea también ' + il('/es/telegram/', 'WhatsApp o Telegram') + '.',
    'Quickler no sustituye a la evaluación de riesgos ni a las instrucciones del fabricante: la elección de los EPI y la responsabilidad siguen siendo del empresario. Quickler le ahorra volver a escribir lo que ya dijo y fotografió.')),
 ],
 faq=[
  ('¿Qué es un EPI?', 'Cualquier equipo destinado a ser llevado o sujetado por el trabajador para que le proteja de uno o varios riesgos que puedan amenazar su seguridad o su salud, así como cualquier complemento o accesorio destinado a tal fin. Fuente: artículo 2.1 del Real Decreto 773/1997.'),
  ('¿La ropa de trabajo es un EPI?', 'No la ropa de trabajo corriente ni los uniformes no destinados específicamente a proteger la salud o la integridad física. Fuente: artículo 2.2.'),
  ('¿Cuándo hay que dar EPI?', 'Cuando existan riesgos que no hayan podido evitarse o limitarse suficientemente por medios técnicos de protección colectiva o mediante medidas de organización del trabajo. Fuente: artículo 4.'),
  ('¿Quién paga los EPI?', 'El empresario: debe proporcionarlos gratuitamente a los trabajadores y reponerlos cuando resulte necesario. Fuente: artículo 3.c.'),
  ('¿Cómo se elige un EPI?', 'Se analizan los riesgos que no se pueden evitar, se definen las características que debe reunir el equipo y se compara con los del mercado; después se verifica que cumple el artículo 5. Fuente: artículo 6.'),
  ('¿Cada cuánto hay que cambiar o revisar los EPI?', 'El real decreto no fija un intervalo: depende de las instrucciones del fabricante y de las circunstancias. Fuente: artículos 6.3, 7.1 y 7.2.'),
  ('¿Hay que llevar un registro de entrega de EPI?', 'El real decreto no obliga a ningún registro de entregas. Un registro firmado es una buena práctica para demostrar la entrega y la información dada, no un requisito del texto.'),
  ('¿Qué información hay que dar a los trabajadores?', 'Previamente al uso, los riesgos de los que protege el EPI y cuándo debe usarse, con instrucciones de uso y mantenimiento, preferentemente por escrito, y el manual del fabricante a su disposición. Fuente: artículo 8.2.'),
  ('¿Se pueden compartir los EPI?', 'En principio el uso es personal; si lo usan varias personas, hay que tomar medidas para evitar problemas de salud o higiene. Fuente: artículo 7.3.'),
  ('¿Qué debe hacer el trabajador?', 'Utilizar y cuidar correctamente los EPI, colocarlos después del uso en el lugar indicado e informar de inmediato a su superior de cualquier defecto, anomalía o daño. Fuente: artículo 10.'),
  ('¿Qué multas hay?', 'El incumplimiento que cree un riesgo grave en materia de medidas de protección colectiva o individual es infracción grave (artículo 12.16.f de la LISOS); los incumplimientos sin trascendencia grave son leves (artículo 11.4). Las leves van de 45 a 2.450 euros y las graves de 2.451 a 49.180 euros (artículo 40.2); la calificación de cada caso la decide la Inspección.'),
  ('¿Mi convenio puede exigir más EPI?', 'Los convenios colectivos y la normativa sectorial pueden añadir exigencias de EPI. Consulte su convenio y, si procede, en su comunidad autónoma.'),
  ('¿Puedo anotar las entregas por WhatsApp o Telegram?', 'Con Quickler responde a las preguntas por WhatsApp o Telegram, con notas de voz, texto o fotos, y recibe el informe en su formato en PDF o Word. No sustituye a la evaluación de riesgos ni a las instrucciones del fabricante.'),
  ('¿Cuánto cuesta Quickler?', PRICE_T),
 ])

# "El problema" and "Cómo lo resuelve Quickler" (17 Dec 2026): see country_guides_es_common.es_panels for the fixed sentences.
from country_guides_es_common import es_panels
GUIDE.update(es_panels(
 ph='Entregar el EPI es fácil; poder mostrar a quién, cuándo y con qué instrucciones, no tanto',
 pt='El empresario debe proporcionar los EPI "gratuitamente" y reponerlos cuando resulte necesario (artículo 3.c), informar a los trabajadores antes del uso, "preferentemente por escrito", y formar a quien lo necesite (artículo 8). Con varios puestos y plantillas que cambian, el problema es saber qué se entregó a cada persona, qué modelo y talla, y si recibió las instrucciones del fabricante.',
 sh='Anote cada entrega de EPI por persona en el momento de entregarla',
 s1='Cree el Check de entrega con la lista de esta guía: puesto, riesgo y parte del cuerpo, tipo y modelo de EPI, talla o ajuste, fecha de entrega, si se dio la información y las instrucciones, y si el manual del fabricante está disponible.',
 s2='Envíelo ahora a quien entrega el EPI, o repítalo en los días que elija para repasar las reposiciones.',
 s3='En el momento de la entrega, la persona manda una foto del EPI y dice el modelo, la talla y a quién se lo dio.',
 s4='El Registro tiene, por persona y EPI, el modelo, la talla, la fecha de entrega y la de la información dada, con la foto, quién lo envió y cuándo.',
 s5='Comparta el Enlace con quien lo pida o descargue una hoja de cálculo con las entregas de todo el equipo.',
 no='No elige el EPI, no decide si bastan las medidas colectivas y no habla en nombre de la Inspección de Trabajo.',
))
