# Spanish law guide: accidentes de trabajo, parte, Delt@, plazos y registro (Orden TAS/2926/2002, Orden de 16/12/1987), 17 Dec 2026.
# Reviewed note: areas/website/country-notes/es-accidentes-de-trabajo-notificacion-delta.md, review es-l1-review-batch3.md.
# Sources as on boe.es on 17 Dec 2026: Orden TAS/2926/2002 (consolidated, 21/11/2002), Orden 16/12/1987 (original text), Resolucion 26/11/2002,
# Ley 31/1995 (09/04/2026), LISOS (18/11/2026).
# Conditions: the deadlines are in the 1987 Order, not the 2002 one; Delt@ is named, never linked (URL unconfirmed); no certificates or technical
# requirements; "grave" and "muy grave" are not defined by the text; enfermedades profesionales are out of scope; the entidad's own deadlines
# are not put on the employer.
from country_guides_es_common import base, gl, il, boe, PRICE_T, ol, ul, p, a, table, SANC, B2

O02 = boe('BOE-A-2002-22650', 'Orden TAS/2926/2002')
O87 = boe('BOE-A-1987-28546', 'Orden de 16 de diciembre de 1987')
RES = boe('BOE-A-2002-24713', 'Resolución de 26 de noviembre de 2002')
LPRL = boe('BOE-A-1995-24292', 'Ley 31/1995, de Prevención de Riesgos Laborales')
LISOS = boe('BOE-A-2000-15060', 'Ley sobre Infracciones y Sanciones en el Orden Social (Real Decreto Legislativo 5/2000)')
GEVAL = gl('evaluacion-de-riesgos-laborales-prl', 'nuestra guía de evaluación de riesgos laborales')
GOBR = gl('obras-de-construccion-libro-de-incidencias-rd-1627', 'nuestra guía de obras de construcción')
GLUG = gl('lugares-de-trabajo-rd-486-orden-limpieza-botiquin', 'nuestra guía de lugares de trabajo')
GCOO = gl('coordinacion-de-actividades-empresariales', 'nuestra guía de coordinación de actividades empresariales')

PLAZOS = table(['Qué', 'Plazo', 'Artículo (Orden de 1987)'], [
 ['Parte de accidente (accidentes o recaídas con baja médica)', '"en el plazo máximo de cinco días hábiles, contados desde la fecha en que se produjo el accidente o desde la fecha de la baja médica"', '3.a'],
 ['Relación de accidentes sin baja médica', 'mensual: "en los cinco primeros días hábiles del mes siguiente al que se refieren los datos"', '3.b'],
 ['Comunicación urgente (fallecimiento, graves, muy graves o más de cuatro trabajadores afectados)', '"en el plazo máximo de veinticuatro horas"', '6'],
 ['Parte devuelto con errores por la entidad', 'la empresa lo reenvía "en el plazo máximo de cinco días hábiles"', '4'],
])

