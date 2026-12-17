# Spanish law guide: ascensores, mantenimiento, inspecciones periodicas y registros (Real Decreto 355/2024, ITC AEM 1), 17 Dec 2026.
# Reviewed note: areas/website/country-notes/es-ascensores-inspecciones-rd-355-2024.md, review es-l1-review-batch3.md.
# Sources as on boe.es on 17 Dec 2026: RD 355/2024 (consolidated, 03/09/2025), Ley 21/1992 (08/12/2018).
# Conditions: registry, communications and sanctions are run by each comunidad autonoma ("consulte en su comunidad autonoma"); UNE standards
# are not quoted; what RD 164/2025 changed in art. 11.6.a is unconfirmed and left off; whether the Ley 21/1992 amounts were updated is unconfirmed
# (the amounts are given as in the text read, with that caveat on the date); arts 2, 6, 8, 9, 10 and most annexes unread, so not described.
from country_guides_es_common import base, gl, il, boe, PRICE_T, ol, ul, p, a, table, fuentes, B2

RD = boe('BOE-A-2024-7258', 'Real Decreto 355/2024')
L21 = boe('BOE-A-1992-17363', 'Ley 21/1992, de Industria')
GEQ = gl('equipos-de-trabajo-comprobaciones-rd-1215', 'nuestra guía de equipos de trabajo')
GCOO = gl('coordinacion-de-actividades-empresariales', 'nuestra guía de coordinación de actividades empresariales')
GINC = gl('mantenimiento-proteccion-contra-incendios', 'nuestra guía de protección contra incendios')
GLUG = gl('lugares-de-trabajo-rd-486-orden-limpieza-botiquin', 'nuestra guía de lugares de trabajo')

INSP = table(['Ascensor instalado en', 'Inspección periódica, como mínimo'], [
 ['edificios de uso industrial o lugares de pública concurrencia', 'cada dos años'],
 ['edificios de más de veinte viviendas, o con más de cuatro plantas servidas', 'cada cuatro años'],
 ['los no incluidos en los casos anteriores', 'cada seis años'],
])
DEF = table(['Resultado', 'Qué dice el texto', 'Plazo'], [
 ['Favorable sin defectos', 'etiqueta verde (anexo IX)', 'sin plazo de reparación'],
 ['Favorable con defectos leves', 'los defectos leves deben subsanarse; los no subsanados o reiterados pueden sancionarse', 'como máximo antes de seis meses desde la fecha de su detección (11.9.a)'],
 ['Desfavorable con defectos graves', 'el inspector fija el plazo de subsanación; etiqueta "CONDICIONADA"', 'en ningún caso superior a seis meses desde la visita; nueva visita el día hábil siguiente al vencimiento o en 30 días desde la comunicación de subsanación (11.9.b)'],
 ['Desfavorable con defectos muy graves', 'fuera de servicio hasta que se subsanen; el organismo de control envía el certificado al órgano competente', 'en 24 horas el envío; para volver a funcionar, nueva inspección periódica completa por el mismo organismo (11.9.c)'],
])

