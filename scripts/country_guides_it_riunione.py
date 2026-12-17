# Italian law guide: riunione periodica di prevenzione e protezione dai rischi (D.Lgs. 81/2008, art. 35), batch 5, 5 Dec 2026.
# Reviewed note: areas/website/country-notes/it-riunione-periodica-sicurezza-art-35.md, review log it-l5-review-riunione.md (log wins over note).
# Sources (read 5 Dec 2026 per the log): D.Lgs. 81/2008 vigente on Normattiva artt. 2, 4, 13, 15, 17, 18, 25, 33, 34, 35, 47, 48, 50, 55, 102, 104, 301, 301-bis;
# D.Lgs. 208/2026 artt. 3, 23, 28; D.Lgs. 758/1994 artt. 20, 21; INL notes 724 and 1201 of 2023.
# Sanction amounts: D.Lgs. 81/2008 through riv() (base printed, revalued pair computed; every pair matched to a row of the 1201 table by the gate).
from country_guides_it_common import base, d81, nrm, gl, il, DVR, PRICE, RIVAL, RIVAL_SHORT, INL724, INL1201, riv, eur, table, ul, ol, a
from country_guides_it_common import p as _p
def p(*ps): return _p(*[x for x in ps if x])

D758_20 = nrm('stato:decreto.legislativo:1994-12-19;758~art20', 'art. 20 D.Lgs. 758/1994')
D758_21 = nrm('stato:decreto.legislativo:1994-12-19;758~art21', 'art. 21 D.Lgs. 758/1994')
D208_3 = nrm('stato:decreto.legislativo:2026-11-02;208~art3', 'art. 3 D.Lgs. 208/2026')
D208_23 = nrm('stato:decreto.legislativo:2026-11-02;208~art23', 'art. 23 D.Lgs. 208/2026')
D208_28 = nrm('stato:decreto.legislativo:2026-11-02;208~art28', 'art. 28 D.Lgs. 208/2026')
D208_12 = nrm('stato:decreto.legislativo:2026-11-02;208~art12', 'art. 12 D.Lgs. 208/2026')
GCAN = gl('cantiere-notifica-preliminare-psc-pos', 'la nostra guida ai cantieri (notifica preliminare, PSC e POS)')
GSAN = gl('sorveglianza-sanitaria-medico-competente-art-41', 'la nostra guida alla sorveglianza sanitaria e al medico competente')
GFOR = gl('formazione-sicurezza-lavoratori-art-37', 'la nostra guida alla formazione dei lavoratori')

def bs(lo, hi): return f'da {eur(lo)} a {eur(hi)} euro'
def rv(lo, hi): return f'da {eur(riv(lo))} a {eur(riv(hi))} euro'
# checks against the 1201 table rows quoted in the log
assert (eur(riv(2000)), eur(riv(4000)), eur(riv(6600)), eur(riv(500)), eur(riv(1800))) == ('2.847,69', '5.695,36', '9.397,33', '711,92', '2.562,91')
QUARTO = eur((riv(4000) / 4).quantize(riv(1)))
assert QUARTO == '1.423,84'

