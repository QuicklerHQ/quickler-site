# Spanish law guide: protección contra incendios, mantenimiento, inspección y simulacros (RD 513/2017, RD 164/2025, Directriz Básica de Autoprotección 2026), 5 Dec 2026.
# Reviewed notes: areas/website/country-notes/es-proteccion-contra-incendios-mantenimiento.md, change log es-l1-review-incendios.md.
# Sources: RD 513/2017 (RIPCI), RD 164/2025 (RSCIEI), RD 809/2021, Orden INT/1068/2026 (Directriz Básica), RD 393/2007 y RD 524/2023,
# Ley 31/1995, RD 486/1997, RDL 5/2000, Ley 21/1992, Ley 17/2015 as on boe.es on 5 Dec 2026.
from country_guides_es_common import base, PRICE, PRL, gl, il, boe, ol, ul, p, a

RIPCI = boe('BOE-A-2017-6606', 'Real Decreto 513/2017')
RSCIEI = boe('BOE-A-2025-7190', 'Real Decreto 164/2025')
RD809 = boe('BOE-A-2021-16407', 'Real Decreto 809/2021')
DIR = boe('BOE-A-2026-21144', 'Orden INT/1068/2026 (Directriz Básica de Autoprotección)')
RD393 = boe('BOE-A-2007-6237', 'Real Decreto 393/2007')
RD524 = boe('BOE-A-2023-14679', 'Real Decreto 524/2023')
LEY = boe('BOE-A-1995-24292', 'Ley 31/1995')
RD486 = boe('BOE-A-1997-8669', 'Real Decreto 486/1997')
LISOS = boe('BOE-A-2000-15060', 'Ley sobre Infracciones y Sanciones en el Orden Social (Real Decreto Legislativo 5/2000)')
L21 = boe('BOE-A-1992-17363', 'Ley 21/1992, de Industria')
L17 = boe('BOE-A-2015-7730', 'Ley 17/2015')
GEQ = gl('equipos-de-trabajo-comprobaciones-rd-1215')
GFOR = gl('formacion-e-informacion-prl-trabajadores')
GCOO = gl('coordinacion-de-actividades-empresariales')

def table(head, rows):
    return ('<table><thead><tr>' + ''.join(f'<th>{h}</th>' for h in head) + '</tr></thead><tbody>'
            + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows) + '</tbody></table>')

T1 = table(['Equipo', 'Cada tres meses', 'Cada seis meses'], [
 ['Detección y alarma (central, alimentación, avisadores)', 'Funcionamiento con cada fuente de suministro, indicaciones de la central, baterías y conmutación en fallo de red, equipos de transmisión, avisadores luminosos y acústicos', 'Ninguna'],
 ['Pulsadores de alarma', 'Señalización', 'Ubicación, identificación, visibilidad, accesibilidad y estado'],
 ['Extintores', 'Lugar asignado, daños, adecuación al riesgo, acceso y visibilidad, instrucciones legibles, presión, partes metálicas, precintos, que no estén descargados, señalización', 'Ninguna'],
 ['Bocas de incendio equipadas (BIE)', 'Señalización, accesibilidad, presión en el manómetro, estado de lanza, válvula y manguera', 'Ninguna'],
 ['Hidrantes', 'Accesibilidad y señalización, estanquidad, tapas, roscas y juntas', 'Engrasar la tuerca de accionamiento, abrir y cerrar'],
 ['Columnas secas', 'Ninguna', 'Accesibilidad, señalización, tapas, maniobrar las llaves'],
 ['Sistemas fijos de extinción (rociadores, agua pulverizada o nebulizada, espuma, polvo, gases, aerosoles)', 'Dispositivos de descarga, estado de los componentes, manómetros, circuitos de señalización, mandos de paro y disparo, limpieza', 'Tuberías y depósitos, válvulas abiertas, suministro eléctrico a bombas'],
 ['Abastecimiento de agua', 'Inspección de todos los elementos, funcionamiento automático y manual, acumuladores y niveles', 'Válvulas, motores, alimentación eléctrica'],
 ['Control de humos y calor', 'Obstrucciones o cambios en el edificio, inspección visual', 'Activación manual, limpieza'],
])
T2 = table(['Equipo', 'Cada año', 'Cada cinco años'], [
 ['Detección y alarma', 'Maniobras programadas, versión del programa de la central, prueba individual de todos los detectores', 'Ninguna'],
 ['Pulsadores de alarma', 'Prueba de todos los pulsadores', 'Ninguna'],
 ['Extintores', 'Programa anual de la norma UNE 23120', 'Prueba de nivel C (timbrado)'],
 ['BIE', 'Inspección y mantenimiento anual (UNE-EN 671-3)', 'Operaciones quinquenales sobre la manguera (UNE-EN 671-3)'],
 ['Hidrantes', 'Estanquidad de los tapones', 'Cambio de las juntas de los racores'],
 ['Columnas secas', 'Ninguna', 'Prueba de la instalación en condiciones de recepción'],
 ['Sistemas fijos de extinción', 'Respuesta a la activación manual y automática, suministro de agua, cantidad o estado del agente', 'Prueba de estanqueidad de la sala en gases y aerosoles, ensayo de la espuma'],
 ['Abastecimiento de agua', 'Reserva de agua, filtros, baterías, curvas de abastecimiento', 'Ninguna'],
 ['Control de humos y calor', 'Funcionamiento en activación y reposo, tiempo de respuesta, alimentación, engrase', 'Ninguna'],
])
TS = table(['Calificación', 'Grado mínimo', 'Grado medio', 'Grado máximo'], [
 ['Leve', '45 a 485 euros', '486 a 975 euros', '976 a 2.450 euros'],
 ['Grave', '2.451 a 9.830 euros', '9.831 a 24.585 euros', '24.586 a 49.180 euros'],
 ['Muy grave', '49.181 a 196.745 euros', '196.746 a 491.865 euros', '491.866 a 983.736 euros'],
])

