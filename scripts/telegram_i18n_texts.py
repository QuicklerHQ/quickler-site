# Translations of the Telegram page and two feature pages (4 Dec 2026). Same claims as the English pages, nothing added.
# es = Spanish (Spain), it = Italian, pt = European Portuguese (Portugal, pt-PT).
def ul(items): return '<ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'
def p(*ps): return ''.join(f'<p>{x}</p>' for x in ps)
def faq(rows): return ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in rows)

T = {}

# ---------------------------------------------------------------- SPANISH
T['es'] = dict(
 locale='es_ES', htmllang='es', home='/es/', homeLabel='Volver a la página de inicio de Quickler',
 slugs=dict(telegram='telegram', several='varias-revisiones-y-personas', own='su-propio-formato'),
 day='Actualizado el 4 de diciembre de 2026', eyebrow='Función', inshort='En resumen', guide='La guía', faqlabel='Preguntas y respuestas',
 note='14 días de prueba gratis. No hace falta tarjeta para empezar. Sin contrato, cancele cuando quiera.',
 actions=[('Pruebe la demo', '/pages/demo.html'), ('Ver precios', '/pages/pricing.html')],
 ledeQ='La respuesta', introQ='Sobre esta página', takeQ='Lo esencial',
 telegram=dict(
  title='Telegram o WhatsApp: cada persona elige | Quickler',
  desc='Cada persona del equipo puede usar WhatsApp o Telegram. No hay que instalar ninguna aplicación nueva. El Registro sale igual en las dos.',
  h1='WhatsApp o Telegram. Cada persona elige.',
  lede='Cada persona de la cuenta puede usar WhatsApp o Telegram. No hay ninguna aplicación nueva que instalar ni ningún acceso que recordar.',
  take=['Cada persona de la cuenta puede usar WhatsApp o Telegram.', 'No hay ninguna aplicación nueva que instalar ni ningún acceso que recordar.', 'Las preguntas, las respuestas y el Registro son iguales en las dos.', 'Un mismo equipo puede usar las dos aplicaciones.', 'Quickler cuesta [[price:month]] al mes por cada número de teléfono, con 14 días de prueba gratis y sin tarjeta.'],
  panels=[
   ('Lo mismo en las dos aplicaciones', p('Se use la que se use, la experiencia es la misma: las preguntas llegan al chat y la persona responde con texto, notas de voz, fotos, documentos o una ubicación.', 'Un mismo equipo puede usar las dos. Los Registros salen iguales.', 'Funciona en iPhone y en Android, porque es la aplicación que ya tiene en el teléfono.')),
   ('El Registro y el precio', p('Use la aplicación que use cada persona, el Registro sale igual y la transcripción indica cuál se usó. Las fotos, las notas de voz, los documentos y las ubicaciones funcionan en las dos. Quickler cuesta [[price:month]] al mes por cada número de teléfono, con 14 días de prueba gratis y sin tarjeta.')),
  ],
  faq=[('¿Podemos usar Telegram en lugar de WhatsApp?', '<strong>Sí.</strong> Cada persona puede usar WhatsApp o Telegram.')],
  more='Otras funciones: <a href="/es/{several}/">varios Checks y varias personas a la vez</a> y <a href="/es/{own}/">su propio formato de informe</a>.'),
 several=dict(
  title='Varios Checks y varias personas en WhatsApp o Telegram | Quickler',
  desc='Una persona puede hacer todos los Checks que quiera por WhatsApp, uno tras otro, nombrando cada uno. Varias personas pueden hacer el mismo Check a la vez. Cada uno genera su propio Registro.',
  h1='Checks ilimitados y varias personas a la vez.',
  lede='Un número de teléfono puede hacer todos los Checks que tenga su empresa. Nombre el Check en WhatsApp y Quickler lo inicia. Termínelo, diga "nueva evaluación química" y empieza el siguiente. Cada Check genera su propio Registro, y varias personas pueden hacer el mismo Check al mismo tiempo.',
  take=['Las cuentas de pago tienen Checks ilimitados y personas ilimitadas. Se paga por número de teléfono, no por Check.', 'Nombre un Check en WhatsApp, por ejemplo "site inspection please", y Quickler inicia ese Check.', 'Si su mensaje no lo deja claro, Quickler le pregunta cuál, con una lista numerada de los Checks que más usa. Responda con el número o el nombre.', 'Pregunte qué Checks hay y recibirá la lista completa de su empresa.', '¿Hace varios seguidos? Envíe "nueva evaluación química", o una forma corta del nombre de cualquier Check, para iniciar el siguiente. Cada uno tiene su propio Registro.', 'Varias personas pueden hacer el mismo Check a la vez. Cada ronda es un Registro distinto.'],
  panels=[
   ('Inicie el Check que quiera', p('No necesita ningún menú. Envíe el nombre del Check, o una forma corta, en un texto o en una nota de voz. Quickler entiende a cuál de los Checks de su empresa se refiere y lo inicia. La lista entre la que elige son solo sus propios Checks.', 'Las palabras Start, Restart, Done o New por sí solas nunca reabren su último Check ni archivan un Registro vacío.')),
   ('Cuando no está claro cuál', p('Si su mensaje puede referirse a más de un Check, Quickler no adivina. Le pregunta cuál, con una lista numerada corta de los Checks que coinciden. Usted responde con el número o el nombre y ese Check empieza.', 'Pregunte qué Checks hay y recibirá la lista completa de su empresa.')),
   ('Varios Checks seguidos', p('Una persona en una visita puede necesitar una inspección del sitio, una evaluación de riesgo químico y una revisión contra incendios de una sola vez. Diga que ha terminado el primero. Después envíe "nueva evaluación química", o una forma corta del nombre de cualquier Check, para iniciar el siguiente. Cada Check tiene su propio Registro, así que nada se mezcla.', 'Cuando dice que ha terminado, Quickler responde una vez para avisar de que está preparando el informe. El Enlace de cada informe nombra su Registro ("Here is your report for..."), y si hace varios seguidos llegan en el orden en que los hizo. Vea <a href="/pages/feature-shareable-link.html">el Enlace para compartir</a>.')),
   ('Varias personas en el mismo Check', p('Varias personas pueden hacer el mismo Check a la vez, cada una en su teléfono. La ronda de cada persona es un Registro distinto, así que dos personas en el mismo Check nunca se pisan. Un Check cancelado se puede volver a enviar desde el panel.')),
   ('Quién hace qué Check, y cuándo', p('Cada Check tiene su propio calendario y sus propios recordatorios, y puede enviar un Check a una persona al instante. Está explicado en <a href="/pages/feature-schedules-send-now-chasing.html">Calendarios, Enviar ahora y recordatorios</a>.')),
   ('Cuánto cuesta', p('No se cobra por Check. Las cuentas de pago tienen Checks ilimitados, personas ilimitadas y no tienen límites de informes, fotos ni mensajes. Vea <a href="/pages/feature-pricing-per-phone-number.html">el precio por número de teléfono</a>.')),
  ],
  faq=[('¿Puede una persona hacer varias evaluaciones por WhatsApp?', 'Sí. Nombra el Check para iniciarlo, dice que ha terminado y nombra el siguiente, por ejemplo "nueva evaluación química". Cada Check genera su propio Registro.'), ('¿Hay un límite de Checks?', 'No. Las cuentas de pago tienen Checks ilimitados. Se paga por cada número de teléfono de la cuenta.'), ('¿Qué pasa si no digo qué Check?', 'Quickler le pregunta cuál, con una lista numerada de los Checks que más usa. Responda con el número o el nombre.'), ('¿Pueden dos personas hacer el mismo Check a la vez?', 'Sí. La ronda de cada persona es un Registro distinto.')],
  more='Todo esto funciona igual en Telegram: vea <a href="/es/{telegram}/">WhatsApp o Telegram</a>. También: <a href="/es/{own}/">su propio formato de informe</a>.'),
 own=dict(
  title='Su propio formato de informe, rellenado desde WhatsApp | Quickler',
  desc='Suba el diseño de su informe en Word. Quickler lo rellena desde el Registro y le da Word y PDF con las fotos en su sitio. No hay que aprender un diseño nuevo.',
  h1='Su propio formato, ya rellenado.',
  lede='La mayoría de las aplicaciones le imponen su propio informe. Con Quickler usa el suyo. Denos un informe que ya use, en Word, PDF, Excel o una foto de un formulario en papel, y Quickler saca las preguntas de él. Después de cada ronda rellena su diseño, en Word o PDF, con las fotos en el cuadro correcto.',
  take=['Dé a Quickler un informe que ya use y Quickler escribe las preguntas a partir de él.', 'Después de la ronda, su propio diseño en Word se rellena desde el Registro. Recibe Word y PDF.', 'Las fotos van en el cuadro correcto, cuatro por fila en el archivo Word, de no más de 3,5 cm de alto.', 'Las etiquetas como "Do:" mantienen la negrita con respuestas en texto normal. Una pregunta puede configurarse para imprimirse solo si está rellenada, como un número de referencia.', 'Lo rellena un código sencillo a partir de la página del Registro, así que lo que dice la página es lo que se imprime.'],
  panels=[
   ('Empiece con un informe que ya tenga', p('En el panel, añada las preguntas que necesita su informe, o suba un informe que ya use. Envíe Word, PDF, Excel o una foto de un formulario en papel, y Quickler escribe las preguntas a partir de él.')),
   ('Cómo se rellena', p('Cada pregunta de la página del Registro se asocia una sola vez, al configurar, con su lugar en su plantilla. Puede ver la correspondencia y corregirla. Después, cada descarga la rellena un código sencillo: lo que dice la pregunta en la página es exactamente lo que va en su lugar. No se reescribe nada al descargar.')),
   ('Lo que recibe', p('El menú de descarga muestra el Informe escrito en Word y en PDF. El PDF es ese archivo de Word impreso. Las fotos se dibujan cuatro por fila, de no más de 3,5 cm de alto. Si edita una palabra en la página del Registro, la siguiente descarga la muestra.')),
   ('Detalles pequeños que encajan con su formulario', p('Las etiquetas como "Do:" mantienen la negrita con respuestas en texto normal. Una pregunta puede configurarse para imprimirse solo si está rellenada, como un número de referencia.')),
   ('Relacionado', p('Las secciones formales, los datos de portada y el texto fijo están en <a href="/pages/feature-formal-reports.html">Informes formales</a>. Si no tiene un archivo Word, vea <a href="/pages/feature-our-format.html">nuestro formato</a>.')),
  ],
  faq=[('¿Puede Quickler rellenar mi propia plantilla de Word?', 'Sí. Su propio diseño se rellena desde el Registro y llega en Word y PDF.'), ('¿Y si no tengo plantilla?', 'Quickler tiene su propio formato.'), ('Si edito el Registro, ¿cambia la descarga?', 'Sí. Las descargas muestran lo que muestra la página del Registro.'), ('¿Puedo empezar con un formulario que ya uso?', 'Sí. Envíe Word, PDF, Excel o una foto de un formulario en papel, y Quickler escribe las preguntas a partir de él.')],
  more='Vea también: <a href="/es/{telegram}/">WhatsApp o Telegram</a> y <a href="/es/{several}/">varios Checks y varias personas a la vez</a>.'),
)

