# Italian law guide: videoterminali (D.Lgs. 81/2008, artt. 172-178, Allegato XXXIV), batch 4, 5 Dec 2026.
# Reviewed note: areas/website/country-notes/it-videoterminali-art-172-178.md, review log it-l4-review-vdt.md (the log wins where they differ).
# Sources (read 5 Dec 2026 per the log): D.Lgs. 81/2008 vigente on Normattiva (act updated 14/11/2026) artt. 3, 18, 25, 28, 29, 41, 55, 172-179, 301, 306,
# Allegato XXXIV; G.U. S.O. n. 142/L to G.U. n. 180 of 5-8-2009 (D.Lgs. 106/2009 artt. 95, 96, 149); L. 81/2017 artt. 18, 22; L. 34/2026 art. 11;
# D.Lgs. 758/1994 artt. 20, 21, 24; INL notes 724 and 1201 of 2023. The note's claims table is not printed.
# Sanction amounts: D.Lgs. 81/2008 through riv() (base printed, revalued pair computed).
from decimal import Decimal as _D, ROUND_HALF_UP as _H
from country_guides_it_common import base, d81, nrm, gl, il, DVR, PRICE, RIVAL, RIVAL_SHORT, INL724, INL1201, riv, eur, table, ul, ol, a
from country_guides_it_common import p as _p
def p(*ps): return _p(*[x for x in ps if x])
def bs(lo, hi): return f'da {eur(lo)} a {eur(hi)} euro'
def rv(lo, hi): return f'da {eur(riv(lo))} a {eur(riv(hi))} euro'
def q4(hi): return eur((riv(hi) / 4).quantize(_D('0.01'), _H))

L81 = lambda n, label: nrm(f'stato:legge:2017-05-22;81~art{n}', label)
L34 = nrm('stato:legge:2026-03-11;34~art11', 'art. 11 L. 34/2026')
L34S = nrm('stato:legge:2026-03-11;34~art11', 'L. 11 marzo 2026, n. 34, art. 11')
D758 = nrm('stato:decreto.legislativo:1994-12-19;758~art21', 'artt. 20 e 21 D.Lgs. 758/1994')
D758_20 = nrm('stato:decreto.legislativo:1994-12-19;758~art20', 'art. 20')
ALL34 = a('https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2008-04-09;81', 'Allegato XXXIV su Normattiva')
GU = a('https://www.gazzettaufficiale.it/eli/gu/2009/08/05/180/so/142/sg/pdf', 'Supplemento ordinario n. 142/L alla G.U. n. 180 del 5 agosto 2009')
GDVR = DVR
GSAN = gl('sorveglianza-sanitaria-medico-competente-art-41', 'la nostra guida alla sorveglianza sanitaria')
GFOR = gl('formazione-sicurezza-lavoratori-art-37', 'la nostra guida alla formazione dei lavoratori')
GMMC = gl('movimentazione-manuale-dei-carichi-art-167-171', 'la nostra guida alla movimentazione manuale dei carichi')
GRUM = gl('rumore-e-vibrazioni-art-187-205', 'la nostra guida a rumore e vibrazioni')
GDPI = gl('dpi-dispositivi-protezione-individuale-art-74-79', 'la nostra guida ai DPI')

C7BIS = ('per il lavoro agile "in ambienti di lavoro che non rientrano nella disponibilità giuridica del datore di lavoro", gli obblighi di sicurezza compatibili, '
         '"in particolare di quelli che attengono all\'utilizzo dei videoterminali", sono assolti con la consegna di quella informativa scritta almeno annuale')

