# Italian law guide: HACCP e igiene degli alimenti (Reg. CE 852/2004), 5 Dec 2026.
# Reviewed notes: areas/website/country-notes/it-haccp-igiene-alimenti-reg-852-2004.md, review log it-l2-review-haccp.md.
# Sources (5 Dec 2026): Normattiva vigente: D.Lgs. 193/2007 artt. 2, 3, 6, 8; D.Lgs. 27/2021 artt. 2, 4, 5, 6, 7, 8, 12, 18;
# D.Lgs. 231/2017 artt. 5, 10, 19, 23, 26, 27; L. 283/1962 artt. 5, 6, 12, 12-bis to 12-novies; D.P.R. 327/1980 artt. 31, 37;
# D.L. 91/2014 art. 1; L. 689/1981 art. 16; D.Lgs. 8/2016 art. 1; D.Lgs. 213/1998 art. 51. EU regulations as reproduced in the
# Gazzetta Ufficiale 2a Serie speciale (eur-lex blocked, not worked round): Reg. 852/2004 and 853/2004 (n. 50/2004), Reg. 2021/382
# (n. 34/2021), Reg. 178/2002 (n. 26/2002), Reg. 2017/625 (n. 42/2017). Reg. 1169/2011 not re-read. Food sanctions are NOT D.Lgs.
# 81/2008 sanctions: printed exactly as the texts state, no RIVAL.
from decimal import Decimal as _D
from country_guides_it_common import base, nrm, gl, il, DVR, PRICE, eur, ul, ol, p, a, table

def d193(n, label=None): return nrm(f'stato:decreto.legislativo:2007-11-06;193~art{n}', label or f'art. {n} D.Lgs. 193/2007')
def d27(n, label=None): return nrm(f'stato:decreto.legislativo:2021-02-02;27~art{n}', label or f'art. {n} D.Lgs. 27/2021')
def d231(n, label=None): return nrm(f'stato:decreto.legislativo:2017-12-15;231~art{n}', label or f'art. {n} D.Lgs. 231/2017')
def l283(n, label=None): return nrm(f'stato:legge:1962-04-30;283~art{n}', label or f'art. {n} L. 283/1962')
DPR327 = nrm('presidente.repubblica:decreto:1980-03-26;327', 'D.P.R. 327/1980')
L689 = nrm('stato:legge:1981-11-24;689~art16', 'art. 16 L. 689/1981')
DL91 = nrm('stato:decreto.legge:2014-06-24;91~art1', 'art. 1 D.L. 91/2014')
D8 = nrm('stato:decreto.legislativo:2016-01-15;8~art1', 'art. 1 D.Lgs. 8/2016')
D213 = nrm('stato:decreto.legislativo:1998-06-24;213~art51', 'art. 51 D.Lgs. 213/1998')
R852 = a('https://www.gazzettaufficiale.it/eli/gu/2004/06/28/50/s2/pdf', 'Reg. (CE) 852/2004')
R853 = a('https://www.gazzettaufficiale.it/eli/gu/2004/06/28/50/s2/pdf', 'Reg. (CE) 853/2004')
R382 = a('https://www.gazzettaufficiale.it/eli/gu/2021/05/03/34/s2/pdf', 'Reg. (UE) 2021/382')
R178 = a('https://www.gazzettaufficiale.it/eli/gu/2002/04/04/26/s2/html', 'Reg. (CE) 178/2002')
R625 = a('https://www.gazzettaufficiale.it/eli/gu/2017/06/01/42/s2/pdf', 'Reg. (UE) 2017/625')
GFOR = gl('formazione-sicurezza-lavoratori-art-37', 'la nostra guida alla formazione dei lavoratori')

def f(label): return 'Fonti: ' + label + '.'
def mr(lo, hi):  # L. 689/1981 art. 16: un terzo del massimo o, se più favorevole, il doppio del minimo
    return eur(min(_D(hi) / 3, _D(lo) * 2).quantize(_D('0.01')))
def lire(x):  # D.Lgs. 213/1998 art. 51 c.2-3: tradotta in euro al tasso irrevocabile, decimali eliminati
    return eur(int(_D(x) / _D('1936.27')))