GUIDE = base('accidentes-de-trabajo-parte-delta-orden-tas-2926-2002', **B2,
 eyebrow='Guía · Accidentes de trabajo',
 title='Accidentes de trabajo: parte, Delt@, plazos y registro | Quickler',
 desc='Qué parte de accidente hay que presentar, en qué plazo, cuándo hay que avisar a la autoridad laboral en 24 horas y qué dicen la Orden de 1987 y la Orden TAS/2926/2002 sobre el sistema Delt@. Con sanciones de la LISOS y preguntas frecuentes.',
 h1='Accidentes de trabajo: qué parte se presenta, en qué plazo y cuándo hay que avisar en 24 horas.',
 lede='La notificación de un accidente de trabajo se apoya en tres textos: la Orden de 16 de diciembre de 1987, que fija los plazos y quién hace qué; la Orden TAS/2926/2002, que establece los modelos actuales y la transmisión electrónica por el sistema Delt@; y el artículo 23 de la Ley 31/1995, que obliga al empresario a conservar la relación de accidentes y a notificar los daños para la salud a la autoridad laboral. Importante: los plazos no están en la Orden de 2002, sino en la de 1987, que la de 2002 mantiene. Esta guía recoge, con el artículo en cada caso, los tres modelos, los plazos, la comunicación urgente en 24 horas y las sanciones de la LISOS. Algunos trámites dependen de cada comunidad autónoma: consulte en su comunidad autónoma. Esto es una guía práctica, no asesoramiento jurídico.',
 take=['Hay parte cuando el accidente o la recaída conlleva la ausencia del lugar de trabajo de, al menos, un día, previa baja médica; el día del accidente no cuenta (Orden de 1987, artículo 3.a).',
  'El parte se presenta en un máximo de cinco días hábiles desde el accidente o desde la baja médica (artículo 3.a). Los accidentes sin baja se relacionan cada mes, en los cinco primeros días hábiles del mes siguiente (artículo 3.b).',
  'Si el accidente causa un fallecimiento, es grave o muy grave, o afecta a más de cuatro trabajadores en un centro de trabajo, hay que comunicarlo además a la autoridad laboral en un máximo de 24 horas (artículo 6).',
  'Entregue una copia del parte al trabajador accidentado o a su representante y conserve su ejemplar como justificante (artículo 2.1).',
  'La notificación se hace por medios electrónicos con el sistema Delt@ (Orden TAS/2926/2002, disposición adicional primera).',
  'Anote cada accidente con Quickler por WhatsApp o Telegram; la notificación y la responsabilidad siguen siendo del empresario.'],
 panels=[
  ('Qué exige la norma', ul([
    'Hay tres modelos oficiales: el Parte de accidente de trabajo, la Relación de accidentes de trabajo ocurridos sin baja médica y la Relación de altas o fallecimientos de accidentados (Orden TAS/2926/2002, artículo 1; Orden de 1987, artículo 1.1). La Relación de altas o fallecimientos la hace la entidad gestora o colaboradora, no la empresa (Orden de 1987, artículos 2.3 y 3.c).',
    'El empresario cumplimenta el parte, conserva su ejemplar como justificante, entrega la copia al trabajador accidentado o a su representante y envía el resto a la entidad gestora o colaboradora (Orden de 1987, artículo 2.1). Los autónomos de los regímenes que cubren el accidente de trabajo hacen lo mismo respecto de sus propios accidentes (artículo 2.2).',
    'Desde el 1 de enero de 2003 se puede notificar por medios electrónicos con el Sistema de Declaración Electrónica de Accidentes de Trabajo, Delt@ (Orden TAS/2926/2002, artículo 3.1 y disposición final segunda). Transcurrido un año desde esa fecha, la cumplimentación y transmisión "sólo podrá efectuarse por medios electrónicos" (disposición adicional primera).',
    'Con Delt@, el sistema emite un acuse de recibo (Resolución de 26 de noviembre de 2002, apartado tercero). La fecha de recepción que registra Delt@ vale a efectos de los plazos de la Orden de 1987 (apartado quinto) y cada documento recibe un número secuencial, la "Referencia Delt@" (apartado quinto).',
    'Esta guía no detalla cómo darse de alta en Delt@ ni los requisitos técnicos de acceso: siga las instrucciones oficiales del propio sistema.',
    'La Orden de 1987 solo se aplica a los accidentes de trabajo, no a las enfermedades profesionales (artículo 8), que esta guía no trata.']),
    p('Fuentes: ' + O02 + ' (artículos 1 y 3, disposiciones adicional primera y final segunda), ' + O87 + ' (artículos 1, 2, 3 y 8) y ' + RES + '.')),
  ('Plazos', p('Los plazos son los de la Orden de 1987, que la Orden de 2002 mantiene y a la que remite:'),
    PLAZOS,
    p('<strong>Cuándo hay parte.</strong> Según el artículo 3.a, en los "accidentes de trabajo o recaídas que conlleven la ausencia del accidentado del lugar de trabajo de, al menos, un día (salvedad hecha del día en que ocurrió el accidente), previa baja médica". El artículo 23.1.e de la Ley 31/1995 habla de una incapacidad laboral "superior a un día de trabajo". Esta guía cita cada texto con sus palabras y no los concilia por su cuenta.',
    '<strong>Plazos de la administración.</strong> Los plazos de la entidad gestora para presentar los ejemplares ante la autoridad laboral son de la administración, no del empresario, y esta guía no los pone como obligación de la empresa.',
    'Fuentes: ' + O87 + ' (artículos 3, 4 y 6) y ' + LPRL + ' (artículo 23.1.e).')),
  ('Comunicación urgente en 24 horas', p(
    'El artículo 6 de la Orden de 1987 se aplica a los accidentes "ocurridos en el Centro de trabajo o por desplazamiento en jornada de trabajo que provoquen el fallecimiento del trabajador, que sean considerados como graves o muy graves o que el accidente ocurrido en un Centro de trabajo afecte a más de cuatro trabajadores, pertenezcan o no en su totalidad a la plantilla de la Empresa".'),
    ul(['Se comunica a la autoridad laboral de la provincia donde ocurrió el accidente, en un máximo de 24 horas, "además de cumplimentar el correspondiente modelo", por telegrama u otro medio de comunicación análogo.',
      'Contenido mínimo: razón social, domicilio y teléfono de la empresa, nombre del accidentado, dirección completa del lugar del accidente y breve descripción.',
      'Si el centro de trabajo es un buque o un avión, la comunicación va a la autoridad laboral en el primer puerto o aeropuerto en el que atraque el buque o aterrice el avión.',
      'Es "más de cuatro trabajadores", no "cuatro o más".',
      'La Orden de 2002 permite usar la transmisión electrónica para esta comunicación (artículo 3.3, último párrafo), y la Resolución de 2002 (apartado tercero) dice que puede presentarse en el formulario de Delt@ por cualquier usuario, aunque no esté registrado previamente.',
      'El artículo 6 no define "grave" ni "muy grave".']),
    p('Fuentes: ' + O87 + ' (artículo 6), ' + O02 + ' (artículo 3.3) y ' + RES + ' (apartado tercero).')),
  ('Documentación y notificación según la Ley 31/1995', ul([
    'El artículo 23.1 obliga al empresario a elaborar y conservar a disposición de la autoridad laboral, entre otros documentos, la relación de accidentes de trabajo y enfermedades profesionales que hayan causado al trabajador una incapacidad laboral superior a un día de trabajo (letra e). En esos casos, el empresario realiza además la notificación del apartado 3.',
    'El artículo 23.3 dice que el empresario "estará obligado a notificar por escrito a la autoridad laboral los daños para la salud de los trabajadores a su servicio que se hubieran producido con motivo del desarrollo de su trabajo, conforme al procedimiento que se determine reglamentariamente".',
    'Cuando se produce un daño para la salud o hay indicios de que las medidas de prevención son insuficientes, el empresario debe llevar a cabo una investigación "a fin de detectar las causas de estos hechos" (artículo 16.3). El texto no fija forma ni plazo de la investigación.']),
    p('Fuentes: ' + LPRL + ' (artículos 16.3 y 23). Evaluación y planificación: ' + GEVAL + '.')),
  ('Qué se registra', p('Los modelos oficiales son los únicos que impone el texto; no hay un modelo de registro interno obligatorio. Llevar este registro propio es una práctica útil para tener a mano los datos de cada parte:'),
    ul(['Fecha y hora del accidente, lugar, tarea, persona accidentada, testigos y descripción breve.',
      'Si hubo baja médica y su fecha; si no, la anotación para la relación mensual sin baja.',
      'Si procede la comunicación de 24 horas: fecha y hora de envío y a quién.',
      'Fecha de presentación del parte y número de Referencia Delt@.',
      'Copia del parte entregada al trabajador (Orden de 1987, artículo 2.1).',
      'Investigación de las causas (Ley 31/1995, artículo 16.3) y medidas adoptadas.']),
    p('Fuentes: ' + O87 + ', ' + O02 + ' y ' + LPRL + '.')),
  ('Comunidades autónomas', p(
    'La autoridad laboral que recibe la comunicación urgente y los partes es la de la provincia o comunidad donde ocurrió el accidente (Orden de 1987, artículo 6). La Orden de 2002 sustituye en su artículo 4 los Gabinetes Técnicos Provinciales del INSHT por los órganos técnicos competentes de las comunidades autónomas. Algunos trámites de notificación, sistemas propios y direcciones de la autoridad laboral dependen de cada comunidad autónoma: consulte en su comunidad autónoma.')),
  ('Sanciones', p(
    'Las infracciones las recoge la ' + LISOS + '. Las relacionadas con esta guía son:'),
    ul(['<strong>Leve (artículo 11.2):</strong> no dar cuenta "en tiempo y forma" a la autoridad laboral de los accidentes y enfermedades cuando tengan la calificación de leves.',
      '<strong>Grave (artículo 12.3):</strong> no dar cuenta "en tiempo y forma" de los accidentes de trabajo cuando sean graves, muy graves o mortales, o no llevar a cabo una investigación en caso de daños para la salud o indicios de que las medidas son insuficientes.',
      '<strong>Grave (artículo 12.4):</strong> no registrar y archivar los datos obtenidos en las evaluaciones, controles, reconocimientos, investigaciones o informes de los artículos 16, 22 y 23 de la Ley 31/1995.']),
    p('Escala del artículo 40.2, con grados mínimo, medio y máximo (se gradúa conforme al artículo 39.3):'),
    SANC,
    p('La calificación de cada caso la decide la Inspección; estas cifras son el marco de la escala, no el importe de un caso.',
    'Fuentes: ' + LISOS + ' (artículos 11.2, 12.3, 12.4, 39 y 40.2).')),
  ('Errores frecuentes', ol([
    'Buscar los plazos en la Orden TAS/2926/2002: están en la Orden de 1987 (artículo 3).',
    'Contar el día del accidente como día de ausencia: la salvedad del artículo 3.a lo excluye.',
    'Dejar pasar los cinco días hábiles del parte (artículo 3.a) o los cinco primeros días hábiles del mes de la relación sin baja (artículo 3.b).',
    'Olvidar la comunicación de 24 horas en un accidente mortal, grave, muy grave o que afecte a más de cuatro trabajadores, además del parte (artículo 6).',
    'No entregar copia del parte al trabajador o a su representante (artículo 2.1).',
    'No reenviar en cinco días hábiles el parte devuelto con errores (artículo 4).',
    'No investigar las causas cuando hay un daño para la salud (Ley 31/1995, artículo 16.3).'])),
  ('Texto legal consultado y fecha de actualización',
    p('Esta guía se basa en los textos del BOE, leídos el 17 de diciembre de 2026. Donde el BOE muestra una fecha de última actualización, se indica; compruebe en el BOE si el texto ha cambiado desde entonces.'),
    ul([O02 + ': texto consolidado, última actualización publicada en el BOE el 21/11/2002.',
      O87 + ': publicada el 29/12/1987, en vigor desde el 01/01/1988; el BOE no muestra una fecha de última actualización.',
      RES + ': publicada en el BOE el 19/12/2002, en vigor desde el 01/01/2003.',
      LPRL + ': texto consolidado, última actualización publicada en el BOE el 09/04/2026.',
      LISOS + ': texto consolidado, última actualización publicada en el BOE el 18/11/2026.'])),
  ('Normas relacionadas', ul([
    '<strong>Evaluación de riesgos:</strong> ' + GEVAL + '.',
    '<strong>Lugares de trabajo:</strong> ' + GLUG + '.',
    '<strong>Obras de construcción:</strong> ' + GOBR + '.',
    '<strong>Coordinación de actividades:</strong> ' + GCOO + '.'])),
  ('Lista de preguntas para cada accidente', p('Estas preguntas sirven para dejar anotado cada accidente. En cada pregunta de Sí o No, Sí es la buena respuesta; elija N/A si no aplica.'),
    p('<strong>El accidente</strong>'),
    ol(['Fecha, hora, lugar y tarea.', 'Persona accidentada y testigos.', 'Descripción breve de lo ocurrido.'], 1),
    p('<strong>Baja y plazos</strong>'),
    ol(['¿Hubo baja médica? Fecha de la baja.',
      '¿Parte presentado en los cinco días hábiles?',
      'Número de Referencia Delt@ y fecha de presentación.',
      '¿Copia entregada al trabajador o a su representante?',
      'Sin baja: anotado para la relación del mes.'], 4),
    p('<strong>Comunicación urgente</strong>'),
    ol(['¿Fue un fallecimiento, un accidente grave o muy grave, o afectó a más de cuatro trabajadores?',
      '¿Comunicado a la autoridad laboral en 24 horas? Fecha, hora y a quién.'], 9),
    p('<strong>Después</strong>'),
    ol(['Investigación de las causas hecha.', 'Medidas adoptadas.'], 11)),
  ('Hacerlo desde el móvil con Quickler', p(
    'Lo lento no es la ley, es recordar qué hacer y no perder ningún dato. Con Quickler responde a las preguntas del accidente por WhatsApp o Telegram, con notas de voz, texto o fotos. Quickler coloca cada cosa en su sitio y usted recibe el informe en su formato, en PDF o Word. Vea también ' + il('/es/telegram/', 'WhatsApp o Telegram') + '.',
    'Quickler no presenta el parte ni sustituye a Delt@: la notificación a la autoridad laboral y la responsabilidad siguen siendo del empresario. Quickler le ahorra volver a escribir lo que ya dijo y fotografió.')),
 ],
 faq=[
  ('¿Dónde están los plazos del parte de accidente?', 'En la Orden de 16 de diciembre de 1987 (artículo 3), no en la Orden TAS/2926/2002, que mantiene esa orden y establece los modelos actuales y la transmisión electrónica.'),
  ('¿En qué plazo se presenta el parte?', 'En un máximo de cinco días hábiles desde la fecha del accidente o desde la fecha de la baja médica. Fuente: Orden de 1987, artículo 3.a.'),
  ('¿Cuándo hay parte de accidente?', 'En los accidentes o recaídas que conlleven la ausencia del lugar de trabajo de, al menos, un día, previa baja médica, sin contar el día en que ocurrió el accidente. Fuente: Orden de 1987, artículo 3.a.'),
  ('¿Y los accidentes sin baja médica?', 'Se notifican en una relación mensual, en los cinco primeros días hábiles del mes siguiente al que se refieren los datos. Fuente: Orden de 1987, artículo 3.b.'),
  ('¿Cuándo hay que avisar en 24 horas?', 'Cuando el accidente, ocurrido en el centro de trabajo o por desplazamiento en jornada de trabajo, provoca el fallecimiento del trabajador o es grave o muy grave, o cuando el ocurrido en un centro de trabajo afecta a más de cuatro trabajadores. Se comunica a la autoridad laboral, además de cumplimentar el modelo. Fuente: Orden de 1987, artículo 6.'),
  ('¿Qué datos tiene que llevar la comunicación de 24 horas?', 'Razón social, domicilio y teléfono de la empresa, nombre del accidentado, dirección completa del lugar del accidente y breve descripción. Fuente: Orden de 1987, artículo 6.'),
  ('¿Se puede presentar el parte en papel?', 'La Orden TAS/2926/2002 dice que, transcurrido un año desde su entrada en vigor el 1 de enero de 2003, la cumplimentación y transmisión del parte solo puede efectuarse por medios electrónicos. Fuente: disposición adicional primera.'),
  ('¿Qué es Delt@?', 'El Sistema de Declaración Electrónica de Accidentes de Trabajo, que establece la Orden TAS/2926/2002 (artículo 3.1) y regula la Resolución de 26 de noviembre de 2002. Emite un acuse de recibo y asigna a cada documento una Referencia Delt@.'),
  ('¿A quién se entrega copia del parte?', 'Al trabajador accidentado o a su representante; el empresario conserva su ejemplar como justificante. Fuente: Orden de 1987, artículo 2.1.'),
  ('¿Qué pasa si no se notifica a tiempo?', 'No dar cuenta en tiempo y forma a la autoridad laboral de los accidentes es infracción leve si son leves (artículo 11.2 de la LISOS) y grave si son graves, muy graves o mortales (artículo 12.3). La calificación de cada caso la decide la Inspección.'),
  ('¿Hay que investigar el accidente?', 'Sí: cuando se produce un daño para la salud o hay indicios de que las medidas son insuficientes, el empresario debe investigar para detectar las causas. El texto no fija forma ni plazo. Fuente: Ley 31/1995, artículo 16.3.'),
  ('¿Esta guía sirve para enfermedades profesionales?', 'No. La Orden de 1987 solo se aplica a los accidentes de trabajo (artículo 8) y esta guía no trata las enfermedades profesionales.'),
  ('¿Depende de mi comunidad autónoma?', 'Algunos trámites de notificación, sistemas propios y direcciones de la autoridad laboral dependen de cada comunidad autónoma: consulte en su comunidad autónoma.'),
  ('¿Puedo llevar el registro de accidentes por WhatsApp o Telegram?', 'Con Quickler responde a las preguntas del accidente por WhatsApp o Telegram, con notas de voz, texto o fotos, y recibe el informe en su formato en PDF o Word. No presenta el parte ni sustituye a Delt@.'),
  ('¿Cuánto cuesta Quickler?', PRICE_T),
 ])

