# Italian law guide: verifica periodica degli impianti di messa a terra e scariche atmosferiche (D.P.R. 462/2001), 5 Dec 2026.
# Reviewed notes: areas/website/country-notes/it-verifiche-impianti-messa-a-terra-dpr-462.md, review log it-l1-review-impianti.md.
# Sources (vigente on Normattiva, 5 Dec 2026): D.P.R. 462/2001 artt. 1 to 9 and 7-bis; D.Lgs. 81/2008 artt. 2, 3, 53, 80, 82, 84, 85,
# 86, 87, 306; D.M. 37/2008 artt. 1, 3 to 11, 15; D.L. 78/2010 art. 7; INAIL avviso 5 marzo 2020 and FAQ art. 7-bis.
from country_guides_it_common import base, d81, nrm, gl, DVR, PRICE, RIVAL, RIVAL_SHORT, riv, eur, ul, ol, p, a

def dpr(n, label=None): return nrm(f'presidente.repubblica:decreto:2001-10-22;462~art{n}', label or f'art. {n} D.P.R. 462/2001')
def dm(n, label=None): return nrm(f'ministero.sviluppo.economico:decreto:2008-01-22;37~art{n}', label or f'art. {n} D.M. 37/2008')
DL78 = nrm('stato:decreto.legge:2010-05-31;78~art7', 'art. 7 D.L. 78/2010')
AVV = a('https://www.inail.it/portale/it/inail-comunica/avvisi/avviso.2020.03.nuova-banca-dati-informatizzata-delle-verifiche-e-obblighi-dei-datori-di-lavoro.html', 'avviso INAIL del 5 marzo 2020')
FAQI = a('https://www.inail.it/content/dam/inail-hub-site/documenti/2020/03/FAQ%20art.7%20bis%20DPR%20462%20del%202001%20(002),0.pdf', 'FAQ INAIL sull\'art. 7-bis')
GATT = gl('verifiche-attrezzature-di-lavoro-art-71', 'la nostra guida ai controlli delle attrezzature di lavoro')
GDUV = gl('duvri-appalti-art-26', 'la nostra guida a DUVRI e appalti')
GFOR = gl('formazione-sicurezza-lavoratori-art-37', 'la nostra guida alla formazione dei lavoratori')

def f(label): return 'Fonti: ' + label + '.'
def rv(lo, hi): return f'oggi da {eur(riv(lo))} a {eur(riv(hi))} euro'

