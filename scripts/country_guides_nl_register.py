# Dutch guide: register gevaarlijke stoffen en risicobeoordeling (4 Dec 2026). Sources: country-notes/nl-gevaarlijke-stoffen-register.md, Arbobesluit hoofdstuk 4 (versie 1 augustus 2026), Beleidsregel boeteoplegging (versie 11 februari 2025), REACH artikel 31 (geconsolideerd 23 juni 2025). Checklist panel = Check spec checks/register-gevaarlijke-stoffen.json, same order and wording.
from country_guides_texts import ul, p, a
def ol(items, start=1): return (f'<ol start="{start}">' if start != 1 else '<ol>') + ''.join(f'<li>{i}</li>' for i in items) + '</ol>'
AB = 'https://wetten.overheid.nl/BWBR0008498'
def art(anchor, label): return a(AB + '#' + anchor, label)
A11 = art('Hoofdstuk1_Afdeling1_Artikel1.1', 'Arbobesluit artikel 1.1')
A42 = art('Hoofdstuk4_Afdeling1_Paragraaf2_Artikel4.2', 'Arbobesluit artikel 4.2')
A42A = art('Hoofdstuk4_Afdeling1_Paragraaf2_Artikel4.2a', 'artikel 4.2a')
A43 = art('Hoofdstuk4_Afdeling1_Paragraaf2_Artikel4.3', 'artikel 4.3')
A44 = art('Hoofdstuk4_Afdeling1_Paragraaf3_Artikel4.4', 'Arbobesluit artikel 4.4')
A410C = art('Hoofdstuk4_Afdeling1_Paragraaf5_Artikel4.10c', 'artikel 4.10c')
A410D = art('Hoofdstuk4_Afdeling1_Paragraaf6_Artikel4.10d', 'artikel 4.10d')
A413 = art('Hoofdstuk4_Afdeling2_Paragraaf2_Artikel4.13', 'Arbobesluit artikel 4.13')
A415 = art('Hoofdstuk4_Afdeling2_Paragraaf2_Artikel4.15', 'artikel 4.15')
A4108 = art('Hoofdstuk4_Afdeling10_Paragraaf3_Artikel4.108', 'Arbobesluit artikel 4.108')
H4 = a(AB + '#Hoofdstuk4', 'Arbobesluit, hoofdstuk 4')
BEL = a('https://wetten.overheid.nl/BWBR0032326', 'Beleidsregel boeteoplegging arbeidsomstandighedenwetgeving')
REACH = a('https://eur-lex.europa.eu/legal-content/NL/TXT/?uri=CELEX:02006R1907-20250623', 'REACH-verordening, artikel 31 (EUR-Lex)')
GS = a('https://www.arboportaal.nl/onderwerpen/gevaarlijke-stoffen', 'Arboportaal, Gevaarlijke stoffen')
INV = a('https://www.nlarbeidsinspectie.nl/onderwerpen/toelichting-zelfinspectie-werken-met-gevaarlijke-stoffen/inventariseren', 'Arbeidsinspectie, stap 1 Inventariseren')
BEO = a('https://www.nlarbeidsinspectie.nl/onderwerpen/toelichting-zelfinspectie-werken-met-gevaarlijke-stoffen/beoordelen', 'Arbeidsinspectie, stap 2 Beoordelen')
MAA = a('https://www.nlarbeidsinspectie.nl/onderwerpen/toelichting-zelfinspectie-werken-met-gevaarlijke-stoffen/maatregelen', 'Arbeidsinspectie, stap 3 Maatregelen')
BOR = a('https://www.nlarbeidsinspectie.nl/onderwerpen/toelichting-zelfinspectie-werken-met-gevaarlijke-stoffen/borging', 'Arbeidsinspectie, stap 4 Borging')
NLA = a('https://www.nlarbeidsinspectie.nl/onderwerpen/arbeidsomstandighedenwet-gevaarlijke-stoffen/gevaarlijke-stoffen', 'Arbeidsinspectie, Gevaarlijke stoffen')
ZELF = a('https://www.zelfinspectie.nl/zelfinspecties/werken-met-gevaarlijke-stoffen', 'de zelfinspectie Werken met gevaarlijke stoffen')
OPGS = a('https://ondernemersplein.overheid.nl/wetten-en-regels/werken-met-gevaarlijke-stoffen/', 'Ondernemersplein, Werken met gevaarlijke stoffen')
OPRIE = a('https://ondernemersplein.overheid.nl/wetten-en-regels/risico-inventarisatie-rie-voor-personeel/', 'Ondernemersplein, RI&E')
GIDS_RIE = a('/nl/rie-risico-inventarisatie-en-evaluatie/', 'onze gids over de RI&E')
GIDS_VIB = a('/nl/stoffenbeoordeling-veiligheidsinformatieblad/', 'onze gids over het veiligheidsinformatieblad (VIB)')
GIDS_BHV = a('/nl/bhv-bedrijfshulpverlening/', 'onze gids over bedrijfshulpverlening')
GIDS_BRAND = a('/nl/brandveiligheid-checklist/', 'onze gids over brandveiligheid')
PRICE = '14 dagen gratis, zonder kaart. Daarna [[price:month]] per telefoonnummer per maand, of [[price:year]] per jaar vooruit (2 maanden gratis). Geen contract.'

