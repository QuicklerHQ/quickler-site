# Spanish law guide: obras de construccion, plan de seguridad, libro de incidencias y libro de subcontratacion (17 Dec 2026).
# Reviewed note: areas/website/country-notes/es-obras-seguridad-libro-incidencias.md, review es-l1-review-batch2.md.
# Sources as on boe.es on 17 Dec 2026: RD 1627/1997 (consolidated 23/03/2010), Ley 32/2006 (30/12/2021), RD 1109/2007 (23/03/2010),
# RDLeg 5/2000 LISOS (18/11/2026). Nothing under "No confirmado" in the note is stated as fact. The peseta figure is given as the text gives it.
from country_guides_es_common import base, gl, il, boe, PRICE_T, ol, ul, p, a, table, fuentes, B2

RD = boe('BOE-A-1997-22614', 'Real Decreto 1627/1997')
L32 = boe('BOE-A-2006-18205', 'Ley 32/2006')
RD1109 = boe('BOE-A-2007-15766', 'Real Decreto 1109/2007')
LISOS = boe('BOE-A-2000-15060', 'Ley sobre Infracciones y Sanciones en el Orden Social (Real Decreto Legislativo 5/2000)')
GEVAL = gl('evaluacion-de-riesgos-laborales-prl', 'nuestra guía de evaluación de riesgos laborales')
GCOORD = gl('coordinacion-de-actividades-empresariales', 'nuestra guía de coordinación de actividades empresariales')
GEQ = gl('equipos-de-trabajo-comprobaciones-rd-1215', 'nuestra guía de equipos de trabajo')
GFORM = gl('formacion-e-informacion-prl-trabajadores', 'nuestra guía de formación e información de los trabajadores')
GLUG = gl('lugares-de-trabajo-rd-486-orden-limpieza-botiquin', 'nuestra guía de lugares de trabajo')
GELEC = gl('inspeccion-instalacion-electrica-baja-tension', 'nuestra guía de instalaciones eléctricas de baja tensión')

SANC = table(['Grado', 'Leves', 'Graves', 'Muy graves'], [
 ['Mínimo', '45 a 485 euros', '2.451 a 9.830 euros', '49.181 a 196.745 euros'],
 ['Medio', '486 a 975 euros', '9.831 a 24.585 euros', '196.746 a 491.865 euros'],
 ['Máximo', '976 a 2.450 euros', '24.586 a 49.180 euros', '491.866 a 983.736 euros'],
])