GUIDE = base('verifica-impianti-messa-a-terra-dpr-462',
 title='Verifica impianto di messa a terra: D.P.R. 462/2001 spiegato | Quickler',
 desc='Ogni quanto va fatta la verifica dell\'impianto di messa a terra e dei parafulmini, a chi rivolgersi, cosa inviare all\'INAIL e alla ASL, quali documenti tenere in sede, cosa chiede l\'art. 86 del D.Lgs. 81/2008 e quali sanzioni prevede la legge. Con esempio e 20 domande.',
 h1='Verifica dell\'impianto di messa a terra: cosa chiede il D.P.R. 462/2001, passo per passo.',
 lede='Se nel vostro luogo di lavoro c\'è un impianto elettrico, c\'è quasi sempre un impianto di messa a terra, e il D.P.R. 462/2001 vi chiede di farlo verificare da un soggetto esterno ogni cinque anni, o ogni due in alcuni ambienti. Questa guida riporta, con l\'articolo accanto a ogni affermazione, cosa dicono il D.P.R. 462/2001, gli articoli 80, 84, 86 e 87 del D.Lgs. 81/2008 e il D.M. 37/2008 sulla dichiarazione di conformità: chi fa cosa, entro quando, quali carte tenere e cosa rischiate. Dove un testo ufficiale non risponde, lo diciamo. Questa è una guida pratica, non una consulenza legale.',
 take=['Recuperate la dichiarazione di conformità dell\'impianto e la prova che è stata inviata all\'INAIL e alla ASL o ARPA (o allo sportello unico) entro trenta giorni dalla messa in esercizio.',
  'Stabilite la periodicità: cinque anni di regola, due anni per cantieri, locali a uso medico, ambienti a maggior rischio in caso di incendio e luoghi con pericolo di esplosione. Mettete in agenda la prossima scadenza.',
  'Incaricate della verifica la ASL, l\'ARPA o un organismo abilitato, comunicate all\'INAIL il nome dell\'organismo e conservate il verbale in sede.',
  'Fate anche i controlli periodici dell\'art. 86 del D.Lgs. 81/2008 secondo le norme di buona tecnica, e mettete a verbale l\'esito.',
  'Dopo una modifica sostanziale o un esito negativo, chiedete una verifica straordinaria; per i lavori sull\'impianto usate solo imprese abilitate.',
  'Il giro di controllo degli impianti potete farlo con Quickler su WhatsApp o Telegram.'],
 panels=[
  ('Cosa chiede la legge', p(
    'Il D.P.R. 22 ottobre 2001, n. 462 riguarda tre tipi di impianto collocati nei luoghi di lavoro: le installazioni e i dispositivi di protezione contro le scariche atmosferiche, gli impianti elettrici di messa a terra e gli impianti elettrici in luoghi con pericolo di esplosione (' + dpr(1) + ', comma 1). In pratica il percorso ha quattro tappe:'),
    ol(['<strong>Messa in esercizio.</strong> L\'impianto di terra o di protezione dalle scariche atmosferiche non può entrare in funzione prima della verifica dell\'installatore, che rilascia la dichiarazione di conformità. Questa dichiarazione "equivale a tutti gli effetti ad omologazione dell\'impianto" (' + dpr(2) + ', comma 1).',
      '<strong>Invio entro trenta giorni.</strong> Il datore di lavoro invia la dichiarazione all\'ISPESL e alla ASL o all\'ARPA territorialmente competenti (' + dpr(2) + ', comma 2), oppure allo sportello unico per le attività produttive dove è attivato (comma 3). L\'ISPESL non esiste più: l\'' + DL78 + ', comma 1, lo ha soppresso e ne ha attribuito le funzioni all\'INAIL. La ' + FAQI + ' indica infatti di inviare la dichiarazione "all\'Inail ed all\'ASL o all\'ARPA territorialmente competenti".',
      '<strong>Verifiche periodiche.</strong> Il datore di lavoro fa regolari manutenzioni e fa verificare l\'impianto ogni cinque anni, ogni due anni nei casi elencati (' + dpr(4) + ', comma 1; ' + dpr(6) + ', comma 1, per i luoghi con pericolo di esplosione).',
      '<strong>Verifiche straordinarie.</strong> Dopo un esito negativo, una modifica sostanziale dell\'impianto o su vostra richiesta (' + dpr(7) + ', comma 2).']),
    p('A questo si aggiunge il D.Lgs. 81/2008: "ferme restando" le verifiche del D.P.R. 462, il datore di lavoro fa controllare periodicamente gli impianti elettrici e di protezione dai fulmini "secondo le indicazioni delle norme di buona tecnica e la normativa vigente", e l\'esito "è verbalizzato e tenuto a disposizione dell\'autorità di vigilanza" (' + d81(86) + ', commi 1 e 3). Sono due obblighi distinti, e valgono entrambi.',
      'La valutazione del rischio elettrico fa parte del vostro DVR (' + d81(80) + ', comma 2): per il documento nel suo insieme vedete ' + DVR + '.',
      f(dpr(1) + '; ' + dpr(2) + '; ' + dpr(4) + '; ' + dpr(6) + '; ' + dpr(7) + '; ' + DL78 + '; ' + FAQI + '; ' + d81(80) + '; ' + d81(86)))),
  ('Chi è obbligato', ul([
    '<strong>Il datore di lavoro.</strong> Tutti gli obblighi del D.P.R. 462 (invio, manutenzione, verifiche, comunicazioni) sono suoi (' + dpr(2) + ', ' + dpr(4) + ', ' + dpr(8) + '). Il testo non distingue tra edificio di proprietà e in affitto. Il D.Lgs. 81/2008 definisce il datore di lavoro all\'' + d81(2, 'art. 2, comma 1, lettera b') + '.',
    '<strong>Il dirigente.</strong> Per le violazioni degli articoli 80 (commi 1, 3 e 3-bis), 82, 85 e 86 del D.Lgs. 81/2008 risponde insieme al datore di lavoro (' + d81(87) + ', commi 2, 3 e 4). La valutazione del rischio elettrico (art. 80, comma 2) è sanzionata solo in capo al datore di lavoro (art. 87, comma 1).',
    '<strong>L\'impresa installatrice.</strong> Al termine dei lavori rilascia al committente la dichiarazione di conformità (' + dm(7) + ', comma 1).',
    '<strong>Il committente.</strong> Affida installazione, trasformazione, ampliamento e manutenzione straordinaria solo a imprese abilitate (' + dm(8) + ', comma 1).',
    '<strong>Il proprietario dell\'impianto.</strong> Adotta le misure necessarie per conservarne le caratteristiche di sicurezza (' + dm(8) + ', comma 2). Come si dividono le spese tra proprietario e conduttore lo decide il contratto di locazione, non questi testi.',
    '<strong>Il verificatore.</strong> ASL, ARPA o un organismo individuato dal ministero: esegue la verifica e vi rilascia il verbale (' + dpr(4) + ', commi 2 e 3).']),
    p(f(dpr(2) + '; ' + dpr(4) + '; ' + dpr(8) + '; ' + d81(2) + '; ' + d81(87) + '; ' + dm(7) + '; ' + dm(8)))),
  ('Ogni quanto: le scadenze', ul([
    '<strong>Prima di mettere in funzione l\'impianto:</strong> verifica dell\'installatore e dichiarazione di conformità (' + dpr(2) + ', comma 1).',
    '<strong>Entro trenta giorni dalla messa in esercizio:</strong> invio della dichiarazione all\'INAIL e alla ASL o all\'ARPA, o allo sportello unico (' + dpr(2) + ', commi 2 e 3).',
    '<strong>Ogni cinque anni:</strong> verifica periodica dell\'impianto di messa a terra e di protezione dalle scariche atmosferiche nel caso ordinario (' + dpr(4) + ', comma 1).',
    '<strong>Ogni due anni:</strong> impianti "installati in cantieri, in locali adibiti ad uso medico e negli ambienti a maggior rischio in caso di incendio" (' + dpr(4) + ', comma 1) e impianti in luoghi con pericolo di esplosione (' + dpr(6) + ', comma 1).',
    '<strong>Tempestivamente:</strong> comunicazione all\'INAIL, per via informatica, del nome dell\'organismo incaricato della verifica periodica (' + dpr('7bis', 'art. 7-bis D.P.R. 462/2001') + ', comma 2); comunicazione all\'INAIL (ex ISPESL) e alla ASL o ARPA di cessazione dell\'esercizio, modifiche sostanziali preponderanti, trasferimento o spostamento dell\'impianto (' + dpr(8) + '). "Tempestivamente" non è quantificato.',
    '<strong>Quando serve:</strong> verifica straordinaria dopo esito negativo, modifica sostanziale o su richiesta (' + dpr(7) + ', comma 2).',
    '<strong>Periodicamente, secondo le norme di buona tecnica:</strong> i controlli dell\'' + d81(86) + ', comma 1. Il testo non fissa un intervallo in anni.']),
    p('<strong>Cosa vuol dire "maggior rischio in caso di incendio"?</strong> Il D.P.R. 462 non definisce né questi ambienti né i locali a uso medico. La classificazione viene dalle norme tecniche CEI, che sono a pagamento e che non abbiamo consultato: fatela fare per iscritto dal vostro progettista o tecnico, e conservatela con il verbale.',
      '<strong>Da quando si contano i cinque anni?</strong> Il testo non lo dice. La lettura prudente è contare dalla messa in esercizio per la prima verifica e poi dall\'ultima verifica fatta; fatevelo confermare dall\'organismo che incaricate.',
      f(dpr(2) + '; ' + dpr(4) + '; ' + dpr(6) + '; ' + dpr(7) + '; ' + dpr('7bis', 'art. 7-bis') + '; ' + dpr(8) + '; ' + d81(86)))),
  ('A chi rivolgersi e come comunicarlo all\'INAIL', p(
    'Per la verifica periodica "il datore di lavoro si rivolge all\'ASL o all\'ARPA o ad eventuali organismi individuati dal Ministero delle attività produttive, sulla base di criteri stabiliti dalla normativa tecnica europea UNI CEI" (' + dpr(4) + ', comma 2). La ' + FAQI + ' parla di "organismi di ispezione abilitati dal Ministero dello sviluppo economico". Le verifiche sono a pagamento, a carico vostro (' + dpr(4) + ', comma 4); le tariffe sono quelle del decreto del presidente dell\'ISPESL del 7 luglio 2005 e successive modificazioni (' + dpr('7bis', 'art. 7-bis') + ', comma 4), che secondo la FAQ INAIL del 2020 "non hanno subito modificazioni".',
    'Dopo l\'incarico, comunicate "tempestivamente all\'INAIL, per via informatica, il nominativo dell\'organismo" (' + dpr('7bis', 'art. 7-bis') + ', comma 2). Secondo l\'' + AVV + ' e la FAQ, l\'obbligo riguarda le verifiche eseguite dal 31 dicembre 2019 e, in attesa dei servizi nell\'applicativo CIVA, la comunicazione va fatta via PEC all\'Unità operativa territoriale (UOT) INAIL competente con il modello pubblicato dall\'INAIL. Queste indicazioni sono del marzo 2020: controllate sul sito INAIL se oggi il canale è cambiato.',
    'Due chiarimenti della FAQ INAIL utili nella pratica: la comunicazione del nome dell\'organismo "non è sostitutiva della denuncia di impianto" (se non avete mai inviato la dichiarazione di conformità, dovete farlo prima); e per la trasmissione del verbale alla banca dati "allo stato, nessun adempimento è richiesto all\'utenza".',
    f(dpr(4) + '; ' + dpr('7bis', 'art. 7-bis') + '; ' + AVV + '; ' + FAQI))),
  ('Cosa contengono dichiarazione e verbale', ul([
    '<strong>Dichiarazione di conformità.</strong> La rilascia l\'impresa installatrice "al termine dei lavori, previa effettuazione delle verifiche previste dalla normativa vigente, comprese quelle di funzionalità dell\'impianto". È resa sul modello dell\'allegato I del D.M. 37/2008 e ne fanno parte integrante la relazione con la tipologia dei materiali impiegati e il progetto (' + dm(7) + ', comma 1). Se il progetto lo ha fatto il responsabile tecnico dell\'impresa, basta almeno lo schema dell\'impianto (comma 2).',
    '<strong>Rifacimento parziale.</strong> Progetto e dichiarazione si riferiscono alla sola parte rifatta, ma tengono conto della sicurezza e funzionalità dell\'intero impianto, e indicano la compatibilità tecnica con l\'impianto esistente (' + dm(7) + ', comma 3).',
    '<strong>Impianti vecchi senza dichiarazione.</strong> Per gli impianti eseguiti prima del D.M. 37/2008, se la dichiarazione manca o non si trova, la sostituisce una dichiarazione di rispondenza resa, dopo sopralluogo e accertamenti, da un professionista iscritto all\'albo con almeno cinque anni di esercizio nel settore, oppure (per gli impianti fuori dai casi dell\'art. 5, comma 2) dal responsabile tecnico di un\'impresa abilitata da almeno cinque anni (' + dm(7) + ', comma 6).',
    '<strong>Verbale di verifica periodica.</strong> Il soggetto che ha eseguito la verifica lo rilascia al datore di lavoro, che lo conserva e lo esibisce a richiesta degli organi di vigilanza (' + dpr(4) + ', comma 3). Il decreto non ne fissa il contenuto.',
    '<strong>Verbale dei controlli dell\'art. 86.</strong> L\'esito va verbalizzato (' + d81(86) + ', comma 3). Il comma 2 rinvia a un decreto per modalità e criteri; un contenuto minimo non è fissato nel testo.']),
    p('Il modello dell\'allegato I non lo riproduciamo: chiedetelo compilato e firmato all\'installatore.',
      f(dm(7) + '; ' + dpr(4) + '; ' + d81(86)))),
  ('Esempio pratico', p(
    'Esempio inventato. La "Falegnameria Bianchi snc" ha sette lavoratori e un capannone con impianto di messa a terra nuovo, messo in esercizio il 14 marzo 2022. Il 7 settembre 2026 apre un cantiere con un impianto di terra provvisorio. Le date sono calcolate a partire da quelle indicate.'),
    ul(['<strong>Invio della dichiarazione di conformità:</strong> 14 marzo 2022 più trenta giorni, quindi entro il 13 aprile 2022, all\'INAIL e alla ASL o ARPA, o allo sportello unico (' + dpr(2) + ').',
      '<strong>Capannone, ambiente ordinario:</strong> prossima verifica entro il 14 marzo 2027, cioè tra 99 giorni contando dal 5 dicembre 2026 (' + dpr(4) + ', comma 1).',
      '<strong>Se il reparto verniciatura fosse classificato a maggior rischio in caso di incendio:</strong> verifiche biennali, quindi 14 marzo 2024, 14 marzo 2026, 14 marzo 2028. Se quella del 14 marzo 2026 non fosse stata fatta, al 5 dicembre 2026 il ritardo sarebbe di 266 giorni.',
      '<strong>Impianto del cantiere:</strong> periodicità biennale, verifica entro il 7 settembre 2028 se l\'impianto è ancora in servizio. Anche per la fornitura provvisoria di cantiere l\'installatore rilascia la dichiarazione di conformità (' + dm(10) + ', comma 2).',
      '<strong>Dopo ogni verifica:</strong> comunicazione all\'INAIL del nome dell\'organismo, verbale nella cartella impianti.']),
    p('La classificazione "maggior rischio in caso di incendio" è un\'ipotesi dell\'esempio, non una conclusione: la decide il vostro tecnico sulla base delle norme CEI. Anche il punto di partenza dei conteggi va confermato con l\'organismo verificatore.',
      f(dpr(2) + '; ' + dpr(4) + '; ' + dm(10)))),
  ('Chi è competente a fare cosa', ul([
    '<strong>Verifica periodica e straordinaria:</strong> ASL, ARPA o organismi individuati dal ministero (' + dpr(4) + ', comma 2; ' + dpr(7) + ', comma 1). Non potete farla voi né il vostro elettricista. L\'elenco ufficiale degli organismi non lo abbiamo letto: chiedete all\'organismo il provvedimento di abilitazione.',
    '<strong>Installazione e dichiarazione di conformità:</strong> imprese abilitate, iscritte al registro delle imprese o all\'albo delle imprese artigiane, con un titolare o responsabile tecnico in possesso dei requisiti (' + dm(3) + ', comma 1). Il responsabile tecnico lavora per una sola impresa (comma 2).',
    '<strong>Requisiti tecnico-professionali:</strong> uno a scelta tra laurea in materia tecnica specifica; diploma di tecnico superiore; diploma di scuola secondaria con specializzazione più almeno due anni continuativi alle dipendenze di un\'impresa del settore; titolo di formazione professionale più almeno quattro anni consecutivi; almeno tre anni come operaio installatore specializzato (' + dm(4) + ', comma 1).',
    '<strong>Progetto:</strong> serve un professionista iscritto all\'albo, tra gli altri casi, per gli impianti elettrici di immobili adibiti ad attività produttive, commercio e terziario oltre 6 kW di potenza impegnata, oltre 200 mq di superficie o alimentati oltre 1000 V; e per unità con locali a uso medico, con pericolo di esplosione o a maggior rischio di incendio, e per gli impianti di protezione dalle scariche atmosferiche in edifici oltre 200 mc (' + dm(5) + ', comma 2, lettere c e d). Negli altri casi può farlo il responsabile tecnico dell\'impresa installatrice (comma 1).',
    '<strong>Lavori sotto tensione:</strong> vietati, salvo tensioni di sicurezza o le condizioni dell\'' + d81(82) + ', comma 1: per i sistemi di categoria 0 e I lavoratori riconosciuti idonei dal datore di lavoro; per i sistemi di II e III categoria aziende autorizzate dal ministero e lavoratori abilitati.']),
    p(f(dpr(4) + '; ' + dpr(7) + '; ' + dm(3) + '; ' + dm(4) + '; ' + dm(5) + '; ' + d81(82)))),
  ('Piccole imprese', p(
    'Il D.P.R. 462 non prevede soglie di lavoratori, di superficie o di potenza: l\'obbligo nasce dall\'avere uno di questi impianti in un luogo di lavoro (' + dpr(1) + '). Il D.Lgs. 81/2008 "si applica a tutti i settori di attività, privati e pubblici, e a tutte le tipologie di rischio" (' + d81(3) + ', comma 1). Un bar, uno studio, un negozio con due lavoratori hanno quindi gli stessi obblighi di un capannone, anche se l\'impianto è piccolo.',
    'Gli obblighi sono posti sul "datore di lavoro". Se e come valgano per chi lavora da solo, senza lavoratori, i testi che abbiamo letto non lo dicono: chiedetelo alla ASL o all\'organismo verificatore prima di decidere di non fare la verifica.',
    'Le piccole imprese non hanno semplificazioni sulle verifiche. Possono però semplificarsi la vita tenendo un\'unica cartella con dichiarazione, ricevute, verbali e comunicazioni, e una sola data in agenda.',
    f(dpr(1) + '; ' + d81(3)))),
  ('Cosa controllano gli organi di vigilanza', p(
    'Il verbale di verifica va "esibito a richiesta degli organi di vigilanza" (' + dpr(4) + ', comma 3) e l\'esito dei controlli dell\'art. 86 va "tenuto a disposizione dell\'autorità di vigilanza" (' + d81(86) + ', comma 3). In un sopralluogo della ASL o dell\'Ispettorato aspettatevi quindi la richiesta di:'),
    ul(['la dichiarazione di conformità, con relazione sui materiali e progetto o schema;',
      'la prova dell\'invio all\'INAIL e alla ASL o ARPA, o allo sportello unico;',
      'l\'ultimo verbale di verifica periodica, con data ed esito, e quindi la prova che la periodicità è rispettata;',
      'la comunicazione all\'INAIL del nome dell\'organismo;',
      'i verbali dei controlli periodici dell\'art. 86;',
      'la valutazione del rischio elettrico nel DVR (' + d81(80) + ', comma 2).']),
    p('L\'elenco viene dagli obblighi dei testi; cosa guardi in concreto un ispettore oltre ai documenti i testi non lo fissano.',
      f(dpr(4) + '; ' + d81(80) + '; ' + d81(86)))),
  ('Documenti da tenere e per quanto', p(
    'Nessun testo letto fissa un numero di anni. Il D.P.R. 462 dice di "conservarlo ed esibirlo a richiesta" per il verbale (' + dpr(4) + ', comma 3) e l\'art. 86 dice "tenuto a disposizione" per i controlli. Regola pratica, non di legge: tenete la dichiarazione di conformità per tutta la vita dell\'impianto e almeno gli ultimi due verbali di verifica.',
    'I verbali dei controlli dell\'art. 86 potete tenerli in formato elettronico alle condizioni dell\'' + d81(53) + ': accesso solo a chi è abilitato dal datore di lavoro, validazione riconducibile a chi la fa, modifiche solo aggiuntive, possibilità di stampa, conservazione su almeno due supporti distinti. Per il verbale del D.P.R. 462 i testi non fissano una forma.'),
    ul(['<strong>Cartella impianti:</strong> dichiarazione di conformità con allegati, o dichiarazione di rispondenza (' + dm(7) + ');',
      'prova dell\'invio entro trenta giorni (' + dpr(2) + ') e, se c\'è, ricevuta del deposito allo sportello unico per l\'edilizia fatto dall\'impresa (' + dm(11) + ');',
      'verbali delle verifiche periodiche e straordinarie (' + dpr(4) + ', ' + dpr(7) + ');',
      'comunicazioni all\'INAIL del nome dell\'organismo (' + dpr('7bis', 'art. 7-bis') + ');',
      'verbali dei controlli dell\'art. 86;',
      'registro delle manutenzioni (la manutenzione è obbligatoria, ' + dpr(4) + ', comma 1; la forma del registro è libera);',
      'elenco delle modifiche all\'impianto, con data.']),
    p(f(dpr(2) + '; ' + dpr(4) + '; ' + dpr(7) + '; ' + dpr('7bis', 'art. 7-bis') + '; ' + d81(53) + '; ' + d81(86) + '; ' + dm(7) + '; ' + dm(11)))),
  ('Sanzioni', p(
    'Il D.P.R. 462/2001 non contiene un articolo sulle sanzioni. Le sanzioni sugli impianti elettrici sono nell\'' + d81(87) + ' del D.Lgs. 81/2008:'),
    ul(['<strong>Valutazione del rischio elettrico mancante (art. 80, comma 2):</strong> datore di lavoro, arresto da tre a sei mesi o ammenda da 2.500 a 6.400 euro (art. 87, comma 1); ' + rv(2500, 6400) + '.',
      '<strong>Misure contro i rischi elettrici (art. 80, comma 1), lavori sotto tensione (art. 82, comma 1), lavori vicino a parti attive (art. 83, comma 1), atmosfere esplosive (art. 85, comma 1):</strong> datore di lavoro e dirigente, arresto da tre a sei mesi o ammenda da 2.500 a 6.400 euro (art. 87, comma 2, lettera e); ' + rv(2500, 6400) + '.',
      '<strong>Misure tecniche e procedure di uso e manutenzione (art. 80, commi 3 e 3-bis):</strong> datore di lavoro e dirigente, arresto da due a quattro mesi o ammenda da 1.000 a 4.800 euro (art. 87, comma 3, lettera d); ' + rv(1000, 4800) + '.',
      '<strong>Controlli periodici e verbale dell\'art. 86 (commi 1 e 3):</strong> datore di lavoro e dirigente, sanzione amministrativa pecuniaria da 500 a 1.800 euro (art. 87, comma 4, lettera d); ' + rv(500, 1800) + '.']),
    p(RIVAL,
      'L\'art. 84 (protezione dai fulmini) non è tra gli articoli richiamati dall\'art. 87. Se la mancata verifica periodica del D.P.R. 462 sia punita attraverso l\'art. 86 è una questione di interpretazione che i testi non risolvono: non contate sul fatto che "non c\'è sanzione".',
      '<strong>D.M. 37/2008.</strong> Per le violazioni degli obblighi sulla dichiarazione di conformità (art. 7) la sanzione amministrativa va da 100 a 1.000 euro, per gli altri obblighi del decreto da 1.000 a 10.000 euro; le irrogano le Camere di commercio (' + dm(15) + ', commi 1, 2 e 6). Sono nulli i patti con imprese non abilitate (comma 7).',
      f(d81(87) + '; ' + d81(306) + '; ' + dm(15)))),
  ('Errori frequenti', ol([
    'Pensare che la dichiarazione di conformità valga per sempre: è l\'omologazione iniziale, poi servono le verifiche periodiche (' + dpr(2) + ', ' + dpr(4) + ').',
    'Non avere mai inviato la dichiarazione entro trenta giorni dalla messa in esercizio (' + dpr(2) + ', comma 2). La comunicazione all\'INAIL del nome dell\'organismo non la sostituisce.',
    'Contare cinque anni per un cantiere, un locale a uso medico o un ambiente a maggior rischio in caso di incendio: sono due (' + dpr(4) + ', comma 1).',
    'Credere che il proprio elettricista possa fare la verifica periodica: servono ASL, ARPA o un organismo abilitato (' + dpr(4) + ', comma 2).',
    'Dimenticare di comunicare all\'INAIL il nome dell\'organismo incaricato (' + dpr('7bis', 'art. 7-bis') + ', comma 2).',
    'Non avere il verbale dell\'ultima verifica in sede quando arriva l\'ispezione (' + dpr(4) + ', comma 3).',
    'Confondere la verifica periodica del D.P.R. 462 con i controlli dell\'art. 86 del D.Lgs. 81/2008: servono entrambi.',
    'Ampliare l\'impianto o spostare il quadro senza chiedersi se la modifica è sostanziale e richiede una verifica straordinaria (' + dpr(7) + ', comma 2).',
    'Dopo un esito negativo, sistemare l\'impianto e archiviare tutto senza la verifica straordinaria (' + dpr(7) + ', comma 2, lettera a).',
    'Affidare lavori sull\'impianto a chi non è un\'impresa abilitata (' + dm(8) + ', comma 1; ' + dm(15) + ', comma 7).',
    'Per un impianto vecchio senza dichiarazione, non sapere che esiste la dichiarazione di rispondenza (' + dm(7) + ', comma 6).',
    'Non aggiornare la valutazione del rischio elettrico dopo un cambio di lavorazioni (' + d81(80) + ', comma 2).'])),
  ('Norme collegate', ul([
    '<strong>D.Lgs. 81/2008, articoli 80 e seguenti:</strong> obblighi sul rischio elettrico (' + d81(80) + '), lavori sotto tensione (' + d81(82) + '), protezione dai fulmini (' + d81(84) + '), atmosfere esplosive (' + d81(85) + '), verifiche e controlli (' + d81(86) + '), sanzioni (' + d81(87) + ').',
    '<strong>D.M. 37/2008:</strong> imprese abilitate, progetto, dichiarazione di conformità, obblighi del committente e del proprietario. Entro 30 giorni dall\'allacciamento di una nuova fornitura il committente consegna al distributore o venditore copia della dichiarazione (' + dm(8) + ', comma 3); per rifacimenti o nuovi impianti in edifici già agibili l\'impresa deposita dichiarazione e progetto allo sportello unico per l\'edilizia entro 30 giorni dalla fine dei lavori (' + dm(11) + ', comma 1).',
    '<strong>DVR:</strong> la valutazione del rischio elettrico entra nel documento di valutazione dei rischi: ' + DVR + '.',
    '<strong>Attrezzature di lavoro:</strong> le verifiche periodiche di gru, ponti sollevabili e altre attrezzature seguono l\'art. 71, con regole diverse: ' + GATT + '.',
    '<strong>Ditte esterne:</strong> se l\'elettricista o l\'organismo lavora nei vostri locali, valgono gli obblighi di cooperazione e coordinamento: ' + GDUV + '.',
    '<strong>Formazione:</strong> chi lavora sugli impianti va formato sui rischi specifici: ' + GFOR + '.']),
    p(f(d81(80) + '; ' + d81(86) + '; ' + dm(8) + '; ' + dm(11)))),
  ('Il giro di controllo degli impianti con il telefono e Quickler', p(
    'La verifica la fa l\'organismo, ma tutto il resto tocca a voi: sapere dove sono la dichiarazione e i verbali, ricordarsi la scadenza, controllare quadri e impianti tra una verifica e l\'altra, annotare le modifiche. Con Quickler fate il giro con il telefono e rispondete alle domande della vostra lista di controllo su WhatsApp o Telegram, con un messaggio vocale, un testo o una foto del quadro o del verbale. Il resoconto arriva nel vostro formato, in PDF o Word, con le foto al posto giusto.',
    'Una lista di partenza per il giro:'),
    ol(['Ci sono impianti di messa a terra, di protezione dalle scariche atmosferiche o in luoghi con pericolo di esplosione? Dove?',
      'Data di messa in esercizio e data della dichiarazione di conformità.',
      'La dichiarazione è in sede, con relazione sui materiali e progetto o schema?',
      'Data e prova dell\'invio all\'INAIL e alla ASL o ARPA, o allo sportello unico.',
      'Ambiente ordinario (cinque anni) o cantiere, uso medico, maggior rischio in caso di incendio, pericolo di esplosione (due anni)? Chi lo ha classificato?',
      'Data dell\'ultima verifica periodica, organismo, esito, numero del verbale.',
      'Prossima scadenza.',
      'Nome dell\'organismo comunicato all\'INAIL: quando?',
      'Manutenzioni fatte: quando e da chi.',
      'Controlli dell\'art. 86 a verbale: quando, esito.',
      'Modifiche all\'impianto dall\'ultima verifica? Serve una verifica straordinaria?',
      'Anomalie viste durante il giro: foto, descrizione, chi se ne occupa ed entro quando.']),
    p('Quickler non inventa ciò che non è stato detto. Chi fa il giro non deve installare nessuna nuova app. Ogni modifica che fate nel resoconto compare anche nei download.',
      PRICE)),
  ('Cosa Quickler non fa', p(
    'Quickler non è un organismo di verifica e non sostituisce la verifica periodica del D.P.R. 462, la dichiarazione di conformità dell\'installatore, il progetto o i controlli del vostro tecnico. Non invia nulla all\'INAIL, alla ASL o allo sportello unico al posto vostro e non decide la classificazione degli ambienti. Vi evita di riscrivere quello che avete già detto e fotografato durante il giro, e vi lascia un resoconto ordinato da mostrare a chi lo chiede.')),
 ],
 faq=[
  ('Ogni quanti anni si fa la verifica dell\'impianto di messa a terra?', 'Ogni cinque anni. Ogni due anni per gli impianti in cantieri, in locali a uso medico e negli ambienti a maggior rischio in caso di incendio (' + dpr(4) + ', comma 1), e per quelli in luoghi con pericolo di esplosione (' + dpr(6) + ', comma 1).'),
  ('Chi deve far fare la verifica?', 'Il datore di lavoro, che ne paga anche le spese (' + dpr(4) + ', commi 1 e 4).'),
  ('A chi mi rivolgo per la verifica?', 'Alla ASL, all\'ARPA o a un organismo abilitato dal ministero (' + dpr(4) + ', comma 2). Non può farla il vostro elettricista o l\'installatore.'),
  ('Quanto costa la verifica?', 'Le tariffe sono quelle del decreto del presidente dell\'ISPESL del 7 luglio 2005 e successive modificazioni (' + dpr('7bis', 'art. 7-bis') + ', comma 4); secondo la ' + FAQI + ' del 2020 non sono state modificate. Gli importi non li riportiamo: chiedete il preventivo all\'organismo.'),
  ('Cosa devo fare quando installo un impianto nuovo?', 'L\'installatore lo verifica e vi rilascia la dichiarazione di conformità, che vale come omologazione; prima l\'impianto non può entrare in funzione. Entro trenta giorni dalla messa in esercizio inviate la dichiarazione all\'INAIL e alla ASL o ARPA, o allo sportello unico per le attività produttive (' + dpr(2) + ').'),
  ('Il decreto dice ISPESL: a chi la mando oggi?', 'All\'INAIL: l\'ISPESL è stato soppresso e le sue funzioni sono passate all\'INAIL (' + DL78 + ', comma 1). La FAQ INAIL indica di inviare la dichiarazione all\'INAIL e alla ASL o ARPA competenti. Il canale di invio verificatelo sul sito INAIL.'),
  ('Devo comunicare all\'INAIL chi fa la verifica?', 'Sì, tempestivamente e per via informatica (' + dpr('7bis', 'art. 7-bis') + ', comma 2). Secondo l\'' + AVV + ', in attesa dell\'applicativo CIVA si usa la PEC alla UOT INAIL competente con il modello INAIL.'),
  ('Devo conservare il verbale?', 'Sì, e mostrarlo agli organi di vigilanza quando lo chiedono (' + dpr(4) + ', comma 3). Un termine in anni non è fissato: tenete almeno gli ultimi due verbali.'),
  ('Cosa succede se la verifica ha esito negativo?', 'Fate sistemare l\'impianto e chiedete una verifica straordinaria, che è prevista "comunque" in caso di esito negativo (' + dpr(7) + ', comma 2, lettera a).'),
  ('Quando serve una verifica straordinaria?', 'Dopo un esito negativo della verifica periodica, dopo una modifica sostanziale dell\'impianto o su richiesta del datore di lavoro (' + dpr(7) + ', comma 2).'),
  ('Basta la verifica del D.P.R. 462?', 'No. L\'' + d81(86) + ' chiede anche controlli periodici degli impianti elettrici e di protezione dai fulmini secondo le norme di buona tecnica, con l\'esito a verbale, "ferme restando" le verifiche del D.P.R. 462.'),
  ('Vale anche per i cantieri?', 'Sì, con verifica ogni due anni (' + dpr(4) + ', comma 1). Anche per la fornitura provvisoria di cantiere l\'installatore rilascia la dichiarazione di conformità (' + dm(10) + ', comma 2).'),
  ('Ho pochi lavoratori: devo farla lo stesso?', 'Sì. Il D.P.R. 462 non prevede soglie: conta avere l\'impianto in un luogo di lavoro (' + dpr(1) + '). Per chi lavora da solo senza lavoratori i testi letti non danno una risposta chiara.'),
  ('Ho un impianto vecchio senza dichiarazione di conformità: cosa faccio?', 'Per gli impianti eseguiti prima del D.M. 37/2008 la sostituisce una dichiarazione di rispondenza, resa da un professionista con almeno cinque anni di esercizio nel settore o, nei casi minori, dal responsabile tecnico di un\'impresa abilitata da almeno cinque anni (' + dm(7) + ', comma 6).'),
  ('Chi può installare o modificare l\'impianto elettrico?', 'Solo imprese abilitate ai sensi dell\'art. 3 del D.M. 37/2008 (' + dm(8) + ', comma 1). I patti con imprese non abilitate sono nulli (' + dm(15) + ', comma 7).'),
  ('Serve il progetto?', 'Per installazione, trasformazione e ampliamento sì. Lo firma un professionista iscritto all\'albo nei casi dell\'art. 5, comma 2, per esempio per attività produttive e commerciali oltre 6 kW o 200 mq; altrimenti può farlo il responsabile tecnico dell\'impresa (' + dm(5) + ').'),
  ('Cosa rischio se non faccio i controlli?', 'Il D.P.R. 462 non ha sanzioni proprie. Per i controlli e il verbale dell\'art. 86 il datore di lavoro e il dirigente rischiano da 500 a 1.800 euro (' + d81(87) + ', comma 4, lettera d; ' + RIVAL_SHORT + '). Il capitolo sulle sanzioni elenca anche le pene per il rischio elettrico.'),
  ('Posso tenere i documenti in digitale?', 'Per i verbali dei controlli dell\'art. 86 sì, alle condizioni dell\'' + d81(53) + ' (accessi abilitati, tracciabilità, almeno due supporti). Per il verbale del D.P.R. 462 i testi non fissano una forma.'),
  ('L\'edificio è in affitto: chi deve fare la verifica?', 'Il D.P.R. 462 mette l\'obbligo sul datore di lavoro (' + dpr(4) + '). Il D.M. 37/2008 chiede al proprietario dell\'impianto di conservarne la sicurezza (' + dm(8) + ', comma 2). Chi paga lo stabilisce il contratto di locazione.'),
  ('Posso fare il giro di controllo su WhatsApp o Telegram?', 'Sì. Con Quickler rispondete alle domande della lista su WhatsApp o Telegram, con voce, testo o foto, e ricevete il resoconto nel vostro formato in PDF o Word. Non sostituisce la verifica dell\'organismo né la dichiarazione dell\'installatore.'),
  ('Quanto costa Quickler?', PRICE),
 ])

