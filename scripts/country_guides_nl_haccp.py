# Dutch HACCP and hygiene code guide (4 Dec 2026, quality pass). Sources read in full on 4 Dec 2026: Verordening (EG)
# 852/2004 (EUR-Lex, Dutch consolidated text 24.03.2021), Warenwetbesluit Bereiding en behandeling van levensmiddelen
# (version 1 Jan 2025), Warenwetbesluit hygiëne van levensmiddelen (version 7 Jul 2026), Warenwetbesluit bestuurlijke
# boeten (version 14 Jun 2026), and the NVWA pages linked below. KHN and sector-body figures are not used (not official).
# CHECK is the single list behind both the page checklist and the Check spec haccp-hygienecode.json.
from country_guides_texts import ul, p, a
def ol(items, start=1): return (f'<ol start="{start}">' if start != 1 else '<ol>') + ''.join(f'<li>{i}</li>' for i in items) + '</ol>'

N = 'https://www.nvwa.nl/onderwerpen/'
HV = N + 'voedselveiligheid/voedselveilig-werken-in-horeca-ambacht-en-retail'
HACCP = a(N + 'haccp', 'NVWA, HACCP')
WERKEN = a(N + 'voedselveiligheid/haccp/werken-volgens-haccp-systeem', 'NVWA, werken volgens het HACCP-systeem')
CODES = a(N + 'voedselveiligheid/haccp/werken-volgens-haccp-systeem', 'NVWA, overzicht van goedgekeurde hygiënecodes')
VW = a(HV, 'NVWA, voedselveilig werken in horeca, ambacht en retail')
STAP = a(HV + '/stappenplan', 'NVWA, stappenplan')
HOE = a(HV + '/hoe-werk-ik-veilig', 'NVWA, hoe werk ik veilig')
SCHOON = a(HV + '/hoe-werk-ik-veilig/schoon-en-veilig', 'NVWA, HACCP-regels in de keuken en andere ruimten')
BRAAK = a(HV + '/hoe-werk-ik-veilig/braakincident', 'NVWA, wat te doen als er is overgegeven')
INSP = a(HV + '/inspecties', 'NVWA, inspecties')
ALL = a(N + 'voedselveiligheid/allergenen', 'NVWA, allergenen')
VO = a('https://eur-lex.europa.eu/legal-content/NL/TXT/?uri=CELEX:02004R0852-20210324', 'Verordening (EG) nr. 852/2004 op EUR-Lex')
BB15 = a('https://wetten.overheid.nl/jci1.3:c:BWBR0005758&artikel=15', 'Warenwetbesluit Bereiding en behandeling van levensmiddelen, artikel 15')
HYG = a('https://wetten.overheid.nl/jci1.3:c:BWBR0018823', 'Warenwetbesluit hygiëne van levensmiddelen')
BOETE = a('https://wetten.overheid.nl/jci1.3:c:BWBR0011841', 'Warenwetbesluit bestuurlijke boeten')

S_VO = 'Verordening (EG) nr. 852/2004'
S_B2 = S_VO + ', bijlage II'
S_BB = 'Warenwetbesluit Bereiding en behandeling van levensmiddelen, artikel 15'
S_SV = 'NVWA, HACCP-regels in de keuken en andere ruimten'


def Q(text, typ='yes_no', why=None, source=None, options=None):
    q = {'text': text, 'type': typ}
    if options: q['options'] = options
    if why: q['why'] = why
    if source: q['source'] = source
    return q


