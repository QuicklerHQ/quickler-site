# Spanish law guide: equipos a presion, inspecciones periodicas, niveles A, B y C y registros (Real Decreto 809/2021), 17 Dec 2026.
# Reviewed note: areas/website/country-notes/es-equipos-a-presion-rd-809-2021.md, review es-l1-review-batch3.md.
# Sources as on boe.es on 17 Dec 2026: RD 809/2021 (consolidated, 03/09/2025), Ley 21/1992 (08/12/2018).
# Conditions: the page NEVER says which category or table row a given compressor, tank or boiler falls into (the RD 709/2015 annex II tables are
# images and unread); readers are sent to the plate and documentation; periods are maximums; regional matters say "consulte en su comunidad
# autonoma"; ITC EP-2 to EP-7, transportable vessels and breathing cylinders are not described; the level covered by note 3 is not asserted.
from country_guides_es_common import base, gl, il, boe, PRICE_T, ol, ul, p, a, table, fuentes, B2

RD = boe('BOE-A-2021-16407', 'Real Decreto 809/2021')
L21 = boe('BOE-A-1992-17363', 'Ley 21/1992, de Industria')
GEQ = gl('equipos-de-trabajo-comprobaciones-rd-1215', 'nuestra guía de equipos de trabajo')
GINC = gl('mantenimiento-proteccion-contra-incendios', 'nuestra guía de protección contra incendios')
GACC = gl('accidentes-de-trabajo-parte-delta-orden-tas-2926-2002', 'nuestra guía de accidentes de trabajo')
GCOO = gl('coordinacion-de-actividades-empresariales', 'nuestra guía de coordinación de actividades empresariales')

T1 = table(['Nivel e inspección', 'I-2 y II-2', 'I-1, II-1, III-2 y IV-2', 'III-1 y IV-1'], [
 ['A: empresa instaladora', '4 años', '3 años', '2 años'],
 ['B: organismo de control', '8 años', '6 años', '4 años'],
 ['C: organismo de control', 'no obligatorio', '12 años', '12 años'],
])
T2 = table(['Nivel', 'Quién la hace', 'Periodicidad máxima'], [
 ['A', 'empresa instaladora', '1 año'],
 ['B', 'organismo de control', '3 años'],
 ['C', 'organismo de control', '6 años'],
])
T3 = table(['Nivel', 'I-2 y II-2', 'III-2', 'I-1, II-1 y III-1'], [
 ['B: organismo de control', '12 años', '6 años', '6 años'],
 ['C: organismo de control', 'no obligatorio', 'no obligatorio', '12 años'],
])

