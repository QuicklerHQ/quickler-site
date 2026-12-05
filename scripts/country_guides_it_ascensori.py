# Italian law guide: ascensori e montacarichi, verifica biennale e libretto (D.P.R. 162/1999), batch 5, 5 Dec 2026.
# Reviewed note: areas/website/country-notes/it-ascensori-verifica-biennale-dpr-162-1999.md, review log it-l5-review-ascensori.md (log wins over note).
# Sources (read 5 Dec 2026 per the log): D.P.R. 162/1999 vigente on Normattiva artt. 1, 2, 3, 4-bis, 8, 10, 11-19 (art. 18 also as in force to 15-3-2017);
# D.P.R. 23/2017; L. 167/2017 art. 23; D.Lgs. 17/2010 art. 3; D.M. 37/2008 artt. 1 e 8; D.Lgs. 149/2015 artt. 1 e 2; D.P.R. 462/2001 art. 1; Reg. (UE) 2023/1230.
# Sanctions: the note and log give NO amounts, so none are printed (no riv(), no RIVAL).
from country_guides_it_common import base, d81, nrm, gl, il, DVR, PRICE, eur, table, ul, ol, a
from country_guides_it_common import p as _p
def p(*ps): return _p(*[x for x in ps if x])

DPR = 'stato:decreto.del.presidente.della.repubblica:1999-04-30;162'
def dpr(n, label=None): return nrm(f'{DPR}~art{n}', label or f'art. {n}')
DPR_ACT = nrm(DPR, 'D.P.R. 30 aprile 1999, n. 162')
DPR23 = nrm('stato:decreto.del.presidente.della.repubblica:2017-01-10;23', 'D.P.R. 10 gennaio 2017, n. 23')
L167 = nrm('stato:legge:2017-11-20;167~art23', 'art. 23 L. 167/2017')
D17 = nrm('stato:decreto.legislativo:2010-01-27;17~art3', 'art. 3 D.Lgs. 17/2010')
DM37 = nrm('stato:decreto.ministeriale:2008-01-22;37~art8', 'art. 8 D.M. 37/2008')
DM37_1 = nrm('stato:decreto.ministeriale:2008-01-22;37~art1', 'art. 1 D.M. 37/2008')
D149 = nrm('stato:decreto.legislativo:2015-09-14;149~art2', 'artt. 1 e 2 D.Lgs. 149/2015')
D462 = nrm('stato:decreto.del.presidente.della.repubblica:2001-10-22;462~art1', 'art. 1 D.P.R. 462/2001')
REG = a('https://eur-lex.europa.eu/legal-content/IT/TXT/HTML/?uri=CELEX:32023R1230', 'Regolamento (UE) 2023/1230')
G71 = gl('verifiche-attrezzature-di-lavoro-art-71', 'la nostra guida ai controlli delle attrezzature di lavoro (art. 71)')
GEME = gl('gestione-emergenze-antincendio-dm-2-settembre-2021', 'la nostra guida alla gestione delle emergenze e agli addetti antincendio')
G462 = gl('verifica-impianti-messa-a-terra-dpr-462', 'la nostra guida alla verifica degli impianti di messa a terra (D.P.R. 462/2001)')

