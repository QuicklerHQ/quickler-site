# Italian law guide: controllo e manutenzione dei presidi antincendio (D.M. 1 settembre 2021), 5 Dec 2026.
# Reviewed notes: areas/website/country-notes/it-antincendio-controllo-manutenzione-dm-1-settembre-2021.md,
# review log it-l2-review-antincendio.md.
# Sources (read 5 Dec 2026): Gazzetta Ufficiale full texts of D.M. 1 settembre 2021 (21A05589, articles, Allegato I, Allegato II PDF),
# D.M. 15 settembre 2022 (22A05437, with Allegati A and B PDF), D.M. 31 agosto 2023 (23A04993), D.M. 13 settembre 2024 (24A04853),
# D.M. 15 luglio 2025 (25A04576), D.M. 22 settembre 2026 (26A05078, art. 6-bis), D.M. 2 settembre 2021 artt. 7 e 8 (21A05748);
# Normattiva vigente: D.Lgs. 81/2008 artt. 18, 20, 30, 43, 46, 53, 55, 59, 64, 68, 301, 306; D.P.R. 151/2011 artt. 4 e 5;
# vigilfuoco.it: national page on the D.M., circolari DCPREV 14804/2021, 3747/2023, 1823/2025, 14644/2025, 20188/2026,
# chiarimento Prospetto 3.10 (6 Feb 2026). The decree sets no frequencies in months; none is stated here as law.
from country_guides_it_common import base, d81, nrm, gl, il, DVR, PRICE, RIVAL, RIVAL_SHORT, riv, eur, ul, ol, p, a, table

GU = 'https://www.gazzettaufficiale.it/eli/id/'
DM = a(GU + '2021/09/25/21A05589/sg', 'D.M. 1 settembre 2021')
DM22 = a(GU + '2022/09/24/22A05437/sg', 'D.M. 15 settembre 2022')
DM23 = a(GU + '2023/09/11/23A04993/sg', 'D.M. 31 agosto 2023')
DM24 = a(GU + '2024/09/18/24A04853/sg', 'D.M. 13 settembre 2024')
DM25 = a(GU + '2025/08/18/25A04576/sg', 'D.M. 15 luglio 2025')
DM26 = a(GU + '2026/09/24/26A05078/sg', 'D.M. 22 settembre 2026')
DM2S = a(GU + '2021/10/04/21A05748/sg', 'D.M. 2 settembre 2021')
def dpr151(n): return nrm(f'presidente.repubblica:decreto:2011-08-01;151~art{n}', f'art. {n} D.P.R. 151/2011')
VF = 'https://www.vigilfuoco.it/sites/default/files/'
VFPAGE = a('https://www.vigilfuoco.it/servizi-le-aziende-e-i-professionisti/formazione-abilitazione-e-aggiornamento-addetti-antincendio-e-docentiformatori/dm-settembre-2021-e-decreto-controlli', 'pagina nazionale dei Vigili del fuoco sul decreto')
C14804 = a(VF + 'rules-docs/DCPREV_14804_del_06-10-2021_DM_1-09_2021_Primi_chiarimenti_.pdf', 'circolare DCPREV 14804 del 6 ottobre 2021')
C1823 = a(VF + '2025-06/Circolare%20DCPREV%20prot.%20n.%201823%20del%203-02-2025.pdf', 'circolare DCPREV 1823 del 3 febbraio 2025')
C14644 = a(VF + '2025-09/m_it.A8CF3D3.REGISTRO_UFFICIALE_U_.0014644.10-09-2025.pdf', 'circolare DCPREV 14644 del 10 settembre 2025')
C20188 = a(VF + '2026-09/Circolare%20DCPREV%20prot.%20n.%2020188%20del%2024-09-2026.pdf', 'circolare DCPREV 20188 del 24 settembre 2026')
C310 = a(VF + '2026-02/Chiarimento%20Prospetto%203.10.pdf', 'chiarimento dei Vigili del fuoco sul Prospetto 3.10')
GEM = gl('gestione-emergenze-antincendio-dm-2-settembre-2021', 'la nostra guida alla gestione delle emergenze (D.M. 2 settembre 2021)')
GDUV = gl('duvri-appalti-art-26', 'la nostra guida a DUVRI e appalti')
GIMP = gl('verifica-impianti-messa-a-terra-dpr-462', 'la nostra guida alla verifica degli impianti di messa a terra')

def f(label): return 'Fonti: ' + label + '.'
def rv(lo, hi): return f'oggi da {eur(riv(lo))} a {eur(riv(hi))} euro'