GUIDE = base('equipos-a-presion-inspecciones-rd-809-2021', **B2,
 eyebrow='Guía · Equipos a presión',
 title='Equipos a presión: inspecciones periódicas, niveles A, B y C, y registros | Quickler',
 desc='Qué inspecciones periódicas exige el Real Decreto 809/2021 a los equipos a presión, qué son los niveles A, B y C, qué plazos máximos fija y qué registros y revisión anual corresponden al usuario. Con preguntas frecuentes.',
 h1='Equipos a presión: qué inspecciones se hacen, quién las hace y qué debe anotar el usuario.',
 lede='El Real Decreto 809/2021 aprueba el Reglamento de equipos a presión y sus instrucciones técnicas complementarias. Fija las inspecciones periódicas por niveles (A, B y C), quién hace cada una, los plazos máximos, la revisión anual del usuario y el registro que debe llevar. La periodicidad de cada equipo depende de su categoría y del grupo de fluido, que figuran en la placa y en la documentación del equipo: esta guía no dice en qué categoría cae un compresor, un depósito o una caldera concretos, y le remite a esa placa y esa documentación. Los plazos de las tablas son máximos. Esto es una guía práctica, no asesoramiento jurídico.',
 take=['Mire la placa y la documentación de cada equipo: ahí figuran su categoría y su grupo de fluido, que deciden el plazo (anexo III, tablas 1 a 3).',
  'Los plazos del reglamento son máximos y deben reducirse si el organismo de control considera que el estado del equipo lo requiere (artículo 6.5).',
  'Examine los equipos al menos una vez al año, con los siete puntos del artículo 9.5.',
  'Ordene las inspecciones periódicas que correspondan (artículo 9.6) y lleve un registro actualizado (artículo 9.7).',
  'Si hay un accidente con daños importantes, notifique al órgano de industria de su comunidad autónoma en un máximo de 24 horas y envíe el informe en un mes (artículo 13).',
  'Anote las fechas con Quickler por WhatsApp o Telegram; la obligación y la responsabilidad siguen siendo del usuario.'],
 panels=[
  ('Qué exige la norma', ul([
    'El reglamento se aplica a la instalación, las inspecciones periódicas, la reparación y la modificación de los equipos a presión con presión máxima admisible superior a 0,5 bar: los equipos del Real Decreto 709/2015, los recipientes a presión simples, los recipientes transportables y las tuberías de conducción de cualquier fluido (artículo 1.2). Quedan fuera, entre otros, los que tienen un reglamento de seguridad específico y las redes de agua, de combustibles y contra incendios (artículo 1.3).',
    'Los equipos de las categorías I a IV del Real Decreto 709/2015, o asimilados, están sujetos a inspecciones periódicas (artículos 3.2 y 6.1). Los demás equipos de más de 0,5 bar deben cumplir igualmente el artículo 9, salvo sus apartados 6, 7 y 8 (artículos 1.2.e y 9.10).',
    'Las inspecciones periódicas las hace una empresa instaladora de equipos a presión o un organismo de control habilitado; el anexo III dice quién hace cada nivel y cada cuánto (artículos 6.4 y 6.5).',
    'Los plazos se cuentan desde la fecha de fabricación o desde la inspección periódica anterior; si no se conoce la de fabricación, desde la del certificado de instalación o el año marcado en el equipo (artículo 6.5).',
    'Los equipos anteriores a la entrada en vigor del reglamento (2 de enero de 2022) siguen rigiéndose por las prescripciones técnicas que les fueran de aplicación, "salvo en lo relativo a lo indicado en los Capítulos III y IV, y en su caso del Capítulo II" del nuevo reglamento (disposición adicional primera, apartado 1). Lea esa disposición en el BOE para su equipo.',
    'El registro del equipo, las placas y los trámites los gestiona el órgano de industria de su comunidad autónoma: consulte en su comunidad autónoma.']),
    p('Fuentes: ' + RD + ' (artículos 1, 3, 6 y 9, y disposición adicional primera).')),
  ('Los niveles de inspección A, B y C', ul([
    '<strong>Nivel A, inspección en servicio:</strong> "una comprobación de la documentación de los equipos a presión y una completa inspección visual de todas las partes sometidas a presión, accesorios de seguridad, dispositivos de control y condiciones reglamentarias, no siendo necesario retirar el calorifugado". La hacen empresas instaladoras de la categoría correspondiente, sin poner el equipo fuera de servicio. Si hay motivos razonables de deterioro, sigue una inspección de nivel B por un organismo de control.',
    '<strong>Nivel B, inspección fuera de servicio:</strong> como mínimo la comprobación de nivel A, la inspección visual de las zonas de mayor esfuerzo y corrosión, la comprobación de espesores, la comprobación y prueba de los accesorios de seguridad y los ensayos no destructivos necesarios. La hacen los organismos de control habilitados con el equipo fuera de servicio.',
    '<strong>Nivel C, fuera de servicio con prueba de presión:</strong> como mínimo el nivel B más "una prueba de presión hidrostática" en las condiciones de la primera prueba o la del etiquetado, o una prueba especial sustitutiva indicada por el fabricante o autorizada por la comunidad autónoma.']),
    p('Fuentes: ' + RD + ' (anexo III, apartado 2).')),
  ('Plazos máximos: las tablas del anexo III', p(
    'Los plazos son máximos: "deberán considerarse como máximos, debiendo disminuirse" si el organismo de control considera que el estado del equipo lo requiere, y en ese caso lo notifica al órgano de la comunidad autónoma (artículo 6.5). La categoría y el grupo de fluido de cada equipo (por ejemplo "III-1") figuran en su placa y en su documentación: compruébelos allí. Esta guía no dice en qué categoría cae un equipo concreto.',
    '<strong>Tabla 1, recipientes para gases y líquidos</strong> (por categoría y grupo de fluido):'),
    T1,
    p('<strong>Tabla 2, equipos con llama o aporte de calor para vapor o agua sobrecalentada</strong>, categorías I a IV (se excluyen las ollas a presión):'),
    T2,
    p('<strong>Tabla 3, tuberías</strong> (por categoría y grupo de fluido):'),
    T3,
    p('<strong>Extintores.</strong> Se someten "exclusivamente a las pruebas de nivel C cada cinco años", por empresas mantenedoras habilitadas conforme al Real Decreto 513/2017, y tienen una vida útil de veinte años desde su fabricación (anexo III, nota 1.ª). Véase ' + GINC + '.',
    '<strong>Aire comprimido o nitrógeno.</strong> En los recipientes de aire comprimido o nitrógeno con producto de presión máxima de servicio (bar) por volumen (litros) menor de 5.000, las pruebas de las tablas pueden hacerlas empresas instaladoras de equipos a presión (anexo III, nota 3.ª).',
    'Fuentes: ' + RD + ' (artículo 6.5 y anexo III, apartado 1 y notas).')),
  ('Calderas', p(
    'La instrucción técnica ITC EP-1 trata las calderas. Sus periodicidades máximas, para las categorías I a IV, son (artículo 9 de la ITC): nivel A por una empresa instaladora de categoría EIP-2, cada año; nivel B por el fabricante de la caldera habilitado como empresa instaladora EIP-2, cada tres años; y nivel C por un organismo de control, cada seis años.'),
    ul(['<strong>El usuario</strong> designa a una persona capacitada para operar la caldera mientras funciona, mantiene los sistemas, dispone del libro de la instalación (o de registros equivalentes) con las comprobaciones de seguridad, el control del agua de alimentación, los fallos, las inspecciones, las reparaciones y las modificaciones, y de la documentación mínima, incluido un manual de seguridad del operador redactado por el propio usuario (artículo 12 de la ITC).',
      'Las calderas de clase segunda, de vapor o agua sobrecalentada, las conduce un operador industrial de calderas, que acredita su capacitación por una de las siete vías del artículo 13.3.2 de la ITC (título universitario, formación profesional o certificado de profesionalidad, examen ante la comunidad autónoma, competencia reconocida por experiencia, cualificación reconocida de otro Estado miembro de la Unión Europea, certificación ENAC o carné anterior).',
      'Son de clase primera las calderas pirotubulares con producto de presión máxima de servicio (bar) por volumen total (litros) inferior a 15.000, las acuotubulares con ese producto inferior a 50.000 y las que cumplan los límites de fluido térmico del artículo 3.1 de la ITC; son de clase segunda las que igualen o superen esos valores (artículo 3 de la ITC).',
      'Quedan fuera de la ITC, entre otras, algunas calderas de agua caliente y de vapor del Real Decreto 709/2015 (artículo 1.2 de la ITC): lea el texto para su caso.']),
    p('Fuentes: ' + RD + ' (ITC EP-1, artículos 1, 3, 9, 12 y 13).')),
  ('Obligaciones del usuario y registros', ul([
    '<strong>Documentación (artículo 9.3):</strong> mientras los equipos estén instalados, tener al menos la declaración de conformidad en su caso, las instrucciones del fabricante y, si procede, el certificado de instalación, el proyecto, el acta de la última inspección periódica y las certificaciones de reparaciones o modificaciones, a disposición de la comunidad autónoma y de las empresas que hagan el mantenimiento, las reparaciones y las inspecciones.',
    '<strong>Revisión anual (artículo 9.5):</strong> mantener según las instrucciones del fabricante, "debiendo examinarlos al menos una vez al año": a) estado superficial y calorifugado; b) anclajes; c) fugas; d) manómetros, termómetros e instrumentación; e) válvulas de seguridad (precintado y fugas) y otros dispositivos; f) purga de condensados, accionándola para verificarla; g) placas de identificación e instalación.',
    '<strong>Inspecciones (artículo 9.6):</strong> ordenar las inspecciones periódicas que correspondan.',
    '<strong>Registro (artículo 9.7):</strong> "disponer y mantener al día un registro" de los equipos de categorías I a IV y de las instalaciones, excepto extintores y equipos que no requieren inspecciones periódicas, con las fechas de las inspecciones periódicas, las operaciones de mantenimiento del apartado 5 y las modificaciones o reparaciones.',
    '<strong>Baja (artículo 9.11):</strong> comunicar la baja de las instalaciones y los equipos.',
    '<strong>Certificado (artículo 6.6):</strong> el certificado de inspección lleva el contenido mínimo del anexo IV; el original queda con el usuario y la copia con quien inspeccionó, a disposición de la comunidad autónoma. Los niveles B y C los presenta el organismo de control en el órgano de la comunidad autónoma.',
    '<strong>Placa (artículo 6.7 y anexo III, apartado 4):</strong> la placa de instalación e inspecciones periódicas va en lugar visible; en ella se anotan las fechas de los niveles B y C, con el número de identificación de la comunidad autónoma, la presión máxima de servicio, la presión de prueba y la categoría y el grupo.',
    '<strong>Riesgo grave e inminente (artículo 6.10):</strong> el inspector paraliza la instalación y lo notifica de inmediato a la comunidad autónoma.']),
    p('Fuentes: ' + RD + ' (artículos 6 y 9 y anexo III).')),
  ('Accidentes', p(
    'Ante un accidente con daños importantes a personas, al medio ambiente o a la instalación, hay que notificarlo al órgano de industria de la comunidad autónoma "lo antes posible y, en todo caso, en un plazo no superior a veinticuatro horas", y enviar un informe "en el plazo de un mes" (artículo 13). Es "sin perjuicio" de la notificación laboral: véase ' + GACC + '.',
    'Fuentes: ' + RD + ' (artículo 13).')),
  ('Sanciones', p(
    'El artículo 15 dice que las infracciones se sancionan de acuerdo con el título V de la ' + L21 + ': hasta 60.000 euros las leves, hasta 6.000.000 las graves y hasta 100.000.000 las muy graves (artículo 34.1 de esa ley). Las comunidades autónomas pueden ordenar la paralización de un equipo con riesgo grave e inminente (artículo 15, párrafo segundo). La calificación de cada caso la decide el órgano de su comunidad autónoma: consulte en su comunidad autónoma.',
    'Fuentes: ' + RD + ' (artículo 15) y ' + L21 + ' (artículo 34).')),
  ('Errores frecuentes', ol([
    'Suponer el plazo de un equipo sin mirar su placa y su documentación (anexo III).',
    'Tomar los plazos como fijos cuando son máximos y pueden reducirse (artículo 6.5).',
    'No examinar los equipos al menos una vez al año o no purgar los condensados para verificarlo (artículo 9.5).',
    'No llevar el registro al día con fechas de inspecciones, mantenimiento y reparaciones (artículo 9.7).',
    'Contar los plazos desde una fecha equivocada, en vez de la fabricación o la inspección anterior (artículo 6.5).',
    'No tener el acta de la última inspección y los certificados a mano (artículo 9.3).',
    'Dar por hecho que un equipo anterior a 2022 queda fuera sin leer la disposición adicional primera.'])),
  fuentes([(RD, '03/09/2025'), (L21, '08/12/2018')]),
  ('Normas relacionadas', ul([
    '<strong>Equipos de trabajo:</strong> ' + GEQ + '.',
    '<strong>Protección contra incendios (extintores):</strong> ' + GINC + '.',
    '<strong>Accidentes de trabajo:</strong> ' + GACC + '.',
    '<strong>Coordinación de actividades:</strong> ' + GCOO + '.'])),
  ('Lista de preguntas para cada equipo', p('Estas preguntas sirven para la ficha de cada equipo. En cada pregunta de Sí o No, Sí es la buena respuesta; elija N/A si no aplica.'),
    p('<strong>El equipo</strong>'),
    ol(['Tipo de equipo y ubicación.',
      'Número de identificación de la comunidad autónoma, presión máxima de servicio, categoría y grupo, tal como figuran en la placa.'], 1),
    p('<strong>Inspecciones</strong>'),
    ol(['Nivel (A, B o C), fecha, quién la hizo y resultado de la última inspección periódica.',
      'Fecha límite de la siguiente, según la placa y la documentación.',
      '¿Acta o certificado de la última inspección guardado?'], 3),
    p('<strong>Revisión y registro</strong>'),
    ol(['Fecha de la última revisión anual y quién la hizo.',
      '¿Revisados los siete puntos del artículo 9.5 (superficie, anclajes, fugas, instrumentación, válvulas de seguridad, purga y placas)?',
      '¿Registro al día con inspecciones, mantenimiento, reparaciones y modificaciones?'], 6),
    p('<strong>Calderas</strong>'),
    ol(['Operador designado y su acreditación.', 'Libro de la instalación o registro equivalente al día.'], 9)),
  ('Hacerlo desde el móvil con Quickler', p(
    'Lo lento no es la ley, es llevar las fechas de cada equipo. Con Quickler responde a las preguntas por WhatsApp o Telegram, con notas de voz, texto o fotos. Quickler coloca cada cosa en su sitio y usted recibe el informe en su formato, en PDF o Word. Vea también ' + il('/es/telegram/', 'WhatsApp o Telegram') + '.',
    'Quickler no sustituye a la empresa instaladora ni al organismo de control: la inspección, el plazo de cada equipo y la responsabilidad siguen siendo del usuario. Quickler le ahorra volver a escribir lo que ya dijo y fotografió.')),
 ],
 faq=[
  ('¿Qué equipos a presión regula el Real Decreto 809/2021?', 'Los de presión máxima admisible superior a 0,5 bar: los del Real Decreto 709/2015, los recipientes a presión simples, los recipientes transportables y las tuberías de conducción de cualquier fluido, salvo las exclusiones del artículo 1.3. Fuente: artículo 1.'),
  ('¿Qué son los niveles A, B y C?', 'Tres tipos de inspección periódica: A, en servicio, por una empresa instaladora; B, fuera de servicio, por un organismo de control; y C, fuera de servicio con prueba de presión hidrostática, por un organismo de control. Fuente: anexo III, apartado 2.'),
  ('¿Cada cuánto se inspecciona mi compresor o mi depósito?', 'Depende de la categoría y del grupo de fluido del equipo, que figuran en su placa y en su documentación. Esta guía no dice en qué categoría cae un equipo concreto: compruebe la placa y la documentación y consulte las tablas del anexo III.'),
  ('¿Los plazos son fijos?', 'No, son máximos: deben disminuirse si el organismo de control considera que el estado del equipo lo requiere. Fuente: artículo 6.5.'),
  ('¿Desde cuándo se cuentan los plazos?', 'Desde la fecha de fabricación o desde la inspección periódica anterior; si no se conoce la de fabricación, desde la del certificado de instalación o el año marcado en el equipo. Fuente: artículo 6.5.'),
  ('¿Cada cuánto hay que examinar los equipos?', 'El usuario debe examinarlos al menos una vez al año, con los siete puntos del artículo 9.5.'),
  ('¿Hay que llevar un registro?', 'Sí: el usuario debe disponer y mantener al día un registro de los equipos de categorías I a IV y de las instalaciones, con las fechas de las inspecciones, el mantenimiento y las modificaciones o reparaciones; se exceptúan los extintores y los equipos que no requieren inspecciones periódicas. Fuente: artículo 9.7.'),
  ('¿Y los extintores?', 'Solo pasan las pruebas de nivel C cada cinco años, por empresas mantenedoras habilitadas conforme al Real Decreto 513/2017, y tienen una vida útil de veinte años desde la fabricación. Fuente: anexo III, nota 1.ª.'),
  ('¿Quién conduce una caldera de vapor?', 'Las calderas de clase segunda, de vapor o agua sobrecalentada, las conduce un operador industrial de calderas acreditado por una de las vías del artículo 13.3.2 de la ITC EP-1.'),
  ('¿Cuándo hay que notificar un accidente?', 'Al órgano de industria de la comunidad autónoma, lo antes posible y en un plazo no superior a 24 horas, con un informe en el plazo de un mes. Fuente: artículo 13.'),
  ('¿Qué multas hay?', 'El artículo 15 remite al título V de la Ley 21/1992, cuyo artículo 34.1 fija un máximo de 60.000 euros para las leves, 6.000.000 para las graves y 100.000.000 para las muy graves. La calificación de cada caso la decide su comunidad autónoma.'),
  ('¿Depende de mi comunidad autónoma?', 'El registro del equipo, las placas y los trámites los gestiona el órgano de industria de su comunidad autónoma: consulte en su comunidad autónoma.'),
  ('¿Puedo llevar las fechas de los equipos por WhatsApp o Telegram?', 'Con Quickler responde a las preguntas por WhatsApp o Telegram, con notas de voz, texto o fotos, y recibe el informe en su formato en PDF o Word. No sustituye a la empresa instaladora ni al organismo de control.'),
  ('¿Cuánto cuesta Quickler?', PRICE_T),
 ])

