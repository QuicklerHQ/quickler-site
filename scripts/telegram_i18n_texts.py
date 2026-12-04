# Translations of the Telegram page and two feature pages (4 Dec 2026). Same claims as the English pages, nothing added.
# es = Spanish (Spain), it = Italian, pt = Brazilian Portuguese (pt-BR).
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
  take=['Cada persona de la cuenta puede usar WhatsApp o Telegram.', 'No hay ninguna aplicación nueva que instalar ni ningún acceso que recordar.', 'Las preguntas, las respuestas y el Registro son iguales en las dos.', 'Un mismo equipo puede mezclar las dos aplicaciones.', 'Quickler cuesta £75 al mes por cada número de teléfono, con 14 días de prueba gratis y sin tarjeta.'],
  panels=[
   ('Lo mismo en las dos aplicaciones', p('Use la que use, la experiencia es la misma: las preguntas llegan al chat y la persona responde con texto, notas de voz, fotos, documentos o una ubicación.', 'Un mismo equipo puede mezclar las dos. Los Registros salen iguales.', 'Funciona en iPhone y en Android, porque es la aplicación que ya está en el teléfono.')),
   ('El Registro y el precio', p('Use la aplicación que use cada persona, el Registro sale igual y la transcripción indica cuál se usó. Las fotos, las notas de voz, los documentos y las ubicaciones funcionan en las dos. Quickler cuesta £75 al mes por cada número de teléfono, con 14 días de prueba gratis y sin tarjeta.')),
  ],
  faq=[('¿Podemos usar Telegram en lugar de WhatsApp?', '<strong>Sí.</strong> Cada persona puede usar WhatsApp o Telegram.')],
  more='Otras funciones en español: <a href="/es/{several}/">varias revisiones y varias personas a la vez</a> y <a href="/es/{own}/">su propio formato de informe</a>.'),
 several=dict(
  title='Varias revisiones y varias personas en WhatsApp o Telegram | Quickler',
  desc='Una persona puede hacer cuantas revisiones quiera por WhatsApp, una tras otra, nombrando cada una. Varias personas pueden hacer la misma revisión a la vez. Cada una genera su propio Registro.',
  h1='Revisiones ilimitadas y varias personas a la vez.',
  lede='Un número de teléfono puede hacer tantas Revisiones como tenga su empresa. Nombre la Revisión en WhatsApp y Quickler la inicia. Termínela, diga "new COSHH" y empieza la siguiente. Cada Revisión genera su propio Registro, y varias personas pueden hacer la misma Revisión al mismo tiempo.',
  take=['Las cuentas de pago tienen Revisiones ilimitadas y personas ilimitadas. Se paga por número de teléfono, no por Revisión.', 'Nombre una Revisión en WhatsApp, por ejemplo "site inspection please", y Quickler inicia esa Revisión.', 'Si su mensaje no lo deja claro, Quickler le pregunta cuál, con una lista numerada de las Revisiones que más usa. Responda con el número o el nombre.', 'Pregunte qué Revisiones hay y recibirá la lista completa de su empresa.', '¿Hace varias seguidas? Envíe "new COSHH", o una forma corta del nombre de cualquier Revisión, para iniciar la siguiente. Cada una tiene su propio Registro.', 'Varias personas pueden hacer la misma Revisión a la vez. Cada ronda es un Registro distinto.'],
  panels=[
   ('Inicie la Revisión que quiera', p('No necesita un menú. Envíe el nombre de la Revisión, o una forma corta, en un texto o en una nota de voz. Quickler entiende a cuál de las Revisiones de su empresa se refiere y la inicia. La lista de la que elige son solo sus propias Revisiones.', 'Las palabras Start, Restart, Done o New por sí solas nunca reabren su última Revisión ni archivan un Registro vacío.')),
   ('Cuando no está claro cuál', p('Si su mensaje puede referirse a más de una Revisión, Quickler no adivina. Le pregunta cuál, con una lista numerada corta de las Revisiones que coinciden. Usted responde con el número o el nombre y esa Revisión empieza.', 'Pregunte qué Revisiones hay y recibirá la lista completa de su empresa.')),
   ('Varias Revisiones seguidas', p('Una persona en una visita puede necesitar una inspección del sitio, una evaluación COSHH y una revisión contra incendios de una sola vez. Diga que ha terminado la primera. Después envíe "new COSHH", o una forma corta del nombre de cualquier Revisión, para iniciar la siguiente. Cada Revisión tiene su propio Registro, así que nada se mezcla.', 'Cuando dice que ha terminado, Quickler responde una vez para avisar de que está preparando el informe. El Enlace de cada informe nombra su Registro ("Here is your report for..."), y si hace varios seguidos llegan en el orden en que los hizo. Vea <a href="/pages/feature-shareable-link.html">el Enlace para compartir</a> (en inglés).')),
   ('Varias personas en la misma Revisión', p('Varias personas pueden hacer la misma Revisión a la vez, cada una en su teléfono. La ronda de cada persona es un Registro distinto, así que dos personas en la misma Revisión nunca se pisan. Una Revisión cancelada se puede volver a enviar desde el panel.')),
   ('Quién hace qué Revisión, y cuándo', p('Cada Revisión tiene su propio calendario y sus propios recordatorios, y puede enviar una Revisión a una persona al instante. Está explicado en <a href="/pages/feature-schedules-send-now-chasing.html">Calendarios, Enviar ahora y recordatorios</a> (en inglés).')),
   ('Cuánto cuesta', p('No se cobra por Revisión. Las cuentas de pago tienen Revisiones ilimitadas, personas ilimitadas y no tienen límites de informes, fotos ni mensajes. Vea <a href="/pages/feature-pricing-per-phone-number.html">el precio por número de teléfono</a> (en inglés).')),
  ],
  faq=[('¿Puede una persona hacer varias evaluaciones por WhatsApp?', 'Sí. Nombra la Revisión para iniciarla, dice que ha terminado y nombra la siguiente, por ejemplo "new COSHH". Cada Revisión genera su propio Registro.'), ('¿Hay un límite de Revisiones?', 'No. Las cuentas de pago tienen Revisiones ilimitadas. Se paga por cada número de teléfono de la cuenta.'), ('¿Qué pasa si no digo qué Revisión?', 'Quickler le pregunta cuál, con una lista numerada de las Revisiones que más usa. Responda con el número o el nombre.'), ('¿Pueden dos personas hacer la misma Revisión a la vez?', 'Sí. La ronda de cada persona es un Registro distinto.')],
  more='Todo esto funciona igual en Telegram: vea <a href="/es/{telegram}/">WhatsApp o Telegram</a>. También: <a href="/es/{own}/">su propio formato de informe</a>.'),
 own=dict(
  title='Su propio formato de informe, rellenado desde WhatsApp | Quickler',
  desc='Suba el diseño de su informe en Word. Quickler lo rellena desde el Registro y le da Word y PDF con las fotos en su sitio. No hay que aprender un diseño nuevo.',
  h1='Su propio formato, rellenado por usted.',
  lede='La mayoría de las aplicaciones le obligan a usar su informe. Con Quickler usa el suyo. Dénos un informe que ya use, en Word, PDF, Excel o una foto de un formulario en papel, y Quickler deduce las preguntas. Después de cada ronda rellena su diseño, en Word o PDF, con las fotos en el cuadro correcto.',
  take=['Dé a Quickler un informe que ya use. Escribe las preguntas a partir de él.', 'Después de la ronda, su propio diseño en Word se rellena desde el Registro. Recibe Word y PDF.', 'Las fotos van en el cuadro correcto, cuatro por fila en el archivo Word, de no más de 3,5 cm de alto.', 'Las etiquetas como "Do:" mantienen la negrita con respuestas en texto normal. Una pregunta puede configurarse para imprimirse solo si está rellenada, como un número de referencia.', 'El relleno lo hace código sencillo a partir de la página del Registro, así que lo que dice la página es lo que se imprime.'],
  panels=[
   ('Empiece con un informe que ya tenga', p('En el panel, añada las preguntas que necesita su informe, o suba un informe que ya use. Envíe Word, PDF, Excel o una foto de un formulario en papel, y Quickler escribe las preguntas a partir de él.')),
   ('Cómo se rellena', p('Cada pregunta de la página del Registro se asocia una sola vez, al configurar, con su lugar en su plantilla. Puede ver la correspondencia y corregirla. Después, cada descarga se rellena con código sencillo: lo que dice la pregunta en la página es exactamente lo que va en su lugar. No se reescribe nada al descargar.')),
   ('Lo que recibe', p('El menú de descarga muestra el Informe escrito en Word y en PDF. El PDF es ese archivo Word impreso. Las fotos se dibujan cuatro por fila, de no más de 3,5 cm de alto. Si edita una palabra en la página del Registro, la siguiente descarga la muestra.')),
   ('Detalles pequeños que encajan con su formulario', p('Las etiquetas como "Do:" mantienen la negrita con respuestas en texto normal. Una pregunta puede configurarse para imprimirse solo si está rellenada, como un número de referencia.')),
   ('Relacionado', p('Las secciones formales, los datos de portada y el texto fijo están en <a href="/pages/feature-formal-reports.html">Informes formales</a> (en inglés). Si no tiene un archivo Word, vea <a href="/pages/feature-our-format.html">nuestro formato</a> (en inglés).')),
  ],
  faq=[('¿Puede Quickler rellenar mi propia plantilla de Word?', 'Sí. Su propio diseño se rellena desde el Registro y llega en Word y PDF.'), ('¿Y si no tengo plantilla?', 'Quickler tiene su propio formato.'), ('Si edito el Registro, ¿cambia la descarga?', 'Sí. Las descargas muestran lo que muestra la página del Registro.'), ('¿Puedo empezar con un formulario que ya uso?', 'Sí. Envíe Word, PDF, Excel o una foto de un formulario en papel, y Quickler escribe las preguntas a partir de él.')],
  more='Vea también: <a href="/es/{telegram}/">WhatsApp o Telegram</a> y <a href="/es/{several}/">varias revisiones y varias personas a la vez</a>.'),
)

