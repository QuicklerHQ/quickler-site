# Italian law guide: gestione delle emergenze e addetti antincendio (D.M. 2 settembre 2021), 5 Dec 2026.
# Reviewed note: areas/website/country-notes/it-gestione-emergenze-antincendio-dm-2-settembre-2021.md, review log it-l2-review-emergenze.md.
# Sources (fetched 5 Dec 2026): D.M. 2/9/2021 artt. 1 to 8 and allegati I to V on the Gazzetta Ufficiale (G.U. n. 237 del 4-10-2021,
# 21A05748; allegati III and V from the issue PDF); Normattiva "vigente al 05/12/2026" (all articles version 1, never amended);
# D.Lgs. 81/2008 artt. 4, 13, 18, 29, 31, 34, 36, 37, 43, 44, 45, 46, 55, 56, 59, 62, 301, 306 and Allegato II (Normattiva, 14/11/2026);
# D.L. 512/1996 art. 3; D.Lgs. 758/1994 art. 21; D.M. 1/9/2021 and D.M. 3/9/2021 (G.U. and VVF testo coordinato, settembre 2026);
# D.M. 22/9/2026 (G.U. n. 222, read by the gate); VVF nota n. 12301 (2022).
from country_guides_it_common import base, d81, nrm, gl, il, DVR, PRICE, RIVAL, RIVAL_SHORT, riv, eur, table, ul, ol, p, a

DMURL = 'https://www.gazzettaufficiale.it/eli/id/2021/10/04/21A05748/sg'
def dm(ref): return a(DMURL, ref + ' D.M. 2/9/2021')
DM = a(DMURL, 'D.M. 2 settembre 2021')
GUPDF = a('https://www.gazzettaufficiale.it/eli/gu/2021/10/04/237/sg/pdf', 'G.U. n. 237 del 4 ottobre 2021 (allegati, PDF)')
NMDM = a('https://www.normattiva.it/atto/caricaDettaglioAtto?atto.dataPubblicazioneGazzetta=2021-10-04&atto.codiceRedazionale=21A05748', 'testo vigente su Normattiva')
DM1 = a('https://www.gazzettaufficiale.it/eli/gu/2021/09/25/230/sg/pdf', 'D.M. 1 settembre 2021')
DM3 = a('https://www.gazzettaufficiale.it/eli/gu/2021/10/29/259/sg/pdf', 'D.M. 3 settembre 2021')
DM2026 = a('https://www.gazzettaufficiale.it/eli/id/2026/09/24/26A05078/sg', 'D.M. 22 settembre 2026')
COORD = a('https://www.vigilfuoco.it/sites/default/files/2026-10/COORD_DDMM_01-02-03_09_2021.pdf', 'testo coordinato dei Vigili del fuoco (settembre 2026)')
N12301 = a('https://www.vigilfuoco.it/sites/default/files/rules-docs/2022_09_07_Nota_12301_Indicazioni_procedurali_per_la_formazione.pdf', 'nota VVF n. 12301 del 2022')
DL512 = nrm('stato:decreto.legge:1996-10-01;512~art3', 'art. 3 D.L. 512/1996')
D758 = nrm('stato:decreto.legislativo:1994-12-19;758~art21', 'art. 21 D.Lgs. 758/1994')
ALL2 = nrm('stato:decreto.legislativo:2008-04-09;81', 'Allegato II D.Lgs. 81/2008')
GMAN = gl('antincendio-controllo-manutenzione-dm-1-settembre-2021', 'la nostra guida a controllo e manutenzione antincendio')
GPS = gl('primo-soccorso-aziendale-dm-388', 'la nostra guida al primo soccorso aziendale')
GFOR = gl('formazione-sicurezza-lavoratori-art-37', 'la nostra guida alla formazione dei lavoratori')
GDUV = gl('duvri-appalti-art-26', 'la nostra guida a DUVRI e appalti')
GCAN = gl('cantiere-notifica-preliminare-psc-pos', 'la nostra guida ai cantieri')

def f(label): return 'Fonti: ' + label + '.'
def rv(lo, hi): return f'oggi da {eur(riv(lo))} a {eur(riv(hi))} euro'
def q4(hi): return eur(riv(hi) / 4)

