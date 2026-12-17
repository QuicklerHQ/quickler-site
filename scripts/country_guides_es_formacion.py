# Spanish law guide: formación e información de los trabajadores en prevención de riesgos laborales (5 Dec 2026).
# Reviewed notes: areas/website/country-notes/es-formacion-informacion-prl.md, change log es-l1-review-formacion.md.
# Sources: LPRL (Ley 31/1995), Real Decreto 39/1997, LISOS (RDL 5/2000), RD 1215/1997, RD 773/1997 and RD 487/1997
# as on boe.es on 5 Dec 2026. Nothing under "No confirmado" in the notes is stated as fact here.
from country_guides_es_common import base, boe, PRICE, PRL, QUIM, gl, il, ol, ul, p, a

LEY = boe('BOE-A-1995-24292', 'Ley 31/1995 de Prevención de Riesgos Laborales')
RD39 = boe('BOE-A-1997-1853', 'Real Decreto 39/1997 (Reglamento de los Servicios de Prevención)')
LISOS = boe('BOE-A-2000-15060', 'Ley sobre Infracciones y Sanciones en el Orden Social (Real Decreto Legislativo 5/2000)')
RD1215 = boe('BOE-A-1997-17824', 'Real Decreto 1215/1997 (equipos de trabajo)')
RD773 = boe('BOE-A-1997-12735', 'Real Decreto 773/1997 (equipos de protección individual)')
RD487 = boe('BOE-A-1997-8670', 'Real Decreto 487/1997 (manipulación manual de cargas)')
GCOORD = gl('coordinacion-de-actividades-empresariales')
GEQUIP = gl('equipos-de-trabajo-comprobaciones-rd-1215')

