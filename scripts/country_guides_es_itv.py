# Spanish law guide: ITV de vehiculos de empresa y furgonetas (Real Decreto 920/2017), 17 Dec 2026.
# Reviewed note: areas/website/country-notes/es-itv-vehiculos-de-empresa.md, review es-l1-review-batch2.md.
# Sources as on boe.es on 17 Dec 2026: RD 920/2017 (consolidated, last update 18/09/2024), Ley 21/1992 title V (08/12/2018).
# Condition of the review: the page does NOT say which law punishes a missed ITV (art. 25.1 says "segun corresponda"); the stations,
# their tariffs and control are autonomic ("en su comunidad autonoma"). The ITV is not a daily driver check and the page says so.
from country_guides_es_common import base, gl, il, boe, PRICE_T, ol, ul, p, a, table, fuentes, B2

RD = boe('BOE-A-2017-12841', 'Real Decreto 920/2017')
L21 = boe('BOE-A-1992-17363', 'Ley 21/1992, de Industria')
GEVAL = gl('evaluacion-de-riesgos-laborales-prl', 'nuestra guía de evaluación de riesgos laborales')
GEQ = gl('equipos-de-trabajo-comprobaciones-rd-1215', 'nuestra guía de equipos de trabajo')
GFORM = gl('formacion-e-informacion-prl-trabajadores', 'nuestra guía de formación e información de los trabajadores')

FREQ = table(['Categoría de vehículo', 'Primera etapa', 'Después'], [
 ['M1: turismos (hasta 8 plazas)', 'exento hasta 4 años', 'más de 4 años, bienal; más de 10 años, anual'],
 ['N1: mercancías hasta 3,5 t (furgonetas y camiones ligeros)', 'exento hasta 2 años', 'de 2 a 6 años, bienal; de 6 a 10 años, anual; más de 10 años, semestral'],
 ['N2 y N3: mercancías de más de 3,5 t', 'hasta 10 años, anual', 'más de 10 años, semestral'],
 ['O2 (sin caravanas), O3 y O4: remolques', 'hasta 10 años, anual', 'más de 10 años, semestral'],
 ['O2: caravanas remolcadas', 'exento hasta 6 años', 'más de 6 años, bienal'],
 ['M2 y M3: más de 8 plazas', 'hasta 5 años, anual', 'más de 5 años, semestral'],
 ['L1e: ciclomotores', 'exento hasta 3 años', 'más de 3 años, bienal'],
 ['Resto de la categoría L', 'exento hasta 4 años', 'más de 4 años, bienal'],
])
DEF = table(['Defecto', 'Qué es', 'Resultado', 'Qué hacer y en qué plazo'], [
 ['Leve', 'sin efecto significativo en la seguridad o el medio ambiente', 'favorable', 'reparar en un plazo máximo de dos meses; sin nueva inspección salvo que la inspección haya sido desfavorable o negativa'],
 ['Grave', 'disminuye la seguridad o pone en riesgo a otros usuarios', 'desfavorable', 'el vehículo no puede circular salvo para llevarlo al taller o volver a la ITV; nueva inspección en un plazo no superior a dos meses desde la primera inspección desfavorable'],
 ['Muy grave', 'riesgo directo e inmediato', 'negativo', 'inhabilita para circular; el traslado desde la estación se hace por medios ajenos al propio vehículo; nueva inspección en no más de dos meses desde la primera inspección negativa'],
])

