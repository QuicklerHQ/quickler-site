# Spanish law guide: senalizacion de seguridad y salud en el trabajo (Real Decreto 485/1997), 17 Dec 2026.
# Reviewed note: areas/website/country-notes/es-senalizacion-seguridad-rd-485-1997.md, review es-l1-review-batch3.md.
# Sources as on boe.es on 17 Dec 2026: RD 485/1997 (consolidated, 04/07/2015), LISOS (18/11/2026).
# Conditions: the law sets NO fixed review interval and NO register for signs ("regularmente", "pruebas periodicas necesarias"); a dated round is
# good practice only; the transitional 12 months of 1997 are not cited; sign sizes and UNE standards are not given (text gives no figures);
# local rules (ordenanzas, aforo, accesibilidad) are "consulte en su comunidad autonoma y en su ayuntamiento".
from country_guides_es_common import base, gl, il, boe, PRICE_T, ol, ul, p, a, table, fuentes, SANC, B2

RD = boe('BOE-A-1997-8668', 'Real Decreto 485/1997')
LISOS = boe('BOE-A-2000-15060', 'Ley sobre Infracciones y Sanciones en el Orden Social (Real Decreto Legislativo 5/2000)')
GEVAL = gl('evaluacion-de-riesgos-laborales-prl', 'nuestra guía de evaluación de riesgos laborales')
GFORM = gl('formacion-e-informacion-prl-trabajadores', 'nuestra guía de formación e información de los trabajadores')
GINC = gl('mantenimiento-proteccion-contra-incendios', 'nuestra guía de protección contra incendios')
GLUG = gl('lugares-de-trabajo-rd-486-orden-limpieza-botiquin', 'nuestra guía de lugares de trabajo')
GEPI = gl('epi-equipos-de-proteccion-individual-rd-773-1997', 'nuestra guía de equipos de protección individual')

COL = table(['Color', 'Significado'], [
 ['Rojo', 'prohibición, peligro-alarma, parada y desconexión de emergencia, evacuación, material y equipos contra incendios'],
 ['Amarillo o amarillo anaranjado', 'advertencia, atención, precaución, verificación'],
 ['Azul', 'obligación, uso de equipo de protección individual'],
 ['Verde', 'salvamento o auxilio, puertas, salidas, pasajes, situación de seguridad, vuelta a la normalidad'],
])
PAN = table(['Tipo de panel', 'Forma y colores'], [
 ['Advertencia', 'triángulo, pictograma negro sobre amarillo (el amarillo cubre como mínimo el 50 %), bordes negros'],
 ['Prohibición', 'redonda, pictograma negro sobre blanco, bordes y banda transversal rojos (el rojo cubre como mínimo el 35 %)'],
 ['Obligación', 'redonda, pictograma blanco sobre azul (el azul cubre como mínimo el 50 %)'],
 ['Equipos contra incendios', 'rectangular o cuadrada, pictograma blanco sobre rojo (el rojo cubre como mínimo el 50 %)'],
 ['Salvamento o socorro', 'rectangular o cuadrada, pictograma blanco sobre verde (el verde cubre como mínimo el 50 %)'],
])