GUIDE = base('formacion-e-informacion-prl-trabajadores',
 title='Formación e información en prevención de riesgos laborales: qué exige la ley a la empresa | Quickler',
 desc='Qué formación e información en prevención debe dar el empresario a cada trabajador, cuándo, quién la paga, qué registro conviene guardar y qué sanciones prevé la ley. Según los artículos 18 y 19 de la Ley 31/1995, con ejemplo y lista de comprobación.',
 h1='Formación e información en prevención de riesgos laborales: qué debe dar la empresa a cada trabajador y cómo dejar constancia.',
 lede='La ley obliga al empresario a informar y a formar a cada trabajador sobre los riesgos de su puesto, también a los temporales y a los cedidos por una ETT. Pero no fija un número de horas ni un intervalo en años, y tampoco dice cómo acreditarlo. Esta guía recoge, con el artículo en cada caso, lo que dicen la Ley 31/1995, el Real Decreto 39/1997 y la ley de infracciones y sanciones: a quién se aplica, cuándo, quién la paga, qué conviene guardar, qué revisa la Inspección y qué multas prevé la ley. Con ejemplo calculado y lista de comprobación para la ronda. Esto es una guía práctica, no asesoramiento jurídico.',
 take=['Dé a cada trabajador, al contratarlo y sea cual sea su contrato, información sobre los riesgos de su puesto y formación teórica y práctica centrada en ese puesto (artículos 18.1 y 19.1 de la Ley 31/1995).',
  'Repita la formación cuando cambien las funciones, la tecnología o los equipos, y siempre que sea necesario por la evolución de los riesgos. Mire también si su convenio colectivo fija horas o periodicidad.',
  'Dé la formación dentro de la jornada o, si no es posible, descuente ese tiempo de la jornada. El coste nunca recae en el trabajador (artículo 19.2).',
  'A los temporales y a los de ETT, informe de los riesgos antes de que empiecen (artículo 28.2) y reparta bien las tareas con la ETT (artículo 28.5).',
  'Consulte el proyecto y la organización de la formación a los trabajadores o a sus representantes (artículo 33.1.e).',
  'Deje constancia de cada sesión: fecha, tema, duración, quién la impartió, si fue en jornada, asistentes con firma y documentos entregados. Con Quickler puede recoger la ronda por WhatsApp o Telegram.'],
 panels=[
  ('Qué exige la norma', p(
    'La obligación es doble y las dos partes son obligatorias:'),
    ul(['<strong>Información (artículo 18.1 de la Ley 31/1995).</strong> El empresario adoptará "las medidas adecuadas para que los trabajadores reciban todas las informaciones necesarias" sobre: a) los riesgos para la seguridad y la salud, tanto los que afectan a la empresa en su conjunto como los de cada tipo de puesto o función; b) las medidas y actividades de protección y prevención aplicables a esos riesgos, y c) las medidas de emergencia adoptadas conforme al artículo 20. Si la empresa tiene representantes, la información general se da a través de ellos, pero cada trabajador debe ser informado directamente de los riesgos específicos de su puesto o función y de las medidas aplicables (artículo 18.1, último párrafo).',
      '<strong>Consulta y participación (artículo 18.2).</strong> El empresario debe consultar a los trabajadores y permitir su participación en todas las cuestiones que afecten a la seguridad y la salud en el trabajo. Los trabajadores tienen derecho a hacer propuestas al empresario y a los órganos de participación.',
      '<strong>Formación (artículo 19.1).</strong> Formación "teórica y práctica, suficiente y adecuada" en materia preventiva, centrada en el puesto o la función de cada trabajador y adaptada a la evolución de los riesgos y a la aparición de otros nuevos.',
      '<strong>Jornada y coste (artículo 19.2).</strong> Se imparte, siempre que sea posible, dentro de la jornada; si no, en otras horas, pero descontando de la jornada el tiempo invertido. La empresa puede darla "mediante medios propios o concertándola con servicios ajenos". Su coste no recae en ningún caso sobre los trabajadores.']),
    p('Estos derechos forman parte del derecho de los trabajadores a una protección eficaz (artículo 14.1), y el deber es del empresario (artículos 14.2, 18.1 y 19.1).',
      '<strong>Lo que la ley no dice.</strong> Los artículos 18 y 19 no fijan un número de horas ni una periodicidad en años. La LPRL tampoco dice cómo debe acreditarse la formación: el artículo 23 enumera la documentación que hay que conservar a disposición de la autoridad laboral y la formación no figura en esa lista. Qué formación corresponde a cada puesto sale de la evaluación de riesgos (vea ' + PRL + ') y de la planificación de la actividad preventiva, en la que deben integrarse "la información y la formación de los trabajadores en materia preventiva" (artículo 9.2 del Real Decreto 39/1997).',
      'Fuentes: ' + LEY + ' (artículos 14, 18, 19 y 23); ' + RD39 + ' (artículo 9).')),
  ('Quién está obligado y a quién se aplica', p(
    '<strong>El empresario.</strong> No hay un mínimo de plantilla: el artículo 19 habla de "cada trabajador", así que se aplica igual con dos trabajadores que con doscientos. Se aplica a:'),
    ul(['Todo trabajador contratado, "cualquiera que sea la modalidad o duración" del contrato (artículo 19.1): fijos, temporales y a tiempo parcial.',
      'Los trabajadores temporales o de duración determinada y los cedidos por empresas de trabajo temporal (ETT), con el mismo nivel de protección que el resto (artículo 28.1). Antes de que empiecen deben recibir información sobre los riesgos a los que van a estar expuestos y, en todo caso, una formación suficiente y adecuada a las características del puesto (artículo 28.2).',
      '<strong>Con una ETT</strong>, la información corresponde a la empresa usuaria y la formación y la vigilancia de la salud, a la ETT (artículo 28.5). Antes de la adscripción, la empresa usuaria informa a la ETT, y esta a los trabajadores, de las características de los puestos y de las cualificaciones requeridas (artículo 28.5). La empresa debe además informar a los trabajadores designados o al servicio de prevención de la incorporación de temporales y de trabajadores de ETT (artículo 28.4).',
      'Los trabajadores designados para la prevención y los delegados de prevención: deben recibir la formación y los medios necesarios para sus funciones (artículo 37.2 de la Ley para los delegados; artículo 13 del Real Decreto 39/1997 para los designados). En el caso de los delegados, el tiempo de formación es tiempo de trabajo a todos los efectos y su coste no puede recaer sobre ellos (artículo 37.2).']),
    p('<strong>Los trabajadores</strong>, por su parte, deben usar adecuadamente máquinas, herramientas, sustancias y equipos "con arreglo a su formación y siguiendo las instrucciones del empresario" (artículo 29.2). Si no lo hacen, incurren en incumplimiento laboral a efectos del artículo 58.1 del Estatuto de los Trabajadores (artículo 29.3). Para poder exigirlo, primero hay que haberles formado e informado.',
      'Fuentes: ' + LEY + ' (artículos 14, 18, 19, 28, 29 y 37); ' + RD39 + ' (artículo 13).')),
  ('Cuándo y con qué frecuencia', p('La ley fija estos momentos (artículo 19.1):'),
    '<table><thead><tr><th>Momento</th><th>Qué dice la ley</th></tr></thead><tbody>'
    '<tr><td>Contratación</td><td>"En el momento de su contratación", sea cual sea la modalidad o duración. Para temporales y de ETT, la información sobre riesgos es "con carácter previo al inicio de su actividad" (artículo 28.2).</td></tr>'
    '<tr><td>Cambio de funciones</td><td>Se vuelve a formar cuando cambian las funciones del trabajador.</td></tr>'
    '<tr><td>Nuevas tecnologías</td><td>Se vuelve a formar cuando se introducen.</td></tr>'
    '<tr><td>Cambio de equipos</td><td>Se vuelve a formar cuando cambian los equipos de trabajo.</td></tr>'
    '<tr><td>Periódicamente</td><td>"Si fuera necesario", adaptándose a la evolución de los riesgos y a la aparición de otros nuevos.</td></tr>'
    '</tbody></table>',
    p('<strong>Lo que la ley no dice.</strong> Los artículos 18 y 19 no fijan una periodicidad concreta (anual, bienal). La repetición depende de que sea necesaria, y eso se decide con la evaluación de riesgos y la planificación de la actividad preventiva (artículo 9.2 del Real Decreto 39/1997). Algunos convenios colectivos o normas sectoriales sí fijan horas y periodicidad. No los hemos consultado: revise el convenio de su sector.',
      '<strong>Recomendación (no es una obligación legal):</strong> un repaso anual en una fecha fija y una sesión adicional cada vez que haya un producto nuevo, una máquina nueva, un cambio de puesto, un accidente o un incidente sin daños.',
      'Fuentes: ' + LEY + ' (artículos 19 y 28); ' + RD39 + ' (artículo 9).')),
  ('Contenido: qué debe constar en la formación y la información', p(
    'La ley no impone un programa. Esta es una forma práctica de cubrir lo que piden los artículos 18 y 19, sin que el método en sí sea una obligación legal:'),
    ol(['Qué puestos o funciones hay (limpiadora, encargada, conductor, administración). El artículo 19.1 pide una formación "centrada específicamente en el puesto de trabajo o función".',
      'Qué riesgos tiene cada uno, según la evaluación de riesgos. Sin evaluación no se sabe qué hay que enseñar.',
      'Qué medidas de prevención y protección corresponden a cada riesgo y qué equipos hay que usar (artículo 18.1.b).',
      'Qué hacer en una emergencia: primeros auxilios, incendio, evacuación y quién está designado (artículos 18.1.c y 20).',
      'Parte práctica con el equipo real (la máquina, la escalera, el producto con su etiqueta). El artículo 19.1 dice "teórica y práctica".',
      'Comprobar que se ha entendido (preguntas, demostración por el propio trabajador). La ley no exige un examen; es una buena práctica.',
      'Dejar constancia (vea el apartado de registros).',
      'Consultar el plan de formación a los trabajadores o a sus representantes (artículo 33.1.e).',
      'Revisar el plan cuando cambien los riesgos, los equipos o las funciones.']),
    p('<strong>Normas específicas que concretan el deber:</strong>'),
    ul(['<strong>Equipos de trabajo (Real Decreto 1215/1997, artículo 5):</strong> formación e información adecuadas sobre los riesgos de utilizar los equipos. La información, "suministrada preferentemente por escrito", debe recoger como mínimo las condiciones y la forma correcta de uso, teniendo en cuenta las instrucciones del fabricante, las situaciones o formas de uso anormales y peligrosas que puedan preverse y las conclusiones de la experiencia adquirida. Debe ser comprensible para los trabajadores, y la documentación del fabricante debe estar a su disposición. Los trabajadores reservados para usos con riesgo específico o encargados de mantenimiento, reparación o transformación con riesgo específico reciben una formación específica adecuada (artículo 5.4, que remite a los apartados 4 y 5 del artículo 3). Vea también ' + GEQUIP + '.',
      '<strong>Equipos de protección individual (Real Decreto 773/1997, artículo 8):</strong> informar antes de su uso de los riesgos frente a los que protegen y de cuándo deben usarse; dar instrucciones, "preferentemente por escrito", sobre su uso y mantenimiento; tener a disposición de los trabajadores el manual del fabricante y organizar, en su caso, sesiones de entrenamiento, sobre todo cuando haya que usar varios EPI a la vez.',
      '<strong>Manipulación manual de cargas (Real Decreto 487/1997, artículo 4):</strong> formación e información sobre la forma correcta de manipular las cargas y los riesgos de no hacerlo así, con indicaciones sobre el peso de las cargas y, si el contenido de un embalaje está descentrado, sobre su centro de gravedad o su lado más pesado.']),
    p('Fuentes: ' + LEY + ' (artículos 18, 19, 20 y 33); ' + RD1215 + '; ' + RD773 + '; ' + RD487 + '.')),
  ('Quién puede impartir la formación', p(
    'El artículo 19.2 permite impartirla con medios propios o concertándola con servicios ajenos. Para la formación general de los artículos 18 y 19, la ley no exige una titulación concreta a quien la imparte. Lo que sí exige el Real Decreto 39/1997 es una capacitación a quien asume funciones preventivas:'),
    ul(['<strong>Nivel básico (artículo 35.2):</strong> una formación mínima con el contenido del anexo IV, de al menos 50 horas si la empresa desarrolla alguna actividad del anexo I, o de 30 horas en los demás casos; o bien una formación profesional o académica que capacite para funciones equivalentes; o bien una experiencia de al menos dos años con responsabilidades equivalentes. La formación mínima se acredita con un certificado emitido por un servicio de prevención o por una entidad pública o privada con capacidad para desarrollar actividades formativas en esta materia (artículo 35.3).',
      '<strong>Contenido del anexo IV:</strong> conceptos básicos, riesgos generales y su prevención, riesgos específicos del sector, elementos básicos de gestión de la prevención y primeros auxilios. Reparto horario, sumado bloque por bloque: programa A (50 horas), 10 + 25 + 5 + 5 + 5 = 50; programa B (30 horas), 7 + 12 + 5 + 4 + 2 = 30.',
      '<strong>Anexo I:</strong> recoge actividades como la exposición a radiaciones ionizantes en zonas controladas, a agentes biológicos de los grupos 3 y 4 o a sustancias cancerígenas, las obras de construcción, excavación y túneles con riesgo de caída de altura o sepultamiento, y los trabajos con riesgo eléctrico en alta tensión, entre otras.',
      '<strong>El empresario puede asumir personalmente la prevención</strong>, salvo la vigilancia de la salud, si se cumplen todas las condiciones del artículo 11.1: empresa de hasta diez trabajadores, o de hasta veinticinco con un único centro de trabajo; actividad no incluida en el anexo I; que trabaje habitualmente en el centro, y que tenga la capacidad que corresponda a las funciones que asuma. Si no la asume, o en lo que no asuma, designa trabajadores (artículos 12 y 13) o recurre a un servicio de prevención.']),
    p('Qué entidades pueden formar o certificar, y con qué régimen, es algo que no hemos consultado más allá del artículo 35.3.',
      'Fuentes: ' + LEY + ' (artículo 19); ' + RD39 + ' (artículos 11, 12, 13 y 35 y anexos I y IV).')),
  ('Ejemplo práctico (ficticio): empresa de limpieza con siete trabajadores', p(
    'La empresa, los datos y los costes son inventados. El método es el de un plan de formación sencillo, no una exigencia legal.',
    '"Limpiezas Aurora" (ficticia): cinco limpiadoras, una encargada y un conductor-peón. Trabaja en oficinas, una clínica dental y comunidades de vecinos. Usa productos de limpieza, escaleras de mano, una furgoneta y una aspiradora de mochila. Del análisis de los puestos sale esto:'),
    '<table><thead><tr><th>Puesto</th><th>Riesgos principales (según su evaluación)</th><th>Formación práctica</th></tr></thead><tbody>'
    '<tr><td>Limpiadora</td><td>resbalones, productos, posturas, cargas</td><td>etiquetas, mezclas, EPI, manejo de cubos</td></tr>'
    '<tr><td>Encargada</td><td>lo anterior, más trabajo en solitario y estrés</td><td>lo anterior, más reparto de tareas y emergencias</td></tr>'
    '<tr><td>Conductor-peón</td><td>conducción, carga y descarga, escaleras</td><td>escalera de mano, sujeción de la carga</td></tr>'
    '</tbody></table>',
    p('Plan anual que decide la empresa (no lo exige la ley): 3 horas de información y formación al incorporarse; 1 hora de repaso anual para todos; media hora cuando cambia un producto o un equipo. Datos del año ficticio: 2 incorporaciones y 1 cambio de producto que afecta a los 7 trabajadores. Coste por hora de trabajo para la empresa: 16,40 euros (inventado).',
      '<strong>Cálculo:</strong>'),
    ul(['Incorporaciones: 2 × 3 = 6 horas.', 'Repaso anual: 7 × 1 = 7 horas.', 'Cambio de producto: 7 × 0,5 = 3,5 horas.', 'Total: 6 + 7 + 3,5 = 16,5 horas.',
      'Coste de las horas de trabajo dedicadas: 16,5 × 16,40 = 270,60 euros (incorporaciones 98,40; repaso 114,80; cambio de producto 57,40; suma 270,60).',
      'Si la encargada hiciera el curso de nivel básico de 30 horas dentro de la jornada: 30 × 16,40 = 492,00 euros en horas, sin contar la matrícula. Son 30 horas y no 50 porque se supone que la empresa no realiza ninguna actividad del anexo I del Real Decreto 39/1997.']),
    p('<strong>Constancia:</strong> una hoja por sesión con fecha, tema, duración, quién la imparte, lugar, si fue en jornada, lista de asistentes con su firma y el documento entregado (ficha del producto, instrucciones del EPI). Se archiva junto a la evaluación de riesgos. Cuando entra una persona nueva, se anota también la información de riesgos del puesto entregada antes de empezar (artículo 28.2 para temporales).',
      '<strong>Después de cada accidente o incidente:</strong> comprobar si el tema se había tratado en la formación y repetirlo si hace falta (artículo 19.1: adaptarse a la evolución de los riesgos).')),
  ('Pequeñas empresas', ul([
    'La ley es la misma para todas. Los artículos 18 y 19 no prevén ninguna exención por tamaño.',
    'Con hasta 10 trabajadores (o hasta 25 con un único centro), si la actividad no está en el anexo I, el empresario puede asumir personalmente la prevención si trabaja habitualmente en el centro y tiene la capacidad necesaria (artículo 11.1 del Real Decreto 39/1997). Esa capacidad depende de las funciones que asuma; para las de nivel básico es la del artículo 35 (30 o 50 horas de formación, o su equivalente).',
    'Si en el mismo centro trabajan dos o más empresas, la información sobre riesgos y emergencias también debe llegar a las demás empresas para que la trasladen a sus trabajadores (artículo 24 de la Ley). Tiene su propia guía: ' + GCOORD + '.',
    'Sin representantes, la información y la consulta se hacen directamente con los trabajadores (se deduce de los artículos 18.1 y 33.2).',
    '<strong>Delegados de prevención:</strong> en empresas de hasta treinta trabajadores, el delegado de prevención es el delegado de personal; de treinta y uno a cuarenta y nueve trabajadores hay un delegado de prevención elegido por y entre los delegados de personal (artículo 35.2). El Comité de Seguridad y Salud se constituye en empresas o centros con 50 o más trabajadores (artículo 38.2); por debajo de esa cifra, sus competencias las ejercen los delegados de prevención (artículo 36.1).']),
    p('Consulta del plan de formación (artículo 33): el empresario debe consultar "con la debida antelación" las decisiones sobre, entre otras cosas, "el proyecto y la organización de la formación en materia preventiva" (33.1.e), los procedimientos de información y documentación de los artículos 18.1 y 23.1 (33.1.d) y la designación de los trabajadores encargados de las medidas de emergencia (33.1.c). Si hay representantes, la consulta se hace con ellos (33.2). Los delegados de prevención son consultados con carácter previo a la ejecución de esas decisiones (artículo 36.1.c) y deben emitir su informe en quince días; si pasa el plazo sin informe, el empresario puede poner en práctica su decisión (artículo 36.3).',
      'Fuentes: ' + LEY + ' (artículos 18, 24, 33, 35, 36 y 38); ' + RD39 + ' (artículos 11 y 35).')),
  ('Qué revisa la Inspección de Trabajo', p(
    'Si el inspector comprueba una infracción en prevención, requiere al empresario para que subsane las deficiencias, salvo que la gravedad e inminencia del riesgo justifique la paralización, y todo ello sin perjuicio de proponer, en su caso, la sanción que corresponda (artículo 43.1 de la Ley). El requerimiento se hace por escrito, señala las deficiencias y el plazo para subsanarlas y se pone en conocimiento de los delegados de prevención (artículo 43.2). Si no se cumple y los hechos persisten, el inspector levanta acta de infracción, si no lo había hecho ya (artículo 43.2).',
    'En la visita, el inspector comunica su presencia al empresario o a su representante, al Comité de Seguridad y Salud, al delegado de prevención o, en su defecto, a los representantes legales de los trabajadores, para que puedan acompañarle, salvo que considere que esa comunicación puede perjudicar su labor (artículo 40.2). Informa a los delegados de prevención del resultado y de las medidas adoptadas, y al empresario mediante diligencia en el Libro de Visitas, que debe existir en cada centro de trabajo (artículo 40.3). Los trabajadores y sus representantes pueden acudir a la Inspección si consideran que las medidas y los medios no bastan (artículo 40.1). Ante un riesgo grave e inminente, el inspector puede ordenar la paralización inmediata de los trabajos (artículo 44.1).',
    'Qué puede preguntar la Inspección sobre formación, a partir de lo que dicen los textos consultados (no hemos consultado ningún protocolo oficial):'),
    ul(['¿Hay evaluación de riesgos y planificación que indiquen qué formación corresponde?',
      '¿Cada trabajador recibió formación al ser contratado? ¿Y al cambiar de puesto o de equipo?',
      '¿Es específica de su puesto, y es teórica y práctica?',
      '¿Se impartió en jornada? ¿Le costó algo al trabajador?',
      '¿Se ha informado de los riesgos del puesto y se ha consultado a los trabajadores o a sus representantes?',
      '¿Los trabajadores designados y los delegados de prevención tienen formación y medios?',
      '¿Se informó a los trabajadores designados o al servicio de prevención de la incorporación de temporales y de trabajadores de ETT (artículo 28.4)?']),
    p('Fuentes: ' + LEY + ' (artículos 28, 40, 43 y 44).')),
  ('Registros: qué conviene guardar y durante cuánto tiempo', p(
    'La ley no dice cómo debe acreditarse la formación ni cuánto tiempo hay que conservar esa constancia:'),
    ul(['El artículo 23.1 de la Ley enumera la documentación que hay que elaborar y conservar a disposición de la autoridad laboral: plan de prevención, evaluación de riesgos, planificación de la actividad preventiva, práctica de los controles del estado de salud y sus conclusiones, y relación de accidentes de trabajo y enfermedades profesionales con incapacidad superior a un día de trabajo. La formación no figura en esa lista.',
      'Sí figura la planificación de la actividad preventiva, en la que deben integrarse la información y la formación de los trabajadores (artículo 9.2 del Real Decreto 39/1997).',
      'El artículo 12.4 de la ley de infracciones y sanciones tipifica como infracción grave "no registrar y archivar los datos obtenidos en las evaluaciones, controles, reconocimientos, investigaciones o informes a que se refieren los artículos 16, 22 y 23" de la Ley 31/1995. Los artículos 18 y 19 no se mencionan ahí.',
      'El artículo 11.5 califica como leves las demás obligaciones "de carácter formal o documental" que no estén tipificadas como graves o muy graves. En cambio, no formar o no informar es grave en sí (artículo 12.8).']),
    p('En la práctica, si la Inspección pregunta por la formación, la prueba es lo que usted pueda enseñar. Por eso conviene guardar la hoja de asistencia firmada, el contenido, los certificados de la entidad formadora, el acuse de entrega de los EPI y la entrega de instrucciones. <strong>Plazo de conservación:</strong> ninguno de los textos consultados fija una cifra. Un criterio prudente (no legal) es conservarlo al menos mientras dure la relación laboral.',
      'Fuentes: ' + LEY + ' (artículo 23); ' + RD39 + ' (artículo 9); ' + LISOS + ' (artículos 11 y 12).')),
  ('Sanciones', p(
    '<strong>Infracciones graves relacionadas (artículo 12 de la ley de infracciones y sanciones):</strong>'),
    ul(['<strong>12.8:</strong> incumplir las obligaciones de formación e información suficiente y adecuada a los trabajadores sobre los riesgos del puesto y las medidas preventivas aplicables, salvo que se trate de infracción muy grave conforme al artículo 13.',
      '<strong>12.11:</strong> incumplir los derechos de información, consulta y participación de los trabajadores.',
      '<strong>12.12:</strong> no proporcionar la formación o los medios adecuados a los trabajadores designados y a los delegados de prevención.',
      '<strong>12.18:</strong> no informar a los trabajadores designados o al servicio de prevención de la incorporación de trabajadores temporales, de duración determinada o de ETT.']),
    p('El artículo 13 no tiene un apartado propio sobre formación. El que podría aplicarse es el 13.10: no adoptar medidas preventivas cuando de ello se derive un riesgo grave e inminente. Leves: el artículo 11.4 (incumplimientos sin trascendencia grave para la integridad física o la salud) y el 11.5 (obligaciones formales o documentales no tipificadas como graves o muy graves).',
      '<strong>Cuantías en prevención de riesgos laborales (artículo 40.2):</strong>'),
    '<table><thead><tr><th>Calificación</th><th>Grado mínimo</th><th>Grado medio</th><th>Grado máximo</th></tr></thead><tbody>'
    '<tr><td>Leve</td><td>45 a 485 euros</td><td>486 a 975 euros</td><td>976 a 2.450 euros</td></tr>'
    '<tr><td>Grave</td><td>2.451 a 9.830 euros</td><td>9.831 a 24.585 euros</td><td>24.586 a 49.180 euros</td></tr>'
    '<tr><td>Muy grave</td><td>49.181 a 196.745 euros</td><td>196.746 a 491.865 euros</td><td>491.866 a 983.736 euros</td></tr>'
    '</tbody></table>',
    p('<strong>Graduación (artículo 39.3):</strong> peligrosidad de la actividad, carácter permanente o transitorio de los riesgos, gravedad de los daños producidos o que hubieran podido producirse, número de trabajadores afectados, medidas de protección e instrucciones dadas por el empresario, incumplimiento de advertencias o requerimientos previos de la Inspección, inobservancia de las propuestas de los servicios de prevención, los delegados o el comité, y conducta general del empresario. El acta y la resolución deben explicar los criterios aplicados; si no se considera relevante ninguno, la sanción se impone en el grado mínimo y en su tramo inferior (artículo 39.6). La persistencia continuada de la infracción se sanciona en el máximo de la calificación que corresponda (artículo 39.7).',
      '<strong>Otras consecuencias:</strong> el incumplimiento da lugar a responsabilidades administrativas y, en su caso, penales y civiles (artículo 42.1 de la Ley 31/1995); las sanciones administrativas son compatibles con las indemnizaciones y con el recargo de prestaciones de la Seguridad Social (artículo 42.3).',
      'Fuentes: ' + LISOS + ' (artículos 11, 12, 13, 39 y 40); ' + LEY + ' (artículo 42).')),
  ('Errores frecuentes', ol([
    'Dar a todos el mismo "curso de PRL" genérico y darlo por hecho. El artículo 19.1 pide una formación centrada en el puesto.',
    'Formar solo a la plantilla fija. La obligación alcanza a cualquier contrato, también temporal, y a los trabajadores de ETT (artículos 19.1 y 28).',
    'Quedarse en la teoría. La ley dice "teórica y práctica".',
    'No practicar con el equipo real o no entregar las instrucciones del fabricante (Reales Decretos 1215/1997 y 773/1997).',
    'Formar fuera de la jornada sin descontar ese tiempo, o cobrar el coste al trabajador (artículo 19.2).',
    'No formar al cambiar de puesto, de producto o de máquina (artículo 19.1).',
    'Olvidar la información previa a los temporales (artículo 28.2) y no avisar a los designados o al servicio de prevención de su incorporación (artículo 28.4 de la Ley y 12.18 de la ley de infracciones y sanciones).',
    'Formar y no poder demostrarlo (sin hoja de asistencia).',
    'No consultar el plan de formación (artículo 33.1.e).',
    'No actualizar la formación tras un accidente o una nueva evaluación.'])),
  ('Formato y plantilla', p(
    'Los textos consultados no establecen un modelo oficial. Sirve cualquier formato que deje ver quién, cuándo, qué, cuánto tiempo, quién la impartió y si fue en jornada. Bastan dos hojas: una ficha por trabajador (el historial) y una hoja por sesión (asistentes y firmas). En papel o en formato electrónico: la ley no exige una forma concreta.')),
  ('Normas relacionadas', ul([
    '<strong>Evaluación de riesgos y planificación</strong> (Real Decreto 39/1997, artículos 3 a 9): vea nuestra guía de evaluación de riesgos laborales, enlazada arriba.',
    '<strong>Productos químicos:</strong> página propia sobre agentes químicos, ' + QUIM + '.',
    '<strong>Medidas de emergencia</strong> (artículo 20 de la Ley 31/1995).',
    '<strong>Coordinación de actividades empresariales</strong> (artículo 24 de la Ley): ' + GCOORD + '.',
    '<strong>Comprobaciones de equipos de trabajo</strong> (Real Decreto 1215/1997): ' + GEQUIP + '.',
    '<strong>Delegados de prevención y Comité de Seguridad y Salud</strong> (artículos 33 a 39 de la Ley).']),
    p('Fuentes: ' + LEY + '; ' + RD39 + '; ' + RD1215 + '.')),
  ('Lista de comprobación para la ronda', p('Estas preguntas sirven de ficha de inspección para su plantilla. En cada pregunta de Sí o No, Sí es la buena respuesta. Elija N/A si una pregunta no aplica en su caso.'),
    p('<strong>Datos de la ficha</strong>'),
    ol(['Empresa, centro, fecha y persona responsable.', 'Puesto o función y número de trabajadores en ese puesto.', 'Riesgos del puesto según la evaluación (referencia y fecha).', 'Trabajador: alta, tipo de contrato (fijo, temporal, ETT) y fecha de incorporación.'], 1),
    p('<strong>Información y formación del trabajador</strong>'),
    ol(['¿Recibió información de riesgos antes de empezar? Fecha y forma (escrita, oral, ficha).', '¿Hubo formación inicial? Fecha, duración, contenido, quién la impartió (medios propios o servicio ajeno) y si tuvo parte práctica.', '¿Se dio dentro de la jornada? ¿Hubo algún coste para el trabajador?', '¿Hay formación específica en equipos (carretilla, escalera, producto químico) con las instrucciones del fabricante?', '¿Se entregaron los EPI con acuse de recibo y entrenamiento?', '¿Conoce el trabajador su papel en una emergencia y quién está designado?'], 5),
    p('<strong>Cambios y repetición</strong>'),
    ol(['¿Ha habido cambios desde la última formación: equipo, producto, función o riesgo nuevos?', 'Última repetición y fecha prevista de la siguiente.', '¿Se consultó el plan de formación a los trabajadores o a sus representantes? Fecha.', 'Trabajadores designados y delegados de prevención: ¿tienen formación y medios?', 'Firma del trabajador y del responsable.'], 11),
    p('Fuentes: ' + LEY + ' (artículos 18, 19, 28, 33 y 37); ' + RD1215 + '; ' + RD773 + '.')),
  ('Hacerlo desde el móvil con Quickler', p(
    'Lo lento de la formación no es la ley, es dejar constancia y pasar las notas a limpio. Con Quickler recorre el centro y responde a las preguntas de la lista por WhatsApp o Telegram, con notas de voz, texto o fotos. Quickler coloca cada cosa en su sitio y usted recibe el informe en su propio formato, en PDF o Word. Vea también ' + il('/es/telegram/', 'WhatsApp o Telegram') + '.',
    'Lo que usted no dice, Quickler no lo inventa. Quien hace la ronda no instala ninguna aplicación nueva. Cada edición que haga en el informe se refleja en las descargas.',
    'Quickler no sustituye a la persona responsable ni al técnico de prevención, ni decide qué formación corresponde a cada puesto. Eso sigue siendo del empresario. Quickler le ahorra volver a escribir lo que ya dijo y fotografió.')),
 ],
 faq=[
  ('¿Es obligatorio dar formación en prevención de riesgos laborales a todos los trabajadores?', 'Sí. El empresario debe garantizar que cada trabajador reciba formación teórica y práctica, suficiente y adecuada, "cualquiera que sea la modalidad o duración" de su contrato (artículo 19.1 de la Ley 31/1995).'),
  ('¿Cuántas horas de formación en PRL exige la ley?', 'Los artículos 18 y 19 no fijan horas. Las 30 o 50 horas del Real Decreto 39/1997 (artículo 35) son para quien asume funciones de nivel básico, no para todos los trabajadores. Algunos convenios sectoriales sí fijan horas; no los hemos consultado.'),
  ('¿Cada cuánto hay que repetir la formación?', 'La ley dice "periódicamente, si fuera necesario", y siempre que cambien las funciones, las tecnologías o los equipos (artículo 19.1). No fija un plazo en años.'),
  ('¿Hay que formar al trabajador antes de que empiece a trabajar?', 'La formación debe darse "en el momento de su contratación" (artículo 19.1). A los temporales y de ETT hay que informarles de los riesgos antes de que empiecen (artículo 28.2).'),
  ('¿Quién paga la formación? ¿Se hace en horario de trabajo?', 'Se imparte, siempre que sea posible, dentro de la jornada o, si no, descontando de ella el tiempo invertido; su coste no recae en ningún caso sobre el trabajador (artículo 19.2).'),
  ('¿Es lo mismo formación que información?', 'No. La información (artículo 18.1) se refiere a los riesgos, las medidas y las emergencias; la formación (artículo 19) es teórica y práctica y está centrada en el puesto. Las dos son obligatorias y las dos entran en la infracción del artículo 12.8 de la ley de infracciones y sanciones.'),
  ('¿Puede el propio empresario dar la formación?', 'Sí: la empresa puede impartirla "mediante medios propios o concertándola con servicios ajenos" (artículo 19.2). Para asumir personalmente la prevención hay requisitos (artículo 11 del Real Decreto 39/1997).'),
  ('¿Hay que dejar constancia por escrito de la formación?', 'La Ley 31/1995 no impone una forma ni la incluye en la lista del artículo 23. Conviene tener hoja de asistencia y contenido para poder acreditarla.'),
  ('¿Cuánto tiempo hay que guardar los registros de formación?', 'Los textos consultados no fijan ningún plazo. Un criterio prudente, que no es legal, es conservarlos al menos mientras dure la relación laboral.'),
  ('¿Qué formación hay que dar a un trabajador temporal o de ETT?', 'El mismo nivel de protección que al resto (artículo 28.1) y, en todo caso, una formación suficiente y adecuada al puesto (artículo 28.2). Con una ETT, la empresa usuaria informa de los riesgos y la ETT forma y se ocupa de la vigilancia de la salud (artículo 28.5).'),
  ('¿Hay que formar al cambiar de puesto o de máquina?', 'Sí: cuando cambian las funciones o se introducen nuevas tecnologías o cambios en los equipos (artículo 19.1).'),
  ('¿Qué formación hay que dar para usar una escalera, una máquina o un EPI?', 'Formación e información adecuadas, teniendo en cuenta las instrucciones del fabricante y preferentemente por escrito (artículo 5 del Real Decreto 1215/1997 y artículo 8 del Real Decreto 773/1997).'),
  ('¿Qué multa hay por no formar a los trabajadores?', 'Es infracción grave (artículo 12.8 de la ley de infracciones y sanciones): de 2.451 a 49.180 euros según el grado (artículo 40.2). Si de ello se deriva un riesgo grave e inminente, podría calificarse como muy grave (artículo 13.10), con multas de 49.181 a 983.736 euros (artículo 40.2).'),
  ('¿Qué pasa si no informo ni consulto a los representantes de los trabajadores?', 'El incumplimiento de los derechos de información, consulta y participación es infracción grave (artículo 12.11 de la ley de infracciones y sanciones).'),
  ('¿Tengo que consultar a los trabajadores sobre la formación?', 'Sí. El empresario debe consultar con la debida antelación "el proyecto y la organización de la formación en materia preventiva" (artículo 33.1.e), con los representantes si los hay (artículo 33.2).'),
  ('¿Qué debe incluir la formación?', 'Debe ser teórica y práctica, centrada en el puesto y adaptada a los riesgos, y cubrir los riesgos, las medidas y las emergencias de los artículos 18.1 y 20 (artículos 18 y 19 de la Ley 31/1995).'),
  ('¿Y si el trabajador no cumple lo que se le ha enseñado?', 'Es un incumplimiento laboral (artículo 29.3 de la Ley 31/1995, que remite al artículo 58.1 del Estatuto de los Trabajadores); la Ley no concreta más.'),
  ('¿Qué es el nivel básico de prevención y quién lo necesita?', 'Son funciones preventivas elementales; requieren 30 o 50 horas de formación, o su equivalente (artículo 35 del Real Decreto 39/1997). Lo necesita quien asuma esas funciones, por ejemplo el empresario que se encarga personalmente de la prevención o el trabajador designado.'),
  ('¿Puede la Inspección de Trabajo pedirme los certificados de formación?', 'La Ley regula el requerimiento para subsanar deficiencias (artículo 43) y la documentación a disposición de la autoridad laboral (artículo 23). No hemos consultado ninguna lista oficial de los documentos que se piden en una visita.'),
  ('¿Qué pasa si no hago la formación después de un requerimiento de la Inspección?', 'El incumplimiento de advertencias o requerimientos previos agrava la sanción (artículo 39.3.f de la ley de infracciones y sanciones), y un requerimiento incumplido con los hechos todavía presentes lleva al acta de infracción (artículo 43.2 de la Ley 31/1995).'),
  ('¿Puedo hacer la ronda por WhatsApp o Telegram?', 'Con Quickler responde a las preguntas de la lista por WhatsApp o Telegram, con notas de voz, texto o fotos, y recibe el informe en su formato en PDF o Word. No sustituye a la persona responsable ni al técnico de prevención.'),
  ('¿Cuánto cuesta Quickler?', PRICE),
 ])

