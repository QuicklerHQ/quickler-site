# Spanish law guide: manipulacion manual de cargas (Real Decreto 487/1997), 17 Dec 2026.
# Reviewed note: areas/website/country-notes/es-manipulacion-manual-cargas-rd-487-1997.md, review es-l1-review-batch4.md.
# Sources as on boe.es on 17 Dec 2026: RD 487/1997 (consolidated, 23/04/1997), Ley 31/1995 (09/04/2026), LISOS (18/11/2026).
# Conditions: NO kilo limit anywhere (the text has none; only the repealed 80 kg rule is mentioned as repealed); no review interval, no health surveillance
# interval, no mandatory record ("recomendable"); INSST technical guide and Ministry protocol not described.
from country_guides_es_common import base, gl, il, boe, PRICE_T, ol, ul, p, a, table, fuentes, SANC, B2

RD = boe('BOE-A-1997-8670', 'Real Decreto 487/1997')
LPRL = boe('BOE-A-1995-24292', 'Ley 31/1995, de Prevención de Riesgos Laborales')
LISOS = boe('BOE-A-2000-15060', 'Ley sobre Infracciones y Sanciones en el Orden Social (Real Decreto Legislativo 5/2000)')
GEVAL = gl('evaluacion-de-riesgos-laborales-prl', 'nuestra guía de evaluación de riesgos laborales')
GFORM = gl('formacion-e-informacion-prl-trabajadores', 'nuestra guía de formación e información de los trabajadores')
GEQ = gl('equipos-de-trabajo-comprobaciones-rd-1215', 'nuestra guía de equipos de trabajo')
GLUG = gl('lugares-de-trabajo-rd-486-orden-limpieza-botiquin', 'nuestra guía de lugares de trabajo')
GPAN = gl('pantallas-de-visualizacion-rd-488-1997', 'nuestra guía de pantallas de visualización')