GUIDE = base('haccp-igiene-alimenti-reg-852-2004',
 eyebrow='Guida · Igiene degli alimenti',
 title='HACCP e igiene degli alimenti: il Reg. 852/2004 spiegato | Quickler',
 desc='Cosa chiede il Reg. (CE) 852/2004 a cucine, mense, bar e negozi: piano HACCP, notifica prima di aprire, requisiti di igiene, temperature, allergeni, tracciabilità, formazione, controlli della ASL e sanzioni del D.Lgs. 193/2007, con l\'articolo accanto a ogni punto. Con esempio e 34 domande.',
 h1='HACCP e igiene degli alimenti: cosa chiede il Reg. (CE) 852/2004, punto per punto.',
 lede='Se nella vostra struttura si preparano, conservano, servono o vendono alimenti, che sia un bar, una mensa aziendale, la cucina di una scuola o di una RSA, siete un\'impresa alimentare e il Reg. (CE) 852/2004 vi chiede due cose: procedure permanenti basate sui principi HACCP e i requisiti di igiene del suo allegato II. Questa guida riporta, con l\'articolo accanto a ogni affermazione, cosa dicono il regolamento europeo, il D.Lgs. 27/2021 sui controlli, il D.Lgs. 193/2007 sulle sanzioni, il D.Lgs. 231/2017 sugli allergeni e la L. 283/1962. Dove un testo ufficiale non dà un numero, lo diciamo, e dove decide la vostra regione o la vostra ASL lo diciamo anche. Questa è una guida pratica, non una consulenza legale.',
 take=['Notificate ogni sede all\'autorità competente prima di aprire, con il canale indicato dalla vostra regione, e comunicate ogni variazione.',
  'Scrivete una procedura HACCP proporzionata alla vostra attività: pericoli, punti critici, limiti, sorveglianza, azioni correttive, verifica e registrazioni.',
  'Fissate nel piano i vostri limiti (temperature, tempi) e la durata di conservazione dei registri: la legge europea non dà numeri.',
  'Indicate gli allergeni di ogni piatto su menù, registro o cartello, oppure con un avviso che rimanda al personale e a una scheda scritta.',
  'Tenete scritte la procedura di ritiro e richiamo, le regole per chi sta male, il piano di pulizia e la lotta agli infestanti.',
  'Il giro di controllo della cucina potete farlo con Quickler su WhatsApp o Telegram.'],
 panels=[
  ('Cosa chiede la legge', p(
    'Il ' + R852 + ' sull\'igiene dei prodotti alimentari vale per tutte le fasi della produzione, della trasformazione e della distribuzione degli alimenti (art. 1, par. 1). Chi lavora dopo la produzione primaria, cioè chiunque cucini, conservi, trasporti, serva o venda, deve rispettare:'),
    ol(['<strong>Le procedure HACCP.</strong> "Gli operatori del settore alimentare predispongono, attuano e mantengono una o più procedure permanenti, basate sui principi del sistema HACCP" (Reg. 852/2004, art. 5, par. 1).',
      '<strong>I requisiti generali di igiene dell\'allegato II</strong>: locali, attrezzature, trasporto, rifiuti, acqua, igiene del personale, alimenti, confezionamento, formazione (art. 4, par. 2). Il ' + R382 + ' ha aggiunto la ridistribuzione degli alimenti donati, la gestione degli allergeni nelle attrezzature e la cultura della sicurezza alimentare.',
      '<strong>La notifica di ogni stabilimento</strong> all\'autorità competente ai fini della registrazione (art. 6, par. 2), da fare in Italia "prima dell\'avvio delle attività" (' + d27(6) + ', comma 2).']),
    p('Accanto al regolamento ci sono la tracciabilità e il ritiro dei prodotti (' + R178 + ', artt. 18 e 19), le informazioni sugli allergeni (' + d231(19) + '), i controlli ufficiali (' + R625 + ' e D.Lgs. 27/2021) e le sanzioni italiane (' + d193(6) + '). La responsabilità resta vostra: "la responsabilità principale per la sicurezza degli alimenti incombe all\'operatore del settore alimentare" (Reg. 852/2004, art. 1, par. 1, lettera a).',
      'Il regolamento europeo lo citiamo come riprodotto in italiano nella Gazzetta Ufficiale, 2a Serie speciale, nella versione del 2004 con le modifiche del 2021.',
      f(R852 + ', artt. 1, 4, 5, 6; ' + R382 + '; ' + R178 + '; ' + d27(6) + '; ' + d193(6) + '; ' + d231(19)))),
  ('Chi è obbligato', ul([
    '<strong>L\'operatore del settore alimentare</strong>: "la persona fisica o giuridica responsabile di garantire il rispetto delle disposizioni della legislazione alimentare nell\'impresa alimentare posta sotto il suo controllo" (Reg. 178/2002, art. 3, punto 3; stessa definizione in ' + d193(6) + ', comma 16).',
    '<strong>Anche senza scopo di lucro.</strong> L\'impresa alimentare è "ogni soggetto pubblico o privato, con o senza fini di lucro" che svolge una fase di produzione, trasformazione o distribuzione degli alimenti (Reg. 178/2002, art. 3, punto 2). Il commercio al dettaglio comprende "gli esercizi di ristorazione, le mense di aziende e istituzioni, i ristoranti e altre strutture di ristorazione analoghe, i negozi" (punto 7). La cucina di una scuola, di un nido o di una RSA ci rientra.',
    '<strong>La responsabilità non si delega.</strong> Spetta agli operatori garantire il rispetto della legislazione alimentare "e verificare che tali disposizioni siano soddisfatte" (Reg. 178/2002, art. 17, par. 1). Un consulente può scrivere il piano, ma l\'obbligo resta vostro.',
    '<strong>Chi è escluso</strong>: la produzione primaria per uso domestico privato, la cucina di casa per il consumo domestico, la fornitura diretta di piccoli quantitativi di prodotti primari dal produttore al consumatore o a dettaglianti locali, alcuni centri di raccolta e concerie (Reg. 852/2004, art. 1, par. 2). Per i piccoli quantitativi valgono norme nazionali (par. 3), che non abbiamo letto.',
    '<strong>Produzione primaria</strong>: segue l\'allegato I e non l\'HACCP dell\'art. 5 (art. 5, par. 3).',
    '<strong>Il Reg. 853/2004</strong> sugli alimenti di origine animale "salvo espressa indicazione contraria" non si applica al commercio al dettaglio, salvo quando si riforniscono altri stabilimenti (' + R853 + ', art. 1, par. 5, lettere a e b). Per un ristorante o una mensa resta di norma il solo Reg. 852/2004.']),
    p(f(R178 + ', artt. 3 e 17; ' + R852 + ', artt. 1 e 5; ' + R853 + ', art. 1; ' + d193(6)))),
  ('Prima di aprire: la notifica', p(
    'Ogni operatore notifica "ciascuno stabilimento posto sotto il suo controllo" all\'autorità competente, "secondo le modalità prescritte dalla stessa", ai fini della registrazione (Reg. 852/2004, art. 6, par. 2). Lo stabilimento è "ogni unità di un\'impresa del settore alimentare" (art. 2, par. 1, lettera c): ogni sede si notifica.'),
    ul(['<strong>Quando:</strong> "prima dell\'avvio delle attività" (' + d27(6) + ', comma 2).',
      '<strong>Cosa comunicare, almeno:</strong> nome, denominazione sociale e forma giuridica; descrizione delle attività, comprese quelle a distanza; indirizzo del luogo di svolgimento, se in sede fissa (comma 2). L\'autorità stabilisce quando serve altra documentazione e chi è escluso perché già registrato in altri elenchi (comma 3).',
      '<strong>Variazioni:</strong> chi conduce stabilimenti registrati comunica "ogni variazione" dei dati (comma 4); il regolamento aggiunge i cambiamenti significativi di attività e le chiusure (Reg. 852/2004, art. 6, par. 2).',
      '<strong>A chi:</strong> le autorità competenti sono "il Ministero della salute, le regioni, le Provincie autonome di Trento e Bolzano, le Aziende sanitarie locali, nell\'ambito delle rispettive competenze" (' + d27(2) + ', comma 1). Lo stabilimento entra nel sistema informativo del Ministero della salute o in sistemi collegati (' + d27(12) + ', comma 1).',
      '<strong>Costo:</strong> le spese sono a carico delle imprese "secondo tariffe e modalità di versamento da stabilirsi con disposizioni regionali, sulla base del costo effettivo del servizio" (' + d193(8) + ', comma 3).',
      '<strong>Riconoscimento:</strong> serve, dopo almeno un\'ispezione, solo se lo prescrive la legge nazionale, il Reg. 853/2004 o una decisione europea (Reg. 852/2004, art. 6, par. 3). Una cucina che serve il consumatore finale di norma è solo registrata.']),
    p('Come si presenta in concreto la notifica (SCIA, sportello SUAP del Comune, modulo, nome del procedimento) lo decide la vostra regione: i testi statali letti non lo dicono. Chiedete allo sportello unico del Comune o al servizio igiene degli alimenti della ASL. Il vecchio regime del D.P.R. 327/1980 è abrogato (' + d27(18) + ', comma 1, lettera d, con le salvezze che vedete nel capitolo sulle temperature).',
      'Notifica non fatta: da 1.500 a 9.000 euro; attività in uno stabilimento già registrato non comunicate: da 500 a 3.000 euro (' + d193(6) + ', comma 3).',
      f(R852 + ', artt. 2 e 6; ' + d27(2) + '; ' + d27(6) + '; ' + d27(12) + '; ' + d27(18) + '; ' + d193(6) + '; ' + d193(8)))),
  ('Quando e ogni quanto', table(['Cosa', 'Quando', 'Fonte'], [
    ['Notifica', 'Prima di aprire', 'D.Lgs. 27/2021, art. 6, c. 2'],
    ['Variazioni', 'Ogni variazione, chiusura', 'art. 6, c. 4'],
    ['Riesame del piano', 'A ogni cambiamento', 'Reg. 852/2004, art. 5, par. 2'],
    ['Verifica del sistema', '"Regolarmente"', 'art. 5, par. 2, lett. f'],
    ['Pulizia attrezzature', 'Frequenza "sufficiente"', 'all. II, cap. V, punto 1'],
    ['Registri', '"Periodo adeguato"', 'art. 5, par. 4, lett. c'],
    ['Ritiro di un alimento', '"Immediatamente"', 'Reg. 178/2002, art. 19'],
    ['Esame documentale', 'Entro 15 giorni', 'D.Lgs. 27/2021, art. 7, c. 5'],
    ['Controversia all\'ISS', 'Entro 30 giorni', 'D.Lgs. 27/2021, art. 8, c. 1'],
   ]),
    p('Quasi ovunque la legge fissa lo scopo, non i giorni o le ore. Il numero lo scrive il vostro piano: ogni quanto leggere un frigorifero, per quanto tenere un registro.',
      f(R852 + ', art. 5 e allegato II; ' + R178 + ', art. 19; ' + d27(6) + '; ' + d27(7) + '; ' + d27(8)))),
  ('L\'HACCP: i sette principi', p(
    'L\'art. 5, par. 2, del Reg. 852/2004 elenca i principi su cui costruire le procedure:'),
    ol(['<strong>Pericoli</strong>: "identificare ogni pericolo che deve essere prevenuto, eliminato o ridotto a livelli accettabili" (lettera a). Un pericolo è un agente biologico, chimico o fisico in grado di nuocere (Reg. 178/2002, art. 3, punto 14).',
      '<strong>Punti critici</strong>: individuare le fasi "in cui il controllo stesso si rivela essenziale" (lettera b).',
      '<strong>Limiti critici</strong>: "i limiti critici che differenziano l\'accettabilità e l\'inaccettabilità" (lettera c). Il valore lo fissa il vostro piano.',
      '<strong>Sorveglianza</strong>: "procedure di sorveglianza efficaci nei punti critici di controllo" (lettera d): chi controlla cosa, come, quando.',
      '<strong>Azioni correttive</strong> quando un punto critico "non è sotto controllo" (lettera e).',
      '<strong>Verifica</strong>: procedure "da applicare regolarmente, per verificare l\'effettivo funzionamento" delle misure (lettera f).',
      '<strong>Documenti e registrazioni</strong> "adeguati alla natura e alle dimensioni dell\'impresa alimentare" (lettera g).']),
    p('"Qualora intervenga un qualsiasi cambiamento nel prodotto, nel processo o in qualsivoglia altra fase gli operatori del settore alimentare riesaminano la procedura e vi apportano le necessarie modifiche" (art. 5, par. 2, ultimo comma): un menù nuovo, un fornitore nuovo, un nuovo abbattitore. Dovete dimostrarlo all\'autorità "tenendo conto del tipo e della dimensione dell\'impresa alimentare", tenere i documenti "costantemente aggiornati" e conservare le registrazioni "per un periodo adeguato" (par. 4, lettere a, b e c).',
      'Il testo non chiede un numero minimo di punti critici, la firma di un professionista, un formato o un registro di carta. Non esenta però le piccole imprese: rende tutto proporzionato (art. 5, par. 2, lettera g; art. 13, par. 2, sulle possibili deroghe). Chi omette di predisporre "procedure di autocontrollo basate sui principi del sistema HACCP" paga da 1.000 a 6.000 euro (' + d193(6) + ', comma 6). I manuali di corretta prassi si usano "su base volontaria" (Reg. 852/2004, art. 7) e come "ausilio" (art. 4, par. 6).',
      f(R852 + ', artt. 4, 5, 7, 13; ' + R178 + ', art. 3; ' + d193(6)))),
  ('I requisiti di igiene dell\'allegato II', ul([
    '<strong>Strutture</strong> pulite e in buone condizioni; lavabi "adeguatamente collocati e segnalati per lavarsi le mani", con acqua corrente fredda e calda e asciugatura igienica; gabinetti che "non devono dare direttamente sui locali di manipolazione degli alimenti"; "i prodotti per la pulizia e la disinfezione non devono essere conservati nelle aree dove vengono manipolati alimenti" (cap. I, punti 1, 3, 4 e 10).',
    '<strong>Locali di preparazione</strong>: pavimenti e pareti in materiale "resistente, non assorbente, lavabile e non tossico", salvo dimostrare all\'autorità che altri materiali sono appropriati; finestre con barriere antinsetti dove serve; superfici a contatto con alimenti facili da pulire (cap. II, punto 1). Il capitolo esclude i "locali adibiti a mensa"; come si coordina con il capitolo III per una mensa chiedetelo alla ASL.',
    '<strong>Strutture mobili, abitazioni private dove si cucina per vendere, distributori automatici</strong>: requisiti "per quanto ragionevolmente possibile" (cap. III).',
    '<strong>Trasporto</strong>: contenitori puliti, prodotti separati, "ove necessario" temperatura adeguata e controllabile (cap. IV, punti 1, 3 e 7). Vale per chi porta i pasti da una cucina centralizzata.',
    '<strong>Attrezzature</strong> pulite e, se necessario, disinfettate "con una frequenza sufficiente ad evitare ogni rischio di contaminazione" (cap. V, punto 1, lettera a).',
    '<strong>Donazione delle eccedenze</strong>: verifica sistematica che gli alimenti siano sicuri; con data di scadenza solo prima della scadenza, con termine minimo di conservazione "fino a tale data e successivamente" (cap. V bis, dal Reg. 2021/382).',
    '<strong>Rifiuti</strong> rimossi "al più presto", in contenitori chiudibili (cap. VI). <strong>Acqua</strong> potabile, ghiaccio da acqua potabile, condotte non potabili separate (cap. VII).',
    '<strong>Igiene personale</strong>: "Nessuna persona affetta da malattia o portatrice di malattia trasmissibile attraverso gli alimenti o che presenti, per esempio, ferite infette, infezioni della pelle, piaghe o soffra di diarrea deve essere autorizzata a qualsiasi titolo a manipolare alimenti", se c\'è probabilità di contaminazione, e chi ne soffre "deve denunciare immediatamente la propria malattia o i propri sintomi" al responsabile (cap. VIII, punto 2).',
    '<strong>Alimenti</strong>: niente materie prime contaminate, protezione da contaminazioni, "procedure adeguate per controllare gli animali infestanti", sostanze pericolose etichettate in contenitori separati e ben chiusi (cap. IX, punti 1, 3, 4 e 8).',
    '<strong>Allergeni</strong>: attrezzature e contenitori usati per gli allergeni non vanno usati per alimenti che non li contengono "a meno che ... non siano stati puliti e controllati almeno per verificare l\'assenza di eventuali residui visibili" (cap. IX, punto 9).',
    '<strong>Cultura della sicurezza alimentare</strong>: gli operatori "devono istituire e mantenere un\'adeguata cultura della sicurezza alimentare, e fornire prove che la dimostrino", con impegno della dirigenza, comunicazione aperta "compresa la comunicazione di deviazioni e aspettative" e risorse sufficienti, in modo che tenga "conto della natura e delle dimensioni dell\'impresa" (cap. XI bis, punti 1 e 3). Quali prove portare il testo non lo dice.',
    '<strong>Trattamento termico</strong> (cap. XI): solo per alimenti in contenitori ermeticamente chiusi, non per la cucina di tutti i giorni.']),
    p('Negli allegati "ove necessario", "ove opportuno", "adeguato" e "sufficiente" si leggono rispetto agli obiettivi del regolamento (Reg. 852/2004, art. 2, par. 3): per questo l\'allegato fissa risultati, non misure. Chi non lo rispetta paga da 500 a 3.000 euro (' + d193(6) + ', comma 5).',
      f(R852 + ', art. 2 e allegato II; ' + R382 + '; ' + d193(6)))),
  ('Temperature e catena del freddo', p(
    'Il Reg. 852/2004 non contiene numeri per cucine, mense e negozi. Dice che gli alimenti in cui possono crescere patogeni o formarsi tossine "non devono essere conservati a temperature che potrebbero comportare rischi per la salute. La catena del freddo non deve essere interrotta", con deroghe "per periodi limitati" per motivi pratici "purché ciò non comporti un rischio per la salute" (allegato II, cap. IX, punto 5). Se un alimento va conservato o servito freddo, si raffredda "il più rapidamente possibile ... ad una temperatura che non provochi rischi per la salute" (punto 6). Le strutture a temperatura controllata devono permettere che la temperatura sia "controllata e, ove opportuno, registrata" (cap. I, punto 2, lettera d).',
    'Quindi il limite di frigoriferi, abbattimento, mantenimento a caldo e scongelamento lo fissa il vostro piano (art. 5, par. 2, lettera c), con la sua fonte: un manuale di settore, un\'indicazione scritta della ASL, il parere di un tecnico.',
    'Il ' + DPR327 + ', art. 31, scrive +4 °C per alcuni deperibili (creme, panna, yogurt), da +60 a +65 °C per i cotti da consumare caldi e +10 °C per i cotti da consumare freddi e le paste fresche ripiene. Normattiva però stampa la nota che il D.Lgs. 27/2021 (' + d27(18) + ', comma 1, lettera d) ha abrogato il decreto, "fatta salva l\'applicazione delle disposizioni di esecuzione" di alcuni articoli della L. 283/1962. Se l\'art. 31 sia ancora vincolante i testi non lo dicono: non lo diamo come obbligo. Se la vostra ASL vi chiede quei valori, scriveteli nel piano con il motivo.',
    'Il ' + R853 + ', per gli stabilimenti che lavorano alimenti di origine animale, ha temperature per prodotto nell\'allegato III: per esempio, nel testo del 2004, durante sezionamento e disosso le carni restano "a una temperatura non superiore a 3°C per le frattaglie e 7°C per le altre carni" (allegato III, sezione I, capitolo V, punto 2, lettera b). Non è una regola per la cucina di un ristorante.',
    f(R852 + ', art. 5 e allegato II; ' + DPR327 + ', art. 31; ' + d27(18) + '; ' + R853))),
  ('Allergeni', p(
    'Per gli alimenti non preimballati serviti dalle collettività (ristoranti, mense, scuole, ospedali) "è obbligatoria l\'indicazione delle sostanze o prodotti di cui all\'allegato II" del Reg. (UE) 1169/2011. L\'indicazione va data "in modo che sia riconducibile a ciascun alimento, prima che lo stesso venga servito" e "deve essere apposta su menù o registro o apposito cartello o altro sistema equivalente, anche digitale, da tenere bene in vista" (' + d231(19) + ', comma 8).'),
    ul(['<strong>Sistema digitale</strong>: le informazioni "dovranno risultare anche da una documentazione scritta e facilmente reperibile sia per l\'autorità competente sia per il consumatore finale" (comma 8).',
      '<strong>In alternativa</strong>, un avviso sul menù, sul registro o su un cartello "che rimandi al personale cui chiedere le necessarie informazioni", che devono comunque risultare da documentazione scritta (comma 8). A voce soltanto non basta.',
      '<strong>Lingua</strong>: italiano, "chiaramente visibili e leggibili" (comma 10).',
      '<strong>Banco e gastronomia</strong>: cartello sui recipienti o sistema equivalente con denominazione e ingredienti (commi 1 e 2); per gelateria, pasticceria, panetteria, pasta fresca e gastronomia gli ingredienti possono stare su un cartello unico o un registro, se gli allergeni sono "riconducibili ai singoli alimenti" (comma 3).',
      '<strong>Le 14 voci</strong> dell\'allegato II del Reg. 1169/2011: cereali contenenti glutine, crostacei, uova, pesce, arachidi, soia, latte, frutta a guscio, sedano, senape, semi di sesamo, anidride solforosa e solfiti oltre 10 mg/kg o 10 mg/litro, lupini, molluschi, con le eccezioni dell\'allegato. Il testo europeo non lo abbiamo potuto rileggere: verificate le eccezioni sull\'allegato.']),
    p('Sanzioni: allergeni omessi nei non preimballati e negli alimenti serviti dalle collettività, da 3.000 a 24.000 euro (' + d231(23) + ', comma 2); indicati in modo difforme, da 1.000 a 8.000 euro, o da 500 a 4.000 euro se la violazione riguarda "solo aspetti formali" (comma 3); allergeni non indicati sui preimballati, da 5.000 a 40.000 euro, ma la sanzione "non si applica" se avete avviato il ritiro dell\'art. 19 del Reg. 178/2002 prima dell\'accertamento (' + d231(5) + ', comma 1).',
      f(d231(19) + '; ' + d231(23) + '; ' + d231(5) + '; ' + R852 + ', allegato II, cap. IX, punto 9'))),
  ('Tracciabilità, ritiro e richiamo', ul([
    '<strong>Un passo indietro</strong>: gli operatori "devono essere in grado di individuare chi abbia fornito loro un alimento", con sistemi e procedure per dirlo alle autorità (Reg. 178/2002, art. 18, par. 2).',
    '<strong>Un passo avanti</strong>: se fornite altre imprese, dovete individuare "le imprese alle quali hanno fornito i propri prodotti" (par. 3). I singoli clienti finali non vanno registrati: il consumatore finale non usa il prodotto in un\'attività d\'impresa alimentare (art. 3, punto 18).',
    '<strong>Ritiro</strong>: se ritenete o avete motivo di ritenere che un alimento non sia sicuro e non è più sotto il vostro controllo, dovete "avviare immediatamente procedure per ritirarlo e informarne le autorità competenti"; se può essere arrivato al consumatore, lo informate "in maniera efficace e accurata" e, se serve, richiamate i prodotti (art. 19, par. 1).',
    '<strong>Dettaglio</strong>: chi vende senza toccare confezionamento, etichetta, sicurezza o integrità ritira "entro i limiti delle rispettive attività" e collabora (par. 2).',
    '<strong>Avviso all\'autorità</strong>: "immediatamente", se un alimento immesso sul mercato può essere dannoso (par. 3).',
    '<strong>Alimenti a rischio</strong>: non si immettono sul mercato (art. 14, par. 1); se un alimento a rischio fa parte di un lotto della stessa classe, si presume a rischio tutto il lotto salvo valutazione approfondita (par. 6).']),
    p('Formato e durata di conservazione dei dati di tracciabilità non sono indicati: li fissa il vostro piano.',
      f(R178 + ', artt. 3, 14, 18, 19'))),
  ('Formazione e libretto sanitario', p(
    'Gli operatori assicurano che gli addetti "siano controllati e/o abbiano ricevuto un addestramento e/o una formazione, in materia d\'igiene alimentare, in relazione al tipo di attività", che i responsabili della procedura HACCP abbiano "un\'adeguata formazione per l\'applicazione dei principi del sistema HACCP" e che si rispetti la legislazione nazionale sui programmi di formazione (Reg. 852/2004, allegato II, cap. XII). "E/o" vuol dire che non serve per forza un corso formale per tutti.',
    'In Italia "Gli operatori assicurano che il personale ... abbia ricevuto una formazione adeguata alle mansioni svolte", fatte salve le norme che chiedono un\'attestazione specifica (' + d27(6) + ', comma 7). Corsi obbligatori per alimentaristi, durata, enti e validità degli attestati non sono in un testo statale: li fissa la vostra regione.',
    'Il libretto sanitario non è più un obbligo statale: l\'art. 14 della L. 283/1962 è stato abrogato dal D.L. 21 giugno 2013, n. 69, art. 42, comma 7-bis, e l\'art. 37 del ' + DPR327 + ' è stampato come "ARTICOLO ABROGATO DAL D.L. 21 GIUGNO 2013, N. 69". Regole regionali sul controllo sanitario degli addetti non le abbiamo lette.',
    'La formazione sulla sicurezza dei lavoratori è un obbligo diverso, con un\'altra legge: vedete ' + GFOR + '.',
    f(R852 + ', allegato II, cap. XII; ' + d27(6) + '; ' + nrm('stato:legge:1962-04-30;283', 'L. 283/1962') + ' (aggiornamenti all\'atto); ' + DPR327 + ', art. 37'))),
  ('Pulizia, infestanti, acqua e campioni', ul([
    '<strong>Pulizia</strong>: non esiste un modello di "piano di sanificazione"; esistono risultati da ottenere (allegato II, cap. I, punto 1; cap. V, punto 1). Scrivete cosa si pulisce, con quale prodotto, ogni quanto, chi lo fa e come si verifica. La sicurezza di chi usa i detergenti sta nel ' + DVR + '.',
    '<strong>Infestanti</strong>: "Occorre predisporre procedure adeguate per controllare gli animali infestanti e per impedire agli animali domestici di accedere ai luoghi dove gli alimenti sono preparati, trattati o conservati" (cap. IX, punto 4). La ditta esterna non è un obbligo scritto; i suoi rapporti, se c\'è, sono una prova utile.',
    '<strong>Acqua</strong>: potabile, sufficiente, ghiaccio da acqua potabile (cap. VII). Analisi e manutenzione dell\'impianto non sono prescritte dal regolamento: le decidono il vostro piano e la vostra ASL. Per l\'impianto idrico vedete anche ' + gl('legionella-valutazione-rischio-linee-guida', 'la nostra guida sulla Legionella') + '.',
    '<strong>Campioni ufficiali</strong>: dovete permettere alle autorità di "prelevare gratuitamente" una quantità sufficiente di matrici (' + d27(6) + ', comma 6). Avete diritto a una controperizia "a spese dell\'operatore" (Reg. 2017/625, art. 35, par. 1). Se opportuno e fattibile si preleva anche l\'aliquota per voi, salvo rinuncia a verbale (' + d27(7) + ', comma 1); dopo un esito sfavorevole l\'esame documentale si chiede "entro il termine perentorio di quindici giorni" e comprende l\'analisi, a vostre spese, sull\'aliquota in un laboratorio accreditato (comma 5); se non condividete la valutazione, entro trenta giorni potete chiedere all\'Istituto superiore di sanità il riesame, a vostre spese (' + d27(8) + ', comma 1).']),
    p(f(R852 + ', allegato II; ' + d27(6) + '; ' + d27(7) + '; ' + d27(8) + '; ' + R625 + ', art. 35'))),
  ('I controlli della ASL', p(
    'Le autorità competenti fanno i controlli "regolarmente", "in base alla categoria di rischio assegnata e con frequenza adeguata" (' + d27(4) + ', comma 1), "di norma senza preavviso" (comma 2). Tra i criteri c\'è "l\'affidabilità e i risultati dei controlli effettuati dagli operatori stessi" (Reg. 2017/625, art. 9, par. 1, lettera d): registri tenuti bene contano. Il Ministero della salute può avvalersi del Comando carabinieri per la tutela della salute, e chi controlla è ufficiale o agente di polizia giudiziaria nei limiti del servizio (' + d27(2) + ', commi 10 e 11).'),
    ul(['<strong>Accesso</strong> a locali, attrezzature, sistemi informatici, merci e "ai propri documenti, anche informatizzati", con assistenza e collaborazione (' + d27(6) + ', commi 1 e 5).',
      '<strong>Verbale</strong>: le autorità elaborano "una documentazione scritta del controllo effettuato", anche elettronica, resa disponibile all\'operatore (' + d27(4) + ', comma 5).',
      '<strong>Non conformità</strong> minori (nc) senza rischio immediato e maggiori (NC) con rischio immediato per la salute; possibili sequestro amministrativo, sequestro penale o blocco ufficiale (' + d27(5) + ').',
      '<strong>Misure</strong>: limitare o vietare la vendita, aumentare i vostri controlli, richiamo e ritiro, chiusura "per un periodo di tempo appropriato" di tutta o parte dell\'attività, sospensione o ritiro della registrazione; decisione scritta e motivata, con le informazioni sul ricorso; costi a carico dell\'operatore (Reg. 2017/625, art. 138, par. 2, 3 e 4).',
      '<strong>Termine per mettersi in regola</strong>: l\'autorità "fissa un congruo termine" per eliminare le inadeguatezze; se non lo rispettate, da 1.000 a 6.000 euro (' + d193(6) + ', comma 7).']),
    p('Una lista ufficiale di "cosa guarda l\'ispettore" non l\'abbiamo letta: chiedetela alla vostra ASL.',
      f(d27(2) + '; ' + d27(4) + '; ' + d27(5) + '; ' + d27(6) + '; ' + R625 + ', artt. 9 e 138; ' + d193(6)))),
  ('Per quanto conservare i registri', p(
    'Il Reg. 852/2004 chiede di conservare "ogni altro documento e registrazione per un periodo adeguato" (art. 5, par. 4, lettera c) e di tenere le procedure "costantemente aggiornate" (lettera b). Non dà anni né mesi. Una norma di attuazione potrebbe fissare il periodo (par. 5), ma non l\'abbiamo trovata. Scrivete la durata nel piano per ogni registro; per la tracciabilità il Reg. 178/2002 non indica una durata.',
    f(R852 + ', art. 5'))),
  ('Le sanzioni', p(
    'Le sanzioni sull\'igiene degli alimenti non sono quelle del D.Lgs. 81/2008 e non hanno le sue rivalutazioni: gli importi qui sotto sono quelli scritti nei testi vigenti, e nessun atto che abbiamo letto li ha rivalutati.',
    '<strong>D.Lgs. 193/2007, art. 6</strong>, in euro:'),
    table(['Comma', 'Violazione', 'Da', 'A'], [
      ['3', 'Notifica non fatta o registrazione sospesa', '1.500', '9.000'],
      ['3', 'Variazioni non comunicate', '500', '3.000'],
      ['5', 'Allegato II non rispettato', '500', '3.000'],
      ['6', 'Procedure HACCP non predisposte', '1.000', '6.000'],
      ['7', 'Termine della ASL non rispettato', '1.000', '6.000'],
      ['8', 'Procedure non applicate o applicate male', '1.000', '6.000'],
    ]),
    p('I commi 3 e 5 valgono "salvo che il fatto costituisca reato"; i commi 6, 7 e 8 non hanno questa clausola. Il comma 4 (da 250 a 1.500 euro) riguarda la produzione primaria; i commi 1, 2, 9 e da 10 a 14 riguardano carni, molluschi e stabilimenti riconosciuti ai sensi del Reg. 853/2004 (' + d193(6) + ').',
      'Pagamento in misura ridotta: entro sessanta giorni, un terzo del massimo o, se più favorevole, il doppio del minimo (' + L689 + ', richiamato dall\'art. 6, comma 15, del D.Lgs. 193/2007). Per la notifica mancata sono ' + mr(1500, 9000) + ' euro, per le variazioni e per l\'allegato II ' + mr(500, 3000) + ' euro, per i commi 6, 7 e 8 ' + mr(1000, 6000) + ' euro. Per le violazioni "sanabili" accertate "per la prima volta" nel settore della sicurezza alimentare l\'organo di controllo prima diffida a mettersi in regola entro trenta giorni, ma non se i prodotti non conformi sono già in commercio (' + DL91 + ', comma 3); se lo applichi al vostro caso lo decide l\'organo.',
      '<strong>D.Lgs. 231/2017, allergeni</strong>: omessi nei non preimballati e nelle collettività da 3.000 a 24.000 euro (art. 23, comma 2); modalità difformi da 1.000 a 8.000, solo aspetti formali da 500 a 4.000 (comma 3); altre violazioni dell\'art. 19 da 1.000 a 8.000 (comma 1); preimballati da 5.000 a 40.000 (art. 5, comma 1); requisiti dell\'art. 21 del Reg. 1169/2011 da 2.000 a 16.000 (art. 10, comma 1). Irroga l\'Ispettorato centrale repressione frodi (' + d231(26) + ', comma 1). Si applicano la diffida e la riduzione del trenta per cento per il pagamento entro cinque giorni (' + d231(27) + ', comma 2; ' + DL91 + ', commi 3 e 4), e per le microimprese "la sanzione amministrativa è ridotta sino ad un terzo" (art. 27, comma 3).',
      '<strong>L. 283/1962, reati</strong>: è vietato usare, vendere, detenere per vendere o distribuire alimenti, tra l\'altro, "in cattivo stato di conservazione" o "insudiciate, invase da parassiti, in stato di alterazione o comunque nocive" (' + l283(5) + ', lettere b e d). La pena è l\'arresto fino a un anno o l\'ammenda da lire seicentomila a lire sessanta milioni; per le lettere d e h l\'arresto da tre mesi a un anno o l\'ammenda da lire cinque milioni a lire novanta milioni (' + l283(6) + '). Le sanzioni in lire sono tradotte in euro eliminando i decimali (' + D213 + ', commi 2 e 3): con il tasso fisso di 1.936,27 lire per euro l\'ammenda va da ' + lire(600000) + ' a ' + lire(60000000) + ' euro, e da ' + lire(5000000) + ' a ' + lire(90000000) + ' euro per le lettere d e h. Non sono depenalizzati: la depenalizzazione del 2016 riguarda i reati puniti con "la sola pena della multa o dell\'ammenda" (' + D8 + ', comma 1), mentre qui c\'è anche l\'arresto.',
      'Per queste contravvenzioni l\'organo accertatore impartisce una prescrizione con un termine fino a sei mesi, prorogabile una volta (' + l283('12ter', 'art. 12-ter L. 283/1962') + '); se la rispettate pagate entro trenta giorni "un sesto del massimo dell\'ammenda" (' + l283('12quater', 'art. 12-quater') + ') e il reato si estingue (' + l283('12octies', 'art. 12-octies') + '). Nei casi gravi con pericolo per la salute, con la condanna il giudice può disporre la chiusura definitiva dell\'esercizio (' + l283('12bis', 'art. 12-bis') + '). Sono norme penali: per un caso concreto serve un avvocato.',
      'Il D.Lgs. 27/2021 non ha sanzioni proprie: affida alle autorità il compito di accertarle e contestarle (' + d27(2) + ', comma 1).',
      f(d193(6) + '; ' + L689 + '; ' + DL91 + '; ' + d231(5) + '; ' + d231(10) + '; ' + d231(23) + '; ' + d231(26) + '; ' + d231(27) + '; ' + l283(5) + '; ' + l283(6) + '; artt. da 12-bis a 12-octies L. 283/1962; ' + D213 + '; ' + D8 + '; ' + d27(2)))),
  ('Esempio inventato: la cucina di una scuola dell\'infanzia', p(
    '<strong>Esempio inventato.</strong> Nessun valore qui sotto è un limite di legge: ogni limite è il limite del vostro piano.',
    'Una scuola dell\'infanzia ha una cucina interna, una cuoca, un\'aiuto cuoca, due frigoriferi (F1 e F2) e un congelatore. L\'ente gestore è l\'operatore: ha notificato la cucina con il canale indicato dalla regione e ha affidato la procedura HACCP alla direttrice, dopo una formazione adeguata (Reg. 852/2004, allegato II, cap. XII, punto 2).',
    'La procedura elenca i pericoli per fase, dal ricevimento alla distribuzione; sceglie come punti critici i frigoriferi, la cottura dei piatti con carne e uova, il raffreddamento dei cotti da servire freddi e il mantenimento a caldo; per ognuno indica il limite del piano, chi controlla, ogni quanto e cosa fare se si sfora. Contiene anche le schede allergeni dei piatti, la procedura di ritiro con i numeri da chiamare, la regola per chi sta male e per quanto si tengono i registri.',
    'Un lunedì, alla lettura del pomeriggio, F2 è sopra il limite del piano. L\'aiuto cuoca scrive l\'azione correttiva (principio e): chiude bene la porta, sposta i latticini in F1, pulisce la guarnizione sporca. Il martedì mattina la lettura di F2 è entro il limite e la direttrice firma la riga. A fine mese la direttrice ricontrolla il registro (principio f); il piano dice quando chiamare l\'assistenza se F2 sfora di nuovo.',
    'Quando cambia una ricetta o un fornitore, la direttrice aggiorna lo stesso giorno la scheda allergeni e la procedura (art. 5, par. 2, ultimo comma), e il menù continua a indicare gli allergeni di ogni piatto (' + d231(19) + ', comma 8).',
    f(R852 + ', art. 5 e allegato II; ' + d231(19)))),
  ('Errori frequenti', ol([
    'Fermarsi alla pulizia: servono sia le procedure HACCP (Reg. 852/2004, art. 5) sia l\'allegato II.',
    'Un manuale scaricato e mai adattato: la dimostrazione tiene conto "del tipo e della dimensione dell\'impresa" (art. 5, par. 4, lettera a).',
    'Non aggiornare il piano dopo un cambio di menù, fornitore o attrezzatura (art. 5, par. 2, ultimo comma).',
    'Registri compilati a memoria a fine settimana: devono dimostrare l\'applicazione reale (art. 5, par. 2, lettera g).',
    'Un valore fuori limite senza azione correttiva scritta (art. 5, par. 2, lettera e).',
    'Un limite nel piano senza dire da dove viene.',
    'Variazioni non comunicate (' + d27(6) + ', comma 4; ' + d193(6) + ', comma 3).',
    'Allergeni solo a voce (' + d231(19) + ', comma 8).',
    'Utensili condivisi tra piatti con e senza allergeni senza pulizia (allegato II, cap. IX, punto 9).',
    'Detergenti nelle aree in cui si manipolano alimenti (allegato II, cap. I, punto 10).',
    'Far lavorare chi ha diarrea o ferite infette (allegato II, cap. VIII, punto 2).',
    'Nessuna procedura di ritiro e richiamo (Reg. 178/2002, art. 19).']),
    p(f(R852 + '; ' + R178 + '; ' + d27(6) + '; ' + d193(6) + '; ' + d231(19)))),
  ('Modelli da adattare', p(
    'Non sono moduli ufficiali: i limiti restano vuoti perché li fissa il vostro piano.'),
    ul(['<strong>Registro temperature</strong>: data, ora, apparecchio, limite del piano, lettura, entro il limite sì o no, azione correttiva, nuova lettura, firma.',
      '<strong>Registro raffreddamento</strong>: data, preparazione, ora e temperatura di inizio e di fine, limite del piano, esito, firma.',
      '<strong>Piano di pulizia</strong>: che cosa, con quale prodotto, come, ogni quanto, chi esegue, chi verifica, dove si registra.',
      '<strong>Scheda non conformità</strong>: cosa è successo, prodotti e lotti, azione immediata, causa, azione per evitare che si ripeta, decisione sul prodotto, chi è stato informato, firma.',
      '<strong>Scheda allergeni per piatto</strong>: le 14 voci dell\'allegato II del Reg. 1169/2011, data dell\'ultimo aggiornamento, fonte (scheda tecnica, etichetta).',
      '<strong>Scheda formazione</strong>: nome, mansione, data, argomento, durata, chi ha formato, firme.']),
    p(f(R852 + ', art. 5, par. 2'))),
  ('Fare il giro dal telefono con Quickler', p(
    'Il piano HACCP vive nei registri: temperature, pulizie, merce ricevuta, azioni correttive. Con Quickler chi fa il giro risponde alle domande della vostra lista su WhatsApp o Telegram, con messaggi vocali, testo o foto del termometro e dell\'etichetta. Quickler mette ogni risposta al suo posto, nel vostro formato, e ricevete il resoconto in PDF o Word.',
    'Quello che non dite, Quickler non lo inventa. Chi fa il giro non installa nessuna app nuova. Ogni modifica che fate nel resoconto compare anche nei download.',
    PRICE)),
  ('Cosa Quickler non fa', p(
    'Quickler non scrive il vostro piano HACCP, non sceglie i vostri limiti critici, non notifica nulla alla ASL o al Comune e non sostituisce la formazione degli addetti. Le decisioni e la responsabilità restano dell\'operatore del settore alimentare. Quickler vi evita di riscrivere quello che avete già detto e fotografato durante il giro e vi lascia un resoconto ordinato da mostrare a chi lo chiede.')),
 ],
 faq=[
  ('Un piccolo bar deve avere il piano HACCP?', 'Sì. Chi lavora dopo la produzione primaria deve avere procedure permanenti basate sui principi HACCP (Reg. 852/2004, art. 5, par. 1 e 3), con documenti "adeguati alla natura e alle dimensioni dell\'impresa" (par. 2, lettera g). Breve, ma scritto.'),
  ('Una mensa aziendale gratuita o la cucina di una scuola sono soggette?', 'Sì. L\'impresa alimentare può essere pubblica o privata, "con o senza fini di lucro", e le mense di aziende e istituzioni sono commercio al dettaglio (Reg. 178/2002, art. 3, punti 2 e 7).'),
  ('Chi può scrivere il piano HACCP?', 'Il regolamento non lo riserva a un professionista. Chi elabora e gestisce la procedura deve avere "un\'adeguata formazione per l\'applicazione dei principi del sistema HACCP" (Reg. 852/2004, allegato II, cap. XII, punto 2). La responsabilità resta dell\'operatore (art. 1, par. 1, lettera a).'),
  ('Posso usare un manuale di settore?', 'Sì: i manuali si usano "su base volontaria" (Reg. 852/2004, art. 7) e come "ausilio" (art. 4, par. 6). Va comunque adattato alla vostra attività.'),
  ('Devo registrare l\'attività prima di aprire?', 'Sì: la notifica all\'autorità competente va fatta "prima dell\'avvio delle attività" (' + d27(6) + ', comma 2; Reg. 852/2004, art. 6, par. 2). Il canale (SCIA, SUAP, ASL) lo decide la vostra regione.'),
  ('Cosa devo scrivere nella notifica?', 'Almeno nome, denominazione sociale e forma giuridica, le attività svolte, anche a distanza, e l\'indirizzo (' + d27(6) + ', comma 2). L\'autorità può chiedere altri documenti (comma 3).'),
  ('Devo notificare ogni sede?', 'Sì, "ciascuno stabilimento" (Reg. 852/2004, art. 6, par. 2); lo stabilimento è "ogni unità" dell\'impresa (art. 2, par. 1, lettera c).'),
  ('Quanto costa la registrazione?', 'Le tariffe le fissano le regioni "sulla base del costo effettivo del servizio" (' + d193(8) + ', comma 3). L\'importo chiedetelo alla vostra ASL.'),
  ('Cosa rischio se non notifico?', 'Da 1.500 a 9.000 euro; da 500 a 3.000 euro se non comunicate le variazioni di uno stabilimento già registrato (' + d193(6) + ', comma 3).'),
  ('Cosa rischio senza piano HACCP?', 'Da 1.000 a 6.000 euro (' + d193(6) + ', comma 6). Lo stesso importo se il piano c\'è ma non lo applicate o lo applicate male (comma 8), o se non correggete entro il termine fissato dall\'autorità (comma 7).'),
  ('Cosa rischio se i locali non sono a norma?', 'Da 500 a 3.000 euro per i requisiti dell\'allegato II (' + d193(6) + ', comma 5). L\'autorità vi fissa "un congruo termine" per sistemare (comma 7).'),
  ('Posso pagare una multa ridotta?', 'Sì, entro sessanta giorni: un terzo del massimo o il doppio del minimo, se più favorevole (' + L689 + '; D.Lgs. 193/2007, art. 6, comma 15). Per il piano HACCP mancante sono ' + mr(1000, 6000) + ' euro.'),
  ('Queste sanzioni sono rivalutate come quelle della sicurezza sul lavoro?', 'No: le rivalutazioni del 2023 riguardano il D.Lgs. 81/2008. Per il D.Lgs. 193/2007 e il D.Lgs. 231/2017 valgono gli importi scritti nei testi (' + d193(6) + '; ' + d231(23) + ').'),
  ('A che temperatura deve stare il frigorifero?', 'Il Reg. 852/2004 non dà un numero: chiede di non interrompere la catena del freddo e di non conservare gli alimenti a temperature rischiose (allegato II, cap. IX, punto 5). Il limite lo fissa il vostro piano. I valori del D.P.R. 327/1980, art. 31, sono stampati con una nota di abrogazione.'),
  ('I +4 °C e i +65 °C del D.P.R. 327/1980 valgono ancora?', 'Non è chiaro dai testi: il decreto è abrogato con la salvezza delle disposizioni di esecuzione di alcuni articoli della L. 283/1962 (' + d27(18) + ', comma 1, lettera d). Se la vostra ASL li chiede, scriveteli nel piano.'),
  ('Devo registrare le temperature?', 'Le strutture devono permettere di controllare la temperatura e, "ove opportuno", di registrarla (Reg. 852/2004, allegato II, cap. I, punto 2, lettera d). Come e quando lo dice il vostro piano, che deve poter dimostrare il controllo (art. 5, par. 4).'),
  ('Per quanto tempo conservo i registri?', '"Per un periodo adeguato" (Reg. 852/2004, art. 5, par. 4, lettera c). La legge non dà anni: scrivete la durata nel piano.'),
  ('Devo indicare gli allergeni nei piatti serviti?', 'Sì: per gli alimenti non preimballati serviti dalle collettività l\'indicazione è obbligatoria, riconducibile a ciascun piatto, su menù, registro, cartello o sistema digitale (' + d231(19) + ', comma 8).'),
  ('Posso dire gli allergeni solo a voce?', 'No. Potete mettere un avviso che rimanda al personale, ma le informazioni devono risultare da una documentazione scritta e facilmente reperibile (' + d231(19) + ', comma 8).'),
  ('Cosa rischio se non indico gli allergeni?', 'Da 3.000 a 24.000 euro (' + d231(23) + ', comma 2); da 5.000 a 40.000 per i preimballati (' + d231(5) + ', comma 1). Le microimprese hanno la riduzione "sino ad un terzo" (' + d231(27) + ', comma 3).'),
  ('Devo avere una procedura di ritiro dei prodotti?', 'Il Reg. 178/2002, art. 19, obbliga ad avviare "immediatamente" il ritiro di un alimento non sicuro e ad avvisare le autorità. Tenerla scritta, con i numeri da chiamare, è la scelta pratica.'),
  ('Devo registrare i clienti a cui servo i pasti?', 'No: la tracciabilità chiede chi vi ha fornito e a quali imprese avete fornito (Reg. 178/2002, art. 18, par. 2 e 3); il consumatore finale non è un\'impresa (art. 3, punto 18).'),
  ('Ogni quanto viene la ASL?', 'In base al rischio, "con frequenza adeguata" e "di norma senza preavviso" (' + d27(4) + ', commi 1 e 2). La frequenza concreta la decide la vostra ASL.'),
  ('L\'ispettore può prendere campioni gratis?', 'Sì (' + d27(6) + ', comma 6). Avete diritto alla controperizia a vostre spese: l\'esame documentale va chiesto entro quindici giorni dall\'esito sfavorevole (' + d27(7) + ', comma 5).'),
  ('Cosa può fare la ASL se trova irregolarità?', 'Ordinare di rimediare, vietare la vendita, disporre richiamo e ritiro, chiudere tutta o parte dell\'attività per un periodo, sospendere la registrazione, con decisione scritta e motivata (Reg. 2017/625, art. 138).'),
  ('Vendere merce in cattivo stato di conservazione è reato?', 'Sì: è vietato dall\'art. 5, lettera b, e punito dall\'art. 6 della L. 283/1962 con arresto o ammenda. Si può estinguere rispettando la prescrizione dell\'organo accertatore e pagando un sesto del massimo dell\'ammenda (artt. 12-ter e 12-quater).'),
  ('Il libretto sanitario è ancora obbligatorio?', 'Non a livello statale: l\'art. 14 della L. 283/1962 e l\'art. 37 del D.P.R. 327/1980 sono stati abrogati dal D.L. 69/2013. Eventuali regole regionali chiedetele alla vostra ASL.'),
  ('Il corso per alimentaristi è obbligatorio? Quanto vale l\'attestato?', 'Il regolamento chiede formazione "in relazione al tipo di attività" (allegato II, cap. XII) e il D.Lgs. 27/2021 una formazione "adeguata alle mansioni" (art. 6, comma 7). Corsi, durata e validità li fissa la vostra regione.'),
  ('Un dipendente con diarrea può lavorare in cucina?', 'No, se c\'è probabilità di contaminare gli alimenti; deve avvisare subito il responsabile (Reg. 852/2004, allegato II, cap. VIII, punto 2).'),
  ('Cos\'è la cultura della sicurezza alimentare?', 'Un requisito aggiunto dal Reg. 2021/382: istituirla, mantenerla e "fornire prove che la dimostrino", in proporzione alla natura e alle dimensioni dell\'impresa (allegato II, cap. XI bis, punti 1 e 3).'),
  ('Posso donare le eccedenze della mensa?', 'Sì, verificando che gli alimenti siano sicuri e valutando scadenze, imballaggio, temperature di conservazione e trasporto (Reg. 852/2004, allegato II, cap. V bis).'),
  ('Un ristorante deve rispettare anche il Reg. 853/2004?', 'Di norma no: "salvo espressa indicazione contraria" non si applica al commercio al dettaglio, salvo se rifornite altri stabilimenti (Reg. 853/2004, art. 1, par. 5).'),
  ('Posso fare il giro di controllo su WhatsApp o Telegram?', 'Sì. Con Quickler rispondete alle domande della vostra lista su WhatsApp o Telegram, con voce, testo o foto, e ricevete il resoconto nel vostro formato in PDF o Word. Il piano HACCP e le decisioni restano vostri.'),
  ('Quanto costa Quickler?', PRICE),
 ])

