# Spanish law guide: higiene alimentaria en comercio minorista y hosteleria (Real Decreto 1021/2022), 17 Dec 2026.
# Reviewed note: areas/website/country-notes/es-higiene-alimentaria-appcc-temperaturas-comercio-minorista.md, review es-l1-review-batch2.md.
# Sources as on boe.es on 17 Dec 2026: RD 1021/2022 (consolidated, last update 21/12/2022), incl. DF 2.ª apartado doce (art. 30 RD 1086/2020).
# Conditions of the review: the APPCC principles are NOT explained (Reg. (CE) 852/2004 was not read; only what art. 20 of the RD says);
# no amounts or grades for sanctions (Ley 17/2011 etc. not read); no body is named as sanctioning authority; register and controls
# are "en su comunidad autonoma". The English abbreviation is never used.
from country_guides_es_common import base, gl, il, boe, PRICE_T, ol, ul, p, a, table, fuentes, B2

RD = boe('BOE-A-2022-21681', 'Real Decreto 1021/2022')
GFORM = gl('formacion-e-informacion-prl-trabajadores', 'nuestra guía de formación e información de los trabajadores')
GLUG = gl('lugares-de-trabajo-rd-486-orden-limpieza-botiquin', 'nuestra guía de lugares de trabajo')
GLEG = gl('legionela-plan-de-prevencion-y-control', 'nuestra guía de legionela')
GQUIM = il('/es/evaluacion-riesgo-quimico-desde-ficha-de-seguridad/', 'evaluación del riesgo químico desde la ficha de seguridad')

TEMP = table(['Alimento', 'Temperatura interna máxima o intervalo'], [
 ['Carne de ungulados domésticos y de caza mayor (excepto ratites)', 'igual o inferior a 7 °C'],
 ['Despojos de ungulados, de caza, de aves de corral y de lagomorfos', 'igual o inferior a 3 °C'],
 ['Carne de aves, de lagomorfos, de caza menor y de ratites', 'igual o inferior a 4 °C'],
 ['Preparados de carne', 'igual o inferior a 4 °C'],
 ['Carne picada', 'igual o inferior a 2 °C'],
 ['Productos de la pesca frescos, descongelados, y crustáceos y moluscos cocidos y refrigerados', 'próxima a la de fusión del hielo (0-4 °C)'],
 ['Leche cruda', '1-4 °C'],
 ['Pastelería rellena (salvo la estable a temperatura ambiente)', 'igual o inferior a 4 °C'],
 ['Frutas y vegetales cortados o pelados y zumos no pasteurizados listos para consumir, elaborados en el comercio', 'igual o inferior a 4 °C'],
 ['Congelados y ultracongelados', 'igual o inferior a -18 °C'],
])
PREP = table(['Comida preparada', 'Regla'], [
 ['Refrigerada, vida útil de más de 24 horas', 'temperatura interna de 4 °C o menos'],
 ['Refrigerada, vida útil de menos de 24 horas', 'temperatura interna de 8 °C o menos'],
 ['Congelada', '-18 °C o menos'],
 ['Mantenida en caliente', '63 °C o más'],
 ['Enfriado de lo preparado en caliente', 'de 60 °C a 10 °C en el centro, en menos de dos horas'],
 ['Recalentado', 'al menos 74 °C durante al menos 15 segundos en el centro, en el plazo de una hora desde que se retiran del frigorífico'],
])