GUIDE = base('mantenimiento-proteccion-contra-incendios',
 title='Protección contra incendios: mantenimiento, inspección y simulacros (RD 513/2017 y Directriz de Autoprotección 2026) | Quickler',
 desc='Qué exige la ley a una pequeña empresa en protección contra incendios: mantenimiento cada tres meses, seis meses, un año y cinco años, inspección, actas, simulacros y sanciones. Con la nueva Directriz Básica de Autoprotección de octubre de 2026.',
 h1='Protección contra incendios: qué se revisa, quién, cada cuánto y qué se guarda.',
 lede='Los extintores, detectores, bocas de incendio y demás instalaciones se mantienen según el anexo II del Real Decreto 513/2017, y el titular debe pedir la inspección periódica cuando corresponda. Desde el 11 de octubre de 2026 los planes de autoprotección y los simulacros se rigen por una nueva Directriz Básica, y el Real Decreto 393/2007 ha dejado de aplicarse. Esta guía recoge, con el artículo en cada caso, lo que dicen los textos del BOE. Esto es una guía práctica, no asesoramiento jurídico.',
 take=['Pida a su empresa mantenedora el certificado con las listas de comprobación de cada mantenimiento, no solo la factura, y compruebe su número del Registro Integrado Industrial (anexo II, apartado 5, y artículo 16.4).',
  'Anote las revisiones de cada tres meses y de cada seis meses que haga su propio personal, con fecha, equipo, resultado y firma (anexo II, tablas I y III).',
  'Conserve las actas de mantenimiento al menos cinco años y tenga a mano el acta de la última inspección (artículos 21.2 y 22.3).',
  'Confirme con un técnico el uso y la superficie de su establecimiento para saber si le toca la inspección por organismo de control cada diez años, o cada cinco si es industrial (artículos 22.2 y 13.1 del Real Decreto 164/2025).',
  'Deje libres las vías de evacuación, sin llave las puertas de emergencia y a la vista los extintores y las BIE (Real Decreto 486/1997, anexo I).',
  'Con Quickler hace la ronda por WhatsApp o Telegram, con notas de voz y fotos, y recibe la ficha en su formato.'],
 panels=[
  ('Qué exige la norma', p(
     'Los equipos y sistemas de protección activa contra incendios (extintores, detectores, pulsadores, bocas de incendio, hidrantes, rociadores y otros) se revisan periódicamente. El artículo 21.1 del Real Decreto 513/2017 dice que "se someterán a las revisiones de mantenimiento que se establecen en el anexo II, en el cual se determina, en cada caso, el tiempo máximo que podrá transcurrir entre dos mantenimientos consecutivos": cada tres meses, seis meses, un año o cinco años según el equipo y la operación.'),
     ul(['<strong>Actas.</strong> Las actas, "firmadas por el personal cualificado que los ha llevado a cabo", estarán a disposición de industria "al menos, durante cinco años a partir de la fecha de su expedición" (artículo 21.2).',
      '<strong>Inspección.</strong> Los titulares "deberán solicitar, al menos, cada diez años, a un organismo de control acreditado" la inspección, si ninguna norma específica la regula (artículo 22.1). Hay excepciones por uso y superficie (artículo 22.2).',
      '<strong>Establecimientos industriales.</strong> Tienen norma propia desde el 10 de mayo de 2025: inspección por organismo de control al menos cada cinco años, igual para todos los niveles de riesgo (artículo 13.1 del Real Decreto 164/2025).',
      '<strong>Emergencias.</strong> La Ley 31/1995 obliga al empresario a analizar las posibles emergencias, adoptar las medidas de primeros auxilios, lucha contra incendios y evacuación, designar al personal encargado y comprobar "periódicamente, en su caso, su correcto funcionamiento" (artículo 20). Ese personal debe tener la formación necesaria, ser suficiente en número y disponer del material adecuado (véase ' + GFOR + ').',
      '<strong>Lugares de trabajo.</strong> Los lugares de trabajo y sus instalaciones se mantienen periódicamente y, en las instalaciones de protección, el mantenimiento incluye el control de su funcionamiento (Real Decreto 486/1997, anexo II, apartado 4). Los dispositivos no automáticos de lucha contra incendios deben ser de fácil acceso y manipulación y estar señalizados (anexo I, apartado 11.3.º). Las vías y salidas de evacuación no deben estar obstruidas y "las puertas de emergencia no deberán cerrarse con llave" (anexo I, apartado 10.8.º).',
      '<strong>Qué puede hacer cada uno.</strong> Una parte del mantenimiento (tablas I y III) puede hacerla el propio usuario o titular; la tabla II, solo el fabricante o una empresa mantenedora habilitada (anexo II, apartados 3 y 4).']),
     p('Para la evaluación de riesgos en su conjunto, véase ' + PRL + '.'),
     p('Fuentes: ' + RIPCI + ' (artículos 21 y 22 y anexo II), ' + RSCIEI + ' (artículo 13), ' + LEY + ' (artículo 20) y ' + RD486 + '.')),
  ('Quién está obligado', p(
     'El Real Decreto 513/2017 se aplica a las empresas instaladoras y mantenedoras (artículo 2.1) y a todos los que puedan verse afectados por él (artículo 2.2). El titular de la instalación es quien debe pedir la inspección periódica (artículo 22.1) y quien conserva la constancia del mantenimiento (anexo II, apartado 6). La Ley 31/1995 obliga además al empresario a adoptar las medidas de lucha contra incendios y evacuación (artículo 20).',
     'El empresario y el titular del edificio pueden ser personas distintas: en un local alquilado conviene dejar por escrito, en el contrato o en un acuerdo con la propiedad, quién se encarga del mantenimiento. El reglamento solo habla del "titular de la instalación". No hay texto leído que resuelva las obligaciones del arrendatario frente al propietario.'),
     p('Casos que recoge el texto:'),
     ul(['<strong>Extintores y mantas ignífugas.</strong> Los coloca una empresa instaladora o mantenedora. Si el establecimiento no supera 100 m² o es una vivienda unifamiliar, también puede colocarlos la persona usuaria (artículo 9.2.a y b).',
      '<strong>Planos de evacuación.</strong> Los puede colocar una empresa instaladora de señalización o la propia persona usuaria (artículo 9.2.c).',
      '<strong>Alumbrado de emergencia.</strong> Se mantiene según el Reglamento Electrotécnico para Baja Tensión (anexo II, apartado 8), no según las tablas de este anexo. Ese reglamento no se ha leído para esta guía.',
      '<strong>Fuera de las tablas.</strong> Minas, instalaciones con un programa de mantenimiento propio más exigente y ciertas partes de las instalaciones nucleares (anexo II, apartado 11).',
      '<strong>Establecimientos industriales.</strong> El titular responde de que se usen y mantengan en condiciones adecuadas, y los equipos del Real Decreto 513/2017 se revisan según ese reglamento (artículo 12.1 y 12.2 del Real Decreto 164/2025).',
      '<strong>Edificio compartido.</strong> Si comparte el edificio con otras empresas, se aplica la coordinación de actividades empresariales (' + GCOO + ').']),
     p('Fuentes: ' + RIPCI + ' (artículos 2, 9 y 22 y anexo II) y ' + RSCIEI + ' (artículo 12).')),
  ('Cuándo y con qué frecuencia', p(
     '<strong>Mantenimiento (anexo II del Real Decreto 513/2017).</strong> Regla general: el programa del fabricante y, como mínimo, las operaciones de las tablas (anexo II, apartados 1 y 2). Las tablas resumen por equipo lo que dice cada columna; en las celdas largas solo se recogen las operaciones principales. El listado exacto está en el anexo II del BOE. La fila de extintores de la tabla I y toda la tabla II tienen la redacción que les dio el Real Decreto 164/2025.'),
     p('<strong>Tabla I: cada tres y seis meses.</strong> La puede hacer personal del fabricante, de la empresa mantenedora o del propio usuario o titular (anexo II, apartado 3).'),
     T1,
     p('<strong>Tabla II: cada año y cada cinco años.</strong> Solo personal del fabricante o de una empresa mantenedora habilitada (anexo II, apartado 4).'),
     T2,
     p('<strong>Tabla III: señalización luminiscente, cada año.</strong> Existencia, ubicación, limpieza, legibilidad e iluminación en la oscuridad de señales y planos, y anclajes. La puede hacer también el usuario (anexo II, apartado 3).'),
     p('<strong>Plazos de sustitución y otras reglas:</strong>'),
     ul(['<strong>Mangueras de BIE.</strong> Se sustituyen al menos cada 20 años desde su puesta en servicio, salvo que el fabricante certifique una durabilidad mayor (tabla II).',
      '<strong>Detectores.</strong> Su vida útil es la que fije el fabricante; si no la fija, 10 años desde la puesta en servicio. Pasado ese plazo se sustituyen, salvo que se verifique sobre una muestra representativa que siguen siendo aptos, y esa verificación se repite cada 5 años (tabla II).',
      '<strong>Señales fotoluminiscentes.</strong> Se sustituyen a los 20 años de su fabricación, salvo que una medición sobre una muestra dé al menos el 80 % de sus valores de fábrica; después, la medición se repite cada 10 años (anexo II, sección 2.ª).',
      '<strong>Extintores.</strong> La prueba de nivel C se hace "cada cinco años" por empresas mantenedoras habilitadas y el extintor tiene una vida útil de veinte años desde su fabricación (' + RD809 + ', anexo III, tabla 1, nota 1.ª; véase también ' + GEQ + '). La tabla II del Real Decreto 513/2017 dice que, "a partir de la fecha de timbrado del extintor (y por tres veces)", se retimbra según ese anexo: tres pruebas, a los 5, 10 y 15 años, y a los 20 años termina su vida útil. En la placa, la primera fecha es la de fabricación y las siguientes, las de las pruebas de nivel C (anexo III, apartado 5).',
      '<strong>Mantenimiento a distancia.</strong> Se admite conectar los sistemas de detección, alarma y extinción a un centro de gestión remota de una empresa mantenedora habilitada, siempre que no se comprometa la integridad del sistema (anexo II, apartado 10).']),
     p('<strong>Inspección cada diez años (artículo 22).</strong>'),
     ul(['<strong>Qué.</strong> Inspección de las instalaciones de protección activa contra incendios por un organismo de control acreditado, que evalúa si se cumple la legislación aplicable (artículo 22.1).',
      '<strong>Cuándo.</strong> "Al menos, cada diez años", siempre que la inspección no esté regulada por una reglamentación específica (artículo 22.1).',
      '<strong>Cómo.</strong> Según la norma UNE 192005-2 en lo que no contradiga el reglamento, otras especificaciones de nivel equivalente o el protocolo de la comunidad autónoma (artículo 22.1).',
      '<strong>Excepciones.</strong> Instalaciones de los establecimientos de uso residencial vivienda; administrativo de menos de 2.000 m² construidos; docente de menos de 2.000 m²; comercial de menos de 500 m²; pública concurrencia de menos de 500 m²; aparcamiento de menos de 500 m². Siempre que no haya en ellos zonas o locales de riesgo especial alto ni zonas de uso almacén (artículo 22.2). Tampoco es obligatoria donde las instalaciones constan solo de los equipos del artículo 9.2 (extintores, mantas ignífugas, planos de evacuación y sistemas propios de máquinas) o de alumbrado de emergencia, salvo que su reglamentación específica la exija (artículo 22.2, en relación con el 20.2).',
      '<strong>Cambios de 2025.</strong> El Real Decreto 164/2025 redactó de nuevo los apartados 1 y 2. Antes la excepción se refería a "edificios" y solo pedía que no hubiera zonas de riesgo especial alto; ahora habla de establecimientos, añade la condición de que no haya zonas de uso almacén y añade la exención de los lugares con solo equipos del artículo 9.2 o alumbrado de emergencia. Está en vigor desde el 10 de mayo de 2025 y los plazos de adaptación de su disposición transitoria sexta para el mantenimiento y la inspección ya han vencido (el último, el 10 de mayo de 2026).',
      '<strong>Instalaciones anteriores.</strong> Las que ya existían el 12 de diciembre de 2017: primera inspección a los diez años de su puesta en servicio; las que entonces tenían diez años o más debían pasarla en un plazo de uno a tres años según su antigüedad, ya vencido (disposición transitoria cuarta).',
      '<strong>Acta.</strong> La firman el técnico del organismo de control y el titular, y cada uno guarda una copia a disposición de industria (artículo 22.3).',
      '<strong>Si hay incumplimientos.</strong> El organismo de control fija plazos para corregirlos y, si son muy graves o no se corrigen a tiempo, lo comunica a industria de la comunidad autónoma (artículo 22.4).',
      '<strong>Usos que no figuran en la lista de excepciones.</strong> Entre otros, el residencial público (residencias, hoteles), el sanitario y el industrial. La clasificación de uso de su edificio la determina el Código Técnico de la Edificación (no leído) y debe confirmarla su técnico.']),
     p('<strong>Establecimientos industriales (Real Decreto 164/2025).</strong>'),
     ul(['<strong>Inspección.</strong> Por un organismo de control habilitado "al menos, cada 5 años" (artículo 13.1), con acta firmada por la persona inspectora y el titular (artículo 13.3). Revisa tanto la protección pasiva como la activa y comprueba que las instalaciones del Real Decreto 513/2017 han superado sus últimos mantenimientos (artículo 13.2.d).',
      '<strong>Antes y ahora.</strong> El Real Decreto 2267/2004 fijaba plazos de cinco, tres o dos años según el riesgo intrínseco fuera bajo, medio o alto (su artículo 7). Ahora son cinco años para todos.',
      '<strong>Establecimientos existentes.</strong> El capítulo de inspecciones se les aplica desde el 10 de noviembre de 2025, seis meses después de la entrada en vigor (disposición transitoria primera, apartados 2 y 3). Si su última inspección según el Real Decreto 2267/2004 seguía vigente, la siguiente se hace en el plazo que marque esa acta y después pasan a la nueva periodicidad (disposición transitoria quinta). Los construidos antes del Real Decreto 2267/2004 se inspeccionan al menos cada 5 años, solo en cuanto a la protección activa y con la metodología del artículo 22 del Real Decreto 513/2017 (disposición transitoria primera, apartado 3.b).',
      '<strong>Establecimientos muy pequeños.</strong> Los que tienen una carga de fuego ponderada y corregida (Qs) no superior a 42 MJ/m² y una superficie construida de 120 m² o menos, en recinto propio separado de otros establecimientos, solo tienen que cumplir el artículo 12 (uso y mantenimiento) y lo del anexo III sobre extintores y alumbrado de emergencia, con una memoria técnica firmada (artículo 5.2). La misma cifra exime de la inspección periódica a los existentes (disposición transitoria primera, apartado 3).',
      '<strong>Deficiencias significativas.</strong> El organismo de control fija un plazo para corregirlas, de seis meses como máximo; si no se corrigen, envía el certificado con calificación negativa a la comunidad autónoma (artículo 15.1).',
      '<strong>Incendios.</strong> El titular debe comunicar a industria, en un plazo máximo de 15 días hábiles, todo incendio con daños personales que requieran atención médica externa, paralización total de la actividad, paralización parcial de más de 14 días o daños materiales de más de 30.000 euros (artículo 16).',
      '<strong>Relación con la inspección de diez años.</strong> El artículo 22.1 del Real Decreto 513/2017 se aplica solo cuando la inspección no está regulada por una norma específica, y el artículo 13.2.d del Real Decreto 164/2025 ya incluye la protección activa. El texto no dice expresamente que una sustituya a la otra; confírmelo con su organismo de control.']),
     p('<strong>Plan de autoprotección y simulacros (Directriz Básica de 2026).</strong> Desde el 11 de octubre de 2026 rige la Directriz Básica de Planificación de Protección Civil de autoprotección, publicada por la Orden INT/1068/2026 el 10 de octubre de 2026. El ' + RD393 + ', Norma Básica de Autoprotección, ha dejado de aplicarse (acuerdo cuarto de la orden): el ' + RD524 + ' lo había derogado manteniéndolo hasta que se aprobara la nueva directriz. Lo que sigue es lo que dice la nueva directriz.'),
     ul(['<strong>Quién debe tener plan.</strong> Las actividades de su anexo I (apartado 1.4). Para una pequeña empresa, los supuestos más cercanos son: residencias y centros de día para personas mayores o con discapacidad con 100 personas autorizadas o más en su licencia, sin contar el personal (anexo I, 2.E.1); centros sanitarios con hospitalización, o con 28 m de altura de evacuación o 500 personas de ocupación (2.C); centros docentes con 50 personas o más que no pueden evacuarse por sus propios medios (2.D.1); recintos de espectáculos cerrados con 1.000 personas de aforo o 28 m de altura de evacuación (1.E.1.1). Las administraciones pueden fijar umbrales más estrictos y exigir plan a otras actividades de especial riesgo o vulnerabilidad (apartado 1.4).',
      '<strong>Por debajo del umbral.</strong> Las residencias y los centros docentes que no llegan a la cifra deben tener igualmente protocolos de evacuación o de emergencia, en virtud de la normativa de prevención de riesgos laborales y de la normativa autonómica y estatal del sector (anexo I, 2.D y 2.E).',
      '<strong>Simulacros.</strong> "Con la periodicidad mínima que fije el propio plan y, en todo caso, al menos una vez al año, evaluando sus resultados" (apartado 2.5.2). Activan total o parcialmente el plan de actuación en emergencias y comprueban la organización, la preparación del personal, los medios y los procedimientos.',
      '<strong>Aviso.</strong> El titular comunica los simulacros a los órganos de protección civil en el plazo que fije cada administración (apartado 2.3.5).',
      '<strong>Registros.</strong> La empresa conserva la información de las actividades de mantenimiento del plan y los informes de evaluación firmados por el responsable del plan, a disposición de las administraciones (apartado 2.5.2). Los datos del anexo III se inscriben en el registro que corresponda y una copia escrita, con los planos, se coloca en un lugar visible a la entrada (apartados 2.3.5 y 2.7).',
      '<strong>Revisión del plan.</strong> Al menos cada cinco años, salvo que una norma sectorial pida menos (apartado 2.6). Con el Real Decreto 393/2007 eran tres años.',
      '<strong>Quién lo redacta.</strong> Un técnico capacitado para dictaminar sobre la autoprotección frente a los riesgos de la actividad; lo firma también el titular, que es el responsable de elaborarlo, implantarlo, mantenerlo y revisarlo (apartado 2.2.3, letras a y c).',
      '<strong>Planes ya existentes.</strong> Se adaptan a la nueva directriz en un plazo máximo de cuatro años (apartado 2.6.3).']),
     p('Fuentes: ' + RIPCI + ' (artículo 22, disposición transitoria cuarta y anexo II), ' + RSCIEI + ' (artículos 5, 13, 15 y 16 y disposiciones transitorias), ' + RD809 + ' (anexo III) y ' + DIR + ' (apartados 1.4, 2.2.3, 2.3.5, 2.5, 2.6 y 2.7 y anexo I).')),
  ('Contenido del acta y del certificado de mantenimiento', p(
     'Según el anexo II, apartado 5, la documentación es un certificado firmado por un responsable técnico de la empresa mantenedora, con las listas de comprobación anexas. Debe incluir:'),
     ol(['<strong>Información general:</strong> propiedad y su domicilio; representante de la propiedad responsable de la instalación y responsable ante las operaciones de mantenimiento; domicilio y fecha de la instalación; empresa y fecha de la última inspección y del último mantenimiento; datos de la empresa mantenedora y declaración de que está habilitada para todos esos productos; personas que hacen el mantenimiento y declaración de que están cualificadas; tipos de productos o sistemas.',
      '<strong>Por cada producto o sistema:</strong> tipo, marca y modelo; identificación unívoca (número de serie, ubicación); operaciones realizadas y resultado; incidencias y acciones propuestas.',
      '<strong>Firmas:</strong> de la empresa mantenedora y del representante de la propiedad.']),
     p('Si las operaciones de las tablas I y III las hace el propio usuario o titular, las actas no tienen que seguir la norma UNE 23580, pero deben contener como mínimo esa información; los datos de la última empresa mantenedora y del personal de la mantenedora se sustituyen por los del último mantenimiento y el nombre de quien hizo las operaciones. Las firman las personas que hicieron las operaciones y el representante de la propiedad (anexo II, apartado 5).'),
     p('<strong>Obligaciones de la empresa mantenedora (artículo 17):</strong> hacer el mantenimiento en los plazos reglamentarios; corregir las averías a petición del titular; entregarle un informe técnico de los equipos que no ofrezcan garantía o no cumplan; conservar la documentación al menos cinco años; emitir el certificado del mantenimiento con las listas de comprobación; avisar al titular de las fechas que tocan; y, en los extintores, poner una etiqueta con sus datos, la fecha de la operación y la de la próxima revisión, y llevar un registro.'),
     p('Fuente: ' + RIPCI + ' (artículo 17 y anexo II, apartado 5).')),
  ('Quién es competente', ul([
     '<strong>Mantenimiento.</strong> Empresas mantenedoras habilitadas ante el órgano competente de la comunidad autónoma (artículo 14.1), salvo las mantas ignífugas (artículo 14.3). El usuario con medios técnicos y humanos suficientes y un seguro de responsabilidad civil puede ser mantenedor de sus propios equipos presentando una declaración responsable (artículo 14.2). La declaración habilita por tiempo indefinido en todo el territorio, sin requisitos adicionales (artículo 16.5).',
     '<strong>Requisitos de una mantenedora (artículo 15.1).</strong> Documentación de la empresa, medios humanos del anexo III, medios materiales, seguro de responsabilidad civil de al menos 800.000 euros por siniestro (cuantía que puede actualizarse por orden ministerial) y certificado del sistema de gestión de la calidad que incluya cada equipo para el que se habilita.',
     '<strong>Tablas I y III.</strong> También el personal del usuario (anexo II, apartado 3). <strong>Tabla II:</strong> solo fabricante o mantenedora (apartado 4).',
     '<strong>Inspección de diez años.</strong> Organismo de control acreditado (artículo 22.1). <strong>Inspección de establecimientos industriales:</strong> organismo de control habilitado (artículo 13.1 del Real Decreto 164/2025).',
     '<strong>Plan de autoprotección.</strong> Técnico capacitado, con la firma del titular (Directriz Básica de Autoprotección, apartado 2.2.3.c).',
     '<strong>Cómo comprobar que la mantenedora está habilitada.</strong> Al presentar la declaración responsable, la comunidad autónoma le asigna un número de identificación en el Registro Integrado Industrial (artículo 16.4). Pídale ese número y compruebe que el certificado declara que está habilitada para sus equipos (anexo II, apartado 5). La coordinación con la mantenedora cuando trabaja en sus instalaciones se trata en ' + GCOO + '.']) +
     p('Fuentes: ' + RIPCI + ' (artículos 14 a 16 y 22 y anexo II), ' + RSCIEI + ' (artículo 13) y ' + DIR + ' (apartado 2.2.3).')),
  ('Ejemplo práctico (ficticio): residencia pequeña de mayores', p(
     'Todos los datos son inventados; los cálculos son sencillos y están comprobados con código.',
     '"Residencia Los Almendros" (ficticia): 36 plazas autorizadas en la licencia y 12 trabajadores. Instalaciones: 18 extintores, 4 BIE, una central de detección con 40 detectores y 12 pulsadores, señalización luminiscente y alumbrado de emergencia. Tiene contrato de mantenimiento con una empresa mantenedora habilitada. La encargada de mantenimiento hace las revisiones trimestrales de los extintores y la revisión anual de la señalización luminiscente, que las tablas I y III permiten al usuario.',
     'Calendario de un año con las tablas del apartado anterior:'),
     ul(['<strong>Cada tres meses (usuario).</strong> 18 extintores × 4 trimestres = 72 comprobaciones. A 1,5 minutos cada una (dato inventado), 72 × 1,5 = 108 minutos, es decir, 1,8 horas al año. Se anotan en una hoja con fecha, equipo, resultado y firma.',
      '<strong>Cada tres y seis meses (usuario o mantenedora).</strong> La central de detección, los pulsadores y las BIE también tienen operaciones trimestrales, y los pulsadores, semestrales. Si no las hace la encargada, deben figurar en el contrato con la mantenedora.',
      '<strong>Cada año (mantenedora).</strong> 18 extintores, 4 BIE, 40 detectores, 12 pulsadores y la central, en una visita con certificado y listas de comprobación.',
      '<strong>Extintor fabricado y timbrado en 2011.</strong> Retimbrados a los 5, 10 y 15 años, en 2016, 2021 y 2026; su vida útil de veinte años termina en 2031 (2011 + 20), cuando hay que sustituirlo. Este año le toca el último retimbrado; si no se ha hecho, trátelo con la mantenedora.',
      '<strong>Mangueras de las BIE puestas en servicio en 2009.</strong> Sustitución como máximo a los 20 años, es decir, en 2029 (2009 + 20), salvo que el fabricante certifique una durabilidad mayor.',
      '<strong>Detectores puestos en servicio en 2014 sin vida útil fijada por el fabricante.</strong> A los 10 años (2024) tocaba sustituirlos o verificar una muestra, y la verificación se repite cada 5 años (2029).',
      '<strong>Inspección de diez años.</strong> El artículo 22.2 solo exceptúa los seis usos que enumera. El uso residencial público no está en esa lista, así que, si el técnico clasifica así el edificio, la inspección por organismo de control cada diez años se aplica sea cual sea su superficie. Pida al técnico por escrito la clasificación y la fecha de la última inspección o de la puesta en servicio.',
      '<strong>Plan de autoprotección y simulacro.</strong> La Directriz Básica exige plan a las residencias de mayores con 100 o más personas autorizadas en la licencia, sin contar el personal (anexo I, 2.E.1). Con 36 plazas no llega, pero debe tener protocolos de evacuación o de emergencia (mismo apartado) y la Ley 31/1995 le pide analizar las emergencias y comprobar periódicamente las medidas (artículo 20). Hacer al menos un simulacro de evacuación al año y dejar un informe es una recomendación, no una exigencia de la directriz para este caso. La normativa autonómica de residencias puede exigir más; no se ha revisado.']),
     p('<strong>Registros:</strong> una carpeta con (1) el certificado y las listas de comprobación de cada mantenimiento, (2) la hoja de revisiones trimestrales, (3) el acta de la inspección de diez años, (4) el protocolo de emergencia y los informes de simulacros, (5) los datos de la mantenedora con su número del Registro Integrado Industrial.')),
  ('Pequeñas empresas', ul([
     'El mantenimiento del artículo 21 no tiene exención por número de trabajadores: la obligación va con el equipo instalado.',
     'La excepción de la inspección de diez años depende del uso y de la superficie, no del número de empleados (artículo 22.2).',
     'Con 100 m² o menos (o en una vivienda unifamiliar), el usuario puede colocar él mismo los extintores y las mantas ignífugas (artículo 9.2).',
     'Una empresa pequeña puede ser mantenedora de sus propios equipos con declaración responsable, medios y seguro (artículo 14.2); lo habitual es contratar a una mantenedora.',
     'En la industria, un establecimiento de 120 m² o menos con carga de fuego muy baja (Qs de 42 MJ/m² o menos) en recinto propio queda casi fuera del Real Decreto 164/2025, salvo el mantenimiento (artículo 5.2).',
     'La Inspección de Trabajo puede comprobar las medidas del artículo 20 de la Ley 31/1995 sea cual sea el tamaño de la empresa (artículo 12.10 de la ley de infracciones y sanciones).',
     'Una empresa pequeña suele quedar fuera del plan de autoprotección, pero no de analizar las emergencias y comprobar periódicamente las medidas (artículo 20 de la Ley 31/1995).']) +
     p('Fuentes: ' + RIPCI + ', ' + RSCIEI + ' y ' + LISOS + '.')),
  ('Qué revisan Industria y la Inspección de Trabajo', p(
     '<strong>Industria (órgano de la comunidad autónoma).</strong> Los certificados, actas y registros del mantenimiento y de la inspección, que están "a disposición de los servicios competentes en materia de industria" (artículos 21.2 y 22.3), y la habilitación de las mantenedoras y su número de registro (artículos 14 a 17).',
     '<strong>Inspección de Trabajo y Seguridad Social.</strong> Comprueba la normativa de prevención. Las infracciones aplicables son la del artículo 12.10 de la ley de infracciones y sanciones (no adoptar las medidas del artículo 20 de la Ley 31/1995 sobre primeros auxilios, lucha contra incendios y evacuación) y la del 12.16.b (diseño, instalación, utilización y mantenimiento de lugares de trabajo y equipos, si crea un riesgo grave). Puede hacer requerimientos y, si hay riesgo grave e inminente, paralizar trabajos (artículos 43 y 44 de la Ley 31/1995).',
     'Qué suele pedirse en una visita, según los textos leídos (no hay una lista oficial):'),
     ul(['¿Tiene contrato de mantenimiento con una empresa habilitada y consta su habilitación?',
      '¿Están firmadas y completas las actas de mantenimiento de los últimos cinco años?',
      '¿Constan las revisiones trimestrales que hace usted?',
      '¿Se ha hecho la inspección periódica, si corresponde, y tiene el acta?',
      '¿Están libres las vías de evacuación y sin llave las puertas de emergencia?',
      '¿Hay personal designado y formado para emergencias?',
      '¿Se hacen simulacros y hay informe?']) +
     p('Fuentes: ' + RIPCI + ', ' + LISOS + ' y ' + LEY + '.')),
  ('Registros y conservación', ul([
     '<strong>Actas de mantenimiento.</strong> Al menos cinco años desde su fecha, a disposición de industria (artículo 21.2).',
     '<strong>Constancia del programa preventivo.</strong> La empresa mantenedora y el titular conservan constancia del cumplimiento del programa de mantenimiento preventivo al menos cinco años, con las anotaciones al día (anexo II, apartado 6). La mantenedora conserva además su documentación al menos cinco años (artículo 17).',
     '<strong>Acta de inspección.</strong> La firman el organismo de control y el titular, y cada uno guarda una copia a disposición de industria (artículo 22.3; en la industria, artículo 13.3 del Real Decreto 164/2025).',
     '<strong>Plan de autoprotección.</strong> Información de las actividades de mantenimiento del plan e informes de evaluación firmados por el responsable, a disposición de las administraciones (Directriz Básica, apartado 2.5.2).']) +
     p('Fuentes: ' + RIPCI + ', ' + RSCIEI + ' y ' + DIR + '.')),
  ('Sanciones', p('<strong>Prevención de riesgos laborales (ley de infracciones y sanciones):</strong>'),
     ul(['<strong>Artículo 12.10.</strong> No adoptar las medidas del artículo 20 de la Ley 31/1995 en primeros auxilios, lucha contra incendios y evacuación: grave.',
      '<strong>Artículo 12.16.b.</strong> Incumplimientos en el diseño, instalación, utilización y mantenimiento de lugares de trabajo y equipos que creen un riesgo grave para la integridad física o la salud: grave.',
      '<strong>Artículos 11.4 y 11.5.</strong> Incumplimientos sin trascendencia grave para la salud, y los formales o documentales no tipificados como graves o muy graves: leves.',
      '<strong>Artículo 13.10.</strong> No adoptar medidas preventivas cuando de ello se derive un riesgo grave e inminente: muy grave.']),
     p('<strong>Multas (artículo 40.2):</strong>'), TS,
     p('La graduación sigue el artículo 39.3 (peligrosidad de la actividad, gravedad de los daños, número de trabajadores afectados, medidas adoptadas, requerimientos previos incumplidos, conducta general, entre otros). La persistencia continuada se sanciona en el máximo de su calificación (artículo 39.7).'),
     p('<strong>Normativa industrial.</strong> El artículo 23 del Real Decreto 513/2017 y el artículo 18 del Real Decreto 164/2025 remiten al título V de la Ley 21/1992, de Industria. Según su artículo 31, son graves, entre otras, no tener contrato de mantenimiento con empresa habilitada cuando es obligatorio (31.2.d), la conservación y el mantenimiento inadecuados si pueden suponer un peligro para las personas (31.2.m) y mantener en funcionamiento instalaciones sin haber superado las inspecciones o revisiones obligatorias (31.2.p). Son leves no corregir en plazo las deficiencias de una inspección o revisión (31.3.d) y el mantenimiento inadecuado que no sea grave ni muy grave (31.3.e). Las multas máximas del artículo 34.1 son de hasta 60.000 euros las leves, hasta 6.000.000 euros las graves y hasta 100.000.000 euros las muy graves; la cuantía concreta depende del daño, la capacidad económica, la intencionalidad y la reincidencia, entre otros (34.2). Si la conducta incumple a la vez la normativa de seguridad y salud laboral, se sanciona por esta última (artículo 30.1).'),
     p('<strong>Autoprotección.</strong> La directriz remite al título VI de la Ley 17/2015, a las leyes autonómicas de protección civil y emergencias y al resto del ordenamiento (apartado 2.3.4). La Ley 17/2015 fija multas de hasta 1.500 euros (leves), de 1.501 a 30.000 euros (graves) y de 30.001 a 600.000 euros (muy graves) (artículo 46), pero el Estado solo sanciona con ella en emergencias de interés nacional o en planes que dirige el propio Estado (artículo 43). Lo normal es que sancione la comunidad autónoma con su propia ley, que no se ha revisado.'),
     p('Fuentes: ' + LISOS + ' (artículos 11 a 13, 39 y 40), ' + L21 + ' (artículos 30, 31 y 34), ' + L17 + ' (artículos 43 y 46) y ' + DIR + ' (apartado 2.3.4).')),
  ('Errores frecuentes', ol([
     'Dar por hecho que el mantenimiento lo puede hacer "quien vende los extintores" sin comprobar su habilitación.',
     'Guardar solo la factura y no el certificado con las listas de comprobación (anexo II, apartado 5).',
     'No hacer, o no anotar, las revisiones trimestrales de la tabla I.',
     'Tener extintores con el retimbrado vencido o con más de veinte años desde su fabricación (Real Decreto 809/2021, anexo III).',
     'Mangueras de BIE con más de veinte años sin certificado del fabricante.',
     'Detectores con más de diez años sin vida útil fijada por el fabricante y sin sustituir ni verificar.',
     'Extintores o BIE tapados, sin señalizar o de difícil acceso (Real Decreto 486/1997, anexo I, apartado 11.3.º).',
     'Puertas de emergencia cerradas con llave o vías de evacuación ocupadas (Real Decreto 486/1997, anexo I, apartado 10.8.º).',
     'Dar el edificio por exento de la inspección de diez años sin comprobar el uso exacto y la superficie, y sin mirar si hay una zona de riesgo especial alto o de almacén (artículo 22.2).',
     'Seguir aplicando el Real Decreto 393/2007 o los plazos del Real Decreto 2267/2004: desde octubre de 2026 rige la nueva Directriz Básica de Autoprotección, y en la industria la inspección es cada cinco años para todos.',
     'Confundir el plan de autoprotección (solo para las actividades del anexo I de la directriz) con la obligación de la Ley 31/1995 de analizar las emergencias (todas las empresas).',
     'Olvidar el alumbrado de emergencia, que se mantiene según el Reglamento Electrotécnico para Baja Tensión (anexo II, apartado 8).'])),
  ('Formato y plantilla', p(
     'La norma no trae un modelo oficial de acta, solo el contenido mínimo del anexo II, apartado 5; para las actas se pueden usar los formatos de la serie UNE 23580 u otro equivalente. Para las revisiones trimestrales que haga usted basta una hoja con: equipo (tipo, marca, modelo, número de serie o ubicación), operación, resultado, incidencias y firma de quien la hace y del representante de la propiedad. Puede ser en papel o en formato electrónico: la norma no exige una forma concreta. Las listas de comprobación de la mantenedora van anexas a su certificado.',
     'Fuente: ' + RIPCI + ' (anexo II, apartado 5).')),
  ('Normas relacionadas', ul([
     '<strong>Evaluación de riesgos laborales:</strong> artículo 16 de la Ley 31/1995 (' + PRL + ').',
     '<strong>Formación e información:</strong> ' + GFOR + '.',
     '<strong>Coordinación de actividades empresariales:</strong> ' + GCOO + '.',
     '<strong>Legionela:</strong> ' + gl('legionela-plan-de-prevencion-y-control') + '.',
     '<strong>Equipos de trabajo y carretillas:</strong> ' + GEQ + '.',
     '<strong>Equipos a presión (régimen especial de los extintores):</strong> ' + RD809 + '.',
     '<strong>Establecimientos industriales:</strong> ' + RSCIEI + '.',
     '<strong>Autoprotección:</strong> ' + DIR + ' y ' + L17 + '.',
     '<strong>Alumbrado de emergencia:</strong> Real Decreto 842/2002 (Reglamento Electrotécnico para Baja Tensión), no leído.'])),
  ('La lista de preguntas para su ficha de inspección', p('Estas preguntas sirven de plantilla para la ronda. En cada pregunta de Sí o No, Sí es la buena respuesta. Elija N/A si la pregunta no aplica.'),
     p('<strong>Establecimiento y equipos</strong>'),
     ol(['Establecimiento, titular, uso, superficie construida, altura de evacuación.',
      'Equipos instalados: tipo, número, ubicación.',
      'Empresa mantenedora: nombre, número del Registro Integrado Industrial, habilitación para estos equipos.'], 1),
     p('<strong>Mantenimiento y actas</strong>'),
     ol(['Fecha del último mantenimiento trimestral, semestral, anual y quinquenal de cada equipo.',
      '¿Hay certificado con listas de comprobación firmado por la mantenedora y la propiedad?',
      'Operaciones hechas por el usuario: quién, cuándo, resultado, firma.'], 4),
     p('<strong>Equipos concretos</strong>'),
     ol(['Extintores: fecha de fabricación, fecha del último retimbrado (nivel C), etiqueta, presión, precinto.',
      'BIE: fecha de puesta en servicio de la manguera, presión, acceso.',
      'Detección: central sin averías ni zonas desconectadas; fecha de puesta en servicio de los detectores.',
      'Alumbrado de emergencia y señalización luminiscente: estado.',
      'Vías de evacuación libres; puertas de emergencia sin llave.'], 7),
     p('<strong>Inspección, emergencias y deficiencias</strong>'),
     ol(['Inspección periódica (cada diez años o, en la industria, cada cinco): obligatoria o exenta (motivo), fecha y acta del organismo de control.',
      'Personal designado para emergencias y su formación.',
      'Plan de autoprotección o protocolo de emergencia, fecha del último simulacro, informe de resultados.',
      'Deficiencias detectadas, plazo para corregirlas y fecha de cierre.'], 12)),
  ('Hacer la ronda desde el móvil con Quickler', p(
     'Con Quickler recorre el edificio con el teléfono y contesta las preguntas de la lista por WhatsApp o Telegram, con notas de voz, texto o fotos de la etiqueta del extintor, de la presión o del defecto. Quickler prepara con ello el informe en su formato, en PDF o Word.',
     'Quickler no sustituye a la persona responsable ni al técnico o la empresa mantenedora que hace el mantenimiento: recoge y ordena lo que usted y su equipo dicen y fotografían. Las decisiones sobre si una instalación es segura, los plazos y quién es competente siguen siendo suyas.')),
 ],
 faq=[
  ('¿Cada cuánto hay que revisar los extintores de una empresa?', 'Cada tres meses (comprobaciones básicas, que puede hacer el usuario), cada año (programa anual de la norma UNE 23120, por una mantenedora) y cada cinco años (prueba de nivel C o retimbrado). Real Decreto 513/2017, anexo II, tablas I y II.'),
  ('¿Quién puede revisar los extintores?', 'La revisión trimestral, el usuario o la mantenedora; la anual y la quinquenal, el fabricante o una mantenedora habilitada (anexo II, apartados 3 y 4).'),
  ('¿Cuántos años dura un extintor?', 'Veinte años desde su fabricación, con prueba de nivel C cada cinco años (tres retimbrados). Real Decreto 809/2021, anexo III, nota 1.ª de la tabla 1, y tabla II del anexo II del Real Decreto 513/2017.'),
  ('¿Los extintores caducan?', 'El texto no habla de caducidad, sino de prueba de nivel C cada cinco años y de una vida útil de veinte años desde su fabricación (Real Decreto 809/2021, anexo III).'),
  ('¿Cuánto tiempo hay que guardar las actas de mantenimiento?', 'Al menos cinco años desde su fecha (artículo 21.2 y anexo II, apartado 6, del Real Decreto 513/2017).'),
  ('¿Qué es la inspección de protección contra incendios cada diez años?', 'La inspección de las instalaciones por un organismo de control acreditado, al menos cada diez años, cuando ninguna norma específica la regula (artículo 22.1).'),
  ('¿Qué establecimientos están exentos de la inspección de diez años?', 'Vivienda; administrativo y docente de menos de 2.000 m²; comercial, pública concurrencia y aparcamiento de menos de 500 m², siempre sin zonas de riesgo especial alto ni de almacén. También los que solo tienen extintores, mantas, planos de evacuación o alumbrado de emergencia (artículo 22.2).'),
  ('¿Mi tienda o local pequeño necesita inspección cada diez años?', 'Si es de uso comercial, de menos de 500 m² y sin zonas de riesgo especial alto ni de almacén, no (artículo 22.2). Una zona de almacén en el local impide la excepción, según el texto. Confirme el uso y la superficie con un técnico.'),
  ('¿Qué pasa si no se pasa la inspección de diez años?', 'Puede encajar en la infracción grave de mantener en funcionamiento instalaciones sin haber superado las inspecciones obligatorias de la Ley 21/1992 (artículo 31.2.p), con multa de hasta 6.000.000 euros (artículo 34.1). Si la inspección encuentra incumplimientos, el organismo de control fija plazos y comunica a industria los muy graves o no corregidos (artículo 22.4 del Real Decreto 513/2017).'),
  ('¿Puedo hacer yo mismo el mantenimiento de mis extintores?', 'Solo las operaciones de la tabla I, con su propio personal; la tabla II la hace el fabricante o una mantenedora. Para hacerlo todo tendría que ser mantenedor, con declaración responsable, medios y seguro (anexo II, apartados 3 y 4, y artículos 14.2 y 16).'),
  ('¿Quién puede ser empresa mantenedora?', 'Una empresa con declaración responsable ante la comunidad autónoma, medios humanos y materiales, seguro de al menos 800.000 euros por siniestro y certificado de calidad (artículos 15 y 16).'),
  ('¿Cómo sé si mi mantenedora está habilitada?', 'Debe tener número de identificación en el Registro Integrado Industrial y declarar en el certificado que está habilitada para sus equipos (artículo 16.4 y anexo II, apartado 5).'),
  ('¿Hay que hacer un simulacro de evacuación al año?', 'Es obligatorio, al menos una vez al año, para las actividades que deben tener plan de autoprotección (Directriz Básica de Autoprotección, apartado 2.5.2). Para el resto, la Ley 31/1995 pide comprobar periódicamente las medidas de emergencia (artículo 20), sin fijar una cifra.'),
  ('¿Mi empresa necesita plan de autoprotección?', 'Solo si su actividad figura en el anexo I de la Directriz Básica de Autoprotección de 2026 (por ejemplo, residencias de mayores con 100 o más personas autorizadas, centros sanitarios con hospitalización o recintos de espectáculos de 1.000 personas o más), o si una administración se lo exige por especial riesgo (apartado 1.4 y anexo I).'),
  ('¿Sigue vigente el Real Decreto 393/2007?', 'No. Fue derogado por el Real Decreto 524/2023, que lo mantuvo provisionalmente, y dejó de aplicarse al publicarse la nueva directriz el 10 de octubre de 2026. Los planes ya existentes tienen cuatro años para adaptarse (Orden INT/1068/2026, acuerdo cuarto, y apartado 2.6.3).'),
  ('¿Cada cuánto se revisa el plan de autoprotección?', 'Al menos cada cinco años, salvo que una norma sectorial pida menos (Directriz Básica de Autoprotección, apartado 2.6).'),
  ('¿Quién tiene que hacer el plan de autoprotección?', 'Un técnico capacitado en la autoprotección frente a los riesgos de la actividad; lo firma también el titular, que es el responsable (apartado 2.2.3).'),
  ('¿Cada cuánto se cambian las mangueras de las bocas de incendio?', 'Al menos cada 20 años desde su puesta en servicio, salvo que el fabricante certifique más (tabla II del anexo II).'),
  ('¿Quién mantiene el alumbrado de emergencia?', 'Se mantiene según el Reglamento Electrotécnico para Baja Tensión (anexo II, apartado 8).'),
  ('¿Qué multa hay por no mantener los extintores?', 'En prevención, puede ser infracción grave si crea un riesgo grave (artículo 12.16.b de la ley de infracciones y sanciones: de 2.451 a 49.180 euros) o por no adoptar las medidas del artículo 20 de la Ley 31/1995 (artículo 12.10). En industria, el mantenimiento inadecuado es leve o, si puede suponer un peligro para las personas, grave (Ley 21/1992, artículo 31.2.m y 31.3.e), con multas de hasta 60.000 o hasta 6.000.000 euros (artículo 34.1).'),
  ('¿Qué cambia en un establecimiento industrial?', 'Inspección por organismo de control al menos cada cinco años, sea cual sea su nivel de riesgo, y comunicación a industria en 15 días hábiles de los incendios graves. Los muy pequeños (120 m² o menos y Qs de 42 MJ/m² o menos, en recinto propio) quedan casi fuera del reglamento (artículos 5.2, 13 y 16 del Real Decreto 164/2025).'),
  ('¿Puedo hacer la ronda por WhatsApp o Telegram?', 'Con Quickler contesta las preguntas de la lista por WhatsApp o Telegram, con notas de voz, texto y fotos, y recibe el informe en su formato en PDF o Word. La ley no exige un formato concreto. Quickler no sustituye a la persona responsable ni al técnico o la empresa mantenedora.'),
  ('¿Cuánto cuesta Quickler?', PRICE),
 ])

