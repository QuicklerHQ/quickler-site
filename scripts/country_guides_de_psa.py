# German law guide: Persönliche Schutzausrüstung (PSA) im Betrieb (5 Dec 2026). Reviewed note:
# areas/website/country-notes/de-psa-persoenliche-schutzausruestung-psa-bv.md, review log de-l5-review-psa.md.
# Sources as on gesetze-im-internet.de on 5 Dec 2026: PSA-BV (Geändert durch Art. 2 V v. 2.12.2024 I Nr. 384),
# ArbSchG (Zuletzt geändert durch Art. 7 G v. 22.12.2025 I Nr. 369), ArbMedVV (Zuletzt geändert durch Art. 1 V v. 11.5.2026 I Nr. 136),
# SGB VII (Zuletzt geändert durch Art. 3 G v. 12.5.2026 I Nr. 140); OWiG § 17 and BetrVG § 87 without Änderungsvermerk in the note;
# DGUV Vorschrift 1 (Muster, Ausgabe November 2013), DGUV Regel 112-194 (Ausgabe September 2024); EUR-Lex Originaltext Verordnung (EU) 2016/425.
from country_guides_de_common import base, PRICE, gl, gii, ol, ul, p, a, solve

P1 = gii('psa-bv/__1.html', 'PSA-BV § 1')
P2 = gii('psa-bv/__2.html', 'PSA-BV § 2')
P3 = gii('psa-bv/__3.html', 'PSA-BV § 3')
PV = gii('psa-bv/BJNR184110996.html', 'PSA-Benutzungsverordnung im Volltext')
A2 = gii('arbschg/__2.html', 'ArbSchG § 2')
A3 = gii('arbschg/__3.html', 'ArbSchG § 3')
A4 = gii('arbschg/__4.html', 'ArbSchG § 4')
A12 = gii('arbschg/__12.html', 'ArbSchG § 12')
A15 = gii('arbschg/__15.html', 'ArbSchG § 15')
A16 = gii('arbschg/__16.html', 'ArbSchG § 16')
A22 = gii('arbschg/__22.html', 'ArbSchG § 22')
A25 = gii('arbschg/__25.html', 'ArbSchG § 25')
A26 = gii('arbschg/__26.html', 'ArbSchG § 26')
AV = gii('arbschg/BJNR124610996.html', 'ArbSchG im Volltext')
S209 = gii('sgb_7/__209.html', 'SGB VII § 209')
O17 = gii('owig_1968/__17.html', 'OWiG § 17')
BV87 = gii('betrvg/__87.html', 'BetrVG § 87')
AMV = gii('arbmedvv/anhang.html', 'ArbMedVV Anhang')
DV1 = a('https://publikationen.dguv.de/regelwerk/dguv-vorschriften/2909/dguv-vorschrift-1', 'DGUV Vorschrift 1 „Grundsätze der Prävention“')
DR = a('https://publikationen.dguv.de/regelwerk/dguv-regeln/1012/benutzung-von-gehoerschutz', 'DGUV Regel 112-194 „Benutzung von Gehörschutz“')
EU = a('https://eur-lex.europa.eu/legal-content/DE/TXT/HTML/?uri=CELEX:32016R0425', 'Verordnung (EU) 2016/425')
GUW = gl('unterweisung-arbeitsschutz', 'Unterweisung der Beschäftigten im Arbeitsschutz')
GGB = gl('gefaehrdungsbeurteilung', 'Gefährdungsbeurteilung nach Arbeitsschutzgesetz')
GVO = gl('arbeitsmedizinische-vorsorge-arbmedvv', 'Arbeitsmedizinische Vorsorge nach ArbMedVV')
GLA = gl('laerm-und-vibrationen-laermvibrationsarbschv', 'Lärm und Vibrationen am Arbeitsplatz')
GGS = gl('gefaehrdungsbeurteilung-gefahrstoffe-sicherheitsdatenblatt', 'Gefährdungsbeurteilung für Gefahrstoffe')
GEH = gl('erste-hilfe-im-betrieb-ersthelfer', 'Erste Hilfe im Betrieb')
GLE = gl('leitern-und-tritte-pruefen', 'Leitern und Tritte prüfen')

