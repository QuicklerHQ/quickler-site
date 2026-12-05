# Italian law guide: abilitazione degli operatori di carrelli elevatori e di altre attrezzature (D.Lgs. 81/2008, art. 73, comma 5;
# Accordo Stato-Regioni del 17 aprile 2025), 5 Dec 2026.
# Reviewed note: areas/website/country-notes/it-abilitazione-operatori-carrelli-elevatori-accordo-stato-regioni.md,
# review log: areas/website/country-notes/it-l3-review-carrelli.md.
# Sources (read by the gate 5 Dec 2026): Normattiva vigente D.Lgs. 81/2008 artt. 20, 21, 37, 41, 55, 59, 60, 69, 71, 72, 73, 87, 301, 306;
# D.Lgs. 758/1994 artt. 20 and 21; L. 977/1967 artt. 1, 6, 7; Accordo 17 aprile 2025 (Rep. atti n. 59/CSR) in the statoregioni.it PDF
# (allegato A, own page numbers "pag. N"), atto di approvazione in G.U. n. 119 of 24 May 2025; Accordo 22 febbraio 2012 (G.U. n. 60 of
# 12 Mar 2012); D.Lgs. 345/1999 art. 15 and D.Lgs. 262/2000 art. 3 (Allegato I of L. 977/1967); INL notes 724 and 1201 of 2023.
# Sanction amounts: art. 87 c.2 lett. c, c.4 lett. b, c.7 and artt. 59 and 60 go through riv() (RIVAL once in the sanctions panel,
# RIVAL_SHORT elsewhere). The quarter of the maximum (art. 21 D.Lgs. 758/1994) is computed from riv(6400). Art. 55 c.6-bis: words only.
# The "Non confermato" list of the note stays out of the body as fact.
from decimal import Decimal as _D
from country_guides_texts import p as _p
from country_guides_it_common import base, d81, nrm, gl, il, DVR, PRICE, RIVAL, RIVAL_SHORT, INL724, INL1201, riv, eur, table, ul, ol, a

ACC_URL = 'https://www.statoregioni.it/media/owuphvgy/p-9-csr-atto-rep-n-59-17apr2025.pdf'
ACC = a(ACC_URL, 'Accordo Stato-Regioni del 17 aprile 2025')
ACC_S = a(ACC_URL, 'Accordo 2025')
GU25 = a('https://www.gazzettaufficiale.it/atto/serie_generale/caricaDettaglioAtto/originario?atto.dataPubblicazioneGazzetta=2025-05-24&atto.codiceRedazionale=25A03080', 'atto di approvazione nella Gazzetta Ufficiale n. 119 del 24 maggio 2025')
GU12 = a('https://www.gazzettaufficiale.it/atto/serie_generale/caricaDettaglioAtto/originario?atto.dataPubblicazioneGazzetta=2012-03-12&atto.codiceRedazionale=12A02668', 'Accordo del 22 febbraio 2012')
GU345 = a('https://www.gazzettaufficiale.it/atto/serie_generale/caricaDettaglioAtto/originario?atto.dataPubblicazioneGazzetta=1999-10-08&atto.codiceRedazionale=099G0419', 'D.Lgs. 345/1999, art. 15')
GU262 = a('https://www.gazzettaufficiale.it/atto/serie_generale/caricaDettaglioAtto/originario?atto.dataPubblicazioneGazzetta=2000-09-25&atto.codiceRedazionale=000G0314', 'D.Lgs. 262/2000, art. 3')
L977 = lambda n: nrm('stato:legge:1967-10-17;977~art' + str(n), f'art. {n} L. 977/1967')
D758 = lambda n: nrm(f'stato:decreto.legislativo:1994-12-19;758~art{n}', f'art. {n} D.Lgs. 758/1994')
GATT = gl('verifiche-attrezzature-di-lavoro-art-71', 'la nostra guida ai controlli delle attrezzature di lavoro (art. 71)')
GFOR = gl('formazione-sicurezza-lavoratori-art-37', 'la nostra guida alla formazione dei lavoratori (art. 37)')
GDPI = gl('dpi-dispositivi-protezione-individuale-art-74-79', 'la nostra guida ai DPI')
GDUV = gl('duvri-appalti-art-26', 'la nostra guida a DUVRI e appalti')
GSAN = gl('sorveglianza-sanitaria-medico-competente-art-41', 'la nostra guida alla sorveglianza sanitaria')

INL_NOTES = INL724 + ' e ' + INL1201
def fk(label): return 'Fonti: ' + label + '.'
def f(label): return ''  # panels with inline links carry no separate source line (word budget)
def p(*ps): return _p(*[x for x in ps if x])
def rv(lo, hi): return f'oggi da {eur(riv(lo))} a {eur(riv(hi))} euro'
def base_(lo, hi): return f'da {eur(lo)} a {eur(hi)} euro'
QUARTO = eur((riv(6400) / 4).quantize(_D('0.01')))