# "El problema" and "Cómo lo resuelve Quickler" (17 Dec 2026): see country_guides_es_common.es_panels for the fixed sentences.
from country_guides_es_common import es_panels
GUIDE.update(es_panels(
 ph='Pedir el certificado completo y no solo la factura',
 pt='El consejo de esta guía es pedir a la empresa mantenedora "el certificado con las listas de comprobación de cada mantenimiento, no solo la factura", anotar las revisiones de tres y seis meses que haga su propio personal y conservar las actas "al menos cinco años" (artículos 21.2 y 22.3). Con extintores, BIE, detección y alumbrado repartidos por el edificio, lo difícil es tener las fechas, las etiquetas y los certificados en un solo sitio.',
 sh='Haga la ronda de los equipos y deje cada revisión con su fecha',
 s1='Cree el Check de la ronda con la lista de esta guía: extintores (fecha de fabricación, retimbrado, etiqueta, presión, precinto), BIE, central de detección, alumbrado de emergencia, vías libres y puertas de emergencia, y la empresa mantenedora con su número del Registro Integrado Industrial.',
 s2='Envíelo a quien hace la revisión del establecimiento, repetido en los días que elija, por ejemplo cada tres meses.',
 s3='La persona recorre los equipos, manda una foto de cada etiqueta, manómetro y precinto, y dice el resultado y quién hizo cada operación.',
 s4='Cada equipo queda con la fecha de su última revisión, el resultado y su foto, las operaciones que haya hecho su propio personal, las deficiencias anotadas con su plazo y la fecha de cierre, y el historial de cambios.',
 s5='Comparta el Enlace con la empresa mantenedora o con quien inspeccione, o descargue el PDF o una hoja de cálculo con las revisiones.',
 no='No revisa los equipos, no sustituye a la empresa mantenedora, no decide si le toca la inspección por organismo de control y no habla en nombre de Industria ni de la Inspección de Trabajo y Seguridad Social.',
))