GUIDE = base('riunione-periodica-sicurezza-art-35',
 title='Riunione periodica sicurezza: oltre 15 lavoratori, verbale (art. 35) | Quickler',
 desc='Riunione annuale della sicurezza nelle aziende con più di 15 lavoratori: chi partecipa, cosa si esamina, quando va rifatta, verbale, nuova lettera d-bis per i lavoratori delle piattaforme digitali e sanzioni (D.Lgs. 81/2008, art. 35).',
 h1='Riunione periodica di prevenzione e protezione dai rischi: chi convoca, chi partecipa, cosa si discute e il verbale (D.Lgs. 81/2008, art. 35).',
 lede='Nelle aziende e nelle unità produttive con più di 15 lavoratori il datore di lavoro indice almeno una volta all\'anno una riunione con il responsabile del servizio di prevenzione e protezione, il medico competente (ove nominato) e il rappresentante dei lavoratori per la sicurezza, e ne redige un verbale. È un documento che l\'organo di vigilanza può chiedere e che una piccola impresa di 16 persone spesso non ha mai fatto. Dal 2 dicembre 2026 l\'ordine del giorno ha un punto in più, la lettera d-bis, per i lavoratori delle piattaforme digitali. Questa guida è una spiegazione, non una consulenza legale; la verifica sul testo vigente di Normattiva è del 5 dicembre 2026.',
 take=['Con più di 15 lavoratori (cioè 16 o più, contati con le regole dell\'art. 4) la riunione si indice almeno una volta all\'anno (art. 35, comma 1; art. 18, comma 1, lettera v).',
  'Partecipano il datore di lavoro o un suo rappresentante, l\'RSPP, il medico competente "ove nominato" e l\'RLS (art. 35, comma 1).',
  'Si esaminano il DVR, l\'andamento di infortuni, malattie professionali e sorveglianza sanitaria, i criteri e l\'efficacia dei DPI, i programmi di formazione e, dal 2 dicembre 2026, la lettera d-bis sui lavoratori delle piattaforme digitali (art. 35, comma 2).',
  'La riunione ha luogo anche per significative variazioni delle condizioni di esposizione al rischio, comprese le nuove tecnologie (art. 35, comma 4).',
  'Della riunione deve essere redatto un verbale, a disposizione dei partecipanti per la consultazione (art. 35, comma 5). La legge letta non prescrive formato, firma o tempo di conservazione.',
  'Fino a 15 lavoratori non c\'è l\'obbligo annuale, ma "nelle ipotesi di cui al presente articolo" l\'RLS può chiedere "la convocazione di un\'apposita riunione" (art. 35, comma 4).',
  'Il giro di controllo, i punti dell\'ordine del giorno e il foglio firme si possono registrare con Quickler su WhatsApp o Telegram.'],
 panels=[
  ('Cosa chiede la legge', p(
    '"Nelle aziende e nelle unità produttive che occupano più di 15 lavoratori, il datore di lavoro, direttamente o tramite il servizio di prevenzione e protezione dai rischi, indice almeno una volta all\'anno una riunione" (' + d81(35, 'art. 35, comma 1') + ').'),
    ul(['<strong>Chi partecipa:</strong> datore di lavoro o suo rappresentante, responsabile del servizio di prevenzione e protezione (RSPP), medico competente "ove nominato", rappresentante dei lavoratori per la sicurezza (RLS).',
      '<strong>Cosa si esamina:</strong> il DVR, l\'andamento degli infortuni, delle malattie professionali e della sorveglianza sanitaria, i criteri e l\'efficacia dei DPI, i programmi di formazione e, dal 2 dicembre 2026, le misure per i lavoratori delle piattaforme digitali (lettera d-bis).',
      '<strong>Riunione anche per variazioni:</strong> in occasione di significative variazioni delle condizioni di esposizione al rischio, compresa l\'introduzione di nuove tecnologie (comma 4).',
      '<strong>Verbale</strong> a disposizione dei partecipanti (comma 5).',
      '<strong>Fino a 15 lavoratori</strong> non c\'è l\'obbligo annuale, ma "nelle ipotesi di cui al presente articolo" l\'RLS può chiedere "la convocazione di un\'apposita riunione" (comma 4).',
      '<strong>Cantieri</strong> con durata presunta dei lavori inferiore a 200 giorni lavorativi: la consultazione dell\'RLS sul piano di sicurezza (art. 102) vale come riunione dell\'art. 35, "salvo motivata richiesta" dell\'RLS (' + d81(104, 'art. 104, comma 1') + ').'])),
  ('Chi è obbligato', ul([
    'Il datore di lavoro di aziende e unità produttive con più di 15 lavoratori. L\'obbligo del datore di lavoro è anche all\'' + d81(18, 'art. 18, comma 1, lettera v') + ': "nelle unità produttive con più di 15 lavoratori, convocare la riunione periodica di cui all\'articolo 35".',
    '<strong>Conteggio:</strong> "più di 15" significa 16 o più. Per il computo non si contano, tra gli altri, collaboratori familiari (art. 230-bis c.c.), tirocinanti, volontari, lavoratori in prova, i lavoratori autonomi dell\'art. 2222 c.c. e i lavoratori a termine assunti in sostituzione di assenti con diritto alla conservazione del posto; gli interinali (somministrazione) e i part time si computano sulle ore effettivamente lavorate in un semestre (' + d81(4, 'art. 4, commi 1 e 2') + '). Nelle attività stagionali "il personale in forza si computa a prescindere dalla durata del contratto e dall\'orario di lavoro effettuato" (art. 4, comma 3). L\'elenco completo è nell\'art. 4: la lettera l-bis ("i lavoratori in prova") è stata introdotta dal D.Lgs. 106/2009 (elenco degli aggiornamenti di Normattiva).',
    '<strong>Unità produttiva:</strong> "stabilimento o struttura finalizzati alla produzione di beni o all\'erogazione di servizi, dotati di autonomia finanziaria e tecnico funzionale" (' + d81(2, 'art. 2, comma 1, lettera t') + ').',
    '<strong>Il servizio di prevenzione e protezione</strong> partecipa (' + d81(33, 'art. 33, comma 1, lettera e') + ': "a partecipare alle consultazioni [...] nonché alla riunione periodica di cui all\'articolo 35").',
    '<strong>Il medico competente</strong> "ove nominato" (art. 35, comma 1, lettera c). Il medico "comunica per iscritto, in occasione delle riunioni di cui all\'articolo 35", al datore di lavoro, all\'RSPP e agli RLS "i risultati anonimi collettivi della sorveglianza sanitaria effettuata" e ne spiega il significato (' + d81(25, 'art. 25, comma 1, lettera i') + ').',
    '<strong>L\'RLS</strong> partecipa (' + d81(50, 'art. 50, comma 1, lettera l') + '). L\'RLS è eletto o designato in tutte le aziende (' + d81(47, 'art. 47, comma 2') + '); sopra i 15 lavoratori dalle rappresentanze sindacali o, in assenza, dai lavoratori (art. 47, comma 4). Se le elezioni non si fanno, le funzioni sono esercitate dal rappresentante territoriale o di sito (art. 47, comma 8; ' + d81(48, 'art. 48, comma 1') + ').',
    'Se il datore di lavoro svolge lui stesso i compiti del servizio di prevenzione e protezione (' + d81(34, 'art. 34, comma 1') + ', nei casi dell\'allegato 2), le figure delle lettere a) e b) coincidono (nostra lettura: il testo dell\'art. 35 non lo regola).',
    '<strong>Fino a 15 lavoratori:</strong> "Nelle ipotesi di cui al presente articolo, nelle unità produttive che occupano fino a 15 lavoratori è facoltà del rappresentante dei lavoratori per la sicurezza chiedere la convocazione di un\'apposita riunione" (art. 35, comma 4, secondo periodo). Il testo dice "ipotesi di cui al presente articolo", non solo le variazioni del primo periodo del comma 4.'])),
  ('Quando e ogni quanto', table(['Cosa', 'Quando', 'Base'], [
      ['Riunione periodica', '"almeno una volta all\'anno"', 'art. 35, c. 1'],
      ['Riunione straordinaria', '"in occasione di eventuali significative variazioni delle condizioni di esposizione al rischio, compresa la programmazione e l\'introduzione di nuove tecnologie che hanno riflessi sulla sicurezza e salute dei lavoratori"', 'art. 35, c. 4'],
      ['Richiesta dell\'RLS (fino a 15 lavoratori)', '"nelle ipotesi di cui al presente articolo"', 'art. 35, c. 4'],
      ['Cantiere sotto 200 giorni lavorativi', 'la consultazione dell\'art. 102 vale come riunione, salvo motivata richiesta dell\'RLS', 'art. 104, c. 1'],
      ['Verbale', 'dopo la riunione, a disposizione dei partecipanti', 'art. 35, c. 5']]),
    p('La data di calendario (per esempio "entro il 31 dicembre") non è fissata dalla legge: "una volta all\'anno". La scelta di una data fissa è nostra proposta.')),
  ('Cosa dice la legge, articolo per articolo', p(
    '<strong>Art. 35 (testo in vigore dal 2 dicembre 2026).</strong> Comma 2, ordine del giorno: il datore di lavoro sottopone all\'esame dei partecipanti:'),
    ul(['a) il documento di valutazione dei rischi;',
      'b) l\'andamento degli infortuni e delle malattie professionali e della sorveglianza sanitaria;',
      'c) i criteri di scelta, le caratteristiche tecniche e l\'efficacia dei dispositivi di protezione individuale;',
      'd) i programmi di informazione e formazione dei dirigenti, dei preposti e dei lavoratori ai fini della sicurezza e della protezione della loro salute;',
      'd-bis) "le misure di prevenzione e di protezione per la tutela della salute e della sicurezza dei lavoratori delle piattaforme digitali, come definite ai sensi della legislazione vigente".']),
    p('<strong>Comma 3:</strong> possono essere individuati codici di comportamento e buone prassi, e obiettivi di miglioramento sulla base delle linee guida per un sistema di gestione della salute e sicurezza.',
      '<strong>Comma 4:</strong> "La riunione ha altresì luogo in occasione di eventuali significative variazioni delle condizioni di esposizione al rischio, compresa la programmazione e l\'introduzione di nuove tecnologie che hanno riflessi sulla sicurezza e salute dei lavoratori. Nelle ipotesi di cui al presente articolo, nelle unità produttive che occupano fino a 15 lavoratori è facoltà del rappresentante dei lavoratori per la sicurezza chiedere la convocazione di un\'apposita riunione."',
      '<strong>Comma 5:</strong> "Della riunione deve essere redatto un verbale che è a disposizione dei partecipanti per la sua consultazione".',
      '<strong>Altri articoli.</strong> Art. 18, comma 1, lettera v: obbligo di convocazione. Art. 33, comma 1, lettera e: il servizio di prevenzione partecipa. ' + d81(50, 'Art. 50') + ', comma 1, lettera l: l\'RLS partecipa; lettere h e i dello stesso comma: promuove misure di prevenzione e formula osservazioni in occasione di visite. ' + d81(17, 'Art. 17') + ': la valutazione dei rischi e la designazione dell\'RSPP non sono delegabili (lettere a e b).')),
  ('La modifica del 2026: la lettera d-bis', p(
    D208_23 + ', comma 1, lettera c): "all\'articolo 35, comma 2, dopo la lettera d) è aggiunta la seguente: «d-bis) ...»". ' + D208_28 + ', comma 1: "Il presente decreto entra in vigore il 2 dicembre 2026". Lo stesso art. 23 modifica anche l\'art. 2 (lavoratore "anche mediante piattaforme digitali"; datore di lavoro anche nelle piattaforme) e l\'art. 15, comma 1 (rischi da sistemi di monitoraggio e decisionali automatizzati, lettera a-bis). Normattiva, elenco degli aggiornamenti dell\'art. 35: "Il DECRETO LEGISLATIVO 2 novembre 2026, n. 208 (in G.U. 14/11/2026, n.266) a disposto [sic] (con l\'art. 23, comma 1, lettera c)) l\'introduzione della lettera d-bis) all\'art. 35, comma 2"; è l\'unica modifica dell\'articolo.',
    '<strong>Chi sono i lavoratori delle piattaforme digitali.</strong> Lo stesso D.Lgs. 208/2026 (' + D208_3 + ', comma 1), "ai fini del presente decreto", definisce: "piattaforma di lavoro digitale" chi eroga un servizio che soddisfa tutti questi requisiti: fornito almeno in parte a distanza con strumenti elettronici, su richiesta di un destinatario del servizio, che comporta "quale componente necessaria ed essenziale, l\'organizzazione della prestazione di lavoro svolta da individui a titolo oneroso" e "l\'uso di sistemi di monitoraggio automatizzati o di sistemi decisionali automatizzati" (lettera a); "lavoratore delle piattaforme digitali": "qualunque persona che svolga un lavoro mediante piattaforme digitali e che ha, o si ritiene che abbia, un contratto di lavoro o un rapporto di lavoro subordinato" (lettera d). Il comma 2 esclude le piattaforme che si limitano a fornire i mezzi con cui i prestatori raggiungono l\'utente finale "senza organizzare il lavoro svolto dagli individui".',
    'La lettera d-bis rinvia alla "legislazione vigente", non a questo articolo per nome: che la definizione da usare sia questa è nostra lettura. Per una piccola impresa che non è una piattaforma di lavoro digitale e non vi fa lavorare nessuno, la lettera d-bis non ha contenuto da discutere: si annota "non pertinente" (nostra osservazione).')),
  ('Cantieri sotto i 200 giorni lavorativi (art. 104)', p(
    'Art. 104, comma 1: "Nei cantieri la cui durata presunta dei lavori è inferiore ai duecento giorni lavorativi, l\'adempimento di quanto previsto dall\'articolo 102 costituisce assolvimento dell\'obbligo di riunione di cui all\'articolo 35, salvo motivata richiesta del rappresentante dei lavoratori per la sicurezza." L\'' + d81(102, 'art. 102') + ' è la consultazione dell\'RLS, da parte del datore di lavoro di ciascuna impresa esecutrice, "prima dell\'accettazione del piano di sicurezza e di coordinamento [...] e delle modifiche significative apportate allo stesso".')),
  ('Chi paga', p(
    'Il testo letto non regola un compenso per la riunione. L\'RLS "deve disporre del tempo necessario allo svolgimento dell\'incarico senza perdita di retribuzione" (art. 50, comma 2); il tempo di lavoro retribuito e gli strumenti sono stabiliti dalla contrattazione collettiva (art. 47, comma 5). "Le misure relative alla sicurezza, all\'igiene ed alla salute durante il lavoro non devono in nessun caso comportare oneri finanziari per i lavoratori" (' + d81(15, 'art. 15, comma 2') + ', riletto oggi).')),
  ('Come si fa la riunione e il verbale (proposta, salvo i punti di legge)', p(
    'Per la legge: i quattro partecipanti, i punti del comma 2 sottoposti dal datore di lavoro, il verbale a disposizione dei partecipanti. Il resto è proposta nostra:'),
    ol(['Convocazione scritta con data, ordine del giorno e DVR allegato.',
      'Presenze con firma (datore o rappresentante, RSPP, medico competente se nominato, RLS).',
      'Un punto del verbale per ogni lettera a-d (e d-bis dove pertinente): cosa è stato esaminato, decisioni, chi fa cosa, entro quando.',
      'Il verbale firmato e consegnato a ciascun partecipante o messo a disposizione.',
      'Collegare le azioni alle scadenze (formazione, DPI, sorveglianza).']),
    p('La legge non prescrive il formato né la firma del verbale né un tempo di conservazione.')),
  ('Esempio pratico', p(
    '<strong>Esempio inventato, nostro e illustrativo.</strong> Un\'officina meccanica ha 22 dipendenti a tempo indeterminato, più un tirocinante e due collaboratori familiari che per l\'art. 4 non si contano: i lavoratori da contare sono 22, sopra la soglia.'),
    ol(['A novembre il titolare convoca RSPP, medico competente e RLS.',
      'Ordine del giorno: DVR (aggiornato dopo l\'acquisto di una pressa), andamento di infortuni e malattie (un taglio, 4 giorni), sorveglianza sanitaria, DPI (guanti e cuffie: criteri di scelta, efficacia, sostituzione), programma di formazione del prossimo anno; punto d-bis: nessun lavoratore di piattaforma, annotato come non pertinente.',
      'Il medico consegna per iscritto i risultati anonimi collettivi della sorveglianza (art. 25, comma 1, lettera i).',
      'Il verbale elenca le decisioni (sostituire le cuffie, corso di aggiornamento per il preposto a marzo) e viene consegnato a ciascun partecipante.']),
    p('Dati inventati per l\'esempio.')),
  ('Chi controlla e quale norma vale', p(
    'Norma nazionale. Vigilanza: "è svolta dalla azienda sanitaria locale competente per territorio, dall\'Ispettorato nazionale del lavoro e, per quanto di specifica competenza, dal Corpo nazionale dei vigili del fuoco" (' + d81(13, 'art. 13, comma 1') + ', in vigore dal 31 dicembre 2025). Contratti collettivi: tempo e strumenti dell\'RLS, numero di RLS (art. 47, comma 5). Le definizioni del D.Lgs. 208/2026 (art. 3) sono lette sopra; eventuali decreti attuativi e indirizzi ministeriali sulla lettera d-bis non sono stati letti.')),
  ('Registri e conservazione', p(
    'Il verbale deve essere redatto e "a disposizione dei partecipanti per la sua consultazione" (comma 5). Conservazione nel tempo: non fissata nel testo letto; si propone di conservarlo con il DVR (nostra proposta).')),
  ('Sanzioni', p(
    'Il datore di lavoro e il dirigente sono puniti dall\'' + d81(55, 'art. 55, comma 5') + '. Per ogni violazione indichiamo l\'importo base scritto nel testo e, accanto, quello applicato oggi. Ogni coppia rivalutata corrisponde a una riga della tabella allegata alla nota INL n. 1201.',
    RIVAL),
    table(['Violazione', 'Base del testo', 'Dal 6 ottobre 2023'], [
      ['Mancata convocazione della riunione periodica: art. 18, comma 1, lettera v (art. 55, comma 5, lettera e)', 'ammenda ' + bs(2000, 4000), 'ammenda ' + rv(2000, 4000)],
      ['Violazione dell\'art. 35, comma 4: riunione per significative variazioni, o richiesta dell\'RLS fino a 15 lavoratori (art. 55, comma 5, lettera e; il comma 4 è citato per intero)', 'ammenda ' + bs(2000, 4000), 'ammenda ' + rv(2000, 4000)],
      ['Violazione dell\'art. 35, comma 2: punti da sottoporre all\'esame (art. 55, comma 5, lettera f)', 'sanzione amministrativa ' + bs(2000, 6600), rv(2000, 6600)],
      ['Violazione dell\'art. 35, comma 5: verbale (art. 55, comma 5, lettera h)', 'sanzione amministrativa ' + bs(500, 1800), rv(500, 1800)]]),
    ul(['<strong>Convocazione annuale.</strong> L\'art. 55, comma 5 non cita l\'art. 35, comma 1 (la convocazione annuale): la convocazione è sanzionata attraverso l\'art. 18, comma 1, lettera v, elencato nella lettera e). Letto il testo vigente (in vigore dal 7 aprile 2026; l\'ultima modifica, L. 11 marzo 2026, n. 34, art. 11, ha toccato solo la lettera c del comma 5). L\'art. 18 è in vigore dal 1 marzo 2026 per una modifica del comma 3.2 (D.L. 200/2025, conv. L. 26/2026); la lettera v non è cambiata.',
      '<strong>Rivalutazioni.</strong> Valgono per le violazioni commesse dal 6 ottobre 2023 (nota INL 724). L\'art. 55, comma 6-bis (raddoppio e triplicazione) non riguarda queste violazioni: è limitato all\'art. 18, comma 1, lettera g, e all\'art. 37, commi 1, 7, 9 e 10.',
      '<strong>Ammende (lettera e).</strong> Si applica la prescrizione del D.Lgs. 758/1994 anche per "la pena della sola ammenda" (' + d81(301, 'art. 301') + '). L\'organo di vigilanza fissa un termine per regolarizzare, che "In nessun caso [...] può superare i sei mesi", prorogabile una sola volta per non più di altri sei mesi (' + D758_20 + ', comma 1); se si adempie si paga "nel termine di trenta giorni, una somma pari al quarto del massimo dell\'ammenda" (' + D758_21 + ', comma 2): ' + QUARTO + ' euro per l\'ammenda da ' + eur(2000) + ' a ' + eur(4000) + ' (colonna "1/4 MAX" della tabella 1201, dal 6 ottobre 2023).',
      '<strong>Sanzioni amministrative (lettere f e h).</strong> Chi regolarizza entro il termine dato dal verbale di primo accesso ispettivo paga "una somma pari alla misura minima prevista dalla legge" (' + d81('301bis', 'art. 301-bis') + '): ' + eur(riv(2000)) + ' euro per la lettera f e ' + eur(riv(500)) + ' euro per la lettera h (colonna "diffida" della tabella 1201).',
      '<strong>Lettera d-bis.</strong> Nel testo letto la lettera d-bis (comma 2) rientra nel comma 2 e quindi nella lettera f) dell\'art. 55, comma 5: lettura del testo, non un chiarimento letto.',
      '<strong>Rivalutazione</strong> ogni cinque anni (' + d81(306, 'art. 306, comma 4-bis') + ').']),
    p('Fonti: ' + d81(55, 'art. 55') + '; ' + d81(18, 'art. 18') + '; ' + INL724 + ' e ' + INL1201 + '.')),
  ('Errori frequenti', ul([
    'Pensare che la riunione valga solo se si superano 15 dipendenti "a libro paga": per il computo valgono le regole dell\'art. 4 (alcune categorie non si contano; interinali e part time per ore).',
    'Fare la riunione senza il medico competente nominato o senza l\'RLS (se l\'RLS non è stato eletto, le funzioni sono del rappresentante territoriale: art. 47, comma 8, e art. 48).',
    'Dimenticare che il medico porta per iscritto i risultati anonimi collettivi della sorveglianza (art. 25, comma 1, lettera i).',
    'Non discutere i quattro punti del comma 2 (e d-bis dal 2 dicembre 2026).',
    'Non fare il verbale, o farlo senza metterlo a disposizione.',
    'Non riunirsi dopo un cambiamento rilevante (nuova macchina, nuovo processo): comma 4.',
    'Riunione "per telefono" senza traccia dei partecipanti: la legge letta non lo vieta né lo regola; resta la prova della partecipazione.'])),
  ('Norme collegate', ul([
    '<strong>DVR</strong> e novità del D.Lgs. 208/2026 (art. 15, comma 1, lettere a e a-bis; art. 2): ' + DVR + '.',
    '<strong>Cantieri:</strong> notifica preliminare, PSC e POS, art. 102 e art. 104: ' + GCAN + '.',
    '<strong>Sorveglianza sanitaria e medico competente</strong> (art. 41): ' + GSAN + '.',
    '<strong>Formazione dei preposti e dei dirigenti</strong> (art. 37): ' + GFOR + '.',
    '<strong>Lavoratori di piattaforme digitali:</strong> definizioni del D.Lgs. 208/2026, art. 3 (lette sopra) e obblighi propri delle piattaforme (per esempio ' + D208_12 + ', canali di segnalazione, e art. 15, comma 1, lettera z-bis D.Lgs. 81/2008).',
    '<strong>Contratto collettivo:</strong> RLS e ore.',
    '<strong>Sistemi di gestione</strong> (comma 3, lettera b): le linee guida UNI-INAIL non sono state lette.'])),
  ('Come lo registrate con Quickler', p(
    'Un Check "Riunione periodica" può chiedere: data, luogo, presenti (nome e ruolo), punti d\'ordine del giorno a, b, c, d (e d-bis), decisioni e responsabili, scadenze, motivo se è una riunione straordinaria, foto del foglio firme, verbale allegato.',
    PRICE),
    ol(['L\'azienda o l\'unità produttiva ha più di 15 lavoratori secondo l\'art. 4?',
      'Data dell\'ultima riunione periodica? Entro l\'anno?',
      'Chi ha partecipato? Medico competente nominato presente?',
      'L\'RLS ha partecipato?',
      'Il DVR è stato sottoposto?',
      'Infortuni, malattie professionali e sorveglianza sanitaria discussi?',
      'DPI: criteri, caratteristiche, efficacia discussi?',
      'Programmi di formazione di dirigenti, preposti e lavoratori discussi?',
      'Lavoratori di piattaforme digitali presenti? Punto d-bis trattato?',
      'Verbale presente e a disposizione?',
      'Riunioni per variazioni significative (nuove macchine o tecnologie)?',
      'Il medico competente ha comunicato per iscritto i risultati anonimi collettivi della sorveglianza?',
      'In cantiere sotto i 200 giorni lavorativi: consultazione dell\'RLS sul piano di sicurezza fatta (art. 102)? L\'RLS ha chiesto la riunione?'])),
  ('Cosa Quickler non fa', p(
    'Quickler non convoca la riunione al posto del datore di lavoro, non redige il verbale e non valuta se una variazione sia significativa. Raccoglie risposte, presenze e foto e le ordina nel Record. Ciò che non abbiamo potuto confermare: quale definizione di "lavoratori delle piattaforme digitali" valga per la lettera d-bis (la definizione letta è quella del D.Lgs. 208/2026, art. 3, che vale "ai fini del presente decreto"), gli eventuali decreti attuativi e indirizzi ministeriali; interpelli e circolari su modalità a distanza, forma del verbale, frequenza minima e conteggio di "una volta all\'anno" (anno solare o dodici mesi); la portata del comma 4, secondo periodo (se la richiesta dell\'RLS possa riguardare anche una riunione annuale, e non solo le variazioni); le linee guida UNI-INAIL.')),
  ('Fonti', ul([
    '<strong>D.Lgs. 81/2008</strong> sul testo vigente di Normattiva (ultimo aggiornamento dell\'atto pubblicato il 14/11/2026): ' + ', '.join(d81(n, f'art. {str(n).replace("bis", "-bis")}') for n in (2, 4, 13, 15, 17, 18, 25, 33, 34, 35, 47, 48, 50, 55, 102, 104, 301, '301bis', 306)) + '.',
    '<strong>D.Lgs. 2 novembre 2026, n. 208</strong> (G.U. n. 266 del 14 novembre 2026): ' + D208_3 + '; ' + D208_12 + '; ' + D208_23 + '; ' + D208_28 + '.',
    '<strong>D.Lgs. 758/1994:</strong> ' + D758_20 + '; ' + D758_21 + '.',
    '<strong>Importi rivalutati:</strong> ' + INL1201 + ' (integra la ' + INL724 + ').'])),
 ],
 faq=[
  ('Chi deve fare la riunione periodica?', 'Aziende e unità produttive con più di 15 lavoratori (' + d81(35, 'art. 35') + ', comma 1).'),
  ('Ogni quanto?', 'Almeno una volta all\'anno (comma 1), e in caso di significative variazioni (comma 4).'),
  ('Con 15 lavoratori devo farla?', 'No: "più di 15". Con esattamente 15 non c\'è l\'obbligo annuale; "nelle ipotesi di cui al presente articolo" l\'RLS può chiedere un\'apposita riunione (comma 4).'),
  ('Quanti sono i lavoratori ai fini della soglia?', 'Si applicano le regole di computo dell\'' + d81(4, 'art. 4') + '; alcune categorie (per esempio collaboratori familiari, tirocinanti, volontari, lavoratori in prova) non si contano; interinali e part time si computano a ore effettive nel semestre.'),
  ('Chi partecipa?', 'Datore di lavoro o suo rappresentante, RSPP, medico competente "ove nominato", RLS (comma 1).'),
  ('E se non ho un medico competente?', '"Ove nominato": se non è nominato non partecipa. La nomina dipende dalla sorveglianza sanitaria (art. 41).'),
  ('Chi la convoca?', 'Il datore di lavoro "direttamente o tramite il servizio di prevenzione e protezione" (comma 1).'),
  ('Cosa si discute?', 'Quattro punti (a-d) e dal 2 dicembre 2026 il punto d-bis (comma 2).'),
  ('Cos\'è il punto d-bis?', 'Le misure di prevenzione e protezione per i lavoratori delle piattaforme digitali (' + D208_23 + ').'),
  ('Devo discuterlo se non ho lavoratori di piattaforma?', 'Il testo non prevede esenzioni; si può annotare che non è pertinente (nostra osservazione).'),
  ('Quando è entrata in vigore la modifica?', 'Il 2 dicembre 2026 (' + D208_28 + ').'),
  ('Serve un verbale?', 'Sì (comma 5).'),
  ('Il verbale va firmato?', 'La legge letta non lo dice; lo dice la buona pratica (nostra).'),
  ('A chi va dato il verbale?', '"A disposizione dei partecipanti per la sua consultazione".'),
  ('Si può fare online?', 'La legge letta non regola il luogo né la modalità.'),
  ('E nei cantieri?', 'Se la durata presunta dei lavori è inferiore a 200 giorni lavorativi, la consultazione dell\'RLS sul piano di sicurezza e coordinamento (art. 102) vale come riunione dell\'art. 35, "salvo motivata richiesta" dell\'RLS (' + d81(104, 'art. 104') + ', comma 1). Unire la riunione ad altre riunioni non è vietato dal testo letto, purché ci siano i partecipanti dell\'art. 35 e i punti del comma 2 (nostra osservazione).'),
  ('Possono partecipare altre persone?', 'Il testo elenca quattro partecipanti; non vieta altri (nostra osservazione).'),
  ('Che differenza c\'è tra la riunione annuale e quella straordinaria?', 'La straordinaria si tiene per variazioni significative di esposizione, compresa l\'introduzione di nuove tecnologie (comma 4).'),
  ('Se ho meno di 15 lavoratori e compro una macchina nuova?', 'Non c\'è l\'obbligo annuale; l\'RLS può chiedere "un\'apposita riunione" (comma 4).'),
  ('Quanto costa non farla?', 'Per la convocazione, ammenda ' + bs(2000, 4000) + ' (' + rv(2000, 4000) + ' dal 6 ottobre 2023) via art. 18, comma 1, lettera v e art. 55, comma 5, lettera e (' + RIVAL_SHORT + ').'),
  ('E il verbale mancante?', 'Sanzione amministrativa ' + bs(500, 1800) + ' (' + rv(500, 1800) + ') per l\'art. 35, comma 5 (' + RIVAL_SHORT + ').'),
  ('E se non sottopongo il DVR?', 'Sanzione amministrativa ' + bs(2000, 6600) + ' per l\'art. 35, comma 2 (' + rv(2000, 6600) + ') (' + RIVAL_SHORT + ').'),
  ('L\'RLS deve essere retribuito per partecipare?', 'L\'RLS deve disporre del tempo necessario "senza perdita di retribuzione" (art. 50, comma 2); quantità di ore e strumenti sono fissati dalla contrattazione collettiva (art. 47, comma 5).'),
  ('Chi decide se un cambiamento è significativo?', 'Il testo non lo definisce; valutazione del datore di lavoro con l\'RSPP (nostra osservazione).'),
  ('La riunione sostituisce il DVR?', 'No: sottopone il DVR all\'esame; la valutazione dei rischi e la designazione dell\'RSPP restano non delegabili (art. 17, lettere a e b).'),
  ('E se in azienda non c\'è un RLS?', 'Se le elezioni non si fanno, le funzioni dell\'RLS sono esercitate dal rappresentante territoriale o di sito (art. 47, comma 8; art. 48, comma 1).'),
  ('Il medico competente cosa porta alla riunione?', 'Comunica per iscritto i risultati anonimi collettivi della sorveglianza sanitaria e ne spiega il significato (art. 25, comma 1, lettera i).'),
 ])

