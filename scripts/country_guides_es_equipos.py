# Spanish law guide: equipos de trabajo, comprobaciones, mantenimiento y formación (Real Decreto 1215/1997), 5 Dec 2026.
# Reviewed notes: areas/website/country-notes/es-equipos-de-trabajo-comprobaciones.md, change log es-l1-review-equipos.md.
# Sources: RD 1215/1997, Ley 31/1995, RD 39/1997, RDL 5/2000, RD 809/2021, RD 88/2013 (ITC AEM 1), RD 837/2003 (ITC MIE-AEM-4)
# as on boe.es on 5 Dec 2026.
from country_guides_es_common import base, PRICE, PRL, gl, il, boe, ol, ul, p, a

RD1215 = boe('BOE-A-1997-17824', 'Real Decreto 1215/1997')
LEY = boe('BOE-A-1995-24292', 'Ley 31/1995')
RSP = boe('BOE-A-1997-1853', 'Real Decreto 39/1997')
LISOS = boe('BOE-A-2000-15060', 'Ley sobre Infracciones y Sanciones en el Orden Social (Real Decreto Legislativo 5/2000)')
RD809 = boe('BOE-A-2021-16407', 'Real Decreto 809/2021')
RD88 = boe('BOE-A-2013-1969', 'Real Decreto 88/2013 (ITC AEM 1)')
RD837 = boe('BOE-A-2003-14327', 'Real Decreto 837/2003 (ITC MIE-AEM-4)')
GINC = gl('mantenimiento-proteccion-contra-incendios')
GFOR = gl('formacion-e-informacion-prl-trabajadores')
GCOO = gl('coordinacion-de-actividades-empresariales')