GUIDE = base('psa-persoenliche-schutzausruestung-bereitstellen',
 title='PSA im Betrieb: Auswahl, Bereitstellung, Unterweisung | Quickler',
 desc='Persönliche Schutzausrüstung nach PSA-Benutzungsverordnung: vier Bedingungen an die Auswahl, Passform, Kosten, Unterweisung mindestens einmal jährlich, Kategorien I bis III, Bußgelder und was nicht bußgeldbewehrt ist. Mit Beispiel und Nachweisblatt.',
 h1='Persönliche Schutzausrüstung (PSA): Pflichten des Arbeitgebers und der Beschäftigten bei Auswahl, Bereitstellung, Unterweisung und Zustand.',
 lede='Persönliche Schutzausrüstung ist die letzte Stufe der Schutzmaßnahmen: Erst wird die Gefahr beseitigt oder technisch und organisatorisch verringert, dann kommt die PSA. Wer sie bereitstellt, darf nur Ausrüstung wählen, die vier Bedingungen der PSA-Benutzungsverordnung erfüllt. Sie muss den Beschäftigten passen, sie darf nichts kosten, sie muss unterwiesen werden, und die Unterweisung wird nach DGUV Vorschrift 1 mindestens einmal jährlich wiederholt und dokumentiert. Hier lesen Sie, was als PSA zählt, wie die Kategorien der EU-Verordnung aussehen, welche Pflichten die Beschäftigten haben und welche Bußgelder die Texte tatsächlich nennen. Das Nicht-Bereitstellen selbst ist übrigens nicht bußgeldbewehrt; der Weg führt über eine behördliche Anordnung. Was wir nicht lesen konnten, steht ausdrücklich dabei. Dies ist ein praktischer Leitfaden, keine Rechtsberatung.',
 take=['Beurteilen Sie zuerst die Gefährdung und prüfen Sie, ob sich die Gefahr an der Quelle beseitigen oder technisch und organisatorisch verringern lässt. PSA kommt danach.',
  'Wählen Sie nur PSA, die der Verordnung (EU) 2016/425 entspricht, vor der Gefährdung schützt, ohne selbst eine größere zu bringen, zu den Bedingungen am Arbeitsplatz passt und den ergonomischen und gesundheitlichen Erfordernissen der Beschäftigten entspricht. Hören Sie die Beschäftigten vor der Bereitstellung an.',
  'Stellen Sie die PSA kostenlos, passend und in ausreichender Anzahl bereit, und legen Sie je Modell Konformitätserklärung (oder die Internet-Adresse dazu) und Benutzungsinformation ab.',
  'Unterweisen Sie vor Aufnahme der Tätigkeit in der sicherheitsgerechten Benutzung, danach mindestens einmal jährlich, und dokumentieren Sie jede Unterweisung. Bei PSA gegen tödliche Gefahren oder bleibende Gesundheitsschäden mit Übungen.',
  'Sorgen Sie durch Wartung, Reparatur, Ersatz und ordnungsgemäße Lagerung dafür, dass die PSA gut funktioniert und hygienisch einwandfrei ist. Beschäftigte prüfen den Zustand regelmäßig und melden Mängel unverzüglich.',
  'Wir empfehlen ein Blatt je Person mit ausgegebener PSA, Modell, Größe, Ausgabedatum, Unterweisung, Zustandsprüfung und Ersatz. Vorgeschrieben ist davon nur die Dokumentation der Unterweisung (§ 4 Absatz 1 DGUV Vorschrift 1, Muster).'],
 panels=[
  ('Das Wichtigste in Kürze', ul([
    'PSA ist nachrangig: „individuelle Schutzmaßnahmen sind nachrangig zu anderen Maßnahmen“ (' + A4 + ' Nummer 5). Erst die Gefahrenquelle beseitigen oder technisch und organisatorisch verringern, dann PSA.',
    'Der Arbeitgeber darf nur PSA auswählen und bereitstellen, die (1) den Anforderungen der Verordnung (EU) 2016/425 entspricht, (2) Schutz gegenüber der zu verhütenden Gefährdung bietet, ohne selbst eine größere Gefährdung mit sich zu bringen, (3) für die am Arbeitsplatz gegebenen Bedingungen geeignet ist und (4) den ergonomischen Anforderungen und den gesundheitlichen Erfordernissen der Beschäftigten entspricht (' + P2 + ' Absatz 1).',
    'PSA muss den Beschäftigten „individuell passen“ und ist „grundsätzlich für den Gebrauch durch eine Person bestimmt“ (§ 2 Absatz 2 PSA-BV).',
    'Wartung, Reparatur, Ersatz und ordnungsgemäße Lagerung sind Sache des Arbeitgebers (§ 2 Absatz 4 PSA-BV).',
    'Die Unterweisung in der sicherheitsgerechten Benutzung gehört zur Unterweisung nach § 12 ArbSchG; soweit erforderlich, folgt eine Schulung. Für jede PSA sind Benutzungsinformationen in verständlicher Form und Sprache bereitzuhalten (' + P3 + ').',
    'Die Unterweisung „muss erforderlichenfalls wiederholt werden, mindestens aber einmal jährlich erfolgen; sie muss dokumentiert werden“ (§ 4 Absatz 1 DGUV Vorschrift 1, Muster). Die PSA gehört in diese jährliche, dokumentierte Unterweisung.',
    'Für PSA gegen tödliche Gefahren oder bleibende Gesundheitsschäden gilt: Unterweisung mit Übungen (§ 31 DGUV Vorschrift 1, Muster).',
    'Beschäftigte müssen die PSA bestimmungsgemäß benutzen, regelmäßig auf ordnungsgemäßen Zustand prüfen und Mängel unverzüglich melden (' + A15 + ' Absatz 2; § 30 Absatz 2 DGUV Vorschrift 1, Muster).',
    'Die PSA-Benutzungsverordnung enthält keine Bußgeldvorschrift. Die Unfallverhütungsvorschrift (Muster § 32) bewehrt nur zwei PSA-Pflichten: fehlende EG-Konformitätserklärungen (§ 29 Absatz 2 Satz 2) und § 30 (Benutzung, auch die Pflichten der Beschäftigten), bis zu 10.000 Euro (' + S209 + ' Absatz 3 SGB VII). Das Bereitstellen selbst (§ 29 Absatz 1) steht nicht in dieser Liste.']),
   p('Stand der Texte: 5. Dezember 2026. Dies ist eine Erklärung der amtlichen Texte, keine Rechtsberatung. Was nicht gelesen oder nicht bestätigt werden konnte, wird im Text nicht als Tatsache behauptet.')),

  ('Quellen: was gelesen wurde, was nicht', p('Am 5. Dezember 2026 live von gesetze-im-internet.de, publikationen.dguv.de und eur-lex.europa.eu gelesen:'),
   ul(['PSA-Benutzungsverordnung (PSA-BV), Stand: „Geändert durch Art. 2 V v. 2.12.2024 I Nr. 384“, §§ 1 bis 3, das ist der vollständige Text mit drei Paragraphen: ' + PV,
     'Arbeitsschutzgesetz (ArbSchG), Stand: „Zuletzt geändert durch Art. 7 G v. 22.12.2025 I Nr. 369“, §§ 2, 3, 4, 5, 12, 15, 16, 22, 25, 26: ' + AV,
     DV1 + ', Muster, Ausgabe November 2013, §§ 4, 29 bis 32 (PDF, Titelseite „November 2013“). Verbindlich ist die Fassung Ihres Unfallversicherungsträgers (Berufsgenossenschaft oder Unfallkasse).',
     EU + ', Artikel 8, 18, 19 und Anhang I (Risikokategorien) im Originaltext; spätere Änderungen wurden nicht geprüft.',
     'Verordnung zur arbeitsmedizinischen Vorsorge (ArbMedVV), Stand: „Zuletzt geändert durch Art. 1 V v. 11.5.2026 I Nr. 136“, Anhang Teil 4 (Atemschutz): ' + AMV,
     'SGB VII § 209, Stand: „Zuletzt geändert durch Art. 3 G v. 12.5.2026 I Nr. 140“: ' + S209 + ' (Bußgeldrahmen für Unfallverhütungsvorschriften).',
     O17 + ' Absatz 2 OWiG (Fahrlässigkeit: halbes Höchstmaß).',
     BV87 + ' Absatz 1 Nummer 7 (Mitbestimmung).',
     DR + ', Ausgabe September 2024: eine Empfehlung, kein Gesetz, hier als Beispiel für eine PSA-spezifische Regel gelesen.']),
   p('Nicht gelesen: die DGUV Regeln zu einzelnen PSA-Arten (Schutzkleidung, Handschuhe, Augenschutz, Kopfschutz, Fußschutz, Absturzschutz, Atemschutz). baua.de wurde nicht gelesen. Was dort oder in den nicht gelesenen Regeln steht, behauptet diese Seite nicht. Das gilt insbesondere für Prüffristen einzelner PSA-Arten, die Auswahlkriterien der Regeln und die Einteilung der Atemschutzgeräte in Gruppen.')),

  ('Wann PSA gilt: die Rangfolge der Schutzmaßnahmen', p('PSA ist kein Ersatz für Schutzmaßnahmen an der Quelle. ' + A4 + ' Nummer 5 ArbSchG sagt: „individuelle Schutzmaßnahmen sind nachrangig zu anderen Maßnahmen“. In der Praxis heißt das: Zuerst fragen Sie in der Gefährdungsbeurteilung, ob die Gefahr beseitigt oder technisch und organisatorisch verringert werden kann. Bleibt eine Gefährdung, die dadurch nicht ausreichend verringert ist, kommt PSA dazu.'),
   p('Die Auswahl hängt damit an der Gefährdungsbeurteilung. Der Satz in ' + P2 + ' Absatz 1 PSA-BV beginnt mit „Unbeschadet seiner Pflichten nach den §§ 3, 4 und 5 des Arbeitsschutzgesetzes“; die PSA-Auswahl steht also nicht neben der Gefährdungsbeurteilung, sondern folgt aus ihr. Wie die Beurteilung selbst abläuft, lesen Sie in unserem Leitfaden zur ' + GGB + '.'),
   p('Quellen: ' + A4 + '; ' + P2 + '; ' + A3 + ' und ' + gii('arbschg/__5.html', 'ArbSchG § 5') + ' (als Verweis aus § 2 PSA-BV genannt).')),

  ('Was als PSA zählt und was nicht (§ 1 PSA-BV)',
   p('Die Verordnung definiert: „Persönliche Schutzausrüstung im Sinne dieser Verordnung ist jede Ausrüstung, die dazu bestimmt ist, von den Beschäftigten benutzt oder getragen zu werden, um sich gegen eine Gefährdung für ihre Sicherheit und Gesundheit zu schützen, sowie jede mit demselben Ziel verwendete und mit der persönlichen Schutzausrüstung verbundene Zusatzausrüstung.“ (§ 1 Absatz 2)'),
   p('<strong>Nicht als PSA im Sinne der Verordnung gelten</strong> (§ 1 Absatz 3):'),
   ul(['„Arbeitskleidung und Uniformen, die nicht speziell der Sicherheit und dem Gesundheitsschutz der Beschäftigten dienen“. Normale Arbeitskleidung ist also keine PSA; Kleidung, die speziell dem Schutz dient, schon.',
     'Ausrüstungen für Not- und Rettungsdienste.',
     'PSA für Bundeswehr, Zivil- und Katastrophenschutz und Polizeien.',
     'PSA für den Straßenverkehr, soweit sie verkehrsrechtlichen Vorschriften unterliegt.',
     'Sportausrüstungen.',
     'Selbstverteidigungs- und Abschreckungsmittel.',
     'Tragbare Geräte zur Feststellung und Signalisierung von Gefahren und Gefahrstoffen.']),
   p('Die Verordnung gilt außerdem nicht in Betrieben, die dem Bundesberggesetz unterliegen (§ 1 Absatz 4).'),
   p('Quelle: ' + P1 + '.')),

  ('Auswählen: die vier Bedingungen',
   p('„Unbeschadet seiner Pflichten nach den §§ 3, 4 und 5 des Arbeitsschutzgesetzes darf der Arbeitgeber nur persönliche Schutzausrüstungen auswählen und den Beschäftigten bereitstellen“, die vier Bedingungen erfüllen (§ 2 Absatz 1 PSA-BV):'),
   ol(['Sie entspricht den Anforderungen der Verordnung (EU) 2016/425 des Europäischen Parlaments und des Rates vom 9. März 2016.',
     'Sie bietet „Schutz gegenüber der zu verhütenden Gefährdung“, „ohne selbst eine größere Gefährdung mit sich zu bringen“.',
     'Sie ist „für die am Arbeitsplatz gegebenen Bedingungen geeignet“.',
     'Sie entspricht „den ergonomischen Anforderungen und den gesundheitlichen Erfordernissen der Beschäftigten“.']),
   p('<strong>Mehrere PSA gleichzeitig.</strong> Werden mehrere PSA gleichzeitig benutzt, stimmt der Arbeitgeber sie so aufeinander ab, „daß die Schutzwirkung der einzelnen Ausrüstungen nicht beeinträchtigt wird“ (§ 2 Absatz 3). Ein Beispiel von uns, nicht aus dem Text: Schutzbrille und Gehörschutzbügel, Helm und Schweißerschutz.'),
   p('<strong>Kosten.</strong> „Kosten für Maßnahmen nach diesem Gesetz darf der Arbeitgeber nicht den Beschäftigten auferlegen.“ (' + A3 + ' Absatz 3 ArbSchG) Der Arbeitgeber muss geeignete PSA außerdem „bereitstellen“ (§ 2 PSA-BV). Schuhe, Handschuhe oder Brillen, die Beschäftigte selbst bezahlen müssen, passen dazu nicht.'),
   p('Quellen: ' + P2 + '; ' + A3 + '.')),

  ('Anhören, Passform, Wechsel der Benutzer, Konformitätserklärung',
   p('<strong>Anhören.</strong> Die DGUV Vorschrift 1 (Muster) sagt: „Der Unternehmer hat gemäß § 2 der PSA-Benutzungsverordnung den Versicherten geeignete persönliche Schutzausrüstungen bereitzustellen; vor der Bereitstellung hat er die Versicherten anzuhören.“ (§ 29 Absatz 1) Prüfen Sie, ob Ihre Berufsgenossenschaft dieselbe Fassung verwendet.'),
   p('<strong>Passform und Anzahl.</strong> „Persönliche Schutzausrüstungen müssen den Beschäftigten individuell passen.“ (§ 2 Absatz 2 PSA-BV) Die DGUV Vorschrift 1 (Muster) verlangt PSA „in ausreichender Anzahl zur persönlichen Verwendung für die Tätigkeit am Arbeitsplatz“ (§ 29 Absatz 2).'),
   p('<strong>Mehrere Benutzer.</strong> PSA ist „grundsätzlich für den Gebrauch durch eine Person bestimmt“. Wird sie von verschiedenen Beschäftigten benutzt, „hat der Arbeitgeber dafür zu sorgen, daß Gesundheitsgefahren oder hygienische Probleme nicht auftreten“ (§ 2 Absatz 2).'),
   p('<strong>Konformitätserklärung.</strong> Nach dem Muster der DGUV Vorschrift 1 gilt: „Für die bereitgestellten persönlichen Schutzausrüstungen müssen EG-Konformitätserklärungen vorliegen.“ Das gilt nicht für Hautschutzmittel (§ 29 Absatz 2). Die Musterfassung sagt noch „EG-Konformitätserklärungen“; die Verordnung (EU) 2016/425 spricht von der „EU-Konformitätserklärung“ (Artikel 15). Der Hersteller „fügt die EU-Konformitätserklärung entweder der PSA bei oder gibt in der Anleitung und den Hinweisen nach Anhang II Nummer 1.4 die Internet-Adresse an, unter der auf die EU-Konformitätserklärung zugegriffen werden kann“ (Artikel 8 Absatz 8). Ob die Internet-Adresse in der Anleitung für das „Vorliegen“ nach § 29 Absatz 2 genügt, sagt der Text nicht. Wir empfehlen, die Erklärung herunterzuladen und abzulegen. Lesen Sie die Fassung Ihrer Berufsgenossenschaft nach.'),
   p('Quellen: ' + P2 + '; ' + DV1 + ' §§ 29, 32; ' + EU + ' Artikel 8.')),

  ('Die Kategorien I, II und III der EU-Verordnung',
   p('Anhang I der ' + EU + ' ordnet PSA nach dem Risiko in drei Kategorien. Die Kategorie bestimmt, welches Verfahren der Hersteller durchlaufen muss, nicht, welche Pflichten Sie als Arbeitgeber haben.'),
   ul(['<strong>Kategorie I</strong> „umfasst ausschließlich die folgenden geringfügigen Risiken“: oberflächliche mechanische Verletzungen; Kontakt mit schwach aggressiven Reinigungsmitteln oder längerer Kontakt mit Wasser; Kontakt mit heißen Oberflächen, deren Temperatur 50 °C nicht übersteigt; Schädigung der Augen durch Sonneneinstrahlung (außer bei Beobachtung der Sonne); Witterung, die nicht von extremer Art ist.',
     '<strong>Kategorie II</strong> umfasst „Risiken, die nicht unter Kategorie I oder Kategorie III aufgeführt sind“.',
     '<strong>Kategorie III</strong> umfasst „ausschließlich die Risiken, die zu sehr schwerwiegenden Folgen wie Tod oder irreversiblen Gesundheitsschäden“ führen können. Die Liste ist abschließend: gesundheitsgefährdende Stoffe und Gemische, Sauerstoffmangel, schädliche biologische Agenzien, ionisierende Strahlung, extreme Hitze (wie 100 °C Lufttemperatur oder mehr) und extreme Kälte (wie minus 50 °C oder weniger), Stürze aus der Höhe, Stromschlag und Arbeit an unter Spannung stehenden Teilen, Ertrinken, Schnittverletzungen durch handgeführte Kettensägen, Hochdruckstrahl, Verletzungen durch Projektile oder Messerstiche, „schädlicher Lärm“.']),
   p('<strong>Das Verfahren des Herstellers</strong> (Artikel 19): Kategorie I „interne Fertigungskontrolle (Modul A)“, Kategorie II „EU-Baumusterprüfung (Modul B)“ mit Modul C, Kategorie III EU-Baumusterprüfung und zusätzlich Modul C2 oder D.'),
   p('<strong>Was daraus für Sie folgt.</strong> Pflichten des Arbeitgebers knüpft weder die PSA-BV noch die DGUV Vorschrift 1 an die Kategorie. § 31 DGUV Vorschrift 1 (Übungen) gilt für PSA „gegen tödliche Gefahren oder bleibende Gesundheitsschäden“. Das ähnelt der Kategorie III, verweist aber nicht darauf. Diese Gleichsetzung ist unsere Lesart, kein Wortlaut. Wenn Sie die Kategorie einer PSA nicht kennen, fragen Sie den Hersteller.'),
   p('Quelle: ' + EU + ' Anhang I, Artikel 19.')),

  ('Unterweisung und Benutzungsinformation',
   p('<strong>Unterweisung (§ 3 Absatz 1 PSA-BV).</strong> „Bei der Unterweisung nach § 12 des Arbeitsschutzgesetzes hat der Arbeitgeber die Beschäftigten darin zu unterweisen, wie die persönlichen Schutzausrüstungen sicherheitsgerecht benutzt werden. Soweit erforderlich, führt er eine Schulung in der Benutzung durch.“'),
   p('<strong>Benutzungsinformation (§ 3 Absatz 2).</strong> „Für jede bereitgestellte persönliche Schutzausrüstung hat der Arbeitgeber erforderliche Informationen für die Benutzung in für die Beschäftigten verständlicher Form und Sprache bereitzuhalten.“ Praktisch: Die Anleitung des Herstellers in einer Sprache, die die Beschäftigten verstehen, an einem zugänglichen Ort.'),
   p('<strong>Übungen (§ 31 DGUV Vorschrift 1, Muster).</strong> „Für persönliche Schutzausrüstungen, die gegen tödliche Gefahren oder bleibende Gesundheitsschäden schützen sollen, hat der Unternehmer die nach § 3 Absatz 2 der PSA-Benutzungsverordnung bereitzuhaltende Benutzungsinformation den Versicherten im Rahmen von Unterweisungen mit Übungen zu vermitteln.“'),
   p('<strong>Zeitpunkt (' + A12 + ' Absatz 1 ArbSchG).</strong> Die Unterweisung erfolgt bei der Einstellung, bei Veränderungen im Aufgabenbereich, bei Einführung neuer Arbeitsmittel oder neuer Technologie „vor Aufnahme der Tätigkeit“. Sie muss „an die Gefährdungsentwicklung angepaßt sein und erforderlichenfalls regelmäßig wiederholt werden“, und sie findet „während ihrer Arbeitszeit“ statt.'),
   p('<strong>Wiederholung mindestens jährlich.</strong> Die DGUV Vorschrift 1 (Muster) macht daraus eine feste Frist: Die Unterweisung „muss erforderlichenfalls wiederholt werden, mindestens aber einmal jährlich erfolgen; sie muss dokumentiert werden“ (§ 4 Absatz 1). Da § 3 Absatz 1 PSA-BV die PSA-Unterweisung zum Teil der Unterweisung nach § 12 ArbSchG macht, gehört die PSA in diese jährliche, dokumentierte Unterweisung. § 4 steht im Muster nicht im Bußgeldkatalog des § 32 (siehe unten). Ob „jährlich“ ein Kalenderjahr oder zwölf Monate meint, sagt der Text nicht. Wer spätestens zwölf Monate nach dem letzten Termin wieder unterweist, erfüllt beide Lesarten. Mehr zur Unterweisung allgemein: ' + GUW + '.'),
   p('<strong>Empfehlung, kein Gesetz:</strong> Die ' + DR + ' schreibt für Gehörschutz: „Mindestens einmal pro Jahr wird eine Unterweisung mit praktischen Übungen zum Einsetzen/Verwenden von Gehörschutz durchgeführt.“ DGUV Regeln „erläutern, mit welchen konkreten Präventionsmaßnahmen Pflichten ... erfüllt werden können“. Sie sind kein Gesetz, zeigen aber, wie die Praxis aussehen kann. Mehr zum Gehörschutz: ' + GLA + '.'),
   p('Quellen: ' + P3 + '; ' + A12 + '; ' + DV1 + ' §§ 4, 31; ' + DR + '.')),

  ('Zustand, Wartung, Lagerung, Ersatz',
   p('„Durch Wartungs-, Reparatur- und Ersatzmaßnahmen sowie durch ordnungsgemäße Lagerung trägt der Arbeitgeber dafür Sorge, daß die persönlichen Schutzausrüstungen während der gesamten Benutzungsdauer gut funktionieren und sich in einem hygienisch einwandfreien Zustand befinden.“ (§ 2 Absatz 4 PSA-BV)'),
   p('Nach § 30 DGUV Vorschrift 1 (Muster) sorgt der Unternehmer dafür, dass PSA „entsprechend bestehender Tragezeitbegrenzungen und Gebrauchsdauern bestimmungsgemäß benutzt werden“ (Absatz 1). „Die Versicherten haben die persönlichen Schutzausrüstungen bestimmungsgemäß zu benutzen, regelmäßig auf ihren ordnungsgemäßen Zustand zu prüfen und festgestellte Mängel dem Unternehmer unverzüglich zu melden.“ (Absatz 2)'),
   p('<strong>Nicht bestätigt: Prüffristen einzelner PSA.</strong> Prüffristen für einzelne PSA, zum Beispiel gegen Absturz, stehen weder in der PSA-BV noch in der DGUV Vorschrift 1. Die DGUV Regeln der jeweiligen PSA-Art haben wir nicht gelesen; deshalb nennen wir keine Fristen. Schauen Sie dort nach und folgen Sie den Angaben des Herstellers.'),
   p('Quellen: ' + P2 + '; ' + DV1 + ' § 30.')),

  ('Pflichten der Beschäftigten',
   p('„Im Rahmen des Absatzes 1 haben die Beschäftigten insbesondere Maschinen, Geräte, Werkzeuge, Arbeitsstoffe, Transportmittel und sonstige Arbeitsmittel sowie Schutzvorrichtungen und die ihnen zur Verfügung gestellte persönliche Schutzausrüstung bestimmungsgemäß zu verwenden.“ (' + A15 + ' Absatz 2 ArbSchG)'),
   p('Jeder „an den Schutzsystemen festgestellten Defekt“ ist „dem Arbeitgeber oder dem zuständigen Vorgesetzten“ „unverzüglich zu melden“ (' + A16 + ' Absatz 1). Für PSA sagt § 30 Absatz 2 DGUV Vorschrift 1 (Muster) dasselbe ausdrücklich: regelmäßig prüfen, Mängel unverzüglich melden.'),
   p('<strong>Was „bestimmungsgemäß“ heißt,</strong> definieren die Texte nicht. § 30 Absatz 1 DGUV Vorschrift 1 nennt „Tragezeitbegrenzungen und Gebrauchsdauern“. Eine naheliegende Richtschnur ist die Benutzungsinformation nach § 3 Absatz 2 PSA-BV; das ist unsere Lesart, kein Wortlaut.'),
   p('Beschäftigte im Sinne des Gesetzes sind auch „die zu ihrer Berufsbildung Beschäftigten“ (' + A2 + ' Absatz 2 Nummer 2). Die PSA-Pflichten gelten also auch für Auszubildende.')),

  ('Vorsorge bei Atemschutz (ArbMedVV Anhang Teil 4)',
   p('Der Anhang der ArbMedVV nennt Pflichtvorsorge bei „Tätigkeiten, die das Tragen von Atemschutzgeräten der Gruppen 2 und 3 erfordern“ und Angebotsvorsorge bei „Tätigkeiten, die das Tragen von Atemschutzgeräten der Gruppe 1 erfordern“ (Teil 4 Absatz 1 Nummer 1 und Absatz 2 Nummer 2). Welche Geräte in welche Gruppe gehören, steht nicht im Anhang. Die Quelle der Einteilung haben wir nicht gelesen und behaupten dazu nichts. Mehr zur Vorsorge: ' + GVO + '.'),
   p('Quelle: ' + AMV + '.')),

  ('Wer ist wofür zuständig: Überblick', p('Die Pflichten verteilen sich auf zwei Seiten. Die folgende Übersicht fasst die oben zitierten Stellen zusammen.'),
   p('<strong>Der Arbeitgeber</strong> (in der DGUV Vorschrift 1 „der Unternehmer“):'),
   ul(['beurteilt die Gefährdung und prüft die Rangfolge der Maßnahmen (§ 5 und § 4 Nummer 5 ArbSchG, auf die § 2 Absatz 1 PSA-BV verweist);',
     'wählt nur PSA aus, die die vier Bedingungen erfüllt, und stellt sie bereit (§ 2 Absatz 1 PSA-BV);',
     'hört die Beschäftigten vor der Bereitstellung an (§ 29 Absatz 1 DGUV Vorschrift 1, Muster);',
     'stellt PSA in ausreichender Anzahl zur persönlichen Verwendung bereit und sorgt dafür, dass Konformitätserklärungen vorliegen (§ 29 Absatz 2 DGUV Vorschrift 1, Muster);',
     'stimmt mehrere gleichzeitig benutzte PSA aufeinander ab (§ 2 Absatz 3 PSA-BV);',
     'darf die Kosten nicht den Beschäftigten auferlegen (§ 3 Absatz 3 ArbSchG);',
     'unterweist, schult soweit erforderlich und hält Benutzungsinformationen bereit (§ 3 PSA-BV);',
     'wiederholt die Unterweisung mindestens einmal jährlich und dokumentiert sie (§ 4 Absatz 1 DGUV Vorschrift 1, Muster);',
     'sorgt durch Wartung, Reparatur, Ersatz und Lagerung für gute Funktion und hygienisch einwandfreien Zustand (§ 2 Absatz 4 PSA-BV) und dafür, dass die PSA entsprechend Tragezeitbegrenzungen und Gebrauchsdauern benutzt wird (§ 30 Absatz 1 DGUV Vorschrift 1, Muster).']),
   p('<strong>Die Beschäftigten:</strong>'),
   ul(['verwenden die zur Verfügung gestellte PSA bestimmungsgemäß (§ 15 Absatz 2 ArbSchG);',
     'prüfen sie regelmäßig auf ordnungsgemäßen Zustand (§ 30 Absatz 2 DGUV Vorschrift 1, Muster);',
     'melden festgestellte Mängel und Defekte unverzüglich (§ 16 Absatz 1 ArbSchG; § 30 Absatz 2 DGUV Vorschrift 1, Muster).']),
   p('Welche dieser Pflichten bußgeldbewehrt ist, steht im Abschnitt Bußgelder und Strafen: im Muster nur die Konformitätserklärungen und § 30.')),

  ('Schritt für Schritt', ol([
    'Gefährdungen beurteilen und festhalten, ob sie sich an der Quelle beseitigen oder technisch und organisatorisch verringern lassen.',
    'Für die verbleibenden Gefährdungen die PSA-Art bestimmen und die vier Bedingungen aus § 2 Absatz 1 PSA-BV je Modell abhaken.',
    'Die betroffenen Beschäftigten vor der Bereitstellung anhören und Größen und Passform klären.',
    'Je Modell die Konformitätserklärung oder die Internet-Adresse aus der Anleitung und die Benutzungsinformation ablegen.',
    'PSA kostenlos und in ausreichender Anzahl ausgeben; die Ausgabe festzuhalten empfehlen wir, vorgeschrieben ist es nicht.',
    'Vor Aufnahme der Tätigkeit unterweisen, bei PSA gegen tödliche Gefahren oder bleibende Gesundheitsschäden mit Übungen, und die Unterweisung dokumentieren.',
    'Die Unterweisung spätestens zwölf Monate nach dem letzten Termin wiederholen und wieder dokumentieren.',
    'Wartung, Reparatur, Ersatz und Lagerung organisieren; Beschäftigte prüfen den Zustand regelmäßig und melden Mängel.',
    'Prüfen, ob Atemschutz im Einsatz ist, und dann die Vorsorge nach ArbMedVV klären.',
    'Die Fassung der DGUV Vorschrift 1 Ihrer Berufsgenossenschaft und die DGUV Regeln der eingesetzten PSA-Arten nachlesen.'])),

  ('Beispiel, von uns erstellt, kein amtliches Muster',
   p('Der Betrieb ist erfunden: „Metallbau Muster“, 14 Beschäftigte, davon 9 in der Werkstatt, 5 in Montage und Büro. Die folgende Liste zeigt, wie sie bei der Gefährdungsbeurteilung entstehen kann. Keine Zahl stammt aus einem Gesetz. Die Kategorien sind nach Anhang I der Verordnung (EU) 2016/425 zugeordnet; die Zuordnung für diesen Betrieb ist unsere Annahme.'),
   ul(['<strong>Schweißen.</strong> Gefährdung: Funken, Strahlung, Rauch. PSA: Schweißerschirm, Handschuhe, Schutzanzug. Kategorie (Annahme): II. Wird Atemschutz gegen Schweißrauch nötig („gesundheitsgefährdende Stoffe“), dann III, und die Vorsorge nach ArbMedVV Anhang Teil 4 hängt von der Gerätegruppe ab.',
     '<strong>Trennschleifen.</strong> Gefährdung: Funken, Splitter, Lärm. PSA: Gesichtsschutz, Handschuhe, Gehörschutz. Kategorie (Annahme): Gehörschutz III („schädlicher Lärm“, Anhang I Buchstabe m).',
     '<strong>Montage in Höhe.</strong> Gefährdung: Absturz. PSA: Auffanggurt mit Verbindungsmittel. Kategorie (Annahme): III („Stürze aus der Höhe“). Unterweisung mit Übungen nach § 31 DGUV Vorschrift 1; das ist unsere Zuordnung, weil es PSA gegen eine tödliche Gefahr ist.',
     '<strong>Lager.</strong> Gefährdung: Quetschung. PSA: Sicherheitsschuhe. Kategorie (Annahme): II. Auf Passform und Größen achten.',
     '<strong>Reinigung mit Lösemittel.</strong> Gefährdung: Hautkontakt. PSA: Chemikalienschutzhandschuhe. Kategorie (Annahme): III, wenn gesundheitsgefährdende Stoffe zu sehr schwerwiegenden Folgen führen können. Das Sicherheitsdatenblatt beachten (' + GGS + ').']),
   p('<strong>Ablauf im Betrieb (angenommen).</strong>'),
   ol(['Beschäftigte vor der Auswahl anhören.',
     'Je Modell Konformitätserklärung (oder die Internet-Adresse aus der Anleitung) und Benutzungsinformation ablegen.',
     'Ausgabe quittieren lassen (das ist Praxis, keine gesetzliche Vorgabe).',
     'Unterweisung dokumentieren, zum Beispiel am 10. März 2026. Wiederholung spätestens am 10. März 2027, weil die Unterweisung nach § 4 Absatz 1 DGUV Vorschrift 1 (Muster) „mindestens aber einmal jährlich“ erfolgen und dokumentiert werden muss. Für den Auffanggurt mit Übungen nach § 31.']),
   p('<strong>Das Blatt für jede Person:</strong> Name, ausgegebene PSA mit Modell und Größe, Ausgabedatum, Unterweisung am, Zustand geprüft am, Ersatz am. Das Datum im Beispiel ist erfunden; die Frist stammt aus § 4 Absatz 1 DGUV Vorschrift 1.')),

  ('Bußgelder und Strafen, nur wie die Texte sie nennen',
   p('Eine versäumte PSA-Pflicht ist nicht automatisch bußgeldbewehrt. Entscheidend ist, welcher Text eine Geldbuße androht. Die folgenden Punkte folgen dem Wortlaut der Vorschriften.'),
   ul(['<strong>PSA-Benutzungsverordnung:</strong> Sie enthält keinen Bußgeldtatbestand. Der Text hat nur die drei Paragraphen 1 bis 3, und wir haben ihn vollständig gelesen.',
     '<strong>ArbSchG § 25 Absatz 1 Nummer 1:</strong> Zuwiderhandlungen gegen Rechtsverordnungen sind nur bußgeldbewehrt, „soweit sie für einen bestimmten Tatbestand auf diese Bußgeldvorschrift verweist“. Die PSA-BV verweist nicht.',
     '<strong>Vollziehbare Anordnung der Behörde (ArbSchG § 22 Absatz 3):</strong> Die Behörde kann anordnen, „welche Maßnahmen der Arbeitgeber und die verantwortlichen Personen oder die Beschäftigten zur Erfüllung der Pflichten zu treffen haben, die sich aus diesem Gesetz und den auf Grund dieses Gesetzes erlassenen Rechtsverordnungen ergeben“ (Satz 1 Nummer 1), oder Maßnahmen „zur Abwendung einer besonderen Gefahr für Leben und Gesundheit der Beschäftigten“ (Nummer 2). Wer als Arbeitgeber oder verantwortliche Person einer vollziehbaren Anordnung nach § 22 Absatz 3 zuwiderhandelt, begeht eine Ordnungswidrigkeit (§ 25 Absatz 1 Nummer 2 Buchstabe a): „bis zu dreißigtausend Euro“ (§ 25 Absatz 2). Beschäftigte, die einer Anordnung nach § 22 Absatz 3 Satz 1 Nummer 1 zuwiderhandeln (Buchstabe b), riskieren „bis zu fünftausend Euro“.',
     '<strong>DGUV Vorschrift 1 (Muster) § 32:</strong> „Ordnungswidrig im Sinne des § 209 Absatz 1 Nummer 1 Sozialgesetzbuch Siebtes Buch (SGB VII) handelt, wer vorsätzlich oder fahrlässig den Bestimmungen der ... § 29 Abs. 2 Satz 2 oder § 30 zuwiderhandelt.“ Der Rahmen steht in ' + S209 + ' Absatz 3: „in den Fällen des Absatzes 1 Nummer 1 bis 3a mit einer Geldbuße bis zu zehntausend Euro“. § 29 Absatz 2 Satz 2 betrifft die EG-Konformitätserklärungen, § 30 die bestimmungsgemäße Benutzung: Absatz 1 die Pflicht des Unternehmers, dafür zu sorgen, Absatz 2 die Pflicht der Versicherten selbst (benutzen, prüfen, Mängel melden). Der Katalog nennt „§ 30“ ohne Absatz. Also können auch Beschäftigte ordnungswidrig handeln.',
     '<strong>Nicht in der Liste des Musters:</strong> § 4 (Unterweisung), § 29 Absatz 1 (Bereitstellung und Anhören), § 29 Absatz 2 Satz 1 (ausreichende Anzahl) und § 31. Ob Ihre Fassung der Berufsgenossenschaft eine andere Liste hat, lesen Sie dort nach.']),
   p('<strong>Fahrlässigkeit, die Hälfte.</strong> § 209 Absatz 3 SGB VII und § 25 Absatz 2 ArbSchG unterscheiden im Höchstmaß nicht zwischen Vorsatz und Fahrlässigkeit. Nach ' + O17 + ' Absatz 2 OWiG „kann fahrlässiges Handeln im Höchstmaß nur mit der Hälfte des angedrohten Höchstbetrages der Geldbuße geahndet werden“. Das ergibt:'),
   ul(['10.000 Euro (SGB VII § 209 Absatz 3), bei Fahrlässigkeit höchstens 5.000 Euro.',
     '30.000 Euro (ArbSchG § 25 Absatz 2, Arbeitgeber und verantwortliche Person, Anordnung nach § 22 Absatz 3), bei Fahrlässigkeit höchstens 15.000 Euro.',
     '5.000 Euro (ArbSchG § 25 Absatz 2, Beschäftigte, Anordnung nach § 22 Absatz 3 Satz 1 Nummer 1), bei Fahrlässigkeit höchstens 2.500 Euro.']),
   p('Das sind gesetzliche Höchstbeträge, keine üblichen Bußgelder. Welche Bußgelder tatsächlich verhängt werden, haben wir nicht geprüft.'),
   p('<strong>Strafe (' + A26 + ' ArbSchG).</strong> „Mit Freiheitsstrafe bis zu einem Jahr oder mit Geldstrafe wird bestraft, wer“ eine Handlung nach § 25 Absatz 1 Nummer 2 Buchstabe a „beharrlich wiederholt“ (Nummer 1) oder „durch eine in § 25 Abs. 1 Nr. 1 oder Nr. 2 Buchstabe a bezeichnete vorsätzliche Handlung Leben oder Gesundheit eines Beschäftigten gefährdet“ (Nummer 2). Ein Verstoß gegen die PSA-BV allein ist keine Handlung nach § 25 Absatz 1 Nummer 1, weil die PSA-BV nicht auf die Bußgeldvorschrift verweist. Dann greift § 26 nur über eine missachtete vollziehbare Anordnung (Nummer 2 Buchstabe a). Das folgt unmittelbar aus dem Wortlaut der §§ 25 und 26 und dem vollständigen Text der PSA-BV.'),
   p('<strong>Nicht bestätigt:</strong> Ob andere Strafvorschriften, etwa des Strafgesetzbuchs, bei einem Unfall greifen, haben wir nicht geprüft. Für Verstöße gegen die DGUV Vorschrift 1 regelt § 209 SGB VII Geldbußen; eine Strafvorschrift dafür haben wir nicht gesucht. Ob die PSA-BV eine „auf Grund dieses Gesetzes erlassene“ Rechtsverordnung im Sinne des § 22 Absatz 3 Satz 1 Nummer 1 ist, konnten wir nicht lesen, weil die Eingangsformel der Verordnung nicht auf gesetze-im-internet.de steht. Diese Seite hängt davon nicht ab: Eine Anordnung nach Nummer 2 (besondere Gefahr) und die Pflichten des ArbSchG selbst reichen als Grundlage.'),
   p('Quellen: ' + PV + '; ' + A22 + '; ' + A25 + '; ' + A26 + '; ' + S209 + '; ' + O17 + '; ' + DV1 + ' § 32.')),

  ('Häufige Fehler', ol([
    'PSA wird verteilt, ohne dass die Gefährdung beurteilt wurde. § 2 Absatz 1 PSA-BV verweist auf die §§ 3 bis 5 ArbSchG.',
    'Eine Größe für alle. § 2 Absatz 2 PSA-BV verlangt „individuell passen“.',
    'Keine Unterweisung zur Benutzung (§ 3 Absatz 1 PSA-BV).',
    'Keine Benutzungsinformation je PSA (§ 3 Absatz 2 PSA-BV).',
    'Die Konformitätserklärung liegt nicht vor (§ 29 Absatz 2 Satz 2 DGUV Vorschrift 1, Muster, bußgeldbewehrt). Oft liegt sie bei oder steht unter einer Internet-Adresse in der Anleitung (Artikel 8 Absatz 8 Verordnung (EU) 2016/425).',
    'Kaputte oder verschmutzte PSA bleibt im Umlauf (§ 2 Absatz 4 PSA-BV).',
    'Beschäftigte zahlen Schuhe oder Handschuhe selbst (§ 3 Absatz 3 ArbSchG).',
    'PSA statt Technik: Die Rangfolge nach § 4 Nummer 5 ArbSchG wird umgedreht.',
    'Die PSA-Unterweisung wird nur bei der Einstellung gemacht, nicht jährlich wiederholt und nicht dokumentiert (§ 4 Absatz 1 DGUV Vorschrift 1, Muster).'])),

  ('Was Sie noch prüfen sollten', ol([
    'Die DGUV Regeln der jeweiligen PSA-Art (Schutzkleidung, Handschuhe, Augen- und Gesichtsschutz, Kopfschutz, Fuß- und Knieschutz, Absturzschutz, Atemschutz) bei publikationen.dguv.de: Prüffristen und Auswahlkriterien. Wir haben sie nicht gelesen.',
    'Die Fassung der DGUV Vorschrift 1 Ihrer Berufsgenossenschaft oder Unfallkasse. Hier wurde das Muster vom November 2013 gelesen.',
    'Die Verordnung (EU) 2016/425 im Übrigen. Gelesen wurden Artikel 8, 15, 18, 19 und Anhang I.',
    'Ob Ihr Betrieb Atemschutz einsetzt (Vorsorge nach ArbMedVV).',
    'Branchenregeln, zum Beispiel für Bau, Gesundheitswesen und Lebensmittel.',
    'Mitbestimmung des Betriebsrats: ' + BV87 + ' Absatz 1 Nummer 7 BetrVG nennt „Regelungen über die Verhütung von Arbeitsunfällen und Berufskrankheiten sowie über den Gesundheitsschutz im Rahmen der gesetzlichen Vorschriften oder der Unfallverhütungsvorschriften“. Wie weit das die Auswahl von PSA erfasst, haben wir nicht geprüft; Rechtsprechung wurde nicht gelesen.',
    'Hautschutz und Hautschutzplan (TRGS 401): nicht gelesen.'])),

  ('Wie Sie das im Alltag dokumentieren',
   p('Die DGUV Vorschrift 1 (Muster) verlangt, dass die Unterweisung dokumentiert wird. Alles Weitere hier ist unsere Empfehlung: Ein Nachweisblatt je Person mit Ausgabe, Größe, Unterweisung, Zustandsprüfung und Ersatz zeigt auf einen Blick, wo eine Frist ansteht. Je PSA-Modell müssen nach dem Muster die Konformitätserklärung vorliegen (§ 29 Absatz 2) und nach § 3 Absatz 2 PSA-BV die Benutzungsinformation bereitgehalten werden. Ausgaben, Unterweisungen und Zustandskontrollen können Sie zum Beispiel mit Datum und Namen per WhatsApp oder Telegram mit Quickler erfassen; das Protokoll bekommen Sie als PDF oder Word. Das ersetzt weder die Gefährdungsbeurteilung noch die Unterweisung selbst.')),

  ('Verwandte Seiten', ul([GGB, GUW, GLA, GVO, GGS, GEH, GLE])),
 ],
 faq=[
  ('Muss mein Arbeitgeber die Schutzausrüstung bezahlen?', 'Der Arbeitgeber darf Kosten für Maßnahmen nach dem Arbeitsschutzgesetz nicht den Beschäftigten auferlegen (§ 3 Absatz 3 ArbSchG) und muss geeignete PSA „bereitstellen“ (§ 2 PSA-BV).'),
  ('Wann ist PSA überhaupt nötig?', 'Wenn Gefährdungen nicht durch andere Maßnahmen beseitigt oder ausreichend verringert werden. Individuelle Maßnahmen sind nachrangig (§ 4 Nummer 5 ArbSchG).'),
  ('Welche Bedingungen muss PSA erfüllen?', 'Die vier Bedingungen aus § 2 Absatz 1 PSA-BV: Verordnung (EU) 2016/425, Schutz ohne größere Gefährdung, Eignung für den Arbeitsplatz, Ergonomie und Gesundheit der Beschäftigten.'),
  ('Ist Arbeitskleidung PSA?', 'Nicht, wenn sie nicht „speziell der Sicherheit und dem Gesundheitsschutz der Beschäftigten“ dient (§ 1 Absatz 3 Nummer 1 PSA-BV). Kleidung, die speziell dem Schutz dient, kann PSA sein.'),
  ('Darf eine PSA von mehreren Personen benutzt werden?', 'Sie ist grundsätzlich für eine Person bestimmt. Bei Benutzung durch verschiedene Beschäftigte muss der Arbeitgeber dafür sorgen, dass keine Gesundheitsgefahren oder hygienischen Probleme auftreten (§ 2 Absatz 2 PSA-BV).'),
  ('Muss ich meine Leute anhören, bevor ich PSA kaufe?', 'Nach dem Muster der DGUV Vorschrift 1: ja, „vor der Bereitstellung“ (§ 29 Absatz 1). Prüfen Sie die Fassung Ihrer Berufsgenossenschaft.'),
  ('Was ist in der Unterweisung zu PSA zu sagen, und wie oft?', 'Wie die PSA sicherheitsgerecht benutzt wird; wenn nötig folgt eine Schulung (§ 3 Absatz 1 PSA-BV). Vor Aufnahme der Tätigkeit (§ 12 Absatz 1 ArbSchG) und danach mindestens einmal jährlich, dokumentiert (§ 4 Absatz 1 DGUV Vorschrift 1, Muster).'),
  ('Was sind Benutzungsinformationen?', 'Für jede PSA die erforderlichen Informationen für die Benutzung in verständlicher Form und Sprache (§ 3 Absatz 2 PSA-BV), praktisch meist die Anleitung des Herstellers.'),
  ('Wann braucht es Übungen?', 'Bei PSA gegen tödliche Gefahren oder bleibende Gesundheitsschäden: Unterweisung mit Übungen (§ 31 DGUV Vorschrift 1, Muster). Die DGUV Regel 112-194 empfiehlt für Gehörschutz mindestens einmal pro Jahr Übungen; sie ist kein Gesetz.'),
  ('Wie oft muss die PSA geprüft werden?', 'PSA-BV und DGUV Vorschrift 1 nennen keine feste Frist. Die Beschäftigten prüfen „regelmäßig“ auf ordnungsgemäßen Zustand (§ 30 Absatz 2 DGUV Vorschrift 1). Prüffristen einzelner PSA stehen in den DGUV Regeln, die wir nicht gelesen haben.'),
  ('Wer ersetzt kaputte PSA?', 'Der Arbeitgeber sorgt durch Wartung, Reparatur und Ersatz dafür, dass die PSA während der gesamten Benutzungsdauer funktioniert (§ 2 Absatz 4 PSA-BV).'),
  ('Was heißt bestimmungsgemäß benutzen?', 'Die Texte definieren es nicht. § 30 Absatz 1 DGUV Vorschrift 1 nennt „Tragezeitbegrenzungen und Gebrauchsdauern“. Eine naheliegende Richtschnur ist die Benutzungsinformation nach § 3 Absatz 2 PSA-BV; das ist unsere Lesart.'),
  ('Müssen Beschäftigte die PSA tragen?', 'Ja, sie haben die zur Verfügung gestellte PSA „bestimmungsgemäß zu verwenden“ (§ 15 Absatz 2 ArbSchG).'),
  ('Was ist Kategorie III?', 'PSA gegen Risiken mit sehr schwerwiegenden Folgen wie Tod oder irreversible Gesundheitsschäden, zum Beispiel Stürze aus der Höhe, Stromschlag, schädlicher Lärm. Die Liste in Anhang I der Verordnung (EU) 2016/425 ist abschließend („ausschließlich“).'),
  ('Brauche ich eine Konformitätserklärung?', 'Nach dem Muster der DGUV Vorschrift 1 müssen für bereitgestellte PSA EG-Konformitätserklärungen vorliegen, außer bei Hautschutzmitteln (§ 29 Absatz 2). Der Hersteller legt die EU-Konformitätserklärung bei oder nennt in der Anleitung die Internet-Adresse (Artikel 8 Absatz 8 Verordnung (EU) 2016/425).'),
  ('Gilt das auch für Auszubildende?', 'Ja. Beschäftigte sind auch die zu ihrer Berufsbildung Beschäftigten (§ 2 Absatz 2 Nummer 2 ArbSchG).'),
  ('Brauche ich Vorsorge bei Atemschutz?', 'Pflichtvorsorge bei Atemschutzgeräten der Gruppen 2 und 3, Angebotsvorsorge bei Gruppe 1 (ArbMedVV Anhang Teil 4). Die Einteilung in Gruppen steht nicht im Anhang, und die Quelle dafür haben wir nicht gelesen.'),
  ('Was kostet es, wenn ich keine PSA stelle?', 'Das Nicht-Bereitstellen selbst ist weder in der PSA-BV noch im Bußgeldkatalog des Musters mit Geldbuße bedroht (§ 32 DGUV Vorschrift 1 nennt § 29 Absatz 1 nicht). Bußgeldbewehrt sind im Muster fehlende Konformitätserklärungen und Verstöße gegen § 30 (Benutzung) mit bis zu 10.000 Euro (§ 209 Absatz 3 SGB VII), bei Fahrlässigkeit bis zu 5.000 Euro (§ 17 Absatz 2 OWiG). Die Behörde kann die Bereitstellung anordnen. Wer als Arbeitgeber eine vollziehbare Anordnung nach § 22 Absatz 3 ArbSchG nicht befolgt, riskiert bis zu 30.000 Euro (§ 25 Absatz 2), bei Fahrlässigkeit bis zu 15.000 Euro. Vorsätzlich mit Gefährdung von Leben oder Gesundheit oder beharrlich wiederholt droht eine Strafe (§ 26).'),
  ('Gilt die Verordnung im Bergbau?', 'Nein, nicht in Betrieben, die dem Bundesberggesetz unterliegen (§ 1 Absatz 4 PSA-BV).'),
  ('Zählen Helme im Straßenverkehr?', 'PSA für den Straßenverkehr gilt nicht als PSA im Sinne der Verordnung, soweit sie verkehrsrechtlichen Vorschriften unterliegt (§ 1 Absatz 3 Nummer 4 PSA-BV).'),
  ('Darf ich eine Gleichsetzung von Kategorie III und Übungen annehmen?', 'Nicht als Wortlaut. § 31 DGUV Vorschrift 1 gilt für PSA „gegen tödliche Gefahren oder bleibende Gesundheitsschäden“ und verweist nicht auf Kategorie III. Das ähnelt sich, ist aber unsere Lesart.'),
  ('Muss der Betriebsrat bei der PSA mitbestimmen?', 'Der Wortlaut von § 87 Absatz 1 Nummer 7 BetrVG nennt „Regelungen über die Verhütung von Arbeitsunfällen und Berufskrankheiten sowie über den Gesundheitsschutz im Rahmen der gesetzlichen Vorschriften oder der Unfallverhütungsvorschriften“. Wie weit das die Auswahl von PSA erfasst, haben wir nicht geprüft.'),
  ('Was kostet Quickler?', PRICE),
 ])

