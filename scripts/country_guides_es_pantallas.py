# Spanish law guide: pantallas de visualizacion (Real Decreto 488/1997), 17 Dec 2026.
# Reviewed note: areas/website/country-notes/es-pantallas-visualizacion-rd-488-1997.md, review es-l1-review-batch4.md.
# Sources as on boe.es on 17 Dec 2026: RD 488/1997 (consolidated, 23/04/1997), Ley 31/1995 (09/04/2026), LISOS (18/11/2026).
# Conditions: NO pause minutes, NO hours, NO interval in years; pauses only "cuando la alternancia de tareas no sea posible o no baste" (art. 3.3);
# no mandatory record ("recomendable"); INSST guide and Ministry protocol not described; teleworking not covered.
from country_guides_es_common import base, gl, il, boe, PRICE_T, ol, ul, p, a, table, fuentes, SANC, B2

RD = boe('BOE-A-1997-8671', 'Real Decreto 488/1997')
LPRL = boe('BOE-A-1995-24292', 'Ley 31/1995, de Prevención de Riesgos Laborales')
LISOS = boe('BOE-A-2000-15060', 'Ley sobre Infracciones y Sanciones en el Orden Social (Real Decreto Legislativo 5/2000)')
GEVAL = gl('evaluacion-de-riesgos-laborales-prl', 'nuestra guía de evaluación de riesgos laborales')
GFORM = gl('formacion-e-informacion-prl-trabajadores', 'nuestra guía de formación e información de los trabajadores')
GLUG = gl('lugares-de-trabajo-rd-486-orden-limpieza-botiquin', 'nuestra guía de lugares de trabajo')
GCAR = gl('manipulacion-manual-de-cargas-rd-487-1997', 'nuestra guía de manipulación manual de cargas')

