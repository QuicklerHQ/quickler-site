# Spanish law guide: ruido en el trabajo (Real Decreto 286/2006), 17 Dec 2026.
# Reviewed note: areas/website/country-notes/es-ruido-rd-286-2006.md, review es-l1-review-batch4.md.
# Sources as on boe.es on 17 Dec 2026: RD 286/2006 (consolidated, 11/03/2006), Ley 31/1995 (09/04/2026), LISOS (18/11/2026).
# Conditions: health surveillance is compulsory where the evaluation shows a risk (art. 11.1); audiometry intervals only 3 and 5 years (art. 11.2);
# no number of years for keeping measurement data; UNE standards, INSST guide and Ministry protocols not described; EPI/training/signs only by link.
from country_guides_es_common import base, gl, il, boe, PRICE_T, ol, ul, p, a, table, fuentes, SANC, SANC_MG, B2

RD = boe('BOE-A-2006-4414', 'Real Decreto 286/2006')
LPRL = boe('BOE-A-1995-24292', 'Ley 31/1995, de Prevención de Riesgos Laborales')
LISOS = boe('BOE-A-2000-15060', 'Ley sobre Infracciones y Sanciones en el Orden Social (Real Decreto Legislativo 5/2000)')
GEVAL = gl('evaluacion-de-riesgos-laborales-prl', 'nuestra guía de evaluación de riesgos laborales')
GFORM = gl('formacion-e-informacion-prl-trabajadores', 'nuestra guía de formación e información de los trabajadores')
GEQ = gl('equipos-de-trabajo-comprobaciones-rd-1215', 'nuestra guía de equipos de trabajo')
GSEN = gl('senalizacion-de-seguridad-rd-485-1997', 'nuestra guía de señalización de seguridad')
GEPI = gl('epi-equipos-de-proteccion-individual-rd-773-1997', 'nuestra guía de equipos de protección individual')