GUIDE = base('ascensores-inspecciones-rd-355-2024', **B2,
 eyebrow='Guía · Ascensores',
 title='Ascensores: mantenimiento, inspecciones periódicas y registros | Quickler',
 desc='Cada cuánto se revisa un ascensor, cada cuánto se inspecciona según el tipo de edificio, qué plazos hay para reparar defectos y qué documentación conserva el titular, según el Real Decreto 355/2024 (ITC AEM 1). Con preguntas frecuentes.',
 h1='Ascensores: qué debe hacer el titular, cada cuánto se revisa y se inspecciona, y qué papeles guardar.',
 lede='El Real Decreto 355/2024 aprueba la instrucción técnica ITC AEM 1 "Ascensores": las condiciones de seguridad, la puesta en servicio, el mantenimiento y la inspección. El titular del ascensor solo puede permitir su uso mientras tenga contratado el mantenimiento con una empresa conservadora habilitada, y debe contratar la inspección periódica a su debido tiempo. Esta guía recoge, con el artículo en cada caso, la frecuencia del mantenimiento, las inspecciones periódicas según el tipo de edificio, los plazos de reparación de los defectos, la documentación del titular y lo que dice el texto sobre sanciones. El registro, las comunicaciones y las sanciones los gestiona el órgano de industria de su comunidad autónoma: consulte en su comunidad autónoma. Esto es una guía práctica, no asesoramiento jurídico.',
 take=['Tenga contratado el mantenimiento con una empresa conservadora habilitada: sin contrato, el titular no debería permitir el uso del ascensor (artículo 4.1).',
  'La inspección periódica la contrata el titular con un organismo de control; "no podrá ser contratada en ningún caso por la empresa conservadora" (artículo 4.5).',
  'Cada dos, cuatro o seis años, según el edificio, como mínimo (artículo 11.4). La empresa conservadora le avisa con tres meses de antelación como mínimo (artículos 7.6 y 11.6.a).',
  'Guarde la documentación del artículo 4.8: registro de puesta en servicio, ficha técnica, manual, registro de mantenimiento, contrato y certificados de inspección.',
  'Si hay un accidente, informe de inmediato a la empresa conservadora y deje el ascensor fuera de servicio hasta recibir instrucciones del órgano de industria (artículos 4.3 y 13.1).',
  'Anote las fechas con Quickler por WhatsApp o Telegram; la obligación y la responsabilidad siguen siendo del titular.'],
 panels=[
  ('Qué exige la norma', ul([
    'La instrucción define las condiciones de seguridad de los ascensores y el procedimiento de puesta en servicio y modificación, con los requisitos de mantenimiento e inspección (artículo 1.1). Se aplica a los ascensores salvo las exclusiones del artículo 1.2, entre ellas los aparatos de obras de construcción, las escaleras mecánicas y los andenes móviles, los aparatos de elevación vinculados a una máquina para acceso a puestos de trabajo, y los aparatos con solo dos paradas que sirvan una distancia vertical menor que la existente entre dos plantas de un edificio, con una distancia máxima de tres metros entre las dos paradas (artículo 1.2.l).',
    'El titular es responsable de permitir el uso solo mientras tenga contratado el servicio de mantenimiento con una empresa conservadora habilitada, y de contratar la inspección periódica a su debido tiempo (artículo 4.1).',
    'El mantenimiento lo hacen solo empresas conservadoras (artículo 5.1), con un plan de mantenimiento por ascensor (artículo 5.3). Las inspecciones las hacen organismos de control que cumplan el Real Decreto 2200/1995 y estén acreditados en el campo de ascensores (artículo 11.1); pueden ser iniciales, periódicas y otras (artículo 11.2).',
    'La puesta en servicio, el número de registro (RAE) y su tramitación dependen del órgano de la comunidad autónoma (artículo 3.1): consulte en su comunidad autónoma.']),
    p('Fuentes: ' + RD + ' (artículos 1, 3, 4, 5 y 11).')),
  ('Mantenimiento: cada cuánto', p(
    'Las revisiones presenciales de mantenimiento preventivo se hacen "al menos, en los plazos siguientes" (artículo 5.4):'),
    ul(['<strong>Cada cuatro meses:</strong> los ascensores de viviendas unifamiliares y los puestos en servicio con declaración CE (Real Decreto 1644/2008) o UE (Reglamento (UE) 2023/1230) "instalados en edificios de viviendas de hasta tres paradas y que no puedan dar servicio a más de 20 viviendas en total" (artículo 5.4.a).',
      '<strong>Cada mes:</strong> "Los demás ascensores", sin que puedan transcurrir menos de 20 días ni más de 45 días entre cada revisión presencial (artículo 5.4.b).']),
    p('<strong>Boletín de cada revisión.</strong> La empresa conservadora lo entrega al titular "en un plazo máximo de diez días tras cada actuación" (artículo 5.5.a). Lleva fecha, horas de inicio y fin, identificación de la empresa y del conservador, número RAE, serie y dirección, trabajos hechos y firma; va en papel salvo acuerdo con el titular de enviarlo por vía electrónica fidedigna. La empresa conservadora conserva los boletines ordinarios hasta la primera inspección periódica con resultado favorable y entre inspecciones favorables, con el registro de los doce meses anteriores a la última (artículo 5.5.b).',
    '<strong>Averías.</strong> La empresa conservadora garantiza el envío de personal "en plazo máximo de 24 horas" si el ascensor está parado sin personas atrapadas, e inmediatamente si hay personas atrapadas o accidentes (artículo 7.2).',
    'Fuentes: ' + RD + ' (artículos 5 y 7).')),
  ('Inspección periódica: cada cuánto', p(
    'Las inspecciones periódicas "se realizarán, como mínimo, en los siguientes plazos" (artículo 11.4):'),
    INSP,
    p('<strong>Lugares de pública concurrencia.</strong> El artículo 11.4 da una lista propia, que conviene leer en el BOE para su caso. En resumen: los locales de espectáculos y actividades recreativas, cualquiera que sea su capacidad; los locales de reunión, trabajo y usos sanitarios, cualquiera que sea su ocupación (templos, museos, hoteles, bares, restaurantes, aeropuertos, estaciones, hospitales, guarderías y otros que enumera el texto); y, con una ocupación prevista de más de 50 personas, bibliotecas, centros de enseñanza, establecimientos comerciales, edificios de oficinas, gimnasios y otros que enumera el texto. La ocupación prevista se calcula con una persona por cada 0,8 m2 de superficie útil, excepto pasillos, repartidores, vestíbulos, almacenes y servicios. En un edificio mixto se aplica el criterio de "uso principal": una consulta médica o un despacho de abogados en un edificio residencial no lo convierte en de pública concurrencia.',
    '<strong>Aviso de la empresa conservadora.</strong> Notifica al titular, de forma fidedigna, con una antelación mínima de tres meses, la fecha en que corresponde la próxima inspección periódica (artículo 7.6). Si pasa el plazo sin inspección, el ascensor debe quedar fuera de servicio el día siguiente hábil y la empresa conservadora lo comunica en 24 horas al titular y al órgano de industria (artículos 11.6.a y 7.7). El artículo 11.6.a fue modificado por el Real Decreto 164/2025: lea la redacción vigente en el BOE.',
    '<strong>Baja temporal.</strong> Si el ascensor lleva parado más de tres meses, antes de reanudar el servicio debe hacerse una revisión de mantenimiento con alcance de revisión anual; y si durante la baja se superó el plazo de la inspección, el alta debe ir precedida de una inspección periódica favorable sin defectos (artículo 4.7).',
    'Fuentes: ' + RD + ' (artículos 4.7, 7.6, 7.7, 11.4 y 11.6).')),
  ('Resultado de la inspección y plazos de reparación', p(
    'Los defectos se clasifican en leves, graves y muy graves o críticos (artículo 11.8). Según el artículo 11.9:'),
    DEF,
    p('El organismo de control entrega los certificados al órgano de industria, al titular y a la empresa conservadora "en el plazo de 15 días desde la fecha de la inspección" (artículo 11.10). Hay inspecciones "otras" después de un accidente con daños, o cuando lo determine la comunidad autónoma (artículo 11.5). El protocolo de inspección es el que cada comunidad autónoma tenga establecido (artículo 11.7).',
    'Fuentes: ' + RD + ' (artículos 11.5 y 11.7 a 11.10).')),
  ('Documentación del titular y accidentes', p(
    'El titular conserva, en original o copia, y a disposición del órgano de la comunidad autónoma (artículo 4.8):'),
    ul(['el registro de puesta en servicio emitido por el órgano competente de la comunidad autónoma;',
      'en su caso, la declaración de conformidad CE o UE;',
      'la ficha técnica y el manual de funcionamiento;',
      'el registro de mantenimiento y el contrato de mantenimiento con una empresa habilitada;',
      'los certificados de inspección periódica.']),
    p('<strong>Accidentes.</strong> En caso de accidente, el titular informa inmediatamente a la empresa conservadora, que lo comunica al órgano de la comunidad autónoma en un máximo de 24 horas desde que lo conoce (artículos 4.3, 7.8 y 13). Si hay daños a personas o al aparato, el ascensor queda fuera de servicio hasta recibir instrucciones del órgano; para volver a servicio hace falta una inspección con alcance de periódica, favorable y sin defectos, por un organismo de control distinto del anterior (artículo 13.1).',
    'Fuentes: ' + RD + ' (artículos 4, 7 y 13).')),
  ('Ascensores existentes', p(
    'La disposición adicional cuarta obliga a incorporar medidas mínimas en los ascensores anteriores a la entrada en vigor del real decreto, salvo los que ya tengan declaración CE o UE. Los plazos y las medidas (nivelación, protección de puertas, comunicación bidireccional en cabina, sustitución de guías y contrapesos, control de carga) están en el anexo VII y dependen de la fecha de instalación y de cuándo se detecte la carencia. Léalo en el BOE para su ascensor. Si hay imposibilidad técnica, el titular pide la exoneración al órgano de la comunidad autónoma con un informe favorable de un organismo de control (disposición transitoria primera, apartado 2).',
    'Fuentes: ' + RD + ' (disposición adicional cuarta, disposición transitoria primera y anexo VII).')),
  ('Sanciones', p(
    'El artículo 14 del real decreto dice que las infracciones se clasifican y sancionan de acuerdo con el título V de la ' + L21 + '. El artículo 34.1 de esa ley fija como máximo 60.000 euros para las leves, 6.000.000 para las graves y 100.000.000 para las muy graves. Entre las graves están no tener contrato de mantenimiento con una empresa habilitada donde es obligatorio (31.2.d), la inadecuada conservación y mantenimiento si de ello puede resultar un peligro (31.2.m) y mantener en funcionamiento instalaciones sin haber superado favorablemente las inspecciones exigidas (31.2.p). Entre las leves, no subsanar en el plazo del acta las deficiencias detectadas, si no es grave (31.3.d).',
    'La calificación de cada caso la decide el órgano de su comunidad autónoma: consulte en su comunidad autónoma.',
    'Fuentes: ' + RD + ' (artículo 14) y ' + L21 + ' (artículos 31 y 34).')),
  ('Errores frecuentes', ol([
    'Dejar que la empresa conservadora contrate la inspección periódica: no puede hacerlo (artículo 4.5).',
    'Pasar de los 45 días, o hacer la revisión con menos de 20 días de separación, en un ascensor con mantenimiento mensual (artículo 5.4.b).',
    'No recibir o no guardar el boletín de cada revisión: se entrega en un máximo de diez días (artículo 5.5.a).',
    'Dejar pasar la fecha de la inspección periódica sin organismo de control contratado (artículos 4.1 y 11.4).',
    'Reanudar un ascensor parado más de tres meses sin la revisión previa (artículo 4.7).',
    'Poner de nuevo en servicio un ascensor tras un accidente con daños sin inspección favorable de otro organismo (artículo 13.1).',
    'No guardar el contrato de mantenimiento ni los certificados de inspección (artículo 4.8).'])),
  fuentes([(RD, '03/09/2025'), (L21, '08/12/2018')]),
  ('Normas relacionadas', ul([
    '<strong>Equipos de trabajo:</strong> ' + GEQ + '.',
    '<strong>Coordinación de actividades:</strong> ' + GCOO + ' (la empresa conservadora es una empresa externa).',
    '<strong>Protección contra incendios:</strong> ' + GINC + '.',
    '<strong>Lugares de trabajo:</strong> ' + GLUG + '.'])),
  ('Lista de preguntas para cada ascensor', p('Estas preguntas sirven para la ficha de cada ascensor. En cada pregunta de Sí o No, Sí es la buena respuesta; elija N/A si no aplica.'),
    p('<strong>El ascensor</strong>'),
    ol(['Número RAE, dirección, titular y tipo de edificio.',
      'Empresa conservadora y contrato en vigor.'], 1),
    p('<strong>Mantenimiento</strong>'),
    ol(['Fecha de la última revisión y frecuencia que corresponde (cuatro meses o mensual).',
      '¿Boletín de la revisión recibido en diez días?'], 3),
    p('<strong>Inspección</strong>'),
    ol(['Fecha de la última inspección periódica, resultado y etiqueta.',
      'Fecha límite de la próxima, según el tipo de edificio.',
      '¿Aviso de la empresa conservadora recibido con tres meses de antelación?',
      'Defectos leves o graves con su fecha límite.',
      '¿Defectos subsanados dentro del plazo?'], 5),
    p('<strong>Documentación e incidentes</strong>'),
    ol(['Documentación del artículo 4.8 guardada.',
      'Accidentes o incidentes con fecha, hora y a quién se comunicó.'], 10)),
  ('Hacerlo desde el móvil con Quickler', p(
    'Lo lento no es la ley, es llevar las fechas de cada ascensor. Con Quickler responde a las preguntas por WhatsApp o Telegram, con notas de voz, texto o fotos. Quickler coloca cada cosa en su sitio y usted recibe el informe en su formato, en PDF o Word. Vea también ' + il('/es/telegram/', 'WhatsApp o Telegram') + '.',
    'Quickler no sustituye a la empresa conservadora ni al organismo de control: el mantenimiento, la inspección y la responsabilidad siguen siendo del titular. Quickler le ahorra volver a escribir lo que ya dijo y fotografió.')),
 ],
 faq=[
  ('¿Quién es responsable del ascensor?', 'El titular: solo debería permitir el uso mientras tenga contratado el mantenimiento con una empresa conservadora habilitada, y debe contratar la inspección periódica a su debido tiempo. Fuente: artículo 4.1 del Real Decreto 355/2024.'),
  ('¿Cada cuánto se revisa un ascensor?', 'Cada cuatro meses los de viviendas unifamiliares y los instalados en edificios de viviendas de hasta tres paradas que no den servicio a más de 20 viviendas en total (con declaración CE o UE); los demás, cada mes, con entre 20 y 45 días entre revisiones. Fuente: artículo 5.4.'),
  ('¿Cada cuánto se inspecciona?', 'Como mínimo cada dos años en edificios de uso industrial o lugares de pública concurrencia; cada cuatro en edificios de más de veinte viviendas o con más de cuatro plantas servidas; y cada seis en los demás. Fuente: artículo 11.4.'),
  ('¿Puede la empresa conservadora contratar la inspección?', 'No. "La inspección periódica no podrá ser contratada en ningún caso por la empresa conservadora". Fuente: artículo 4.5.'),
  ('¿Quién avisa de la fecha de la inspección?', 'La empresa conservadora, de forma fidedigna y con una antelación mínima de tres meses. Fuente: artículo 7.6.'),
  ('¿Qué plazo hay para reparar un defecto leve?', 'Como máximo antes de seis meses desde la fecha de su detección. Fuente: artículo 11.9.a.'),
  ('¿Y un defecto grave?', 'El inspector fija el plazo de subsanación, que en ningún caso será superior a seis meses desde la visita. Fuente: artículo 11.9.b.'),
  ('¿Y un defecto muy grave?', 'El ascensor queda fuera de servicio hasta que se subsane, y para volver a funcionar hace falta una nueva inspección periódica completa por el mismo organismo. Fuente: artículo 11.9.c.'),
  ('¿Qué documentación debe guardar el titular?', 'Registro de puesta en servicio, declaración de conformidad CE o UE en su caso, ficha técnica, manual de funcionamiento, registro y contrato de mantenimiento y certificados de inspección periódica. Fuente: artículo 4.8.'),
  ('¿Qué hay que hacer si hay un accidente?', 'Informar inmediatamente a la empresa conservadora, que lo comunica al órgano de la comunidad autónoma en un máximo de 24 horas desde que lo conoce. Si hay daños, el ascensor queda fuera de servicio hasta recibir instrucciones. Fuente: artículos 4.3, 7.8 y 13.1.'),
  ('¿Qué multas hay?', 'El artículo 14 remite al título V de la Ley 21/1992, cuyo artículo 34.1 fija un máximo de 60.000 euros para las leves, 6.000.000 para las graves y 100.000.000 para las muy graves. La calificación de cada caso la decide su comunidad autónoma.'),
  ('¿Los ascensores antiguos tienen otras exigencias?', 'Sí: la disposición adicional cuarta y el anexo VII fijan medidas mínimas y plazos para los ascensores anteriores al real decreto, según su fecha de instalación. Léalos en el BOE para su caso.'),
  ('¿Depende de mi comunidad autónoma?', 'El registro, las comunicaciones y las sanciones los gestiona el órgano de industria de su comunidad autónoma: consulte en su comunidad autónoma.'),
  ('¿Puedo llevar las fechas del ascensor por WhatsApp o Telegram?', 'Con Quickler responde a las preguntas por WhatsApp o Telegram, con notas de voz, texto o fotos, y recibe el informe en su formato en PDF o Word. No sustituye a la empresa conservadora ni al organismo de control.'),
  ('¿Cuánto cuesta Quickler?', PRICE_T),
 ])

