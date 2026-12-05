# Italian law guide: rifiuti speciali, registro di carico e scarico, FIR e RENTRI (D.Lgs. 152/2006 artt. 188, 188-bis, 189, 190, 193, 258; D.M. 59/2023), 5 Dec 2026.
# Reviewed note: areas/website/country-notes/it-rifiuti-registro-carico-scarico-fir-rentri.md, review log it-l4-review-rifiuti.md (log wins over note).
# Sources read 5 Dec 2026 per the log: D.Lgs. 152/2006 vigente on Normattiva artt. 183, 184, 188, 188-bis, 189, 190, 193, 212, 237, 258; D.M. 59/2023 artt. 1-24;
# Allegato III in G.U. n. 126 of 31-5-2023; L. 199/2025 art. 1 c.789 (G.U. n. 301 of 30-12-2025, S.O. 42); D.L. 200/2025 art. 13 as converted by L. 26/2026; D.L. 202/2024 art. 11; rentri.gov.it pages.
# Sanctions: environmental, printed AS WRITTEN in art. 258, never through riv() and no RIVAL paragraph (no D.Lgs. 81/2008 sanction on this page).
from country_guides_it_common import base, nrm, gl, il, DVR, PRICE, table, ul, ol, a
from country_guides_it_common import p as _p
def p(*ps): return _p(*[x for x in ps if x])

def d152(n, label=None): return nrm(f'stato:decreto.legislativo:2006-04-03;152~art{n}', label or f'art. {n} D.Lgs. 152/2006')
def dm(n, label=None): return nrm(f'ministero.ambiente.e.sicurezza.energetica:decreto:2023-04-04;59~art{n}', label or f'art. {n} D.M. 59/2023')
DL200 = nrm('stato:decreto.legge:2025-12-31;200~art13', 'art. 13 D.L. 200/2025')
DL202 = nrm('stato:decreto.legge:2024-12-27;202~art11', 'art. 11 D.L. 202/2024')
L70 = nrm('stato:legge:1994-01-25;70~art2', 'art. 2 L. 70/1994')
L199 = a('https://www.gazzettaufficiale.it/eli/gu/2025/12/30/301/so/42/sg/pdf', 'L. 199/2025, art. 1, comma 789, nella G.U. n. 301 del 30 dicembre 2025 (S.O. n. 42, pagina 141 del PDF)')
ALL3 = a('https://www.gazzettaufficiale.it/eli/gu/2023/05/31/126/sg/pdf', 'Allegato III del D.M. 59/2023 nella G.U. n. 126 del 31 maggio 2023')
R_DD = a('https://www.rentri.gov.it/decreti-direttoriali/scheda-sintesi', 'RENTRI, decreti direttoriali, scheda di sintesi')
R_WIN = a('https://www.rentri.gov.it/news/rentri-seconda-finestra-temporale-di-iscrizione-al-rentri', 'RENTRI, seconda finestra di iscrizione')
R_FIR = a('https://www.rentri.gov.it/news/termini-per-la-fruizione-dei-servizi-per-la-gestione-del-fir-in-formato-digitale', 'RENTRI, FIR digitale')
R_CANC = a('https://www.rentri.gov.it/news/cancellazione-dei-soggetti-esclusi-dalla-legge-30-dicembre-2025-n-199', 'RENTRI, cancellazione dei soggetti esclusi dalla L. 199/2025')
R_210 = a('https://www.rentri.gov.it/decreti-direttoriali/istruzioni-manuali-e-guide-sintetiche/modalita-di-compilazione-del-registro-di-carico-e-scarico-e-del-fir-aggiornamenti', 'RENTRI, D.D. 210/2026 e istruzioni di compilazione (luglio 2026)')
R_210A1 = a('https://www.rentri.gov.it/default/media/normative/decreti-direttoriali/allegato_1-modalita_di_compilaz_del_modello_di_cui_all_art_4_istruzioni_per_la_compilaz_del_registro_cronologico_di_carico_e_scarico_rifiuti_rev_luglio_2026.pdf', 'Allegato 1 del D.D. 210/2026')
GSAN = gl('sorveglianza-sanitaria-medico-competente-art-41', 'la nostra guida alla sorveglianza sanitaria')

