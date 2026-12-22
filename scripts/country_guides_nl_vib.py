# Dutch guide: stoffenbeoordeling met een veiligheidsinformatieblad (4 Dec 2026). Sources: country-notes/nl-gevaarlijke-stoffen-vib.md, REACH artikel 31 en bijlage II (geconsolideerde tekst 23 juni 2025, EUR-Lex), Arbobesluit hoofdstuk 4 (versie 1 augustus 2026), Beleidsregel boeteoplegging (versie 11 februari 2025). Checklist panel = Check spec checks/stoffenbeoordeling-veiligheidsinformatieblad.json, same order and wording.
from country_guides_texts import ul, p, a
def ol(items, start=1): return (f'<ol start="{start}">' if start != 1 else '<ol>') + ''.join(f'<li>{i}</li>' for i in items) + '</ol>'
AB = 'https://wetten.overheid.nl/BWBR0008498'
A42 = a(AB + '#Hoofdstuk4_Afdeling1_Paragraaf2_Artikel4.2', 'Arbobesluit artikel 4.2')
A410D = a(AB + '#Hoofdstuk4_Afdeling1_Paragraaf6_Artikel4.10d', 'Arbobesluit artikel 4.10d')
A41D = a(AB + '#Hoofdstuk4_Afdeling1_Paragraaf2_Artikel4.1d', 'Arbobesluit artikel 4.1d')
H4 = a(AB + '#Hoofdstuk4', 'Arbobesluit, hoofdstuk 4')
BEL = a('https://wetten.overheid.nl/BWBR0032326', 'Beleidsregel boeteoplegging arbeidsomstandighedenwetgeving')
REACH = a('https://eur-lex.europa.eu/legal-content/NL/TXT/?uri=CELEX:02006R1907-20250623', 'REACH-verordening, artikel 31 en bijlage II (EUR-Lex)')
AP_VIB = a('https://www.arboportaal.nl/externe-bronnen/overige-nuttige-links/veiligheidsinformatieblad-vib', 'Arboportaal, Veiligheidsinformatieblad (VIB)')
AP_GS = a('https://www.arboportaal.nl/onderwerpen/gevaarlijke-stoffen', 'Arboportaal, Gevaarlijke stoffen')
AI_INV = a('https://www.nlarbeidsinspectie.nl/onderwerpen/toelichting-zelfinspectie-werken-met-gevaarlijke-stoffen/inventariseren', 'Arbeidsinspectie, stap 1 Inventariseren')
AI_BEO = a('https://www.nlarbeidsinspectie.nl/onderwerpen/toelichting-zelfinspectie-werken-met-gevaarlijke-stoffen/beoordelen', 'Arbeidsinspectie, stap 2 Beoordelen')
AI_MAA = a('https://www.nlarbeidsinspectie.nl/onderwerpen/toelichting-zelfinspectie-werken-met-gevaarlijke-stoffen/maatregelen', 'Arbeidsinspectie, stap 3 Maatregelen')
AI_BOR = a('https://www.nlarbeidsinspectie.nl/onderwerpen/toelichting-zelfinspectie-werken-met-gevaarlijke-stoffen/borging', 'Arbeidsinspectie, stap 4 Borging')
OP_GS = a('https://ondernemersplein.overheid.nl/wetten-en-regels/werken-met-gevaarlijke-stoffen/', 'Ondernemersplein, Werken met gevaarlijke stoffen')
OP_REACH = a('https://ondernemersplein.overheid.nl/wetten-en-regels/verplichtingen-bij-chemische-stoffen-reach/', 'Ondernemersplein, Verplichtingen bij chemische stoffen (REACH)')
VIBCHECK = a('https://www.inspectie-checklist.nl/checklist/vib-check', 'VIB-check')
ZELF = a('https://www.zelfinspectie.nl/zelfinspecties/werken-met-gevaarlijke-stoffen', 'zelfinspectie Werken met gevaarlijke stoffen')
REG = a('/nl/register-gevaarlijke-stoffen/', 'onze gids over het register van gevaarlijke stoffen')
RIEG = a('/nl/rie-risico-inventarisatie-en-evaluatie/', 'onze gids over de RI&E')
BHVG = a('/nl/bhv-bedrijfshulpverlening/', 'onze gids over bedrijfshulpverlening')
PRICE = '14 dagen gratis, zonder kaart. Daarna [[price:month]] per telefoonnummer per maand, of [[price:year]] per jaar vooruit (2 maanden gratis). Geen contract.'

