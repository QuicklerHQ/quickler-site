# Italian law guide: formazione e informazione dei lavoratori (D.Lgs. 81/2008, art. 36 e 37), 5 Dec 2026.
# Reviewed notes: areas/website/country-notes/it-formazione-sicurezza-lavoratori-art-37.md, review log it-l1-review-formazione.md.
# Sources: Normattiva vigente text read 5 Dec 2026 (D.Lgs. 81/2008, D.L. 159/2025, D.Lgs. 81/2015, D.Lgs. 758/1994);
# Accordo Stato-Regioni 17 aprile 2025 (Rep. atti 59/CSR): GU SG n. 119 of 24-05-2025 (approval act) and full text with
# allegato A on statoregioni.it; INL nota prot. 2377/2026. Amounts are base amounts: RIVAL / RIVAL_SHORT from the common module.
from country_guides_it_common import base, d81, nrm, gl, DVR, PRICE, RIVAL, RIVAL_SHORT, ul, ol, p, a

A2, A3, A13, A18, A19, A20, A21 = (d81(n) for n in (2, 3, 13, 18, 19, 20, 21))
A34, A36, A37, A45, A55, A56, A59, A73, A301 = (d81(n) for n in (34, 36, 37, 45, 55, 56, 59, 73, 301))
DL159_1B = nrm('stato:decreto.legge:2025-10-31;159~art1bis', 'art. 1-bis D.L. 159/2025')
DL159_5 = nrm('stato:decreto.legge:2025-10-31;159~art5', 'art. 5 D.L. 159/2025')
SOMM = nrm('stato:decreto.legislativo:2015-06-15;81~art35', 'art. 35 D.Lgs. 81/2015')
P758_20 = nrm('stato:decreto.legislativo:1994-12-19;758~art20', 'art. 20 D.Lgs. 758/1994')
P758_21 = nrm('stato:decreto.legislativo:1994-12-19;758~art21', 'art. 21 D.Lgs. 758/1994')
ASR = a('https://www.statoregioni.it/media/owuphvgy/p-9-csr-atto-rep-n-59-17apr2025.pdf', 'Accordo Stato-Regioni del 17 aprile 2025')
ASR_GU = a('https://www.gazzettaufficiale.it/atto/serie_generale/caricaDettaglioAtto/originario?atto.dataPubblicazioneGazzetta=2025-05-24&atto.codiceRedazionale=25A03080&elenco30giorni=false', 'Gazzetta Ufficiale n. 119 del 24 maggio 2025')
INL = a('https://www.ispettorato.gov.it/files/2026/10/INL_DCGIURIDICA.2026.0002377_Formazione-salute-e-sicurezza.pdf', 'nota dell\'Ispettorato nazionale del lavoro prot. 2377/2026')
GPS = gl('primo-soccorso-aziendale-dm-388', 'la nostra guida al primo soccorso aziendale')
GATT = gl('verifiche-attrezzature-di-lavoro-art-71', 'la nostra guida alle attrezzature di lavoro')
GDUV = gl('duvri-appalti-art-26', 'la nostra guida al DUVRI')
DVRL = gl('dvr-documento-valutazione-rischi', 'DVR')

def q(*links): return 'Fonti: ' + ', '.join(links) + '.'