GUIDE = base('senalizacion-de-seguridad-rd-485-1997', **B2,
 eyebrow='Guía · Señalización',
 title='Señalización de seguridad y salud: colores, paneles y vías de evacuación | Quickler',
 desc='Qué exige el Real Decreto 485/1997 sobre señalización de seguridad y salud en el trabajo: cuándo señalizar, colores, paneles, vías de evacuación, señales luminosas y acústicas, y qué dice sobre su revisión. Con sanciones de la LISOS y preguntas frecuentes.',
 h1='Señalización de seguridad y salud: cuándo señalizar, qué colores y paneles usar y cómo mantenerla.',
 lede='El Real Decreto 485/1997 fija las disposiciones mínimas para la señalización de seguridad y salud en el trabajo. El empresario debe adoptar las medidas precisas para que en los lugares de trabajo exista la señalización necesaria, según lo que muestre el análisis de riesgos. Esta guía recoge, con el artículo o el anexo en cada caso, cuándo hay que señalizar, los colores y los paneles, las vías de evacuación y los equipos contra incendios, las señales luminosas y acústicas y la formación. El real decreto no fija un intervalo para revisar la señalización ni obliga a llevar un registro: pide que se limpie, mantenga y verifique "regularmente". Una ronda con fecha es una buena práctica, no un requisito del texto. Esto es una guía práctica, no asesoramiento jurídico.',
 take=['Señalice lo que muestre su análisis de riesgos y de emergencias previsibles: riesgos, prohibiciones, obligaciones, evacuación, medios de protección y primeros auxilios (artículo 4.1).',
  'La señalización no sustituye a las medidas de protección colectiva ni a la formación (artículo 4.2).',
  'Use los colores y las formas de los anexos II y III: rojo para prohibición y material contra incendios, amarillo para advertencia, azul para obligación y verde para salvamento.',
  'Mantenga las señales visibles, limpias, bien iluminadas y sin tapar, y retírelas cuando cese el riesgo (anexo I, apartados 3 y 4; anexo III, apartado 2).',
  'Informe y forme a los trabajadores sobre el significado de las señales (artículo 5).',
  'Anote su ronda con Quickler por WhatsApp o Telegram; la obligación y la responsabilidad siguen siendo del empresario.'],
 panels=[
  ('Qué exige la norma', ul([
    'El empresario debe adoptar, siempre que resulte necesario, las medidas precisas para que en los lugares de trabajo exista una señalización de seguridad y salud que cumpla los anexos I a VII (artículo 3).',
    'Hay que señalizar cuando el análisis de los riesgos, de las emergencias previsibles y de las medidas preventivas muestre la necesidad de: llamar la atención sobre riesgos, prohibiciones u obligaciones; alertar de una emergencia que exija protección o evacuación; facilitar la localización de medios de protección, evacuación, emergencia o primeros auxilios; u orientar en maniobras peligrosas (artículo 4.1).',
    'La señalización no sustituye a las medidas técnicas y organizativas de protección colectiva ni a la formación e información (artículo 4.2).',
    'No hay mínimo de trabajadores ni sector excluido, salvo los ámbitos que el artículo 1 deja fuera: la señalización de comercialización de sustancias y mezclas, productos y equipos peligrosos (artículo 1.3) y la de regulación del tráfico por carretera, ferrocarril, vía fluvial, marítima y aérea, salvo que el tráfico se haga en los lugares de trabajo (artículo 1.4).',
    'Los trabajadores y sus representantes son informados de las medidas sobre señalización (artículo 5.1) y reciben formación adecuada, con instrucciones precisas, que debe incidir "fundamentalmente, en el significado de las señales, especialmente de los mensajes verbales y gestuales" (artículo 5.2). La consulta y participación están en el artículo 6.']),
    p('Fuentes: ' + RD + ' (artículos 1 y 3 a 6). Evaluación de riesgos: ' + GEVAL + '. Formación: ' + GFORM + '.')),
  ('Disposiciones generales sobre las señales (anexo I)', ul([
    'Se eligen el tipo, el número y el emplazamiento para que la señalización sea lo más eficaz posible según las características de la señal, los riesgos, la extensión de la zona y el número de trabajadores (anexo I, apartado 1).',
    'La eficacia no debe disminuir por la concurrencia de señales ni por circunstancias que dificulten su percepción. Hay que prever medidas suplementarias si los trabajadores tienen capacidad visual o auditiva limitada, incluso por llevar equipos de protección individual (anexo I, apartado 2).',
    '"La señalización deberá permanecer en tanto persista la situación que la motiva" (anexo I, apartado 3).',
    '"Los medios y dispositivos de señalización deberán ser, según los casos, limpiados, mantenidos y verificados regularmente, y reparados o sustituidos cuando sea necesario". Los que necesiten energía llevan alimentación de emergencia, salvo que el riesgo desaparezca con el corte del suministro (anexo I, apartado 4).']),
    p('<strong>Sin intervalo fijado en la ley.</strong> El texto dice "regularmente" y no fija un plazo en meses o años para revisar las señales ni obliga a llevar un registro. Es útil anotar la fecha de cada ronda, pero eso es una práctica de empresa, no un requisito escrito en el real decreto.',
    'Fuentes: ' + RD + ' (anexo I).')),
  ('Colores de seguridad y paneles (anexos II y III)', p('Colores de seguridad (anexo II):'),
    COL,
    p('Los colores de contraste son el blanco con el rojo, el azul y el verde, y el negro con el amarillo (anexo II, apartado 2).',
    'Formas y colores de los paneles (anexo III, apartado 3):'),
    PAN,
    ul(['La señal de "Peligro en general" no se usa para avisar de sustancias o mezclas peligrosas, salvo para indicar el almacenamiento de sustancias o mezclas peligrosas conforme al anexo VII, apartado 4 (anexo III, apartado 3.1.º).',
      'Instalación: en la proximidad inmediata del riesgo o, si el riesgo es general, en el acceso a la zona; bien iluminadas, accesibles y visibles; con iluminación adicional o colores fosforescentes o materiales fluorescentes si la luz es insuficiente; sin demasiadas señales próximas; y retiradas cuando cese la situación (anexo III, apartado 2).',
      'Los materiales deben resistir los golpes, las inclemencias y las agresiones ambientales (anexo III, apartado 1.3.º). Las dimensiones y las características colorimétricas y fotométricas deben garantizar su buena visibilidad y comprensión (anexo III, apartado 1.4.º); el texto no da cifras de tamaño.']),
    p('Fuentes: ' + RD + ' (anexos II y III).')),
  ('Señales luminosas, acústicas, verbales y gestuales (anexos IV a VI)', ul([
    'Las señales luminosas y acústicas deben contrastar sin deslumbrar; la intermitente indica mayor peligro o urgencia que la continua; y el sonido de evacuación "deberá ser continuo" (anexo IV, apartado 2.3.º).',
    '"La eficacia y buen funcionamiento de las señales luminosas y acústicas se comprobará antes de su entrada en servicio, y posteriormente mediante las pruebas periódicas necesarias" (anexo IV, apartado 3.2.º). El texto no fija el intervalo de esas pruebas.',
    'Los dispositivos luminosos para un peligro grave llevan revisiones especiales o una bombilla auxiliar (anexo IV, apartado 1.5.º).',
    'Las comunicaciones verbales usan mensajes cortos, simples y claros (anexo V). En las señales gestuales, la persona encargada de las señales se identifica con prendas de colores vivos y se dedica en exclusiva a dirigir la maniobra (anexo VI).']),
    p('Fuentes: ' + RD + ' (anexos IV, V y VI).')),
  ('Señalizaciones concretas (anexo VII)', ul([
    '<strong>Desniveles, obstáculos y riesgo de caída, choque o golpe:</strong> panel, color de seguridad, o ambos; las zonas con ese riesgo se delimitan con "franjas alternas amarillas y negras" a unos 45 grados (apartado 2).',
    '<strong>Vías de circulación de vehículos:</strong> delimitadas con franjas continuas de color bien visible, "preferentemente blanco o amarillo", respetando distancias de seguridad (apartado 3.1.º).',
    '<strong>Tuberías, recipientes y almacenamiento de sustancias y mezclas peligrosas:</strong> etiquetado según la normativa de comercialización, que puede sustituirse por la señal de advertencia del anexo III con el mismo pictograma; solo si no existe una señal de advertencia equivalente en el anexo III se usa el pictograma de peligro del anexo V del Reglamento (CE) 1272/2008. Las zonas de almacenamiento importante se identifican en la puerta o cerca de ella (apartado 4).',
    '<strong>Protección contra incendios:</strong> los equipos son de color rojo o predominantemente rojo; su emplazamiento se señaliza con rojo o con la señal de panel correspondiente, y las vías de acceso con señales adicionales (apartado 5). Véase ' + GINC + '.',
    '<strong>Evacuación y socorro:</strong> las vías y los equipos de salvamento se señalizan con las señales de panel de salvamento o socorro (apartado 6).',
    '<strong>Emergencias y maniobras peligrosas:</strong> una señal luminosa, acústica o una comunicación verbal, o una combinación, para las emergencias (apartado 7); señales gestuales o verbales para las maniobras peligrosas (apartado 8).']),
    p('Fuentes: ' + RD + ' (anexo VII). Lugares de trabajo: ' + GLUG + '.')),
  ('Otras señales que pueden exigirse', p(
    'Las ordenanzas municipales, la normativa de actividades y de espectáculos y la accesibilidad pueden exigir otros carteles propios, por ejemplo de evacuación o aforo. Esta guía no los trata: consulte en su comunidad autónoma y en su ayuntamiento.')),
  ('Sanciones', p(
    'Las infracciones las recoge la ' + LISOS + '. Las relacionadas con esta guía son:'),
    ul(['<strong>Leves (artículo 11):</strong> los incumplimientos de la normativa de prevención que carezcan de trascendencia grave para la integridad física o la salud (11.4) y las obligaciones formales o documentales no tipificadas como graves o muy graves (11.5).',
      '<strong>Graves (artículo 12):</strong> el incumplimiento que cree un riesgo grave para la integridad física o la salud, en especial en materia de señalización de seguridad y etiquetado y envasado de sustancias peligrosas, en cuanto se manipulen o empleen en el proceso productivo (12.16.g); y el incumplimiento de los derechos de información, consulta y participación (12.11).']),
    p('Escala del artículo 40.2, con grados mínimo, medio y máximo (se gradúa conforme al artículo 39.3):'),
    SANC,
    p('La calificación de cada caso la decide la Inspección; estas cifras son el marco de la escala, no el importe de un caso.',
    'Fuentes: ' + LISOS + ' (artículos 11, 12, 39 y 40.2).')),
  ('Errores frecuentes', ol([
    'Usar "Peligro en general" para avisar de sustancias peligrosas fuera del caso del almacenamiento (anexo III, apartado 3.1.º).',
    'Usar la señal como sustituto de una protección o de la formación (artículo 4.2).',
    'Señales tapadas, sucias, descoloridas o mal iluminadas (anexo I, apartado 4; anexo III, apartado 2).',
    'Demasiadas señales juntas (anexo III, apartado 2).',
    'Señales que siguen puestas cuando el riesgo ya no existe (anexo I, apartado 3).',
    'Alarma acústica sin probar, o de evacuación que no suena de forma continua (anexo IV, apartados 2.3.º y 3.2.º).',
    'Trabajadores sin formación sobre el significado de las señales (artículo 5.2).'])),
  fuentes([(RD, '04/07/2015'), (LISOS, '18/11/2026')]),
  ('Normas relacionadas', ul([
    '<strong>Lugares de trabajo:</strong> ' + GLUG + '.',
    '<strong>Protección contra incendios:</strong> ' + GINC + '.',
    '<strong>Equipos de protección individual:</strong> ' + GEPI + ' (la obligación de usar un EPI se señaliza con la señal azul de obligación).',
    '<strong>Formación e información:</strong> ' + GFORM + '.',
    '<strong>Evaluación de riesgos:</strong> ' + GEVAL + '.'])),
  ('Lista de preguntas para la ronda de señalización', p('Estas preguntas sirven para anotar una ronda con fecha. La ley no fija el intervalo: elija el suyo. En cada pregunta de Sí o No, Sí es la buena respuesta; elija N/A si no aplica.'),
    p('<strong>La ronda</strong>'),
    ol(['Fecha, zona y persona que hace la ronda.'], 1),
    p('<strong>Señales de riesgo</strong>'),
    ol(['¿Señales de advertencia, prohibición y obligación donde el análisis de riesgos las pide?',
      '¿Legibles, limpias, bien iluminadas, sin tapar y sin demasiadas juntas?',
      '¿Retiradas las que ya no corresponden a un riesgo?',
      '¿Desniveles y obstáculos marcados con franjas amarillas y negras?',
      '¿Vías de vehículos delimitadas?'], 2),
    p('<strong>Evacuación y emergencias</strong>'),
    ol(['¿Vías de evacuación y salidas señalizadas con señal verde?',
      '¿Extintores y bocas señalizados, accesibles y en rojo?',
      'Prueba de las alarmas luminosas y acústicas: fecha y resultado.'], 7),
    p('<strong>Sustancias y formación</strong>'),
    ol(['¿Recipientes, tuberías y almacén de sustancias peligrosas etiquetados o señalizados?',
      '¿Formación e información sobre las señales dada, con fecha?'], 10)),
  ('Hacerlo desde el móvil con Quickler', p(
    'Lo lento no es la ley, es recorrer cada zona y dejar anotado lo que se ve. Con Quickler responde a las preguntas de la ronda por WhatsApp o Telegram, con notas de voz, texto o fotos. Quickler coloca cada cosa en su sitio y usted recibe el informe en su formato, en PDF o Word. Vea también ' + il('/es/telegram/', 'WhatsApp o Telegram') + '.',
    'Quickler no sustituye al análisis de riesgos ni al mantenimiento de las señales: la señalización y la responsabilidad siguen siendo del empresario. Quickler le ahorra volver a escribir lo que ya dijo y fotografió.')),
 ],
 faq=[
  ('¿Cuándo hay que señalizar?', 'Cuando el análisis de los riesgos, de las emergencias previsibles y de las medidas preventivas muestre la necesidad de llamar la atención sobre riesgos, prohibiciones u obligaciones, alertar de una emergencia, facilitar la localización de medios de protección, evacuación o primeros auxilios, u orientar en maniobras peligrosas. Fuente: artículo 4.1.'),
  ('¿La señal sustituye a la protección o a la formación?', 'No. La señalización no sustituye a las medidas técnicas y organizativas de protección colectiva ni a la formación e información. Fuente: artículo 4.2.'),
  ('¿Qué significan los colores de seguridad?', 'Rojo: prohibición, parada de emergencia y material contra incendios. Amarillo: advertencia. Azul: obligación. Verde: salvamento, salidas y situación de seguridad. Fuente: anexo II.'),
  ('¿Qué forma tienen las señales?', 'Advertencia: triángulo amarillo con pictograma negro. Prohibición: redonda, con borde y banda rojos. Obligación: redonda azul con pictograma blanco. Equipos contra incendios: rectangular o cuadrada roja. Salvamento: rectangular o cuadrada verde. Fuente: anexo III, apartado 3.'),
  ('¿Cada cuánto hay que revisar la señalización?', 'El real decreto no fija un intervalo: pide que los medios y dispositivos de señalización se limpien, mantengan y verifiquen "regularmente" y se reparen o sustituyan cuando sea necesario. Fuente: anexo I, apartado 4.'),
  ('¿Hay que llevar un registro de la señalización?', 'El real decreto no obliga a ningún registro. Anotar la fecha de cada ronda es una buena práctica de empresa, no un requisito del texto.'),
  ('¿Cada cuánto se prueban las alarmas?', 'El texto dice que se comprueban antes de entrar en servicio y después mediante "las pruebas periódicas necesarias", sin fijar el intervalo. Fuente: anexo IV, apartado 3.2.º.'),
  ('¿Cómo se marcan los desniveles y los obstáculos?', 'Con un panel, un color de seguridad o ambos; las zonas de riesgo se delimitan con franjas alternas amarillas y negras a unos 45 grados. Fuente: anexo VII, apartado 2.'),
  ('¿Cómo se señalizan las sustancias peligrosas?', 'Con el etiquetado de la normativa de comercialización, que puede sustituirse por la señal de advertencia del anexo III con el mismo pictograma. El "Peligro en general" solo se usa para indicar el almacenamiento. Fuente: anexo VII, apartado 4, y anexo III, apartado 3.1.º.'),
  ('¿Qué formación hay que dar?', 'Formación adecuada, con instrucciones precisas, que incida en el significado de las señales, especialmente de los mensajes verbales y gestuales. Fuente: artículo 5.2.'),
  ('¿Qué multas hay?', 'El incumplimiento que cree un riesgo grave en materia de señalización de seguridad es infracción grave (artículo 12.16.g de la LISOS); los incumplimientos sin trascendencia grave son leves (artículo 11.4). Las leves van de 45 a 2.450 euros y las graves de 2.451 a 49.180 euros (artículo 40.2); la calificación de cada caso la decide la Inspección.'),
  ('¿Hay otras señales obligatorias en mi local?', 'Las ordenanzas municipales, la normativa de actividades y de espectáculos y la accesibilidad pueden exigir otros carteles: consulte en su comunidad autónoma y en su ayuntamiento.'),
  ('¿Puedo anotar la ronda por WhatsApp o Telegram?', 'Con Quickler responde a las preguntas de la ronda por WhatsApp o Telegram, con notas de voz, texto o fotos, y recibe el informe en su formato en PDF o Word. No sustituye al análisis de riesgos ni al mantenimiento de las señales.'),
  ('¿Cuánto cuesta Quickler?', PRICE_T),
 ])