GUIDE = base('itv-vehiculos-de-empresa-rd-920-2017', **B2,
 eyebrow='Guía · Vehículos de empresa',
 title='ITV de vehículos de empresa y furgonetas: frecuencia, defectos y plazos | Quickler',
 desc='Cada cuánto debe pasar la ITV un turismo, una furgoneta o un camión ligero de empresa, qué resultado puede dar la inspección, en qué plazo hay que reparar los defectos y qué pasa si no se pasa. Según el Real Decreto 920/2017. Con preguntas frecuentes.',
 h1='ITV de vehículos de empresa y furgonetas: cada cuánto, qué puede salir mal y en qué plazo se arregla.',
 lede='El Real Decreto 920/2017 regula la inspección técnica de vehículos: quién debe pasarla, con qué frecuencia según la categoría y la antigüedad del vehículo, qué resultado puede dar y cuánto tiempo hay para reparar los defectos. Esta guía recoge, con el artículo en cada caso, la tabla de frecuencias del artículo 6, las inspecciones fuera de calendario, los defectos leves, graves y muy graves, el distintivo V-19 y lo que dice el texto sobre sanciones, que es poco. La ITV es un deber del titular: no es una revisión diaria del conductor y este real decreto no impone una lista previa al uso. Con una lista de preguntas para la flota. Esto es una guía práctica, no asesoramiento jurídico.',
 take=['Mire la categoría de cada vehículo en su tarjeta ITV y su fecha de primera matriculación: de ellas depende la frecuencia (artículo 6.1 y artículo 3).',
  'Calcule la fecha de vencimiento: fecha de la inspección favorable más la frecuencia; si la pasa en los 30 días naturales anteriores al vencimiento, la nueva validez se cuenta desde esa fecha de vencimiento (artículo 6.5).',
  'Cuidado con los cambios de uso: taxi, ambulancia, escuela de conductores o transporte escolar tienen otra frecuencia, y un cambio que obligue a una frecuencia más severa exige inspección (artículo 6.1 y 6.7.d).',
  'Después de un accidente con daño importante en dirección, suspensión, transmisión, frenos, bastidor o estructura, pase la ITV antes de volver a circular (artículo 6.7.a).',
  'Si sale un defecto grave o muy grave, hay un plazo máximo de dos meses para repararlo y volver, y el vehículo no puede circular salvo en los casos que el texto permite (artículo 11).',
  'Lleve la flota con Quickler por WhatsApp o Telegram; la ITV y su responsabilidad siguen siendo del titular.'],
 panels=[
  ('Qué exige la norma', ul([
    'Los vehículos matriculados en España deben pasar la inspección técnica en una estación ITV, en los casos y con la periodicidad que fija el real decreto (artículo 4.1). La obligación es del titular o del arrendatario a largo plazo (artículo 4.2). Se aplica también a los vehículos de organismos públicos (artículo 3).',
    'La frecuencia depende de la categoría del vehículo y de su antigüedad, contada desde la primera matriculación o puesta en servicio que conste en el Registro de Vehículos de la Jefatura Central de Tráfico (artículo 6.1). La categoría se toma de la tarjeta ITV (artículo 3).',
    'El resultado puede ser favorable, desfavorable (algún defecto grave) o negativo (algún defecto muy grave) (artículo 9.4). Quien presenta el vehículo recibe una copia impresa del informe (artículo 10.3). El resultado se anota en la tarjeta ITV con la fecha y el plazo de validez (artículo 18.1).',
    'Los vehículos con inspección favorable colocan el distintivo V-19, que se obtiene en la estación y es la prueba de que se ha pasado la inspección (artículo 12.1). Los vehículos catalogados o clasificados como históricos no tienen que colocarlo (artículo 12.1).',
    'Las estaciones ITV, su habilitación, sus tarifas y su control son competencia de las comunidades autónomas (artículo 4.3): para la estación, la cita y la tarifa, consulte en su comunidad autónoma.',
    'Para pasar cualquier inspección hay que acreditar el seguro obligatorio (artículo 8.3).']),
    p('Fuentes: ' + RD + ' (artículos 3, 4, 8, 9, 10, 12 y 18).')),
  ('Cada cuánto: la tabla del artículo 6.1', p(
    'Frecuencia de la ITV periódica, por categoría, según la tabla del artículo 6.1 (cada fila se ha comprobado en el texto del BOE):'),
    FREQ,
    p('<strong>Otras filas de la tabla.</strong> Tractores agrícolas de más de 40 km/h: exentos hasta 4 años, bienal de 4 a 16 años y anual desde 16. Resto de tractores, máquinas automotrices y remolques especiales: exentos hasta 8 años, bienal de 8 a 16 y anual desde 16. Vehículos especiales de obras y servicios con velocidad por construcción igual o superior a 25 km/h: exentos hasta 4 años, bienal de 4 a 10 y anual desde 10. Estaciones transformadoras móviles y vehículos de circo o ferias ambulantes: exentos hasta 4 años, bienal de 4 a 6 y anual desde 6.',
    '<strong>Excepciones.</strong> La tabla anterior no se aplica a los vehículos de escuela de conductores de las categorías M1 y L, que están exentos hasta dos años, pasan la ITV anual de dos a cinco años y semestral por encima de cinco; ni a los M1 usados como ambulancias, taxis o para el transporte escolar y de menores, que pasan la ITV anual hasta cinco años y semestral por encima de cinco (artículo 6.1). Los vehículos históricos tienen reglas propias: están exentos los de más de 60 años y los ciclomotores históricos, sin perjuicio de la ITV voluntaria (artículo 6.2). Los vehículos mixtos siguen la frecuencia de la categoría N en que puedan catalogarse (artículo 6.3) y los quads, la de "resto de L" (artículo 6.4).',
    '<strong>Plazo de validez (artículo 6.5).</strong> La fecha de la inspección favorable más la frecuencia. Si esa inspección se hace en los 30 días naturales anteriores al vencimiento de la anterior, la nueva validez se cuenta desde la fecha de vencimiento anterior.',
    'Fuentes: ' + RD + ' (artículo 6).')),
  ('Inspecciones fuera de calendario', p(
    'El artículo 6.7 exige una inspección fuera de la frecuencia normal en estos casos:'),
    ul(['Tras un accidente con daño importante en la dirección, la suspensión, la transmisión, los frenos, el bastidor o la estructura, antes de volver a circular (6.7.a).',
      'Cuando se alteran o modifican componentes de seguridad o de medio ambiente, es decir, en las reformas (6.7.b).',
      'Cuando los organismos de tráfico tienen una sospecha fundada de que el vehículo no reúne las condiciones técnicas exigidas (6.7.c).',
      'Cuando cambia el uso, el servicio, la dedicación o el destino del vehículo de modo que obligue a una frecuencia más severa, o hay una modificación técnica: inspección y anotación en la tarjeta ITV del nuevo destino y de la fecha (6.7.d). Si el cambio ocurre antes del primer vencimiento y no hay modificación técnica, solo se anota en la tarjeta el plazo de la situación más severa (6.7.d).']),
    p('<strong>Si no se pasa.</strong> Cuando los agentes constatan el incumplimiento de la inspección, dan al titular diez días para presentar el vehículo; pasado ese plazo sin acreditarlo, la Jefatura de Tráfico inicia el procedimiento de baja de oficio (artículo 6.9).',
    'Fuentes: ' + RD + ' (artículo 6, apartados 7 y 9).')),
  ('Defectos y plazos para repararlos', p(
    'La inspección clasifica los defectos en tres grados (artículos 9.2, 9.4 y 11):'),
    DEF,
    p('Si el vehículo se presenta fuera de plazo se hace una inspección completa, sin perjuicio de las sanciones que correspondan (artículo 11.4). Los defectos graves o muy graves ya reparados se reinspeccionan solo en los elementos defectuosos (artículo 11.6). Hay libertad de elegir estación (artículo 11.8). La inhabilitación se inscribe en el registro de vehículos (artículo 11.5).',
    'Fuentes: ' + RD + ' (artículos 9 y 11).')),
  ('Qué se inspecciona', p(
    'El anexo I lista las materias: identificación del vehículo; frenos; dirección; visibilidad; alumbrado y sistema eléctrico; ejes, ruedas, neumáticos y suspensión; chasis; otros equipos; emisiones; y, para las categorías M2 y M3, inspecciones adicionales (anexo I, apartado 1). El anexo no es una lista exhaustiva: el detalle está en el manual de procedimiento de las estaciones ITV, que esta guía no ha leído (artículo 8.1 y 8.2).',
    'Fuentes: ' + RD + ' (artículo 8 y anexo I).')),
  ('Qué se registra en la flota', p(
    'El real decreto obliga al titular a pasar la ITV, pero no le impone un registro propio. Llevar un registro de la flota es una práctica útil:'),
    ul(['Matrícula, categoría (de la tarjeta ITV), fecha de primera matriculación y uso (taxi, ambulancia, escuela de conductores u otro).',
      'Fecha de la última ITV, resultado, número de informe y fecha de validez, que son los datos que la estación anota en la tarjeta (artículo 18.1).',
      'Defectos leves, graves o muy graves con su fecha límite de reparación (artículo 11).',
      'Distintivo V-19 colocado (artículo 12.1) y seguro en vigor (artículo 8.3).',
      'Cambios de uso o reformas y la nueva fecha (artículo 6.7.b y d).',
      'Fecha del próximo vencimiento, calculada con el artículo 6.5.']),
    p('Fuentes: ' + RD + '.')),
  ('Alcance: qué no es esta guía', ul([
    'Esta guía trata la ITV, que es un deber del titular. Una revisión previa al uso por el conductor (neumáticos, luces, aceite) es una práctica de empresa y de prevención de riesgos, no una obligación que fije el Real Decreto 920/2017: el real decreto no impone una lista diaria. Si el vehículo es un equipo de trabajo, véase ' + GEQ + ' y ' + GEVAL + '.',
    'El transporte de mercancías o de viajeros por carretera, el tacógrafo y las mercancías peligrosas tienen su propia normativa, que esta guía no trata.',
    'Para las tarifas, las citas y las estaciones, consulte en su comunidad autónoma.'])),
  ('Sanciones', p(
    'El artículo 25.1 del ' + RD + ' remite al título V de la ' + L21 + ' o al texto refundido de la Ley sobre Tráfico, Circulación de Vehículos a Motor y Seguridad Vial (Real Decreto Legislativo 6/2015), "según corresponda". El texto no dice cuál de las dos leyes se aplica a cada incumplimiento del titular, y la segunda no la hemos leído, de modo que esta guía no afirma cuál de las dos sanciona la falta de ITV de un vehículo.',
    'La calificación de cada caso la hace la administración sancionadora. Si la conducta infringe también la normativa de seguridad y salud laboral, se sanciona esta última (artículo 30.1 de la Ley 21/1992). La incoación de expedientes a las estaciones ITV corresponde a las comunidades autónomas (artículo 25.2 del real decreto). Lo que sí dice el real decreto para quien no pasa la ITV es el procedimiento de baja de oficio tras diez días (artículo 6.9).',
    'Fuentes: ' + RD + ' (artículos 6.9 y 25) y ' + L21 + ' (título V).')),
  ('Errores frecuentes', ol([
    'Calcular mal la fecha de vencimiento: es la fecha de la inspección favorable más la frecuencia, con la regla de los 30 días naturales anteriores (artículo 6.5).',
    'Usar la frecuencia de un turismo para una furgoneta de la categoría N1, que tiene otra tabla (artículo 6.1).',
    'No pasar la inspección tras un accidente con daño importante en frenos, dirección, suspensión, transmisión, bastidor o estructura (artículo 6.7.a).',
    'Cambiar el uso del vehículo, por ejemplo a transporte escolar o a escuela de conductores, sin pasar la inspección que corresponde (artículo 6.7.d).',
    'Circular con un defecto grave o muy grave sin ir al taller: el vehículo con defecto grave solo puede circular para llevarlo al taller o volver a la ITV (artículo 11.2 y 11.3).',
    'Dejar pasar los dos meses para repetir la inspección tras un resultado desfavorable o negativo (artículo 11.2 y 11.3).',
    'No colocar el distintivo V-19 (artículo 12.1).'])),
  fuentes([(RD, '18/09/2024'), (L21, '08/12/2018')]),
  ('Normas relacionadas', ul([
    '<strong>Equipos de trabajo:</strong> ' + GEQ + '.',
    '<strong>Evaluación de riesgos:</strong> ' + GEVAL + '.',
    '<strong>Formación e información:</strong> ' + GFORM + '.']),
    p('Fuentes: ' + RD + '.')),
  ('Lista de preguntas para la flota', p('Estas preguntas sirven para el control de la flota y para una ficha por vehículo. En cada pregunta de Sí o No, Sí es la buena respuesta; elija N/A si no aplica.'),
    p('<strong>El vehículo</strong>'),
    ol(['Matrícula, categoría (tarjeta ITV), fecha de primera matriculación y uso.',
      'Titular o arrendatario a largo plazo.'], 1),
    p('<strong>La ITV</strong>'),
    ol(['Fecha de la última ITV, resultado, número de informe y fecha de validez.',
      '¿La ITV está en vigor?',
      'Fecha del próximo vencimiento, con la frecuencia que corresponde a la categoría y a la antigüedad.',
      'Distintivo V-19 colocado.',
      'Seguro obligatorio en vigor.'], 3),
    p('<strong>Defectos y cambios</strong>'),
    ol(['Defectos leves, graves o muy graves de la última inspección, con su fecha límite de reparación.',
      '¿Reparados dentro del plazo?',
      'Accidente con daño importante o reforma desde la última ITV: inspección hecha.',
      'Cambio de uso o destino desde la última ITV: inspección y anotación en la tarjeta hechas.'], 8)),
  ('Hacerlo desde el móvil con Quickler', p(
    'Lo lento no es la ley, es llevar las fechas de cada vehículo. Con Quickler responde a las preguntas de la flota por WhatsApp o Telegram, con notas de voz, texto o fotos. Quickler coloca cada cosa en su sitio y usted recibe el informe en su formato, en PDF o Word. Vea también ' + il('/es/telegram/', 'WhatsApp o Telegram') + '.',
    'Quickler no sustituye a la estación ITV ni a la tarjeta ITV: la inspección, el calendario y la responsabilidad siguen siendo del titular. Quickler le ahorra volver a escribir lo que ya dijo y fotografió.')),
 ],
 faq=[
  ('¿Quién tiene que pasar la ITV?', 'El titular del vehículo o su arrendatario a largo plazo; se aplica también a los vehículos de organismos públicos. Fuente: artículos 3 y 4 del Real Decreto 920/2017.'),
  ('¿Cada cuánto pasa la ITV una furgoneta de empresa?', 'Una furgoneta de la categoría N1 (mercancías hasta 3,5 t) está exenta hasta 2 años; de 2 a 6 años, bienal; de 6 a 10 años, anual; y de más de 10 años, semestral. Fuente: artículo 6.1.'),
  ('¿Y un turismo de empresa?', 'Un turismo de la categoría M1 está exento hasta 4 años; con más de 4 años, bienal; con más de 10 años, anual. Fuente: artículo 6.1.'),
  ('¿Y un camión de más de 3,5 toneladas?', 'Las categorías N2 y N3 pasan la ITV anual hasta 10 años y semestral con más de 10 años. Fuente: artículo 6.1.'),
  ('¿Desde cuándo se cuenta la antigüedad?', 'Desde la primera matriculación o puesta en servicio que conste en el Registro de Vehículos de la Jefatura Central de Tráfico. Fuente: artículo 6.1.'),
  ('¿Cuándo vence la ITV?', 'La fecha de la inspección favorable más la frecuencia. Si la inspección se hace en los 30 días naturales anteriores al vencimiento, la nueva validez se cuenta desde la fecha de vencimiento anterior. Fuente: artículo 6.5.'),
  ('¿Un taxi o una ambulancia pasan la ITV con la misma frecuencia?', 'No: los M1 usados como ambulancias, taxis o transporte escolar y de menores pasan la ITV anual hasta cinco años y semestral por encima de cinco. Fuente: artículo 6.1, excepciones.'),
  ('¿Hay que pasar la ITV después de un accidente?', 'Sí, si hubo un daño importante en la dirección, la suspensión, la transmisión, los frenos, el bastidor o la estructura, antes de volver a circular. Fuente: artículo 6.7.a.'),
  ('¿Qué pasa si la ITV da un defecto leve?', 'El resultado es favorable; hay que reparar en un plazo máximo de dos meses y no hace falta nueva inspección salvo que la inspección haya sido desfavorable o negativa. Fuente: artículos 9.2.a, 9.4 y 11.1.'),
  ('¿Y si el defecto es grave?', 'El resultado es desfavorable: el vehículo no puede circular salvo para llevarlo al taller o volver a la ITV, y la nueva inspección debe hacerse en un plazo no superior a dos meses desde la primera. Fuente: artículos 9.2.b y 11.2.'),
  ('¿Y si el defecto es muy grave?', 'El resultado es negativo: inhabilita para circular, el traslado desde la estación se hace por medios ajenos al propio vehículo y hay un máximo de dos meses para volver. Fuente: artículos 9.2.c y 11.3.'),
  ('¿Qué pasa si no paso la ITV?', 'Los agentes dan al titular diez días para presentar el vehículo; pasado ese plazo sin acreditarlo, la Jefatura de Tráfico inicia el procedimiento de baja de oficio. El real decreto remite para las sanciones al título V de la Ley 21/1992 o a la Ley de Tráfico, "según corresponda", y no dice cuál se aplica en cada caso. Fuente: artículos 6.9 y 25.1.'),
  ('¿Puedo elegir la estación ITV?', 'Sí, hay libertad de elegir estación. Las estaciones, su habilitación y sus tarifas son competencia de la comunidad autónoma. Fuente: artículos 11.8 y 4.3.'),
  ('¿La ITV sustituye la revisión diaria del conductor?', 'No. El Real Decreto 920/2017 regula la ITV, que es un deber del titular; no impone una revisión diaria del conductor ni una lista previa al uso.'),
  ('¿Puedo llevar la flota por WhatsApp o Telegram?', 'Con Quickler responde a las preguntas de la flota por WhatsApp o Telegram, con notas de voz, texto o fotos, y recibe el informe en su formato en PDF o Word. No sustituye a la estación ITV ni a la tarjeta ITV.'),
  ('¿Cuánto cuesta Quickler?', PRICE_T),
 ])

