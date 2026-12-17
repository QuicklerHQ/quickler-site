# Italian law guide: rumore e vibrazioni (D.Lgs. 81/2008, Titolo VIII, Capi I-III, artt. 180-205), batch 4, 5 Dec 2026.
# Reviewed note: areas/website/country-notes/it-rumore-e-vibrazioni-art-187-205.md, review log it-l4-review-rumore.md (log wins over note).
# Sources (read 5 Dec 2026 per the log): D.Lgs. 81/2008 vigente on Normattiva artt. 18, 28, 41, 55, 77, 180-205, 219, 220, 301, 306 and Allegato XXXV;
# D.Lgs. 758/1994 artt. 20, 21, 24; D.L. 78/2010 art. 7; INL notes 724 and 1201 of 2023.
# Sanction amounts: D.Lgs. 81/2008 through riv() (base printed, revalued pair computed; every pair matched to a row of the 1201 table by the gate).
from country_guides_it_common import base, d81, nrm, gl, il, DVR, PRICE, RIVAL, RIVAL_SHORT, INL724, INL1201, riv, eur, table, ul, ol, a
from country_guides_it_common import p as _p
def p(*ps): return _p(*[x for x in ps if x])

D758 = nrm('stato:decreto.legislativo:1994-12-19;758~art20', 'artt. 20, 21 e 24 D.Lgs. 758/1994')
DL78 = nrm('stato:decreto.legge:2010-05-31;78~art7', 'art. 7 D.L. 78/2010')
ALL35 = a('https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2008-04-09;81', 'Allegato XXXV sull\'albero del D.Lgs. 81/2008 su Normattiva')
GFOR = gl('formazione-sicurezza-lavoratori-art-37', 'la nostra guida alla formazione dei lavoratori')
GDPI = gl('dpi-dispositivi-protezione-individuale-art-74-79', 'la nostra guida ai DPI')
GSAN = gl('sorveglianza-sanitaria-medico-competente-art-41', 'la nostra guida alla sorveglianza sanitaria')
GATT = gl('verifiche-attrezzature-di-lavoro-art-71', 'la nostra guida ai controlli delle attrezzature di lavoro')
GCAR = gl('abilitazione-operatori-carrelli-elevatori-accordo-stato-regioni', 'la nostra guida all\'abilitazione degli operatori di carrelli elevatori')
GMMC = gl('movimentazione-manuale-dei-carichi-art-167-171', 'la nostra guida alla movimentazione manuale dei carichi')

def bs(lo, hi): return f'da {eur(lo)} a {eur(hi)} euro'
def rv(lo, hi): return f'da {eur(riv(lo))} a {eur(riv(hi))} euro'

