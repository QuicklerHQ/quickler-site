# Spanish law guide: riesgo electrico en el trabajo (Real Decreto 614/2001), 17 Dec 2026.
# Reviewed note: areas/website/country-notes/es-riesgo-electrico-rd-614-2001.md, review es-l1-review-batch4.md.
# Sources as on boe.es on 17 Dec 2026: RD 614/2001 (consolidated, 21/06/2001), Ley 31/1995 (09/04/2026), LISOS (18/11/2026).
# Conditions: only the low-voltage row of annex I table 1 with its conditions plus the BOE link for the rest; NO written-authorisation rule for low voltage
# (written authorisation is expressly required only in high voltage, annex III.B.2); in high voltage only measurements/tests/verifications need a qualified
# worker, local switching needs an authorised worker (annex IV.A.1); REBT inspection stays on its own page (link), not repeated here.
from country_guides_es_common import base, gl, il, boe, PRICE_T, ol, ul, p, a, table, fuentes, SANC, SANC_MG, B2

RD = boe('BOE-A-2001-11881', 'Real Decreto 614/2001')
LPRL = boe('BOE-A-1995-24292', 'Ley 31/1995, de Prevención de Riesgos Laborales')
LISOS = boe('BOE-A-2000-15060', 'Ley sobre Infracciones y Sanciones en el Orden Social (Real Decreto Legislativo 5/2000)')
GEVAL = gl('evaluacion-de-riesgos-laborales-prl', 'nuestra guía de evaluación de riesgos laborales')
GFORM = gl('formacion-e-informacion-prl-trabajadores', 'nuestra guía de formación e información de los trabajadores')
GEQ = gl('equipos-de-trabajo-comprobaciones-rd-1215', 'nuestra guía de equipos de trabajo')
GSEN = gl('senalizacion-de-seguridad-rd-485-1997', 'nuestra guía de señalización de seguridad')
GEPI = gl('epi-equipos-de-proteccion-individual-rd-773-1997', 'nuestra guía de equipos de protección individual')
GBT = gl('inspeccion-instalacion-electrica-baja-tension', 'nuestra guía de la instalación eléctrica de baja tensión (mantenimiento e inspección)')
GCAE = gl('coordinacion-de-actividades-empresariales', 'nuestra guía de coordinación de actividades empresariales')

BT = table(['Tensión nominal (Un)', 'DPEL-1', 'DPEL-2', 'DPROX-1', 'DPROX-2'],
 [['Menor o igual a 1 kV', '50 cm', '50 cm', '70 cm', '300 cm']])