GUIDE = base('ascensori-verifica-biennale-dpr-162-1999',
 title='Ascensori: verifica ogni due anni, manutenzione e libretto (D.P.R. 162/1999) | Quickler',
 desc='Ascensore o montacarichi in un edificio: comunicazione al comune, matricola, manutenzione ogni sei mesi, verifica periodica ogni due anni, libretto, targa e fermo dell\'impianto (D.P.R. 162/1999). Con esempio e 25 domande.',
 h1='Ascensori e montacarichi: messa in esercizio, manutenzione semestrale, verifica biennale e libretto (D.P.R. 162/1999).',
 lede='Quasi ogni condominio, ufficio, scuola o magazzino con un montacarichi ha un impianto con un libretto e una scadenza biennale. Questa guida spiega, con l\'articolo accanto a ogni affermazione, cosa chiede il D.P.R. 162/1999 al proprietario dello stabile: la comunicazione al comune, la manutenzione, la verifica ogni due anni, il libretto e la targa, il fermo dell\'impianto. È una spiegazione, non una consulenza legale; la verifica sul testo vigente di Normattiva è del 5 dicembre 2026.',
 take=['Il proprietario dello stabile, o il suo legale rappresentante, deve fare "regolari manutenzioni" e sottoporre l\'impianto "a verifica periodica ogni due anni" (art. 13, comma 1).',
  'La manutenzione va affidata a una persona con certificato di abilitazione o a una ditta specializzata (art. 15, comma 1); il manutentore controlla almeno ogni sei mesi gli ascensori e almeno ogni anno i montacarichi, e annota tutto sul libretto (art. 15, comma 4).',
  'La messa in esercizio si comunica al comune (o alla provincia autonoma) entro sessanta giorni dalla dichiarazione di conformità; il comune assegna un numero di matricola entro trenta giorni (art. 12).',
  'Il libretto contiene verbali, dichiarazioni di conformità e comunicazioni; in cabina vanno le avvertenze per l\'uso e una targa con soggetto verificatore, installatore, matricola, portata e numero di persone (art. 16).',
  'Dopo un verbale negativo il comune dispone il fermo dell\'impianto fino alla verifica straordinaria con esito favorevole (art. 14, comma 1).',
  'Nel testo letto del D.P.R. non ci sono importi di sanzioni per il proprietario: le conseguenze scritte sono la sospensione del servizio e il fermo.',
  'Le scadenze e le visite si possono registrare con Quickler su WhatsApp o Telegram.'],
 panels=[
  ('Cosa chiede la legge', p(
    'Il ' + DPR_ACT + ' regola gli ascensori e i montacarichi. L\'esercizio dell\'impianto è disciplinato dal capo II (artt. 11-17): ' + dpr(11, 'art. 11') + ' ne definisce il campo. Per un edificio con un impianto, il proprietario deve:'),
    ul(['<strong>Comunicare la messa in esercizio</strong> al comune (o alla provincia autonoma) entro sessanta giorni dalla dichiarazione di conformità; il comune assegna la matricola entro trenta giorni (' + dpr(12) + ').',
      '<strong>Fare regolari manutenzioni</strong> e <strong>sottoporre l\'impianto a verifica periodica ogni due anni</strong> (' + dpr(13, 'art. 13, comma 1') + ').',
      '<strong>Affidare la manutenzione</strong> a persona munita di certificato di abilitazione o a ditta specializzata (' + dpr(15, 'art. 15, comma 1') + '). Il manutentore controlla almeno ogni sei mesi gli ascensori e almeno ogni anno i montacarichi e annota i risultati sul libretto (art. 15, comma 4).',
      '<strong>Tenere il libretto</strong> con verbali, dichiarazioni di conformità e comunicazioni e <strong>mettere in cabina avvertenze e targa</strong> (' + dpr(16) + ').',
      '<strong>Dopo un verbale negativo o un incidente di notevole importanza,</strong> l\'impianto si ferma fino alla verifica straordinaria con esito favorevole (' + dpr(14) + ').'])),
  ('Chi è obbligato', ul([
    '<strong>Il proprietario dello stabile</strong> in cui l\'impianto è installato, o il suo legale rappresentante (' + dpr(12) + ', ' + dpr(13) + ', ' + dpr(15) + ' e ' + dpr(16) + '). In un condominio è il condominio, tramite l\'amministratore (nostra lettura: il testo dice solo "proprietario dello stabile, o il suo legale rappresentante"). Se la vostra impresa è in affitto, il testo parla di proprietario: leggete il contratto (nostra osservazione, la legge letta non tratta l\'inquilino).',
    '<strong>Il manutentore:</strong> persona con certificato di abilitazione, ditta specializzata o operatore comunitario con specializzazione equivalente, "a mezzo di personale abilitato" (art. 15, comma 1). Il certificato è rilasciato dal prefetto dopo una prova teorico-pratica; ' + L167 + ', comma 1, lo rende valido in tutto il territorio nazionale e fissa la commissione d\'esame (cinque funzionari nominati dal prefetto). Il comma 4 dello stesso articolo autorizza il Governo a modificare il D.P.R. 162 con un regolamento; l\'atto su Normattiva non risulta aggiornato dopo il 27/11/2017.',
    '<strong>Il soggetto verificatore,</strong> sempre a mezzo di tecnici laureati in ingegneria (' + dpr(13, 'art. 13, comma 1') + '): a) l\'ASL, o l\'ARPA dove le disposizioni regionali le danno la competenza; b) "la direzione territoriale del lavoro del Ministero del lavoro e delle politiche sociali" per gli impianti in stabilimenti industriali o aziende agricole; c) la direzione generale del trasporto pubblico locale del Ministero delle infrastrutture e dei trasporti, per gli ascensori dei servizi di pubblico trasporto terrestre; d) gli organismi notificati per le valutazioni di conformità degli allegati V o VIII; e) gli organismi di ispezione "di tipo A" accreditati (UNI CEI EN ISO/IEC 17020:2012). La lettera b usa ancora il vecchio nome: quale ufficio dell\'Ispettorato del lavoro la sostituisca oggi non è scritto nel testo letto (' + D149 + ': l\'Ispettorato nazionale del lavoro, con sedi territoriali, svolge le attività ispettive del Ministero, ma non nomina le verifiche degli ascensori; non confermato). Le amministrazioni statali con propri ruoli tecnici possono verificare i propri impianti (comma 5).',
    '<strong>Campo di applicazione</strong> (' + dpr(11, 'art. 11') + ', capo II, che regola l\'esercizio): ascensori, montacarichi e apparecchi di sollevamento che rispondono alla definizione di ascensore con velocità non superiore a 0,15 m/s. Non vale per: miniere e navi; corsa inferiore a 2 m; apparecchi azionati a mano; apparecchi non installati stabilmente; montacarichi con portata pari o inferiore a 25 kg (art. 11, comma 2).',
    '<strong>Esclusi dal regolamento</strong> (' + dpr(1, 'art. 1, comma 3') + '): tra gli altri gli ascensori da cantiere (lettera b), gli impianti a fune, gli apparecchi da cui si effettuano lavori, quelli installati in mezzi di trasporto, quelli collegati a una macchina e destinati solo all\'accesso ai posti di lavoro (lettera i), le scale mobili e i marciapiedi mobili (lettera m). La lettera a esclude anche gli apparecchi fino a 0,15 m/s, ma l\'art. 1 vale "quando non diversamente specificato" e il capo II (artt. 11-17) li richiama espressamente: per l\'esercizio (comunicazione, manutenzione, verifica) seguono queste regole. Per le attrezzature da cantiere vedete la guida sulle verifiche art. 71 (capitolo Norme collegate).'])),
  ('Quando e ogni quanto', table(['Cosa', 'Scadenza', 'Base'], [
      ['Comunicazione di messa in esercizio al comune', 'entro sessanta giorni dalla dichiarazione di conformità; oltre il termine serve un verbale di verifica straordinaria di attivazione', 'art. 12, commi 2 e 2-bis'],
      ['Matricola', 'il comune la assegna entro trenta giorni', 'art. 12, comma 3'],
      ['Verifica periodica', 'ogni due anni', 'art. 13, comma 1'],
      ['Verifica straordinaria', 'dopo verbale negativo, dopo incidenti di notevole importanza, dopo modifiche costruttive', 'art. 14'],
      ['Manutenzione periodica', 'tenendo conto delle esigenze dell\'impianto e "comunque" con le operazioni del comma 3', 'art. 15, comma 3'],
      ['Controlli del manutentore su paracadute, limitatore di velocità, funi, isolamento, terra', 'almeno una volta ogni sei mesi per gli ascensori, almeno una volta all\'anno per i montacarichi', 'art. 15, comma 4']])),
  ('Cosa dice la legge, articolo per articolo', p(
    '<strong>' + dpr(12, 'Art. 12, messa in esercizio') + '.</strong> La messa in esercizio "è soggetta a comunicazione, da parte del proprietario o del suo legale rappresentante, al comune competente per territorio o alla provincia autonoma competente secondo il proprio statuto". La comunicazione, entro sessanta giorni dalla dichiarazione di conformità (art. 4-bis, comma 2, o D.Lgs. 17/2010 art. 3, comma 3, lettera e), contiene: indirizzo, velocità, portata, corsa, fermate e azionamento; installatore o fabbricante; copia della dichiarazione di conformità; ditta di manutenzione abilitata ai sensi del D.M. 37/2008 che ha accettato l\'incarico; soggetto incaricato delle verifiche periodiche che ha accettato l\'incarico. Comma 5: "È fatto divieto di porre o mantenere in esercizio impianti per i quali non siano state effettuate, ovvero aggiornate ... le comunicazioni". Comma 6: il comune "ordina l\'immediata sospensione del servizio in caso di inosservanza degli obblighi imposti dal presente regolamento". Comma 7: gli organi di controllo segnalano al comune le inosservanze che rilevano.',
    '<strong>' + dpr(13, 'Art. 13, verifiche periodiche') + '.</strong> Il proprietario "è tenuto ad effettuare regolari manutenzioni dell\'impianto ... nonché a sottoporre lo stesso a verifica periodica ogni due anni". La verifica è fatta da tecnici con laurea in ingegneria dei soggetti elencati (comma 1). Il verificatore rilascia il verbale al proprietario e alla ditta di manutenzione e, se negativo, ne comunica l\'esito al comune (comma 2). La verifica accerta che le parti da cui dipende la sicurezza siano efficienti, che i dispositivi di sicurezza funzionino e che le prescrizioni precedenti siano state osservate; il verificatore fa eseguire le operazioni dal manutentore (comma 3). Il proprietario fornisce "i mezzi e gli aiuti indispensabili" (comma 4). Le spese sono a carico del proprietario (comma 6).',
    '<strong>' + dpr(14, 'Art. 14, verifiche straordinarie') + '.</strong> Dopo un verbale negativo il comune "dispone il fermo dell\'impianto fino alla data della verifica straordinaria con esito favorevole"; il proprietario la chiede ai soggetti dell\'art. 13 dopo aver rimosso le cause, e il verbale deve "evidenziare in modo dettagliato" quella rimozione (comma 1). In caso di "incidenti di notevole importanza, anche se non sono seguiti da infortunio", il proprietario dà immediata notizia al comune, che dispone il fermo; per la rimessa in servizio serve una verifica straordinaria positiva (comma 2). Anche per le modifiche costruttive (' + dpr(2, 'art. 2') + ', lettera cc: cambio di velocità, portata, corsa, azionamento, sostituzione di macchinario, cabina con telaio, quadro elettrico, porte di piano e altri componenti principali) la verifica straordinaria è eseguita dai soggetti dell\'art. 13 (comma 3). Le spese sono a carico del proprietario.',
    '<strong>' + dpr(15, 'Art. 15, manutenzione') + '.</strong> Il manutentore verifica periodicamente almeno il funzionamento dei dispositivi meccanici, idraulici ed elettrici e delle porte e serrature, lo stato di funi e catene, pulizia e lubrificazione (comma 3). Almeno ogni sei mesi per gli ascensori (ogni anno per i montacarichi): integrità ed efficienza di paracadute, limitatore di velocità e altri dispositivi di sicurezza; funi, catene e attacchi; isolamento dell\'impianto elettrico e collegamenti con la terra; e "ad annotare i risultati di queste verifiche sul libretto" (comma 4). Il manutentore provvede anche alla manovra di emergenza, che in caso di necessità può essere fatta anche da personale di custodia o altro personale competente, autorizzato dal proprietario e istruito (comma 2). Promuove tempestivamente la riparazione delle parti rotte o logorate (comma 5). Se rileva un pericolo in atto "deve fermare l\'impianto, fino a quando esso non sia stato riparato" e informa proprietario, verificatore e comune (comma 7). Il proprietario provvede prontamente alle riparazioni e sostituzioni (comma 6).',
    '<strong>' + dpr(16, 'Art. 16, libretto e targa') + '.</strong> Il libretto contiene i verbali delle verifiche periodiche e straordinarie, gli esiti delle visite di manutenzione, le copie delle dichiarazioni di conformità, delle comunicazioni al comune e della comunicazione di matricola. Il proprietario ne assicura la disponibilità alle verifiche periodiche o straordinarie e ai controlli di vigilanza (comma 2). In ogni cabina ("supporto del carico"), a cura del proprietario: avvertenze per l\'uso e una targa con soggetto verificatore, installatore o fabbricante e numero di fabbricazione, matricola, portata in chilogrammi, numero massimo di persone se del caso.',
    '<strong>' + dpr(17, 'Art. 17, divieti') + '.</strong> Vietato l\'uso ai minori di 12 anni non accompagnati (comma 1); per gli "ascensori a cabine multiple a moto continuo" divieto ai ciechi, alle persone con abolita o diminuita funzionalità degli arti e ai minori di dodici anni, anche se accompagnati (comma 2).',
    '<strong>' + dpr(19, 'Art. 19, norme transitorie') + '.</strong> Per gli impianti privi di certificazione CE o licenza, la messa in servizio è legittima se, entro il 30 settembre 2002, il proprietario ha trasmesso l\'esito positivo del collaudo (comma 3). Per gli impianti vecchi è utile controllare il libretto (nostra osservazione).')),
  ('Chi paga', p(
    'Verifiche periodiche e straordinarie: "a carico del proprietario dello stabile" (art. 13, comma 6; art. 14, comma 4). Manutenzione: il proprietario "è tenuto ad affidare" e provvede alle riparazioni (art. 15, commi 1 e 6). Chi paga se l\'edificio è in locazione: il testo letto indica il proprietario; eventuali accordi di contratto non sono trattati.')),
  ('Come tenere il libretto e il registro', p(
    'Per la legge il libretto è il registro (' + dpr(16) + '). Proposta nostra: tenerne anche una copia digitale con matricola, ditta di manutenzione (con abilitazione), ente verificatore, data dell\'ultima e della prossima verifica, verbali, visite semestrali con esito, incidenti e richieste di intervento. La copia digitale non sostituisce il libretto "disponibile all\'atto delle verifiche" (art. 16, comma 2): non abbiamo letto una norma che ne autorizzi la sola forma digitale.')),
  ('Esempio pratico', p(
    '<strong>Esempio inventato, nostro e illustrativo.</strong> Uno studio professionale è proprietario di una palazzina con un ascensore da 4 persone e 8 fermate, messo in esercizio nel marzo 2012. Le date (calcolate in codice) e i fatti sono inventati per l\'esempio.'),
    ol(['Il libretto ha sette verbali biennali (marzo 2014, 2016, 2018, 2020, 2022, 2024, 2026) e le visite semestrali del manutentore.',
      'L\'ultima verifica è del 12 marzo 2026, quindi la prossima va fatta entro il 12 marzo 2028, che è una domenica (contare i due anni dall\'ultima verifica è la nostra lettura: il testo dice solo "ogni due anni").',
      'Il legale rappresentante dello studio la chiede da gennaio 2028 all\'organismo di ispezione incaricato (indicato nella comunicazione al comune).',
      'Il verbale è negativo per un guasto al limitatore di velocità. L\'organismo comunica l\'esito al comune (art. 13, comma 2), che dispone il fermo (art. 14, comma 1).',
      'Il manutentore ripara; il proprietario chiede la verifica straordinaria, il cui verbale descrive la riparazione; con esito favorevole l\'impianto riparte.']),
    p('Se i presupposti del vostro caso sono diversi, cambia la risposta: l\'esempio non è una consulenza.')),
  ('Chi interviene: competenze', p(
    'Il D.P.R. è nazionale. Il comune: matricola, fermo e sospensione (art. 12, art. 14). Le verifiche: ASL o ARPA, l\'ufficio territoriale del lavoro per stabilimenti industriali e aziende agricole, il Ministero delle infrastrutture per il trasporto pubblico, gli organismi notificati e gli organismi di ispezione di tipo A accreditati (art. 13). Il prefetto: il certificato di abilitazione del manutentore (art. 15). Le regole di dettaglio regionali non sono state lette.')),
  ('Registri e conservazione', p(
    'Il libretto raccoglie verbali e documenti (' + dpr(16) + '). Un tempo di conservazione non è fissato nel testo letto. L\'installatore conserva la documentazione tecnica e la dichiarazione di conformità UE per dieci anni dall\'immissione sul mercato (' + dpr('4bis', 'art. 4-bis, comma 3') + '): è un obbligo dell\'installatore, non del proprietario.')),
  ('Sanzioni', p(
    'Nel testo vigente letto (articoli 1, 2, 4-bis, 11-17 e 19) non ci sono importi di sanzioni a carico del proprietario, e questa guida non ne indica. L\'art. 18, abrogato dal ' + DPR23 + ', non era una norma di sanzioni: era una "norma di rinvio" sulle procedure di certificazione e sulle tariffe (testo in vigore fino al 15-3-2017, letto).',
    'Le conseguenze scritte sono amministrative e immediate: il divieto di mantenere in esercizio senza comunicazione (' + dpr(12, 'art. 12, comma 5') + '), la sospensione del servizio ordinata dal comune (art. 12, comma 6), il fermo dopo un verbale negativo (' + dpr(14, 'art. 14, comma 1') + ') e, per gli incidenti, il fermo fino alla verifica straordinaria (art. 14, comma 2).',
    'L\'art. 12, comma 6, fa salvo "l\'eventuale accertamento di responsabilità civile, nonché penale a carico del proprietario dell\'immobile e/o dell\'installatore e/o del fabbricante". Eventuali sanzioni pecuniarie per la verifica omessa non sono state cercate in altri atti.')),
  ('Errori frequenti', ul([
    'Pensare che basti il contratto di manutenzione: la verifica biennale è un\'altra cosa, a carico del proprietario, fatta da un soggetto dell\'art. 13.',
    'Non avere il libretto in mano alla verifica (art. 16, comma 2).',
    'Manutentore senza abilitazione o ditta senza abilitazione D.M. 37/2008 (art. 12, comma 2, lettera e; art. 15, comma 1).',
    'Comunicazione dopo oltre sessanta giorni senza verbale di verifica straordinaria (art. 12, comma 2-bis).',
    'Modifica (cabina, quadro, porte) senza nuova comunicazione e verifica straordinaria (art. 12, comma 4; art. 14, comma 3).',
    'Non fermare l\'ascensore dopo un incidente importante (art. 14, comma 2).'])),
  ('Cosa altro controllare', ul([
    '<strong>Messa a terra:</strong> i collegamenti a terra dell\'ascensore li verifica il manutentore ogni sei mesi (art. 15, comma 4, lettera c). Se l\'edificio è un luogo di lavoro, l\'impianto di terra rientra nel D.P.R. 462/2001 (' + D462 + ': impianti elettrici di messa a terra "collocati nei luoghi di lavoro"; il D.P.R. 462 non nomina gli ascensori).',
    '<strong>Imprese abilitate:</strong> gli impianti di sollevamento sono nel D.M. 37/2008, ' + DM37_1 + ', comma 2, lettera f ("ascensori, di montacarichi, di scale mobili e simili"): lavori di installazione, trasformazione e manutenzione straordinaria a imprese abilitate (' + DM37 + ', comma 1).',
    '<strong>Montacarichi e apparecchi fino a 0,15 m/s nuovi:</strong> oggi la dichiarazione richiamata dall\'art. 12 è quella CE dell\'' + D17 + ', comma 3, lettera e. Dal 14 gennaio 2027 la direttiva macchine 2006/42/CE è abrogata e sostituita dal ' + REG + ' (artt. 51 e 54); i prodotti già immessi sul mercato prima restano in regola (art. 52). Il D.P.R. 162 non è ancora stato adeguato: chiedete all\'installatore quale dichiarazione allegare.',
    '<strong>Regolamenti</strong> del comune e della regione sul servizio di ispezione, e regole proprie del condominio: non lette.',
    '<strong>Norme UNI EN 81-20 e 81-50</strong> (costruzione): a pagamento, non lette.'])),
  ('Norme collegate', ul([
    '<strong>Attrezzature da cantiere:</strong> montacarichi e ascensori da cantiere sono esclusi dal D.P.R. 162 (art. 1, comma 3, lettera b); vedete ' + G71 + ' (art. 71 D.Lgs. 81/2008 e Allegato VII).',
    '<strong>Antincendio:</strong> gli ascensori non si usano per l\'esodo salvo quelli realizzati per questo scopo: ' + GEME + ' (D.M. 2 settembre 2021).',
    '<strong>Messa a terra:</strong> ' + G462 + '.'])),
  ('Come lo registrate con Quickler', p(
    'La persona sul lavoro risponde alle domande per WhatsApp o Telegram; il Record (una pagina con download PDF e Word e un Link condivisibile) conserva le risposte e le foto. Un Record per impianto. Le domande seguenti sono il modello della lista di controllo.',
    PRICE),
    ol(['Impianto in servizio permanente, con matricola?',
      'Comunicazione al comune fatta? Data?',
      'Chi è il manutentore e quale abilitazione ha?',
      'Libretto presente e aggiornato?',
      'Data dell\'ultima verifica biennale e chi l\'ha fatta?',
      'Esito dell\'ultimo verbale?',
      'Visite semestrali annotate sul libretto?',
      'Targa in cabina con i cinque dati?',
      'Modifiche costruttive dall\'ultima verifica?',
      'Incidenti importanti negli ultimi due anni?'])),
  ('Cosa Quickler non fa', p(
    'Quickler non fa la manutenzione, non esegue la verifica biennale e non sostituisce il libretto: raccoglie risposte e foto di chi fa il giro e le ordina nel Record. Ciò che non abbiamo potuto confermare: le sanzioni pecuniarie per la verifica omessa o la manutenzione non affidata, le procedure del comune per cambiare il soggetto verificatore e le regole regionali, gli articoli 5, 6, 6-bis, 7 e 9 e gli allegati del D.P.R. 162 (non servono al proprietario), quale ufficio sostituisca oggi la "direzione territoriale del lavoro", la dichiarazione da allegare per i nuovi montacarichi dal 14 gennaio 2027, la posizione dell\'inquilino e le norme UNI EN 81.')),
  ('Fonti', ul([
    '<strong>D.P.R. 162/1999</strong> sul testo vigente di Normattiva (atto aggiornato al 27/11/2017), artt. 1, 2, 3, 4-bis, 8, 10, 11-19: ' + DPR_ACT + '; ' + dpr(1) + ', ' + dpr(2) + ', ' + dpr('4bis', 'art. 4-bis') + ', ' + dpr(11) + ', ' + dpr(12) + ', ' + dpr(13) + ', ' + dpr(14) + ', ' + dpr(15) + ', ' + dpr(16) + ', ' + dpr(17) + ', ' + dpr(19) + '.',
    '<strong>' + DPR23 + '</strong> (modifiche, direttiva 2014/33/UE).',
    '<strong>L. 20 novembre 2017, n. 167:</strong> ' + L167 + ' (abilitazione dei manutentori).',
    '<strong>D.Lgs. 27 gennaio 2010, n. 17:</strong> ' + D17 + ' (dichiarazione CE di conformità delle macchine).',
    '<strong>' + REG + ' (macchine),</strong> artt. 51 e 54.',
    '<strong>D.M. 22 gennaio 2008, n. 37:</strong> ' + DM37_1 + ', comma 2, lettera f, e ' + DM37 + ', comma 1.',
    '<strong>D.Lgs. 149/2015:</strong> ' + D149 + '.',
    '<strong>D.P.R. 462/2001:</strong> ' + D462 + '.'])),
 ],
 faq=[
  ('Ogni quanto si verifica un ascensore?', 'Ogni due anni (' + dpr(13, 'art. 13') + ', comma 1).'),
  ('Chi fa la verifica?', 'Un soggetto dell\'art. 13, comma 1, con tecnici laureati in ingegneria: ASL (o ARPA dove la regione lo prevede), organismi notificati, organismi di ispezione di tipo A accreditati; per stabilimenti industriali e aziende agricole "la direzione territoriale del lavoro" (vecchio nome nel testo); per gli ascensori del trasporto pubblico il Ministero delle infrastrutture.'),
  ('Chi paga la verifica?', 'Il proprietario dello stabile (art. 13, comma 6).'),
  ('Basta il manutentore?', 'No: il manutentore esegue le operazioni durante la verifica (art. 13, comma 3), ma la verifica è dell\'ente.'),
  ('Ogni quanto passa il manutentore?', 'Il testo dice "periodicamente" con le operazioni del comma 3 e almeno ogni sei mesi per gli ascensori, ogni anno per i montacarichi, per i controlli del comma 4 (' + dpr(15, 'art. 15') + ').'),
  ('Cosa deve controllare ogni sei mesi?', 'Paracadute, limitatore di velocità e altri dispositivi di sicurezza; funi, catene e attacchi; isolamento elettrico e messa a terra; e annotare sul libretto (art. 15, comma 4).'),
  ('Cos\'è il libretto?', 'Il registro dei verbali, delle visite di manutenzione, delle dichiarazioni di conformità e delle comunicazioni (' + dpr(16, 'art. 16') + ', comma 1).'),
  ('Cosa c\'è sulla targa?', 'Soggetto verificatore, installatore o fabbricante e numero di fabbricazione, matricola, portata complessiva, numero massimo di persone se del caso (art. 16, comma 3).'),
  ('Quando comunico al comune?', 'Entro sessanta giorni dalla dichiarazione di conformità (' + dpr(12, 'art. 12') + ', comma 2).'),
  ('E se sono in ritardo?', 'Serve un verbale di verifica straordinaria di attivazione (art. 12, comma 2-bis).'),
  ('Chi assegna la matricola?', 'Il comune, entro trenta giorni (art. 12, comma 3).'),
  ('Posso tenere in funzione un ascensore senza comunicazione?', 'No: "È fatto divieto di porre o mantenere in esercizio" (art. 12, comma 5).'),
  ('Cosa succede se il verbale è negativo?', 'Il comune dispone il fermo fino alla verifica straordinaria favorevole (' + dpr(14, 'art. 14') + ', comma 1).'),
  ('Dopo un incidente?', 'Il proprietario dà immediata notizia al comune per gli incidenti "di notevole importanza, anche se non sono seguiti da infortunio"; il comune dispone il fermo (art. 14, comma 2).'),
  ('Quali modifiche richiedono verifica straordinaria?', 'Quelle dell\'art. 2, comma 1, lettera cc (velocità, portata, corsa, azionamento, sostituzione di componenti principali) (art. 14, comma 3; art. 12, comma 4).'),
  ('Chi può fare la manutenzione?', 'Una persona con certificato di abilitazione, una ditta specializzata o un operatore comunitario equivalente, con personale abilitato (art. 15, comma 1).'),
  ('Il manutentore deve fare anche la manovra di emergenza?', 'Sì; in caso di necessità può farla anche il personale di custodia o altro personale competente, autorizzato dal proprietario e istruito (art. 15, comma 2).'),
  ('Il montacarichi è un ascensore?', 'Il capo II vale anche per i montacarichi (' + dpr(11, 'art. 11') + ', comma 1), con eccezioni di portata, corsa e azionamento (art. 11, comma 2).'),
  ('Un montacarichi sotto 25 kg?', 'Escluso (art. 11, comma 2, lettera e: portata pari o inferiore a 25 kg).'),
  ('I bambini possono usarlo?', 'Vietato ai minori di 12 anni non accompagnati (' + dpr(17, 'art. 17') + ', comma 1).'),
  ('Esistono sanzioni in euro?', 'Nel testo letto non ci sono importi per il proprietario; le conseguenze scritte sono la sospensione e il fermo.'),
  ('L\'ascensore del cantiere segue lo stesso regolamento?', 'No: gli ascensori da cantiere sono esclusi (' + dpr(1, 'art. 1') + ', comma 3, lettera b); vedete la guida sulle verifiche art. 71 (capitolo Norme collegate).'),
  ('Se cambio l\'amministratore?', 'La comunicazione è del proprietario "o del suo legale rappresentante" (art. 12, comma 1): serve conservare libretto e verbali.'),
  ('Se il mio ente verificatore cessa?', 'Il testo letto non dice come cambiare: la comunicazione indica il soggetto che ha accettato l\'incarico (art. 12, comma 2, lettera f); non abbiamo letto una procedura per la modifica.'),
  ('I dati del libretto si possono tenere solo in digitale?', 'Il testo parla di "libretto" disponibile; non abbiamo letto una norma che ammetta la sola forma digitale.'),
 ])