# "El problema" and "Cómo lo resuelve Quickler" (17 Dec 2026): see country_guides_es_common.es_panels for the fixed sentences.
from country_guides_es_common import es_panels
GUIDE.update(es_panels(
 ph='Cinco días hábiles y los datos repartidos entre varias personas',
 pt='El parte se presenta "en un máximo de cinco días hábiles desde el accidente o desde la baja médica" (Orden de 1987, artículo 3.a), y los accidentes sin baja se relacionan "en los cinco primeros días hábiles del mes siguiente" (artículo 3.b). Si hay fallecimiento o accidente grave, hay además una comunicación en un máximo de 24 horas. Cuando llega el momento de rellenar Delt@, la hora, los testigos y las fotos suelen estar repartidos entre varias personas.',
 sh='Deje cada accidente anotado el mismo día, con los datos que pide el parte',
 s1='Cree un Check de accidente con las preguntas de la lista de esta guía: fecha y hora, lugar, tarea, persona accidentada, testigos, descripción breve, si hubo baja médica y su fecha, y si procede la comunicación de 24 horas.',
 s2='En cuanto ocurre un accidente, envíe el Check ahora a quien estaba allí o a su responsable. Para la relación mensual sin baja, repita otro Check en los días que elija.',
 s3='La persona cuenta lo ocurrido con una nota de voz y manda fotos del lugar. Quienes fueron testigos pueden añadir su parte en el mismo Registro.',
 s4='El Registro guarda cada accidente con sus fotos, quién lo envió y cuándo, la fecha de la baja, la hora de envío y el destinatario de la comunicación de 24 horas si la hubo, y el número de Referencia Delt@ que la persona anote.',
 s5='Descargue el PDF o el Word para tener a mano los datos al rellenar Delt@, o comparta el Enlace con quien tramita el parte. Una hoja de cálculo o un CSV sirve para el listado de cada mes.',
 no='No presenta el parte, no sustituye a Delt@, no decide si el accidente exige la comunicación de 24 horas y no habla en nombre de la autoridad laboral.',
))