GUIDE = base('ruido-en-el-trabajo-rd-286-2006', **B2,
 eyebrow='Guía · Ruido en el trabajo',
 title='Ruido en el trabajo: evaluación, protectores auditivos y audiometrías (RD 286/2006) | Quickler',
 desc='Qué exige el Real Decreto 286/2006 sobre el ruido en el trabajo: valores de 80, 85 y 87 dB(A), medición, protectores auditivos, información, vigilancia de la salud y sanciones de la LISOS. Con preguntas frecuentes.',
 h1='Ruido en el trabajo: qué debe hacer el empresario al evaluar, medir, proteger el oído y vigilar la salud.',
 lede='El Real Decreto 286/2006 fija las disposiciones mínimas contra los riesgos del ruido, "en particular los riesgos para la audición" (artículo 1). Se aplica a toda actividad en la que los trabajadores "estén o puedan estar expuestos" al ruido por su trabajo (artículo 3.1). Esta guía recoge, con el artículo en cada caso, los tres niveles de ruido, cuándo y cómo se mide, cuándo hay que ofrecer o exigir protectores auditivos, qué información hay que dar y cuándo la vigilancia de la salud es obligatoria. Los plazos que fija el texto son pocos y están todos en la guía; el resto depende de su evaluación. Esto es una guía práctica, no asesoramiento jurídico.',
 take=['Mida el ruido en los puestos con riesgo o deje constancia de por qué la apreciación profesional acreditada bastó (artículo 6.1).',
  'Repita la evaluación como mínimo cada año en los puestos que sobrepasen los valores superiores de acción (85 dB(A) o 137 dB(C)) y cada tres años cuando se sobrepasen los inferiores (80 dB(A) o 135 dB(C)) (artículo 6.4).',
  'Ponga protectores auditivos a disposición de los trabajadores desde 80 dB(A) y exija su uso desde 85 dB(A) mientras se ejecuta el programa de medidas (artículo 7.1).',
  'Si la evaluación muestra un riesgo para la salud, la vigilancia de la salud es obligatoria para el empresario y para los trabajadores (artículo 11.1).',
  'Informe y forme a los trabajadores expuestos a 80 dB(A) o más (artículo 9).',
  'Anote las mediciones, las entregas y las fechas con Quickler por WhatsApp o Telegram; la obligación y la responsabilidad siguen siendo del empresario.'],
 panels=[
  ('Los tres niveles del artículo 5', ul([
    '<strong>Valor límite de exposición:</strong> LAeq,d = 87 dB(A) y Lpico = 140 dB(C).',
    '<strong>Valores superiores que dan lugar a una acción:</strong> 85 dB(A) y 137 dB(C).',
    '<strong>Valores inferiores que dan lugar a una acción:</strong> 80 dB(A) y 135 dB(C).',
    'Con el valor límite (87) se tiene en cuenta la atenuación de los protectores auditivos; con los valores de acción (80 y 85) no (artículo 5.2).',
    'Si la exposición varía mucho de un día a otro, en "circunstancias debidamente justificadas" y haciéndolo constar "de forma explícita en la evaluación de riesgos", puede usarse el nivel semanal, siempre que no pase de 87 dB(A) y se tomen medidas para reducir el riesgo (artículo 5.3).']),
    p('Fuentes: ' + RD + ' (artículos 1, 3 y 5). Evaluación de riesgos en general: ' + GEVAL + '.')),
  ('Evaluar y medir (artículo 6)', ul([
    '<strong>Con medición:</strong> la evaluación se basa en la medición de los niveles de ruido (artículo 6.1). "La medición no será necesaria en los casos en que la directa apreciación profesional acreditada permita llegar a una conclusión sin necesidad de la misma" (artículo 6.1).',
    '<strong>Cada cuánto, como mínimo (artículo 6.4):</strong> "cada año en los puestos de trabajo en los que se sobrepasen los valores superiores de exposición que dan lugar a una acción, o cada tres años cuando se sobrepasen los valores inferiores". Además, a los intervalos que pida la evaluación de riesgos según el Real Decreto 39/1997.',
    '<strong>Quién mide:</strong> personal con la debida cualificación (artículo 6.4).',
    '<strong>Método:</strong> debe permitir determinar LAeq,d, Lpico y LAeq,s; el muestreo debe ser representativo y los instrumentos se "comprueban mediante un calibrador acústico antes y después de cada medición o serie de mediciones" (artículos 6.2 y 6.3). El anexo III fija los tipos de instrumentos; esta guía no describe las normas UNE a las que remite.',
    '<strong>Qué se tiene en cuenta (artículo 6.5):</strong> nivel, tipo y duración de la exposición, incluido el ruido de impulsos; equipos de sustitución menos ruidosos; los valores del artículo 5; la interacción con sustancias ototóxicas y con vibraciones; los efectos indirectos sobre señales de alarma; los datos del fabricante; los trabajadores especialmente sensibles; la exposición fuera del horario bajo responsabilidad del empresario; la información de la vigilancia de la salud; y la disponibilidad de protectores adecuados.',
    '<strong>Conservar los datos:</strong> los datos "se conservarán de manera que permita su consulta posterior" (artículo 6.1), con la documentación del artículo 23 de la Ley 31/1995. El real decreto no fija un número de años.',
    '<strong>Después:</strong> el empresario fija las medidas de los artículos 4, 7, 8 y 9 y las planifica (artículo 6.6).']),
    p('Fuentes: ' + RD + ' (artículo 6 y anexo III) y ' + LPRL + ' (artículo 23).')),
  ('Medidas contra el ruido (artículo 4)', ul([
    'Eliminar el ruido en origen o reducirlo "al nivel más bajo posible", con criterios como los métodos de trabajo, los equipos menos ruidosos, el diseño de los puestos, el mantenimiento de los equipos y la organización del tiempo de trabajo (artículo 4.1).',
    'Si se superan los valores superiores (85 dB(A) o 137 dB(C)), el empresario "establecerá y ejecutará un programa de medidas técnicas y/o de organización" dentro de la planificación preventiva (artículo 4.2).',
    'Los lugares con exposición por encima de los valores superiores se señalizan según el Real Decreto 485/1997 y, cuando sea viable y el riesgo lo justifique, se delimitan y se limita el acceso (artículo 4.3). Véase ' + GSEN + '.',
    'Los locales de descanso bajo responsabilidad del empresario deben tener un ruido compatible con su uso (artículo 4.4).']),
    p('Fuentes: ' + RD + ' (artículo 4).')),
  ('Protectores auditivos y límite de exposición (artículos 7 y 8)', ul([
    '<strong>Desde 80 dB(A):</strong> cuando no haya otros medios, los protectores auditivos se ponen a disposición de los trabajadores (artículo 7.1.a).',
    '<strong>Desde 85 dB(A):</strong> el uso es obligatorio mientras se ejecuta el programa del artículo 4.2 (artículo 7.1.b). Se eligen para suprimir o reducir el riesgo al mínimo.',
    'El empresario fomenta su uso, vela por que se usen cuando sea obligatorio y comprueba la eficacia de las medidas adoptadas (artículo 7.2). Las razones que justifican usarlos "se harán constar en la documentación prevista en el artículo 23" de la Ley 31/1995 (artículo 7.3). Elegir y entregar el EPI: ' + GEPI + '.',
    '<strong>Límite (artículo 8):</strong> la exposición, ya con la atenuación de los protectores, "en ningún caso" debe superar el valor límite. Si se comprueba que lo supera, hay que adoptar medidas inmediatas para bajar de ese valor, determinar las razones, corregir las medidas de prevención e informar a los delegados de prevención.',
    '<strong>Excepción (artículo 12):</strong> solo si la plena utilización de protectores "pueda causar un riesgo mayor" que no usarlos puede incumplirse o cumplirse parcialmente el artículo 7.1.a, el 7.1.b y el 8. Hay que justificarlo, consultarlo antes con los trabajadores, hacerlo constar "de forma fehaciente" en la evaluación y comunicar a la autoridad laboral la parte de la evaluación que lo justifica y el período estimado.']),
    p('Fuentes: ' + RD + ' (artículos 7, 8 y 12).')),
  ('Información, formación y consulta (artículos 9 y 10)', ul([
    'Los trabajadores expuestos a un nivel igual o superior a los valores inferiores (80 dB(A)), o sus representantes, reciben información y formación sobre: la naturaleza del riesgo; las medidas tomadas; los valores límite y de acción; los resultados de las mediciones con su explicación; el uso y mantenimiento correctos de los protectores y su atenuación; cómo reconocer e informar de indicios de lesión auditiva; el derecho a la vigilancia de la salud; y las prácticas de trabajo seguras (artículo 9, letras a a h).',
    'Consulta y participación sobre la evaluación y las medidas, las medidas del artículo 4 y la elección de los protectores (artículo 10).']),
    p('Fuentes: ' + RD + ' (artículos 9 y 10). Formación en prevención en general: ' + GFORM + '.')),
  ('Vigilancia de la salud y audiometrías (artículo 11)', ul([
    '<strong>Es obligatoria cuando hay riesgo:</strong> cuando la evaluación "ponga de manifiesto la existencia de un riesgo para la salud", el empresario "deberá llevar a cabo una vigilancia de la salud de dichos trabajadores, y estos someterse a ésta" (artículo 11.1). No es solo un derecho voluntario del trabajador.',
    '<strong>Quién tiene derecho a los controles de la función auditiva:</strong> quienes superen los valores superiores (85 dB(A)) y quienes superen los inferiores (80 dB(A)) cuando la evaluación y la medición "indiquen que existe riesgo para su salud" (artículo 11.2). Los hace un médico, u otra persona cualificada bajo su responsabilidad.',
    '<strong>Cada cuánto:</strong> "como mínimo, cada tres años" en los puestos con valores superiores y "cada cinco años" con valores inferiores (artículo 11.2), según los protocolos específicos que el texto menciona. Esta guía no da otros intervalos.',
    '<strong>Historia clínico-laboral:</strong> el artículo 11.3 la exige, con el artículo 22 de la Ley 31/1995; el trabajador accede a ella a petición.',
    '<strong>Si aparece una lesión auditiva</strong> diagnosticable que el médico valora que puede deberse al trabajo (artículo 11.4), el empresario debe revisar la evaluación, revisar las medidas (incluso exigir protectores hasta eliminar o reducir el riesgo), tener en cuenta las recomendaciones del médico (incluido asignar otro trabajo sin exposición) y disponer una vigilancia sistemática de los demás trabajadores con exposición similar.',
    '<strong>Datos médicos:</strong> el empresario no recibe los datos clínicos sin consentimiento expreso del trabajador; recibe las conclusiones sobre la aptitud para el puesto y la necesidad de medidas (artículo 22.4 de la Ley 31/1995). La evaluación, los controles periódicos y los controles de salud con sus conclusiones se conservan "a disposición de la autoridad laboral", sin un número de años en el texto, y al cesar la actividad se remiten a la autoridad laboral (artículo 23 de la misma ley).']),
    p('Fuentes: ' + RD + ' (artículo 11) y ' + LPRL + ' (artículos 22 y 23).')),
  ('Qué conviene anotar', p('El real decreto no da un modelo oficial; estas anotaciones salen de sus artículos:'),
    ul(['Por puesto: el nivel LAeq,d y Lpico medidos, o la constancia de que la apreciación profesional acreditada bastó (artículo 6.1); fecha, método e instrumento, y quién midió.',
      'Fecha de la última evaluación y de la próxima, según el tramo: un año o tres años (artículo 6.4).',
      'Calibración del sonómetro antes y después de cada medición o serie (artículo 6.3).',
      'El programa de medidas del artículo 4.2 si se superan 85 dB(A) o 137 dB(C), y la señalización del artículo 4.3.',
      'Entrega de protectores por persona y la razón de su uso (artículo 7.3); comprobación de su eficacia (artículo 7.2).',
      'Información y formación dadas, con fecha (artículo 9).',
      'Por persona: fecha de la última audiometría y de la siguiente, tres o cinco años (artículo 11.2). El resultado clínico lo guarda el servicio sanitario.',
      'Si se supera 87 dB(A): razones, correcciones e información a los delegados (artículo 8).'])),
  ('Convenios y comunidades autónomas', p(
    'El real decreto no reparte competencias entre administraciones: los plazos de los artículos 6.4 y 11.2 son mínimos estatales. Los convenios colectivos pueden añadir exigencias. Consulte su convenio y, si procede, su comunidad autónoma.')),
  ('Sanciones', p('Las infracciones las recoge la ' + LISOS + '. Las relacionadas con esta guía son:'),
    ul(['<strong>Leves (artículo 11):</strong> los incumplimientos de la normativa de prevención sin trascendencia grave (11.4) y las obligaciones formales o documentales no tipificadas como graves o muy graves (11.5).',
      '<strong>Graves (artículo 12):</strong> no llevar a cabo las evaluaciones de riesgos y sus revisiones, ni los controles periódicos, ni las actividades de prevención que exijan sus resultados (12.1.b); no realizar los reconocimientos médicos y pruebas de vigilancia periódica que procedan, o no comunicar su resultado a los trabajadores (12.2); no registrar y archivar los datos de evaluaciones, controles y reconocimientos (12.4); formación e información insuficientes (12.8); superar los límites de exposición a agentes nocivos con riesgo de daños graves sin medidas adecuadas (12.9); incumplir los derechos de información, consulta y participación (12.11); y, con riesgo grave, el incumplimiento del muestreo, la medición y la evaluación de resultados (12.16.e) o de las medidas de protección colectiva o individual (12.16.f).',
      '<strong>Muy graves (artículo 13.6):</strong> superar los límites de exposición con riesgos graves e inminentes sin adoptar medidas adecuadas.']),
    p('Escala del artículo 40.2, con grados mínimo, medio y máximo (se gradúa conforme al artículo 39.3):'),
    SANC, SANC_MG,
    p('La calificación de cada caso la decide la Inspección; estas cifras son el marco de la escala, no el importe de un caso.',
    'Fuentes: ' + LISOS + ' (artículos 11, 12, 13, 39 y 40.2).')),
  ('Errores frecuentes', ol([
    'No medir y no dejar constancia de por qué bastó la apreciación profesional acreditada (artículo 6.1).',
    'Dejar pasar más de un año en puestos con 85 dB(A) o 137 dB(C), o más de tres con 80 dB(A) o 135 dB(C), sin repetir la evaluación (artículo 6.4).',
    'Medir con un instrumento que no se ha comprobado con el calibrador antes y después (artículo 6.3).',
    'Calcular el nivel con los protectores puestos para decidir si se superan 80 o 85 dB(A): para los valores de acción no se tiene en cuenta la atenuación (artículo 5.2).',
    'Entregar protectores y no exigir su uso desde 85 dB(A) mientras dura el programa de medidas (artículo 7.1.b).',
    'No hacer un programa de medidas técnicas y de organización al superar 85 dB(A) o 137 dB(C) (artículo 4.2).',
    'Tratar la audiometría como opcional cuando la evaluación muestra riesgo para la salud (artículo 11.1).',
    'No informar a los delegados de prevención cuando se supera el valor límite (artículo 8).'])),
  fuentes([(RD, '11/03/2006'), (LPRL, '09/04/2026'), (LISOS, '18/11/2026')]),
  ('Normas relacionadas', ul([
    '<strong>Evaluación de riesgos:</strong> ' + GEVAL + '.',
    '<strong>EPI:</strong> ' + GEPI + '.',
    '<strong>Señalización:</strong> ' + GSEN + '.',
    '<strong>Formación e información:</strong> ' + GFORM + '.',
    '<strong>Equipos de trabajo:</strong> ' + GEQ + '.']),
    p('El real decreto está en vigor desde el 31/03/2006 (fecha del apartado Análisis de su publicación original en el BOE).')),
  ('Lista de preguntas para el ruido', p('Estas preguntas sirven para la ficha de cada puesto y de cada persona. En cada pregunta de Sí o No, Sí es la buena respuesta; elija N/A si no aplica.'),
    p('<strong>La evaluación</strong>'),
    ol(['Puesto y nivel LAeq,d y Lpico medidos (o la constancia de que bastó la apreciación profesional acreditada).',
      'Fecha de la medición, método e instrumento, y quién midió.',
      '¿Calibrado el instrumento antes y después de la medición?',
      'Fecha de la próxima evaluación (un año si se superan los valores superiores, tres si solo los inferiores).'], 1),
    p('<strong>Las medidas</strong>'),
    ol(['¿Hay programa de medidas técnicas y de organización si se superan 85 dB(A) o 137 dB(C)?',
      '¿Señalizado el lugar y limitado el acceso cuando es viable?',
      '¿Protectores a disposición desde 80 dB(A) y de uso obligatorio desde 85 dB(A)? Persona y fecha de entrega.',
      '¿Comprobada la eficacia de las medidas?'], 5),
    p('<strong>Información y salud</strong>'),
    ol(['¿Información y formación dadas a los expuestos a 80 dB(A) o más? Fecha.',
      '¿Vigilancia de la salud hecha a quien corresponde? Fecha de la última audiometría y de la siguiente.',
      '¿Informados los delegados de prevención si se superó el valor límite?'], 9)),
  ('Hacerlo desde el móvil con Quickler', p(
    'Lo lento no es la ley, es llevar la cuenta de qué puesto se midió cuándo y a quién le toca la próxima audiometría. Con Quickler responde a las preguntas por WhatsApp o Telegram, con notas de voz, texto o fotos. Quickler coloca cada cosa en su sitio y usted recibe el informe en su formato, en PDF o Word. Vea también ' + il('/es/telegram/', 'WhatsApp o Telegram') + '.',
    'Quickler no mide el ruido, no sustituye a la evaluación de riesgos ni a la vigilancia de la salud: la medición, las medidas y la responsabilidad siguen siendo del empresario. Quickler le ahorra volver a escribir lo que ya dijo y fotografió.')),
 ],
 faq=[
  ('¿Qué niveles de ruido fija el Real Decreto 286/2006?', 'Valor límite de exposición: LAeq,d 87 dB(A) y Lpico 140 dB(C). Valores superiores de acción: 85 dB(A) y 137 dB(C). Valores inferiores de acción: 80 dB(A) y 135 dB(C). Fuente: artículo 5.1.'),
  ('¿Hay que medir siempre el ruido?', 'La evaluación se basa en la medición, salvo que la directa apreciación profesional acreditada permita llegar a una conclusión sin necesidad de ella. Fuente: artículo 6.1.'),
  ('¿Cada cuánto hay que repetir la evaluación?', 'Como mínimo cada año en los puestos que sobrepasen los valores superiores de acción y cada tres años cuando se sobrepasen los inferiores. Fuente: artículo 6.4.'),
  ('¿Cuándo hay que dar protectores auditivos?', 'Cuando no haya otros medios: a disposición de los trabajadores desde 80 dB(A) y de uso obligatorio desde 85 dB(A) mientras se ejecuta el programa de medidas. Fuente: artículo 7.1.'),
  ('¿Se cuentan los protectores para saber si se llega a 80 u 85 dB(A)?', 'No. La atenuación de los protectores se tiene en cuenta con el valor límite de 87 dB(A), no con los valores de acción. Fuente: artículo 5.2.'),
  ('¿Qué pasa si se supera el valor límite de 87 dB(A)?', 'Hay que adoptar medidas inmediatas para bajar de ese valor, determinar las razones, corregir las medidas de prevención e informar a los delegados de prevención. Fuente: artículo 8.'),
  ('¿La audiometría es voluntaria?', 'Cuando la evaluación muestra un riesgo para la salud, el empresario debe llevar a cabo la vigilancia de la salud y los trabajadores deben someterse a ella. Fuente: artículo 11.1.'),
  ('¿Cada cuánto hay que hacer audiometrías?', 'Como mínimo cada tres años en los puestos con valores superiores y cada cinco con valores inferiores. Fuente: artículo 11.2.'),
  ('¿Quién ve los resultados médicos?', 'El empresario no recibe los datos clínicos sin consentimiento expreso del trabajador; recibe las conclusiones sobre la aptitud para el puesto y la necesidad de medidas. Fuente: artículo 22.4 de la Ley 31/1995.'),
  ('¿Cuántos años hay que guardar las mediciones?', 'El real decreto no fija un número de años: los datos se conservan de manera que permita su consulta posterior, con la documentación del artículo 23 de la Ley 31/1995, a disposición de la autoridad laboral. Fuente: artículo 6.1.'),
  ('¿Qué multas hay?', 'Las leves van de 45 a 2.450 euros, las graves de 2.451 a 49.180 euros y las muy graves de 49.181 a 983.736 euros (artículo 40.2 de la LISOS); la calificación de cada caso la decide la Inspección.'),
  ('¿Mi convenio puede exigir más?', 'Los convenios colectivos pueden añadir exigencias. Consulte su convenio y, si procede, su comunidad autónoma.'),
  ('¿Puedo anotar las mediciones y las entregas por WhatsApp o Telegram?', 'Con Quickler responde a las preguntas por WhatsApp o Telegram, con notas de voz, texto o fotos, y recibe el informe en su formato en PDF o Word. No mide el ruido ni sustituye a la evaluación de riesgos.'),
  ('¿Cuánto cuesta Quickler?', PRICE_T),
 ])