GUIDE = base('rumore-e-vibrazioni-art-187-205',
 title='Rumore e vibrazioni sul lavoro: valori, valutazione e sanzioni, D.Lgs. 81/2008 | Quickler',
 desc='Rumore (80, 85 e 87 dB(A)) e vibrazioni (mano-braccio 2,5 e 5 m/s2; corpo intero 0,5 e 1,0 m/s2): valutazione almeno ogni quattro anni, programma di misure, DPI dell\'udito, sorveglianza sanitaria, formazione e sanzioni. Con esempio e 21 domande.',
 h1='Rumore e vibrazioni sul lavoro: valori di azione, valutazione, DPI dell\'udito, sorveglianza sanitaria e sanzioni.',
 lede='Una pialla, una levigatrice, un carrello, un reparto con le macchine accese tutto il giorno: il rumore e le vibrazioni sono "agenti fisici" e il datore di lavoro li deve valutare e scrivere nel DVR. Questa guida spiega, con l\'articolo accanto a ogni affermazione, cosa chiedono gli articoli 180-205 del D.Lgs. 81/2008: i valori di azione e il valore limite, ogni quanto si valuta, cosa scatta sopra le soglie e quali sanzioni sono previste. È una spiegazione, non una consulenza legale; la verifica sul testo vigente di Normattiva è del 5 dicembre 2026.',
 take=['Il rumore e le vibrazioni vanno nella valutazione dei rischi e i dati di valutazione, misura e calcolo sono "parte integrante" del DVR (art. 181, comma 2).',
  'La valutazione degli agenti fisici si fa "con cadenza almeno quadriennale", e prima se cambia qualcosa che potrebbe renderla obsoleta o se la sorveglianza sanitaria lo rende necessario (art. 181, comma 2).',
  'Rumore: dagli 80 dB(A) (valore inferiore di azione) DPI dell\'udito a disposizione, informazione e formazione; dagli 85 dB(A) (valore superiore) DPI obbligatori, programma di misure, segnaletica e sorveglianza sanitaria (art. 192, 193, 195, 196).',
  'Vibrazioni: sopra i valori di azione (mano-braccio 2,5 m/s2, corpo intero 0,5 m/s2) programma di misure e sorveglianza sanitaria (art. 203, 204).',
  'Il valore limite non si deve mai superare; se succede, misure immediate, ricerca delle cause e adeguamento delle misure (art. 182, comma 2; art. 194; art. 203, comma 2).',
  'Il testo letto non istituisce un registro del rumore o delle vibrazioni: i dati stanno nel DVR (art. 181, comma 2).',
  'Il giro di controllo e le foto si possono registrare con Quickler su WhatsApp o Telegram.'],
 panels=[
  ('Cosa chiede la legge', p(
    'Rumore e vibrazioni sono due degli agenti fisici elencati dall\'' + d81(180, 'art. 180') + ': rumore, ultrasuoni, infrasuoni, vibrazioni meccaniche, campi elettromagnetici, radiazioni ottiche di origine artificiale, microclima e atmosfere iperbariche. Il Capo II del Titolo VIII riguarda il rumore, il Capo III le vibrazioni. La valutazione rientra nella valutazione dei rischi dell\'' + d81(28, 'art. 28') + ' (' + d81(181, 'art. 181') + ') e i dati di valutazione, misura e calcolo sono "parte integrante" del DVR: vedete ' + DVR + '.'),
    ul(['<strong>Valutare</strong> con cadenza almeno quadriennale (art. 181, comma 2).',
      '<strong>Rumore:</strong> valori inferiori di azione LEX 80 dB(A) e ppeak 112 Pa (135 dB(C)); superiori 85 dB(A) e 140 Pa (137 dB(C)); limite 87 dB(A) e 200 Pa (140 dB(C)) (' + d81(189, 'art. 189, comma 1') + ').',
      '<strong>Vibrazioni mano-braccio:</strong> azione 2,5 m/s2, limite 5 m/s2 (20 m/s2 su periodi brevi). <strong>Corpo intero:</strong> azione 0,5 m/s2, limite 1,0 m/s2 (1,5 m/s2 su periodi brevi) (' + d81(201, 'art. 201, comma 1') + ').',
      '<strong>Rumore, due soglie diverse.</strong> Sopra i valori inferiori di azione (80 dB(A)): DPI dell\'udito messi a disposizione, informazione e formazione (art. 193, comma 1, lettera a; art. 195). Pari o sopra i valori superiori (85 dB(A)): uso obbligatorio dei DPI, programma di misure, segnaletica e delimitazione, sorveglianza sanitaria di norma annuale (art. 193, comma 1, lettera b; art. 192, commi 2 e 3; art. 196).',
      '<strong>Vibrazioni sopra i valori di azione:</strong> programma di misure e sorveglianza sanitaria, di norma annuale (art. 203; art. 204).',
      '<strong>Il valore limite non si deve mai superare.</strong> Se succede: misure immediate, ricerca delle cause, adeguamento delle misure (art. 182, comma 2).'])),
  ('Chi è obbligato', p(
    'Il datore di lavoro, e il dirigente per le sanzioni dell\'' + d81(219, 'art. 219, comma 2') + '. La valutazione "è programmata ed effettuata [...] da personale qualificato nell\'ambito del servizio di prevenzione e protezione in possesso di specifiche conoscenze in materia" (' + d81(181, 'art. 181, comma 2') + '). Il medico competente ha obblighi propri sulla sorveglianza (' + d81(185, 'art. 185') + ' e ' + d81(186, 'art. 186') + ') con una sanzione propria (' + d81(220, 'art. 220') + ').')),
  ('Quando e ogni quanto', table(['Momento', 'Regola', 'Fonte'], [
      ['Valutazione degli agenti fisici', 'almeno ogni quattro anni; aggiornata quando si verificano mutamenti che potrebbero renderla obsoleta e quando i risultati della sorveglianza sanitaria ne rendono necessaria la revisione', 'art. 181, c. 2'],
      ['Rumore: si può fondatamente ritenere che i valori inferiori di azione possano essere superati', 'misura dei livelli e risultati nel documento di valutazione', 'art. 190, c. 2'],
      ['Rumore sopra i valori inferiori', 'DPI dell\'udito a disposizione; informazione e formazione', 'art. 193, c. 1, lett. a; art. 195'],
      ['Rumore pari o sopra i valori superiori', 'uso obbligatorio dei DPI; programma di misure; segnaletica; sorveglianza sanitaria', 'art. 193, c. 1, lett. b; art. 192, c. 2-3; art. 196'],
      ['Vibrazioni sopra i valori di azione', 'programma di misure; sorveglianza sanitaria', 'art. 203; art. 204'],
      ['Sorveglianza sanitaria', '"di norma una volta l\'anno o con periodicità diversa decisa dal medico competente", con motivazione nel DVR resa nota ai rappresentanti per la sicurezza', 'art. 196, c. 1; art. 204, c. 1']]),
    p('Da quando contano i quattro anni (dalla data della misura o da quella della valutazione nel DVR) il testo non lo dice: dice solo "cadenza almeno quadriennale". Il nostro suggerimento è contare dalla data della valutazione, se precedente alla misura.')),
  ('Cosa dice la legge, articolo per articolo', ul([
    '<strong>Art. 180:</strong> elenco degli agenti fisici (capitolo "Cosa chiede la legge"); il Capo II riguarda il rumore, il Capo III le vibrazioni.',
    '<strong>Art. 181:</strong> valutazione nell\'ambito dell\'art. 28; cadenza almeno quadriennale; i dati sono "parte integrante del documento di valutazione del rischio"; il DVR "può includere una giustificazione del datore di lavoro secondo cui la natura e l\'entità dei rischi non rendono necessaria una valutazione dei rischi più dettagliata" (comma 3).',
    '<strong>Art. 182:</strong> rischi eliminati alla fonte o ridotti al minimo; mai oltre i valori limite; se superati, "misure immediate", ricerca delle cause e adeguamento delle misure.',
    '<strong>Art. 183:</strong> misure adattate ai lavoratori particolarmente sensibili, "incluse le donne in stato di gravidanza ed i minori".',
    '<strong>Art. 184:</strong> informazione e formazione sui risultati della valutazione, sui valori limite e di azione, sulla sorveglianza e sui DPI (lettere a-g).',
    '<strong>Art. 185 e 186:</strong> sorveglianza sanitaria secondo i principi dell\'art. 41, "nelle modalità e nei casi previsti ai rispettivi capi"; il medico competente riporta i dati nella cartella sanitaria e di rischio, compresi i valori di esposizione individuali comunicati dal datore di lavoro tramite il servizio di prevenzione e protezione.',
    '<strong>Rumore:</strong> artt. 187-198 (capitoli seguenti). <strong>Vibrazioni:</strong> artt. 199-205 (capitoli seguenti).'])),
  ('Rumore: valori e valutazione (art. 188-191)', p(
    'Definizioni (' + d81(188, 'art. 188') + '): ppeak è la pressione acustica di picco, ponderata "C"; LEX,8h è il "valore medio, ponderato in funzione del tempo, dei livelli di esposizione al rumore per una giornata lavorativa nominale di otto ore, definito dalla norma internazionale ISO 1999: 1990 punto 3.6" e comprende il rumore impulsivo; LEX,w è il livello settimanale. Valori (art. 189, comma 1):'),
    table(['Livello', 'LEX,8h', 'ppeak'], [
      ['Inferiore di azione', '80 dB(A)', '112 Pa (135 dB(C))'],
      ['Superiore di azione', '85 dB(A)', '140 Pa (137 dB(C))'],
      ['Limite di esposizione', '87 dB(A)', '200 Pa (140 dB(C))']]),
    p('Se l\'esposizione varia molto da un giorno all\'altro si può usare il livello settimanale, a condizione che non superi 87 dB(A) e che si adottino misure adeguate; se varia anche il livello settimanale, si considera il "livello settimanale massimo ricorrente" (art. 189, commi 2 e 3).',
      'La valutazione (' + d81(190, 'art. 190, comma 1') + ') considera livello, tipo e durata dell\'esposizione, rumore impulsivo, valori di azione, lavoratori particolarmente sensibili, ototossici e vibrazioni, segnali di avvertimento, informazioni dei costruttori, attrezzature alternative, prolungamento oltre l\'orario, dati della sorveglianza e DPI disponibili. Se si può fondatamente ritenere che i valori inferiori di azione possano essere superati, si misura (comma 2). Metodi e strumenti sono adeguati secondo le norme tecniche, anche a campione purché rappresentativo, e si tiene conto dell\'incertezza (commi 3 e 4). I risultati si documentano come dall\'art. 28, comma 2 (comma 5). Il comma 5-bis ammette di stimare in fase preventiva l\'emissione con le banche dati sul rumore approvate dalla Commissione consultiva permanente, citando la fonte.',
      'Per attività a esposizione molto variabile (' + d81(191, 'art. 191') + ') si può attribuire un livello sopra i valori superiori garantendo DPI, informazione, formazione e controllo sanitario, con il riferimento all\'art. 191 nel DVR accanto ai nominativi.')),
  ('Rumore: misure, DPI, sorveglianza (art. 192-198)', ul([
    '<strong>Misure</strong> (' + d81(192, 'art. 192, comma 1') + '): altri metodi di lavoro, attrezzature meno rumorose, progettazione dei luoghi, formazione sull\'uso, schermature e isolamenti, manutenzione, organizzazione con riposi. Nei locali di riposo il rumore va ridotto a un livello compatibile con il loro uso (comma 4).',
    '<strong>Sopra i valori superiori di azione:</strong> programma di misure tecniche e organizzative (comma 2); luoghi indicati da appositi segnali, delimitati e ad accesso limitato "ove ciò sia tecnicamente possibile e giustificato dal rischio di esposizione" (comma 3).',
    '<strong>DPI dell\'udito</strong> (' + d81(193, 'art. 193, comma 1') + '): forniti quando i rischi non si possono evitare con le misure dell\'art. 192; messi a disposizione sopra i valori inferiori; uso obbligatorio ("esige") pari o sopra i superiori; scelti "previa consultazione dei lavoratori o dei loro rappresentanti"; l\'efficacia si verifica. L\'attenuazione conta "solo ai fini di valutare l\'efficienza dei DPI uditivi e il rispetto del valore limite di esposizione" (comma 2). Per questi DPI "l\'addestramento è indispensabile" (' + d81(77, 'art. 77, comma 5, lettera b') + '); vedete ' + GDPI + '.',
    '<strong>Valore limite superato:</strong> misure immediate, cause, modifica delle misure (' + d81(194, 'art. 194') + ').',
    '<strong>Informazione e formazione</strong> da valori uguali o superiori ai valori inferiori (' + d81(195, 'art. 195') + ').',
    '<strong>Sorveglianza sanitaria</strong> sopra i valori superiori, di norma annuale; estesa, su richiesta e se il medico la conferma, a chi supera i valori inferiori (' + d81(196, 'art. 196') + '). L\'organo di vigilanza può disporre contenuti e periodicità diversi con provvedimento motivato.',
    '<strong>Deroghe</strong> (' + d81(197, 'art. 197') + '): all\'uso dei DPI e al rispetto del valore limite, solo quando i DPI comporterebbero rischi maggiori; concesse dall\'organo di vigilanza, sentite le parti sociali, per massimo quattro anni, con sorveglianza sanitaria intensificata; le circostanze si riesaminano ogni quattro anni.',
    '<strong>Linee guida per musica, attività ricreative e call center</strong> (' + d81(198, 'art. 198') + '): la legge le affida alla Conferenza Stato-Regioni "entro due anni" dall\'entrata in vigore del capo; non abbiamo verificato se siano state emanate.'])),
  ('Vibrazioni: valori e valutazione (art. 199-202)', table(['Sistema', 'Valore d\'azione A(8)', 'Valore limite A(8)'], [
      ['Mano-braccio', '2,5 m/s2', '5 m/s2 (su periodi brevi 20 m/s2)'],
      ['Corpo intero', '0,5 m/s2', '1,0 m/s2 (su periodi brevi 1,5 m/s2)']]),
    p('Valori dell\'' + d81(201, 'art. 201, comma 1') + '. Se l\'esposizione giornaliera varia, si considera il "livello giornaliero massimo ricorrente" (comma 2). Il datore di lavoro valuta e, quando necessario, misura (' + d81(202, 'art. 202, comma 1') + '). La valutazione può usare l\'osservazione delle condizioni di lavoro e le informazioni delle banche dati dell\'ISPESL o delle regioni o, in loro assenza, del costruttore; la misurazione "resta comunque il metodo di riferimento" (comma 2). L\'ISPESL è stato soppresso e le sue funzioni attribuite all\'INAIL (' + DL78 + ', comma 1).',
      'Metodi: ' + ALL35 + ', parte A (mano-braccio: A(8) come radice quadrata della somma dei quadrati dei tre assi, secondo la UNI EN ISO 5349-1 (2004) "adottata in toto"; misura secondo la ISO 5349-2 (2001), su ogni mano per attrezzi a due mani) e parte B (corpo intero: il più alto dei tre assi ponderati, secondo la ISO 2631-1 (1997), anch\'essa "adottata in toto"). Le linee guida ISPESL e delle regioni "hanno valore di norma di buona tecnica". Le norme tecniche sono a pagamento e non le abbiamo lette. Si valutano anche urti ripetuti, basse temperature, bagnato, umidità e sovraccarico biomeccanico (art. 202, comma 5).')),
  ('Vibrazioni: misure, sorveglianza, deroghe (art. 203-205)', p(
    'Sopra i valori di azione: programma di misure (altri metodi, attrezzature a minori vibrazioni, sedili, maniglie o guanti che attenuano, manutenzione anche dei DPI, formazione sull\'uso, limitazione di durata e intensità, orari con riposi, indumenti contro freddo e umido: ' + d81(203, 'art. 203, comma 1') + '). Limite superato: misure immediate e ricerca delle cause (comma 2). Sorveglianza sanitaria sopra i valori di azione, di norma annuale, e negli altri casi dell\'' + d81(204, 'art. 204, comma 2') + '.',
    '<strong>Deroghe</strong> (' + d81(205, 'art. 205') + '): nella navigazione marittima e aerea, solo per il valore limite del corpo intero; e dove l\'esposizione è abitualmente sotto i valori di azione ma può occasionalmente superare il limite, se la media su 40 ore resta sotto il limite e il datore di lavoro dimostra che il rischio è minore. Le concede l\'organo di vigilanza per massimo quattro anni, con sorveglianza sanitaria intensificata.')),
  ('Esempio pratico', p(
    '<strong>Esempio inventato, nostro e illustrativo.</strong> "Falegnameria Verdi S.r.l.", sei persone. I numeri sono inventati e i calcoli sono fatti con il programma, non a mente. La formula del LEX,8h è la media energetica ponderata nel tempo (la legge rinvia alla ISO 1999, che non abbiamo letto).'),
    ol(['<strong>Lunedì 11 gennaio 2027.</strong> Il tecnico incaricato misura il posto "pialla": 2 ore a 92 dB(A), 3 ore a 84 dB(A), 3 ore a 70 dB(A). Calcolo: LEX,8h = 10 log10[(2 x 10^9,2 + 3 x 10^8,4 + 3 x 10^7,0) / 8] = 86,9 dB(A).',
      '86,9 è sopra il valore superiore di azione (85) e sotto il limite (87), ma per 0,1: il datore di lavoro tiene conto dell\'incertezza della misura (art. 190, comma 4) e non usa l\'attenuazione dei tappi per stabilire quali obblighi scattano (art. 193, comma 2: l\'attenuazione serve solo per valutare l\'efficienza dei DPI e il rispetto del limite).',
      'Scattano: programma di misure (art. 192, comma 2: cabina di insonorizzazione, manutenzione della pialla, rotazione tra mansioni), segnaletica e delimitazione dell\'area (comma 3), DPI dell\'udito obbligatori scelti consultando i lavoratori e addestramento (art. 193; art. 77, comma 5), informazione e formazione (art. 195), sorveglianza sanitaria di norma annuale (art. 196). I risultati vanno nel documento di valutazione (art. 190, comma 2).',
      'Se con la cabina il tempo a 92 dB(A) scende a 1 ora e quello a 70 dB(A) sale a 4 ore, il LEX,8h diventa 84,7 dB(A): sotto il valore superiore, sopra l\'inferiore. Restano DPI a disposizione (art. 193, comma 1, lettera a), informazione e formazione (art. 195) e, su richiesta e se il medico la conferma, la sorveglianza sanitaria (art. 196, comma 2).',
      'Vibrazioni (mano-braccio): la levigatrice orbitale ha un\'accelerazione dichiarata dal costruttore di 6 m/s2 (valore inventato). Uso di 1 ora al giorno: A(8) = 6 x radice(1/8) = 2,12 m/s2, sotto 2,5. Uso di 1,5 ore: 2,60 m/s2, sopra il valore d\'azione. Il calcolo di A(8) con questa formula è nostro (la norma UNI EN ISO 5349-1 non è stata letta). Il datore di lavoro valuta i dati del costruttore, ma la misura "resta comunque il metodo di riferimento" (art. 202, comma 2).',
      'Il DVR indica la cadenza: valutazione degli agenti fisici rifatta entro quattro anni (art. 181, comma 2), cioè, contando dalla misura, entro l\'11 gennaio 2031 (lettura nostra: è prudente contare dalla data della valutazione, se precedente), o prima se cambiano le macchine o se la sorveglianza lo richiede.']),
    p('Se i presupposti del vostro caso sono diversi, cambia la risposta: l\'esempio non è una consulenza.')),
  ('Cosa controllano ASL e Ispettorato', p(
    'Dal testo di legge: la valutazione agli atti negli ultimi quattro anni; misure di rumore dove i valori inferiori possono essere superati; DPI dell\'udito, scelta con i lavoratori e verifica dell\'efficacia; segnaletica e delimitazione; formazione; sorveglianza sanitaria; cartelle del medico competente. Quali documenti vengano chiesti in pratica non risulta da una fonte ufficiale letta.')),
  ('Registri e conservazione', p(
    'La legge letta non istituisce un registro del rumore o delle vibrazioni: i dati sono "parte integrante" del DVR (art. 181, comma 2). Il medico competente riporta i dati della sorveglianza, compresi i valori di esposizione individuali comunicati dal datore di lavoro, nella cartella sanitaria e di rischio (art. 186). Per la conservazione di misure e relazioni tecniche non c\'è un termine nei testi letti.')),
  ('Sanzioni', p(
    'Per ogni violazione indichiamo l\'importo base scritto nel testo e, accanto, quello applicato oggi. Ogni coppia rivalutata corrisponde a una riga della tabella allegata alla nota INL n. 1201.',
    RIVAL),
    table(['Violazione', 'Base del testo', 'Dal 6 ottobre 2023'], [
      ['Datore di lavoro: art. 181, c. 2 (valutazione quadriennale); art. 190, c. 1 e 5 (valutazione rumore); art. 202, c. 1 e 5 (valutazione vibrazioni) (art. 219, c. 1, lett. a)', 'arresto da tre a sei mesi o ammenda ' + bs(2500, 6400), 'ammenda ' + rv(2500, 6400)],
      ['Datore di lavoro: art. 190, c. 2 e 3 (misure del rumore, metodi); art. 202, c. 3 e 4 (metodi vibrazioni) (art. 219, c. 1, lett. b)', 'arresto da tre a sei mesi o ammenda ' + bs(2000, 4000), 'ammenda ' + rv(2000, 4000)],
      ['Datore di lavoro e dirigente: art. 182, c. 2; art. 185; art. 192, c. 2; art. 193, c. 1 (DPI udito); art. 195; art. 196; art. 197, c. 3, secondo periodo; art. 203; art. 205, c. 4, secondo periodo (art. 219, c. 2, lett. a)', 'arresto da tre a sei mesi o ammenda ' + bs(2000, 4000), 'ammenda ' + rv(2000, 4000)],
      ['Datore di lavoro e dirigente: art. 184 (informazione e formazione); art. 192, c. 3, primo periodo (segnaletica) (art. 219, c. 2, lett. b)', 'arresto da due a quattro mesi o ammenda ' + bs(750, 4000), 'ammenda ' + rv(750, 4000)],
      ['Datore di lavoro e dirigente: art. 18, c. 1, lett. g (inviare i lavoratori alla visita medica entro le scadenze del programma di sorveglianza) (art. 55, c. 5, lett. e)', 'ammenda ' + bs(2000, 4000), 'ammenda ' + rv(2000, 4000)],
      ['Medico competente: art. 185 e 186 (art. 220)', 'arresto fino a tre mesi o ammenda ' + bs(400, 1600), 'ammenda ' + rv(400, 1600)]]),
    ul(['<strong>Art. 204.</strong> La sorveglianza sanitaria per le vibrazioni non è citata da sola negli elenchi dell\'art. 219. Questo non vuol dire che non ci sia sanzione: l\'art. 185, che l\'art. 219, comma 2, lettera a sanziona, chiede la sorveglianza "nei casi previsti ai rispettivi capi", tra cui l\'art. 204; e mandare i lavoratori alla visita entro le scadenze è sanzionato dall\'art. 55, comma 5, lettera e. Quale norma contesti l\'organo di vigilanza in un caso concreto non risulta da una fonte che abbiamo letto.',
      '<strong>Raddoppi e tripli.</strong> Il comma 6-bis dell\'art. 55 raddoppia gli importi se la violazione dell\'art. 18, comma 1, lettera g riguarda più di cinque lavoratori e li triplica oltre dieci. Non si applica alle violazioni sanzionate dagli artt. 219 e 220.',
      '<strong>Prescrizione.</strong> Per le contravvenzioni l\'organo di vigilanza impartisce una prescrizione con termine "in nessun caso" oltre sei mesi, prorogabile una sola volta per altri sei per circostanze non imputabili al contravventore; adempiendo si paga, entro trenta giorni, "una somma pari al quarto del massimo dell\'ammenda" e la contravvenzione si estingue (' + d81(301, 'art. 301') + ', che vale anche per la sola ammenda; ' + D758 + ').',
      '<strong>Rivalutazione</strong> ogni cinque anni (' + d81(306, 'art. 306, comma 4-bis') + ').']),
    p('Fonti: ' + d81(55, 'art. 55') + '; ' + d81(219, 'art. 219') + '; ' + d81(220, 'art. 220') + '; ' + d81(18, 'art. 18') + '; ' + INL724 + ' e ' + INL1201 + '.')),
  ('Errori frequenti', ul([
    'Fare una misura una tantum e non rifare la valutazione entro quattro anni o dopo cambi di macchina.',
    'Dare i DPI dell\'udito ma non verificare efficacia, scelta con i lavoratori e addestramento.',
    'Non segnalare né delimitare i luoghi sopra gli 85 dB(A).',
    'Non scrivere nel DVR i risultati delle misure e la periodicità della sorveglianza.',
    '"Sottrarre" l\'attenuazione del DPI dal livello per dichiarare di essere sotto i valori di azione: la legge usa l\'attenuazione solo per valutare l\'efficienza dei DPI e il rispetto del valore limite.'])),
  ('Norme collegate', ul([
    '<strong>DVR:</strong> dove scrivete i risultati: ' + DVR + '.',
    '<strong>DPI</strong> (artt. 74-79): ' + GDPI + '.',
    '<strong>Formazione dei lavoratori</strong> (artt. 36-37): ' + GFOR + '.',
    '<strong>Sorveglianza sanitaria e medico competente</strong> (art. 41): ' + GSAN + '.',
    '<strong>Controlli delle attrezzature di lavoro</strong> (art. 71): ' + GATT + '.',
    '<strong>Carrelli elevatori:</strong> ' + GCAR + '.',
    '<strong>Movimentazione manuale dei carichi</strong> (artt. 167-171): ' + GMMC + '.'])),
  ('Come lo registrate con Quickler', p(
    'La persona sul lavoro risponde alle domande per WhatsApp o Telegram; il Record (una pagina con download PDF e Word e un Link condivisibile) conserva le risposte e le foto. Le domande seguenti sono il modello della lista di controllo.',
    PRICE),
    ol(['La valutazione del rumore e delle vibrazioni è nel DVR e ha meno di quattro anni? (art. 181, c. 2)',
      'Dove i valori inferiori di azione possono essere superati, ci sono misure? (art. 190, c. 2)',
      'I metodi e gli strumenti sono adeguati e si è tenuto conto dell\'incertezza? (art. 190, c. 3-4)',
      'Le informazioni dei costruttori e le attrezzature alternative meno rumorose sono state considerate? (art. 190, c. 1, lett. f, g)',
      'Il programma di misure c\'è sopra i valori superiori di azione? (art. 192, c. 2)',
      'I luoghi sopra gli 85 dB(A) sono segnalati e delimitati? (art. 192, c. 3)',
      'I DPI dell\'udito sono a disposizione sopra gli 80 dB(A) e obbligatori da 85? (art. 193, c. 1)',
      'I DPI sono stati scelti con i lavoratori ed è verificata l\'efficacia? (art. 193, c. 1, lett. c, d)',
      'C\'è l\'addestramento per i DPI dell\'udito? (art. 77, c. 5, lett. b)',
      'Formazione e informazione sul rumore da 80 dB(A)? (art. 184, 195)',
      'Sorveglianza sanitaria sopra gli 85 dB(A), di norma annuale? (art. 196)',
      'Vibrazioni valutate con le informazioni del costruttore o misurate? (art. 202)',
      'Programma di misure sopra i valori di azione delle vibrazioni? (art. 203, c. 1)',
      'Valore limite mai superato; se superato, cause e misure immediate? (art. 182, c. 2; 194; 203, c. 2)',
      'Lavoratrici in gravidanza e minori considerati? (art. 183; 190, c. 1, lett. c; 202, c. 5, lett. c)',
      'Sorveglianza sanitaria sopra i valori di azione delle vibrazioni, e visite fatte entro le scadenze? (art. 204; art. 18, c. 1, lett. g)'])),
  ('Cosa Quickler non fa', p(
    'Quickler non misura il rumore o le vibrazioni, non calcola i livelli al posto del tecnico qualificato, non sceglie i DPI dell\'udito e non fa la sorveglianza sanitaria. Raccoglie risposte e foto di chi fa il giro e le ordina nel Record. Ciò che non abbiamo potuto confermare: l\'emanazione delle linee guida dell\'art. 198, le banche dati INAIL (ex ISPESL) e della Commissione consultiva, i protocolli del medico competente, i termini di conservazione di misure e relazioni, i contenuti degli esami e le formule delle norme tecniche a pagamento (ISO 1999, UNI EN ISO 5349-1, ISO 5349-2, ISO 2631-1).')),
  ('Fonti', ul([
    '<strong>D.Lgs. 81/2008</strong> sul testo vigente di Normattiva (ultimo aggiornamento dell\'atto pubblicato il 14/11/2026), artt. 18, 28, 41, 55, 77, 180-205, 219, 220, 301 e 306: ' + d81(180, 'art. 180') + ' (al posto di 180 il numero dell\'articolo).',
    ALL35 + ', letto sulla pagina di Normattiva (vigente dal 20 agosto 2009).',
    '<strong>D.Lgs. 758/1994:</strong> ' + D758 + '.',
    '<strong>D.L. 78/2010:</strong> ' + DL78 + ' (soppressione dell\'ISPESL).',
    '<strong>Importi rivalutati:</strong> ' + INL1201 + ' (integra la ' + INL724 + ').'])),
 ],
 faq=[
  ('A che livello di rumore devo agire?', 'Valori inferiori di azione 80 dB(A) e 112 Pa; superiori 85 dB(A) e 140 Pa; limite 87 dB(A) e 200 Pa (' + d81(189, 'art. 189') + ', comma 1).'),
  ('Ogni quanto va rifatta la valutazione del rumore?', 'Almeno ogni quattro anni, e prima se intervengono mutamenti che potrebbero renderla obsoleta o se i risultati della sorveglianza sanitaria lo rendono necessario (' + d81(181, 'art. 181') + ', comma 2).'),
  ('Devo misurare il rumore?', 'Se dalla valutazione si può fondatamente ritenere che i valori inferiori di azione possano essere superati, sì; altrimenti basta la valutazione, anche con i dati dei costruttori o le banche dati approvate per la stima preventiva (' + d81(190, 'art. 190') + ', commi 1, 2 e 5-bis).'),
  ('Che cos\'è il LEX,8h?', 'Il livello medio di esposizione ponderato nel tempo per una giornata nominale di otto ore, definito dalla ISO 1999 (che non abbiamo letto) (art. 188, comma 1, lettera b).'),
  ('Quando i tappi o le cuffie sono obbligatori?', 'A disposizione sopra 80 dB(A); uso obbligatorio da 85 dB(A) (' + d81(193, 'art. 193') + ', comma 1, lettere a, b).'),
  ('Posso sottrarre l\'attenuazione dei tappi dal livello?', 'Non per decidere quali obblighi scattano: l\'attenuazione serve solo a valutare l\'efficienza dei DPI e il rispetto del valore limite (art. 193, comma 2).'),
  ('Chi sceglie i DPI dell\'udito?', 'Il datore di lavoro, previa consultazione dei lavoratori o dei loro rappresentanti, verificandone l\'efficacia (art. 193, comma 1, lettere c, d).'),
  ('Serve l\'addestramento per le cuffie?', 'Sì: per i DPI dell\'udito "l\'addestramento è indispensabile" (' + d81(77, 'art. 77') + ', comma 5, lettera b).'),
  ('Devo mettere cartelli?', 'Sì, nei luoghi sopra i valori superiori di azione, con delimitazione e accesso limitato se tecnicamente possibile e giustificato dal rischio (' + d81(192, 'art. 192') + ', comma 3).'),
  ('Chi fa la sorveglianza sanitaria per il rumore?', 'Il medico competente, sopra i valori superiori di azione, di norma una volta l\'anno; su richiesta (e se il medico conferma) anche oltre i valori inferiori (' + d81(196, 'art. 196') + ').'),
  ('Posso cambiare la periodicità annuale?', 'Il medico competente può decidere un\'altra periodicità con motivazione nel DVR resa nota ai rappresentanti per la sicurezza; l\'organo di vigilanza può disporre diversamente con provvedimento motivato (art. 196, comma 1; ' + d81(204, 'art. 204') + ', comma 1).'),
  ('Che valori valgono per le vibrazioni mano-braccio?', 'Azione 2,5 m/s2, limite 5 m/s2 (20 m/s2 su periodi brevi) (' + d81(201, 'art. 201') + ', comma 1, lettera a).'),
  ('E per il corpo intero (mezzi, carrelli, escavatori)?', 'Azione 0,5 m/s2, limite 1,0 m/s2 (1,5 m/s2 su periodi brevi) (art. 201, comma 1, lettera b).'),
  ('Posso usare i dati del costruttore invece di misurare?', 'Sì per la valutazione, in assenza di banche dati ISPESL (oggi INAIL, per il D.L. 78/2010) o delle regioni, ma la misurazione "resta comunque il metodo di riferimento" (' + d81(202, 'art. 202') + ', comma 2).'),
  ('Cosa succede se supero il valore limite?', 'Misure immediate per tornare sotto il limite, ricerca delle cause e modifica delle misure (art. 182, comma 2; art. 194; art. 203, comma 2).'),
  ('Rumore e vibrazioni vanno nel DVR?', 'Sì: i dati di valutazione, misurazione e calcolo "costituiscono parte integrante del documento di valutazione del rischio" (art. 181, comma 2).'),
  ('Servono informazione e formazione?', 'Sì, da valori uguali o superiori ai valori inferiori di azione per il rumore, e in generale per gli agenti fisici sui punti dell\'art. 184 (art. 184; art. 195).'),
  ('Le donne in gravidanza e i minori?', 'Le misure si adattano ai lavoratori particolarmente sensibili e la valutazione ne considera gli effetti (art. 183; art. 190, comma 1, lettera c; art. 202, comma 5, lettera c).'),
  ('Che rischio per un DPI dell\'udito non fornito o non fatto usare?', 'Arresto da tre a sei mesi o ammenda ' + bs(2000, 4000) + ', oggi ' + rv(2000, 4000) + ' (' + d81(219, 'art. 219') + ', comma 2, lettera a; ' + RIVAL_SHORT + ').'),
  ('Posso chiedere una deroga all\'uso dei DPI?', 'Solo se i DPI comporterebbero rischi maggiori; la concede l\'organo di vigilanza, sentite le parti sociali, per massimo quattro anni, con sorveglianza intensificata (' + d81(197, 'art. 197') + ').'),
  ('Se non faccio la sorveglianza per le vibrazioni c\'è sanzione?', 'L\'art. 204 non è citato da solo nell\'art. 219, ma l\'art. 185 (sanzionato dall\'art. 219, comma 2, lettera a) chiede la sorveglianza nei casi dei singoli capi, e non mandare i lavoratori alla visita entro le scadenze è sanzionato dall\'art. 55, comma 5, lettera e (art. 185; art. 219; ' + d81(18, 'art. 18') + ', comma 1, lettera g; ' + d81(55, 'art. 55') + '). Quale norma si contesti in pratica non risulta da una fonte letta.'),
 ])