GUIDE = base('obras-de-construccion-libro-de-incidencias-rd-1627', **B2,
 eyebrow='Guía · Obras de construcción',
 title='Obras de construcción: plan de seguridad, libro de incidencias y libro de subcontratación | Quickler',
 desc='Qué papeles exige la ley en una obra: estudio y plan de seguridad y salud, libro de incidencias, libro de subcontratación, quién los lleva y qué sanciones prevé la LISOS. Según el Real Decreto 1627/1997, la Ley 32/2006 y el Real Decreto 1109/2007.',
 h1='Obras de construcción: qué papeles debe haber en la obra, quién los lleva y qué se juega si faltan.',
 lede='En una obra de construcción, pública o privada, la ley pide un estudio de seguridad y salud antes de empezar, un plan de seguridad y salud de cada contratista aprobado antes del inicio, un libro de incidencias en cada centro de trabajo y un libro de subcontratación en poder de cada contratista. Esta guía recoge, con el artículo en cada caso, lo que dicen el Real Decreto 1627/1997, la Ley 32/2006 y el Real Decreto 1109/2007, quién conserva cada libro, qué se anota, en qué casos hay que avisar a la Inspección de Trabajo y qué sanciones prevé la Ley sobre Infracciones y Sanciones en el Orden Social. Con una lista de preguntas para la visita de obra. Esto es una guía práctica, no asesoramiento jurídico.',
 take=['Compruebe si lo que va a hacer es una obra de construcción: la lista del anexo I del Real Decreto 1627/1997 incluye excavación, construcción, reparación, derribo, mantenimiento y conservación, con los trabajos de pintura y limpieza (artículo 2.1.a).',
  'Si intervienen varias empresas, o una empresa y autónomos, o varios autónomos, el promotor designa un coordinador de seguridad y salud en ejecución antes del inicio de los trabajos o en cuanto se constate esa circunstancia (artículo 3.2).',
  'Antes de la obra, estudio de seguridad y salud o estudio básico (artículos 4 a 6); cada contratista elabora su plan de seguridad y salud y el coordinador lo aprueba antes del inicio (artículo 7).',
  'Tenga el libro de incidencias en la obra, con hojas por duplicado (artículo 13), y cada contratista, su libro de subcontratación, que debe permanecer en todo momento en la obra (artículo 8.1 de la Ley 32/2006).',
  'Cada subcontratación se anota por orden cronológico y antes de que empiece, y no se pasa del nivel que permite la ley sin la aprobación previa anotada (Ley 32/2006, artículo 5.3; Real Decreto 1109/2007, artículo 15.2).',
  'Anote las visitas de obra con Quickler por WhatsApp o Telegram; los libros oficiales y la responsabilidad siguen siendo de quien la ley señala.'],
 panels=[
  ('Qué exige la norma', ul([
    'Obra de construcción es cualquier obra, pública o privada, de construcción o ingeniería civil, con la lista no exhaustiva del anexo I: excavación, movimiento de tierras, construcción, montaje de prefabricados, instalaciones, transformación, rehabilitación, reparación, desmantelamiento, derribo, mantenimiento, conservación (incluidos trabajos de pintura y limpieza) y saneamiento (artículo 2.1.a y anexo I del Real Decreto 1627/1997). No se aplica a las industrias extractivas (artículo 1.2).',
    'Cuando intervienen varias empresas, o una empresa y autónomos, o varios autónomos, el promotor designa un coordinador de seguridad y salud durante la ejecución de la obra, antes del inicio de los trabajos o en cuanto se constate esa circunstancia (artículo 3.2). La designación de coordinadores no libera al promotor de sus responsabilidades (artículo 3.4).',
    'Antes de la obra hay un estudio de seguridad y salud o un estudio básico (artículos 4 a 6). Cada contratista elabora un plan de seguridad y salud que desarrolla ese estudio, y el coordinador lo aprueba antes del inicio de la obra (artículo 7.1 y 7.2).',
    'En cada centro de trabajo existe un libro de incidencias, de hojas por duplicado, que siempre está en la obra (artículo 13.1 y 13.3). Cada contratista tiene además un libro de subcontratación, que permanece en todo momento en la obra (artículo 8.1 de la Ley 32/2006).',
    'El plan de seguridad está en la obra a disposición permanente de la dirección facultativa, de quienes intervienen en la obra y de los representantes de los trabajadores (artículo 7.4 y 7.5), y de la Inspección de Trabajo y de los técnicos de los órganos especializados de las administraciones (artículo 19.2).',
    'La comunicación de apertura del centro de trabajo es previa al comienzo de los trabajos y la presentan los contratistas; incluye el plan de seguridad (artículo 19.1). El aviso previo del antiguo artículo 18 está derogado, según el propio texto consolidado (Real Decreto 337/2010). Para el modelo y el plazo de la comunicación, consulte en su comunidad autónoma.']),
    p('Fuentes: ' + RD + ' (artículos 1 a 3, 7, 13 y 19, y anexo I) y ' + L32 + ' (artículo 8).')),
  ('Quién es quién y quién está obligado', p(
    'El artículo 2 define al promotor, al proyectista, a los coordinadores en fase de proyecto y en fase de ejecución, a la dirección facultativa, al contratista, al subcontratista y al trabajador autónomo (artículo 2.1.c a 2.1.j). El contratista y el subcontratista tienen la consideración de empresario a efectos de prevención (artículo 2.2).',
    'Si el promotor contrata directamente a autónomos, es contratista respecto de ellos, salvo en la reforma de la vivienda por un cabeza de familia (artículo 2.3). Un autónomo que emplee trabajadores por cuenta ajena es contratista o subcontratista (artículo 2.1.j, último párrafo).',
    'Para la coordinación entre las empresas que concurren en la obra, el artículo 9.d del Real Decreto 1627/1997 remite al artículo 24 de la Ley 31/1995; véase ' + GCOORD + '.',
    'Fuentes: ' + RD + ' (artículos 2, 3 y 9).')),
  ('Estudio de seguridad y salud o estudio básico', p(
    'El estudio de seguridad y salud es obligatorio si se da alguno de estos supuestos (artículo 4.1):'),
    ul(['que el presupuesto de ejecución por contrata sea igual o superior a 75 millones de pesetas, como dice el texto;',
      'que la duración estimada sea superior a 30 días laborables, empleándose en algún momento a más de 20 trabajadores simultáneamente;',
      'que el volumen de mano de obra estimada, entendiendo por tal la suma de los días de trabajo del total de los trabajadores en la obra, sea superior a 500;',
      'que sean obras de túneles, galerías, conducciones subterráneas y presas.']),
    p('El artículo da la cifra en pesetas y esta guía la reproduce tal cual, sin convertirla a euros. En los demás proyectos hay que hacer un estudio básico (artículo 4.2).',
    'El estudio completo contiene como mínimo memoria, pliego de condiciones, planos, mediciones y presupuesto (artículo 5.2). El estudio básico identifica los riesgos evitables y los no evitables con sus medidas, y las medidas específicas para los trabajos del anexo II (artículo 6.2). Los estudios son requisito para el visado del proyecto y para la licencia municipal (artículo 17.1).',
    'Fuentes: ' + RD + ' (artículos 4 a 6 y 17).')),
  ('Plan de seguridad y salud', ul([
    'Lo elabora cada contratista a partir del estudio, en función de su propio sistema de ejecución de la obra (artículo 7.1). Es el instrumento básico de identificación y evaluación de riesgos y de planificación de la actividad preventiva en la obra (artículo 7.3).',
    'Lo aprueba, antes del inicio de la obra, el coordinador de seguridad y salud; si no hay coordinador, la dirección facultativa; y en las obras de las administraciones públicas, la administración que adjudica, con informe del coordinador (artículo 7.2).',
    'Puede modificarse durante la obra, siempre con aprobación expresa en los mismos términos (artículo 7.4). Quienes intervienen en la obra y los representantes de los trabajadores pueden presentar por escrito y de forma razonada sugerencias y alternativas (artículo 7.4).',
    'El contratista entrega copia del plan y de sus modificaciones a los representantes de los trabajadores del centro de trabajo (artículo 16.3).']),
    p('Fuentes: ' + RD + ' (artículos 7 y 16).')),
  ('Libro de incidencias', ul([
    'Sirve para el control y seguimiento del plan de seguridad y salud (artículo 13.1). Lo facilita el colegio profesional del técnico que aprobó el plan, o la oficina de supervisión de proyectos en las obras públicas (artículo 13.2).',
    'Está en poder del coordinador de seguridad y salud en ejecución o, si no hay coordinador, de la dirección facultativa. Tienen acceso a él y pueden hacer anotaciones la dirección facultativa, los contratistas, los subcontratistas, los autónomos, los responsables de prevención de las empresas, los representantes de los trabajadores y los técnicos de los órganos especializados en seguridad y salud de las administraciones públicas (artículo 13.3).',
    'Tras cada anotación, el coordinador (o la dirección facultativa) la notifica al contratista afectado y a los representantes de sus trabajadores (artículo 13.4).',
    'Si la anotación se refiere al incumplimiento de advertencias u observaciones previas anotadas en el libro, o a una paralización de los tajos o de la obra (artículo 14), se envía una copia a la Inspección de Trabajo y Seguridad Social "en el plazo de veinticuatro horas" (artículo 13.4). Debe especificarse si se trata de una reiteración de una advertencia u observación anterior o de una nueva (artículo 13.4).',
    'Ante un incumplimiento, el coordinador o un miembro de la dirección facultativa advierte al contratista y deja constancia en el libro de incidencias; en caso de riesgo grave e inminente para la seguridad y la salud de los trabajadores puede paralizar los tajos o la obra (artículo 14.1). Quien paraliza informa a la Inspección, a los contratistas y subcontratistas afectados y a los representantes de los trabajadores (artículo 14.2).']),
    p('Fuentes: ' + RD + ' (artículos 13 y 14).')),
  ('Libro de subcontratación', p(
    '<strong>Qué es y dónde está.</strong> Cada contratista dispone del libro en toda obra, y debe permanecer en todo momento en ella (artículo 8.1 de la Ley 32/2006). Tienen acceso el promotor, la dirección facultativa, el coordinador de seguridad y salud, las empresas y autónomos que intervienen en la obra, los técnicos y delegados de prevención, la autoridad laboral y los representantes de los trabajadores (artículo 8.1).',
    '<strong>Qué se anota.</strong> Por orden cronológico desde el comienzo de los trabajos: cada subcontratación con subcontratistas y autónomos, su nivel y la empresa comitente; el objeto del contrato; la persona que ejerce las facultades de organización y dirección de cada subcontratista y, en su caso, los representantes legales de sus trabajadores; las fechas de entrega de la parte del plan de seguridad que afecte a cada subcontratista y autónomo; las instrucciones del coordinador; y las anotaciones de la dirección facultativa sobre cada subcontratación excepcional (artículo 8.1).',
    '<strong>Cómo se obtiene y se lleva (Real Decreto 1109/2007).</strong> El contratista debe obtener un Libro de Subcontratación habilitado, conforme al modelo del anexo III, antes de subcontratar con un subcontratista o autónomo parte de la obra que tenga contratada (artículo 13). Lo habilita la autoridad laboral del territorio donde se ejecute la obra, que verifica que reúne los requisitos del real decreto (artículo 14.1); en su comunidad autónoma le dirán cómo se tramita. Para un segundo libro en la misma obra hay que presentar el anterior para justificar que se han agotado sus hojas o que se ha deteriorado; si se pierde o destruye, se justifica con una declaración escrita del empresario y se reproducen las anotaciones en el nuevo (artículo 14.2).',
    'Debe llevarse en orden y al día. Se anotan por orden cronológico, desde el comienzo de los trabajos y antes de su inicio, todas las subcontrataciones con los datos del anexo III y del artículo 8.1 de la Ley 32/2006 (artículo 15.1 y 15.2). También se anota la persona responsable de la coordinación de seguridad y salud en ejecución y cualquier cambio de coordinador (artículo 15.3, añadido por el Real Decreto 337/2010).',
    '<strong>Cuántos niveles.</strong> El tercer subcontratista no puede subcontratar, el autónomo no puede subcontratar, y tampoco los subcontratistas cuya organización consista fundamentalmente en aportar mano de obra (artículo 5.2.d, e y f). Con la aprobación previa de la dirección facultativa y su causa anotada en el libro, se admite un nivel adicional excepcional (artículo 5.3). El contratista lo pone en conocimiento del coordinador de seguridad y salud y de los representantes de los trabajadores, y de la autoridad laboral mediante un informe y copia de la anotación en el plazo de los cinco días hábiles siguientes a la aprobación; el texto da ese plazo de cinco días para la autoridad laboral (artículo 5.4 y artículo 16.2.c del Real Decreto 1109/2007). Esa ampliación no se admite para el autónomo ni para quien solo aporta mano de obra, salvo fuerza mayor (artículo 5.3, segundo párrafo).',
    '<strong>Otras reglas.</strong> Con cada subcontratación, el contratista la comunica al coordinador de seguridad y salud y a los representantes de los trabajadores identificados en el libro (artículo 16.2.a y b del Real Decreto 1109/2007). Las empresas acreditan su formación preventiva y su organización preventiva y la inscripción en el Registro de Empresas Acreditadas (artículos 4.2, 4.3 y 6 de la Ley 32/2006), y los trabajadores tienen formación preventiva adecuada a su puesto (artículo 10.1). Cada empresa tiene la documentación o título que acredite la posesión de la maquinaria que usa (artículo 8.2).',
    '<strong>Conservación.</strong> En la obra, hasta la completa terminación del encargo recibido del promotor, y durante los cinco años posteriores a la finalización de la participación del contratista en la obra (artículo 16.1). En las obras de edificación de la Ley 38/1999, al terminar la obra el contratista entrega al director de obra una copia cumplimentada para el Libro del Edificio y conserva el original (artículo 16.3).',
    'Si el promotor contrata directamente autónomos, tiene la consideración de contratista a efectos del libro, salvo en la reforma de la vivienda por un cabeza de familia (disposición adicional segunda del Real Decreto 1109/2007). El libro de subcontratación sustituye en las obras al libro registro del artículo 42.4 del Estatuto de los Trabajadores (disposición adicional quinta).',
    'Fuentes: ' + L32 + ' (artículos 4, 5, 6, 8 y 10) y ' + RD1109 + ' (artículos 13 a 16 y disposiciones adicionales).')),
  ('Qué mirar en una visita de obra', p(
    'El real decreto no impone una lista de visita. Esta es una lista de práctica, basada en el artículo 10 y en el anexo IV del Real Decreto 1627/1997:'),
    ul(['Orden y limpieza de la obra (artículo 10.a); puestos de trabajo, accesos y vías de circulación (artículo 10.b).',
      'Manipulación de materiales y medios auxiliares (artículo 10.c); mantenimiento, control previo a la puesta en servicio y control periódico de las instalaciones y dispositivos (artículo 10.d); zonas de almacenamiento y materiales peligrosos (artículo 10.e y f); residuos y escombros (artículo 10.g).',
      'Anexo IV, parte A: estabilidad, instalaciones eléctricas, vías y salidas de emergencia, primeros auxilios (apartado 14: personal con formación y señal con la dirección y el teléfono del servicio de urgencias), servicios higiénicos y locales de descanso (apartados 15 y 16).',
      'Anexo IV, parte C: caídas de altura, andamios y escaleras, aparatos elevadores, vehículos y maquinaria, movimientos de tierras y estructuras (apartados 3, 5, 6, 7, 9 y 11). Esta guía no resume las condiciones técnicas de esa parte, que no hemos leído.',
      'Presencia de recursos preventivos: el plan determina cómo se lleva a cabo (disposición adicional única, letra a); quienes detecten un deficiente cumplimiento dan instrucciones y lo ponen en conocimiento del empresario (letras b y c).',
      'Anotaciones nuevas o repetidas en el libro de incidencias y avisos a la Inspección (artículo 13.4).']),
    p('Fuentes: ' + RD + ' (artículo 10, anexo IV y disposición adicional única).')),
  ('Sanciones', p(
    'Las infracciones en materia de prevención las recoge la ' + LISOS + '. Escala del artículo 40.2: leves, de 45 a 2.450 euros; graves, de 2.451 a 49.180 euros; muy graves, de 49.181 a 983.736 euros, con grados mínimo, medio y máximo:'),
    SANC,
    p('Algunas infracciones relacionadas con esta guía:'),
    ul(['<strong>Graves (artículo 12):</strong> no elaborar el plan de seguridad y salud con el alcance y contenido debidos, es decir, que carezca de contenido real y adecuado a los riesgos específicos de la obra, o no hacer su seguimiento (12.23); el promotor que no designa coordinadores cuando es preceptivo, no hace elaborar el estudio o el estudio básico, o no informa a los empresarios, y el coordinador que no cumple el artículo 9 por falta de presencia, dedicación o actividad (12.24); el contratista que no lleva en orden y al día el libro de subcontratación (12.28.a); el subcontratista que no comunica los datos para llevarlo al día (12.27.b); la falta de presencia de recursos preventivos cuando es preceptivo (12.15.b).',
      '<strong>Leves (artículo 11):</strong> no disponer el contratista del libro de subcontratación en la obra (11.6); no disponer de la documentación que acredite la posesión de la maquinaria (11.7).',
      '<strong>Muy grave (artículo 13.3):</strong> no paralizar de forma inmediata los trabajos, a requerimiento de la Inspección, cuando haya riesgo grave e inminente.']),
    p('Para graduar la sanción se tienen en cuenta la peligrosidad de las actividades, el carácter permanente o transitorio de los riesgos, la gravedad de los daños, el número de trabajadores afectados, las medidas de protección adoptadas, el incumplimiento de advertencias previas, la inobservancia de las propuestas de los servicios de prevención o de los delegados y la conducta general del empresario (artículo 39.3). El acta debe explicitar los criterios usados; si ninguno es relevante, la sanción se impone en el grado mínimo, tramo inferior (artículo 39.6); la persistencia continuada se sanciona en el máximo de la calificación (artículo 39.7).',
    'Las cifras son el marco general de la escala, no el importe de un caso: la calificación de cada caso la decide la Inspección. El Real Decreto 1627/1997 dice que contratista y subcontratista responden solidariamente por el incumplimiento del plan, en los términos del artículo 42.2 de la Ley 31/1995 (artículo 11.2); ese artículo no lo hemos leído y esta guía no lo desarrolla.',
    'Fuentes: ' + LISOS + ' (artículos 11, 12, 13, 39 y 40.2) y ' + RD + ' (artículo 11.2).')),
  ('Errores frecuentes', ol([
    'Empezar sin plan de seguridad aprobado por el coordinador (artículo 7.2).',
    'Libro de incidencias fuera de la obra o sin hojas por duplicado (artículo 13.1 y 13.3).',
    'No enviar a la Inspección la copia en el plazo de veinticuatro horas en los casos del artículo 13.4.',
    'Libro de subcontratación sin orden cronológico, sin las fechas de entrega del plan (Ley 32/2006, artículo 8.1) o sin anotar la subcontratación antes de que empiece (Real Decreto 1109/2007, artículo 15.2).',
    'Subcontratar un nivel de más sin aprobación anotada (Ley 32/2006, artículo 5.3).',
    'No dar a los representantes de los trabajadores copia del plan (artículo 16.3).',
    'No designar coordinador cuando intervienen varias empresas (artículo 3.2).'])),
  fuentes([(RD, '23/03/2010'), (L32, '30/12/2021'), (RD1109, '23/03/2010'), (LISOS, '18/11/2026')]),
  ('Normas relacionadas', ul([
    '<strong>Evaluación de riesgos y coordinación:</strong> ' + GEVAL + ' y ' + GCOORD + '.',
    '<strong>Equipos de trabajo:</strong> el artículo 12.1.e del Real Decreto 1627/1997 trata los equipos; véase ' + GEQ + '.',
    '<strong>Formación e información:</strong> artículo 15 del Real Decreto 1627/1997; véase ' + GFORM + '.',
    '<strong>Instalación eléctrica:</strong> anexo IV, parte A, apartado 3 del Real Decreto 1627/1997; véase ' + GELEC + '.',
    '<strong>Servicios higiénicos y primeros auxilios:</strong> el anexo IV, parte A, los trata para las obras; para los demás lugares de trabajo, véase ' + GLUG + '.']),
    p('Fuentes: ' + RD + '.')),
  ('Lista de preguntas para la visita de obra', p('Estas preguntas sirven para la visita y para una ficha de inspección. En cada pregunta de Sí o No, Sí es la buena respuesta; elija N/A si no aplica.'),
    p('<strong>Papeles de la obra</strong>'),
    ol(['Obra, promotor, contratista y fecha de la visita; coordinador de seguridad y salud designado (nombre).',
      'Estudio de seguridad y salud o estudio básico: ¿existe? ¿Es el que corresponde según el artículo 4?',
      'Plan de seguridad y salud en la obra, aprobado antes del inicio; fecha de aprobación y modificaciones aprobadas.',
      'Copia del plan entregada a los representantes de los trabajadores.',
      'Comunicación de apertura del centro de trabajo presentada, con el plan.'], 1),
    p('<strong>Libros</strong>'),
    ol(['Libro de incidencias en la obra, con hojas por duplicado: última anotación y fecha.',
      'Anotaciones nuevas o repetidas desde la última visita; copia a la Inspección en 24 horas cuando corresponde.',
      'Libro de subcontratación en la obra y habilitado; subcontrataciones anotadas por orden cronológico y antes de empezar.',
      'Niveles de subcontratación: ninguno por encima de lo que permite la ley; si hay uno excepcional, aprobación y causa anotadas.',
      'Fechas de entrega de la parte del plan a cada subcontratista y autónomo anotadas.'], 6),
    p('<strong>Estado de la obra</strong>'),
    ol(['Orden y limpieza; accesos y vías de circulación libres.',
      'Instalaciones eléctricas, vías y salidas de emergencia, primeros auxilios y servicios higiénicos en buen estado.',
      'Protección contra caídas de altura, andamios y escaleras, máquinas y vehículos: estado y fecha del último control.',
      'Residuos y escombros; zonas de almacenamiento y materiales peligrosos.',
      'Recursos preventivos: presencia cuando el plan lo exige.'], 11)),
  ('Hacerlo desde el móvil con Quickler', p(
    'Lo lento no es la ley, es pasar la visita a limpio. Con Quickler recorre la obra y responde por WhatsApp o Telegram, con notas de voz, texto o fotos. Quickler coloca cada cosa en su sitio y usted recibe el informe en su formato, en PDF o Word. Vea también ' + il('/es/telegram/', 'WhatsApp o Telegram') + '.',
    'Quickler no sustituye al coordinador de seguridad y salud, al libro de incidencias ni al libro de subcontratación: los libros oficiales, las anotaciones que la ley manda hacer en ellos y la responsabilidad siguen siendo de quien la ley señala. Quickler le ahorra volver a escribir lo que ya dijo y fotografió.')),
 ],
 faq=[
  ('¿Qué es una obra de construcción a efectos de esta norma?', 'Cualquier obra, pública o privada, de construcción o ingeniería civil, con la lista no exhaustiva del anexo I: excavación, construcción, rehabilitación, reparación, derribo, mantenimiento, conservación (incluidos trabajos de pintura y limpieza) y saneamiento, entre otras. Fuente: artículo 2.1.a y anexo I del Real Decreto 1627/1997.'),
  ('¿Cuándo hay que designar un coordinador de seguridad y salud?', 'Cuando intervienen varias empresas, o una empresa y autónomos, o varios autónomos: lo designa el promotor antes del inicio de los trabajos o en cuanto se constate esa circunstancia. Fuente: artículo 3.2.'),
  ('¿Cuándo es obligatorio el estudio de seguridad y salud?', 'Si el presupuesto de ejecución por contrata es igual o superior a 75 millones de pesetas, como dice el texto; si la duración estimada supera 30 días laborables con más de 20 trabajadores a la vez; si la mano de obra supera 500 días de trabajo en total; o en túneles, galerías, conducciones subterráneas y presas. En los demás proyectos, estudio básico. Fuente: artículo 4.'),
  ('¿Quién elabora el plan de seguridad y quién lo aprueba?', 'Lo elabora cada contratista a partir del estudio; lo aprueba el coordinador antes del inicio de la obra (si no hay coordinador, la dirección facultativa; en obras públicas, la administración que adjudica, con informe del coordinador). Fuente: artículo 7.'),
  ('¿Quién tiene el libro de incidencias?', 'El coordinador de seguridad y salud en ejecución o, si no hay coordinador, la dirección facultativa. Siempre está en la obra, con hojas por duplicado. Fuente: artículo 13.1 y 13.3.'),
  ('¿Cuándo hay que enviar copia del libro de incidencias a la Inspección?', 'Cuando la anotación se refiera al incumplimiento de advertencias previas anotadas en el libro o a una paralización de los tajos o de la obra, "en el plazo de veinticuatro horas". Fuente: artículo 13.4.'),
  ('¿Puede paralizarse una obra?', 'En caso de riesgo grave e inminente para la seguridad y la salud de los trabajadores, el coordinador o un miembro de la dirección facultativa puede paralizar los tajos o la obra, y debe informar a la Inspección, a contratistas y subcontratistas afectados y a los representantes de los trabajadores. Fuente: artículo 14.'),
  ('¿Qué es el libro de subcontratación?', 'El libro que cada contratista tiene en toda obra, que permanece en la obra y donde se anotan por orden cronológico las subcontrataciones, con su nivel, el objeto y las fechas de entrega de la parte del plan. Fuente: artículo 8.1 de la Ley 32/2006.'),
  ('¿Quién habilita el libro de subcontratación?', 'La autoridad laboral del territorio donde se ejecute la obra, que verifica que reúne los requisitos del real decreto. En su comunidad autónoma le dirán cómo se tramita. Fuente: artículo 14.1 del Real Decreto 1109/2007.'),
  ('¿Cuánto tiempo hay que guardar el libro de subcontratación?', 'En la obra, hasta la completa terminación del encargo recibido del promotor, y durante los cinco años posteriores a la finalización de la participación del contratista en la obra. Fuente: artículo 16.1 del Real Decreto 1109/2007.'),
  ('¿Cuántos niveles de subcontratación se permiten?', 'El tercer subcontratista no puede subcontratar, ni el autónomo, ni quienes solo aportan mano de obra. Un nivel adicional excepcional exige aprobación previa de la dirección facultativa y su causa anotada en el libro, y no se admite para el autónomo ni para quien solo aporta mano de obra, salvo fuerza mayor. Fuente: artículo 5 de la Ley 32/2006.'),
  ('¿Hay que anotar la subcontratación antes de que empiece?', 'Sí: las subcontrataciones se anotan por orden cronológico, desde el comienzo de los trabajos y antes de su inicio. Fuente: artículo 15.2 del Real Decreto 1109/2007.'),
  ('¿Qué multa hay por no llevar el libro de subcontratación?', 'La LISOS tipifica como leve no disponer el contratista del libro en la obra (artículo 11.6) y como grave no llevarlo en orden y al día (artículo 12.28.a). Las leves van de 45 a 2.450 euros y las graves de 2.451 a 49.180 euros según el artículo 40.2; la calificación de cada caso la decide la Inspección.'),
  ('¿Puedo llevar el control de la obra por WhatsApp o Telegram?', 'Con Quickler responde a las preguntas de la visita por WhatsApp o Telegram, con notas de voz, texto o fotos, y recibe el informe en su formato en PDF o Word. No sustituye al libro de incidencias, al libro de subcontratación ni al coordinador.'),
  ('¿Cuánto cuesta Quickler?', PRICE_T),
 ])