GUIDE = base('higiene-alimentaria-comercio-minorista-rd-1021-2022', **B2,
 eyebrow='Guía · Higiene alimentaria',
 title='Higiene alimentaria en comercio minorista y hostelería: temperaturas, congelación y registros | Quickler',
 desc='Qué dice el Real Decreto 1021/2022 para comercios, bares y restaurantes: temperaturas de conservación, congelación y descongelación, anisakis, huevo, comidas preparadas, comidas testigo y el procedimiento APPCC con una persona responsable.',
 h1='Higiene alimentaria en comercio minorista y hostelería: qué temperaturas, qué congelación y qué registros pide el real decreto.',
 lede='El Real Decreto 1021/2022 fija requisitos de higiene para los establecimientos de comercio al por menor que manipulan, preparan, elaboran o venden alimentos, incluidos los de restauración y hostelería. Esta guía recoge, con el artículo en cada caso, las temperaturas de conservación, las reglas de congelación y descongelación, la congelación frente al anisakis, el huevo crudo, la carne picada, las comidas preparadas y las comidas testigo, y lo que dice el artículo 20 sobre el procedimiento APPCC con una persona responsable. El real decreto no fija cada cuánto se anotan las temperaturas ni exige una hoja de registro diaria: ese registro es práctica del plan APPCC de cada establecimiento. Con una lista de preguntas para la ronda. Esto es una guía práctica, no asesoramiento jurídico.',
 take=['Compruebe si su local es un establecimiento de comercio al por menor a efectos del real decreto: el que manipula, prepara, elabora o transforma alimentos y los almacena en el punto de venta o los entrega al consumidor final o a una colectividad, incluida la restauración y la hostelería (artículo 2.2.a).',
  'Tenga un procedimiento permanente basado en los principios del APPCC, creado, aplicado y actualizado, con una persona responsable de su aplicación (artículo 20).',
  'Respete las temperaturas de conservación de la tabla del artículo 4.1 y, en lo que no fija el texto, la de la etiqueta (artículo 4.2).',
  'Congele y descongele como dice el artículo 5: etiqueta con la fecha de congelación, descenso ininterrumpido hasta -18 °C y sin recongelar.',
  'En pescado para comer crudo o poco hecho, congele antes (anisakis) e informe al consumidor (artículo 8.1 y 8.2); la carne picada no se conserva de un día para otro (artículo 7.2).',
  'Anote la ronda con Quickler por WhatsApp o Telegram; el plan APPCC y la responsabilidad siguen siendo del establecimiento.'],
 panels=[
  ('Qué exige la norma', ul([
    'El real decreto regula requisitos de higiene en los establecimientos de comercio al por menor (artículo 1). Es establecimiento de comercio al por menor el que manipula, prepara, elabora o transforma alimentos y los almacena en el punto de venta o los entrega al consumidor final o a una colectividad, in situ o a distancia; incluye los locales ambulantes o provisionales, los almacenes de apoyo y los establecimientos de restauración y hostelería (artículo 2.2.a). Excluye la venta directa de productos primarios y el suministro ocasional por particulares en celebraciones religiosas, escolares, benéficas o municipales (artículo 2.2.a). Una colectividad es una escuela, empresa, hospital, residencia o medio de transporte (artículo 2.2.c).',
    '<strong>APPCC (artículo 20).</strong> Los establecimientos de comercio al por menor deben crear, aplicar y mantener actualizado un procedimiento permanente basado en los principios del APPCC, conforme al artículo 5 del Reglamento (CE) 852/2004, con una persona responsable de su aplicación. Puede aplicarse de forma simplificada, según la Comunicación de la Comisión 2020/C 199/01. La aplicación voluntaria de guías de prácticas correctas de higiene puede ser un medio para cumplir. Esta guía no explica esos principios, porque el reglamento europeo no lo hemos leído: solo dice lo que dice el artículo 20 del real decreto.',
    '<strong>Controles oficiales (artículo 21).</strong> La autoridad competente los hace con regularidad, según el riesgo, y los operadores dan acceso a las instalaciones, los equipos, los sistemas de información y la documentación (artículo 21, apartados 1 y 2). Para el registro de su establecimiento, las inspecciones y los modelos, consulte en su comunidad autónoma: el registro de los establecimientos es el de las comunidades autónomas (disposición final primera, que modifica el artículo 2.2 del Real Decreto 191/2011).',
    'El real decreto no fija con qué frecuencia se anotan las temperaturas ni exige un modelo de hoja: el artículo 4 fija las temperaturas límite y el artículo 20 el sistema permanente. Un registro diario es práctica del propio plan APPCC del establecimiento, no un plazo escrito en este real decreto.']),
    p('Fuentes: ' + RD + ' (artículos 1, 2, 20 y 21, y disposición final primera).')),
  ('Temperaturas de conservación (artículo 4)', p(
    'Temperaturas límite de la tabla del artículo 4.1, medidas como temperatura interna del alimento:'),
    TEMP,
    ul(['Moluscos bivalvos vivos y productos de la pesca vivos: una temperatura que no afecte negativamente a su inocuidad y viabilidad (artículo 4.1).',
      '<strong>Melones, sandías, piñas y papayas cortadas por la mitad o en cuartos:</strong> pueden estar a 20-25 °C un máximo de tres horas tras el corte y después van al expositor refrigerado; se registra la hora de corte y se indica, con un cartel, una etiqueta u otros medios, que el consumidor debe refrigerarla. El operador puede fijar otras condiciones si demuestra a la autoridad competente que se basan en evidencias científicas y garantizan la seguridad; los vegetales voluminosos cortados por la mitad (repollos, coliflores o similares) no precisan refrigeración (artículo 4.1, nota tras la tabla).',
      'Los productos sin temperatura fijada en este artículo ni en otra norma se conservan a la que indique la etiqueta (artículo 4.2). El transporte mantiene las temperaturas con medios adecuados (artículo 4.3).',
      'Pescado listo para consumir: la temperatura de la fila de productos de la pesca de la tabla, protegido y separado de los crudos (artículo 8.5). El hielo en exposición se repone cuantas veces haga falta (artículo 8.4).']),
    p('Fuentes: ' + RD + ' (artículos 4 y 8).')),
  ('Congelación y descongelación (artículo 5)', ul([
    'El equipo tiene potencia suficiente para alcanzar una temperatura central no superior a -18 °C con descenso ininterrumpido (apartado 4). Los arcones o cámaras de mantenimiento solo se usan si cumplen eso (apartado 5).',
    'Productos recibidos envasados: se mantiene la etiqueta original y se añade otra con la fecha de congelación (apartado 1.a). Materias primas sin envasar: recipiente apto y etiqueta con la fecha de llegada y la de congelación (apartado 1.b). Productos elaborados en el local: etiqueta con la fecha de elaboración, la de congelación y la de caducidad o consumo preferente (apartado 3).',
    '<strong>Registros (apartado 6):</strong> descripción del producto, cantidad, fecha de caducidad o de consumo preferente previas, fecha de congelación, nueva fecha de consumo preferente y, si se dona, el destino. No hacen falta si toda esa información va en la etiqueta, según el Reglamento (UE) 1169/2011, que esta guía no ha leído.',
    'Se descongela en refrigeración, evitando la contaminación cruzada y el contacto con los líquidos; excepciones: razones tecnológicas justificadas, el microondas o el agua corriente fría si se cocina inmediatamente (apartado 8). No se puede recongelar, salvo con una transformación posterior a la primera congelación (apartado 9). La carne fresca congelada no puede venderse descongelada (apartado 2).']),
    p('Fuentes: ' + RD + ' (artículo 5).')),
  ('Pescado crudo, huevo, carne picada y suministro entre comercios', ul([
    '<strong>Anisakis (artículo 8.1).</strong> Los productos de la pesca (excepto los de aguas continentales) y los cefalópodos que se vayan a consumir crudos, escabechados, en salazón o con un tratamiento insuficiente se congelan en toda la masa a -20 °C durante un mínimo de 24 horas o a -35 °C durante un mínimo de 15 horas; puede hacerse antes si está justificado documentalmente. Se aplica a los establecimientos que sirven comida a los consumidores finales o a las colectividades, o que elaboran estos productos para venderlos al consumidor final. Excepción para los productos de la acuicultura marina: cada lote va con una declaración del operador de origen que diga que proceden de acuicultura, que se criaron a partir de embriones, que se alimentaron solo con una dieta libre de parásitos viables peligrosos y que el operador verificó su ausencia con procedimientos aprobados por la autoridad competente; la declaración acompaña al lote, físicamente o por vía electrónica, y debe estar disponible antes de ponerlo en el mercado.',
    'Hay que informar al consumidor de que se han congelado, por ejemplo con un cartel o en la carta (artículo 8.2). No hace falta congelar si se cocinan a un mínimo de 60 °C en el centro durante al menos un minuto (artículo 8.3).',
    'Moluscos bivalvos vivos: se conserva la etiqueta del envase al menos sesenta días después de terminar su contenido (artículo 8.8).',
    '<strong>Huevo crudo (artículo 9).</strong> Para alimentos con un tratamiento térmico de 70 °C durante dos segundos en el centro, o de 63 °C durante veinte segundos y consumo inmediato; para productos sin ese tratamiento, ovoproductos de establecimientos autorizados. Los alimentos elaborados con el tratamiento de 70 °C que no sean estables a temperatura ambiente, y los elaborados con los ovoproductos del apartado 2, se conservan a 8 °C o menos y se consumen como máximo 24 horas después de su elaboración; se registra la fecha y la hora de elaboración (artículo 9.3).',
    '<strong>Carne picada (artículo 7.2).</strong> Se pica a petición y a la vista del comprador, o antes según las necesidades del día sin conservarla de un día para otro.',
    '<strong>Suministro entre establecimientos de distinta titularidad (artículo 3).</strong> Es marginal (hasta el 25 % del volumen anual, o un máximo de 500 kg a la semana en total), localizado y restringido; requiere declaración responsable y registros de los establecimientos, las cantidades y las fechas (artículo 3.5).',
    'Máquinas expendedoras: nombre o razón social, dirección y teléfono del operador visibles (artículo 12.1).']),
    p('Fuentes: ' + RD + ' (artículos 3, 7, 8, 9 y 12).')),
  ('Comidas preparadas y comidas testigo', p(
    'Para las comidas preparadas, el artículo 6 (y el artículo 10 para las zonas de degustación) remite al artículo 30 del Real Decreto 1086/2020. El texto de ese artículo 30 está en la disposición final segunda, apartado doce, del Real Decreto 1021/2022, que lo redacta de nuevo; esta guía lo lee ahí. No hemos abierto el Real Decreto 1086/2020 consolidado, y puede haber cambios posteriores a diciembre de 2022.'),
    ul(['Se elaboran con la menor antelación posible a su consumo y se sirven cuanto antes, salvo que se refrigeren, congelen o mantengan a 63 °C o más (artículo 30.2).',
      'El operador puede fijar otras temperaturas de refrigeración si demuestra a la autoridad competente que se basan en evidencias científicas y que se garantiza la seguridad (artículo 30.5).',
      'Las destinadas a refrigerar o congelar alcanzan esas temperaturas en el menor plazo posible (artículo 30.6).']),
    PREP,
    p('Lo recalentado que no se consuma se descarta y no se vuelve a calentar ni a almacenar; pueden aplicarse temperaturas de recalentamiento más bajas si la combinación de tiempo y temperatura es equivalente a efectos de destrucción de microorganismos (artículo 30.7). Los datos de la tabla son de los apartados 30.2, 30.3, 30.4, 30.6 y 30.7.',
    '<strong>Comidas testigo (artículo 30, apartados 8 a 10).</strong> Deben tenerlas quienes elaboren o sirvan comidas preparadas para residencias de mayores, centros de día, comedores escolares, escuelas infantiles, hospitales, campamentos infantiles u otras colectividades similares; los comedores colectivos con menú común; los medios de transporte; los eventos cuando sea la actividad principal de la empresa; y los encargos para grupos o eventos de más de 40 personas. Se conservan identificadas y fechadas, a 4 °C o menos o congeladas a -18 °C o menos, durante un mínimo de siete días, con una ración individual de al menos 100 g.',
    'Fuentes: ' + RD + ' (artículos 6 y 10, y disposición final segunda, apartado doce).')),
  ('Qué se registra', p(
    'El real decreto no exige un modelo único. Los registros que sí menciona son la hora de corte (artículo 4.1, nota), la congelación (artículo 5.6, salvo que toda la información vaya en la etiqueta), la fecha y la hora de elaboración de los alimentos con huevo (artículo 9.3), el suministro a otros comercios (artículo 3.5) y las etiquetas de los bivalvos durante sesenta días (artículo 8.8). Esta lista es de práctica, con la fuente de cada punto:'),
    ul(['Fecha, hora, persona, equipo o cámara, temperatura medida y límite aplicable según la tabla del artículo 4.1; qué se hizo si se superó.',
      'Congelación: los datos del artículo 5.6.',
      'Hora de corte de melón, sandía, piña o papaya (artículo 4.1, nota).',
      'Fecha y hora de elaboración de los alimentos con huevo (artículo 9.3).',
      'Etiquetas de moluscos bivalvos guardadas sesenta días (artículo 8.8).',
      'Congelación contra el anisakis: temperatura, tiempo y fecha, o el documento del proveedor (artículo 8.1).',
      'Comidas preparadas: tiempo de enfriado de 60 °C a 10 °C, temperatura de recalentado y comidas testigo, cuando proceda (artículo 30 del Real Decreto 1086/2020, según la disposición final segunda del Real Decreto 1021/2022). El texto no manda un registro de esas medidas; sí manda conservar las comidas testigo.',
      'Suministro a otros comercios: los datos del artículo 3.5.',
      'Persona responsable del plan APPCC (artículo 20).']),
    p('Fuentes: ' + RD + '.')),
  ('Sanciones', p(
    'El artículo 22 remite al régimen de infracciones de la Ley 17/2011 de seguridad alimentaria, de la Ley 33/2011 General de Salud Pública, de la Ley 14/1986 General de Sanidad y del Real Decreto 1945/1983. Esta guía no ha leído esas leyes y no da importes ni calificaciones. El texto del real decreto no dice quién sanciona; como indicación general, consulte en su comunidad autónoma.',
    'Fuentes: ' + RD + ' (artículo 22).')),
  ('Errores frecuentes', ol([
    'Conservar la carne picada de un día para otro (artículo 7.2).',
    'Recongelar sin una transformación intermedia (artículo 5.9).',
    'Congelar sin la fecha de congelación en la etiqueta (artículo 5.1 y 5.3).',
    'Servir pescado crudo sin congelación previa documentada ni información al cliente (artículo 8.1 y 8.2).',
    'Usar huevo crudo en elaboraciones sin tratamiento térmico en vez de ovoproductos (artículo 9.2).',
    'No tener una persona responsable del procedimiento APPCC (artículo 20).',
    'Tirar las etiquetas de los moluscos bivalvos antes de sesenta días (artículo 8.8).'])),
  fuentes([(RD, '21/12/2022')]),
  ('Normas relacionadas', ul([
    '<strong>Formación e información:</strong> ' + GFORM + '. La formación de los manipuladores no se trata en esta guía.',
    '<strong>Productos de limpieza:</strong> ' + GQUIM + '.',
    '<strong>Lugares de trabajo:</strong> ' + GLUG + '.',
    '<strong>Legionela, para los equipos de agua:</strong> ' + GLEG + '.']),
    p('Fuentes: ' + RD + '. El Real Decreto 3484/2000, sobre comidas preparadas, está derogado (disposición derogatoria única, letra f) y no debe citarse como vigente.')),
  ('Lista de preguntas para la ronda', p('Estas preguntas sirven para la ronda por el establecimiento y para una ficha de inspección. En cada pregunta de Sí o No, Sí es la buena respuesta; elija N/A si no aplica.'),
    p('<strong>Plan y responsable</strong>'),
    ol(['Establecimiento, persona que hace la ronda y fecha.',
      'Persona responsable del procedimiento APPCC; procedimiento actualizado.'], 1),
    p('<strong>Temperaturas</strong>'),
    ol(['Cámaras y vitrinas: temperatura interna medida y límite aplicable según el artículo 4.1.',
      'Acción tomada si se superó el límite.',
      'Melón, sandía, piña o papaya cortados: hora de corte registrada y cartel o etiqueta.',
      'Congelador: -18 °C o menos con descenso ininterrumpido.'], 3),
    p('<strong>Congelación y elaboración</strong>'),
    ol(['Productos congelados con etiqueta y fecha de congelación; sin recongelar.',
      'Pescado para comer crudo o poco hecho: congelación documentada e información al consumidor.',
      'Carne picada: no conservada de un día para otro.',
      'Alimentos con huevo: fecha y hora de elaboración; 8 °C o menos y máximo 24 horas si corresponde.',
      'Comidas preparadas: enfriado de 60 °C a 10 °C en menos de dos horas, recalentado a 74 °C o más y comidas testigo, si corresponde.'], 7),
    p('<strong>Etiquetas y suministro</strong>'),
    ol(['Etiquetas de moluscos bivalvos guardadas sesenta días.',
      'Suministro a otros establecimientos: declaración responsable y registro de cantidades y fechas.'], 12)),
  ('Hacerlo desde el móvil con Quickler', p(
    'Lo lento no es la ley, es pasar las lecturas a limpio. Con Quickler recorre el establecimiento y responde por WhatsApp o Telegram, con notas de voz, texto o fotos. Quickler coloca cada cosa en su sitio y usted recibe el informe en su formato, en PDF o Word. Vea también ' + il('/es/telegram/', 'WhatsApp o Telegram') + '.',
    'Quickler no sustituye a su plan APPCC ni a la persona responsable: el plan, las mediciones y la responsabilidad siguen siendo del establecimiento. Quickler le ahorra volver a escribir lo que ya dijo y fotografió.')),
 ],
 faq=[
  ('¿A quién se aplica el Real Decreto 1021/2022?', 'A los establecimientos de comercio al por menor: los que manipulan, preparan, elaboran o transforman alimentos y los almacenan en el punto de venta o los entregan al consumidor final o a una colectividad, incluida la restauración y la hostelería. Fuente: artículo 2.2.a.'),
  ('¿Es obligatorio el APPCC en un bar o una tienda?', 'Sí: los establecimientos de comercio al por menor deben crear, aplicar y mantener actualizado un procedimiento permanente basado en los principios del APPCC, con una persona responsable de su aplicación. Puede aplicarse de forma simplificada. Fuente: artículo 20.'),
  ('¿Cada cuánto hay que anotar las temperaturas?', 'El real decreto no fija una frecuencia ni un modelo de hoja: fija las temperaturas límite (artículo 4) y el procedimiento permanente (artículo 20). Un registro diario es práctica del plan APPCC de cada establecimiento.'),
  ('¿A qué temperatura se conserva la carne picada?', 'A 2 °C o menos, y se pica a petición y a la vista del comprador, o antes según las necesidades del día sin conservarla de un día para otro. Fuente: artículos 4.1 y 7.2.'),
  ('¿A qué temperatura se conservan los congelados?', 'A -18 °C o menos. Fuente: artículo 4.1.'),
  ('¿Qué hay que poner en la etiqueta de un producto congelado en el local?', 'Si es un producto elaborado en el local, la fecha de elaboración, la de congelación y la de caducidad o consumo preferente. Fuente: artículo 5.3.'),
  ('¿Se puede recongelar un alimento descongelado?', 'No, salvo que haya una transformación posterior a la primera congelación. La carne fresca congelada no puede venderse descongelada. Fuente: artículo 5.9 y 5.2.'),
  ('¿Cómo se descongela?', 'En refrigeración, evitando la contaminación cruzada y el contacto con los líquidos; excepciones: razones tecnológicas justificadas, microondas o agua corriente fría si se cocina inmediatamente. Fuente: artículo 5.8.'),
  ('¿Qué hay que hacer con el pescado que se come crudo?', 'Congelarlo en toda la masa a -20 °C durante un mínimo de 24 horas o a -35 °C durante un mínimo de 15 horas, e informar al consumidor de que se ha congelado. No hace falta congelar si se cocina a un mínimo de 60 °C en el centro durante al menos un minuto. Fuente: artículo 8.1 a 8.3.'),
  ('¿Cuánto tiempo hay que guardar las etiquetas de los moluscos bivalvos?', 'Al menos sesenta días después de terminar su contenido. Fuente: artículo 8.8.'),
  ('¿Puedo usar huevo crudo en una elaboración?', 'Para alimentos con tratamiento térmico de 70 °C durante dos segundos en el centro, o de 63 °C durante veinte segundos y consumo inmediato; para productos sin ese tratamiento, ovoproductos de establecimientos autorizados. Fuente: artículo 9.'),
  ('¿Qué temperatura exige el recalentado de comidas preparadas?', 'Al menos 74 °C durante al menos quince segundos en el centro del alimento, en el plazo de una hora desde que se retiran del frigorífico; lo recalentado que no se consuma se descarta. Fuente: artículo 30.7 del Real Decreto 1086/2020, tal como lo redacta la disposición final segunda del Real Decreto 1021/2022.'),
  ('¿Qué son las comidas testigo y quién las debe tener?', 'Una ración individual de al menos 100 g, conservada identificada y fechada a 4 °C o menos, o congelada a -18 °C o menos, durante un mínimo de siete días. La deben tener, entre otros, quienes sirven comidas preparadas a residencias, comedores escolares, escuelas infantiles u hospitales y en encargos para más de 40 personas. Fuente: artículo 30.8 a 30.10.'),
  ('¿Qué multa hay por incumplir el real decreto?', 'El artículo 22 remite al régimen de infracciones de la Ley 17/2011, la Ley 33/2011, la Ley 14/1986 y el Real Decreto 1945/1983. Esta guía no da importes ni calificaciones porque no hemos leído esas leyes; en su comunidad autónoma le dirán el procedimiento.'),
  ('¿Puedo hacer la ronda por WhatsApp o Telegram?', 'Con Quickler responde a las preguntas de la ronda por WhatsApp o Telegram, con notas de voz, texto o fotos, y recibe el informe en su formato en PDF o Word. No sustituye a su plan APPCC ni a la persona responsable.'),
  ('¿Cuánto cuesta Quickler?', PRICE_T),
 ])