GUIDE = base('formazione-sicurezza-lavoratori-art-37',
 title='Formazione sicurezza lavoratori: art. 37 e Accordo 2025 | Quickler',
 desc='Chi va formato, quante ore, ogni quanto, chi può fare i corsi, cosa cambia con l\'Accordo Stato-Regioni del 17 aprile 2025, cosa controllano ASL e Ispettorato e quali sanzioni prevede il D.Lgs. 81/2008. Con esempio e 22 domande.',
 h1='Formazione dei lavoratori sulla sicurezza: cosa chiedono l\'articolo 37 e l\'Accordo del 2025.',
 lede='Ogni lavoratore va informato e formato, e alcuni vanno anche addestrati: lo dicono gli articoli 36 e 37 del D.Lgs. 81/2008. Quante ore, ogni quanto e con quali modalità lo fissa l\'Accordo Stato-Regioni del 17 aprile 2025, in vigore dal 24 maggio 2025, che ha sostituito gli accordi del 2011. Qui trovate, con la fonte accanto a ogni affermazione, chi formare, quando, chi può fare i corsi, cosa tenere nel registro e cosa rischiate. Questa è una guida pratica, non una consulenza legale.',
 take=['Fate l\'elenco di tutti quelli che lavorano per voi, apprendisti, tirocinanti, soci che lavorano e somministrati compresi, e segnate per ciascuno la data di fine dell\'ultimo corso.',
  'Trovate la classe di rischio del vostro codice ATECO nell\'allegato IV dell\'Accordo: il corso per i lavoratori dura almeno 8, 12 o 16 ore.',
  'Mettete in calendario le scadenze: preposti ogni due anni, in presenza; lavoratori, dirigenti e datore di lavoro ogni cinque anni, con almeno 6 ore.',
  'Se avete dipendenti e non avete ancora fatto il corso da datore di lavoro (almeno 16 ore), concludetelo entro il 24 maggio 2027.',
  'Tenete il registro dell\'addestramento sulle macchine e gli attestati con la verifica finale, e ripetete la formazione a ogni cambio di mansione o nuova attrezzatura.',
  'Il giro di controllo sulla formazione potete farlo con Quickler su WhatsApp o Telegram.'],
 panels=[
  ('Cosa chiede la legge', p(
    'Tre obblighi distinti, tutti a carico del datore di lavoro:'),
    ul(['<strong>Informazione (' + A36 + ').</strong> Ogni lavoratore riceve un\'adeguata informazione sui rischi dell\'impresa in generale, sulle procedure di primo soccorso, antincendio ed evacuazione, sui nomi degli addetti alle emergenze, del responsabile del servizio di prevenzione e protezione (RSPP) e del medico competente (comma 1), e poi sui rischi specifici della sua attività, sulle sostanze pericolose in base alle schede dei dati di sicurezza e sulle misure adottate (comma 2).',
      '<strong>Formazione (' + A37 + ', commi 1 e 3).</strong> Il datore di lavoro "assicura che ciascun lavoratore riceva una formazione sufficiente ed adeguata in materia di salute e sicurezza, anche rispetto alle conoscenze linguistiche": una parte generale (rischio, danno, prevenzione, protezione, organizzazione aziendale, diritti e doveri, organi di vigilanza) e una specifica sui rischi della mansione e del settore, compresi i rischi dei titoli successivi al I del decreto.',
      '<strong>Addestramento (art. 37, comma 5).</strong> Prova pratica per l\'uso corretto e in sicurezza di attrezzature, macchine, impianti, sostanze e dispositivi di protezione individuale, ed esercitazione sulle procedure di lavoro. È effettuato "da persona esperta e sul luogo di lavoro", anche con simulazione in ambiente reale o virtuale, e va "tracciato in apposito registro, anche informatizzato".']),
    p('L\'' + A2 + ' definisce i tre termini (comma 1, lettere aa, bb e cc). La durata, i contenuti minimi e le modalità della formazione non sono nel decreto: li fissa un accordo in Conferenza Stato-Regioni (art. 37, comma 2). Oggi è l\'' + ASR + ' (Rep. atti n. 59/CSR), pubblicato nella ' + ASR_GU + ' ed entrato in vigore quel giorno (allegato A, parte VII, punto 1). Ha abrogato gli accordi del 21 dicembre 2011, del 22 febbraio 2012, del 25 luglio 2012 e del 7 luglio 2016 (parte VII, disposizioni finali).',
      'Gli stessi obblighi valgono anche per i dirigenti, che organizzano e dirigono le attività (' + A18 + ', comma 1, lettera l).',
      q(A2, A18, A36, A37, ASR))),
  ('Chi deve formare e chi va formato', ul([
    '<strong>Ogni datore di lavoro, senza soglie.</strong> L\'articolo 37 parla di "ciascun lavoratore": basta un dipendente.',
    '<strong>Chi è lavoratore.</strong> Chiunque svolge un\'attività nell\'organizzazione di un datore di lavoro, "indipendentemente dalla tipologia contrattuale", con o senza retribuzione, anche solo per imparare un mestiere. Sono equiparati il socio lavoratore di cooperativa o di società, anche di fatto, l\'associato in partecipazione, i tirocinanti, gli allievi quando usano laboratori e attrezzature, il volontario (' + A2 + ', comma 1, lettera a). Sono esclusi gli addetti ai servizi domestici e familiari.',
    '<strong>Lavoratori a domicilio e dipendenti dei proprietari di fabbricati.</strong> Si applicano gli obblighi di informazione e formazione degli articoli 36 e 37 (' + A3 + ', comma 9).',
    '<strong>Somministrati.</strong> L\'agenzia informa i lavoratori sui rischi e li forma e addestra all\'uso delle attrezzature necessarie; il contratto di somministrazione può affidare l\'obbligo all\'utilizzatore (' + SOMM + ', comma 4). La formazione va fatta all\'inizio dell\'utilizzazione (art. 37, comma 4, lettera a).',
    '<strong>Distaccati.</strong> Gli obblighi sono del distaccatario, ma il distaccante deve informare e formare il lavoratore sui rischi tipici delle mansioni per cui lo distacca (art. 3, comma 6).',
    '<strong>Lavoro agile.</strong> Il datore di lavoro consegna al lavoratore e al rappresentante dei lavoratori per la sicurezza (RLS), "con cadenza almeno annuale", un\'informativa scritta sui rischi generali e specifici (L. 81/2017, art. 22, comma 1). Dal 7 aprile 2026 lo dice anche il D.Lgs. 81/2008: per il lavoro agile "in ambienti di lavoro che non rientrano nella disponibilità giuridica del datore di lavoro", gli obblighi di sicurezza compatibili, "in particolare di quelli che attengono all\'utilizzo dei videoterminali", sono assolti con la consegna di quella informativa scritta almeno annuale (' + d81(3, 'art. 3, comma 7-bis') + ', inserito dalla ' + nrm('stato:legge:2026-03-11;34~art11', 'L. 34/2026, art. 11') + '). Chi non consegna l\'informativa rischia la pena dell\'art. 55, comma 5, lettera c (vedi il capitolo sulle sanzioni).',
    '<strong>Datore di lavoro, dirigenti e preposti.</strong> Ricevono "un\'adeguata e specifica formazione e un aggiornamento periodico in relazione ai propri compiti" (art. 37, comma 7). Il preposto deve frequentare i corsi (' + A19 + ', comma 1, lettera g).',
    '<strong>Addetti alle emergenze e RLS.</strong> Formazione specifica e aggiornamento periodico per antincendio, evacuazione, salvataggio e primo soccorso (art. 37, comma 9); formazione particolare per l\'RLS (commi 10 e 11).',
    '<strong>Lavoratori.</strong> Devono "partecipare ai programmi di formazione e di addestramento organizzati dal datore di lavoro" (' + A20 + ', comma 2, lettera h).',
    '<strong>Artigiani, commercianti e autonomi senza dipendenti, componenti dell\'impresa familiare.</strong> Non hanno l\'obbligo per sé, ma la facoltà di frequentare corsi a proprie spese (' + A21 + ', comma 2, lettera b). Con anche un solo dipendente, invece, siete datori di lavoro e il corso da datore di lavoro vi riguarda.']),
    p(q(A2, A3, A19, A20, A21, A37, SOMM))),
  ('Quando e ogni quanto', p('La formazione e, ove previsto, l\'addestramento vanno fatti in occasione (' + A37 + ', comma 4):'),
    ul(['della costituzione del rapporto di lavoro, o dell\'inizio dell\'utilizzazione per i somministrati (lettera a);',
      'del trasferimento o cambiamento di mansioni (lettera b);',
      'dei periodi di cassa integrazione guadagni, per sospensione o riduzione dell\'orario (lettera b-bis);',
      'dell\'introduzione di nuove attrezzature, nuove tecnologie, nuove sostanze e miscele pericolose (lettera c).']),
    p('<strong>Niente più sessanta giorni.</strong> La possibilità di completare il corso entro sessanta giorni dall\'assunzione stava nell\'accordo del 2011, che è abrogato; secondo la ' + INL + ' il nuovo accordo l\'ha eliminata. Unica eccezione scritta in legge: nei bar, ristoranti e altri esercizi di somministrazione di alimenti e bevande e nelle imprese turistico-ricettive la formazione d\'ingresso "si conclude" entro trenta giorni dall\'assunzione (' + DL159_1B + '). Per l\'Ispettorato il corso va comunque avviato all\'assunzione e l\'informazione dell\'articolo 36 va data prima di far lavorare la persona.',
      '<strong>Aggiornamenti.</strong> La formazione va "periodicamente ripetuta" quando i rischi cambiano (art. 37, comma 6). Le cadenze minime:'),
    ul(['<strong>Lavoratori:</strong> almeno ogni cinque anni, minimo 6 ore, dalla data di fine corso scritta sull\'attestato, e prima se cambia la valutazione dei rischi (Accordo, parte III, 1.1).',
      '<strong>Preposti:</strong> almeno ogni due anni e ogni volta che i rischi evolvono, interamente in presenza (art. 37, comma 7-ter), minimo 6 ore (Accordo, parte III, 1.2).',
      '<strong>Dirigenti e datore di lavoro:</strong> ogni cinque anni, minimo 6 ore (Accordo, parte III, 1.3 e 1.4).',
      '<strong>Datore di lavoro che fa da RSPP:</strong> ogni cinque anni, minimo 8 ore (Accordo, parte III, 2).',
      '<strong>RLS:</strong> almeno 4 ore all\'anno nelle imprese da 15 a 50 lavoratori, 8 ore oltre 50; sotto i 15 decide la contrattazione collettiva nazionale (art. 37, comma 11).']),
    p('Il cambio di mansione non conta come aggiornamento: è una formazione a sé (Accordo, parte III, 1.1). L\'aggiornamento di lavoratori e preposti non si può fare partecipando a convegni o seminari (Accordo, parte III).',
      q(A37, DL159_1B, ASR, INL))),
  ('Quante ore e come: i corsi dell\'Accordo 2025', ul([
    '<strong>Lavoratori:</strong> formazione generale di almeno 4 ore, che resta valida per sempre ("credito formativo permanente"), più formazione specifica di almeno 4, 8 o 12 ore secondo la classe di rischio basso, medio o alto del vostro settore (allegato IV dell\'Accordo, codici ATECO 2007). In tutto 8, 12 o 16 ore. L\'addestramento non è compreso in queste ore (parte II, 2.1). Chi non entra mai, nemmeno saltuariamente, nei reparti produttivi può fare il corso per il rischio basso (2.1.1).',
    '<strong>Preposti:</strong> almeno 12 ore, dopo aver fatto il corso da lavoratore (parte II, 2.2).',
    '<strong>Dirigenti:</strong> almeno 12 ore, più 6 ore di modulo "cantieri" quando serve (parte II, 2.3).',
    '<strong>Datore di lavoro:</strong> almeno 16 ore, più 6 ore di modulo "cantieri" quando serve (parte II, 3). Va concluso entro 24 mesi dall\'entrata in vigore, quindi entro il 24 maggio 2027; i corsi già fatti con contenuti conformi sono riconosciuti (parte VII, 2).',
    '<strong>Datore di lavoro che svolge direttamente i compiti del servizio di prevenzione e protezione:</strong> per legge corsi da 16 a 48 ore (' + A34 + ', comma 2); l\'Accordo prevede un modulo comune di 8 ore, a cui si accede dopo il corso da datore di lavoro, più moduli integrativi per alcuni settori (parte II, 4).']),
    p('<strong>Modalità.</strong> L\'Accordo ammette aula, videoconferenza sincrona, e-learning e modalità mista, ma non per tutti (parte IV, 3.5):'),
    ul(['formazione generale dei lavoratori: anche in e-learning;',
      'formazione specifica dei lavoratori: in e-learning solo per il rischio basso, e non per chi in un\'azienda a rischio basso svolge mansioni a rischio medio o alto;',
      'preposti: aula o videoconferenza sincrona, mai e-learning, né per il corso né per l\'aggiornamento;',
      'dirigenti e datore di lavoro: anche in e-learning.']),
    p('<strong>Regole del corso.</strong> Al massimo 30 partecipanti (non vale per l\'e-learning), un docente ogni 6 allievi nelle parti pratiche, registro delle presenze, frequenza di almeno il 90% delle ore per accedere alla verifica finale (parte I, 3). La verifica finale è obbligatoria per tutti i corsi e gli aggiornamenti (art. 37, comma 2, lettera b; Accordo, parte I, 5).',
      '<strong>Vecchi attestati.</strong> I corsi per lavoratori, dirigenti e preposti fatti con l\'accordo del 2011 restano validi con credito formativo totale (parte VII, 2). Contano però le scadenze di aggiornamento.',
      q(A34, A37, ASR))),
  ('Cosa insegnare, sezione per sezione', ol([
    '<strong>Parte generale</strong> (art. 37, comma 1, lettera a): pericolo, rischio e danno; prevenzione e protezione; organizzazione della prevenzione aziendale e partecipazione dei lavoratori e dei loro rappresentanti; diritti, doveri e sanzioni dei soggetti aziendali; organi di vigilanza, controllo e assistenza (Accordo, parte II, 2.1).',
    '<strong>Parte specifica</strong> (lettera b e comma 3): i rischi della mansione e del settore. Per l\'Accordo è "riferita ai rischi individuati sulla base della valutazione del rischio" e i contenuti dipendono dall\'esito della valutazione: il punto di partenza è il vostro DVR (vedete ' + DVR + '). L\'elenco comprende, se presenti: rischi meccanici ed elettrici, macchine e attrezzature, cadute dall\'alto, esplosione, agenti chimici, cancerogeni e biologici, rumore, vibrazioni e altri agenti fisici, videoterminali, DPI, stress lavoro-correlato, movimentazione dei carichi, segnaletica, emergenze, esodo e incendi, primo soccorso, incidenti e infortuni mancati.',
    '<strong>Attrezzature:</strong> per ogni attrezzatura messa a disposizione, chi la usa riceve informazione, istruzione, formazione e addestramento adeguati (' + A73 + ', comma 1); per quelle che richiedono conoscenze e responsabilità particolari la formazione è specifica (comma 4), anche per il datore di lavoro che le usa (comma 4-bis). Vedete ' + GATT + '.',
    '<strong>Addestramento</strong> sul posto, con persona esperta, registrato (art. 37, comma 5).',
    '<strong>Emergenze e primo soccorso:</strong> formazione specifica per gli addetti (art. 37, comma 9; ' + A45 + ', comma 2, che rinvia al D.M. 388/2003). Vedete ' + GPS + '.',
    '<strong>Lingua:</strong> il contenuto deve essere "facilmente comprensibile"; per i lavoratori immigrati la formazione avviene "previa verifica della comprensione e conoscenza della lingua veicolare" (art. 37, comma 13; per l\'informazione art. 36, comma 4).']),
    p(q(A36, A37, A45, A73, ASR))),
  ('Esempio pratico: una falegnameria di 11 persone', p(
    'La "Falegnameria Verdi S.n.c." è inventata, i numeri sono di esercizio. Un socio fa il datore di lavoro, c\'è un preposto (il capo laboratorio), otto lavoratori e un apprendista assunto il 7 gennaio 2027. Il preposto ha fatto l\'ultimo corso in presenza l\'11 marzo 2025. Codice ATECO C 16 (industria del legno): rischio alto nell\'allegato IV dell\'Accordo.'),
    ol(['<strong>Preposto.</strong> Cadenza almeno biennale: l\'aggiornamento in presenza, di almeno 6 ore, va fatto entro l\'11 marzo 2027 (art. 37, comma 7-ter; Accordo, parte III, 1.2). Prima, se arriva una macchina nuova o cambia una vernice.',
      '<strong>Apprendista.</strong> Formazione all\'assunzione, dal 7 gennaio 2027: 4 ore di generale più 12 di specifica, 16 ore in tutto (Accordo, parte II, 2.1). Addestramento sulla sega a nastro con persona esperta, sul posto, scritto nel registro (art. 37, comma 5). Aggiornamento di 6 ore entro cinque anni dalla data di fine corso.',
      '<strong>Datore di lavoro.</strong> Se il socio non ha ancora un corso conforme, deve concludere il corso da datore di lavoro (almeno 16 ore) entro il 24 maggio 2027 (Accordo, parte VII, 2).',
      '<strong>Nuova levigatrice a febbraio 2027.</strong> Formazione e addestramento per chi la userà (art. 37, comma 4, lettera c; art. 73, comma 1). Se sono 4 persone su 11, il corso riguarda 4 persone, il 36,4 per cento del personale.',
      '<strong>Se mancasse la formazione dei lavoratori.</strong> La violazione dell\'art. 37, comma 1, riguarderebbe 9 lavoratori (gli otto più l\'apprendista): più di cinque, quindi importi raddoppiati (art. 55, comma 6-bis). L\'ammenda base da 1.200 a 5.200 euro, in alternativa all\'arresto da due a quattro mesi, diventa da 2.400 a 10.400 euro; con più di dieci lavoratori coinvolti sarebbe da 3.600 a 15.600 euro (' + RIVAL_SHORT + ').',
      '<strong>Come finisce di solito.</strong> L\'ispettore prescrive di mettersi in regola entro un termine; chi adempie paga un quarto del massimo dell\'ammenda (' + A301 + '; ' + P758_21 + ', comma 2). Sul massimo base di 5.200 euro sono 1.300 euro (' + RIVAL_SHORT + ').']),
    p('Calcoli fatti con uno script. Verdi tiene una tabella con nome, mansione, percorso, data di fine corso, ente, esito della verifica e prossima scadenza, e un registro dell\'addestramento con data, macchina, persona esperta e lavoratore.',
      q(A37, A55, A73, A301, P758_21, ASR))),
  ('Chi può fare i corsi', ul([
    '<strong>Voi stessi.</strong> Il datore di lavoro può organizzare direttamente i corsi per i propri lavoratori, preposti e dirigenti, rispettando l\'Accordo e con docenti che hanno i requisiti del D.M. 6 marzo 2013; in quel caso gli adempimenti del soggetto formatore (verbale, attestato, fascicolo del corso) sono suoi. Se ha i requisiti dell\'articolo 34, può fare anche il docente, solo per il proprio personale (Accordo, parte II, 2).',
    '<strong>Soggetti formatori dell\'Accordo</strong> (parte I, 1): enti pubblici "istituzionali" (tra cui regioni e ASL, università, INAIL, Ispettorato, Vigili del fuoco, ordini e collegi professionali), enti accreditati dalle regioni (per i corsi lavoratori, preposti e dirigenti basta l\'accreditamento), fondi interprofessionali che fanno formazione diretta, organismi paritetici iscritti nel repertorio, associazioni sindacali comparativamente più rappresentative con i requisiti dell\'Accordo. Gli attestati di associazioni senza quei requisiti "non sono validi".',
    '<strong>Organismi paritetici.</strong> I corsi per lavoratori e RLS si fanno "in collaborazione con gli organismi paritetici, ove presenti nel settore e nel territorio" (art. 37, comma 12). In pratica: chiedete la collaborazione; se entro quindici giorni non rispondono, procedete da soli (Accordo, parte II, 2).',
    '<strong>Datore di lavoro, dirigenti e preposti</strong> possono formarsi anche presso organismi paritetici, scuole edili o associazioni sindacali (art. 37, comma 7-bis).',
    '<strong>Addestramento:</strong> "da persona esperta e sul luogo di lavoro" (art. 37, comma 5). La legge non dice chi sia l\'esperto: sceglietelo per competenza sulla macchina o sulla procedura.',
    '<strong>RLS:</strong> almeno 32 ore iniziali, di cui 12 sui rischi specifici dell\'azienda, con verifica di apprendimento; modalità e contenuti specifici dalla contrattazione collettiva nazionale (art. 37, comma 11).']),
    p(q(A37, ASR))),
  ('Piccole imprese', ul([
    '<strong>Nessuna esenzione.</strong> Con un solo dipendente dovete informarlo, formarlo e, se usa macchine, addestrarlo; e il titolare deve fare il corso da datore di lavoro (art. 37, commi 1 e 7; Accordo, parte II, 3).',
    '<strong>Il preposto c\'è anche nelle imprese piccole.</strong> È chi sovrintende al lavoro degli altri e ne controlla l\'esecuzione (art. 2, comma 1, lettera e). Datore di lavoro e dirigenti devono individuarlo (art. 18, comma 1, lettera b-bis); se c\'è, valgono i due anni e la presenza del comma 7-ter.',
    '<strong>Potete fare da RSPP</strong> nelle ipotesi dell\'allegato 2, informando prima l\'RLS e frequentando i corsi (art. 34, commi 1 e 2). Se vi occupate voi anche di primo soccorso e antincendio, servono anche quei corsi (art. 34, comma 2-bis).',
    '<strong>Potete tenere voi i corsi</strong> ai vostri dipendenti, se rispettate l\'Accordo (parte II, 2).',
    '<strong>RLS sotto i 15 lavoratori:</strong> l\'aggiornamento lo regola la contrattazione collettiva, in proporzione a dimensione e rischio (art. 37, comma 11, ultimo periodo aggiunto dal ' + DL159_5 + ').',
    '<strong>Bar, ristoranti, alberghi:</strong> trenta giorni per concludere la formazione d\'ingresso (' + DL159_1B + ').',
    '<strong>Artigiani senza dipendenti:</strong> solo facoltà, non obbligo (art. 21, comma 2, lettera b).']),
    p(q(A2, A18, A21, A34, A37, DL159_5, DL159_1B, ASR))),
  ('Cosa controllano ASL e Ispettorato', p(
    'La vigilanza spetta alla ASL competente per territorio, all\'Ispettorato nazionale del lavoro e, per quanto di loro competenza, ai Vigili del fuoco (' + A13 + ', comma 1). Sulla formazione possono chiedere:'),
    ul(['gli attestati di ciascun lavoratore, con la verifica finale superata, e le date rispetto all\'assunzione, ai cambi di mansione e alle nuove attrezzature (art. 37, commi 1 e 4);',
      'il registro dell\'addestramento (art. 37, comma 5);',
      'la formazione in presenza dei preposti e la data dell\'ultimo aggiornamento (art. 37, comma 7-ter);',
      'la formazione e l\'aggiornamento degli addetti alle emergenze (art. 37, comma 9);',
      'come avete verificato la lingua dei lavoratori stranieri (art. 37, comma 13);',
      'il fascicolo elettronico del lavoratore, di cui "gli organi di vigilanza tengono conto" (art. 37, comma 14).']),
    p('Se trovano una violazione punita con arresto o ammenda, impartiscono una prescrizione con un termine "non eccedente il periodo di tempo tecnicamente necessario", prorogabile ma di regola non oltre sei mesi (' + P758_20 + ', comma 1, applicabile per l\'' + A301 + '). Per la formazione, l\'Ispettorato chiede ai propri ispettori di fissare il tempo tecnicamente necessario per frequentare i corsi, senza più fare riferimento ai sessanta giorni (' + INL + '). Nei primi trenta giorni in bar, ristoranti e alberghi, senza attestati vi chiederanno documenti con data certa che provino l\'avvio del corso: prenotazione, richiesta all\'organismo paritetico, contatti con il docente o con l\'RLS.',
      q(A13, A37, A301, P758_20, INL))),
  ('Cosa tenere e per quanto', ul([
    '<strong>Registro dell\'addestramento</strong>, anche informatico (art. 37, comma 5).',
    '<strong>Attestati</strong> con nome, cognome, codice fiscale, tipo di corso con riferimento normativo e durata, modalità, firma e data, rilasciati solo a chi ha frequentato e superato la verifica finale; valgono in tutta Italia (Accordo, parte I, 6).',
    '<strong>Fascicolo del corso</strong> (presenze firmate, docenti, programma, verbale della verifica finale): lo conserva il soggetto formatore per almeno 10 anni (Accordo, parte I, 7). Se il corso lo fate voi, tocca a voi.',
    '<strong>Fascicolo elettronico del lavoratore:</strong> le competenze acquisite vi sono registrate (art. 37, comma 14).',
    '<strong>Informazione:</strong> l\'articolo 36 non prevede un registro, ma conviene tenere data, contenuto, destinatari e firma. L\'informativa sul lavoro agile è per legge scritta (art. 3, comma 7-bis).']),
    p('Per la vostra copia degli attestati i testi letti non fissano un termine. Il nostro consiglio, senza base in un articolo: teneteli finché la persona lavora da voi e anche dopo, perché la formazione generale vale per sempre e vi serve per il credito formativo.',
      q(A3, A36, A37, ASR))),
  ('Sanzioni', p(RIVAL),
    ul(['<strong>Datore di lavoro e dirigente</strong> che non informano o non formano: arresto da due a quattro mesi o ammenda da 1.200 a 5.200 euro (' + A55 + ', comma 5, lettera c). Vale per l\'art. 36, commi 1 e 2, l\'art. 37, commi 1, 7, 7-ter, 9 e 10, e l\'informativa sul lavoro agile dell\'art. 3, comma 7-bis.',
      '<strong>Più lavoratori coinvolti.</strong> Il comma 6-bis dice: "In caso di violazione delle disposizioni previste dall\'articolo 18, comma 1, lettera g), e dall\'articolo 37, commi 1, 7, 9 e 10, se la violazione si riferisce a più di cinque lavoratori gli importi della sanzione sono raddoppiati, se la violazione si riferisce a più di dieci lavoratori gli importi della sanzione sono triplicati." Non si applica all\'articolo 36 né al comma 7-ter (preposti).',
      '<strong>Preposto non individuato:</strong> arresto da due a quattro mesi o ammenda da 1.500 a 6.000 euro (art. 55, comma 5, lettera d, per l\'art. 18, comma 1, lettera b-bis).',
      '<strong>Preposto che non frequenta i corsi:</strong> arresto fino a un mese o ammenda da 200 a 800 euro (' + A56 + ', comma 1, lettera b, per l\'art. 19, comma 1, lettera g).',
      '<strong>Lavoratore che non partecipa</strong> alla formazione o all\'addestramento: arresto fino a un mese o ammenda da 200 a 600 euro (' + A59 + ', comma 1, lettera a, per l\'art. 20, comma 2, lettera h).',
      '<strong>Estinzione.</strong> Chi adempie alla prescrizione dell\'ispettore è ammesso a pagare, entro trenta giorni, un quarto del massimo dell\'ammenda (' + A301 + '; ' + P758_21 + ', comma 2).']),
    p('Non sono nell\'elenco della lettera c, tra gli altri, l\'art. 37, commi 4, 5, 6, 12 e 13. Non abbiamo verificato se altre norme li sanzionino: non scriviamo che non sono sanzionati.',
      q(A55, A56, A59, A301, P758_21))),
  ('Errori frequenti', ol([
    'Contare sui sessanta giorni dall\'assunzione: la regola era dell\'accordo del 2011, abrogato. I trenta giorni valgono solo per bar, ristoranti e imprese turistico-ricettive (' + DL159_1B + ').',
    'Formare il preposto in e-learning: la legge vuole la presenza e l\'Accordo non ammette l\'e-learning per i preposti (art. 37, comma 7-ter; Accordo, parte IV, 3.5).',
    'Aggiornare il preposto ogni cinque anni come gli altri: per lui sono due.',
    'Il titolare con dipendenti che non fa il corso da datore di lavoro: 16 ore, entro il 24 maggio 2027.',
    'Pensare che la formazione valga per sempre: si ripete ogni cinque anni, e a ogni cambio di mansione o nuova attrezzatura (art. 37, commi 4 e 6). Solo la parte generale è credito permanente.',
    'Dare l\'attestato e dimenticare il registro dell\'addestramento sulle macchine (art. 37, comma 5). Le ore del corso non comprendono l\'addestramento.',
    'Non formare apprendisti, tirocinanti e soci che lavorano: sono lavoratori (art. 2).',
    'Fare il corso fuori orario o farlo pagare al lavoratore (art. 37, comma 12).',
    'Non verificare che i lavoratori stranieri capiscano la lingua del corso (art. 37, comma 13).',
    'Usare un attestato di un\'associazione senza i requisiti dell\'Accordo: non è valido (parte I, 1.3).',
    'Fare l\'aggiornamento di lavoratori o preposti con un convegno: per loro non vale (Accordo, parte III).',
    'Confondere informazione e formazione: sono due obblighi, ed entrambi sono sanzionati (art. 55, comma 5, lettera c).']),
    p(q(A2, A37, A55, DL159_1B, ASR))),
  ('Domande per il giro di controllo', p('Domande da passare una volta all\'anno, o quando entra qualcuno o arriva una macchina nuova. Per ogni domanda Sì/No, Sì è la risposta buona. Rispondete N/A se la domanda non vi riguarda.'),
    ol(['Qual è la sede, quanti lavoratori ci sono e qual è la classe di rischio del codice ATECO nell\'Accordo?',
      'C\'è un elenco aggiornato di tutti i lavoratori, con apprendisti, tirocinanti, soci che lavorano, somministrati e chi lavora in modalità agile?',
      'Ogni lavoratore ha l\'attestato della formazione generale e specifica, con la verifica superata?',
      'Chi è entrato quest\'anno è stato formato all\'assunzione?',
      'Dopo l\'ultimo cambio di mansione, la formazione è stata ripetuta?',
      'Le nuove attrezzature, sostanze o tecnologie hanno avuto formazione e addestramento?',
      'Il registro dell\'addestramento è aggiornato?',
      'L\'informazione dell\'articolo 36 è stata data, con i nomi degli addetti alle emergenze, dell\'RSPP e del medico competente?',
      'Chi lavora in modalità agile ha ricevuto quest\'anno l\'informativa scritta?',
      'Per i lavoratori stranieri è stata verificata la comprensione della lingua?',
      'Gli aggiornamenti quinquennali dei lavoratori sono in regola?',
      'Il preposto è individuato e ha fatto l\'aggiornamento in presenza negli ultimi due anni?',
      'Il datore di lavoro ha concluso il corso da datore di lavoro, o è prenotato entro il 24 maggio 2027?',
      'Gli addetti antincendio e primo soccorso sono formati e aggiornati?',
      'L\'RLS, se c\'è, ha fatto le 32 ore e l\'aggiornamento?',
      'I corsi si sono svolti in orario di lavoro e senza costi per i lavoratori?',
      'È stata chiesta la collaborazione all\'organismo paritetico, dove esiste?',
      'Quali sono le prossime scadenze, e chi le controlla?'])),
  ('Norme collegate', ul([
    'Valutazione dei rischi: ' + gl('dvr-documento-valutazione-rischi') + '. La formazione specifica parte dai rischi del DVR.',
    'Attrezzature di lavoro: ' + gl('verifiche-attrezzature-di-lavoro-art-71') + '. Le attrezzature che richiedono abilitazione (art. 73, comma 5), come carrelli elevatori, PLE e gru, hanno corsi propri nell\'Accordo (parte II, 8), con aggiornamento ogni cinque anni di almeno 4 ore di pratica (parte III, 6): vedete ' + gl('abilitazione-operatori-carrelli-elevatori-accordo-stato-regioni', 'la nostra guida all\'abilitazione degli operatori') + '.',
    'Primo soccorso: ' + gl('primo-soccorso-aziendale-dm-388') + '.',
    'Appalti: ' + gl('duvri-appalti-art-26') + ', per chi lavora con imprese e autonomi esterni.',
    'Impianti elettrici: ' + gl('verifica-impianti-messa-a-terra-dpr-462') + '.',
    'Somministrazione di lavoro: ' + SOMM + ', comma 4.',
    'Termine di trenta giorni nel turismo e nella ristorazione: ' + DL159_1B + '.',
    'Corsi per RSPP e ASPP (art. 32), coordinatori per la sicurezza e ambienti confinati: nello stesso ' + ASR + ', non trattati qui.'])),
  ('Fare il giro con il telefono e Quickler', p(
    'La parte noiosa della formazione non è il corso: è sapere chi scade quando, chi è entrato senza attestato, quale macchina nuova non ha ancora un addestramento registrato. Con Quickler fate il giro con il telefono e rispondete alle domande della lista su WhatsApp o Telegram, a voce, per iscritto o con la foto dell\'attestato e del registro. Quickler scrive il verbale nel vostro formato, PDF o Word, e mette quello che manca nella lista delle cose da fare.',
    'Quello che non avete detto, Quickler non lo inventa. Chi fa il giro non deve installare nessuna app nuova. Ogni modifica che fate nel verbale finisce anche nei download.',
    'Quickler non sostituisce il corso, l\'attestato del soggetto formatore né il registro dell\'addestramento.',
    PRICE)),
  ('Cosa Quickler non fa', p(
    'Quickler non tiene corsi, non rilascia attestati, non è un soggetto formatore e non decide quante ore servono alla vostra azienda: lo decidete voi con il ' + DVRL + ', l\'RSPP e l\'Accordo. Quickler vi evita di riscrivere quello che avete già detto e fotografato durante il giro, e vi mostra cosa resta da fare.')),
 ],
 faq=[
  ('Devo formare anche un solo dipendente?', 'Sì. L\'articolo 37, comma 1, parla di "ciascun lavoratore" e non prevede soglie (' + A37 + ').'),
  ('Apprendisti e tirocinanti vanno formati?', 'Sì, sono lavoratori per la legge: la definizione equipara tirocinanti e soci che lavorano (' + A2 + ', comma 1, lettera a). Vanno formati all\'assunzione (art. 37, comma 4, lettera a).'),
  ('Ho sessanta giorni dall\'assunzione per fare il corso?', 'No. Quella regola stava nell\'accordo del 2011, che è abrogato. La formazione va fatta in occasione dell\'assunzione (art. 37, comma 4). Solo bar, ristoranti e imprese turistico-ricettive hanno trenta giorni per concluderla (' + DL159_1B + ').'),
  ('Quante ore dura il corso per i lavoratori?', 'Almeno 4 ore di formazione generale più 4, 8 o 12 di specifica secondo la classe di rischio del settore: 8, 12 o 16 ore in tutto (' + ASR + ', parte II, 2.1).'),
  ('Ogni quanti anni si aggiorna la formazione dei lavoratori?', 'Almeno ogni cinque anni, con un minimo di 6 ore, contando dalla data di fine corso sull\'attestato; prima se cambiano i rischi (art. 37, comma 6; Accordo, parte III, 1.1).'),
  ('Ogni quanto si aggiorna il preposto?', 'Almeno ogni due anni, con un minimo di 6 ore, e ogni volta che i rischi cambiano (art. 37, comma 7-ter; Accordo, parte III, 1.2).'),
  ('Il corso per preposti si può fare online?', 'In e-learning no. La legge vuole attività "interamente con modalità in presenza"; l\'Accordo ammette l\'aula o la videoconferenza sincrona, non l\'e-learning, né per il corso né per l\'aggiornamento (art. 37, comma 7-ter; Accordo, parte IV, 3.5).'),
  ('La formazione dei lavoratori si può fare in e-learning?', 'La parte generale sì. La parte specifica solo per il rischio basso, e non per chi svolge mansioni a rischio medio o alto (Accordo, parte IV, 3.5).'),
  ('Il titolare deve fare un corso?', 'Se ha dipendenti sì: corso da datore di lavoro di almeno 16 ore, da concludere entro il 24 maggio 2027, poi 6 ore ogni cinque anni (art. 37, comma 7; Accordo, parte II, 3 e parte VII, 2). L\'artigiano senza dipendenti ha solo la facoltà di formarsi (' + A21 + ', comma 2, lettera b).'),
  ('Posso fare io i corsi ai miei dipendenti?', 'Sì, se rispettate l\'Accordo e usate docenti con i requisiti del D.M. 6 marzo 2013. Se avete i requisiti per fare da RSPP potete fare voi il docente, solo per i vostri lavoratori, preposti e dirigenti (Accordo, parte II, 2).'),
  ('I vecchi attestati del 2011 valgono ancora?', 'Per lavoratori, dirigenti e preposti sì, con credito formativo totale. Restano però le scadenze degli aggiornamenti (Accordo, parte VII, 2).'),
  ('Il corso lo paga il lavoratore?', 'No. La formazione si svolge durante l\'orario di lavoro e non può comportare oneri economici per i lavoratori (art. 37, comma 12).'),
  ('Che differenza c\'è tra informazione, formazione e addestramento?', 'L\'informazione dà conoscenze sui rischi, la formazione fa acquisire competenze, l\'addestramento è la prova pratica sul posto con una persona esperta (art. 2, comma 1, lettere aa, bb e cc; art. 37, comma 5).'),
  ('Serve un registro?', 'Per l\'addestramento sì, "in apposito registro, anche informatizzato" (art. 37, comma 5). Per i corsi servono il verbale della verifica finale e l\'attestato (Accordo, parte I, 5 e 6).'),
  ('Devo verificare che i lavoratori stranieri capiscano la lingua?', 'Sì, prima del corso e prima dell\'informazione (art. 37, comma 13; ' + A36 + ', comma 4).'),
  ('Cosa rischio se non formo i lavoratori?', 'Arresto da due a quattro mesi o ammenda da 1.200 a 5.200 euro, raddoppiata se la violazione riguarda più di cinque lavoratori e triplicata oltre dieci (' + A55 + ', comma 5, lettera c, e comma 6-bis). Sono ' + RIVAL_SHORT + '.'),
  ('Rischia anche il lavoratore che non partecipa?', 'Sì: arresto fino a un mese o ammenda da 200 a 600 euro (' + A59 + ', comma 1, lettera a). Il preposto che non frequenta i corsi rischia l\'arresto fino a un mese o l\'ammenda da 200 a 800 euro (' + A56 + ', comma 1, lettera b). Sono ' + RIVAL_SHORT + '.'),
  ('L\'RLS deve fare un corso?', 'Sì: almeno 32 ore iniziali, di cui 12 sui rischi specifici dell\'azienda, con verifica; poi almeno 4 ore all\'anno da 15 a 50 lavoratori e 8 oltre 50; sotto i 15 decide la contrattazione collettiva (art. 37, commi 10 e 11).'),
  ('Chi controlla la formazione?', 'La ASL, l\'Ispettorato nazionale del lavoro e, per quanto di loro competenza, i Vigili del fuoco (' + A13 + ', comma 1).'),
  ('Chi conserva i documenti del corso?', 'Il soggetto formatore conserva il fascicolo del corso per almeno 10 anni (Accordo, parte I, 7). Per la vostra copia degli attestati la legge non fissa un termine: teneteli.'),
  ('Posso fare il giro di controllo con WhatsApp o Telegram?', 'Sì. Con Quickler rispondete alle domande della lista su WhatsApp o Telegram, a voce, per iscritto o con una foto, e ricevete il verbale nel vostro formato, PDF o Word. Il corso e gli attestati restano del soggetto formatore.'),
  ('Quanto costa Quickler?', PRICE),
 ])

