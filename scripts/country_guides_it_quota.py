# Italian law guide: lavori in quota, scale e ponteggi (D.Lgs. 81/2008, Titolo IV, Capo II, artt. 105-140), batch 5, 5 Dec 2026.
# Reviewed note: areas/website/country-notes/it-lavori-in-quota-ponteggi-pimus-art-107-140.md, review log it-l5-review-quota.md (log wins over note).
# Sources (read 5 Dec 2026 per the log): D.Lgs. 81/2008 vigente on Normattiva artt. 2, 15, 19, 21, 55, 56, 59, 60, 77, 89, 105-117, 122-140, 142, 145, 157, 159, 160
# and Allegati XVIII-XXIII; D.L. 159/2025 art. 5; D.Lgs. 106/2009 artt. 71, 81; D.Lgs. 208/2026 art. 23; Accordo 17 aprile 2025; INL notes 724 and 1201 of 2023.
# Sanction amounts: D.Lgs. 81/2008 through riv() (base printed, revalued pair computed; every pair matched to a row of the 1201 table by the gate).
from country_guides_it_common import base, d81, nrm, gl, il, DVR, PRICE, RIVAL, RIVAL_SHORT, INL724, INL1201, riv, eur, table, ul, ol, a
from country_guides_it_common import p as _p
def p(*ps): return _p(*[x for x in ps if x])

ACT = 'https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2008-04-09;81'
ALLEG = a(ACT, 'albero del D.Lgs. 81/2008 su Normattiva (voci Allegato XVIII, XIX, XX, XXI, XXII e XXIII)')
DL159 = nrm('stato:decreto.legge:2025-10-31;159~art5', 'art. 5 D.L. 159/2025')
D106_71 = nrm('stato:decreto.legislativo:2009-08-03;106~art71', 'art. 71 D.Lgs. 106/2009')
D106_81 = nrm('stato:decreto.legislativo:2009-08-03;106~art81', 'art. 81 D.Lgs. 106/2009')
D208 = nrm('stato:decreto.legislativo:2026-11-02;208~art23', 'art. 23 D.Lgs. 208/2026')
ACCORDO = a('https://www.statoregioni.it/media/owuphvgy/p-9-csr-atto-rep-n-59-17apr2025.pdf', 'Accordo del 17 aprile 2025 (Rep. atti n. 59/CSR)')
GCAN = gl('cantiere-notifica-preliminare-psc-pos', 'la nostra guida ai cantieri')
GDPI = gl('dpi-dispositivi-protezione-individuale-art-74-79', 'la nostra guida ai DPI')
GATT = gl('verifiche-attrezzature-di-lavoro-art-71', 'la nostra guida ai controlli delle attrezzature di lavoro')
GFOR = gl('formazione-sicurezza-lavoratori-art-37', 'la nostra guida alla formazione dei lavoratori')

def bs(lo, hi): return f'da {eur(lo)} a {eur(hi)} euro'
def rv(lo, hi): return f'da {eur(riv(lo))} a {eur(riv(hi))} euro'
# the gate matched these revalued pairs to the 1201 table; fail loudly if riv() ever disagrees
for lo, hi, x, y in [(2500, 6400, '3.559,60', '9.112,57'), (1000, 4800, '1.423,83', '6.834,44'), (500, 2000, '711,92', '2.847,69'),
                     (200, 600, '284,77', '854,30'), (400, 1200, '569,53', '1.708,61'), (200, 800, '284,77', '1.139,08')]:
    assert (eur(riv(lo)), eur(riv(hi))) == (x, y), (lo, hi)