GUIDE = dict(
 slug='register-gevaarlijke-stoffen', locale='nl_NL', htmllang='nl', home='/nl/',
 homeLabel='Terug naar de startpagina van Quickler', tg='/nl/', tgLabel='WhatsApp of Telegram',
 day='Bijgewerkt op 5 december 2026', modified='2026-12-05', eyebrow='Gids · Arbo', inshort='Kort samengevat', guide='De volledige gids',
 faqlabel='Veelgestelde vragen', ledeQ='Het antwoord', introQ='Over deze pagina', takeQ='Te doen',
 title='Register gevaarlijke stoffen: wat erin moet en hoe u het bijhoudt | Quickler',
 desc='Wat in het register van gevaarlijke stoffen hoort volgens artikel 4.2 van het Arbobesluit, hoe u de blootstelling beoordeelt, de volgorde van maatregelen, CMR-stoffen, wat de Arbeidsinspectie wil zien en wat een boete kost. Met een checklist van 40 vragen en 20 veelgestelde vragen.',
 h1='Het register van gevaarlijke stoffen: wat erin moet, hoe u het beoordeelt en hoe u het bijhoudt.',
 lede='Werken uw mensen met schoonmaakmiddelen, lijm, verf, kit, olie of oplosmiddelen, of komt er bij het werk lasrook, houtstof of uitlaatgas vrij? Dan moet u volgens het Arbobesluit een overzicht hebben van die gevaarlijke stoffen, met per stof een verwijzing naar het veiligheidsinformatieblad, en moet u beoordelen wat de stoffen met uw mensen doen. Hier leest u wat er precies in het register hoort, hoe de beoordeling werkt, welke maatregelen in welke volgorde komen, wat er extra geldt voor kankerverwekkende stoffen en wat een inspecteur wil zien. Met de artikelen en de boetebedragen erbij. Dit is een praktische gids, geen juridisch advies.',
 take=['Maak een overzicht van alle gevaarlijke stoffen waaraan uw werknemers worden of kunnen worden blootgesteld, ook stoffen die bij het werk vrijkomen. Voeg het bij de RI&E (Arbobesluit artikel 4.2, lid 9).',
  'Zet bij elke stof een verwijzing naar het veiligheidsinformatieblad (VIB). Een vast format is er niet: een spreadsheet is goed.',
  'Beoordeel per stof hoe sterk, hoe lang en via welke weg uw mensen worden blootgesteld, en vergelijk dat met de grenswaarde. Wie dat helemaal niet doet, krijgt direct een boete.',
  'Neem maatregelen in de wettelijke volgorde: eerst vervangen, dan bij de bron beperken, dan collectieve en organisatorische maatregelen, en pas als laatste persoonlijke bescherming (artikel 4.4).',
  'Voor kankerverwekkende, mutagene en reprotoxische stoffen (CMR) gelden extra gegevens in de RI&E, een lijst van blootgestelde werknemers die u 40 jaar bewaart, en jaarlijkse voorlichting.',
  'Werk het register bij bij elk nieuw product, en loop het minstens één keer per jaar na. Met Quickler doet u die ronde met uw telefoon via WhatsApp of Telegram, en krijgt u het verslag in uw eigen format.'],
 panels=[
  ('Wat zegt de wet precies?', p(
    'De kern staat in ' + A42 + '. Kort samengevat:'),
    ul(['<strong>Lid 1:</strong> worden werknemers blootgesteld aan gevaarlijke stoffen, of kan dat gebeuren, dan beoordeelt u in de RI&E de aard, de mate en de duur van die blootstelling. Dat geldt ook als ze zelf niet met de stof werken.',
      '<strong>Lid 2:</strong> u stelt in ieder geval vast aan welke stoffen werknemers worden blootgesteld, wat de gevaren zijn, in welke situaties dat gebeurt en op welke manier.',
      '<strong>Lid 3 en 4:</strong> u stelt het blootstellingsniveau vast, met een geschikte meetmethode of een andere geschikte rekenmethode.',
      '<strong>Lid 5:</strong> u gebruikt onder meer de informatie van de leverancier (het VIB), de omstandigheden en hoeveelheden bij het werk, voorzienbare incidenten en de effectiviteit van uw maatregelen.',
      '<strong>Lid 6 en 7:</strong> werken mensen met meer stoffen, dan beoordeelt u het risico van de combinatie. U toetst de blootstelling aan de grenswaarde.',
      '<strong>Lid 8:</strong> u herziet de beoordeling regelmatig, en in ieder geval bij nieuw werk met gevaarlijke stoffen of als de omstandigheden veranderen.',
      '<strong>Lid 9, het register:</strong> "De gevaarlijke stoffen, bedoeld in het tweede lid, worden opgenomen in een overzicht dat bij de risico-inventarisatie en -evaluatie, bedoeld in artikel 5 van de wet, wordt gevoegd." Per stof staat erin een verwijzing naar het veiligheidsinformatieblad als bedoeld in artikel 31 van de REACH-verordening.']),
    p('Het woord "register" staat dus niet in de wet. De wet spreekt van een overzicht, de Arbeidsinspectie noemt het een registratieoverzicht. In de praktijk heet het het register gevaarlijke stoffen.',
      '<strong>Wat is een gevaarlijke stof?</strong> Volgens ' + A11 + ', lid 5: "stoffen of mengsels waaraan werknemers bij de arbeid worden of kunnen worden blootgesteld die vanwege de eigenschappen van of de omstandigheden waaronder die stoffen of mengsels voorkomen gevaar voor de veiligheid of gezondheid kunnen opleveren". Dat is breder dan alleen producten met een gevarenpictogram: ook stoffen die bij het werk ontstaan vallen eronder.',
      'Bronnen: ' + H4 + '; ' + INV + '.')),
  ('Wie moet wat?', ul([
    '<strong>De werkgever.</strong> U bent verantwoordelijk voor het overzicht, de beoordeling en de maatregelen. Volgens de Arbeidsinspectie gaat die verantwoordelijkheid niet over op leveranciers of adviseurs, ook niet als die het werk voor u doen.',
    '<strong>De leverancier.</strong> Die moet u een VIB geven voor gevaarlijke stoffen en mengsels, uiterlijk bij de eerste levering en gratis (REACH artikel 31). Hoe u dat VIB leest en gebruikt, staat in ' + GIDS_VIB + '.',
    '<strong>De werknemers.</strong> Zij moeten de RI&E altijd kunnen inzien (Arbowet artikel 5, lid 6), en u brengt ze op de hoogte van wat de leverancier over veiligheid en gezondheid meldt (Arbobesluit ' + A410D + ', lid 2).',
    '<strong>De arbodienst of arbeidshygiënist.</strong> Die helpt bij de beoordeling. Zie het kopje over wie deskundig is.']),
    p('Bronnen: ' + INV + '; ' + REACH + '; ' + OPRIE + '.')),
  ('Wat hoort er in het register?', p(
    'De wet vraagt het overzicht met per stof een verwijzing naar het VIB. Om de beoordeling uit lid 2 aan te tonen, adviseert de Arbeidsinspectie (stap 1, Inventariseren) per stof ook dit op te nemen:'),
    ol(['<strong>De naam</strong> van het product of de stof, en de leverancier.',
      '<strong>Waar en bij welk werk</strong> de stof wordt gebruikt of vrijkomt (taak, afdeling of functie).',
      '<strong>De gevaren:</strong> pictogrammen en H-zinnen uit het VIB of van het etiket.',
      '<strong>Bij mengsels de bestanddelen</strong>, elk met percentage en grenswaarde. Tellen de percentages op tot minder dan 100, vraag de leverancier dan naar de rest.',
      '<strong>Hoeveel mensen</strong> eraan worden blootgesteld.',
      '<strong>Een verwijzing naar het actuele VIB</strong>, met de datum of versie.',
      '<strong>Of het een CMR-stof is</strong> (kankerverwekkend, mutageen of reprotoxisch).']),
    p('<strong>Wat mag eruit?</strong> Stoffen die u niet meer gebruikt, ruimt u op. Dan hoeven ze er niet meer in. Producten die alleen bij onderhoud worden gebruikt, noteert u wel, al was het maar voor het noodplan (Arbeidsinspectie).',
      '<strong>Huishoudelijke producten.</strong> Ook een allesreiniger uit de supermarkt kan een gevaarlijke stof zijn als uw mensen ermee werken. De Arbeidsinspectie zegt dat u bij huishoudelijke producten in elk geval de gevaren en de noodmaatregelen moet kennen. Een VIB krijgt u bij zo\'n product niet automatisch, maar als zakelijke gebruiker mag u erom vragen (REACH artikel 31, lid 4).',
      '<strong>Stoffen die bij het werk ontstaan</strong>, zoals lasrook, houtstof, kwartsstof en dieseluitlaat, hebben geen VIB. Ze horen wel in het overzicht.',
      '<strong>Een vast format</strong> is er niet. Een spreadsheet, een tabel in Word of het systeem van uw arbodienst is goed, zolang de inhoud klopt en actueel is. In ' + ZELF + ' van de Arbeidsinspectie vindt u een voorbeeldregister.',
      'Bronnen: ' + INV + '; ' + A42 + '; ' + REACH + '.')),
  ('Extra voor CMR-stoffen en vermoedelijk reprotoxische stoffen', p(
    '<strong>CMR-stoffen</strong> zijn kankerverwekkend, mutageen of giftig voor de voortplanting, categorie 1A of 1B. Op het etiket herkent u ze aan H340, H350 en H360. Voor deze stoffen zet u volgens ' + A413 + ' in ieder geval in de RI&E:'),
    ul(['waarom het gebruik strikt noodzakelijk is en vervangen technisch niet kan;',
      'de hoeveelheid die per jaar wordt gemaakt, gebruikt of opgeslagen;',
      'de soort arbeid die met de stof wordt gedaan;',
      'het aantal werknemers dat wordt of kan worden blootgesteld;',
      'de preventieve maatregelen;',
      'de persoonlijke beschermingsmiddelen;',
      'in welke gevallen de stof is vervangen door een minder gevaarlijke.']),
    p('<strong>De lijst van werknemers.</strong> Daarnaast houdt u een lijst bij van werknemers die worden of kunnen worden blootgesteld, met de blootstelling die ze hebben gehad (' + A415 + '). Elke werknemer mag zijn eigen gegevens inzien. Die lijst bewaart u tot ten minste 40 jaar na het einde van de blootstelling (' + A410C + ', lid 4). Stopt uw bedrijf binnen die 40 jaar, dan gaat de lijst naar de toezichthouder.',
      '<strong>Voorlichting.</strong> Bij CMR-stoffen geeft u ten minste één keer per jaar voorlichting of instructie (Arbobesluit artikel 4.19, lid 1, onderdeel a).',
      '<strong>Vermoedelijk reprotoxisch</strong> (H361, en H362 voor schade via borstvoeding): voor die stoffen vermeldt u in de RI&E de hoeveelheid per jaar, het aantal werknemers op de werkplek waar de stof voorkomt, en de vorm van het werk (' + A42A + ').',
      '<strong>Vermoedelijk kankerverwekkend of mutageen</strong> (H351, H341): daarvoor gelden deze extra gegevens niet. De Arbeidsinspectie raadt wel aan ze in het register te markeren.',
      'Bronnen: ' + H4 + '; ' + INV + '.')),
  ('De beoordeling: hoe doet u dat?', p('Het overzicht is stap 1. De beoordeling is stap 2. De Arbeidsinspectie (stap 2, Beoordelen) beschrijft het zo:'),
    ol(['<strong>Bepaal per stof en per taak de blootstelling:</strong> concentratie, duur en frequentie, via de luchtwegen, de huid en de ogen.',
      '<strong>Vergelijk met de grenswaarde.</strong> De daggemiddelde blootstelling vergelijkt u met de 8-uurs grenswaarde. Bij pieken met een acuut effect (bijvoorbeeld sterk irriterend, bijtend of verdovend) toetst u ook aan de 15-minutenwaarde of plafondwaarde. Wettelijke grenswaarden staan in de Arbeidsomstandighedenregeling. Is er geen wettelijke grenswaarde, dan stelt u zelf een grenswaarde vast op een niveau waarbij geen schade aan de gezondheid kan ontstaan (' + A43 + ', lid 2).',
      '<strong>Mengsels.</strong> De meeste mengsels hebben geen eigen grenswaarde. Beoordeel dan elk bestanddeel. Hebben bestanddelen hetzelfde effect, bijvoorbeeld oplosmiddelen, dan telt u per stof de blootstelling gedeeld door de grenswaarde op. De som moet onder 1 blijven.',
      '<strong>Dezelfde stof in meerdere producten.</strong> Tel de dagelijkse blootstelling op.',
      '<strong>Prioriteren mag.</strong> Begin met CMR-stoffen, stoffen die allergie veroorzaken, veel gebruikte stoffen en stoffen die in kleine hoeveelheden al sterk werken. Leg uw keuze vast.',
      '<strong>Clusteren mag.</strong> Groepeer vergelijkbare stoffen met vergelijkbaar werk, beoordeel de stof met het hoogste risico en beschrijf die aanpak.',
      '<strong>Methode.</strong> Een rekenmodel of metingen volgens NEN-EN 689. Een deskundige interpreteert de uitkomst. Leg aanpak en resultaat vast.']),
    p('<strong>Het VIB is geen beoordeling.</strong> Het blootstellingsscenario in een VIB is geschreven voor een denkbeeldig bedrijf. Alleen als uw situatie op alle punten overeenkomt, mag u waarden overnemen, en dat is zeldzaam (Arbeidsinspectie). Meer daarover in ' + GIDS_VIB + '.',
      'Bronnen: ' + BEO + '; ' + A42 + '.')),
  ('Maatregelen in de wettelijke volgorde', p('Blijkt uit de beoordeling gevaar, dan neemt u maatregelen in deze volgorde (' + A44 + '):'),
    ol(['<strong>Vervangen</strong> door een stof die minder gevaarlijk is, voor zover dat redelijkerwijs kan (lid 2).',
      '<strong>Het vrijkomen voorkomen of beperken</strong> met technische maatregelen, werkprocessen en materialen, bijvoorbeeld een gesloten systeem of afzuiging (lid 3).',
      '<strong>Collectieve beschermingsmaatregelen bij de bron of organisatorische maatregelen</strong>, zoals minder mensen of kortere tijd bij het werk (lid 4).',
      '<strong>Persoonlijke beschermingsmiddelen</strong>, pas als het voorgaande niet kan of niet genoeg is. Draag ze niet langer dan strikt nodig (lid 5 en 6).']),
    p('<strong>Altijd geldend.</strong> Daarnaast gelden algemene maatregelen uit artikel 4.1c, onder meer: zo min mogelijk gevaarlijke stoffen op de werkplek, zo min mogelijk mensen blootgesteld, nette opslag, en niet eten, drinken of roken waar gevaarlijke stoffen zijn. Bij stoffen die huid of ogen kunnen beschadigen (onder meer H314, H315, H317, H318 en H319) draagt men doelmatige handschoenen of oogbescherming.',
      '<strong>Etiketten op de werkplek.</strong> Op elke verpakking staan opvallend en goed leesbaar de naam, de relevante gevaarlijke bestanddelen, de pictogrammen, het signaalwoord en de gevarenzinnen (artikel 4.1d). Dat geldt ook voor een spuitflacon waarin u een product overschenkt.',
      '<strong>Ongelukken.</strong> Brand, explosie en het mengen van stoffen die niet samen mogen, voorkomt u met passende opslag en scheiding (artikel 4.6). Blijkt uit de beoordeling gevaar, dan zijn er procedures voor als het toch misgaat, en kunnen de bhv\'ers die inzien (artikel 4.7). Zie ' + GIDS_BHV + ' en ' + GIDS_BRAND + '.',
      '<strong>Veilige werkwijzen uit een arbocatalogus.</strong> Komt uw werkwijze precies overeen met een veilige werkwijze in de arbocatalogus van uw branche, dan mag u volgens de Arbeidsinspectie aannemen dat de blootstelling onder de grenswaarde blijft. Beschrijf dat in de RI&E.',
      'Bronnen: ' + H4 + '; ' + MAA + '; ' + GS + '.')),
  ('Een uitgewerkt voorbeeld: schoonmaakbedrijf met 14 medewerkers', p(
    'Dit voorbeeld is verzonnen. Een schoonmaakbedrijf werkt bij kantoren. Zes mensen werken dagelijks met producten. De eigenaar maakt het register in een spreadsheet.',
    '<strong>Stap 1, rondlopen.</strong> De eigenaar loopt de bus, het magazijn en twee klantlocaties langs en noteert elk product, ook de ontkalker uit de supermarkt en de ontstopper die alleen bij onderhoud wordt gebruikt.',
    '<strong>Stap 2, VIB\'s verzamelen.</strong> Per product zoekt de eigenaar het VIB op. Het VIB van de vloerstripper ontbreekt en wordt bij de leverancier opgevraagd.',
    '<strong>Stap 3, het register.</strong> Een verkorte weergave. De gevaren komen uit het VIB van het echte product:'),
    ul(['<strong>Sanitairreiniger (zuur).</strong> Taak: sanitair, wekelijks. Gevaar volgens VIB: bijvoorbeeld H314, bijtend. Mensen: 4. Maatregel: doseersysteem, niet verstuiven, handschoenen en bril. VIB: datum noteren.',
      '<strong>Allesreiniger.</strong> Taak: dagelijks. Gevaar volgens VIB: bijvoorbeeld H319, oogirritatie. Mensen: 6. Maatregel: handschoenen. VIB: datum noteren.',
      '<strong>Vloerstripper.</strong> Taak: twee keer per jaar. Gevaar: volgens het VIB. Mensen: 2. Maatregel: ventilatie, handschoenen en bril. VIB: opgevraagd.']),
    p('<strong>Stap 4, beoordelen.</strong> De eigenaar begint met de bijtende producten. De arbodienst beoordeelt de blootstelling met een rekenmodel. De zure reiniger wordt vervangen door een mildere variant waar dat kan. De zure reiniger en de chloorhoudende producten staan voortaan op een aparte plank.',
    '<strong>Stap 5, borgen.</strong> Nieuwe medewerkers krijgen uitleg voordat ze beginnen. Het register gaat als bijlage bij de RI&E, de maatregelen komen in het plan van aanpak. Eén keer per jaar loopt de eigenaar de lijst opnieuw na. Over de RI&E zelf: ' + GIDS_RIE + '.')),
  ('Wie is deskundig?', ul([
    '<strong>Het register maken</strong> kunt u zelf. Daarvoor noemen de bronnen geen opleiding.',
    '<strong>De blootstellingsbeoordeling:</strong> volgens de Arbeidsinspectie een deskundige op het niveau van een arbeidshygiënist, of een gelijkwaardige deskundige, in dienst of extern. Ondernemersplein schrijft: "U moet de blootstellingsbeoordeling altijd laten uitvoeren door een gecertificeerde arbeidshygiënist." Kiest u een gecertificeerde arbeidshygiënist, dan voldoet u aan beide.',
    '<strong>De RI&E</strong> moet in de meeste gevallen worden getoetst door een gecertificeerde arbodienst of arbodeskundige (Ondernemersplein). De Arbeidsinspectie noemt een uitzondering voor bedrijven met minder dan 25 werknemers die een branche-RI&E gebruiken waarin de blootstelling al deskundig is beoordeeld. Zie ' + GIDS_RIE + '.']),
    p('Bronnen: ' + BEO + '; ' + OPGS + '; ' + OPRIE + '.')),
  ('Wat de inspecteur wil zien', p(
    'De inspecteur neemt volgens de Arbeidsinspectie een steekproef van stoffen en kijkt per stof of:'),
    ul(['de blootstelling per taak is vastgesteld;', 'die is vergeleken met de grenswaarde;', 'een geaccepteerde methode is gebruikt;',
      'de dagelijkse blootstelling is opgeteld voor stoffen die in meer producten zitten;', 'de gecombineerde blootstelling is meegewogen bij stoffen met hetzelfde effect;', 'de beoordelaar een deskundige op het niveau van een arbeidshygiënist is.']),
    p('<strong>Houd klaar:</strong> het register met de verwijzingen naar de VIB\'s, de actuele VIB\'s, de blootstellingsbeoordeling met de methode, de RI&E met plan van aanpak, bewijs van voorlichting, de lijst van werknemers bij CMR-stoffen, het noodplan (zoals een oogspoelvoorziening waarmee minstens 15 minuten kan worden gespoeld) en de jaarlijkse controle.',
      'Bronnen: ' + BEO + '; ' + BOR + '; ' + NLA + '.')),
  ('Boetes: wat kost het?', p(
    'De bedragen staan in de tarieflijst van de ' + BEL + '. Het type overtreding bepaalt of u direct een boete krijgt. Een <strong>overtreding met directe boete</strong> (ODB) of een <strong>zware overtreding</strong> (ZO) levert meteen een boete op. Bij een <strong>overige overtreding</strong> (OO) krijgt u eerst een waarschuwing of een eis tot naleving, en pas een boete als het opnieuw wordt geconstateerd. Een ZO telt dubbel.'),
    ul(['<strong>Geen beoordeling, of niet vastgesteld aan welke stoffen uw mensen worden blootgesteld</strong> (artikel 4.2, lid 1 tot en met 5): categorie 5, normbedrag 4.500 euro, directe boete.',
      '<strong>Geen combinatie van stoffen beoordeeld, niet getoetst aan de grenswaarde of de beoordeling niet herzien</strong> (artikel 4.2, lid 6 tot en met 8): categorie 4, 3.000 euro, eerst een waarschuwing.',
      '<strong>Ontbrekende gegevens over vermoedelijk reprotoxische stoffen</strong> (artikel 4.2a) of CMR-stoffen (artikel 4.13): categorie 3, 1.500 euro, eerst een waarschuwing.',
      '<strong>Geen lijst van werknemers bij CMR-stoffen</strong> (artikel 4.15): categorie 1, 340 euro, eerst een waarschuwing.',
      '<strong>Geen voorlichting en onderricht</strong> (artikel 4.10d): categorie 3, 1.500 euro, eerst een waarschuwing.',
      '<strong>Werknemers boven de grenswaarde blootgesteld</strong> (artikel 4.4, lid 1): categorie 6, normbedrag 9.000 euro, als zware overtreding keer 2, dus 18.000 euro, direct. De wettelijke volgorde van maatregelen niet gevolgd (lid 2 tot en met 5): categorie 6, eerst een waarschuwing.',
      '<strong>Geen doelmatige beschermingsmiddelen tegen huid- of oogcontact</strong> bij stoffen waarvoor dat nodig is, zoals stoffen met de gevarenaanduiding H314 of H315 (artikel 4.1c, lid 1, onderdeel f en g): categorie 6, normbedrag 9.000 euro, als zware overtreding keer 2, dus 18.000 euro, direct.',
      '<strong>Een zwangere of borstvoedende werknemer blootgesteld aan lood of een verboden stof</strong> (artikel 4.108): categorie 7, normbedrag 13.500 euro, als zware overtreding keer 2, dus 27.000 euro, direct.',
      '<strong>Geen RI&E</strong> (Arbowet artikel 5, lid 1): categorie 5, 4.500 euro, directe boete.']),
    p('<strong>Let op:</strong> het overzicht zelf (artikel 4.2, lid 9) staat niet in de boetelijst. Ontbreekt het, dan kan de inspecteur meestal wel vaststellen dat u niet weet aan welke stoffen uw mensen worden blootgesteld (lid 2), en daarvoor volgt direct een boete.',
      '<strong>Kleiner bedrijf, lager bedrag.</strong> De normbedragen gelden voor bedrijven met 500 of meer werknemers. Kleinere bedrijven betalen een percentage van het normbedrag: minder dan 5 werknemers 10 procent, 5 tot en met 9 werknemers 20 procent, 10 tot en met 39 werknemers 30 procent, 40 tot en met 99 werknemers 50 procent, 100 tot en met 249 werknemers 60 procent, 250 tot en met 499 werknemers 80 procent. Het gaat om de hele juridische eenheid. <strong>Voorbeeld:</strong> geen beoordeling bij een bedrijf met 8 werknemers is 20 procent van 4.500 = 900 euro; met 14 werknemers 30 procent = 1.350 euro.',
      '<strong>Verhogingen.</strong> Zijn meer dan 10 werknemers aan een niet-administratieve overtreding blootgesteld, dan gaat het bedrag keer 1,5, bij meer dan 50 keer 2. Een herhaling binnen vijf jaar na een onherroepelijke boete kost 100 procent extra (Arbowet artikel 34). De inspecteur kan het werk ook stilleggen bij ernstig gevaar.',
      'Bronnen: ' + BEL + '; ' + H4 + '; ' + NLA + '.')),
  ('Bijhouden en bewaren', ul([
    '<strong>Bij elke verandering:</strong> een nieuw product, een vervangen stof, een herzien VIB, nieuwe maatregelen of nieuw werk. Volgens artikel 4.2, lid 8 herziet u dan de beoordeling. De Arbeidsinspectie noemt ook nieuwe medewerkers, uitzendkrachten en zzp\'ers als reden om opnieuw te kijken.',
    '<strong>Minstens één keer per jaar</strong> controleert u de veiligheidssituatie, adviseert de Arbeidsinspectie. Kijk dan ook of CMR-stoffen inmiddels vervangen kunnen worden.',
    '<strong>VIB-versies.</strong> Een leverancier moet een herzien VIB uit zichzelf sturen aan iedereen aan wie hij het product de twaalf maanden daarvoor leverde (REACH artikel 31, lid 9). Houd toch zelf bij welke versie u heeft.',
    '<strong>Bewaren.</strong> Voor de lijst van werknemers bij CMR-stoffen en de uitslagen van gezondheidsonderzoek geldt een bewaartermijn van ten minste 40 jaar na het einde van de blootstelling (artikel 4.10c, lid 4). Voor het overzicht zelf noemt de wet geen termijn. Bewaar oude versies toch: als iemand later ziek wordt, wilt u kunnen laten zien wie wanneer met welke stof werkte.',
    '<strong>Medische gegevens</strong> uit een gezondheidsonderzoek houdt de arbodienst of bedrijfsarts bij, niet de werkgever (artikel 4.10c, lid 1).']),
    p('Bronnen: ' + H4 + '; ' + BOR + '; ' + REACH + '.')),
  ('Veelgemaakte fouten', ol([
    '<strong>Alleen gekochte producten noteren</strong> en lasrook, stof of uitlaatgas vergeten.',
    '<strong>Een map met VIB\'s aanzien voor een register.</strong> Het overzicht en de beoordeling ontbreken dan nog.',
    '<strong>Het VIB-scenario overnemen</strong> zonder te controleren of uw werk ermee overeenkomt.',
    '<strong>Bestanddelen van mengsels niet apart noteren</strong> of de percentages niet controleren.',
    '<strong>Per product beoordelen</strong> en vergeten dat dezelfde stof in meer producten zit.',
    '<strong>Handschoenen als eerste en enige maatregel.</strong> Persoonlijke bescherming is de laatste stap.',
    '<strong>Geen etiket</strong> op een spuitflacon waarin een product is overgeschonken.',
    '<strong>Het register niet bijwerken</strong> na een nieuw product of nieuw VIB.',
    '<strong>Geen lijst van werknemers</strong> bij CMR-stoffen, of die lijst weggooien.',
    '<strong>Geen uitleg</strong> voor uitzendkrachten en nieuwe medewerkers.']),
    p('Gebaseerd op het Arbobesluit en op wat de Arbeidsinspectie in de zelfinspectie benoemt.')),
  ('De checklist voor de ronde', p('Dit zijn dezelfde 40 vragen die Quickler stelt als u de ronde loopt. Bij elke vraag is Ja het goede antwoord. Kies N.v.t. als een vraag niet voor u geldt, bijvoorbeeld de CMR-vragen als u geen CMR-stoffen heeft.'),
    p('<strong>Locatie</strong>'),
    ol(['Welke locatie of ruimte loopt u nu langs?'], 1),
    p('<strong>Het overzicht (register)</strong>'),
    ol(['Is er een overzicht van de gevaarlijke stoffen op deze locatie?', 'Is het overzicht bij de RI&E gevoegd?', 'Staat elk product dat u hier in de kast, het magazijn of de bus ziet op het overzicht?', 'Staan ook stoffen op het overzicht die bij het werk vrijkomen, zoals lasrook, houtstof of uitlaatgas?', 'Is het overzicht bijgewerkt na het laatste nieuwe of vervangen product?', 'Foto van een pagina van het overzicht'], 2),
    p('<strong>Langs de kast</strong>'),
    ol(['Heeft elke verpakking een leesbaar etiket met de naam, de gevarenpictogrammen en de gevarenzinnen?', "Hebben flessen en spuitflacons waarin een product is overgeschonken ook zo'n etiket?", 'Is van elk product een veiligheidsinformatieblad (VIB) aanwezig?', 'Staat bij elk product op het overzicht een verwijzing naar het VIB?', "Zijn de VIB's in het Nederlands?", "Weten de medewerkers waar ze de VIB's kunnen vinden?", 'Foto van het etiket van een product', 'Staan stoffen die niet samen mogen, gescheiden opgeslagen?', 'Staan er op de werkplek niet meer gevaarlijke stoffen dan nodig?', 'Wordt er niet gegeten, gedronken of gerookt waar gevaarlijke stoffen staan?', 'Foto van de opslagplek'], 8),
    p('<strong>De beoordeling</strong>'),
    ol(['Is per stof beoordeeld hoe sterk, hoe lang en op welke manier medewerkers worden blootgesteld?', 'Is de blootstelling vergeleken met de grenswaarde?', 'Heeft u een eigen grenswaarde vastgesteld voor stoffen zonder wettelijke grenswaarde?', 'Is meegewogen wat stoffen samen doen, als medewerkers met meer dan één stof werken?', 'Welke methode is gebruikt om de blootstelling vast te stellen?', 'Is de beoordeling gedaan of gecontroleerd door een arbeidshygiënist of een gelijkwaardige deskundige?'], 19),
    p('<strong>Maatregelen</strong>'),
    ol(['Is eerst gekeken of een gevaarlijk product vervangen kan worden door een minder gevaarlijk?', 'Zijn maatregelen bij de bron genomen, zoals afzuiging of een gesloten systeem, voordat persoonlijke bescherming wordt ingezet?', 'Liggen geschikte handschoenen en oogbescherming klaar bij producten die huid of ogen kunnen beschadigen?', 'Is er een oogspoelvoorziening binnen bereik?', 'Is vastgelegd wat medewerkers doen als er iets misgaat, zoals lekkage, morsen of brand?', "Kennen de bhv'ers de stoffen en wat ze bij een ongeval moeten doen?"], 25),
    p('<strong>Kankerverwekkende stoffen en zwangerschap</strong>'),
    ol(['Is nagegaan of er kankerverwekkende, mutagene of reprotoxische stoffen (CMR, H340, H350, H360) aanwezig zijn?', 'Is voor elke CMR-stof vastgelegd waarom die nodig is en vervangen technisch niet kan?', 'Is er een lijst van werknemers die aan CMR-stoffen kunnen worden blootgesteld?', 'Krijgen deze werknemers minstens één keer per jaar voorlichting of instructie?', 'Is geregeld dat zwangere medewerkers en medewerkers die borstvoeding geven geen werk doen waarbij ze aan lood of andere voor hen verboden stoffen kunnen worden blootgesteld?'], 31),
    p('<strong>Uitleg en controle</strong>'),
    ol(['Hebben alle medewerkers die met de stoffen werken uitleg gekregen over de gevaren en de maatregelen?', 'Krijgt wie nieuw begint, ook een uitzendkracht, die uitleg voordat hij met de stoffen werkt?', 'Krijgen medewerkers die voor het eerst met gevaarlijke stoffen gaan werken een arbeidsgezondheidskundig onderzoek aangeboden?', 'Is de veiligheidssituatie het afgelopen jaar gecontroleerd?', 'Wat moet er na deze ronde nog gebeuren, en wie doet het?'], 36),
    p('Bronnen: ' + H4 + '; ' + REACH + '; ' + INV + '; ' + BOR + '.')),
  ('Verwante regels', ul([
    '<strong>RI&E en plan van aanpak.</strong> Arbowet artikel 5. Het register is een bijlage bij de RI&E. Zie ' + GIDS_RIE + '.',
    '<strong>Veiligheidsinformatieblad.</strong> Wat erin staat, hoe u het controleert en hoe u er een beoordeling mee doet: ' + GIDS_VIB + '.',
    '<strong>Arbobesluit hoofdstuk 4, afdeling 1</strong>, de belangrijkste artikelen: 4.1b (zorgplicht), 4.1c (algemene preventieve maatregelen), 4.1d (etiketten op de werkplek), 4.2 (beoordelen en het overzicht), 4.2a (vermoedelijk reprotoxische stoffen), 4.3 (grenswaarden), 4.4 (volgorde van maatregelen), 4.5 (ventilatie), 4.6 en 4.7 (ongewilde gebeurtenissen), 4.10a tot en met 4.10c (gezondheidsonderzoek en dossiers), 4.10d (voorlichting en onderricht).',
    '<strong>Afdeling 2, CMR-stoffen:</strong> 4.13 (extra gegevens in de RI&E), 4.15 (lijst van werknemers), 4.16 tot en met 4.19 (grenswaarden, vervangen, beperken en voorlichting).',
    '<strong>Zwangeren en borstvoeding.</strong> ' + A4108 + ' verbiedt werk waarbij een zwangere of borstvoedende werknemer kan worden blootgesteld aan lood en loodverbindingen, of aan stoffen die het ongeboren kind of de zuigeling via een genotoxisch werkingsmechanisme kunnen schaden. Artikel 4.109 verbiedt zwangere werknemers werk met blootstelling aan toxoplasma en rubellavirus, tenzij zij immuun zijn.',
    '<strong>Gezondheidsonderzoek.</strong> Wie voor het eerst met gevaarlijke stoffen gaat werken, krijgt vooraf de gelegenheid voor een arbeidsgezondheidskundig onderzoek (artikel 4.10a, lid 1).',
    '<strong>Opslag en vergunning.</strong> Voor opslag van gevaarlijke stoffen kan een omgevingsvergunning of melding nodig zijn, via het Omgevingsloket (Ondernemersplein).',
    '<strong>BHV.</strong> Bhv\'ers moeten de stoffen, de risico\'s en de maatregelen kennen (Arbeidsinspectie, Borging). Zie ' + GIDS_BHV + '.']),
    p('Bronnen: ' + H4 + '; ' + BOR + '; ' + OPGS + '; ' + OPRIE + '.')),
  ('De ronde doen met uw telefoon en Quickler', p(
    'Het lastige aan een register is niet de wet, maar het uitwerken van uw aantekeningen. Met Quickler loopt u langs de kast, het magazijn en de bus en beantwoordt u de vragen via WhatsApp of Telegram, met spraakberichten, tekst of foto\'s van etiketten en VIB\'s. Quickler zet alles op zijn plek, in uw eigen format, en u krijgt het verslag als PDF of Word.',
    'Wat u niet zegt, verzint Quickler niet. Wie de ronde loopt, hoeft geen nieuwe app te installeren. Elke wijziging die u in het verslag maakt, staat ook in de downloads.',
    'Welke stoffen gevaarlijk zijn, hoe u de blootstelling beoordeelt en welke maatregel u neemt, blijft uw beslissing en die van uw deskundige.',
    PRICE)),
  ('Wat Quickler niet doet', p('Quickler beoordeelt de blootstelling niet en vervangt geen arbeidshygiënist. Het register, de beoordeling en de verantwoordelijkheid blijven bij uw bedrijf. Quickler bespaart u het opnieuw uitschrijven van wat u al gezegd en gefotografeerd heeft.')),
 ],
 faq=[
  ('Is een register van gevaarlijke stoffen verplicht?', 'Ja. Arbobesluit artikel 4.2, lid 9 schrijft een overzicht voor van de gevaarlijke stoffen waaraan werknemers worden of kunnen worden blootgesteld, met per stof een verwijzing naar het VIB. Het overzicht hoort bij de RI&E.'),
  ('Heb ik een register nodig als ik geen personeel heb?', 'De plicht in het Arbobesluit geldt voor werkgevers met werknemers. Werken er uitzendkrachten, stagiairs of andere mensen onder uw gezag, dan geldt het wel. Ook zonder plicht is een lijst met de gevaren en VIB\'s verstandig.'),
  ('Is er een vast format?', 'Nee. Een spreadsheet, een tabel in Word of het systeem van uw arbodienst is goed, als de inhoud klopt en actueel is (Arbeidsinspectie, Inventariseren).'),
  ('Moeten schoonmaakmiddelen uit de supermarkt erin?', 'Als uw mensen ermee werken en ze gevaarlijk zijn, wel. Bij huishoudelijke producten moet u in elk geval de gevaren en de noodmaatregelen kennen (Arbeidsinspectie). Een VIB kunt u als zakelijke gebruiker opvragen (REACH artikel 31, lid 4).'),
  ('Moeten lasrook, houtstof en uitlaatgas erin?', 'Ja. Ook stoffen die bij het werk ontstaan zijn gevaarlijke stoffen. Ze hebben geen VIB, maar horen wel in het overzicht en in de beoordeling.'),
  ('Wat als ik geen VIB heb gekregen?', 'Vraag het op bij de leverancier. Die moet het gratis leveren, uiterlijk bij de eerste levering (REACH artikel 31, lid 8). Tot die tijd blijft u verantwoordelijk.'),
  ('Hoe vaak moet ik het register bijwerken?', 'Bij elke verandering: een nieuw product, een vervangen stof, een herzien VIB, nieuw werk (Arbobesluit artikel 4.2, lid 8). De Arbeidsinspectie adviseert daarnaast minstens één keer per jaar een controle.'),
  ('Wat is het verschil tussen het register en de beoordeling?', 'Het register is de lijst van stoffen met de verwijzing naar het VIB. De beoordeling zegt hoe sterk, hoe lang en hoe uw mensen worden blootgesteld, en of dat onder de grenswaarde blijft. Beide horen bij de RI&E.'),
  ('Wie mag de beoordeling doen?', 'De Arbeidsinspectie vraagt een deskundige op het niveau van een arbeidshygiënist. Ondernemersplein noemt een gecertificeerde arbeidshygiënist. Met de laatste voldoet u aan beide.'),
  ('Mag ik de waarden uit het VIB overnemen?', 'Alleen als uw werk op alle punten overeenkomt met het blootstellingsscenario in het VIB. Dat is zeldzaam (Arbeidsinspectie, Beoordelen).'),
  ('Wat als er voor een stof geen grenswaarde is?', 'Dan stelt u zelf een grenswaarde vast, op een niveau waarbij geen schade aan de gezondheid kan ontstaan (Arbobesluit artikel 4.3, lid 2). Laat dat door een deskundige doen.'),
  ('In welke volgorde moet ik maatregelen nemen?', 'Eerst vervangen, dan het vrijkomen beperken, dan collectieve of organisatorische maatregelen, en pas als laatste persoonlijke beschermingsmiddelen (Arbobesluit artikel 4.4).'),
  ('Wat is er extra bij kankerverwekkende stoffen?', 'In de RI&E legt u onder meer vast waarom de stof nodig is, waarom vervangen niet kan, hoeveel u per jaar gebruikt en hoeveel mensen eraan worden blootgesteld (artikel 4.13). U houdt een lijst bij van blootgestelde werknemers (artikel 4.15) en geeft jaarlijks voorlichting (artikel 4.19).'),
  ('Hoe lang moet ik de lijst van blootgestelde werknemers bewaren?', 'Tot ten minste 40 jaar na het einde van de blootstelling (Arbobesluit artikel 4.10c, lid 4). Stopt uw bedrijf eerder, dan gaat de lijst naar de toezichthouder.'),
  ('Wat doe ik met een fles zonder etiket?', 'Zet er een etiket op met de naam, de gevaarlijke bestanddelen, de pictogrammen, het signaalwoord en de gevarenzinnen (Arbobesluit artikel 4.1d). Weet u niet wat erin zit, gebruik het dan niet en voer het af als gevaarlijk afval.'),
  ('Wat kost een boete?', 'Geen beoordeling is een directe boete met een normbedrag van 4.500 euro, verlaagd naar bedrijfsgrootte: bij 8 werknemers 900 euro. Andere overtredingen staan in het kopje over boetes (Beleidsregel boeteoplegging, tarieflijst).'),
  ('Mag een zwangere werknemer met gevaarlijke stoffen werken?', 'Niet met lood of loodverbindingen, en niet met stoffen die het ongeboren kind via een genotoxisch werkingsmechanisme kunnen schaden (Arbobesluit artikel 4.108). Dat geldt ook tijdens de borstvoeding. Bekijk de rest per stof in de RI&E.'),
  ('Moeten medewerkers het register kunnen inzien?', 'Werknemers moeten de RI&E altijd kunnen inzien (Arbowet artikel 5, lid 6). Het register hoort bij de RI&E.'),
  ('Kan ik de ronde voor mijn register met WhatsApp of Telegram doen?', 'Met Quickler beantwoordt u de 40 vragen van de checklist via WhatsApp of Telegram, met spraakberichten, tekst en foto\'s, en krijgt u het verslag in uw eigen format als PDF of Word. Quickler beoordeelt de blootstelling niet: dat blijft aan u en uw deskundige.'),
  ('Wat kost Quickler?', PRICE),
 ],
 more=None)