GUIDE = base('equipos-de-trabajo-comprobaciones-rd-1215',
 title='Equipos de trabajo y carretillas: comprobaciones, mantenimiento y formación (RD 1215/1997) | Quickler',
 desc='Qué exige el Real Decreto 1215/1997 a una pequeña empresa: comprobaciones de equipos, quién las hace, cuánto se conservan, formación de quien conduce una carretilla y sanciones. Con ejemplo y 20 preguntas frecuentes.',
 h1='Equipos de trabajo y carretillas: qué hay que comprobar, quién y cuánto se guarda.',
 lede='El Real Decreto 1215/1997 obliga al empresario a poner a disposición de sus trabajadores equipos adecuados, mantenerlos seguros y comprobarlos. Esta guía recoge, con el artículo en cada caso, qué comprobaciones pide, qué plazos fija y cuáles no, quién debe hacerlas, qué formación necesita quien conduce una carretilla y qué se conserva. Esto es una guía práctica, no asesoramiento jurídico.',
 take=['Haga un inventario de los equipos de trabajo (carretillas, escaleras, sierras, compresores, andamios) y tenga a mano el manual de cada uno (artículos 3.5 y 5.2).',
  'Compruebe el equipo tras instalarlo, tras cada montaje en un nuevo lugar y después de un accidente, una transformación o mucho tiempo sin uso (artículos 4.1 y 4.2).',
  'Fije por escrito el plazo de las comprobaciones periódicas: el artículo 4 no da cifra, así que sale de la norma específica del equipo, del fabricante y de su evaluación de riesgos (artículos 3.5, 4.2 y 4.5).',
  'Encargue las comprobaciones a personal competente, documente el resultado y conserve el registro durante toda la vida útil del equipo (artículos 4.3 y 4.4).',
  'Reserve la carretilla a trabajadores con formación específica para la conducción segura; el real decreto no habla de ningún carné (anexo II, apartado 2.1).',
  'Con Quickler hace la ronda por WhatsApp o Telegram, con notas de voz y fotos, y recibe la ficha de cada equipo en su formato.'],
 panels=[
  ('Qué exige la norma', p(
     'Un equipo de trabajo es "cualquier máquina, aparato, instrumento o instalación utilizado en el trabajo" (artículo 2.a). Entran la carretilla elevadora, la escalera de mano, la sierra, el taladro, el compresor, la plataforma elevadora o el andamio.',
     'El empresario debe poner a disposición de los trabajadores equipos adecuados al trabajo, que cumplan la normativa que les sea de aplicación y las condiciones del anexo I (artículo 3.1), y mantenerlos en condiciones de seguridad durante todo el tiempo de utilización, teniendo en cuenta las instrucciones del fabricante (artículo 3.5). La Ley 31/1995 recoge el mismo deber en su artículo 17.1.'),
     ul(['<strong>Comprobaciones (artículo 4).</strong> Una inicial, tras la instalación y antes de la primera puesta en marcha, y otra después de cada montaje en un nuevo lugar, para los equipos "cuya seguridad dependa de sus condiciones de instalación" (4.1). Periódicas, para los equipos expuestos a influencias que puedan deteriorarlos y crear situaciones peligrosas (4.2, primer párrafo). Y adicionales tras acontecimientos excepcionales como transformaciones, accidentes, fenómenos naturales o falta prolongada de uso (4.2, segundo párrafo).',
      '<strong>Quién las hace.</strong> "Personal competente" (4.3).',
      '<strong>Qué se conserva.</strong> Los resultados se documentan, están a disposición de la autoridad laboral y se conservan "durante toda la vida útil de los equipos" (4.4).',
      '<strong>Plazos.</strong> El artículo 4 no fija plazos en meses ni en años. El plazo sale de la normativa específica del equipo (artículo 4.5), de las instrucciones del fabricante y de su evaluación de riesgos. Las escaleras de mano "se revisarán periódicamente" (anexo II, 4.2.5), también sin cifra.',
      '<strong>Carretillas y demás equipos automotores.</strong> Solo los conducen trabajadores con "formación específica para la conducción segura" (anexo II, apartado 2.1). El real decreto no habla de ningún carné.']),
     p('Fuentes: ' + RD1215 + ' (artículos 2 a 4 y anexo II) y ' + LEY + ' (artículo 17).')),
  ('Quién está obligado', p(
     'El deber es del empresario (artículos 3 y 4 del Real Decreto 1215/1997; artículos 14.2 y 17.1 de la Ley 31/1995). No hay un número mínimo de trabajadores. Se aplica a cualquier equipo "que se ponga a disposición de los trabajadores" (artículo 3.1), sea propio, alquilado o prestado.'),
     ul(['<strong>Equipos que se usan fuera de la empresa.</strong> Deben ir acompañados de una prueba material de la última comprobación (artículo 4.4, segundo párrafo). Por ejemplo, la escalera o el andamio que se lleva a una obra o a casa de un cliente.',
      '<strong>Equipos alquilados o del cliente.</strong> El empresario que los pone en manos de sus trabajadores responde de que cumplan las condiciones de seguridad (artículo 3.1). Si coinciden varias empresas en el mismo centro, se aplica la coordinación de actividades empresariales (artículo 24 de la Ley 31/1995; ' + GCOO + ').',
      '<strong>Fabricantes, importadores y suministradores.</strong> Deben asegurar que la maquinaria y los equipos no sean fuente de peligro si se instalan y utilizan en las condiciones, forma y para los fines que ellos recomiendan, y deben facilitar la información para su uso correcto; el empresario, a su vez, debe pedirla (artículo 41.1 de la Ley 31/1995). Por eso conviene guardar el manual y la declaración de conformidad del equipo junto con sus comprobaciones.']),
     p('Fuentes: ' + RD1215 + ' (artículos 3 y 4) y ' + LEY + ' (artículos 14, 17, 24 y 41).')),
  ('Cuándo y con qué frecuencia', p('<strong>Qué dice el artículo 4:</strong>'),
     '<table><thead><tr><th>Momento</th><th>Qué se hace</th><th>Artículo</th></tr></thead><tbody>'
     '<tr><td>Tras instalar y antes de la primera puesta en marcha</td><td>Comprobación inicial, si la seguridad del equipo depende de su instalación</td><td>4.1</td></tr>'
     '<tr><td>Después de cada montaje en un nuevo lugar</td><td>Nueva comprobación, "con objeto de asegurar la correcta instalación y el buen funcionamiento"</td><td>4.1</td></tr>'
     '<tr><td>Periódicamente</td><td>Comprobaciones y, en su caso, pruebas, si el equipo está expuesto a influencias que puedan deteriorarlo y crear situaciones peligrosas</td><td>4.2</td></tr>'
     '<tr><td>Tras acontecimientos excepcionales</td><td>Comprobaciones adicionales tras transformaciones, accidentes, fenómenos naturales o falta prolongada de uso</td><td>4.2</td></tr>'
     '</tbody></table>',
     p('El texto no dice "cada seis meses" ni "cada año". Para saber cuándo le toca a su equipo, mire por este orden:'),
     ol(['<strong>La normativa específica del equipo.</strong> El artículo 4.5 dice que los requisitos y condiciones de las comprobaciones "se ajustarán a lo dispuesto en la normativa específica que les sea de aplicación". Algunas normas de seguridad industrial fijan plazos propios, como se ve en la tabla siguiente.',
      '<strong>Las instrucciones del fabricante.</strong> El mantenimiento se hace "teniendo en cuenta las instrucciones del fabricante o, en su defecto, las características de estos equipos, sus condiciones de utilización y cualquier otra circunstancia normal o excepcional que pueda influir en su deterioro o desajuste" (artículo 3.5).',
      '<strong>Su evaluación de riesgos y su criterio técnico.</strong> Si el equipo no tiene norma específica, el plazo lo fija usted, y conviene dejar escrito por qué (' + PRL + ').']),
     p('<strong>Plazos que sí fijan algunas normas específicas:</strong>'),
     '<table><thead><tr><th>Equipo</th><th>Plazo</th><th>Norma</th></tr></thead><tbody>'
     '<tr><td>Equipos a presión, como el calderín de un compresor</td><td>Depende de la categoría del equipo y del grupo de fluido (ver el ejemplo práctico)</td><td>Real Decreto 809/2021, anexo III, tabla 1</td></tr>'
     '<tr><td>Extintores</td><td>Pruebas de nivel C cada cinco años por empresas mantenedoras habilitadas; vida útil de veinte años desde la fabricación</td><td>Misma tabla, nota 1.ª</td></tr>'
     '<tr><td>Ascensores</td><td>Inspección periódica por organismo de control cada dos años en edificios de uso industrial y de pública concurrencia, cada cuatro años en edificios de más de veinte viviendas o con más de cuatro plantas servidas, y cada seis años en los demás</td><td>ITC AEM 1, apartado 11.2.1</td></tr>'
     '<tr><td>Grúas móviles autopropulsadas</td><td>Inspección cada tres años hasta los seis años de antigüedad, cada dos años entre seis y diez, y cada año a partir de diez o si no se acredita la fecha de fabricación</td><td>ITC MIE-AEM-4, apartado 6</td></tr>'
     '</tbody></table>',
     p('Sobre extintores y protección contra incendios, vea ' + GINC + '.',
       '<strong>Comprobación antes de cada uso.</strong> El anexo II, apartado 1.4, dice que "antes de utilizar un equipo de trabajo se comprobará que sus protecciones y condiciones de uso son las adecuadas y que su conexión o puesta en marcha no representa un peligro para terceros", y que los equipos "dejarán de utilizarse si se producen deterioros, averías u otras circunstancias que comprometan la seguridad de su funcionamiento". Se hace cada vez que se va a usar el equipo. El texto no dice quién la hace.',
       'Fuentes: ' + RD1215 + ' (artículos 3.5 y 4, anexo II 1.4); ' + RD809 + ' (anexo III, tabla 1); ' + RD88 + '; ' + RD837 + '.')),
  ('Escaleras de mano, andamios, carretillas y equipos móviles', p('<strong>Escaleras de mano y andamios (anexo II, apartado 4)</strong>'),
     ul(['<strong>Escaleras de mano.</strong> "Se revisarán periódicamente" y se prohíbe usar escaleras de madera pintadas, porque la pintura dificulta ver los defectos (4.2.5). Está prohibido usar escaleras de construcción improvisada y no se usan escaleras, sobre todo de más de cinco metros, de cuya resistencia no se tengan garantías (4.2.4). No hay plazo en meses.',
      '<strong>Andamios, inspección y montaje.</strong> Los inspecciona una persona con formación universitaria o profesional que la habilite para ello, antes de ponerlos en servicio, después periódicamente, y tras cualquier modificación, periodo sin uso, exposición a la intemperie, sacudida sísmica u otra circunstancia que haya podido afectar a su resistencia o estabilidad (4.3.8). El montaje, desmontaje o modificación sustancial se hace bajo la dirección de una persona con esa misma formación (4.3.7).',
      '<strong>Alternativa.</strong> Si el andamio no necesita plan de montaje, tanto el montaje (4.3.7) como la inspección (4.3.8) pueden dirigirlos también una persona con más de dos años de experiencia certificada por el empresario y formación preventiva, como mínimo, de nivel básico (artículo 35.1 del Real Decreto 39/1997).',
      '<strong>Plan de montaje, de utilización y de desmontaje.</strong> Lo hace una persona con formación universitaria que la habilite (4.3.3). Es obligatorio, entre otros, en plataformas suspendidas de nivel variable y plataformas elevadoras sobre mástil; andamios de elementos prefabricados de más de seis metros de altura o con vanos de más de ocho metros entre apoyos (salvo los de borriquetas); andamios en azoteas, tejados o estructuras cuyo apoyo esté a más de 24 metros del suelo; y torres móviles cuando se trabaja a más de seis metros. Si el andamio tiene marcado CE, el plan puede sustituirse por las instrucciones del fabricante, salvo que se monte o use de forma no prevista en ellas.']),
     p('<strong>Carretillas y equipos móviles</strong>'),
     ul(['<strong>Vuelco (anexo I, 2.1.e).</strong> Las carretillas elevadoras ocupadas por uno o varios trabajadores deben estar acondicionadas para limitar el riesgo de vuelco, con medidas como una cabina, una estructura que impida el vuelco, una estructura que deje espacio suficiente al trabajador si vuelca, o una estructura que lo mantenga en el asiento.',
      '<strong>Equipos móviles automotores (anexo I, 2.1.f).</strong> Si su desplazamiento puede suponer un riesgo, deben tener, entre otros, medios para impedir una puesta en marcha no autorizada, dispositivo de frenado y parada, dispositivos que mejoren la visibilidad cuando haga falta, iluminación si se usan de noche o en lugares oscuros, y medios de extinción si hay riesgo de incendio y no los hay cerca.',
      '<strong>Señalización acústica (anexo I, 2.1.g).</strong> Los equipos que por su movilidad o la de sus cargas puedan suponer un riesgo para quien esté cerca deben llevarla.',
      '<strong>Carga nominal (anexo I, 2.2.b).</strong> En las máquinas de elevación de cargas debe figurar de forma claramente visible la carga nominal y, en su caso, una placa de carga para cada configuración; los accesorios de elevación se marcan para identificar sus características esenciales.',
      '<strong>Conducción (anexo II, 2.1).</strong> "La conducción de equipos de trabajo automotores estará reservada a los trabajadores que hayan recibido una formación específica para la conducción segura de esos equipos de trabajo."',
      '<strong>Circulación (anexo II, 2.2 a 2.5).</strong> Normas de circulación en la zona de trabajo, medidas para que no haya trabajadores a pie en la zona de los equipos automotores, acompañantes solo en emplazamientos seguros acondicionados para ello, y nada de motores de combustión en zonas sin aire suficiente.',
      '<strong>Elevar personas (anexo II, 3.1.b).</strong> Elevar trabajadores solo está permitido con equipos y accesorios previstos para ello. Excepcionalmente puede usarse otro equipo, tomando las medidas pertinentes y con vigilancia adecuada; mientras haya trabajadores elevados, el puesto de mando debe estar ocupado en todo momento, con un medio de comunicación seguro y la evacuación prevista. Subir a una persona en las horquillas de una carretilla, que no es un equipo previsto para ello, solo cabe en ese supuesto excepcional.',
      '<strong>Plazo de revisión de la carretilla.</strong> El real decreto no lo fija. Siga las instrucciones del fabricante y su evaluación de riesgos. No se ha encontrado una norma estatal con plazos para carretillas.']),
     p('Fuentes: ' + RD1215 + ' (anexo I, apartados 2.1 y 2.2; anexo II, apartados 2, 3 y 4) y ' + RSP + ' (artículo 35).')),
  ('Lo que dice el real decreto, en sus propias palabras', ul([
     '<strong>Artículo 3.1.</strong> El empresario "adoptará las medidas necesarias para que los equipos de trabajo que se pongan a disposición de los trabajadores sean adecuados al trabajo que deba realizarse y convenientemente adaptados al mismo".',
     '<strong>Artículo 3.4, segundo párrafo.</strong> Cuando el uso del equipo requiera "un particular conocimiento", el empresario reservará su utilización "a los trabajadores designados para ello".',
     '<strong>Artículo 3.5, segundo párrafo.</strong> "Las operaciones de mantenimiento, reparación o transformación de los equipos de trabajo cuya realización suponga un riesgo específico para los trabajadores sólo podrán ser encomendadas al personal especialmente capacitado para ello."',
     '<strong>Artículo 4.3.</strong> "Las comprobaciones serán efectuadas por personal competente."',
     '<strong>Artículo 4.4.</strong> "Los resultados de las comprobaciones deberán documentarse y estar a disposición de la autoridad laboral. Dichos resultados deberán conservarse durante toda la vida útil de los equipos."',
     '<strong>Artículo 5.</strong> El empresario debe garantizar que los trabajadores y sus representantes reciban "una formación e información adecuadas" sobre los riesgos del uso de los equipos (5.1). La información, "preferentemente por escrito", recoge como mínimo las condiciones y forma correcta de uso según el fabricante y las situaciones anormales y peligrosas previsibles, y "la documentación informativa facilitada por el fabricante estará a disposición de los trabajadores" (5.2). Sobre la formación en general, vea ' + GFOR + '.',
     '<strong>Anexo II, 1.3.</strong> "Los equipos de trabajo no deberán utilizarse de forma o en operaciones o en condiciones contraindicadas por el fabricante. Tampoco podrán utilizarse sin los elementos de protección previstos para la realización de la operación de que se trate." Un uso no previsto por el fabricante exige antes una evaluación de riesgos y las medidas para eliminarlos o controlarlos.',
     '<strong>Anexo II, 1.14.</strong> El mantenimiento, ajuste, desbloqueo, revisión o reparación que pueda suponer un peligro se hace con el equipo parado o desconectado, tras comprobar que no quedan energías residuales peligrosas y con medidas para evitar una puesta en marcha accidental.',
     '<strong>Anexo II, 1.15.</strong> "Cuando un equipo de trabajo deba disponer de un diario de mantenimiento, éste permanecerá actualizado."']),
     p('Fuente: ' + RD1215 + ' (artículos 3 a 5, anexo II).')),
  ('Qué debe constar en una comprobación', p('El real decreto no fija un formulario. A partir de lo que sí dice, una comprobación completa recoge:'),
     ol(['<strong>Identificación del equipo:</strong> tipo, marca, modelo, número de serie, ubicación y fecha de puesta en servicio (útil para la "vida útil" del artículo 4.4).',
      '<strong>Documentación:</strong> marcado CE o documentación de conformidad, y manual del fabricante a disposición de los trabajadores (artículo 5.2).',
      '<strong>Condiciones generales del anexo I, apartado 1:</strong> órganos de accionamiento visibles, identificables y fuera de las zonas peligrosas; puesta en marcha solo por una acción voluntaria; parada total y, si hace falta, parada de emergencia; resguardos sólidos que no sea fácil anular; iluminación; separación de las fuentes de energía; advertencias y señalización; protección frente al contacto eléctrico; limitación de ruido y vibraciones.',
      '<strong>Condiciones de utilización del anexo II, apartado 1:</strong> sin sobrecargas, estable, usado según el fabricante.',
      '<strong>Mantenimiento:</strong> fecha del último, qué se hizo, quién lo hizo y diario al día si el equipo debe tenerlo.',
      '<strong>Puntos específicos:</strong> en elevación de cargas, carga nominal visible y accesorios marcados y en buen estado; en carretillas, protección contra el vuelco, frenos, avisador acústico y luces; en escaleras, apoyos antideslizantes, peldaños, que no sea de madera pintada y que las de tijera tengan el elemento que impide su apertura (anexo I, 1.6).',
      '<strong>Resultado:</strong> apto, apto con reservas o no apto y retirado; defectos y plazo de reparación; quién comprueba y por qué es competente.',
      '<strong>Firma y fecha.</strong> Se conserva durante toda la vida útil del equipo (artículo 4.4).']),
     p('Fuente: ' + RD1215 + ' (artículos 4 y 5, anexo I y anexo II).')),
  ('Quién es competente', ul([
     '<strong>"Personal competente".</strong> El artículo 4.3 no define quién lo es ni exige una titulación. La competencia debe ser la que pida el equipo y, si la hay, su normativa específica (por ejemplo, organismos de control y empresas instaladoras en equipos a presión, u organismos de control en ascensores). Decida quién es y deje constancia de por qué: formación, experiencia y, si procede, habilitación.',
     '<strong>Mantenimiento, reparación o transformación con riesgo específico.</strong> Personal "especialmente capacitado" (artículo 3.5; artículo 17.1.b de la Ley 31/1995).',
     '<strong>Usos que requieren un conocimiento particular.</strong> Trabajadores designados (artículo 3.4).',
     '<strong>Conducción de equipos automotores.</strong> Formación específica para la conducción segura (anexo II, 2.1).',
     '<strong>Andamios.</strong> Inspección por persona con formación universitaria o profesional que la habilite (4.3.8); plan por persona con formación universitaria (4.3.3); montaje bajo la dirección de persona con formación universitaria o profesional, por trabajadores con formación adecuada y específica (4.3.7). La alternativa de más de dos años de experiencia con nivel básico cubre 4.3.7 y 4.3.8 cuando no hace falta plan de montaje.',
     '<strong>Formación e información de quienes usan el equipo.</strong> Artículo 5 del real decreto, que remite a los artículos 18 y 19 de la Ley 31/1995. Los trabajadores de los apartados 4 y 5 del artículo 3 (usos reservados y mantenimiento con riesgo específico) deben recibir una formación específica adecuada (artículo 5.4).']),
     p('Fuentes: ' + RD1215 + ' (artículos 3 a 5, anexo II) y ' + LEY + ' (artículo 17).')),
  ('Ejemplo práctico (ficticio): pequeña empresa de mantenimiento de edificios', p(
     'Los datos son inventados y los cálculos se han comprobado con código. "Mantenimientos Serra" (ficticia) tiene 9 trabajadores y estos equipos: 1 carretilla elevadora de almacén, 3 escaleras de mano (dos de tijera y una extensible), 1 sierra de mesa y 1 compresor de aire. Sigue un plan propio, con plazos decididos por la empresa a partir del manual y de su evaluación (no son plazos legales):'),
     ul(['<strong>Carretilla.</strong> Comprobación antes de cada uso por el conductor formado (3 minutos, 250 días laborables al año), revisión mensual de 20 minutos y revisión anual de 90 minutos por la empresa de mantenimiento del fabricante. Total: 250 + 12 + 1 = 263 comprobaciones registradas. Tiempo: 250 × 3 + 12 × 20 + 1 × 90 = 750 + 240 + 90 = 1.080 minutos, es decir, 18 horas al año.',
      '<strong>Escaleras.</strong> Revisión trimestral de 10 minutos cada una (3 escaleras × 4 = 12 revisiones, 120 minutos, 2 horas).',
      '<strong>Sierra de mesa.</strong> Comprobación mensual de resguardos y parada de emergencia, 10 minutos × 12 = 120 minutos (2 horas).',
      '<strong>Total de tiempo de comprobación,</strong> incluida la revisión anual externa de la carretilla: 1.320 minutos, es decir, 22 horas al año.',
      '<strong>Compresor.</strong> Se rige por la normativa de equipos a presión. En el anexo III, tabla 1, del Real Decreto 809/2021 la periodicidad depende de la categoría del equipo y del grupo de fluido, que se determinan según el Real Decreto 709/2015 (no consultado). La empresa instaladora o el organismo de control que haga las inspecciones le indicará la categoría; aquí no se calcula.']),
     p('<strong>Formación.</strong> Solo el conductor designado maneja la carretilla, con formación específica para la conducción segura (anexo II, 2.1); los demás tienen prohibido usarla. La formación queda anotada en la ficha de cada trabajador.',
       '<strong>Registro.</strong> Una hoja por equipo con fecha, comprobación realizada, resultado y firma; manuales del fabricante a disposición de los trabajadores (artículo 5.2); conservación durante toda la vida útil del equipo (artículo 4.4). Si una escalera se deteriora o se le ve un defecto, deja de usarse en el acto (anexo II, 1.4) y se retira de forma que nadie pueda usarla (anexo II, 1.16).',
       'Fuentes: ' + RD1215 + ' (artículos 4 y 5, anexo II) y ' + RD809 + ' (anexo III, tabla 1).')),
  ('Pequeñas empresas', ul([
     '<strong>No hay exención por tamaño.</strong> Una empresa con un solo trabajador y una escalera ya debe tener una escalera adecuada y revisarla (anexo II, 4.2.5).',
     '<strong>Con pocos equipos basta un inventario sencillo,</strong> una hoja por equipo y un calendario de revisiones, con el manual a mano.',
     '<strong>Equipo alquilado.</strong> Pida al arrendador la documentación de mantenimiento y de comprobaciones, y compruébelo antes de usarlo (anexo II, 1.4).',
     '<strong>Equipos comunes en el mismo centro.</strong> Si varias empresas los usan, aplique la coordinación de actividades empresariales (artículo 24 de la Ley 31/1995; ' + GCOO + ').',
     '<strong>Prevención asumida por el empresario.</strong> Puede asumir personalmente la actividad preventiva, salvo la vigilancia de la salud, si se cumplen a la vez las cuatro condiciones del artículo 11.1 del Real Decreto 39/1997: hasta diez trabajadores (o hasta veinticinco con un único centro de trabajo), actividades no incluidas en su anexo I, desarrollar de forma habitual su actividad profesional en el centro de trabajo y capacidad para las funciones que asume. Aun así, las comprobaciones de los equipos las debe hacer personal competente.']),
     p('Fuentes: ' + RD1215 + '; ' + RSP + ' (artículo 11); ' + LEY + ' (artículo 24).')),
  ('Qué revisa la Inspección de Trabajo', p(
     'Si el inspector comprueba una infracción, requiere al empresario por escrito para que la subsane en un plazo, sin perjuicio de proponer la sanción que corresponda (artículo 43 de la Ley 31/1995). Si aprecia un riesgo grave e inminente, puede ordenar la paralización inmediata de los trabajos (artículo 44). En la visita comunica su presencia al empresario y al comité de seguridad y salud, al delegado de prevención o, en su defecto, a los representantes de los trabajadores, salvo que considere que eso perjudica su actuación (artículo 40.2). En materia de equipos, a partir de los textos leídos, lo previsible es que mire:'),
     ul(['El inventario de equipos y sus manuales.',
      'Los resultados de las comprobaciones, documentados y a disposición de la autoridad laboral (artículo 4.4).',
      'Quién hace las comprobaciones y por qué es competente (artículo 4.3).',
      'La formación e información de los usuarios (artículo 5).',
      'Que los conductores de carretillas tengan formación específica (anexo II, 2.1).',
      'Resguardos, parada de emergencia, señalización y protección frente a atrapamientos, vuelcos y caídas de altura (anexo I).',
      'Que las escaleras de mano estén en buen estado y se usen bien (anexo II, apartado 4.2).',
      'Equipos averiados que sigan en uso o con las protecciones anuladas (anexo II, 1.3, 1.4 y 1.16).']),
     p('La obligación de documentar y conservar las comprobaciones está en el artículo 4.4 del Real Decreto 1215/1997. El artículo 23 de la Ley 31/1995 añade la documentación general (plan de prevención, evaluación de riesgos, planificación), que el inspector también puede pedir.',
       'Fuentes: ' + LEY + ' (artículos 23, 40, 43 y 44) y ' + RD1215 + ' (artículos 4 y 5, anexos I y II).')),
  ('Registros y conservación', p(
     'El artículo 4.4 obliga a documentar los resultados de las comprobaciones, a tenerlos a disposición de la autoridad laboral y a conservarlos durante toda la vida útil del equipo, no solo hasta la siguiente comprobación. Los equipos que se usan fuera de la empresa llevan una prueba material de la última comprobación. Los que deben tener diario de mantenimiento lo mantienen al día (anexo II, 1.15). El manual del fabricante debe estar a disposición de los trabajadores (artículo 5.2).',
     'Fuente: ' + RD1215 + ' (artículos 4.4 y 5.2, anexo II 1.15).')),
  ('Sanciones', ul([
     '<strong>Artículo 12.16.b.</strong> Es grave el incumplimiento de la normativa de prevención que cree un riesgo grave para la integridad física o la salud de los trabajadores, en particular en materia de "diseño, elección, instalación, disposición, utilización y mantenimiento de los lugares de trabajo, herramientas, maquinaria y equipos".',
     '<strong>Artículo 12.8.</strong> Es grave incumplir las obligaciones de formación e información suficiente y adecuada sobre los riesgos del puesto y las medidas preventivas.',
     '<strong>Artículo 12.16.f.</strong> Medidas de protección colectiva o individual: grave si crea un riesgo grave.',
     '<strong>Artículos 11.4 y 11.5.</strong> Son leves los incumplimientos sin trascendencia grave para la integridad física o la salud, y los puramente formales o documentales no tipificados como graves o muy graves.',
     '<strong>Artículo 13.10.</strong> Es muy grave no adoptar medidas preventivas cuando de ello se derive un riesgo grave e inminente. <strong>Artículo 13.3:</strong> es muy grave no paralizar los trabajos cuando lo requiere la Inspección, o reanudarlos sin haber subsanado la causa.']),
     p('<strong>Multas en prevención de riesgos laborales (artículo 40.2):</strong>'),
     '<table><thead><tr><th>Calificación</th><th>Grado mínimo</th><th>Grado medio</th><th>Grado máximo</th></tr></thead><tbody>'
     '<tr><td>Leve</td><td>45 a 485 €</td><td>486 a 975 €</td><td>976 a 2.450 €</td></tr>'
     '<tr><td>Grave</td><td>2.451 a 9.830 €</td><td>9.831 a 24.585 €</td><td>24.586 a 49.180 €</td></tr>'
     '<tr><td>Muy grave</td><td>49.181 a 196.745 €</td><td>196.746 a 491.865 €</td><td>491.866 a 983.736 €</td></tr>'
     '</tbody></table>',
     p('<strong>Graduación (artículo 39.3):</strong> peligrosidad de la actividad, carácter permanente o transitorio de los riesgos, gravedad de los daños producidos o que pudieron producirse, número de trabajadores afectados, medidas de protección e instrucciones del empresario, incumplimiento de advertencias o requerimientos previos, desatención de las propuestas del servicio de prevención, los delegados o el comité, y conducta general del empresario. El acta debe explicar los criterios aplicados; si no se considera relevante ninguno, la sanción va en el grado mínimo en su tramo inferior (39.6). La persistencia continuada de la infracción se sanciona en el máximo de su calificación (39.7).',
       'El artículo 12.16 solo se aplica si hay riesgo grave; si no, el incumplimiento puede encajar en el 11.4 (leve). La calificación de cada caso la decide la Inspección. Los equipos con normativa de seguridad industrial (equipos a presión, ascensores, grúas) pueden tener además su propio régimen sancionador, que esta guía no trata.',
       'Fuente: ' + LISOS + ' (artículos 11, 12, 13, 39 y 40).')),
  ('Errores frecuentes', ol([
     'No comprobar el equipo tras trasladarlo o montarlo en otro sitio (artículo 4.1).',
     'No hacer comprobaciones adicionales tras un accidente, una transformación o mucho tiempo sin uso (artículo 4.2).',
     'Guardar cada comprobación solo hasta la siguiente, en lugar de toda la vida útil del equipo (artículo 4.4).',
     'Encargar las comprobaciones a alguien sin la competencia que pide el equipo (artículo 4.3), o una reparación con riesgo específico a quien no está especialmente capacitado (artículo 3.5).',
     'Dejar que cualquiera conduzca la carretilla (anexo II, 2.1).',
     'Usar el equipo sin resguardos o con las protecciones anuladas (anexo II, 1.3, y anexo I, 1.8.c).',
     'Usar escaleras de madera pintadas, improvisadas o de más de cinco metros sin garantías de resistencia (anexo II, 4.2.4 y 4.2.5).',
     'Subir a personas con la carretilla o en las horquillas sin los medios previstos (anexo II, 3.1.b).',
     'No tener el manual del fabricante a disposición de los trabajadores (artículo 5.2).',
     'Seguir usando un equipo averiado (anexo II, 1.4).',
     'Hacer el mantenimiento con el equipo en marcha o sin impedir su puesta en marcha (anexo II, 1.14).'])),
  ('Formato y plantilla', p(
     'El artículo 4.4 pide que los resultados se documenten, pero no fija modelo ni forma. Sirve una hoja por equipo, en papel o en formato electrónico. Los equipos que se usan fuera de la empresa llevan una prueba material de la última comprobación (artículo 4.4, segundo párrafo); por ejemplo, una etiqueta o un certificado con fecha en el propio equipo. Los equipos que deben tener diario de mantenimiento lo mantienen al día (anexo II, 1.15).',
     'Fuente: ' + RD1215 + ' (artículo 4.4, anexo II 1.15).')),
  ('Normas relacionadas', ul([
     '<strong>Evaluación de riesgos y planificación:</strong> ' + PRL + '.',
     '<strong>Formación e información:</strong> ' + GFOR + '.',
     '<strong>Coordinación de actividades empresariales:</strong> ' + GCOO + '.',
     '<strong>Protección contra incendios (extintores):</strong> ' + GINC + '.',
     '<strong>Equipos a presión:</strong> ' + RD809 + ' (anexo III).',
     '<strong>Ascensores:</strong> ' + RD88 + '.',
     '<strong>Grúas móviles autopropulsadas:</strong> ' + RD837 + '.',
     '<strong>Otras normas:</strong> manipulación manual de cargas, Real Decreto 487/1997; equipos de protección individual, Real Decreto 773/1997; lugares de trabajo, Real Decreto 486/1997; comercialización y puesta en servicio de máquinas, Real Decreto 1644/2008; riesgo eléctrico, Real Decreto 614/2001. Esta guía no las detalla.'])),
  ('La lista de preguntas para su ficha de inspección', p('Estas preguntas sirven de plantilla para la ronda. En cada pregunta de Sí o No, Sí es la buena respuesta. Elija N/A si la pregunta no aplica.'),
     p('<strong>Identificación y documentación</strong>'),
     ol(['Equipo: tipo, marca, modelo, número de serie, ubicación, fecha de puesta en servicio.',
      '¿Tiene marcado CE o documentación de conformidad? ¿Está disponible el manual del fabricante?',
      '¿Le afecta alguna normativa específica (equipos a presión, ascensores, grúas, otra)?'], 1),
     p('<strong>Comprobaciones</strong>'),
     ol(['Comprobación inicial (si su seguridad depende de la instalación): fecha, quién la hizo, resultado.',
      'Comprobaciones periódicas: periodicidad adoptada y por qué, última fecha, próxima fecha.',
      'Comprobaciones adicionales tras accidente, transformación, fenómeno natural o falta prolongada de uso.',
      '¿Quién hace las comprobaciones? ¿Qué competencia acredita?'], 4),
     p('<strong>Protecciones y equipos concretos</strong>'),
     ol(['Protecciones: resguardos, parada de emergencia, señalización, avisador acústico, iluminación.',
      'Escaleras: estado, apoyos antideslizantes, peldaños, tipo (no de madera pintada), revisión periódica.',
      'Carretilla: conductor autorizado con formación específica, protección contra el vuelco, frenos, luces y avisador, carga nominal visible.',
      'Andamios y trabajos en altura: plan de montaje si procede, inspección antes de la puesta en servicio y periódica.'], 8),
     p('<strong>Mantenimiento, resultado y formación</strong>'),
     ol(['Mantenimiento: diario al día, quién lo hizo, con el equipo parado.',
      'Resultado y defectos; retirada de servicio y fecha de reparación.',
      'Equipos usados fuera de la empresa: prueba material de la última comprobación.',
      'Formación e información de los usuarios del equipo.'], 12)),
  ('Hacer la ronda desde el móvil con Quickler', p(
     'Con Quickler recorre el almacén, el taller o el vehículo con el teléfono y contesta las preguntas de la lista por WhatsApp o Telegram, con notas de voz, texto o fotos del número de serie, del marcado o del defecto. Quickler prepara con ello el informe en su formato, en PDF o Word.',
     'Quickler no sustituye a la persona responsable ni al técnico competente que hace la comprobación: recoge y ordena lo que usted y su equipo dicen y fotografían. Las decisiones sobre si un equipo es seguro, los plazos y quién es competente siguen siendo suyas.')),
 ],
 faq=[
  ('¿Qué es un equipo de trabajo según la ley?', 'Cualquier máquina, aparato, instrumento o instalación utilizado en el trabajo (artículo 2.a del Real Decreto 1215/1997).'),
  ('¿Cada cuánto hay que revisar un equipo de trabajo?', 'El artículo 4 exige comprobaciones periódicas en los equipos expuestos a deterioro, pero no da cifra. El plazo sale de la normativa específica del equipo, de las instrucciones del fabricante y de su evaluación de riesgos (artículos 3.5, 4.2 y 4.5).'),
  ('¿Quién debe hacer las comprobaciones?', 'Personal competente; el real decreto no exige una titulación concreta (artículo 4.3).'),
  ('¿Hay que guardar los resultados de las comprobaciones?', 'Sí: documentados, a disposición de la autoridad laboral y durante toda la vida útil del equipo (artículo 4.4).'),
  ('¿Es obligatorio el carné de carretillero?', 'El Real Decreto 1215/1997 exige formación específica para la conducción segura de los equipos automotores (anexo II, 2.1) y no habla de ningún carné. No se ha comprobado si algún convenio colectivo pide algo más.'),
  ('¿Cada cuánto hay que revisar una carretilla elevadora?', 'El real decreto no fija plazo; siga las instrucciones del fabricante y su evaluación de riesgos (artículos 3.5 y 4.5).'),
  ('¿Qué formación necesita quien conduce una carretilla?', 'Formación específica para la conducción segura de ese equipo (anexo II, apartado 2.1).'),
  ('¿Se puede subir a una persona en las horquillas?', 'Elevar trabajadores solo está permitido con equipos previstos para ello; con otros, solo de forma excepcional, con las medidas pertinentes, vigilancia adecuada y el puesto de mando ocupado (anexo II, 3.1.b).'),
  ('¿Cada cuánto hay que revisar las escaleras de mano?', '"Periódicamente", sin cifra. Las de madera pintadas están prohibidas (anexo II, 4.2.5).'),
  ('¿Se puede trabajar subido a una escalera de mano?', 'Solo cuando, por el bajo nivel de riesgo y por las características del emplazamiento que el empresario no pueda modificar, no esté justificado usar otro equipo más seguro (anexo II, 4.1.2).'),
  ('¿A partir de qué altura hace falta protección anticaídas en una escalera?', 'Los trabajos a más de 3,5 metros, medidos desde el punto de operación al suelo, que requieran movimientos o esfuerzos peligrosos para la estabilidad del trabajador, solo se hacen con un equipo de protección individual anticaídas u otras medidas alternativas (anexo II, 4.2.3).'),
  ('¿Hay que inspeccionar los andamios?', 'Sí: una persona con formación universitaria o profesional que la habilite, antes de la puesta en servicio, periódicamente y tras modificaciones o circunstancias que puedan afectar a su resistencia o estabilidad. Si no hace falta plan de montaje, también puede hacerlo alguien con más de dos años de experiencia certificada y formación de nivel básico (anexo II, 4.3.8).'),
  ('¿Quién puede reparar o mantener un equipo cuando la tarea tiene un riesgo específico?', 'Solo personal especialmente capacitado (artículo 3.5).'),
  ('¿Cuándo hay que comprobar un equipo antes de usarlo por primera vez?', 'Cuando su seguridad depende de cómo se instala: tras instalarlo y antes de ponerlo en marcha, y después de cada montaje en un nuevo lugar (artículo 4.1).'),
  ('¿Qué pasa si el equipo lleva mucho tiempo sin usarse?', 'Hay que hacer una comprobación adicional (artículo 4.2).'),
  ('¿Debo tener el manual de las máquinas a disposición de los trabajadores?', 'Sí, la documentación del fabricante debe estar a su disposición (artículo 5.2).'),
  ('¿Puedo usar una máquina para algo distinto de lo que indica el fabricante?', 'Solo tras evaluar los riesgos y tomar medidas para eliminarlos o controlarlos (anexo II, 1.3).'),
  ('¿Qué multa hay por no revisar los equipos?', 'Si crea un riesgo grave, es infracción grave (artículo 12.16.b de la ley de infracciones y sanciones), con multa de 2.451 a 49.180 euros según el grado (artículo 40.2.b). Sin riesgo grave puede ser leve (artículo 11.4), de 45 a 2.450 euros (artículo 40.2.a).'),
  ('¿Y si un equipo se avería mientras se usa?', 'Debe dejar de utilizarse si hay deterioros, averías u otras circunstancias que comprometan su seguridad (anexo II, 1.4).'),
  ('¿Los equipos de alquiler también cuentan?', 'Sí. El empresario solo puede usar equipos que cumplan la normativa y el anexo I, y debe mantener su seguridad mientras se utilicen (artículos 3.1 y 3.5).'),
  ('¿Puedo hacer la ronda por WhatsApp o Telegram?', 'Con Quickler contesta las preguntas de la lista por WhatsApp o Telegram, con notas de voz, texto y fotos, y recibe el informe en su formato en PDF o Word. La ley no exige un formato concreto. Quickler no sustituye a la persona responsable ni al técnico competente.'),
  ('¿Cuánto cuesta Quickler?', PRICE),
 ])