# problem/solve (17 Dec 2026): Philip 11:52 and 12:10, every guide explains how Quickler solves the issue.
GUIDE['problem'] = {"eyebrow": "Il problema", "heading": "La riunione annuale e il verbale, a disposizione dei partecipanti", "html": "<p>Nelle aziende e unità produttive con più di 15 lavoratori la riunione si indice «almeno una volta all'anno» (art. 35, comma 1), con il verbale «a disposizione dei partecipanti per la sua consultazione» (comma 5). Il testo letto non prescrive formato, firma o tempo di conservazione. Dal 2 dicembre 2026 l'ordine del giorno comprende anche la lettera d-bis.</p>"}
GUIDE['solve'] = {"eyebrow": "Come lo risolve Quickler", "heading": "Presenti, punti trattati, decisioni e foglio firme in un Registro", "html": "<ol><li><strong>Preparate il Check una volta sola.</strong> Costruitelo dal vostro verbale. Domande: data e luogo, presenti (nome e ruolo), punti dell'ordine del giorno, decisioni e responsabili, motivo se la riunione è straordinaria, foglio firme, verbale allegato.</li><li><strong>Inviatelo alla persona giusta.</strong> Inviatelo ora a chi tiene la riunione, oppure ripetetelo nei giorni che scegliete, per esempio una volta all'anno. Chi non ha risposto viene sollecitato su WhatsApp, e i vostri responsabili ricevono un'e-mail quando parte il sollecito.</li><li><strong>La persona sul posto risponde su WhatsApp o Telegram.</strong> Dopo la riunione manda la foto del foglio firme e dice a voce le decisioni. Dopo ogni messaggio Quickler mostra ciò che non ha ancora detto. Nulla viene archiviato finché non dice «Fatto».</li><li><strong>Il Registro conserva le risposte.</strong> Ogni riunione ha il suo Registro con data, presenti, decisioni, foto del foglio firme, chi ha risposto e quando. Un «No» su «verbale allegato» può andare nell'Elenco da fare secondo la regola che stabilite voi.</li><li><strong>Consegnatelo.</strong> Condividete il Link, che si apre senza accesso, con i partecipanti, oppure scaricate il Registro in PDF o Word da tenere con il DVR.</li></ol><p>Ciò che fa risparmiare è la stesura. Un cliente ha misurato la propria dopo una visita in cantiere: da 1 a 2 ore alla scrivania a 12-22 minuti per controllare e inviare. Quickler registra ciò che il vostro team gli dice. Non convoca la riunione al posto del datore di lavoro, non redige il verbale e non valuta se una variazione sia significativa.</p>"}
