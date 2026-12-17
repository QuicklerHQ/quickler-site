# Spanish law guide: agentes quimicos peligrosos (Real Decreto 374/2001, as changed by RD 846/2026), 17 Dec 2026.
# Reviewed note: areas/website/country-notes/es-agentes-quimicos-rd-374-2001.md, review es-l1-review-batch4.md.
# Sources as on boe.es on 17 Dec 2026: RD 374/2001 (consolidated, 23/10/2026), RD 846/2026, Ley 31/1995 (09/04/2026), LISOS (18/11/2026).
# Conditions: diisocyanates "hasta el 31/12/2028, 10 y 20; despues, 6 y 12"; one-line warning on art. 6 pointing to the emptied annex II; do NOT quote
# the preamble (part III); lead in one line pointing to RD 665/1997; the safety-data-sheet part stays on the existing feature page (QUIM), not repeated.
from country_guides_es_common import base, gl, il, boe, PRICE_T, ol, ul, p, a, table, fuentes, SANC, SANC_MG, B2, QUIM

RD = boe('BOE-A-2001-8436', 'Real Decreto 374/2001')
RD846 = boe('BOE-A-2026-22080', 'Real Decreto 846/2026')
LPRL = boe('BOE-A-1995-24292', 'Ley 31/1995, de Prevención de Riesgos Laborales')
LISOS = boe('BOE-A-2000-15060', 'Ley sobre Infracciones y Sanciones en el Orden Social (Real Decreto Legislativo 5/2000)')
GEVAL = gl('evaluacion-de-riesgos-laborales-prl', 'nuestra guía de evaluación de riesgos laborales')
GFORM = gl('formacion-e-informacion-prl-trabajadores', 'nuestra guía de formación e información de los trabajadores')
GSEN = gl('senalizacion-de-seguridad-rd-485-1997', 'nuestra guía de señalización de seguridad')
GEPI = gl('epi-equipos-de-proteccion-individual-rd-773-1997', 'nuestra guía de equipos de protección individual')
GINC = gl('mantenimiento-proteccion-contra-incendios', 'nuestra guía de protección contra incendios')
GCAE = gl('coordinacion-de-actividades-empresariales', 'nuestra guía de coordinación de actividades empresariales')