GUIDE = base('abilitazione-operatori-carrelli-elevatori-accordo-stato-regioni',
 title='Patentino carrello elevatore: corso e rinnovo (Accordo 2025) | Quickler',
 desc='Chi guida un carrello elevatore, una PLE o una gru deve essere abilitato: ore dei corsi, rinnovo ogni 5 anni, noleggio, titolare che guida e sanzioni.',
 h1='Patentino del carrello elevatore: chi deve averlo, quante ore dura il corso, ogni quanto si rinnova.',
 lede='Chi guida un carrello elevatore semovente con conducente a bordo, una piattaforma di lavoro elevabile, una gru, un escavatore e le altre attrezzature dell\'elenco deve avere una "specifica abilitazione". Si ottiene con un corso teorico e pratico e con le verifiche finali; per i carrelli industriali sono 12 ore, e ogni cinque anni serve un aggiornamento di almeno 4 ore di pratica, in presenza. Questa guida riporta, con l\'articolo e la pagina accanto a ogni affermazione, che cosa dicono l\'art. 73 del D.Lgs. 81/2008 e l\'Accordo Stato-Regioni del 17 aprile 2025. Dove i testi non rispondono, lo scriviamo e non inventiamo.',
 take=['Fate l\'elenco dei carrelli e delle altre attrezzature dell\'elenco ufficiale che avete, con il tipo di ciascuna, e quello di chi le usa: lavoratori, titolare, collaboratori.',
  'Per ogni persona chiedete l\'attestato di abilitazione per quel tipo di attrezzatura e segnate la data di fine corso.',
  'Prima di iscrivere qualcuno a un corso chiedete al soggetto formatore di che tipo è, il progetto formativo con le ore dei moduli e che parte pratica e che carrello userete.',
  'Segnate in agenda l\'aggiornamento quinquennale di 4 ore di pratica, con un promemoria alcuni mesi prima: finché non è fatto, il carrello non va guidato.',
  'Fate l\'addestramento sul vostro carrello, con una persona esperta e sul luogo di lavoro, e scrivetelo nel registro dell\'addestramento.',
  'Se noleggiate un carrello senza operatore, preparate la dichiarazione sulla formazione dei guidatori e tenete a portata di mano gli attestati.',
  'Il controllo dell\'elenco degli operatori e delle scadenze potete farlo con Quickler su WhatsApp o Telegram.'],
 panels=[
  ('Cosa chiede la legge', p(
    'Il D.Lgs. 81/2008 non elenca da solo le attrezzature per cui serve un\'abilitazione: lo fa rinviando a un accordo. L\'' + d81(73, 'art. 73, comma 5') + ' dice che in Conferenza Stato-Regioni sono individuate le attrezzature per cui è richiesta una specifica abilitazione degli operatori, le modalità per il riconoscimento dell\'abilitazione, i soggetti formatori, la durata, gli indirizzi e i requisiti minimi di validità della formazione "e le condizioni considerate equivalenti alla specifica abilitazione". Quell\'accordo oggi è l\'' + ACC + ' (Rep. atti n. 59/CSR, ai sensi dell\'art. 37, comma 2, del decreto), con l\'' + GU25 + '. Il carrello elevatore semovente con conducente a bordo è nell\'elenco (Allegato II).',
    'In sintesi, chi guida una di queste attrezzature deve avere una "specifica abilitazione". Il testo dice che l\'abilitazione "si intende acquisita con il superamento delle verifiche" di un corso teorico e pratico (allegato A, Parte II, punto 8, pag. 42). Ogni cinque anni si rinnova con un aggiornamento. L\'abilitazione però "non esaurisce" gli obblighi di formazione, informazione e addestramento del Titolo III: restano la formazione dei lavoratori, l\'addestramento sul vostro carrello e il registro dell\'addestramento.',
    'Gli articoli del D.Lgs. 81/2008 che stanno dietro, in breve:'),
    ul(['<strong>Art. 73, comma 1.</strong> Per ogni attrezzatura messa a disposizione, i lavoratori incaricati dell\'uso hanno ogni necessaria informazione e istruzione e ricevono formazione e addestramento adeguati su condizioni di impiego e situazioni anormali prevedibili.',
      '<strong>Commi 2 e 3.</strong> Informazione sui rischi dell\'uso e sulle attrezzature presenti nell\'ambiente circostante; informazioni e istruzioni comprensibili ai lavoratori.',
      '<strong>Comma 4.</strong> Per le attrezzature che richiedono "conoscenze e responsabilità particolari" (art. 71, comma 7), formazione, informazione e addestramento "adeguati e specifici, tali da consentire l\'utilizzo delle attrezzature in modo idoneo e sicuro, anche in relazione ai rischi che possano essere causati ad altre persone".',
      '<strong>Comma 4-bis.</strong> "Il datore di lavoro che fa uso delle attrezzature che richiedono conoscenze particolari di cui all\'articolo 71, comma 7, provvede alla propria formazione e al proprio addestramento specifico al fine di garantire l\'utilizzo delle attrezzature in modo idoneo e sicuro."',
      '<strong>Comma 5.</strong> L\'accordo in Conferenza Stato-Regioni sull\'abilitazione, come detto sopra.']),
    p('L\'' + d81(71, 'art. 71, comma 7') + ' dice che, quando le attrezzature richiedono per il loro impiego "conoscenze o responsabilità particolari in relazione ai loro rischi specifici", il datore di lavoro prende le misure necessarie perché: a) l\'uso sia riservato ai lavoratori allo scopo incaricati che abbiano ricevuto informazione, formazione e addestramento adeguati; b) in caso di riparazione, trasformazione o manutenzione, i lavoratori interessati siano qualificati in maniera specifica. L\'art. 71 non elenca le attrezzature "con conoscenze particolari": le individua l\'accordo del comma 5 dell\'art. 73. I controlli periodici e la conservazione dei risultati (commi 8 e 9): vedete ' + GATT + '.',
      'L\'' + d81(72, 'art. 72') + ' riguarda il noleggio. Chi noleggia o concede in uso attrezzature "senza operatore" deve, al momento della cessione, attestarne il buono stato di conservazione, manutenzione ed efficienza a fini di sicurezza, e deve "acquisire e conservare agli atti, per tutta la durata del noleggio o della concessione dell\'attrezzatura, una dichiarazione autocertificativa del soggetto che prende a noleggio, o in concessione in uso, o del datore di lavoro, che attesti l\'avvenuta formazione e addestramento specifico, effettuati conformemente alle disposizioni del presente Titolo, dei soggetti individuati per l\'utilizzo" (comma 2).'),
    p('Dall\'' + d81(37, 'art. 37') + ' interessano soprattutto questi commi. Comma 4: formazione e addestramento specifico all\'assunzione, al cambio di mansioni e all\'introduzione di nuove attrezzature. Comma 5: l\'addestramento è effettuato "da persona esperta e sul luogo di lavoro", consiste nella prova pratica per l\'uso corretto e in sicurezza di attrezzature e macchine e gli interventi "devono essere tracciati in apposito registro, anche informatizzato". Comma 6: la formazione è ripetuta periodicamente in relazione all\'evoluzione dei rischi. Comma 8: i soggetti dell\'art. 21, comma 1 possono avvalersi dei percorsi formativi dell\'accordo. Comma 12: la formazione avviene "durante l\'orario di lavoro e non può comportare oneri economici a carico dei lavoratori". Comma 14: le competenze sono registrate nel fascicolo elettronico del lavoratore. La formazione generale: vedete ' + GFOR + '.',
      fk(d81(73) + '; ' + d81(71) + '; ' + d81(72) + '; ' + d81(37) + '; ' + ACC))),

  ('Chi è obbligato', p(
    'L\'obbligo di far usare le attrezzature solo a lavoratori incaricati, informati, formati e addestrati è del <strong>datore di lavoro</strong> (art. 71, comma 7, lettera a). L\'obbligo di formare i lavoratori che usano le attrezzature è sempre suo (art. 73, commi 1 e 4). Chi guida ha doveri propri: utilizzare correttamente le attrezzature, non compiere di propria iniziativa operazioni o manovre che non sono di sua competenza, partecipare ai programmi di formazione e di addestramento (' + d81(20, 'art. 20, comma 2, lettere c, g, h') + ').',
    'Chi sono gli "operatori". L\'' + d81(69, 'art. 69, comma 1, lettera e') + ' dice che l\'operatore è "il lavoratore incaricato dell\'uso di una attrezzatura di lavoro o il datore di lavoro che ne fa uso". La lettera b spiega che "uso" è "qualsiasi operazione lavorativa connessa ad una attrezzatura di lavoro, quale la messa in servizio o fuori servizio, l\'impiego, il trasporto, la riparazione, la trasformazione, la manutenzione, la pulizia, il montaggio, lo smontaggio". Per un carrello, dunque, "uso" non è solo la guida: anche spostarlo o farne la manutenzione è uso. Il corso di abilitazione è per chi è "addetto alla conduzione" (punto 8.3); chi ripara o fa manutenzione deve essere "qualificato in maniera specifica" (art. 71, comma 7, lettera b), requisito distinto.',
    'Gli altri soggetti toccati dalla disciplina:'),
    ul(['<strong>Il noleggiatore</strong> o chi concede in uso attrezzature senza operatore (art. 72, comma 2).',
      '<strong>Il soggetto formatore</strong>, che rilascia l\'attestato e conserva il fascicolo del corso per almeno 10 anni (Accordo 2025, Parte I, punti 6 e 7).',
      '<strong>I lavoratori autonomi, i componenti dell\'impresa familiare, i coltivatori diretti, i soci delle società semplici agricole, gli artigiani e i piccoli commercianti.</strong> Devono "utilizzare attrezzature di lavoro in conformità alle disposizioni di cui al titolo III" (' + d81(21, 'art. 21, comma 1, lettera a') + ') e possono partecipare a corsi di formazione specifici a proprie spese (art. 21, comma 2, lettera b). L\'art. 37, comma 8 dice che possono avvalersi dei percorsi formativi definiti con l\'accordo. Sul loro caso, il capitolo "Piccole imprese, titolari e lavoratori autonomi" spiega che cosa dicono, e non dicono, i testi.']),
    p('Il testo letto non fissa una soglia di dipendenti.'),
    p('<strong>"Patentino": che cosa è davvero.</strong> La parola "patentino" non compare né nell\'art. 73 né nell\'Accordo 2025. Non è una patente rilasciata da un ufficio pubblico. Il testo dice che l\'abilitazione "si intende acquisita con il superamento delle verifiche" (Parte II, punto 8) e che ai partecipanti che hanno frequentato e superato la verifica finale "deve essere rilasciato dal soggetto formatore un attestato" (Parte I, punto 6). Il soggetto formatore può essere pubblico ("istituzionale") ma anche privato ("accreditato" o "altro soggetto", vedete il capitolo sui soggetti formatori). Il "patentino" è quindi l\'attestato del corso di abilitazione, valido su tutto il territorio nazionale (Parte I, punto 6).',
      'Nel testo 2025 letto non c\'è un registro pubblico degli abilitati (quello del 2012, punto 5.1, è abrogato). Per guidare un carrello su strada pubblica valgono altre regole (Codice della strada), che questa guida non tratta.',
      f(d81(69) + '; ' + d81(71) + '; ' + d81(72) + '; ' + d81(73) + '; ' + d81(20) + '; ' + d81(21) + '; ' + ACC))),

  ('Quando e ogni quanto', p('I momenti in cui l\'abilitazione e la formazione entrano in gioco sono questi:'),
    ol(['<strong>Prima di adibire una persona all\'uso.</strong> L\'art. 71, comma 7, lettera a, chiede che l\'uso dell\'attrezzatura sia "riservato ai lavoratori allo scopo incaricati che abbiano ricevuto una informazione, formazione ed addestramento adeguati". Per le attrezzature dell\'Allegato II dell\'Accordo 2025 il testo dice che per l\'utilizzo "è necessario il possesso da parte dell\'operatore di almeno una delle seguenti abilitazioni" (frase di apertura di ciascun corso del punto 8.3, per esempio 8.3.4).',
      '<strong>All\'introduzione di una nuova attrezzatura.</strong> L\'art. 37, comma 4, lettera c, chiede formazione e, ove previsto, addestramento specifico "in occasione della introduzione di nuove attrezzature di lavoro o di nuove tecnologie". Un carrello di tipo diverso da quello per cui l\'operatore è abilitato richiede l\'abilitazione per la nuova tipologia: l\'Accordo dice che "ogni operatore nel corso del modulo pratico dovrà utilizzare la tipologia di attrezzatura per la quale sarà abilitato" (Parte II, punto 8).',
      '<strong>All\'assunzione e al trasferimento o cambio di mansioni</strong> (art. 37, comma 4, lettere a e b).',
      '<strong>Ogni cinque anni.</strong> "L\'aggiornamento per rinnovare l\'abilitazione deve essere effettuato con cadenza quinquennale e con durata minima di 4 ore relative alla parte pratica" (Accordo 2025, Parte III, punto 6, pagg. 82-84). Da quale data si conti il quinquennio, per le attrezzature in genere, il punto 6 non lo dice. Per i corsi nuovi (carri raccogli frutta, caricatori per la movimentazione di materiali, carriponte) la Parte VII dice che "l\'aggiornamento dei suddetti corsi parte dalla data di fine corso riportata nell\'attestato", e la stessa formula è usata per i lavoratori (Parte III, punto 1.1). L\'Accordo del 2012 diceva: entro 5 anni "dalla data di rilascio dell\'attestato" (punto 6.1). Nell\'esempio più sotto contiamo dalla data di fine corso sull\'attestato, come ipotesi dichiarata.',
      '<strong>Quando cambiano le condizioni.</strong> Formazione e addestramento devono essere adeguati alle "condizioni di impiego" e alle "situazioni anormali prevedibili" (art. 73, comma 1) e la formazione va ripetuta "in relazione all\'evoluzione dei rischi o all\'insorgenza di nuovi rischi" (art. 37, comma 6).']),
    p('<strong>Che cosa succede se l\'aggiornamento scade.</strong> La premessa della Parte III dice che, quando la formazione è un titolo abilitativo, come per gli operatori delle attrezzature dell\'art. 73, comma 5, "tale funzione non è esercitabile se non viene completato l\'aggiornamento previsto". Dice anche che l\'assenza, "nei limiti di 10 anni", della frequenza ai corsi di aggiornamento "non fa venir meno il credito formativo maturato" con il corso abilitante, e che il completamento dell\'aggiornamento, anche in ritardo, consente di tornare a esercitare la funzione. In pratica: nel frattempo il carrello non va guidato. Che cosa succeda a chi resta senza aggiornamento per più di dieci anni, il testo non lo dice: in quel caso chiedete al soggetto formatore.',
      'La stessa premessa dice che l\'aggiornamento può essere fatto anche partecipando a convegni o seminari, "fatta eccezione" tra gli altri per gli operatori delle attrezzature dell\'art. 73, comma 5: per loro un convegno non vale come aggiornamento.',
      f(d81(71) + '; ' + d81(37) + '; ' + d81(73) + '; ' + ACC + ', Parte II punto 8, Parte III e Parte VII; ' + GU12))),

  ('Quante ore dura il corso', p(
    'Le ore sono quelle scritte nei programmi dell\'Accordo 2025, Parte II, punto 8.3. La colonna "Totale" è la nostra somma aritmetica dei due numeri del testo. Le ore sono "minime" e possono essere ampliate (Parte II, punto 1).'),
    table(['Attrezzatura', 'Teoria', 'Pratica', 'Totale'], [
      ['Carrelli industriali semoventi', '8', '4', '12'],
      ['Carrelli a braccio telescopico', '8', '4', '12'],
      ['Carrelli telescopici rotativi', '8', '4', '12'],
      ['I tre tipi di carrello insieme', '8', '8', '16'],
      ['Carrelli con carichi sospesi e persone', '8', '6 (modulo 6)', 'vedi nota'],
      ['PLE con stabilizzatori, oppure senza (ciascuna)', '4', '4', '8'],
      ['PLE con e senza stabilizzatori', '4', '6', '10'],
      ['Gru per autocarro', '4', '8', '12'],
      ['Gru a torre a rotazione in basso, oppure in alto', '8', '4', '12'],
      ['Gru a torre a rotazione in basso e in alto', '8', '6', '14'],
      ['Gru mobili (modulo base)', '7', '7', '14'],
      ['Gru mobili, falcone (modulo in più)', '4', '4', '8 in più'],
      ['Trattori agricoli o forestali', '3', '5', '8'],
      ['Escavatori, caricatori frontali, terne, autoribaltabili a cingoli (ciascuno)', '4', '6', '10'],
      ['Escavatori, caricatori frontali e terne insieme', '4', '12', '16'],
      ['Pompe per calcestruzzo', '7', '7', '14'],
      ['Carroponte, comando pensile o radiocomando, oppure in cabina', '4', '6', '10'],
      ['Carroponte, tutte le tipologie di comando', '4', '7', '11'],
      ['Carro raccogli frutta; caricatori per materiali (ciascuno)', '4', '4', '8'],
    ]),
    p('Nota sui carrelli con sollevamento di carichi sospesi e persone: il testo non dice se il modulo 6 si faccia in aggiunta ai moduli 2-5 o in alternativa, e quindi non possiamo dirvi quante ore totali servano a un operatore che deve fare tutto. Chiedetelo al soggetto formatore prima di iscrivere l\'operatore.',
      f(ACC + ', Parte II, punto 8.3 (pagg. 42-81)'))),

  ('Il corso per i carrelli, modulo per modulo', p(
    'Il corso dei carrelli elevatori semoventi con conducente a bordo è il punto 8.3.4 dell\'allegato A (pagg. 54-57). Il programma si compone di un modulo teorico-tecnico e di moduli pratici.',
    '<strong>Modulo 1, teorico-tecnico, 8 ore</strong> (punti 1.1 a 1.16):'),
    ul(['i tipi di veicoli per il trasporto interno, "dai transpallet manuali ai carrelli elevatori frontali a contrappeso";',
      'i rischi: caduta del carico, rovesciamento, ribaltamento, urti, ostacoli, linee elettriche, forme di energia;',
      'nozioni di fisica e stabilità, portata nominale ed effettiva, lettura delle targhette e dei diagrammi di portata;',
      'tecnologia e componenti: forche, montanti, posto di guida, freni, ruote, batteria o motore, contrappeso;',
      'sistemi di ricarica delle batterie;',
      'dispositivi di comando e di sicurezza;',
      'controlli e manutenzioni giornaliere e periodiche;',
      'uso in sicurezza: viabilità, percorsi pedonali, incroci, portoni, pendenze, lavoro all\'esterno, scarsa visibilità;',
      'rischi per la salute del guidatore;',
      'discesa in emergenza nel sollevamento di persone, segnaletica gestuale per i carichi sospesi, attrezzature intercambiabili.']),
    p('<strong>Moduli pratici.</strong> Ogni modulo pratico si fa sul tipo di carrello per cui sarà rilasciata l\'abilitazione:'),
    table(['Modulo', 'Per quale carrello', 'Ore', 'Che cosa si fa'], [
      ['2', 'Industriali semoventi', '4', 'componenti e sicurezze, manutenzione e verifiche, guida su percorso a vuoto e a carico'],
      ['3', 'A braccio telescopico', '4', 'stessi tre punti'],
      ['4', 'Telescopici rotativi', '4', 'stessi tre punti'],
      ['5', 'I tre tipi insieme', '8', 'stessi tre punti; i tre tipi "dovranno essere presenti"'],
      ['6', 'Carichi sospesi e persone', '6', 'attrezzature intercambiabili, sicurezze aggiuntive, guida con carichi sospesi e con persone, manovre di emergenza'],
    ]),
    p('<strong>Le verifiche.</strong> Al termine del modulo teorico-tecnico c\'è una verifica intermedia con questionario a risposta multipla, superata con almeno il 70% di risposte esatte. Il suo superamento "è propedeutico al passaggio dei moduli pratici specifici"; se non è superata si ripete il modulo. Al termine di ogni modulo pratico c\'è una prova pratica di verifica finale con "almeno 2 delle prove" indicate nel programma (per il modulo 2 i punti 2.2 e 2.3; per i moduli 3 e 4 i punti corrispondenti; per il modulo 6 i punti 6.2, 6.3 e 6.4). Chi non la supera deve ripetere il modulo pratico.',
      'Chi fa il modulo 6 "non deve effettuare la formazione prevista per le piattaforme mobili elevabili e per le gru mobili e per la conduzione del carrello con applicato l\'accessorio destinato al sollevamento di carichi sospesi e/o persone" (8.3.4).',
      f(ACC + ', Parte II, punto 8.3.4 (pagg. 54-57)'))),

  ('Le regole comuni a tutti i corsi', p('La Parte I dell\'Accordo fissa regole valide per ogni corso, quindi anche per quelli di abilitazione:'),
    ul(['<strong>Il soggetto formatore.</strong> Per ciascun corso predispone il progetto formativo, ammette al massimo 30 partecipanti (limite non applicabile all\'e-learning, che per gli operatori però non è consentito), rispetta nelle attività pratiche un rapporto docente e partecipanti non superiore a 1 a 6, tiene il registro presenze, cartaceo o elettronico, redige il verbale della verifica finale e predispone l\'attestato (Parte I, punto 3).',
      '<strong>La frequenza.</strong> Alla verifica finale è ammesso solo chi ha frequentato almeno il 90% delle ore, anche nei corsi di abilitazione e di aggiornamento (Parte I, punto 3).',
      '<strong>Un solo responsabile.</strong> Per ogni corso "deve essere individuato un unico soggetto formatore"; se lo organizzano più soggetti, uno è il responsabile (Parte II, punto 1).',
      '<strong>Il verbale e l\'attestato.</strong> Il verbale della verifica finale ha gli elementi minimi del punto 5. L\'attestato è "unico per ciascun corso" e riporta: la denominazione del soggetto formatore; nome, cognome e codice fiscale del partecipante; la tipologia di corso con il riferimento normativo e la durata; la modalità di erogazione; la firma del legale rappresentante del formatore o di un suo incaricato; data e luogo; la validità su tutto il territorio nazionale (Parte I, punto 6).',
      '<strong>Il fascicolo del corso.</strong> Il soggetto formatore lo conserva per almeno 10 anni (Parte I, punto 7).',
      '<strong>La presenza fisica.</strong> Per gli operatori delle attrezzature dell\'art. 73, comma 5, il corso di formazione e il corso di aggiornamento sono consentiti solo in presenza fisica; videoconferenza sincrona ed e-learning sono "non consentita" (Parte IV, punto 3.5, tabelle di pagg. 104 e 105).',
      '<strong>La verifica finale.</strong> Per i corsi sono previste "prove pratiche"; per l\'aggiornamento, "prova pratica e colloquio in relazione all\'oggetto dell\'aggiornamento" (Parte IV, punto 6.3, pagg. 109-110).',
      '<strong>Un\'eccezione solo per Bolzano.</strong> Una clausola dell\'atto di approvazione, non dell\'allegato A, consente alla sola Provincia autonoma di Bolzano, d\'intesa con il Ministero del lavoro e in progetti pilota, di prevedere in via sperimentale modalità diverse di fruizione dei corsi, "anche da remoto", e deroghe al rapporto docente e partecipanti. Fuori da quella provincia la regola è la presenza fisica.']),
    p('Per la parte pratica il punto 8.1 chiede un\'area delimitata e senza strutture che interferiscano, con terreno adatto alle manovre, carichi e ostacoli necessari; attrezzature conformi alla tipologia e idonee all\'addestramento; DPI nelle taglie adatte ai partecipanti. Sui DPI vedete ' + GDPI + '.',
      f(ACC + ', Parti I, II, IV; ' + GU25))),

  ('Chi può fare il corso e rilasciare l\'attestato', p(
    'I soggetti formatori sono elencati nella Parte I, punto 1 (pagg. 8-9), "salvo quanto diversamente disciplinato dall\'articolo 98" del D.Lgs. 81/2008:'),
    ul(['<strong>Soggetti "istituzionali".</strong> Le amministrazioni pubbliche elencate: tra le altre il Ministero del lavoro, le Regioni e le Province autonome anche mediante le ASL e le strutture di formazione professionale, le Università, l\'INAIL, l\'INL, il Corpo nazionale dei vigili del fuoco, gli Ordini e collegi professionali. Verso il proprio personale anche il volontariato di protezione civile, la Croce Rossa Italiana e il Corpo nazionale soccorso alpino e speleologico.',
      '<strong>Soggetti "accreditati".</strong> Quelli accreditati secondo il modello regionale dell\'Intesa del 20 marzo 2008 che abbiano "maturato un\'esperienza almeno triennale di formazione su salute e sicurezza sul lavoro opportunamente documentata". La deroga, per cui basta l\'accreditamento, vale solo per i corsi di lavoratori, preposti e dirigenti.',
      '<strong>"Altri soggetti".</strong> I fondi interprofessionali che da statuto erogano direttamente formazione; gli Organismi paritetici dell\'art. 51 inseriti nel repertorio; le associazioni sindacali dei datori di lavoro o dei lavoratori comparativamente più rappresentative sul piano nazionale, con i requisiti del testo (sedi in almeno metà delle province, iscritti, contratti collettivi firmati), per ora autocertificabili. Il testo dice: "Gli attestati di formazione emessi dalle associazioni sindacali ... prive dei requisiti di cui al presente punto non sono validi."']),
    p('Un atto successivo potrà definire requisiti minimi e un repertorio nazionale (Parte I, punto 1): non lo abbiamo cercato.',
      '<strong>I docenti.</strong> Devono avere i requisiti del D.M. 6 marzo 2013 e successive modifiche (Parte I, punto 2), più quanto chiede il punto 8.2: la "conoscenza tecnica dell\'attrezzatura" per il modulo teorico-tecnico e un\'"esperienza professionale pratica, almeno triennale, nelle tecniche dell\'utilizzazione delle attrezzature di che trattasi" per il modulo pratico.',
      '<strong>Il datore di lavoro come formatore.</strong> L\'Accordo 2025 consente espressamente al datore di lavoro di organizzare direttamente solo i corsi per lavoratori, preposti e dirigenti (Parte II, punto 2). Per gli operatori delle attrezzature non c\'è una frase simile, e le aziende utilizzatrici ammesse dall\'Accordo 2012 non compaiono nell\'elenco. Lettura nostra: il corso di abilitazione va fatto presso uno dei soggetti formatori elencati; l\'addestramento sul vostro carrello, invece, lo fate voi (art. 37, comma 5).',
      '<strong>Che cosa verificare prima di pagare un corso</strong> (suggerimento nostro, non scritto nella legge): il tipo di soggetto formatore; il progetto formativo con le ore dei moduli; l\'area e il tipo di carrello della parte pratica; che il corso sia in presenza; il verbale della verifica finale; l\'attestato con gli elementi minimi della Parte I, punto 6. Un attestato incompleto può essere contestato da un organo di vigilanza: è una nostra valutazione, non è scritta nel testo.',
      f(ACC + ', Parte I, punti 1 e 2, Parte II, punti 2 e 8.2; ' + d81(37)))),

  ('Quali attrezzature sono nell\'elenco', p(
    'L\'elenco è l\'Allegato II dell\'Accordo (pagg. 121-128), che si apre con "Ferme restando le abilitazioni già previste dalle vigenti disposizioni legislative". Le attrezzature sono: le piattaforme di lavoro mobili elevabili (PLE, per posizioni di lavoro poste "ad altezza superiore a 2m rispetto ad un piano stabile"); le gru per autocarro; le gru a torre; i carrelli elevatori semoventi con conducente a bordo (tre tipi, vedete sotto); le gru mobili; i trattori agricoli o forestali; le macchine movimento terra (escavatori idraulici, escavatori a fune, pale caricatrici frontali con massa operativa maggiore di 4500 kg, terne, autoribaltabili a cingoli con massa operativa maggiore di 4500 kg); le pompe per calcestruzzo; le macchine agricole raccogli frutta; i caricatori per la movimentazione di materiali; i carriponte (gru a ponte e gru a cavalletto).',
    'Le tre definizioni dei carrelli (pag. 123):'),
    ul(['<strong>Carrelli industriali semoventi:</strong> "qualsiasi veicolo dotato di ruote (eccetto quelli circolanti su rotaie) concepito per trasportare, trainare, spingere, sollevare, impilare o disporre su scaffalature qualsiasi tipo di carico ed azionato da un operatore a bordo su sedile".',
      '<strong>Carrelli semoventi a braccio telescopico:</strong> "carrelli elevatori a contrappeso dotati di uno o più bracci snodati, telescopici o meno, non girevoli, utilizzati per impilare carichi". Il dispositivo di sollevamento non deve avere "un movimento di rotazione maggiore di 5° rispetto all\'asse longitudinale del carrello".',
      '<strong>Carrelli, sollevatori o elevatori semoventi telescopici rotativi:</strong> "attrezzature semoventi dotate di uno o più bracci snodati, telescopici o meno, girevoli, utilizzate per movimentare carichi ed azionate da un operatore a bordo su sedile".']),
    p('<strong>Lettura nostra.</strong> Le definizioni parlano di operatore "a bordo su sedile". Un transpallet manuale, o un transpallet elettrico condotto da terra, non rientra in queste parole; resta l\'obbligo generale di informazione, formazione e addestramento adeguati (art. 73, comma 1). Per i carrelli con operatore in piedi a bordo il testo non dice nulla di espresso: chiedete al soggetto formatore o all\'ASL prima di decidere.',
      'Rispetto all\'Allegato A del 2012, la definizione di escavatore idraulico del 2012 aggiungeva "con massa operativa maggiore di 6000 kg", soglia che nel testo 2025 non compare. Le tre voci nuove sono il carro raccogli frutta, i caricatori per la movimentazione di materiali e il carroponte.',
      'Per la verifica periodica (Allegato VII) e il registro dei controlli vedete ' + GATT + '.',
      f(ACC + ', Allegato II e Parte II, punto 8.3'))),

  ('Che cosa è cambiato rispetto al 2012', p(
    'L\'Accordo del 22 febbraio 2012 (Rep. atti n. 53/CSR, ' + GU12 + ') è abrogato dal 24 maggio 2025. L\'Accordo 2025 è entrato in vigore "il giorno della pubblicazione nella Gazzetta Ufficiale della Repubblica italiana" (Parte VII, punto 1, pagg. 114-118). La pubblicazione è nella G.U. n. 119 del 24 maggio 2025. Le differenze che contano per chi guida un carrello, lette dai due testi:'),
    table(['Punto', 'Accordo 2012 (abrogato)', 'Accordo 2025 (vigente, dove)'], [
      ['E-learning', 'solo per la parte generale dei moduli giuridico e tecnico (punto 3.3.2)', 'non consentito per corso e aggiornamento degli operatori (Parte IV, 3.5)'],
      ['Aggiornamento', '4 ore, almeno 3 sui moduli pratici, entro 5 anni dal rilascio (punti 6.1 e 6.2)', '4 ore di pratica, cadenza quinquennale (Parte III, 6)'],
      ['Partecipanti', 'massimo 24 (punto 3.1.1)', 'massimo 30 (Parte I, 3)'],
      ['Istruttore e allievi in pratica', '1 a 6', '1 a 6 (Parte I, 3)'],
      ['Assenze', 'massimo 10% delle ore', 'frequenza di almeno il 90% (Parte I, 3)'],
      ['Fascicolo del corso', 'almeno 10 anni (punto 8.1)', 'almeno 10 anni (Parte I, 7)'],
      ['Soggetti formatori', 'elenco del punto 1.1, comprese le aziende utilizzatrici accreditate per i propri lavoratori', 'istituzionali, accreditati, altri soggetti (Parte I, 1)'],
      ['Docenti', 'esperienza di almeno tre anni in formazione e prevenzione e pratica di tre anni', 'requisiti del D.M. 6 marzo 2013 più quelli del punto 8.2 (Parte I, 2)'],
      ['Registro pubblico', 'verbale trasmesso alle Regioni per un registro informatizzato (punto 5.1)', 'nessun registro pubblico nel testo letto (Parte I)'],
    ]),
    p('<strong>Chi ha già il patentino.</strong> "Sono fatti salvi i percorsi formativi effettuati in vigenza dell\'accordo Stato-Regioni del 22 febbraio 2012 per le attrezzature ancorché ricomprese nel presente Accordo" (Parte VII). Non serve rifare il corso; serve l\'aggiornamento quinquennale.',
      '<strong>Corsi avviati con le vecchie regole.</strong> "In fase di prima applicazione e comunque non oltre dodici mesi dall\'entrata in vigore del presente accordo, possono essere avviati i corsi secondo quanto previsti degli accordi Stato-Regioni abrogati" (Parte VII, punto 2). Dodici mesi dal 24 maggio 2025 portano al 24 maggio 2026 (calcolo nostro): oggi questa finestra è chiusa e i corsi nuovi seguono solo l\'Accordo 2025.',
      '<strong>Le attrezzature nuove.</strong> Per i carri raccogli frutta, i caricatori per la movimentazione di materiali e i carriponte (8.3.9, 8.3.10, 8.3.11) i corsi "devono essere frequentati in modo che gli stessi vengano conclusi entro e non oltre il termine di 12 mesi dall\'entrata in vigore", quindi entro il 24 maggio 2026 (calcolo nostro, mesi di calendario). Questa scadenza è già passata: chi oggi conduce queste attrezzature deve avere l\'attestato. I corsi già erogati prima del 24 maggio 2025 con contenuti conformi sono riconosciuti; il loro aggiornamento "parte dalla data di fine corso riportata nell\'attestato".',
      'Le disposizioni finali abrogano l\'"accordo sancito il 22 febbraio 2012 ... per l\'individuazione delle attrezzature di lavoro per le quali è richiesta una specifica abilitazione degli operatori" (G.U. n. 60 del 12 marzo 2012, Rep. 53/CSR), fatto salvo quanto previsto dal punto 2.',
      f(ACC + ', Parte VII; ' + GU25 + '; ' + GU12))),

  ('Esempio pratico', p(
    'Esempio inventato. "Magazzino Verdi S.r.l." (fittizia), sei lavoratori, un magazzino con un carrello elevatore frontale elettrico a contrappeso, con conducente seduto a bordo, usato al coperto. Le ore vengono solo dall\'Accordo 2025 (8.3.4 e Parte III, punto 6); le date sono ipotesi.',
    'Chi guida: due lavoratori incaricati (Anna e Bruno, nomi inventati) e il titolare, che ogni tanto sposta bancali.'),
    ol(['<strong>Scelta del corso.</strong> Il carrello è un "carrello industriale semovente" (Allegato II: veicolo con ruote, azionato da operatore a bordo su sedile, che solleva e impila). Serve il modulo 1 (teorico-tecnico, 8 ore) e il modulo 2 (pratica sui carrelli industriali semoventi, 4 ore): 12 ore per persona.',
      '<strong>Ore da programmare.</strong> 3 persone x 12 ore = 36 ore di corso. Per Anna e Bruno in orario di lavoro e senza spesa per loro (art. 37, comma 12). Per il titolare, che usa l\'attrezzatura, vale l\'art. 73, comma 4-bis.',
      '<strong>Soggetto formatore.</strong> Prima di iscrivere, chiedete di che tipo è (Parte I, punto 1), il progetto formativo, che il corso sia in presenza e che l\'area pratica sia delimitata e con un carrello del tipo giusto (punto 8.1).',
      '<strong>Date (ipotesi).</strong> Corso concluso con verifica superata, data di fine corso sull\'attestato giovedì 14 gennaio 2027. Aggiornamento quinquennale: se contate dalla data di fine corso, entro mercoledì 14 gennaio 2032. Promemoria 90 giorni prima: giovedì 16 ottobre 2031. L\'Accordo dice solo "cadenza quinquennale" e durata minima.',
      '<strong>Aggiornamento.</strong> 4 ore di parte pratica a persona, in presenza, con prova pratica e colloquio (Parte IV, punto 6.3); per tre persone 3 x 4 = 12 ore tra fine 2031 e inizio 2032. Un convegno non vale (Parte III, premessa).',
      '<strong>Addestramento sul vostro carrello.</strong> L\'abilitazione non basta: l\'art. 37, comma 5, chiede l\'addestramento "sul luogo di lavoro" da persona esperta, tracciato in un registro. Voi annotate: percorso del magazzino, scaffalature, portoni, pendenze, ricarica della batteria nel locale, diagramma di portata del vostro carrello. Le ore di addestramento le decidete voi in base alla valutazione dei rischi: nell\'Accordo non c\'è un numero.',
      '<strong>Carrello nuovo di un altro tipo</strong> (per esempio un telescopico al posto del frontale): serve il modulo pratico per il nuovo tipo, perché i tre tipi dell\'Allegato II hanno moduli pratici distinti (punto 8).',
      '<strong>Noleggio (ipotesi).</strong> Se noleggiate un secondo carrello senza operatore, il noleggiatore vi chiede la dichiarazione autocertificativa di formazione e addestramento dei guidatori e la conserva per tutta la durata del noleggio (art. 72, comma 2). Tenete pronti gli attestati.']),
    p('Estratto del registro dell\'addestramento (esempio inventato):'),
    table(['Data', 'Chi, con quale carrello, cosa', 'Persona esperta'], [
      ['18/01/2027', 'A. Rossi (fittizio), carrello elettrico frontale CF-1 (matricola fittizia): percorso corsie A-C, carico e scarico bancali, ricarica batteria', 'G. Neri, responsabile di magazzino (fittizio)'],
      ['19/01/2027', 'B. Bianchi (fittizio), carrello CF-1: stesso programma, uscita dal portone sul piazzale', 'G. Neri'],
    ]),
    p('Le ore di addestramento nel registro sono un dato vostro, non un minimo di legge.')),

  ('Piccole imprese, titolari e lavoratori autonomi', p(
    '<strong>Il datore di lavoro che guida.</strong> L\'art. 69, comma 1, lettera e lo qualifica operatore. L\'art. 73, comma 4-bis gli impone di provvedere alla propria formazione e al proprio addestramento specifico se usa attrezzature che richiedono conoscenze particolari. L\'' + d81(87, 'art. 87, comma 2, lettera c') + ' punisce la violazione del comma 4-bis con arresto da tre a sei mesi o ammenda ' + base_(2500, 6400) + ' (importi base, vedete le sanzioni). L\'Accordo 2025, nel punto 8, parla di "operatori" e di "lavoratori addetti alla conduzione" e non nomina il datore di lavoro. L\'Accordo 2012 diceva espressamente che l\'abilitazione riguardava gli operatori "ivi compresi i soggetti di cui all\'articolo 21, comma 1". Il testo di legge (art. 69 e art. 73, comma 4-bis) basta a dire che il titolare che guida deve essere formato e addestrato in modo specifico. Che per lui la formazione specifica sia proprio il corso di abilitazione dell\'Accordo è la lettura prudente, ma l\'Accordo 2025 non lo scrive in una riga.',
    '<strong>Lavoratori autonomi, artigiani, piccoli commercianti, imprese familiari, coltivatori diretti, soci di società semplici agricole.</strong> Devono utilizzare le attrezzature "in conformità alle disposizioni di cui al titolo III" (art. 21, comma 1, lettera a). La violazione è punita con arresto fino a un mese o ammenda ' + base_(200, 600) + ' (' + d81(60, 'art. 60, comma 1, lettera a') + '; importi base, ' + rv(200, 600) + '). Possono partecipare a corsi specifici a proprie spese (art. 21, comma 2, lettera b) e avvalersi dei percorsi dell\'accordo (art. 37, comma 8). Il testo non dice in modo espresso che l\'abilitazione dell\'art. 73, comma 5 sia tra le "disposizioni del titolo III" che l\'autonomo deve rispettare: è una lettura possibile, non confermata da una riga. In pratica, se un autonomo noleggia un carrello senza operatore, il noleggiatore gli chiede comunque la dichiarazione di formazione (art. 72, comma 2).',
    '<strong>Minori.</strong> La ' + nrm('stato:legge:1967-10-17;977~art1', 'L. 977/1967') + ' si applica ai minori di diciotto anni con un rapporto di lavoro (art. 1, comma 1); l\'adolescente ha tra 15 e 18 anni e non è più soggetto all\'obbligo scolastico (art. 1, comma 2, lettera b). L\'' + L977(6).replace('art. 6 L. 977/1967', 'art. 6, comma 1') + ' vieta di adibire gli adolescenti alle lavorazioni, ai processi e ai lavori dell\'Allegato I. L\'Allegato I, punto II (testo dell\'art. 15 del D.Lgs. 345/1999, modificato dall\'art. 3 del D.Lgs. 262/2000, letto in Gazzetta Ufficiale: ' + GU345 + ' e ' + GU262 + ') comprende:'),
    ul(['n. 23: "Manovra degli apparecchi di sollevamento a trazione meccanica, ad eccezione di ascensori e montacarichi";',
      'n. 27: "Condotta dei veicoli di trasporto, con esclusione di ciclomotori e motoveicoli fino a 125 cc., ... e di macchine operatrici semoventi con propulsione meccanica, nonché lavori di pulizia e di servizio dei motori e degli organi di trasmissione che sono in moto".']),
    p('Il punto II precisa che "il divieto è riferito solo alle specifiche fasi del processo produttivo e non all\'attività nel suo complesso". La parola "carrello" non compare: che un carrello elevatore semovente rientri nel n. 27 o nel n. 23 è la lettura più naturale, ma è una nostra lettura. Le modifiche successive al 2000 non le abbiamo lette. L\'art. 6, comma 2 ammette deroghe per indispensabili motivi didattici o di formazione professionale, per il tempo strettamente necessario e sotto la sorveglianza di formatori competenti; il comma 3 richiede, fuori dagli istituti di istruzione e formazione professionale, l\'autorizzazione preventiva della "direzione provinciale del lavoro" con parere dell\'ASL. L\'' + L977(7) + ' impone la valutazione dei rischi prima di adibire i minori al lavoro, con particolare riguardo ad attrezzature e mancanza di esperienza. Prima di far guidare un carrello a un minore o a un apprendista minorenne, chiedete conferma scritta all\'Ispettorato o all\'ASL.',
      f(d81(69) + '; ' + d81(73) + '; ' + d81(87) + '; ' + d81(21) + '; ' + d81(60) + '; ' + L977(6) + '; ' + L977(7) + '; ' + ACC))),

  ('Cosa controllano ASL e Ispettorato', p(
    'Nel testo letto gli organi di vigilanza compaiono in questi punti. Nell\'' + d81(71, 'art. 71, commi 9 e 11') + ': i risultati dei controlli e i verbali delle verifiche periodiche vanno tenuti "a disposizione degli organi di vigilanza". Nell\'art. 37, comma 14: gli organi di vigilanza tengono conto del fascicolo elettronico del lavoratore per verificare gli obblighi. Nella Parte VI dell\'Accordo 2025: gli organi di vigilanza prevedono "anche la pianificazione di controlli sulle attività formative", sia verso chi eroga la formazione sia verso chi la riceve.',
    'Quindi possono essere controllati sia il soggetto formatore sia voi. Il testo letto non elenca i documenti che un ispettore chiede davanti a un carrello e non indica frequenza né modalità dei controlli: non lo affermiamo.',
    '<strong>Che cosa è utile avere pronto</strong> (lista nostra, non di legge):'),
    ul(['l\'elenco dei carrellisti incaricati;',
      'gli attestati, con la data di fine corso, e gli aggiornamenti;',
      'il registro dell\'addestramento (art. 37, comma 5);',
      'la formazione generale e specifica dei lavoratori;',
      'il libretto, il registro dei controlli e le verifiche (vedete ' + GATT + ');',
      'il documento di valutazione dei rischi (' + DVR + ');',
      'per i noleggi, l\'attestazione del noleggiatore e la copia della dichiarazione di formazione.']),
    p(f(d81(71) + '; ' + d81(37) + '; ' + ACC + ', Parte VI'))),

  ('Registri e conservazione', p('Chi tiene che cosa e per quanto, secondo i testi letti:'),
    table(['Documento', 'Chi lo tiene', 'Per quanto (fonte)'], [
      ['Fascicolo del corso (partecipanti, presenze con firme, docenti, progetto, verbale)', 'soggetto formatore', 'almeno 10 anni (Accordo 2025, Parte I, 7)'],
      ['Attestato di abilitazione', 'l\'operatore e, in copia, voi', 'il testo non fissa un tempo per il datore di lavoro (Accordo 2025, Parte I, 6)'],
      ['Registro dell\'addestramento', 'datore di lavoro', 'il testo non fissa un tempo; anche informatizzato (art. 37, comma 5)'],
      ['Risultati dei controlli dell\'attrezzatura', 'datore di lavoro', 'almeno gli ultimi tre anni (art. 71, comma 9)'],
      ['Dichiarazione per il noleggio', 'noleggiatore', 'per tutta la durata del noleggio (art. 72, comma 2)'],
      ['Fascicolo elettronico del lavoratore', 'registrazione delle competenze', 'il testo non fissa un tempo (art. 37, comma 14)'],
    ]),
    p('L\'attestato ha validità su tutto il territorio nazionale (Accordo 2025, Parte I, punto 6): un attestato di un soggetto formatore ammesso, rilasciato in un\'altra regione, vale anche da voi.',
      f(ACC + ', Parte I; ' + d81(37) + '; ' + d81(71) + '; ' + d81(72)))),

  ('Sanzioni', p(
    'Gli importi base sono quelli del testo vigente degli artt. 87, 59 e 60 del D.Lgs. 81/2008. La tabella INL non indica gli articoli: ogni importo rivalutato qui sotto corrisponde a una riga della tabella con lo stesso minimo e massimo.'),
    ul(['<strong>Datore di lavoro e dirigente, art. 71, comma 7</strong> (uso riservato a incaricati formati e addestrati; anche art. 71, commi 1, 2, 4 e 8): arresto da tre a sei mesi o ammenda ' + base_(2500, 6400) + ' (' + d81(87, 'art. 87, comma 2, lettera c') + '); ' + rv(2500, 6400) + '.',
      '<strong>Datore di lavoro e dirigente, art. 73, comma 4-bis</strong> (formazione del datore di lavoro che usa le attrezzature): stessa pena (art. 87, comma 2, lettera c), stessa riga; ' + rv(2500, 6400) + '.',
      '<strong>Datore di lavoro e dirigente, art. 71, commi 6, 9, 10 e 11</strong> (posto di lavoro ed ergonomia, registrazione dei controlli, documento fuori sede, verifiche periodiche): sanzione amministrativa ' + base_(500, 1800) + ' (art. 87, comma 4, lettera b); ' + rv(500, 1800) + '.',
      '<strong>Venditore, noleggiatore, concedente in uso, art. 72</strong> (anche la dichiarazione di formazione, comma 2): sanzione amministrativa ' + base_(750, 2700) + ' (art. 87, comma 7); ' + rv(750, 2700) + '.',
      '<strong>Lavoratore, art. 20, comma 2, lettere da b a i</strong> (tra cui uso corretto, segnalazione, manovre non di competenza, partecipazione alla formazione): arresto fino a un mese o ammenda ' + base_(200, 600) + ' (' + d81(59, 'art. 59, comma 1, lettera a') + '); ' + rv(200, 600) + '.',
      '<strong>Lavoratore autonomo e altri soggetti dell\'art. 21, comma 1, lettere a e b:</strong> arresto fino a un mese o ammenda ' + base_(200, 600) + ' (art. 60, comma 1, lettera a); ' + rv(200, 600) + '.']),
    p(RIVAL),
    p('<strong>Che cosa dicono i testi su un carrellista senza attestato.</strong>'),
    ul(['Né l\'art. 73, comma 5, né l\'Accordo 2025 contengono una sanzione propria. L\'art. 87 non nomina né il comma 4 né il comma 5 dell\'art. 73; nomina solo il comma 4-bis.',
      'La violazione sanzionata è quella del datore di lavoro o del dirigente che non rispetta l\'art. 71, comma 7, lettera a: l\'uso dell\'attrezzatura che richiede conoscenze particolari deve essere riservato a incaricati con formazione e addestramento adeguati. È la lettura più naturale per chi fa guidare un carrello a una persona senza il corso di abilitazione; l\'art. 87 non scrive "senza abilitazione", ed è l\'organo di vigilanza che qualifica il fatto.',
      'Né l\'art. 37, comma 5 (registro dell\'addestramento) né il comma 4 sono tra i commi elencati nell\'' + d81(55, 'art. 55, comma 5, lettera c') + ', che nomina l\'art. 36, commi 1 e 2, e l\'art. 37, commi 1, 7, 7-ter, 9 e 10. Gli importi raddoppiati oltre cinque lavoratori e triplicati oltre dieci (art. 55, comma 6-bis) valgono solo per l\'art. 18, comma 1, lettera g, e per l\'art. 37, commi 1, 7, 9 e 10: non per l\'art. 71, l\'art. 73 o l\'art. 87.',
      '<strong>Prescrizione.</strong> Per le contravvenzioni punite con arresto o ammenda in alternativa, o con la sola ammenda, l\'' + d81(301, 'art. 301') + ' rinvia agli ' + D758(20).replace('art. 20 D.Lgs. 758/1994', 'artt. 20') + ' e ' + D758(21).replace('art. 21 D.Lgs. 758/1994', '21 del D.Lgs. 758/1994') + ': l\'organo di vigilanza impartisce una prescrizione con un termine non eccedente il tempo tecnicamente necessario, che "in nessun caso" può superare i sei mesi, salvo una sola proroga fino a ulteriori sei mesi per circostanze non imputabili al contravventore (art. 20, comma 1). Se adempite, siete ammessi a pagare in sede amministrativa, entro trenta giorni, una somma pari al quarto del massimo dell\'ammenda (art. 21, comma 2): nella riga INL dell\'ammenda da ' + eur(riv(2500)) + ' a ' + eur(riv(6400)) + ' il quarto del massimo è ' + QUARTO + ' euro. La prescrizione non riguarda le sanzioni amministrative dell\'art. 87, commi 4 e 7.']),
    p('Le conseguenze civili, assicurative e penali di un infortunio con un carrello e l\'eventuale sospensione dell\'attività non le abbiamo cercate: questa guida non le tratta.',
      fk(d81(87) + '; ' + d81(59) + '; ' + d81(60) + '; ' + d81(55) + '; ' + d81(301) + '; ' + D758(20) + '; ' + D758(21) + '; ' + d81(306) + '; ' + INL_NOTES))),

  ('Errori frequenti', ol([
    'Pensare che il "patentino" valga per ogni carrello: l\'abilitazione è per la tipologia usata nel modulo pratico (Accordo 2025, punto 8). Carrello industriale semovente, a braccio telescopico, telescopico rotativo e carrello con sollevamento di carichi sospesi e persone hanno moduli pratici distinti (8.3.4).',
    'Credere che il "patentino" sia una patente pubblica: è l\'attestato del corso, rilasciato dal soggetto formatore (Parte I, punto 6).',
    'Far guidare "solo un attimo" il titolare o un collega senza attestato: "uso" comprende ogni operazione connessa (art. 69, comma 1, lettera b) e l\'uso deve essere riservato a incaricati formati (art. 71, comma 7, lettera a).',
    'Dimenticare l\'aggiornamento dopo cinque anni: la funzione "non è esercitabile" finché non è completato (Parte III). Il ritardo, nei limiti di 10 anni, non fa perdere il credito del corso abilitante, ma nel frattempo il carrello non va guidato.',
    'Confondere abilitazione e verifica periodica: l\'abilitazione riguarda chi guida; la verifica periodica dell\'Allegato VII riguarda la macchina ed è prevista per i carrelli semoventi a braccio telescopico (verifica annuale), non per i carrelli frontali, che non compaiono nell\'elenco dell\'Allegato VII. Vedete ' + GATT + '.',
    'Noleggiare senza avere gli attestati dei guidatori: il noleggiatore deve acquisire la dichiarazione (art. 72, comma 2) e, se non lo fa, è punito lui (art. 87, comma 7); voi restate responsabili dell\'art. 71, comma 7.',
    'Pensare che per carroponte, carro raccogli frutta o caricatore per materiali ci sia ancora tempo: il termine dei 12 mesi è scaduto il 24 maggio 2026 (Parte VII).'])),

  ('Norme collegate', ul([
    '<strong>Attrezzature di lavoro.</strong> ' + GATT + ': la verifica periodica dei carrelli a braccio telescopico, il registro di controllo e le sanzioni dell\'art. 71.',
    '<strong>Formazione dei lavoratori.</strong> ' + GFOR + ': la formazione dei lavoratori, l\'aggiornamento, l\'Accordo 2025 in generale e il registro dell\'addestramento.',
    '<strong>DVR.</strong> ' + DVR + ': la valutazione deve comprendere l\'uso del carrello (viabilità, ricarica, pedoni).',
    '<strong>DUVRI e appalti (art. 26).</strong> ' + GDUV + ': se carrelli di imprese diverse lavorano nello stesso magazzino o nel vostro cantiere.',
    '<strong>Sorveglianza sanitaria.</strong> L\'' + d81(41) + ' dice che il medico competente la effettua "nei casi previsti dalla normativa vigente" (comma 1, lettera a). L\'Accordo non impone una visita ai carrellisti; tra gli argomenti del corso ci sono i rischi legati "allo stato di salute del guidatore" (8.3.4, punto 1.12). Se la valutazione dei rischi lo prevede, ne tiene conto il medico competente. Vedete ' + GSAN + '.'])),

  ('Fare l\'elenco degli operatori con Quickler', p(
    'L\'abilitazione la dà il soggetto formatore, ma l\'elenco di chi guida che cosa, con l\'attestato giusto e la scadenza dell\'aggiornamento, toccano a voi. Con Quickler la persona sul posto risponde per WhatsApp o Telegram alle domande della vostra scheda, con un messaggio vocale, un testo o una foto dell\'attestato. Il Record, una pagina con download in PDF e Word e un Link da condividere, conserva le risposte e le foto.',
    'Una lista di partenza, nostro modello e non di legge:'),
    ol(['Impresa, sede, data, chi compila.',
      'Elenco dei carrelli e delle altre attrezzature dell\'Allegato II: tipologia, matricola, dove si usano.',
      'Il corso è stato in presenza fisica? (Parte IV, punto 3.5)',
      'Data dell\'ultimo aggiornamento quinquennale di 4 ore di pratica e data prevista del prossimo. (Parte III, punto 6)',
      'Addestramento sul carrello aziendale fatto, da persona esperta, sul luogo di lavoro, scritto nel registro? (art. 37, comma 5)',
      'Il titolare o il dirigente che guida è formato e addestrato in modo specifico? (art. 69, comma 1, lettera e; art. 73, comma 4-bis)',
      'Attrezzature noleggiate senza operatore: dichiarazione di formazione consegnata al noleggiatore e attestazione di buono stato ricevuta? (art. 72, comma 2)',
      'Note, anomalie, azioni, data, firma.']),
    p('Quickler non inventa ciò che non è stato detto. Ogni modifica che fate nel resoconto compare anche nei download.',
      PRICE)),

  ('Cosa Quickler non fa', p(
    'Quickler non è un soggetto formatore, non rilascia attestati e non sostituisce il corso di abilitazione, l\'aggiornamento o l\'addestramento sul vostro carrello. Non verifica che un attestato sia autentico o che il corso sia stato fatto da un soggetto ammesso, non decide quale modulo serva a una persona e non dà consulenza legale. Vi aiuta a tenere in ordine l\'elenco degli operatori, le date e le copie degli attestati, e a fare e documentare il giro di controllo con il telefono, senza riscrivere quello che avete già detto e fotografato.')),

  ('Cosa i testi non dicono', p(
    'Per non farvi dare per certo ciò che non lo è: i testi letti non dicono da quando si conta il quinquennio per i carrelli, quante ore totali servano con il modulo 6, se l\'Accordo 2025 obblighi con le sue parole titolare e autonomi, che cosa succeda dopo oltre dieci anni senza aggiornamento, se i carrelli con operatore in piedi rientrino nelle definizioni, che cosa chiedano gli ispettori davanti a un carrello. Non abbiamo letto il D.M. 6 marzo 2013, l\'atto successivo sul repertorio dei soggetti formatori, l\'art. 35, comma 4, del D.Lgs. 81/2015, le circolari e gli interpelli del Ministero del lavoro (il sito non risponde al nostro server e non abbiamo aggirato nessun blocco), le ore dell\'Accordo 2012 e il Codice della strada.')),
 ],
 faq=[
  ('Serve davvero un patentino per guidare un carrello elevatore?', 'Sì. I carrelli elevatori semoventi con conducente a bordo sono nell\'elenco delle attrezzature per cui è richiesta una specifica abilitazione, che si ottiene con il corso e le verifiche (' + d81(73, 'art. 73, comma 5') + ' D.Lgs. 81/2008; ' + ACC_S + ', Allegato II e Parte II, punto 8).'),
  ('Il patentino lo rilascia la Motorizzazione o un altro ufficio pubblico?', 'No. È l\'attestato rilasciato dal soggetto formatore a chi ha frequentato e superato la verifica finale; il soggetto formatore può essere pubblico o privato (Accordo 2025, Parte I, punti 1 e 6; Parte II, punto 8).'),
  ('Quante ore dura il corso per un carrello elevatore frontale?', '12 ore: 8 di modulo teorico-tecnico e 4 di parte pratica per i carrelli industriali semoventi. Il 12 è la nostra somma dei due numeri del testo (Accordo 2025, Parte II, punto 8.3.4).'),
  ('E per il carrello a braccio telescopico o per quello rotativo?', '8 ore di teoria più 4 di pratica per ciascun tipo, e 8 ore di pratica se si fa il modulo per i tre tipi insieme (Accordo 2025, punto 8.3.4, moduli 3, 4 e 5).'),
  ('E se il carrello solleva persone con un cestello?', 'C\'è un modulo pratico dedicato di 6 ore per i carrelli destinati al sollevamento di carichi sospesi e di persone; chi lo fa non deve fare anche la formazione per PLE e gru mobili per condurre il carrello con quell\'accessorio. Il testo non dice se il modulo 6 si aggiunga ai moduli 2-5: chiedetelo al soggetto formatore (Accordo 2025, punto 8.3.4, modulo 6).'),
  ('Serve il patentino per il transpallet?', 'Le definizioni dell\'Allegato II parlano di veicoli "azionati da un operatore a bordo su sedile": un transpallet manuale o condotto da terra non rientra in quelle parole. Restano informazione, formazione e addestramento adeguati (art. 73, comma 1). Per i carrelli con operatore in piedi a bordo il testo non dice nulla di espresso: chiedete al soggetto formatore o all\'ASL.'),
  ('Il corso può essere fatto online?', 'No. Per gli operatori delle attrezzature dell\'art. 73, comma 5, formazione e aggiornamento sono consentiti solo in presenza fisica; videoconferenza sincrona ed e-learning sono "non consentita" (Accordo 2025, Parte IV, punto 3.5, pagg. 104 e 105). Solo la Provincia autonoma di Bolzano può sperimentare modalità diverse in progetti pilota, secondo l\'' + GU25 + '.'),
  ('Ogni quanto si rinnova?', 'Ogni cinque anni, con un aggiornamento di almeno 4 ore di parte pratica, in presenza, con prova pratica e colloquio (Parte III, punto 6; Parte IV, punto 6.3). Il punto 6 non dice da quale data si conti; per i corsi nuovi della Parte VII è la data di fine corso sull\'attestato.'),
  ('Posso guidare se l\'aggiornamento è scaduto?', 'No: quando la formazione è un titolo abilitativo, la funzione "non è esercitabile se non viene completato l\'aggiornamento previsto". Se lo completate in ritardo, entro i 10 anni, il credito del corso abilitante resta e potete tornare a guidare (Parte III, premessa).'),
    ('Il corso lo posso fare dove voglio?', 'Presso un soggetto formatore "istituzionale", "accreditato" con esperienza triennale documentata, o uno degli "altri soggetti" (fondi interprofessionali, organismi paritetici, associazioni sindacali comparativamente più rappresentative con i requisiti). Gli attestati di associazioni prive dei requisiti non sono validi (Parte I, punto 1).'),
    ('Il mio vecchio patentino fatto con l\'Accordo 2012 è ancora valido?', 'I percorsi formativi fatti in vigenza dell\'Accordo 2012 sono "fatti salvi": non serve rifare il corso, ma serve l\'aggiornamento quinquennale (Parte VII; Parte III, punto 6).'),
  ('Il corso per carrelli vale anche per PLE o gru?', 'No, salvo un caso: ogni attrezzatura ha un programma e un modulo pratico propri. L\'eccezione scritta è il modulo 6 dei carrelli, che dispensa dalla formazione PLE e gru mobili per condurre il carrello con l\'accessorio di sollevamento (Parte II, punto 8 e 8.3.4).'),
  ('Il datore di lavoro che guida il carrello deve avere l\'abilitazione?', 'Deve provvedere alla propria formazione e al proprio addestramento specifico, e la violazione è sanzionata (art. 69, comma 1, lettera e; art. 73, comma 4-bis; art. 87, comma 2, lettera c). Che la formazione specifica sia proprio il corso dell\'Accordo è la lettura prudente, ma l\'Accordo 2025 non nomina il datore di lavoro.'),
  ('Un lavoratore autonomo o un artigiano da solo deve avere l\'attestato?', 'Deve usare le attrezzature in conformità al Titolo III e può seguire i percorsi dell\'accordo; la violazione dell\'art. 21, comma 1, lettera a è punita dall\'art. 60. Il testo non dice in una riga che l\'abilitazione sia obbligatoria per lui (art. 21; art. 37, comma 8; art. 60, comma 1, lettera a).'),
  ('Chi paga il corso dei dipendenti?', 'Il datore di lavoro: la formazione dei lavoratori si fa in orario di lavoro e non può comportare oneri economici per loro (art. 37, comma 12). L\'Accordo 2025 non lo ripete, ma vale l\'art. 37.'),
  ('Posso fare io il corso ai miei dipendenti?', 'L\'Accordo 2025 consente al datore di lavoro di organizzare direttamente solo i corsi per lavoratori, preposti e dirigenti; per l\'abilitazione serve uno dei soggetti formatori elencati. L\'addestramento sul vostro carrello invece lo fate voi, con persona esperta (Parte I, punto 1; Parte II, punto 2; art. 37, comma 5).'),
  ('L\'abilitazione sostituisce la formazione dei lavoratori?', 'No: "non esaurisce gli obblighi di formazione, informazione e addestramento previsti dal Titolo III" (Parte II, punto 8). Per la formazione generale vedete ' + GFOR + '.'),
    ('Se noleggio un carrello senza operatore, che cosa devo dare al noleggiatore?', 'Una dichiarazione autocertificativa, vostra o del datore di lavoro, che attesti formazione e addestramento specifico di chi lo userà. Il noleggiatore la conserva per tutta la durata del noleggio e deve attestare il buono stato del carrello (art. 72, comma 2).'),
    ('Un minorenne può guidare il carrello?', 'L\'Allegato I della L. 977/1967 vieta agli adolescenti la "condotta ... di macchine operatrici semoventi con propulsione meccanica" e la "manovra degli apparecchi di sollevamento a trazione meccanica". La parola carrello non c\'è, ma è la lettura più naturale. Sono ammesse deroghe per formazione, sotto sorveglianza e, fuori dalle scuole, con autorizzazione (L. 977/1967, artt. 6 e 7, Allegato I, punto II, n. 23 e 27). Chiedete conferma scritta all\'Ispettorato o all\'ASL.'),
  ('Che differenza c\'è tra abilitazione e verifica periodica?', 'L\'abilitazione riguarda chi guida; la verifica periodica riguarda la macchina e vale solo per le attrezzature dell\'Allegato VII, fra cui il carrello semovente a braccio telescopico (annuale). Vedete ' + GATT + ' (art. 71, comma 11, e Allegato VII).'),
  ('Quali sanzioni rischio se faccio guidare un carrellista senza corso?', 'Arresto da tre a sei mesi o ammenda ' + base_(2500, 6400) + ' per la violazione dell\'art. 71, comma 7 (art. 87, comma 2, lettera c; ' + RIVAL_SHORT + '). Per i fatti dal 6 ottobre 2023 l\'ammenda applicata è ' + rv(2500, 6400) + ' (note INL 724 e 1201 del 2023).'),
    ('Che sanzione ha il noleggiatore che non chiede la dichiarazione?', 'Sanzione amministrativa ' + base_(750, 2700) + ' (art. 87, comma 7; ' + RIVAL_SHORT + '); per i fatti dal 6 ottobre 2023, ' + rv(750, 2700) + ' (note INL 724 e 1201).'),
  ('Il lavoratore che guida senza essere autorizzato è punito anche lui?', 'L\'art. 59 punisce il lavoratore che viola l\'art. 20, comma 2, lettere da b a i, tra cui non compiere manovre non di sua competenza e usare correttamente le attrezzature, con arresto fino a un mese o ammenda ' + base_(200, 600) + ' (' + RIVAL_SHORT + '). Se il caso concreto rientri lo decide l\'organo di vigilanza (art. 20, comma 2; art. 59, comma 1, lettera a).'),
  ('Come si supera il corso?', 'Con un questionario a risposta multipla con almeno il 70% di risposte esatte alla fine della parte teorica, poi una prova pratica finale per ogni modulo pratico con almeno 2 delle prove indicate. Serve aver frequentato almeno il 90% delle ore (punto 8.3.4, "Verifica"; Parte I, punto 3).'),
    ('Posso tenere l\'elenco degli operatori e le scadenze su WhatsApp o Telegram?', 'Sì. Con Quickler rispondete alle domande della scheda su WhatsApp o Telegram, con voce, testo o foto, e ricevete il resoconto in PDF o Word. Non sostituisce il corso, l\'aggiornamento o l\'addestramento, e non verifica gli attestati.'),
  ('Quanto costa Quickler?', PRICE),
 ])