CHECK = [
 ('Bedrijf en registratie', [
  Q('Wat is de naam van het bedrijf of de instelling?', 'text'),
  Q('Waar staat de keuken (adres of afdeling)?', 'text'),
  Q('Is deze locatie geregistreerd bij de NVWA?', why='Wie meerdere keren per jaar voedsel verkoopt, moet zich registreren in MijnNVWA. Kies N.v.t. als u maar één keer per jaar voedsel verkoopt.', source='NVWA, stappenplan'),
  Q('Is de registratie dit jaar bevestigd in MijnNVWA?', why='De registratie moet elk jaar worden bevestigd. Kies N.v.t. als registratie niet nodig is.', source='NVWA, voedselveilig werken in horeca, ambacht en retail'),
 ]),
 ('Hygiënecode of voedselveiligheidsplan', [
  Q('Met welke code of welk plan werkt u?', 'choice', options=['Hygiënecode voor de horeca', 'Hygiënecode voor kleine instellingen in kinderopvang, welzijn, maatschappelijke dienstverlening en jeugdzorg', 'Hygiënecode voor zorginstellingen, woonvormen en Defensie', 'Hygiënecode voor de brood- en banketbakkerij', 'Een andere door de NVWA goedgekeurde hygiënecode', 'Een eigen voedselveiligheidsplan'], why='Werkt u met een goedgekeurde hygiënecode, dan voldoet u aan de plicht om een HACCP-voedselveiligheidsplan te gebruiken.', source='NVWA, hygiënecode'),
  Q('Ligt de nieuwste versie van de code of het plan in de keuken?', why='De documenten van de HACCP-procedure moeten altijd geactualiseerd zijn (artikel 5, lid 4, onder b).', source=S_VO + ', artikel 5'),
  Q('Is het plan aangepast na de laatste wijziging in menu, product of werkwijze?', why='Bij een wijziging van het product, de verwerking of een stadium daarvan moet de procedure worden herzien (artikel 5, lid 2). Kies N.v.t. als er niets is gewijzigd.', source=S_VO + ', artikel 5'),
  Q('Zijn per kritisch beheerspunt de grenswaarden vastgelegd?', why='Kritische grenswaarden per kritisch controlepunt zijn een van de HACCP-beginselen (artikel 5, lid 2, onder c).', source=S_VO + ', artikel 5'),
  Q('Worden afwijkingen vastgelegd met de maatregel die is genomen?', why='Corrigerende maatregelen en registers horen bij de HACCP-beginselen (artikel 5, lid 2, onder e en g).', source=S_VO + ', artikel 5'),
 ]),
 ('Temperatuur', [
  Q('Is er een digitale kernthermometer in de keuken?', why='De inspecteur vraagt ernaar: u moet de temperatuur van voedsel regelmatig controleren en registreren.', source='NVWA, inspecties'),
  Q('Welke temperatuur meet u in de koelkast (in °C)?', 'number'),
  Q('Is de koelkast 7 °C of kouder?', why='Gekoeld voedsel zonder andere bewaartemperatuur op de verpakking bewaart u op ten hoogste 7 °C.', source=S_BB),
  Q('Is de vriezer -18 °C of kouder?', why='De NVWA noemt -18 °C of lager voor diepvriesproducten.', source=S_SV),
  Q('Is warm gehouden voedsel 60 °C of warmer?', why='Verhit bederfelijk voedsel mag warm voorhanden worden gehouden bij ten minste 60 °C. Kies N.v.t. als u niets warm houdt.', source=S_BB),
  Q('Komt teruggekoeld voedsel binnen 5 uur onder 7 °C?', why='De NVWA schrijft dat de temperatuur binnen 5 uur onder 7 °C moet zijn. Kies N.v.t. als u niet terugkoelt.', source=S_SV),
  Q('Worden de temperaturen geregistreerd zoals uw code of plan voorschrijft?', why='U moet de temperatuur van voedsel regelmatig controleren en registreren.', source='NVWA, inspecties'),
  Q('Foto van de temperatuurlijst', 'photo'),
 ]),
 ('Opslag, datum en allergenen', [
  Q('Heeft elk zelf bereid product in de koeling een sticker met de bereidingsdatum?', why='Alle producten in de koelingen moeten een sticker met datum hebben.', source='NVWA, inspecties'),
  Q('Is alles in de koeling binnen de te-gebruiken-tot-datum?', why='Verkoop een product niet als de houdbaarheidsdatum is verstreken.', source=S_SV),
  Q('Staat bereid voedsel in de koeling boven rauw voedsel?', why='Zo verkleint u de kans op kruisbesmetting.', source=S_SV),
  Q('Foto van een product met datumsticker', 'photo'),
  Q('Is de allergeneninformatie bij elk gerecht actueel?', why='U moet klanten informeren over de 14 allergenen in uw producten.', source='NVWA, allergenen'),
  Q('Staat de allergeneninformatie op schrift, of wijst een bordje erop dat klanten ernaar kunnen vragen?', why='Mondelinge informatie mag, maar dan moet er ergens staan dat klanten ernaar kunnen vragen.', source='NVWA, allergenen'),
  Q('Weet het personeel van vandaag welke allergenen in de gerechten zitten?', why='De inspecteur vraagt naar uw kennis over allergenen.', source='NVWA, inspecties'),
  Q('Wordt gerei na gebruik met een allergeen schoongemaakt voordat het voor ander voedsel wordt gebruikt?', why='Gerei dat met een allergeen is gebruikt, moet worden gereinigd en gecontroleerd op zichtbare resten (hoofdstuk IX, punt 9).', source=S_B2),
 ]),
 ('Ruimte, schoonmaak en ongedierte', [
  Q('Is de keuken schoon en goed onderhouden?', why='"Bedrijfsruimten voor levensmiddelen moeten schoon zijn en goed worden onderhouden." (hoofdstuk I, punt 1)', source=S_B2),
  Q('Zijn vloeren, wanden en werkbladen glad en goed schoon te maken?', why='Vloeren, muren en oppervlakken moeten goed onderhouden zijn en gemakkelijk schoon te maken (hoofdstuk II, punt 1).', source=S_B2),
  Q('Heeft de handenwasbak warm en koud stromend water, zeep en iets om de handen hygiënisch te drogen?', why='Hoofdstuk I, punt 4.', source=S_B2),
  Q('Staan schoonmaak- en ontsmettingsmiddelen buiten de ruimte waar met voedsel wordt gewerkt?', why='Hoofdstuk I, punt 10.', source=S_B2),
  Q('Is het schoonmaakplan van deze week afgetekend?', why='Een schoonmaakplan of registratielijst laat zien dat u volgens uw code werkt.', source=S_SV),
  Q('Zijn gaten en kieren gedicht waar ongedierte binnen kan komen?', why='De inspecteur kijkt of er gaten en kieren zijn waar plaagdieren door naar binnen kunnen komen.', source='NVWA, inspecties'),
  Q('Is de keuken vrij van sporen van ongedierte?', why='Er moeten adequate maatregelen worden getroffen om schadelijke organismen te bestrijden (hoofdstuk IX, punt 4).', source=S_B2),
  Q('Gaat afval in bakken die dicht kunnen?', why='Hoofdstuk VI, punt 2.', source=S_B2),
  Q('Foto van de keuken', 'photo'),
 ]),
 ('Personeel en werkwijze', [
  Q('Is iedereen die met voedsel werkt opgeleid in hygiëne voor zijn taak?', why='Hoofdstuk XII, punt 1.', source=S_B2),
  Q('Heeft de persoon die het plan of de code bijhoudt een opleiding in de HACCP-beginselen gehad?', why='Hoofdstuk XII, punt 2.', source=S_B2),
  Q('Dragen medewerkers in de keuken schone werkkleding?', why='Hoofdstuk VIII, punt 1.', source=S_B2),
  Q('Weten medewerkers dat zij diarree, braken of een ontstoken wond meteen moeten melden?', why='Wie zo\'n klacht heeft, meldt dat onmiddellijk en mag niet met voedsel werken als er kans op besmetting is (hoofdstuk VIII, punt 2).', source=S_B2),
  Q('Is er een werkwijze voor het opruimen na overgeven?', why='De NVWA beschrijft wat u doet als er is overgegeven en hoe u zich voorbereidt.', source='NVWA, wat te doen als er is overgegeven'),
  Q('Worden registraties bewaard zo lang als uw code of plan voorschrijft?', why='Overige documenten en verslagen bewaart u gedurende een passende periode (artikel 5, lid 4, onder c).', source=S_VO + ', artikel 5'),
  Q('Zijn de punten uit de laatste NVWA-inspectie opgelost?', why='Na een inspectie krijgt u een brief met de overtredingen en wat u moet verbeteren. Kies N.v.t. als er geen punten waren.', source='NVWA, inspecties'),
 ]),
]


def checklist_panels():
    out, n = [], 1
    for title, qs in CHECK:
        out.append(p('<strong>' + title + '</strong>'))
        out.append(ol([q['text'] for q in qs], n))
        n += len(qs)
    return out


NQ = sum(len(qs) for _, qs in CHECK)