GUIDE = base('agentes-quimicos-peligrosos-rd-374-2001', **B2,
 eyebrow='Guía · Agentes químicos',
 title='Agentes químicos peligrosos: evaluar, medir, vigilar la salud y emergencias (RD 374/2001) | Quickler',
 desc='Qué exige el Real Decreto 374/2001 sobre agentes químicos peligrosos en el trabajo: determinar, evaluar y medir, medidas por orden, vigilancia de la salud, emergencias, diisocianatos y sanciones de la LISOS. Con preguntas frecuentes.',
 h1='Agentes químicos peligrosos: qué debe hacer el empresario al determinar, evaluar, medir, vigilar la salud y preparar las emergencias.',
 lede='El Real Decreto 374/2001 fija las disposiciones mínimas contra los riesgos de la presencia de agentes químicos en el lugar de trabajo o de cualquier actividad con ellos (artículo 1.1). El primer paso es determinar si hay agentes químicos peligrosos; solo si los hay, se evalúan los riesgos. Esta guía recoge, con el artículo en cada caso, la evaluación y la medición, el orden de las medidas, la vigilancia de la salud, las emergencias y los valores límite vigentes tras el Real Decreto 846/2026. La parte de la ficha de datos de seguridad está en otra página, enlazada más abajo, y aquí no se repite. Esto es una guía práctica, no asesoramiento jurídico.',
 take=['Determine primero si hay agentes químicos peligrosos en el lugar de trabajo (artículo 3.1).',
  'Si los hay, evalúe el riesgo y mida en el aire cuando haya exposición por inhalación, salvo que demuestre claramente por otros medios que la protección es adecuada y deje por escrito las razones (artículos 3.5 y 3.9).',
  'Aplique las medidas por este orden: sustituir, controles técnicos, ventilación u otra protección colectiva y, si no bastan, protección individual (artículo 5.2).',
  'Si la evaluación muestra un riesgo para la salud, la vigilancia de la salud es obligatoria para el empresario (artículo 6.1).',
  'Prevea las emergencias cuando la evaluación lo muestre necesario, con ejercicios de seguridad a intervalos regulares (artículo 7.2).',
  'Anote inventario, mediciones y fechas con Quickler por WhatsApp o Telegram; la obligación y la responsabilidad siguen siendo del empresario.'],
 panels=[
  ('Qué es un agente químico peligroso y primer paso (artículos 2 y 3.1)', ul([
    'Es el que puede representar un riesgo por sus propiedades fisicoquímicas, químicas o toxicológicas y por la forma en que se utiliza o está presente en el lugar de trabajo (artículo 2.5). Incluye todo agente que cumpla los criterios de clasificación como peligroso "dentro de cualquier clase de peligro físico o para la salud" del Reglamento (CE) 1272/2008, esté o no clasificado, y todo agente que tenga un valor límite ambiental (artículos 2.5.a y 3.4).',
    'Qué productos concretos cumplen la definición se decide caso por caso con la información del proveedor (artículo 3.1.a); el texto no da una lista de productos.',
    '"El empresario deberá determinar, en primer lugar, si existen agentes químicos peligrosos en el lugar de trabajo" (artículo 3.1). Solo si los hay, se evalúan los riesgos.',
    'Sin perjuicio de la normativa más estricta de agentes cancerígenos (Real Decreto 665/1997), radiaciones y transporte (artículo 1.2).']),
    p('Cómo registrar los productos químicos a partir de la ficha de datos de seguridad: ' + QUIM + '. Esa página trata la ficha; esta guía no la repite.',
    'Fuentes: ' + RD + ' (artículos 1, 2 y 3).')),
  ('La evaluación (artículo 3)', ul([
    '<strong>Qué se analiza, conjuntamente (artículo 3.1, letras a a g):</strong> las propiedades peligrosas y la información del proveedor, que debe incluir la ficha de datos de seguridad; los valores límite ambientales y biológicos; las cantidades usadas o almacenadas; el tipo, nivel y duración de la exposición, incluidas las accidentales; otras condiciones de trabajo que influyan, en especial el riesgo de incendio o explosión; el efecto de las medidas preventivas; y los resultados de la vigilancia de la salud y los accidentes o incidentes.',
    'Incluye actividades como el mantenimiento o la reparación con posibles exposiciones de importancia (artículo 3.2). Con varios agentes a la vez, se evalúa "el riesgo que presente la combinación" (artículo 3.6).',
    '<strong>Riesgo leve (artículo 3.3):</strong> las medidas específicas de los artículos 5, 6 y 7 no se aplican si la cantidad hace que "sólo exista un riesgo leve" y bastan los principios del artículo 4. Pero los artículos 5 y 6 se aplican siempre si se superan los valores límite ambientales (artículo 3.4): los del anexo I o de la normativa específica y, si no hay, los que publica el INSST en su "Documento sobre límites de exposición profesional para agentes químicos en España", salvo que se demuestren criterios alternativos suficientes.',
    '<strong>Medición (artículo 3.5):</strong> si hay exposición por inhalación, la evaluación "deberá incluir la medición de las concentraciones del agente en el aire, en la zona de respiración del trabajador" y su comparación con el valor límite. No es necesaria "cuando el empresario demuestre claramente por otros medios de evaluación que se ha logrado una adecuada prevención y protección"; en ese caso la documentación debe incluir "las razones por las que no se considera necesario efectuar mediciones" (artículo 3.9).',
    '<strong>Revisión (artículo 3.7):</strong> la evaluación se mantiene actualizada y se revisa cuando cambian las condiciones de modo que pueda aumentar el riesgo y periódicamente, según el Real Decreto 39/1997. El texto no fija un número de meses o años: la periodicidad depende de la naturaleza y gravedad del riesgo.',
    '<strong>Actividad nueva (artículo 3.8):</strong> el trabajo "deberá iniciarse únicamente cuando se haya efectuado una evaluación del riesgo de dicha actividad y se hayan aplicado las medidas preventivas correspondientes".',
    '<strong>Documentación:</strong> según el artículo 23 de la Ley 31/1995 (artículo 3.9). Esa ley dice que se conserva "a disposición de la autoridad laboral", sin un número de años.']),
    p('Fuentes: ' + RD + ' (artículo 3) y ' + LPRL + ' (artículo 23). Evaluación de riesgos en general: ' + GEVAL + '.')),
  ('Medidas de prevención (artículos 4, 5 y 8)', ul([
    '<strong>Siempre (artículo 4):</strong> organizar el trabajo; elegir equipos y procedimientos de uso y mantenimiento, "incluidas la manipulación, el almacenamiento y el traslado" en el lugar de trabajo; medidas de higiene y de orden y limpieza; reducir las cantidades al mínimo necesario; y reducir el número de expuestos y la duración e intensidad de las exposiciones.',
    '<strong>Cuando la evaluación lo requiera, por este orden (artículo 5.2):</strong> 1.º sustituir el agente por otro no peligroso o menos peligroso; 2.º si no es posible, procedimientos y controles técnicos que aíslen el agente; 3.º ventilación u otras medidas de protección colectiva en el origen; 4.º si no bastan, protección individual.',
    '<strong>Incendio, explosión y reacciones peligrosas (artículos 5.3 y 5.4):</strong> medidas que incluyen "la separación de los agentes químicos incompatibles" en almacenamiento, manipulación y transporte en el lugar de trabajo. Véase ' + GINC + '.',
    '<strong>Prohibiciones (artículo 8 y anexo III):</strong> está prohibida la producción, fabricación o utilización de la 2-naftilamina y sus sales, el 4-aminodifenilo y sus sales, la bencidina y sus sales y el 4-nitrodifenilo, salvo concentración inferior a 0,1 % en peso. El anexo III no prohíbe ninguna actividad. Hay excepciones en el artículo 8.2 (investigación y análisis, eliminación de residuos, productos intermedios), con precauciones y comunicación a la autoridad laboral (artículo 8.3).']),
    p('Fuentes: ' + RD + ' (artículos 4, 5 y 8 y anexo III). Elegir y entregar el EPI: ' + GEPI + '.')),
  ('Vigilancia de la salud (artículo 6)', ul([
    'Cuando la evaluación ponga de manifiesto un riesgo para la salud, el empresario debe llevar a cabo la vigilancia de la salud (artículo 6.1). Es "adecuada" si se cumplen tres condiciones: que haya relación entre la exposición y una enfermedad o efecto, que sea probable en las condiciones concretas y que existan técnicas válidas de detección con escaso riesgo (artículo 6.2).',
    'Es obligatoria para trabajar con el agente cuando lo diga una disposición legal o sea imprescindible porque no puede garantizarse que la exposición esté suficientemente controlada o por la especial sensibilidad del trabajador (artículo 6.3). Hay que informar al trabajador de ese requisito antes de asignarle la tarea (artículo 6.4).',
    'El trabajador accede a la parte de la documentación que le afecte (artículo 6.6). El empresario no recibe los datos clínicos sin consentimiento expreso del trabajador, sino las conclusiones sobre la aptitud y las medidas necesarias (artículo 22.4 de la Ley 31/1995).',
    'Tras un diagnóstico atribuible a la exposición o la superación de un valor límite biológico, el empresario revisa la evaluación y las medidas, atiende las recomendaciones del médico, incluida la reasignación, mantiene la vigilancia de los afectados y examina a los demás con exposición similar (artículos 6.7 y 6.8).',
    '<strong>Aviso:</strong> el artículo 6 cita un anexo II que desde el 24/10/2026 está vacío; para el plomo, la vigilancia de la salud obligatoria está ahora en el Real Decreto 665/1997 (artículo 8 y anexo III bis).']),
    p('Fuentes: ' + RD + ' (artículo 6 y anexo II), ' + RD846 + ' (artículo segundo) y ' + LPRL + ' (artículo 22).')),
  ('Emergencias (artículo 7)', ul([
    'Cuando la evaluación lo muestre necesario, el empresario "deberá planificar las actividades a desarrollar" ante accidentes, incidentes y emergencias (artículos 7.1 y 7.2).',
    'El plan incluye: los medios para controlar la situación, evacuar y dar primeros auxilios; la formación de quienes participen, "incluyendo la práctica de ejercicios de seguridad a intervalos regulares"; las relaciones con servicios externos; información accesible a los servicios internos y externos; y sistemas de aviso y comunicación (artículo 7.2, letras a a e).',
    'El texto no dice cada cuánto es el simulacro: dice "a intervalos regulares" (artículo 7.2.b).',
    'Si ocurre un accidente: medidas inmediatas e información a los afectados (artículo 7.3); para restablecer la normalidad, solo trabajan en la zona los imprescindibles, con ropa y equipo de protección (artículo 7.4).']),
    p('Fuentes: ' + RD + ' (artículo 7).')),
  ('Información, formación, etiquetado y consulta (artículos 9 y 10)', ul([
    'Formación e información adecuadas a trabajadores y representantes sobre los riesgos y las medidas: los resultados de la evaluación y sus cambios importantes; la denominación, los riesgos y los valores límite de los agentes presentes; las precauciones; y el acceso a toda ficha técnica del proveedor (artículo 9.2). La forma se adapta a la complejidad, desde la verbal hasta la individual con información escrita, y se actualiza cuando cambian las circunstancias (artículo 9.3).',
    'La señalización de recipientes y conducciones cumple el Real Decreto 485/1997, anexo VII, apartado 4. Cuando no sea obligatoria, la naturaleza y los peligros del contenido deben ser "claramente reconocibles" (artículo 9.4). Véase ' + GSEN + '.',
    'Consulta y participación: artículo 10, con el artículo 18.2 de la Ley 31/1995.']),
    p('Fuentes: ' + RD + ' (artículos 9 y 10). Formación en general: ' + GFORM + '.')),
  ('Valores límite tras el Real Decreto 846/2026 (anexo I y disposición transitoria)', ul([
    'El ' + RD846 + ' reescribió el anexo I del Real Decreto 374/2001, dejó el anexo II "sin contenido" y añadió una disposición transitoria única. Entró en vigor el 24/10/2026.',
    '<strong>Diisocianatos:</strong> hasta el 31 de diciembre de 2028, 10 y 20 μg NCO/m³ (exposición diaria y de corta duración); después, 6 y 12 μg NCO/m³. El anexo I los mide como NCO, con la observación "Piel" y "Sensibilización cutánea y respiratoria"; la corta duración es de 15 minutos.',
    '<strong>Plomo inorgánico:</strong> salió del anexo I de este real decreto. Se rige ahora por el Real Decreto 665/1997 (anexos III y III bis): consúltelo para los valores y la vigilancia de la salud.',
    'Para los demás agentes sin valor en el anexo I se aplican los valores del INSST (artículo 3.4.b). Esta guía no los reproduce.']),
    p('Fuentes: ' + RD + ' (anexos I y II y disposición transitoria única) y ' + RD846 + '.')),
  ('Qué conviene anotar', p('El real decreto no da un modelo oficial; estas anotaciones salen de sus artículos:'),
    ul(['Inventario de agentes químicos peligrosos del centro, con la ficha de datos de seguridad recibida y su fecha; si no hay ninguno, la constancia de que se determinó (artículo 3.1).',
      'Evaluación: fecha, agentes y tareas (incluido el mantenimiento), conclusión (riesgo leve o específico) y la fecha de próxima revisión que fije el empresario (artículo 3.7).',
      'Mediciones en aire con fecha, método y resultado frente al valor límite, o las razones de que no se midiera (artículos 3.5 y 3.9).',
      'Medidas aplicadas por orden (artículo 5.2) y separación de incompatibles (artículo 5.3).',
      'Información y formación dadas por persona, con fecha (artículo 9).',
      'Vigilancia de la salud: quién la tiene obligatoria y la fecha en que se le informó antes de la tarea (artículo 6.4); el contenido clínico lo guarda el servicio sanitario.',
      'Plan de emergencia y fecha de los ejercicios (artículo 7.2).',
      'Etiquetado de recipientes y tuberías (artículo 9.4).'])),
  ('Convenios y comunidades autónomas', p(
    'La normativa laboral es estatal, con ejecución por las comunidades autónomas (disposición final primera del Real Decreto 846/2026). Los convenios colectivos pueden añadir exigencias. El almacenamiento de productos químicos, el etiquetado y la comercialización son otras normas que esta guía no describe. Consulte su convenio y, si procede, su comunidad autónoma.')),
  ('Sanciones', p('Las infracciones las recoge la ' + LISOS + '. Las relacionadas con esta guía son:'),
    ul(['<strong>Leves (artículo 11):</strong> incumplimientos sin trascendencia grave (11.4) y obligaciones formales o documentales no tipificadas como graves o muy graves (11.5).',
      '<strong>Graves (artículo 12):</strong> no hacer las evaluaciones y sus revisiones ni las actividades de prevención que exijan (12.1.b); no hacer los reconocimientos y pruebas de vigilancia periódica o no comunicar su resultado (12.2); no registrar y archivar los datos (12.4); formación e información insuficientes (12.8); superar los límites de exposición con riesgo de daños graves sin medidas (12.9); información, consulta y participación (12.11); y, con riesgo grave, entre otros, la comunicación a la autoridad laboral de las sustancias o agentes usados (12.16.a), las prohibiciones o limitaciones de agentes (12.16.c), el muestreo, la medición y la evaluación (12.16.e), las medidas de protección (12.16.f), la señalización, el etiquetado y el envasado (12.16.g) y el registro de niveles de exposición y las listas de expuestos (12.16.i).',
      '<strong>Muy graves (artículo 13.6):</strong> superar los límites con riesgos graves e inminentes sin medidas adecuadas.']),
    p('Escala del artículo 40.2, con grados mínimo, medio y máximo (se gradúa conforme al artículo 39.3):'),
    SANC, SANC_MG,
    p('La calificación de cada caso la decide la Inspección; estas cifras son el marco de la escala, no el importe de un caso.',
    'Fuentes: ' + LISOS + ' (artículos 11, 12, 13, 39 y 40.2).')),
  ('Errores frecuentes', ol([
    'Evaluar sin haber determinado antes qué agentes químicos peligrosos hay (artículo 3.1).',
    'Empezar una actividad nueva sin evaluación ni medidas (artículo 3.8).',
    'No medir en el aire y no dejar escritas las razones de no hacerlo (artículos 3.5 y 3.9).',
    'Dar protección individual sin plantear antes sustitución, controles técnicos y ventilación (artículo 5.2).',
    'Almacenar juntos agentes químicos incompatibles (artículo 5.3).',
    'No informar al trabajador de que la vigilancia de la salud es requisito para la tarea antes de asignársela (artículo 6.4).',
    'Dejar sin señalizar ni hacer reconocibles recipientes y conducciones (artículo 9.4).',
    'Aplicar los valores de diisocianatos sin mirar la fecha: hasta el 31/12/2028, 10 y 20; después, 6 y 12 (disposición transitoria única).'])),
  fuentes([(RD, '23/10/2026'), (LPRL, '09/04/2026'), (LISOS, '18/11/2026')]),
  ('Normas relacionadas', ul([
    '<strong>Productos químicos y ficha de datos de seguridad:</strong> ' + QUIM + '.',
    '<strong>Evaluación de riesgos:</strong> ' + GEVAL + '.',
    '<strong>EPI:</strong> ' + GEPI + '.',
    '<strong>Señalización:</strong> ' + GSEN + '.',
    '<strong>Formación e información:</strong> ' + GFORM + '.',
    '<strong>Protección contra incendios:</strong> ' + GINC + '.',
    '<strong>Contratas que traen productos:</strong> ' + GCAE + '.']),
    p('El Real Decreto 374/2001 está en vigor desde el 05/05/2001 (disposición final tercera).')),
  ('Lista de preguntas para los agentes químicos', p('Estas preguntas sirven para la ficha de cada centro y de cada tarea. En cada pregunta de Sí o No, Sí es la buena respuesta; elija N/A si no aplica.'),
    p('<strong>Determinar y evaluar</strong>'),
    ol(['¿Determinado si hay agentes químicos peligrosos? Fecha y lista (o la constancia de que no hay ninguno).',
      '¿Evaluado el riesgo, incluido el mantenimiento y la reparación? Fecha y conclusión.',
      '¿Medido en el aire, o anotadas las razones de no medir?',
      'Fecha de la próxima revisión de la evaluación.'], 1),
    p('<strong>Medidas y salud</strong>'),
    ol(['¿Aplicadas las medidas por orden: sustitución, controles técnicos, ventilación, protección individual?',
      '¿Separados los agentes incompatibles?',
      '¿Informado cada trabajador, antes de la tarea, de si la vigilancia de la salud es requisito? Fecha.'], 5),
    p('<strong>Emergencias e información</strong>'),
    ol(['¿Plan de emergencia hecho cuando la evaluación lo requiere? Fecha de los ejercicios.',
      '¿Información y formación dadas, con acceso a las fichas? Fecha.',
      '¿Recipientes y conducciones señalizados o con contenido claramente reconocible?'], 8)),
  ('Hacerlo desde el móvil con Quickler', p(
    'Lo lento no es la ley, es llevar la cuenta de qué productos hay, qué se midió y cuándo toca revisar. Con Quickler responde a las preguntas por WhatsApp o Telegram, con notas de voz, texto o fotos. Quickler coloca cada cosa en su sitio y usted recibe el informe en su formato, en PDF o Word. Vea también ' + il('/es/telegram/', 'WhatsApp o Telegram') + '.',
    'Quickler no mide agentes químicos, no sustituye a la evaluación de riesgos ni a la vigilancia de la salud: la medición, las medidas y la responsabilidad siguen siendo del empresario. Quickler le ahorra volver a escribir lo que ya dijo y fotografió.')),
 ],
 faq=[
  ('¿Qué es un agente químico peligroso?', 'El que puede representar un riesgo por sus propiedades fisicoquímicas, químicas o toxicológicas y la forma de uso, incluido todo agente que cumpla los criterios de clasificación como peligroso dentro de cualquier clase de peligro físico o para la salud, o que tenga un valor límite ambiental. Fuente: artículo 2.5.'),
  ('¿Qué hay que hacer primero?', 'Determinar si existen agentes químicos peligrosos en el lugar de trabajo; solo si los hay, se evalúan los riesgos. Fuente: artículo 3.1.'),
  ('¿Hay que medir en el aire?', 'Si hay exposición por inhalación, la evaluación debe incluir la medición, salvo que el empresario demuestre claramente por otros medios que se ha logrado una adecuada prevención y protección; en ese caso debe documentar las razones. Fuente: artículos 3.5 y 3.9.'),
  ('¿Cada cuánto hay que revisar la evaluación?', 'El real decreto no fija un número de meses o años: se mantiene actualizada y se revisa cuando cambian las condiciones y periódicamente, según el Real Decreto 39/1997. Fuente: artículo 3.7.'),
  ('¿En qué orden se aplican las medidas?', 'Sustituir el agente; si no es posible, procedimientos y controles técnicos que lo aíslen; ventilación u otra protección colectiva en el origen; y, si no bastan, protección individual. Fuente: artículo 5.2.'),
  ('¿Es obligatoria la vigilancia de la salud?', 'Cuando la evaluación pone de manifiesto un riesgo para la salud, el empresario debe llevarla a cabo. Para trabajar con el agente es obligatoria cuando lo diga una disposición legal o sea imprescindible porque no puede garantizarse que la exposición esté suficientemente controlada o por la especial sensibilidad del trabajador. Fuente: artículos 6.1 y 6.3.'),
  ('¿Cada cuánto son los simulacros de emergencia?', 'El texto dice "a intervalos regulares" y no fija un plazo. Fuente: artículo 7.2.b.'),
  ('¿Qué valores límite tienen los diisocianatos?', 'Hasta el 31 de diciembre de 2028, 10 y 20 μg NCO/m³ (exposición diaria y de corta duración); después, 6 y 12 μg NCO/m³. Fuente: disposición transitoria única y anexo I del Real Decreto 374/2001, según el Real Decreto 846/2026.'),
  ('¿Y el plomo?', 'Salió del anexo I de este real decreto; ahora se rige por el Real Decreto 665/1997 (anexos III y III bis). Consúltelo para los valores y la vigilancia de la salud.'),
  ('¿Dónde se explica la ficha de datos de seguridad?', 'En nuestra página sobre el registro de productos químicos desde la ficha de datos de seguridad: ' + QUIM + '.'),
  ('¿Qué multas hay?', 'Las leves van de 45 a 2.450 euros, las graves de 2.451 a 49.180 euros y las muy graves de 49.181 a 983.736 euros (artículo 40.2 de la LISOS); la calificación de cada caso la decide la Inspección.'),
  ('¿Puedo anotar el inventario y las mediciones por WhatsApp o Telegram?', 'Con Quickler responde a las preguntas por WhatsApp o Telegram, con notas de voz, texto o fotos, y recibe el informe en su formato en PDF o Word. No mide agentes químicos ni sustituye a la evaluación de riesgos.'),
  ('¿Cuánto cuesta Quickler?', PRICE_T),
 ])