GUIDE = base('lavori-in-quota-ponteggi-pimus-art-107-140',
 title='Lavori in quota e ponteggi: PiMUS, scale, verifiche e formazione | Quickler',
 desc='Lavori oltre 2 metri: scelta di ponteggi, scale e protezioni, PiMUS, documenti da tenere in cantiere, verifiche prima del montaggio e durante l\'uso, formazione e sanzioni (D.Lgs. 81/2008, Titolo IV, Capo II). Con esempio e 25 domande.',
 h1='Lavori in quota, scale e ponteggi: scelta delle attrezzature, verifiche, PiMUS e formazione per le piccole imprese.',
 lede='I lavori in quota, cioè con rischio di caduta da oltre 2 metri, riguardano non solo l\'edilizia ma anche manutentori, imbianchini, elettricisti, tetti e magazzini. Il PiMUS e i controlli del ponteggio sono documenti che l\'organo di vigilanza chiede in cantiere. Questa guida spiega, con l\'articolo accanto a ogni affermazione, cosa chiede il Capo II del Titolo IV del D.Lgs. 81/2008 (artt. 105-116 e 122-140), cosa tenere in cantiere e quali sanzioni sono previste. È una spiegazione, non una consulenza legale; la verifica sul testo vigente di Normattiva è del 5 dicembre 2026.',
 take=['Lavoro in quota è l\'attività che espone al rischio di caduta "da una quota posta ad altezza superiore a 2 m rispetto ad un piano stabile" (art. 107).',
  'Prima si scelgono le protezioni collettive (parapetti, reti), solo dopo quelle individuali (art. 111, comma 1, lettera a; art. 115).',
  'La scala a pioli come posto di lavoro in quota è ammessa solo se altre attrezzature non sono giustificate per il basso rischio, la breve durata o le caratteristiche del sito (art. 111, comma 3).',
  'In cantiere servono copia dell\'autorizzazione ministeriale con istruzioni e schemi del fabbricante e copia del PiMUS; sopra 20 metri o fuori schema serve un progetto firmato da ingegnere o architetto (art. 134, comma 1; art. 131, comma 6; art. 133).',
  'Montaggio e smontaggio del ponteggio avvengono sotto la diretta sorveglianza di un preposto e con lavoratori formati (art. 136, commi 6 e 7).',
  'Scale verticali permanenti: oggi la regola nuova dell\'art. 113, comma 2 vale per tutte, oltre 5 metri e con inclinazione oltre 75 gradi: gabbia o sistema anticaduta individuale.',
  'Il giro di controllo e le foto si possono registrare con Quickler su WhatsApp o Telegram.'],
 panels=[
  ('Cosa chiede la legge', ul([
    '<strong>Lavoro in quota:</strong> attività che espone al rischio di caduta "da una quota posta ad altezza superiore a 2 m rispetto ad un piano stabile" (' + d81(107, 'art. 107') + ').',
    '<strong>Prima il collettivo, poi l\'individuale:</strong> si scelgono protezioni collettive (parapetti, reti) e solo dopo quelle individuali (art. 111, comma 1, lettera a; art. 115).',
    '<strong>Scala a pioli</strong> come posto di lavoro in quota solo se altre attrezzature non sono giustificate per il basso rischio, la breve durata o le caratteristiche del sito (art. 111, comma 3).',
    '<strong>Ponteggio:</strong> in cantiere servono copia dell\'autorizzazione ministeriale con istruzioni e schemi del fabbricante e copia del PiMUS (piano di montaggio, uso e smontaggio) (art. 134, comma 1; art. 131, comma 6); sopra 20 metri o fuori schema serve un progetto firmato da ingegnere o architetto (art. 133).',
    '<strong>Montaggio e smontaggio</strong> sotto la diretta sorveglianza di un preposto e con lavoratori formati (art. 136, commi 6 e 7).',
    '<strong>Scale verticali permanenti:</strong> il D.L. 159/2025 ha sostituito l\'art. 113, comma 2 dal 31 ottobre 2025 (nel testo del decreto-legge la soglia era 2 metri; prima la gabbia era obbligatoria da 2,50 m per le scale oltre 5 metri); la legge di conversione dal 31 dicembre 2025 ha portato la soglia a 5 metri. Per le scale installate entro il 31 ottobre 2025 il nuovo comma 2 acquista efficacia dal 1 febbraio 2026. Oggi (dicembre 2026) vale per tutte: oltre 5 metri e inclinazione oltre 75 gradi, gabbia o sistema anticaduta individuale, scelti con la valutazione del rischio.'])),
  ('Chi è obbligato', ul([
    '<strong>Il datore di lavoro</strong> che fa eseguire lavori in quota (art. 111: "Il datore di lavoro ...") e che usa ponteggi (art. 136: PiMUS, formazione, preposto).',
    '<strong>Il preposto:</strong> sovrintende a montaggio e smontaggio (' + d81(123, 'art. 123') + ' e art. 136, comma 6) e verifica periodicamente il ponteggio (' + d81(137, 'art. 137') + ', comma 1, dopo la sostituzione di "responsabile di cantiere" con "preposto" ad opera dell\'' + D106_81 + ', comma 1).',
    '<strong>Il fabbricante del ponteggio:</strong> autorizzazione ministeriale e istruzioni (' + d81(131, 'art. 131') + ' e ' + d81(132, 'art. 132') + '); chi impiega ponteggi deve farsi dare copia (art. 131, comma 6).',
    '<strong>Campo di applicazione:</strong> le norme si applicano a costruzione, manutenzione, riparazione, demolizione e simili di opere fisse o temporanee, e "ai lavori in quota di cui al presente capo e ad in ogni altra attività lavorativa" (' + d81(105, 'art. 105') + '). Le esclusioni dell\'' + d81(106, 'art. 106') + ' (miniere, idrocarburi, lavori in mare) non valgono per "le sole disposizioni relative ai lavori in quota".',
    '<strong>Autonomi e imprese familiari:</strong> devono usare "idonee opere provvisionali in conformità alle disposizioni di cui al titolo IV" e i DPI (' + d81(21, 'art. 21') + ', comma 1, lettere a e b); sanzione: arresto fino a un mese o ammenda ' + bs(200, 600) + ' (' + d81(60, 'art. 60') + ', comma 1, lettera a; importo base, vedete il capitolo sulle sanzioni). Nel Capo II l\'' + d81(160, 'art. 160') + ', comma 1, lettera c punisce i lavoratori autonomi per gli artt. 124 (depositi sulle impalcature) e 138, commi 3 e 4 (gettare elementi dall\'alto, salire lungo i montanti) con la stessa pena.'])),
  ('Quando e ogni quanto', table(['Cosa', 'Quando', 'Base'], [
      ['PiMUS', 'redatto prima del montaggio (il ponteggio si monta "conformemente al Pi.M.U.S."), "nei lavori in quota"; tenuto in cantiere', 'art. 134 c. 1, art. 136 c. 1 e c. 6, Allegato XXII'],
      ['Verifica degli elementi prima di ogni montaggio', 'prima di ogni montaggio; "prima di reimpiegare elementi di ponteggi di qualsiasi tipo"', 'art. 112 c. 2, Allegato XIX parte 1'],
      ['Verifica del ponteggio durante l\'uso', '"ad intervalli periodici o dopo violente perturbazioni atmosferiche o prolungata interruzione di lavoro"', 'art. 137 c. 1'],
      ['Tempo atmosferico', 'lavori in quota solo se le condizioni non mettono in pericolo', 'art. 111 c. 7'],
      ['Autorizzazione ministeriale del ponteggio', 'rinnovo ogni dieci anni (obbligo del fabbricante)', 'art. 131 c. 5'],
      ['Aggiornamento montaggio ponteggi', 'ogni quattro anni, minimo 4 ore (3 pratiche)', 'Allegato XXI, ponteggi punto 6'],
      ['Aggiornamento lavori su funi', 'ogni cinque anni, minimo 8 ore (almeno 4 pratiche); preposti 4 ore ogni cinque anni', 'Allegato XXI, funi']]),
    p('L\'art. 137 non fissa un numero di giorni: dice "periodici". Una cadenza (per esempio settimanale) è nostra proposta.')),
  ('Cosa dice la legge, articolo per articolo', ul([
    '<strong>Art. 107 e art. 108-110:</strong> art. 107: lavoro in quota oltre 2 metri rispetto a un piano stabile. ' + d81(108, 'Art. 108') + ': viabilità nei cantieri (rinvio al punto 1 dell\'Allegato XVIII). ' + d81(110, 'Art. 110') + ': il transito sotto ponti sospesi, a sbalzo, scale aeree e simili va impedito con barriere o protetto.',
    '<strong>Art. 111, obblighi del datore di lavoro</strong> (' + d81(111, 'art. 111') + '):',
    '<strong>Comma 1:</strong> se i lavori temporanei in quota non possono essere eseguiti in sicurezza "a partire da un luogo adatto allo scopo", il datore sceglie attrezzature con "priorità alle misure di protezione collettiva rispetto alle misure di protezione individuale" e dimensioni adatte.',
    '<strong>Comma 2:</strong> sistema di accesso scelto in rapporto a frequenza, dislivello e durata; deve consentire l\'evacuazione.',
    '<strong>Comma 3:</strong> scala a pioli solo se altre attrezzature "non è giustificato a causa del limitato livello di rischio e della breve durata di impiego oppure delle caratteristiche esistenti dei siti che non può modificare".',
    '<strong>Comma 4:</strong> sistemi su fune solo se la valutazione dei rischi mostra che il lavoro è sicuro e un\'altra attrezzatura non è giustificata.',
    '<strong>Commi 5 e 6:</strong> dispositivi contro le cadute; l\'eliminazione temporanea di una protezione collettiva richiede "misure di sicurezza equivalenti ed efficaci" e il ripristino dopo.',
    '<strong>Comma 7:</strong> lavori solo con condizioni meteorologiche sicure.',
    '<strong>Comma 8:</strong> divieto di assumere e somministrare bevande alcoliche e superalcoliche ai lavoratori addetti "ai cantieri temporanei e mobili e ai lavori in quota". Il testo del 2008 diceva solo "lavori in quota"; le parole "cantieri temporanei e mobili e ai" le ha inserite l\'' + D106_71 + '.',
    '<strong>Art. 112 e 114:</strong> ' + d81(112, 'art. 112') + ': opere provvisionali "allestite con buon materiale ed a regola d\'arte" e conservate in efficienza; prima di reimpiegare elementi di ponteggi, verifica secondo l\'Allegato XIX. ' + d81(114, 'Art. 114') + ': posto di lavoro protetto da impalcato contro la caduta di materiali; posto di carico e argani delimitato.'])),
  ('Scale (art. 113)', ul([
    '<strong>Scale fisse</strong> (' + d81(113, 'art. 113') + ', comma 1) e <strong>scale verticali permanenti</strong> oltre 5 metri con inclinazione oltre 75 gradi (comma 2, testo in vigore dal 31-12-2025): in alternativa, in base alla valutazione del rischio, sistema di protezione individuale contro le cadute (art. 115) o gabbia di sicurezza. Pioli ad almeno 15 cm dalla parete; gabbia a non più di 60 cm dai pioli.',
    '<strong>Storia del comma 2:</strong> fino al 30-10-2025 le scale a pioli oltre 5 metri, fisse su pareti o con inclinazione oltre 75 gradi, dovevano avere "a partire da m 2,50 dal pavimento o dai ripiani" una gabbia metallica, o altre misure contro la caduta "per un tratto superiore ad un metro" se la gabbia era di intralcio. Dal 31-10-2025 il D.L. 159/2025 (art. 5, comma 1, lettera h) ha scritto il nuovo testo con soglia "2 metri"; dal 31-12-2025 la L. 198/2025 l\'ha portata a "5 metri" (Normattiva, art. 113 vigente al 15-11-2025 e oggi).',
    '<strong>Aggiornamento (65) di Normattiva:</strong> "Per le scale verticali permanenti installate entro il 31 ottobre 2025, le disposizioni di cui al comma 2 dell\'articolo 113 ... acquistano efficacia a decorrere dal 1° febbraio 2026" (D.L. 159/2025 art. 5, comma 1-bis).',
    '<strong>Scale portatili:</strong> comma 3 (antisdrucciolo alle estremità inferiori; ganci o appoggi in alto quando serve), comma 6 (sistemazione stabile), comma 7 (appoggio e presa sicuri in ogni momento), comma 8 (scale a innesto: massimo 15 metri, rompitratta oltre 8 metri, vigilanza da terra), comma 9 (scale doppie non oltre 5 metri, con catena), comma 10 (deroga per scale conformi all\'Allegato XX, vedete il capitolo "Cosa altro controllare").'])),
  ('Protezioni anticaduta e lavoro su fune (art. 115 e 116)', p(
    '<strong>Art. 115</strong> (' + d81(115, 'art. 115') + ', sostituito dal D.L. 159/2025, art. 5, comma 1, lettera i, dal 31-10-2025; le parole "in via prioritaria sono" dalla L. 198/2025, testo in vigore dal 31-12-2025): protezioni collettive prioritarie "parapetti" e "reti di sicurezza"; se non è possibile, DPI idonei (trattenuta, posizionamento, accesso su fune, arresto caduta), con priorità a trattenuta, posizionamento e funi rispetto all\'arresto caduta (comma 3); i sistemi con imbracatura vanno assicurati "a un punto di ancoraggio sicuro".',
    '<strong>Art. 116</strong> (' + d81(116, 'art. 116') + '): lavoro su fune con almeno due funi ancorate separatamente, imbracatura, programma di lavoro con piano di emergenza disponibile sul luogo, formazione teorico-pratica (Allegato XXI).')),
  ('Ponteggi: montanti, parapetti, sottoponte (art. 122-128 e 138)', ul([
    '<strong>Art. 122:</strong> nei lavori in quota, impalcature, ponteggi o altre opere provvisionali "conformemente ai punti 2, 3.1, 3.2 e 3.3 dell\'allegato XVIII" (' + d81(122, 'art. 122') + ').',
    '<strong>Art. 123:</strong> montaggio e smontaggio "sotto la diretta sorveglianza di un preposto ai lavori".',
    '<strong>Art. 125:</strong> montanti, ancoraggio ogni due piani e ogni due montanti, distanza massima 3,60 m salvo progetto (' + d81(125, 'art. 125') + ').',
    '<strong>Art. 126, comma 1:</strong> parapetti robusti su tutti i lati verso il vuoto per impalcati oltre 2 metri (' + d81(126, 'art. 126') + ').',
    '<strong>Art. 128:</strong> sottoponte non oltre 2,50 m, con eccezioni (ponti sospesi, torri di carico, ponti a sbalzo, "lavori di manutenzione e di riparazione di durata non superiore a cinque giorni") (' + d81(128, 'art. 128') + ').',
    '<strong>Misure del parapetto</strong> (Allegato XVIII, punto 2.1.5): corrente superiore a non meno di 1 metro dal piano di calpestio, tavola fermapiede alta non meno di 20 cm, luce verticale tra correnti e fermapiede non oltre 60 cm, applicati dalla parte interna dei montanti. Per i ponteggi metallici l\'art. 138, comma 5 ammette parapetto non inferiore a 95 cm e fermapiede non inferiore a 15 cm, e montanti che superano di almeno 1 metro l\'ultimo impalcato (invece di 1,20 m dell\'art. 125, comma 4).',
    '<strong>Art. 138:</strong> tavole fissate contro lo scivolamento, distacco dalla muratura non oltre 20 cm, vietato gettare dall\'alto gli elementi e salire o scendere lungo i montanti (' + d81(138, 'art. 138') + ').'])),
  ('Ponteggi: autorizzazione, progetto, PiMUS e verifiche (art. 131-137, 140, 142, 145)', ul([
    '<strong>Art. 131:</strong> costruzione e impiego dei ponteggi prefabbricati disciplinati da autorizzazione ministeriale per tipo; rinnovo ogni dieci anni; "Chiunque intende impiegare ponteggi deve farsi rilasciare dal fabbricante copia della autorizzazione" e delle istruzioni.',
    '<strong>Art. 133:</strong> progetto con calcolo e disegno esecutivo, firmato da ingegnere o architetto, per ponteggi "di altezza superiore a 20 metri" e per quelli per cui non sono disponibili gli schemi; copia in cantiere (' + d81(133, 'art. 133') + ').',
    '<strong>Art. 134, comma 1:</strong> in cantiere "copia della documentazione ... e copia del piano di montaggio, uso e smontaggio (Pi.M.U.S.), in caso di lavori in quota, i cui contenuti sono riportati nell\'allegato XXII". Le modifiche vanno subito riportate sul disegno (comma 2) (' + d81(134, 'art. 134') + ').',
    '<strong>Art. 136:</strong> PiMUS redatto "a mezzo di persona competente", "messo a disposizione del preposto addetto alla sorveglianza e dei lavoratori interessati"; due correnti per piano; stabilità; segnaletica sulle parti non pronte; montaggio sotto sorveglianza di un preposto, conformemente al PiMUS, con lavoratori formati (comma 6); contenuti della formazione teorico-pratica (comma 7); soggetti e durata nell\'Allegato XXI (comma 8) (' + d81(136, 'art. 136') + ').',
    '<strong>Art. 137, comma 1:</strong> il preposto verifica verticalità dei montanti, serraggio dei giunti, ancoraggi e controventi, "ad intervalli periodici o dopo violente perturbazioni atmosferiche o prolungata interruzione di lavoro".',
    '<strong>Art. 140:</strong> ponti su ruote a torre; ruote bloccate; ancoraggio ogni due piani, salvo ponti conformi all\'Allegato XXIII; non spostarli con persone o carichi sopra (eccetto quelli usati per le linee elettriche di contatto, comma 6) (' + d81(140, 'art. 140') + '). Allegato XXIII: deroga all\'ancoraggio se conformi alla UNI EN 1004, con certificazione delle prove di rigidezza di un laboratorio ufficiale, altezza non oltre 12 m all\'interno e 8 m all\'esterno, manuale del costruttore.',
    '<strong>Art. 142 e 145:</strong> armature provvisorie e disarmo (progetto di ingegnere o architetto per grandi opere; disarmo di quelle armature con lavoratori formati, "sotto la diretta sorveglianza del capo cantiere e sempre dopo che il direttore dei lavori ne abbia data l\'autorizzazione"): non sviluppati (' + d81(142, 'art. 142') + '; ' + d81(145, 'art. 145') + ').'])),
  ('Allegato XXII, contenuti minimi del PiMUS', p(
    'Dieci punti: dati del luogo; identificazione del datore di lavoro; squadra con preposto; identificazione del ponteggio; disegno esecutivo (progettista, sovraccarichi, appoggi e ancoraggi); progetto quando previsto; indicazioni generali (planimetria, controllo del piano di appoggio, tracciamento e verticalità, DPI e sistema di arresto caduta, attrezzature, linee elettriche aeree, ancoraggi, meteo, caduta di materiali); sequenze di montaggio, trasformazione e smontaggio passo dopo passo; regole d\'uso; verifiche prima del montaggio e durante l\'uso.')),
  ('Allegato XIX, verifiche dei ponteggi metallici fissi', p(
    'Premessa: "non essendo possibile stabilire una durata limite di vita del ponteggio" l\'utilizzatore esegue i controlli minimi prima di ogni montaggio (schede per telai prefabbricati, montanti e traversi, tubi e giunti) e durante l\'uso. Durante l\'uso, tra l\'altro: disegno conforme allo schema tipo e firmato dalla persona competente e tenuto in cantiere con il libretto dell\'autorizzazione; progetto per ponteggi oltre 20 metri o fuori schema; "documentazione dell\'esecuzione, da parte del preposto, dell\'ultima verifica del ponteggio"; calcolo di un ingegnere o architetto se sono montati teli o tabelloni; efficienza di parasassi, giunti, ancoraggi, verticalità, controventature, dispositivi di blocco degli impalcati e dei fermapiedi.')),
  ('Allegato XXI, formazione', p(
    '<strong>Ponteggi</strong> (art. 136, comma 8): percorso di 28 ore più prova finale (modulo giuridico 4 ore, tecnico 10 ore, pratico 14 ore); massimo 30 partecipanti; 1 docente ogni 5 allievi nelle prove pratiche (con 5 allievi o meno comunque 2 docenti); questionario intermedio superato con almeno il 70% di risposte esatte; assenze massimo 10 per cento; attestato con verifica dell\'apprendimento; aggiornamento ogni quattro anni, 4 ore di cui 3 tecnico-pratiche.',
    '<strong>Funi</strong> (art. 116, comma 4): massimo 20 partecipanti, 1 docente ogni 4 allievi; aggiornamento lavoratori ogni cinque anni, 8 ore di cui almeno 4 pratiche; preposti 4 ore ogni cinque anni. Programmi e ore del modulo base e dei moduli A e B per le funi sono in una tabella "in formato grafico" non letta. La formazione specifica "non è sostitutiva della formazione obbligatoria" dell\'art. 37.',
    'L\'' + ACCORDO + ' non riscrive l\'Allegato XXI: Normattiva lo stampa ancora in vigore dal 20-8-2009 (controllato sul PDF, pagine 1-145).')),
  ('Chi paga', p(
    'La partecipazione ai corsi "deve avvenire in orario di lavoro e non può comportare oneri economici per i lavoratori" (Allegato XXI, introduzione, che richiama l\'art. 37). Ponteggi, parapetti, reti e DPI: "Le misure relative alla sicurezza, all\'igiene ed alla salute durante il lavoro non devono in nessun caso comportare oneri finanziari per i lavoratori" (' + d81(15, 'art. 15') + ', comma 2, riletto il 5 dicembre 2026).')),
  ('PiMUS e registro dei controlli: cosa conservare (proposta, non obbligo)', p(
    'La legge impone che in cantiere ci siano: autorizzazione ministeriale e istruzioni, PiMUS, progetto e disegni quando richiesti (art. 133, 134). Nostra proposta di registro: data e ora del controllo, chi lo ha fatto (preposto), elementi guardati dalla lista dell\'Allegato XIX, anomalie e rimedio, foto, firma. L\'obbligo di scrivere i controlli periodici dell\'art. 137 non è nel testo letto: l\'Allegato XIX parla di "documentazione dell\'esecuzione ... dell\'ultima verifica".')),
  ('Esempio pratico', p(
    '<strong>Esempio inventato, nostro e illustrativo.</strong> Numeri e squadra inventati per l\'esempio.'),
    ol(['Un\'impresa edile di 8 persone rifà la facciata di una palazzina di 12 metri. Usa un ponteggio a telai prefabbricati di un fabbricante autorizzato.',
      'In cantiere ci sono la copia dell\'autorizzazione ministeriale e il libretto, il disegno esecutivo firmato dalla persona competente (altezza sotto 20 metri, schema tipo), e il PiMUS con i dieci punti dell\'Allegato XXII.',
      'Il montaggio avviene sotto la diretta sorveglianza del preposto, che ha l\'attestato di 28 ore del montaggio ponteggi; i 3 montatori sono formati (art. 136, commi 6 e 7).',
      'Prima del montaggio il preposto controlla gli elementi (Allegato XIX parte 1).',
      'Ogni mattina e dopo il vento forte controlla montanti, giunti, ancoraggi e controventi (art. 137) e registra data e esito.',
      'Gli intonacatori salgono con la scala interna del ponteggio, non con una scala a pioli appoggiata (art. 111, comma 3).'])),
  ('Competenza', p(
    'Norme nazionali. Vigilanza: non riletta per questa guida. Autorizzazioni dei ponteggi: Ministero del lavoro (art. 131: la legge scrive "Ministero del lavoro, della salute e delle politiche sociali", denominazione storica). Formazione: corsi di soggetti elencati nell\'Allegato XXI (Regioni e Province autonome, Ministero, ISPESL, associazioni di datori e lavoratori nell\'edilizia, organismi paritetici, scuole edili).')),
  ('Registri e conservazione', p(
    'Tempo di conservazione: non fissato nei testi letti per PiMUS e verifiche. Le copie vanno tenute "ed esibite, a richiesta degli organi di vigilanza" nei cantieri (art. 133 comma 3; art. 134 comma 1). Resto: nostra proposta.')),
  ('Sanzioni', p(
    'Per le violazioni del Capo II, il datore di lavoro e il dirigente sono puniti dall\'' + d81(159, 'art. 159, comma 2') + '. Per ogni violazione indichiamo l\'importo base scritto nel testo e, accanto, quello applicato oggi. Ogni coppia rivalutata corrisponde a una riga della tabella allegata alla nota INL n. 1201.',
    RIVAL),
    table(['Violazione', 'Base del testo', 'Dal 6 ottobre 2023'], [
      ['Lettera a): art. 111, comma 1, lettera a) e comma 6; art. 114, comma 1; art. 117, 118, 121, 122, 126, 128 comma 1; art. 145 commi 1 e 2; art. 148', 'arresto fino a sei mesi o ammenda ' + bs(2500, 6400), 'ammenda ' + rv(2500, 6400)],
      ['Lettera b): art. 108, 112, 119, 123, 125 commi 1-3, 127, 129 comma 1; art. 136 commi 1-6; art. 140 comma 3; art. 147 comma 1; 151 comma 1; 152 commi 1 e 2; 154', 'arresto da due a quattro mesi o ammenda ' + bs(1000, 4800), 'ammenda ' + rv(1000, 4800)],
      ['Lettera c): "violazione delle disposizioni del capo II del presente titolo non altrimenti sanzionate"', 'arresto sino a due mesi o ammenda ' + bs(500, 2000), 'ammenda ' + rv(500, 2000)]]),
    ul(['<strong>Lettera c.</strong> È la formula generale: le disposizioni del Capo II non elencate nelle lettere a e b (per esempio l\'art. 113 sulle scale, l\'art. 111, comma 1, lettera b, commi 2-5 e 7-8, l\'art. 115, l\'art. 116, l\'art. 131, comma 6, gli artt. 133, 134 e 137) ricadono lì in quanto "non altrimenti sanzionate". È la nostra lettura del testo dell\'art. 159: non abbiamo trovato altre norme sanzionatorie per questi articoli, ma non le abbiamo cercate in tutto l\'ordinamento.',
      '<strong>Lavoratori autonomi</strong> (art. 160, comma 1, lettera c): artt. 124 e 138, commi 3 e 4, arresto fino a un mese o ammenda ' + bs(200, 600) + ', dal 6 ottobre 2023 ' + rv(200, 600) + '. Soggetti dell\'art. 21 (autonomi, imprese familiari, artigiani): art. 21, comma 1, lettere a e b (opere provvisionali del Titolo IV e DPI), art. 60, comma 1, lettera a, stessa pena e stessi importi rivalutati.',
      '<strong>Preposto</strong> (' + d81(56, 'art. 56') + '): risponde per gli obblighi dell\'' + d81(19, 'art. 19') + '. Arresto fino a due mesi o ammenda ' + bs(400, 1200) + ' per l\'art. 19, comma 1, lettere a, c, e, f, f-bis (dal 6 ottobre 2023 ' + rv(400, 1200) + '); arresto fino a un mese o ammenda ' + bs(200, 800) + ' per le lettere b, d, g (' + rv(200, 800) + '). La lettera f-bis gli chiede, se rileva deficienze delle attrezzature o condizioni di pericolo, di interrompere se necessario l\'attività e segnalare subito.',
      '<strong>Lavoratori</strong> (' + d81(59, 'art. 59') + ', comma 1, lettera a): arresto fino a un mese o ammenda ' + bs(200, 600) + ' per l\'art. 20, comma 2, lettere b-i (' + rv(200, 600) + ').',
      '<strong>Data di applicazione.</strong> Le rivalutazioni valgono per le violazioni commesse dal 6 ottobre 2023 (nota INL 724). Valori presi dalla tabella 1201, coppie trovate riga per riga.',
      '<strong>Prescrizione</strong> dell\'organo di vigilanza per le contravvenzioni (D.Lgs. 758/1994): la spiega la guida ai DPI, tra le norme collegate.']),
    p('Fonti: ' + d81(159, 'art. 159') + '; ' + d81(160, 'art. 160') + '; ' + d81(56, 'art. 56') + '; ' + d81(59, 'art. 59') + '; ' + d81(60, 'art. 60') + '; ' + INL724 + ' e ' + INL1201 + '.')),
  ('Errori frequenti', ul([
    'Usare una scala a pioli perché è "più comoda" (art. 111, comma 3 lo limita).',
    'PiMUS copiato senza adattarlo al ponteggio reale (art. 136, comma 1: "in funzione della complessità del ponteggio scelto").',
    'Disegno esecutivo non firmato dalla persona competente, o ponteggio oltre 20 metri senza progetto.',
    'Montaggio senza preposto presente (art. 123, art. 136, comma 6).',
    'Nessuna prova di formazione specifica dei montatori (28 ore) e aggiornamento scaduto (quattro anni).',
    'Parapetto tolto "per un momento" senza misure equivalenti (art. 111, comma 6).',
    'Scale verticali permanenti oltre 5 metri senza gabbia o sistema anticaduta: per quelle installate entro il 31 ottobre 2025 la regola nuova vale dal 1 febbraio 2026 (aggiornamento (65)); per quelle installate dopo, valeva dalla posa (D.L. 159/2025 in vigore dal 31-10-2025). Oggi vale per tutte (art. 113, comma 2 in vigore dal 31-12-2025).'])),
  ('Cosa altro controllare', ul([
    'Titolo IV, altre norme: PSC e POS, notifica, patente a crediti (art. 27): vedete la guida ai cantieri tra le norme collegate.',
    'DPI contro le cadute, categoria III e addestramento: art. 77, comma 5 (guida ai DPI, tra le norme collegate).',
    'Attrezzature da verificare periodicamente (ponti sviluppabili, piattaforme di lavoro elevabili): art. 71 e Allegato VII (guida ai controlli delle attrezzature, tra le norme collegate).',
    'Allegato XVIII oltre ai punti 2.1.4.3 e 2.1.5 (parapetti), XX sezione B (laboratori): non sviluppati qui. Allegato XX, sezione A: deroga dell\'art. 113, comma 10 per scale portatili costruite secondo la UNI EN 131 parti 1 e 2, con certificazioni di un laboratorio ufficiale e libretto (descrizione, impiego, manutenzione, estremi delle prove, dichiarazione di conformità).',
    'Coperture e lucernari, linee elettriche aeree (art. 117, richiamato dall\'Allegato XXII): non letti.',
    'Norme tecniche UNI EN 12810, 12811, 74 (art. 131, comma 3) e UNI EN 131 per le scale: a pagamento, non lette.',
    'Regole regionali sulle linee vita e sui dispositivi di ancoraggio in copertura: non lette.'])),
  ('Norme collegate', ul([
    '<strong>Cantieri</strong> (notifica preliminare, PSC, POS, patente a crediti, art. 27): ' + GCAN + '.',
    '<strong>DPI</strong> contro le cadute (art. 77, comma 5): ' + GDPI + '.',
    '<strong>Controlli delle attrezzature di lavoro</strong> (art. 71 e Allegato VII): ' + GATT + '.',
    '<strong>Formazione dei lavoratori</strong> (art. 37; la formazione sui ponteggi non la sostituisce): ' + GFOR + '.'])),
  ('Come lo registrate con Quickler', p(
    'La persona sul lavoro risponde alle domande per WhatsApp o Telegram; il Record (una pagina con download PDF e Word e un Link condivisibile) conserva le risposte e le foto. Per il ponteggio il Record può raccogliere: cantiere, ponteggio (tipo e fabbricante), documenti presenti (autorizzazione, PiMUS, disegno, progetto), controlli dell\'Allegato XIX durante l\'uso (montanti, giunti, ancoraggi, controventi, parapetti, fermapiedi, parasassi), meteo, anomalie con foto, preposto. Per la scala portatile: tipo, condizioni, appoggio, antisdrucciolo, uso giustificato. Le domande seguenti sono il modello della lista di controllo.',
    PRICE),
    ol(['Il lavoro supera i 2 metri?',
      'Il lavoro poteva essere fatto da un luogo sicuro?',
      'Protezione collettiva o individuale? Perché?',
      'Scala a pioli: perché non altra attrezzatura?',
      'Copia dell\'autorizzazione ministeriale e libretto in cantiere?',
      'PiMUS presente e firmato?',
      'Altezza oltre 20 metri o fuori schema: progetto firmato?',
      'Chi è il preposto del montaggio?',
      'Attestati di formazione dei montatori e aggiornamento?',
      'Data e esito dell\'ultima verifica?',
      'Verifica dopo vento forte o fermo lavori?',
      'Due correnti per piano, parapetti, fermapiedi?',
      'Sottoponte dove richiesto?',
      'Ancoraggi ogni due piani e due montanti?',
      'Meteo valutato prima di salire?'])),
  ('Cosa Quickler non fa', p(
    'Quickler non redige il PiMUS, non firma il disegno esecutivo, non progetta il ponteggio e non verifica di persona montanti, giunti e ancoraggi. Raccoglie risposte e foto di chi fa il giro e le ordina nel Record. Ciò che non abbiamo potuto confermare: l\'Allegato XVIII oltre ai punti 2.1.4.3 e 2.1.5 e l\'Allegato XX sezione B; i programmi e le ore dei moduli per i corsi su fune (tabella in formato grafico dell\'Allegato XXI); i requisiti della "persona competente" dell\'art. 136, comma 1 (il decreto non la definisce e prassi e circolari non sono state lette); le sanzioni degli articoli 113, 115, 116, 133, 134 e 137 fuori dalla formula generale dell\'art. 159, comma 2, lettera c (altre norme fuori dal Titolo IV non cercate); gli obblighi regionali e le norme UNI.')),
  ('Fonti', ul([
    '<strong>D.Lgs. 81/2008</strong> sul testo vigente di Normattiva, riletto il 5 dicembre 2026: ' + d81(2, 'art. 2') + ', ' + d81(15, 'art. 15') + ', ' + d81(19, 'art. 19') + ', ' + d81(21, 'art. 21') + ', ' + d81(56, 'art. 56') + ', ' + d81(59, 'art. 59') + ', ' + d81(60, 'art. 60') + ', ' + d81(77, 'art. 77') + ', ' + d81(89, 'art. 89') + '.',
    '<strong>Capo II del Titolo IV:</strong> ' + ', '.join(d81(n, f'art. {n}') for n in [105, 106, 107, 108, 110, 111, 112, 113, 114, 115, 116, 117]) + '.',
    '<strong>Ponteggi e opere provvisionali:</strong> ' + ', '.join(d81(n, f'art. {n}') for n in [122, 123, 124, 125, 126, 127, 128, 129, 131, 132, 133, 134, 136, 137, 138, 140, 142, 145]) + '.',
    '<strong>Sanzioni:</strong> ' + d81(157, 'art. 157') + ', ' + d81(159, 'art. 159') + ', ' + d81(160, 'art. 160') + '.',
    '<strong>Allegati XVIII, XIX, XX, XXI, XXII e XXIII:</strong> ' + ALLEG + ' (XX in vigore dal 15-5-2008, gli altri dal 20-8-2009).',
    '<strong>D.L. 159/2025:</strong> ' + DL159 + ' (il comma 1-bis è riportato nell\'aggiornamento (65) dell\'art. 113).',
    '<strong>D.Lgs. 106/2009:</strong> ' + D106_71 + ' (art. 111, comma 8) e ' + D106_81 + ' (art. 137, comma 1).',
    '<strong>D.Lgs. 208/2026:</strong> ' + D208 + ' (in vigore dal 2-12-2026: tocca solo gli artt. 2, 15 comma 1 e 35, non il Capo II).',
    '<strong>Formazione:</strong> ' + ACCORDO + ' (non riscrive l\'Allegato XXI).',
    '<strong>Importi rivalutati:</strong> ' + INL1201 + ' (e ' + INL724 + ').'])),
 ],
 faq=[
  ('Da quale altezza si parla di lavoro in quota?', 'Oltre 2 metri rispetto a un piano stabile (' + d81(107, 'art. 107') + ').'),
  ('Una scala a pioli è vietata?', 'No, ma solo se altre attrezzature "non è giustificato" per rischio basso, breve durata o caratteristiche del sito (' + d81(111, 'art. 111') + ', comma 3).'),
  ('Cos\'è il PiMUS?', 'Il piano di montaggio, uso e smontaggio del ponteggio (' + d81(134, 'art. 134') + ' e ' + d81(136, 'art. 136') + '; contenuti in Allegato XXII).'),
  ('Chi redige il PiMUS?', 'Il datore di lavoro lo fa redigere "a mezzo di persona competente" (art. 136, comma 1). Il decreto non definisce "persona competente" (nessuna voce negli artt. 2 e 89); la stessa persona firma il disegno esecutivo quando non serve il calcolo (Allegato XXII, punto 5; Allegato XIX, parte 2).'),
  ('Serve sempre il PiMUS?', 'L\'art. 134 lo richiede "in caso di lavori in quota" per i cantieri con ponteggi; l\'art. 136, comma 1, "nei lavori in quota". Per altri lavori in quota senza ponteggio il testo letto non lo chiede.'),
  ('Quando serve il progetto di un ingegnere?', 'Per ponteggi oltre 20 metri, o senza schemi nella relazione di calcolo, o opere provvisionali di notevole importanza (' + d81(133, 'art. 133') + ', comma 1); distanza dei montanti oltre 3,60 m (' + d81(125, 'art. 125') + ', comma 5).'),
  ('Chi può montare un ponteggio?', 'Lavoratori con formazione adeguata e mirata, sotto sorveglianza di un preposto (art. 136, comma 6).'),
  ('Quante ore dura il corso per montatori?', '28 ore più prova finale (Allegato XXI).'),
  ('Ogni quanto si aggiorna?', 'Ogni quattro anni, minimo 4 ore (Allegato XXI, ponteggi). Per le funi ogni cinque anni.'),
  ('Chi controlla il ponteggio ogni giorno?', 'L\'' + d81(137, 'art. 137') + ' attribuisce al preposto la verifica "ad intervalli periodici"; la frequenza non è nel testo.'),
  ('Dopo il vento forte devo ricontrollare?', 'Sì: art. 137, comma 1 ("dopo violente perturbazioni atmosferiche").'),
  ('Posso riusare i tubi di un vecchio ponteggio?', 'Prima va fatta la verifica dell\'Allegato XIX (' + d81(112, 'art. 112') + ', comma 2).'),
  ('Il ponteggio ha una "scadenza"?', 'L\'Allegato XIX dice che non è possibile stabilire una durata limite di vita; l\'autorizzazione ministeriale del tipo si rinnova ogni dieci anni (' + d81(131, 'art. 131') + ', comma 5), ed è un obbligo del fabbricante.'),
  ('Servono i parapetti sempre?', 'Su impalcati, ponti di servizio, passerelle e andatoie oltre 2 metri sì, su tutti i lati verso il vuoto (' + d81(126, 'art. 126') + ', comma 1). Misure: almeno 1 metro e fermapiede di almeno 20 cm (Allegato XVIII, punto 2.1.5); per i ponteggi metallici almeno 95 cm e 15 cm (' + d81(138, 'art. 138') + ', comma 5).'),
  ('Reti di sicurezza o imbracatura?', 'Prima le protezioni collettive (parapetti, reti); l\'imbracatura quando non è possibile (' + d81(115, 'art. 115') + ').'),
  ('L\'arresto caduta è la scelta migliore?', 'Per l\'art. 115, comma 3, è prioritario scegliere trattenuta, posizionamento o funi rispetto all\'arresto caduta.'),
  ('Cosa cambia per le scale fisse verticali?', 'Prima serviva la gabbia metallica da 2,50 m. Ora, oltre 5 metri e con inclinazione oltre 75 gradi, gabbia o sistema anticaduta individuale in alternativa, secondo la valutazione del rischio (' + d81(113, 'art. 113') + ', comma 2: D.L. 159/2025 dal 31-10-2025 con soglia 2 metri, soglia 5 metri dal 31-12-2025). Per quelle installate entro il 31-10-2025 vale dal 1-2-2026: oggi vale per tutte.'),
  ('Quanto può essere lunga una scala a innesto?', 'Fino a 15 metri, con eccezioni; oltre 8 metri il rompitratta (art. 113, comma 8).'),
  ('Posso lavorare in quota se piove?', 'Solo se le condizioni meteorologiche non mettono in pericolo (art. 111, comma 7).'),
  ('Alcol?', 'Vietato assumere e somministrare bevande alcoliche e superalcoliche ai lavoratori addetti ai cantieri temporanei e mobili e ai lavori in quota (art. 111, comma 8).'),
  ('Il lavoro su fune (acrobatici) è permesso?', 'Solo se la valutazione mostra sicurezza e altre attrezzature non sono giustificate (art. 111, comma 4); con due funi, programma e formazione (' + d81(116, 'art. 116') + ').'),
  ('Chi risponde se manca il PiMUS?', 'Il datore di lavoro e il dirigente (' + d81(159, 'art. 159') + ', comma 2). Il PiMUS lo fa redigere il datore di lavoro (art. 136, comma 1), e l\'art. 136, commi 1-6 è nella lettera b: arresto da due a quattro mesi o ammenda da 1.000 a 4.800 euro (' + RIVAL_SHORT + '). Per la copia non tenuta in cantiere (art. 134, comma 1) la nostra lettura è la lettera c, la formula generale delle disposizioni "non altrimenti sanzionate".'),
  ('Il corso del montaggio sostituisce la formazione generale?', 'No (Allegato XXI, introduzione).'),
  ('Va bene il PiMUS "generico" per tutti i cantieri?', 'L\'art. 136, comma 1 ammette "un piano di applicazione generalizzata integrato da istruzioni e progetti particolareggiati per gli schemi speciali".'),
  ('Dove tengo i documenti?', 'In cantiere, a disposizione degli organi di vigilanza (art. 133, comma 3; art. 134, comma 1).'),
 ])