# "El problema" and "Cómo lo resuelve Quickler" (17 Dec 2026): see country_guides_es_common.es_panels for the fixed sentences.
from country_guides_es_common import es_panels
GUIDE.update(es_panels(
 ph='Las fechas de cada ascensor y los papeles del titular',
 pt='La inspección periódica se hace "cada dos, cuatro o seis años, según el edificio, como mínimo" (artículo 11.4) y la empresa conservadora debe avisar "con tres meses de antelación como mínimo". Además el titular guarda la documentación del artículo 4.8: registro de puesta en servicio, ficha técnica, manual, registro de mantenimiento, contrato y certificados de inspección. Con varios ascensores, las fechas y los papeles acaban en sitios distintos.',
 sh='Tenga a mano las fechas y los certificados de cada ascensor',
 s1='Cree un Check por ascensor con la lista de esta guía: número RAE, dirección, tipo de edificio, empresa conservadora, última inspección con su resultado y etiqueta, fecha límite de la siguiente, defectos con su fecha límite y la documentación del artículo 4.8.',
 s2='Envíelo al encargado o administrador de cada edificio, repetido en los días que elija, por ejemplo cada mes, para repasar fechas y defectos.',
 s3='La persona manda una foto del certificado de la última inspección y de la etiqueta del ascensor, y dice la fecha de la última revisión del conservador.',
 s4='El Registro tiene, por ascensor, la fecha de la última inspección con la foto del certificado, la fecha límite de la siguiente, el aviso de tres meses (recibido o no), los defectos leves o graves con su fecha límite y si se repararon, quién lo dijo y cuándo.',
 s5='Comparta el Enlace con la empresa conservadora o el organismo de control, o descargue el PDF o una hoja de cálculo con todos los ascensores.',
 no='No contrata el mantenimiento ni la inspección, no calcula la fecha límite de la siguiente inspección y no habla en nombre del órgano de industria de su comunidad autónoma.',
))
