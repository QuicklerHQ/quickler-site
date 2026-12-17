# Italian law guide: movimentazione manuale dei carichi (D.Lgs. 81/2008, artt. 167-171, Allegato XXXIII), batch 4, 5 Dec 2026.
# Reviewed note: areas/website/country-notes/it-movimentazione-manuale-dei-carichi-art-167-171.md, review log it-l4-review-mmc.md.
# Sources (read 5 Dec 2026 per the log): D.Lgs. 81/2008 vigente on Normattiva (act updated 14/11/2026) artt. 18, 25, 28, 29, 37, 41, 55, 167-171, 301, 306
# and Allegato XXXIII (also G.U. S.O. 142/L pp. 203-204); D.Lgs. 151/2001 artt. 6, 7, 11, 12 and Allegato A; L. 977/1967 art. 6 and Allegato I;
# D.Lgs. 758/1994 artt. 20, 21, 24; INL notes 724 and 1201 of 2023. ISO 11228 not read.
# Sanction amounts: D.Lgs. 81/2008 through riv() (base printed, revalued pair computed; each pair matched to a row of the 1201 table by the gate).
# D.Lgs. 151/2001 art. 7 c.7 printed as written (arresto), never riv().
from decimal import Decimal as _D, ROUND_HALF_UP as _H
from country_guides_it_common import base, d81, nrm, gl, il, DVR, PRICE, RIVAL, RIVAL_SHORT, INL724, INL1201, riv, eur, table, ul, ol, a
from country_guides_it_common import p as _p
def p(*ps): return _p(*[x for x in ps if x])

def bs(lo, hi): return f'da {eur(lo)} a {eur(hi)} euro'
def rv(lo, hi): return f'da {eur(riv(lo))} a {eur(riv(hi))} euro'
def q4(hi): return eur((riv(hi) / 4).quantize(_D('0.01'), _H))

ALL33 = nrm('stato:decreto.legislativo:2008-04-09;81', 'Allegato XXXIII (albero dell\'atto su Normattiva)')
ALL33G = a('https://www.gazzettaufficiale.it/eli/gu/2009/08/05/180/so/142/sg/pdf', 'Gazzetta Ufficiale, S.O. n. 142/L alla G.U. n. 180 del 5 agosto 2009')
def d151(n, label=None): return nrm(f'stato:decreto.legislativo:2001-03-26;151~art{n}', label or f'art. {n} D.Lgs. 151/2001')
D977 = nrm('stato:legge:1967-10-17;977~art6', 'art. 6 L. 977/1967')
D758 = nrm('stato:decreto.legislativo:1994-12-19;758~art20', 'artt. 20, 21 e 24 D.Lgs. 758/1994')
GFOR = gl('formazione-sicurezza-lavoratori-art-37', 'la nostra guida alla formazione dei lavoratori')
GSAN = gl('sorveglianza-sanitaria-medico-competente-art-41', 'la nostra guida alla sorveglianza sanitaria')
GDPI = gl('dpi-dispositivi-protezione-individuale-art-74-79', 'la nostra guida ai DPI')
GATT = gl('verifiche-attrezzature-di-lavoro-art-71', 'la nostra guida ai controlli delle attrezzature di lavoro')
GCAR = gl('abilitazione-operatori-carrelli-elevatori-accordo-stato-regioni', 'la nostra guida all\'abilitazione degli operatori di carrelli elevatori')
GRUM = gl('rumore-e-vibrazioni-art-187-205', 'la nostra guida a rumore e vibrazioni')
GVDT = gl('videoterminali-art-172-178', 'la nostra guida ai videoterminali')
GRIF = gl('rifiuti-registro-carico-scarico-fir-rentri', 'la nostra guida ai rifiuti')