GUIDE = base('pantallas-de-visualizacion-rd-488-1997', **B2,
 eyebrow='Guía · Pantallas de visualización',
 title='Pantallas de visualización: evaluar el puesto, pausas y salud (RD 488/1997) | Quickler',
 desc='Qué exige el Real Decreto 488/1997 sobre el trabajo con pantallas de visualización: quién está incluido, evaluación del puesto, alternancia de tareas y pausas, vigilancia de la salud, formación y requisitos del anexo. Con sanciones de la LISOS.',
 h1='Pantallas de visualización: qué debe hacer el empresario al evaluar el puesto, organizar las pausas, ofrecer la vigilancia de la salud y formar.',
 lede='El Real Decreto 488/1997 fija las disposiciones mínimas para el trabajo con equipos que incluyen pantallas de visualización (artículo 1.1). Afecta al trabajador que "habitualmente y durante una parte relevante de su trabajo normal" utiliza una pantalla (artículo 2.c); el texto no da un número de horas. Esta guía recoge, con el artículo en cada caso, a quién se aplica, cómo se evalúa el puesto, cuándo hacen falta pausas, qué vigilancia de la salud hay que ofrecer y qué pide el anexo. El real decreto no fija minutos de pausa, ni una periodicidad en años, ni un registro obligatorio. Esto es una guía práctica, no asesoramiento jurídico.',
 take=['Compruebe quién usa pantalla "habitualmente y durante una parte relevante" de su trabajo y no está excluido (artículos 1.3 y 2.c).',
  'Evalúe el puesto, en particular los riesgos para la vista, los problemas físicos y la carga mental, con el tiempo medio diario, el tiempo máximo de atención continua y el grado de atención de la tarea (artículo 3.2).',
  'Si hay riesgo, reduzca el trabajo continuado en pantalla alternando tareas o, cuando la alternancia no sea posible o no baste, estableciendo las pausas necesarias (artículo 3.3).',
  'Ofrezca la vigilancia de la salud antes de empezar, después según el médico y cuando aparezcan trastornos (artículo 4.1).',
  'Forme antes de empezar este trabajo y cada vez que el puesto cambie de forma apreciable (artículo 5.3).',
  'Anote los puestos evaluados y la formación con Quickler por WhatsApp o Telegram; un registro es recomendable, no obligatorio, y la responsabilidad sigue siendo del empresario.'],
 panels=[
  ('A quién se aplica (artículos 1 y 2)', ul([
    '<strong>Trabajador a estos efectos (artículo 2.c):</strong> quien "habitualmente y durante una parte relevante de su trabajo normal" utilice un equipo con pantalla de visualización. El texto no da un número de horas.',
    '<strong>Puesto de trabajo (artículo 2.b):</strong> el equipo con pantalla, con su teclado, programa, accesorios, asiento y mesa o superficie de trabajo, y "el entorno laboral inmediato".',
    '<strong>Quedan fuera (artículo 1.3):</strong> los puestos de conducción de vehículos o máquinas; los sistemas informáticos embarcados en un medio de transporte; los sistemas destinados prioritariamente al uso del público; los sistemas portátiles "siempre y cuando no se utilicen de modo continuado en un puesto de trabajo"; las calculadoras, cajas registradoras y equipos con un pequeño dispositivo de visualización necesario para su uso directo; y las máquinas de escribir de ventanilla.',
    'La Ley 31/1995 se aplica plenamente (artículo 1.2). Esta guía no trata el teletrabajo.']),
    p('Fuentes: ' + RD + ' (artículos 1 y 2).')),
  ('Evaluar el puesto (artículo 3)', ul([
    'El empresario adopta las medidas para que la utilización de estos equipos no suponga riesgos o los reduzca al mínimo, y el puesto debe cumplir las disposiciones mínimas del anexo (artículo 3.1).',
    'Evalúa los riesgos "teniendo en cuenta en particular los posibles riesgos para la vista y los problemas físicos y de carga mental, así como el posible efecto añadido o combinado" (artículo 3.2), según las características del puesto y de la tarea, en especial: el tiempo promedio de utilización diaria, el tiempo máximo de atención continua a la pantalla y el grado de atención que exige la tarea.',
    'Si la evaluación muestra riesgo, hay que adoptar medidas técnicas u organizativas para eliminarlo o reducirlo (artículo 3.3).']),
    p('Fuentes: ' + RD + ' (artículo 3). Evaluación de riesgos en general: ' + GEVAL + '.')),
  ('Alternancia de tareas y pausas (artículo 3.3)', ul([
    'El empresario debe reducir la duración máxima del trabajo continuado en pantalla "organizando la actividad diaria de forma que esta tarea se alterne con otras o estableciendo las pausas necesarias cuando la alternancia de tareas no sea posible o no baste para disminuir el riesgo suficientemente".',
    'Es decir: las pausas no son una opción libre. Son el recurso cuando alternar tareas no es posible o no basta.',
    'El real decreto no fija minutos de pausa por hora ni un número de horas. Los convenios colectivos pueden acordar la periodicidad, la duración y las condiciones de los cambios de actividad y las pausas (artículo 3.4).']),
    p('Fuentes: ' + RD + ' (artículos 3.3 y 3.4).')),
  ('Vigilancia de la salud (artículo 4)', ul([
    '<strong>Derecho a una vigilancia adecuada</strong> de la salud, atendiendo en particular a los riesgos para la vista y a los problemas físicos y de carga mental, realizada por personal sanitario competente según los protocolos sanitarios (artículo 4.1).',
    '<strong>Debe ofrecerse en tres ocasiones:</strong> antes de comenzar a trabajar con la pantalla; después, "con una periodicidad ajustada al nivel de riesgo a juicio del médico responsable"; y cuando aparezcan trastornos que puedan deberse a este trabajo (artículo 4.1). El texto no da una periodicidad en años.',
    '<strong>Reconocimiento oftalmológico:</strong> cuando los resultados de la vigilancia lo hagan necesario (artículo 4.2).',
    '<strong>Dispositivos correctores:</strong> si la vigilancia demuestra su necesidad y no pueden utilizarse los dispositivos normales, el empresario proporciona gratuitamente dispositivos correctores especiales (artículo 4.3). Un dispositivo corriente no lo cubre este artículo.',
    'El empresario no recibe los datos clínicos sin consentimiento expreso del trabajador; recibe las conclusiones sobre la aptitud para el puesto y la necesidad de medidas (artículo 22.4 de la Ley 31/1995).']),
    p('Fuentes: ' + RD + ' (artículo 4) y ' + LPRL + ' (artículo 22).')),
  ('Formación, información y consulta (artículos 5 y 6)', ul([
    'Formación e información según los artículos 18 y 19 de la Ley 31/1995 sobre los riesgos y las medidas, y sobre todos los aspectos de seguridad y salud del puesto y las medidas de los artículos 3 y 4 (artículos 5.1 y 5.2).',
    'Formación sobre las modalidades de uso del equipo "antes de comenzar este tipo de trabajo y cada vez que la organización del puesto de trabajo se modifique de manera apreciable" (artículo 5.3).',
    'Consulta y participación: artículo 6, con el artículo 18.2 de la Ley 31/1995.']),
    p('Fuentes: ' + RD + ' (artículos 5 y 6). Formación en general: ' + GFORM + '.')),
  ('Requisitos del puesto: el anexo', ul([
    'El anexo se aplica "en la medida en que" los elementos existan en el puesto y las exigencias de la tarea no se opongan (observación preliminar). Casi no da medidas numéricas, y esta guía no las inventa.',
    '<strong>Pantalla:</strong> caracteres bien definidos, de dimensión suficiente y espaciados; imagen estable; luminosidad y contraste ajustables; pantalla orientable e inclinable; sin reflejos ni reverberaciones.',
    '<strong>Teclado:</strong> inclinable, independiente de la pantalla, con espacio delante para apoyar manos y brazos, superficie mate y símbolos legibles.',
    '<strong>Mesa:</strong> poco reflectante, de dimensiones suficientes, que permita colocar con flexibilidad la pantalla, el teclado y los documentos; soporte de documentos estable y regulable; espacio para una postura cómoda.',
    '<strong>Asiento:</strong> estable, de altura regulable, con respaldo reclinable y de altura ajustable; reposapiés para quien lo desee.',
    '<strong>Entorno:</strong> espacio para cambiar de postura; iluminación adecuada y relaciones de luminancia entre pantalla y entorno que eviten deslumbramientos; ventanas con cobertura regulable; ruido de los equipos que no perturbe la atención ni la palabra; calor adicional sin molestias; radiaciones no visibles reducidas a niveles insignificantes; humedad aceptable.',
    '<strong>Programa y control (apartado 3 del anexo):</strong> programa adaptado a la tarea y fácil de usar; "no deberá utilizarse ningún dispositivo cuantitativo o cualitativo de control sin que los trabajadores hayan sido informados y previa consulta con sus representantes".']),
    p('Fuentes: ' + RD + ' (anexo). Iluminación y temperatura del local: ' + GLUG + '.')),
  ('Cada cuánto y qué registro: lo que el texto no dice', ul([
    'El real decreto no fija una periodicidad para la evaluación del puesto, para las pausas ni para la vigilancia de la salud en años, y no exige un registro específico.',
    'La evaluación y la vigilancia se documentan según el artículo 23 de la Ley 31/1995: se conservan "a disposición de la autoridad laboral", sin un número de años en el texto, y al cesar la actividad se remiten a la autoridad laboral.',
    'Un registro de puestos evaluados y de formación es recomendable, no obligatorio.']),
    p('Fuentes: ' + RD + ' y ' + LPRL + ' (artículo 23).')),
  ('Qué conviene anotar', p('El real decreto no da un modelo oficial; es recomendable anotar, según sus artículos:'),
    ul(['La lista de personas que usan pantalla habitualmente y durante una parte relevante de su trabajo (artículo 2.c) y no están excluidas (artículo 1.3).',
      'La evaluación por puesto: tiempo medio diario, tiempo máximo de atención continua y grado de atención (artículo 3.2); riesgos para la vista, físicos y de carga mental; medidas y fecha.',
      'La alternancia de tareas o las pausas acordadas (artículos 3.3 y 3.4).',
      'La vigilancia de la salud ofrecida: fecha de la oferta antes de empezar, a los trastornos que aparezcan y la fecha de la siguiente que fije el médico (artículo 4.1). Los dispositivos correctores entregados, si la vigilancia lo exige (artículo 4.3).',
      'La formación e información dadas antes de empezar y cuando cambia el puesto de forma apreciable, con fecha (artículo 5.3).',
      'El aviso a los trabajadores y la consulta previa, si se usa un programa de control cuantitativo o cualitativo (anexo, apartado 3).'])),
  ('Convenios y comunidades autónomas', p(
    'El real decreto no reparte competencias entre administraciones. Los convenios colectivos pueden fijar pausas (artículo 3.4). Consulte su convenio y, si procede, su comunidad autónoma.')),
  ('Sanciones', p('Las infracciones las recoge la ' + LISOS + '. Las relacionadas con esta guía son:'),
    ul(['<strong>Leves (artículo 11):</strong> los incumplimientos sin trascendencia grave (11.4) y las obligaciones formales o documentales no tipificadas como graves o muy graves (11.5).',
      '<strong>Graves (artículo 12):</strong> no hacer las evaluaciones y sus revisiones, o las actividades de prevención que los resultados exijan (12.1.b); no realizar la vigilancia de la salud o no comunicar su resultado (12.2); formación e información insuficientes (12.8); incumplir la información, consulta y participación (12.11); y el incumplimiento que cree un riesgo grave, en especial en el diseño, la elección, la instalación, la disposición, la utilización y el mantenimiento de lugares de trabajo y equipos (12.16.b). Si un caso concreto encaja, lo decide la Inspección.']),
    p('Escala del artículo 40.2, con grados mínimo, medio y máximo (se gradúa conforme al artículo 39.3):'),
    SANC,
    p('La calificación de cada caso la decide la Inspección; estas cifras son el marco de la escala, no el importe de un caso.',
    'Fuentes: ' + LISOS + ' (artículos 11, 12, 39 y 40.2).')),
  ('Errores frecuentes', ol([
    'Aplicar el real decreto a todo el que tiene un ordenador, o dejar fuera a quien lo usa habitualmente y durante una parte relevante de su trabajo (artículo 2.c).',
    'Evaluar el puesto sin mirar el tiempo máximo de atención continua ni el grado de atención de la tarea (artículo 3.2).',
    'Dar pausas sin haber visto antes si la alternancia de tareas es posible o basta (artículo 3.3).',
    'No ofrecer la vigilancia de la salud antes de empezar a trabajar con pantalla (artículo 4.1).',
    'Cobrar al trabajador los dispositivos correctores especiales cuando la vigilancia demuestra su necesidad: el texto dice "gratuitamente" (artículo 4.3).',
    'No formar de nuevo cuando la organización del puesto cambia de forma apreciable (artículo 5.3).',
    'Usar un programa de control del trabajo sin informar antes a los trabajadores ni consultar a sus representantes (anexo, apartado 3).'])),
  fuentes([(RD, '23/04/1997'), (LPRL, '09/04/2026'), (LISOS, '18/11/2026')]),
  ('Normas relacionadas', ul([
    '<strong>Evaluación de riesgos:</strong> ' + GEVAL + '.',
    '<strong>Formación e información:</strong> ' + GFORM + '.',
    '<strong>Lugares de trabajo:</strong> ' + GLUG + '.',
    '<strong>Manipulación manual de cargas:</strong> ' + GCAR + ' (otra norma ergonómica).']),
    p('El real decreto está en vigor desde el 13/05/1997 (fecha del apartado Análisis de su publicación original en el BOE).')),
  ('Lista de preguntas para las pantallas de visualización', p('Estas preguntas sirven para la ficha de cada puesto y de cada persona. En cada pregunta de Sí o No, Sí es la buena respuesta; elija N/A si no aplica.'),
    p('<strong>El puesto</strong>'),
    ol(['Persona y puesto con pantalla; ¿la usa habitualmente y durante una parte relevante de su trabajo?',
      'Tiempo medio diario, tiempo máximo de atención continua y grado de atención de la tarea.',
      '¿Evaluados los riesgos para la vista, los problemas físicos y la carga mental? Fecha.'], 1),
    p('<strong>Medidas</strong>'),
    ol(['¿Alternancia de tareas o pausas acordadas, cuando la alternancia no es posible o no basta?',
      '¿El puesto cumple el anexo (pantalla, teclado, mesa, asiento, entorno)?'], 4),
    p('<strong>Salud y formación</strong>'),
    ol(['¿Vigilancia de la salud ofrecida antes de empezar? Fecha.',
      '¿Dispositivos correctores entregados gratuitamente, si la vigilancia lo exige?',
      '¿Formación dada antes de empezar y tras un cambio apreciable del puesto? Fecha.'], 6)),
  ('Hacerlo desde el móvil con Quickler', p(
    'Lo lento no es la ley, es llevar la cuenta de qué puestos se han evaluado y a quién se ha ofrecido la vigilancia de la salud. Con Quickler responde a las preguntas por WhatsApp o Telegram, con notas de voz, texto o fotos. Quickler coloca cada cosa en su sitio y usted recibe el informe en su formato, en PDF o Word. Vea también ' + il('/es/telegram/', 'WhatsApp o Telegram') + '.',
    'Quickler no sustituye a la evaluación de riesgos ni a la vigilancia de la salud: la evaluación, las medidas y la responsabilidad siguen siendo del empresario. Quickler le ahorra volver a escribir lo que ya dijo y fotografió.')),
 ],
 faq=[
  ('¿A quién se aplica el Real Decreto 488/1997?', 'Al trabajador que habitualmente y durante una parte relevante de su trabajo normal utiliza un equipo con pantalla de visualización. El texto no da un número de horas. Fuente: artículo 2.c.'),
  ('¿Qué puestos quedan fuera?', 'Los de conducción de vehículos o máquinas, los sistemas embarcados en un medio de transporte, los destinados prioritariamente al uso del público, los portátiles no usados de modo continuado en un puesto, las calculadoras y cajas registradoras, y las máquinas de escribir de ventanilla. Fuente: artículo 1.3.'),
  ('¿Qué hay que evaluar?', 'Los riesgos para la vista, los problemas físicos y de carga mental, con el tiempo medio de uso diario, el tiempo máximo de atención continua y el grado de atención de la tarea. Fuente: artículo 3.2.'),
  ('¿Cuántos minutos de pausa hay que dar?', 'El real decreto no fija minutos de pausa. Pide alternar la tarea con otras o, cuando la alternancia no sea posible o no baste para disminuir el riesgo suficientemente, establecer las pausas necesarias. Los convenios pueden concretarlas. Fuente: artículos 3.3 y 3.4.'),
  ('¿Cuándo se ofrece la vigilancia de la salud?', 'Antes de comenzar a trabajar con pantalla, después con una periodicidad ajustada al nivel de riesgo a juicio del médico responsable, y cuando aparezcan trastornos que puedan deberse a este trabajo. Fuente: artículo 4.1.'),
  ('¿Quién paga las gafas?', 'Si la vigilancia de la salud demuestra su necesidad y no pueden utilizarse dispositivos correctores normales, el empresario proporciona gratuitamente dispositivos correctores especiales. Fuente: artículo 4.3.'),
  ('¿Cuándo hay que formar?', 'Antes de comenzar este tipo de trabajo y cada vez que la organización del puesto se modifique de manera apreciable. Fuente: artículo 5.3.'),
  ('¿Puedo usar un programa que controle lo que hace el trabajador?', 'No sin que los trabajadores hayan sido informados y previa consulta con sus representantes. Fuente: anexo, apartado 3.'),
  ('¿Cada cuánto hay que evaluar el puesto?', 'El real decreto no fija una periodicidad. Es recomendable llevar un registro de puestos evaluados y de formación, pero no es obligatorio.'),
  ('¿Qué multas hay?', 'Las leves van de 45 a 2.450 euros y las graves de 2.451 a 49.180 euros (artículo 40.2 de la LISOS); la calificación de cada caso la decide la Inspección.'),
  ('¿Puedo anotar las evaluaciones y la formación por WhatsApp o Telegram?', 'Con Quickler responde a las preguntas por WhatsApp o Telegram, con notas de voz, texto o fotos, y recibe el informe en su formato en PDF o Word. No sustituye a la evaluación de riesgos.'),
  ('¿Cuánto cuesta Quickler?', PRICE_T),
 ])

