# Spanish law guide: instalacion electrica de baja tension, mantenimiento e inspeccion (REBT, RD 842/2002, ITC-BT-05), 17 Dec 2026.
# Reviewed note: areas/website/country-notes/es-inspeccion-instalacion-electrica-baja-tension.md, review es-l1-review-batch2.md.
# Sources as on boe.es on 17 Dec 2026: RD 842/2002 (consolidated, last update 03/09/2025), Ley 21/1992 title V (08/12/2018).
# Condition of the review: the ITC-BT-28 list is NOT presented as the list of premises needing the 5-year inspection; ITC-BT-05
# uses "locales de publica concurrencia" without defining it. Regional parts say "en su comunidad autonoma".
from country_guides_es_common import base, gl, il, boe, PRICE_T, ol, ul, p, a, table, fuentes, B2

RD = boe('BOE-A-2002-18099', 'Real Decreto 842/2002')
L21 = boe('BOE-A-1992-17363', 'Ley 21/1992, de Industria')
GEQ = gl('equipos-de-trabajo-comprobaciones-rd-1215', 'nuestra guía de equipos de trabajo')
GLUG = gl('lugares-de-trabajo-rd-486-orden-limpieza-botiquin', 'nuestra guía de lugares de trabajo')
GINC = gl('mantenimiento-proteccion-contra-incendios', 'nuestra guía de protección contra incendios')
GOBR = gl('obras-de-construccion-libro-de-incidencias-rd-1627', 'nuestra guía de obras de construcción')
GEVAL = gl('evaluacion-de-riesgos-laborales-prl', 'nuestra guía de evaluación de riesgos laborales')

INSP = table(['Instalación (ITC-BT-05, apartado 4.1)', 'Inspección inicial', 'Inspección periódica'], [
 ['Industriales que precisen proyecto, con potencia instalada superior a 100 kW', 'sí', 'cada 5 años'],
 ['Locales de pública concurrencia', 'sí', 'cada 5 años'],
 ['Locales con riesgo de incendio o explosión de clase I, excepto aparcamientos de menos de 25 plazas', 'sí', 'cada 5 años'],
 ['Locales mojados con potencia instalada superior a 25 kW', 'sí', 'cada 5 años'],
 ['Piscinas con potencia instalada superior a 10 kW', 'sí', 'cada 5 años'],
 ['Quirófanos y salas de intervención', 'sí', 'cada 5 años'],
 ['Alumbrado exterior con potencia instalada superior a 5 kW', 'sí', 'cada 5 años'],
 ['Estaciones de recarga de vehículo eléctrico que requieran proyecto', 'sí', 'cada 5 años'],
 ['Zonas comunes de edificios de viviendas con potencia total instalada superior a 100 kW (apartado 4.2)', 'no figura en el 4.1', 'cada 10 años'],
])
SANC = table(['Grado', 'Multa (Ley 21/1992, artículo 34.1)'], [
 ['Leves', 'hasta 60.000 euros'], ['Graves', 'hasta 6.000.000 de euros'], ['Muy graves', 'hasta 100.000.000 de euros'],
])