# "El problema" and "Cómo lo resuelve Quickler" (17 Dec 2026): see country_guides_es_common.es_panels for the fixed sentences.
from country_guides_es_common import es_panels
GUIDE.update(es_panels(
 ph='Medir cada año en unos puestos y cada tres en otros, y acordarse de las audiometrías',
 pt='La evaluación se repite como mínimo "cada año en los puestos de trabajo en los que se sobrepasen los valores superiores de exposición que dan lugar a una acción, o cada tres años cuando se sobrepasen los valores inferiores" (artículo 6.4), y las audiometrías, como mínimo cada tres o cinco años (artículo 11.2). Con varios puestos y personas, las fechas de la última medición y de la siguiente audiometría se pierden con facilidad.',
 sh='Lleve las mediciones, las entregas de protectores y las fechas de cada puesto',
 s1='Cree el Check por puesto con la lista de esta guía: nivel LAeq,d y Lpico medidos, fecha, método e instrumento, quién midió, calibración antes y después, programa de medidas si se superan 85 dB(A), protectores entregados y fecha de la última audiometría.',
 s2='Envíelo a quien mide o coordina los puestos, repetido en los días que elija, por ejemplo cada año.',
 s3='La persona manda una foto del sonómetro y de su calibración y dice los valores con una nota de voz; para los protectores, dice quién los recibió.',
 s4='El Registro guarda, por puesto, las mediciones con su fecha, el instrumento y la foto, la fecha de la próxima evaluación que la persona indique, y por persona, la entrega de protectores, la información dada y la fecha de la última audiometría.',
 s5='Comparta el Enlace con quien lo pida o descargue el PDF o una hoja de cálculo con todos los puestos.',
 no='No mide el ruido, no sustituye a la evaluación de riesgos ni a la vigilancia de la salud y no habla en nombre de la autoridad laboral.',
))