# ---------------------------------------------------------------- ITALIAN
T['it'] = dict(
 locale='it_IT', htmllang='it', home='/it/', homeLabel='Tornate alla pagina iniziale di Quickler',
 slugs=dict(telegram='telegram', several='piu-controlli-e-piu-persone', own='il-vostro-formato'),
 day='Aggiornato il 4 dicembre 2026', eyebrow='Funzionalità', inshort='In breve', guide='La guida', faqlabel='Domande e risposte',
 note='14 giorni di prova gratis. Nessuna carta necessaria per iniziare. Nessun contratto, disdite quando volete.',
 actions=[('Provate la demo', '/pages/demo.html'), ('Vedete i prezzi', '/pages/pricing.html')],
 ledeQ='La risposta', introQ='Su questa pagina', takeQ='In sintesi',
 telegram=dict(
  title='WhatsApp o Telegram: ognuno sceglie | Quickler',
  desc='Ogni persona del team può usare WhatsApp o Telegram. Nessuna nuova app da installare. Il Registro esce uguale con entrambe.',
  h1='WhatsApp o Telegram. Ognuno sceglie.',
  lede='Ogni persona dell\'account può usare WhatsApp o Telegram. Non c\'è nessuna nuova app da installare e nessun accesso da ricordare.',
  take=["Ogni persona dell'account può usare WhatsApp o Telegram.", "Non c'è nessuna nuova app da installare e nessun accesso da ricordare.", 'Domande, risposte e Registro sono uguali con entrambe.', 'Nello stesso team si possono usare tutte e due le app.', 'Quickler costa [[price:month]] al mese per ogni numero di telefono, con 14 giorni di prova gratis e senza carta.'],
  panels=[
   ('Lo stesso con entrambe le app', p('Qualunque app si usi, l\'esperienza è la stessa: le domande arrivano nella chat e la persona risponde con testo, messaggi vocali, foto, documenti o una posizione.', 'Nello stesso team si possono usare tutte e due. I Registri escono uguali.', 'Funziona su iPhone e su Android, perché è l\'app che c\'è già sul telefono.')),
   ('Il Registro e il prezzo', p('Qualunque app usi ciascuno, il Registro esce uguale e la trascrizione indica quale è stata usata. Foto, messaggi vocali, documenti e posizioni funzionano con entrambe. Quickler costa [[price:month]] al mese per ogni numero di telefono, con 14 giorni di prova gratis e senza carta.')),
  ],
  faq=[('Possiamo usare Telegram al posto di WhatsApp?', '<strong>Sì.</strong> Ogni persona può usare WhatsApp o Telegram.')],
  more='Altre funzionalità: <a href="/it/{several}/">più Check e più persone insieme</a> e <a href="/it/{own}/">il vostro formato di rapporto</a>.'),
 several=dict(
  title='Più Check e più persone su WhatsApp o Telegram | Quickler',
  desc='Una persona può fare tutti i Check che vuole su WhatsApp, uno dopo l\'altro, nominando ciascuno. Più persone possono fare lo stesso Check insieme. Ognuno ha il suo Registro.',
  h1='Check illimitati e più persone insieme.',
  lede='Un numero di telefono può fare tutti i Check della vostra azienda. Nominate il Check su WhatsApp e Quickler lo avvia. Finitelo, dite "nuova valutazione chimica" e parte il successivo. Ogni Check produce il suo Registro, e più persone possono fare lo stesso Check nello stesso momento.',
  take=['Gli account a pagamento hanno Check illimitati e persone illimitate. Si paga per numero di telefono, non per Check.', 'Nominate un Check su WhatsApp, per esempio "site inspection please", e Quickler avvia quel Check.', 'Se il messaggio non è chiaro, Quickler chiede quale, con un elenco numerato dei Check che usate di più. Rispondete con il numero o con il nome.', 'Chiedete quali Check ci sono e ricevete l\'elenco completo della vostra azienda.', 'Ne fate diversi di seguito? Inviate "nuova valutazione chimica", o una forma breve del nome di un Check, per avviare il successivo. Ognuno ha il suo Registro.', 'Più persone possono fare lo stesso Check insieme. Ogni giro è un Registro separato.'],
  panels=[
   ('Avviate il Check che volete', p('Non serve un menu. Inviate il nome del Check, o una forma breve, con un testo o un messaggio vocale. Quickler capisce quale dei Check della vostra azienda intendete e lo avvia. L\'elenco da cui sceglie contiene solo i vostri Check.', 'Start, Restart, Done o New da soli non riaprono mai l\'ultimo Check e non archiviano un Registro vuoto.')),
   ('Quando non è chiaro quale', p('Se il messaggio può riferirsi a più di un Check, Quickler non tira a indovinare. Chiede quale, con un breve elenco numerato dei Check che corrispondono. Rispondete con il numero o con il nome e quel Check parte.', 'Chiedete quali Check ci sono e ricevete l\'elenco completo della vostra azienda.')),
   ('Più Check di seguito', p('Una persona in sopralluogo può aver bisogno di un\'ispezione del sito, di una valutazione del rischio chimico e di un controllo antincendio in una volta sola. Dite di aver finito il primo. Poi inviate "nuova valutazione chimica", o una forma breve del nome di un Check, per avviare il successivo. Ogni Check ha il suo Registro, così nulla si mescola.', 'Quando dite di aver finito, Quickler risponde una volta per dire che sta preparando il rapporto. Il Link di ogni rapporto nomina il suo Registro ("Here is your report for..."), e se ne fate diversi di seguito arrivano nell\'ordine in cui li avete fatti. Vedete <a href="/pages/feature-shareable-link.html">il Link da condividere</a>.')),
   ('Più persone sullo stesso Check', p('Più persone possono fare lo stesso Check insieme, ciascuna sul proprio telefono. Il giro di ogni persona è un Registro separato, quindi due persone sullo stesso Check non si sovrascrivono mai. Un Check annullato può essere inviato di nuovo dalla dashboard.')),
   ('Chi fa quale Check, e quando', p('Ogni Check ha il suo programma e i suoi solleciti, e potete inviare un Check a una persona subito. Se ne parla in <a href="/pages/feature-schedules-send-now-chasing.html">Programmi, Invia ora e solleciti</a>.')),
   ('Quanto costa', p('Non c\'è un costo per Check. Gli account a pagamento hanno Check illimitati, persone illimitate e nessun limite su rapporti, foto o messaggi. Vedete <a href="/pages/feature-pricing-per-phone-number.html">il prezzo per numero di telefono</a>.')),
  ],
  faq=[('Una persona può fare più valutazioni su WhatsApp?', 'Sì. Nomina il Check per avviarlo, dice di aver finito e nomina il successivo, per esempio "nuova valutazione chimica". Ogni Check produce il suo Registro.'), ('C\'è un limite ai Check?', 'No. Gli account a pagamento hanno Check illimitati. Si paga per ogni numero di telefono dell\'account.'), ('Cosa succede se non dico quale Check?', 'Quickler chiede quale, con un elenco numerato dei Check che usate di più. Rispondete con il numero o con il nome.'), ('Due persone possono fare lo stesso Check nello stesso momento?', 'Sì. Il giro di ogni persona è un Registro separato.')],
  more='Tutto questo funziona allo stesso modo su Telegram: vedete <a href="/it/{telegram}/">WhatsApp o Telegram</a>. Vedete anche: <a href="/it/{own}/">il vostro formato di rapporto</a>.'),
 own=dict(
  title='Il vostro formato di rapporto, compilato da WhatsApp | Quickler',
  desc='Caricate il vostro modello di rapporto in Word. Quickler lo compila dal Registro e vi dà Word e PDF con le foto al posto giusto. Nessun nuovo layout da imparare.',
  h1='Il vostro formato, compilato per voi.',
  lede='La maggior parte delle app vi fa usare il suo rapporto. Con Quickler usate il vostro. Dateci un rapporto che già usate, in Word, PDF, Excel o la foto di un modulo cartaceo, e Quickler ricava le domande. Dopo ogni giro compila il vostro modello, in Word o PDF, con le foto nel riquadro giusto.',
  take=['Date a Quickler un rapporto che già usate. Scrive le domande partendo da quello.', 'Dopo il giro, il vostro modello Word viene compilato dal Registro. Ricevete Word e PDF.', 'Le foto stanno nel riquadro giusto, quattro per riga nel file Word, alte al massimo 3,5 cm.', 'Le etichette come "Do:" mantengono il grassetto con risposte in testo normale. Una domanda può essere impostata per stamparsi solo se compilata, come un numero di riferimento.', 'La compilazione è fatta da codice semplice a partire dalla pagina del Registro, quindi ciò che dice la pagina è ciò che si stampa.'],
  panels=[
   ('Partite da un rapporto che avete già', p('Nella dashboard, aggiungete le domande che servono al vostro rapporto, oppure caricate un rapporto che già usate. Inviate Word, PDF, Excel o la foto di un modulo cartaceo, e Quickler scrive le domande partendo da quello.')),
   ('Come viene compilato', p('Ogni domanda della pagina del Registro viene abbinata una sola volta, all\'impostazione, al suo posto nel vostro modello. Potete vedere l\'abbinamento e correggerlo. Poi ogni download viene compilato da codice semplice: ciò che dice la domanda nella pagina è esattamente ciò che va al suo posto. Niente viene riscritto al momento del download.')),
   ('Cosa ricevete', p('Il menu di download mostra il Rapporto scritto in Word e in PDF. Il PDF è quel file Word stampato. Le foto sono disposte quattro per riga, alte al massimo 3,5 cm. Se modificate una parola nella pagina del Registro, il download successivo la mostra.')),
   ('Piccoli dettagli che corrispondono al vostro modulo', p('Le etichette come "Do:" mantengono il grassetto con risposte in testo normale. Una domanda può essere impostata per stamparsi solo se compilata, come un numero di riferimento.')),
   ('Correlati', p('Sezioni formali, dati di copertina e testo fisso sono in <a href="/pages/feature-formal-reports.html">Rapporti formali</a>. Se non avete un file Word, vedete <a href="/pages/feature-our-format.html">il nostro formato</a>.')),
  ],
  faq=[('Quickler può compilare il mio modello Word?', 'Sì. Il vostro modello viene compilato dal Registro e arriva in Word e PDF.'), ('E se non ho un modello?', 'Quickler ha un suo formato.'), ('Se modifico il Registro, il download cambia?', 'Sì. I download mostrano ciò che mostra la pagina del Registro.'), ('Posso partire da un modulo che uso già?', 'Sì. Inviate Word, PDF, Excel o la foto di un modulo cartaceo, e Quickler scrive le domande partendo da quello.')],
  more='Vedete anche: <a href="/it/{telegram}/">WhatsApp o Telegram</a> e <a href="/it/{several}/">più Check e più persone insieme</a>.'),
)