# "El problema" and "Cómo lo resuelve Quickler" (17 Dec 2026): see country_guides_es_common.es_panels for the fixed sentences.
from country_guides_es_common import es_panels
GUIDE.update(es_panels(
 ph='Saber quién usa pantalla "habitualmente" y tener su evaluación por puesto',
 pt='El real decreto se aplica a quien usa una pantalla "habitualmente y durante una parte relevante" de su trabajo. Para cada puesto hay que evaluar los riesgos para la vista, los físicos y la carga mental, con el tiempo medio diario, el tiempo máximo de atención continua y el grado de atención de la tarea (artículo 3.2). Un registro es "recomendable, no obligatorio", así que depende de usted dejar constancia de cada evaluación.',
 sh='Deje la evaluación de cada puesto con pantalla en un Registro por persona',
 s1='Cree el Check del puesto con la lista de esta guía: persona y puesto, tiempo medio diario, tiempo máximo de atención continua, grado de atención, riesgos para la vista, físicos y de carga mental, alternancia de tareas o pausas acordadas, y si el puesto cumple el anexo (sí o no).',
 s2='Envíelo a cada persona con pantalla, o a su responsable, repetido en los días que elija, por ejemplo cuando cambie el puesto.',
 s3='La persona manda una foto de su mesa, pantalla y silla y dice en una nota de voz cuántas horas pasa delante de la pantalla y si tiene molestias.',
 s4='El Registro guarda, por puesto, las respuestas sobre tiempos y riesgos, la foto del puesto, las pausas o la alternancia acordadas, si se ofreció la vigilancia de la salud y la formación dada, con fecha, quién lo envió y cuándo.',
 s5='Comparta el Enlace con quien lo pida o descargue una hoja de cálculo con todos los puestos.',
 no='No evalúa el puesto, no fija cuántos minutos de pausa corresponden y no habla en nombre de la autoridad laboral.',
))