GUIDE = dict(
 slug='stoffenbeoordeling-veiligheidsinformatieblad', locale='nl_NL', htmllang='nl', home='/nl/',
 homeLabel='Terug naar de startpagina van Quickler', tg='/nl/', tgLabel='WhatsApp of Telegram',
 day='Bijgewerkt op 5 december 2026', modified='2026-12-05', eyebrow='Gids · Gevaarlijke stoffen', inshort='Kort samengevat', guide='De volledige gids',
 faqlabel='Veelgestelde vragen', ledeQ='Het antwoord', introQ='Over deze pagina', takeQ='Te doen',
 title='Veiligheidsinformatieblad (VIB): lezen, controleren en een stoffenbeoordeling doen | Quickler',
 desc='Wanneer de leverancier een VIB moet leveren, in welke taal, de 16 rubrieken, hoe u een VIB controleert en hoe u ermee een stoffenbeoordeling doet voor uw eigen werk. Met de artikelen uit REACH en het Arbobesluit, een checklist van 31 vragen per product en 20 veelgestelde vragen.',
 h1='Het veiligheidsinformatieblad (VIB): zo leest u het en zo doet u er een stoffenbeoordeling mee.',
 lede='Een veiligheidsinformatieblad (VIB, in het Engels SDS) is het document waarin de leverancier vertelt wat een stof of mengsel gevaarlijk maakt en hoe u er veilig mee werkt. De leverancier moet het u gratis geven, in het Nederlands, uiterlijk bij de eerste levering. U gebruikt het VIB voor uw register en uw beoordeling, maar het vervangt die beoordeling niet: het VIB beschrijft het product, niet uw werk. Hier leest u wat er in een VIB moet staan, hoe u controleert of het deugt, en hoe u er stap voor stap een stoffenbeoordeling mee doet.',
 take=['Vraag voor elk gevaarlijk product het VIB op en lees het voordat het product in gebruik gaat. De leverancier moet het gratis leveren, uiterlijk bij de eerste levering (REACH artikel 31, lid 8).',
  'Controleer of het VIB in het Nederlands is, een datum heeft en alle 16 rubrieken bevat. De VIB-check van de Arbeidsinspectie geeft een eerste indruk.',
  'Neem de gevaren (rubriek 2) en de bestanddelen (rubriek 3) over in uw register, met een verwijzing naar het VIB (Arbobesluit artikel 4.2, lid 9).',
  'Beoordeel de blootstelling bij uw eigen werk: het blootstellingsscenario in het VIB gaat over een denkbeeldig bedrijf. Controleer ook de grenswaarden uit rubriek 8, want die kloppen niet altijd.',
  'Vertel uw medewerkers wat in het VIB staat (Arbobesluit artikel 4.10d, lid 2) en kijk elk product minstens één keer per jaar opnieuw na.',
  'Met Quickler doet u de ronde per product met uw telefoon via WhatsApp of Telegram, met foto\'s van etiket en VIB, en krijgt u het verslag in uw eigen format.'],
 panels=[
  ('Wat is een VIB?', p(
    'Een VIB is volgens Arboportaal een gestructureerd document met de risico\'s van een stof of mengsel en aanbevelingen voor veilig gebruik. VIB en SDS (safety data sheet) zijn hetzelfde document.',
    'De regels staan in artikel 31 van de Europese REACH-verordening. Hoe een VIB moet worden opgesteld, staat in bijlage II van die verordening. Daarin staat ook waarvoor het VIB dient: het moet werkgevers in staat stellen na te gaan of er gevaarlijke stoffen op de werkplek zijn en de risico\'s voor de werknemers te beoordelen (bijlage II, punt 0.2.2).',
    'Het VIB is dus de informatie van de leverancier over het product. Het is niet uw eigen beoordeling van het werk dat uw mensen ermee doen. Dat verschil is de kern van deze gids.',
    'Bronnen: ' + REACH + '; ' + AP_VIB + '.')),
  ('Wanneer moet de leverancier een VIB leveren?', p('Volgens REACH artikel 31, lid 1 moet de leverancier een VIB geven voor een stof of mengsel dat:'),
    ul(['als gevaarlijk is ingedeeld volgens de CLP-verordening (Verordening (EG) nr. 1272/2008);',
      'persistent, bioaccumulerend en toxisch is (PBT), of zeer persistent en zeer bioaccumulerend (zPzB);',
      'op de kandidaatslijst van zeer zorgwekkende stoffen staat.']),
    p('<strong>Op verzoek (lid 3).</strong> Voor een mengsel dat zelf niet als gevaarlijk is ingedeeld, moet de leverancier een VIB geven als u erom vraagt en het mengsel onder meer bevat: (bij een niet-gasvormig mengsel) 0,1 gewichtsprocent of meer van een stof die huidallergie kan veroorzaken (categorie 1), kankerverwekkend is in categorie 2 of giftig voor de voortplanting, of een stof waarvoor een Europese grenswaarde voor blootstelling op het werk geldt.',
      '<strong>Producten voor consumenten (lid 4).</strong> Wordt een gevaarlijk product aan het grote publiek verkocht met voldoende informatie op de verpakking, dan hoeft er geen VIB bij. Maar als zakelijke gebruiker mag u erom vragen, en dan moet de leverancier het geven. Dat geldt dus ook voor de ontkalker uit de bouwmarkt of de supermarkt die uw mensen gebruiken.',
      '<strong>Wanneer en hoe (lid 8).</strong> Gratis, op papier of elektronisch, uiterlijk op de dag van de eerste levering.',
      '<strong>Bij een nieuwe versie (lid 9).</strong> De leverancier past het VIB direct aan bij nieuwe informatie over gevaren of maatregelen, of bij een nieuwe autorisatie of beperking. De nieuwe versie gaat gratis naar iedereen aan wie hij het product in de voorafgaande twaalf maanden leverde.',
      '<strong>Zonder VIB.</strong> Stoffen die bij het werk ontstaan, zoals lasrook, houtstof en soldeerdamp, hebben geen VIB. Die moet u toch beoordelen. Volgens de Arbeidsinspectie neemt u dan alle redelijke maatregelen en vraagt u hulp aan een brancheorganisatie, arbodienst of arbeidshygiënist.',
      'Bronnen: ' + REACH + '; ' + AI_INV + '; ' + OP_REACH + '.')),
  ('In welke taal?', p(
    'Artikel 31, lid 5 van REACH: het VIB wordt verstrekt "in een officiële taal van de lidstaat (lidstaten) waar de stof of het mengsel in de handel wordt gebracht, tenzij door de betrokken lidstaat (lidstaten) anders wordt bepaald." Een VIB dat alleen in het Engels of Duits is, voldoet voor een product dat in Nederland op de markt komt dus niet. Vraag de leverancier om de Nederlandse versie.',
    'Bijlage II vraagt daarnaast "eenvoudige, duidelijke en precieze taal", zonder jargon en afkortingen. Vermeldingen als "ongevaarlijk" of "geen gevolgen voor de gezondheid" mogen er niet in staan als ze niet kloppen met de indeling van het product (punt 0.2.4).',
    'Werken er mensen bij u die het Nederlands niet goed lezen? Het VIB zelf hoeft dan niet in hun taal, maar uw voorlichting moet wel aankomen. Zie het kopje over medewerkers.',
    'Bron: ' + REACH + '.')),
  ('De 16 rubrieken', p('Artikel 31, lid 6 en bijlage II schrijven 16 rubrieken voor, altijd in deze volgorde. Bij elke rubriek staat waar u hem voor gebruikt:'),
    ol(['<strong>Identificatie van de stof of het mengsel en van de onderneming.</strong> Productnaam, gebruik, leverancier en het telefoonnummer voor noodgevallen. Bij mengsels soms de UFI-code, die de antigifcentra gebruiken.',
      '<strong>Identificatie van de gevaren.</strong> Indeling, pictogrammen, signaalwoord, H-zinnen en P-zinnen. Neem dit over in uw register.',
      '<strong>Samenstelling en informatie over de bestanddelen.</strong> De gevaarlijke bestanddelen met hun percentages. Ook dit gaat in het register.',
      '<strong>Eerstehulpmaatregelen.</strong> Voor uw bhv\'ers en de eerstehulpspullen op de werkplek.',
      '<strong>Brandbestrijdingsmaatregelen.</strong> Welke blusmiddelen wel en niet.',
      '<strong>Maatregelen bij het accidenteel vrijkomen.</strong> Wat te doen bij lekkage of morsen.',
      '<strong>Hantering en opslag.</strong> Veilig werken en opslaan, ook welke stoffen niet bij elkaar mogen staan.',
      '<strong>Maatregelen ter beheersing van blootstelling/persoonlijke bescherming.</strong> Grenswaarden, ventilatie, handschoenen, bril en adembescherming.',
      '<strong>Fysische en chemische eigenschappen.</strong> Bijvoorbeeld het vlampunt.',
      '<strong>Stabiliteit en reactiviteit.</strong> Met welke stoffen het product gevaarlijk reageert.',
      '<strong>Toxicologische informatie.</strong> Vooral voor de arbodienst en de arbeidshygiënist.',
      '<strong>Ecologische informatie.</strong>',
      '<strong>Instructies voor verwijdering.</strong> Afval en lege verpakkingen.',
      '<strong>Informatie met betrekking tot het vervoer.</strong> Belangrijk als u het product in de bus meeneemt.',
      '<strong>Regelgeving.</strong> Onder meer of de stof op de autorisatielijst staat of onder een beperking valt.',
      '<strong>Overige informatie.</strong> Hier staan de wijzigingen bij een herziene versie.']),
    p('<strong>Datum en versie.</strong> Op de eerste bladzijde staat de datum waarop het VIB is samengesteld. Bij een herziene versie staat er "Herziening: (datum)" en een aanduiding van de versie die is vervangen (bijlage II, punt 0.2.5). Alle bladzijden zijn genummerd, en een VIB mag geen lege punten hebben (punt 0.3.2 en 0.4).',
      '<strong>Blootstellingsscenario\'s.</strong> Bij sommige stoffen hoort een blootstellingsscenario als bijlage bij het VIB (artikel 31, lid 7). Daarover meer in het stappenplan.',
      'De titels hierboven zijn de officiële Nederlandse titels uit bijlage II. Bron: ' + REACH + '.')),
  ('Hoe controleert u een VIB?', ul([
    '<strong>Is het er, en is het van dit product?</strong> Vergelijk de productnaam in rubriek 1 met het etiket.',
    '<strong>Is het actueel?</strong> Kijk naar de datum op de eerste bladzijde. Vraag bij twijfel de leverancier of er een nieuwere versie is.',
    '<strong>Is het in het Nederlands, en zijn alle 16 rubrieken ingevuld?</strong>',
    '<strong>Tellen de percentages in rubriek 3 op tot 100?</strong> Is dat niet zo, vraag de leverancier dan naar de rest (Arbeidsinspectie).',
    '<strong>Kloppen de grenswaarden in rubriek 8?</strong> Volgens de Arbeidsinspectie niet altijd. Controleer ze tegen de Nederlandse grenswaarden.',
    '<strong>De ' + VIBCHECK + '</strong> van de Nederlandse Arbeidsinspectie loopt met u de hoofdeisen langs. De Arbeidsinspectie noemt een volledige toets aan bijlage II ingewikkeld en ziet de VIB-check als een eerste indruk. Vindt u fouten, stuur de uitkomst dan naar de leverancier.']),
    p('Bronnen: ' + AI_INV + '; ' + AI_BOR + '; ' + REACH + '.')),
  ('Stappenplan: een stoffenbeoordeling vanuit een VIB', p('Het VIB is uw belangrijkste bron. Artikel 4.2, lid 5 van het Arbobesluit zegt dat u de informatie van de leverancier bij de beoordeling betrekt. Maar u beoordeelt uw eigen werk. Zo pakt u het aan:'),
    ol(['<strong>Verzamel alle producten en alle VIB\'s.</strong> Noteer welke VIB\'s ontbreken en vraag ze op.',
      '<strong>Controleer elk VIB</strong> zoals hierboven beschreven.',
      '<strong>Neem rubriek 2 en 3 over in het register</strong>, met per product een verwijzing naar het VIB (' + A42 + ', lid 9). Hoe dat register eruitziet, leest u in ' + REG + '.',
      '<strong>Bepaal welke producten voorgaan.</strong> Eerst de kankerverwekkende, mutagene en reprotoxische stoffen (H340, H350, H360), dan stoffen die allergie kunnen veroorzaken (zoals H317 en H334), veel gebruikte producten en producten die in kleine hoeveelheden al sterk werken (Arbeidsinspectie).',
      '<strong>Bepaal de blootstelling bij uw eigen taken:</strong> hoe sterk, hoe lang, hoe vaak, en via lucht, huid of ogen. Gebruik een rekenmodel of metingen. Een deskundige interpreteert de uitkomst.',
      '<strong>Vergelijk met de grenswaarde.</strong> Gebruik de Nederlandse wettelijke grenswaarde. Een blootstellingsscenario gebruikt soms een andere waarde, zoals een DNEL. Is er geen wettelijke grenswaarde, dan stelt u er zelf een vast (Arbobesluit artikel 4.3, lid 2).',
      '<strong>Mengsels.</strong> Beoordeel elk bestanddeel. Hebben bestanddelen hetzelfde effect, tel dan per stof de blootstelling gedeeld door de grenswaarde op. De som moet onder 1 blijven.',
      '<strong>Bepaal de maatregelen in de wettelijke volgorde:</strong> vervangen, bij de bron beperken, collectieve of organisatorische maatregelen, en pas als laatste persoonlijke bescherming (Arbobesluit artikel 4.4). Rubriek 7 en 8 helpen daarbij, maar staan in rubriek 8 alleen handschoenen en een bril, kijk dan zelf of hogere stappen mogelijk zijn.',
      '<strong>Leg alles vast</strong> in het register en de RI&E met plan van aanpak.',
      '<strong>Vertel het uw medewerkers</strong> en kijk het minstens één keer per jaar opnieuw na.']),
    p('<strong>Het blootstellingsscenario.</strong> Dat is geschreven voor een denkbeeldig bedrijf. Alleen als uw situatie op alle punten overeenkomt, mag u waarden eruit overnemen. Het scenario kan bijvoorbeeld voorbijgaan aan blootstelling aan meerdere stoffen op één dag (Arbeidsinspectie).',
      'Bronnen: ' + AI_INV + '; ' + AI_BEO + '; ' + AI_MAA + '; ' + H4 + '.')),
  ('Een uitgewerkt voorbeeld: installatiebedrijf met 9 monteurs', p(
    'Dit voorbeeld is verzonnen. Een installatiebedrijf voor cv, sanitair en afvoer heeft 9 monteurs. In de bussen liggen soldeer en flux, PUR-schuim uit een spuitbus, montagekit en een afvoerreiniger.'),
    ol(['<strong>Inventaris.</strong> De eigenaar noteert de vier producten en ook de soldeerdamp. Die heeft geen VIB, maar hoort wel in het register.',
      '<strong>VIB\'s.</strong> Drie zijn er. Het VIB van de montagekit ontbreekt, en het VIB van de afvoerreiniger is alleen in het Engels. De eigenaar vraagt bij beide leveranciers een Nederlands VIB op en noteert de datum.',
      '<strong>Controle.</strong> Het VIB van het PUR-schuim gaat door de VIB-check. Rubriek 3 noemt diisocyanaten. Bij 0,1 procent of meer moeten de gebruikers een opleiding hebben gehad, elke vijf jaar herhaald en vastgelegd (Arbeidsinspectie). De eigenaar controleert het percentage en plant de opleiding.',
      '<strong>Voorrang.</strong> Eerst het PUR-schuim (kan allergie aan de luchtwegen geven), dan de soldeerdamp, dan de bijtende afvoerreiniger, dan de kit.',
      '<strong>Beoordelen.</strong> De arbodienst beoordeelt de blootstelling met een rekenmodel, uitgaande van het echte werk: korte klussen binnen, vaak in kleine ruimtes.',
      '<strong>Maatregelen.</strong> Waar het kan een schuim zonder diisocyanaten, ventilatie bij solderen, en handschoenen als laatste stap. De afweging gaat in het plan van aanpak.',
      '<strong>Vastleggen en vertellen.</strong> Het register en de RI&E worden bijgewerkt, de monteurs krijgen uitleg, en in elke bus ligt een overzicht van de producten met de eerste hulp uit rubriek 4.'])),
  ('Wie is deskundig?', ul([
    '<strong>Het VIB lezen en controleren</strong> kunt u zelf. Daarvoor noemen de bronnen geen opleiding.',
    '<strong>De blootstellingsbeoordeling:</strong> volgens de Arbeidsinspectie een deskundige op het niveau van een arbeidshygiënist. Ondernemersplein noemt een gecertificeerde arbeidshygiënist.',
    '<strong>Stoffen die allergie veroorzaken:</strong> de Arbeidsinspectie raadt aan een arbeidshygiënist en een bedrijfsarts te betrekken en een periodiek gezondheidsonderzoek (PAGO) aan te bieden.']),
    p('Meer over wie de beoordeling mag doen in ' + REG + '. Bronnen: ' + AI_INV + '; ' + AI_BEO + '; ' + OP_GS + '.')),
  ('Medewerkers en bhv\'ers', ul([
    '<strong>Op de hoogte brengen.</strong> "De werkgever brengt de werknemers op de hoogte van de informatie over de veiligheid en gezondheid die door de leverancier van een gevaarlijke stof wordt verstrekt" (' + A410D + ', lid 2). Dat hoeft niet door het hele VIB voor te lezen: vertel wat de gevaren zijn, hoe ze veilig werken en wat ze doen als het misgaat.',
    '<strong>Voorlichting op maat.</strong> De voorlichting past bij de uitkomst van uw beoordeling en wordt bijgewerkt als er iets verandert (lid 3 en 4). Dus ook bij een nieuw product of een herzien VIB.',
    '<strong>Etiketten.</strong> Schenkt iemand een product over in een andere fles of spuitflacon, dan moet daar ook een etiket op met naam, pictogrammen en gevarenzinnen (' + A41D + ').',
    '<strong>Bhv\'ers</strong> moeten de stoffen, de risico\'s en de maatregelen kennen (Arbeidsinspectie). Rubriek 4, 5 en 6 van het VIB zijn voor hen het belangrijkst. Zie ' + BHVG + '.']),
    p('Bronnen: ' + H4 + '; ' + AI_BOR + '.')),
  ('Kleine bedrijven', ul([
    'Er is geen lichtere VIB-plicht voor kleine bedrijven. Ook de beoordeling geldt ongeacht de bedrijfsgrootte (Arbeidsinspectie).',
    'U mag wel prioriteren en vergelijkbare producten samen beoordelen.',
    'Gebruik de ' + VIBCHECK + ' en de ' + ZELF + ' van de Arbeidsinspectie als hulpmiddel.',
    'Een branche-RI&E of arbocatalogus kan veilige werkwijzen bevatten. Neem die alleen over als uw werkwijze er precies mee overeenkomt (Arbeidsinspectie, Beoordelen).']),
    p('Bronnen: ' + AI_INV + '; ' + AI_BEO + '.')),
  ('Wat de inspecteur wil zien', ul([
    'actuele VIB\'s van alle gevaarlijke producten, met datum;',
    'het register, met per product een verwijzing naar het VIB;',
    'de blootstellingsbeoordeling, met de methode en wie die deed;',
    'waarom u een blootstellingsscenario wel of niet heeft overgenomen;',
    'dat u heeft gekeken of een stof op de autorisatielijst of onder een beperking valt;',
    'dat uw medewerkers weten wat in het VIB staat.']),
    p('Dit komt uit wat de zelfinspectie van de Arbeidsinspectie als aantoonbaar noemt en uit de artikelen hierboven. Bronnen: ' + AI_INV + '; ' + AI_BEO + '; ' + AI_BOR + '.')),
  ('Boetes en toezicht', p(
    '<strong>De leverancier.</strong> Of het VIB klopt en op tijd komt, is een plicht van de leverancier. Het toezicht op REACH ligt volgens Ondernemersplein bij de Inspectie Leefomgeving en Transport (ILT).',
    '<strong>U als werkgever.</strong> Voor u gelden de boetes uit de tarieflijst van de ' + BEL + ':'),
    ul(['<strong>De informatie van de leverancier niet gebruiken bij de beoordeling</strong>, of helemaal geen beoordeling (Arbobesluit artikel 4.2, lid 1 tot en met 5): categorie 5, normbedrag 4.500 euro, directe boete.',
      '<strong>Medewerkers niet op de hoogte brengen van wat in het VIB staat</strong> (artikel 4.10d, lid 2): categorie 3, 1.500 euro, eerst een waarschuwing of eis tot naleving.',
      '<strong>Geen etiket op een verpakking op de werkplek</strong> (artikel 4.1d): categorie 2, 750 euro, eerst een waarschuwing.']),
    p('De normbedragen gelden voor bedrijven met 500 of meer werknemers. Met minder dan 5 werknemers betaalt u 10 procent, met 5 tot en met 9 werknemers 20 procent, met 10 tot en met 39 werknemers 30 procent. <strong>Voorbeeld:</strong> geen beoordeling bij een bedrijf met 9 werknemers is 20 procent van 4.500 = 900 euro. Meer over boetes bij gevaarlijke stoffen staat in ' + REG + '.',
      'Bronnen: ' + BEL + '; ' + OP_REACH + '.')),
  ('Bijhouden en bewaren', ul([
    '<strong>Houd de nieuwste versie bij.</strong> De leverancier moet een herzien VIB uit zichzelf sturen als hij u de twaalf maanden daarvoor leverde (REACH artikel 31, lid 9). Maak toch afspraken met uw leveranciers en controleer de datum bij elke nieuwe levering (Arbeidsinspectie).',
    '<strong>Bij een herzien VIB</strong> kijkt u of uw beoordeling nog klopt. Rubriek 16 vertelt wat er is veranderd.',
    '<strong>Bewaartermijn.</strong> Voor het VIB zelf noemt de wet geen bewaartermijn voor de gebruiker. Bewaar oude versies toch zolang uw mensen met het product hebben gewerkt: als iemand later ziek wordt, wilt u kunnen laten zien wat u toen wist. Voor kankerverwekkende stoffen geldt voor de lijst van blootgestelde werknemers een termijn van 40 jaar, zie ' + REG + '.',
    '<strong>De vorm.</strong> Een map met pdf\'s en een lijst is goed, een digitaal systeem ook. Zorg dat medewerkers en bhv\'ers erbij kunnen.']),
    p('Bronnen: ' + REACH + '; ' + AI_BOR + '.')),
  ('Veelgemaakte fouten', ol([
    'Een VIB van een oude versie, of zonder datum, gebruiken.',
    'Een Engelstalig VIB accepteren voor een product dat in Nederland is gekocht.',
    'Het blootstellingsscenario kopiëren als maatregelenpakket.',
    'Grenswaarden uit rubriek 8 overnemen zonder controle.',
    'Alleen de handschoenen en bril uit rubriek 8 regelen en hogere stappen vergeten.',
    'Een ontbrekend VIB laten zitten.',
    'Niet controleren of de percentages in rubriek 3 optellen tot 100.',
    'Het VIB wel lezen, maar niet in het register vastleggen.',
    'Vergeten dat lasrook, houtstof en soldeerdamp geen VIB hebben maar wel beoordeeld moeten worden.',
    'Medewerkers niet vertellen wat in het VIB staat.']),
    p('Gebaseerd op REACH, het Arbobesluit en wat de Arbeidsinspectie in de zelfinspectie benoemt.')),
  ('De checklist per product', p('Dit zijn dezelfde 31 vragen die Quickler per product stelt. Bij elke vraag is Ja het goede antwoord. Kies N.v.t. als een vraag niet voor dit product geldt.'),
    p('<strong>Het product</strong>'),
    ol(['Welk product beoordeelt u?', 'Wie is de leverancier?', 'Foto van het etiket'], 1),
    p('<strong>Het VIB zelf</strong>'),
    ol(['Is er een VIB voor dit product?', 'Is een ontbrekend VIB bij de leverancier opgevraagd?', 'Staat er een datum op het VIB?', 'Is dit de meest recente versie?', 'Is het VIB in het Nederlands?', 'Heeft het VIB alle 16 rubrieken?', 'Is het VIB gecontroleerd met de VIB-check van de Arbeidsinspectie?', 'Foto van de eerste pagina van het VIB'], 4),
    p('<strong>Van het VIB naar het register</strong>'),
    ol(['Zijn de gevaren uit rubriek 2 (pictogrammen en H-zinnen) in het register overgenomen?', 'Zijn de bestanddelen uit rubriek 3 met hun percentages in het register genoteerd?', 'Is bij percentages die samen minder dan 100 zijn, de rest bij de leverancier opgevraagd?', 'Staat in het register een verwijzing naar dit VIB?', 'Zijn de grenswaarden uit rubriek 8 gecontroleerd tegen de Nederlandse grenswaarden?', 'Is nagegaan of het product een CMR-stof bevat (H340, H350, H360)?', 'Is nagegaan of het product een stof bevat die allergie kan veroorzaken (H317, H334)?', 'Hebben de gebruikers de verplichte opleiding gehad, minder dan vijf jaar geleden, als het product 0,1 procent of meer diisocyanaten bevat?'], 12),
    p('<strong>Blootstelling en maatregelen</strong>'),
    ol(['Is de blootstelling bij uw eigen taken beoordeeld: hoe sterk, hoe lang, via lucht, huid of ogen?', 'Komt uw situatie op alle punten overeen met het blootstellingsscenario dat u gebruikt?', 'Welke methode is gebruikt om de blootstelling vast te stellen?', 'Is vervanging door een minder gevaarlijk product overwogen?', 'Zijn eerst maatregelen bij de bron genomen, voordat persoonlijke bescherming wordt ingezet?', 'Liggen de beschermingsmiddelen uit rubriek 8 klaar op de werkplek?', 'Zijn de eerstehulpmiddelen uit rubriek 4, zoals een oogspoeling, binnen bereik?'], 20),
    p('<strong>Medewerkers en bijhouden</strong>'),
    ol(['Zijn de medewerkers die dit product gebruiken op de hoogte van wat in het VIB staat?', "Weten de bhv'ers wat er in rubriek 4 tot en met 6 staat: eerste hulp, brand en lekkage?", 'Stuurt de leverancier nieuwe versies van het VIB vanzelf toe?', 'Is dit product het afgelopen jaar opnieuw bekeken?', 'Wat moet er voor dit product nog gebeuren, en wie doet het?'], 27),
    p('Bronnen: ' + REACH + '; ' + H4 + '; ' + AI_INV + '; ' + AI_BOR + '.')),
  ('Verwante regels', ul([
    '<strong>Het register.</strong> Het overzicht van alle gevaarlijke stoffen, CMR-stoffen, boetes en wat de inspecteur wil zien: ' + REG + '.',
    '<strong>De RI&E.</strong> De beoordeling hoort in de RI&E met plan van aanpak. Zie ' + RIEG + '.',
    '<strong>REACH en CLP.</strong> REACH (Verordening (EG) nr. 1907/2006) regelt het VIB. CLP (Verordening (EG) nr. 1272/2008) regelt de indeling en het etiket met pictogrammen, H-zinnen en P-zinnen.',
    '<strong>Arbobesluit hoofdstuk 4.</strong> Artikel 4.2 (beoordelen en het overzicht met verwijzing naar het VIB), 4.4 (volgorde van maatregelen), 4.1d (etiketten op de werkplek), 4.10d (voorlichting).',
    '<strong>Autorisatielijst.</strong> Stoffen op de autorisatielijst van ECHA mogen zonder autorisatie niet worden gebruikt (Arbeidsinspectie, Borging). Of dat speelt, ziet u in rubriek 15.',
    '<strong>BHV.</strong> Zie ' + BHVG + '.']),
    p('Bronnen: ' + REACH + '; ' + H4 + '; ' + AP_GS + '; ' + AI_BOR + '.')),
  ('De ronde doen met uw telefoon en Quickler', p(
    'Het lastige aan een stoffenbeoordeling is niet de wet, maar het uitschrijven van uw aantekeningen. Met Quickler loopt u per product de vragen langs, in het magazijn, de werkplaats of de bus, en antwoordt u via WhatsApp of Telegram, met spraakberichten, tekst of foto\'s van het etiket en het VIB. Quickler zet alles op zijn plek, in uw eigen format, en u krijgt het verslag als PDF of Word.',
    'Wat u niet zegt, verzint Quickler niet. Wie de ronde loopt, hoeft geen nieuwe app te installeren. Elke wijziging die u in het verslag maakt, staat ook in de downloads.',
    'Welke maatregel u neemt en hoe u een stof beoordeelt, blijft uw beslissing. Quickler legt de ronde vast en vervangt geen arbeidshygiënist.',
    PRICE)),
  ('Wat Quickler niet doet', p('Quickler bepaalt niet voor u wat een veilige blootstelling is en controleert niet of een VIB juridisch klopt. De beoordeling en de verantwoordelijkheid blijven bij uw bedrijf. Quickler bespaart u het opnieuw uitschrijven van wat u al gezegd en gefotografeerd heeft.')),
 ],
 faq=[
  ('Wat is een VIB?', 'Een veiligheidsinformatieblad: het document van de leverancier met de gevaren van een stof of mengsel en hoe u er veilig mee werkt. De regels staan in REACH artikel 31 en bijlage II.'),
  ('Is een VIB hetzelfde als een SDS of MSDS?', 'Ja. SDS (safety data sheet) en MSDS zijn Engelse namen voor hetzelfde document.'),
  ('Wie moet het VIB leveren?', 'De leverancier van de stof of het mengsel: de fabrikant, de importeur of de groothandel die het u verkoopt (REACH artikel 31, lid 1).'),
  ('Voor welke producten is een VIB verplicht?', 'Voor stoffen en mengsels die als gevaarlijk zijn ingedeeld, voor PBT- en zPzB-stoffen en voor stoffen op de kandidaatslijst. Voor sommige niet-ingedeelde mengsels op uw verzoek (REACH artikel 31, lid 1 en 3).'),
  ('Krijg ik een VIB bij een product uit de supermarkt of bouwmarkt?', 'Niet automatisch. Maar als zakelijke gebruiker mag u erom vragen, en dan moet de leverancier het geven (REACH artikel 31, lid 4).'),
  ('Moet het VIB in het Nederlands zijn?', 'Ja, voor een product dat in Nederland op de markt komt. Het VIB wordt verstrekt in een officiële taal van de lidstaat waar het product in de handel wordt gebracht (REACH artikel 31, lid 5).'),
  ('Mag de leverancier geld vragen voor een VIB?', 'Nee. Het VIB is gratis, op papier of elektronisch, uiterlijk bij de eerste levering (REACH artikel 31, lid 8).'),
  ('Wat als ik geen VIB krijg?', 'Vraag het schriftelijk op bij de leverancier en noteer de datum. U blijft verantwoordelijk voor de beoordeling, dus zoek tot die tijd informatie bij de fabrikant, uw arbodienst of uw brancheorganisatie (Arbeidsinspectie).'),
  ('Heeft lasrook of houtstof een VIB?', 'Nee. Stoffen die bij het werk ontstaan hebben geen VIB. Ze moeten wel in het register en in de beoordeling (Arbeidsinspectie).'),
  ('Hoe controleer ik of een VIB deugt?', 'Kijk naar de datum, de taal en de 16 rubrieken, en of de percentages in rubriek 3 optellen tot 100. De VIB-check van de Nederlandse Arbeidsinspectie geeft een eerste indruk.'),
  ('Hoe vaak moet ik het VIB vernieuwen?', 'De wet noemt geen vaste termijn. De leverancier stuurt een herzien VIB bij nieuwe informatie (REACH artikel 31, lid 9). Controleer de datum bij elke levering en kijk elk product minstens één keer per jaar na.'),
  ('Mag ik het blootstellingsscenario overnemen?', 'Alleen als uw situatie op alle punten overeenkomt met het scenario. Dat is zeldzaam (Arbeidsinspectie, Beoordelen).'),
  ('Klopt de grenswaarde in het VIB altijd?', 'Nee. Controleer ze tegen de Nederlandse wettelijke grenswaarden (Arbeidsinspectie).'),
  ('Wat is een DNEL?', 'Een waarde die de fabrikant of importeur onder REACH afleidt. Blootstellingsscenario\'s gebruiken die soms in plaats van de Nederlandse wettelijke grenswaarde. Toets uw beoordeling aan de Nederlandse grenswaarde (Arbeidsinspectie, Maatregelen).'),
  ('Is een VIB genoeg voor mijn RI&E?', 'Nee. Het VIB is informatie over het product. De RI&E vraagt een beoordeling van uw eigen werk (Arbobesluit artikel 4.2).'),
  ('Moet het VIB op de werkplek liggen?', 'De wet zegt niet dat het papier op de werkplek moet liggen. Wel moet u uw medewerkers op de hoogte brengen van wat erin staat (Arbobesluit artikel 4.10d, lid 2), en moeten bhv\'ers de stoffen kennen. Een map of een digitale lijst die iedereen kan openen, werkt in de praktijk het best.'),
  ('Wanneer is een diisocyanatenopleiding nodig?', 'Als een product 0,1 procent of meer diisocyanaten bevat, zoals veel PUR-schuim. De opleiding wordt elke vijf jaar herhaald en vastgelegd (Arbeidsinspectie).'),
  ('Is rubriek 8 genoeg om te weten welke bescherming nodig is?', 'Nee. Persoonlijke bescherming is de laatste stap. Kijk eerst of u kunt vervangen, bij de bron kunt afzuigen of het werk anders kunt organiseren (Arbobesluit artikel 4.4).'),
  ('Kan ik de ronde voor mijn stoffenbeoordeling met WhatsApp of Telegram doen?', 'Met Quickler beantwoordt u per product de 31 vragen via WhatsApp of Telegram, met spraakberichten, tekst en foto\'s, en krijgt u het verslag in uw eigen format als PDF of Word. Quickler vervangt uw beoordeling niet.'),
  ('Wat kost Quickler?', PRICE),
 ],
 more=None)