# problem/solve (17 Dec 2026): Philip 11:52 and 12:10, every guide explains how Quickler solves the issue.
GUIDE['problem'] = {"eyebrow": "Il problema", "heading": "Chi scade quando, e chi è entrato senza attestato", "html": "<p>Preposti ogni due anni, in presenza; lavoratori, dirigenti e datore di lavoro ogni cinque anni, con almeno 6 ore; in più il registro dell'addestramento e gli attestati con la verifica finale. La parte noiosa della formazione non è il corso: è sapere chi scade quando, chi è entrato senza attestato, quale macchina nuova non ha ancora un addestramento registrato.</p>"}
GUIDE['solve'] = {"eyebrow": "Come lo risolve Quickler", "heading": "Un giro all'anno sulla formazione di tutti, con le foto degli attestati", "html": "<ol><li><strong>Preparate il Check una volta sola.</strong> Costruitelo dalle domande che usate per il giro sulla formazione. Domande: elenco aggiornato dei lavoratori, attestato di formazione generale e specifica con verifica superata, formati all'assunzione e dopo il cambio di mansione, registro dell'addestramento, aggiornamenti quinquennali, preposto aggiornato negli ultimi due anni.</li><li><strong>Inviatelo alla persona giusta.</strong> Inviatelo ora a chi tiene la formazione, oppure ripetetelo nei giorni che scegliete, per esempio una volta all'anno, e quando entra qualcuno o arriva una macchina nuova. Chi non ha risposto viene sollecitato su WhatsApp, e i vostri responsabili ricevono un'e-mail quando parte il sollecito.</li><li><strong>La persona sul posto risponde su WhatsApp o Telegram.</strong> Risponde punto per punto con un messaggio vocale, un testo o la foto dell'attestato. Dopo ogni messaggio Quickler mostra ciò che non ha ancora detto. Nulla viene archiviato finché non dice «Fatto».</li><li><strong>Il Registro conserva le risposte.</strong> Ogni risposta resta con la sua foto, chi l'ha data e quando. Un «No» può andare nell'Elenco da fare secondo la regola che stabilite voi, e la cronologia delle modifiche resta.</li><li><strong>Consegnatelo.</strong> Condividete il Link, che si apre senza accesso, oppure scaricate il Registro in PDF o Word da tenere con gli attestati.</li></ol><p>Ciò che fa risparmiare è la stesura. Un cliente ha misurato la propria dopo una visita in cantiere: da 1 a 2 ore alla scrivania a 12-22 minuti per controllare e inviare. Quickler registra ciò che il vostro team gli dice. Non tiene corsi, non rilascia attestati, non è un soggetto formatore e non decide quante ore servono alla vostra azienda: lo decidete voi con il DVR, l'RSPP e l'Accordo.</p>"}