GUIDE = base('riesgo-electrico-trabajos-rd-614-2001', **B2,
 eyebrow='Guía · Riesgo eléctrico',
 title='Riesgo eléctrico en el trabajo: trabajo sin tensión, autorizados y cualificados (RD 614/2001) | Quickler',
 desc='Qué exige el Real Decreto 614/2001 frente al riesgo eléctrico: la instalación, el trabajo sin tensión en cinco etapas, trabajadores autorizados y cualificados, trabajos en tensión y en proximidad. Con sanciones de la LISOS y preguntas frecuentes.',
 h1='Riesgo eléctrico en el trabajo: qué debe hacer el empresario con la instalación, el trabajo sin tensión y los trabajadores autorizados y cualificados.',
 lede='El Real Decreto 614/2001 fija las disposiciones mínimas de seguridad frente al riesgo eléctrico en los lugares de trabajo (artículo 1.1). Se aplica a las instalaciones eléctricas de los lugares de trabajo y a las técnicas y procedimientos para trabajar en ellas "o en sus proximidades" (artículo 1.2). Es una norma de prevención de riesgos laborales: no es la inspección periódica de la instalación de baja tensión, que es otra norma y tiene su propia guía. Esta guía recoge, con el artículo o el anexo en cada caso, qué debe hacer el empresario, cómo se deja una instalación sin tensión, quién puede trabajar y quién no. Esto es una guía práctica, no asesoramiento jurídico.',
 take=['Evite o reduzca al mínimo los riesgos eléctricos con base en la evaluación de riesgos (artículo 2.1).',
  'Mantenga la instalación en forma adecuada y controle periódicamente el funcionamiento de sus sistemas de protección, según las instrucciones de fabricantes e instaladores y la propia experiencia (artículo 3.3).',
  'Haga todo trabajo con riesgo eléctrico sin tensión, salvo las excepciones de los apartados 3 y 4 del artículo 4 (artículo 4.2).',
  'Para dejar sin tensión, complete las cinco etapas en orden antes de autorizar el inicio del trabajo (anexo II.A).',
  'Encargue los trabajos con riesgo eléctrico a trabajadores autorizados y, cuando el real decreto lo pide, cualificados (anexo I.13 y I.14).',
  'Anote autorizaciones, trabajos y fechas con Quickler por WhatsApp o Telegram; la obligación y la responsabilidad siguen siendo del empresario.'],
 panels=[
  ('Qué riesgo eléctrico cubre y la obligación general', ul([
    'El anexo I.1 define el riesgo eléctrico: el choque eléctrico por contacto directo o indirecto, las quemaduras por choque o arco eléctrico, las caídas o golpes por choque o arco, y los incendios o explosiones originados por la electricidad.',
    'Obligación general (artículo 2.1): evitar o reducir al mínimo los riesgos, con base en la evaluación de riesgos del artículo 16 de la Ley 31/1995.',
    'El real decreto tiene dos bloques: la instalación y su mantenimiento (artículo 3) y las técnicas y procedimientos de trabajo (artículo 4).']),
    p('Fuentes: ' + RD + ' (artículos 1 y 2 y anexo I). Evaluación de riesgos en general: ' + GEVAL + '.')),
  ('La instalación (artículo 3)', ul([
    'La instalación se adapta al lugar, la actividad y los equipos, teniendo en cuenta las superficies conductoras, el agua o la humedad, las atmósferas explosivas, los materiales inflamables y los ambientes corrosivos (artículo 3.1). Solo se usan equipos cuyo modo de protección sea compatible con la instalación y esos factores (artículo 3.2).',
    '"Las instalaciones eléctricas de los lugares de trabajo se utilizarán y mantendrán en la forma adecuada y el funcionamiento de los sistemas de protección se controlará periódicamente, de acuerdo a las instrucciones de sus fabricantes e instaladores, si existen, y a la propia experiencia del explotador" (artículo 3.3). El texto no fija un plazo en meses o años: depende de esas instrucciones y de la experiencia.',
    'Además, hay que cumplir la reglamentación electrotécnica y la normativa de lugares de trabajo, equipos de trabajo y señalización (artículo 3.4).']),
    p('La inspección periódica reglamentaria de la instalación de baja tensión no se trata aquí: ' + GBT + '. Equipos de trabajo: ' + GEQ + '. Señalización: ' + GSEN + '.',
    'Fuentes: ' + RD + ' (artículo 3).')),
  ('Trabajo sin tensión: la regla general y las cinco etapas', ul([
    '<strong>Regla general (artículo 4.2):</strong> todo trabajo con riesgo eléctrico "deberá efectuarse sin tensión", salvo los casos de los apartados 3 y 4 del artículo 4.',
    '<strong>Las cinco etapas para dejar sin tensión, en este orden salvo que existan razones esenciales para hacerlo de otra forma (anexo II.A.1):</strong> 1.ª desconectar; 2.ª prevenir cualquier posible realimentación; 3.ª verificar la ausencia de tensión; 4.ª poner a tierra y en cortocircuito (en alta tensión y en baja tensión que pueda ponerse en tensión por inducción u otras razones); 5.ª proteger frente a elementos próximos en tensión y señalizar la zona de trabajo.',
    '"Hasta que no se hayan completado las cinco etapas no podrá autorizarse el inicio del trabajo sin tensión y se considerará en tensión la parte de la instalación afectada" (anexo II.A).',
    '<strong>Quién:</strong> las operaciones para dejar sin tensión y para reponerla las realizan trabajadores autorizados; en alta tensión, cualificados (anexo II.A).',
    '<strong>Reponer la tensión (anexo II.A.2):</strong> empieza cuando se han retirado los trabajadores no indispensables y recogido las herramientas; se retiran las protecciones y la señalización, se retira la puesta a tierra, se desbloquea y se cierran los circuitos. Mientras se quita una medida, se considera en tensión la parte afectada.']),
    p('Fuentes: ' + RD + ' (artículo 4.2 y anexo II).')),
  ('Trabajos en tensión y otras excepciones (artículo 4 y anexo III)', ul([
    '<strong>Excepciones (artículos 4.3 y 4.4):</strong> operaciones elementales en baja tensión con material de uso inmediato por el público y por el procedimiento del fabricante; trabajos con tensiones de seguridad; maniobras, mediciones, ensayos y verificaciones que lo exijan; y trabajos en instalaciones cuya explotación o continuidad del suministro lo requieran.',
    '<strong>Trabajos en tensión (anexo III.A):</strong> los hacen trabajadores cualificados, con un procedimiento previamente estudiado y, si es complejo o nuevo, "ensayado sin tensión"; en lugares con comunicación difícil, al menos dos trabajadores con formación en primeros auxilios; con equipos aislantes elegidos y revisados según el fabricante; con la zona señalizada o delimitada. Al aire libre, están prohibidos o se suspenden con tormenta, lluvia o viento fuertes, nevadas u otra condición desfavorable.',
    '<strong>Alta tensión (anexo III.B):</strong> hay un jefe de trabajo (trabajador cualificado con la responsabilidad directa) y una autorización por escrito del empresario a cada trabajador cualificado, con el procedimiento definido por escrito (medidas de seguridad, materiales y medios de protección y circunstancias de interrupción).']),
    p('Equipos aislantes y de protección: ' + GEPI + '.',
    'Fuentes: ' + RD + ' (artículos 4.3 y 4.4 y anexo III).')),
  ('Autorizado, cualificado y jefe de trabajo (anexo I)', ul([
    '<strong>Trabajador autorizado (anexo I.13):</strong> el "autorizado por el empresario para realizar determinados trabajos con riesgo eléctrico, en base a su capacidad para hacerlos de forma correcta, según los procedimientos establecidos".',
    '<strong>Trabajador cualificado (anexo I.14):</strong> el "trabajador autorizado que posee conocimientos especializados en materia de instalaciones eléctricas, debido a su formación acreditada, profesional o universitaria, o a su experiencia certificada de dos o más años". Otras exigencias, como un carné profesional, son de otras normas que esta guía no describe.',
    '<strong>Jefe de trabajo (anexo I.15):</strong> la persona designada por el empresario para asumir la responsabilidad efectiva de los trabajos.',
    '<strong>Autorización por escrito:</strong> el real decreto la exige expresamente en alta tensión (anexo III.B.2). Debe renovarse "tras una nueva comprobación" cuando el procedimiento cambie significativamente o el trabajador haya dejado de hacer ese trabajo "durante un período de tiempo superior a un año"; debe retirarse si incumple las normas de seguridad o si la vigilancia de la salud muestra que su estado no se adecua a las exigencias psicofísicas (anexo III.B.3).',
    '<strong>En baja tensión</strong> el texto exige que el trabajador sea "autorizado", pero no dice que la autorización sea por escrito. Dejarla por escrito es recomendable, no un requisito de este real decreto.']),
    p('Fuentes: ' + RD + ' (anexos I y III).')),
  ('Maniobras, mediciones, ensayos y verificaciones (artículo 4.6 y anexo IV)', ul([
    'En baja tensión, las maniobras locales y las mediciones, ensayos y verificaciones las hacen trabajadores autorizados (anexo IV.A.1).',
    'En alta tensión, las mediciones, ensayos y verificaciones las hacen trabajadores cualificados, que pueden ser auxiliados por autorizados bajo su supervisión y control. Las maniobras locales, en cambio, requieren un trabajador autorizado también en alta tensión.']),
    p('Fuentes: ' + RD + ' (artículo 4.6 y anexo IV).')),
  ('Trabajos en proximidad de elementos en tensión (artículo 4.7 y anexo V)', ul([
    'El trabajador permanece fuera de la zona de peligro "y lo más alejado de ella que el trabajo permita". Antes de empezar, un trabajador autorizado (baja tensión) o cualificado (alta tensión) determina si el trabajo es viable, y se reducen los elementos en tensión y sus zonas de peligro con pantallas, barreras, envolventes o protectores aislantes (anexo V.A.1.1 y A.1.2).',
    'Si quedan zonas de peligro accesibles, se delimita la zona de trabajo y se informa a los trabajadores (anexo V.A.1.3). Si las empresas trabajan habitualmente en proximidad, sobre todo fuera del centro, deben asegurar que sus trabajadores saben identificar las instalaciones y sus riesgos (anexo V.A.1.4).',
    'Si las medidas no bastan, el trabajo lo hacen trabajadores autorizados o se hace bajo la vigilancia de uno; la vigilancia no es exigible fuera de la zona de proximidad ni en baja tensión (anexo V.A.2).',
    'Recintos de servicio eléctrico, armarios o celdas: acceso y apertura solo de autorizados, puertas señalizadas y cerradas cuando no haya personal de servicio, y permiso del titular si es otra empresa (anexo V.B.1).',
    'Obras y trabajos agrícolas o forestales cerca de líneas aéreas o subterráneas: identificar las líneas antes de empezar y, si no pueden desviarse ni dejarse sin tensión, aplicar la parte A del anexo (anexo V.B.2).']),
    p('Empresas externas que trabajan en la instalación: ' + GCAE + '.',
    'Fuentes: ' + RD + ' (artículo 4.7 y anexo V).')),
  ('Distancias: la fila de hasta 1 kV de la tabla 1', p(
    'El anexo I, tabla 1, da las distancias de las zonas de peligro y de proximidad por tensión nominal, en centímetros. La fila de tensión nominal menor o igual a 1 kV es:'),
    BT,
    ul(['<strong>DPEL-1</strong> se aplica cuando hay riesgo de sobretensión por rayo; <strong>DPEL-2</strong> cuando no lo hay.',
      '<strong>DPROX-1</strong> se aplica cuando es posible delimitar con precisión la zona de trabajo y controlar que no se sobrepasa; <strong>DPROX-2</strong> cuando no.',
      'Las distancias se aplican "donde no se interponga una barrera física" (anexo I.7 y I.11).']),
    p('Esta guía no reproduce las filas de alta tensión ni la interpolación para tensiones intermedias: consúltelas en el texto del ' + RD + ' (anexo I, tabla 1). El real decreto no define qué es alta y qué es baja tensión: remite a los reglamentos electrotécnicos (anexo I.5).')),
  ('Atmósferas explosivas y electricidad estática (artículo 4.8 y anexo VI)', ul([
    'Con riesgo de incendio o explosión, los trabajos en tensión están prohibidos (también cambiar lámparas o fusibles) salvo con instalaciones y equipos concebidos para ello. Antes de empezar, se verifican los medios de extinción. Los trabajos los hacen trabajadores autorizados y, en atmósfera explosiva, cualificados, con un procedimiento previamente estudiado (anexo VI.A).',
    'Para la electricidad estática, el anexo VI.B lista medidas para evitar las descargas, de la a a la f.']),
    p('Fuentes: ' + RD + ' (artículo 4.8 y anexo VI).')),
  ('Formación, consulta y guía técnica', ul([
    'Formación e información sobre el riesgo eléctrico y las medidas (artículo 5, con los artículos 18 y 19 de la Ley 31/1995). Consulta y participación: artículo 6.',
    'La disposición final primera encarga al INSST una guía técnica no vinculante; esta página no la describe.']),
    p('Fuentes: ' + RD + ' (artículos 5 y 6). Formación en general: ' + GFORM + '.')),
  ('Qué conviene anotar', p('El real decreto no da un modelo oficial salvo la autorización escrita de alta tensión. Es recomendable anotar, según sus artículos:'),
    ul(['La evaluación del riesgo eléctrico por instalación o tarea, indicando si es baja o alta tensión (artículo 2.1).',
      'El control periódico del funcionamiento de los sistemas de protección, con fecha y resultado, según las instrucciones del fabricante y del instalador, y la fecha del siguiente (artículo 3.3).',
      'La lista de trabajadores autorizados y cualificados, con el tipo de trabajo para el que lo están y las fechas de autorización, renovación o retirada (anexos I.13, I.14 y III.B).',
      'El procedimiento de trabajo de cada tarea en tensión o en alta tensión; en alta tensión, definido por escrito (anexo III.B.2).',
      'Por cada trabajo sin tensión: quién desconectó, quién verificó la ausencia de tensión, las cinco etapas completadas y la hora de reposición (anexo II).',
      'La formación e información dadas, con fecha (artículo 5).',
      'Los equipos aislantes y de protección usados en tensión, con su revisión según el fabricante (anexo III.A).'])),
  ('Convenios y comunidades autónomas', p(
    'El real decreto no reparte competencias entre administraciones. La instalación eléctrica reglamentaria (inspecciones, empresas instaladoras) depende de su propia normativa: ' + GBT + '. Los convenios sectoriales pueden añadir exigencias. Consulte su convenio y, si procede, su comunidad autónoma.')),
  ('Sanciones', p('Las infracciones las recoge la ' + LISOS + '. Las relacionadas con esta guía son:'),
    ul(['<strong>Leves (artículo 11):</strong> los incumplimientos sin trascendencia grave (11.4) y las obligaciones formales o documentales no tipificadas como graves o muy graves (11.5).',
      '<strong>Graves (artículo 12):</strong> no hacer las evaluaciones o las actividades de prevención que exijan (12.1.b); formación e información insuficientes (12.8); incumplir la información, consulta y participación (12.11); y el incumplimiento que cree un riesgo grave, en especial en el diseño, la elección, la instalación, la utilización y el mantenimiento de lugares de trabajo, herramientas, maquinaria y equipos (12.16.b) y de medidas de protección colectiva o individual (12.16.f).',
      '<strong>Muy graves, regla general (artículo 13.3):</strong> no paralizar ni suspender de inmediato, a requerimiento de la Inspección, los trabajos con riesgo grave e inminente, o reanudarlos sin subsanar. No es una infracción propia de la electricidad.']),
    p('Escala del artículo 40.2, con grados mínimo, medio y máximo (se gradúa conforme al artículo 39.3):'),
    SANC, SANC_MG,
    p('La calificación de cada caso la decide la Inspección; estas cifras son el marco de la escala, no el importe de un caso.',
    'Fuentes: ' + LISOS + ' (artículos 11, 12, 13.3, 39 y 40.2).')),
  ('Errores frecuentes', ol([
    'Trabajar en una instalación que se creía sin tensión sin haber completado las cinco etapas (anexo II.A).',
    'Saltarse el orden de las etapas, por ejemplo verificar la ausencia de tensión sin haber desconectado y prevenido la realimentación (anexo II.A.1).',
    'Dejar que trabaje en la instalación una persona que el empresario no ha autorizado (anexo I.13).',
    'Considerar cualificado a quien no tiene formación acreditada ni experiencia certificada de dos o más años (anexo I.14).',
    'No renovar la autorización de alta tensión tras un cambio significativo del procedimiento o un año sin hacer ese trabajo (anexo III.B.3).',
    'Trabajar en tensión al aire libre con tormenta, lluvia o viento fuertes o nevada (anexo III.A).',
    'Acercarse a elementos en tensión sin determinar antes la viabilidad ni reducir las zonas de peligro (anexo V.A.1).',
    'Mezclar esta norma con la inspección periódica de la instalación de baja tensión: son normas distintas.'])),
  fuentes([(RD, '21/06/2001'), (LPRL, '09/04/2026'), (LISOS, '18/11/2026')]),
  ('Normas relacionadas', ul([
    '<strong>Instalación eléctrica de baja tensión:</strong> ' + GBT + '.',
    '<strong>Equipos de trabajo:</strong> ' + GEQ + '.',
    '<strong>EPI:</strong> ' + GEPI + '.',
    '<strong>Señalización:</strong> ' + GSEN + '.',
    '<strong>Coordinación de actividades empresariales:</strong> ' + GCAE + '.',
    '<strong>Evaluación de riesgos y formación:</strong> ' + GEVAL + ' y ' + GFORM + '.']),
    p('El real decreto entró en vigor a los dos meses de su publicación (disposición final tercera): el 21/08/2001 según el apartado Análisis del BOE.')),
  ('Lista de preguntas para el riesgo eléctrico', p('Estas preguntas sirven para la ficha de cada instalación y de cada trabajo. En cada pregunta de Sí o No, Sí es la buena respuesta; elija N/A si no aplica.'),
    p('<strong>La instalación</strong>'),
    ol(['Instalación y tensión (baja o alta). ¿Evaluado el riesgo eléctrico? Fecha.',
      '¿Controlado el funcionamiento de los sistemas de protección según las instrucciones del fabricante e instalador? Fecha y resultado.'], 1),
    p('<strong>Las personas</strong>'),
    ol(['Persona y tipo de trabajo para el que está autorizada o cualificada. Fecha de autorización.',
      '¿Autorización de alta tensión por escrito, con procedimiento por escrito, y renovada si procede?'], 3),
    p('<strong>Cada trabajo sin tensión</strong>'),
    ol(['¿Desconectado y prevenida la realimentación?',
      '¿Verificada la ausencia de tensión, puesto a tierra y en cortocircuito donde corresponde, y protegido y señalizado frente a elementos próximos?',
      'Quién hizo cada etapa y hora de reposición de la tensión.'], 5)),
  ('Hacerlo desde el móvil con Quickler', p(
    'Lo lento no es la ley, es llevar la cuenta de quién está autorizado para qué y de cada trabajo sin tensión. Con Quickler responde a las preguntas por WhatsApp o Telegram, con notas de voz, texto o fotos. Quickler coloca cada cosa en su sitio y usted recibe el informe en su formato, en PDF o Word. Vea también ' + il('/es/telegram/', 'WhatsApp o Telegram') + '.',
    'Quickler no sustituye a la evaluación de riesgos, a los procedimientos de trabajo ni a la autorización del empresario: quién puede trabajar y cómo, y la responsabilidad, siguen siendo del empresario. Quickler le ahorra volver a escribir lo que ya dijo y fotografió.')),
 ],
 faq=[
  ('¿Qué cubre el Real Decreto 614/2001?', 'Las instalaciones eléctricas de los lugares de trabajo y las técnicas y procedimientos para trabajar en ellas o en sus proximidades. Es una norma de prevención de riesgos laborales, distinta de la inspección periódica de la instalación de baja tensión. Fuente: artículo 1.'),
  ('¿Se puede trabajar con tensión?', 'La regla general es que todo trabajo con riesgo eléctrico se haga sin tensión. Hay excepciones en los apartados 3 y 4 del artículo 4 (operaciones elementales en baja tensión, tensiones de seguridad, maniobras, mediciones, ensayos y verificaciones, y trabajos que lo requieran por la explotación). Fuente: artículo 4.'),
  ('¿Cuáles son las cinco etapas para dejar sin tensión?', 'Desconectar; prevenir cualquier posible realimentación; verificar la ausencia de tensión; poner a tierra y en cortocircuito; y proteger frente a elementos próximos en tensión y señalizar la zona. Hasta que no se completan las cinco, no puede autorizarse el inicio del trabajo sin tensión. Fuente: anexo II.A.1.'),
  ('¿Qué es un trabajador autorizado y uno cualificado?', 'Autorizado es el que el empresario autoriza a hacer determinados trabajos con riesgo eléctrico por su capacidad para hacerlos de forma correcta. Cualificado es un autorizado con conocimientos especializados por su formación acreditada o su experiencia certificada de dos o más años. Fuente: anexo I.13 y I.14.'),
  ('¿La autorización tiene que ser por escrito?', 'El real decreto la exige expresamente en alta tensión (anexo III.B.2). En baja tensión el texto pide que el trabajador sea autorizado pero no dice que sea por escrito; hacerlo por escrito es recomendable.'),
  ('¿Quién puede hacer maniobras y mediciones?', 'Las maniobras locales y las mediciones, ensayos y verificaciones, trabajadores autorizados; en alta tensión, las mediciones, ensayos y verificaciones, trabajadores cualificados, mientras que las maniobras locales siguen requiriendo un autorizado. Fuente: anexo IV.A.1.'),
  ('¿Qué distancias de seguridad hay hasta 1 kV?', 'Para tensión nominal menor o igual a 1 kV: DPEL-1 50 cm, DPEL-2 50 cm, DPROX-1 70 cm y DPROX-2 300 cm, donde no se interponga una barrera física. DPEL-1 se aplica con riesgo de sobretensión por rayo y DPEL-2 sin él; DPROX-1 si se puede delimitar con precisión la zona de trabajo y controlar que no se sobrepasa, y DPROX-2 si no. Fuente: anexo I, tabla 1. Las demás filas están en el texto del real decreto.'),
  ('¿Cada cuánto hay que controlar los sistemas de protección?', 'El real decreto no fija un plazo en meses o años: se controlan periódicamente según las instrucciones de fabricantes e instaladores, si existen, y la propia experiencia del explotador. Fuente: artículo 3.3.'),
  ('¿Es esta norma la inspección de la instalación de baja tensión?', 'No. La inspección periódica de la instalación de baja tensión es otra norma, con su propia guía en esta web.'),
  ('¿Qué multas hay?', 'Las leves van de 45 a 2.450 euros, las graves de 2.451 a 49.180 euros y las muy graves de 49.181 a 983.736 euros (artículo 40.2 de la LISOS); la calificación de cada caso la decide la Inspección.'),
  ('¿Puedo anotar las autorizaciones y los trabajos por WhatsApp o Telegram?', 'Con Quickler responde a las preguntas por WhatsApp o Telegram, con notas de voz, texto o fotos, y recibe el informe en su formato en PDF o Word. No sustituye a la evaluación de riesgos ni a la autorización del empresario.'),
  ('¿Cuánto cuesta Quickler?', PRICE_T),
 ])