GUIDE = base('videoterminali-art-172-178',
 title='Videoterminali: pause, postazione e visite, art. 172-178 D.Lgs. 81/2008 | Quickler',
 desc='Chi lavora al computer: chi è "lavoratore videoterminalista" (20 ore a settimana), pausa di 15 minuti ogni 120, requisiti della postazione, visita medica ogni 2 o 5 anni, occhiali, lavoro a distanza e sanzioni.',
 h1='Videoterminali: la postazione, le pause, le visite e il lavoro da casa, come li chiede la legge.',
 lede='Se in ufficio qualcuno lavora al computer per ore, il datore di lavoro deve valutare la postazione, organizzarla secondo l\'Allegato XXXIV, dare le pause, far fare le visite al medico competente e informare e formare. Questa guida spiega, con l\'articolo accanto a ogni affermazione, cosa dicono gli articoli 172-178 del D.Lgs. 81/2008, compreso l\'obbligo di informativa sul lavoro agile entrato in vigore il 7 aprile 2026. È una spiegazione, non una consulenza legale.',
 take=['Il Titolo VII riguarda le attività con attrezzature munite di videoterminali (art. 172); "lavoratore" è chi le usa "in modo sistematico o abituale, per venti ore settimanali, dedotte le interruzioni" (art. 173, comma 1, lettera c).',
  'Analizzate i posti di lavoro (vista, postura, fatica, ergonomia) quando fate la valutazione dei rischi e organizzateli secondo l\'Allegato XXXIV (art. 174).',
  'Pausa: se il contratto collettivo non dice altro, quindici minuti ogni centoventi minuti di applicazione continuativa (art. 175, comma 3).',
  'Visita medica: ogni cinque anni, ogni due per gli idonei con prescrizioni o limitazioni e per chi ha compiuto 50 anni, salvo frequenza diversa del medico competente (art. 176, comma 3).',
  'Occhiali a vostre spese solo se servono "dispositivi speciali di correzione visiva" (art. 176, comma 6).',
  'Lavoro agile fuori dai locali: informativa scritta almeno annuale al lavoratore e al RLS, con sanzione dal 7 aprile 2026 (art. 3, comma 7-bis; art. 55, comma 5, lettera c).',
  'Pause, visite e posto di lavoro si possono registrare con Quickler su WhatsApp o Telegram.'],
 panels=[
  ('Cosa chiede la legge', p(
    'Il Titolo VII del D.Lgs. 81/2008 si applica "alle attività lavorative che comportano l\'uso di attrezzature munite di videoterminali" (' + d81(172, 'art. 172') + '). Sono escluse (comma 2): i posti di guida, i sistemi di bordo, i sistemi destinati al pubblico, le macchine calcolatrici, i registratori di cassa e le attrezzature munite di un piccolo dispositivo di visualizzazione dei dati o delle misure, e la videoscrittura senza schermo separato. In sintesi:'),
    ul(['<strong>Analisi dei posti.</strong> All\'atto della valutazione dei rischi dell\'art. 28 il datore di lavoro analizza i posti di lavoro con riguardo ai rischi per la vista e per gli occhi, ai problemi di postura e di affaticamento fisico o mentale, alle condizioni ergonomiche e di igiene ambientale (' + d81(174, 'art. 174') + ', comma 1).',
      '<strong>Misure e postazione.</strong> Le misure appropriate tengono conto "della somma ovvero della combinazione della incidenza dei rischi riscontrati"; i posti sono organizzati in conformità ai requisiti minimi dell\'Allegato XXXIV (art. 174, commi 2 e 3).',
      '<strong>Pause.</strong> Il lavoratore ha diritto a una interruzione dell\'attività con pause o cambio di attività (' + d81(175, 'art. 175') + ').',
      '<strong>Sorveglianza sanitaria</strong> con particolare riferimento ai rischi per la vista e per l\'apparato muscolo-scheletrico (' + d81(176, 'art. 176') + ').',
      '<strong>Informazione e formazione</strong> sulle misure applicabili al posto di lavoro (' + d81(177, 'art. 177') + ').']),
    p('Il Titolo VII non istituisce un registro: la valutazione sta nel DVR, la prova di informazione e formazione serve a voi (art. 177), le cartelle sanitarie sono del medico competente. Per il DVR vedete ' + DVR + '.')),
  ('Chi è obbligato', p(
    'Sono obbligati il datore di lavoro e il dirigente: le sanzioni dell\'' + d81(178, 'art. 178') + ' colpiscono loro. Il medico competente fa la sorveglianza sanitaria e classifica i lavoratori secondo l\'art. 41, comma 6 (art. 176, comma 2).'),
    p('<strong>Chi è il "lavoratore" del Titolo VII.</strong> Per l\'' + d81(173, 'art. 173') + ', comma 1, lettera c, è "il lavoratore che utilizza un\'attrezzatura munita di videoterminali, in modo sistematico o abituale, per venti ore settimanali, dedotte le interruzioni di cui all\'articolo 175". Le venti ore si contano quindi al netto delle pause. Il videoterminale è "uno schermo alfanumerico o grafico a prescindere dal tipo di procedimento di visualizzazione utilizzato"; il posto di lavoro comprende attrezzature, software, accessori, telefono, sedia, piano di lavoro e "l\'ambiente di lavoro immediatamente circostante" (lettere a e b).',
      '<strong>Chi usa il computer meno di venti ore.</strong> Non è "lavoratore" ai sensi dell\'art. 173; la valutazione e le misure su un posto con videoterminale restano da fare (art. 174; seconda parte nostra lettura). Che pause e sorveglianza valgano per chi arriva alle venti ore settimanali nette o le supera, e non per chi resta sotto, è una nostra lettura di "per venti ore settimanali" (letto come "venti ore o più"): non confermata.')),
  ('Quando e ogni quanto', table(['Momento', 'Regola', 'Base'], [
      ['Valutazione', '"All\'atto della valutazione del rischio di cui all\'articolo 28"', 'art. 174, c. 1'],
      ['Prima di adibire il lavoratore', 'visita medica preventiva, anche preassuntiva (sorveglianza dell\'art. 41, richiamata dall\'art. 176, c. 1)', 'art. 41, c. 2, lett. a'],
      ['Pause', 'contratto collettivo, anche aziendale; in assenza 15 minuti ogni 120 di applicazione continuativa', 'art. 175, c. 2 e 3'],
      ['Visite di controllo', 'biennale per idonei con prescrizioni o limitazioni e per chi ha 50 anni compiuti; quinquennale negli altri casi; diversa se la decide il medico competente', 'art. 176, c. 3'],
      ['Inidoneità temporanea', 'il medico stabilisce il termine della visita successiva', 'art. 176, c. 4'],
      ['Visita su richiesta', 'secondo l\'art. 41, c. 2, lett. c: se il medico competente la ritiene correlata ai rischi professionali o alle condizioni di salute', 'art. 176, c. 5'],
      ['Lavoro agile', 'informativa scritta al lavoratore e al RLS "con cadenza almeno annuale"', 'art. 3, c. 7-bis; L. 81/2017, art. 22, c. 1'],
      ['Cambio di software o mansione', 'si tiene conto dei fattori dell\'Allegato XXXIV, punto 3', 'Allegato XXXIV, pt. 3']]),
    p('Per l\'art. 41 vedete ' + GSAN + '.')),
  ('Cosa dice la legge, articolo per articolo', ul([
    '<strong>Art. 172:</strong> campo di applicazione ed esclusioni (comma 2, lettere a-e), già visti.',
    '<strong>Art. 173:</strong> definizioni di videoterminale, posto di lavoro e lavoratore (venti ore settimanali).',
    '<strong>Art. 174:</strong> analisi dei posti con riguardo a vista, postura e affaticamento, condizioni ergonomiche e igiene ambientale; misure appropriate "tenendo conto della somma ovvero della combinazione" dei rischi; posti organizzati secondo l\'Allegato XXXIV.',
    '<strong>Art. 175:</strong> diritto alle interruzioni; modalità dal contratto collettivo anche aziendale; in assenza, 15 minuti ogni 120 di applicazione continuativa; modalità temporanee individuali se il medico competente ne evidenzia la necessità; interruzioni non cumulabili "all\'inizio ed al termine dell\'orario di lavoro"; i tempi di attesa della risposta del sistema non contano come pausa e sono tempo di lavoro se il lavoratore non può lasciare il posto; la pausa è "parte integrante dell\'orario di lavoro" e non è riassorbibile in riduzioni dell\'orario.',
    '<strong>Art. 176:</strong> sorveglianza sanitaria con particolare riferimento a vista e apparato muscolo-scheletrico; classificazione dell\'art. 41, comma 6; periodicità (comma 3: "biennale per i lavoratori classificati come idonei con prescrizioni o limitazioni e per i lavoratori che abbiano compiuto il cinquantesimo anno di età; quinquennale negli altri casi", "salvi i casi particolari che richiedono una frequenza diversa stabilita dal medico competente"); visita su richiesta; occhiali. Quando l\'esito delle visite ne evidenzia la necessità e non è possibile usare i dispositivi normali di correzione, il datore di lavoro "fornisce a sue spese" i dispositivi speciali di correzione visiva (comma 6).',
    '<strong>Art. 177:</strong> informazione sulle misure applicabili al posto di lavoro, sulle modalità di svolgimento dell\'attività e sulla protezione degli occhi e della vista; formazione adeguata. Vedete ' + GFOR + '.',
    '<strong>Art. 178:</strong> sanzioni, nel testo sostituito dal D.Lgs. 106/2009 (art. 95). L\'art. 179 è stato abrogato dallo stesso decreto (art. 96).'])),
  ('Allegato XXXIV: requisiti minimi della postazione', p(
    'Il testo vigente dell\'Allegato (sostituito dal D.Lgs. 106/2009, art. 149) è sull\'albero dell\'atto su Normattiva (' + ALL34 + ') e nel ' + GU + ' (pagine 205-207). L\'osservazione preliminare dice che gli obblighi servono agli obiettivi del Titolo VII e "si applicano anche alle attività di cui all\'articolo 3, comma 7" (collaboratori coordinati e continuativi che lavorano nei luoghi del committente). Osservazione generale: "L\'utilizzazione in sé dell\'attrezzatura non deve essere fonte di rischio per i lavoratori". I punti principali:'),
    ul(['<strong>Schermo:</strong> immagine stabile, senza farfallamento; brillanza e contrasto regolabili; orientabile e inclinabile; senza riflessi; posto di fronte, con lo spigolo superiore "un pò più in basso" dell\'orizzontale degli occhi e "ad una distanza degli occhi pari a circa 50-70 cm" per i posti in cui si sta seduti.',
      '<strong>Tastiera e mouse:</strong> tastiera separata dallo schermo, facilmente regolabile e dotata di meccanismo di variazione della pendenza, opaca; spazio per l\'appoggio degli avambracci; mouse sullo stesso piano.',
      '<strong>Piano di lavoro:</strong> basso indice di riflessione, stabile; altezza fissa o regolabile "indicativamente compresa fra 70 e 80 cm"; spazio per gli arti inferiori; supporto documenti stabile.',
      '<strong>Sedile:</strong> stabile, altezza regolabile in modo indipendente dallo schienale, schienale regolabile in altezza e inclinazione, bordi smussati, girevole; poggiapiedi "per coloro che lo desiderino"; braccioli "se presenti".',
      '<strong>Computer portatili:</strong> l\'impiego prolungato richiede "una tastiera e un mouse o altro dispositivo di puntamento esterni nonché un idoneo supporto" per lo schermo.',
      '<strong>Ambiente:</strong> spazio sufficiente; illuminazione con contrasto appropriato ed eliminazione di riflessi e abbagliamenti, finestre con copertura regolabile; rumore che non perturbi attenzione e comunicazione verbale; radiazioni ridotte a livelli trascurabili; microclima senza discomfort.',
      '<strong>Interfaccia:</strong> software adeguato alla mansione, di facile uso, con indicazioni comprensibili; "nessun dispositivo di controllo quantitativo o qualitativo può essere utilizzato all\'insaputa dei lavoratori"; ritmo e formato adeguati; principi dell\'ergonomia.']),
    p('Altre norme collegate non sono state lette per questa guida: sul controllo a distanza dei lavoratori (Statuto dei lavoratori, art. 4) il testo letto dice solo ciò che l\'Allegato prevede. Sul rumore dell\'ambiente vedete anche ' + GRUM + '.')),
  ('Pause e orario', p(
    'Le modalità delle interruzioni le stabilisce la contrattazione collettiva anche aziendale (' + d81(175, 'art. 175') + ', comma 2); i contratti collettivi nazionali non sono stati letti. In assenza, il lavoratore ha diritto a "una pausa di quindici minuti ogni centoventi minuti di applicazione continuativa al videoterminale" (comma 3). Modalità diverse possono essere stabilite temporaneamente a livello individuale "ove il medico competente ne evidenzi la necessità" (comma 4).'),
    ul(['Le interruzioni non si cumulano all\'inizio e al termine dell\'orario (comma 5).',
      'Il tempo di attesa della risposta del sistema non è pausa, ed è tempo di lavoro se il lavoratore non può lasciare il posto (comma 6).',
      'La pausa è parte integrante dell\'orario e non si riassorbe in riduzioni dell\'orario (comma 7).'])),
  ('Visite mediche e occhiali', p(
    'La sorveglianza sanitaria è quella dell\'art. 41, con particolare riferimento a vista e apparato muscolo-scheletrico (' + d81(176, 'art. 176') + ', comma 1); i lavoratori sono classificati secondo l\'art. 41, comma 6 (comma 2). La visita preventiva, anche preassuntiva, è quella dell\'art. 41, comma 2, lettera a. Periodicità: biennale per gli idonei con prescrizioni o limitazioni e per chi ha compiuto 50 anni, quinquennale negli altri casi, salvo frequenza diversa stabilita dal medico competente (comma 3). Se il giudizio è di inidoneità temporanea, il medico stabilisce il termine della visita successiva (comma 4).',
      '<strong>Visita su richiesta.</strong> L\'art. 176, comma 5, rinvia all\'art. 41, comma 2, lettera c: la visita si fa se il medico competente la ritiene "correlata ai rischi professionali" o alle condizioni di salute del lavoratore; non basta quindi la sola richiesta.',
      '<strong>Occhiali.</strong> Sono a spese del datore di lavoro solo i "dispositivi speciali di correzione visiva", quando l\'esito delle visite lo evidenzia e non si possono usare quelli normali (comma 6). Gli occhiali normali non rientrano.')),
  ('Lavoro a distanza e lavoro agile', p(
    '<strong>Telelavoro.</strong> Ai lavoratori subordinati con prestazione continuativa a distanza mediante collegamento informatico e telematico "si applicano le disposizioni di cui al titolo VII, indipendentemente dall\'ambito in cui si svolge la prestazione stessa" (' + d81(3, 'art. 3, comma 10') + '). Le attrezzature fornite dal datore di lavoro sono conformi al Titolo III e i lavoratori sono informati sulle politiche aziendali di sicurezza, "in particolare in ordine alle esigenze relative ai videoterminali". Il comma 10 riguarda la prestazione "continuativa" a distanza e prevede anche l\'accesso al luogo di lavoro di datore, rappresentanze e autorità, con preavviso e consenso del lavoratore se si tratta del suo domicilio.',
      '<strong>Lavoro agile.</strong> Il datore di lavoro "consegna al lavoratore e al rappresentante dei lavoratori per la sicurezza, con cadenza almeno annuale, un\'informativa scritta" sui rischi generali e specifici (' + L81(22, 'L. 81/2017, art. 22') + ', comma 1). Dal 7 aprile 2026 lo dice anche il D.Lgs. 81/2008: ' + C7BIS + ' (' + d81(3, 'art. 3, comma 7-bis') + ', inserito dalla ' + L34S + '). Chi non consegna l\'informativa rischia la pena dell\'art. 55, comma 5, lettera c (vedete il capitolo sulle sanzioni). Il lavoratore deve cooperare alle misure di prevenzione (art. 3, comma 7-bis; L. 81/2017, art. 22, comma 2).',
      'La L. 81/2017, art. 22, non ha una sanzione propria. Nessuna circolare dell\'Ispettorato sulla prassi del nuovo comma 7-bis è stata letta.')),
  ('Esempio pratico', p(
    '<strong>Esempio inventato.</strong> "Studio Neri S.a.s.", quattro persone in ufficio. Numeri inventati; calcoli fatti con il programma. Non è una consulenza: se i presupposti del vostro caso sono diversi, cambia la risposta.'),
    ol(['<strong>Giovedì 7 gennaio 2027.</strong> Il titolare rivede il DVR. Giulia sta al videoterminale 6 ore di fila al giorno (pause comprese) per 5 giorni: 30 ore a settimana. Con le pause dell\'art. 175, comma 3 (due pause da 15 minuti, dopo 120 e dopo altri 120 minuti di applicazione continuativa; non all\'inizio né alla fine) restano 5 ore e mezza al giorno, 27,5 ore a settimana: sopra le venti, quindi è "lavoratore" ai sensi dell\'art. 173, comma 1, lettera c.',
      'Marco usa il computer 2 ore al giorno: 10 ore a settimana, sotto le venti. Non è "lavoratore" per l\'art. 173; la sua postazione resta comunque da valutare e organizzare in modo che l\'uso "in sé" non sia fonte di rischio (Allegato XXXIV, osservazione generale). Pause e sorveglianza valgono per chi arriva alle venti ore settimanali nette (lettura nostra).',
      'Postazione di Giulia (art. 174, comma 3; Allegato XXXIV): piano a 75 cm, schermo a circa 60 cm, tastiera regolabile con variazione della pendenza, sedia con altezza e schienale regolabili, tendina alla finestra, poggiapiedi su richiesta. Il portatile ha tastiera, mouse e supporto esterni.',
      'Pause: il contratto collettivo applicato non dice nulla, quindi vale l\'art. 175, comma 3: 15 minuti ogni 120 minuti. Non si possono sommare all\'inizio o alla fine dell\'orario.',
      'Sorveglianza sanitaria (art. 176): Giulia ha 38 anni e il medico competente la giudica idonea senza prescrizioni: prossima visita tra cinque anni. Se avesse compiuto 50 anni o fosse idonea con prescrizioni, la cadenza sarebbe biennale (comma 3).',
      'Dopo la visita il medico segnala che servono occhiali "speciali" per la distanza dello schermo e non bastano quelli normali: li fornisce lo Studio a sue spese (art. 176, comma 6).',
      '<strong>Aprile 2027.</strong> Giulia fa due giorni a settimana da casa in lavoro agile (non è telelavoro continuativo dell\'art. 3, comma 10). Il titolare consegna a lei e al RLS l\'informativa scritta sui rischi, anche quelli del videoterminale, e la rinnova almeno una volta l\'anno (art. 3, comma 7-bis; L. 81/2017, art. 22). Se Giulia lavorasse da casa in modo continuativo collegata al sistema dello Studio, si applicherebbe tutto il Titolo VII anche a casa (art. 3, comma 10).'])),
  ('Cosa controllano ASL e Ispettorato', p(
    'Dal testo di legge risultano questi punti: valutazione dei posti (vista, postura, ergonomia), conformità all\'Allegato XXXIV, pause, giudizi di idoneità e visite, informazione e formazione. I documenti che vengono chiesti in pratica non risultano da una fonte ufficiale letta, quindi non li elenchiamo.')),
  ('Sanzioni', p(
    'Indichiamo l\'importo base scritto nell\'articolo e, accanto, quello applicato dal 6 ottobre 2023 (' + INL1201 + '). Ogni coppia corrisponde a una riga della tabella di quella nota.',
    RIVAL),
    table(['Violazione', 'Base del testo', 'Dal 6 ottobre 2023'], [
      ['Datore di lavoro e dirigente: art. 174, c. 2 e 3 (misure e posti secondo l\'Allegato XXXIV); art. 175, c. 1 e 3 (pause); art. 176, c. 1, 3, 5 (sorveglianza sanitaria e periodicità) (art. 178, c. 1, lett. a)', 'arresto da tre a sei mesi o ammenda ' + bs(2500, 6400), 'ammenda ' + rv(2500, 6400)],
      ['Datore di lavoro e dirigente: art. 176, c. 6 (occhiali); art. 177 (informazione e formazione) (art. 178, c. 1, lett. b)', 'arresto da due a quattro mesi o ammenda ' + bs(750, 4000), 'ammenda ' + rv(750, 4000)],
      ['Datore di lavoro e dirigente: informativa del lavoro agile, art. 3, c. 7-bis (art. 55, c. 5, lett. c, dal 7-4-2026)', 'arresto da due a quattro mesi o ammenda ' + bs(1200, 5200), 'ammenda ' + rv(1200, 5200)]]),
    ul(['<strong>Una sola violazione.</strong> Più precetti dell\'Allegato XXXIV, punti 1, 2 e 3 (attrezzature, ambiente, interfaccia), sono "una unica violazione" punita con la pena del comma 1, lettera a; l\'organo di vigilanza deve precisare i diversi precetti in sede di contestazione (art. 178, comma 2).',
      '<strong>La valutazione.</strong> L\'analisi del rischio dell\'art. 174, comma 1, non compare nell\'art. 178; la mancata valutazione ricade sull\'art. 29, comma 1 (nostra lettura; vedete ' + DVR + ').',
      '<strong>Raddoppi.</strong> L\'art. 55, comma 6-bis non riguarda questi articoli.',
      '<strong>La riga della lettera c.</strong> L\'art. 55, comma 5, lettera c, punisce anche altri obblighi (per esempio informazione e formazione generali, artt. 36 e 37); qui interessa solo l\'informativa dell\'art. 3, comma 7-bis.',
      '<strong>Ammenda e arresto.</strong> L\'importo dal 6 ottobre 2023 riguarda l\'ammenda; l\'arresto resta come scritto.',
      '<strong>Prescrizione e quarto del massimo.</strong> ' + d81(301, 'Art. 301') + ' e ' + D758 + ': dal 6 ottobre 2023, secondo la tabella 1201, il quarto del massimo è ' + q4(6400) + ' euro (lettera a), ' + q4(4000) + ' euro (lettera b), ' + q4(5200) + ' euro (art. 55, comma 5, lettera c).']),
    p('Gli importi del testo sono quelli dell\'' + d81(178, 'art. 178') + ' e dell\'' + d81(55, 'art. 55') + '; la rivalutazione quinquennale è nell\'' + d81(306, 'art. 306, comma 4-bis') + '. Nota ' + INL724 + ': per alcune fasce importi diversi di pochi euro; valgono quelli della 1201.')),
  ('Errori frequenti', ol([
    'Pensare che i videoterminali riguardino solo "chi sta tutto il giorno al PC": la soglia è venti ore settimanali.',
    'Portatile usato per ore senza tastiera, mouse e supporto esterni (Allegato XXXIV, punto 1, lettera f).',
    'Pause non date o date solo a fine giornata (art. 175).',
    'Visite fatte una volta e mai ripetute con la cadenza dell\'art. 176, comma 3.',
    'Software di controllo dell\'attività usato senza informare i lavoratori (Allegato XXXIV, punto 3, lettera b).',
    'Non consegnare l\'informativa annuale a chi lavora in modo agile fuori dai locali (art. 3, comma 7-bis).'])),
  ('Norme collegate', ul([
    '<strong>DVR:</strong> il documento dove scrivete l\'analisi dei posti: ' + DVR + '.',
    '<strong>Sorveglianza sanitaria</strong> (art. 41): ' + GSAN + '.',
    '<strong>Formazione</strong> (art. 37): ' + GFOR + '.',
    '<strong>Movimentazione manuale dei carichi</strong> (artt. 167-171): ' + GMMC + '.',
    '<strong>Rumore:</strong> ' + GRUM + '.',
    '<strong>DPI:</strong> ' + GDPI + '.',
    '<strong>Testo completo:</strong> ' + d81(172, 'artt. 172-178 su Normattiva') + ' (al posto di 172 il numero dell\'articolo).'])),
  ('Come lo registrate con Quickler', p(
    'La persona sul lavoro risponde alle domande per WhatsApp o Telegram; il Record (una pagina con download PDF e Word e un Link condivisibile) conserva le risposte e le foto. Per i videoterminali le domande della vostra lista di controllo possono essere queste:'),
    ol(['Chi usa il videoterminale per venti ore settimanali, dedotte le interruzioni? (art. 173, comma 1, lettera c)',
      'La valutazione analizza vista, postura, fatica ed ergonomia? (art. 174, comma 1)',
      'Le postazioni rispettano l\'Allegato XXXIV (schermo, tastiera, piano, sedile)? (art. 174, comma 3)',
      'I portatili usati a lungo hanno tastiera, mouse e supporto esterni? (Allegato XXXIV, punto 1, lettera f)',
      'Illuminazione, riflessi, rumore e microclima sono adeguati? (Allegato XXXIV, punto 2)',
      'Il software è adeguato e nessun controllo è fatto all\'insaputa dei lavoratori? (Allegato XXXIV, punto 3)',
      'Le pause rispettano il contratto o i 15 minuti ogni 120? (art. 175)',
      'Le visite hanno la cadenza dell\'art. 176, comma 3?',
      'Gli occhiali speciali prescritti sono forniti a spese del datore di lavoro? (art. 176, comma 6)',
      'Informazione e formazione fatte? (art. 177)',
      'Telelavoratori informati sulle politiche aziendali per i videoterminali; lavoratori agili con informativa scritta consegnata anche al RLS almeno una volta l\'anno? (art. 3, commi 10 e 7-bis; L. 81/2017, art. 22)']),
    p('Ogni modifica che fate nel Record compare anche nei download.', PRICE)),
  ('Cosa Quickler non fa', p(
    'Quickler non sostituisce il medico competente, non decide chi sia "lavoratore" ai sensi dell\'art. 173 e non misura la postazione al posto vostro. Registra ciò che la persona sul lavoro risponde e lo mette nel Record.')),
  ('Cosa non abbiamo potuto confermare', ul([
    'Interpelli e circolari ministeriali su videoterminali e telelavoro: non cercati.',
    'Contratti collettivi nazionali sulle pause (art. 175, comma 2): non letti.',
    'Tablet e smartphone: il testo letto parla di "schermo alfanumerico o grafico" e di computer portatili; non si è cercato altro.',
    'Norme UNI su ergonomia e illuminazione: a pagamento, non lette.',
    'Controllo a distanza dei lavoratori (Statuto dei lavoratori, art. 4): non letto.',
    'Documenti che ASL e Ispettorato chiedono in pratica, e prassi ispettiva sull\'art. 3, comma 7-bis: nessuna fonte ufficiale letta.'])),
  ('Fonti', ul([
    'Normattiva, testo vigente del D.Lgs. 81/2008 (ultimo aggiornamento dell\'atto 14 novembre 2026, letto il 5 dicembre 2026): ' + ', '.join(d81(n, f'art. {n}') for n in (3, 18, 25, 28, 29, 41, 55, 172, 173, 174, 175, 176, 177, 178, 179, 301, 306)) + '.',
    ALL34 + ' e ' + GU + '.',
    L81(22, 'L. 81/2017, art. 22') + ' (lavoro agile, informativa) e ' + L81(18, 'art. 18') + ' (definizione).',
    L34S + ' (nuovo art. 3, comma 7-bis, e art. 55, comma 5, lettera c).',
    INL1201 + ' (integra la ' + INL724 + ').',
    'D.Lgs. 758/1994: ' + D758_20 + ' e ' + nrm('stato:decreto.legislativo:1994-12-19;758~art24', 'art. 24') + ' (anche ' + nrm('stato:decreto.legislativo:1994-12-19;758~art21', 'art. 21') + ').'])),
 ],
 faq=[
  ('Chi è un "videoterminalista"?', 'Il lavoratore che usa un\'attrezzatura munita di videoterminale "in modo sistematico o abituale, per venti ore settimanali, dedotte le interruzioni" (' + d81(173, 'art. 173') + ', comma 1, lettera c).'),
  ('Le venti ore si contano al netto delle pause?', 'Sì: il testo dice "dedotte le interruzioni di cui all\'articolo 175" (art. 173, comma 1, lettera c).'),
  ('Quali attività sono escluse?', 'Posti di guida, sistemi di bordo, sistemi destinati al pubblico, calcolatrici, registratori di cassa e attrezzature con piccolo display, videoscrittura senza schermo separato (' + d81(172, 'art. 172') + ', comma 2).'),
  ('Ogni quanto devo dare la pausa?', 'Il contratto collettivo, anche aziendale, stabilisce le modalità; in assenza, 15 minuti ogni 120 minuti di applicazione continuativa (' + d81(175, 'art. 175') + ', commi 2 e 3).'),
  ('Posso sommare le pause a fine giornata?', 'No: è esclusa la cumulabilità "all\'inizio ed al termine dell\'orario di lavoro" (art. 175, comma 5).'),
  ('La pausa è pagata?', 'È "parte integrante dell\'orario di lavoro" e non è riassorbibile in riduzioni dell\'orario (art. 175, comma 7).'),
  ('L\'attesa del sistema conta come pausa?', 'No, e se il lavoratore non può lasciare il posto è tempo di lavoro (art. 175, comma 6).'),
  ('Ogni quanto sono le visite mediche?', 'Biennale per idonei con prescrizioni o limitazioni e per chi ha compiuto 50 anni; quinquennale negli altri casi; diversa se il medico competente stabilisce una frequenza diversa (' + d81(176, 'art. 176') + ', comma 3).'),
  ('Il lavoratore può chiedere una visita?', 'Secondo l\'art. 41, comma 2, lettera c: la visita si fa se il medico competente la ritiene correlata ai rischi professionali o alle condizioni di salute del lavoratore (art. 176, comma 5).'),
  ('Chi paga gli occhiali?', 'Il datore di lavoro, ma solo i "dispositivi speciali di correzione visiva", quando la visita lo evidenzia e non bastano quelli normali (art. 176, comma 6).'),
  ('Quanto deve essere alto il piano di lavoro?', '"Indicativamente compresa fra 70 e 80 cm" (Allegato XXXIV, punto 1, lettera d).'),
  ('A che distanza dallo schermo?', 'Circa 50-70 cm per il lavoro seduto, con lo spigolo superiore un pò più in basso dell\'orizzontale degli occhi (Allegato XXXIV, punto 1, lettera b).'),
  ('Posso usare solo il portatile?', 'Per l\'impiego prolungato servono tastiera e mouse esterni e un idoneo supporto per lo schermo (Allegato XXXIV, punto 1, lettera f).'),
  ('La sedia deve avere i braccioli?', 'Il testo parla di spazio per i braccioli "se presenti"; il poggiapiedi va messo a disposizione di chi lo desidera (Allegato XXXIV, punto 1, lettere d ed e).'),
  ('Posso monitorare l\'attività al computer?', 'Nessun dispositivo di controllo quantitativo o qualitativo può essere usato all\'insaputa dei lavoratori (Allegato XXXIV, punto 3, lettera b); per altre norme, per esempio su lavoro e privacy, il testo letto non dice.'),
  ('Il Titolo VII vale per il telelavoro?', 'Sì, per i lavoratori subordinati con prestazione continuativa a distanza con collegamento informatico, "indipendentemente dall\'ambito in cui si svolge la prestazione" (' + d81(3, 'art. 3') + ', comma 10).'),
  ('E per il lavoro agile?', 'Il datore di lavoro consegna al lavoratore e al RLS almeno una volta all\'anno un\'informativa scritta sui rischi, compresi quelli del videoterminale. Dal 7 aprile 2026 la mancata consegna è punita con l\'arresto da due a quattro mesi o l\'ammenda ' + bs(1200, 5200) + ' (dal 6 ottobre 2023: ' + rv(1200, 5200).replace('da ', '', 1).replace(' a ', ' a ', 1).replace(' euro', ' euro') + '). Fonte: art. 3, comma 7-bis, e art. 55, comma 5, lettera c (' + L34 + '); ' + L81(22, 'L. 81/2017, art. 22') + ', comma 1.'),
  ('Chi usa il computer meno di venti ore?', 'Non è "lavoratore" ai sensi dell\'art. 173; la valutazione e le misure su un posto con videoterminale restano da fare (art. 173, comma 1, lettera c; art. 174; seconda parte nostra lettura).'),
  ('Cosa rischio se non do le pause o non faccio le visite?', 'Arresto da tre a sei mesi o ammenda ' + bs(2500, 6400) + ' (dal 6 ottobre 2023: ' + rv(2500, 6400) + '). Fonte: ' + d81(178, 'art. 178') + ', comma 1, lettera a.'),
  ('E per occhiali, informazione e formazione?', 'Arresto da due a quattro mesi o ammenda ' + bs(750, 4000) + ' (dal 6 ottobre 2023: ' + rv(750, 4000) + '). Fonte: art. 178, comma 1, lettera b.'),
  ('Quanto costa Quickler?', PRICE),
 ])