# "El problema" and "Cómo lo resuelve Quickler" (17 Dec 2026): see country_guides_es_common.es_panels for the fixed sentences.
from country_guides_es_common import es_panels
GUIDE.update(es_panels(
 ph='Una ronda de señales sin intervalo fijado por la ley',
 pt='La señalización no sustituye a las medidas de protección colectiva ni a la formación (artículo 4.2), y las señales deben estar visibles, limpias, bien iluminadas y sin tapar, y retirarse cuando cese el riesgo. La guía lo dice así: "La ley no fija el intervalo: elija el suyo". La dificultad es hacer esa ronda con regularidad y dejar constancia de qué señal faltaba o estaba tapada.',
 sh='Haga su ronda de señales con fecha y deje cada defecto anotado',
 s1='Cree el Check de la ronda con la lista de esta guía: señales de advertencia, prohibición y obligación donde el análisis de riesgos las pide, vías de evacuación y salidas con señal verde, extintores y bocas señalizados, desniveles marcados, alarmas y etiquetado de sustancias.',
 s2='Envíelo a quien hace la ronda, repetido en los días que usted elija, porque la ley no fija el intervalo.',
 s3='La persona recorre cada zona, manda una foto de cada señal que falta, está sucia o tapada y dice en qué zona está.',
 s4='El Registro guarda, por zona y fecha, qué señales estaban bien y cuáles no, con la foto, quién lo envió y cuándo, y la fecha de la prueba de las alarmas si la persona la dijo.',
 s5='Comparta el Enlace con quien lo pida o descargue el PDF o el Word.',
 no='No decide qué señales exige su análisis de riesgos y no habla en nombre de la Inspección.',
))