GUIDE = base('inspeccion-instalacion-electrica-baja-tension', **B2,
 eyebrow='Guía · Instalaciones eléctricas',
 title='Instalación eléctrica de baja tensión: mantenimiento e inspección por organismo de control | Quickler',
 desc='Qué dice el Reglamento electrotécnico para baja tensión sobre el mantenimiento del titular, el certificado de instalación y la inspección inicial y periódica por organismo de control (ITC-BT-05): qué instalaciones, cada cuánto y con qué resultado.',
 h1='Instalación eléctrica de baja tensión: qué debe hacer el titular y qué instalaciones se inspeccionan, y cada cuánto.',
 lede='El Reglamento electrotécnico para baja tensión (Real Decreto 842/2002) pide al titular que mantenga su instalación en buen estado, que no la modifique por su cuenta y que guarde el certificado y las instrucciones que le entrega la empresa instaladora. La inspección por organismo de control no afecta a todas las instalaciones: la ITC-BT-05 enumera cuáles se inspeccionan al inicio y cuáles cada 5 o cada 10 años. Esta guía recoge, con el artículo o el apartado en cada caso, qué dice el texto, cómo se clasifican los defectos, qué plazo hay para corregirlos y qué dice la Ley de Industria sobre sanciones. No dice que todas las empresas deban inspeccionar su instalación cada cierto número de años. Esto es una guía práctica, no asesoramiento jurídico.',
 take=['Compruebe si su instalación es de baja tensión: tensión nominal igual o inferior a 1.000 V en corriente alterna o a 1.500 V en corriente continua (artículo 2.1).',
  'Mantenga la instalación en buen estado de funcionamiento, úsela de acuerdo con sus características y no la modifique usted: las modificaciones las hace una empresa instaladora (artículo 20).',
  'Guarde el certificado de instalación y las instrucciones de uso y mantenimiento con el esquema unifilar y el croquis del trazado, que le entrega la empresa instaladora (artículos 18.1 y 19).',
  'Mire si su instalación figura entre las del apartado 4.1 de la ITC-BT-05: solo esas necesitan inspección inicial, y las que la necesitaron, inspección periódica cada 5 años (apartado 4.2).',
  'Si sale un defecto grave en una instalación en servicio, el organismo de control fija un plazo de corrección que no puede superar los 6 meses (ITC-BT-05, apartado 5.2.2).',
  'Anote la ronda con Quickler por WhatsApp o Telegram; la inspección y la responsabilidad siguen siendo del titular y de los organismos que la ley señala.'],
 panels=[
  ('Qué exige la norma', ul([
    'El Reglamento se aplica a las instalaciones de tensión nominal igual o inferior a 1.000 V en corriente alterna y 1.500 V en corriente continua (artículo 2.1). Incluye las instalaciones existentes antes de su entrada en vigor en lo referente al régimen de inspecciones, con los criterios técnicos con los que se aprobaron (artículo 2.2.c).',
    'Las instalaciones eléctricas solo las ejecutan empresas instaladoras (artículo 18.2). Al terminar, la empresa instaladora emite un certificado de instalación y entrega al titular instrucciones de uso y mantenimiento, con un esquema unifilar y un croquis del trazado (artículos 18.1.d y 19).',
    'Mantenimiento (artículo 20): los titulares deben mantener sus instalaciones en buen estado de funcionamiento, utilizarlas de acuerdo con sus características y no modificarlas; las modificaciones las hace una empresa instaladora.',
    'Inspección por organismo de control: la instrucción técnica correspondiente determina qué instalaciones se inspeccionan al inicio y cuáles periódicamente, con qué plazos y con qué criterios (artículo 21). La ITC-BT-05 lo hace.',
    'Alcance real de la inspección obligatoria, según la ITC-BT-05, apartado 4: solo las instalaciones que se enumeran en el 4.1. Una oficina o una tienda pequeña normal no figura por sí misma en esa lista; puede entrar si es un local de pública concurrencia, expresión que la ITC-BT-05 no define (véase más abajo).',
    'El depósito del certificado y el control los hace el órgano competente de la comunidad autónoma (artículo 18.1.e y ITC-BT-05, apartado 5.2): para los trámites, los modelos y los plazos administrativos, consulte en su comunidad autónoma.']),
    p('Fuentes: ' + RD + ' (artículos 2, 18 a 21, e ITC-BT-05).')),
  ('Quién hace qué', ul([
    '<strong>Empresa instaladora:</strong> ejecuta la instalación, hace las verificaciones previas a la puesta en servicio según la norma UNE 20.460-6-61 (ITC-BT-05, apartados 2.1 y 3), emite el certificado de instalación y, para las modificaciones, es la única que las hace (artículos 18.2 y 20).',
    '<strong>Organismos de control:</strong> hacen las inspecciones; son organismos acreditados para este campo, conforme al Real Decreto 2200/1995 (ITC-BT-05, apartado 2.2).',
    '<strong>Titular:</strong> mantiene la instalación en buen estado y no la modifica (artículo 20); recibe el certificado de instalación y las instrucciones (artículos 18.1.e y 19) y las anotaciones de los defectos leves (ITC-BT-05, apartado 5.2.1). El texto no dice cuántos años debe guardar esos documentos y esta guía no inventa un plazo.',
    '<strong>Órgano competente de la comunidad autónoma:</strong> recibe el certificado de instalación y la documentación técnica y devuelve copias diligenciadas (artículo 18.1.e), y recibe los certificados con calificación negativa (ITC-BT-05, apartados 5.2.2.b y 5.2.3.b). Consulte en su comunidad autónoma cómo y dónde se tramita.']),
    p('Fuentes: ' + RD + ' (artículos 18 a 20, e ITC-BT-05).')),
  ('Qué instalaciones se inspeccionan y cada cuánto', p(
    '<strong>Inspección inicial (apartado 4.1).</strong> Antes de la puesta en servicio y de su documentación ante la comunidad autónoma, las instalaciones nuevas y sus ampliaciones o modificaciones de importancia de esta lista: industriales que precisen proyecto con potencia instalada superior a 100 kW; locales de pública concurrencia; locales con riesgo de incendio o explosión de clase I, excepto aparcamientos de menos de 25 plazas; locales mojados con potencia instalada superior a 25 kW; piscinas con potencia instalada superior a 10 kW; quirófanos y salas de intervención; alumbrado exterior con potencia instalada superior a 5 kW; y estaciones de recarga de vehículo eléctrico que requieran proyecto. Esta redacción del apartado 4.1 es la del Real Decreto 1053/2014, en vigor desde el 30 de junio de 2015, según la nota del BOE.',
    '<strong>Inspección periódica (apartado 4.2).</strong> Cada 5 años, todas las instalaciones que precisaron inspección inicial según el apartado 4.1; cada 10 años, las instalaciones comunes de edificios de viviendas con potencia total instalada superior a 100 kW.'),
    INSP,
    p('<strong>Modificación de importancia.</strong> A efectos de documentación e inspección inicial, es la que afecta a más del 50 % de la potencia instalada, o a líneas completas de procesos productivos con nuevos circuitos y cuadros aunque se reduzca la potencia (artículo 2.2, último párrafo).',
    '<strong>Instalaciones de viviendas particulares.</strong> En la ITC-BT-05 que hemos leído no hay inspección periódica para ellas, salvo las zonas comunes de más de 100 kW. No hemos leído ninguna norma de su comunidad autónoma que pueda añadir inspecciones: consúltelo en su comunidad autónoma.',
    'Fuentes: ' + RD + ' (artículo 2 e ITC-BT-05, apartado 4).')),
  ('Locales de pública concurrencia: qué dice el texto y qué no', p(
    'La ITC-BT-05 usa la expresión "locales de pública concurrencia" en el apartado 4.1.b y en el 6.1, sin definirla. El Reglamento tiene una instrucción con ese nombre, la ITC-BT-28, "Instalaciones en locales de pública concurrencia", cuyo apartado 1 dice que "se aplica a locales de pública concurrencia como" los de la lista siguiente. El texto leído de la ITC-BT-05 no remite a la ITC-BT-28 ni dice que su lista decida cuándo se aplica el apartado 4.1.b. Por eso esta guía solo dice lo que dice la ITC-BT-28: <strong>enumera como locales de pública concurrencia, entre otros</strong>:'),
    ul(['<strong>Espectáculos y actividades recreativas, cualquiera que sea su capacidad:</strong> cines, teatros, auditorios, estadios, pabellones deportivos, plazas de toros, hipódromos, parques de atracciones y ferias fijas, salas de fiesta, discotecas y salas de juegos de azar.',
      '<strong>Reunión, trabajo y usos sanitarios, cualquiera que sea su ocupación:</strong> templos, museos, salas de conferencias y congresos, casinos, hoteles, hostales, bares, cafeterías, restaurantes o similares, zonas comunes en agrupaciones de establecimientos comerciales, aeropuertos, estaciones de viajeros, estacionamientos cerrados y cubiertos para más de 5 vehículos, hospitales, ambulatorios y sanatorios, asilos y guarderías.',
      '<strong>Si la ocupación prevista es de más de 50 personas:</strong> bibliotecas, centros de enseñanza, consultorios médicos, establecimientos comerciales, oficinas con presencia de público, residencias de estudiantes, gimnasios, salas de exposiciones, centros culturales, clubes sociales y deportivos.',
      'Igualmente se aplica a los locales clasificados BD2, BD3 y BD4 según la norma UNE 20.460-3 y a los no contemplados arriba cuando su capacidad de ocupación sea de más de 100 personas.']),
    p('La ocupación prevista se calcula como una persona por cada 0,8 m2 de superficie útil, sin contar pasillos, repartidores, vestíbulos ni servicios (ITC-BT-28, apartado 1). Según esa instrucción, un bar, un restaurante, un hotel o una guardería figuran con cualquier ocupación, y una tienda o una oficina solo si la ocupación prevista supera 50 personas.',
    '<strong>Lo que esta guía no dice:</strong> que la inspección de 5 años se aplique a todo local que figure en la lista de la ITC-BT-28. Si no está seguro de si su local es de pública concurrencia a efectos de la inspección, pregunte a un organismo de control o a su comunidad autónoma.',
    'Fuentes: ' + RD + ' (ITC-BT-05, apartados 4.1.b y 6.1, e ITC-BT-28, apartado 1).')),
  ('Documentación previa: proyecto o memoria técnica', p(
    'La ITC-BT-04 desarrolla el artículo 18. Las instalaciones se ejecutan sobre un proyecto, firmado por un técnico titulado competente, o una memoria técnica de diseño (apartados 2 a 4). Precisan proyecto, entre otras, las instalaciones nuevas de industrias en general con potencia superior a 20 kW, las de locales de pública concurrencia sin límite de potencia y las de edificios de viviendas, locales comerciales y oficinas que no sean de pública concurrencia con potencia superior a 100 kW por caja general de protección (apartado 3.1, grupos a, i y e). Las que no estén en esos grupos requieren memoria técnica de diseño (apartado 4).',
    'La empresa instaladora, a la terminación de la instalación y tras las verificaciones y, si procede, la inspección inicial, emite el certificado de instalación y lo presenta ante el órgano competente de la comunidad autónoma antes de la puesta en servicio, para su inscripción (apartados 5.4 y 5.5). El titular solicita el suministro a la empresa suministradora entregando el ejemplar del certificado (apartado 6). La empresa suministradora no puede conectar sin la copia diligenciada, salvo el suministro provisional autorizado por la comunidad autónoma (artículo 18, apartados 3 y 4).',
    'Fuentes: ' + RD + ' (artículo 18 e ITC-BT-04).')),
  ('Resultado de la inspección y clasificación de defectos', p(
    'El organismo de control emite un certificado de inspección con la identificación de la instalación, la relación de defectos clasificados y la calificación (ITC-BT-05, apartado 5.2):'),
    ul(['<strong>Favorable:</strong> ningún defecto muy grave ni grave. Los leves se anotan y el titular debe subsanarlos antes de la próxima inspección (apartado 5.2.1).',
      '<strong>Condicionada:</strong> al menos un defecto grave, o un defecto leve de una inspección anterior sin corregir. En instalaciones nuevas, no hay suministro de energía hasta que se corrija. En instalaciones en servicio, el organismo fija un plazo de corrección que "no podrá superar los 6 meses"; vencido el plazo sin subsanar, el organismo remite el certificado con calificación negativa a la comunidad autónoma (apartado 5.2.2).',
      '<strong>Negativa:</strong> al menos un defecto muy grave. Las instalaciones nuevas no pueden entrar en servicio; en las que están en servicio, el certificado negativo se remite inmediatamente a la comunidad autónoma (apartado 5.2.3).']),
    p('<strong>Qué es cada defecto (apartado 6).</strong> Muy grave: el que supone un peligro inmediato para las personas o los bienes (contactos directos, locales de pública concurrencia, riesgo de incendio o explosión, locales de características especiales, instalaciones con fines especiales, quirófanos). Grave: el que no supone un peligro inmediato para la seguridad de las personas o los bienes pero puede serlo al fallar, o reduce sustancialmente la capacidad de uso de la instalación; entre ellos, de forma no exhaustiva, la falta de conexiones equipotenciales requeridas, la falta de medidas contra contactos indirectos, la falta de aislamiento, la falta de protección contra cortocircuitos y sobrecargas, la falta de continuidad de los conductores de protección, la resistencia de tierra elevada, la sección insuficiente de los conductores de protección, la falta de identificación del neutro y del conductor de protección, el material no conforme, las ampliaciones sin tramitar, la falta del número mínimo de circuitos y la acumulación de defectos leves. Leve: el que no supone peligro, no perturba el funcionamiento y no tiene un valor significativo.',
    'Fuentes: ' + RD + ' (ITC-BT-05, apartados 5 y 6).')),
  ('Qué se registra', p(
    'El texto no impone un modelo oficial de registro. Esta lista es de práctica, con la fuente de cada punto:'),
    ul(['Datos de la instalación: uso, potencia instalada y si figura en alguna categoría del apartado 4.1 de la ITC-BT-05.',
      'Certificado de instalación de la empresa instaladora, esquema unifilar y croquis (artículos 18.1.d y 19).',
      'Fecha de la última inspección del organismo de control, calificación, número de certificado y fecha de la próxima (cada 5 o 10 años, ITC-BT-05, apartado 4.2).',
      'Defectos leves, graves o muy graves anotados y fecha de subsanación; el plazo máximo de 6 meses en las condicionadas (apartado 5.2.2).',
      'Modificaciones o ampliaciones hechas por una empresa instaladora (artículo 20) y si afectan a más del 50 % de la potencia (artículo 2.2).',
      'Mantenimiento del titular: estado visible de cuadros, enchufes y cables, e incidencias comunicadas a la empresa instaladora (artículo 20). El texto no fija una periodicidad de revisión propia del titular.']),
    p('Fuentes: ' + RD + '.')),
  ('Sanciones', p(
    'El artículo 28 del Reglamento remite al título V de la ' + L21 + ' (artículos 30 a 38). Escala del artículo 34.1:'),
    SANC,
    p('Para fijar la cuantía se tienen en cuenta el daño causado, la participación y el beneficio, la capacidad económica, la intencionalidad, la reincidencia, el número de productos y el volumen de facturación (artículo 34.2). Esas cifras son el tope de cada escala, no el importe de un caso.',
    '<strong>Conductas que el texto tipifica y que se relacionan con esta guía (artículo 31):</strong>'),
    ul(['<strong>Grave:</strong> poner en funcionamiento instalaciones sin la autorización o inscripción registral, o sin presentar los documentos exigidos (31.2.b); mantener en funcionamiento instalaciones sin haber superado favorablemente las inspecciones, revisiones o comprobaciones establecidas en la normativa de desarrollo de la ley (31.2.p); la inadecuada conservación y mantenimiento de instalaciones si de ello puede resultar peligro para las personas o los bienes (31.2.m).',
      '<strong>Leve:</strong> no subsanar las deficiencias detectadas en inspecciones y revisiones reglamentarias en el plazo señalado en el acta, o no acreditarlo ante la administración, si no constituyen infracción grave o muy grave (31.3.d); la inadecuada conservación y mantenimiento cuando no sea grave o muy grave (31.3.e).']),
    p('La calificación de cada caso la hace la administración sancionadora: el artículo 38.2 permite que ejerzan funciones sancionadoras las comunidades autónomas. Esta guía no dice que un incumplimiento concreto "sea" una de estas infracciones. Si la conducta infringe también la normativa de seguridad y salud laboral, se sanciona esta última (artículo 30.1).',
    'Fuentes: ' + RD + ' (artículo 28) y ' + L21 + ' (artículos 30, 31, 34 y 38).')),
  ('Errores frecuentes', ol([
    'Modificar la instalación sin una empresa instaladora (artículos 20 y 18.2).',
    'No hacer la inspección periódica de 5 años en una instalación que figura entre las del apartado 4.1 de la ITC-BT-05, por ejemplo la de un local de pública concurrencia (apartado 4.2).',
    'No corregir los defectos graves en el plazo fijado por el organismo, que no puede superar los 6 meses (apartado 5.2.2).',
    'No guardar el esquema unifilar y las instrucciones de uso y mantenimiento (artículo 19).',
    'Hacer ampliaciones o modificaciones sin tramitar según la ITC-BT-04: es un defecto grave (ITC-BT-05, apartado 6).'])),
  fuentes([(RD, '03/09/2025'), (L21, '08/12/2018')]),
  ('Normas relacionadas', ul([
    '<strong>Lugares de trabajo:</strong> el anexo I, parte A, apartado 12 del Real Decreto 486/1997 trata la instalación eléctrica; véase ' + GLUG + '.',
    '<strong>Equipos de trabajo:</strong> ' + GEQ + '.',
    '<strong>Protección contra incendios:</strong> ' + GINC + '.',
    '<strong>Obras de construcción:</strong> el anexo IV, parte A, apartado 3 del Real Decreto 1627/1997 trata las instalaciones eléctricas de la obra; véase ' + GOBR + '.',
    '<strong>Evaluación de riesgos:</strong> ' + GEVAL + '.']),
    p('Fuentes: ' + RD + '. Una aclaración sobre el texto: la ITC-BT-05, apartado 2.2, cita "el artículo 20 del Reglamento" para las inspecciones, mientras que el Reglamento trata la inspección en su artículo 21; es una incoherencia del texto consolidado, y esta guía cita el artículo 21.')),
  ('Lista de preguntas para la ronda', p('Estas preguntas sirven para la ronda por la instalación y para una ficha de inspección. En cada pregunta de Sí o No, Sí es la buena respuesta; elija N/A si no aplica.'),
    p('<strong>La instalación y sus papeles</strong>'),
    ol(['Local, uso y potencia instalada; ¿figura en alguna categoría del apartado 4.1 de la ITC-BT-05?',
      'Certificado de instalación, esquema unifilar, croquis e instrucciones de uso y mantenimiento guardados.',
      'Modificaciones o ampliaciones desde el certificado: hechas por una empresa instaladora y tramitadas.'], 1),
    p('<strong>Inspección y defectos</strong>'),
    ol(['Fecha de la última inspección del organismo de control, calificación y número de certificado.',
      'Fecha de la próxima inspección (cada 5 o 10 años, si le corresponde).',
      'Defectos anotados: leves, graves o muy graves, y fecha de subsanación.',
      '¿Corregidos los defectos graves dentro del plazo fijado, que no supera los 6 meses?'], 4),
    p('<strong>Estado visible</strong>'),
    ol(['Cuadros, enchufes y cables en buen estado, sin señales de calentamiento ni daños.',
      'Incidencias comunicadas a la empresa instaladora.',
      'Nadie ha modificado la instalación sin empresa instaladora.'], 8)),
  ('Hacerlo desde el móvil con Quickler', p(
    'Lo lento no es la ley, es llevar las fechas y los papeles de cada instalación. Con Quickler recorre el local y responde por WhatsApp o Telegram, con notas de voz, texto o fotos. Quickler coloca cada cosa en su sitio y usted recibe el informe en su formato, en PDF o Word. Vea también ' + il('/es/telegram/', 'WhatsApp o Telegram') + '.',
    'Quickler no sustituye a la empresa instaladora ni al organismo de control: la inspección, los certificados y la responsabilidad siguen siendo de quien la ley señala. Quickler le ahorra volver a escribir lo que ya dijo y fotografió.')),
 ],
 faq=[
  ('¿Qué instalaciones eléctricas entran en el Reglamento de baja tensión?', 'Las de tensión nominal igual o inferior a 1.000 V en corriente alterna y 1.500 V en corriente continua. Fuente: artículo 2.1 del Real Decreto 842/2002.'),
  ('¿Qué tiene que hacer el titular de la instalación?', 'Mantenerla en buen estado de funcionamiento, utilizarla de acuerdo con sus características y no modificarla; las modificaciones las hace una empresa instaladora. Fuente: artículo 20.'),
  ('¿Quién puede hacer una instalación eléctrica?', 'Solo las empresas instaladoras. Al terminar, emiten un certificado de instalación y entregan al titular las instrucciones de uso y mantenimiento con un esquema unifilar y un croquis. Fuente: artículos 18.2, 18.1.d y 19.'),
  ('¿Tienen todas las empresas que inspeccionar su instalación cada cierto tiempo?', 'No: la inspección por organismo de control afecta solo a las instalaciones que enumera la ITC-BT-05 (inicial) y a las que la necesitaron (periódica, cada 5 años), más las zonas comunes de edificios de viviendas de más de 100 kW (cada 10 años). Fuente: ITC-BT-05, apartados 4.1 y 4.2.'),
  ('¿Cada cuánto es la inspección periódica?', 'Cada 5 años para las instalaciones que precisaron inspección inicial, y cada 10 años para las comunes de edificios de viviendas con potencia total instalada superior a 100 kW. Fuente: ITC-BT-05, apartado 4.2.'),
  ('¿Una oficina o una tienda tiene que pasar inspección?', 'No figuran por sí mismas en la lista del apartado 4.1 de la ITC-BT-05. Puede afectarles si son un local de pública concurrencia, expresión que la ITC-BT-05 no define; la ITC-BT-28 enumera, entre otros, comercios y oficinas con presencia de público si la ocupación prevista supera 50 personas. Si tiene dudas, pregunte a un organismo de control o a su comunidad autónoma.'),
  ('¿Qué es un local de pública concurrencia?', 'La ITC-BT-05 no lo define. La ITC-BT-28 enumera como locales de pública concurrencia, entre otros, cines, teatros, hoteles, bares, restaurantes, guarderías y hospitales, con cualquier ocupación, y tiendas, oficinas con público o gimnasios si la ocupación prevista supera 50 personas. Fuente: ITC-BT-28, apartado 1.'),
  ('¿Qué resultados puede dar la inspección?', 'Favorable (sin defectos graves ni muy graves), condicionada (al menos un defecto grave, o uno leve anterior sin corregir) o negativa (al menos un defecto muy grave). Fuente: ITC-BT-05, apartado 5.2.'),
  ('¿Cuánto tiempo hay para corregir un defecto grave?', 'En una instalación en servicio, el que fije el organismo de control, que no puede superar los 6 meses; si vence sin subsanar, el organismo remite el certificado con calificación negativa a la comunidad autónoma. Fuente: ITC-BT-05, apartado 5.2.2.'),
  ('¿Qué pasa con una instalación nueva con defectos?', 'Con calificación condicionada, no hay suministro de energía hasta que se corrija; con calificación negativa, no puede entrar en servicio. Fuente: ITC-BT-05, apartados 5.2.2 y 5.2.3.'),
  ('¿Qué es un defecto grave?', 'El que no supone un peligro inmediato pero puede serlo ante un fallo, o reduce sustancialmente la capacidad de uso de la instalación; por ejemplo, la falta de medidas contra contactos indirectos, la resistencia de tierra elevada o las ampliaciones sin tramitar. Fuente: ITC-BT-05, apartado 6.'),
  ('¿Cuántos años hay que guardar el certificado de instalación?', 'El texto que hemos leído no lo dice, así que no damos un plazo. El titular recibe el certificado y las instrucciones de uso y mantenimiento. Fuente: artículos 18.1 y 19.'),
  ('¿Qué multa hay por no mantener la instalación?', 'La inadecuada conservación y mantenimiento de instalaciones si de ello puede resultar peligro para las personas o los bienes es infracción grave (artículo 31.2.m de la Ley 21/1992) y, si no es grave ni muy grave, leve (artículo 31.3.e). Las graves se multan con hasta 6.000.000 de euros y las leves con hasta 60.000 (artículo 34.1); la calificación de cada caso la hace la administración sancionadora.'),
  ('¿Puedo hacer la ronda por WhatsApp o Telegram?', 'Con Quickler responde a las preguntas de la ronda por WhatsApp o Telegram, con notas de voz, texto o fotos, y recibe el informe en su formato en PDF o Word. No sustituye a la empresa instaladora ni al organismo de control.'),
  ('¿Cuánto cuesta Quickler?', PRICE_T),
 ])

