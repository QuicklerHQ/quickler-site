# Spanish law guide: lugares de trabajo, orden, limpieza, iluminacion, temperatura y botiquin (Real Decreto 486/1997), 17 Dec 2026.
# Reviewed note: areas/website/country-notes/es-lugares-de-trabajo-orden-limpieza-botiquin.md, review es-l1-review-batch2.md.
# Sources as on boe.es on 17 Dec 2026: RD 486/1997 (consolidated, last update 12/05/2023), RDLeg 5/2000 LISOS (18/11/2026).
# The text sets no interval for cleaning, maintenance or first-aid kit checks ("periodicamente"); the page says so and invents none.
from country_guides_es_common import base, gl, il, boe, PRICE_T, ol, ul, p, a, table, fuentes, B2

RD = boe('BOE-A-1997-8669', 'Real Decreto 486/1997')
LISOS = boe('BOE-A-2000-15060', 'Ley sobre Infracciones y Sanciones en el Orden Social (Real Decreto Legislativo 5/2000)')
GEVAL = gl('evaluacion-de-riesgos-laborales-prl', 'nuestra guía de evaluación de riesgos laborales')
GFORM = gl('formacion-e-informacion-prl-trabajadores', 'nuestra guía de formación e información de los trabajadores')
GINC = gl('mantenimiento-proteccion-contra-incendios', 'nuestra guía de protección contra incendios')
GEQ = gl('equipos-de-trabajo-comprobaciones-rd-1215', 'nuestra guía de equipos de trabajo')
GOBR = gl('obras-de-construccion-libro-de-incidencias-rd-1627', 'nuestra guía de obras de construcción')
GELEC = gl('inspeccion-instalacion-electrica-baja-tension', 'nuestra guía de instalaciones eléctricas de baja tensión')

LUX = table(['Exigencia visual de la tarea o zona', 'Nivel mínimo (lux)'], [
 ['Bajas exigencias visuales', '100'], ['Exigencias visuales moderadas', '200'], ['Exigencias visuales altas', '500'],
 ['Exigencias visuales muy altas', '1.000'], ['Áreas de uso ocasional', '50'], ['Áreas de uso habitual', '100'],
 ['Vías de circulación de uso ocasional', '25'], ['Vías de circulación de uso habitual', '50'],
])
AIRE = table(['Situación', 'Corriente de aire máxima'], [
 ['Ambientes no calurosos', '0,25 m/s'],
 ['Ambientes calurosos, trabajos sedentarios', '0,5 m/s'],
 ['Ambientes calurosos, trabajos no sedentarios', '0,75 m/s'],
 ['Con aire acondicionado, trabajos sedentarios', '0,25 m/s'],
 ['Con aire acondicionado, los demás trabajos', '0,35 m/s'],
])
SANC = table(['Grado', 'Leves', 'Graves'], [
 ['Mínimo', '45 a 485 euros', '2.451 a 9.830 euros'],
 ['Medio', '486 a 975 euros', '9.831 a 24.585 euros'],
 ['Máximo', '976 a 2.450 euros', '24.586 a 49.180 euros'],
])