GUIDE = base('manipulacion-manual-de-cargas-rd-487-1997', **B2,
 eyebrow='Guía · Manipulación manual de cargas',
 title='Manipulación manual de cargas: evitar, evaluar y formar (RD 487/1997) | Quickler',
 desc='Qué exige el Real Decreto 487/1997 sobre manipulación manual de cargas: evitarla con equipos mecánicos, evaluar los factores del anexo, formar, informar del peso y vigilar la salud. Con sanciones de la LISOS y preguntas frecuentes.',
 h1='Manipulación manual de cargas: qué debe hacer el empresario al evitar, evaluar, formar e informar.',
 lede='El Real Decreto 487/1997 fija las disposiciones mínimas para la manipulación manual de cargas "que entrañe riesgos, en particular dorsolumbares" (artículo 1.1). Manipular no es solo levantar: incluye el empuje, la tracción y el desplazamiento. Esta guía recoge, con el artículo en cada caso, qué debe hacer el empresario, qué factores del anexo hay que mirar al evaluar y qué información y formación hay que dar. El real decreto no fija un peso máximo en kilos, ni un plazo de revisión de la evaluación, ni un registro obligatorio: esta guía no da ninguna cifra de kilos como obligación legal. Esto es una guía práctica, no asesoramiento jurídico.',
 take=['Evite la manipulación manual de cargas con medidas técnicas u organizativas, en especial con equipos para el manejo mecánico (artículo 3.1).',
  'Si no puede evitarse, adopte medidas de organización, dé los medios apropiados y evalúe los riesgos con los factores del anexo y sus efectos combinados (artículo 3.2).',
  'Forme e informe a los trabajadores sobre la forma correcta de manipular las cargas y sobre los riesgos, con indicaciones sobre el peso y, si procede, el centro de gravedad (artículo 4).',
  'Garantice una vigilancia adecuada de la salud cuando la actividad habitual suponga manipulación manual de cargas y concurran factores del anexo (artículo 6).',
  'Anote los puestos evaluados, la información y la formación con Quickler por WhatsApp o Telegram; un registro es recomendable, no obligatorio, y la responsabilidad sigue siendo del empresario.'],
 panels=[
  ('Qué es manipulación manual de cargas', ul([
    'El artículo 2 la define como "cualquier operación de transporte o sujeción de una carga por parte de uno o varios trabajadores, como el levantamiento, la colocación, el empuje, la tracción o el desplazamiento, que por sus características o condiciones ergonómicas inadecuadas entrañe riesgos, en particular dorsolumbares".',
    'Incluye por tanto empujar y tirar, no solo levantar.',
    'La Ley 31/1995 se aplica plenamente (artículo 1.2).']),
    p('Fuentes: ' + RD + ' (artículos 1 y 2).')),
  ('Qué dice el texto sobre el peso', ul([
    'El real decreto no contiene un peso máximo en kilos. Esta guía tampoco da una cifra de kilos como obligación legal.',
    'La disposición final primera encarga al INSST una guía técnica que considerará "los valores máximos de carga como referencia". Esa guía no es el real decreto y esta página no la describe.',
    'La disposición derogatoria única derogó el Decreto de 15 de noviembre de 1935 y la Orden de 2 de junio de 1961, que prohibían, respectivamente, utilizar a brazo sacos o fardos de más de 80 kilogramos y las cargas a brazo que excedieran de 80 kilogramos. Esas derogaciones son lo único que el texto dispone sobre un tope de kilos, y es para quitarlo.']),
    p('Fuentes: ' + RD + ' (disposición derogatoria única y disposición final primera).')),
  ('Qué debe hacer el empresario (artículos 3 y 4)', ol([
    '<strong>Evitar:</strong> "adoptar las medidas técnicas u organizativas necesarias para evitar la manipulación manual de las cargas, en especial mediante la utilización de equipos para el manejo mecánico de las mismas" (artículo 3.1).',
    '<strong>Si no puede evitarse:</strong> tomar "medidas de organización adecuadas", utilizar medios apropiados o proporcionarlos, para reducir el riesgo, y "evaluar los riesgos tomando en consideración los factores indicados en el anexo ... y sus posibles efectos combinados" (artículo 3.2).',
    '<strong>Formación e información</strong> adecuadas a trabajadores y representantes, según los artículos 18 y 19 de la Ley 31/1995, sobre los riesgos y las medidas y, en particular, "sobre la forma correcta de manipular las cargas y sobre los riesgos que corren de no hacerlo de dicha forma" (artículo 4).',
    '<strong>Peso y centro de gravedad:</strong> la información debe incluir "indicaciones generales y las precisiones que sean posibles sobre el peso de las cargas" y, cuando el contenido de un embalaje esté descentrado, sobre su centro de gravedad o su lado más pesado (artículo 4, párrafo segundo).',
    '<strong>Consulta y participación:</strong> artículo 5, con el artículo 18.2 de la Ley 31/1995.']),
    p('Fuentes: ' + RD + ' (artículos 3 a 5). Evaluación de riesgos en general: ' + GEVAL + '. Formación: ' + GFORM + '. Equipos para el manejo mecánico, como las carretillas: ' + GEQ + '.')),
  ('Los factores del anexo para la evaluación', p('El anexo agrupa los factores en cinco apartados. Resumen, con las palabras del anexo lo más cerca posible:'),
    ol([
    '<strong>Características de la carga:</strong> demasiado pesada o grande; voluminosa o difícil de sujetar; en equilibrio inestable o con contenido que puede desplazarse; colocada de modo que debe sostenerse a distancia del tronco o con torsión o inclinación; que por su aspecto o consistencia pueda causar lesiones, en particular en caso de golpe.',
    '<strong>Esfuerzo físico necesario:</strong> demasiado importante; solo realizable con torsión o flexión del tronco; que pueda acarrear un movimiento brusco de la carga; realizado con el cuerpo en posición inestable; al alzar o descender la carga con necesidad de modificar el agarre.',
    '<strong>Características del medio de trabajo:</strong> espacio libre insuficiente, sobre todo vertical; suelo irregular o resbaladizo; imposibilidad de manipular a una altura segura y en postura correcta; desniveles; suelo o punto de apoyo inestables; temperatura, humedad o circulación del aire inadecuadas; iluminación inadecuada; exposición a vibraciones.',
    '<strong>Exigencias de la actividad:</strong> esfuerzos demasiado frecuentes o prolongados en los que intervenga la columna; período de reposo fisiológico o de recuperación insuficiente; distancias demasiado grandes de elevación, descenso o transporte; ritmo impuesto por un proceso que el trabajador no pueda modular.',
    '<strong>Factores individuales de riesgo:</strong> falta de aptitud física para realizar la tarea; ropa, calzado u otros efectos personales inadecuados; insuficiencia o inadaptación de los conocimientos o de la formación; existencia previa de patología dorsolumbar.']),
    p('El anexo remite además a los métodos o criterios del artículo 5.3 del Real Decreto 39/1997, que esta guía no describe.',
    'Fuentes: ' + RD + ' (anexo). Suelos, desniveles, iluminación y temperatura del lugar: ' + GLUG + '.')),
  ('Vigilancia de la salud (artículo 6)', ul([
    'El empresario "garantizará el derecho de los trabajadores a una vigilancia adecuada de su salud cuando su actividad habitual suponga una manipulación manual de cargas y concurran algunos de los elementos o factores contemplados en el anexo".',
    'La hace personal sanitario competente, según las pautas y protocolos de las autoridades sanitarias. El real decreto no fija una periodicidad.',
    'El empresario no recibe los datos clínicos sin consentimiento expreso del trabajador; recibe las conclusiones sobre la aptitud para el puesto y la necesidad de medidas (artículo 22.4 de la Ley 31/1995).']),
    p('Fuentes: ' + RD + ' (artículo 6) y ' + LPRL + ' (artículo 22).')),
  ('Cada cuánto y qué registro: lo que el texto no dice', ul([
    'El real decreto no fija un plazo de revisión de la evaluación ni exige un registro específico.',
    'La evaluación se documenta según la Ley 31/1995 (artículo 23): se conserva "a disposición de la autoridad laboral", sin un número de años en el texto, y al cesar la actividad se remite a la autoridad laboral.',
    'Un registro de evaluaciones por puesto y de formación es recomendable: sirve para demostrar lo que se hizo, pero es una práctica útil, no un requisito escrito en este texto.']),
    p('Fuentes: ' + RD + ' y ' + LPRL + ' (artículo 23).')),
  ('Qué conviene anotar', p('El real decreto no da un modelo oficial; es recomendable anotar, según sus artículos:'),
    ul(['Por puesto o tarea: si hay manipulación manual de cargas y por qué no se evita con equipos mecánicos (artículo 3.1).',
      'Evaluación: los factores del anexo que concurren (carga, esfuerzo, medio, actividad, individuales), los medios y las medidas de organización decididas, y la fecha (artículo 3.2).',
      'Información sobre el peso y, en su caso, el centro de gravedad o el lado más pesado dada a los trabajadores (artículo 4).',
      'Formación sobre la forma correcta de manipular, por persona y fecha (artículo 4).',
      'Trabajadores a quienes se ofreció la vigilancia de la salud por concurrir factores del anexo (artículo 6), sin guardar datos clínicos.'])),
  ('Convenios y comunidades autónomas', p(
    'El real decreto no reparte competencias entre administraciones. Los convenios colectivos y la normativa sectorial pueden añadir exigencias. Consulte su convenio y, si procede, su comunidad autónoma.')),
  ('Sanciones', p('Las infracciones las recoge la ' + LISOS + '. Las relacionadas con esta guía son:'),
    ul(['<strong>Leves (artículo 11):</strong> los incumplimientos sin trascendencia grave (11.4) y las obligaciones formales o documentales no tipificadas como graves o muy graves (11.5).',
      '<strong>Graves (artículo 12):</strong> no hacer las evaluaciones y sus revisiones, o las actividades de prevención que los resultados exijan (12.1.b); no realizar la vigilancia de la salud que proceda (12.2); formación e información insuficientes (12.8); incumplir la información, consulta y participación (12.11); y el incumplimiento que cree un riesgo grave, en especial en materia de utilización de equipos y herramientas (12.16.b) y de medidas de protección (12.16.f). Si un caso concreto encaja, lo decide la Inspección.']),
    p('Escala del artículo 40.2, con grados mínimo, medio y máximo (se gradúa conforme al artículo 39.3):'),
    SANC,
    p('La calificación de cada caso la decide la Inspección; estas cifras son el marco de la escala, no el importe de un caso.',
    'Fuentes: ' + LISOS + ' (artículos 11, 12, 39 y 40.2).')),
  ('Errores frecuentes', ol([
    'No plantearse si la carga puede evitarse con un equipo de manejo mecánico antes de mover a mano (artículo 3.1).',
    'Evaluar solo el peso y olvidar el medio, el ritmo o los factores individuales del anexo (artículo 3.2).',
    'Dar la formación sin informar del peso ni del lado más pesado de los embalajes descentrados (artículo 4).',
    'Pensar que empujar o tirar de un carro no cuenta: el artículo 2 incluye el empuje y la tracción.',
    'No ofrecer la vigilancia de la salud a quien manipula cargas habitualmente y está expuesto a factores del anexo (artículo 6).',
    'Dar por válida una cifra de kilos que no está en el real decreto.'])),
  fuentes([(RD, '23/04/1997'), (LPRL, '09/04/2026'), (LISOS, '18/11/2026')]),
  ('Normas relacionadas', ul([
    '<strong>Evaluación de riesgos:</strong> ' + GEVAL + '.',
    '<strong>Formación e información:</strong> ' + GFORM + '.',
    '<strong>Lugares de trabajo:</strong> ' + GLUG + '.',
    '<strong>Equipos de trabajo:</strong> ' + GEQ + '.',
    '<strong>Pantallas de visualización:</strong> ' + GPAN + ' (otra norma ergonómica).']),
    p('El real decreto está en vigor desde el 13/05/1997 (fecha del apartado Análisis de su publicación original en el BOE).')),
  ('Lista de preguntas para la manipulación manual de cargas', p('Estas preguntas sirven para la ficha de cada puesto. En cada pregunta de Sí o No, Sí es la buena respuesta; elija N/A si no aplica.'),
    p('<strong>El puesto</strong>'),
    ol(['Puesto o tarea con manipulación manual de cargas.',
      '¿Se ha valorado evitarla con equipos de manejo mecánico? Motivo si no se evita.'], 1),
    p('<strong>La evaluación</strong>'),
    ol(['Factores del anexo que concurren: carga, esfuerzo, medio, actividad, individuales.',
      'Medidas de organización y medios decididos. Fecha de la evaluación.'], 3),
    p('<strong>Información y salud</strong>'),
    ol(['¿Información sobre el peso y, si procede, el centro de gravedad o lado más pesado dada? Fecha.',
      '¿Formación sobre la forma correcta de manipular? Persona y fecha.',
      '¿Vigilancia de la salud garantizada a quien corresponde?'], 5)),
  ('Hacerlo desde el móvil con Quickler', p(
    'Lo lento no es la ley, es llevar la cuenta de qué puestos se han evaluado y a quién se ha formado. Con Quickler responde a las preguntas por WhatsApp o Telegram, con notas de voz, texto o fotos. Quickler coloca cada cosa en su sitio y usted recibe el informe en su formato, en PDF o Word. Vea también ' + il('/es/telegram/', 'WhatsApp o Telegram') + '.',
    'Quickler no sustituye a la evaluación de riesgos ni a la vigilancia de la salud: la evaluación, las medidas y la responsabilidad siguen siendo del empresario. Quickler le ahorra volver a escribir lo que ya dijo y fotografió.')),
 ],
 faq=[
  ('¿Qué es la manipulación manual de cargas?', 'Cualquier operación de transporte o sujeción de una carga por parte de uno o varios trabajadores, como el levantamiento, la colocación, el empuje, la tracción o el desplazamiento, que por sus características o condiciones ergonómicas inadecuadas entrañe riesgos, en particular dorsolumbares. Fuente: artículo 2.'),
  ('¿Cuántos kilos se pueden levantar?', 'El Real Decreto 487/1997 no fija un peso máximo en kilos. Deroga las normas antiguas que fijaban un tope de kilos y exige evitar la manipulación manual o evaluar el riesgo con los factores del anexo. Fuente: disposición derogatoria única y artículo 3.'),
  ('¿Qué hay que hacer primero?', 'Evitar la manipulación manual de las cargas con medidas técnicas u organizativas, en especial con equipos para el manejo mecánico. Fuente: artículo 3.1.'),
  ('¿Qué se evalúa si no se puede evitar?', 'Los factores del anexo: características de la carga, esfuerzo físico, medio de trabajo, exigencias de la actividad y factores individuales de riesgo, y sus posibles efectos combinados. Fuente: artículo 3.2 y anexo.'),
  ('¿Qué información hay que dar?', 'Información y formación sobre los riesgos y la forma correcta de manipular las cargas, con indicaciones sobre el peso y, si el contenido está descentrado, sobre el centro de gravedad o el lado más pesado. Fuente: artículo 4.'),
  ('¿Hay que ofrecer vigilancia de la salud?', 'El empresario garantiza el derecho a una vigilancia adecuada cuando la actividad habitual suponga manipulación manual de cargas y concurran factores del anexo. El real decreto no fija una periodicidad. Fuente: artículo 6.'),
  ('¿Cada cuánto hay que revisar la evaluación?', 'El real decreto no fija un plazo de revisión.'),
  ('¿Es obligatorio llevar un registro?', 'El real decreto no exige un registro específico. Un registro de evaluaciones y de formación es recomendable, no obligatorio. La evaluación se documenta según el artículo 23 de la Ley 31/1995.'),
  ('¿Qué multas hay?', 'Las leves van de 45 a 2.450 euros y las graves de 2.451 a 49.180 euros (artículo 40.2 de la LISOS); la calificación de cada caso la decide la Inspección.'),
  ('¿Mi convenio puede exigir más?', 'Los convenios colectivos y la normativa sectorial pueden añadir exigencias. Consulte su convenio y, si procede, su comunidad autónoma.'),
  ('¿Puedo anotar las evaluaciones y la formación por WhatsApp o Telegram?', 'Con Quickler responde a las preguntas por WhatsApp o Telegram, con notas de voz, texto o fotos, y recibe el informe en su formato en PDF o Word. No sustituye a la evaluación de riesgos.'),
  ('¿Cuánto cuesta Quickler?', PRICE_T),
 ])