FAQ = [
 ('Moet ik als kleine horecazaak met HACCP werken?', 'Ja. Elk bedrijf dat voedsel bereidt, verwerkt of verkoopt, moet werken met een voedselveiligheidsplan op basis van HACCP. Een vrijstelling voor kleine bedrijven bestaat niet. Wel mag de vorm passen bij de aard en omvang van uw bedrijf (artikel 5, lid 4, van Verordening 852/2004), en met een goedgekeurde hygiënecode is het meeste werk al voor u gedaan.'),
 ('Is een hygiënecode genoeg?', 'Ja, als het een door de NVWA goedgekeurde code is en u er ook echt volgens werkt. De NVWA: "Werkt u met een goedgekeurde hygiënecode? Dan voldoet u aan uw wettelijke plicht om een HACCP-voedselveiligheidsplan te gebruiken."'),
 ('Welke code past bij mijn bedrijf?', 'Restaurants en cafés gebruiken meestal de Hygiënecode voor de horeca. Kinderopvang, welzijn en jeugdzorg: de Hygiënecode voor kleine instellingen. Verpleeghuizen en woonvormen: de Hygiënecode voor zorginstellingen, woonvormen en Defensie. Het volledige overzicht staat bij de ' + CODES + '.'),
 ('Wat zijn de zeven HACCP-beginselen?', 'Gevaren in kaart brengen, kritische beheerspunten bepalen, grenswaarden vaststellen, bewaken, corrigerende maatregelen vastleggen, regelmatig controleren of het werkt, en dit alles vastleggen (artikel 5, lid 2, van Verordening 852/2004).'),
 ('Moet ik mij registreren bij de NVWA?', 'Ja, als u meer dan één keer per jaar voedsel verkoopt. U registreert in MijnNVWA met eHerkenning (een eenmanszaak kan DigiD gebruiken) en bevestigt de registratie elk jaar.'),
 ('Hoe koud moet de koelkast zijn?', 'Gekoeld voedsel bewaart u op ten hoogste 7 °C, tenzij op de verpakking een andere temperatuur staat (artikel 15 van het Warenwetbesluit Bereiding en behandeling van levensmiddelen). Veel keukens zetten de koelkast lager, zodat de 7 °C ook bij vaak openen gehaald wordt.'),
 ('Hoe warm moet warm gehouden eten zijn?', 'Ten minste 60 °C (artikel 15, lid 2, van het Warenwetbesluit Bereiding en behandeling van levensmiddelen).'),
 ('Hoe snel moet ik terugkoelen?', 'Volgens de NVWA moet de temperatuur binnen 5 uur onder 7 °C zijn. Kleine porties, koud stromend water of ijs, roeren en een snelkoeler helpen.'),
 ('Tot welke temperatuur moet ik vlees verhitten?', 'De NVWA noemt voor kip en gehakt 75 °C of hoger, en 60 °C of hoger bij opnieuw opwarmen. Meet het met een digitale kernthermometer.'),
 ('Moet ik de temperaturen opschrijven?', 'Ja. De NVWA schrijft dat u de temperatuur van voedsel regelmatig moet controleren en registreren, en daarvoor een digitale kernthermometer moet hebben. Hoe vaak, staat in uw code of plan.'),
 ('Welke allergenen moet ik melden?', 'De 14 allergenen uit Verordening (EU) 1169/2011: glutenbevattende granen, ei, vis, pinda, noten, soja, melk (inclusief lactose), schaaldieren, weekdieren, selderij, mosterd, sesamzaad, sulfiet en lupine.'),
 ('Mag ik allergenen mondeling doorgeven?', 'Ja, maar dan moet er ergens staan dat klanten ernaar kunnen vragen, bijvoorbeeld op de menukaart of een bordje.'),
 ('Hoe lang moet ik registraties bewaren?', 'De verordening zegt "gedurende een passende periode" (artikel 5, lid 4, onder c) en noemt geen vaste termijn. Uw hygiënecode of plan noemt de termijn: kijk daar en houd u eraan.'),
 ('Moet mijn personeel een opleiding hebben?', 'Ja. Iedereen die met voedsel werkt, moet worden gecontroleerd en opgeleid in hygiëne naar zijn werk, en wie het HACCP-plan of de code toepast, moet een opleiding in de HACCP-beginselen hebben gehad (bijlage II, hoofdstuk XII). Een vast diploma schrijft de verordening niet voor.'),
 ('Wat is voedselveiligheidscultuur?', 'Sinds 2021 staat in bijlage II (hoofdstuk XI bis) dat het bedrijf zorgt voor een passende voedselveiligheidscultuur: betrokkenheid van de leiding, duidelijke taken, open communicatie over afwijkingen, opleiding en toezicht, en genoeg middelen. Dit past bij de aard en omvang van het bedrijf.'),
 ('Wordt een inspectie aangekondigd?', 'Nee. De NVWA kondigt een inspectie niet aan en u bent verplicht mee te werken. Een audit van uw HACCP-systeem kondigt de NVWA wel vooraf aan.'),
 ('Wat kost een boete?', 'De NVWA: "De hoogte van de boete kan variëren van enkele honderden tot duizenden euro\'s." De vaste bedragen staan in het ' + BOETE + '. Voor de meeste overtredingen van de hygiëneregels is dat 525 euro bij 50 of minder werknemers en 1.050 euro bij meer dan 50. Een vieze of slecht onderhouden bedrijfsruimte en het niet bestrijden van ongedierte kosten 1.050 of 2.100 euro. Bij een herhaling binnen twee jaar kan het bedrag hoger worden.'),
 ('Kan de NVWA mijn zaak sluiten?', 'Ja. Bij een ernstige overtreding kan de inspecteur uw bedrijf tijdelijk of permanent sluiten, bijvoorbeeld als er direct gevaar is voor de volksgezondheid.'),
 ('Worden de uitslagen openbaar?', 'Ja. De NVWA publiceert de resultaten van inspecties in horeca, ambacht en retail op haar website met inspectieresultaten.'),
 ('Wat is verscherpt toezicht?', 'U komt onder verscherpt toezicht als de NVWA binnen 2 jaar 3 keer of vaker zware overtredingen ziet en daar telkens een rapport van bevindingen van opmaakt.'),
 ('Kan ik minder vaak inspectie krijgen?', 'Ja. Schakelt u via het programma Checkpunt Voedselveiligheid een controle- of adviesbureau in en voldoet u aan de eisen, dan komt de NVWA alleen na een melding en soms voor een steekproef.'),
 ('Geldt dit ook voor kinderdagverblijven en zorginstellingen?', 'Ja. De NVWA noemt ziekenhuizen, kinderdagverblijven en verpleeghuizen uitdrukkelijk. Voor kinderopvang en zorg zijn er eigen goedgekeurde hygiënecodes.'),
 ('Moet ik mijn eigen plan laten goedkeuren?', 'De NVWA beoordeelt een eigen plan als zij langskomt voor een inspectie of audit, en keurt het goed als het aan de wettelijke eisen voldoet. Het plan moet in ieder geval de zeven HACCP-beginselen volgen.'),
 ('Belt of appt de NVWA?', 'Nee. De NVWA neemt over inspecties alleen per brief of e-mail contact op en stuurt geen WhatsApp-berichten. Twijfelt u, neem dan zelf contact op met de NVWA.'),
 ('Kan ik de keukenronde met WhatsApp of Telegram doen?', 'Ja, met Quickler legt u de ronde vast via WhatsApp of Telegram, met spraakberichten, tekst en foto\'s, en krijgt u het rapport in uw eigen format als PDF of Word. Quickler is geen hygiënecode en vervangt uw plan niet.'),
 ('Wat kost Quickler?', '14 dagen gratis zonder kaart, daarna [[price:month]] per telefoonnummer per maand, of [[price:year]] per jaar vooruit (2 maanden gratis). Geen contract.'),
]

