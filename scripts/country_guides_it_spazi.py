# Italian law guide: spazi confinati e ambienti sospetti di inquinamento (D.P.R. 177/2011, D.Lgs. 81/2008 artt. 66, 121, Allegato IV punto 3), batch 5, 5 Dec 2026.
# Reviewed note: areas/website/country-notes/it-spazi-confinati-dpr-177-2011.md, review log it-l5-review-spazi.md (log wins over note).
# Sources (read 5 Dec 2026 per the log): DPR 177/2011 artt. 1-4 on Normattiva; D.Lgs. 81/2008 vigente artt. 2, 6, 13, 15, 21, 26, 27, 55, 63, 64, 66, 68, 77, 121, 159, 301 and Allegato IV punto 3;
# D.Lgs. 276/2003 artt. 75-76; D.Lgs. 758/1994 artt. 20-21; Accordo Stato-Regioni 17 aprile 2025 (Rep. atti 59/CSR); Manuale illustrato del Ministero del lavoro;
# Ministero del lavoro nota 11649/2013 and INL note 694, 1937, 859 of 2024 (Testo unico INL appendix); INL notes 724 and 1201 of 2023.
# Sanction amounts: D.Lgs. 81/2008 through riv() (base printed, revalued pair computed; every pair matched to a row of the 1201 table by the gate).
from country_guides_it_common import base, d81, nrm, gl, il, DVR, PRICE, RIVAL, RIVAL_SHORT, INL724, INL1201, riv, eur, table, ul, ol, a
from country_guides_it_common import p as _p
def p(*ps): return _p(*[x for x in ps if x])

def dpr(n, label=None): return nrm(f'stato:decreto.del.presidente.della.repubblica:2011-09-14;177~art{n}', label or f'art. {n} DPR 177/2011')
DPR = nrm('stato:decreto.del.presidente.della.repubblica:2011-09-14;177', 'D.P.R. 14 settembre 2011, n. 177')
DPRPDF = a('https://www.lavoro.gov.it/sites/default/files/documenti-e-norme/normative/Documents/2011/20110914_DPR_177.pdf', 'stesso testo sul sito del Ministero del lavoro')
D276_75 = nrm('stato:decreto.legislativo:2003-09-10;276~art75', 'art. 75 D.Lgs. 276/2003')
D276_76 = nrm('stato:decreto.legislativo:2003-09-10;276~art76', 'art. 76 D.Lgs. 276/2003')
D758 = nrm('stato:decreto.legislativo:1994-12-19;758~art21', 'artt. 20 e 21 D.Lgs. 758/1994')
ALL4 = a('https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2008-04-09;81', 'Allegato IV sull\'albero del D.Lgs. 81/2008 su Normattiva')
ACC = a('https://www.statoregioni.it/media/owuphvgy/p-9-csr-atto-rep-n-59-17apr2025.pdf', 'Accordo Stato-Regioni 17 aprile 2025 (Rep. atti n. 59/CSR)')
GU = a('https://www.gazzettaufficiale.it/atto/serie_generale/caricaDettaglioAtto/originario?atto.dataPubblicazioneGazzetta=2025-05-24&atto.codiceRedazionale=25A03080', 'G.U. n. 119 del 24 maggio 2025')
MAN = a('https://www.lavoro.gov.it/temi-e-priorita/salute-e-sicurezza/focus-on/commissione-consultiva-permanente/Documents/manuale-ambienti-confinati.pdf', 'Manuale illustrato per lavori in ambienti sospetti di inquinamento o confinati')
TU7 = a('https://www.ispettorato.gov.it/files/2025/07/TU-81-08-Ed.-Luglio-2025.pdf', 'edizione di luglio 2025')
TU1 = a('https://www.ispettorato.gov.it/files/2025/01/TU-81-08-Ed.-Gennaio-2025-1.pdf', 'edizione di gennaio 2025')
GDUV = gl('duvri-appalti-art-26', 'la nostra guida al DUVRI e agli appalti')
GDPI = gl('dpi-dispositivi-protezione-individuale-art-74-79', 'la nostra guida ai DPI')
GFOR = gl('formazione-sicurezza-lavoratori-art-37', 'la nostra guida alla formazione dei lavoratori')
GSAN = gl('sorveglianza-sanitaria-medico-competente-art-41', 'la nostra guida alla sorveglianza sanitaria')
GCAN = gl('cantiere-notifica-preliminare-psc-pos', 'la nostra guida ai cantieri')

def bs(lo, hi): return f'da {eur(lo)} a {eur(hi)} euro'
def rv(lo, hi): return f'da {eur(riv(lo))} a {eur(riv(hi))} euro'