# "El problema" and "Cómo lo resuelve Quickler" (17 Dec 2026): see country_guides_es_common.es_panels for the fixed sentences.
from country_guides_es_common import es_panels
GUIDE.update(es_panels(
 ph='Evaluar cada puesto con carga y dejar constancia sin un modelo oficial',
 pt='El real decreto no da un modelo oficial y no obliga a un registro: lo recomendable, dice la guía, es anotar por puesto si hay manipulación manual de cargas y por qué no se evita con equipos mecánicos, los factores del anexo que concurren, la información sobre el peso dada a los trabajadores y la formación por persona y fecha (artículos 3 y 4). Sin esa constancia, la evaluación vive en la cabeza de quien la hizo.',
 sh='Deje la evaluación de cada puesto con carga anotada, puesto a puesto',
 s1='Cree el Check del puesto con la lista de esta guía: puesto o tarea con carga, si se ha valorado evitarla con equipos de manejo mecánico, los factores del anexo que concurren (carga, esfuerzo, medio, actividad, individuales), medidas de organización decididas y fecha.',
 s2='Envíelo al responsable de cada puesto o almacén, repetido en los días que elija, por ejemplo cuando cambie la tarea.',
 s3='La persona manda una foto de la carga y del recorrido y dice con una nota de voz cuánto pesa, con qué frecuencia se levanta y si hay un equipo mecánico a mano.',
 s4='El Registro guarda, por puesto, los factores que la persona señala, las medidas decididas y las fotos; y por persona, la fecha de la información sobre el peso y de la formación dada.',
 s5='Comparta el Enlace con quien lo pida o descargue una hoja de cálculo con los puestos evaluados.',
 no='No evalúa la carga, no dice cuánto peso es seguro para una persona y no habla en nombre del INSST.',
))