GUIDE = base('lugares-de-trabajo-rd-486-orden-limpieza-botiquin', **B2,
 title='Lugares de trabajo: orden, limpieza, iluminación, temperatura y botiquín | Quickler',
 desc='Qué exige el Real Decreto 486/1997 a los lugares de trabajo: vías de evacuación libres, orden y limpieza, mantenimiento, temperatura, iluminación en lux, servicios higiénicos, botiquín y calor extremo. Con sanciones de la LISOS y preguntas frecuentes.',
 h1='Lugares de trabajo: qué debe cumplir su local en orden, limpieza, temperatura, iluminación y botiquín.',
 lede='El Real Decreto 486/1997 fija las disposiciones mínimas de seguridad y salud en los lugares de trabajo: las condiciones constructivas, el orden, la limpieza y el mantenimiento, las condiciones ambientales, la iluminación, los servicios higiénicos y de descanso y los primeros auxilios. Esta guía recoge, con el apartado y el anexo en cada caso, qué dice el texto sobre vías de evacuación, temperatura, humedad, corrientes de aire, renovación del aire, lux, botiquín y calor extremo, y qué sanciones prevé la Ley sobre Infracciones y Sanciones en el Orden Social. El texto no fija ningún plazo en meses o años para limpiar, mantener o revisar el botiquín: dice "periódicamente". Con una lista de preguntas para la ronda. Esto es una guía práctica, no asesoramiento jurídico.',
 take=['Compruebe si su local es un lugar de trabajo a efectos del real decreto: las áreas del centro de trabajo, edificadas o no, en las que los trabajadores deban permanecer o a las que puedan acceder en razón de su trabajo, con sus servicios higiénicos, locales de descanso y de primeros auxilios y comedores (artículo 2).',
  'Mantenga pasos, salidas y vías de evacuación libres de obstáculos en todo momento y las puertas de emergencia sin llave (anexo II, apartado 1; anexo I, parte A, apartado 10).',
  'Limpie "periódicamente y siempre que sea necesario" y retire con rapidez desperdicios, manchas de grasa y residuos peligrosos (anexo II, apartado 2). El texto no da un plazo en meses o años.',
  'Compruebe temperatura, humedad, corrientes de aire, renovación del aire y niveles de iluminación con las cifras de los anexos III y IV.',
  'Tenga el botiquín con el contenido mínimo del anexo VI, revíselo periódicamente y reponga lo caducado o usado.',
  'Anote la ronda con Quickler por WhatsApp o Telegram; la obligación y la responsabilidad siguen siendo del empresario.'],
 panels=[
  ('Qué exige la norma', ul([
    'Lugares de trabajo son las áreas del centro de trabajo, edificadas o no, en las que los trabajadores deban permanecer o a las que puedan acceder en razón de su trabajo, incluidas las instalaciones de servicio o protección anejas (artículo 2.1 y 2.2).',
    'No se aplica a los medios de transporte utilizados fuera de la empresa, a las obras de construcción temporales o móviles, a las industrias de extracción, a los buques de pesca ni a los campos de cultivo, bosques y terrenos al aire libre fuera de la zona edificada (artículo 1.2). La disposición adicional única, sobre calor y fenómenos meteorológicos, se aplica también a ellos (disposición adicional única, apartado 4). Para las obras, véase ' + GOBR + '.',
    'Obligación general: el empresario adopta las medidas necesarias para que la utilización de los lugares de trabajo no origine riesgos para la seguridad y salud de los trabajadores o, si no es posible, para que se reduzcan al mínimo, y cumple las disposiciones mínimas sobre condiciones constructivas, orden, limpieza y mantenimiento, señalización, instalaciones, condiciones ambientales, iluminación, servicios higiénicos y de descanso y primeros auxilios (artículo 3).',
    'Las condiciones de los anexos se aplican "siempre que lo exijan las características del lugar de trabajo o de la actividad, las circunstancias o cualquier riesgo" (observación preliminar de los anexos).',
    'Los trabajadores y sus representantes reciben información adecuada sobre las medidas de prevención y protección (artículo 11) y se les consulta (artículo 12). Para la formación e información, véase ' + GFORM + '.',
    'El real decreto no fija ningún plazo ni obliga a llevar un registro: dice "periódicamente", "mantenimiento periódico" y "se revisará periódicamente" sin cifra (anexo II, apartados 2 y 4; anexo VI, parte A, apartado 4). Quién fija la periodicidad no lo dice este real decreto. Un registro de las rondas es práctica útil, no un requisito escrito en este texto.']),
    p('Fuentes: ' + RD + ' (artículos 1 a 3, 11 y 12, y disposición adicional única).')),
  ('Quién está obligado', p(
    'El empresario (artículos 3 y 11). No hay mínimo de trabajadores para las obligaciones generales; el local de primeros auxilios sí depende del número de trabajadores (anexo VI, parte A, apartado 5).',
    'Fuentes: ' + RD + ' (artículos 3 y 11, y anexo VI).')),
  ('Condiciones de los lugares nuevos y de las reformas (anexo I, parte A)', p(
    'La parte A del anexo I se aplica a los lugares de trabajo nuevos y a las reformas posteriores a la entrada en vigor del real decreto. Los lugares que ya se usaban antes se rigen por la parte B del anexo I, que tiene excepciones y cifras algo distintas (por ejemplo, rampas hasta el 20 % y escaleras de 90 cm). Si su local es antiguo, mire esa parte B en el BOE: esta guía no la desarrolla.',
    'Todas las cifras siguientes son de la parte A:'),
    ul(['<strong>Dimensiones (apartado 2):</strong> 3 m de altura; 2,5 m en comercios, servicios, oficinas y despachos; 2 m2 de superficie libre y 10 m3 no ocupados por trabajador.',
      '<strong>Aberturas y desniveles con riesgo de caída (apartado 3):</strong> barandillas u otra protección; no es obligatoria si la caída es inferior a 2 m; los lados abiertos de escaleras y rampas de más de 60 cm de altura llevan protección; las barandillas son rígidas, de 90 cm de altura mínima, con protección contra el paso por debajo y la caída de objetos.',
      '<strong>Puertas y pasillos (apartado 5):</strong> puertas exteriores de 80 cm y pasillos de 1 m de anchura mínima.',
      '<strong>Evacuación (apartado 10):</strong> las puertas de emergencia abren hacia el exterior y no están cerradas con llave, y se prohíben las correderas o giratorias; las vías y salidas de evacuación están libres de obstáculos; iluminación de seguridad si falla la luz y la vía la necesita.',
      '<strong>Escaleras (apartado 7):</strong> anchura mínima de 1 m (55 cm las de servicio); huella entre 23 y 36 cm y contrahuella entre 13 y 20 cm; pendiente máxima de las rampas del 12 %, 10 % u 8 % según la longitud.',
      '<strong>Escalas fijas (apartado 8):</strong> las de más de 4 m llevan protección circundante, salvo conductos y pozos angostos que ya la dan; si se usan para alturas de más de 9 m, plataformas de descanso cada 9 m o fracción. Escaleras de mano: su normativa específica (apartado 9). Véase ' + GEQ + '.',
      '<strong>Extinción de incendios (apartado 11):</strong> dispositivos adecuados, de fácil acceso y señalizados. Véase ' + GINC + '.',
      '<strong>Instalación eléctrica (apartado 12):</strong> sin riesgo de incendio o explosión y con protección contra contactos directos e indirectos. Véase ' + GELEC + '.']),
    p('Fuentes: ' + RD + ' (anexo I).')),
  ('Orden, limpieza y mantenimiento (anexo II)', ul([
    'Los pasos, salidas y vías de evacuación están libres de obstáculos en todo momento (apartado 1).',
    'Los lugares de trabajo y sus instalaciones se limpian "periódicamente y siempre que sea necesario"; los desperdicios, las manchas de grasa y los residuos peligrosos se eliminan con rapidez (apartado 2). La limpieza no es en sí misma una fuente de riesgo (apartado 3).',
    'Mantenimiento periódico de los lugares y de sus instalaciones, de forma que cumplan las especificaciones del proyecto; las deficiencias que afecten a la seguridad se subsanan con rapidez; la ventilación se mantiene y un sistema de control indica toda avería cuando sea necesario para la salud; las instalaciones de protección incluyen el control de su funcionamiento (apartado 4).',
    'El texto no da periodicidad en meses o años para la limpieza ni para el mantenimiento, y no dice quién la fija.']),
    p('Fuentes: ' + RD + ' (anexo II).')),
  ('Temperatura, humedad, aire e iluminación (anexos III y IV)', p(
    '<strong>Condiciones ambientales en locales cerrados (anexo III, apartado 3).</strong> Temperatura de 17 a 27 ºC en trabajos sedentarios propios de oficinas o similares y de 14 a 25 ºC en trabajos ligeros. Humedad relativa de 30 a 70 %, con un límite inferior del 50 % donde haya riesgo por electricidad estática.',
    'Las corrientes de aire a las que los trabajadores no deben estar expuestos "de forma frecuente o continuada" no superan estos valores:'),
    AIRE,
    p('Esos límites no se aplican a las corrientes de aire utilizadas expresamente para evitar el estrés por calor (apartado 3, letra c).',
    'Renovación mínima del aire: 30 m3 de aire limpio por hora y trabajador en trabajos sedentarios en ambientes no calurosos ni contaminados por humo de tabaco, y 50 m3 en los demás casos (apartado 3, letra d).',
    'El apartado 5 del anexo III está suprimido desde el 13 de mayo de 2023; esta guía no cita su contenido anterior.',
    '<strong>Iluminación (anexo IV, apartado 3).</strong> Niveles mínimos de iluminación de los lugares de trabajo:'),
    LUX,
    p('Los niveles se miden a la altura de la tarea, a 85 cm del suelo en las zonas de uso general y a nivel del suelo en las vías de circulación. Se duplican en las áreas o vías de circulación con riesgo apreciable de caídas, choques u otros accidentes, y en las zonas donde un error de apreciación visual durante la tarea pueda suponer un peligro para el trabajador o para terceros, o cuando el contraste de luminancias o de color sea muy débil (apartado 3, letras a y b). Alumbrado de emergencia donde un fallo del alumbrado normal suponga un riesgo para los trabajadores (apartado 5).',
    'Fuentes: ' + RD + ' (anexos III y IV).')),
  ('Calor y fenómenos meteorológicos adversos', ul([
    'La disposición adicional única, añadida por el Real Decreto-ley 4/2023, de 11 de mayo, en vigor desde el 13 de mayo de 2023, dice que los trabajos al aire libre y en lugares que no puedan cerrarse requieren medidas frente a los fenómenos meteorológicos adversos, incluidas las temperaturas extremas, derivadas de la evaluación de riesgos (apartados 1 y 2). Para la evaluación de riesgos, véase ' + GEVAL + '.',
    'Las medidas preventivas "incluirán la prohibición de desarrollar determinadas tareas" en las horas del día en que haya fenómenos meteorológicos adversos, en los casos en que no pueda garantizarse de otro modo la debida protección (apartado 2).',
    'Ante un aviso naranja o rojo de la Agencia Estatal de Meteorología (o del órgano autonómico que corresponda) y si las medidas no bastan, es obligatoria la adaptación de las condiciones de trabajo, incluida la reducción o modificación de las horas de la jornada (apartado 3).',
    'Esta disposición se aplica a todos los lugares de trabajo, incluidos los del artículo 1.2 (apartado 4).']),
    p('Fuentes: ' + RD + ' (disposición adicional única).')),
  ('Servicios higiénicos y botiquín (anexos V y VI)', p(
    '<strong>Servicios higiénicos y de descanso (anexo V, parte A).</strong> Agua potable en cantidad suficiente (apartado 1); vestuarios si hay ropa especial de trabajo (apartado 2, 1.º); aseos con lavabos, agua corriente, jabón y medios de secado; duchas cuando se hagan habitualmente trabajos sucios, contaminantes o con elevada sudoración (apartado 2, 4.º); retretes con lavabo cerca de los puestos (apartado 2, 6.º), separados para hombres y mujeres o con uso por separado (apartado 2, 10); local de descanso cuando lo exijan la seguridad o la salud de los trabajadores, salvo en despachos con posibilidades equivalentes (apartado 3, 1.º y 2.º); posibilidad de descansar tumbadas para las mujeres embarazadas y las madres lactantes (apartado 3, 4.º). El texto no da cifras de aseos por número de trabajadores: pide que las dimensiones y dotaciones permitan su uso sin dificultades según el número de usuarios simultáneos (apartado 2, 8.º).',
    '<strong>Primeros auxilios (anexo VI, parte A).</strong>'),
    ul(['El material de primeros auxilios es adecuado al número de trabajadores, a los riesgos a que están expuestos y a la facilidad de acceso al centro de asistencia médica más próximo (apartado 1).',
      'Como mínimo, un botiquín portátil con desinfectantes y antisépticos autorizados, gasas estériles, algodón hidrófilo, venda, esparadrapo, apósitos adhesivos, tijeras, pinzas y guantes desechables (apartado 3).',
      '"El material de primeros auxilios se revisará periódicamente y se irá reponiendo tan pronto como caduque o sea utilizado" (apartado 4). El texto no da un plazo en meses o años.',
      'Local de primeros auxilios en los lugares de trabajo de más de 50 trabajadores, y de más de 25 si así lo determina la autoridad laboral (apartado 5); con botiquín, camilla y fuente de agua potable (apartado 6).',
      'Material y locales de primeros auxilios señalizados (apartado 7).',
      'En la parte B, los apartados 5 y 6 no se aplican a los lugares anteriores a la entrada en vigor del real decreto, salvo las obligaciones ya aplicables.']),
    p('Fuentes: ' + RD + ' (anexos V y VI).')),
  ('Qué se registra en la ronda', p(
    'El real decreto no exige un modelo de registro. Esta lista es de práctica y está basada en los anexos:'),
    ul(['Fecha, lugar y persona que hace la ronda.',
      'Por zona: suelos y desniveles, barandillas, escaleras, vías y salidas de evacuación libres y señalizadas, puertas de emergencia sin llave, alumbrado de emergencia, extintores accesibles, instalación eléctrica en buen estado, orden y limpieza, residuos y manchas, iluminación, temperatura y ventilación.',
      'Servicios higiénicos: agua potable, lavabos con jabón y secado, vestuarios.',
      'Botiquín: contenido mínimo del apartado 3 del anexo VI, caducidades, reposición y señalización.',
      'Estado de cada punto: sin problema o defecto, con la fecha de arreglo y una fotografía.']),
    p('Para la fecha de la última ronda y de la siguiente, el texto no fija intervalos: anote la fecha sin decir que la ley fija un plazo.')),
  ('Sanciones', p(
    'Las infracciones en prevención las recoge la ' + LISOS + '. Algunas infracciones relacionadas con esta guía:'),
    ul(['<strong>Leves (artículo 11):</strong> la falta de limpieza del centro de trabajo de la que no se derive riesgo para la integridad física o la salud de los trabajadores (11.1); los incumplimientos de la normativa de prevención sin trascendencia grave para la integridad física o la salud (11.4); las obligaciones formales o documentales no tipificadas como graves o muy graves (11.5).',
      '<strong>Graves (artículo 12):</strong> la falta de limpieza del centro o lugar de trabajo cuando sea habitual o de ello se deriven riesgos para la integridad física o la salud (12.17); el incumplimiento de la normativa de prevención que cree un riesgo grave para la integridad física o la salud, en especial en materia de diseño, elección, instalación, disposición, utilización y mantenimiento de los lugares de trabajo (12.16.b), de medidas de protección colectiva o individual (12.16.f) y de servicios o medidas de higiene personal (12.16.h); no adoptar las medidas del artículo 20 de la Ley 31/1995 en materia de primeros auxilios, lucha contra incendios y evacuación (12.10).']),
    p('Escala del artículo 40.2, con grados mínimo, medio y máximo (se gradúa conforme al artículo 39.3):'),
    SANC,
    p('La calificación de cada caso la decide la Inspección; estas cifras son el marco de la escala, no el importe de un caso. El artículo 20 de la Ley 31/1995 no lo hemos leído y esta guía no lo desarrolla.',
    'Fuentes: ' + LISOS + ' (artículos 11, 12, 39 y 40.2).')),
  ('Errores frecuentes', ol([
    'Salida de emergencia cerrada con llave o con cosas delante (anexo I, parte A, apartado 10; anexo II, apartado 1).',
    'Botiquín sin revisar ni reponer lo caducado (anexo VI, parte A, apartado 4) o sin el contenido mínimo (apartado 3).',
    'Aberturas o desniveles con riesgo de caída sin barandilla (anexo I, parte A, apartado 3).',
    'Residuos o manchas de grasa sin retirar con rapidez (anexo II, apartado 2).',
    'Alumbrado de emergencia sin comprobar donde un fallo del normal supondría un riesgo (anexo IV, apartado 5).',
    'Trabajar al aire libre con aviso naranja o rojo sin adaptar la jornada cuando las medidas no bastan (disposición adicional única, apartado 3).',
    'No informar a los trabajadores de las medidas de prevención y protección (artículo 11).'])),
  fuentes([(RD, '12/05/2023'), (LISOS, '18/11/2026')]),
  ('Normas relacionadas', ul([
    '<strong>Evaluación de riesgos:</strong> ' + GEVAL + '.',
    '<strong>Formación e información:</strong> ' + GFORM + '.',
    '<strong>Protección contra incendios:</strong> ' + GINC + '.',
    '<strong>Equipos de trabajo (escaleras de mano):</strong> ' + GEQ + '.',
    '<strong>Instalación eléctrica:</strong> ' + GELEC + '.',
    '<strong>Obras de construcción:</strong> ' + GOBR + '.',
    '<strong>Señalización:</strong> el artículo 5 remite al Real Decreto 485/1997, que esta guía no desarrolla.']),
    p('Fuentes: ' + RD + '. Un local concreto puede tener además exigencias de su comunidad autónoma o de su ayuntamiento, que esta guía no trata.')),
  ('Lista de preguntas para la ronda', p('Estas preguntas sirven para la ronda por el local y para una ficha de inspección. En cada pregunta de Sí o No, Sí es la buena respuesta; elija N/A si no aplica.'),
    p('<strong>Evacuación, suelos y escaleras</strong>'),
    ol(['Local o zona, persona que hace la ronda y fecha.',
      'Pasos, salidas y vías de evacuación libres de obstáculos.',
      'Puertas de emergencia sin llave y que abren hacia el exterior.',
      'Aberturas y desniveles con riesgo de caída con barandilla o protección.',
      'Escaleras, rampas y escalas fijas en buen estado y con la protección que corresponde.'], 1),
    p('<strong>Orden, limpieza e instalaciones</strong>'),
    ol(['Orden y limpieza: sin residuos ni manchas de grasa; fecha de la última limpieza.',
      'Deficiencias de mantenimiento que afecten a la seguridad: subsanadas con rapidez.',
      'Extintores accesibles y señalizados; instalación eléctrica sin riesgo visible.',
      'Alumbrado de emergencia comprobado donde un fallo supondría riesgo.'], 6),
    p('<strong>Condiciones ambientales e iluminación</strong>'),
    ol(['Temperatura y humedad dentro de las cifras del anexo III.',
      'Corrientes de aire y ventilación: sin exposición frecuente o continuada por encima de los límites.',
      'Iluminación suficiente en cada puesto y vía de circulación.',
      'Trabajo al aire libre: medidas frente al calor y fenómenos meteorológicos en la evaluación de riesgos.'], 10),
    p('<strong>Servicios higiénicos y primeros auxilios</strong>'),
    ol(['Agua potable, lavabos con agua corriente, jabón y secado; vestuarios si hay ropa de trabajo.',
      'Botiquín con el contenido mínimo, revisado, sin lo caducado y señalizado.',
      'Local de primeros auxilios si el lugar tiene más de 50 trabajadores (o más de 25 si la autoridad laboral lo determina).',
      'Información a los trabajadores y a sus representantes sobre las medidas de prevención y protección.'], 14)),
  ('Hacerlo desde el móvil con Quickler', p(
    'Lo lento no es la ley, es pasar la ronda a limpio. Con Quickler recorre el local y responde por WhatsApp o Telegram, con notas de voz, texto o fotos. Quickler coloca cada cosa en su sitio y usted recibe el informe en su formato, en PDF o Word. Vea también ' + il('/es/telegram/', 'WhatsApp o Telegram') + '.',
    'Quickler no sustituye al empresario ni a su evaluación de riesgos: la obligación, las mediciones y la responsabilidad siguen siendo del empresario. Quickler le ahorra volver a escribir lo que ya dijo y fotografió.')),
 ],
 faq=[
  ('¿Qué es un lugar de trabajo según el Real Decreto 486/1997?', 'Las áreas del centro de trabajo, edificadas o no, en las que los trabajadores deban permanecer o a las que puedan acceder en razón de su trabajo, con sus servicios higiénicos, locales de descanso y de primeros auxilios y comedores. Fuente: artículo 2.'),
  ('¿Cada cuánto hay que limpiar y mantener el local?', 'El texto dice "periódicamente y siempre que sea necesario" para la limpieza y "mantenimiento periódico" para las instalaciones, sin cifra en meses o años, y no dice quién la fija. Fuente: anexo II, apartados 2 y 4.'),
  ('¿Qué temperatura debe haber en una oficina?', 'De 17 a 27 ºC en trabajos sedentarios de oficinas o similares, y de 14 a 25 ºC en trabajos ligeros, en locales cerrados. Fuente: anexo III, apartado 3.a.'),
  ('¿Qué humedad exige la norma?', 'Humedad relativa de 30 a 70 %, con un límite inferior del 50 % donde haya riesgo por electricidad estática. Fuente: anexo III, apartado 3.b.'),
  ('¿Cuánta ventilación hace falta?', 'Renovación mínima de 30 m3 de aire limpio por hora y trabajador en trabajos sedentarios en ambientes no calurosos ni con humo de tabaco, y de 50 m3 en los demás casos. Fuente: anexo III, apartado 3.d.'),
  ('¿Cuántos lux debe haber en un puesto de trabajo?', 'Depende de la exigencia visual de la tarea: 100 lux en tareas de bajas exigencias, 200 en moderadas, 500 en altas y 1.000 en muy altas. Las vías de circulación de uso habitual, 50. Los niveles se duplican en las zonas con riesgo apreciable de caídas, choques u otros accidentes. Fuente: anexo IV, apartado 3.'),
  ('¿Qué debe llevar el botiquín?', 'Como mínimo, un botiquín portátil con desinfectantes y antisépticos autorizados, gasas estériles, algodón hidrófilo, venda, esparadrapo, apósitos adhesivos, tijeras, pinzas y guantes desechables. Fuente: anexo VI, parte A, apartado 3.'),
  ('¿Cada cuánto hay que revisar el botiquín?', 'El texto dice que "se revisará periódicamente y se irá reponiendo tan pronto como caduque o sea utilizado", sin plazo en meses o años. Fuente: anexo VI, parte A, apartado 4.'),
  ('¿Cuándo hace falta un local de primeros auxilios?', 'En los lugares de trabajo de más de 50 trabajadores, y de más de 25 si así lo determina la autoridad laboral. Lleva botiquín, camilla y fuente de agua potable. Fuente: anexo VI, parte A, apartados 5 y 6.'),
  ('¿Se puede cerrar con llave una puerta de emergencia?', 'No: las puertas de emergencia abren hacia el exterior y no están cerradas con llave; las vías y salidas de evacuación están libres de obstáculos. Fuente: anexo I, parte A, apartado 10, y anexo II, apartado 1.'),
  ('¿Qué hay que hacer con el calor extremo en trabajos al aire libre?', 'Adoptar medidas derivadas de la evaluación de riesgos, que incluirán la prohibición de ciertas tareas en las horas con fenómenos meteorológicos adversos cuando no pueda garantizarse de otro modo la protección; ante un aviso naranja o rojo y si las medidas no bastan, adaptar las condiciones de trabajo, incluida la reducción o modificación de la jornada. Fuente: disposición adicional única.'),
  ('¿Hay que llevar un registro de la limpieza y del botiquín?', 'El real decreto no exige un registro ni un modelo; un registro de las rondas es una práctica útil. Fuente: anexo II y anexo VI, sin plazos ni registro escritos.'),
  ('¿Qué multa hay por falta de limpieza del centro de trabajo?', 'La falta de limpieza de la que no se derive riesgo es infracción leve (artículo 11.1 de la LISOS); es grave si es habitual o de ella se derivan riesgos (artículo 12.17). Las leves van de 45 a 2.450 euros y las graves de 2.451 a 49.180 euros (artículo 40.2); la calificación de cada caso la decide la Inspección.'),
  ('¿Puedo hacer la ronda por WhatsApp o Telegram?', 'Con Quickler responde a las preguntas de la ronda por WhatsApp o Telegram, con notas de voz, texto o fotos, y recibe el informe en su formato en PDF o Word. No sustituye a la evaluación de riesgos ni al empresario.'),
  ('¿Cuánto cuesta Quickler?', PRICE_T),
 ])