# The problem / How Quickler solves it panels (17 Dec 2026).
from country_guides_solve import solve_panels
GUIDE['problem'], GUIDE['solve'] = solve_panels('nl', **{'pt': 'Een veiligheidsinformatieblad dat u zelf moet lezen en vertalen naar uw werk', 'p': 'Voor elk gevaarlijk product vraagt u het veiligheidsinformatieblad op en leest u het voordat het product in gebruik gaat. De leverancier moet het gratis leveren, uiterlijk bij de eerste levering (REACH artikel 31, lid 8). Het blootstellingsscenario in het blad gaat over een denkbeeldig bedrijf, dus de beoordeling bij uw eigen werk blijft aan u.', 'st': 'Eén ronde per product met de gegevens uit het blad en uw eigen werk', 's1': 'Bouw een Check vanuit uw stoffenlijst. Vragen per product: heeft u het veiligheidsinformatieblad, taal, datum, gevaren uit rubriek 2, bestanddelen uit rubriek 3, grenswaarden uit rubriek 8, hoe en hoe lang uw mensen ermee werken.', 's2': 'Stuur de Check naar degene die het product gebruikt, nu of herhaald op de dagen die u kiest voor de jaarlijkse ronde.', 's3': 'Hij of zij fotografeert het etiket en het blad en vertelt in een spraakbericht hoe het product wordt gebruikt.', 's4': "Per product blijven foto's en antwoorden bewaard met wie ze stuurde en wanneer, en wijzigingen staan in de geschiedenis.", 's5': 'Deel de Link zonder login met uw adviseur of de Arbeidsinspectie, of download PDF, Word of een spreadsheet.', 'nots': 'Het leest het blad niet voor u, beoordeelt de blootstelling niet en spreekt niet namens de Arbeidsinspectie.'})
