# Italian law guide: DUVRI e appalti, art. 26 D.Lgs. 81/2008 (5 Dec 2026).
# Reviewed notes: areas/website/country-notes/it-duvri-appalti-art-26.md, review log it-l1-review-duvri.md.
# Sources: D.Lgs. 81/2008 (testo vigente su Normattiva, ultimo aggiornamento dell'atto 14 Nov 2026), D.P.R. 177/2011 art. 3,
# D.L. 159/2025 art. 3 (testo convertito), status pages of D.Lgs. 163/2006 and D.Lgs. 50/2016, all read on normattiva.it on 5 Dec 2026.
from country_guides_it_common import base, d81, nrm, gl, DVR, PRICE, RIVAL, RIVAL_SHORT, ul, ol, p, a

A2 = d81(2, "art. 2")
A3 = d81(3, "art. 3")
A6 = d81(6, "art. 6, comma 8, lettera g")
A13 = d81(13, "art. 13")
A16 = d81(16, "art. 16")
A17 = d81(17, "art. 17")
A18 = d81(18, "art. 18, comma 1, lettera u")
A20 = d81(20, "art. 20, comma 3")
A21 = d81(21, "art. 21, comma 1, lettera c")
A26 = d81(26, "art. 26")
A27 = d81(27, "art. 27")
A28 = d81(28, "art. 28")
A29 = d81(29, "art. 29")
A53 = d81(53, "art. 53")
A55 = d81(55, "art. 55")
A56 = d81(56, "art. 56")
A59 = d81(59, "art. 59")
A60 = d81(60, "art. 60")
A90 = d81(90, "art. 90")
A96 = d81(96, "art. 96")
A97 = d81(97, "art. 97")
A301 = d81(301, "art. 301")
ATTO = nrm("stato:decreto.legislativo:2008-04-09;81", "D.Lgs. 81/2008, indice dell'atto con gli allegati")
DPR177 = nrm("stato:decreto.del.presidente.della.repubblica:2011-09-14;177~art3", "art. 3 D.P.R. 177/2011")
DL159 = nrm("stato:decreto.legge:2025-10-31;159~art3", "art. 3 D.L. 159/2025")
C163 = nrm("stato:decreto.legislativo:2006-04-12;163~art1", "D.Lgs. 163/2006")
C50 = nrm("stato:decreto.legislativo:2016-04-18;50~art217", "D.Lgs. 50/2016")
DVRL = gl("dvr-documento-valutazione-rischi", "DVR")
GFORM = gl("formazione-sicurezza-lavoratori-art-37")
GPS = gl("primo-soccorso-aziendale-dm-388")
GATT = gl("verifiche-attrezzature-di-lavoro-art-71")

def q(label): return "Fonti: " + label + "."