# problem/solve (17 Dec 2026): Philip 11:52 and 12:10, every guide explains how Quickler solves the issue.
GUIDE['problem'] = {"eyebrow": "Il problema", "heading": "Pause, visite e informativa: scadenze diverse per ogni persona", "html": "<p>Il lavoratore ai videoterminali è chi li usa «in modo sistematico o abituale, per venti ore settimanali, dedotte le interruzioni» (art. 173, comma 1, lettera c). Se il contratto collettivo non dice altro, la pausa è di quindici minuti ogni centoventi; la visita è ogni cinque anni, ogni due per gli idonei con prescrizioni e per chi ha compiuto 50 anni, salvo frequenza diversa del medico competente (art. 176, comma 3). Il lavoro agile fuori dai locali richiede un'informativa scritta almeno annuale.</p>"}
GUIDE['solve'] = {"eyebrow": "Come lo risolve Quickler", "heading": "Postazioni, pause e informativa controllate sul posto", "html": "<ol><li><strong>Preparate il Check una volta sola.</strong> Costruitelo dalle domande della vostra lista di controllo. Domande: chi usa il videoterminale per venti ore settimanali, postazione secondo l'Allegato XXXIV, pause, visite con la cadenza dell'art. 176, informazione e formazione, informativa scritta al lavoro agile.</li><li><strong>Inviatelo alla persona giusta.</strong> Inviatelo ora a chi coordina l'ufficio, oppure ripetetelo nei giorni che scegliete, per esempio una volta all'anno. Chi non ha risposto viene sollecitato su WhatsApp, e i vostri responsabili ricevono un'e-mail quando parte il sollecito.</li><li><strong>La persona sul posto risponde su WhatsApp o Telegram.</strong> Fa il giro delle postazioni e risponde con un messaggio vocale, un testo o una foto per ogni punto. Dopo ogni messaggio Quickler mostra ciò che non ha ancora detto. Nulla viene archiviato finché non dice «Fatto».</li><li><strong>Il Registro conserva le risposte.</strong> Ogni postazione resta con la sua foto, chi ha risposto e quando. Un «No» può andare nell'Elenco da fare secondo la regola che stabilite voi, e la cronologia delle modifiche resta.</li><li><strong>Consegnatelo.</strong> Condividete il Link, che si apre senza accesso, oppure scaricate il Registro in PDF o Word da tenere con il DVR.</li></ol><p>Ciò che fa risparmiare è la stesura. Un cliente ha misurato la propria dopo una visita in cantiere: da 1 a 2 ore alla scrivania a 12-22 minuti per controllare e inviare. Quickler registra ciò che il vostro team gli dice. Non sostituisce il medico competente, non decide chi sia «lavoratore» ai sensi dell'art. 173 e non misura la postazione al posto vostro.</p>"}