GUIDE = dict(
 slug='haccp-hygienecode', locale='nl_NL', htmllang='nl', home='/nl/',
 homeLabel='Terug naar de startpagina van Quickler', tg='/nl/', tgLabel='WhatsApp of Telegram',
 day='Bijgewerkt op 5 december 2026', modified='2026-12-05', eyebrow='Gids · Voedselveiligheid', inshort='Kort samengevat', guide='De volledige gids',
 faqlabel='Veelgestelde vragen', ledeQ='Het antwoord', introQ='Over deze pagina', takeQ='Te doen',
 title='HACCP en hygiënecode voor keukens: de complete gids (horeca, zorg, kinderopvang) | Quickler',
 desc=f'Wie met HACCP of een hygiënecode moet werken, wat Verordening 852/2004 van uw keuken vraagt, registratie bij de NVWA, temperaturen (7 °C, 60 °C, terugkoelen), allergenen, opleiding, de inspectie, boetebedragen en een checklist van {NQ} vragen. Met {len(FAQ)} veelgestelde vragen.',
 h1='HACCP en hygiënecode voor keukens in horeca, zorg en kinderopvang: alles wat u moet weten, stap voor stap.',
 lede='Bereidt, verwerkt of verkoopt u voedsel, in een restaurant, een verpleeghuis of een kinderdagverblijf? Dan moet u werken met een voedselveiligheidsplan op basis van HACCP. Dat mag een eigen plan zijn of een door de NVWA goedgekeurde hygiënecode van uw branche. Deze gids legt uit wat de Europese hygiëneverordening 852/2004 en de Warenwet precies van uw keuken vragen, welke temperaturen gelden, wat de inspecteur van de NVWA bekijkt en wat een boete kost. Aan het eind staat een checklist van ' + str(NQ) + ' vragen die u met uw telefoon kunt doorlopen. Dit is een praktische gids, geen juridisch advies.',
 take=['Elk bedrijf of elke instelling die voedsel bereidt, verwerkt of verkoopt, werkt met een HACCP-voedselveiligheidsplan. Ook ziekenhuizen, kinderdagverblijven en verpleeghuizen.',
  'Het eenvoudigst is een door de NVWA goedgekeurde hygiënecode van uw branche. Daarmee voldoet u aan de plicht, als u er ook echt volgens werkt.',
  'Verkoopt u meer dan één keer per jaar voedsel, registreer dan in MijnNVWA en bevestig de registratie elk jaar.',
  'Koelen op ten hoogste 7 °C, warm houden op ten minste 60 °C, terugkoelen binnen 5 uur onder 7 °C. Meet met een digitale kernthermometer en schrijf het op.',
  'Informeer klanten over de 14 allergenen, zorg dat iedereen die met voedsel werkt in hygiëne is opgeleid, en houd de keuken schoon en vrij van ongedierte.',
  'De NVWA komt onaangekondigd. De vaste boete voor de meeste hygiëneovertredingen is 525 euro (tot en met 50 werknemers) of 1.050 euro, en bij direct gevaar kan de zaak dicht.'],
 panels=[
  ('Wat is HACCP en wat is een hygiënecode?', p(
    'HACCP staat voor Hazard Analysis and Critical Control Points. U brengt in kaart wat er met voedsel mis kan gaan in uw bedrijf, en u legt vast hoe u dat voorkomt en controleert. De NVWA: "Uw bedrijf moet werken met een voedselveiligheidsplan of hygiënecode op basis van het HACCP-systeem."',
    'De plicht staat in artikel 5, lid 1, van Verordening (EG) nr. 852/2004: "Exploitanten van levensmiddelenbedrijven dragen zorg voor de invoering, de uitvoering en de handhaving van één of meer permanente procedures die gebaseerd zijn op de HACCP-beginselen."',
    'Een hygiënecode is een gids van uw branche die die procedures al voor u uitwerkt. De verordening staat dat uitdrukkelijk toe (artikel 4, lid 6): "Exploitanten van levensmiddelenbedrijven mogen de in de artikelen 7 tot en met 9 bedoelde gidsen als hulpmiddel gebruiken om aan hun verplichtingen ingevolge deze verordening te voldoen." In Nederland keurt de minister een code goed na advies van de NVWA (artikel 4 van het ' + HYG + ').',
    'U kiest dus: zelf een plan opstellen, dat de NVWA bij een inspectie of audit beoordeelt, of een goedgekeurde code gebruiken. De NVWA noemt de code "makkelijker".',
    'Bronnen: ' + HACCP + '; ' + WERKEN + '; ' + VO + '.')),
  ('Welke hygiënecode past bij u?', p('De NVWA houdt een overzicht bij van alle goedgekeurde codes. De codes die u in een keuken het vaakst tegenkomt:'),
    ul(['<strong>Restaurant, café, hotel, cafetaria:</strong> de Hygiënecode voor de horeca (van Koninklijke Horeca Nederland). De NVWA schrijft dat de meeste horecaondernemers deze code gebruiken.',
      '<strong>Kinderopvang, welzijn, maatschappelijke dienstverlening, jeugdzorg:</strong> de Hygiënecode voor kleine instellingen in kinderopvang, welzijn, maatschappelijke dienstverlening en jeugdzorg (van de Branchevereniging Maatschappelijke Kinderopvang).',
      '<strong>Verpleeghuis, zorginstelling, woonvorm:</strong> de Hygiënecode voor zorginstellingen, woonvormen en Defensie (van het Voedingscentrum).',
      '<strong>Bakkerij:</strong> de Hygiënecode voor de brood- en banketbakkerij.',
      '<strong>Catering:</strong> de Hygiënecode voor de contract- en inflightcatering.',
      '<strong>Ook op de lijst:</strong> codes voor ambachtelijke ijsbereiding, slagers en poeliers, de visdetailhandel, de AGF-detailhandel, supermarkten (CBL) en restaurantketens (STOR).']),
    p('Codes worden herzien. Werk altijd met de nieuwste versie: vraag die op bij uw branchevereniging. Het volledige, actuele overzicht staat bij de ' + CODES + '.')),
  ('Voor wie geldt het?', ul([
    '<strong>Elk levensmiddelenbedrijf.</strong> De NVWA: de plicht geldt voor elk bedrijf dat met levensmiddelen of diervoeder werkt.',
    '<strong>Instellingen.</strong> De NVWA noemt ziekenhuizen, kinderdagverblijven en verpleeghuizen met naam. Ook particulieren die af en toe eten en drinken verkopen, vanuit huis of op markten en evenementen, vallen onder de regels.',
    '<strong>Registratie.</strong> Verkoopt u meer dan één keer per jaar voedsel, dan registreert u zich bij de NVWA in MijnNVWA. Dat doet u met eHerkenning, of met DigiD als u een eenmanszaak heeft. De registratie bevestigt u elk jaar. Wie maar één keer per jaar voedsel verkoopt, hoeft niet te registreren. De Europese basis is artikel 6, lid 2, van de verordening: u meldt elke inrichting en houdt de gegevens actueel, ook bij een wezenlijke wijziging of sluiting.',
    '<strong>Geen vrijstelling voor kleine bedrijven.</strong> De regels gelden voor iedereen. Wel zegt artikel 5, lid 4, dat u de naleving aantoont "rekening houdend met de aard en de omvang van het levensmiddelenbedrijf", en ook de documenten passen bij de aard en omvang (lid 2, onder g). Een klein kinderdagverblijf hoeft dus geen fabrieksdossier te maken.']),
    p('Bronnen: ' + WERKEN + '; ' + VW + '; ' + STAP + '; ' + VO + '.')),
  ('De zeven HACCP-beginselen, zoals de wet ze noemt', p('Artikel 5, lid 2, van Verordening 852/2004 somt ze op. In gewone woorden, met tussen haakjes de letter uit de wet:'),
    ol(['<strong>Gevaren in kaart brengen (a).</strong> Wat kan er misgaan? De NVWA noemt vier soorten: microbiologisch (bacteriën, schimmels, virussen, bijvoorbeeld door een verkeerde bewaartemperatuur), chemisch (zoals resten van bestrijdingsmiddelen), fysisch (stukjes glas, hout of metaal) en allergenen.',
      '<strong>Kritische beheerspunten bepalen (b).</strong> De stappen waar controle nodig is om een gevaar te voorkomen of te beperken. In een keuken zijn dat vaak koelen, verhitten, warm houden en terugkoelen.',
      '<strong>Grenswaarden vaststellen (c).</strong> Per beheerspunt: wat is nog goed en wat niet? Bijvoorbeeld: de koelkast ten hoogste 7 °C.',
      '<strong>Bewaken (d).</strong> Meet en controleer, zodat u ingrijpt voordat een grens wordt overschreden.',
      '<strong>Corrigerende maatregelen (e).</strong> Leg vast wat u doet als het misgaat, bijvoorbeeld: product weggooien, koelkast laten repareren.',
      '<strong>Controleren of het werkt (f).</strong> Regelmatig nagaan of de aanpak echt werkt.',
      '<strong>Vastleggen (g).</strong> documenten en registers die "aan de aard en de omvang van het levensmiddelenbedrijf aangepast" zijn, waarmee u aantoont dat u de stappen echt uitvoert.']),
    p('Na de opsomming staat in de wet: "Ingeval het product, de verwerking of een stadium daarvan enige wijziging ondergaat, dient de exploitant van het levensmiddelenbedrijf de procedure te herzien en waar nodig aan te passen." Een nieuw menu, een nieuwe oven of een andere werkwijze is dus een moment om uw plan na te lopen.',
      'Volgens lid 4 moet u verder de naleving aantonen zoals de NVWA dat verlangt, zorgen dat de documenten van uw procedures "altijd geactualiseerd" zijn, en "alle overige documenten en verslagen gedurende een passende periode" bewaren.',
      'Bronnen: ' + VO + '; ' + WERKEN + '.')),
  ('Wat bijlage II van uw keuken vraagt', p('Artikel 4, lid 2, verplicht elk bedrijf na de primaire productie, dus ook elke keuken, om zich te houden aan de algemene hygiënevoorschriften van bijlage II. Die gaan over de praktijk van elke dag. Wat er per hoofdstuk staat:'),
    ul(['<strong>Hoofdstuk I, de ruimte.</strong> "Bedrijfsruimten voor levensmiddelen moeten schoon zijn en goed worden onderhouden." Verder: genoeg toiletten met spoeling, die niet rechtstreeks uitkomen in de ruimte waar met voedsel wordt gewerkt; genoeg wasbakken voor de handen met warm en koud stromend water en middelen om de handen te wassen en hygiënisch te drogen; goede ventilatie en verlichting; goede afvoer; waar nodig een plek om om te kleden; en schoonmaak- en ontsmettingsmiddelen niet opgeslagen in een ruimte waar met voedsel wordt gewerkt. Ook moet er voldoende koelruimte zijn met de mogelijkheid de temperatuur te bewaken en zo nodig te registreren.',
      '<strong>Hoofdstuk II, waar u bereidt.</strong> Vloeren, muren, deuren en werkoppervlakken goed onderhouden, gemakkelijk schoon te maken en waar nodig te ontsmetten, van glad, afwasbaar en niet-giftig materiaal. Plafonds zo dat zich geen vuil ophoopt. Ramen die open kunnen naar buiten krijgen horren die u makkelijk schoonmaakt. Waar nodig voorzieningen om gereedschap schoon te maken en voedsel te wassen, met warm en koud water.',
      '<strong>Hoofdstuk III, tijdelijke en mobiele plekken.</strong> Kraam, tent, foodtruck en een woning waar regelmatig voedsel voor de verkoop wordt bereid: voor zover redelijk dezelfde zorg, onder meer handen wassen, schoon te maken oppervlakken, drinkwater en temperatuurbewaking.',
      '<strong>Hoofdstuk IV, vervoer.</strong> Schone bakken en voertuigen, gescheiden van andere lading, en waar nodig op temperatuur.',
      '<strong>Hoofdstuk V, gereedschap en apparatuur.</strong> Alles wat met voedsel in aanraking komt, afdoende schoonmaken en zo nodig ontsmetten, "zo frequent" dat elk gevaar van verontreiniging wordt vermeden, en zo plaatsen dat ook de ruimte eromheen goed schoon te maken is.',
      '<strong>Hoofdstuk V bis, voedsel doneren.</strong> Voedsel mag u doneren als u eerst nagaat of het veilig is, onder meer: binnen de te-gebruiken-tot-datum, een intacte verpakking en de juiste bewaartemperatuur.',
      '<strong>Hoofdstuk VI, afval.</strong> Zo snel mogelijk uit de ruimte, in afsluitbare bakken, en een afvalplek die schoon en vrij van dieren en ongedierte blijft.',
      '<strong>Hoofdstuk VII, water.</strong> Gebruik drinkwater waar voedsel niet verontreinigd mag raken. IJs dat met voedsel in aanraking komt, maakt u van drinkwater.',
      '<strong>Hoofdstuk VIII, persoonlijke hygiëne.</strong> Iedereen in de keuken houdt een zeer goede persoonlijke hygiëne aan en draagt schone, waar nodig beschermende kleding. Wie een via voedsel overdraagbare ziekte heeft, of bijvoorbeeld geïnfecteerde wonden, een huidinfectie of diarree, werkt niet met voedsel als er kans op besmetting is, en meldt de klachten onmiddellijk.',
      '<strong>Hoofdstuk IX, het voedsel zelf.</strong> Geen bedorven of besmette grondstoffen aannemen; alles bewaren zodat het niet bederft of besmet raakt; ongedierte bestrijden en huisdieren weren uit ruimten waar voedsel wordt bewerkt of opgeslagen; de koudeketen niet onderbreken; na verhitten zo snel mogelijk terugkoelen; veilig ontdooien; giftige of oneetbare stoffen apart en met etiket opslaan; en gerei dat met een allergeen is gebruikt eerst schoonmaken en controleren op zichtbare resten voordat het voor ander voedsel wordt gebruikt.',
      '<strong>Hoofdstuk X, verpakking.</strong> Verpakkingen mogen geen bron van besmetting zijn en worden schoon opgeslagen.',
      '<strong>Hoofdstuk XI, warmtebehandeling.</strong> Alleen voor voedsel in hermetisch gesloten verpakkingen, zoals inmaak. Voor de meeste keukens niet van belang.',
      '<strong>Hoofdstuk XI bis, voedselveiligheidscultuur.</strong> Sinds 2021: de leiding toont betrokkenheid, rollen en taken zijn duidelijk, iedereen kent de gevaren, afwijkingen worden open besproken, het personeel krijgt opleiding en toezicht, en er zijn genoeg middelen. "Bij de toepassing van de voedselveiligheidscultuur wordt rekening gehouden met de aard en de omvang van het levensmiddelenbedrijf."',
      '<strong>Hoofdstuk XII, opleiding.</strong> Iedereen die met voedsel omgaat, wordt "gecontroleerd en opgeleid en/of gevormd op het gebied van de hygiëne, naar gelang van hun beroepsactiviteit". Wie het HACCP-plan of de code opstelt, bijhoudt of toepast, heeft "de nodige opleiding inzake de beginselen van HACCP" gekregen.']),
    p('Bron: ' + VO + ', bijlage II. De tekst tussen aanhalingstekens komt letterlijk uit de Nederlandse geconsolideerde versie.')),
  ('Temperaturen: wat de wet en de NVWA zeggen', ul([
    '<strong>Koelen: ten hoogste 7 °C.</strong> Gekoeld voedsel waar de maker geen andere bewaartemperatuur op heeft gezet, of dat niet is voorverpakt, bewaart en vervoert u op ten hoogste 7 °C (artikel 15, lid 1, van het Warenwetbesluit Bereiding en behandeling van levensmiddelen). Staat er wel een temperatuur op de verpakking, dan geldt die.',
    '<strong>Vriezen: -18 °C of lager</strong> voor diepvriesproducten (NVWA).',
    '<strong>Warm houden: ten minste 60 °C.</strong> Verhit bederfelijk voedsel dat klaar is om te eten, mag u warm voorhanden houden als het ten minste 60 °C is (artikel 15, lid 2).',
    '<strong>Verhitten.</strong> De NVWA noemt voor kip en gehakt 75 °C of hoger, en bij opnieuw opwarmen 60 °C of hoger.',
    '<strong>Terugkoelen.</strong> Serveert u verhit eten niet direct, koel het dan zo snel mogelijk terug (bijlage II, hoofdstuk IX, punt 6). De NVWA: binnen 5 uur onder 7 °C.',
    '<strong>Ongekoeld uitstallen.</strong> Een uitzondering op de 7 °C kan tot ten hoogste 24 uur na bereiding, maar alleen als uw goedgekeurde hygiënecode dat voor dat product regelt (artikel 15, lid 5).',
    '<strong>Meten en vastleggen.</strong> De NVWA verwacht een digitale kern- of steekthermometer en wil dat u de temperatuur van voedsel regelmatig controleert en registreert. Hoe vaak, staat in uw code of plan.']),
    p('Bronnen: ' + BB15 + '; ' + SCHOON + '; ' + INSP + '.')),
  ('Datum, opslag en allergenen', ul([
    '<strong>Datumsticker.</strong> Alle producten in de koeling krijgen een sticker met datum, zodat iedereen weet wanneer ze gemaakt zijn en wanneer ze weg moeten. Bij zelf bereid, onverpakt bederfelijk voedsel plakt u de bereidingsdatum erop.',
    '<strong>Houdbaarheid.</strong> Bederfelijke producten hebben een te-gebruiken-tot-datum (TGT), andere een ten-minste-houdbaar-tot-datum (THT). Verkoop niets na de verstreken datum. Op de verpakking staat ook hoe lang het na openen goed blijft.',
    '<strong>Kruisbesmetting.</strong> Zet verhit voedsel boven rauw voedsel in de koeling en maak gerei schoon voordat u een ander ingrediënt snijdt.',
    '<strong>De 14 allergenen</strong> uit Verordening (EU) 1169/2011: glutenbevattende granen, ei, vis, pinda, noten, soja, melk (inclusief lactose), schaaldieren, weekdieren, selderij, mosterd, sesamzaad, sulfiet en lupine.',
    '<strong>Hoe u informeert.</strong> Bij voorverpakte producten staat het op het etiket. Bij onverpakt voedsel, zoals in de horeca, zorginstellingen, catering en bij bakkers, geeft u de informatie op een andere manier: via menukaart of schapkaartjes, of mondeling, maar dan moet er ergens staan dat klanten ernaar kunnen vragen. De regels staan in de Warenwetregeling Allergeneninformatie niet-voorverpakte levensmiddelen.',
    '<strong>Gerei en allergenen.</strong> Gerei dat met een allergeen is gebruikt, maakt u eerst schoon en controleert u op zichtbare resten voordat het voor voedsel zonder dat allergeen wordt gebruikt (bijlage II, hoofdstuk IX, punt 9).']),
    p('Bronnen: ' + SCHOON + '; ' + INSP + '; ' + ALL + '; ' + VO + '.')),
  ('Een uitgewerkt voorbeeld (fictief): kinderopvang met eigen keukentje', p(
    'Dit is een <strong>fictief voorbeeld</strong>. Kinderdagverblijf De Kleine Beer heeft twee groepen en een kleine keuken waar medewerkers lunch en tussendoortjes maken voor 24 kinderen.'),
    ol(['<strong>Registratie.</strong> De leidinggevende registreert de locatie in MijnNVWA en bevestigt de registratie elk jaar.',
      '<strong>Code kiezen.</strong> De organisatie werkt met de Hygiënecode voor kleine instellingen in kinderopvang, welzijn, maatschappelijke dienstverlening en jeugdzorg, die op de lijst van de NVWA staat. De leidinggevende vraagt de nieuwste versie op bij de branchevereniging.',
      '<strong>Temperatuur.</strong> Elke ochtend meet een medewerker de koelkast (5 °C, dus onder de 7 °C) en de vriezer (-19 °C) en schrijft het op de lijst uit de code. Er ligt een digitale kernthermometer in de la.',
      '<strong>Opslag.</strong> Zelfgemaakte soep gaat in kleine bakken terug in de koeling, met een sticker met de datum van vandaag, boven de rauwe groente.',
      '<strong>Allergenen.</strong> Per maaltijd hangt een lijst op de groep, met de namen van kinderen met een allergie. Het mes waarmee het notenbrood is gesneden, gaat eerst in de vaatwasser.',
      '<strong>Opleiding.</strong> Iedereen die in de keuken werkt, heeft uitleg over hygiëne gehad die past bij zijn taak. De leidinggevende die de code bijhoudt, heeft een cursus over HACCP gevolgd.',
      '<strong>Ziekte.</strong> Een medewerker met diarree meldt zich en werkt die dag niet in de keuken.',
      '<strong>Bewaren.</strong> De ingevulde lijsten gaan in een map en blijven bewaard zo lang als de code voorschrijft.',
      '<strong>Inspectie.</strong> De NVWA komt onaangekondigd. De leidinggevende laat de inspecteur binnen en laat de code, de lijsten en de keuken zien.']),
    p('Bronnen: ' + CODES + '; ' + SCHOON + '; ' + VO + '.')),
  ('Hulp, opleiding en de kennistest', ul([
    '<strong>Opleiding is verplicht, een vast diploma niet.</strong> Bijlage II, hoofdstuk XII, eist dat iedereen die met voedsel werkt in hygiëne is opgeleid naar zijn taak, en dat wie het plan of de code toepast een HACCP-opleiding heeft gehad. Welke cursus, mag u zelf kiezen. De NVWA wijst op opleidingen, uw branchevereniging en adviesbureaus.',
    '<strong>Kennistest.</strong> De NVWA heeft een anonieme kennistest voedselveilig werken. De NVWA kan uw antwoorden niet inzien. Een goede uitslag toont kennis aan, niet dat u aan de regels voldoet.',
    '<strong>Checklist van de NVWA.</strong> De NVWA raadt aan haar checklist Voedselveilig werken bijvoorbeeld elke week in te vullen. Het is een hulpmiddel, geen garantie dat de inspecteur niets vindt.',
    '<strong>Controle- of adviesbureau.</strong> Schakelt u via het programma Checkpunt Voedselveiligheid een bureau in en voldoet u aan de eisen, dan komt de NVWA minder vaak: alleen na een melding en soms voor een steekproef. Bij openbaarmaking krijgt u dan het oordeel "voldoet".']),
    p('Bronnen: ' + VO + '; ' + STAP + '; ' + INSP + '; ' + VW + '.')),
  ('Wat de inspecteur van de NVWA bekijkt', p('De NVWA beschrijft een horeca-inspectie zo:'),
    ol(['<strong>Wie u bent.</strong> De inspecteur legitimeert zich en controleert uw KvK-gegevens.',
      '<strong>Uw code of plan.</strong> De inspecteur vraagt naar de hygiënecode of een ander goedgekeurd voedselveiligheidsplan.',
      '<strong>De keuken.</strong> Is die veilig en schoon? Zijn plafonds, wanden en vloeren goed schoon te maken? Zijn er gaten en kieren waar plaagdieren door kunnen? Heeft u de juiste materialen om schoon te maken?',
      '<strong>Temperaturen.</strong> De inspecteur meet de koelkast en de bain-marie of warmhoudkast en vraagt naar uw digitale kernthermometer.',
      '<strong>Datumstickers</strong> op de producten in de koeling.',
      '<strong>Een monster.</strong> Van zelf verhit eten kan een beetje mee naar het laboratorium, om te kijken of er niet te veel bacteriën in zitten en of er schoon is gewerkt.',
      '<strong>Allergenen.</strong> Uw kennis en hoe u gasten informeert, bijvoorbeeld via het menu.',
      '<strong>Bevindingen.</strong> De inspecteur bespreekt wat beter moet. Is er iets niet in orde, dan krijgt u een brief met de overtredingen, wat u moet doen en of de NVWA terugkomt.']),
    p('U bent verplicht mee te werken en de inspecteur binnen te laten, ook als het niet uitkomt. De NVWA houdt risicogericht toezicht: bedrijven met meer risico of eerdere overtredingen worden vaker bezocht. Bij slagerijen, poeliers, visspeciaalzaken en vlees- en visverwerkers neemt de NVWA ook veegmonsters van werkbladen.',
      'Leg voor een bezoek klaar: uw code of plan, de temperatuurlijsten, de allergeneninformatie, het schoonmaakplan, bewijs van opleiding en de brief van de vorige inspectie.',
      'Bronnen: ' + INSP + '; ' + WERKEN + '.')),
  ('Registraties bijhouden en bewaren', ul([
    '<strong>Wat de wet zegt.</strong> De documenten van uw procedures zijn "altijd geactualiseerd" en u bewaart "alle overige documenten en verslagen gedurende een passende periode" (artikel 5, lid 4, onder b en c). Een vaste termijn noemt de verordening niet.',
    '<strong>De termijn in de praktijk.</strong> Uw hygiënecode of eigen plan noemt hoe lang u bewaart. Houd u aan die termijn, zodat u bij een inspectie kunt laten zien dat u ook vorige maanden volgens de regels werkte.',
    '<strong>Wat u bijhoudt.</strong> Uw code of plan, de metingen bij de kritische beheerspunten (zoals temperatuurlijsten), afwijkingen en wat u eraan deed, uw controles of het systeem werkt, het schoonmaakplan, de allergeneninformatie en bewijs van opleiding.',
    '<strong>Vorm.</strong> Vrij. De NVWA noemt een lijst uit de hygiënecode, gekochte registratielijsten of zelf iets bijhouden, ook in een schrift. Digitaal mag ook, zolang de inhoud klopt en u het kunt laten zien.']),
    p('Bronnen: ' + VO + '; ' + SCHOON + '.')),
  ('Boetes en handhaving', p('De NVWA schrijft dat de gevolgen afhangen van de overtreding:'),
    ul(['<strong>Lichte overtreding:</strong> u lost het op, zonder officiële waarschuwing of boete.',
      '<strong>Officiële waarschuwing:</strong> schriftelijk; u moet de overtreding oplossen.',
      '<strong>Boete:</strong> "De hoogte van de boete kan variëren van enkele honderden tot duizenden euro\'s."',
      '<strong>Sluiting:</strong> bij een ernstige overtreding kan de inspecteur uw bedrijf tijdelijk of permanent sluiten, bijvoorbeeld bij direct gevaar voor de volksgezondheid.',
      '<strong>Verscherpt toezicht:</strong> als de NVWA binnen 2 jaar 3 keer of vaker zware overtredingen ziet en telkens een rapport van bevindingen opmaakt.',
      '<strong>Openbaar:</strong> de NVWA publiceert de inspectieresultaten van horeca, ambacht en retail op haar website.']),
    p('<strong>De vaste bedragen</strong> staan in de bijlage bij het ' + BOETE + ' (versie 14 juni 2026). Kolom I geldt als u op de dag van de overtreding 50 of minder werknemers had, kolom II bij meer dan 50:'),
    ul(['een overtreding van de hygiëneverordening in het algemeen: 525 of 1.050 euro (rij C-27.3);',
      'een bedrijfsruimte die niet schoon of niet goed onderhouden is (bijlage II, hoofdstuk I, punt 1): 1.050 of 2.100 euro (rij C-27.1);',
      'ongedierte niet afdoende bestreden (bijlage II, hoofdstuk IX, punt 4, eerste zin): 1.050 of 2.100 euro (rij C-27.2);',
      'gekoeld voedsel warmer dan toegestaan (artikel 15, lid 1, Warenwetbesluit Bereiding en behandeling): 525 of 1.050 euro (rij C-20.25).']),
    p('Bij een bedrijf met een omzet van ten minste tien miljoen euro kan de boete in plaats daarvan één procent van de jaaromzet zijn. Bent u voor een soortgelijke overtreding al eerder beboet en is die boete minder dan twee jaar geleden onherroepelijk geworden, dan kan het bedrag hoger worden (artikel 3 van het besluit).',
      '<strong>Pas op voor oplichting.</strong> De NVWA neemt over inspecties alleen per brief of e-mail contact op, niet via WhatsApp of telefoon.',
      'Bronnen: ' + STAP + '; ' + INSP + '; ' + BOETE + '.')),
  ('Veelgemaakte fouten', ol([
    '<strong>Geen code of plan,</strong> of een code van een andere branche.',
    '<strong>Wel een code, maar geen lijsten:</strong> u kunt niet laten zien dat u ernaar werkt.',
    '<strong>Een oude versie van de code</strong> in de kast.',
    '<strong>Het plan niet aangepast</strong> na een nieuw menu, een nieuwe oven of een andere werkwijze.',
    '<strong>Geen digitale kernthermometer.</strong>',
    '<strong>Een koelkast boven de 7 °C</strong>, of warm eten onder de 60 °C.',
    '<strong>Te langzaam terugkoelen:</strong> een grote pan soep op het fornuis laten afkoelen.',
    '<strong>Geen datumstickers</strong> op zelf bereid voedsel in de koeling.',
    '<strong>Allergeneninformatie verouderd</strong> na een nieuw recept, of personeel dat het niet weet.',
    '<strong>Schoonmaakmiddelen tussen het voedsel.</strong>',
    '<strong>Gaten en kieren niet gedicht,</strong> sporen van muizen.',
    '<strong>Geen opleiding</strong> voor nieuwe of tijdelijke medewerkers.',
    '<strong>De jaarlijkse bevestiging van de NVWA-registratie vergeten.</strong>',
    '<strong>Reageren op een "NVWA"-appje.</strong> De NVWA stuurt geen WhatsApp-berichten.']),
    p('Gebaseerd op wat de NVWA en Verordening 852/2004 beschrijven.')),
  ('Wat u vastlegt: de checklist voor uw keukenronde', p('Deze ' + str(NQ) + ' vragen zijn dezelfde als in de Check van Quickler. Ja is steeds het goede antwoord. Kies N.v.t. als een vraag niet voor uw keuken geldt, bijvoorbeeld omdat u niets warm houdt. Het is geen verplicht formulier: uw code of plan blijft leidend.'),
    *checklist_panels(),
    p('Bronnen: ' + VO + '; ' + BB15 + '; ' + SCHOON + '; ' + INSP + '; ' + ALL + '.')),
  ('Verwante regels', ul([
    '<strong>Verordening (EG) nr. 178/2002</strong>, de algemene levensmiddelenverordening, met onder meer de definitie van levensmiddelen.',
    '<strong>Verordening (EG) nr. 2073/2005</strong> over microbiologische criteria.',
    '<strong>Verordening (EU) nr. 1169/2011</strong> over voedselinformatie, met de 14 allergenen.',
    '<strong>Warenwetbesluit Bereiding en behandeling van levensmiddelen</strong>, met de temperaturen (' + BB15 + ').',
    '<strong>Warenwetbesluit hygiëne van levensmiddelen</strong>, dat het in Nederland verbiedt in strijd met de Europese verordening te handelen en regelt hoe hygiënecodes worden goedgekeurd (' + HYG + ').',
    '<strong>Legionella.</strong> Over de waterinstallatie, douches en kranen leest u meer in onze gids <a href="/nl/legionellapreventie/">legionellapreventie</a>.',
    '<strong>Brandveiligheid van de keuken.</strong> Zie de gids <a href="/nl/brandveiligheid-checklist/">brandveiligheid: de checklist</a>.',
    '<strong>Schoonmaakmiddelen.</strong> Zie de gids <a href="/nl/register-gevaarlijke-stoffen/">register van gevaarlijke stoffen</a>.',
    '<strong>Risico\'s voor uw personeel.</strong> Zie de gids over de <a href="/nl/rie-risico-inventarisatie-en-evaluatie/">RI&amp;E</a>.']),
    p('Bronnen: ' + WERKEN + '; ' + VO + '.')),
  ('De keukenronde doen met uw telefoon en Quickler', p(
    'Het lastige aan voedselveiligheid is zelden de regel zelf. Het is het elke dag opschrijven en netjes bewaren. Met Quickler loopt u de ronde en antwoordt u via WhatsApp of Telegram, met spraakberichten, tekst of foto\'s. Quickler zet alles op zijn plek, in uw eigen format, en u krijgt het rapport als PDF of Word.',
    'Wat u niet zegt, verzint Quickler niet. Wie de ronde loopt, hoeft geen nieuwe app te installeren. Elke wijziging die u in het rapport maakt, staat ook in de downloads.',
    'Bij een keukenronde als in het voorbeeld zegt u de temperaturen en maakt u een foto van de lijst, de thermometer of de datumstickers. Wat goed of fout is en welke maatregel u neemt, blijft uw beslissing. Quickler is een manier om de ronde vast te leggen, geen goedgekeurde hygiënecode.',
    '14 dagen gratis, zonder kaart. Daarna [[price:month]] per telefoonnummer per maand, of [[price:year]] per jaar vooruit (2 maanden gratis). Geen contract.')),
  ('Wat Quickler niet doet', p('Quickler vervangt uw oordeel niet en bepaalt niet voor u wat veilig is. Het voedselveiligheidsplan, de code en de verantwoordelijkheid blijven bij uw bedrijf. Quickler bespaart u het opnieuw uitschrijven van wat u al gezegd en gefotografeerd heeft.')),
 ],
 faq=FAQ,
 more=None)