# ---------------------------------------------------------------- ITALIAN
T['it'] = dict(
 locale='it_IT', htmllang='it', home='/it/', homeLabel='Torna alla pagina iniziale di Quickler',
 slugs=dict(telegram='telegram', several='piu-controlli-e-piu-persone', own='il-vostro-formato'),
 day='Aggiornato il 4 dicembre 2026', eyebrow='Funzionalità', inshort='In breve', guide='La guida', faqlabel='Domande e risposte',
 note='14 giorni di prova gratis. Nessuna carta per iniziare. Nessun contratto, disdite quando volete.',
 actions=[('Provate la demo', '/pages/demo.html'), ('Vedi i prezzi', '/pages/pricing.html')],
 ledeQ='La risposta', introQ='Su questa pagina', takeQ='In sintesi',
 telegram=dict(
  title='WhatsApp o Telegram: ognuno sceglie | Quickler',
  desc='Ogni persona del team può usare WhatsApp o Telegram. Nessuna nuova app da installare. Il Record esce uguale con entrambe.',
  h1='WhatsApp o Telegram. Ognuno sceglie.',
  lede='Ogni persona dell\'account può usare WhatsApp o Telegram. Non c\'è nessuna nuova app da installare e nessun accesso da ricordare.',
  take=["Ogni persona dell'account può usare WhatsApp o Telegram.", "Non c'è nessuna nuova app da installare e nessun accesso da ricordare.", 'Domande, risposte e Record sono uguali con entrambe.', 'Un team può usare le due app insieme.', 'Quickler costa £75 al mese per ogni numero di telefono, con 14 giorni di prova gratis e senza carta.'],
  panels=[
   ('Lo stesso con entrambe le app', p('Qualunque app usi, l\'esperienza è la stessa: le domande arrivano nella chat e la persona risponde con testo, messaggi vocali, foto, documenti o una posizione.', 'Un team può usarle entrambe insieme. I Record escono uguali.', 'Funziona su iPhone e su Android, perché è l\'app che c\'è già sul telefono.')),
   ('Il Record e il prezzo', p('Qualunque app usi ciascuno, il Record esce uguale e la trascrizione indica quale è stata usata. Foto, messaggi vocali, documenti e posizioni funzionano con entrambe. Quickler costa £75 al mese per ogni numero di telefono, con 14 giorni di prova gratis e senza carta.')),
  ],
  faq=[('Possiamo usare Telegram al posto di WhatsApp?', '<strong>Sì.</strong> Ogni persona può usare WhatsApp o Telegram.')],
  more='Altre funzionalità in italiano: <a href="/it/{several}/">più controlli e più persone insieme</a> e <a href="/it/{own}/">il vostro formato di rapporto</a>.'),
 several=dict(
  title='Più controlli e più persone su WhatsApp o Telegram | Quickler',
  desc='Una persona può fare quanti controlli vuole su WhatsApp, uno dopo l\'altro, nominando ciascuno. Più persone possono fare lo stesso controllo insieme. Ognuno ha il suo Record.',
  h1='Controlli illimitati e più persone insieme.',
  lede='Un numero di telefono può fare tutti i Controlli che ha la vostra azienda. Nominate il Controllo su WhatsApp e Quickler lo avvia. Finitelo, dite "new COSHH" e parte il successivo. Ogni Controllo produce il suo Record, e più persone possono fare lo stesso Controllo nello stesso momento.',
  take=['Gli account a pagamento hanno Controlli illimitati e persone illimitate. Si paga per numero di telefono, non per Controllo.', 'Nominate un Controllo su WhatsApp, per esempio "site inspection please", e Quickler avvia quel Controllo.', 'Se il messaggio non è chiaro, Quickler chiede quale, con un elenco numerato dei Controlli che usate di più. Rispondete con il numero o con il nome.', 'Chiedete quali Controlli ci sono e ricevete l\'elenco completo della vostra azienda.', 'Ne fate diversi di seguito? Inviate "new COSHH", o una forma breve del nome di un Controllo, per avviare il successivo. Ognuno ha il suo Record.', 'Più persone possono fare lo stesso Controllo insieme. Ogni giro è un Record separato.'],
  panels=[
   ('Avviate il Controllo che volete', p('Non serve un menu. Inviate il nome del Controllo, o una forma breve, con un testo o un messaggio vocale. Quickler capisce quale dei Controlli della vostra azienda intendete e lo avvia. L\'elenco da cui sceglie contiene solo i vostri Controlli.', 'Start, Restart, Done o New da soli non riaprono mai l\'ultimo Controllo e non archiviano un Record vuoto.')),
   ('Quando non è chiaro quale', p('Se il messaggio può riferirsi a più di un Controllo, Quickler non tira a indovinare. Chiede quale, con un breve elenco numerato dei Controlli che corrispondono. Rispondete con il numero o con il nome e quel Controllo parte.', 'Chiedete quali Controlli ci sono e ricevete l\'elenco completo della vostra azienda.')),
   ('Più Controlli di seguito', p('Una persona in sopralluogo può aver bisogno di un\'ispezione del sito, di una valutazione COSHH e di un controllo antincendio in una volta sola. Dite di aver finito il primo. Poi inviate "new COSHH", o una forma breve del nome di un Controllo, per avviare il successivo. Ogni Controllo ha il suo Record, così nulla si mescola.', 'Quando dite di aver finito, Quickler risponde una volta per dire che sta preparando il rapporto. Il Link di ogni rapporto nomina il suo Record ("Here is your report for..."), e se ne fate diversi di seguito arrivano nell\'ordine in cui li avete fatti. Vedi <a href="/pages/feature-shareable-link.html">il Link da condividere</a> (in inglese).')),
   ('Più persone sullo stesso Controllo', p('Più persone possono fare lo stesso Controllo insieme, ciascuna sul proprio telefono. Il giro di ogni persona è un Record separato, quindi due persone sullo stesso Controllo non si sovrascrivono mai. Un Controllo annullato può essere inviato di nuovo dalla dashboard.')),
   ('Chi fa quale Controllo, e quando', p('Ogni Controllo ha il suo programma e i suoi solleciti, e potete inviare un Controllo a una persona subito. Se ne parla in <a href="/pages/feature-schedules-send-now-chasing.html">Programmi, Invia ora e solleciti</a> (in inglese).')),
   ('Quanto costa', p('Non c\'è un costo per Controllo. Gli account a pagamento hanno Controlli illimitati, persone illimitate e nessun limite su rapporti, foto o messaggi. Vedi <a href="/pages/feature-pricing-per-phone-number.html">il prezzo per numero di telefono</a> (in inglese).')),
  ],
  faq=[('Una persona può fare più valutazioni su WhatsApp?', 'Sì. Nomina il Controllo per avviarlo, dice di aver finito e nomina il successivo, per esempio "new COSHH". Ogni Controllo produce il suo Record.'), ('C\'è un limite ai Controlli?', 'No. Gli account a pagamento hanno Controlli illimitati. Si paga per ogni numero di telefono dell\'account.'), ('Cosa succede se non dico quale Controllo?', 'Quickler chiede quale, con un elenco numerato dei Controlli che usate di più. Rispondete con il numero o con il nome.'), ('Due persone possono fare lo stesso Controllo nello stesso momento?', 'Sì. Il giro di ogni persona è un Record separato.')],
  more='Tutto questo funziona uguale su Telegram: vedi <a href="/it/{telegram}/">WhatsApp o Telegram</a>. Vedi anche: <a href="/it/{own}/">il vostro formato di rapporto</a>.'),
 own=dict(
  title='Il vostro formato di rapporto, compilato da WhatsApp | Quickler',
  desc='Caricate il vostro modello di rapporto in Word. Quickler lo compila dal Record e vi dà Word e PDF con le foto al posto giusto. Nessun nuovo layout da imparare.',
  h1='Il vostro formato, compilato per voi.',
  lede='La maggior parte delle app vi fa usare il suo rapporto. Con Quickler usate il vostro. Dateci un rapporto che già usate, in Word, PDF, Excel o la foto di un modulo cartaceo, e Quickler ricava le domande. Dopo ogni giro compila il vostro modello, in Word o PDF, con le foto nel riquadro giusto.',
  take=['Date a Quickler un rapporto che già usate. Scrive le domande partendo da quello.', 'Dopo il giro, il vostro modello Word viene compilato dal Record. Ricevete Word e PDF.', 'Le foto stanno nel riquadro giusto, quattro per riga nel file Word, alte al massimo 3,5 cm.', 'Le etichette come "Do:" mantengono il grassetto con risposte in testo normale. Una domanda può essere impostata per stamparsi solo se compilata, come un numero di riferimento.', 'La compilazione è fatta da codice semplice a partire dalla pagina del Record, quindi ciò che dice la pagina è ciò che si stampa.'],
  panels=[
   ('Partite da un rapporto che avete già', p('Nella dashboard, aggiungete le domande che servono al vostro rapporto, oppure caricate un rapporto che già usate. Inviate Word, PDF, Excel o la foto di un modulo cartaceo, e Quickler scrive le domande partendo da quello.')),
   ('Come viene compilato', p('Ogni domanda della pagina del Record viene abbinata una sola volta, all\'impostazione, al suo posto nel vostro modello. Potete vedere l\'abbinamento e correggerlo. Poi ogni download viene compilato da codice semplice: ciò che dice la domanda nella pagina è esattamente ciò che va al suo posto. Niente viene riscritto al momento del download.')),
   ('Cosa ricevete', p('Il menu di download mostra il Rapporto scritto in Word e in PDF. Il PDF è quel file Word stampato. Le foto sono disposte quattro per riga, alte al massimo 3,5 cm. Se modificate una parola nella pagina del Record, il download successivo la mostra.')),
   ('Piccoli dettagli che corrispondono al vostro modulo', p('Le etichette come "Do:" mantengono il grassetto con risposte in testo normale. Una domanda può essere impostata per stamparsi solo se compilata, come un numero di riferimento.')),
   ('Correlati', p('Sezioni formali, dati di copertina e testo fisso sono in <a href="/pages/feature-formal-reports.html">Rapporti formali</a> (in inglese). Se non avete un file Word, vedi <a href="/pages/feature-our-format.html">il nostro formato</a> (in inglese).')),
  ],
  faq=[('Quickler può compilare il mio modello Word?', 'Sì. Il vostro modello viene compilato dal Record e arriva in Word e PDF.'), ('E se non ho un modello?', 'Quickler ha un suo formato.'), ('Se modifico il Record, il download cambia?', 'Sì. I download mostrano ciò che mostra la pagina del Record.'), ('Posso partire da un modulo che uso già?', 'Sì. Inviate Word, PDF, Excel o la foto di un modulo cartaceo, e Quickler scrive le domande partendo da quello.')],
  more='Vedi anche: <a href="/it/{telegram}/">WhatsApp o Telegram</a> e <a href="/it/{several}/">più controlli e più persone insieme</a>.'),
)