# problem/solve (17 Dec 2026): Philip 11:52 and 12:10, every guide explains how Quickler solves the issue.
GUIDE['problem'] = {"eyebrow": "Il problema", "heading": "Registri che il piano HACCP deve avere, con limiti scelti da voi", "html": "<p>Il Reg. 852/2004 chiede di conservare «ogni altro documento e registrazione per un periodo adeguato» (art. 5, par. 4, lettera c) e di tenere le procedure «costantemente aggiornate». Non dà numeri per le temperature né anni di conservazione: li fissate voi nel piano. Il piano HACCP vive nei registri: temperature, pulizie, merce ricevuta, azioni correttive.</p>"}
GUIDE['solve'] = {"eyebrow": "Come lo risolve Quickler", "heading": "Il giro della cucina con i registri del vostro piano, a voce e con foto", "html": "<ol><li><strong>Preparate il Check una volta sola.</strong> Costruitelo dai registri del vostro piano. Domande: apparecchio e limite del piano, lettura della temperatura, lettura entro il limite del piano (Sì o No), azione correttiva, pulizie fatte, merce ricevuta, allergeni indicati.</li><li><strong>Inviatelo alla persona giusta.</strong> Inviatelo ora a chi apre o chiude la cucina, oppure ripetetelo nei giorni che scegliete, per esempio ogni giorno. Chi non ha risposto viene sollecitato su WhatsApp, e i vostri responsabili ricevono un'e-mail quando parte il sollecito.</li><li><strong>La persona sul posto risponde su WhatsApp o Telegram.</strong> Fa il giro e risponde con un messaggio vocale, un testo o la foto del termometro e dell'etichetta. Dopo ogni messaggio Quickler mostra ciò che non ha ancora detto. Nulla viene archiviato finché non dice «Fatto».</li><li><strong>Il Registro conserva le risposte.</strong> Ogni lettura resta con la sua foto, chi l'ha data e quando; un «No» su «lettura entro il limite del piano» può andare nell'Elenco da fare secondo la regola che fissate voi, e la cronologia delle modifiche resta.</li><li><strong>Consegnatelo.</strong> Condividete il Link, che si apre senza accesso, oppure scaricate il Registro in PDF, Word o foglio di calcolo, o in CSV per i registri.</li></ol><p>Ciò che fa risparmiare è la stesura. Un cliente ha misurato la propria dopo una visita in cantiere: da 1 a 2 ore alla scrivania a 12-22 minuti per controllare e inviare. Quickler registra ciò che il vostro team gli dice. Non scrive il piano HACCP, non sceglie i limiti critici, non notifica nulla alla ASL o al Comune e non sostituisce la formazione degli addetti.</p>"}