# "El problema" and "Cómo lo resuelve Quickler" (17 Dec 2026): see country_guides_es_common.es_panels for the fixed sentences.
from country_guides_es_common import es_panels
GUIDE.update(es_panels(
 ph='El inventario de productos, sus fichas y las razones de no medir',
 pt='Hay que determinar primero si hay agentes químicos peligrosos (artículo 3.1) y, si los hay, evaluar y medir en el aire "salvo que demuestre claramente por otros medios que la protección es adecuada y deje por escrito las razones". Para el responsable del centro, el trabajo está en tener la lista de productos con su ficha de datos de seguridad, las mediciones o las razones de no medir, y la información dada a cada persona.',
 sh='Mantenga el inventario de agentes químicos y sus anotaciones en un solo Registro',
 s1='Cree el Check de centro o de tarea con la lista de esta guía: inventario de agentes con la ficha de datos de seguridad recibida y su fecha, tareas incluido el mantenimiento, medidas aplicadas por orden, mediciones con su fecha o las razones de no medir, y la información dada.',
 s2='Envíelo a quien lleva el almacén o el taller, repetido en los días que elija, por ejemplo cuando llegue un producto nuevo.',
 s3='La persona manda una foto de la etiqueta y de la ficha de cada producto y dice dónde y cómo se usa.',
 s4='El Registro guarda, por producto, la etiqueta y la ficha con su fecha, las tareas en que se usa, las medidas que la persona cuenta y si se midió en el aire, con quién lo envió y cuándo.',
 s5='Comparta el Enlace con quien lo pida o descargue el PDF o una hoja de cálculo con el inventario.',
 no='No evalúa el riesgo químico, no mide el aire, no decide si hay un riesgo para la salud y no habla en nombre de la autoridad laboral.',
))