# "El problema" and "Cómo lo resuelve Quickler" (17 Dec 2026): see country_guides_es_common.es_panels for the fixed sentences.
from country_guides_es_common import es_panels
GUIDE.update(es_panels(
 ph='Dos libros que deben estar en la obra y anotaciones que no se pueden olvidar',
 pt='El libro de incidencias se tiene en la obra "con hojas por duplicado" (artículo 13), y cada contratista debe tener su libro de subcontratación, que "debe permanecer en todo momento en la obra". Cada subcontratación se anota por orden cronológico y antes de que empiece. En cada visita, quien está en la obra tiene que ver qué hay en cada libro y qué falta.',
 sh='Haga la visita de obra con su ficha y deje lo visto anotado',
 s1='Cree el Check de la visita con la lista de esta guía: obra, promotor, contratista, coordinador de seguridad y salud designado, plan de seguridad y salud aprobado, libro de incidencias (última anotación y fecha), libro de subcontratación y subcontrataciones anotadas, recursos preventivos.',
 s2='Envíelo ahora a quien visita la obra o repítalo en los días que elija, por ejemplo cada semana.',
 s3='La persona manda fotos de la última página de cada libro y de la obra, y dice qué hay nuevo desde la visita anterior.',
 s4='El Registro guarda, por visita, qué libros estaban en la obra, la fecha de su última anotación con su foto, las subcontrataciones vistas y los defectos de la obra con quién lo envió y cuándo.',
 s5='Comparta el Enlace con el coordinador o con quien lo pida, o descargue el PDF o el Word.',
 no='No sustituye al libro de incidencias ni al libro de subcontratación, que siguen siendo los oficiales, no aprueba el plan y no habla en nombre de la Inspección de Trabajo y Seguridad Social.',
))