# problem/solve (17 Dec 2026): Philip 11:52 and 12:10, every guide explains how Quickler solves the issue.
GUIDE['problem'] = {"eyebrow": "Il problema", "heading": "Dichiarazione, verbali e scadenza delle verifiche, a portata di mano", "html": "<p>La verifica periodica è di regola ogni cinque anni, ogni due per cantieri, locali a uso medico, ambienti a maggior rischio in caso di incendio e luoghi con pericolo di esplosione, e la fanno ASL, ARPA o un organismo abilitato. Il verbale va «esibito a richiesta degli organi di vigilanza» (art. 4, comma 3). La verifica la fa l'organismo, ma tutto il resto tocca a voi: sapere dove sono la dichiarazione e i verbali, ricordarsi la scadenza, annotare le modifiche.</p>"}
GUIDE['solve'] = {"eyebrow": "Come lo risolve Quickler", "heading": "Un Registro per impianto: verbali, scadenze e controlli dell'art. 86", "html": "<ol><li><strong>Preparate il Check una volta sola.</strong> Costruitelo dai vostri verbali. Domande: impianto e ubicazione, dichiarazione di conformità presente, data dell'ultima verifica periodica e organismo, periodicità, controlli dell'art. 86 con esito, modifiche all'impianto.</li><li><strong>Inviatelo alla persona giusta.</strong> Inviatelo ora a chi segue gli impianti, oppure ripetetelo nei giorni che scegliete, per esempio ogni sei mesi per il giro tra una verifica e l'altra. Chi non ha risposto viene sollecitato su WhatsApp, e i vostri responsabili ricevono un'e-mail quando parte il sollecito.</li><li><strong>La persona sul posto risponde su WhatsApp o Telegram.</strong> Manda la foto del verbale e della dichiarazione e dice a voce le date. Dopo ogni messaggio Quickler mostra ciò che non ha ancora detto. Nulla viene archiviato finché non dice «Fatto».</li><li><strong>Il Registro conserva le risposte.</strong> La data dell'ultima verifica sta con la foto del verbale, chi l'ha inviata e quando. Le modifiche e l'esito dei controlli dell'art. 86 sono risposte separate, e un «No» può andare nell'Elenco da fare secondo la vostra regola.</li><li><strong>Consegnatelo.</strong> Condividete il Link, che si apre senza accesso, oppure scaricate il Registro in PDF o Word da tenere con i verbali.</li></ol><p>Ciò che fa risparmiare è la stesura. Un cliente ha misurato la propria dopo una visita in cantiere: da 1 a 2 ore alla scrivania a 12-22 minuti per controllare e inviare. Quickler registra ciò che il vostro team gli dice. Non è un organismo di verifica, non sostituisce la verifica periodica né la dichiarazione dell'installatore, non invia nulla all'INAIL, alla ASL o allo sportello unico e non conta per voi le scadenze.</p>"}