# ---------------------------------------------------------------- BRAZILIAN PORTUGUESE
T['pt'] = dict(
 locale='pt_BR', htmllang='pt-BR', home='/pt/', homeLabel='Voltar à página inicial do Quickler',
 slugs=dict(telegram='telegram', several='varias-verificacoes-e-pessoas', own='seu-proprio-formato'),
 day='Atualizado em 4 de dezembro de 2026', eyebrow='Funcionalidade', inshort='Em resumo', guide='O guia', faqlabel='Perguntas e respostas',
 note='14 dias de teste grátis. Não precisa de cartão para começar. Sem contrato, cancele quando quiser.',
 actions=[('Experimente a demonstração', '/pages/demo.html'), ('Ver preços', '/pages/pricing.html')],
 ledeQ='A resposta', introQ='Sobre esta página', takeQ='O essencial',
 telegram=dict(
  title='WhatsApp ou Telegram: cada pessoa escolhe | Quickler',
  desc='Cada pessoa da equipe pode usar o WhatsApp ou o Telegram. Não precisa instalar nenhum aplicativo novo. O Registro sai igual nos dois.',
  h1='WhatsApp ou Telegram. Cada pessoa escolhe.',
  lede='Cada pessoa da conta pode usar o WhatsApp ou o Telegram. Não há nenhum aplicativo novo para instalar nem login para lembrar.',
  take=['Cada pessoa da conta pode usar o WhatsApp ou o Telegram.', 'Não há nenhum aplicativo novo para instalar nem login para lembrar.', 'As perguntas, as respostas e o Registro são iguais nos dois.', 'Uma mesma equipe pode misturar os dois aplicativos.', 'O Quickler custa £75 por mês por número de telefone, com 14 dias de teste grátis e sem cartão.'],
  panels=[
   ('A mesma coisa nos dois aplicativos', p('Use o que usar, a experiência é a mesma: as perguntas chegam no chat e a pessoa responde com texto, áudios, fotos, documentos ou um pino de localização.', 'Uma mesma equipe pode misturar os dois. Os Registros saem iguais.', 'Funciona no iPhone e no Android, porque é o aplicativo que já está no celular.')),
   ('O Registro e o preço', p('Seja qual for o aplicativo de cada pessoa, o Registro sai igual e a transcrição mostra qual foi usado. Fotos, áudios, documentos e pinos de localização funcionam nos dois. O Quickler custa £75 por mês por número de telefone, com 14 dias de teste grátis e sem cartão.')),
  ],
  faq=[('Podemos usar o Telegram em vez do WhatsApp?', '<strong>Sim.</strong> Cada pessoa pode usar o WhatsApp ou o Telegram.')],
  more='Outras funcionalidades em português: <a href="/pt/{several}/">várias verificações e várias pessoas ao mesmo tempo</a> e <a href="/pt/{own}/">o seu próprio formato de relatório</a>.'),
 several=dict(
  title='Várias verificações e várias pessoas no WhatsApp ou no Telegram | Quickler',
  desc='Uma pessoa pode fazer quantas verificações quiser pelo WhatsApp, uma após a outra, dizendo o nome de cada uma. Várias pessoas podem fazer a mesma verificação ao mesmo tempo. Cada uma gera o seu Registro.',
  h1='Verificações ilimitadas e várias pessoas ao mesmo tempo.',
  lede='Um número de telefone pode fazer tantas Verificações quantas a sua empresa tiver. Diga o nome da Verificação no WhatsApp e o Quickler a inicia. Termine, diga "new COSHH" e a próxima começa. Cada Verificação gera o seu próprio Registro, e várias pessoas podem fazer a mesma Verificação ao mesmo tempo.',
  take=['As contas pagas têm Verificações ilimitadas e pessoas ilimitadas. Você paga por número de telefone, não por Verificação.', 'Diga o nome de uma Verificação no WhatsApp, por exemplo "site inspection please", e o Quickler inicia essa Verificação.', 'Se a sua mensagem não deixar claro, o Quickler pergunta qual, com uma lista numerada das Verificações que você mais usa. Responda com o número ou o nome.', 'Pergunte quais Verificações existem e você recebe a lista completa da sua empresa.', 'Vai fazer várias seguidas? Envie "new COSHH", ou uma forma curta do nome de qualquer Verificação, para iniciar a próxima. Cada uma tem o seu Registro.', 'Várias pessoas podem fazer a mesma Verificação ao mesmo tempo. Cada ronda é um Registro separado.'],
  panels=[
   ('Inicie a Verificação que você quer', p('Você não precisa de um menu. Envie o nome da Verificação, ou uma forma curta, em texto ou em áudio. O Quickler entende qual das Verificações da sua empresa você quis dizer e a inicia. A lista de onde ele escolhe tem só as suas próprias Verificações.', 'Start, Restart, Done ou New sozinhos nunca reabrem a sua última Verificação nem arquivam um Registro vazio.')),
   ('Quando não está claro qual', p('Se a sua mensagem puder significar mais de uma Verificação, o Quickler não adivinha. Ele pergunta qual, com uma lista numerada curta das Verificações que combinam. Você responde com o número ou o nome e essa Verificação começa.', 'Pergunte quais Verificações existem e você recebe a lista completa da sua empresa.')),
   ('Várias Verificações seguidas', p('Uma pessoa numa visita pode precisar de uma inspeção do local, uma avaliação COSHH e uma verificação contra incêndio de uma vez. Diga que terminou a primeira. Depois envie "new COSHH", ou uma forma curta do nome de qualquer Verificação, para iniciar a próxima. Cada Verificação tem o seu próprio Registro, então nada se mistura.', 'Depois que você diz que terminou, o Quickler responde uma vez avisando que está preparando o relatório. O Link de cada relatório traz o nome do seu Registro ("Here is your report for..."), e quando você faz várias seguidas elas chegam na ordem em que foram feitas. Veja <a href="/pages/feature-shareable-link.html">o Link para compartilhar</a> (em inglês).')),
   ('Várias pessoas na mesma Verificação', p('Várias pessoas podem fazer a mesma Verificação ao mesmo tempo, cada uma no seu celular. A ronda de cada pessoa é um Registro separado, então duas pessoas na mesma Verificação nunca sobrescrevem uma à outra. Uma Verificação cancelada pode ser enviada de novo pelo painel.')),
   ('Quem faz qual Verificação, e quando', p('Cada Verificação tem o seu próprio agendamento e as suas próprias cobranças, e você pode enviar uma Verificação para uma pessoa na hora. Isso está em <a href="/pages/feature-schedules-send-now-chasing.html">Agendamentos, Enviar agora e cobranças</a> (em inglês).')),
   ('Quanto custa', p('Não há cobrança por Verificação. As contas pagas têm Verificações ilimitadas, pessoas ilimitadas e nenhum limite de relatórios, fotos ou mensagens. Veja <a href="/pages/feature-pricing-per-phone-number.html">o preço por número de telefone</a> (em inglês).')),
  ],
  faq=[('Uma pessoa pode fazer várias avaliações pelo WhatsApp?', 'Sim. Ela diz o nome da Verificação para iniciar, diz que terminou e diz o nome da próxima, por exemplo "new COSHH". Cada Verificação gera o seu Registro.'), ('Existe um limite de Verificações?', 'Não. As contas pagas têm Verificações ilimitadas. Você paga por cada número de telefone da conta.'), ('O que acontece se eu não disser qual Verificação?', 'O Quickler pergunta qual, com uma lista numerada das Verificações que você mais usa. Responda com o número ou o nome.'), ('Duas pessoas podem fazer a mesma Verificação ao mesmo tempo?', 'Sim. A ronda de cada pessoa é um Registro separado.')],
  more='Tudo isso funciona igual no Telegram: veja <a href="/pt/{telegram}/">WhatsApp ou Telegram</a>. Veja também: <a href="/pt/{own}/">o seu próprio formato de relatório</a>.'),
 own=dict(
  title='Seu próprio formato de relatório, preenchido pelo WhatsApp | Quickler',
  desc='Envie o modelo do seu relatório em Word. O Quickler o preenche a partir do Registro e entrega Word e PDF com as fotos no lugar certo. Sem layout novo para aprender.',
  h1='O seu próprio formato, preenchido para você.',
  lede='A maioria dos aplicativos obriga você a usar o relatório deles. Com o Quickler você usa o seu. Envie um relatório que você já usa, em Word, PDF, Excel ou uma foto de um formulário em papel, e o Quickler descobre as perguntas. Depois de cada ronda ele preenche o seu layout, em Word ou PDF, com as fotos na caixa certa.',
  take=['Dê ao Quickler um relatório que você já usa. Ele escreve as perguntas a partir dele.', 'Depois da ronda, o seu próprio layout em Word é preenchido a partir do Registro. Você recebe Word e PDF.', 'As fotos ficam na caixa certa, quatro por linha no arquivo Word, com no máximo 3,5 cm de altura.', 'Rótulos como "Do:" mantêm o negrito com respostas em texto normal. Uma pergunta pode ser configurada para imprimir só quando estiver preenchida, como um número de referência.', 'O preenchimento é feito por código simples a partir da página do Registro, então o que a página diz é o que sai impresso.'],
  panels=[
   ('Comece com um relatório que você já tem', p('No painel, adicione as perguntas que o seu relatório precisa, ou envie um relatório que você já usa. Envie Word, PDF, Excel ou uma foto de um formulário em papel, e o Quickler escreve as perguntas a partir dele.')),
   ('Como é preenchido', p('Cada pergunta da página do Registro é associada uma única vez, na configuração, ao seu lugar no seu modelo. Você pode ver a associação e corrigi-la. Depois disso, cada download é preenchido por código simples: o que a pergunta diz na página é exatamente o que vai no lugar dela. Nada é reescrito na hora do download.')),
   ('O que você recebe', p('O menu de download mostra o Relatório escrito em Word e em PDF. O PDF é esse arquivo Word impresso. As fotos são colocadas quatro por linha, com no máximo 3,5 cm de altura. Se você editar uma palavra na página do Registro, o próximo download mostra a mudança.')),
   ('Pequenos detalhes que combinam com o seu formulário', p('Rótulos como "Do:" mantêm o negrito com respostas em texto normal. Uma pergunta pode ser configurada para imprimir só quando estiver preenchida, como um número de referência.')),
   ('Relacionado', p('Seções formais, dados de capa e texto fixo estão em <a href="/pages/feature-formal-reports.html">Relatórios formais</a> (em inglês). Se você não tem um arquivo Word, veja <a href="/pages/feature-our-format.html">o nosso formato</a> (em inglês).')),
  ],
  faq=[('O Quickler pode preencher o meu próprio modelo de Word?', 'Sim. O seu próprio layout é preenchido a partir do Registro e chega em Word e PDF.'), ('E se eu não tiver um modelo?', 'O Quickler tem o seu próprio formato.'), ('Se eu editar o Registro, o download muda?', 'Sim. Os downloads mostram o que a página do Registro mostra.'), ('Posso começar a partir de um formulário que já uso?', 'Sim. Envie Word, PDF, Excel ou uma foto de um formulário em papel, e o Quickler escreve as perguntas a partir dele.')],
  more='Veja também: <a href="/pt/{telegram}/">WhatsApp ou Telegram</a> e <a href="/pt/{several}/">várias verificações e várias pessoas ao mesmo tempo</a>.'),
)