GUIDE = base('antincendio-controllo-manutenzione-dm-1-settembre-2021',
 title='Manutenzione antincendio: D.M. 1 settembre 2021 spiegato | Quickler',
 desc='Registro dei controlli, sorveglianza dei lavoratori, tecnici manutentori qualificati dal 25 settembre 2026 e regime transitorio fino al 31 marzo 2027: cosa chiede il D.M. 1 settembre 2021, cosa non dice sulle scadenze e quali sanzioni del D.Lgs. 81/2008 si collegano. Con esempio e 30 domande.',
 h1='Controllo e manutenzione dei presidi antincendio: cosa chiede il D.M. 1 settembre 2021, passo per passo.',
 lede='Estintori, idranti, porte tagliafuoco, impianti di rivelazione: il D.M. 1 settembre 2021 vi chiede di tenere un registro dei controlli, di far eseguire controlli periodici e manutenzione da un tecnico manutentore qualificato e di far sorvegliare i presidi ai vostri lavoratori. Dal 25 settembre 2026 la qualifica del tecnico è obbligatoria, con un regime transitorio che finisce al più tardi il 31 marzo 2027. Questa guida riporta, con l\'articolo accanto a ogni affermazione, cosa dicono il decreto, i cinque decreti che lo hanno modificato e gli articoli del D.Lgs. 81/2008 che stanno dietro. Il decreto non fissa scadenze in mesi, e noi non ne inventiamo. Dove un testo ufficiale non risponde, lo diciamo. Questa è una guida pratica, non una consulenza legale.',
 take=['Predisponete il registro dei controlli: un elenco di tutti i presidi, con controlli periodici e manutenzioni annotati e la fonte della cadenza di ciascuno.',
  'Chiedete al vostro manutentore l\'attestato di tecnico manutentore qualificato per ogni tipo di presidio, oppure la prova dell\'istanza presentata entro il 25 settembre 2026; nel secondo caso segnate in agenda il 31 marzo 2027.',
  'Fate scrivere nel rapporto di ogni intervento quale norma o manuale fissa la cadenza: il decreto non dà frequenze in mesi.',
  'Istruite i lavoratori che faranno la sorveglianza, date loro una lista di controllo e decidete ogni quanto la fanno.',
  'Tenete nello stesso registro anche luci di emergenza, uscite e segnaletica, che il decreto non elenca ma l\'art. 64 del D.Lgs. 81/2008 copre.',
  'Il giro di sorveglianza dei presidi potete farlo con Quickler su WhatsApp o Telegram.'],
 panels=[
  ('Cosa chiede la legge', p(
    'Il ' + DM + ' (Ministero dell\'interno di concerto con il Ministero del lavoro, Gazzetta Ufficiale n. 230 del 25 settembre 2021) stabilisce "i criteri generali per il controllo e la manutenzione degli impianti, delle attrezzature e degli altri sistemi di sicurezza antincendio" nei luoghi di lavoro, in attuazione dell\'' + d81(46, 'art. 46, comma 3, lettera a), punto 3, del D.Lgs. 81/2008') + ' (art. 2). Gli obblighi sono tre:'),
    ol(['<strong>Il registro dei controlli.</strong> "Il datore di lavoro deve predisporre un registro dei controlli" con i controlli periodici e gli interventi di manutenzione, "secondo le cadenze temporali indicate da disposizioni, norme e specifiche tecniche pertinenti, nazionali o internazionali, nonché dal manuale d\'uso e manutenzione". Il registro va "mantenuto costantemente aggiornato e disponibile per gli organi di controllo" (Allegato I, punto 1, comma 1).',
      '<strong>Controllo periodico e manutenzione da tecnici qualificati.</strong> Gli interventi e i controlli "sono eseguiti da tecnici manutentori qualificati" (art. 4, comma 1; Allegato I, punto 1, comma 2), secondo la regola dell\'arte, le norme tecniche applicabili e le istruzioni del fabbricante e dell\'installatore (art. 3, comma 1).',
      '<strong>La sorveglianza dei lavoratori.</strong> I presidi vanno "sorvegliati con regolarità dai lavoratori normalmente presenti, adeguatamente istruiti, mediante la predisposizione di idonee liste di controllo" (Allegato I, punto 2).']),
    p('Il decreto definisce i termini (art. 1, comma 1): la <strong>manutenzione</strong> è l\'intervento "finalizzato a mantenere in efficienza ed in buono stato" i presidi (lettera a); il <strong>controllo periodico</strong> è l\'insieme di operazioni "da effettuarsi con frequenza non superiore a quella indicata da disposizioni, norme, specifiche tecniche o manuali d\'uso e manutenzione per verificare la completa e corretta funzionalità" (lettera d); la <strong>sorveglianza</strong> è un insieme di controlli visivi, tra due controlli periodici, per verificare che i presidi siano nelle normali condizioni operative, fruibili e senza danni evidenti, e "può essere effettuata dai lavoratori normalmente presenti dopo aver ricevuto adeguate istruzioni" (lettera e).',
      'L\'applicazione delle norme tecniche volontarie (ISO, IEC, EN, CEI, UNI) "conferisce presunzione di conformità, ma rimane volontaria e non obbligatoria, a meno che non sia resa cogente da altre disposizioni" (art. 3, comma 2). Dietro il decreto stanno gli obblighi di legge del D.Lgs. 81/2008: idonee misure per prevenire gli incendi (' + d81(46) + ', comma 2), mezzi di estinzione idonei "anche agli impianti di estinzione fissi, manuali o automatici" (' + d81(43) + ', comma 1, lettera e-bis) e regolare manutenzione e controllo del funzionamento degli impianti e dispositivi di sicurezza (' + d81(64) + ', comma 1, lettere c ed e). La valutazione del rischio incendio sta nel vostro DVR: vedete ' + DVR + '.',
      f(DM + ', artt. 1 a 4 e Allegato I; ' + d81(43) + '; ' + d81(46) + '; ' + d81(64)))),
  ('Chi è obbligato', ul([
    '<strong>Il datore di lavoro.</strong> Predispone il registro (Allegato I, punto 1, comma 1) e "attua gli interventi" di controllo e manutenzione, "anche attraverso il modello di organizzazione e gestione di cui all\'articolo 30" del D.Lgs. 81/2008 (art. 3, comma 3). Il modello è facoltativo: il decreto dice "anche". L\'' + d81(30) + ' lo collega all\'esonero dalla responsabilità degli enti del D.Lgs. 231/2001.',
    '<strong>Il dirigente.</strong> Il decreto non lo nomina, ma risponde insieme al datore di lavoro delle sanzioni degli ' + d81(55, 'artt. 55') + ' e ' + d81(68, '68') + ' del D.Lgs. 81/2008 (vedete le sanzioni).',
    '<strong>Il tecnico manutentore qualificato.</strong> Persona fisica con i requisiti dell\'Allegato II (art. 1, comma 1, lettera b), che "ha la responsabilità dell\'esecuzione della corretta manutenzione" (Allegato II, punto 1, comma 1). Il testo non dice che debba essere esterno all\'azienda.',
    '<strong>I lavoratori normalmente presenti.</strong> Fanno la sorveglianza dopo adeguate istruzioni (art. 1, comma 1, lettera e). In ogni caso devono segnalare subito al datore di lavoro, al dirigente o al preposto le deficienze dei dispositivi di sicurezza e ogni condizione di pericolo, e non rimuovere né modificare senza autorizzazione i dispositivi di sicurezza, segnalazione o controllo (' + d81(20) + ', comma 2, lettere e ed f).']),
    p('Il decreto non ha soglie di lavoratori o di superficie e non distingue tra attività soggette ai controlli dei Vigili del fuoco e le altre (artt. 2 e 3). Secondo la ' + C14804 + ' sono esclusi dal decreto gli interventi di manutenzione straordinaria sugli impianti dell\'art. 1, comma 2, del D.M. 37/2008 (il D.M. 37/2008 non lo abbiamo riletto: lo riportiamo come lo dice la circolare).',
      f(DM + ', artt. 1, 3 e Allegati I e II; ' + d81(20) + '; ' + d81(30) + '; ' + C14804))),
  ('Ogni quanto: le scadenze', p(
    'Il decreto non contiene una tabella di scadenze in mesi. La frequenza del controllo periodico è quella "indicata da disposizioni, norme, specifiche tecniche o manuali d\'uso e manutenzione" (art. 1, comma 1, lettera d), e il registro segue "le cadenze temporali" di quelle fonti (Allegato I, punto 1, comma 1). Quello che il decreto fissa sono le date:'),
    ul(['<strong>25 settembre 2022:</strong> entrata in vigore del decreto, un anno dopo la pubblicazione (art. 6, comma 1; la data è confermata dalla ' + VFPAGE + ').',
      '<strong>25 settembre 2026:</strong> entrano in vigore le disposizioni dell\'art. 4 sui tecnici qualificati (art. 6, comma 1-bis). La data originaria era il 25 settembre 2023 (' + DM22 + ', art. 1), poi spostata al 2024 (' + DM23 + '), al 2025 (' + DM24 + ') e al 2026 (' + DM25 + ').',
      '<strong>Fino al 31 marzo 2027 al massimo:</strong> regime transitorio per chi aveva presentato istanza entro il 25 settembre 2026 (art. 6-bis, inserito dal ' + DM26 + ').',
      '<strong>"Con regolarità":</strong> la sorveglianza dei lavoratori, senza un intervallo (Allegato I, punto 2). L\'intervallo lo scegliete voi e lo scrivete nelle istruzioni.',
      '<strong>"Costantemente aggiornato":</strong> il registro, senza un numero di giorni (Allegato I, punto 1, comma 1).',
      '<strong>"Nel corso della sua attività":</strong> l\'aggiornamento del tecnico, senza una cadenza (Allegato II, punto 1, comma 7).']),
    p('Se due fonti danno cadenze diverse, il decreto non dice quale prevalga. Un consiglio pratico, non del decreto: applicate la cadenza più ravvicinata tra norma, manuale del fabbricante ed eventuali prescrizioni per la vostra attività, e scrivete nel registro quale fonte avete usato. Per le attività soggette ai Vigili del fuoco c\'è in più il rinnovo periodico di conformità antincendio, ogni cinque anni o dieci per alcune attività (' + dpr151(5) + '): è un obbligo diverso.',
      f(DM + ', art. 1, art. 6 e Allegati I e II; ' + DM22 + '; ' + DM23 + '; ' + DM24 + '; ' + DM25 + '; ' + DM26 + '; ' + VFPAGE + '; ' + dpr151(5)))),
  ('Le norme tecniche indicate dal decreto', p(
    'La tabella 1 dell\'Allegato I "indica alcune possibili norme e specifiche tecniche di riferimento" per controllo e manutenzione, "che integrano le disposizioni applicabili" (punto 1, comma 3). Le cadenze stanno dentro queste norme e nei manuali, non nel decreto. Le norme UNI sono a pagamento e non le abbiamo lette, quindi non riportiamo nessuna loro cadenza.'),
    table(['Presidio', 'Norme indicate'], [
      ['Estintori', 'UNI 9994-1'],
      ['Reti di idranti', 'UNI 10779, UNI EN 671-3, UNI EN 12845'],
      ['Sprinkler', 'UNI EN 12845'],
      ['Rivelazione e allarme incendio', 'UNI 11224'],
      ['Allarme vocale (EVAC)', 'UNI ISO 7240-19 o UNI CEN/TS 54-32'],
      ['Evacuazione fumo e calore', 'UNI 9494-3'],
      ['Pressione differenziale', 'UNI EN 12101-6'],
      ['Sistemi a polvere', 'UNI EN 12416-2'],
      ['Sistemi a schiuma', 'UNI EN 13565-2'],
      ['Spray ad acqua', 'UNI CEN/TS 14816'],
      ['Acqua nebulizzata', 'UNI EN 14972-1'],
      ['Aerosol condensato', 'UNI EN 15276-2'],
      ['Riduzione di ossigeno', 'UNI EN 16750'],
      ['Porte e finestre resistenti al fuoco', 'UNI 11473'],
      ['Estinguente gassoso', 'UNI 11280, serie UNI EN 15004']]),
    p('La tabella parla di "possibili" norme: non è un elenco completo dei presidi. Non vi compaiono le luci di emergenza, la segnaletica, i maniglioni antipanico e i gruppi elettrogeni, e nessun corso dell\'Allegato II li riguarda. Per questi resta l\'obbligo di regolare manutenzione e controllo del funzionamento dei dispositivi di sicurezza (' + d81(64) + ', comma 1, lettere c ed e) secondo il manuale del fabbricante. Se per loro serva il tecnico qualificato del decreto, il testo non lo dice.',
      f(DM + ', Allegato I, punto 1, comma 3, tabella 1; Allegato II, punto 3; ' + d81(64)))),
  ('Il tecnico manutentore qualificato', p(
    'La qualifica è della persona, per singola tipologia di presidio, e vale in tutta Italia (art. 1, comma 1, lettera b; art. 4, comma 3; Allegato II, punto 4, comma 2). La rilascia il Corpo nazionale dei vigili del fuoco dopo un esame (Allegato II, punto 1, comma 6). Le strade sono due:'),
    ul(['<strong>Corso ed esame completo.</strong> Corso teorico pratico presso un soggetto formatore, con docenti diplomati e almeno tre anni di esperienza documentata (Allegato II, punto 1, comma 3, e punto 2), poi l\'esame del punto 4.',
      '<strong>Esame senza corso per chi aveva già esperienza.</strong> Chi alla data di entrata in vigore del decreto svolgeva "attività di manutenzione o controllo periodico da almeno tre anni" è esonerato dal corso e accede a una valutazione con modalità semplificate decise dal direttore centrale dei Vigili del fuoco (Allegato II, punto 1, comma 5, e punto 4, comma 4, come sostituiti dal ' + DM24 + ', art. 2). La ' + VFPAGE + ' chiede tre anni di servizio prima del 25 settembre 2022, provati con un\'attestazione dell\'azienda.']),
    p('Durata minima dei corsi, teoria più pratica (Allegato II, Prospetti 3.1 a 3.13; Prospetti 3.8.1, 3.8.2 e 3.14 dal ' + DM22 + ', art. 2):'),
    table(['Presidio', 'Teoria', 'Pratica'], [
      ['Estintori', '8 ore', '4 ore'], ['Reti idranti', '10 ore', '6 ore'], ['Porte tagliafuoco', '8 ore', '4 ore'],
      ['Sprinkler', '24 ore', '8 ore'], ['Rivelazione e allarme', '16 ore', '8 ore'], ['Allarme vocale (EVAC)', '8 ore', '6 ore'],
      ['Estinguente gassoso', '24 ore', '16 ore'], ['Fumo e calore, naturale', '16 ore', '8 ore'], ['Fumo e calore, forzato', '16 ore', '8 ore'],
      ['Pressione differenziale', '16 ore', '8 ore'], ['Schiuma', '16 ore', '8 ore'], ['Aerosol condensato', '16 ore', '8 ore'],
      ['Riduzione di ossigeno', '16 ore', '8 ore'], ['Acqua nebulizzata', '16 ore', '8 ore'], ['Polvere', '16 ore', '8 ore']]),
    p('Il corso per la schiuma "può essere erogato solo dopo aver superato il corso per i Sistemi sprinkler" (Prospetto 3.10); secondo il ' + C310 + ' chi fa l\'esame completo deve presentare l\'attestato del corso sprinkler, chi fa l\'esame ridotto deve provare l\'esperienza sugli sprinkler. Il tecnico "deve mantenersi aggiornato sull\'evoluzione tecnica e normativa" (Allegato II, punto 1, comma 7): il testo non fissa una scadenza della qualifica né un corso di aggiornamento obbligatorio.',
      f(DM + ', art. 1, art. 4 e Allegato II; ' + DM22 + '; ' + DM24 + '; ' + VFPAGE + '; ' + C310))),
  ('L\'esame, la domanda e il regime transitorio', ul([
    '<strong>Le prove.</strong> Per ogni tipologia: curriculum documentato, prova scritta (almeno 20 domande a risposta chiusa con almeno tre risposte, una sola giusta, esclusi i vero o falso, oppure almeno 6 domande aperte), prova pratica su situazioni reali e prova orale (Allegato II, punto 4, comma 2).',
    '<strong>I punteggi.</strong> Fino a 10 punti per il curriculum, 20 per lo scritto, 50 per la pratica, 20 per l\'orale. Si supera con almeno 70 su 100 e con almeno la metà del massimo in ciascuna delle tre prove scritta, pratica e orale (punto 4, comma 3).',
    '<strong>La commissione.</strong> Nominata dal Direttore centrale o dal Direttore regionale dei Vigili del fuoco: un dirigente operativo come presidente, un ispettore o direttivo operativo, un ispettore o direttivo tecnico come segretario; si avvale di tecnici qualificati (punto 5, commi 2, 3 e 4).',
    '<strong>La domanda.</strong> Anche per più tipologie (punto 5, comma 7). Secondo la ' + VFPAGE + ' si presenta solo sul portale "Corpo Digitale" con SPID o CIE, con un pre-accordo con la sede d\'esame; la tariffa è di 116 euro per presidio più una marca da bollo da 16 euro per richiesta. Il decreto fissa la tariffa al doppio di quella del punto C dell\'allegato al D.M. 14 marzo 2012 (punto 5, comma 5-bis, aggiunto dal ' + DM24 + ').',
    '<strong>L\'attestato.</strong> Secondo la ' + C14644 + ' è rilasciato dal portale con un QR-code e il tecnico entra nell\'elenco pubblico dei manutentori qualificati. La ' + C1823 + ' assegna a ogni presidio un codice, da P.1 (estintori) a P.14 (polvere), riportato nel codice identificativo dell\'attestato.',
    '<strong>Il regime transitorio.</strong> "A decorrere dal 25 settembre 2026, i soggetti che entro tale data abbiano presentato regolare istanza per la valutazione dei requisiti stabiliti dal presente decreto, fino alla conclusione della valutazione e, in ogni caso, entro e non oltre il 31 marzo 2027, possono continuare a eseguire gli interventi di manutenzione e i controlli (...) rientranti nelle tipologie oggetto dell\'istanza" (art. 6-bis). Non è una proroga per tutti: vale solo per chi aveva presentato istanza entro il 25 settembre 2026, solo per quelle tipologie e mai oltre il 31 marzo 2027.',
    '<strong>Il Nulla Osta Transitorio non basta più.</strong> Il NOT veniva rilasciato in attesa dell\'esame. La ' + C14644 + ' ha stabilito che i NOT valgono "in ogni caso, non oltre il 25/09/2026". Oggi contano l\'attestato oppure, per il transitorio, la prova dell\'istanza presentata entro il 25 settembre 2026 per quella tipologia. La ' + C20188 + ' ha permesso, solo per le istanze inviate entro quella data, di allegare un impegno al posto del pre-accordo, ferma la data di invio.']),
    p(f(DM + ', art. 6-bis e Allegato II, punti 4 e 5; ' + DM24 + '; ' + DM26 + '; ' + VFPAGE + '; ' + C1823 + '; ' + C14644 + '; ' + C20188))),
  ('Il registro dei controlli e la sorveglianza', p(
    'Il decreto non dà un modello di registro e non chiede la carta: parla di interventi "eseguiti e registrati" (art. 3, comma 1) e, per il tecnico, di registrazioni "su supporto cartaceo o digitale" (Allegato II, Prospetto 1). Se lo tenete in digitale, per prudenza applicate le regole dell\'' + d81(53) + ' sulla documentazione elettronica: accesso solo a persone abilitate dal datore di lavoro, modifiche tracciabili e solo aggiuntive, possibilità di stampa, copia su almeno due supporti distinti (comma 2). Una traccia di contenuto, che il decreto non impone:'),
    ul(['ogni presidio con tipo, numero interno e posizione;',
      'la fonte della cadenza (norma ed edizione, oppure manuale del fabbricante) e la data in cui l\'avete verificata;',
      'per ogni intervento: data, tipo (controllo periodico o manutenzione), esito, anomalie e come sono state chiuse, nome del tecnico, codice del suo attestato o estremi dell\'istanza, firma;',
      'le sorveglianze dei lavoratori, con data, nome, esito e segnalazioni;',
      'la data del prossimo controllo e i documenti collegati (manuali, rapporti, dichiarazioni).']),
    p('La sorveglianza è fatta "con regolarità" dai lavoratori "normalmente presenti", "adeguatamente istruiti", con "idonee liste di controllo" (Allegato I, punto 2). È solo visiva e non sostituisce il controllo periodico, che si fa "oltre" (stesso punto). Le istruzioni vanno date prima (art. 1, comma 1, lettera e); il decreto non fissa ore né un corso, quindi tenete traccia di chi avete istruito, quando e su cosa. Voci tipiche di una lista, da adattare ai vostri presidi: estintore al suo posto, accessibile, segnalato, con sigillo e indicatore di pressione in ordine; idrante non ostruito; porta tagliafuoco che si chiude da sola e non è bloccata aperta; uscita di emergenza sgombra; centrale di rivelazione senza segnalazioni di guasto; luci di emergenza integre.',
      f(DM + ', art. 1, art. 3, Allegato I e Allegato II, Prospetto 1; ' + d81(53)))),
  ('Chi è competente a fare cosa', table(['Attività', 'Chi la fa'], [
    ['Sorveglianza visiva', 'Lavoratori presenti, istruiti, con lista'],
    ['Controllo periodico', 'Tecnico qualificato per quel presidio'],
    ['Manutenzione e riparazione', 'Tecnico qualificato per quel presidio'],
    ['Registro dei controlli', 'Lo predispone il datore di lavoro'],
    ['Qualifica del tecnico', 'Commissione dei Vigili del fuoco']]),
    p('Cambiare una molla o un chiudiporta è manutenzione, non sorveglianza: i corsi per le porte comprendono "i componenti e gli accessori delle porte tra cui molle, serrature, chiudiporta; la sostituzione dei componenti" (Allegato II, Prospetto 3.3). Il decreto non elenca nel dettaglio cosa può fare un lavoratore oltre all\'occhiata; un criterio prudente, nostro: se bisogna provare la funzione, smontare, sostituire o riparare, è lavoro del tecnico qualificato. Se il datore di lavoro o un dipendente ha la qualifica per quel presidio, il testo non gli vieta di operare sui presidi dell\'azienda, ma non lo dice nemmeno in modo espresso.',
      f(DM + ', art. 1, art. 4, Allegato I e Allegato II'))),
  ('Esempio pratico', p(
    'Esempio inventato. "Studio Verdi Servizi" è un ufficio con magazzino e 12 lavoratori, non soggetto ai controlli dei Vigili del fuoco (ipotesi dell\'esempio). Ha 8 estintori, 5 naspi, 4 porte tagliafuoco, un impianto di rivelazione e 18 luci di emergenza: 36 presidi in tutto. Le date sono calcolate a partire da quelle indicate.'),
    ul(['<strong>Inventario:</strong> una scheda per ciascuno dei 36 presidi, con posizione e fonte della cadenza copiata dal manuale e dal rapporto del tecnico.',
      '<strong>Il fornitore:</strong> la ditta mostra gli attestati per estintori, idranti e porte (P.1, P.2, P.3); per la rivelazione (P.5) solo la ricevuta di un\'istanza di giovedì 24 settembre 2026, cioè entro il termine di venerdì 25 settembre. Per la rivelazione può quindi continuare fino alla fine della valutazione e non oltre mercoledì 31 marzo 2027 (art. 6-bis). L\'azienda lo scrive nel registro e chiede l\'attestato a inizio marzo; se non arriva, da giovedì 1 aprile 2027 incarica un tecnico qualificato P.5.',
      '<strong>Luci di emergenza:</strong> non sono nella tabella 1 e non hanno un corso dedicato; l\'azienda le tiene nel registro e le fa controllare secondo il manuale (' + d81(64) + ', comma 1, lettere c ed e).',
      '<strong>Sorveglianza:</strong> l\'azienda sceglie un giro mensile, il primo lunedì del mese (è una sua scelta, il decreto dice solo "con regolarità"). Due lavoratori istruiti, una lista di 36 voci: 432 voci l\'anno.',
      '<strong>Un\'anomalia:</strong> durante il giro un lavoratore trova una porta tagliafuoco bloccata aperta con un cuneo e lo segnala subito (' + d81(20) + ', comma 2, lettera e). Si toglie il cuneo e si annota; se il chiudiporta è rotto, lo sostituisce il tecnico qualificato per le porte e il rapporto va nel registro.']),
    p(f(DM + ', art. 6-bis; ' + d81(20) + '; ' + d81(64)))),
  ('Piccole imprese', p(
    'Il decreto non prevede soglie né esenzioni per dimensione (artt. 3 e 4, Allegato I): anche l\'ufficio con un solo estintore deve tenere il registro, far eseguire controllo e manutenzione da un tecnico qualificato e far fare la sorveglianza. Il registro può essere semplice, una scheda per presidio e un foglio per la sorveglianza.',
    'Se i locali sono in affitto o in un condominio, il decreto non dice come si divide l\'obbligo tra voi, il proprietario e il condominio, per esempio per un impianto di rivelazione comune. Chiaritelo per iscritto; registro, sorveglianza e presidi dei vostri locali vanno comunque gestiti. Quando la ditta di manutenzione lavora nei vostri locali vale anche l\'art. 26 del D.Lgs. 81/2008: vedete ' + GDUV + '.',
    'Se il vostro manutentore è un artigiano che lavora da solo, può essere lui il tecnico qualificato: la qualifica è della persona fisica, per ogni tipologia (art. 1, comma 1, lettera b; Allegato II, punto 5, comma 7).',
    f(DM + ', artt. 1, 3, 4 e Allegati I e II'))),
  ('Cosa controllano gli organi di vigilanza', p(
    'Il decreto non elenca i controlli. Per l\'' + d81(46) + ', comma 6, la prevenzione incendi, per disciplina e controllo, fa capo agli organi del Dipartimento dei vigili del fuoco, ferme le competenze di vigilanza dell\'art. 13 del D.Lgs. 81/2008. Preparatevi su quello che i testi chiedono:'),
    ul(['il registro esiste, è aggiornato e si mostra subito (Allegato I, punto 1, comma 1);',
      'le annotazioni rispettano le cadenze della fonte che avete indicato;',
      'chi ha fatto controlli e manutenzione era qualificato per quel presidio, o aveva presentato istanza entro il 25 settembre 2026 (art. 4; art. 6-bis);',
      'ci sono le liste di sorveglianza e la prova delle istruzioni (Allegato I, punto 2);',
      'i presidi sono al loro posto e funzionano, le uscite sono sgombre e i difetti sono eliminati "quanto più rapidamente possibile" (' + d81(64) + ', comma 1, lettere b, c ed e).']),
    p('Per le attività soggette ai Vigili del fuoco valgono anche la SCIA prima dell\'esercizio e le visite tecniche del Comando entro sessanta giorni (' + dpr151(4) + ', commi 1, 2 e 3) e il rinnovo periodico di conformità (' + dpr151(5) + '). Sono obblighi distinti dal registro.',
      f(DM + ', art. 4, art. 6-bis e Allegato I; ' + d81(46) + '; ' + d81(64) + '; ' + dpr151(4) + '; ' + dpr151(5)))),
  ('Conservazione e aggiornamento', ul([
    'Il decreto non fissa un numero di anni di conservazione: dice che il registro va tenuto "costantemente aggiornato e disponibile per gli organi di controllo" (Allegato I, punto 1, comma 1). Un consiglio: non buttate le schede dei presidi sostituiti.',
    'Aggiornatelo dopo ogni controllo, intervento, sorveglianza o anomalia, e quando cambiano un presidio, il tecnico, la sua qualifica o la norma che applicate.',
    'In digitale, custodite i dati nel rispetto della normativa sulla protezione dei dati personali (' + d81(53) + ', comma 4).']),
    p(f(DM + ', Allegato I; ' + d81(53)))),
  ('Sanzioni', p(
    'Il D.M. 1 settembre 2021 non contiene sanzioni: nessuno dei suoi articoli, compreso il 6-bis, ne prevede, e non richiama le norme sanzionatorie. Le sanzioni collegate stanno nel D.Lgs. 81/2008:'),
    ul(['<strong>Idonee misure per prevenire gli incendi (art. 46, comma 2) e mezzi di estinzione idonei, anche impianti fissi (art. 43, comma 1, lettera e-bis):</strong> datore di lavoro e dirigente, arresto da due a quattro mesi o ammenda da 1.200 a 5.200 euro (' + d81(55) + ', comma 5, lettera c); ' + rv(1200, 5200) + '. La stessa lettera copre l\'art. 43, comma 1, lettera d (interventi e istruzioni per il pericolo grave e immediato).',
      '<strong>Rapporti con i servizi pubblici, designazione degli addetti, informazione dei lavoratori e altre misure dell\'art. 43, comma 1, lettere a, b, c ed e, e comma 4:</strong> datore di lavoro e dirigente, arresto da due a quattro mesi o ammenda da 750 a 4.000 euro (art. 55, comma 5, lettera a); ' + rv(750, 4000) + '.',
      '<strong>Regolare manutenzione di luoghi, impianti e dispositivi, controllo del funzionamento dei dispositivi di sicurezza, uscite sgombre (art. 64, comma 1):</strong> datore di lavoro e dirigente, arresto da due a quattro mesi o ammenda da 1.000 a 4.800 euro (' + d81(68) + ', comma 1, lettera b); ' + rv(1000, 4800) + '.',
      '<strong>Lavoratori (art. 20, comma 2, lettere da b a i, tra cui segnalare le deficienze e non rimuovere i dispositivi di sicurezza):</strong> arresto fino a un mese o ammenda da 200 a 600 euro (' + d81(59) + ', comma 1, lettera a); ' + rv(200, 600) + '.']),
    p(RIVAL,
      'Nessun articolo letto punisce espressamente "registro mancante" o "tecnico non qualificato": il collegamento passa dagli artt. 46, 43 e 64 ed è una lettura sistematica, che in concreto fa l\'organo di vigilanza e, alla fine, il giudice. Non contate sul fatto che "il decreto non ha sanzioni". Il raddoppio per più di cinque lavoratori coinvolti (art. 55, comma 6-bis) vale solo per l\'art. 18, comma 1, lettera g, e l\'art. 37: non per queste violazioni. Per le contravvenzioni punite con arresto o ammenda si applica la procedura di prescrizione del D.Lgs. 758/1994 (' + d81(301) + ').',
      f(d81(20) + '; ' + d81(43) + '; ' + d81(46) + '; ' + d81(55) + '; ' + d81(59) + '; ' + d81(64) + '; ' + d81(68) + '; ' + d81(301) + '; ' + d81(306)))),
  ('Errori frequenti', ol([
    'Credere che il decreto dica ogni quanti mesi si controlla un estintore: rinvia a norme, manuali e altre disposizioni (art. 1, comma 1, lettera d; Allegato I, punto 1).',
    'Tenere come "registro" una cartella di fatture e rapporti sparsi: il registro va predisposto e tenuto costantemente aggiornato (Allegato I, punto 1, comma 1).',
    'Non chiedere l\'attestato per il presidio specifico: la qualifica è per tipologia (Allegato II, punto 4, comma 2).',
    'Leggere il 31 marzo 2027 come una proroga per tutti: vale solo per chi aveva presentato istanza entro il 25 settembre 2026, per quelle tipologie (art. 6-bis).',
    'Accettare un Nulla Osta Transitorio come prova di qualifica: secondo la ' + C14644 + ' i NOT valgono al massimo fino al 25 settembre 2026.',
    'Far fare la sorveglianza senza istruzioni o senza lista di controllo (art. 1, comma 1, lettera e; Allegato I, punto 2).',
    'Confondere sorveglianza (visiva, dei lavoratori) e controllo periodico (funzionale, del tecnico) (art. 1, comma 1, lettere d ed e).',
    'Dimenticare luci di emergenza, uscite e segnaletica perché non sono nella tabella 1: restano coperte dall\'' + d81(64) + '.',
    'Confondere questo decreto con il ' + DM2S + ', che riguarda la gestione delle emergenze e gli addetti antincendio.',
    'Citare il D.M. 10 marzo 1998 per la manutenzione: il suo art. 4 e l\'Allegato VI sono abrogati (art. 5).',
    'Pensare che SCIA e rinnovo dei Vigili del fuoco sostituiscano il registro: sono obblighi distinti (' + dpr151(4) + '; ' + dpr151(5) + ').'])),
  ('Norme collegate', ul([
    '<strong>D.M. 10 marzo 1998.</strong> Il ' + DM + ' ne abroga l\'art. 3, comma 1, lettera e), l\'art. 4 e l\'Allegato VI (art. 5); il ' + DM2S + ' ne abroga l\'art. 3, comma 1, lettera f) e gli artt. 5, 6 e 7 (art. 7, comma 3). Che cosa ne resti oggi non lo abbiamo verificato.',
    '<strong>D.M. 2 settembre 2021.</strong> Gestione dei luoghi di lavoro in esercizio e in emergenza e addetti antincendio: vedete ' + GEM + '.',
    '<strong>D.P.R. 151/2011.</strong> Per le attività soggette ai Vigili del fuoco: SCIA prima dell\'esercizio, nuove procedure se cambiano lavorazioni, strutture o condizioni di sicurezza (' + dpr151(4) + ', commi 1 e 6), rinnovo ogni cinque anni, dieci per le attività n. 6, 7, 8, 64, 71, 72 e 77 dell\'Allegato I (' + dpr151(5) + ').',
    '<strong>D.Lgs. 81/2008.</strong> ' + d81(18, 'Art. 18, comma 1, lettera t') + ' (misure di prevenzione incendi ed evacuazione), ' + d81(43, 'art. 43') + ' (emergenze), ' + d81(46, 'art. 46') + ' (prevenzione incendi), ' + d81(64, 'art. 64') + ' (manutenzione dei luoghi e dei dispositivi di sicurezza).',
    '<strong>Le nostre guide collegate.</strong> ' + DVR + ' per la valutazione del rischio incendio, ' + GDUV + ' per la ditta di manutenzione nei vostri locali, ' + GIMP + ' per l\'impianto elettrico.'])),
  ('Fare il giro dal telefono con Quickler', p(
    'Il controllo periodico lo fa il tecnico, ma la sorveglianza e il registro toccano a voi: passare davanti a ogni estintore, porta e idrante con la lista, annotare cosa non va, ricordarsi le scadenze e chi le segue. Con Quickler fate il giro con il telefono e rispondete alle domande della vostra lista su WhatsApp o Telegram, con un messaggio vocale, un testo o una foto. Il resoconto arriva nel vostro formato, in PDF o Word, con le foto al posto giusto.',
    'Una lista di partenza per il giro:'),
    ol(['Estintori: al loro posto, accessibili, segnalati, sigillo e indicatore di pressione in ordine, cartellino leggibile?',
      'Idranti e naspi: cassetta integra, non ostruiti, lancia e tubazione presenti?',
      'Porte tagliafuoco: si chiudono da sole, nessuna bloccata aperta, nessun danno?',
      'Uscite e vie di esodo: sgombre, apribili, segnaletica visibile?',
      'Centrale di rivelazione: nessuna segnalazione di guasto o esclusione?',
      'Luci di emergenza: integre, non coperte, spia accesa?',
      'Anomalie: foto, descrizione, a chi è stata segnalata e quando.',
      'Ultimo controllo periodico del tecnico e prossima scadenza per ogni tipo di presidio.',
      'Il tecnico ha l\'attestato per quel presidio, o è in regime transitorio fino al 31 marzo 2027 al massimo?']),
    p('Quickler non inventa ciò che non è stato detto. Chi fa il giro non deve installare nessuna nuova app. Ogni modifica che fate nel resoconto compare anche nei download.',
      PRICE)),
  ('Cosa Quickler non fa', p(
    'Quickler non è un tecnico manutentore qualificato e non sostituisce il controllo periodico né la manutenzione dei presidi, che il decreto riserva ai tecnici qualificati. Non verifica le qualifiche del vostro fornitore, non sceglie per voi le cadenze delle norme UNI e non presenta nulla ai Vigili del fuoco. Vi aiuta a fare e documentare la sorveglianza dei lavoratori e a tenere ordinato quello che va nel registro, senza riscrivere quello che avete già detto e fotografato durante il giro.')),
 ],
 faq=[
  ('Che cos\'è il D.M. 1 settembre 2021?', 'È il decreto del Ministero dell\'interno, di concerto con il Ministero del lavoro, con i criteri generali per il controllo e la manutenzione di impianti, attrezzature e altri sistemi di sicurezza antincendio nei luoghi di lavoro, in attuazione dell\'' + d81(46, 'art. 46, comma 3') + ' del D.Lgs. 81/2008 (art. 2; ' + DM + ').'),
  ('Si applica a tutte le aziende?', 'Il testo non prevede soglie di lavoratori o di superficie: vale nei luoghi di lavoro dove ci sono presidi antincendio (artt. 2 e 3). Anche un piccolo ufficio con un estintore è coinvolto.'),
  ('Da quando è in vigore?', 'Dal 25 settembre 2022, un anno dopo la pubblicazione (art. 6, comma 1). Le disposizioni sui tecnici qualificati valgono dal 25 settembre 2026 (art. 6, comma 1-bis, come modificato dal ' + DM25 + ').'),
  ('Il registro dei controlli è obbligatorio?', 'Sì: "Il datore di lavoro deve predisporre un registro dei controlli", da tenere "costantemente aggiornato e disponibile per gli organi di controllo" (Allegato I, punto 1, comma 1).'),
  ('Il registro può essere digitale?', 'Il decreto non impone un formato e parla di registrazioni "su supporto cartaceo o digitale" (Allegato II, Prospetto 1). In digitale, per prudenza applicate le regole dell\'' + d81(53) + ', comma 2.'),
  ('Esiste un modello ufficiale di registro?', 'No, il decreto non ne dà uno. Deve contenere controlli periodici e manutenzioni secondo le cadenze delle fonti tecniche (Allegato I, punto 1, comma 1); il resto lo organizzate voi.'),
  ('Ogni quanto si controlla un estintore?', 'Il decreto non lo dice: rinvia alla norma UNI 9994-1 e al manuale del fabbricante (Allegato I, tabella 1; art. 1, comma 1, lettera d). Fatevi scrivere dal tecnico la cadenza e la fonte.'),
  ('Ogni quanto vanno controllate porte tagliafuoco e impianti di rivelazione?', 'Anche qui il decreto non fissa mesi: indica la UNI 11473 per le porte e la UNI 11224 per la rivelazione e allarme (Allegato I, tabella 1), oltre ai manuali.'),
  ('Dal 25 settembre 2026 serve per forza un tecnico qualificato?', 'Sì, per controllo periodico e manutenzione (art. 4, comma 1; Allegato I, punto 1, comma 2; art. 6, comma 1-bis), salvo il regime transitorio dell\'art. 6-bis.'),
  ('Che cosa prevede il regime transitorio?', 'Chi entro il 25 settembre 2026 aveva presentato regolare istanza di valutazione può continuare a lavorare sulle tipologie dell\'istanza fino alla conclusione della valutazione e comunque non oltre il 31 marzo 2027 (art. 6-bis, inserito dal ' + DM26 + ').'),
  ('Il 31 marzo 2027 è una proroga per tutti?', 'No. Vale solo per chi aveva presentato istanza entro il 25 settembre 2026 e solo per le tipologie indicate (art. 6-bis).'),
  ('Il mio manutentore ha un Nulla Osta Transitorio: basta?', 'No. Secondo la ' + C14644 + ' i NOT valgono al massimo fino al 25 settembre 2026. Chiedete l\'attestato di qualificazione o la prova dell\'istanza presentata entro il 25 settembre 2026 per quella tipologia (art. 6-bis).'),
  ('Come verifico che il tecnico sia qualificato?', 'Chiedete l\'attestato per ogni tipo di presidio, con il codice P.1, P.2 e così via (' + C1823 + '), e controllate l\'elenco pubblico dei manutentori qualificati nel portale dei Vigili del fuoco (' + C14644 + ').'),
  ('Chi rilascia la qualifica?', 'Il Corpo nazionale dei vigili del fuoco, dopo l\'esame davanti a una commissione (Allegato II, punto 1, comma 6, e punto 5). Vale su tutto il territorio nazionale (art. 4, comma 3).'),
  ('Come si diventa tecnico manutentore qualificato?', 'Con un corso presso un soggetto formatore e l\'esame, oppure senza corso, con valutazione semplificata, se alla data di entrata in vigore del decreto si svolgeva da almeno tre anni manutenzione o controllo periodico (Allegato II, punto 1, commi 3 a 5, come modificati dal ' + DM24 + ').'),
  ('Quante ore dura il corso?', 'Dipende dal presidio: 8 ore di teoria e 4 di pratica per estintori e porte, 10 e 6 per gli idranti, 16 e 8 per la rivelazione, 24 e 8 per gli sprinkler, 24 e 16 per i sistemi a gas (Allegato II, Prospetti 3.1 a 3.14).'),
  ('Come funziona l\'esame?', 'Curriculum fino a 10 punti, scritto fino a 20, pratica fino a 50, orale fino a 20; si supera con almeno 70 su 100 e almeno la metà del massimo nello scritto, nella pratica e nell\'orale (Allegato II, punto 4, commi 2 e 3).'),
  ('Quanto costa l\'esame?', 'Secondo la ' + VFPAGE + ', 116 euro per presidio più una marca da bollo da 16 euro per richiesta. Il decreto fissa la tariffa al doppio di quella del punto C dell\'allegato al D.M. 14 marzo 2012 (Allegato II, punto 5, comma 5-bis).'),
  ('La qualifica scade?', 'Il testo non fissa una scadenza né un corso di aggiornamento obbligatorio: il tecnico "deve mantenersi aggiornato sull\'evoluzione tecnica e normativa" (Allegato II, punto 1, comma 7).'),
  ('Chi è qualificato per gli estintori può fare anche le porte?', 'No: la valutazione e la qualifica sono per tipologia di presidio (Allegato II, punto 4, comma 2; punto 5, comma 7). Si possono chiedere più tipologie nella stessa domanda.'),
  ('Chi fa la sorveglianza e ogni quanto?', 'I lavoratori normalmente presenti, adeguatamente istruiti, con liste di controllo, "con regolarità" (art. 1, comma 1, lettera e; Allegato I, punto 2). L\'intervallo non è fissato: lo decidete voi e lo scrivete nelle istruzioni.'),
  ('La sorveglianza sostituisce il controllo del tecnico?', 'No. È un controllo visivo che si fa "oltre all\'attività di controllo periodico e alla manutenzione" (Allegato I, punto 2).'),
  ('Il datore di lavoro può fare i controlli da solo?', 'La sorveglianza visiva sì, se istruito. Il controllo periodico e la manutenzione solo se ha la qualifica per quel presidio: il testo non lo esclude, ma non lo dice in modo espresso (art. 4, comma 1; art. 1, comma 1, lettera e).'),
  ('Le norme UNI sono obbligatorie?', 'Sono volontarie, salvo che altre disposizioni le rendano cogenti, e chi le applica è presunto conforme (art. 3, comma 2). Il decreto chiede comunque di lavorare "secondo la regola dell\'arte, in accordo alle norme tecniche applicabili" (art. 3, comma 1).'),
  ('Le luci di emergenza rientrano nel decreto?', 'Non sono nella tabella 1 né tra i corsi dell\'Allegato II. Vanno comunque mantenute e controllate come dispositivi di sicurezza (' + d81(64) + ', comma 1, lettere c ed e). Se serva il tecnico qualificato il testo non lo dice.'),
  ('Quali sanzioni rischio?', 'Il decreto non ne ha. Per l\'art. 46, comma 2, e l\'art. 43, comma 1, lettera e-bis, del D.Lgs. 81/2008 arresto da due a quattro mesi o ammenda da 1.200 a 5.200 euro (' + d81(55) + ', comma 5, lettera c); per l\'art. 64, comma 1, ammenda da 1.000 a 4.800 euro in alternativa all\'arresto (' + d81(68) + ', comma 1, lettera b); ' + RIVAL_SHORT + '.'),
  ('Rischiano qualcosa anche i lavoratori?', 'Sì: per la violazione dell\'art. 20, comma 2, lettere da b a i (per esempio non segnalare le deficienze dei dispositivi di sicurezza o rimuoverli), arresto fino a un mese o ammenda da 200 a 600 euro (' + d81(59) + ', comma 1, lettera a; ' + RIVAL_SHORT + ').'),
  ('Il decreto sostituisce SCIA e rinnovo dei Vigili del fuoco?', 'No. SCIA (' + dpr151(4) + ') e rinnovo periodico di conformità antincendio (' + dpr151(5) + ') riguardano le attività soggette; il D.M. 1 settembre 2021 riguarda come si controllano e si mantengono i presidi.'),
  ('Che differenza c\'è con il D.M. 2 settembre 2021?', 'Il D.M. 1 settembre 2021 riguarda i presidi; il ' + DM2S + ' la gestione delle emergenze e gli addetti antincendio. Vedete ' + GEM + '.'),
  ('I locali sono in affitto: chi deve occuparsene?', 'Il decreto non ripartisce l\'obbligo tra datore di lavoro, proprietario e condominio: chiaritelo per iscritto. Registro, sorveglianza e presidi dei vostri locali vanno comunque gestiti (Allegato I).'),
  ('Posso fare il giro di sorveglianza su WhatsApp o Telegram?', 'Sì. Con Quickler rispondete alle domande della lista su WhatsApp o Telegram, con voce, testo o foto, e ricevete il resoconto nel vostro formato in PDF o Word. Non sostituisce il controllo periodico né la manutenzione del tecnico qualificato.'),
  ('Quanto costa Quickler?', PRICE),
 ])