GUIDE = base('rifiuti-registro-carico-scarico-fir-rentri',
 title='Rifiuti: registro di carico e scarico, FIR e RENTRI, chi deve farli | Quickler',
 desc="Chi deve tenere il registro cronologico di carico e scarico, quando serve il formulario di identificazione (FIR), chi deve iscriversi al RENTRI e chi no (fino a 10 dipendenti, rifiuti non pericolosi), termini di annotazione e di trasmissione e sanzioni dell'art. 258.",
 h1='Rifiuti speciali: chi tiene il registro, quando serve il FIR e chi deve iscriversi al RENTRI.',
 lede="Un'officina con vernici e solventi, un artigiano con scarti di lavorazione, un'impresa che porta rifiuti a un impianto: chi produce rifiuti speciali deve sapere se tenere il registro cronologico di carico e scarico, se accompagnare il trasporto con il formulario di identificazione (FIR) e se iscriversi al RENTRI. Questa guida riporta, con l'articolo accanto a ogni affermazione, ciò che abbiamo letto nel D.Lgs. 152/2006 e nel D.M. 59/2023. Attenzione: è una materia che cambia spesso. Quanto scritto qui è ciò che abbiamo letto il 5 dicembre 2026, e dove non abbiamo letto lo diciamo. È una spiegazione, non una consulenza legale.",
 take=['Rifiuti pericolosi prodotti dalla vostra attività: registro cronologico di carico e scarico e iscrizione al RENTRI, salvo i casi di esclusione del comma 3-bis dell\'art. 188-bis.',
  'Rifiuti non pericolosi di artigianato, industria e recupero (art. 184, comma 3, lettere c, d, g): registro dovuto, ma non per i produttori iniziali "che non hanno più di dieci dipendenti" (art. 190, comma 5).',
  'Annotate nel registro "almeno entro dieci giorni lavorativi" dalla produzione e dallo scarico, e conservatelo tre anni (art. 190, commi 3 e 10).',
  'Chi è iscritto al RENTRI emette il FIR in digitale: l\'alternativa cartacea è finita il 15 settembre 2026. I produttori non iscritti usano il FIR cartaceo con codice univoco, in due copie.',
  'Se non ricevete entro tre mesi il FIR controfirmato e datato in arrivo, avvisate le autorità per escludere la vostra responsabilità (art. 188, comma 4, lettera b).',
  'Per chi è iscritto, i dati del registro vanno trasmessi al RENTRI ogni mese, entro la fine del mese successivo (D.M. 59/2023, art. 15, comma 2).',
  'Consegna, annotazioni e controlli si possono registrare con Quickler su WhatsApp o Telegram.'],
 panels=[
  ('Cosa chiede la legge', p(
    'Tre strumenti, tutti nel D.Lgs. 152/2006 e nel regolamento RENTRI (D.M. 4 aprile 2023, n. 59). Il registro cronologico di carico e scarico indica, per ogni tipologia di rifiuto, "la quantità prodotta o trattata, la natura e l\'origine di tali rifiuti" e gli estremi del FIR (' + d152(190, 'art. 190') + ', comma 1). Il FIR accompagna il trasporto "eseguito da enti o imprese" (' + d152(193, 'art. 193') + ', comma 1). Il RENTRI, il Registro elettronico nazionale per la tracciabilità dei rifiuti, è il sistema in cui sono integrate le procedure di tracciabilità, gestito dal Ministero con il supporto dell\'Albo (' + d152('188bis', 'art. 188-bis') + ', comma 1).'),
    ul(['Rifiuti pericolosi prodotti dalla vostra attività: registro e iscrizione al RENTRI, salvo i casi di esclusione dell\'art. 188-bis, comma 3-bis.',
      'Rifiuti non pericolosi dell\'art. 184, comma 3, lettere c, d, g (artigianali, industriali, da recupero e smaltimento): registro dovuto, ma non per i produttori iniziali "che non hanno più di dieci dipendenti" (art. 190, comma 5).',
      'Il trasporto è accompagnato da un FIR con i dati dell\'art. 193, comma 1. Chi è iscritto al RENTRI lo emette e lo gestisce in digitale dal 13 febbraio 2026; il cartaceo è stato ammesso in alternativa fino al 15 settembre 2026 (D.L. 200/2025, art. 13, comma 5-bis). I produttori non iscritti usano il FIR cartaceo con codice univoco.',
      'Registro: annotazioni "almeno entro dieci giorni lavorativi" dalla produzione e dallo scarico; conservazione tre anni (art. 190, commi 3 e 10).',
      'Trasmissione dei dati del registro al RENTRI: ogni mese, entro la fine del mese successivo all\'annotazione (D.M. 59/2023, art. 15, comma 2).',
      'Il produttore che consegna i rifiuti e non riceve entro tre mesi il FIR controfirmato e datato in arrivo dal destinatario deve avvisare le autorità competenti, per escludere la propria responsabilità (' + d152(188, 'art. 188') + ', comma 4, lettera b). Con il FIR digitale la copia arriva tramite il RENTRI (D.M. 59/2023, art. 7, comma 7); con il FIR cartaceo del D.M. 59/2023 le copie sono due, non più quattro (art. 6, comma 4).'])),
  ('Chi è obbligato e chi è escluso', p('Chi ha quale obbligo, secondo gli articoli letti:'),
    table(['Soggetto', 'Registro (art. 190)', 'RENTRI (art. 188-bis, c. 3-bis)'], [
      ['Produttore iniziale di rifiuti pericolosi', 'Sì', 'Sì, esclusi i casi del comma 3-bis lettera b (art. 190, c. 5 e 6)'],
      ['Produttore iniziale di non pericolosi dell\'art. 184, c. 3, lett. c, d, g', 'Sì, salvo "non hanno più di dieci dipendenti"', 'Sì per i soggetti dell\'art. 189, c. 3, salvo le esclusioni'],
      ['Trasportatore professionale, commerciante e intermediario', 'Sì', 'Sì: per i pericolosi espressamente; per i non pericolosi in quanto soggetti dell\'art. 189, c. 3'],
      ['Chi tratta rifiuti (recupero, smaltimento)', 'Sì', 'Sì'],
      ['Imprenditore agricolo con volume d\'affari fino a 8.000 euro', 'Esonerato (art. 190, c. 5)', 'Escluso per rinvio (c. 3-bis lett. b)'],
      ['Imprese che trasportano i propri rifiuti non pericolosi (art. 212, c. 8)', 'Esonerate (art. 190, c. 5)', 'Escluse per rinvio']]),
    p('<strong>Rifiuti non pericolosi di altre origini.</strong> Per i rifiuti non pericolosi l\'art. 190, comma 1, elenca solo le lettere c, d, g dell\'art. 184, comma 3. Non vi compaiono i non pericolosi delle lettere a (agricoltura, pesca), b (costruzione e demolizione, scavo), e (commercio), f (servizi), h (attività sanitarie) e i (veicoli fuori uso): per i loro produttori iniziali il registro dipende dalla pericolosità (lettura nostra del testo). Le frazioni separate di rifiuti pericolosi dei nuclei domestici non richiedono il registro fino a che sono accettate da un soggetto autorizzato (' + d152(184, 'art. 184') + ', comma 5-quater).',
      '<strong>Le esclusioni dal RENTRI.</strong> Il comma 3-bis dell\'art. 188-bis, sostituito dalla ' + L199 + ', vigente dall\'1 gennaio 2026, esclude dall\'iscrizione i consorzi e sistemi dell\'art. 237, comma 1, e "i produttori di rifiuti a cui si applicano le disposizioni di cui all\'articolo 190, commi 5 e 6". Chi era iscritto e rientra nelle esclusioni doveva presentare una pratica di cancellazione "entro il primo trimestre del 2026", con effetto immediato (' + R_CANC + '); oltre il 31 marzo si applica l\'art. 12 del D.M. 59/2023 (cancellazione dall\'anno solare successivo); non è previsto il rimborso. L\'iscrizione volontaria resta possibile (' + dm(12, 'art. 12') + ', comma 6). Gli imprenditori agricoli che non producono pericolosi sono esonerati dall\'iscrizione (art. 12, comma 9).',
      '<strong>Cosa non è chiaro.</strong> Per un produttore con al massimo dieci dipendenti che produce sia pericolosi sia non pericolosi, il testo non dice se l\'esclusione del comma 3-bis, lettera b (rinvio all\'art. 190, comma 5, "per i soli rifiuti non pericolosi"), lo copra. Per i pericolosi resta obbligato (lettura nostra).')),
  ('Quando e ogni quanto', table(['Momento', 'Regola', 'Fonte'], [
      ['Annotazione nel registro (produttori)', 'Almeno entro 10 giorni lavorativi dalla produzione e dallo scarico', 'art. 190, c. 3 lett. a'],
      ['Trasportatori, commercianti, intermediari', 'Almeno entro 10 giorni lavorativi dalla consegna all\'impianto di destino', 'art. 190, c. 3 lett. b, c'],
      ['Impianti', 'Entro 2 giorni lavorativi dalla presa in carico', 'art. 190, c. 3 lett. d'],
      ['Conservazione dei registri', 'Tre anni dalla data dell\'ultima registrazione', 'art. 190, c. 10'],
      ['Iscrizione al RENTRI di chi inizia dopo le scadenze', 'Prima della prima annotazione sul registro', 'D.M. 59/2023, art. 12, c. 3'],
      ['Trasmissione dati del registro', 'Mensile, entro la fine del mese successivo; se nel mese non ci sono annotazioni non è dovuta', 'D.M. 59/2023, art. 15, c. 2'],
      ['Trasmissione tramite delegato (associazione di categoria o gestore della raccolta)', 'Entro la fine del secondo mese successivo all\'annotazione; il produttore resta responsabile dei contenuti', 'D.M. 59/2023, art. 15, c. 2; art. 18, c. 1 e 3'],
      ['Dati dei FIR di rifiuti pericolosi', 'Trasmessi al RENTRI da produttore o trasportatore e destinatario; sanzioni per la mancata trasmissione dal 15-9-2026', 'D.M. 59/2023, art. 15, c. 3-4; art. 258, c. 10-bis'],
      ['FIR controfirmato dal destinatario', 'Entro tre mesi dal conferimento al trasportatore, o comunicazione alle autorità', 'art. 188, c. 4 lett. b'],
      ['Comunicazione annuale (MUD)', 'Annuale alle Camere di commercio, con le modalità della L. 70/1994', 'art. 189, c. 3'],
      ['Contributo annuale RENTRI', 'Dal secondo anno entro il 30 aprile', 'D.M. 59/2023, art. 14, c. 3']]),
    ),
  ('Le finestre di iscrizione al RENTRI', p('Finestre del D.M. 59/2023, art. 13, calcolate dall\'entrata in vigore del 15 giugno 2023; tutte chiuse alla data di questa guida.'), ul([
    'Produttori iniziali con più di 50 dipendenti e tutti gli altri soggetti diversi dai produttori iniziali: dal 18° mese (15 dicembre 2024) per 60 giorni (fino al 13 febbraio 2025).',
    'Produttori con più di 10 dipendenti: dal 24° mese, dal 15 giugno 2025 ed entro il 14 agosto 2025, secondo il sito RENTRI (' + R_WIN + ').',
    'Restanti produttori di rifiuti speciali pericolosi: dal 30° mese (15 dicembre 2025, più 60 giorni: 13 febbraio 2026).',
    'Il numero dei dipendenti è quello "presenti al 31 dicembre dell\'anno precedente" (art. 13, comma 3).',
    'L\'art. 11, comma 2-bis, del D.L. 202/2024 portava il primo termine a 120 giorni con decreto ministeriale: è stato abrogato dall\'art. 13, comma 5-octies, del D.L. 200/2025 (inserito dalla L. 26/2026). La nota (1) all\'art. 13 su Normattiva lo riporta ancora (' + DL200 + '; ' + DL202 + ').'])),
  ('Cosa dice la legge, articolo per articolo', ul([
    '<strong>Art. 188, commi 1 e 4.</strong> Il produttore provvede al trattamento o affida a soggetti autorizzati; la consegna "non costituisce esclusione automatica della responsabilità"; è esclusa se si è ricevuto il FIR controfirmato e datato in arrivo "entro tre mesi" o si è comunicato il mancato arrivo (' + d152(188) + '). Il trasportatore deve essere iscritto all\'Albo (comma 2).',
    '<strong>Art. 188-bis.</strong> Sistema di tracciabilità integrato nel RENTRI, gestito dal Ministero con il supporto dell\'Albo; obbligo di iscrizione dei soggetti del comma 3-bis; adempimenti degli artt. 190 e 193 "effettuati digitalmente" dai soggetti obbligati, "negli altri casi [...] in formato cartaceo"; iscrizione con diritto di segreteria e contributo annuale; gli organi di controllo accedono ai dati del RENTRI (comma 4, lettera g) (' + d152('188bis') + ').',
    '<strong>Art. 189, comma 3.</strong> Comunicazione annuale alle Camere di commercio (MUD), con le stesse esenzioni dell\'art. 190, comma 5, tra cui, per i soli non pericolosi, i produttori iniziali fino a dieci dipendenti (' + d152(189) + '). Il termine è fissato dal decreto previsto dalla L. 70/1994 (' + L70 + ' letto; il decreto non è stato letto).',
    '<strong>Art. 190, registro.</strong> Vedete il capitolo successivo (' + d152(190) + ').',
    '<strong>Art. 193, FIR.</strong> Vedete il capitolo sul formulario (' + d152(193) + ').',
    '<strong>Art. 258, sanzioni.</strong> Vedete il capitolo sulle sanzioni (' + d152(258) + ').',
    '<strong>D.M. 59/2023.</strong> Modello di registro (art. 4) e di FIR (art. 5), FIR cartaceo (art. 6) e digitale (art. 7), iscrizione e finestre (artt. 12-13), contributo (art. 14), trasmissione dati (art. 15), geolocalizzazione per il trasporto di rifiuti pericolosi (art. 16).'])),
  ('Il registro cronologico di carico e scarico', p(
    '<strong>Contenuto e forma.</strong> Per ogni tipologia di rifiuto "la quantità prodotta o trattata, la natura e l\'origine di tali rifiuti" e gli estremi del FIR. Il modello è del D.M. 59/2023 (' + dm(4, 'art. 4') + ', Allegato I): fino all\'iscrizione al RENTRI si tiene in cartaceo, con format dal portale RENTRI, "compilato e vidimato" dalle Camere di commercio con le procedure dei registri IVA; dall\'iscrizione in digitale, con vidimazione digitale. Le istruzioni del D.D. 210/2026 (' + R_210A1 + ', Premessa) aggiungono: "Ferme restando le diverse decorrenze previste per i diversi profili degli operatori, dal 13 febbraio 2026 il registro cronologico di carico e scarico è tenuto esclusivamente in modalità digitale". Leggiamo questa frase come riferita a chi è iscritto al RENTRI: per chi non è iscritto l\'art. 4 del D.M. 59/2023 prevede ancora il registro cartaceo vidimato (lettura nostra). La quantità "può essere stimata in assenza di uno strumento di misura", in chilogrammi o litri (Allegato 1, campi 13-14). Il registro digitale ha registrazioni consultabili dagli organi di controllo, numeri progressivi e non modificabili, rettifiche memorizzate con utente, data e ora (art. 4, comma 3, lettera b).',
    '<strong>Semplificazioni dell\'art. 190.</strong> I produttori fino a 20 tonnellate di non pericolosi e 4 di pericolosi possono far tenere il registro dalle organizzazioni di categoria, con annotazioni mensili (comma 7). Alcuni produttori di pericolosi (agricoli, certe attività ATECO 96.02.01, 96.02.02, 96.02.03, 96.09.02, produttori non in organizzazione di impresa) possono assolvere con la conservazione per tre anni del FIR o del documento di conferimento, modalità valide anche per la comunicazione al catasto (comma 6). Poi i rottami ferrosi con registri IVA (comma 8) e i centri di raccolta (comma 9).')),
  ('Il formulario di identificazione (FIR)', p(
    'Il trasporto "eseguito da enti o imprese" è accompagnato da un FIR con: nome e indirizzo di produttore e detentore; origine, tipologia e quantità; impianto di destinazione; data e percorso; nome e indirizzo del destinatario (art. 193, comma 1).'),
    ul(['<strong>Digitale.</strong> Per chi è iscritto al RENTRI, emesso e gestito in modalità digitale dal 13 febbraio 2026 (' + dm(7, 'D.M. 59/2023, art. 7') + ', comma 8, e ' + R_FIR + '). Fino al 15 settembre 2026 il FIR poteva "continuare ad essere emesso in formato cartaceo" in alternativa (D.L. 200/2025, art. 13, comma 5-bis, inserito dalla L. 26/2026); oggi quella alternativa è scaduta. Durante il trasporto serve la stampa del FIR digitale o l\'esibizione su dispositivo mobile (art. 7, comma 4). Il FIR controfirmato dal destinatario torna tramite il RENTRI, e questo vale per l\'art. 188, comma 4, lettera b (art. 7, comma 7). Per i rifiuti pericolosi i dati dei FIR sono trasmessi al RENTRI (art. 15, comma 3).',
      '<strong>Cartaceo.</strong> I produttori non iscritti usano il FIR cartaceo con codice univoco e contrassegno dal servizio di vidimazione delle Camere di commercio via RENTRI; due copie su A4; una resta al produttore, l\'altra, firmata dal destinatario, torna al produttore tramite il trasportatore (' + dm(6, 'D.M. 59/2023, art. 6') + ').',
      '<strong>Esclusioni dal FIR (art. 193).</strong> Trasporto di rifiuti urbani ai centri di raccolta dal produttore iniziale; il soggetto che gestisce il servizio pubblico; trasporti occasionali e saltuari di rifiuti speciali non pericolosi dal produttore, cioè "non più di cinque volte l\'anno" e non oltre "trenta chilogrammi o trenta litri" al giorno (comma 7); movimentazione solo in aree private (comma 11); rifiuti da manutenzione e piccoli interventi edili, che "si considerano prodotti" presso la sede o unità locale di chi svolge l\'attività: per quantitativi limitati il trasporto dal luogo di effettiva produzione alla sede può essere accompagnato dal DDT in alternativa al FIR (comma 19); rifiuti da assistenza sanitaria domiciliare portati alla sede dell\'operatore, senza FIR (comma 18).',
      '<strong>Responsabilità.</strong> Ogni operatore risponde per la parte che compila; il trasportatore non risponde del contenuto indicato dal produttore, salvo difformità rilevabili con la comune diligenza (comma 17).'])),
  ('Iscrizione, contributo e trasmissione dei dati', ul([
    '<strong>Costo.</strong> Per ogni unità locale un diritto di segreteria di 10 euro e un contributo annuale: oltre 50 dipendenti (e soggetti diversi dai produttori iniziali) 100 euro il primo anno e 60 i successivi; oltre 10 dipendenti 50 e 30; restanti produttori di pericolosi 15 e 10; dal secondo anno entro il 30 aprile (' + dm(14, 'art. 14') + '; ' + ALL3 + ', Tabella I).',
    '<strong>Trasmissione.</strong> Mensile, entro la fine del mese successivo a quello dell\'annotazione; senza annotazioni non è dovuta (' + dm(15, 'art. 15') + ', comma 2). Se la fa un delegato, entro la fine del secondo mese successivo (art. 15, comma 2; ' + dm(18, 'art. 18') + ').',
    '<strong>Geolocalizzazione.</strong> I soggetti obbligati all\'iscrizione che trasportano rifiuti speciali pericolosi garantiscono sui mezzi sistemi di geolocalizzazione (' + dm(16, 'art. 16') + '; letto solo in apertura). Il requisito per la categoria 5 dell\'Albo è stato differito al 30 giugno 2026 (D.L. 200/2025, art. 13, comma 5-quinquies). Il D.D. 275 del 12 ottobre 2026 differisce al 13 settembre 2027 la messa a disposizione dei dati sui percorsi (' + R_DD + '; letto solo nella sintesi del sito RENTRI).',
    '<strong>Nuovi codici EER.</strong> Per i rifiuti di batterie, secondo il sito RENTRI, disponibili dal 3 dicembre 2026 e utilizzabili dal 9 dicembre 2026.'])),
  ('Esempio pratico', p(
    '<strong>Esempio inventato.</strong> "Autocarrozzeria Neri S.r.l.", 12 dipendenti al 31 dicembre 2026, nuova attività dall\'11 gennaio 2027 con produzione di rifiuti pericolosi (vernici, solventi). Le date sono calcolate con un programma; i "giorni lavorativi" sono contati dal lunedì al venerdì (la legge letta non dice se il sabato conti).'),
    ol(['<strong>Lunedì 11 gennaio 2027.</strong> La titolare capisce di produrre rifiuti pericolosi. Iscrizione: diritto di segreteria 10 euro e contributo del primo anno 50 euro per unità locale (classe dell\'art. 13, comma 1, lettera b, più di dieci dipendenti), poi 30 euro l\'anno entro il 30 aprile (D.M. 59/2023, Allegato III, Tabella I; art. 14). Produce pericolosi, quindi non rientra nell\'esonero dell\'art. 190, comma 5 (solo non pericolosi) né nelle categorie del comma 6: serve il registro (art. 190, comma 1) e l\'iscrizione al RENTRI prima della prima annotazione (D.M. 59/2023, art. 12, comma 3).',
      '<strong>Martedì 12 gennaio 2027.</strong> Primo scarico di rifiuti pericolosi. Annotazione "almeno entro dieci giorni lavorativi" (art. 190, comma 3, lettera a): al più tardi martedì 26 gennaio 2027 contando da lunedì a venerdì; se il sabato contasse, sabato 23 gennaio 2027. Per prudenza annota entro venerdì 22.',
      '<strong>Mercoledì 20 gennaio 2027.</strong> Ritiro da parte di un trasportatore iscritto all\'Albo. FIR digitale emesso dal produttore e firmato dalle parti (obbligatorio per chi è iscritto: l\'alternativa cartacea è finita il 15 settembre 2026). Entro tre mesi (martedì 20 aprile 2027) deve risultare, tramite il RENTRI, il FIR controfirmato e datato in arrivo dal destinatario, altrimenti la titolare comunica alle autorità la mancata ricezione (art. 188, comma 4, lettera b; D.M. 59/2023, art. 7, comma 7).',
      'L\'annotazione di gennaio va trasmessa al RENTRI entro la fine di febbraio 2027, cioè entro domenica 28 febbraio 2027 (D.M. 59/2023, art. 15, comma 2). Il calcolo del termine che cade in giorno festivo non è trattato nel testo letto.',
      'L\'impresa non trasporta i rifiuti con mezzi propri: usa un trasportatore iscritto all\'Albo (art. 188, comma 2).',
      'Il registro resta conservato per tre anni dall\'ultima registrazione (art. 190, comma 10).']),
    p('Se i presupposti del vostro caso sono diversi, cambia la risposta: l\'esempio non è una consulenza.')),
  ('Cosa può essere controllato', p(
    'Non abbiamo letto una fonte ufficiale che elenchi i controlli né quali organi li svolgano. Dal testo: registro vidimato o digitale conforme, FIR a bordo del mezzo, iscrizione al RENTRI e invio dei dati, coerenza tra registro, FIR e comunicazione annuale (art. 258, comma 5). Gli organi di controllo accedono ai dati del RENTRI (art. 188-bis, comma 4, lettera g).')),
  ('Registri e conservazione', p(
    'Il registro si conserva tre anni dall\'ultima registrazione, integrato con i FIR (art. 190, comma 10); le informazioni sono rese disponibili in qualunque momento all\'autorità di controllo (comma 13). I registri di discariche si conservano a tempo indeterminato.',
    'Per le copie del FIR: il testo dell\'art. 193 sui tre anni vale fino all\'entrata in vigore dei modelli del decreto (commi 4-5). Nel regime attuale i registri sono conservati tre anni "integrati con i formulari" (art. 190, comma 10) e il FIR digitale è reso disponibile dal RENTRI a tutti i soggetti della movimentazione (D.M. 59/2023, art. 7, comma 7). Una regola di conservazione propria del D.M. 59/2023 per le copie del FIR non l\'abbiamo trovata negli articoli 1-24. La mancata conservazione dei registri o del FIR è sanzionata dall\'art. 258, comma 5.')),
  ('Sanzioni', p('Gli importi sono quelli dell\'art. 258 D.Lgs. 152/2006 come scritti nel testo letto (vigente dall\'1 marzo 2026), non rivalutati: sono sanzioni ambientali e non fanno parte della tabella INL del D.Lgs. 81/2008.'),
    table(['Violazione', 'Sanzione', 'Fonte'], [
      ['Registro omesso o incompleto', 'Amministrativa da 4.000 a 20.000 euro; per i pericolosi da 10.000 a 30.000 euro e, nei casi più gravi, sospensione da un mese a un anno dalla carica rivestita e da amministratore', 'art. 258, c. 2'],
      ['Come sopra: sanzioni accessorie "in ogni caso"', 'Sospensione della patente 1-4 mesi (non pericolosi) o 2-8 mesi (pericolosi); sospensione dall\'Albo 2-6 mesi se il trasporto riguarda non pericolosi, 4-12 mesi se riguarda pericolosi', 'art. 258, c. 2-bis'],
      ['Imprese con meno di 15 dipendenti (unità lavorative: media dei dipendenti a tempo pieno nell\'ultimo esercizio approvato; part-time e stagionali in frazioni)', 'Da 1.040 a 6.200 euro (non pericolosi); da 2.070 a 12.400 euro (pericolosi)', 'art. 258, c. 3'],
      ['Trasporto senza FIR o con dati incompleti o inesatti', 'Da 1.600 a 10.000 euro', 'art. 258, c. 4'],
      ['Trasporto di rifiuti pericolosi senza FIR', 'Reclusione da uno a tre anni (e confisca del mezzo in caso di condanna)', 'art. 258, c. 4 e 4-bis'],
      ['Informazioni incomplete ma ricostruibili da altri documenti; mancato invio alle autorità; mancata conservazione dei registri o del FIR; registro del produttore omesso o incompleto quando ci sono i FIR e la data di produzione è dimostrabile o coincide con lo scarico', 'Da 260 a 1.550 euro', 'art. 258, c. 5'],
      ['Comunicazione annuale (MUD) omessa o inesatta', 'Da 2.000 a 10.000 euro; da 26 a 160 euro se entro 60 giorni dalla scadenza', 'art. 258, c. 1'],
      ['Mancata o irregolare iscrizione al RENTRI', 'Da 500 a 2.000 euro (non pericolosi); da 1.000 a 3.000 euro (pericolosi)', 'art. 258, c. 10'],
      ['Mancata o incompleta trasmissione dei dati', 'Da 500 a 2.000 euro; da 1.000 a 3.000 euro', 'art. 258, c. 10'],
      ['Mancata o incompleta trasmissione dei dati dei FIR', 'In sede di prima applicazione, le sanzioni del secondo periodo del comma 10 per i soli dati dei FIR si applicano dal 15 settembre 2026, quindi già oggi', 'art. 258, c. 10-bis, inserito dal D.L. 200/2025, art. 13, c. 5-septies (L. 26/2026)'],
      ['Iscrizione entro 60 giorni dalla scadenza', 'Sanzioni del comma 10 ridotte a un terzo; "la mera correzione di dati" non è soggetta alle sanzioni', 'art. 258, c. 11']]),
    ul(['Le sanzioni per dati incompleti o inesatti "sono applicate solo nell\'ipotesi in cui i dati siano rilevanti ai fini della tracciabilità, con esclusione degli errori materiali e violazioni formali"; se sono seriali "si applica una sola sanzione aumentata fino al triplo" (comma 13).',
      'Più violazioni: la più grave, aumentata fino al doppio (comma 9).',
      'Il comma 10-bis è stato inserito dall\'art. 13, comma 5-septies, del D.L. 31 dicembre 2025, n. 200, aggiunto dalla legge di conversione 27 febbraio 2026, n. 26 (G.U. n. 49 del 28 febbraio 2026).',
      'Comma 10: la sanzione per l\'iscrizione vale "fermo restando l\'obbligo di corrispondere i contributi pregressi eventualmente non versati".'])),
  ('Errori frequenti', ol([
    'Credere che il registro sia dovuto a tutti: fino a dieci dipendenti, per i soli non pericolosi, non lo è (art. 190, comma 5).',
    'Non iscriversi al RENTRI prima della prima annotazione per un\'attività nuova (D.M. 59/2023, art. 12, comma 3).',
    'Non verificare di aver ricevuto entro tre mesi il FIR controfirmato dal destinatario (art. 188, comma 4).',
    'Ignorare le esclusioni dopo la L. 199/2025 e pagare l\'iscrizione che si poteva cancellare entro il 31 marzo 2026.',
    'Usare i vecchi modelli del D.M. 145/1998 e 148/1998, abrogati dal D.M. 59/2023 (art. 23), o il FIR cartaceo dopo il 15 settembre 2026 se si è iscritti al RENTRI.'])),
  ('Domande da farsi in azienda', p('Una lista di controllo, tratta dagli articoli letti:'),
    ol(['I rifiuti prodotti sono pericolosi o non pericolosi, e con quale codice? (art. 184, c. 3-5)',
      'Esiste il registro cronologico di carico e scarico? (art. 190, c. 1)',
      'Si rientra nell\'esonero (fino a 10 dipendenti, solo non pericolosi)? (art. 190, c. 5)',
      'Le annotazioni sono entro dieci giorni lavorativi? (art. 190, c. 3)',
      'L\'impresa è iscritta al RENTRI, o rientra nelle esclusioni del comma 3-bis? (art. 188-bis, c. 3-bis)',
      'I dati del registro sono trasmessi ogni mese? (D.M. 59/2023, art. 15, c. 2)',
      'Ogni trasporto ha il FIR (digitale o cartaceo) con i dati dell\'art. 193? (art. 193, c. 1)',
      'Il FIR controfirmato dal destinatario è tornato entro tre mesi, o è stata fatta la comunicazione? (art. 188, c. 4)',
      'Il trasportatore e il destinatario sono autorizzati o iscritti all\'Albo? (art. 188, c. 2; art. 212)',
      'Registro e FIR sono conservati per tre anni? (art. 190, c. 10)',
      'La comunicazione annuale (MUD) è fatta, se dovuta? (art. 189, c. 3)'])),
  ('Norme collegate', ul([
    '<strong>DVR:</strong> la valutazione dei rischi: ' + DVR + '.',
    '<strong>Sorveglianza sanitaria:</strong> ' + GSAN + '.',
    '<strong>Testo completo:</strong> ' + d152(190, 'D.Lgs. 152/2006 su Normattiva') + ' (schema di indirizzo: al posto di 190 il numero dell\'articolo; per l\'art. 188-bis, 188bis).'])),
  ('Come lo registrate con Quickler', p(
    'La persona sul lavoro risponde alle domande per WhatsApp o Telegram; il Record (una pagina con download PDF e Word e un Link condivisibile) conserva le risposte e le foto. Le domande del capitolo "Domande da farsi in azienda" sono il modello della lista di controllo.',
    'Ogni modifica che fate nel Record compare anche nei download.', PRICE)),
  ('Cosa Quickler non fa', p(
    'Quickler non tiene il registro cronologico di carico e scarico, non emette il FIR, non vi iscrive al RENTRI e non trasmette i dati: queste operazioni si fanno sul portale RENTRI. Quickler registra i controlli della vostra lista e le foto, e non decide al posto vostro se rientrate in un\'esclusione.')),
  ('Fonti', ul([
    d152(190, 'D.Lgs. 152/2006, schema degli articoli su Normattiva') + ' (artt. 183, 184, 188, 188-bis, 189, 190, 193, 212, 237, 258)',
    dm(12, 'D.M. 4 aprile 2023, n. 59, schema degli articoli su Normattiva'),
    R_DD, R_WIN, R_FIR, R_CANC, R_210, L199, DL200, ALL3])),
 ],
 faq=[
  ('Chi deve tenere il registro di carico e scarico?', 'Tra gli altri, produttori iniziali di rifiuti pericolosi e produttori iniziali di non pericolosi dell\'art. 184, comma 3, lettere c, d, g (artigianali, industriali, da recupero e smaltimento), trasportatori, commercianti, intermediari, impianti (' + d152(190, 'art. 190') + ', comma 1).'),
  ('Sono esonerato se ho pochi dipendenti?', 'Per i soli rifiuti non pericolosi, i produttori iniziali "che non hanno più di dieci dipendenti" sono esonerati (art. 190, comma 5).'),
  ('Come funziona se produco rifiuti pericolosi e ho pochi dipendenti?', 'Il registro resta dovuto; l\'iscrizione al RENTRI scatta secondo le finestre dell\'art. 13 del D.M. 59/2023 (restanti produttori di pericolosi dal 30° mese), salvo le esclusioni del comma 3-bis (art. 190, comma 1; ' + dm(13, 'D.M. 59/2023, art. 13') + ').'),
  ('Entro quanto devo annotare?', 'Almeno entro dieci giorni lavorativi dalla produzione e dallo scarico, per i produttori (art. 190, comma 3, lettera a).'),
  ('Quanto conservo il registro?', 'Tre anni dalla data dell\'ultima registrazione, integrato con i FIR (art. 190, comma 10).'),
  ('Chi deve iscriversi al RENTRI?', 'Chi tratta rifiuti, i produttori di pericolosi, i trasportatori professionali, i commercianti e gli intermediari di pericolosi, e per i non pericolosi i soggetti dell\'art. 189, comma 3. Sono esclusi consorzi e sistemi dell\'art. 237 e i produttori dell\'art. 190, commi 5 e 6 (' + d152('188bis', 'art. 188-bis') + ', comma 3-bis).'),
  ('Ho un\'attività nuova: quando mi iscrivo?', 'Prima di procedere alla prima annotazione sul registro (D.M. 59/2023, art. 12, comma 3).'),
  ('Chi ha non più di dieci dipendenti deve iscriversi al RENTRI?', 'Se produce solo non pericolosi, no (art. 190, comma 5, richiamato dal comma 3-bis lettera b). Se produce pericolosi dipende: il comma 6 dell\'art. 190 esclude solo alcune categorie.'),
  ('Ero iscritto ma ora sono escluso: che faccio?', 'Entro il 31 marzo 2026 si presentava la cancellazione, con effetto immediato e senza rimborso; oltre, si applica l\'art. 12 del D.M. 59/2023 (effetto dall\'anno solare successivo). Fonte: sito RENTRI, cancellazione dei soggetti esclusi (L. 199/2025).'),
  ('Quanto costa iscriversi?', 'Per ogni unità locale un diritto di segreteria di 10 euro e un contributo annuale: oltre 50 dipendenti (e soggetti diversi dai produttori iniziali) 100 euro il primo anno e 60 i successivi; oltre 10 dipendenti 50 e 30; restanti produttori di pericolosi 15 e 10; dal secondo anno entro il 30 aprile (D.M. 59/2023, art. 14 e Allegato III, Tabella I).'),
  ('Ogni quanto trasmetto i dati?', 'Ogni mese, entro la fine del mese successivo a quello dell\'annotazione; senza annotazioni non è dovuta (D.M. 59/2023, art. 15, comma 2).'),
  ('Quando serve il FIR?', 'Per il trasporto di rifiuti eseguito da enti o imprese, con i dati dell\'art. 193, comma 1; esclusi i casi dei commi 7, 11, 19.'),
  ('Posso trasportare i miei rifiuti non pericolosi senza FIR?', 'Solo in modo occasionale e saltuario: non più di cinque volte l\'anno e non oltre trenta chilogrammi o trenta litri al giorno (art. 193, comma 7).'),
  ('Il FIR è ancora cartaceo?', 'Per chi è iscritto al RENTRI è digitale dal 13 febbraio 2026; il cartaceo è stato ammesso in alternativa solo fino al 15 settembre 2026. I produttori non iscritti usano il FIR cartaceo con codice univoco, in due copie (D.M. 59/2023, art. 6, commi 1 e 4, e art. 7, comma 8; D.L. 200/2025, art. 13, comma 5-bis).'),
  ('Cosa devo avere a bordo durante il trasporto?', 'La stampa del FIR digitale o la possibilità di esibirlo con un dispositivo mobile (D.M. 59/2023, art. 7, comma 4).'),
  ('Entro quanto devo ricevere il FIR controfirmato dal destinatario?', 'Entro tre mesi dal conferimento al trasportatore; altrimenti si comunica la mancata ricezione alle autorità per escludere la responsabilità. Con il FIR digitale arriva tramite il RENTRI (art. 188, comma 4, lettera b; D.M. 59/2023, art. 7, comma 7).'),
  ('Sono responsabile di ciò che il trasportatore fa dopo?', 'La consegna non esclude automaticamente la responsabilità: è esclusa nei casi dell\'art. 188, comma 4.'),
  ('Chi risponde delle informazioni del FIR?', 'Ogni operatore per la parte che compila; il trasportatore non risponde di quanto indicato dal produttore, salvo difformità rilevabili con la comune diligenza (art. 193, comma 17).'),
  ('Quanto rischio senza registro?', 'Da 4.000 a 20.000 euro (da 10.000 a 30.000 euro per i pericolosi); con meno di 15 dipendenti da 1.040 a 6.200 euro (2.070 a 12.400 per i pericolosi); più sospensioni. Da 260 a 1.550 euro se il produttore ha i FIR e la data di produzione è dimostrabile o coincide con lo scarico (' + d152(258, 'art. 258') + ', commi 2, 2-bis, 3, 5).'),
  ('E senza iscrizione al RENTRI?', 'Da 500 a 2.000 euro (non pericolosi) o da 1.000 a 3.000 euro (pericolosi), ridotte a un terzo se ci si iscrive entro 60 giorni dalla scadenza (art. 258, commi 10-11).'),
  ('Posso gestire il registro con Quickler?', 'No: il registro e il FIR si tengono con gli strumenti previsti dal D.M. 59/2023. Con Quickler rispondete alle domande della vostra lista su WhatsApp o Telegram e ricevete il resoconto in PDF o Word.'),
  ('Quanto costa Quickler?', PRICE),
 ])