# The problem / How Quickler solves it panels (17 Dec 2026).
from country_guides_solve import solve_panels
GUIDE['problem'], GUIDE['solve'] = solve_panels('nl', **{'pt': 'Een stoffenregister dat bij elk nieuw product moet worden bijgewerkt', 'p': 'U maakt een overzicht van alle gevaarlijke stoffen waaraan uw werknemers worden of kunnen worden blootgesteld en voegt het bij de RI&E (Arbobesluit artikel 4.2, lid 9), met bij elke stof een verwijzing naar het veiligheidsinformatieblad. Een vast format is er niet. Het register werkt u bij bij elk nieuw product en loopt u minstens één keer per jaar na.', 'st': 'Eén ronde per product, met foto van etiket en veiligheidsinformatieblad', 's1': 'Bouw een Check vanuit uw huidige stoffenlijst of een spreadsheet. Vragen: product en plaats van gebruik, leverancier, aanwezigheid (ja of nee) en datum van het veiligheidsinformatieblad, gevaren uit rubriek 2, bestanddelen uit rubriek 3 en genomen maatregelen.', 's2': 'Stuur de Check naar degene die het product gebruikt of inkoopt, nu bij een nieuw product, of herhaald op de dagen die u kiest voor de jaarlijkse ronde.', 's3': 'Hij of zij fotografeert het etiket en het veiligheidsinformatieblad en spreekt de rest in.', 's4': "Per product blijven foto's en antwoorden bewaard met wie ze stuurde en wanneer. Een nee bij de aanwezigheid van het veiligheidsinformatieblad kan volgens een regel van u als Gebrek op de Taaklijst komen.", 's5': 'Deel de Link zonder login met de Arbeidsinspectie of een adviseur, of download PDF, Word of een spreadsheet van het register.', 'nots': 'Het beoordeelt de blootstelling niet, vergelijkt niets met grenswaarden en spreekt niet namens de Arbeidsinspectie.'})