GUIDE = base('movimentazione-manuale-dei-carichi-art-167-171',
 title='Movimentazione manuale dei carichi: obblighi e sanzioni, art. 167-171 D.Lgs. 81/2008 | Quickler',
 desc='Sollevare, spingere, tirare e portare carichi: quando c\'è rischio, cosa dice l\'Allegato XXXIII, norme ISO 11228, formazione e addestramento, sorveglianza sanitaria, divieti per le lavoratrici in gravidanza e sanzioni.',
 h1='Movimentazione manuale dei carichi: cosa chiede la legge, senza un peso massimo in chilogrammi.',
 lede='Scaricare pacchi, portare sacchi, spingere un carrello: se un lavoratore lo fa a mano, il Titolo VI del D.Lgs. 81/2008 chiede di provare prima a evitarlo, poi di valutare e ridurre il rischio, informare, formare, addestrare e, se serve, avviare la sorveglianza sanitaria. Questa guida spiega, con l\'articolo accanto a ogni affermazione, cosa dicono gli articoli 167-170 e l\'Allegato XXXIII, e dice chiaramente cosa la legge non scrive: un peso massimo in chilogrammi. Non è una consulenza legale: stato della verifica 5 dicembre 2026.',
 take=['Il Titolo VI riguarda le attività che comportano rischi di patologie da sovraccarico biomeccanico, in particolare dorso-lombari (art. 167, comma 1).',
  'Prima si evita la movimentazione manuale con misure organizzative e mezzi appropriati, in particolare attrezzature meccaniche (art. 168, comma 1).',
  'Se non si può evitare, si valuta e si riduce il rischio con l\'Allegato XXXIII: carico, sforzo, ambiente, esigenze dell\'attività e fattori individuali (art. 168, comma 2).',
  'La legge non scrive un peso massimo in chilogrammi: non c\'è nel Titolo VI né nell\'Allegato XXXIII.',
  'Informate sul peso e sulle caratteristiche del carico, formate e addestrate (art. 169); l\'addestramento va tracciato in un registro (art. 37, comma 5).',
  'Le lavoratrici in gravidanza non possono essere adibite al trasporto e al sollevamento di pesi, qualunque sia il peso (D.Lgs. 151/2001, art. 7).',
  'La risposta ai punti della lista si può registrare con Quickler su WhatsApp o Telegram.'],
 panels=[
  ('Cosa chiede la legge', p(
    'Il Titolo VI del D.Lgs. 81/2008 si applica alle attività di movimentazione manuale dei carichi che "comportano per i lavoratori rischi di patologie da sovraccarico biomeccanico, in particolare dorso-lombari" (' + d81(167, 'art. 167, comma 1') + '). La movimentazione manuale sono "le operazioni di trasporto o di sostegno di un carico ad opera di uno o più lavoratori", che comprendono "le azioni del sollevare, deporre, spingere, tirare, portare o spostare un carico" (art. 167, comma 2, lettera a). Le patologie da sovraccarico biomeccanico sono quelle di strutture "osteoarticolari, muscolotendinee e nervovascolari" (art. 167, comma 2, lettera b).'),
    ol(['<strong>Prima evitare.</strong> Il datore di lavoro adotta misure organizzative e mezzi appropriati, "in particolare attrezzature meccaniche, per evitare la necessità di una movimentazione manuale" (' + d81(168, 'art. 168, comma 1') + ').',
      '<strong>Se non si può evitare:</strong> organizza i posti di lavoro, valuta le condizioni, evita o riduce i rischi tenendo conto dei fattori individuali, dell\'ambiente e delle esigenze dell\'attività, e sottopone i lavoratori alla sorveglianza sanitaria "sulla base della valutazione del rischio e dei fattori individuali di rischio" (art. 168, comma 2, lettere a, b, c, d).',
      '<strong>Informare, formare, addestrare:</strong> sul "peso ed alle altre caratteristiche del carico movimentato", sui rischi e sul modo corretto di lavorare, con addestramento "in merito alle corrette manovre e procedure" (' + d81(169, 'art. 169') + ').']),
    p('<strong>Un peso massimo in chilogrammi non c\'è.</strong> Nessun articolo del Titolo VI e nessuna riga dell\'Allegato XXXIII contiene un peso in chilogrammi (testo vigente su Normattiva e Gazzetta Ufficiale, S.O. 142/L, pagine 203 e 204, letti per intero). Il decreto elenca fattori di rischio e rinvia alle norme tecniche. Se qualcuno vi dice "il limite è tot chili", non è una frase letta in questi articoli.')),
  ('Chi è obbligato', p(
    'Il datore di lavoro e il dirigente (' + d81(170, 'art. 170') + '). La sorveglianza sanitaria è fatta dal medico competente (' + d81(41, 'art. 41') + '). Per vedere come funziona la sorveglianza sanitaria: ' + GSAN + '.')),
  ('Quando e ogni quanto', table(['Momento', 'Regola', 'Fonte'], [
      ['Valutazione', 'nella valutazione dei rischi, "se possibile anche in fase di progettazione"', 'art. 168, c. 2, lett. b; art. 28'],
      ['Prima di assegnare il compito', 'informazione su peso e caratteristiche del carico; formazione; addestramento', 'art. 169'],
      ['Sorveglianza sanitaria', 'visita preventiva e periodica, "di norma" una volta l\'anno salvo cadenza diversa del medico competente in funzione del rischio, se la valutazione la richiede', 'art. 168, c. 2, lett. d; art. 41, c. 2'],
      ['Nuova mansione o macchina', 'rielaborazione "immediata" della valutazione per modifiche significative del processo o dell\'organizzazione, infortuni significativi o quando la sorveglianza sanitaria lo indica; il documento va rielaborato entro trenta giorni', 'art. 29, c. 3']]),
    p('Vedete anche ' + DVR + '.')),
  ('Cosa dice la legge, articolo per articolo', ul([
    '<strong>Art. 167, campo di applicazione e definizioni.</strong> Le definizioni sono quelle già viste (' + d81(167) + ').',
    '<strong>Art. 168, comma 1.</strong> Misure organizzative e mezzi appropriati, "in particolare attrezzature meccaniche, per evitare la necessità di una movimentazione manuale".',
    '<strong>Art. 168, comma 2.</strong> Se non si può evitare, il datore di lavoro: a) organizza i posti di lavoro; b) valuta le condizioni; c) evita o riduce i rischi tenendo conto dei fattori individuali, dell\'ambiente e delle esigenze dell\'attività; d) sottopone i lavoratori alla sorveglianza sanitaria sulla base della valutazione del rischio e dei fattori individuali di rischio.',
    '<strong>Art. 168, comma 3.</strong> "Le norme tecniche costituiscono criteri di riferimento" e, negli altri casi, buone prassi e linee guida.',
    '<strong>Art. 169.</strong> Informazione sul "peso ed alle altre caratteristiche del carico movimentato"; formazione "in relazione ai rischi lavorativi ed alle modalità di corretta esecuzione"; addestramento "in merito alle corrette manovre e procedure". Per il comma 2 (addestramento) l\'art. 37, comma 5, aggiunge che va fatto "da persona esperta e sul luogo di lavoro" (' + d81(37, 'art. 37') + ').',
    '<strong>Art. 170.</strong> Sanzioni, nel capitolo dedicato. <strong>Art. 171:</strong> abrogato dal D.Lgs. 106/2009 (' + d81(171, 'art. 171') + ').'])),
  ('Allegato XXXIII: gli elementi da considerare', p(
    'La prevenzione "dovrà considerare, in modo integrato, il complesso degli elementi di riferimento e dei fattori individuali di rischio" (' + ALL33 + ', frase iniziale; riletto nella ' + ALL33G + '). Gli elementi di riferimento sono quattro.'),
    ol(['<strong>Caratteristiche del carico:</strong> troppo pesante, ingombrante o difficile da afferrare, in equilibrio instabile, tenuto lontano dal tronco o con torsione, possibile causa di lesioni.',
      '<strong>Sforzo fisico richiesto:</strong> eccessivo, solo con torsione del tronco, con movimento brusco del carico, con il corpo in posizione instabile.',
      '<strong>Caratteristiche dell\'ambiente di lavoro:</strong> spazio libero (in particolare verticale) insufficiente, pavimento ineguale o scivoloso, posto che non consente di movimentare il carico "a un\'altezza di sicurezza o in buona posizione", dislivelli, punto di appoggio instabile, temperatura, umidità o ventilazione inadeguate.',
      '<strong>Esigenze connesse all\'attività:</strong> sforzi troppo frequenti o prolungati, pause insufficienti, distanze troppo grandi, ritmo imposto da un processo.']),
    p('<strong>Fattori individuali di rischio</strong> ("fatto salvo quanto previsto dalla normativa vigente in tema di tutela e sostegno della maternità e di protezione dei giovani sul lavoro"): inidoneità fisica a svolgere il compito, tenuto conto anche delle differenze di genere e di età; indumenti e calzature inadeguati; insufficienza di conoscenze, formazione o addestramento.',
      '<strong>Norme tecniche.</strong> "Le norme tecniche della serie ISO 11228 (parti 1-2-3) relative alle attività di movimentazione manuale (sollevamento, trasporto, traino, spinta, movimentazione di carichi leggeri ad alta frequenza) sono da considerarsi tra quelle previste all\'articolo 168, comma 3." Il testo delle norme ISO 11228 non è stato letto: non possiamo dirvi cosa prevedano.')),
  ('Lavoratrici in gravidanza e minorenni', p(
    '"È vietato adibire le lavoratrici al trasporto e al sollevamento di pesi, nonché ai lavori pericolosi, faticosi ed insalubri" (' + d151(7, 'D.Lgs. 151/2001, art. 7, comma 1') + '). L\'Allegato A spiega che il divieto "si intende riferito al trasporto, sia a braccia e a spalle, sia con carretti a ruote su strada o su guida, e al sollevamento dei pesi, compreso il carico e scarico e ogni altra operazione connessa". Il testo non fissa una soglia di peso: il divieto vale per ogni peso.',
    'La lavoratrice è addetta ad altre mansioni per il periodo del divieto (comma 3); se le nuove mansioni sono inferiori conserva retribuzione e qualifica (comma 5); se non può essere spostata, il servizio ispettivo può disporre l\'interdizione dal lavoro (comma 6). L\'inosservanza dei commi 1, 2, 3 e 4 è punita con l\'arresto fino a sei mesi (comma 7; pena come scritta nell\'articolo, non rivalutata).',
    '<strong>Il periodo.</strong> Il Capo II tutela le lavoratrici "durante il periodo di gravidanza e fino a sette mesi di età del figlio, che hanno informato il datore di lavoro del proprio stato" (' + d151(6, 'art. 6, comma 1') + '). Per il trasporto e il sollevamento di pesi l\'art. 7 e l\'Allegato A letti non scrivono un termine proprio (per altre voci l\'Allegato A scrive "durante la gestazione e per 7 mesi dopo il parto" o "fino al termine del periodo di interdizione dal lavoro"). Che il divieto sui pesi duri fino ai sette mesi del figlio è la nostra lettura dell\'art. 6, non una frase letta nell\'art. 7: non confermato.',
    '<strong>Minorenni.</strong> Il Titolo VI non fissa limiti propri per i giovani: l\'Allegato XXXIII fa salva la normativa sulla protezione dei giovani sul lavoro e indica l\'età tra i fattori individuali. La ' + D977 + ' vieta agli adolescenti i lavori dell\'Allegato I; l\'Allegato I vigente (dal 29-3-2016) non contiene una voce sulla movimentazione manuale né un peso in chilogrammi. Altri articoli di quella legge non sono stati letti.')),
  ('Registri e conservazione', p(
    'La legge letta non istituisce un registro della movimentazione manuale: la valutazione sta nel DVR (' + d81(28, 'art. 28, comma 3') + '). L\'addestramento è tracciato nel registro dell\'art. 37, comma 5, anche informatizzato. La cartella sanitaria e di rischio di ogni lavoratore sottoposto a sorveglianza sanitaria la istituisce, aggiorna e custodisce il medico competente (' + d81(25, 'art. 25, comma 1, lettera c') + ').',
    'Cosa controllano in pratica ASL e Ispettorato: dal testo risultano la valutazione agli atti, l\'uso di mezzi meccanici, formazione e addestramento tracciati, l\'informazione sul peso e la sorveglianza sanitaria dove richiesta. Quali documenti si chiedano in pratica non risulta da una fonte ufficiale letta.')),
  ('Sanzioni', p(
    'Importi base come scritti nell\'' + d81(170, 'art. 170') + '; a fianco quelli dal 6 ottobre 2023, ciascuno corrispondente a una riga della tabella allegata alla nota INL n. 1201.',
    RIVAL),
    table(['Violazione', 'Base del testo', 'Dal 6 ottobre 2023'], [
      ['Datore di lavoro e dirigente: art. 168, c. 1 e 2 (evitare o ridurre il rischio, valutare, sorveglianza sanitaria) (art. 170, c. 1, lett. a)', 'arresto da tre a sei mesi o ammenda ' + bs(2500, 6400), 'ammenda ' + rv(2500, 6400)],
      ['Datore di lavoro e dirigente: art. 169, c. 1 (informazione sul carico, formazione) (art. 170, c. 1, lett. b)', 'arresto da due a quattro mesi o ammenda ' + bs(750, 4000), 'ammenda ' + rv(750, 4000)],
      ['Art. 18, c. 1, lett. c (compiti secondo capacità e salute) o art. 37, c. 1 (formazione) (art. 55, c. 5, lett. c)', 'arresto da due a quattro mesi o ammenda ' + bs(1200, 5200), 'ammenda ' + rv(1200, 5200)]]),
    ul(['<strong>L\'addestramento non ha una riga propria.</strong> L\'art. 170 non cita l\'art. 169, comma 2 (addestramento) né l\'art. 168, comma 3. Neppure l\'art. 55, comma 5, lettera c, cita l\'art. 37, comma 5: cita l\'art. 37, commi 1, 7, 7-ter, 9 e 10. Per l\'addestramento non c\'è quindi una riga sanzionatoria nei testi letti.',
      '<strong>Raddoppi e tripli.</strong> Il comma 6-bis dell\'' + d81(55, 'art. 55') + ' (importi "raddoppiati" oltre cinque lavoratori e "triplicati" oltre dieci) riguarda solo l\'art. 18, comma 1, lettera g, e l\'art. 37, commi 1, 7, 9 e 10: non le sanzioni dell\'art. 170.',
      '<strong>Prescrizione e quarto del massimo.</strong> Per le contravvenzioni l\'organo di vigilanza impartisce una prescrizione (' + d81(301, 'art. 301') + '; ' + D758 + '): se adempite e pagate il quarto del massimo dell\'ammenda entro trenta giorni, la contravvenzione si estingue. Dal 6 ottobre 2023, dalla colonna "1/4 MAX" della tabella 1201: ' + q4(6400) + ' euro per l\'art. 170, lettera a; ' + q4(4000) + ' euro per l\'art. 170, lettera b.',
      '<strong>Gravidanza.</strong> L\'inosservanza dei commi 1, 2, 3 e 4 dell\'art. 7 D.Lgs. 151/2001 è punita con l\'arresto fino a sei mesi, come scritto nell\'articolo.',
      '<strong>Rivalutazione.</strong> Ogni cinque anni, secondo l\'' + d81(306, 'art. 306, comma 4-bis') + '.']),
    p('Fonti: ' + INL1201 + ' (integra la ' + INL724 + ').')),
  ('Esempio pratico', p(
    '<strong>Esempio inventato, nostro e illustrativo.</strong> "Magazzino Rossi S.n.c.", cinque persone che scaricano pacchi dai furgoni e li portano su scaffali fino a due metri. I numeri sono inventati e nessuno è un limite di legge.'),
    ol(['<strong>Giovedì 7 gennaio 2027.</strong> La titolare rivede il DVR. Prima domanda dell\'art. 168, comma 1: si può evitare? Compra un transpallet manuale e un trasportatore a rulli per i pacchi più pesanti.',
      'Restano da movimentare a mano i pacchi sotto i 10 kg (peso inventato) e i sacchi occasionali. Usa le quattro voci dell\'Allegato XXXIII come lista: carico (ingombrante, difficile da afferrare), sforzo (torsione al furgone), ambiente (pavimento del cortile scivoloso d\'inverno), esigenze (ritmo imposto dai corrieri).',
      'Misure (art. 168, comma 2, lettere a, c): ripiano di appoggio all\'altezza del furgone, tappeto antiscivolo, pause tra scarichi. Annota tutto nel DVR (art. 28).',
      'Informazione e formazione (art. 169): peso scritto sui colli, addestramento pratico sul sollevamento e sull\'uso del transpallet, fatto da una persona esperta sul luogo di lavoro. Per cinque persone, 30 minuti a testa: 5 x 30 = 150 minuti in totale, registrati (art. 37, comma 5: l\'addestramento "è effettuato da persona esperta e sul luogo di lavoro" e va "tracciato in apposito registro, anche informatizzato").',
      'Sorveglianza sanitaria (art. 168, comma 2, lettera d): la titolare chiede al medico competente se serve e con che cadenza, e il medico decide in funzione del rischio (art. 41, comma 2, lettera b).',
      '<strong>Lunedì 15 marzo 2027.</strong> Un\'addetta comunica di essere incinta. La titolare, per il divieto dell\'art. 7 del D.Lgs. 151/2001, la adibisce ad altre mansioni (comma 3) e aggiorna la valutazione (art. 28, comma 1, rischi per le lavoratrici in gravidanza).']),
    p('Se i presupposti del vostro caso sono diversi, cambia la risposta: l\'esempio non è una consulenza.')),
  ('Errori frequenti', ul([
    'Valutare solo "il peso" e ignorare ambiente, ritmo, frequenza e fattori individuali (Allegato XXXIII).',
    'Non provare prima ad evitare il carico con carrelli, rulli o sollevatori (art. 168, comma 1).',
    'Fare formazione generica senza addestramento pratico (art. 169, comma 2).',
    'Non adattare le mansioni delle lavoratrici in gravidanza (D.Lgs. 151/2001, art. 7).',
    'Non tracciare nel registro l\'addestramento (art. 37, comma 5).',
    'Dimenticare che il divieto per le lavoratrici in gravidanza vale per ogni peso e comprende carico e scarico (D.Lgs. 151/2001, art. 7 e Allegato A).'])),
  ('Domande per la vostra lista di controllo', p('Dodici domande ricavate dalla legge, ciascuna con l\'articolo:'),
    ol(['Nel DVR sono indicate le attività con movimentazione manuale? (art. 28, c. 3; art. 168, c. 2 lett. b)',
      'Si è provato a evitare la movimentazione con mezzi meccanici? (art. 168, c. 1)',
      'Per ogni compito sono valutati carico, sforzo, ambiente ed esigenze? (Allegato XXXIII)',
      'Sono considerati i fattori individuali (età, genere, calzature, formazione)? (Allegato XXXIII)',
      'I posti di lavoro sono organizzati per ridurre il rischio? (art. 168, c. 2 lett. a, c)',
      'I lavoratori sanno il peso e le caratteristiche del carico? (art. 169, c. 1 lett. a)',
      'C\'è la formazione sui rischi e sul modo corretto di fare? (art. 169, c. 1 lett. b)',
      'C\'è l\'addestramento pratico? (art. 169, c. 2)',
      'Il medico competente ha stabilito se serve la sorveglianza sanitaria? (art. 168, c. 2 lett. d)',
      'I giudizi di idoneità sono rispettati nell\'assegnazione dei compiti? (art. 41, c. 6; art. 18, c. 1 lett. c)',
      'Le lavoratrici in gravidanza sono escluse dal sollevamento? (D.Lgs. 151/2001, art. 7)',
      'Norme tecniche (ISO 11228) o buone prassi usate come riferimento? (art. 168, c. 3)'])),
  ('Cosa non abbiamo potuto confermare', ol([
    'Le norme ISO 11228: non lette.',
    'Limiti di peso per le donne in leggi diverse dal D.Lgs. 151/2001: non cercati. Per i minori: nessuna voce nell\'Allegato I della L. 977/1967 letto; altri testi non cercati.',
    'La fine del divieto sui pesi in gravidanza e dopo il parto: l\'art. 7 non la scrive; il limite dei sette mesi del figlio viene dall\'art. 6, comma 1 (lettura nostra). Gli articoli 8 e 17 del D.Lgs. 151/2001 non sono stati letti.',
    'Il metodo NIOSH e altri metodi: non cercati (la legge cita la serie ISO 11228).',
    'I documenti che ASL e Ispettorato chiedono in pratica: nessuna fonte ufficiale letta.',
    'Linee guida o buone prassi ufficiali (INAIL, regioni): non lette.',
    'Le note INL: la n. 724 per alcune fasce stampa importi diversi di pochi euro (per 2.500-6.400, 3.561,44-9.117,29); qui si usano quelli della n. 1201, che integra la 724 con il prospetto completo.'])),
  ('Norme collegate', ul([
    '<strong>DVR:</strong> la valutazione sta nel documento: ' + DVR + '.',
    '<strong>Formazione e addestramento</strong> (artt. 36-37): ' + GFOR + '.',
    '<strong>Sorveglianza sanitaria</strong> e giudizi di idoneità (art. 41): ' + GSAN + '.',
    '<strong>DPI</strong> (scarpe, guanti): ' + GDPI + '.',
    '<strong>Attrezzature di lavoro</strong> (artt. 69-73): ' + GATT + '.',
    '<strong>Carrelli elevatori semoventi:</strong> l\'abilitazione dell\'operatore è un obbligo a parte: ' + GCAR + '.',
    '<strong>Altri rischi fisici e di postazione:</strong> ' + GRUM + '; ' + GVDT + '.',
    '<strong>Rifiuti:</strong> ' + GRIF + '.'])),
  ('Come lo registrate con Quickler', p(
    'La persona sul lavoro risponde alle domande per WhatsApp o Telegram; il Record (una pagina con download PDF e Word e un Link condivisibile) conserva le risposte e le foto. Le dodici domande della sezione precedente sono il modello della lista di controllo.',
    'Ogni modifica che fate nel Record compare anche nei download.',
    PRICE)),
  ('Cosa Quickler non fa', p(
    'Quickler non valuta il rischio al posto vostro e non stabilisce un peso limite: la legge non lo scrive. Non fa l\'addestramento, non decide se serve la sorveglianza sanitaria (lo decide il medico competente) e non sostituisce il DVR. Registra quello che la persona sul lavoro risponde.')),
  ('Fonti', ul([
    nrm('stato:decreto.legislativo:2008-04-09;81~art167', 'D.Lgs. 81/2008, artt. 167-171 su Normattiva') + ' (schema di indirizzo: al posto di 167 il numero dell\'articolo; sono stati letti anche gli artt. 18, 25, 28, 29, 37, 41, 55, 301 e 306).',
    ALL33 + ' e ' + ALL33G + '.',
    d151(7, 'D.Lgs. 151/2001, art. 7') + ' (art. 6: stesso schema con ~art6; Allegato A dall\'albero dell\'atto).',
    D977 + ' e Allegato I.',
    INL1201 + ' (integra la ' + INL724 + ').',
    D758 + '.'])),
 ],
 faq=[
  ('Qual è il peso massimo che un lavoratore può sollevare?', 'Il Titolo VI e l\'Allegato XXXIII letti non fissano un peso in chilogrammi: elencano fattori di rischio e rinviano alle norme tecniche (' + d81(167, 'artt. 167') + '-169; Allegato XXXIII).'),
  ('Quando si applica il Titolo VI?', 'Alle attività di movimentazione manuale dei carichi che comportano rischi di patologie da sovraccarico biomeccanico, in particolare dorso-lombari (art. 167, comma 1).'),
  ('Che cosa conta come movimentazione manuale?', 'Sollevare, deporre, spingere, tirare, portare o spostare un carico (art. 167, comma 2, lettera a).'),
  ('Devo fare una valutazione specifica?', 'La valutazione rientra nel DVR e considera l\'Allegato XXXIII, se possibile anche in fase di progettazione (' + d81(168, 'art. 168') + ', comma 2, lettera b; ' + d81(28, 'art. 28') + ', comma 3).'),
  ('Devo comprare attrezzature meccaniche?', 'Prima di tutto bisogna "evitare la necessità di una movimentazione manuale" con misure organizzative e mezzi appropriati, "in particolare attrezzature meccaniche" (art. 168, comma 1).'),
  ('Che norme tecniche posso usare?', 'L\'Allegato XXXIII indica la serie ISO 11228 (parti 1-2-3: sollevamento, trasporto, traino, spinta, carichi leggeri ad alta frequenza) tra quelle dell\'art. 168, comma 3. Le norme non sono state lette.'),
  ('Il metodo NIOSH è obbligatorio?', 'Nel testo letto non compare: la legge cita la serie ISO 11228. Altri metodi non sono stati cercati.'),
  ('Serve la sorveglianza sanitaria?', 'Il datore di lavoro vi sottopone i lavoratori "sulla base della valutazione del rischio e dei fattori individuali di rischio"; la cadenza, se non fissata altrove, di norma è annuale o diversa a giudizio del medico (art. 168, comma 2, lettera d; ' + d81(41, 'art. 41') + ', comma 2, lettera b).'),
  ('Chi decide la cadenza delle visite?', 'Il medico competente, in funzione della valutazione del rischio; l\'organo di vigilanza può disporre diversamente con provvedimento motivato (art. 41, comma 2, lettera b).'),
  ('Cosa devo dire ai lavoratori?', 'Peso e altre caratteristiche del carico, rischi e modo corretto di eseguire il lavoro (' + d81(169, 'art. 169') + ', comma 1).'),
  ('Serve anche l\'addestramento?', 'Sì: "addestramento adeguato in merito alle corrette manovre e procedure", fatto "da persona esperta e sul luogo di lavoro" (art. 169, comma 2; ' + d81(37, 'art. 37') + ', comma 5).'),
  ('Devo registrare formazione e addestramento?', 'L\'addestramento va tracciato in un registro, anche informatizzato (art. 37, comma 5).'),
  ('Una lavoratrice incinta può sollevare pesi?', 'No, qualunque sia il peso: è vietato adibirla al trasporto e al sollevamento di pesi, compreso carico e scarico, e viene adibita ad altre mansioni. La tutela del Capo II vale per chi ha informato il datore di lavoro, durante la gravidanza e fino a sette mesi di età del figlio (' + d151(6, 'D.Lgs. 151/2001, art. 6') + ', comma 1; ' + d151(7, 'art. 7') + ', commi 1 e 3; Allegato A). Il termine dei sette mesi per i pesi è una nostra lettura dell\'art. 6.'),
  ('E i minorenni?', 'Il Titolo VI non fissa limiti propri: l\'Allegato XXXIII fa salva la normativa sulla protezione dei giovani sul lavoro e indica l\'età fra i fattori individuali. L\'Allegato I della L. 977/1967 (lavori vietati agli adolescenti, testo vigente dal 29-3-2016) letto non contiene una voce sulla movimentazione manuale né un peso in chilogrammi (art. 6 e Allegato I).'),
  ('Il fattore "età e genere" cambia la valutazione?', 'Fra i fattori individuali di rischio l\'Allegato indica l\'"inidoneità fisica a svolgere il compito in questione tenuto altresì conto delle differenze di genere e di età".'),
  ('Spingere o tirare un carrello è movimentazione manuale?', 'Sì, "spingere" e "tirare" sono nella definizione (art. 167, comma 2, lettera a).'),
  ('Le attività con molti pezzi leggeri ripetuti contano?', 'Le norme ISO 11228 citate includono la movimentazione di carichi leggeri ad alta frequenza; la legge parla anche di "sforzi troppo frequenti" (Allegato XXXIII).'),
  ('Chi controlla l\'idoneità del lavoratore?', 'Il medico competente con i giudizi dell\'art. 41, comma 6; il datore di lavoro affida i compiti tenendo conto delle capacità e delle condizioni di salute (art. 41, comma 6; ' + d81(18, 'art. 18') + ', comma 1, lettera c).'),
  ('Che sanzioni rischio?', 'Per le misure dell\'art. 168, commi 1 e 2: arresto da tre a sei mesi o ammenda ' + bs(2500, 6400) + ' (oggi ' + rv(2500, 6400) + '); per l\'informazione e la formazione dell\'art. 169, comma 1: arresto da due a quattro mesi o ammenda ' + bs(750, 4000) + ' (oggi ' + rv(750, 4000) + '). ' + RIVAL_SHORT.capitalize() + ' (art. 170; nota INL n. 1201).'),
  ('Posso estinguere la contestazione?', 'Sì, per le contravvenzioni dell\'art. 170: adempiendo alla prescrizione e pagando "il quarto del massimo dell\'ammenda" entro trenta giorni la contravvenzione si estingue (dal 6 ottobre 2023: ' + q4(6400) + ' euro per l\'art. 168, ' + q4(4000) + ' euro per l\'art. 169, comma 1; ' + d81(301, 'art. 301') + '; D.Lgs. 758/1994, artt. 20, 21, 24).'),
  ('Posso registrare la lista di controllo su WhatsApp o Telegram?', 'Sì. Con Quickler rispondete alle domande della vostra lista su WhatsApp o Telegram, con voce, testo o foto, e ricevete il resoconto in PDF o Word nel vostro formato. Non sostituisce la valutazione dei rischi.'),
  ('Quanto costa Quickler?', PRICE),
 ])