GUIDE = base('spazi-confinati-dpr-177-2011',
 title='Spazi confinati: DPR 177/2011, requisiti, corso e procedura di ingresso | Quickler',
 desc='Lavori in pozzi, fogne, cisterne, serbatoi e silos: chi può entrare (DPR 177/2011), corso di 12 ore dell\'Accordo 2025, cosa deve fare il committente, procedura, modulo di autorizzazione, assistenza esterna e sanzioni.',
 h1='Spazi confinati e ambienti sospetti di inquinamento: qualificazione, formazione, procedura di ingresso e sanzioni.',
 lede='Una cisterna interrata da pulire, una fossa biologica, un serbatoio, un silos, un pozzetto: se è un ambiente sospetto di inquinamento o confinato, chi ci lavora può farlo solo se l\'impresa o il lavoratore autonomo è "qualificato" ai sensi del D.P.R. 177/2011, e il committente ha obblighi propri. Questa guida spiega, con l\'articolo accanto a ogni affermazione, cosa chiedono il D.P.R. 177/2011, gli articoli 66 e 121 e l\'Allegato IV, punto 3 del D.Lgs. 81/2008, e cosa dice il corso di 12 ore dell\'Accordo Stato-Regioni 17 aprile 2025. È una spiegazione, non una consulenza legale; la verifica sul testo vigente di Normattiva è del 5 dicembre 2026.',
 take=['Il D.P.R. 177/2011 dice chi può lavorare in ambienti sospetti di inquinamento o confinati: solo imprese e lavoratori autonomi "qualificati" con otto requisiti (art. 2).',
  'Formazione: dal 24 maggio 2025 c\'è il corso dell\'Accordo Stato-Regioni 17 aprile 2025 (Parte II, punto 7): almeno 12 ore (4 di parte giuridico-tecnica, 8 di pratica), solo in presenza, con test e prove pratiche; aggiornamento ogni cinque anni, almeno 4 ore di pratica.',
  'Il committente deve informare chi entra sui rischi del luogo, per un tempo non inferiore a un giorno, e nominare un proprio rappresentante che vigila (art. 3, commi 1 e 2). Questo vale quando affida il lavoro a un\'impresa appaltatrice o a un autonomo e ha la disponibilità giuridica dei luoghi (art. 1, comma 3).',
  'Durante tutte le fasi deve essere adottata ed efficacemente attuata una procedura di lavoro specifica, comprensiva della eventuale fase di soccorso (art. 3, comma 3).',
  'Il testo di legge non dice come si chiama il documento di ingresso né chi lo firma. Il Manuale del Ministero propone un modulo di autorizzazione all\'ingresso: è una proposta, non un obbligo di legge.',
  'La mancata osservanza del regolamento fa perdere la qualificazione (art. 3, comma 4).',
  'L\'accesso in pozzi neri, fogne, camini, fosse, gallerie, recipienti, condutture e caldaie dove sia possibile il rilascio di gas deleteri è vietato senza aver prima accertato l\'assenza di pericolo o risanato l\'atmosfera (art. 66, reato contravvenzionale).',
  'Il DUVRI serve anche per lavori brevi: l\'esonero dei cinque uomini-giorno non vale per le attività in ambienti confinati del D.P.R. 177/2011 (art. 26, comma 3-bis).',
  'Il giro di controllo, le prove dell\'aria e le foto si possono registrare con Quickler su WhatsApp o Telegram.'],
 panels=[
  ('Cosa chiede la legge', p(
    'Il ' + DPR + ' è una norma breve (' + dpr(1, 'articoli 1') + ' a 3 più la clausola finanziaria dell\'' + dpr(4, 'art. 4') + ', tutti in vigore dal 23 novembre 2011 e mai modificati; ' + DPRPDF + ', ma il testo di riferimento è Normattiva). Colpisce le piccole imprese che fanno manutenzione di serbatoi, vasche, fosse biologiche, pozzetti, silos, cisterne, caldaie e condotte, e le imprese che li appaltano. Il registro da tenere è concreto: l\'autorizzazione all\'ingresso, la procedura, le prove dell\'aria, la formazione e l\'addestramento.'),
    ul(['<strong>Qualificazione:</strong> solo imprese e lavoratori autonomi "qualificati" con otto requisiti, tutti da avere (art. 2, comma 1).',
      '<strong>Formazione:</strong> corso dell\'Accordo Stato-Regioni 17 aprile 2025, Parte II, punto 7, almeno 12 ore (4 di parte giuridico-tecnica, 8 di pratica), solo in presenza, con test e prove pratiche; aggiornamento ogni cinque anni, almeno 4 ore di parte pratica.',
      '<strong>Informazione del committente:</strong> prima dell\'accesso, per un tempo non inferiore a un giorno, e un rappresentante del committente che vigila (art. 3, commi 1 e 2).',
      '<strong>Procedura di lavoro</strong> specifica durante tutte le fasi, comprensiva della eventuale fase di soccorso (art. 3, comma 3).',
      '<strong>Perdita della qualificazione</strong> se il regolamento non è rispettato (art. 3, comma 4).',
      '<strong>Divieto di accesso</strong> dove sia possibile il rilascio di gas deleteri senza aver accertato l\'assenza di pericolo o risanato l\'atmosfera (art. 66 D.Lgs. 81/2008).',
      '<strong>DUVRI</strong> anche per i lavori sotto i cinque uomini-giorno (art. 26, comma 3-bis D.Lgs. 81/2008).',
      'Il testo di legge non dice come si chiama il documento di ingresso né chi lo firma: il modulo di autorizzazione è una proposta del Manuale del Ministero, non un obbligo di legge.'])),
  ('Chi è obbligato', ul([
    '<strong>Imprese e lavoratori autonomi</strong> che svolgono "qualsiasi attività lavorativa nel settore degli ambienti sospetti di inquinamento o confinati" (' + dpr(2, 'art. 2, comma 1') + '). Il campo è definito dall\'' + dpr(1, 'art. 1, comma 2') + ': lavori in ambienti sospetti di inquinamento degli articoli 66 e 121 del D.Lgs. 81/2008 e negli ambienti confinati dell\'Allegato IV, punto 3.',
    '<strong>Il datore di lavoro committente,</strong> per gli obblighi dell\'art. 3, commi 1 e 2 e dell\'art. 2, comma 2 (subappalti), solo se affida i lavori a terzi e ha la disponibilità giuridica dei luoghi (art. 1, comma 3, che richiama l\'' + d81(26, 'art. 26, comma 1') + ').',
    '<strong>Il datore di lavoro che entra di persona:</strong> l\'art. 2, comma 1, lettere d) e f), e l\'art. 3, comma 1, lo citano ("ove impiegato" nella lettera d e nell\'art. 3; "ivi compreso il datore di lavoro" nella lettera f), quindi anche lui deve essere informato, formato e addestrato.',
    '<strong>Lavoratori autonomi e imprese familiari:</strong> l\'art. 2, comma 1, lettera b) richiede la "integrale e vincolante applicazione" dell\'' + d81(21, 'art. 21, comma 2') + ' del D.Lgs. 81/2008. L\'art. 21, comma 2 dà a questi soggetti la facoltà, a proprie spese, di sorveglianza sanitaria (art. 41) e di corsi di formazione (art. 37): per lavorare negli spazi confinati quella facoltà diventa un requisito. La nota INL 694 del 24 gennaio 2024 lo dice per la sorveglianza sanitaria: l\'obbligo "vale per tutte le tipologie di azienda e quindi anche per i lavoratori autonomi, soprattutto in termini di sorveglianza sanitaria".',
    '<strong>Chi lavora in un luogo proprio, senza appalto:</strong> gli articoli 2, comma 1 e 3, comma 3 non sono limitati dall\'art. 1, comma 3 (che limita solo art. 2, comma 2 e art. 3, commi 1 e 2). La nota del Ministero del lavoro prot. 11649 del 27 giugno 2013 lo conferma: "la restante parte del D.P.R. n. 177/2011 è applicabile anche a chi svolge i lavori in ambienti confinati o sospetti di inquinamento senza ricorso ad appaltatori o a lavoratori autonomi esterni".'])),
  ('Quando e ogni quanto', p(
    'Il D.P.R. non fissa una scadenza periodica. L\'unica cadenza fissa è l\'aggiornamento della formazione: ogni cinque anni, almeno 4 ore di parte pratica (Accordo 2025, Parte III, punto 5). Le altre cose da fare cadono in tre momenti:'),
    table(['Momento', 'Cosa', 'Fonte'], [
      ['Prima di affidare o accettare il lavoro', 'qualificazione dell\'impresa, compreso il corso di 12 ore per chi entra; verifica dell\'idoneità tecnico professionale. Per la nota ministeriale del 2013 la verifica del committente comprende anche i requisiti dell\'art. 2 del D.P.R.', 'art. 2 DPR 177/2011; art. 26, c. 1, lett. a; art. 1, c. 4 DPR'],
      ['Prima dell\'accesso', 'informazione del committente, almeno un giorno; accertamento dell\'assenza di pericolo o risanamento dell\'atmosfera; isolamento', 'art. 3, c. 1 DPR; art. 66; Allegato IV, punti 3.2.1 e 3.2.2'],
      ['Durante tutte le fasi', 'procedura di lavoro efficacemente attuata; assistenza esterna', 'art. 3, c. 3 DPR; Allegato IV, punto 3.2.3'],
      ['Ogni cinque anni', 'aggiornamento della formazione: almeno 4 ore di parte pratica', 'Accordo 2025, Parte III, punto 5']]),
    p('Il Manuale propone di ripetere le verifiche dopo ogni interruzione, prima della ripresa dei lavori (nota dei moduli 1a e 1b, pagine 29 e 32): è una proposta, non un obbligo di legge.',
      '<strong>Termine transitorio già scaduto.</strong> L\'Accordo 2025 chiedeva che il corso del punto 7 fosse "concluso entro e non oltre il termine di 12 mesi dall\'entrata in vigore" (pag. 117), cioè entro il 24 maggio 2026 (l\'Accordo è entrato in vigore il giorno della pubblicazione in G.U., sabato 24 maggio 2025). I corsi già fatti prima, con contenuti conformi, "sono riconosciuti" e l\'aggiornamento parte dalla data di fine corso scritta nell\'attestato.')),
  ('Cosa dice la legge, articolo per articolo', p(
    '<strong>D.P.R. 177/2011, ' + dpr(1, 'art. 1') + '.</strong> Il regolamento disciplina "il sistema di qualificazione delle imprese e dei lavoratori autonomi destinati ad operare nel settore degli ambienti sospetti di inquinamento o confinati", "in attesa della definizione di un complessivo sistema di qualificazione" previsto dagli articoli 6, comma 8, lettera g) e 27 del D.Lgs. 81/2008. Si applica ai lavori "in ambienti sospetti di inquinamento di cui agli articoli 66 e 121" e "negli ambienti confinati di cui all\'allegato IV, punto 3". Il comma 3 limita gli articoli 2, comma 2 e 3, commi 1 e 2 al caso di affidamento a un\'impresa appaltatrice o a un autonomo, quando il committente ha la disponibilità giuridica dei luoghi. Il comma 4 conserva, per quei casi, i criteri di verifica dell\'idoneità tecnico-professionale dell\'art. 26, comma 1, lettera a.',
    '<strong>D.P.R. 177/2011, ' + dpr(2, 'art. 2') + '.</strong> Qualificazione: otto requisiti (lettere a-h), tutti da avere:'),
    ul(['a) "integrale applicazione delle vigenti disposizioni in materia di valutazione dei rischi, sorveglianza sanitaria e misure di gestione delle emergenze";',
      'b) per imprese familiari e autonomi, "integrale e vincolante applicazione anche del comma 2 dell\'articolo 21" del D.Lgs. 81/2008;',
      'c) personale "in percentuale non inferiore al 30 per cento della forza lavoro, con esperienza almeno triennale" in questi lavori, assunto a tempo indeterminato oppure con altre tipologie contrattuali o di appalto purché "preventivamente certificati ai sensi del Titolo VIII, Capo I, del decreto legislativo 10 settembre 2003, n. 276"; l\'esperienza "deve essere necessariamente in possesso dei lavoratori che svolgono le funzioni di preposto";',
      'd) informazione e formazione di tutto il personale, compreso il datore di lavoro ove impiegato, "specificamente mirato alla conoscenza dei fattori di rischio propri di tali attività, oggetto di verifica di apprendimento e aggiornamento"; contenuti e modalità da fissare con accordo in Conferenza Stato-Regioni (vedi sotto, Accordo 2025);',
      'e) possesso di DPI, strumentazione e attrezzature idonei e addestramento al loro uso, coerentemente con gli articoli 66 e 121 e l\'Allegato IV, punto 3;',
      'f) addestramento di tutto il personale, datore di lavoro compreso, sulla applicazione delle procedure di sicurezza;',
      'g) rispetto delle previsioni sul DURC "ove applicabili";',
      'h) integrale applicazione della parte economica e normativa della contrattazione collettiva di settore, compreso il versamento all\'eventuale ente bilaterale.']),
    p('Comma 2: nessun subappalto "se non autorizzati espressamente dal datore di lavoro committente e certificati" ai sensi del D.Lgs. 276/2003; il regolamento vale anche per i subappaltatori.',
      '<strong>Come leggono l\'art. 2 il Ministero e l\'INL.</strong>'),
    ul(['<strong>Il 30 per cento</strong> "deve intendersi riferita al personale impiegato su quello specifico lavoro che esegue le attività di cui all\'art. 1, comma 2, indipendentemente dal numero complessivo della forza lavoro della stessa azienda" (nota Ministero del lavoro prot. 11649 del 27 giugno 2013; ripreso dalla nota INL 694 del 24 gennaio 2024).',
      '<strong>Certificazione dei contratti:</strong> la nota INL 694/2024 chiedeva di certificare, negli appalti, anche i contratti a tempo indeterminato del personale dell\'appaltatore. Poco dopo la nota INL 1937 del 7 marzo 2024 ha detto che l\'INL ha proposto di modificare il D.P.R., "la cui attuale formulazione è indubbiamente suscettibile di diverse interpretazioni", e che nel frattempo vale una lettura "letterale": vanno certificati "esclusivamente i contratti di lavoro c.d. "atipici" e non anche i contratti di lavoro subordinato a tempo indeterminato". Non va certificato il contratto commerciale di appalto (nota 694). Al 5 dicembre 2026 il D.P.R. su Normattiva non risulta modificato.',
      '<strong>Chi certifica:</strong> le commissioni di certificazione dell\'' + D276_76 + ' (enti bilaterali, Ispettorati territoriali del lavoro e province, università registrate, Ministero del lavoro nei casi della lettera c-bis, consigli provinciali dei consulenti del lavoro). Per la competenza territoriale vedi le note INL 694/2024 e 859/2024.']),
    p('<strong>D.P.R. 177/2011, ' + dpr(3, 'art. 3') + '.</strong>'),
    ul(['<strong>Comma 1:</strong> prima dell\'accesso tutti i lavoratori dell\'appaltatore (e il datore di lavoro se entra) o i lavoratori autonomi devono essere "puntualmente e dettagliatamente informati dal datore di lavoro committente" su caratteristiche dei luoghi, tutti i rischi (anche quelli dei precedenti utilizzi) e misure di prevenzione ed emergenza. L\'attività "va realizzata in un tempo sufficiente e adeguato all\'effettivo completamento del trasferimento delle informazioni e, comunque, non inferiore ad un giorno".',
      '<strong>Comma 2:</strong> il committente individua un proprio rappresentante, con adeguate competenze in salute e sicurezza, che abbia svolto le attività "di cui all\'articolo 2, comma 1, lettere c) ed f)" e conosca i rischi dei luoghi, che "vigili in funzione di indirizzo e coordinamento" e per limitare il rischio da interferenza con il personale del committente.',
      '<strong>Comma 3:</strong> "Durante tutte le fasi delle lavorazioni" una procedura di lavoro "specificamente diretta a eliminare o, ove impossibile, ridurre al minimo i rischi", "comprensiva della eventuale fase di soccorso e di coordinamento con il sistema di emergenza del Servizio sanitario nazionale e dei Vigili del Fuoco"; può corrispondere a una buona prassi se validata dalla Commissione consultiva permanente (' + d81(2, 'art. 2, comma 1, lettera v, D.Lgs. 81/2008') + ').',
      '<strong>Comma 4:</strong> il mancato rispetto "determina il venir meno della qualificazione necessaria per operare, direttamente o indirettamente".']),
    p('<strong>D.P.R. 177/2011, ' + dpr(4, 'art. 4') + '.</strong> Clausola di invarianza finanziaria. Nessuna sanzione negli articoli 1-4.')),
  ('Il corso dell\'Accordo Stato-Regioni 17 aprile 2025 (Parte II, punto 7)', p(
    'Il corso dell\'art. 2, lettera d) è definito dall\'' + ACC + ', approvato in ' + GU + ', in vigore dal giorno della pubblicazione.'),
    ul(['<strong>Titolo:</strong> "Corso per lavoratori, datori di lavoro e lavoratori autonomi che operano in ambienti sospetti di inquinamento o confinati (dpr n. 177/2011)". "Il presente corso è valido per gli obblighi formativi di cui all\'art.2, lett. d), DPR n. 177/2011" (pag. 40).',
      '<strong>Durata minima 12 ore:</strong> modulo giuridico-tecnico 4 ore (normativa, definizioni, analisi degli infortuni, fattori di rischio, atmosfere con difetto o eccesso di ossigeno, agenti chimici, esplosione e incendio, seppellimento, cadute, procedure di ingresso e uscita, monitoraggio dell\'atmosfera, ventilazione, sorveglianza sanitaria); parte pratica 8 ore (procedure di emergenza e recupero dell\'infortunato, simulazioni con DPI, apparecchi per le vie respiratorie, imbracature, tripode, rilevatori di gas, sistemi di comunicazione) (pagg. 40-41).',
      '<strong>Docenti:</strong> esperienza professionale documentata almeno triennale nel settore, pratica per il modulo pratico (pag. 41).',
      '<strong>Solo in presenza:</strong> videoconferenza ed e-learning "non consentita", sia per il corso sia per l\'aggiornamento (Parte IV, punto 3.5, pagg. 104-105).',
      '<strong>Verifica:</strong> test (almeno 30 domande, 70% di risposte esatte) e prove pratiche; per l\'aggiornamento prova pratica e colloquio (pagg. 109-110).',
      '<strong>Aggiornamento:</strong> "con cadenza quinquennale e con durata minima di 4 ore relative alla parte pratica" (Parte III, punto 5); non può essere fatto con convegni o seminari (Parte III, premessa, pag. 82).',
      '<strong>Formazione pregressa:</strong> corso da concludere entro 12 mesi dall\'entrata in vigore (24 maggio 2026, scaduto); corsi precedenti conformi riconosciuti (pag. 117).']),
    ),
  ('D.Lgs. 81/2008, art. 66 e art. 121', p(
    '<strong>' + d81(66, 'Art. 66') + '.</strong> Vietato "consentire l\'accesso dei lavoratori in pozzi neri, fogne, camini, fosse, gallerie e in generale in ambienti e recipienti, condutture, caldaie e simili, ove sia possibile il rilascio di gas deleteri", senza che sia stata "previamente accertata l\'assenza di pericolo per la vita e l\'integrità fisica dei lavoratori" o senza "previo risanamento dell\'atmosfera mediante ventilazione o altri mezzi idonei". Se c\'è dubbio, i lavoratori "devono essere legati con cintura di sicurezza, vigilati per tutta la durata del lavoro e, ove occorra, forniti di apparecchi di protezione". L\'apertura deve consentire "l\'agevole recupero di un lavoratore privo di sensi".',
    '<strong>' + d81(121, 'Art. 121') + '</strong> (Titolo IV, "Presenza di gas negli scavi"). Lavori entro pozzi, fogne, cunicoli, camini e fosse: misure contro gas o vapori tossici, asfissianti, infiammabili o esplosivi (comma 1); se la presenza di gas tossici o asfissianti è accertata o da temere e non si possono assicurare aerazione e bonifica, DPI delle vie respiratorie e DPI collegati a un sistema di salvataggio tenuto all\'esterno dal personale di sorveglianza, in continuo collegamento e in grado di sollevare prontamente il lavoratore (comma 2); maschere al posto di autorespiratori solo se natura e concentrazione sono accertate e l\'aerazione è efficace e continua (comma 3); con gas infiammabili o esplosivi bonifica e divieto di fiamme e fonti di innesco (comma 4); nei casi dei commi 2, 3 e 4 "i lavoratori devono essere abbinati nell\'esecuzione dei lavori" (comma 5).')),
  ('Allegato IV, punto 3 (vasche, canalizzazioni, tubazioni, serbatoi, recipienti, silos)', ul([
    '<strong>3.1:</strong> aperture di accesso di dimensioni tali da "consentire l\'agevole recupero di un lavoratore privo di sensi".',
    '<strong>3.2.1:</strong> prima dell\'entrata "chi sovraintende ai lavori deve assicurarsi che nell\'interno non esistano gas o vapori nocivi o una temperatura dannosa" e, se c\'è pericolo, disporre lavaggi, ventilazione o altre misure.',
    '<strong>3.2.2:</strong> far chiudere e bloccare le valvole, intercettare le tubazioni con flange cieche o mezzi equivalenti e applicare avvisi di divieto di manovra.',
    '<strong>3.2.3:</strong> chi lavora all\'interno "deve essere assistito da altro lavoratore, situato all\'esterno presso l\'apertura di accesso".',
    '<strong>3.2.4:</strong> se la presenza di gas o vapori nocivi non si può escludere in modo assoluto o l\'accesso al fondo è disagevole: cintura di sicurezza con corda di adeguata lunghezza e, se necessario, apparecchi per respirare.',
    '<strong>3.3:</strong> se non si esclude la presenza di gas, vapori o polveri infiammabili o esplosivi: niente fiamme libere, corpi incandescenti, attrezzi di materiale ferroso, calzature con chiodi; lampade di sicurezza.',
    '<strong>3.4 e seguenti:</strong> parapetti, scale, tubazioni, silos, serbatoi e recipienti di trasporto (non sviluppati in questa guida).',
    'L\'Allegato IV (' + ALL4 + ', testo in vigore dal 20 agosto 2009) è reso obbligatorio dall\'' + d81(63, 'art. 63, comma 1') + ' e dall\'' + d81(64, 'art. 64, comma 1, lettera a') + ').'])),
  ('Il Manuale illustrato del Ministero del lavoro', p(
    'Titolo: "' + MAN + ' ai sensi dell\'art. 3 comma 3 del DPR 177/2011", realizzato dal "Sottogruppo Ambienti Confinati del Comitato 1 della Commissione Consultiva Permanente". Prende come esempio una cisterna interrata. Introduzione: vuole rappresentare "i contenuti di una procedura di sicurezza" e "non può sostituirsi ad una valutazione e gestione del rischio". È un manuale pratico e non vale come legge.',
    'Punti principali: evitare l\'ingresso quando il lavoro si può fare dall\'esterno; modulo di autorizzazione firmato (allegati 1a, per i lavori in appalto, e 1b); analisi dei pericoli, procedure operative e di emergenza; monitoraggio dell\'aria con strumenti tarati ("prove di abitabilità"); isolamento (chiusura e blocco di valvole, sezionamento elettrico, lockout-tagout); sistema di comunicazione; un lavoratore all\'esterno con gli stessi DPI di chi entra, che non si allontana senza cambio; idoneità sanitaria per la mansione specifica; cartello "ambiente confinato" (non esistono cartelli unificati).',
    'Il Manuale parla di un "catalogo" di soluzioni validate come obiettivo della serie, ma non dice di essere stato validato come buona prassi ai sensi dell\'art. 2, comma 1, lettera v: non è confermato che lo sia. Il Manuale cita per gli strumenti in atmosfera esplosiva il DPR 126/1998, che Normattiva riporta come abrogato dal D.Lgs. 19 maggio 2016, n. 85 (in vigore dal 26 maggio 2016, attuazione della direttiva 2014/34/UE).')),
  ('Chi paga', p(
    'Il D.P.R. non dice chi paga formazione e DPI. Vale la regola generale: le misure di sicurezza "non devono in nessun caso comportare oneri finanziari per i lavoratori" (' + d81(15, 'art. 15, comma 2') + ' D.Lgs. 81/2008, riletto il 5 dicembre 2026). Per gli autonomi e i familiari l\'art. 21, comma 2 dice "con oneri a proprio carico". Il committente non può accorciare l\'informazione per risparmiare: il minimo di un giorno è nel testo.')),
  ('Procedura passo per passo (proposta; cosa è di legge e cosa no)', ol([
    'Il committente scrive che cosa è lo spazio (luogo, precedenti utilizzi, rischi). Base: art. 3, comma 1. La forma non è fissata.',
    'Verifica dell\'impresa: certificato camerale, autocertificazione (art. 26, comma 1, lettera a) e requisiti dell\'art. 2 DPR 177: esperienza, attestati del corso di 12 ore, contratti certificati se non a tempo indeterminato (art. 1, comma 4; nota ministeriale 2013).',
    'DUVRI e cooperazione (art. 26, commi 2 e 3), anche per lavori sotto i cinque uomini-giorno (comma 3-bis). ',
    'Informazione di almeno un giorno, con data e firme (prova che sia stata fatta: nostra raccomandazione).',
    'Nomina del rappresentante del committente (art. 3, comma 2).',
    'Analisi dei pericoli e procedura di lavoro con eventuale soccorso e coordinamento con 118 e Vigili del Fuoco (art. 3, comma 3), isolamento e bonifica (Allegato IV 3.2.1-3.2.2).',
    'Prima di ogni ingresso: prove dell\'aria, strumenti, DPI, comunicazione, assistente esterno, modulo di autorizzazione (Manuale; per la legge: art. 66 e Allegato IV 3.2.1 e 3.2.3).',
    'Durante: l\'assistente esterno non si allontana senza cambio (Manuale), i soccorritori indossano i DPI prima di entrare (Manuale); dopo ogni interruzione si ripetono le verifiche (Manuale).',
    'Chiusura: registro dell\'ingresso e delle eventuali anomalie (nostra raccomandazione).'])),
  ('Esempio pratico', p(
    '<strong>Esempio inventato, nostro e illustrativo.</strong> Una piccola impresa edile di 6 persone deve svuotare e pulire una cisterna interrata di 20 mc di un\'officina. Il titolare dell\'officina (committente) ha la disponibilità giuridica dell\'area. Sul lavoro vanno 3 persone: due che entrano e un assistente fuori. I numeri e la squadra sono inventati per l\'esempio. Ordine delle cose:'),
    ol(['L\'impresa porta il certificato camerale e l\'autocertificazione dei requisiti; dei 3 addetti a questo lavoro, 2 hanno più di tre anni di esperienza in spazi confinati, incluso il preposto: 2 su 3 è il ' + f'{2/3*100:.1f}'.replace('.', ',') + ' per cento, sopra il 30 per cento (per il Ministero e l\'INL il 30 per cento si calcola sul personale impiegato su quello specifico lavoro, non sui 6 dell\'azienda; vedete le domande frequenti); tutti e 3 hanno l\'attestato del corso di 12 ore dell\'Accordo 2025; un addetto assunto a termine ha il contratto certificato.',
      'Committente e impresa fanno il DUVRI: per le attività in ambienti confinati del D.P.R. 177/2011 l\'esonero dei cinque uomini-giorno non vale (art. 26, comma 3-bis).',
      'Il committente dedica una giornata a spiegare ai 3 i precedenti usi (gasolio), le tubazioni da ciecare e il piano di emergenza, e nomina il proprio rappresentante.',
      'Il giorno del lavoro il preposto compila il modulo (per un appalto il Manuale propone l\'allegato 1a): isolamento, prove dell\'aria, almeno due lavoratori idonei autorizzati all\'ingresso, un assistente fuori con gli stessi DPI, comunicazione radio; firmano, secondo il modulo 1a, il committente, il datore di lavoro dell\'impresa, il rappresentante del committente, il preposto e i lavoratori.',
      'Il rappresentante del committente vigila.',
      'Dopo la pausa pranzo si ripetono le prove prima della ripresa e il rappresentante e il preposto firmano di nuovo.']),
    p('Se i presupposti del vostro caso sono diversi, cambia la risposta: l\'esempio non è una consulenza.')),
  ('Cosa controllano ASL e Ispettorato', p(
    'Il D.P.R. è nazionale. La vigilanza è affidata dall\'' + d81(13, 'art. 13, comma 1') + ' del D.Lgs. 81/2008 (riletto il 5 dicembre 2026) all\'azienda sanitaria locale competente per territorio, all\'Ispettorato nazionale del lavoro e, per quanto di specifica competenza, ai Vigili del Fuoco (con regole proprie per Trento e Bolzano). Formazione specifica: l\'art. 2, comma 1, lettera d) prevedeva un accordo in Conferenza Stato-Regioni "entro e non oltre 90 giorni"; l\'accordo è arrivato con l\'Accordo 17 aprile 2025 (Rep. atti n. 59/CSR), Parte II, punto 7, in vigore dal 24 maggio 2025. Certificazione dei contratti: commissioni dell\'art. 76 D.Lgs. 276/2003.',
    'Norme regionali o dell\'ASL locale non sono state lette: dipendono dalla Regione e dall\'ASL.')),
  ('Registri e conservazione', p(
    'La legge non fissa un registro né un tempo di conservazione per il modulo di ingresso. Si consiglia di conservare: prova dell\'informazione (art. 3, comma 1), nomina del rappresentante, DUVRI, procedura, modulo di ingresso, attestati del corso e degli aggiornamenti (l\'aggiornamento parte dalla data di fine corso scritta nell\'attestato), contratti certificati, certificati di taratura degli strumenti, idoneità sanitarie. Conservazione "per tutta la durata del contratto più il tempo di una verifica" è nostra proposta.')),
  ('Sanzioni', p(
    'Per ogni violazione indichiamo l\'importo base scritto nel testo e, accanto, quello applicato oggi. Ogni coppia rivalutata corrisponde a una riga della tabella allegata alla nota INL n. 1201.',
    RIVAL),
    table(['Violazione', 'Base del testo', 'Dal 6 ottobre 2023'], [
      ['Datore di lavoro e dirigente: art. 66 (art. 68, comma 1, lettera a)', 'arresto da tre a sei mesi o ammenda ' + bs(2500, 6400), 'ammenda ' + rv(2500, 6400)],
      ['Datore di lavoro e dirigente: Allegato IV, punto 3, tramite art. 64, comma 1, lettera a (art. 68, comma 1, lettera b; più precetti del punto 3 sono una sola violazione, art. 68, comma 2)', 'arresto da due a quattro mesi o ammenda ' + bs(1000, 4800), 'ammenda ' + rv(1000, 4800)],
      ['Datore di lavoro e dirigente: art. 121 (art. 159, comma 2, lettera a)', 'arresto fino a sei mesi o ammenda ' + bs(2500, 6400), 'ammenda ' + rv(2500, 6400)],
      ['Committente: art. 26, comma 1, lettera a, idoneità tecnico professionale (art. 55, comma 5, lettera b)', 'arresto da due a quattro mesi o ammenda ' + bs(1000, 4800), 'ammenda ' + rv(1000, 4800)],
      ['Committente: art. 26, comma 1, lettera b, informazioni sui rischi (art. 55, comma 5, lettera a)', 'arresto da due a quattro mesi o ammenda ' + bs(750, 4000), 'ammenda ' + rv(750, 4000)]]),
    ul(['<strong>D.P.R. 177/2011.</strong> Gli articoli 1-4 non contengono sanzioni proprie. La conseguenza scritta è la perdita della qualificazione (art. 3, comma 4). Per il committente che non verifica i requisiti dell\'art. 2 del D.P.R. (nel caso esaminato, la certificazione dei contratti) la nota ministeriale del 27 giugno 2013 indica la sanzione dell\'art. 26, comma 1, lettera a, cioè l\'art. 55, comma 5, lettera b (quarta riga). Altre sanzioni specifiche per gli articoli 2 o 3 del D.P.R. non sono state trovate: non diamo altre cifre. Se un ispettore possa contestare all\'impresa, per il corso mancato, anche l\'art. 37 con l\'art. 55, comma 5, lettera c, non è confermato.',
      '<strong>Rivalutazione.</strong> Le rivalutazioni sono applicabili alle violazioni commesse dal 6 ottobre 2023 (nota INL 724, 30 ottobre 2023). La nota 724 ha, per alcune righe, valori leggermente diversi (per 2.500-6.400 stampa 3.561,44-9.117,29); la 1201 dice di integrare la 724: qui si usa la 1201.',
      '<strong>Prescrizione.</strong> Gli articoli 66 e 121 e l\'Allegato IV sono contravvenzioni punite con arresto o ammenda in alternativa: si applica la prescrizione dell\'organo di vigilanza (' + d81(301, 'art. 301') + ' D.Lgs. 81/2008; ' + D758 + '). Se si adempie, si paga in sede amministrativa un quarto del massimo dell\'ammenda (art. 21, comma 2): 2.278,14 euro per gli articoli 66 e 121, 1.708,61 euro per l\'Allegato IV e per l\'art. 26 lettera a, 1.423,84 euro per l\'art. 26 lettera b (colonna "1/4 max" della tabella 1201).']),
    p('Fonti: ' + d81(55, 'art. 55') + '; ' + d81(68, 'art. 68') + '; ' + d81(159, 'art. 159') + '; ' + INL724 + ' e ' + INL1201 + '.')),
  ('Errori frequenti', ul([
    'Pensare che il D.P.R. valga solo per le "fogne": l\'art. 1, comma 2 richiama anche l\'Allegato IV punto 3 (vasche, serbatoi, recipienti, silos, tubazioni).',
    'Pensare che valga solo negli appalti: qualificazione (art. 2, comma 1) e procedura (art. 3, comma 3) valgono anche per chi lavora nel proprio impianto (nota ministeriale 2013).',
    'Un solo lavoratore: l\'Allegato IV, punto 3.2.3 vuole un secondo lavoratore all\'esterno; l\'art. 121, comma 5 vuole i lavoratori "abbinati" nei casi dei commi 2, 3, 4.',
    'Firmare il modulo senza prove dell\'aria: per la legge l\'assenza di pericolo va "accertata" (art. 66).',
    'Informare il giorno stesso a voce: il minimo scritto è "non inferiore ad un giorno" (art. 3, comma 1).',
    'Corso fatto online o in videoconferenza: per questo corso non è consentito (Accordo 2025, Parte IV, punto 3.5).',
    'Contratti a termine o somministrati contati nel 30 per cento senza certificazione (art. 2, comma 1, lettera c).',
    'Calcolare il 30 per cento su tutta l\'azienda invece che sulla squadra di quel lavoro (nota ministeriale 2013).',
    'Saltare il DUVRI perché il lavoro dura meno di cinque uomini-giorno (art. 26, comma 3-bis).',
    'Subappalto non autorizzato dal committente (art. 2, comma 2).'])),
  ('Cosa altro controllare', ul([
    '<strong>Procedure di emergenza:</strong> art. 3, comma 3 richiede coordinamento con 118 e Vigili del Fuoco, quando c\'è una fase di soccorso.',
    '<strong>DPI di terza categoria e addestramento</strong> (' + d81(77, 'D.Lgs. 81/2008 art. 77, comma 5') + ', riletto il 5 dicembre 2026: addestramento indispensabile per i DPI di terza categoria e per quelli dell\'udito)',
    '<strong>Sorveglianza sanitaria:</strong> l\'art. 2, comma 1, lettera a del D.P.R. chiede l\'integrale applicazione delle disposizioni sulla sorveglianza sanitaria, e la lettera b la estende ad autonomi e imprese familiari (nota INL 694/2024); il Manuale parla di idoneità per la mansione specifica. Protocollo e periodicità dipendono dal medico competente e dal DVR.',
    '<strong>Atmosfere esplosive (ATEX):</strong> strumenti e apparecchi conformi alla disciplina di prodotto oggi vigente (D.Lgs. 85/2016, non letto oltre all\'abrogazione del DPR 126/1998).',
    '<strong>DUVRI</strong> (art. 26) e <strong>cantieri:</strong> se il lavoro è in un cantiere temporaneo o mobile, valgono anche il Titolo IV e la patente a crediti (' + d81(27, 'art. 27') + ', salvo le esclusioni dei commi 1 e 15, ad esempio imprese con attestazione SOA dalla classifica III). ',
    '<strong>Una modifica del D.P.R. proposta dall\'INL nel 2024</strong> (nota 1937): ricontrollare Normattiva prima di ogni aggiornamento.',
    '<strong>Norme regionali o dell\'ASL locale.</strong>'])),
  ('Norme collegate', ul([
    '<strong>DVR</strong> (requisito dell\'art. 2, comma 1, lettera a): ' + DVR + '.',
    '<strong>DUVRI e appalti</strong> (art. 26, anche comma 3-bis): ' + GDUV + '.',
    '<strong>Formazione dei lavoratori</strong> (art. 37): ' + GFOR + '.',
    '<strong>DPI</strong> (artt. 74-79; art. 77, comma 5): ' + GDPI + '.',
    '<strong>Sorveglianza sanitaria e medico competente</strong> (art. 41): ' + GSAN + '.',
    '<strong>Cantieri e patente a crediti</strong> (Titolo IV, art. 27): ' + GCAN + '.'])),
  ('Come lo registrate con Quickler', p(
    'Un Check "Ingresso in spazio confinato": la persona sul lavoro risponde alle domande per WhatsApp o Telegram e il Record (una pagina con download PDF e Word e un Link condivisibile) conserva le risposte, i valori delle prove dell\'aria e le foto di strumenti e cartelli. Le domande seguenti sono il modello della lista di controllo; la lista può chiedere anche luogo, committente, ora di entrata e di uscita, nomi di chi entra e anomalie.',
    PRICE),
    ol(['Il lavoro è in un luogo dell\'art. 1, comma 2 DPR 177/2011?',
      'L\'impresa è qualificata (otto requisiti)?',
      'Quanti addetti a questo lavoro hanno tre anni di esperienza e qual è la percentuale sulla squadra?',
      'Il preposto ha l\'esperienza triennale?',
      'Contratti non a tempo indeterminato: certificati?',
      'Tutti quelli che entrano hanno l\'attestato del corso di 12 ore in presenza, con aggiornamento entro cinque anni?',
      'Il committente ha informato per almeno un giorno? Dove è scritto?',
      'Chi è il rappresentante del committente?',
      'C\'è il DUVRI?',
      'Esiste una procedura con la fase di soccorso?',
      'L\'aria è stata controllata prima dell\'ingresso e dopo ogni interruzione?',
      'Chi è fuori e con quali DPI?',
      'Gli strumenti sono tarati?',
      'L\'apertura permette il recupero di un lavoratore privo di sensi?',
      'Valvole bloccate e tubi ciecati, con avviso di divieto di manovra?',
      'Subappalti autorizzati e certificati?'])),
  ('Cosa Quickler non fa', p(
    'Quickler non misura l\'aria, non autorizza l\'ingresso al posto di chi ne ha la responsabilità, non qualifica l\'impresa e non sostituisce la procedura di lavoro. Raccoglie risposte, valori e foto di chi fa il giro e le ordina nel Record. Ciò che non abbiamo potuto confermare: se il Manuale sia stato validato come buona prassi dalla Commissione consultiva (art. 2, comma 1, lettera v); sanzioni specifiche per gli articoli 2 o 3 del D.P.R. oltre all\'art. 55, comma 5, lettera b per il committente; se la modifica del D.P.R. proposta dall\'INL (nota 1937 del 7 marzo 2024) sia stata pubblicata dopo l\'edizione di luglio 2025 del Testo unico INL (il D.P.R. risulta invariato su Normattiva al 5 dicembre 2026); il significato di "un giorno" (art. 3, comma 1) e la finestra temporale dei tre anni di esperienza, per i quali non abbiamo letto chiarimenti ufficiali; il contenuto del D.Lgs. 85/2016.')),
  ('Fonti', ul([
    '<strong>D.P.R. 177/2011:</strong> ' + DPR + ' (articoli 1-4; per ogni articolo, ad esempio ' + dpr(3, 'art. 3') + '); ' + DPRPDF + '.',
    '<strong>D.Lgs. 81/2008</strong> sul testo vigente di Normattiva (ultimo aggiornamento dell\'atto pubblicato il 14/11/2026), artt. 2, 6, 13, 15, 21, 26, 27, 55, 63, 64, 66, 68, 77, 121, 159 e 301: ' + d81(66, 'art. 66') + ', ' + d81(121, 'art. 121') + ', ' + d81(68, 'art. 68') + ', ' + d81(159, 'art. 159') + ', ' + d81(26, 'art. 26') + '.',
    ALL4 + ' (testo in vigore dal 20 agosto 2009).',
    '<strong>Accordo Stato-Regioni 17 aprile 2025:</strong> ' + ACC + ' (numeri di pagina citati: quelli dell\'allegato A, "Pag. N a 138"); atto di approvazione: ' + GU + '.',
    '<strong>Manuale:</strong> ' + MAN + ', sul sito del Ministero del lavoro.',
    '<strong>Note ministeriali e INL sul D.P.R. 177/2011:</strong> appendice del Testo unico INL, ' + TU7 + ' (anche ' + TU1 + ').',
    '<strong>D.Lgs. 276/2003,</strong> Titolo VIII, Capo I (certificazione dei contratti): ' + D276_75 + ' e ' + D276_76 + '.',
    '<strong>D.Lgs. 758/1994:</strong> ' + D758 + '.',
    '<strong>Importi rivalutati:</strong> ' + INL1201 + ' (integra la ' + INL724 + ').'])),
 ],
 faq=[
  ('Il DPR 177/2011 vale per le fosse biologiche e i pozzetti stradali?', 'Vale per gli "ambienti sospetti di inquinamento" degli articoli 66 e 121 (pozzi neri, fogne, camini, fosse, gallerie, pozzi, cunicoli, recipienti, condutture e caldaie dove sia possibile il rilascio di gas deleteri) e per l\'Allegato IV punto 3 (' + dpr(1, 'art. 1') + ', comma 2). Il Manuale cita i pozzetti stradali sotterranei tra le situazioni con rischi aggiuntivi (traffico). Se un pozzetto rientri dipende dal rischio di gas e dalla valutazione dei rischi.'),
  ('Cosa si intende per "spazio confinato"?', 'Il DPR non dà una definizione propria: rinvia agli articoli 66 e 121 e all\'Allegato IV punto 3. Il Manuale dice che per "ambienti confinati" intende anche quelli sospetti di inquinamento.'),
  ('Posso entrare da solo "solo per un minuto"?', 'No per la regola scritta: nei luoghi dell\'Allegato IV punto 3 il lavoratore dentro "deve essere assistito da altro lavoratore, situato all\'esterno" (3.2.3); nei casi dei commi 2, 3 e 4 dell\'' + d81(121, 'art. 121') + ' i lavoratori "devono essere abbinati".'),
  ('Il DPR vale se lavoro nel mio impianto, senza appalto?', 'Sì per la qualificazione e la procedura: il testo lega solo art. 2, comma 2 e art. 3, commi 1 e 2 all\'affidamento a terzi (art. 1, comma 3), e la nota del Ministero del lavoro del 27 giugno 2013 dice che "la restante parte" del DPR si applica anche senza appaltatori.'),
  ('Chi deve informare per un giorno?', 'Il datore di lavoro committente, prima dell\'accesso (' + dpr(3, 'art. 3') + ', comma 1).'),
  ('Un giorno sono 8 ore?', 'Il testo dice "non inferiore ad un giorno" e "in un tempo sufficiente e adeguato". Non abbiamo letto un chiarimento ufficiale sul significato di "giorno".'),
  ('Come si calcola il 30 per cento?', 'Il testo dice "percentuale non inferiore al 30 per cento della forza lavoro" (' + dpr(2, 'art. 2') + ', comma 1, lettera c). Il Ministero del lavoro (nota prot. 11649 del 27 giugno 2013) e l\'INL (nota 694 del 24 gennaio 2024) lo riferiscono al personale impiegato su quello specifico lavoro, indipendentemente dalla forza lavoro complessiva dell\'azienda. Sono note interpretative, non legge.'),
  ('L\'esperienza triennale deve essere recente?', 'Il testo non dice in che periodo. Non abbiamo letto chiarimenti ufficiali sulla finestra temporale dei tre anni.'),
  ('Un lavoratore interinale o a termine conta nel 30 per cento?', 'Sì, se il contratto è stato preventivamente certificato ai sensi del Titolo VIII, Capo I del D.Lgs. 276/2003 (art. 2, comma 1, lettera c). La certificazione si chiede a una commissione dell\'art. 76 di quel decreto. Per l\'INL (nota 1937 del 7 marzo 2024) vanno certificati solo i contratti "atipici", non quelli a tempo indeterminato.'),
  ('Il titolare deve fare la formazione?', 'Sì se entra: la lettera d) include "il datore di lavoro ove impiegato" e la lettera f) "ivi compreso il datore di lavoro"; il corso dell\'Accordo 2025 è per "lavoratori, datori di lavoro e lavoratori autonomi".'),
  ('Esiste un corso ufficiale con ore fissate?', 'Sì: Accordo Stato-Regioni 17 aprile 2025, Parte II, punto 7, almeno 12 ore (4 teoria, 8 pratica), solo in presenza, test e prove pratiche, aggiornamento ogni cinque anni di almeno 4 ore di pratica.'),
  ('Il corso fatto prima del 2025 vale ancora?', 'Se i contenuti sono conformi all\'Accordo, è riconosciuto; l\'aggiornamento parte dalla data di fine corso nell\'attestato (Accordo 2025, pag. 117). Il termine per concludere il nuovo corso era il 24 maggio 2026 ed è scaduto.'),
  ('Il modulo di autorizzazione è obbligatorio?', 'La legge non lo nomina. Il Manuale lo propone (allegati 1a e 1b) e dice che il lavoro "sia autorizzato".'),
  ('Chi firma il modulo del Manuale?', 'Nel modulo 1b (lavori senza appalto): datore di lavoro, preposto e lavoratori; alla ripresa, rappresentante del datore di lavoro, preposto e lavoratori. Nel modulo 1a (lavori in appalto): datore di lavoro committente, datore di lavoro dell\'impresa appaltatrice o lavoratore autonomo, rappresentante del committente, preposto e lavoratori; alla ripresa, rappresentante del committente, preposto e lavoratori. Per il modulo 1a il preposto può coincidere con il rappresentante del committente.'),
  ('Quanti lavoratori devono essere autorizzati?', 'I moduli 1a e 1b dicono "almeno 2 lavoratori idonei alla mansione"; è nel Manuale, non nel DPR.'),
  ('Servono strumenti per misurare l\'ossigeno?', 'L\'art. 66 chiede di accertare l\'assenza di pericolo; il Manuale parla di "prove di abitabilità" con strumenti tarati (più gas, ossigeno, esplosività, microclima). La legge non elenca gli strumenti.'),
  ('Posso usare una maschera filtrante invece dell\'autorespiratore?', 'Art. 121, comma 3: solo se natura e concentrazione dei gas sono accertate, la maschera dà garanzia di sicurezza e l\'aerazione è efficace e continua.'),
  ('Chi può soccorrere?', 'Per il Manuale i soccorritori devono indossare i DPI prima di entrare e l\'operatore esterno deve essere addestrato al recupero. Nei casi dell\'art. 121, comma 2 la legge prescrive DPI collegati a un sistema di salvataggio tenuto all\'esterno da chi sorveglia.'),
  ('È vietata la fiamma libera?', 'Con gas infiammabili o esplosivi sì (art. 121, comma 4 e Allegato IV 3.3).'),
  ('Cosa succede se non rispetto il DPR?', 'Si perde la qualificazione (art. 3, comma 4). Per i reati degli articoli 66 e 121 e dell\'Allegato IV, e per il committente che non verifica, vedete il capitolo sulle sanzioni.'),
  ('Il committente risponde dell\'appaltatore?', 'L\'' + d81(26, 'art. 26') + ' impone al committente verifica di idoneità e informazioni (sanzionate dall\'' + d81(55, 'art. 55') + ', comma 5); il DPR aggiunge informazione di almeno un giorno e rappresentante. Per la nota ministeriale del 2013 la verifica comprende i requisiti dell\'art. 2 del DPR.'),
  ('Serve il DUVRI?', 'Sì quando c\'è appalto con rischi da interferenza (art. 26, comma 3), anche se il lavoro dura meno di cinque uomini-giorno: il comma 3-bis esclude espressamente dall\'esonero le attività in ambienti confinati del DPR 177/2011. '),
  ('Posso subappaltare?', 'Solo con autorizzazione espressa del committente e certificazione ai sensi del D.Lgs. 276/2003 (art. 2, comma 2).'),
  ('Il Manuale vale come legge?', 'No: dice di non sostituire la valutazione del rischio; è un manuale pratico.'),
  ('C\'è un cartello obbligatorio?', 'Il Manuale dice che non esistono cartelli di tipo unificato e ne propone uno.'),
  ('Chi controlla?', 'ASL, Ispettorato nazionale del lavoro e, per quanto di competenza, Vigili del Fuoco (' + d81(13, 'art. 13') + ', comma 1).'),
  ('Dove sono le regole regionali?', 'Non lette: dipende dalla Regione e dall\'ASL.'),
 ])