# problem/solve (17 Dec 2026): Philip 11:52 and 12:10, every guide explains how Quickler solves the issue.
GUIDE['problem'] = {"eyebrow": "Il problema", "heading": "Autorizzazione e PiMUS in cantiere, mostrabili a richiesta", "html": "<p>In cantiere servono la copia dell'autorizzazione ministeriale con le istruzioni del fabbricante e il PiMUS, da tenere «ed esibite, a richiesta degli organi di vigilanza» (art. 133, comma 3; art. 134, comma 1). Il montaggio avviene sotto la diretta sorveglianza di un preposto (art. 136, comma 6). I testi letti non fissano un tempo di conservazione per PiMUS e verifiche.</p>"}
GUIDE['solve'] = {"eyebrow": "Come lo risolve Quickler", "heading": "Un Registro per ponteggio, con controlli e foto", "html": "<ol><li><strong>Preparate il Check una volta sola.</strong> Costruitelo dalla vostra lista di controllo del ponteggio. Domande: cantiere e tipo di ponteggio, autorizzazione ministeriale e PiMUS in cantiere, preposto presente al montaggio, controllo degli elementi prima del montaggio, parapetti.</li><li><strong>Inviatelo alla persona giusta.</strong> Inviatelo ora al preposto, oppure ripetetelo nei giorni che scegliete, per esempio ogni settimana finché il ponteggio resta montato. Chi non ha risposto viene sollecitato su WhatsApp, e i vostri responsabili ricevono un'e-mail quando parte il sollecito.</li><li><strong>La persona sul posto risponde su WhatsApp o Telegram.</strong> Fa il giro e risponde con un messaggio vocale, un testo o una foto per ogni punto. Dopo ogni messaggio Quickler mostra ciò che non ha ancora detto. Nulla viene archiviato finché non dice «Fatto».</li><li><strong>Il Registro conserva le risposte.</strong> Ogni controllo ha la sua data, la foto dell'autorizzazione e del PiMUS dove sono tenuti, chi ha risposto e quando. Un «No» su uno di questi punti può andare nell'Elenco da fare secondo la vostra regola.</li><li><strong>Consegnatelo.</strong> Condividete il Link, che si apre senza accesso, oppure scaricate il Registro in PDF o Word da tenere in cantiere con le copie.</li></ol><p>Ciò che fa risparmiare è la stesura. Un cliente ha misurato la propria dopo una visita in cantiere: da 1 a 2 ore alla scrivania a 12-22 minuti per controllare e inviare. Quickler registra ciò che il vostro team gli dice. Non redige il PiMUS, non firma il disegno esecutivo, non progetta il ponteggio e non verifica di persona montanti, giunti e ancoraggi.</p>"}