# "El problema" and "Cómo lo resuelve Quickler" (17 Dec 2026): see country_guides_es_common.es_panels for the fixed sentences.
from country_guides_es_common import es_panels
GUIDE.update(es_panels(
 ph='Cinco etapas en orden antes de autorizar y quién hizo cada una',
 pt='Para dejar sin tensión, el real decreto pide completar "las cinco etapas en orden antes de autorizar el inicio del trabajo" (anexo II.A), y encargar los trabajos con riesgo eléctrico a trabajadores autorizados y, cuando se pide, cualificados. Lo difícil es acordarse, trabajo a trabajo, de quién hizo cada etapa, a qué hora se repuso la tensión y quién estaba autorizado.',
 sh='Deje cada trabajo sin tensión anotado etapa por etapa',
 s1='Cree el Check del trabajo con la lista de esta guía: instalación y tensión (baja o alta), si se desconectó y se previno la realimentación, si se verificó la ausencia de tensión, puesta a tierra y en cortocircuito, protección frente a elementos próximos, quién hizo cada etapa y la hora de reposición.',
 s2='Envíelo ahora a la persona que va a hacer el trabajo, o al jefe de trabajo, antes de empezar.',
 s3='Etapa a etapa, la persona dice qué ha hecho, manda una foto de la puesta a tierra o de la señalización y dice la hora de reposición de la tensión.',
 s4='El Registro guarda, por trabajo, qué dijo la persona de cada etapa, la hora y las fotos, quién lo envió y cuándo, junto con la lista de personas autorizadas y cualificadas que la empresa lleve.',
 s5='Comparta el Enlace con quien lo pida o descargue el PDF o el Word.',
 no='No dice si una instalación está sin tensión, no autoriza a nadie a trabajar y no habla en nombre de la Inspección.',
))