GUIDE = base('gestione-emergenze-antincendio-dm-2-settembre-2021',
 title='Piano di emergenza e addetti antincendio: D.M. 2/9/2021 | Quickler',
 desc="Quando serve il piano di emergenza, quanti addetti antincendio designare, corsi da 4, 8 o 16 ore, aggiornamento ogni cinque anni, attestato dei Vigili del fuoco, esercitazioni annuali e sanzioni: il D.M. 2 settembre 2021 e gli articoli 43 a 46 del D.Lgs. 81/2008 spiegati articolo per articolo.",
 h1="Gestione delle emergenze e addetti antincendio: cosa chiede il D.M. 2 settembre 2021.",
 lede="Dal 4 ottobre 2022 la gestione delle emergenze nei luoghi di lavoro segue il D.M. 2 settembre 2021, che ha preso il posto delle parti corrispondenti del vecchio D.M. 10 marzo 1998. Il decreto vi dice quando dovete scrivere un piano di emergenza, come designare e formare gli addetti antincendio, quando serve l'attestato dei Vigili del fuoco, come informare tutti i lavoratori e ogni quanto fare le esercitazioni. Questa guida riporta, con l'articolo accanto a ogni affermazione, cosa dicono il decreto, i suoi cinque allegati e gli articoli 18, 34, 36, 37 e 43 a 46 del D.Lgs. 81/2008. Dove un testo ufficiale non risponde, lo diciamo. È una guida pratica, non una consulenza legale.",
 take=["Verificate se vi serve il piano di emergenza: almeno dieci lavoratori, oppure un luogo aperto al pubblico con più di cinquanta persone presenti insieme, oppure un'attività dell'allegato I del D.P.R. 151/2011. Senza piano, scrivete comunque le misure per l'incendio nel DVR.",
  "Designate per iscritto gli addetti antincendio, in numero congruo rispetto a turni e assenze, e riportate i loro nomi nel piano.",
  "Stabilite il livello della vostra attività (1, 2 o 3) e iscrivete gli addetti al corso giusto: 4, 8 o 16 ore. Segnate in agenda l'aggiornamento entro cinque anni (2, 5 o 8 ore).",
  "Controllate l'allegato IV: se la vostra attività è elencata, gli addetti devono superare l'esame dei Vigili del fuoco per l'attestato di idoneità tecnica.",
  "Dove c'è il piano, fate almeno un'esercitazione l'anno, senza chiamare davvero i Vigili del fuoco, e documentatela.",
  "Il giro di controllo su vie d'esodo, allarmi ed estintori potete farlo con Quickler su WhatsApp o Telegram."],
 panels=[
  ("Cosa chiede il decreto", p(
    "Il " + DM + " stabilisce \"i criteri per la gestione in esercizio ed in emergenza della sicurezza antincendio\" e attua l'art. 46, comma 3, lettera a) punto 4 e lettera b) del D.Lgs. 81/2008 (" + dm('art. 1, comma 1,') + "). È stato pubblicato nella Gazzetta Ufficiale n. 237 del 4 ottobre 2021 ed è entrato in vigore \"un anno dopo la sua pubblicazione\" (" + dm('art. 8') + "), cioè il 4 ottobre 2022, data confermata dalla " + N12301 + ".",
    "Si applica alle attività svolte nei luoghi di lavoro come definiti dall'" + d81(62, 'art. 62 del D.Lgs. 81/2008') + " (" + dm('art. 1, comma 2,') + "). Nei cantieri temporanei o mobili e negli stabilimenti a rischio di incidente rilevante (D.Lgs. 105/2015) valgono solo gli articoli 4, 5 e 6, cioè designazione, formazione degli addetti e requisiti dei docenti (" + dm('art. 1, comma 3,') + ")."),
    ol(["<strong>Misure di gestione:</strong> il datore di lavoro le adotta \"in funzione dei fattori di rischio incendio\" della propria attività, secondo gli allegati I e II (art. 2, comma 1).",
      "<strong>Piano di emergenza:</strong> obbligatorio in tre casi; negli altri le misure vanno nel DVR (art. 2, commi 2 a 4; allegato II).",
      "<strong>Informazione e formazione di tutti i lavoratori:</strong> secondo l'allegato I (art. 3).",
      "<strong>Addetti al servizio antincendio:</strong> designati dopo la valutazione del rischio di incendio (art. 4), formati con i corsi dell'allegato III e aggiornati almeno ogni cinque anni (art. 5).",
      "<strong>Attestato di idoneità tecnica:</strong> obbligatorio per le attività dell'allegato IV (art. 5, comma 2).",
      "<strong>Docenti:</strong> requisiti dell'art. 6 e corsi dell'allegato V."]),
    p("Il decreto non è mai stato modificato: sul " + NMDM + ", aggiornato al 5 dicembre 2026, tutti gli otto articoli e i cinque allegati sono nella versione originaria. Non contiene sanzioni proprie: le conseguenze stanno nel D.Lgs. 81/2008 (capitolo Sanzioni).",
      f(dm('artt. 1 a 8') + '; ' + GUPDF + '; ' + NMDM + '; ' + N12301 + '; ' + d81(62)))),
  ("Chi è obbligato", ul([
    "<strong>Il datore di lavoro.</strong> Adotta le misure di gestione (" + dm('art. 2, comma 1,') + "), predispone il piano (art. 2, comma 2), informa e forma i lavoratori (art. 3), designa gli addetti (art. 4) e ne assicura la formazione (art. 5, comma 1).",
    "<strong>I dirigenti.</strong> La designazione preventiva degli addetti è un obbligo del datore di lavoro \"e dei dirigenti\" (" + d81(18, 'art. 18, comma 1, lettera b') + "). Anche le sanzioni dell'art. 55, comma 5, riguardano datore di lavoro e dirigente.",
    "<strong>I lavoratori designati.</strong> \"Non possono, se non per giustificato motivo, rifiutare la designazione\"; devono essere formati, in numero sufficiente e con attrezzature adeguate (" + d81(43, 'art. 43, comma 3') + ").",
    "<strong>Tutti i lavoratori.</strong> Partecipano alle esercitazioni dove c'è il piano (allegato I, punto 1.3, comma 3).",
    "<strong>Più datori di lavoro nello stesso edificio.</strong> Ognuno risponde per il proprio luogo di lavoro, ma i piani di emergenza \"devono essere coordinati\" (allegato II, punto 2.2, comma 4) e per le esercitazioni serve \"la collaborazione e il coordinamento\" (allegato I, punto 1.3, comma 8).",
    "<strong>Chi tiene i corsi.</strong> I Vigili del fuoco oppure soggetti pubblici o privati \"tenuti ad avvalersi di docenti in possesso dei requisiti di cui all'art. 6\" (" + dm('art. 5, comma 6,') + "); anche il datore di lavoro o suoi lavoratori, se hanno quei requisiti (comma 7)."]),
    p(f(dm('artt. 2 a 6') + '; ' + d81(18) + '; ' + d81(43)))),
  ("Quando serve il piano di emergenza", p(
    "Il datore di lavoro \"predispone un piano di emergenza\" in tre casi (" + dm('art. 2, comma 2,') + "):"),
    ol(["luoghi di lavoro \"ove sono occupati almeno dieci lavoratori\";",
      "luoghi di lavoro aperti al pubblico \"caratterizzati dalla presenza contemporanea di più di cinquanta persone, indipendentemente dal numero dei lavoratori\";",
      "luoghi di lavoro che rientrano nell'allegato I del D.P.R. 151/2011, cioè le attività soggette ai controlli di prevenzione incendi."]),
    p("Basta uno dei tre. Nel piano vanno anche i nomi degli addetti, o quello del datore di lavoro quando svolge lui i compiti nei casi dell'art. 34 del D.Lgs. 81/2008 (" + dm('art. 2, comma 3,') + ").",
      "<strong>Se non rientrate in nessun caso</strong>, non siete obbligati a scrivere il piano, \"ferma restando la necessità di adottare misure organizzative e gestionali da attuare in caso di incendio\": queste misure le riportate nel DVR o nel documento redatto con le procedure standardizzate dell'art. 29, comma 5 (" + dm('art. 2, comma 4,') + "). Per il documento nel suo insieme vedete " + DVR + ".",
      "<strong>Misure semplificate.</strong> Negli esercizi aperti al pubblico con meno di 10 lavoratori e più di 50 persone presenti insieme, esclusi quelli inseriti in attività soggette ai controlli di prevenzione incendi e in \"edifici complessi caratterizzati da presenza di affollamento\", il piano può essere fatto con la planimetria e con \"indicazioni schematiche contenenti tutti gli elementi\" dei punti 2.2, numeri 1 e 2 (allegato II, punto 4). Cambia la forma, non i contenuti. Cosa sia un edificio complesso il testo non lo definisce.",
      "<strong>Chi conta nei dieci?</strong> Il decreto non rinvia alle regole di computo dell'" + d81(4, 'art. 4 del D.Lgs. 81/2008') + ", che escludono tra gli altri tirocinanti, volontari e lavoratori in prova, ma che parlano dei numeri da cui \"il presente decreto legislativo\" fa discendere obblighi. Se valgano per la soglia del D.M. i testi non lo dicono: nel dubbio contate tutti i lavoratori occupati nel luogo di lavoro.",
      f(dm('art. 2') + '; ' + GUPDF + ' (allegato II, punto 4); ' + d81(4) + '; ' + d81(29)))),
  ("Cosa deve contenere il piano", p(
    "Dove il piano è obbligatorio, il datore di lavoro \"predispone e tiene aggiornato\" un piano che contiene almeno (allegato II, punto 2.1, comma 1):"),
    ol(["le azioni che i lavoratori devono mettere in atto in caso di incendio;",
      "le procedure per l'evacuazione, attuate dai lavoratori e dalle altre persone presenti;",
      "le disposizioni per chiedere l'intervento dei vigili del fuoco e per dare loro le informazioni al loro arrivo;",
      "le misure specifiche per assistere le persone con esigenze speciali."]),
    p("<strong>Fattori da riportare</strong> (punto 2.2, comma 1): caratteristiche dei luoghi e vie di esodo; modo di rivelare e diffondere l'allarme; numero e ubicazione delle persone presenti; lavoratori esposti a rischi particolari; numero di addetti all'attuazione e al controllo del piano e all'assistenza per l'evacuazione (emergenze, evacuazione, lotta antincendio, primo soccorso); livello di informazione e formazione dei lavoratori.",
      "<strong>Istruzioni scritte</strong> (punto 2.2, comma 2): compiti del personale con mansioni specifiche (per esempio telefonisti, custodi, capi reparto, manutentori, sorveglianza); compiti di chi ha particolari responsabilità in caso di incendio; come si informa tutto il personale; misure per i lavoratori esposti a rischi particolari; misure per le aree ad elevato rischio di incendio; chiamata dei vigili del fuoco, informazioni al loro arrivo e assistenza durante l'intervento.",
      "<strong>Planimetrie</strong> (punto 2.2, comma 3), una o più, con almeno: destinazione delle aree, vie di esodo e compartimentazioni; sistemi di sicurezza, attrezzature e impianti di estinzione; allarmi e centrale di controllo; interruttore generale elettrico e valvole di acqua, gas e altri fluidi combustibili; locali a rischio specifico; presidi di primo soccorso; \"i soli ascensori utilizzabili in caso di incendio\".",
      "<strong>Ascensori.</strong> \"Gli ascensori non devono essere utilizzati per l'esodo, salvo che siano stati appositamente realizzati per tale scopo\" (punto 2.2, comma 6). Dove lo richiedono regole tecniche o la valutazione dei rischi, si può predisporre un centro di gestione delle emergenze (comma 5).",
      "<strong>Persone con esigenze speciali.</strong> Il datore di lavoro ne individua le necessità e ne tiene conto nelle procedure di evacuazione, considerando anche visitatori come anziani, donne in gravidanza, persone con disabilità temporanee e bambini; per chi ha ridotte capacità sensoriali o motorie servono modalità di allarme adeguate, per esempio luci, scritte luminose, dispositivi a vibrazione, messaggi da altoparlanti (allegato II, punto 3). La nota cita come utile riferimento la norma UNI EN 17210.",
      "<strong>Aggiornamento.</strong> Il piano va aggiornato \"in occasione di ogni modifica che possa alterare le misure di prevenzione e protezione\", informando i lavoratori e coinvolgendo gli addetti (punto 2.1, comma 3). Un intervallo fisso non c'è.",
      "Il decreto non impone un modello di piano.",
      f(GUPDF + ' (allegato II)'))),
  ("Gli addetti antincendio: designazione e numero", p(
    "\"All'esito della valutazione dei rischi d'incendio e sulla base delle misure di gestione [...], ivi incluso il piano di emergenza, laddove previsto\", il datore di lavoro designa gli \"addetti al servizio antincendio\" ai sensi dell'art. 18, comma 1, lettera b) del D.Lgs. 81/2008, \"o se stesso nei casi previsti dall'art. 34\" (" + dm('art. 4, comma 1,') + "). I designati frequentano i corsi dell'art. 5 (art. 4, comma 2).",
    "L'obbligo vale per ogni datore di lavoro, anche senza piano di emergenza: il decreto non dà una soglia di lavoratori sotto la quale gli addetti non servono. La designazione è \"preventiva\" (" + d81(43, 'art. 43, comma 1, lettera b') + ") e tiene conto \"delle dimensioni dell'azienda e dei rischi specifici\" secondo i criteri dei decreti dell'art. 46, cioè questo (" + d81(43, 'art. 43, comma 2') + ").",
    "<strong>Quanti addetti?</strong> Il decreto non dà un numero né una proporzione. Chiede un \"adeguato numero di addetti\" e un personale \"congruo, in relazione alle turnazioni e alle assenze ordinariamente prevedibili\" (allegato II, punto 2.1, comma 2); l'art. 43, comma 3, dice \"in numero sufficiente\". In pratica: in ogni turno e in ogni sede deve esserci almeno un addetto formato presente, anche quando qualcuno è in ferie o malattia.",
    "<strong>Forma.</strong> Il decreto non dice che la designazione debba essere scritta; scriverla, con la firma del lavoratore, serve a provarne la data. Il lavoratore può rifiutare solo \"per giustificato motivo\" (art. 43, comma 3).",
    "<strong>Personale della Difesa.</strong> Può assolvere formazione e idoneità tecnica presso gli istituti e le scuole della propria amministrazione (" + dm('art. 5, comma 4,') + "; art. 43, comma 3).",
    f(dm('artt. 4 e 5') + '; ' + d81(43) + '; ' + d81(18)))),
  ("Livelli di rischio e corsi per gli addetti", p(
    "Tutti i lavoratori con incarichi di prevenzione incendi, lotta antincendio o gestione delle emergenze ricevono una formazione specifica e fanno aggiornamenti specifici (allegato III, punto 3.1). Il datore di lavoro assicura questa formazione \"conformemente\" all'art. 37, comma 9, del D.Lgs. 81/2008 (" + dm('art. 5, comma 1,') + "), con aggiornamenti \"con cadenza almeno quinquennale\" (art. 5, comma 5). I contenuti dipendono dal livello di rischio \"così come individuato dal datore di lavoro\" (punto 3.2.1, comma 1):"),
    table(['Livello', 'Corso', 'Aggiornamento'], [
      ['3', '3-FOR, 16 ore', '3-AGG, 8 ore'],
      ['2', '2-FOR, 8 ore', '2-AGG, 5 ore'],
      ['1', '1-FOR, 4 ore', '1-AGG, 2 ore']]),
    p("Le durate dei corsi iniziali e degli aggiornamenti di livello 2 e 3 comprendono la verifica di apprendimento; l'1-AGG \"può essere costituito da sole esercitazioni pratiche\" (allegato III, punti 3.2.5 e 3.2.6).",
      "<strong>Livello 3</strong> (punto 3.2.2): \"almeno\" stabilimenti di soglia inferiore e superiore (D.Lgs. 105/2015); fabbriche e depositi di esplosivi; centrali termoelettriche; impianti di estrazione di oli minerali e gas combustibili; impianti e laboratori nucleari; depositi al chiuso di materiali combustibili oltre 20.000 m²; attività commerciali ed espositive con superficie aperta al pubblico oltre 10.000 m²; aerostazioni, stazioni ferroviarie e marittime con superficie coperta accessibile al pubblico oltre 5.000 m², metropolitane in tutto o in parte sotterranee; interporti oltre 20.000 m²; alberghi con oltre 200 posti letto; strutture sanitarie con ricovero ospedaliero o residenziale a ciclo continuativo o diurno e case di riposo per anziani; scuole con oltre 1.000 persone presenti; uffici con oltre 1.000 persone presenti; cantieri in sotterraneo per gallerie, caverne, pozzi e opere simili oltre 50 metri; cantieri con esplosivi; impianti di stoccaggio e trattamento dei rifiuti, esclusi i rifiuti inerti.",
      "<strong>Livello 2</strong> (punto 3.2.3): \"almeno\" i luoghi di lavoro dell'allegato I del D.P.R. 151/2011 non di livello 3, e i cantieri dove si detengono e impiegano sostanze infiammabili e si usano fiamme libere, esclusi quelli interamente all'aperto.",
      "<strong>Livello 1</strong> (punto 3.2.4): le attività non comprese nei casi precedenti \"e dove, in generale, le sostanze presenti e le condizioni di esercizio offrono scarsa possibilità di sviluppo di focolai e ove non sussistono probabilità di propagazione delle fiamme\".",
      "Gli elenchi dei livelli 2 e 3 cominciano con \"almeno\": non sono chiusi, e un'attività non elencata può richiedere il livello superiore se la vostra valutazione lo indica. Come condurre quella valutazione l'allegato non lo dice; scrivete nel DVR perché avete scelto quel livello. Attenzione: \"livello 1, 2, 3\" è la classificazione ai fini dei corsi, non il \"basso rischio di incendio\" del D.M. 3 settembre 2021, che ha criteri propri.",
      f(dm('art. 5') + '; ' + GUPDF + ' (allegato III, punti 3.1 e 3.2); ' + d81(37)))),
  ("Cosa si impara nei corsi, a distanza o in aula, e chi insegna", ul([
    "<strong>1-FOR, 4 ore:</strong> l'incendio e la prevenzione, 1 ora; protezione antincendio e procedure in caso di incendio, 1 ora; esercitazioni pratiche, 2 ore (estintori portatili, presa visione del registro antincendio ed esercitazione sulla sorveglianza) (allegato III, punto 3.2.5).",
    "<strong>2-FOR, 8 ore:</strong> l'incendio e la prevenzione incendi, 2 ore; strategia antincendio prima parte (reazione e resistenza al fuoco, compartimentazione, esodo, controllo dell'incendio, rivelazione e allarme, fumi e calore, operatività antincendio, impianti), 2 ore; seconda parte (gestione in esercizio e in emergenza, controlli, manutenzione, pianificazione di emergenza), 1 ora; esercitazioni pratiche, 3 ore, anche con dispositivi di protezione individuale, naspi e idranti.",
    "<strong>3-FOR, 16 ore:</strong> quattro moduli da 4 ore: l'incendio e la prevenzione; strategia antincendio con aree a rischio specifico e protezione contro le esplosioni; seconda parte con il piano di emergenza (procedure di emergenza, allarme, evacuazione); esercitazioni pratiche, anche con maschere, autoprotettore e tute.",
    "<strong>Aggiornamenti:</strong> 2-AGG con 2 ore di teoria e 3 di pratica; 3-AGG con 5 ore di teoria e 3 di pratica; la teoria seleziona argomenti del corso iniziale (punto 3.2.6).",
    "<strong>A distanza:</strong> solo la parte teorica, anche \"in modalità FAD (formazione a distanza) di tipo sincrono\" (punto 3.2.1, comma 2). La pratica si fa in presenza. Per i corsi tenuti dai Vigili del fuoco la " + N12301 + " aggiunge un tutor che garantisce identità e presenza costante, durata \"tassativa\", nessuna assenza ammessa, e l'obbligo di frequentare l'intero corso superiore per passare di livello; per gli enti privati la nota non si pronuncia.",
    "<strong>Integrazioni:</strong> i contenuti possono essere integrati per specifiche situazioni di rischio (punto 3.2.1, comma 3). Il decreto non fissa un numero massimo di partecipanti per corso.",
    "<strong>Docenti per teoria e pratica:</strong> almeno il diploma di scuola secondaria di secondo grado più uno di questi: almeno novanta ore documentate di docenza antincendio alla data di entrata in vigore; corso VVF di tipo A; iscrizione negli elenchi del Ministero dell'interno più il modulo 10 di esercitazioni pratiche; almeno dieci anni nei ruoli operativi indicati del Corpo, cessati dal servizio (" + dm('art. 6, comma 2,') + "). Requisiti propri valgono per i docenti della sola teoria (comma 3) e della sola pratica (comma 5); sono qualificati anche i formatori con almeno cinque anni e quattrocento ore l'anno di docenza teorica alla data di entrata in vigore (comma 4).",
    "<strong>Corsi per docenti</strong> (allegato V): tipo A almeno 60 ore di cui 16 pratiche; tipo B, sola teoria, 48 ore; tipo C, sola pratica, almeno 28 ore; esclusi dall'esame con oltre il 10% di assenze. I docenti si aggiornano almeno ogni cinque anni (art. 6, comma 6): almeno 16, 12 o 8 ore secondo l'abilitazione (punto 5.5).",
    "<strong>Prova dei requisiti:</strong> i docenti esibiscono, su richiesta dell'organo di vigilanza, la documentazione o una dichiarazione sostitutiva (" + dm('art. 6, comma 7,') + "). Chiedetela all'ente a cui vi rivolgete."]),
    p(f(dm('art. 6') + '; ' + GUPDF + ' (allegati III e V); ' + N12301))),
  ("L'attestato di idoneità tecnica dei Vigili del fuoco", p(
    "Per le attività dell'allegato IV gli addetti \"conseguono l'attestato di idoneità tecnica\" dell'" + DL512 + " (" + dm('art. 5, comma 2,') + "). I comandi provinciali dei vigili del fuoco lo rilasciano \"previo superamento di prova tecnica\" ai lavoratori designati che hanno seguito i corsi, tenuti dai Vigili del fuoco o da enti pubblici e privati (" + DL512 + ", comma 3). Per le altre attività l'attestato è facoltativo: il datore di lavoro lo chiede se ritiene necessario comprovare l'idoneità (art. 5, comma 3).",
    "L'elenco dell'allegato IV, punto 4.1: stabilimenti di soglia inferiore e superiore; fabbriche e depositi di esplosivi; centrali termoelettriche; impianti di estrazione di oli minerali e gas combustibili; impianti e laboratori nucleari; depositi al chiuso di materiali combustibili oltre 10.000 m²; attività commerciali o espositive con superficie aperta al pubblico oltre 5.000 m²; aerostazioni, stazioni ferroviarie e marittime oltre 5.000 m² e metropolitane sotterranee; interporti oltre 20.000 m²; alberghi oltre 100 posti letto, campeggi e villaggi turistici oltre 400 persone; strutture sanitarie con ricovero e case di riposo per anziani; scuole con oltre 300 persone presenti; uffici con oltre 500 persone presenti; locali di spettacolo e trattenimento oltre 100 posti; edifici tutelati aperti al pubblico con biblioteche, archivi, musei, gallerie, esposizioni e mostre oltre 1.000 m²; cantieri in sotterraneo oltre 50 metri; cantieri con esplosivi; impianti di stoccaggio e trattamento dei rifiuti.",
    "Alcune soglie sono più basse di quelle del livello 3, quindi un'attività di livello 2 per i corsi può aver bisogno dell'attestato:"),
    table(['Attività', 'Attestato oltre', 'Livello 3 oltre'], [
      ['Depositi al chiuso', '10.000 m²', '20.000 m²'],
      ['Commercio, esposizioni', '5.000 m²', '10.000 m²'],
      ['Alberghi', '100 posti letto', '200 posti letto'],
      ['Scuole', '300 persone', '1.000 persone'],
      ['Uffici', '500 persone', '1.000 persone']]),
    p("Locali di spettacolo, campeggi ed edifici tutelati aperti al pubblico sono nell'allegato IV ma non nel livello 3. Sulla lettera r), la nota della Direzione centrale VVF n. 18291 del 6 dicembre 2023, riportata nel " + COORD + ", dice che il richiamo al D.Lgs. 36/2003 è un refuso \"e va quindi espunto\".",
      "<strong>L'esame.</strong> Il decreto non lo descrive. Secondo la " + N12301 + " la prova scritta si svolge con \"15 domande a risposta multipla\"; le domande di accertamento per addetti formati da enti esterni vanno corredate dei nomi dei formatori e delle loro autocertificazioni sui requisiti dell'art. 6; le richieste possono arrivare ai Comandi da aziende, enti o singoli. Le tariffe dei Vigili del fuoco sono in un decreto del 2012 che non abbiamo letto: chiedetele al Comando.",
      f(dm('art. 5') + '; ' + GUPDF + ' (allegato IV); ' + DL512 + '; ' + N12301 + '; ' + COORD))),
  ("Informazione dei lavoratori ed esercitazioni", p(
    "Tutti i lavoratori, non solo gli addetti, ricevono \"un'adeguata informazione e formazione sui principi di base della prevenzione incendi e sulle azioni da attuare in presenza di un incendio\" (allegato I, punto 1.1; " + dm('art. 3') + "). Gli argomenti (punto 1.2, comma 1): rischi di incendio e di esplosione dell'attività e delle mansioni; misure di prevenzione e protezione adottate, compresi i comportamenti negli scenari di emergenza (ascensori, porte e loro apertura); vie d'esodo; procedure in caso di incendio, dall'allarme al punto di raccolta, e chiamata dei vigili del fuoco; nomi degli addetti antincendio, emergenze e primo soccorso; nome del responsabile del servizio di prevenzione e protezione."),
    ul(["<strong>Quando:</strong> all'atto dell'assunzione, e di nuovo quando cambia la situazione del luogo di lavoro in modo da variare la valutazione (punto 1.2, comma 2).",
      "<strong>Come:</strong> in modo che il lavoratore \"possa apprenderla facilmente\" (comma 3); con avvisi scritti e semplici planimetrie delle vie di esodo in punti visibili (comma 5); in lingue straniere \"qualora ritenuto opportuno\" (comma 6); accessibile a tutti (comma 7). Nei luoghi di lavoro di piccole dimensioni può bastare la cartellonistica (comma 4), ma \"piccole dimensioni\" non è definito.",
      "<strong>Manutentori e appaltatori:</strong> ricevono informazioni adeguate e specifiche su misure antincendio, azioni in caso di incendio ed evacuazione (comma 3).",
      "<strong>D.Lgs. 81/2008:</strong> ogni lavoratore riceve informazioni sulle procedure di primo soccorso, lotta antincendio ed evacuazione e sui nomi degli incaricati (" + d81(36, 'art. 36, comma 1, lettere b e c') + "); per i lavoratori immigrati, previa verifica della comprensione della lingua (comma 4)."]),
    p("<strong>Esercitazioni</strong> (allegato I, punto 1.3). Dove c'è l'obbligo del piano, i lavoratori \"devono partecipare ad esercitazioni antincendio con cadenza almeno annuale, a meno di diverse indicazioni contenute nelle specifiche norme e regole tecniche di prevenzione incendi\", per addestrarsi a esodo e primo intervento (comma 1). Le regole:"),
    ol(["Nei luoghi di piccole dimensioni l'esercitazione prevede almeno: percorrere le vie d'esodo, identificare le porte resistenti al fuoco, i dispositivi di allarme e le attrezzature di estinzione (comma 1).",
      "\"L'allarme dato in occasione delle esercitazioni non deve essere realmente indirizzato ai vigili del fuoco\" (comma 2).",
      "Partecipano i lavoratori e, se opportuno, utenti, pubblico, manutentori e appaltatori presenti (comma 3).",
      "Si tiene conto di affollamento e persone con esigenze specifiche (comma 4); chi è essenziale alla sicurezza può essere escluso a rotazione (comma 5).",
      "Serve un'esercitazione in più dopo provvedimenti per gravi carenze emerse, con un aumento significativo di lavoratori o affollamento, o con modifiche sostanziali al sistema di esodo (comma 6).",
      "\"Il datore di lavoro deve documentare l'evidenza delle esercitazioni svolte\" (comma 7). Il modulo è libero.",
      "Più datori di lavoro nello stesso edificio collaborano e si coordinano (comma 8)."]),
    p("Dove il piano non è obbligatorio il punto 1.3 non fissa una cadenza: valgono le misure scritte nel DVR. Una prova annuale resta una buona scelta, ma è vostra, non del decreto.",
      f(dm('art. 3') + '; ' + GUPDF + ' (allegato I); ' + d81(36)))),
  ("Le scadenze", table(['Cosa', 'Quando', 'Fonte'], [
    ['Designare gli addetti', 'Preventivamente, dopo la valutazione del rischio di incendio', 'art. 4; art. 43 D.Lgs. 81/2008'],
    ['Corso degli addetti', 'Secondo l\'allegato III; nessun termine in giorni', 'art. 5, comma 1'],
    ['Aggiornamento degli addetti', 'Almeno ogni cinque anni', 'art. 5, comma 5'],
    ['Informare i lavoratori', 'All\'assunzione e quando cambia la valutazione', 'all. I, punto 1.2'],
    ['Esercitazione', 'Almeno una l\'anno dove c\'è il piano', 'all. I, punto 1.3'],
    ['Aggiornare il piano', 'A ogni modifica rilevante', 'all. II, punto 2.1'],
    ['Aggiornare il DVR', 'Subito, documento entro 30 giorni', 'art. 29, comma 3 D.Lgs. 81/2008']]),
    p("Il decreto non dà un termine in giorni tra designazione e corso. Poiché la designazione deve precedere il bisogno e l'addetto deve \"essere formato\" (" + d81(43, 'art. 43, comma 3') + "), organizzate il corso prima che la persona sia l'unico addetto presente in un turno.",
      f(dm('artt. 4 e 5') + '; ' + GUPDF + '; ' + d81(29) + '; ' + d81(43)))),
  ("Passaggio dal vecchio D.M. 10 marzo 1998 e i decreti fratelli", ul([
    "<strong>Corsi vecchio programma.</strong> I corsi già programmati con l'allegato IX del D.M. 10 marzo 1998 erano validi \"se svolti entro sei mesi dall'entrata in vigore\" (" + dm('art. 7, comma 1,') + "), cioè entro il 4 aprile 2023 secondo la " + N12301 + ".",
    "<strong>Primo aggiornamento.</strong> Avviene entro cinque anni dall'ultima formazione o aggiornamento; chi al 4 ottobre 2022 aveva superato i cinque anni doveva aggiornarsi entro dodici mesi dall'entrata in vigore (art. 7, comma 2), cioè entro il 4 ottobre 2023 (calcolo nostro). Un attestato del vecchio regime non va rifatto: conta la data dell'ultimo corso.",
    "<strong>Abrogazioni.</strong> Dal 4 ottobre 2022 sono abrogati l'art. 3, comma 1, lettera f) e gli articoli 5, 6 e 7 del D.M. 10 marzo 1998 (art. 7, comma 3). Il " + DM3 + " abroga l'intero D.M. 10 marzo 1998 dalla propria entrata in vigore, un anno dopo la pubblicazione del 29 ottobre 2021 (art. 4, comma 2; art. 5). Il " + COORD + " scrive che i tre decreti di settembre 2021 \"hanno sostituito\" il D.M. 10/3/1998. Gli articoli 37, comma 9, e 46, comma 4, del D.Lgs. 81/2008 citano ancora il vecchio decreto come regime \"fino all'adozione\" dei nuovi decreti: secondo la nostra lettura, ora che sono stati adottati quei rinvii non fanno rivivere il vecchio decreto.",
    "<strong>D.M. 3 settembre 2021 (progettazione e valutazione).</strong> La valutazione del rischio di incendio e le misure conseguenti sono \"parte specifica\" del DVR (art. 2, comma 1). Per i luoghi di lavoro a basso rischio di incendio (attività non soggette senza regola tecnica verticale, fino a 100 occupanti, fino a 1.000 m², piani tra meno 5 e 24 metri, senza quantità significative di combustibili o sostanze pericolose né lavorazioni pericolose) dà criteri semplificati (allegato I, punto 1). Non si applica ai cantieri (art. 1, comma 2).",
    "<strong>D.M. 1 settembre 2021 (controllo e manutenzione).</strong> Chiede un \"registro dei controlli\" aggiornato e disponibile per gli organi di controllo (allegato I, punto 1, comma 1) e permette che la sorveglianza sia fatta dai lavoratori \"dopo aver ricevuto adeguate istruzioni\" (art. 1, lettera e). La qualificazione dei manutentori si applica dal 25 settembre 2026, con il periodo transitorio fino al 31 marzo 2027 per chi ha presentato istanza aggiunto dal " + DM2026 + ". Tutto il resto è in " + GMAN + ".",
    "<strong>Il \"registro antincendio\".</strong> Il D.M. 2/9/2021 lo nomina solo nei programmi dei corsi. Il registro obbligatorio è quello dei controlli del D.M. 1/9/2021; per piano, esercitazioni e designazioni non c'è un registro con un nome imposto."]),
    p(f(dm('art. 7') + '; ' + N12301 + '; ' + DM1 + '; ' + DM3 + '; ' + DM2026 + '; ' + COORD + '; ' + d81(37) + '; ' + d81(46)))),
  ("Piccole imprese e datore di lavoro addetto", p(
    "Il decreto non esonera le piccole imprese: designazione e formazione degli addetti (artt. 4 e 5) e informazione (art. 3) valgono per tutti. Cambia il piano:"),
    table(['Situazione', 'Cosa serve'], [
      ['Meno di 10 lavoratori, niente pubblico oltre 50, niente D.P.R. 151', 'Misure per l\'incendio nel DVR, addetti formati, informazione'],
      ['Meno di 10 lavoratori, aperto al pubblico oltre 50, non soggetto', 'Piano, anche in forma semplificata'],
      ['10 lavoratori o più', 'Piano completo, esercitazione annuale']]),
    p("<strong>Il datore di lavoro può fare lui l'addetto?</strong> Sì, \"nei casi previsti dall'art. 34\" (" + dm('art. 4, comma 1,') + "). L'" + d81(34, 'art. 34, comma 1') + " lo permette nelle ipotesi dell'" + ALL2 + ": aziende artigiane e industriali fino a 30 lavoratori, agricole e zootecniche fino a 30, della pesca fino a 20, altre aziende fino a 200; non nei casi dell'" + d81(31, 'art. 31, comma 6') + " (per esempio centrali termoelettriche, esplosivi, aziende industriali oltre 200 lavoratori, strutture di ricovero e cura oltre 50); e dopo aver informato il rappresentante dei lavoratori per la sicurezza. Deve frequentare \"gli specifici corsi formazione previsti agli articoli 45 e 46\" (art. 34, comma 2-bis), cioè per l'antincendio i corsi dell'allegato III, e il suo nome va nel piano (art. 2, comma 3).",
      "<strong>Chi lavora da solo.</strong> Gli obblighi sono del \"datore di lavoro\" verso i lavoratori; per chi non ha lavoratori i testi letti non danno una risposta esplicita.",
      f(dm('artt. 2 a 5') + '; ' + d81(34) + '; ' + d81(31) + '; ' + ALL2))),
  ("Esempio pratico", p(
    "Esempio inventato, per mostrare il ragionamento. Uno studio professionale ha 12 lavoratori su un piano a livello strada, non è nell'allegato I del D.P.R. 151/2011 e non riceve pubblico numeroso. Le date sono calcolate a partire da quelle indicate."),
    ol(["<strong>Piano:</strong> dodici lavoratori, quindi almeno dieci: piano obbligatorio (" + dm('art. 2, comma 2,') + ").",
      "<strong>Livello:</strong> non è nei livelli 3 e 2, sostanze e lavorazioni offrono scarsa possibilità di focolai: livello 1 (allegato III, punti 3.2.2 a 3.2.4). Il motivo va scritto nel DVR.",
      "<strong>Addetti:</strong> lo studio fa due turni e ha ferie da coprire, quindi designa per iscritto il numero di addetti che garantisce sempre almeno un addetto presente (allegato II, punto 2.1, comma 2). Il decreto non fissa il numero.",
      "<strong>Corso:</strong> 1-FOR da 4 ore, svolto il 12 marzo 2024. Aggiornamento 1-AGG da 2 ore entro il 12 marzo 2029, tra 828 giorni contando dal 5 dicembre 2026 (art. 5, comma 5). Lo studio non è nell'allegato IV: l'attestato dei Vigili del fuoco non serve.",
      "<strong>Piano:</strong> azioni in caso di incendio, evacuazione, chiamata dei Vigili del fuoco, assistenza a una collega con una gamba ingessata, istruzioni scritte e planimetria con vie di esodo, estintori, allarmi, interruttore generale, valvole, cassetta di primo soccorso.",
      "<strong>Esercitazione:</strong> l'ultima il 21 aprile 2026, quindi la prossima entro il 21 aprile 2027, tra 137 giorni. Nessuna chiamata reale ai Vigili del fuoco, verbale firmato e archiviato con il DVR (allegato I, punto 1.3, commi 1, 2 e 7)."]),
    p("Se lo stesso studio avesse 6 lavoratori e non ricevesse pubblico, non servirebbe il piano ma resterebbero misure scritte nel DVR, addetti designati e formati e informazione (art. 2, comma 4; artt. 3 a 5). Se fosse un negozio con 6 lavoratori e più di 50 clienti presenti insieme, il piano servirebbe, anche in forma semplificata (allegato II, punto 4).",
      f(dm('artt. 2 a 5') + '; ' + GUPDF))),
  ("Cosa controllano gli organi di vigilanza", p(
    "La vigilanza spetta alla ASL, all'Ispettorato nazionale del lavoro e, \"per quanto di specifica competenza\", ai Vigili del fuoco (" + d81(13, 'art. 13, comma 1') + "); per la prevenzione incendi l'" + d81(46, 'art. 46, comma 6') + " rinvia agli organi del Dipartimento dei vigili del fuoco, ferme le competenze dell'art. 13. Il decreto non contiene una lista per gli ispettori; dagli obblighi si ricava cosa tenere pronto:"),
    ul(["il piano di emergenza con contenuti, istruzioni, planimetrie e nomi degli addetti, oppure le misure nel DVR (art. 2);",
      "le designazioni degli addetti e gli attestati dei corsi del livello giusto, con le date per controllare i cinque anni (artt. 4 e 5);",
      "l'attestato di idoneità tecnica per le attività dell'allegato IV (art. 5, comma 2);",
      "i verbali delle esercitazioni e la loro cadenza (allegato I, punto 1.3, comma 7);",
      "le prove dell'informazione ai lavoratori, anche stranieri (allegato I, punto 1.2; " + d81(36, 'art. 36') + ");",
      "i mezzi di estinzione adatti alla classe di incendio e al livello di rischio (" + d81(43, 'art. 43, comma 1, lettera e-bis') + ");",
      "dall'ente formatore, su richiesta, la documentazione dei requisiti dei docenti (art. 6, comma 7)."]),
    p(f(d81(13) + '; ' + d81(46) + '; ' + d81(43) + '; ' + dm('artt. 2 a 6')))),
  ("Documenti da tenere e per quanto", p(
    "Il decreto chiede di \"documentare l'evidenza delle esercitazioni svolte\" (allegato I, punto 1.3, comma 7) e un piano tenuto aggiornato (allegato II, punto 2.1), ma non fissa un numero di anni di conservazione né un modulo. Il DVR, in cui stanno la valutazione del rischio di incendio e, senza piano, le misure per l'emergenza, si custodisce \"presso l'unità produttiva\" (" + d81(29, 'art. 29, comma 4') + "). Le competenze acquisite con la formazione sono registrate nel fascicolo elettronico del lavoratore (" + d81(37, 'art. 37, comma 14') + ")."),
    ul(["piano di emergenza in vigore e versioni precedenti, con data e motivo di ogni aggiornamento;",
      "atti di designazione firmati;",
      "attestati dei corsi e degli aggiornamenti, ed eventuali attestati di idoneità tecnica;",
      "verbali delle esercitazioni;",
      "prove dell'informazione data ai lavoratori, ai manutentori e agli appaltatori;",
      "per i corsi interni, i requisiti dei docenti (art. 6)."]),
    p("Regola pratica, non di legge: tenete gli attestati per tutta la durata dell'incarico e i verbali almeno fino alla revisione successiva del piano.",
      f(GUPDF + '; ' + d81(29) + '; ' + d81(37)))),
  ("Sanzioni", p(
    "Il D.M. 2/9/2021 non contiene sanzioni. Le sanzioni sono nel D.Lgs. 81/2008, per datore di lavoro e dirigente all'" + d81(55, 'art. 55') + ", per i lavoratori all'" + d81(59, 'art. 59') + ":"),
    ul(["<strong>Rapporti con i servizi di soccorso e antincendio, designazione preventiva degli addetti, informazione dei lavoratori esposti a pericolo grave e immediato, misure perché ogni lavoratore possa agire in caso di pericolo grave (art. 43, comma 1, lettere a, b, c, e), ripresa del lavoro con pericolo persistente (art. 43, comma 4), primo soccorso (art. 45, comma 1):</strong> arresto da due a quattro mesi o ammenda da 750 a 4.000 euro (art. 55, comma 5, lettera a); " + rv(750, 4000) + ".",
      "<strong>Istruzioni per abbandonare il luogo di lavoro (art. 43, comma 1, lettera d), mezzi di estinzione idonei (lettera e-bis), misure per prevenire gli incendi (art. 46, comma 2), informazione dei lavoratori (art. 36, commi 1 e 2), formazione e aggiornamento degli addetti (art. 37, comma 9):</strong> arresto da due a quattro mesi o ammenda da 1.200 a 5.200 euro (art. 55, comma 5, lettera c); " + rv(1200, 5200) + ".",
      "<strong>Formazione degli addetti per più di cinque o più di dieci lavoratori:</strong> per l'art. 37, comma 9, gli importi sono raddoppiati oltre cinque lavoratori e triplicati oltre dieci (art. 55, comma 6-bis). Il comma vale solo per l'art. 18, comma 1, lettera g) e l'art. 37, commi 1, 7, 9 e 10, non per gli articoli 36, 43, 45 e 46.",
      "<strong>DVR non custodito nell'unità produttiva (art. 29, comma 4):</strong> sanzione amministrativa da 2.000 a 6.600 euro (art. 55, comma 5, lettera f); " + rv(2000, 6600) + ".",
      "<strong>Lavoratore che rifiuta la designazione senza giustificato motivo (art. 43, comma 3, primo periodo):</strong> arresto fino a un mese o ammenda da 200 a 600 euro (art. 59, comma 1, lettera a); " + rv(200, 600) + "."]),
    p(RIVAL,
      "<strong>Cose che non ci sono.</strong> L'art. 18, comma 1, lettere b), h) e t) non sono richiamate dall'art. 55: la designazione si sanziona come art. 43, comma 1, lettera b). Il corso antincendio che il datore di lavoro deve seguire quando fa lui l'addetto (art. 34, comma 2-bis) non è richiamato dall'art. 55; l'art. 55, comma 1, lettera b) punisce invece il datore di lavoro che svolge i compiti del servizio di prevenzione e protezione senza il corso dell'art. 34, comma 2 (arresto da tre a sei mesi o ammenda da 2.500 a 6.400 euro, " + rv(2500, 6400) + "). Il preposto risponde solo per gli obblighi dell'art. 19 (" + d81(56, 'art. 56') + "). Per la mancanza del piano o dell'esercitazione il D.M. non ha una sanzione propria: quale articolo applichi l'organo di vigilanza (art. 46, comma 2, art. 43 o altri) i testi non lo dicono.",
      "<strong>Prescrizione.</strong> Per le contravvenzioni si applicano prescrizione ed estinzione del D.Lgs. 758/1994 (" + d81(301, 'art. 301') + "): se mettete in regola nel termine fissato, pagate in sede amministrativa entro trenta giorni \"una somma pari al quarto del massimo dell'ammenda\" (" + D758 + ", comma 2). Sul massimo rivalutato fa " + q4(4000) + " euro per la lettera a) e " + q4(5200) + " euro per la lettera c).",
      f(d81(55) + '; ' + d81(56) + '; ' + d81(59) + '; ' + d81(301) + '; ' + d81(306) + '; ' + D758))),
  ("Errori frequenti", ol([
    "Applicare ancora i programmi del D.M. 10 marzo 1998: dal 4 ottobre 2022 i corsi seguono l'allegato III (art. 5; art. 7).",
    "Credere che il piano serva solo dai dieci lavoratori in su: basta anche il pubblico oltre cinquanta persone o un'attività del D.P.R. 151/2011 (art. 2, comma 2).",
    "Credere che sotto i dieci lavoratori non serva nulla: servono misure scritte nel DVR, addetti formati e informazione (art. 2, comma 4; artt. 3 a 5).",
    "Confondere il corso degli addetti con l'informazione per tutti i lavoratori: sono due obblighi (allegato III e allegato I).",
    "Scegliere il livello 1 senza controllare gli elenchi \"almeno\" dei livelli 2 e 3 (allegato III).",
    "Dimenticare l'aggiornamento entro cinque anni (art. 5, comma 5).",
    "Non controllare l'allegato IV: alberghi oltre 100 posti letto, scuole oltre 300 persone e uffici oltre 500 hanno bisogno dell'attestato anche se non sono di livello 3.",
    "Contare gli addetti formati senza guardare i turni e le assenze (allegato II, punto 2.1, comma 2).",
    "Far partire davvero la chiamata ai Vigili del fuoco durante l'esercitazione (allegato I, punto 1.3, comma 2).",
    "Fare l'esercitazione senza verbale (punto 1.3, comma 7).",
    "Non aggiornare il piano dopo un cambio di layout, di attività o di numero di persone (allegato II, punto 2.1, comma 3).",
    "Segnare sulla planimetria tutti gli ascensori invece dei soli utilizzabili in caso di incendio (allegato II, punto 2.2, commi 3 e 6).",
    "Dimenticare persone con esigenze speciali, visitatori, manutentori e appaltatori (allegato II, punto 3; allegato I, punti 1.2 e 1.3).",
    "Coprire nel piano solo la propria azienda in un edificio con altre ditte (allegato II, punto 2.2, comma 4)."])),
  ("Norme e guide collegate", ul([
    "<strong>DVR:</strong> la valutazione del rischio di incendio fa parte del documento (D.M. 3/9/2021, art. 2), e senza piano le misure per l'emergenza vanno lì (" + dm('art. 2, comma 4,') + "): " + DVR + ".",
    "<strong>Controllo e manutenzione di estintori, idranti, porte e impianti:</strong> D.M. 1 settembre 2021, " + GMAN + ".",
    "<strong>Primo soccorso:</strong> gli addetti al primo soccorso sono designati come gli antincendio (art. 18, comma 1, lettera b) e i loro nomi vanno nella stessa informazione ai lavoratori (allegato I, punto 1.2, lettera f): " + GPS + ".",
    "<strong>Formazione generale dei lavoratori:</strong> l'art. 37, comma 9, è la base della formazione degli addetti; il resto della formazione è in " + GFOR + ".",
    "<strong>Ditte esterne:</strong> manutentori e appaltatori vanno informati sulle misure antincendio (allegato I, punto 1.2, comma 3): " + GDUV + ".",
    "<strong>Cantieri:</strong> del decreto valgono solo gli articoli 4, 5 e 6 (art. 1, comma 3): " + GCAN + "."]),
    p(f(dm('artt. 1 e 2') + '; ' + d81(18) + '; ' + d81(37)))),
  ("Fare il giro dal telefono con Quickler", p(
    "Il piano e i corsi sono carta; la sicurezza si vede nel giro: vie d'esodo libere, porte che si aprono, estintori al loro posto, segnaletica visibile, planimetrie appese, nomi degli addetti aggiornati. Con Quickler fate il giro con il telefono e rispondete alle domande della vostra lista di controllo su WhatsApp o Telegram, con un messaggio vocale, un testo o una foto. Il resoconto arriva nel vostro formato, in PDF o Word, con le foto al posto giusto. Potete usarlo anche per il verbale dell'esercitazione.",
    "Una lista di partenza per il giro:"),
    ol(["Il piano di emergenza è aggiornato all'ultima modifica dei locali o dell'attività?",
      "Le planimetrie sono appese, orientate e leggibili?",
      "Vie d'esodo e uscite di emergenza sono libere e apribili?",
      "Gli estintori sono al loro posto, visibili e accessibili?",
      "I pulsanti di allarme sono raggiungibili e segnalati?",
      "L'elenco degli addetti è affisso e corretto? In questo turno c'è almeno un addetto presente?",
      "Ci sono addetti con l'aggiornamento in scadenza nei prossimi sei mesi?",
      "Ci sono persone con esigenze speciali da considerare nel piano?",
      "Data dell'ultima esercitazione e della prossima.",
      "Anomalie viste: foto, descrizione, chi se ne occupa ed entro quando."]),
    p("Quickler non inventa ciò che non è stato detto. Chi fa il giro non deve installare nessuna nuova app. Ogni modifica che fate nel resoconto compare anche nei download.",
      PRICE)),
  ("Cosa Quickler non fa", p(
    "Quickler non scrive il vostro piano di emergenza, non decide il livello di rischio della vostra attività, non designa gli addetti e non sostituisce i corsi dell'allegato III né l'esame dei Vigili del fuoco. Non è un ente di formazione e non comunica nulla agli organi di vigilanza al posto vostro. Vi evita di riscrivere quello che avete già detto e fotografato durante il giro o l'esercitazione, e vi lascia un resoconto ordinato da mostrare a chi lo chiede.")),
 ],
 faq=[
  ("Da quando si applica il D.M. 2 settembre 2021?", "Dal 4 ottobre 2022: entra in vigore \"un anno dopo la sua pubblicazione\", avvenuta nella Gazzetta Ufficiale del 4 ottobre 2021 (" + dm('art. 8') + "; " + N12301 + ")."),
  ("Il decreto è stato modificato dopo il 2021?", "No. Su Normattiva, aggiornato al 5 dicembre 2026, tutti gli articoli e allegati sono nella versione originaria. Le modifiche del 2022, 2024, 2025 e 2026 riguardano il D.M. 1 settembre 2021 sulla manutenzione (" + COORD + ")."),
  ("Il piano di emergenza serve a tutte le aziende?", "No. Serve con almeno dieci lavoratori, nei luoghi aperti al pubblico con più di cinquanta persone presenti insieme e nelle attività dell'allegato I del D.P.R. 151/2011 (" + dm('art. 2, comma 2,') + ")."),
  ("Ho meno di dieci lavoratori: cosa devo fare?", "Se non scatta un altro caso, il piano non è obbligatorio, ma le misure per l'incendio vanno scritte nel DVR o nel documento a procedure standardizzate (" + dm('art. 2, comma 4,') + "). Restano la designazione e la formazione degli addetti (artt. 4 e 5) e l'informazione dei lavoratori (art. 3)."),
  ("Un negozio con 6 lavoratori e 60 clienti deve avere il piano?", "Sì, perché è aperto al pubblico con più di cinquanta persone presenti insieme (art. 2, comma 2). Se non è soggetto ai controlli di prevenzione incendi e non è in un edificio complesso con affollamento, può usare le misure semplificate: planimetria e indicazioni schematiche con tutti gli elementi richiesti (allegato II, punto 4)."),
  ("Quanti addetti antincendio servono?", "Il decreto non dà un numero: chiede un numero \"adeguato\" e \"congruo, in relazione alle turnazioni e alle assenze ordinariamente prevedibili\" (allegato II, punto 2.1, comma 2); l'" + d81(43, 'art. 43, comma 3') + " dice \"in numero sufficiente\"."),
  ("Quanto dura il corso per addetto antincendio?", "4 ore per il livello 1, 8 per il livello 2, 16 per il livello 3, compresa la verifica di apprendimento (allegato III, punto 3.2.5)."),
  ("Come capisco di che livello è la mia attività?", "Il livello lo individua il datore di lavoro (allegato III, punto 3.2.1). Il livello 3 comprende almeno le attività del punto 3.2.2, il livello 2 almeno le attività del D.P.R. 151/2011 non di livello 3 e certi cantieri, il livello 1 il resto con scarsa possibilità di focolai (punti 3.2.3 e 3.2.4). Scrivete la motivazione nel DVR."),
  ("Ogni quanto si aggiorna l'addetto e per quante ore?", "Almeno ogni cinque anni (" + dm('art. 5, comma 5,') + "): 2 ore per il livello 1, anche solo pratica; 5 ore per il livello 2; 8 ore per il livello 3 (allegato III, punto 3.2.6)."),
  ("Il mio addetto ha fatto il corso prima del 2022: deve rifarlo?", "No. Il primo aggiornamento va fatto entro cinque anni dall'ultima formazione o aggiornamento; chi al 4 ottobre 2022 aveva superato i cinque anni doveva aggiornarsi entro dodici mesi (" + dm('art. 7, comma 2,') + ")."),
  ("Il corso si può fare online?", "Solo la parte teorica, e solo in FAD sincrona, cioè in diretta (allegato III, punto 3.2.1, comma 2). Le esercitazioni pratiche si fanno in presenza."),
  ("Chi può tenere il corso?", "I Vigili del fuoco o enti pubblici e privati con docenti in possesso dei requisiti dell'art. 6; anche il datore di lavoro o suoi lavoratori, se hanno quei requisiti (" + dm('art. 5, commi 6 e 7,') + "; art. 6)."),
  ("Serve sempre l'attestato di idoneità tecnica dei Vigili del fuoco?", "No, solo per le attività dell'allegato IV (" + dm('art. 5, comma 2,') + "). Negli altri casi è facoltativo (art. 5, comma 3). Lo rilascia il comando provinciale dei Vigili del fuoco dopo una prova tecnica (" + DL512 + ", comma 3)."),
  ("Com'è l'esame per l'attestato?", "Il decreto non lo descrive. Secondo la " + N12301 + " la prova scritta ha 15 domande a risposta multipla sui contenuti del corso."),
  ("Una scuola con 400 persone ha bisogno dell'attestato?", "Sì: l'allegato IV comprende le scuole con oltre 300 persone presenti. Per i corsi però la scuola è di livello 3 solo oltre 1.000 persone; sotto quella soglia è di livello 2 se rientra nell'allegato I del D.P.R. 151/2011, che qui non abbiamo letto (allegato III, punti 3.2.2 e 3.2.3)."),
  ("Ogni quanto si fanno le prove di evacuazione?", "Almeno una volta l'anno dove c'è l'obbligo del piano, salvo diverse regole tecniche di prevenzione incendi; una in più dopo gravi carenze, aumenti significativi di persone o modifiche sostanziali dell'esodo (allegato I, punto 1.3, commi 1 e 6)."),
  ("Durante la prova devo chiamare i Vigili del fuoco?", "No: l'allarme dato in esercitazione \"non deve essere realmente indirizzato ai vigili del fuoco\" (allegato I, punto 1.3, comma 2)."),
  ("Devo registrare le esercitazioni?", "Sì, il datore di lavoro \"deve documentare l'evidenza delle esercitazioni svolte\" (allegato I, punto 1.3, comma 7). Il modulo è libero."),
  ("Cosa deve contenere il piano di emergenza?", "Azioni dei lavoratori, evacuazione, chiamata dei Vigili del fuoco, assistenza alle persone con esigenze speciali, nomi degli addetti, istruzioni scritte e planimetrie (" + dm('art. 2, comma 3,') + "; allegato II, punti 2.1 e 2.2)."),
  ("Cosa va sulla planimetria?", "Almeno destinazione delle aree, vie di esodo e compartimentazioni, sistemi e attrezzature di estinzione, allarmi e centrale di controllo, interruttore generale e valvole, locali a rischio specifico, presidi di primo soccorso e i soli ascensori utilizzabili in caso di incendio (allegato II, punto 2.2, comma 3)."),
  ("Ogni quanto va aggiornato il piano?", "A ogni modifica che possa alterare le misure di prevenzione e protezione, informando i lavoratori e coinvolgendo gli addetti (allegato II, punto 2.1, comma 3). Un intervallo fisso non c'è."),
  ("Il datore di lavoro può fare l'addetto antincendio?", "Sì, nelle aziende dell'" + ALL2 + " (artigiane e industriali fino a 30 lavoratori, agricole fino a 30, pesca fino a 20, altre fino a 200), non nei casi dell'art. 31, comma 6, e informando prima il RLS (" + d81(34, 'art. 34, comma 1') + "). Deve frequentare il corso antincendio dell'allegato III (art. 34, comma 2-bis; " + dm('art. 4, comma 1') + ")."),
  ("Un lavoratore può rifiutare di fare l'addetto?", "Solo \"per giustificato motivo\" (" + d81(43, 'art. 43, comma 3') + "). Altrimenti rischia l'arresto fino a un mese o l'ammenda da 200 a 600 euro (" + d81(59, 'art. 59, comma 1, lettera a') + "; " + RIVAL_SHORT + ")."),
  ("Cosa rischio se non formo gli addetti?", "Arresto da due a quattro mesi o ammenda da 1.200 a 5.200 euro (" + d81(55, 'art. 55, comma 5, lettera c') + "; " + RIVAL_SHORT + "); importi raddoppiati oltre cinque lavoratori e triplicati oltre dieci (comma 6-bis)."),
  ("Devo dire ai lavoratori chi sono gli addetti?", "Sì: i nomi degli addetti antincendio, emergenze e primo soccorso e del responsabile del servizio di prevenzione e protezione fanno parte dell'informazione (allegato I, punto 1.2, comma 1, lettere f e g; " + d81(36, 'art. 36, comma 1') + ")."),
  ("Devo informare anche appaltatori e manutentori?", "Sì, con informazioni adeguate e specifiche su misure antincendio, azioni in caso di incendio ed evacuazione (allegato I, punto 1.2, comma 3); se opportuno partecipano alle esercitazioni (punto 1.3, comma 3)."),
  ("Nel mio edificio ci sono altre aziende: come faccio?", "Piani ed esercitazioni vanno coordinati tra i diversi datori di lavoro (allegato II, punto 2.2, comma 4; allegato I, punto 1.3, comma 8)."),
  ("Bastano i cartelli come informazione?", "Solo nei luoghi di lavoro di piccole dimensioni l'informazione \"può limitarsi\" alla cartellonistica (allegato I, punto 1.2, comma 4); il decreto non definisce le piccole dimensioni."),
  ("Il D.M. 10 marzo 1998 vale ancora?", "No per le parti sostituite: il D.M. 2/9/2021 ne ha abrogato gli articoli su gestione e formazione dal 4 ottobre 2022 (" + dm('art. 7, comma 3') + ") e il " + DM3 + " lo abroga per intero dalla propria entrata in vigore (art. 4, comma 2)."),
  ("Vale anche nei cantieri?", "Solo gli articoli 4, 5 e 6: designazione e formazione degli addetti e requisiti dei docenti (" + dm('art. 1, comma 3') + "). I cantieri con sostanze infiammabili e fiamme libere sono di livello 2, quelli in sotterraneo oltre 50 metri o con esplosivi di livello 3 (allegato III)."),
  ("Posso fare il giro di controllo su WhatsApp o Telegram?", "Sì. Con Quickler rispondete alle domande della lista su WhatsApp o Telegram, con voce, testo o foto, e ricevete il resoconto nel vostro formato in PDF o Word. Non sostituisce il piano, i corsi né l'esame dei Vigili del fuoco."),
  ("Quanto costa Quickler?", PRICE),
 ])