# Das Problem / So löst Quickler das (17 Dec 2026)
solve(GUIDE,
 ptitle='Ein Blatt je Person: Ausgabe, Passform und jährliche Unterweisung',
 ptext='PSA muss den Beschäftigten „individuell passen“ (§ 2 Absatz 2 PSA-BV), und die Unterweisung „muss erforderlichenfalls wiederholt werden, mindestens aber einmal jährlich erfolgen; sie muss dokumentiert werden“ (§ 4 Absatz 1 DGUV Vorschrift 1, Muster). Vorgeschrieben ist davon nur die Dokumentation der Unterweisung; ein Blatt je Person mit Modell, Größe, Ausgabedatum und Zustand ist eine Empfehlung der Seite, kein Gesetzestext. Mit vielen Personen und Modellen wird dieses Blatt schnell unübersichtlich.',
 stitle='Ausgegebene PSA und Unterweisung je Person festhalten',
 s1='Bauen Sie den Check aus Ihrer Ausgabeliste. Die Fragen je Person: PSA-Modell, Größe, Ausgabedatum, Datum der Unterweisung in der Benutzung, Zustand, Ersatz nötig.',
 s2='Senden Sie den Check an die Person, die die PSA ausgibt, oder an jede Person selbst, und lassen Sie ihn sich an den Tagen wiederholen, die Sie wählen, zum Beispiel einmal im Jahr zur Unterweisung.',
 s3='Die Person fotografiert die PSA, auch das Etikett mit dem Modell, und sagt per Sprachnachricht, ob sie passt und in welchem Zustand sie ist.',
 s4='Je Person stehen Modell, Größe, Ausgabedatum und Datum der Unterweisung nebeneinander, mit Foto, Absender und Zeit. Ein Ja bei „Ersatz nötig“ kommt nach Ihrer Regel auf die Liste zu erledigen. Die Unterweisung selbst bleibt Ihre Aufgabe; das Protokoll hält fest, dass sie stattfand.',
 s5='Laden Sie die Ausgabeliste als Tabelle herunter oder teilen Sie den Link, den jeder ohne Login öffnen kann.',
 closing='Es wählt keine PSA aus, beurteilt nicht, ob sie den Anforderungen entspricht, und spricht nicht für die Berufsgenossenschaft.',
)