# "El problema" and "Cómo lo resuelve Quickler" (17 Dec 2026): see country_guides_es_common.es_panels for the fixed sentences.
from country_guides_es_common import es_panels
GUIDE.update(es_panels(
 ph='Si la Inspección pregunta, la prueba es lo que usted pueda enseñar',
 pt='La ley no dice cómo acreditar la formación ni cuánto conservar esa constancia: "si la Inspección pregunta por la formación, la prueba es lo que usted pueda enseñar". La formación se da al contratar, se repite cuando cambian las funciones, la tecnología o los equipos, y no puede costar nada al trabajador (artículo 19.2). El problema es reunir, sesión a sesión, quién asistió, qué se explicó y qué papeles se entregaron.',
 sh='Deje cada sesión de formación y cada entrega de información anotada',
 s1='Cree el Check de la sesión con la lista de esta guía: fecha, tema, duración, quién la impartió, si fue en jornada, asistentes, documentos entregados y, por persona, si recibió la información de riesgos antes de empezar.',
 s2='Envíelo ahora a quien imparte o coordina la sesión, o repítalo en los días que elija para las altas y los cambios de puesto.',
 s3='La persona dice el tema y los asistentes con una nota de voz y manda una foto de la hoja de asistencia firmada y de los documentos entregados.',
 s4='El Registro guarda cada sesión con su fecha, su tema, los asistentes y la foto de la hoja firmada, quién la envió y cuándo, y se puede descargar por persona.',
 s5='Comparta el Enlace con quien lo pida o descargue el PDF o el Word.',
 no='No imparte la formación, no decide qué formación necesita cada puesto y no habla en nombre de la Inspección de Trabajo.',
))