# problem/solve (17 Dec 2026): Philip 11:52 and 12:10, every guide explains how Quickler solves the issue.
GUIDE['problem'] = {"eyebrow": "Il problema", "heading": "Informazione, rappresentante del committente e procedura prima di ogni ingresso", "html": "<p>Il committente deve informare chi entra sui rischi del luogo, per un tempo non inferiore a un giorno, e nominare un proprio rappresentante che vigila (art. 3, commi 1 e 2). Durante tutte le fasi deve essere attuata una procedura di lavoro specifica, comprensiva della eventuale fase di soccorso (art. 3, comma 3). Il testo di legge non dice come si chiama il documento di ingresso né chi lo firma.</p>"}
GUIDE['solve'] = {"eyebrow": "Come lo risolve Quickler", "heading": "Un Check per ogni ingresso in spazio confinato", "html": "<ol><li><strong>Preparate il Check una volta sola.</strong> Costruitelo dalla vostra lista «Ingresso in spazio confinato». Domande: luogo e committente, rappresentante del committente, procedura con la fase di soccorso, prove dell'aria con i valori, ora di entrata e di uscita, nomi di chi entra, anomalie (Sì o No).</li><li><strong>Inviatelo alla persona giusta.</strong> Inviatelo ora a chi dirige il lavoro prima di ogni ingresso. Non serve ripeterlo: va usato a ogni ingresso. Chi non ha risposto viene sollecitato su WhatsApp, e i vostri responsabili ricevono un'e-mail quando parte il sollecito.</li><li><strong>La persona sul posto risponde su WhatsApp o Telegram.</strong> Risponde con messaggi vocali, testo o foto degli strumenti e dei cartelli, e dice a voce i valori. Dopo ogni messaggio Quickler mostra ciò che non ha ancora detto. Nulla viene archiviato finché non dice «Fatto».</li><li><strong>Il Registro conserva le risposte.</strong> Il Registro conserva le risposte, i valori delle prove dell'aria e le foto, con chi li ha dati e quando. Un «No» su uno di questi punti può andare nell'Elenco da fare secondo la regola che stabilite voi.</li><li><strong>Consegnatelo.</strong> Condividete il Link, che si apre senza accesso, oppure scaricate il Registro in PDF o Word da tenere con la procedura e il modulo di ingresso.</li></ol><p>Ciò che fa risparmiare è la stesura. Un cliente ha misurato la propria dopo una visita in cantiere: da 1 a 2 ore alla scrivania a 12-22 minuti per controllare e inviare. Quickler registra ciò che il vostro team gli dice. Non misura l'aria, non autorizza l'ingresso al posto di chi ne ha la responsabilità, non qualifica l'impresa e non sostituisce la procedura di lavoro.</p>"}