# "El problema" and "Cómo lo resuelve Quickler" (17 Dec 2026): see country_guides_es_common.es_panels for the fixed sentences.
from country_guides_es_common import es_panels
GUIDE.update(es_panels(
 ph='Una ronda sin plazo legal que nadie se acuerda de hacer',
 pt='El real decreto pide limpiar "periódicamente y siempre que sea necesario" y mantener pasos, salidas y vías de evacuación libres "en todo momento", pero "el texto no da un plazo en meses o años". La ronda por el local depende por tanto de que usted fije su propio ritmo y de que alguien deje por escrito qué vio, dónde y qué arregló.',
 sh='Fije su propia ronda por el local y deje cada punto anotado',
 s1='Cree el Check de la ronda con la lista de esta guía: por zona, pasos y salidas libres, puertas de emergencia sin llave, extintores accesibles, orden y limpieza, iluminación, temperatura y ventilación; y el botiquín con su contenido y caducidades.',
 s2='Envíelo a quien hace la ronda, repetido en los días que usted elija; esa frecuencia la fija usted, no el real decreto.',
 s3='La persona recorre las zonas, manda una foto de cada defecto y dice dónde está.',
 s4='Cada punto queda con su estado, la foto del defecto si lo hubo y quién lo envió y cuándo. Si su empresa lo decide, un «no» en uno de esos puntos pasa como Fallo a la Lista por hacer, con la fecha de arreglo cuando se anote.',
 s5='Comparta el Enlace con quien lo pida o descargue el PDF o el Word en su propio formato.',
 no='No inspecciona el local, no decide si la temperatura o la iluminación están dentro de las cifras de los anexos y no habla en nombre de la autoridad laboral.',
))