# "El problema" and "Cómo lo resuelve Quickler" (17 Dec 2026): see country_guides_es_common.es_panels for the fixed sentences.
from country_guides_es_common import es_panels
GUIDE.update(es_panels(
 ph='Un plazo que el real decreto no da y un registro que dura toda la vida del equipo',
 pt='Para las comprobaciones periódicas, "el artículo 4 no da cifra, así que sale de la norma específica del equipo, del fabricante y de su evaluación de riesgos". Y el registro se conserva "durante toda la vida útil del equipo". Con carretillas, escaleras, sierras y compresores, el trabajo es acordarse de qué plazo fijó la empresa para cada equipo, quién lo comprobó y dónde quedó el resultado.',
 sh='Deje la comprobación de cada equipo en su propia ficha',
 s1='Cree un Check de ficha de equipo con la lista de esta guía: tipo, fabricante, modelo, número de serie, ubicación, plazo adoptado y por qué, última comprobación, quién la hizo y qué competencia acredita, resultado y defectos.',
 s2='Envíelo a quien hace la ronda de equipos, repetido en los días que elija, en línea con el plazo que haya fijado por escrito.',
 s3='La persona manda fotos del equipo, de sus protecciones y de la placa, y dice el resultado de la comprobación.',
 s4='Cada equipo queda con su historial de comprobaciones: fecha, quién, resultado, defectos y fecha de reparación, con las fotos, quién lo envió y cuándo.',
 s5='Comparta el Enlace con quien lo pida o descargue el PDF o una hoja de cálculo con todos los equipos.',
 no='No hace las comprobaciones, no fija el plazo de las periódicas y no habla en nombre de la autoridad laboral.',
))
