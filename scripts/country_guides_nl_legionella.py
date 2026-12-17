# Dutch legionella prevention guide (4 Dec 2026, quality pass). Sources read in full on 4 Dec 2026: Drinkwaterbesluit
# (BWBR0030111, version in force 15 Aug 2026; hoofdstuk 4 unchanged since 1 Jan 2024), Regeling legionellapreventie in
# drinkwater en warm tapwater (BWBR0030166, version 1 Jan 2024, incl. bijlage 2 and 3), Arbobesluit (version 1 Aug 2026)
# art. 4.85 and 4.87b, Beleidsregel boeteoplegging arbeidsomstandighedenwetgeving (11 Feb 2025), Besluit bouwwerken
# leefomgeving art. 3.109/3.110/4.202/4.203, and the ILT, RIVM, Iplo, Ondernemersplein and Rijksoverheid pages linked below.
# CHECK is the single list behind both the page checklist and the Check spec legionellapreventie.json.
from country_guides_texts import ul, p, a
def ol(items, start=1): return (f'<ol start="{start}">' if start != 1 else '<ol>') + ''.join(f'<li>{i}</li>' for i in items) + '</ol>'

W = 'https://wetten.overheid.nl/jci1.3:c:'
DWB = a(W + 'BWBR0030111&hoofdstuk=4', 'Drinkwaterbesluit, hoofdstuk 4')
DWB35 = a(W + 'BWBR0030111&artikel=35', 'Drinkwaterbesluit, artikel 35')
REG = a(W + 'BWBR0030166', 'Regeling legionellapreventie in drinkwater en warm tapwater')
ARBO = a(W + 'BWBR0008498&artikel=4.87b', 'Arbobesluit, artikel 4.87b')
ARBO85 = a(W + 'BWBR0008498&artikel=4.85', 'Arbobesluit, artikel 4.85')
OPL = a('https://ondernemersplein.overheid.nl/legionella-voorkomen/', 'Ondernemersplein, legionella voorkomen')
REGEL = a('https://www.ilent.nl/onderwerpen/legionella/regelhulp-legionella/regelhulp-legionella', 'Regelhulp legionella van de ILT')
TOEZ = a('https://www.ilent.nl/onderwerpen/drinkwater/legionella/toezicht-legionella', 'ILT, toezicht legionella')
BLAD = a('https://www.ilent.nl/documenten/drinkwater/legionella/informatieblad/legionella-uw-zorg', 'ILT, informatieblad Legionella, uw zorg?!')
RIVM = a('https://www.rivm.nl/legionella/legionella-preventie/legionellapreventie-bij-openbare-drinkwaterinstallaties', 'RIVM, legionellapreventie bij openbare drinkwaterinstallaties')
RIVM2 = a('https://www.rivm.nl/legionella/legionella-preventie/legionellapreventie-bij-openbare-drinkwaterinstallaties/onderscheid-prioritaire-locaties-en-niet-prioritarie-locaties', 'RIVM, prioritaire en niet-prioritaire locaties')
IPLO = a('https://iplo.nl/thema/water/gebruiksfuncties-water/legionellapreventie/', 'Iplo, regels voor legionellapreventie')
RIJK = a('https://www.rijksoverheid.nl/documenten/vraag-en-antwoord/arbeidsomstandigheden/wat-moet-ik-als-werkgever-doen-om-legionella-te-voorkomen', 'Rijksoverheid, wat moet ik als werkgever doen om legionella te voorkomen')

S_DWB = 'Drinkwaterbesluit, artikel '
S_REG = 'Regeling legionellapreventie in drinkwater en warm tapwater, '
NVT_PRIO = ' Kies N.v.t. als de locatie niet onder artikel 35 valt.'


def Q(text, typ='yes_no', why=None, source=None, options=None):
    q = {'text': text, 'type': typ}
    if options: q['options'] = options
    if why: q['why'] = why
    if source: q['source'] = source
    return q