# "El problema" and "Cómo lo resuelve Quickler" (17 Dec 2026): see country_guides_es_common.es_panels for the fixed sentences.
from country_guides_es_common import es_panels
GUIDE.update(es_panels(
 ph='Plazos máximos por equipo y una notificación de 24 horas si hay un accidente',
 pt='Los plazos del reglamento son máximos y "deben reducirse si el organismo de control considera que el estado del equipo lo requiere" (artículo 6.5). Además el usuario examina los equipos al menos una vez al año, con los siete puntos del artículo 9.5, y lleva un registro actualizado (artículo 9.7). Con varios equipos, el trabajo es saber la categoría, el nivel, la fecha de la última inspección y el acta de cada uno.',
 sh='Tenga la ficha, la revisión anual y el acta de cada equipo a mano',
 s1='Cree un Check por equipo con la lista de esta guía: número de identificación de la comunidad autónoma, presión máxima de servicio, categoría y grupo de la placa, nivel de inspección (A, B o C), fecha y resultado de la última, y los siete puntos de la revisión anual del artículo 9.5.',
 s2='Envíelo a quien tiene a su cargo el equipo, repetido en los días que elija, por ejemplo cada año para la revisión.',
 s3='La persona manda una foto de la placa, de los instrumentos y de las válvulas y dice el estado de cada punto de la revisión.',
 s4='El Registro guarda, por equipo, la fecha de la última revisión anual con sus siete puntos, el nivel, la fecha y el resultado de la última inspección periódica con la foto del acta, y las reparaciones y modificaciones que la persona cuente.',
 s5='Comparta el Enlace con el organismo de control o descargue el PDF o una hoja de cálculo con todos los equipos.',
 no='No inspecciona los equipos, no decide su categoría ni su plazo, no notifica un accidente y no habla en nombre del órgano de industria de su comunidad autónoma.',
))