# problem/solve (17 Dec 2026): Philip 11:52 and 12:10, every guide explains how Quickler solves the issue.
GUIDE['problem'] = {"eyebrow": "Il problema", "heading": "Un registro dei controlli sempre aggiornato, con la fonte di ogni cadenza", "html": "<p>Il D.M. 1 settembre 2021 chiede un registro dei controlli «costantemente aggiornato e disponibile per gli organi di controllo» (Allegato I, punto 1, comma 1). Non dà frequenze in mesi: la cadenza è quella «indicata da disposizioni, norme, specifiche tecniche o manuali d'uso e manutenzione» (art. 1, comma 1, lettera d). Il lavoro è tenere insieme, per ogni presidio, il giro di sorveglianza, gli interventi del tecnico e la fonte della cadenza.</p>"}
GUIDE['solve'] = {"eyebrow": "Come lo risolve Quickler", "heading": "Sorveglianza dei presidi e registro dei controlli nello stesso posto", "html": "<ol><li><strong>Preparate il Check una volta sola.</strong> Costruitelo dalla vostra lista dei presidi o dal registro attuale. Domande: presidio e posizione, fonte della cadenza (norma o manuale), esito della sorveglianza, data dell'ultimo intervento del tecnico qualificato, anomalie (Sì o No).</li><li><strong>Inviatelo alla persona giusta.</strong> Inviatelo ora ai lavoratori istruiti per la sorveglianza, oppure ripetetelo nei giorni che scegliete, secondo la frequenza che avete deciso. Chi non ha risposto viene sollecitato su WhatsApp, e i vostri responsabili ricevono un'e-mail quando parte il sollecito.</li><li><strong>La persona sul posto risponde su WhatsApp o Telegram.</strong> Passa davanti a estintori, porte e idranti e risponde con un messaggio vocale, un testo o una foto per ciascun presidio. Dopo ogni messaggio Quickler mostra ciò che non ha ancora detto. Nulla viene archiviato finché non dice «Fatto».</li><li><strong>Il Registro conserva le risposte.</strong> Ogni risposta resta con la sua foto, chi l'ha data e quando. Un «Sì» su «anomalie» può andare nell'Elenco da fare secondo la regola che stabilite voi, e la cronologia delle modifiche resta.</li><li><strong>Consegnatelo.</strong> Condividete il Link, che si apre senza accesso, oppure scaricate il Registro in PDF o Word, o in foglio di calcolo, da tenere con il registro dei controlli.</li></ol><p>Ciò che fa risparmiare è la stesura. Un cliente ha misurato la propria dopo una visita in cantiere: da 1 a 2 ore alla scrivania a 12-22 minuti per controllare e inviare. Quickler registra ciò che il vostro team gli dice. Non è un tecnico manutentore qualificato, non sostituisce il controllo periodico né la manutenzione, non sceglie per voi le cadenze delle norme e non presenta nulla ai Vigili del fuoco.</p>"}