# problem/solve (17 Dec 2026): Philip 11:52 and 12:10, every guide explains how Quickler solves the issue.
GUIDE['problem'] = {"eyebrow": "Il problema", "heading": "Nessun peso massimo nella legge: la valutazione è vostra, e va documentata", "html": "<p>La legge non scrive un peso massimo in chilogrammi: non c'è nel Titolo VI né nell'Allegato XXXIII. La valutazione sta nel DVR (art. 28, comma 3); prima di assegnare il compito servono informazione sul peso e sulle caratteristiche del carico, formazione e addestramento, da tracciare in un registro (art. 37, comma 5). La legge letta non istituisce un registro della movimentazione manuale.</p>"}
GUIDE['solve'] = {"eyebrow": "Come lo risolve Quickler", "heading": "Le dodici domande sulla movimentazione, passate sul posto", "html": "<ol><li><strong>Preparate il Check una volta sola.</strong> Costruitelo dalle dodici domande della guida. Domande: attività con movimentazione manuale indicate nel DVR, tentativo di evitarla con mezzi meccanici, informazione sul peso e sul carico, formazione e addestramento tracciati, lavoratrici in gravidanza.</li><li><strong>Inviatelo alla persona giusta.</strong> Inviatelo ora a chi coordina il reparto, oppure ripetetelo nei giorni che scegliete, per esempio ogni tre mesi. Chi non ha risposto viene sollecitato su WhatsApp, e i vostri responsabili ricevono un'e-mail quando parte il sollecito.</li><li><strong>La persona sul posto risponde su WhatsApp o Telegram.</strong> Passa le domande sul posto e risponde con un messaggio vocale, un testo o una foto del carico e della postazione. Dopo ogni messaggio Quickler mostra ciò che non ha ancora detto. Nulla viene archiviato finché non dice «Fatto».</li><li><strong>Il Registro conserva le risposte.</strong> Ogni risposta resta con la sua foto, chi l'ha data e quando. Un «No» può andare nell'Elenco da fare secondo la regola che stabilite voi, e la cronologia delle modifiche resta.</li><li><strong>Consegnatelo.</strong> Condividete il Link, che si apre senza accesso, oppure scaricate il Registro in PDF o Word da allegare al DVR.</li></ol><p>Ciò che fa risparmiare è la stesura. Un cliente ha misurato la propria dopo una visita in cantiere: da 1 a 2 ore alla scrivania a 12-22 minuti per controllare e inviare. Quickler registra ciò che il vostro team gli dice. Non valuta il rischio al posto vostro, non stabilisce un peso limite, non fa l'addestramento, non decide se serve la sorveglianza sanitaria e non sostituisce il DVR.</p>"}