GUIDE = base("duvri-appalti-art-26",
 title="DUVRI e appalti: obblighi dell'art. 26 D.Lgs. 81/2008 | Quickler",
 desc="Quando serve il DUVRI e quando no (regola dei cinque uomini-giorno), cosa verificare sull'impresa esterna, quali informazioni darle, costi della sicurezza, tessera di riconoscimento, preposto e sanzioni. Spiegato sul testo vigente dell'art. 26 D.Lgs. 81/2008.",
 h1="DUVRI e appalti: cosa chiede l'articolo 26 del D.Lgs. 81/2008.",
 lede="Fate pulire gli uffici da una cooperativa, chiamate il manutentore della caldaia, fate rifare un pavimento del magazzino: ogni volta che un'impresa esterna o un lavoratore autonomo lavora nei vostri locali, l'art. 26 del D.Lgs. 81/2008 vi assegna obblighi precisi. Alcuni valgono sempre, anche per l'intervento di un'ora: verificare l'idoneità tecnico professionale, informare sui rischi del luogo, cooperare e coordinarsi. Altri, come il DUVRI, il documento unico di valutazione dei rischi da interferenze, scattano oltre i cinque uomini-giorno o quando ci sono rischi particolari. Qui trovate il testo comma per comma, chi deve fare cosa, come contare gli uomini-giorno, cosa scrivere nel DUVRI, i costi della sicurezza, la tessera di riconoscimento e le sanzioni, con un esempio calcolato e una checklist. Questa è una guida pratica, non una consulenza legale.",
 take=["Prima di firmare, verificate l'idoneità tecnico professionale dell'impresa o del lavoratore autonomo: certificato di iscrizione alla camera di commercio e autocertificazione dei requisiti (art. 26, comma 1, lettera a).",
  "Consegnate per iscritto informazioni dettagliate sui rischi del vostro luogo di lavoro e sulle misure di prevenzione e di emergenza, e fatevi firmare la ricevuta (comma 1, lettera b).",
  "Contate gli uomini-giorno presunti nell'arco di un anno dall'inizio dei lavori: oltre cinque, o con uno dei rischi particolari del comma 3-bis, redigete il DUVRI e allegatelo al contratto.",
  "Indicate nel contratto, voce per voce, i costi delle misure per le interferenze e teneteli fuori dal ribasso (comma 5).",
  "Controllate che il personale esterno abbia la tessera di riconoscimento con fotografia e fatevi indicare per iscritto il preposto dell'appaltatore (commi 8 e 8-bis).",
  "Il giro di controllo sugli appalti potete farlo con Quickler, su WhatsApp o Telegram."],
 panels=[
  ("Cosa chiede la legge", p(
    "L'" + A26 + " del D.Lgs. 81/2008 si applica quando il datore di lavoro affida «lavori, servizi e forniture all'impresa appaltatrice o a lavoratori autonomi all'interno della propria azienda, o di una singola unità produttiva della stessa, nonché nell'ambito dell'intero ciclo produttivo», sempre che abbia «la disponibilità giuridica dei luoghi» (comma 1). In quel caso:"),
    ul(["<strong>Comma 1, lettera a: verifica dell'idoneità tecnico professionale.</strong> Il testo rinvia a un decreto previsto dall'" + A6 + "; fino alla sua entrata in vigore la verifica si fa acquisendo 1) il certificato di iscrizione alla camera di commercio, industria e artigianato e 2) l'autocertificazione dell'impresa o del lavoratore autonomo sul possesso dei requisiti, ai sensi dell'art. 47 del D.P.R. 445/2000. Il testo vigente contiene ancora questa formula transitoria.",
      "<strong>Comma 1, lettera b: informazioni.</strong> Fornite «dettagliate informazioni sui rischi specifici esistenti nell'ambiente in cui sono destinati ad operare e sulle misure di prevenzione e di emergenza adottate in relazione alla propria attività».",
      "<strong>Comma 2: cooperazione e coordinamento.</strong> I datori di lavoro, «ivi compresi i subappaltatori», cooperano all'attuazione delle misure di prevenzione e coordinano gli interventi, «informandosi reciprocamente anche al fine di eliminare rischi dovuti alle interferenze».",
      "<strong>Comma 3: il DUVRI.</strong> Il committente promuove cooperazione e coordinamento «elaborando un unico documento di valutazione dei rischi che indichi le misure adottate per eliminare o, ove ciò non è possibile, ridurre al minimo i rischi da interferenze». Il documento «è allegato al contratto di appalto o di opera e deve essere adeguato in funzione dell'evoluzione dei lavori, servizi e forniture». Vi accedono l'RLS e gli organismi locali delle organizzazioni sindacali comparativamente più rappresentative.",
      "<strong>Comma 3, i rischi propri.</strong> «Le disposizioni del presente comma non si applicano ai rischi specifici propri dell'attività delle imprese appaltatrici o dei singoli lavoratori autonomi.» Nel DUVRI vanno i rischi che nascono dall'incontro tra le attività, non quelli del mestiere dell'appaltatore, che stanno nel suo " + DVRL + ".",
      "<strong>Comma 4: responsabilità solidale.</strong> L'imprenditore committente risponde in solido con l'appaltatore e con ciascun subappaltatore per i danni per i quali il lavoratore dell'appaltatore non risulti indennizzato dall'INAIL, salvo i danni dovuti ai rischi specifici propri dell'appaltatore. È una responsabilità civile, distinta dalle sanzioni.",
      "<strong>Comma 5: costi della sicurezza.</strong> Nei contratti di appalto, subappalto e somministrazione vanno indicati specificamente, «a pena di nullità ai sensi dell'articolo 1418 del codice civile», i costi della sicurezza; questi costi «non sono soggetti a ribasso».",
      "<strong>Commi 8 e 8-bis: tessera e preposto.</strong> Il personale dell'appaltatore o del subappaltatore porta una tessera di riconoscimento con fotografia, generalità del lavoratore e indicazione del datore di lavoro; i datori di lavoro appaltatori indicano espressamente al committente chi svolge la funzione di preposto."]),
    p("Il DUVRI è un documento distinto dal DVR della vostra azienda. Per la valutazione dei rischi propria vedete " + DVR + ".",
      q(A26 + "; " + A6))),
  ("Chi è obbligato", ul([
    "<strong>Il datore di lavoro committente.</strong> Per l'" + A2 + ", comma 1, lettera b, è il titolare del rapporto di lavoro o chi ha la responsabilità dell'organizzazione o dell'unità produttiva perché esercita i poteri decisionali e di spesa. Il decreto vale per tutti i settori, privati e pubblici (" + A3 + ", comma 1), e l'art. 26 non prevede soglie di dipendenti: un'impresa con tre lavoratori che fa pulire gli uffici è dentro come una con trecento.",
    "<strong>La condizione dei luoghi.</strong> Serve la «disponibilità giuridica dei luoghi» in cui si svolge l'appalto (comma 1). Se il lavoro si svolge in un luogo che non è nella vostra disponibilità, per esempio a casa del cliente finale dove siete voi l'esecutore, l'art. 26, comma 1, non vi qualifica come committente per quel luogo.",
    "<strong>Committente diverso dal datore di lavoro del luogo (comma 3-ter).</strong> Quando chi affida non è il datore di lavoro del luogo, chi affida redige il DUVRI con «una valutazione ricognitiva dei rischi standard» della prestazione; il soggetto presso cui si esegue il contratto, prima dell'inizio, lo integra con i rischi da interferenza dei propri luoghi, e l'integrazione, «sottoscritta per accettazione dall'esecutore», entra negli atti contrattuali.",
    "<strong>L'appaltatore e i subappaltatori.</strong> Cooperano e si coordinano (comma 2), danno la tessera ai propri lavoratori (" + A18 + "), indicano il preposto (comma 8-bis).",
    "<strong>I lavoratori.</strong> Espongono la tessera (" + A20 + "). I lavoratori autonomi se la procurano da soli (" + A21 + "); per loro la L. 136/2010, art. 5, aggiunge l'indicazione del committente, come riportato nella nota all'art. 21.",
    "<strong>Si può delegare?</strong> L'" + A17 + " rende non delegabili solo la valutazione dei rischi con il documento dell'art. 28 e la nomina dell'RSPP. Il DUVRI non è nell'elenco; l'" + A16 + " ammette la delega «ove non espressamente esclusa», con atto scritto con data certa, delegato competente, poteri e autonomia di spesa, accettazione scritta. Il datore di lavoro conserva l'obbligo di vigilare sul delegato."]),
    p(q(A26 + "; " + A2 + "; " + A3 + "; " + A16 + "; " + A17 + "; " + A18 + "; " + A20 + "; " + A21))),
  ("Quando il DUVRI non serve: il comma 3-bis", p(
    "«Ferme restando le disposizioni di cui ai commi 1 e 2», l'obbligo del DUVRI non si applica:"),
    ul(["ai servizi di natura intellettuale;",
      "alle mere forniture di materiali o attrezzature;",
      "ai lavori o servizi la cui durata non è superiore a cinque uomini-giorno."]),
    p("L'esenzione cade se il lavoro comporta rischi da incendio di livello elevato (D.M. 10 marzo 1998), attività in ambienti confinati (D.P.R. 177/2011), presenza di agenti cancerogeni, mutageni, tossici per la riproduzione o biologici, amianto, atmosfere esplosive o i rischi particolari dell'Allegato XI del decreto (" + ATTO + "). L'Allegato XI elenca, tra l'altro, seppellimento o sprofondamento oltre 1,5 m e caduta dall'alto oltre 2 m se particolarmente aggravati, lavori vicino a linee elettriche aeree in tensione, rischio di annegamento, pozzi e gallerie, esplosivi, montaggio di elementi prefabbricati pesanti.",
      "<strong>Come si contano gli uomini-giorno.</strong> Per il comma 3-bis sono «l'entità presunta dei lavori, servizi e forniture rappresentata dalla somma delle giornate di lavoro necessarie», considerata «con riferimento all'arco temporale di un anno dall'inizio dei lavori». Due persone per tre giorni fanno sei uomini-giorno: niente esenzione. Un'impresa che viene ogni settimana per un anno supera le cinque giornate quasi sempre.",
      "<strong>L'esenzione riguarda solo il DUVRI.</strong> Verifica dell'idoneità, informazioni sui rischi e coordinamento (commi 1 e 2) restano anche per l'intervento più breve.",
      q(A26 + "; " + ATTO))),
  ("Quando farlo e ogni quanto aggiornarlo", ul([
    "<strong>Prima del contratto.</strong> Il DUVRI «è allegato al contratto» (comma 3): va quindi pronto quando si firma. Un termine in giorni la legge non lo fissa.",
    "<strong>Prima dell'inizio dei lavori.</strong> Verifica dell'idoneità e informazioni servono a chi «è destinato ad operare» (comma 1): fatele prima che l'impresa entri. Nel caso del comma 3-ter, l'integrazione del documento va fatta «prima dell'inizio dell'esecuzione».",
    "<strong>Ambienti confinati.</strong> I lavoratori dell'appaltatore vanno informati dal committente prima dell'accesso, «in un tempo sufficiente e adeguato» e «comunque, non inferiore ad un giorno»; il committente individua un proprio rappresentante che vigila (" + DPR177 + ", commi 1 e 2).",
    "<strong>Aggiornamento.</strong> Il DUVRI «deve essere adeguato in funzione dell'evoluzione dei lavori, servizi e forniture» (comma 3). Un intervallo fisso non c'è. Aggiornatelo quando cambiano oggetto, durata, luoghi, orari o reparti, quando arriva un subappaltatore, quando compaiono rischi nuovi o dopo un incidente o un quasi incidente che coinvolge più imprese.",
    "<strong>Consiglio pratico, non obbligo:</strong> fissate nel DUVRI una riunione di verifica periodica e scrivete data e motivo di ogni revisione."]),
    p(q(A26 + "; " + DPR177))),
  ("Cosa scrivere nel DUVRI", p(
    "La legge non impone un modulo né un elenco di sezioni. Fissa lo scopo (le misure per eliminare o ridurre al minimo i rischi da interferenze), l'allegazione al contratto, l'aggiornamento, l'accesso di RLS e sindacati e la custodia. Il contenuto minimo del DVR dell'" + A28 + " riguarda un altro documento. Questa è una traccia ragionevole, non un obbligo di legge:"),
    ol(["<strong>Identificazione:</strong> committente, appaltatore e subappaltatori, luogo, oggetto, riferimento al contratto a cui è allegato.",
      "<strong>Durata e uomini-giorno presunti:</strong> dimostrano perché il comma 3-bis si applica o no.",
      "<strong>Attività e luoghi:</strong> chi lavora dove e quando, orari, percorsi, locali messi a disposizione.",
      "<strong>Rischi del vostro ambiente e misure di prevenzione ed emergenza</strong> (comma 1, lettera b).",
      "<strong>Interferenze:</strong> per ciascuna, quali attività si sovrappongono, il rischio che ne nasce e la misura. Esempi: pavimento bagnato e passaggio del personale; montacarichi in comune; lavori vicino a un quadro elettrico; polveri o rumore che raggiungono un altro reparto.",
      "<strong>Coordinamento:</strong> orari separati, segnaletica, divieti, permessi di lavoro, chi avvisa chi.",
      "<strong>Emergenza:</strong> vie di esodo, punto di raccolta, addetti, numeri utili.",
      "<strong>Referenti:</strong> del committente, dell'appaltatore, preposto indicato (comma 8-bis).",
      "<strong>Costi delle misure per le interferenze</strong> (comma 5), voce per voce.",
      "<strong>Personale e tessere</strong> (comma 8).",
      "<strong>Revisioni e firme:</strong> data, motivo, firme delle parti; nel caso del comma 3-ter, la firma per accettazione dell'esecutore sull'integrazione."]),
    p("Un rischio proprio dell'appaltatore che però raggiunge i vostri lavoratori o altre imprese è un rischio da interferenza, e nel DUVRI ci va.",
      q(A26 + "; " + A28))),
  ("I costi della sicurezza e il ribasso", p(
    "Il comma 5 chiede di indicare nei singoli contratti, a pena di nullità, i costi della sicurezza, e precisa che non sono soggetti a ribasso. Su richiesta vi accedono l'RLS e gli organismi sindacali locali.",
    "<strong>Attenzione alla formulazione.</strong> Il testo vigente pubblicato su Normattiva parla ancora di «costi relativi alla sicurezza del lavoro con particolare riferimento a quelli propri connessi allo specifico appalto». Una nota di aggiornamento riporta che il D.Lgs. 106/2009 ha disposto di sostituire quelle parole con «i costi delle misure adottate per eliminare o, ove ciò non sia possibile, ridurre al minimo i rischi in materia di salute e sicurezza sul lavoro derivanti dalle interferenze delle lavorazioni»; le parole citate nella nota non coincidono alla lettera con quelle stampate, e la modifica non risulta incorporata nel testo. Il nostro consiglio pratico, che non è una lettura certa: indicate voce per voce i costi delle misure per le interferenze, che rientrano in entrambe le formulazioni, e teneteli fuori dalla parte ribassabile.",
    q(A26))),
  ("Un esempio calcolato: falegnameria con 8 lavoratori", p(
    "<strong>L'esempio è inventato.</strong> Tutti i calcoli sono stati rifatti con un programma.",
    "«Rossi Serramenti S.r.l.» ha 8 lavoratori, un capannone, un ufficio e un magazzino. Nel corso dell'anno affida tre lavori:"),
    ul(["<strong>A. Pulizie di uffici e servizi a fine giornata:</strong> 2 persone, 3 volte a settimana per 52 settimane: 2 × 3 × 52 = 312 uomini-giorno. Oltre cinque: DUVRI necessario. Non esiste un'esenzione per tipo di servizio, conta la durata.",
      "<strong>B. Controllo annuale della caldaia:</strong> 2 persone per 2 giorni: 4 uomini-giorno. DUVRI non obbligatorio, purché nessuno dei rischi del comma 3-bis ricorra; scrivetelo. Se la caldaia fosse in un ambiente confinato, l'esenzione cadrebbe e servirebbe anche l'informazione del D.P.R. 177/2011. Idoneità, informazioni e coordinamento restano comunque.",
      "<strong>C. Rifacimento di un tratto di pavimento del magazzino:</strong> 2 persone per 3 giorni: 6 uomini-giorno. Oltre cinque: DUVRI necessario. Se il preventivo passasse a 4 persone per 2 giorni, sarebbero 8. Si conta sul lavoro previsto, non a lavoro finito."]),
    p("<strong>Caso A, interferenze e misure.</strong> Pavimento bagnato nei corridoi quando passa il turno serale: cartelli e nastro. Uso del quadro elettrico del locale tecnico per ricaricare le macchine: lucchetto e cartello. Porta antincendio tenuta aperta con un carrello: divieto scritto. Riunione iniziale e riunioni di verifica ogni tre mesi.",
      "<strong>Costi delle misure per le interferenze</strong> (importi inventati):"),
    ul(["<strong>Riunione iniziale di coordinamento:</strong> 3 persone × 1,5 h × 28,00 euro = 126,00 euro",
      "<strong>Riunioni trimestrali:</strong> 4 × 3 persone × 0,5 h × 28,00 euro = 168,00 euro",
      "<strong>Cartelli e nastro per le zone bagnate:</strong> 6 × 14,50 euro = 87,00 euro",
      "<strong>Transenne:</strong> 2 × 38,00 euro = 76,00 euro",
      "<strong>Coni segnaletici:</strong> 4 × 9,00 euro = 36,00 euro",
      "<strong>Lucchetto e cartello per il quadro:</strong> 1 × 22,00 euro = 22,00 euro",
      "<strong>Totale:</strong> 515,00 euro"]),
    p("Su un contratto di 24.800,00 euro, i costi per le interferenze sono 515,00 euro, il 2,08%. La parte ribassabile è 24.800,00 meno 515,00, cioè 24.285,00 euro. Con un ribasso del 10% diventa 21.856,50 euro; aggiungendo i 515,00 euro non ribassabili il prezzo è 22.371,50 euro. Le percentuali sono solo dell'esempio: la legge non ne fissa.",
      "<strong>Carte del caso A:</strong> certificato camerale e autocertificazione dell'impresa di pulizie; foglio informativo sui rischi firmato; DUVRI allegato al contratto; elenco del personale con le tessere; nome del preposto; verbali delle riunioni. Il DUVRI resta in sede, a disposizione dell'RLS.",
      "<strong>E se mancano le tessere?</strong> Tre addetti senza tessera: da 100 a 500 euro per ciascun lavoratore, cioè da 300 a 1.500 euro (" + RIVAL_SHORT + "). L'obbligo di dare la tessera è del datore di lavoro dell'impresa di pulizie (" + A18 + "), non di Rossi Serramenti; ogni addetto che non la espone rischia a sua volta da 50 a 300 euro (" + A59 + ", stessi importi base). A voi conviene controllare all'ingresso.",
      q(A26 + "; " + A18 + "; " + A55 + "; " + A59 + "; " + DPR177))),
  ("Chi scrive il DUVRI e quali competenze servono", ul([
    "<strong>Il datore di lavoro committente</strong> elabora il documento (comma 3). L'art. 26 non chiede titoli o abilitazioni a chi materialmente lo scrive. Se vi aiutano l'RSPP o un consulente, l'obbligo resta vostro, salvo una delega valida ai sensi dell'" + A16 + ".",
    "<strong>L'incaricato al posto del DUVRI.</strong> Solo nei «settori di attività a basso rischio di infortuni e malattie professionali» dell'" + A29 + ", comma 6-ter, il committente può individuare un proprio incaricato con «formazione, esperienza e competenza professionali, adeguate e specifiche», aggiornamento periodico e conoscenza diretta dell'ambiente di lavoro, che sovrintenda a cooperazione e coordinamento; nomina e sostituzione vanno indicate subito nel contratto. I settori sono individuati da un decreto ministeriale che non abbiamo letto: senza conoscerne l'elenco non conviene contare su questa strada.",
    "<strong>Firme e data.</strong> L'art. 26 non prescrive firme o data certa per il DUVRI (la data certa è chiesta per il DVR dall'" + A28 + ", comma 2). La prova più semplice che il documento c'era prima dell'inizio è il contratto firmato con il DUVRI allegato.",
    "<strong>Il preposto dell'appaltatore</strong> è chi «sovrintende alla attività lavorativa e garantisce l'attuazione delle direttive ricevute» (" + A2 + ", comma 1, lettera e). Sapere chi è vi serve per il coordinamento."]),
    p(q(A26 + "; " + A16 + "; " + A29 + "; " + A28 + "; " + A2))),
  ("Piccole imprese", ul([
    "<strong>Nessuna soglia.</strong> L'art. 26 vale per qualsiasi datore di lavoro che affida lavori nei propri luoghi, anche con un solo dipendente. Le procedure standardizzate dell'" + A29 + ", commi 5 e 6, riguardano il DVR, non il DUVRI.",
    "<strong>Un documento breve va bene.</strong> La lunghezza non è un requisito: una o due pagine con le interferenze reali, le misure e i costi bastano come struttura.",
    "<strong>Interventi brevi.</strong> Se rientrate nel comma 3-bis, il DUVRI non serve, ma idoneità, informazioni e coordinamento sì: un foglio unico firmato con certificato camerale, autocertificazione, rischi del luogo e calcolo degli uomini-giorno copre tutto.",
    "<strong>Fornitori ricorrenti.</strong> Sommate le giornate di un anno dall'inizio: chi passa poco ma spesso supera facilmente le cinque."]),
    p(q(A26 + "; " + A29))),
  ("Chi controlla e cosa conviene avere pronto", p(
    "La vigilanza spetta all'azienda sanitaria locale competente per territorio, all'Ispettorato nazionale del lavoro e, per quanto di specifica competenza, ai Vigili del fuoco (" + A13 + ", comma 1)."),
    p("Una lista ufficiale di cosa chiedono sugli appalti non l'abbiamo trovata. Questo è quello che i commi dell'art. 26 rendono verificabile:"),
    ol(["il contratto con il DUVRI allegato, datato e firmato, oppure il calcolo scritto degli uomini-giorno e dei rischi che giustifica l'esenzione del comma 3-bis;",
      "certificato camerale e autocertificazione dell'idoneità (comma 1, lettera a);",
      "la prova delle informazioni date sui rischi (comma 1, lettera b);",
      "i costi delle misure per le interferenze indicati nel contratto e non ribassati (comma 5);",
      "le tessere del personale presente (comma 8) e il nome del preposto (comma 8-bis);",
      "il DUVRI custodito presso l'unità produttiva (" + A29 + ", comma 4);",
      "l'accesso dato all'RLS, se lo ha chiesto (commi 3 e 5)."]),
    p(q(A13 + "; " + A26 + "; " + A29))),
  ("Dove tenerlo e per quanto", ul([
    "<strong>Dove.</strong> Il DUVRI va custodito «presso l'unità produttiva alla quale si riferisce la valutazione dei rischi» (" + A29 + ", comma 4).",
    "<strong>In digitale.</strong> L'" + A53 + " consente sistemi informatici per «qualunque tipo di documentazione prevista» dal decreto, con garanzie precise: accesso solo a chi è abilitato, validazione riconducibile a chi l'ha fatta, modifiche solo aggiuntive, possibilità di stampa, dati su almeno due supporti distinti e una procedura scritta.",
    "<strong>Per quanto.</strong> Un termine in anni non l'abbiamo trovato negli articoli letti. Consiglio pratico: tenete DUVRI, revisioni e documenti dell'idoneità per tutta la durata del contratto e oltre, finché possono servire come prova, anche per la responsabilità solidale del comma 4.",
    "<strong>Le revisioni.</strong> Conservatele tutte: senza traccia delle versioni non si dimostra quando e perché il documento è stato aggiornato."]),
    p(q(A29 + "; " + A53 + "; " + A26))),
  ("Sanzioni", p(
    "Le sanzioni per il datore di lavoro e il dirigente sono nell'" + A55 + ", comma 5. Nel testo vigente, collegate all'art. 26:"),
    ul(["<strong>Informazioni sui rischi non date</strong> (art. 26, comma 1, lettera b): arresto da due a quattro mesi o ammenda da 750 a 4.000 euro (art. 55, comma 5, lettera a).",
      "<strong>Idoneità tecnico professionale non verificata</strong> (comma 1, lettera a): arresto da due a quattro mesi o ammenda da 1.000 a 4.800 euro (lettera b).",
      "<strong>Niente cooperazione e coordinamento, niente DUVRI, preposto non indicato</strong> (commi 2, 3 primo periodo e 8-bis): arresto da due a quattro mesi o ammenda da 1.500 a 6.000 euro (lettera d).",
      "<strong>DUVRI non custodito presso l'unità produttiva</strong> (" + A29 + ", comma 4): sanzione amministrativa pecuniaria da 2.000 a 6.600 euro (lettera f).",
      "<strong>Tessera di riconoscimento mancante</strong> (comma 8): sanzione amministrativa pecuniaria da 100 a 500 euro per ciascun lavoratore (lettera i).",
      "<strong>Lavoratore che non espone la tessera:</strong> da 50 a 300 euro (" + A59 + ", comma 1, lettera b). <strong>Lavoratore autonomo senza tessera:</strong> da 50 a 300 euro per ciascun soggetto (" + A60 + ")."]),
    p(RIVAL,
      "<strong>Cosa non è nell'elenco.</strong> L'art. 55 richiama solo il primo periodo del comma 3: allegazione al contratto, aggiornamento e accesso dell'RLS non hanno una riga propria. Il comma 5 dell'art. 26 non ha una sanzione dell'art. 55, ma la conseguenza è pesante: la nullità del contratto (art. 1418 del codice civile). La responsabilità solidale del comma 4 è un obbligo di risarcire, non una pena. Il raddoppio e la triplicazione del comma 6-bis dell'art. 55 riguardano solo l'art. 18, comma 1, lettera g, e l'art. 37, non l'art. 26. Per il preposto, l'" + A56 + " non richiama l'art. 26.",
      "<strong>Arresto e ammenda</strong> sono pene per contravvenzioni: l'" + A301 + " rinvia alla procedura di prescrizione ed estinzione del D.Lgs. 758/1994.",
      q(A55 + "; " + A29 + "; " + A59 + "; " + A60 + "; " + A56 + "; " + A301 + "; " + d81(306, "art. 306")))),
  ("Errori frequenti", ol([
    "Credere che mere forniture e interventi brevi esonerino da tutto: il comma 3-bis esonera solo dal DUVRI, idoneità, informazioni e coordinamento restano.",
    "Contare i giorni a lavoro finito invece degli uomini-giorno presunti su un anno dall'inizio.",
    "Dimenticare i rischi che fanno cadere l'esenzione: incendio elevato, ambienti confinati, cancerogeni e simili, amianto, atmosfere esplosive, Allegato XI.",
    "Riempire il DUVRI con i rischi propri dell'appaltatore e dimenticare le vere interferenze.",
    "Copiare il DUVRI di un altro sito senza adattarlo ai vostri luoghi.",
    "Non allegarlo al contratto, o non aggiornarlo quando cambiano lavori, durata o subappaltatori.",
    "Lasciare i costi della sicurezza dentro l'importo ribassabile, o indicarli come una percentuale senza voci.",
    "Accontentarsi del certificato camerale senza l'autocertificazione dei requisiti.",
    "Personale esterno senza tessera, o tessere senza fotografia o senza il datore di lavoro.",
    "Non farsi indicare il preposto dall'appaltatore.",
    "Pensare che dell'infortunio del dipendente dell'appaltatore risponda solo l'appaltatore: il comma 4 prevede la responsabilità solidale del committente.",
    "Usare il DUVRI in cantiere al posto di PSC e POS: nel singolo cantiere l'accettazione del PSC e la redazione del POS valgono come adempimento dell'art. 26, commi 1 lettera b, 2, 3 e 5 (" + A96 + ", comma 2).",
    "Tenere il DUVRI solo in sede centrale invece che presso l'unità produttiva a cui si riferisce."]),
    p(q(A26 + "; " + A29 + "; " + A96))),
  ("La checklist per il giro sugli appalti", p("Una domanda per riga. Nelle domande sì o no, sì è la risposta buona; usate N/A quando la domanda non vi riguarda."),
    p("<strong>L'affidamento</strong>"),
    ol(["Quale appalto o prestazione si controlla, con quale impresa o lavoratore autonomo, in quale luogo?",
      "Avete la disponibilità giuridica dei luoghi?",
      "Quanti uomini-giorno presunti nell'arco di un anno dall'inizio?",
      "Ricorre uno dei rischi del comma 3-bis (incendio elevato, ambiente confinato, cancerogeni, mutageni, tossici per la riproduzione o biologici, amianto, atmosfere esplosive, Allegato XI)?"], 1),
    p("<strong>Idoneità e informazioni</strong>"),
    ol(["Il certificato camerale è agli atti, con oggetto inerente al lavoro?",
      "L'autocertificazione dei requisiti è agli atti?",
      "Le informazioni sui rischi del luogo e sulle emergenze sono state consegnate e firmate?"], 5),
    p("<strong>DUVRI e contratto</strong>"),
    ol(["Il DUVRI c'è ed è allegato al contratto?",
      "Per ogni interferenza indica una misura?",
      "È stato aggiornato dopo l'ultimo cambiamento di lavori, luoghi o durata?",
      "I costi delle misure per le interferenze sono nel contratto, voce per voce, fuori dal ribasso?",
      "Il DUVRI è custodito presso questa unità produttiva?",
      "Si è tenuta la riunione di coordinamento? Data e presenti."], 8),
    p("<strong>Sul posto</strong>"),
    ol(["Tutto il personale esterno presente ha la tessera con foto, generalità e datore di lavoro? Quante persone, quante tessere?",
      "L'appaltatore ha indicato il preposto per iscritto?",
      "Le misure del DUVRI sono applicate (segnaletica, orari, divieti)?",
      "Foto della zona di lavoro e della segnaletica",
      "Per ambienti confinati: informazione data prima dell'accesso, per almeno un giorno, e rappresentante del committente presente?",
      "Cosa c'è da sistemare, chi lo fa ed entro quando?"], 14),
    p(q(A26 + "; " + A29 + "; " + DPR177))),
  ("Norme collegate", ul([
    "<strong>DVR</strong> (" + A17 + ", " + A28 + ", " + A29 + "): la valutazione dei rischi della vostra azienda, documento distinto dal DUVRI ma custodito con lui. Vedete " + DVR + ".",
    "<strong>Cantieri temporanei o mobili:</strong> il committente o il responsabile dei lavori verifica l'idoneità con l'Allegato XVII (" + A90 + ", comma 9); sotto i 200 uomini-giorno e senza rischi dell'Allegato XI bastano certificato camerale, DURC e autocertificazione. L'impresa affidataria ha gli obblighi dell'art. 26, fatto salvo l'art. 96, comma 2 (" + A97 + ", comma 2). Dal 1° ottobre 2024 in cantiere serve la patente a crediti (" + A27 + ", comma 1).",
    "<strong>Badge di cantiere:</strong> l'" + DL159 + " (testo convertito) obbliga le imprese che operano nei cantieri edili in appalto e subappalto, e in altri ambiti a rischio più elevato da individuare con decreto del Ministro del lavoro, a dare ai dipendenti la tessera dell'art. 18 e dell'art. 26 «dotata di un codice univoco anticontraffazione», anche in formato digitale, con modalità fissate da un decreto. La sanzione per ciascun lavoratore dell'art. 55, comma 5, lettera i, si applica anche a quegli ulteriori ambiti. Non abbiamo potuto confermare se i decreti attuativi siano già stati adottati.",
    "<strong>Ambienti confinati:</strong> " + DPR177 + ", informazione prima dell'accesso per almeno un giorno e rappresentante del committente.",
    "<strong>Appalti pubblici:</strong> l'art. 26 rinvia ancora al " + C163 + ", che Normattiva riporta come abrogato dal " + C50 + ", a sua volta abrogato dal D.Lgs. 36/2023. Come si coordinino oggi non l'abbiamo verificato: seguite le indicazioni della stazione appaltante.",
    "<strong>Formazione e primo soccorso:</strong> anche il personale delle imprese esterne deve conoscere le vostre procedure di emergenza; per la formazione dei vostri lavoratori vedete " + GFORM + ", per gli addetti al primo soccorso " + GPS + ". Se l'appaltatore usa vostre attrezzature, vedete " + GATT + "."]),
    p(q(A90 + "; " + A97 + "; " + A27 + "; " + DL159 + "; " + DPR177 + "; " + C163 + "; " + C50))),
  ("Fare il giro dal telefono con Quickler", p(
    "La parte noiosa degli appalti non è la legge, è inseguire le carte: certificati, tessere, firme, verbali delle riunioni. Con Quickler fate il giro e rispondete alle domande della checklist su WhatsApp o Telegram, con messaggi vocali, testo o foto delle tessere e della segnaletica. Quickler mette ogni risposta al suo posto, nel vostro formato, e ricevete il rapporto in PDF o Word.",
    "Quello che non dite, Quickler non lo inventa. Chi fa il giro non installa nessuna app nuova. Ogni modifica fatta al rapporto compare nei file scaricati.",
    "Quickler non scrive il DUVRI al posto vostro e non sostituisce il contratto.",
    PRICE)),
  ("Cosa Quickler non fa", p(
    "Quickler non valuta i rischi da interferenza, non verifica l'idoneità delle imprese, non calcola i costi della sicurezza e non firma niente. Le decisioni e la responsabilità restano del datore di lavoro committente. Quickler vi evita di riscrivere quello che avete già detto e fotografato durante il giro.")),
 ],
 faq=[
  ("Che cos'è il DUVRI?", "È il documento unico di valutazione dei rischi da interferenze: il committente lo elabora per indicare le misure che eliminano o, se non è possibile, riducono al minimo i rischi che nascono quando più attività si incontrano nello stesso luogo (art. 26, comma 3, D.Lgs. 81/2008)."),
  ("Chi deve redigere il DUVRI?", "Il datore di lavoro committente (art. 26, comma 3). Se chi affida non è il datore di lavoro del luogo, chi affida redige una valutazione ricognitiva dei rischi standard e chi ospita la integra prima dell'inizio, con la firma per accettazione dell'esecutore (comma 3-ter)."),
  ("Serve il DUVRI anche se ho un solo dipendente?", "Sì, se superate i cinque uomini-giorno o ricorre uno dei rischi del comma 3-bis: l'art. 26 non prevede soglie di dipendenti. Idoneità, informazioni e coordinamento valgono comunque (art. 26, commi 1 e 2)."),
  ("Quando non serve il DUVRI?", "Per servizi di natura intellettuale, mere forniture di materiali o attrezzature e lavori o servizi fino a cinque uomini-giorno, purché non ci siano rischi da incendio elevato, ambienti confinati, agenti cancerogeni, mutageni, tossici per la riproduzione o biologici, amianto, atmosfere esplosive o rischi dell'Allegato XI (art. 26, comma 3-bis)."),
  ("Come si contano i cinque uomini-giorno?", "Si sommano le giornate di lavoro previste, considerando un anno dall'inizio dei lavori (art. 26, comma 3-bis). Due persone per tre giorni fanno sei uomini-giorno: il DUVRI serve."),
  ("Se il DUVRI non serve, non devo fare niente?", "No. L'esenzione riguarda solo il DUVRI: dovete comunque verificare l'idoneità tecnico professionale, dare informazioni dettagliate sui rischi del luogo e coordinarvi (art. 26, commi 1, 2 e 3-bis)."),
  ("Cosa devo chiedere all'impresa esterna?", "Il certificato di iscrizione alla camera di commercio e l'autocertificazione del possesso dei requisiti di idoneità tecnico professionale ai sensi dell'art. 47 del D.P.R. 445/2000 (art. 26, comma 1, lettera a). In cantiere valgono invece l'Allegato XVII e l'art. 90, comma 9."),
  ("Il DUVRI va allegato al contratto?", "Sì: «è allegato al contratto di appalto o di opera» e va adeguato all'evoluzione dei lavori (art. 26, comma 3)."),
  ("Nel DUVRI vanno anche i rischi dell'appaltatore?", "No, i rischi specifici propri dell'attività dell'appaltatore sono esclusi (art. 26, comma 3) e stanno nel suo DVR. Ci va invece un suo rischio che raggiunge i vostri lavoratori o altre imprese, perché è un'interferenza."),
  ("Ogni quanto va aggiornato il DUVRI?", "Non c'è un intervallo fisso: va adeguato quando cambiano lavori, servizi o forniture (art. 26, comma 3), per esempio con un nuovo subappaltatore, nuovi orari o nuovi rischi."),
  ("Chi può vedere il DUVRI?", "Il rappresentante dei lavoratori per la sicurezza e gli organismi locali delle organizzazioni sindacali comparativamente più rappresentative (art. 26, comma 3). Va custodito presso l'unità produttiva a cui si riferisce (art. 29, comma 4)."),
  ("I costi della sicurezza vanno scritti nel contratto?", "Sì, a pena di nullità del contratto, e non sono soggetti a ribasso (art. 26, comma 5). Indicateli voce per voce, a partire dalle misure per le interferenze."),
  ("Il personale dell'appaltatore deve avere un cartellino?", "Sì, una tessera di riconoscimento con fotografia, generalità del lavoratore e indicazione del datore di lavoro (art. 26, comma 8; art. 18, comma 1, lettera u). I lavoratori la devono esporre (art. 20, comma 3). Nei cantieri edili il D.L. 159/2025 aggiunge un codice univoco anticontraffazione, con modalità da fissare con decreto."),
  ("Che sanzione c'è per la tessera mancante?", "Per il datore di lavoro e il dirigente da 100 a 500 euro per ciascun lavoratore (art. 55, comma 5, lettera i); per il lavoratore che non la espone da 50 a 300 euro (art. 59), e lo stesso per il lavoratore autonomo (art. 60). Sono " + RIVAL_SHORT + "."),
  ("Che sanzioni rischio senza DUVRI?", "Per il datore di lavoro e il dirigente, arresto da due a quattro mesi o ammenda da 1.500 a 6.000 euro, la stessa riga che copre coordinamento e preposto (art. 55, comma 5, lettera d). Sono " + RIVAL_SHORT + "."),
  ("Rispondo io se si fa male il dipendente dell'appaltatore?", "In solido con l'appaltatore e i subappaltatori, per i danni non indennizzati dall'INAIL, salvo quelli dovuti ai rischi specifici propri dell'appaltatore (art. 26, comma 4)."),
  ("Posso nominare un incaricato invece di scrivere il DUVRI?", "Solo nei settori a basso rischio individuati con il decreto dell'art. 29, comma 6-ter, e con un incaricato competente indicato nel contratto (art. 26, comma 3). Senza conoscere l'elenco dei settori non conviene contarci."),
  ("Il DVR della mia azienda sostituisce il DUVRI?", "No. Il DVR riguarda i rischi della vostra azienda (artt. 17, 28 e 29), il DUVRI le interferenze con le imprese esterne (art. 26, comma 3). Sono documenti distinti, custoditi entrambi presso l'unità produttiva."),
  ("Posso tenere il DUVRI in formato digitale?", "Sì, l'art. 53 consente sistemi informatici per qualunque documento previsto dal decreto, con garanzie su accessi, validazione, modifiche, stampa e copie su due supporti."),
  ("Il DUVRI vale anche nei cantieri?", "Nei cantieri temporanei o mobili valgono le regole del Titolo IV: nel singolo cantiere l'accettazione del PSC e la redazione del POS valgono come adempimento dell'art. 26, commi 1 lettera b, 2, 3 e 5 (art. 96, comma 2)."),
  ("Si può fare il giro sugli appalti da WhatsApp o Telegram?", "Con Quickler rispondete alle domande della checklist su WhatsApp o Telegram, con vocali, testo e foto, e ricevete il rapporto in PDF o Word nel vostro formato. Il DUVRI, il contratto e le decisioni restano del committente."),
  ("Quanto costa Quickler?", PRICE),
 ])