CHECK = [
 ('Locatie', [
  Q('Wat is de naam van de locatie?', 'text'),
  Q('Wat voor locatie is het?', 'choice', options=['Ziekenhuis of zelfstandig behandelcentrum met nachtverblijf', 'Verpleeghuis, verzorgingshuis of andere aangewezen zorginstelling', 'Hotel, pension of bed and breakfast', 'Camping of jachthaven', 'Sauna of badinrichting', 'Asielzoekerscentrum of gevangenis', 'Truckstop of tankstation met openbare douches', 'Een andere locatie, zoals school, kinderopvang, sportzaal of kantoor'], why='Artikel 35 van het Drinkwaterbesluit en artikel 2 van de Regeling legionellapreventie bepalen welke locaties prioritair zijn.', source=S_DWB + '35'),
  Q('Is vastgesteld of de locatie onder artikel 35 van het Drinkwaterbesluit valt?', why='Alleen prioritaire locaties moeten een risicoanalyse, beheersplan, logboek en bemonstering hebben. De Regelhulp van de ILT helpt bij die vraag.', source=S_DWB + '35'),
 ]),
 ('Risicoanalyse en beheersplan', [
  Q('Ligt de legionella-risicoanalyse op de locatie ter inzage?', why='De uitkomsten liggen voor de inspecteur ter inzage op de plaats van de installatie (artikel 37, lid 5).' + NVT_PRIO, source=S_DWB + '37'),
  Q('Is de risicoanalyse gemaakt door een bedrijf met een BRL 6010-certificaat?', why='Artikel 37, lid 3.' + NVT_PRIO, source=S_DWB + '37'),
  Q('Is de risicoanalyse opnieuw gedaan binnen drie maanden na de laatste relevante wijziging van de installatie of het gebruik?', why='Artikel 37, lid 4. Kies N.v.t. als er sinds de laatste analyse niets relevants is gewijzigd.', source=S_DWB + '37'),
  Q('Ligt het legionellabeheersplan op de locatie ter inzage?', why='Artikel 39, lid 1. Kies N.v.t. als de risicoanalyse geen risico liet zien.', source=S_DWB + '39'),
  Q('Staat in het beheersplan wie welke maatregel uitvoert en hoe vaak?', why='Artikel 38, lid 4, onder e. Kies N.v.t. als er geen beheersplan nodig is.', source=S_DWB + '38'),
  Q('Beschrijft het plan hoe verbranding wordt voorkomen bij bewoners die de watertemperatuur niet zelf veilig kunnen instellen?', why='Verplicht onderdeel voor ziekenhuizen en zorginstellingen (artikel 38, lid 4, onder g). Kies N.v.t. bij andere locaties.', source=S_DWB + '38'),
  Q('Weten de medewerkers van de technische dienst welke taken uit het beheersplan zij uitvoeren?', why='Het plan wijst aan wie de maatregelen uitvoert (artikel 38, lid 4, onder e).', source=S_DWB + '38'),
 ]),
 ('Maatregelen en logboek', [
  Q('Zijn de maatregelen en controles van deze week in het logboek gezet?', why='Maatregelen, controles, onderzoeken en resultaten gaan in het logboek (artikel 40, lid 2).' + NVT_PRIO, source=S_DWB + '40'),
  Q('Zijn tappunten die langer dan een week niet zijn gebruikt deze week gespoeld?', why='Leidingen die langer dan een week niet gebruikt worden, worden wekelijks gespoeld (bijlage 2, voorschrift 5.1.5). Kies N.v.t. als uw beheersplan met een gecertificeerde beheertechniek iets anders voorschrijft.', source=S_REG + 'bijlage 2'),
  Q('Is gespoeld tot 10 seconden nadat de temperatuur stabiel was?', why='Bijlage 2, voorschrift 5.1.5.', source=S_REG + 'bijlage 2'),
  Q('Haalt het warme water de temperatuur die in het beheersplan staat?', why='Het beheersplan bepaalt de temperaturen en meetpunten (artikel 38, lid 4, onder e).' + NVT_PRIO, source=S_DWB + '38'),
  Q('Blijft het koude water op de gemeten tappunten onder 25 °C?', why='Opwarming van drinkwaterleidingen tot boven 25 °C wordt voorkomen (bijlage 2, voorschrift 5.1.4).', source=S_REG + 'bijlage 2'),
  Q('Is de installatie vrij van dode leidingen?', why='In koud- en warmwatersystemen komen geen dode leidingen voor (bijlage 2, voorschrift 5.1.4).', source=S_REG + 'bijlage 2'),
  Q('Foto van de laatste logboekpagina', 'photo'),
 ]),
 ('Bemonstering', [
  Q('Is het water in de afgelopen zes maanden bemonsterd?', why='Ten minste om de zes maanden; eens per jaar als de installatie maximaal zeven maanden per jaar in gebruik is (artikel 43).' + NVT_PRIO, source=S_DWB + '43'),
  Q('Zijn de monsters genomen door een geaccrediteerd laboratorium of een geaccrediteerde monsternemer?', why='Monstername volgens NEN-EN-ISO/IEC 17025 of ISO 15189 (artikel 6 van de Regeling).', source=S_REG + 'artikel 6'),
  Q('Is op genoeg meetpunten bemonsterd voor het aantal tappunten?', why='Bijvoorbeeld 2 meetpunten bij tot en met 50 tappunten, 4 bij 51 tot 100 (bijlage 3 bij de Regeling).', source=S_REG + 'bijlage 3'),
  Q('Wat was de hoogste uitslag van de laatste ronde (in kve/l)?', 'number'),
  Q('Lagen alle uitslagen onder 100 kve/l?', why='Drinkwater en warm tapwater bevatten minder dan 100 kolonievormende eenheden legionellabacteriën per liter (artikel 36, lid 1).', source=S_DWB + '36'),
  Q('Foto van de laboratoriumuitslag', 'photo'),
 ]),
 ('Overschrijding en melding', [
  Q('Is na een uitslag van 100 kve/l of meer de oorzaak onderzocht?', why='Artikel 36, lid 3. Kies N.v.t. als er geen overschrijding was.', source=S_DWB + '36'),
  Q('Zijn na die uitslag maatregelen genomen om herhaling te voorkomen?', why='Artikel 36, lid 3. Kies N.v.t. als er geen overschrijding was.', source=S_DWB + '36'),
  Q('Is een uitslag van meer dan 1000 kve/l direct aan de ILT gemeld?', why='De eigenaar informeert de inspecteur terstond en volledig (artikel 41, lid 3). Kies N.v.t. als dat niet is voorgekomen.', source=S_DWB + '41'),
  Q('Zijn na die uitslag maatregelen genomen om gebruikers te beschermen?', why='De ILT controleert of u de gebruiker beschermt bij een normoverschrijding. Kies N.v.t. als er geen overschrijding was.', source='ILT, toezicht legionella'),
  Q('Is na de maatregelen opnieuw bemonsterd?', why='Bij meer dan 1000 kve/l: melden, maatregelen uit het beheersplan en een nieuwe meting. Kies N.v.t. als er geen overschrijding was.', source='Ondernemersplein, legionella voorkomen'),
  Q('Is het in werking stellen van koper-zilverionisatie, anodische oxidatie of chloordioxide gemeld bij de ILT?', why='De ILT noemt dit als verplichte melding. Kies N.v.t. als zo\'n techniek niet wordt gebruikt.', source='ILT, toezicht legionella'),
  Q('Ligt bij elektrochemisch of chemisch beheer de schriftelijke motivering van het BRL 6010-bedrijf in het dossier?', why='Die beheersvormen mogen alleen als thermisch, fysisch of fotochemisch beheer redelijkerwijs niet mogelijk is, volgens het schriftelijke en gemotiveerde oordeel van het bedrijf (artikel 44). Kies N.v.t. bij thermisch beheer.', source=S_DWB + '44'),
 ]),
 ('Werknemers en opvolging', [
  Q('Is in de RI&E beoordeeld of werknemers aan legionella kunnen worden blootgesteld?', why='Blootstelling aan biologische agentia wordt beoordeeld in de risico-inventarisatie en -evaluatie (artikel 4.85).', source='Arbobesluit, artikel 4.85'),
  Q('Bevat het water in luchtbevochtigers en andere installaties die nevel maken minder dan 100 kve/l?', why='Dan zijn de maatregelen doeltreffend (artikel 4.87b; geldt niet voor koeltorens en niet voor de collectieve drinkwaterinstallatie). Kies N.v.t. als zulke installaties er niet zijn.', source='Arbobesluit, artikel 4.87b'),
  Q('Is voor de risico\'s van werknemers advies gevraagd aan een arbodienst of andere deskundige?', why='Volgens de Rijksoverheid moet u zich laten adviseren door een gecertificeerde arbodienst of deskundige. Kies N.v.t. als er geen bron is waaraan werknemers worden blootgesteld.', source='Rijksoverheid, wat moet ik als werkgever doen om legionella te voorkomen'),
  Q('Zijn de punten uit de laatste controle van het drinkwaterbedrijf of de ILT opgelost?', why='Na een controle krijgt u een brief of waarschuwing met de gebreken en een datum voor de hercontrole. Kies N.v.t. als er geen punten waren.', source='ILT, informatieblad Legionella, uw zorg?!'),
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
 ('Moet ik een legionella-risicoanalyse laten maken?', 'Ja, als uw locatie onder artikel 35 van het Drinkwaterbesluit valt en daar douches of andere tappunten zijn die water vernevelen. Voor andere gebouwen is het niet verplicht onder de drinkwaterregels, maar als werkgever kunt u wel een plicht hebben onder het Arbobesluit.'),
 ('Welke locaties zijn prioritair?', 'Ziekenhuizen en zelfstandige behandelcentra met nachtverblijf; aangewezen zorginstellingen zoals verpleeghuizen en verzorgingshuizen; hotels, pensions en andere logiesgebouwen; woningen waar bedrijfsmatig aan meer dan vijf personen nachtverblijf wordt gegeven; asielzoekerscentra; gevangenissen; badinrichtingen met een bassin van ten minste 2 m² en dieper dan 0,50 meter; campings; jachthavens; truckstops, tankstations en wegrestaurants met openbare douches; en sauna\'s (artikel 35, lid 1).'),
 ('Welke zorginstellingen vallen eronder?', 'Artikel 2 van de Regeling legionellapreventie noemt: revalidatiecentra met overnachting, oncologische en radiotherapeutische instituten, verpleeghuizen, instellingen voor verstandelijk gehandicapten en psychiatrische cliënten, instellingen voor niet-verstandelijk gehandicapten, verzorgingshuizen, herstellingsoorden, en ggz-, verslavingszorg en maatschappelijke opvang met overnachting voor dak- en thuislozen of verslaafden. Een zorginstelling die alleen installaties heeft zo groot als die van een eengezinswoning, valt er niet onder.'),
 ('Is mijn bed and breakfast prioritair?', 'Een gebouw met een logiesfunctie, zoals een hotel of pension, valt eronder ongeacht de grootte. Zit uw bed and breakfast in een woning (woonfunctie), dan valt het eronder als u daar bedrijfsmatig nachtverblijf geeft aan meer dan vijf personen (artikel 35, lid 1, onder c). Recreatieverblijven, volkstuinhuisjes en gebouwen waar alleen het eigen personeel overnacht, vallen er niet onder.'),
 ('Is een kinderdagverblijf of school prioritair?', 'Nee. Kinderopvang en scholen staan niet in artikel 35. RIVM noemt gymzalen, sportcomplexen, scholen en kinderdagverblijven als niet-prioritair. U houdt wel de zorgplicht voor goed drinkwater, en de installatie moet voldoen aan NEN 1006.'),
 ('Wie maakt de risicoanalyse en het beheersplan?', 'Een bedrijf dat daarvoor is gecertificeerd op basis van BRL 6010 (artikel 37, lid 3, en artikel 38, lid 1). Ondernemersplein verwijst voor het nazoeken van een certificaat naar de ' + a('https://www.kiwa.com/nl/nl/certificaatzoeker/', 'certificaatzoeker van Kiwa') + '.'),
 ('Hoe vaak moet de risicoanalyse opnieuw?', 'De wet noemt geen vast aantal jaren. De analyse moet opnieuw binnen drie maanden na elke wijziging die voor het risico van belang is: aan de installatie, aan het gebruik, of aan andere factoren die het risico beïnvloeden (artikel 37, lid 4). Een verbouwing, een nieuwe boiler of een vleugel die leeg komt te staan, zijn typische momenten.'),
 ('Wat moet er in het beheersplan staan?', 'Ten minste: tekeningen van de installatie, gegevens over de warmwatertoestellen en leidingen, de herkomst en kwaliteit van het water, de uitkomsten van de risicoanalyse, de maatregelen met werkinstructies, wie ze uitvoert en hoe vaak, de tappunten en frequentie van bemonstering, bij zorginstellingen de maatregelen tegen verbranding, en wat u doet als er aanwijzingen zijn dat de norm niet wordt gehaald (artikel 38, lid 4).'),
 ('Hoe vaak moet ik het water laten testen?', 'Bij de risicoanalyse en daarna ten minste om de zes maanden, bij de tappunten met douches of andere vernevelende toestellen. Is de installatie hooguit zeven maanden per jaar in gebruik, zoals op een seizoenscamping, dan ten minste eens per jaar (artikel 43).'),
 ('Hoeveel monsters moeten er genomen worden?', 'Dat hangt af van het aantal tappunten: 2 meetpunten tot en met 50 tappunten, 4 bij 51 tot 100, 6 bij 101 tot 200, 8 bij 201 tot 400, 10 bij 401 tot 800, 12 bij 801 tot 1600 en 14 bij meer dan 1600 (bijlage 3 bij de Regeling legionellapreventie). De inspecteur kan het aantal verhogen of verlagen.'),
 ('Wie mag de monsters nemen?', 'Een laboratorium of monsternemer die geaccrediteerd is volgens NEN-EN-ISO/IEC 17025, of een medisch microbiologisch laboratorium met ISO 15189-accreditatie. Het onderzoek gebeurt volgens NEN-EN-ISO 11731 (artikel 6 en 7 van de Regeling).'),
 ('Wat is de norm?', 'Minder dan 100 kolonievormende eenheden (kve) legionellabacteriën per liter, in drinkwater en in warm tapwater (artikel 36, lid 1).'),
 ('Wat doe ik bij een uitslag van 100 kve/l of meer?', 'Onderzoek waar de overschrijding vandaan komt en neem maatregelen om te voorkomen dat het opnieuw gebeurt (artikel 36, lid 3). Uw beheersplan beschrijft welke maatregelen dat zijn.'),
 ('Wat doe ik bij meer dan 1000 kve/l?', 'Meld het direct bij de ILT: de wet zegt "terstond en volledig" (artikel 41, lid 3). Voer de maatregelen uit het beheersplan uit, bescherm de gebruikers en laat opnieuw bemonsteren. De ILT kan bepalen dat u de gebruikers informeert en adviseert.'),
 ('Heb ik 48 uur om te melden?', 'Ondernemersplein noemt 48 uur, maar de wet zegt "terstond" en de ILT vraagt "zo snel mogelijk". Meld dus meteen als u de uitslag heeft, en wacht niet tot de 48 uur bijna om zijn.'),
 ('Moet ik een logboek bijhouden en hoe lang bewaar ik het?', 'Ja. In het logboek staan alle maatregelen, controles en onderzoeken uit hoofdstuk 4 met de resultaten. U bewaart die gegevens drie jaar en het logboek ligt op de locatie ter inzage voor de inspecteur (artikel 40).'),
 ('Hoe vaak moet ik spoelen?', 'Leidingen voor koud en warm water die langer dan een week niet gebruikt worden, spoelt u wekelijks. U tapt tot 10 seconden nadat de temperatuur stabiel is (bijlage 2, voorschrift 5.1.5). Met een gecertificeerde fysische, fotochemische of elektrochemische beheertechniek kan onder voorwaarden een andere frequentie gelden.'),
 ('Moet het warme water 60 °C zijn?', 'Het Drinkwaterbesluit schrijft geen vaste temperatuur voor; uw beheersplan doet dat. Bijlage 2 bij de Regeling noemt temperaturen tussen 25 en 50 °C als groeirisico en boven 60 °C als afdodend. Kiest u voor thermische desinfectie, dan geldt bijvoorbeeld 60 °C met 20 minuten standtijd bij wekelijkse desinfectie. Bij fysisch beheer is 60 °C aan het eind van de retourleiding een van de voorwaarden om minder te spoelen.'),
 ('Mag ik koper-zilverionisatie gebruiken?', 'Alleen als thermisch, fysisch of fotochemisch beheer redelijkerwijs niet mogelijk is, volgens het schriftelijke en gemotiveerde oordeel van het BRL 6010-bedrijf, en als de techniek is gecertificeerd volgens BRL K14010-2 (artikel 44). Het in werking stellen meldt u bij de ILT.'),
 ('Wie houdt toezicht?', 'Het drinkwaterbedrijf voert de controles uit en meldt ernstige gebreken aan de ILT. De ILT handhaaft. Voor werknemers is dat de Nederlandse Arbeidsinspectie, voor zwembaden de provincie, en voor natte koeltorens de gemeente of omgevingsdienst.'),
 ('Wat gebeurt er als ik de regels niet naleef?', 'Bij kleine gebreken krijgt u een brief om ze te verhelpen. Bij risicovolle gebreken volgen een waarschuwingsbrief, een gebrekenrapport en een hercontrole. Bij ernstige tekortkomingen legt de ILT een last onder dwangsom op en kan zij proces-verbaal opmaken, dat het Openbaar Ministerie afhandelt (ILT, informatieblad). Een vast boetebedrag voor de drinkwaterregels noemt de ILT niet.'),
 ('Welke boete geldt voor werknemersrisico\'s?', 'De Arbeidsinspectie gebruikt de Beleidsregel boeteoplegging arbeidsomstandighedenwetgeving. Artikel 4.87b, lid 1, van het Arbobesluit valt in categorie 6, normbedrag 9.000 euro; de beoordeling in de RI&E (artikel 4.85, lid 1 en 2) in categorie 3, 1.500 euro. Die bedragen gelden voor 500 of meer werknemers; kleinere bedrijven betalen een percentage, bijvoorbeeld 20 procent bij 5 tot en met 9 werknemers.'),
 ('Wat is NEN 1006?', 'De norm voor leidingwaterinstallaties. Het Besluit bouwwerken leefomgeving schrijft voor dat een voorziening voor drinkwater en voor warm water voldoet aan NEN 1006, bij bestaande bouw (artikel 3.109 en 3.110) en bij nieuwbouw (artikel 4.202 en 4.203). De ILT controleert dit bij prioritaire locaties.'),
 ('Ik heb geen collectieve installatie. Moet ik iets?', 'Als werkgever beoordeelt u in uw RI&E of werknemers aan legionella kunnen worden blootgesteld, bijvoorbeeld door natte koeltorens, spoelmachines, fonteinen, vernevelingsinstallaties in kassen of autowasstraten. Voor luchtbevochtigers en andere installaties die nevel maken geldt de grens van 100 kve/l uit artikel 4.87b.'),
 ('Kan ik de legionellaronde met WhatsApp of Telegram doen?', 'Ja, met Quickler legt u de ronde vast via WhatsApp of Telegram, met spraakberichten, tekst en foto\'s, en krijgt u het rapport in uw eigen format als PDF of Word. Quickler vervangt de risicoanalyse en het beheersplan van een gecertificeerd bedrijf niet.'),
 ('Wat kost Quickler?', '14 dagen gratis zonder kaart, daarna [[price:month]] per telefoonnummer per maand, of [[price:year]] per jaar vooruit (2 maanden gratis). Geen contract.'),
]

GUIDE = dict(
 slug='legionellapreventie', locale='nl_NL', htmllang='nl', home='/nl/',
 homeLabel='Terug naar de startpagina van Quickler', tg='/nl/', tgLabel='WhatsApp of Telegram',
 day='Bijgewerkt op 5 december 2026', modified='2026-12-05', eyebrow='Gids · Water', inshort='Kort samengevat', guide='De volledige gids',
 faqlabel='Veelgestelde vragen', ledeQ='Het antwoord', introQ='Over deze pagina', takeQ='Te doen',
 title='Legionellapreventie: de complete gids voor zorginstellingen, hotels en andere prioritaire locaties | Quickler',
 desc=f'Welke locaties onder artikel 35 van het Drinkwaterbesluit vallen, wie de risicoanalyse en het beheersplan maakt, wanneer ze opnieuw moeten, hoe vaak u bemonstert, wat u doet boven 100 of 1000 kve/l, spoelen, het logboek, de Arbo-regels en de handhaving. Met een checklist van {NQ} vragen en {len(FAQ)} veelgestelde vragen.',
 h1='Legionellapreventie voor zorginstellingen, hotels en andere prioritaire locaties: alles wat u moet weten, stap voor stap.',
 lede='Legionella is een bacterie die groeit in lauw, stilstaand leidingwater en mensen ziek maakt als ze de nevel inademen, bijvoorbeeld onder de douche. Voor ziekenhuizen, verpleeghuizen, hotels, campings, sauna\'s en een aantal andere locaties schrijft het Drinkwaterbesluit precies voor wat de eigenaar moet doen. Deze gids volgt de wettekst zoals die op 4 december 2026 geldt: wie eronder valt, wat er in de risicoanalyse en het beheersplan moet, hoe vaak u bemonstert en spoelt, wanneer u de ILT belt en wat werkgevers onder het Arbobesluit moeten. Aan het eind staat een checklist van ' + str(NQ) + ' vragen voor uw ronde. Dit is een praktische gids, geen juridisch advies.',
 take=['Valt uw locatie onder artikel 35 van het Drinkwaterbesluit (ziekenhuis, aangewezen zorginstelling, hotel, pension of grotere bed and breakfast, camping, jachthaven, sauna, badinrichting, azc, gevangenis, truckstop met douches)? Dan geldt hoofdstuk 4 van dat besluit.',
  'Laat een BRL 6010-gecertificeerd bedrijf een risicoanalyse maken, en bij een risico ook een beheersplan. Opnieuw binnen drie maanden na elke relevante wijziging.',
  'Voer de maatregelen uit, spoel wekelijks wat langer dan een week stilstaat, en houd een logboek bij dat u drie jaar bewaart.',
  'Laat ten minste om de zes maanden bemonsteren door een geaccrediteerde monsternemer. De norm is minder dan 100 kve/l.',
  'Boven 100 kve/l: oorzaak onderzoeken en maatregelen nemen. Boven 1000 kve/l: direct melden bij de ILT, gebruikers beschermen en opnieuw bemonsteren.',
  'Als werkgever beoordeelt u in uw RI&E ook of werknemers legionella kunnen inademen, bijvoorbeeld bij luchtbevochtigers of spoelinstallaties.'],
 panels=[
  ('Wat is legionella en waarom zijn er regels?', p(
    'Legionellabacteriën leven in kleine aantallen in de bodem en in water. Ze worden een probleem als ze kunnen uitgroeien, vooral in water tussen 20 en 50 °C, in water dat stilstaat en waar een slijmlaag (biofilm) in de leidingen zit. Besmetting gebeurt niet door het water te drinken, maar door kleine druppeltjes in te ademen, bijvoorbeeld bij het douchen. Dat kan een ernstige longontsteking geven: de veteranenziekte. Zware rokers, mensen boven de 50, mensen met longziekten en mensen met een verminderde afweer lopen het meeste risico.',
    'De regels zijn er sinds de uitbraak in Bovenkarspel in 1999, waarbij ruim 200 mensen ziek werden en 32 overleden. Sinds 1 juli 2011 staan ze in de Drinkwaterwet, het Drinkwaterbesluit en de Regeling legionellapreventie in drinkwater en warm tapwater. Hoofdstuk 4 van het Drinkwaterbesluit is sinds 1 januari 2024 niet gewijzigd; de wijzigingen van 2026 gaan over drinkwaterbedrijven, niet over gebouweigenaren.',
    'Bronnen: ' + BLAD + '; ' + IPLO + '; ' + DWB + '.')),
  ('Welke locaties zijn prioritair?', p('Hoofdstuk 4 geldt voor de eigenaar van een collectieve watervoorziening of collectief leidingnet met bepaalde tappunten, als die tappunten zich bevinden in (artikel 35, lid 1):'),
    ul(['<strong>a.</strong> ziekenhuizen en zelfstandige behandelcentra, voor zover daar nachtverblijf is;',
      '<strong>b.</strong> zorginstellingen van een aangewezen categorie (zie hieronder);',
      '<strong>c.</strong> gebouwen met een logiesfunctie, zoals hotels en pensions (niet: recreatieverblijven, volkstuinhuisjes en gebouwen waar alleen het eigen personeel overnacht), en woningen waar bedrijfsmatig nachtverblijf wordt gegeven aan meer dan vijf personen;',
      '<strong>d.</strong> opvangcentra voor asielzoekers;',
      '<strong>e.</strong> gebouwen met een celfunctie, zoals gevangenissen;',
      '<strong>f.</strong> badinrichtingen, als ten minste één bassin 2 m² of groter is en dieper dan 0,50 meter;',
      '<strong>g.</strong> terreinen voor recreatief nachtverblijf, zoals campings;',
      '<strong>h.</strong> jachthavens;',
      '<strong>i.</strong> truckstops, benzinestations, wegrestaurants en andere locaties bij het wegvervoer met douches voor openbaar gebruik;',
      '<strong>j.</strong> sauna\'s.']),
    p('<strong>Welke tappunten tellen?</strong> Tappunten met een douche of ander toestel dat water sproeit of vernevelt, tappunten waar zo\'n toestel (ook tijdelijk) op wordt aangesloten of waarvan u redelijkerwijs kunt weten dat dat gebeurt. In ziekenhuizen tellen op afdelingen hematologie en oncologie, waar transplantaties worden gedaan of waar patiënten met chronische longziekten of een verminderde afweer liggen, alle tappunten (artikel 35, lid 4).',
      '<strong>De aangewezen zorginstellingen</strong> staan in artikel 2 van de Regeling legionellapreventie: revalidatiecentra met overnachting; oncologische en radiotherapeutische instituten; verpleeghuizen; instellingen voor verstandelijk gehandicapten en psychiatrische cliënten; instellingen voor niet-verstandelijk gehandicapten; verzorgingshuizen; herstellingsoorden; geestelijke gezondheids- en verslavingszorg met overnachting voor dak- en thuislozen of verslaafden; en maatschappelijke opvang voor volwassenen met verblijf voor dak- en thuislozen of verslaafden. Heeft een zorginstelling alleen installaties zo groot en ingewikkeld als die van een eengezinswoning, dan valt zij er niet onder (artikel 2, lid 2).',
      'Twijfelt u? De ' + REGEL + ' laat met een paar vragen zien welke regels voor uw locatie gelden.',
      'Bronnen: ' + DWB35 + '; ' + REG + '; ' + TOEZ + '.')),
  ('Niet-prioritaire locaties en de zorgplicht', p(
    'Scholen, kinderdagverblijven, sportzalen, sportcomplexen en kantoren staan niet in artikel 35. Daar is legionellapreventie volgens de drinkwaterregels niet verplicht en staat u niet onder toezicht van de ILT. RIVM: de kans dat iemand daar ziek wordt door legionella is erg klein, en een beheersplan en watermonsters zijn niet nodig om aan de zorgplicht te voldoen.',
    'U houdt wel de zorgplicht voor goed drinkwater. De installatie moet voldoen aan NEN 1006: het Besluit bouwwerken leefomgeving schrijft dat voor drinkwater en warm water voor, bij bestaande bouw in artikel 3.109 en 3.110 en bij nieuwbouw in artikel 4.202 en 4.203. Aanleg, gebruik en onderhoud volgens die norm is dus de basis.',
    'Bent u werkgever, lees dan ook het kopje over werknemers: de Arbo-regels gelden los van artikel 35.',
    'Bronnen: ' + RIVM2 + '; ' + TOEZ + '; ' + IPLO + '.')),
  ('De risicoanalyse', ul([
    '<strong>Wie.</strong> De eigenaar zorgt dat een legionella-risicoanalyse wordt uitgevoerd, door een bedrijf dat daarvoor op basis van BRL 6010 is gecertificeerd (artikel 37, lid 1 en 3).',
    '<strong>Wat erin staat.</strong> Bijlage 2 bij de Regeling schrijft voor welke gegevens worden verzameld: tekeningen of schema\'s van de installatie, de bedrijfswijze en temperatuurinstelling, en de temperatuur op tappunten die ver weg liggen, een lange leiding hebben of weinig worden gebruikt. De analyse kijkt ten minste naar water tussen 25 en 50 °C, stilstaand water, lange verblijftijd, biofilm en sediment. De uitkomsten worden schriftelijk vastgelegd met datum, de installatie, en naam en hoedanigheid van wie de analyse deed.',
    '<strong>Opnieuw.</strong> Binnen drie maanden na elke wijziging die van belang is voor het risico, van de installatie, het gebruik of andere factoren (artikel 37, lid 4). Een vaste termijn in jaren staat niet in de wet.',
    '<strong>Ter inzage.</strong> De uitkomsten, de gebruikte gegevens en de genomen maatregelen liggen op de locatie klaar voor de inspecteur, tenzij de inspecteur een andere plek toestaat (artikel 37, lid 5).',
    '<strong>Afgekeurd.</strong> Vindt de inspecteur de analyse onjuist of onvolledig, dan kan hij verplichten haar binnen een termijn te wijzigen, aan te vullen of opnieuw te doen (artikel 37, lid 6).']),
    p('Bronnen: ' + DWB + '; ' + REG + '.')),
  ('Het beheersplan', p('Blijkt uit de risicoanalyse een risico, dan laat de eigenaar door een BRL 6010-gecertificeerd bedrijf een legionella-beheersplan opstellen of het bestaande plan herzien (artikel 38, lid 1). Na een nieuwe analyse vanwege een wijziging moet dat binnen drie maanden (lid 2). Heft u het risico binnen drie maanden zelf op met een aanpassing van de installatie, zodat geen periodieke maatregelen meer nodig zijn, dan hoeft er geen plan te komen (lid 3).'),
    p('Het plan bevat ten minste (artikel 38, lid 4):'),
    ul(['<strong>a.</strong> tekeningen of beschrijvingen van de ligging en inrichting van de installatie;',
      '<strong>b.</strong> gegevens over de toestellen die warm water maken, de leidingen en overige toestellen;',
      '<strong>c.</strong> de herkomst, aard en kwaliteit van het water;',
      '<strong>d.</strong> de uitkomsten van de risicoanalyse;',
      '<strong>e.</strong> de maatregelen, de werkinstructies en de voorschriften voor bediening, onderhoud en controle, met wie ze uitvoert, met welke bevoegdheden, hoe en hoe vaak;',
      '<strong>f.</strong> op welke tappunten en hoe vaak wordt bemonsterd;',
      '<strong>g.</strong> bij ziekenhuizen en zorginstellingen: hoe verbranding wordt voorkomen bij mensen die door hun lichamelijke of geestelijke gesteldheid de watertemperatuur niet zelf veilig kunnen instellen;',
      '<strong>h.</strong> de maatregelen als er aanwijzingen zijn dat de norm niet wordt gehaald.']),
    p('Het plan ligt op de locatie ter inzage voor de inspecteur (artikel 39). Ook dit plan kan de inspecteur laten aanpassen.',
      '<strong>Welke techniek?</strong> Eerst komen thermisch beheer (temperatuur), fysisch en fotochemisch beheer (gecertificeerd volgens BRL K14010-1) of een combinatie in aanmerking. Elektrochemisch beheer, zoals koper-zilverionisatie of anodische oxidatie (BRL K14010-2), en daarna chemisch beheer, mag alleen als de vorige vormen volgens het schriftelijke en gemotiveerde oordeel van het BRL 6010-bedrijf redelijkerwijs niet mogelijk zijn (artikel 44).',
      'Bron: ' + DWB + '.')),
  ('Maatregelen, spoelen en temperatuur', ul([
    '<strong>Uitvoeren.</strong> De eigenaar voert de maatregelen en controles uit het beheersplan uit (artikel 40, lid 1). Bij omstandigheden die een risico kunnen geven, zoals een storing of een verbouwing, neemt u uit voorzorg de maatregelen uit het plan, of, als het plan er niets over zegt, wat redelijkerwijs van u verwacht mag worden (artikel 41, lid 1).',
    '<strong>Spoelen.</strong> "Leidingen voor koud en warm water die langer dan een week niet gebruikt worden, worden wekelijks gespoeld. Bij het spoelen wordt water getapt tot 10 seconden nadat een stabiele temperatuur is bereikt." (bijlage 2, voorschrift 5.1.5). Bij gecertificeerd fysisch, fotochemisch of elektrochemisch beheer mag daar onder strikte voorwaarden van worden afgeweken (voorschrift 5.1.6 en 5.1.7).',
    '<strong>Geen lauw water.</strong> Installaties worden zo ontworpen en gebruikt dat temperaturen tussen 25 en 50 °C zoveel mogelijk worden vermeden: geen dode leidingen, en koude leidingen warmen niet op tot boven 25 °C (voorschrift 5.1.4).',
    '<strong>60 °C.</strong> Een vaste temperatuur voor warm water staat niet in het Drinkwaterbesluit; die staat in uw beheersplan. Bijlage 2 noemt water boven 60 °C wel als afdodend. Wie kiest voor naverwarming of wekelijkse thermische desinfectie, houdt een van deze combinaties aan: 60 °C met 10 minuten naverwarming of 20 minuten standtijd, 65 °C met 1 minuut of 10 minuten, of 70 °C met 10 seconden of 5 minuten (voorschrift 5.1.3). Bij fysisch beheer is een warmwatertemperatuur van ten minste 60 °C aan het eind van de retourleiding een van de voorwaarden om minder te spoelen (voorschrift 5.1.6).']),
    p('Bronnen: ' + DWB + '; ' + REG + '.')),
  ('Het logboek', p(
    'De eigenaar houdt in een logboek bij welke maatregelen, controles en onderzoeken zijn uitgevoerd, en met welk resultaat. "Deze gegevens worden gedurende drie jaar bewaard." (artikel 40, lid 2). Het logboek ligt op de locatie ter inzage voor de inspecteur, of op een andere plek als de inspecteur daarmee instemt, en op verzoek stuurt u het op in de vorm die de inspecteur aangeeft (artikel 40, lid 3).',
    'In de praktijk staan er per week of per ronde in: welke tappunten zijn gespoeld, gemeten temperaturen, onderhoud aan boiler en douches, monsternames en uitslagen, storingen en wat u eraan deed. Hoe u het logboek inricht, op papier of digitaal, mag u zelf weten, zolang alles erin staat en u het kunt laten zien.',
    'Bron: ' + DWB + '.')),
  ('Bemonsteren: hoe vaak, waar en door wie', ul([
    '<strong>Hoe vaak.</strong> Bij de risicoanalyse en daarna ten minste om de zes maanden. Is de installatie hooguit zeven maanden per jaar in gebruik, dan ten minste eens per jaar. De inspecteur kan de frequentie of het aantal meetpunten verhogen of verlagen (artikel 43).',
    '<strong>Waar.</strong> Bij de tappunten uit artikel 35, lid 4, dus vooral douches en andere vernevelende tappunten. Het beheersplan noemt welke.',
    '<strong>Hoeveel.</strong> Tot en met 50 tappunten 2 meetpunten; 51 tot 100: 4; 101 tot 200: 6; 201 tot 400: 8; 401 tot 800: 10; 801 tot 1600: 12; meer dan 1600: 14 (bijlage 3 bij de Regeling).',
    '<strong>Door wie.</strong> Laboratoria of monsternemers die geaccrediteerd zijn volgens NEN-EN-ISO/IEC 17025, of medisch microbiologische laboratoria met ISO 15189 (artikel 6 van de Regeling). De analyse volgt NEN-EN-ISO 11731 (artikel 7).',
    '<strong>De norm.</strong> "Drinkwater en warm tapwater bevatten minder dan 100 kolonie vormende eenheden legionellabacteriën per liter" (artikel 36, lid 1). Kve/l staat voor kolonievormende eenheden per liter.']),
    p('Bronnen: ' + DWB + '; ' + REG + '.')),
  ('Een uitslag boven de norm: wat u moet doen', ul([
    '<strong>Onder 100 kve/l:</strong> in orde. Ga door met het plan.',
    '<strong>100 kve/l of meer:</strong> de norm is overschreden. U onderzoekt de overschrijding en neemt maatregelen om herhaling te voorkomen (artikel 36, lid 3). Uw beheersplan beschrijft welke (artikel 38, lid 4, onder h).',
    '<strong>Meer dan 1000 kve/l:</strong> u informeert de inspecteur van de ILT "terstond en volledig" (artikel 41, lid 3). De ILT kan bepalen dat u de gebruikers meteen informeert en adviseert over wat zij moeten doen om hun gezondheid te beschermen. Voer de maatregelen uit het plan uit en laat opnieuw bemonsteren.',
    '<strong>Hoe snel melden?</strong> Ondernemersplein noemt "binnen 48 uur", de ILT "zo snel mogelijk", en de wet "terstond". Meld dus zodra u de uitslag heeft.',
    '<strong>Andere meldingen bij de ILT:</strong> het in werking stellen van koper-zilverionisatie, anodische oxidatie of chloordioxide. GGD, RIVM en drinkwaterbedrijven melden zelf een vermoedelijke bron of een sterk verhoogd risico.',
    '<strong>De inspecteur kan ingrijpen.</strong> Vindt de inspecteur dat er gevaar is, dan kan hij maatregelen voorschrijven die u "terstond en volledig" uitvoert (artikel 41, lid 2).']),
    p('Bronnen: ' + DWB + '; ' + TOEZ + '; ' + OPL + '.')),
  ('Werknemers: de Arbo-regels', ul([
    '<strong>Beoordelen in de RI&amp;E.</strong> Kunnen werknemers bij hun werk worden blootgesteld aan biologische agentia, zoals legionella, dan beoordeelt de werkgever in de risico-inventarisatie en -evaluatie de aard, de mate en de duur van die blootstelling. Die beoordeling wordt regelmatig herzien, en in ieder geval bij elke wijziging die de blootstelling kan beïnvloeden (Arbobesluit, artikel 4.85).',
    '<strong>Luchtbevochtigers en nevel.</strong> Bij een luchtbevochtiger (anders dan een stoombevochtiger) of een andere waterinstallatie die water als nevel in de lucht kan brengen, en die geen collectieve drinkwaterinstallatie is, zijn de maatregelen doeltreffend als het water minder dan 100 kve/l bevat (artikel 4.87b, lid 1). Monsters worden genomen en geanalyseerd volgens een geschikte genormaliseerde methode (lid 2). Voor koeltorens geldt dit artikel niet (lid 3).',
    '<strong>Mogelijke bronnen</strong> volgens de Rijksoverheid en Iplo: natte koeltorens, spoelmachines, spoel- en reinigingsinstallaties, fonteinen, vernevelingsinstallaties in kassen en autowasstraten.',
    '<strong>Beheersplan en advies.</strong> De maatregelen zet u in een beheersplan, met wie besmet kan raken en bij welke werkzaamheden. U laat zich adviseren door een gecertificeerde arbodienst of deskundige (Rijksoverheid).',
    '<strong>Toezicht en boete.</strong> De Nederlandse Arbeidsinspectie controleert dit. In de Beleidsregel boeteoplegging arbeidsomstandighedenwetgeving valt artikel 4.87b, lid 1, in categorie 6 (normbedrag 9.000 euro) en de beoordeling uit artikel 4.85, lid 1 en 2, in categorie 3 (1.500 euro). Die normbedragen gelden voor 500 of meer werknemers. Een kleiner bedrijf betaalt een percentage: 10 procent onder 5 werknemers, 20 procent bij 5 tot en met 9, 30 procent bij 10 tot en met 39, 50 procent bij 40 tot en met 99, 60 procent bij 100 tot en met 249 en 80 procent bij 250 tot en met 499. Een verpleeghuis met 8 werknemers dat de 100 kve/l in een luchtbevochtiger niet haalt, komt zo op 20 procent van 9.000 = 1.800 euro, vóór eventuele verhogingen of verlagingen.']),
    p('Bronnen: ' + ARBO85 + '; ' + ARBO + '; ' + RIJK + '; ' + IPLO + '.')),
  ('Andere regels die hier niet onder vallen', ul([
    '<strong>Zwembaden en badwater.</strong> Hoofdstuk 15 van het Besluit activiteiten leefomgeving. Bevat bad- of zwemwater 100 kve/l of meer, dan meldt u dat bij de provincie, bijvoorbeeld via het Omgevingsloket. Provincies en omgevingsdiensten houden toezicht.',
    '<strong>Natte koeltorens.</strong> Paragraaf 4.46 van het Besluit activiteiten leefomgeving. Een natte koeltoren meldt u bij de gemeente via het Omgevingsloket.',
    '<strong>Lozen van koelwater</strong> (paragraaf 4.110 Bal) en <strong>afvalwaterzuivering</strong> hebben eigen regels.',
    '<strong>Een whirlpool of therapiebad</strong> in een zorginstelling: de douches en kranen vallen onder het Drinkwaterbesluit. Een badinrichting valt zelf onder artikel 35 als ten minste één bassin 2 m² of groter is en dieper dan 0,50 meter. Voor het badwater gelden de regels van het Bal, met de provincie als toezichthouder.']),
    p('Bronnen: ' + IPLO + '; ' + OPL + '; ' + TOEZ + '.')),
  ('Een uitgewerkt voorbeeld (fictief): verpleeghuis met 24 bewoners', p('Dit is een <strong>fictief voorbeeld</strong>. Zorghuis De Linde is een verpleeghuis met 24 bewoners, een eigen boiler met circulatieleiding en 18 douches.'),
    ol(['<strong>Valt het eronder?</strong> Ja: verpleeghuizen zijn een aangewezen categorie (artikel 2 van de Regeling) en de douches zijn tappunten uit artikel 35, lid 4.',
      '<strong>Risicoanalyse.</strong> De stichting laat een BRL 6010-gecertificeerd bedrijf de installatie doorlopen: boiler, circulatie, temperaturen op verre en weinig gebruikte tappunten, doucheslangen, dode leidingen.',
      '<strong>Beheersplan.</strong> Het bedrijf vindt een dode leiding naar een verbouwde badkamer en twee kamers die leegstaan. Het plan beschrijft thermisch beheer, wekelijks spoelen van de leegstaande kamers, wie dat doet, de meetpunten, en thermostatische mengkranen tegen verbranding van bewoners (onderdeel g).',
      '<strong>Uitvoeren.</strong> De technische dienst spoelt elke maandag de twee kamers tot 10 seconden na stabiele temperatuur, meet de temperaturen en schrijft het in het logboek.',
      '<strong>Bemonsteren.</strong> Met 18 douches en enkele andere tappunten zijn er minder dan 50 tappunten: 2 meetpunten, om de zes maanden, door een geaccrediteerde monsternemer.',
      '<strong>Uitslag 150 kve/l.</strong> Boven de norm van 100. De stichting laat de oorzaak onderzoeken (een te koude retour) en neemt de maatregel uit het plan. Melden bij de ILT is pas verplicht boven 1000 kve/l.',
      '<strong>Verbouwing.</strong> Volgend jaar komt er een vleugel bij. Binnen drie maanden na die wijziging wordt de risicoanalyse opnieuw gedaan en zo nodig het plan herzien.',
      '<strong>Werknemers.</strong> In de RI&amp;E beoordeelt de werkgever of schoonmakers bij het spoelen of hogedrukreinigen nevel inademen, met advies van de arbodienst.',
      '<strong>Bewaren.</strong> Logboek, analyses en uitslagen blijven drie jaar bewaard en liggen in het kantoor van de technische dienst klaar voor de controleur.']),
    p('Bronnen: ' + DWB + '; ' + REG + '; ' + ARBO85 + '.')),
  ('Wie is deskundig?', ul([
    '<strong>Risicoanalyse en beheersplan:</strong> een bedrijf met een BRL 6010-certificaat (artikel 37 en 38). Ondernemersplein raadt aan het certificaat te controleren.',
    '<strong>Bemonstering en analyse:</strong> een geaccrediteerd laboratorium of geaccrediteerde monsternemer (artikel 6 van de Regeling).',
    '<strong>Beheertechnieken:</strong> fysisch, fotochemisch en elektrochemisch beheer moeten gecertificeerd zijn volgens BRL K14010-1 of K14010-2 (artikel 44).',
    '<strong>Werknemersrisico\'s:</strong> een gecertificeerde arbodienst of andere deskundige (Rijksoverheid).',
    '<strong>Uitvoering:</strong> het beheersplan wijst aan wie bij u de maatregelen uitvoert, met welke bevoegdheden. De eigenaar blijft verantwoordelijk.']),
    p('Bronnen: ' + DWB + '; ' + REG + '; ' + OPL + '; ' + RIJK + '.')),
  ('Toezicht, controle en handhaving', p('Het drinkwaterbedrijf stuurt een brief en komt op controle. Alle documenten moeten dan op de locatie aanwezig zijn. De controleur bekijkt de risicoanalyse, controleert of u de maatregelen uitvoert, of elk half jaar genoeg monsters zijn genomen door een geaccrediteerde organisatie en of het logboek is bijgehouden. Daarna bespreekt de controleur de bevindingen.'),
    ul(['<strong>Kleine gebreken:</strong> een brief dat u ze moet verhelpen.',
      '<strong>Risicovolle gebreken:</strong> een waarschuwingsbrief en een gebrekenrapport, met een datum voor de hercontrole.',
      '<strong>Ernstige tekortkomingen</strong>, of gebreken die er bij de hercontrole nog zijn: het drinkwaterbedrijf meldt ze aan de ILT. De ILT legt een last onder dwangsom op en kan daarnaast proces-verbaal opmaken, dat het Openbaar Ministerie afhandelt.']),
    p('De ILT controleert bij prioritaire locaties onder meer of er een risicoanalyse en beheersplan zijn, of de installatie voldoet aan NEN 1006, of periodiek monsters worden genomen, of een uitslag boven 1000 kve/l wordt gemeld en of u gebruikers beschermt bij een overschrijding.',
      'Een vast boetebedrag voor de drinkwaterregels noemen de ILT en de andere overheidspagina\'s niet; de ILT werkt met de last onder dwangsom en het strafrecht. Voor werknemersrisico\'s gelden de bedragen uit het vorige kopje over de Arbo-regels.',
      'Leg voor een controle klaar: de risicoanalyse, het beheersplan, het BRL 6010-certificaat van het bedrijf, het logboek van de laatste drie jaar, de laboratoriumuitslagen en uw meldingen aan de ILT.',
      'Bronnen: ' + BLAD + '; ' + TOEZ + '.')),
  ('Veelgemaakte fouten', ol([
    '<strong>Denken dat een kinderdagverblijf of school onder artikel 35 valt</strong>, of omgekeerd een verzorgingshuis of bed and breakfast vergeten.',
    '<strong>Een risicoanalyse van een bedrijf zonder BRL 6010-certificaat.</strong>',
    '<strong>Na een verbouwing de analyse niet opnieuw laten doen</strong> binnen drie maanden.',
    '<strong>Een plan in de kast, geen uitvoering</strong> of een leeg logboek.',
    '<strong>Leegstaande kamers en weinig gebruikte douches niet wekelijks spoelen.</strong>',
    '<strong>Dode leidingen laten zitten</strong> na het weghalen van een kraan.',
    '<strong>Een uitslag tussen 100 en 1000 kve/l laten liggen</strong>, omdat melden toch niet hoeft.',
    '<strong>Wachten met melden</strong> boven 1000 kve/l.',
    '<strong>Koper-zilverionisatie plaatsen zonder melding</strong> of zonder schriftelijke motivering.',
    '<strong>Het logboek korter dan drie jaar bewaren.</strong>',
    '<strong>Luchtbevochtigers en spoelinstallaties vergeten</strong> in de RI&amp;E.']),
    p('Gebaseerd op het Drinkwaterbesluit, de Regeling legionellapreventie en wat de ILT beschrijft.')),
  ('Wat u vastlegt: de checklist voor uw legionellaronde', p('Deze ' + str(NQ) + ' vragen zijn dezelfde als in de Check van Quickler. Ja is steeds het goede antwoord. Kies N.v.t. als een vraag niet voor uw locatie geldt, bijvoorbeeld omdat er geen overschrijding was. Het is geen verplicht formulier: uw beheersplan blijft leidend.'),
    *checklist_panels(),
    p('Bronnen: ' + DWB + '; ' + REG + '; ' + ARBO + '.')),
  ('Verwante regels', ul([
    '<strong>Drinkwaterwet</strong> en <strong>Drinkwaterbesluit, hoofdstuk 4</strong> (' + DWB + ').',
    '<strong>Regeling legionellapreventie in drinkwater en warm tapwater</strong>, met de zorginstellingen, de voorschriften voor de risicoanalyse en het aantal meetpunten (' + REG + ').',
    '<strong>Besluit bouwwerken leefomgeving en NEN 1006</strong> voor aanleg en onderhoud van de installatie.',
    '<strong>Besluit activiteiten leefomgeving</strong> voor natte koeltorens, zwembaden en afvalwater.',
    '<strong>Arbobesluit</strong>, afdeling biologische agentia (' + ARBO + '). Zie ook de gids over de <a href="/nl/rie-risico-inventarisatie-en-evaluatie/">RI&amp;E</a>.',
    '<strong>Keukens.</strong> Zie de <a href="/nl/haccp-hygienecode/">gids over HACCP en de hygiënecode</a>.',
    '<strong>Brandveiligheid.</strong> Zie de <a href="/nl/brandveiligheid-checklist/">gids over brandveiligheid</a>.'])),
  ('De ronde doen met uw telefoon en Quickler', p(
    'Het lastige aan legionellapreventie is zelden de regel zelf. Het is elke week spoelen, meten en opschrijven, en dat drie jaar kunnen laten zien. Met Quickler loopt u de ronde en antwoordt u via WhatsApp of Telegram, met spraakberichten, tekst of foto\'s. Quickler zet alles op zijn plek, in uw eigen format, en u krijgt het rapport als PDF of Word.',
    'Wat u niet zegt, verzint Quickler niet. Wie de ronde loopt, hoeft geen nieuwe app te installeren. Elke wijziging die u in het rapport maakt, staat ook in de downloads.',
    'Bij een locatie als in het voorbeeld zegt u welke kranen u heeft gespoeld en welke temperaturen u mat, met een foto van de thermometer of de laboratoriumuitslag. Welke maatregel u neemt en wanneer, blijft uw beslissing. Quickler is een manier om de ronde vast te leggen, geen risicoanalyse of beheersplan van een gecertificeerd bedrijf.',
    '14 dagen gratis, zonder kaart. Daarna [[price:month]] per telefoonnummer per maand, of [[price:year]] per jaar vooruit (2 maanden gratis). Geen contract.')),
  ('Wat Quickler niet doet', p('Quickler vervangt uw oordeel niet en bepaalt niet voor u wat een risico is. De legionellapreventie en de verantwoordelijkheid blijven bij de eigenaar van de installatie. Quickler bespaart u het opnieuw uitschrijven van wat u al gezegd en gefotografeerd heeft.')),
 ],
 faq=FAQ,
 more=None)

# The problem / How Quickler solves it panels (17 Dec 2026).
from country_guides_solve import solve_panels
GUIDE['problem'], GUIDE['solve'] = solve_panels('nl', **{'pt': 'Een logboek van drie jaar en monsters minstens om de zes maanden', 'p': 'Valt uw locatie onder artikel 35 van het Drinkwaterbesluit, dan voert u de maatregelen uit, spoelt u wekelijks wat langer dan een week stilstaat, houdt u een logboek bij dat u drie jaar bewaart en laat u ten minste om de zes maanden bemonsteren door een geaccrediteerde monsternemer. Dat zijn handelingen op verschillende dagen.', 'st': 'Het logboek vult zich met wat uw team op de dag zelf meldt', 's1': 'Bouw een Check vanuit uw beheersplan of logboek. Vragen: tappunt of installatie, gespoeld (ja of nee, datum), temperatuur, uitgevoerde maatregel, datum laatste monsterneming en uitslag, en wijziging sinds de laatste risicoanalyse.', 's2': 'Stuur de Check naar degene die spoelt of de technische dienst, nu of herhaald op de dagen die u kiest, bijvoorbeeld wekelijks.', 's3': 'Hij of zij stuurt de temperatuur, een foto van het tappunt en een spraakbericht over wat gedaan is.', 's4': 'Elk antwoord blijft bewaard met zijn foto, wie het stuurde en wanneer, en elke wijziging staat in de geschiedenis. Een uitslag kan als document bij het antwoord.', 's5': 'Deel de Link zonder login, of download PDF, Word of een spreadsheet van het logboek.', 'nots': 'Het neemt geen monsters, beoordeelt de uitslag niet en spreekt niet namens de ILT.'})