# ---------------------------------------------------------------- EUROPEAN PORTUGUESE
T['pt'] = dict(
 locale='pt_PT', htmllang='pt', home='/pt/', homeLabel='Voltar à página inicial do Quickler',
 slugs=dict(telegram='telegram', several='varias-verificacoes-e-pessoas', own='seu-proprio-formato'),
 day='Atualizado a 4 de dezembro de 2026', eyebrow='Funcionalidade', inshort='Em resumo', guide='O guia', faqlabel='Perguntas e respostas',
 note='14 dias de teste grátis. Não precisa de cartão para começar. Sem contrato, cancele quando quiser.',
 actions=[('Experimente a demonstração', '/pages/demo.html'), ('Ver preços', '/pages/pricing.html')],
 ledeQ='A resposta', introQ='Sobre esta página', takeQ='O essencial',
 telegram=dict(
  title='WhatsApp ou Telegram: cada pessoa escolhe | Quickler',
  desc='Cada pessoa da equipa pode usar o WhatsApp ou o Telegram. Não precisa de instalar nenhuma aplicação nova. O Registo sai igual em ambas.',
  h1='WhatsApp ou Telegram. Cada pessoa escolhe.',
  lede='Cada pessoa da conta pode usar o WhatsApp ou o Telegram. Não há nenhuma aplicação nova para instalar nem início de sessão para decorar.',
  take=['Cada pessoa da conta pode usar o WhatsApp ou o Telegram.', 'Não há nenhuma aplicação nova para instalar nem início de sessão para decorar.', 'As perguntas, as respostas e o Registo são iguais nas duas.', 'Uma mesma equipa pode misturar as duas aplicações.', 'O Quickler custa [[price:month]] por mês por número de telefone, com 14 dias de teste grátis e sem cartão.'],
  panels=[
   ('A mesma coisa nas duas aplicações', p('Use a que usar, a experiência é a mesma: as perguntas chegam na conversa e a pessoa responde com texto, mensagens de voz, fotos, documentos ou uma localização.', 'Uma mesma equipa pode misturar as duas. Os Registos saem iguais.', 'Funciona no iPhone e no Android, porque é a aplicação que já está no telemóvel.')),
   ('O Registo e o preço', p('Seja qual for a aplicação de cada pessoa, o Registo sai igual e a transcrição mostra qual foi utilizada. Fotos, mensagens de voz, documentos e localizações funcionam em ambas. O Quickler custa [[price:month]] por mês por número de telefone, com 14 dias de teste grátis e sem cartão.')),
  ],
  faq=[('Podemos usar o Telegram em vez do WhatsApp?', '<strong>Sim.</strong> Cada pessoa pode usar o WhatsApp ou o Telegram.')],
  more='Outras funcionalidades em português: <a href="/pt/{several}/">vários Checks e várias pessoas ao mesmo tempo</a> e <a href="/pt/{own}/">o seu próprio formato de relatório</a>.'),
 several=dict(
  title='Vários Checks e várias pessoas no WhatsApp ou no Telegram | Quickler',
  desc='Uma pessoa pode fazer quantos Checks quiser pelo WhatsApp, um após o outro, a dizer o nome de cada um. Várias pessoas podem fazer o mesmo Check ao mesmo tempo. Cada um gera o seu Registo.',
  h1='Checks ilimitados e várias pessoas ao mesmo tempo.',
  lede='Um número de telefone pode fazer tantos Checks quantos a sua empresa tiver. Diga o nome do Check no WhatsApp e o Quickler inicia-o. Termine, diga "nova avaliação química" e começa o seguinte. Cada Check gera o seu próprio Registo, e várias pessoas podem fazer o mesmo Check ao mesmo tempo.',
  take=['As contas pagas têm Checks ilimitados e pessoas ilimitadas. Paga por número de telefone, não por Check.', 'Diga o nome de um Check no WhatsApp, por exemplo "site inspection please", e o Quickler inicia esse Check.', 'Se a sua mensagem não o deixar claro, o Quickler pergunta qual, com uma lista numerada dos Checks que mais usa. Responda com o número ou o nome.', 'Pergunte que Checks existem e recebe a lista completa da sua empresa.', 'Vai fazer vários seguidos? Envie "nova avaliação química", ou uma forma curta do nome de qualquer Check, para iniciar o seguinte. Cada um tem o seu Registo.', 'Várias pessoas podem fazer o mesmo Check ao mesmo tempo. Cada ronda é um Registo separado.'],
  panels=[
   ('Inicie o Check que quer', p('Não precisa de um menu. Envie o nome do Check, ou uma forma curta, por texto ou por mensagem de voz. O Quickler percebe qual dos Checks da sua empresa quis dizer e inicia-o. A lista de onde escolhe tem apenas os seus próprios Checks.', 'Start, Restart, Done ou New sozinhos nunca reabrem o seu último Check nem arquivam um Registo vazio.')),
   ('Quando não está claro qual', p('Se a sua mensagem puder significar mais do que um Check, o Quickler não adivinha. Pergunta qual, com uma lista numerada curta dos Checks que correspondem. Responda com o número ou o nome e esse Check começa.', 'Pergunte que Checks existem e recebe a lista completa da sua empresa.')),
   ('Vários Checks seguidos', p('Uma pessoa numa visita pode precisar de uma inspeção ao local, uma avaliação de riscos químicos e uma verificação de segurança contra incêndio de uma só vez. Diga que terminou o primeiro. Depois envie "nova avaliação química", ou uma forma curta do nome de qualquer Check, para iniciar o seguinte. Cada Check tem o seu próprio Registo, por isso nada se mistura.', 'Depois de dizer que terminou, o Quickler responde uma vez a avisar que está a preparar o relatório. O Link de cada relatório traz o nome do seu Registo ("Here is your report for..."), e quando faz vários seguidos chegam pela ordem em que foram feitos. Veja <a href="/pages/feature-shareable-link.html">o Link para partilhar</a>.')),
   ('Várias pessoas no mesmo Check', p('Várias pessoas podem fazer o mesmo Check ao mesmo tempo, cada uma no seu telemóvel. A ronda de cada pessoa é um Registo separado, por isso duas pessoas no mesmo Check nunca apagam o trabalho uma da outra. Um Check cancelado pode ser enviado de novo a partir do painel.')),
   ('Quem faz que Check, e quando', p('Cada Check tem o seu próprio agendamento e os seus próprios lembretes, e pode enviar um Check a uma pessoa de imediato. Isso está em <a href="/pages/feature-schedules-send-now-chasing.html">Agendamentos, Enviar agora e lembretes</a>.')),
   ('Quanto custa', p('Não há custo por Check. As contas pagas têm Checks ilimitados, pessoas ilimitadas e nenhum limite de relatórios, fotos ou mensagens. Veja <a href="/pages/feature-pricing-per-phone-number.html">o preço por número de telefone</a>.')),
  ],
  faq=[('Uma pessoa pode fazer várias avaliações pelo WhatsApp?', 'Sim. Diz o nome do Check para o iniciar, diz que terminou e diz o nome do seguinte, por exemplo "nova avaliação química". Cada Check gera o seu Registo.'), ('Existe um limite de Checks?', 'Não. As contas pagas têm Checks ilimitados. Paga por cada número de telefone da conta.'), ('O que acontece se eu não disser qual é o Check?', 'O Quickler pergunta qual, com uma lista numerada dos Checks que mais usa. Responda com o número ou o nome.'), ('Duas pessoas podem fazer o mesmo Check ao mesmo tempo?', 'Sim. A ronda de cada pessoa é um Registo separado.')],
  more='Tudo isto funciona da mesma forma no Telegram: veja <a href="/pt/{telegram}/">WhatsApp ou Telegram</a>. Veja também: <a href="/pt/{own}/">o seu próprio formato de relatório</a>.'),
 own=dict(
  title='O seu próprio formato de relatório, preenchido pelo WhatsApp | Quickler',
  desc='Envie o modelo do seu relatório em Word. O Quickler preenche-o a partir do Registo e entrega Word e PDF com as fotos no sítio certo. Sem layout novo para aprender.',
  h1='O seu próprio formato, preenchido para si.',
  lede='A maioria das aplicações obriga-o a usar o relatório delas. Com o Quickler usa o seu. Envie um relatório que já usa, em Word, PDF, Excel ou uma foto de um formulário em papel, e o Quickler descobre as perguntas. Depois de cada ronda, preenche o seu layout, em Word ou PDF, com as fotos na caixa certa.',
  take=['Dê ao Quickler um relatório que já usa. Escreve as perguntas a partir dele.', 'Depois da ronda, o seu próprio layout em Word é preenchido a partir do Registo. Recebe Word e PDF.', 'As fotos ficam na caixa certa, quatro por linha no ficheiro Word, com no máximo 3,5 cm de altura.', 'Rótulos como "Do:" mantêm o negrito com respostas em texto normal. Uma pergunta pode ser configurada para imprimir só quando estiver preenchida, como um número de referência.', 'O preenchimento é feito por código simples a partir da página do Registo, por isso o que a página diz é o que sai impresso.'],
  panels=[
   ('Comece com um relatório que já tem', p('No painel, adicione as perguntas de que o seu relatório precisa, ou envie um relatório que já usa. Envie Word, PDF, Excel ou uma foto de um formulário em papel, e o Quickler escreve as perguntas a partir dele.')),
   ('Como é preenchido', p('Cada pergunta da página do Registo é associada uma única vez, na configuração, ao seu lugar no seu modelo. Pode ver a associação e corrigi-la. Depois disso, cada download é preenchido por código simples: o que a pergunta diz na página é exatamente o que vai para o lugar dela. Nada é reescrito no momento do download.')),
   ('O que recebe', p('O menu de download mostra o Relatório escrito em Word e em PDF. O PDF é esse ficheiro Word impresso. As fotos são colocadas quatro por linha, com no máximo 3,5 cm de altura. Se editar uma palavra na página do Registo, o próximo download mostra a alteração.')),
   ('Pequenos detalhes que acompanham o seu formulário', p('Rótulos como "Do:" mantêm o negrito com respostas em texto normal. Uma pergunta pode ser configurada para imprimir só quando estiver preenchida, como um número de referência.')),
   ('Relacionado', p('Secções formais, dados de capa e texto fixo estão em <a href="/pages/feature-formal-reports.html">Relatórios formais</a>. Se não tem um ficheiro Word, veja <a href="/pages/feature-our-format.html">o nosso formato</a>.')),
  ],
  faq=[('O Quickler pode preencher o meu próprio modelo de Word?', 'Sim. O seu próprio layout é preenchido a partir do Registo e chega em Word e PDF.'), ('E se eu não tiver um modelo?', 'O Quickler tem o seu próprio formato.'), ('Se eu editar o Registo, o download muda?', 'Sim. Os downloads mostram o que a página do Registo mostra.'), ('Posso começar a partir de um formulário que já uso?', 'Sim. Envie Word, PDF, Excel ou uma foto de um formulário em papel, e o Quickler escreve as perguntas a partir dele.')],
  more='Veja também: <a href="/pt/{telegram}/">WhatsApp ou Telegram</a> e <a href="/pt/{several}/">vários Checks e várias pessoas ao mesmo tempo</a>.'),
)