# problem/solve (17 Dec 2026): Philip 11:52 and 12:10, every guide explains how Quickler solves the issue.
GUIDE['problem'] = {"eyebrow": "Il problema", "heading": "Valutazione quadriennale nel DVR e controlli sul posto da annotare", "html": "<p>La valutazione degli agenti fisici si fa «con cadenza almeno quadriennale» e i dati di valutazione, misura e calcolo sono «parte integrante» del DVR (art. 181, comma 2). Il testo letto non istituisce un registro del rumore o delle vibrazioni. Restano da annotare i controlli sul posto: luoghi sopra gli 85 dB(A) segnalati e delimitati, DPI dell'udito a disposizione, misure in corso.</p>"}
GUIDE['solve'] = {"eyebrow": "Come lo risolve Quickler", "heading": "Il giro su rumore e vibrazioni, con foto della segnaletica e dei DPI", "html": "<ol><li><strong>Preparate il Check una volta sola.</strong> Costruitelo dalle domande della lista di controllo. Domande: valutazione nel DVR e sua data, misure dove i valori inferiori di azione possono essere superati, luoghi sopra gli 85 dB(A) segnalati, DPI dell'udito disponibili e addestramento, vibrazioni valutate.</li><li><strong>Inviatelo alla persona giusta.</strong> Inviatelo ora a chi fa il giro, oppure ripetetelo nei giorni che scegliete, per esempio ogni tre mesi. Chi non ha risposto viene sollecitato su WhatsApp, e i vostri responsabili ricevono un'e-mail quando parte il sollecito.</li><li><strong>La persona sul posto risponde su WhatsApp o Telegram.</strong> Fa il giro e risponde con un messaggio vocale, un testo o una foto della segnaletica e dei DPI. Dopo ogni messaggio Quickler mostra ciò che non ha ancora detto. Nulla viene archiviato finché non dice «Fatto».</li><li><strong>Il Registro conserva le risposte.</strong> Ogni risposta resta con la sua foto, chi l'ha data e quando. Un «No» può andare nell'Elenco da fare secondo la regola che stabilite voi, e la cronologia delle modifiche resta.</li><li><strong>Consegnatelo.</strong> Condividete il Link, che si apre senza accesso, oppure scaricate il Registro in PDF o Word da allegare al DVR.</li></ol><p>Ciò che fa risparmiare è la stesura. Un cliente ha misurato la propria dopo una visita in cantiere: da 1 a 2 ore alla scrivania a 12-22 minuti per controllare e inviare. Quickler registra ciò che il vostro team gli dice. Non misura il rumore o le vibrazioni, non calcola i livelli al posto del tecnico qualificato, non sceglie i DPI dell'udito e non fa la sorveglianza sanitaria.</p>"}