# "El problema" and "Cómo lo resuelve Quickler" (17 Dec 2026): see country_guides_es_common.es_panels for the fixed sentences.
from country_guides_es_common import es_panels
GUIDE.update(es_panels(
 ph='Un plan APPCC que solo se ve en la ronda de cada día',
 pt='El real decreto "no fija cada cuánto se anotan las temperaturas ni exige una hoja de registro diaria": ese registro es práctica del plan APPCC de cada establecimiento. Lo que sí exige es un procedimiento permanente con una persona responsable (artículo 20) y respetar las temperaturas de la tabla del artículo 4.1. La dificultad está en que las lecturas de cámaras, vitrinas y congeladores se tomen y se guarden a diario, con la hora y quién las hizo.',
 sh='Haga la ronda de temperaturas desde el móvil y deje cada lectura anotada',
 s1='Cree el Check de la ronda a partir de su hoja actual de temperaturas o de la lista de esta guía. Preguntas: cada cámara, vitrina y congelador con su temperatura, si está dentro del límite del artículo 4.1 (sí o no), la hora de corte de melón, sandía, piña o papaya, y la fecha y hora de elaboración de los alimentos con huevo.',
 s2='Envíelo a la persona de cada turno que hace la ronda, repetido en los días que elija.',
 s3='Delante de cada equipo manda una foto de la pantalla del termómetro y dice la lectura, y si se pasó del límite, qué hizo.',
 s4='Cada lectura queda con su equipo, su hora, quién la tomó y su foto. Con un «no» en «dentro del límite», queda anotada la acción que la persona dijo haber tomado, y su empresa puede pasar ese Fallo a la Lista por hacer.',
 s5='Comparta el Enlace con quien vaya a verlo o descargue el PDF, o una hoja de cálculo con las lecturas de cada día.',
 no='No mide las temperaturas, no sustituye a su plan APPCC ni a la persona responsable, no decide qué límite se aplica a cada producto y no habla en nombre de la autoridad competente.',
))