# "El problema" and "Cómo lo resuelve Quickler" (17 Dec 2026): see country_guides_es_common.es_panels for the fixed sentences.
from country_guides_es_common import es_panels
GUIDE.update(es_panels(
 ph='La fecha de la ITV de cada vehículo y un plazo de dos meses para reparar',
 pt='La frecuencia depende de la categoría y de la fecha de primera matriculación (artículo 6.1), el vencimiento se calcula con la inspección favorable más esa frecuencia (artículo 6.5) y, si sale un defecto grave o muy grave, "hay un plazo máximo de dos meses para repararlo y volver" (artículo 11). Con una flota de furgonetas, las fechas viven en tarjetas, correos y calendarios distintos.',
 sh='Lleve la flota con una ficha por vehículo y sus fechas a la vista',
 s1='Cree un Check de flota con la lista de esta guía: matrícula, categoría de la tarjeta ITV, fecha de primera matriculación, uso, fecha de la última ITV, resultado, número de informe y validez, distintivo V-19, seguro, y defectos con su fecha límite de reparación.',
 s2='Envíelo al responsable de la flota o a cada conductor, repetido en los días que elija, por ejemplo cada mes.',
 s3='La persona manda una foto de la tarjeta ITV y del distintivo V-19 y dice si hubo accidente, reforma o cambio de uso desde la última inspección.',
 s4='El Registro guarda, por vehículo, la fecha de la última ITV y su validez con la foto de la tarjeta, el resultado, los defectos con su fecha límite y los cambios de uso, con quién lo dijo y cuándo.',
 s5='Comparta el Enlace con quien lo pida o descargue una hoja de cálculo con todos los vehículos.',
 no='No calcula el vencimiento por usted, no decide qué frecuencia corresponde a cada vehículo y no habla en nombre de la estación de ITV.',
))