# The problem / How Quickler solves it panels (17 Dec 2026).
from country_guides_solve import solve_panels
GUIDE['problem'], GUIDE['solve'] = solve_panels('nl', **{'pt': 'Temperaturen en schoonmaak, opgeschreven op het moment zelf', 'p': 'Elk bedrijf of elke instelling die voedsel bereidt, verwerkt of verkoopt, werkt met een HACCP-voedselveiligheidsplan. Koelen op ten hoogste 7 °C, warm houden op ten minste 60 °C, terugkoelen binnen 5 uur onder 7 °C, meten met een digitale kernthermometer en opschrijven. De NVWA komt onaangekondigd, en wat u hebt opgeschreven is wat u kunt laten zien.', 'st': 'De keukenronde en de temperaturen in één Registratie', 's1': 'Bouw een Check vanuit uw hygiënecode of uw eigen keukenlijst. Vragen: koelkast en vriezer (temperatuur, binnen uw grens: ja of nee), warmhouden (temperatuur), terugkoelen (tijd en temperatuur), schoonmaak gedaan, allergenen aangegeven, ongedierte gezien.', 's2': 'Stuur de Check naar de kok of de keukenverantwoordelijke, nu of herhaald op de dagen die u kiest, bijvoorbeeld elke dag.', 's3': 'Hij of zij stuurt de gemeten waarde als tekst of spraakbericht en een foto van de thermometer of het label.', 's4': 'Elk antwoord blijft bewaard met zijn foto, wie het stuurde en wanneer. Een nee bij “binnen uw grens” kan volgens een regel van u als Gebrek op de Taaklijst komen.', 's5': 'Deel de Link zonder login of download PDF of Word in uw eigen opmaak, en een spreadsheet of CSV van de temperaturen.', 'nots': 'Het meet niets, zegt niet of een waarde veilig is en spreekt niet namens de NVWA.'})