# "El problema" and "Cómo lo resuelve Quickler" (17 Dec 2026): see country_guides_es_common.es_panels for the fixed sentences.
from country_guides_es_common import es_panels
GUIDE.update(es_panels(
 ph='Una inspección cada cinco años y defectos con plazo de seis meses',
 pt='Solo las instalaciones del apartado 4.1 de la ITC-BT-05 necesitan inspección inicial, y las que la necesitaron, "inspección periódica cada 5 años" (apartado 4.2). Si sale un defecto grave en una instalación en servicio, el organismo de control fija "un plazo de corrección que no puede superar los 6 meses" (apartado 5.2.2). Entre una inspección y la siguiente, el titular tiene que acordarse de dónde están el certificado, el esquema unifilar y el último informe.',
 sh='Tenga la instalación, sus papeles y sus defectos en un mismo Registro',
 s1='Cree el Check de la ronda a partir del último informe del organismo de control y la lista de esta guía: uso y potencia, certificado de instalación, esquema unifilar y croquis, fecha de la última inspección con su calificación y número de certificado, defectos y fecha de subsanación.',
 s2='Envíelo al responsable de mantenimiento del local, repetido en los días que elija, por ejemplo cada trimestre.',
 s3='La persona manda fotos de cuadros, enchufes y cables y una nota de voz sobre el estado visible, y dice si se ha hecho alguna modificación y quién la hizo.',
 s4='El Registro guarda la calificación, el número de certificado y la fecha de la última inspección con la foto del certificado, los defectos leves, graves o muy graves con su fecha de subsanación, y las modificaciones hechas por una empresa instaladora.',
 s5='Comparta el Enlace con la empresa instaladora o el organismo de control, o descargue el PDF o el Word.',
 no='No inspecciona su instalación, no decide si figura en el apartado 4.1 de la ITC-BT-05 y no habla en nombre del organismo de control.',
))