# problem/solve (17 Dec 2026): Philip 11:52 and 12:10, every guide explains how Quickler solves the issue.
GUIDE['problem'] = {"eyebrow": "Il problema", "heading": "Le carte degli appalti prima che l'impresa entri", "html": "<p>Prima di affidare i lavori il committente verifica l'idoneità tecnico professionale e consegna per iscritto le informazioni sui rischi; il DUVRI, dove serve, «è allegato al contratto» (comma 3). La legge non impone un modulo. La parte noiosa degli appalti non è la legge, è inseguire le carte: certificati, tessere, firme, verbali delle riunioni.</p>"}
GUIDE['solve'] = {"eyebrow": "Come lo risolve Quickler", "heading": "Una checklist per il giro sugli appalti, con foto delle tessere", "html": "<ol><li><strong>Preparate il Check una volta sola.</strong> Costruitelo dalla vostra checklist sugli appalti. Domande: impresa o lavoratore autonomo e luogo, uomini-giorno presunti, informazioni sui rischi consegnate con ricevuta firmata, tessera di riconoscimento con fotografia, preposto indicato per iscritto.</li><li><strong>Inviatelo alla persona giusta.</strong> Inviatelo ora a chi segue l'appalto, oppure ripetetelo nei giorni che scegliete, per esempio ogni settimana finché i lavori durano. Chi non ha risposto viene sollecitato su WhatsApp, e i vostri responsabili ricevono un'e-mail quando parte il sollecito.</li><li><strong>La persona sul posto risponde su WhatsApp o Telegram.</strong> Fa il giro e risponde con messaggi vocali, testo o foto delle tessere e della segnaletica. Dopo ogni messaggio Quickler mostra ciò che non ha ancora detto. Nulla viene archiviato finché non dice «Fatto».</li><li><strong>Il Registro conserva le risposte.</strong> Ogni appalto ha il suo Registro con le risposte, le foto, chi le ha date e quando. Un «No» può andare nell'Elenco da fare secondo la vostra regola.</li><li><strong>Consegnatelo.</strong> Condividete il Link, che si apre senza accesso, oppure scaricate il Registro in PDF o Word da allegare alle vostre carte.</li></ol><p>Ciò che fa risparmiare è la stesura. Un cliente ha misurato la propria dopo una visita in cantiere: da 1 a 2 ore alla scrivania a 12-22 minuti per controllare e inviare. Quickler registra ciò che il vostro team gli dice. Non valuta i rischi da interferenza, non verifica l'idoneità delle imprese, non calcola i costi della sicurezza e non firma niente.</p>"}
