# German law guide: Arbeitsmedizinische Vorsorge nach ArbMedVV (5 Dec 2026). Reviewed note:
# areas/website/country-notes/de-arbeitsmedizinische-vorsorge-arbmedvv.md, review log de-l4-review-vorsorge.md.
# Sources: ArbMedVV §§ 1 bis 10 und Anhang Teil 1 bis 4 (zuletzt geändert durch Art. 1 V v. 11.5.2026, BGBl. 2026 I Nr. 136),
# ArbSchG, ASiG, GefStoffV, LärmVibrationsArbSchV, BiostoffV, ArbZG, SGB VII, OWiG as on gesetze-im-internet.de on
# 5 Dec 2026; DGUV Vorschrift 2 (Muster, Titelblatt "November 2024", "Dezember 2025: formale Korrektur in § 3") on
# publikationen.dguv.de. AMR (baua.de) not read (403 on 5 Dec 2026): stated nowhere as fact.
from country_guides_de_common import base, PRICE, gl, gii, ol, ul, p, a, solve

AMV = 'arbmedvv'
AM1 = gii(AMV + '/__1.html', 'ArbMedVV § 1')
AM2 = gii(AMV + '/__2.html', 'ArbMedVV § 2')
AM3 = gii(AMV + '/__3.html', 'ArbMedVV § 3')
AM4 = gii(AMV + '/__4.html', 'ArbMedVV § 4')
AM5 = gii(AMV + '/__5.html', 'ArbMedVV § 5')
AM5A = gii(AMV + '/__5a.html', 'ArbMedVV § 5a')
AM6 = gii(AMV + '/__6.html', 'ArbMedVV § 6')
AM7 = gii(AMV + '/__7.html', 'ArbMedVV § 7')
AM8 = gii(AMV + '/__8.html', 'ArbMedVV § 8')
AM9 = gii(AMV + '/__9.html', 'ArbMedVV § 9')
AM10 = gii(AMV + '/__10.html', 'ArbMedVV § 10')
ANH = gii(AMV + '/anhang.html', 'Anhang der ArbMedVV')
S1 = gii('arbschg/__1.html', 'ArbSchG § 1')
S2 = gii('arbschg/__2.html', 'ArbSchG § 2')
S3 = gii('arbschg/__3.html', 'ArbSchG § 3')
S11 = gii('arbschg/__11.html', 'ArbSchG § 11')
S21 = gii('arbschg/__21.html', 'ArbSchG § 21')
S22 = gii('arbschg/__22.html', 'ArbSchG § 22')
S25 = gii('arbschg/__25.html', 'ArbSchG § 25')
S26 = gii('arbschg/__26.html', 'ArbSchG § 26')
AS2 = gii('asig/__2.html', 'ASiG § 2')
AS8 = gii('asig/__8.html', 'ASiG § 8')
AS9 = gii('asig/__9.html', 'ASiG § 9')
AS13 = gii('asig/__13.html', 'ASiG § 13')
AS20 = gii('asig/__20.html', 'ASiG § 20')
G10A = gii('gefstoffv_2010/__10a.html', 'GefStoffV § 10a')
G14 = gii('gefstoffv_2010/__14.html', 'GefStoffV § 14')
L3 = gii('l_rmvibrationsarbschv/__3.html', 'LärmVibrationsArbSchV § 3')
L11 = gii('l_rmvibrationsarbschv/__11.html', 'LärmVibrationsArbSchV § 11')
B14 = gii('biostoffv_2013/__14.html', 'BiostoffV § 14')
Z2 = gii('arbzg/__2.html', 'ArbZG § 2')
Z6 = gii('arbzg/__6.html', 'ArbZG § 6')
V17 = gii('sgb_7/__17.html', 'SGB VII § 17')
V19 = gii('sgb_7/__19.html', 'SGB VII § 19')
O17 = gii('owig_1968/__17.html', 'OWiG § 17')
V2 = a('https://publikationen.dguv.de/regelwerk/dguv-vorschriften/5054/betriebsaerztinnen-und-betriebsaerzte-sowie-fachkraefte-fuer-arbeitssicherheit', 'DGUV Vorschrift 2 (Muster-Unfallverhütungsvorschrift)')
BGBL = a('https://www.recht.bund.de/eli/bund/bgbl-1/2026/136', 'BGBl. 2026 I Nr. 136')
GGB = gl('gefaehrdungsbeurteilung', 'unserem Leitfaden zur Gefährdungsbeurteilung')
GGS = gl('gefaehrdungsbeurteilung-gefahrstoffe-sicherheitsdatenblatt', 'Gefährdungsbeurteilung für Gefahrstoffe mit dem Sicherheitsdatenblatt')
GVZ = gl('gefahrstoffverzeichnis', 'unserem Leitfaden zum Gefahrstoffverzeichnis')
GUW = gl('unterweisung-arbeitsschutz', 'unserem Leitfaden zur Unterweisung')
GIF = gl('belehrung-infektionsschutzgesetz-43', 'Belehrung nach Infektionsschutzgesetz § 43')

GUIDE = base('arbeitsmedizinische-vorsorge-arbmedvv',
 eyebrow='Leitfaden · Arbeitsschutz',
 title='Arbeitsmedizinische Vorsorge nach ArbMedVV: Pflicht, Angebot, Wunsch | Quickler',
 desc='Pflicht-, Angebots- und Wunschvorsorge nach der ArbMedVV: wann der Arbeitgeber was veranlassen oder anbieten muss, was in die Vorsorgekartei gehört, was die Bescheinigung enthält, welche Bußgelder das Gesetz nennt, mit Beispiel und Vorlagen.',
 h1='Arbeitsmedizinische Vorsorge nach ArbMedVV: Pflichtvorsorge, Angebotsvorsorge, Wunschvorsorge, Vorsorgekartei und Bescheinigung.',
 lede='Wer Beschäftigte hat, muss anhand der Gefährdungsbeurteilung klären, wer zur Vorsorge muss, wem Vorsorge anzubieten ist und wem auf Wunsch zu ermöglichen. Die ArbMedVV unterscheidet drei Arten, verlangt einen Arzt mit der richtigen Bezeichnung, eine Vorsorgekartei und kennt keine festen Fristen in Monaten oder Jahren. Hier lesen Sie, was der Arbeitgeber tun muss, was im Anhang steht, was die Bescheinigung enthält, welche Bußgelder das Gesetz nennt und wo die Seite ihre Grenzen hat. Mit erfundenem Beispiel und Vorlagen zum Kopieren. Dies ist ein praktischer Leitfaden, keine Rechtsberatung.',
 take=['Ordnen Sie in der Gefährdungsbeurteilung jeder Tätigkeit zu, ob ein Anlass im Anhang der ArbMedVV vorliegt und ob daraus Pflichtvorsorge oder Angebotsvorsorge folgt.',
  'Veranlassen Sie die Pflichtvorsorge vor Aufnahme der Tätigkeit. Ohne Teilnahme darf die Person die Tätigkeit nicht ausüben.',
  'Bieten Sie Angebotsvorsorge vor Aufnahme der Tätigkeit und danach regelmäßig an, auch nach einem Nein.',
  'Beauftragen Sie einen Arzt mit der Gebietsbezeichnung „Arbeitsmedizin“ oder der Zusatzbezeichnung „Betriebsmedizin“ und geben Sie ihm die nötigen Auskünfte.',
  'Führen Sie die Vorsorgekartei: dass, wann und aus welchem Anlass Vorsorge stattgefunden hat, ohne Befunde.',
  'Prüfen Sie die aktuelle AMR zu Fristen selbst, bevor Sie einen Turnus festlegen. Die Verordnung nennt keine Monate oder Jahre. Den Rundgang können Sie mit Quickler per WhatsApp oder Telegram machen.'],
 panels=[
  ('Das Wichtigste in Kürze', ul([
    'Es gibt drei Arten: Pflichtvorsorge (muss veranlasst werden), Angebotsvorsorge (muss angeboten werden) und Wunschvorsorge (muss auf Wunsch ermöglicht werden). Wann Pflicht oder Angebot gilt, steht im ' + ANH + '.',
    'Vorsorge ist keine Eignungsuntersuchung. Sie „umfasst nicht den Nachweis der gesundheitlichen Eignung für berufliche Anforderungen“ (' + AM2 + ' Absatz 1 Nummer 5).',
    'Pflichtvorsorge „muss vor Aufnahme der Tätigkeit und anschließend in regelmäßigen Abständen veranlasst werden“ (' + AM4 + ' Absatz 1). Ohne Teilnahme darf die Tätigkeit nicht ausgeübt werden (§ 4 Absatz 2).',
    'Angebotsvorsorge muss ebenso vor Aufnahme der Tätigkeit und danach regelmäßig angeboten werden; ein Nein entbindet nicht von weiteren Angeboten (' + AM5 + ' Absatz 1).',
    'Durchführen darf sie eine Ärztin oder ein Arzt mit der Gebietsbezeichnung „Arbeitsmedizin“ oder der Zusatzbezeichnung „Betriebsmedizin“ (' + AM7 + ' Absatz 1). Der Arbeitgeber erhält eine Vorsorgebescheinigung, keine Befunde (' + AM6 + ' Absatz 3).',
    'Der Arbeitgeber führt eine Vorsorgekartei und bewahrt sie bis zum Ende des Beschäftigungsverhältnisses auf (' + AM3 + ' Absatz 4).',
    'Feste Fristen in Monaten oder Jahren nennt die ArbMedVV nicht. Die Bescheinigung sagt, wann die nächste Vorsorge „aus ärztlicher Sicht angezeigt ist“ (§ 6 Absatz 3 Nummer 3).',
    'Bußgeld: vier Verstöße sind Ordnungswidrigkeiten (' + AM10 + ' Absatz 1 Nummer 1 bis 4), Höchstbetrag 5.000 Euro (' + S25 + ' Absatz 2). Einzelheiten weiter unten im Abschnitt zu Bußgeldern und Strafen.']),
    p('Stand: 5. Dezember 2026. Alle Gesetzes- und Verordnungstexte wurden an diesem Tag auf gesetze-im-internet.de gelesen, die DGUV Vorschrift 2 als PDF bei der DGUV. Die ArbMedVV ist dort laut Vollzitat „zuletzt durch Artikel 1 der Verordnung vom 11. Mai 2026 (BGBl. 2026 I Nr. 136) geändert worden“ (' + BGBL + '). Diese Änderung betrifft nur die Bleiwerte im Anhang Teil 1. Nicht gelesen haben wir die Arbeitsmedizinischen Regeln (AMR): Sie stehen bei der Bundesanstalt für Arbeitsschutz und Arbeitsmedizin (baua.de), die Seite war für uns am 5. Dezember 2026 gesperrt (Fehler 403). Was die AMR regeln, behaupten wir deshalb nicht; bitte lesen Sie sie dort selbst. Die DGUV Vorschrift 2 ist die Muster-Fassung (Titelblatt „November 2024“, „Dezember 2025: formale Korrektur in § 3“); verbindlich ist die Fassung Ihrer Berufsgenossenschaft oder Unfallkasse.')),
  ('Was arbeitsmedizinische Vorsorge ist und was nicht', p(
    '<strong>Ziel.</strong> Ziel der Verordnung ist es, „arbeitsbedingte Erkrankungen einschließlich Berufskrankheiten frühzeitig zu erkennen und zu verhüten“. Vorsorge soll zugleich „einen Beitrag zum Erhalt der Beschäftigungsfähigkeit“ leisten (' + AM1 + ' Absatz 1).',
    '<strong>Geltungsbereich.</strong> Sie „gilt für die arbeitsmedizinische Vorsorge im Geltungsbereich des Arbeitsschutzgesetzes“ (§ 1 Absatz 2). Das ArbSchG gilt „in allen Tätigkeitsbereichen“ (' + S1 + ' Absatz 1), aber „nicht für den Arbeitsschutz von Hausangestellten in privaten Haushalten“ und, soweit eigene Vorschriften bestehen, nicht auf Seeschiffen und in Betrieben, die dem Bundesberggesetz unterliegen (§ 1 Absatz 2 ArbSchG).',
    '<strong>Inhalt (' + AM2 + ' Absatz 1).</strong> Vorsorge dient der Beurteilung der Wechselwirkungen von Arbeit und Gesundheit, der Früherkennung arbeitsbedingter Gesundheitsstörungen und der Feststellung, ob bei einer Tätigkeit eine erhöhte gesundheitliche Gefährdung besteht (Nummer 2). Sie „beinhaltet ein ärztliches Beratungsgespräch mit Anamnese einschließlich Arbeitsanamnese sowie körperliche oder klinische Untersuchungen, soweit diese für die individuelle Aufklärung und Beratung erforderlich sind und der oder die Beschäftigte diese Untersuchungen nicht ablehnt“ (Nummer 3). Ihre Erkenntnisse fließen in die Gefährdungsbeurteilung ein (Nummer 4).',
    '<strong>Keine Eignungsuntersuchung.</strong> Ob jemand für eine Tätigkeit tauglich ist, prüft die Vorsorge nicht (Nummer 5). Sie „soll nicht zusammen mit Untersuchungen, die dem Nachweis der gesundheitlichen Eignung für berufliche Anforderungen dienen, durchgeführt werden, es sei denn, betriebliche Gründe erfordern dies“. Dann muss der Arbeitgeber den Arzt verpflichten, „die unterschiedlichen Zwecke von arbeitsmedizinischer Vorsorge und Eignungsuntersuchung gegenüber dem oder der Beschäftigten offenzulegen“ (§ 3 Absatz 3 Satz 3). Wann eine Eignungsuntersuchung zulässig ist, regelt die ArbMedVV nicht. Eine Meldung „tauglich“ oder „nicht tauglich“ an den Arbeitgeber sieht sie nicht vor.')),
  ('Die drei Arten im Überblick', p('Die drei Arten nebeneinander:'),
    ul(['<strong>Pflichtvorsorge:</strong> „bei bestimmten besonders gefährdenden Tätigkeiten“ zu veranlassen (' + AM2 + ' Absatz 2). Anlässe: der Anhang. Wann: vor Aufnahme der Tätigkeit, dann in regelmäßigen Abständen (§ 4 Absatz 1). Die Teilnahme ist Bedingung für die Tätigkeit (§ 4 Absatz 2). Ausnahme: bei Gefahrstoffen, wenn bekannt gegebene Regeln etwas anderes bestimmen (Anhang Teil 1 Absatz 4). Bußgeld: § 10 Absatz 1 Nummer 1 und 2.',
      '<strong>Angebotsvorsorge:</strong> „bei bestimmten gefährdenden Tätigkeiten“ anzubieten (§ 2 Absatz 3). Anlässe: der Anhang. Wann: vor Aufnahme der Tätigkeit, dann in regelmäßigen Abständen (§ 5 Absatz 1). Die Teilnahme ist keine Bedingung für die Tätigkeit. Ausnahme: ebenso, nur Teil 1. Bußgeld: § 10 Absatz 1 Nummer 4.',
      '<strong>Wunschvorsorge:</strong> bei Tätigkeiten, „bei denen ein Gesundheitsschaden nicht ausgeschlossen werden kann“, auf Wunsch zu ermöglichen (§ 2 Absatz 4). Anlässe: über den Anhang hinaus (§ 5a). Wann: auf Wunsch, „regelmäßig“. Die Teilnahme ist keine Bedingung für die Tätigkeit. Ausnahme: wenn „nicht mit einem Gesundheitsschaden zu rechnen“ ist. Bußgeld: nicht in § 10 genannt.']),
    p('Dazu kommt die nachgehende Vorsorge nach Ende bestimmter Tätigkeiten (§ 5 Absatz 3, siehe den Abschnitt zur Angebotsvorsorge).')),
  ('Pflichten des Arbeitgebers (§ 3)', p(
    '<strong>Gefährdungsbeurteilung als Grundlage.</strong> „Der Arbeitgeber hat auf der Grundlage der Gefährdungsbeurteilung für eine angemessene arbeitsmedizinische Vorsorge zu sorgen.“ Er beachtet die Verordnung samt Anhang und berücksichtigt die nach ' + AM9 + ' Absatz 4 bekannt gegebenen Regeln. „Bei Einhaltung der Regeln und Erkenntnisse nach Satz 2 ist davon auszugehen, dass die gestellten Anforderungen erfüllt sind“ (' + AM3 + ' Absatz 1). Wie Sie die Gefährdungsbeurteilung aufbauen, lesen Sie in ' + GGB + '.',
    '<strong>Arzt beauftragen.</strong> Der Arbeitgeber hat „einen Arzt oder eine Ärztin nach § 7 zu beauftragen“. Ist ein Betriebsarzt nach ' + AS2 + ' bestellt, „soll der Arbeitgeber vorrangig diesen oder diese auch mit der arbeitsmedizinischen Vorsorge beauftragen“. Er gibt dem Arzt „alle erforderlichen Auskünfte über die Arbeitsplatzverhältnisse, insbesondere über den Anlass der arbeitsmedizinischen Vorsorge und die Ergebnisse der Gefährdungsbeurteilung“, ermöglicht die Begehung des Arbeitsplatzes und gewährt auf Verlangen Einsicht in die Vorsorgekartei (§ 3 Absatz 2).',
    '<strong>Arbeitszeit und ein Termin.</strong> Vorsorge „soll während der Arbeitszeit stattfinden“. Bei mehreren Anlässen „soll die arbeitsmedizinische Vorsorge in einem Termin stattfinden“ (§ 3 Absatz 3 Sätze 1 und 2). Beides ist eine Sollvorschrift und nicht bußgeldbewehrt.',
    '<strong>Vorsorgekartei.</strong> Siehe den Abschnitt zur Vorsorgekartei.')),
  ('Pflichtvorsorge (§ 4)', ul([
    '„Der Arbeitgeber hat nach Maßgabe des Anhangs Pflichtvorsorge für die Beschäftigten zu veranlassen.“ Sie „muss vor Aufnahme der Tätigkeit und anschließend in regelmäßigen Abständen veranlasst werden“ (' + AM4 + ' Absatz 1).',
    '„Der Arbeitgeber darf eine Tätigkeit nur ausüben lassen, wenn der oder die Beschäftigte an der Pflichtvorsorge teilgenommen hat“ (§ 4 Absatz 2). Ein Verstoß ist ein eigener Bußgeldtatbestand (' + AM10 + ' Absatz 1 Nummer 2).',
    '„Veranlassen“ heißt: Der Arbeitgeber organisiert den Termin. Erscheint die Beschäftigte nicht, darf er sie die Tätigkeit nicht ausüben lassen. Weitere arbeitsrechtliche Folgen regelt die ArbMedVV nicht.',
    'Teilnahme heißt nicht Untersuchung. Körperliche oder klinische Untersuchungen „dürfen nicht gegen den Willen des oder der Beschäftigten durchgeführt werden“ (' + AM6 + ' Absatz 1 Satz 5). Das Beratungsgespräch ist der Kern der Vorsorge.'])),
  ('Angebotsvorsorge (§ 5) und nachgehende Vorsorge', p(
    '<strong>Regelfall.</strong> „Der Arbeitgeber hat den Beschäftigten Angebotsvorsorge nach Maßgabe des Anhangs anzubieten. Angebotsvorsorge muss vor Aufnahme der Tätigkeit und anschließend in regelmäßigen Abständen angeboten werden. Das Ausschlagen eines Angebots entbindet den Arbeitgeber nicht von der Verpflichtung, weiter regelmäßig Angebotsvorsorge anzubieten“ (' + AM5 + ' Absatz 1). Die Tätigkeit hängt nicht von der Teilnahme ab.',
    '<strong>Nach einer Erkrankung.</strong> „Erhält der Arbeitgeber Kenntnis von einer Erkrankung, die im ursächlichen Zusammenhang mit der Tätigkeit des oder der Beschäftigten stehen kann, so hat er ihm oder ihr unverzüglich Angebotsvorsorge anzubieten.“ Das gilt auch für Beschäftigte mit vergleichbaren Tätigkeiten, „wenn Anhaltspunkte dafür bestehen, dass sie ebenfalls gefährdet sein können“ (§ 5 Absatz 2). Diese Pflicht gilt unabhängig vom Anhang.',
    '<strong>Nachgehende Vorsorge.</strong> Nach dem Ende bestimmter Tätigkeiten, „bei denen nach längeren Latenzzeiten Gesundheitsstörungen auftreten können“, muss der Arbeitgeber Beschäftigten „sowie ehemals Beschäftigten“ nachgehende Vorsorge anbieten. Endet das Beschäftigungsverhältnis, „überträgt der Arbeitgeber diese Verpflichtung auf den zuständigen gesetzlichen Unfallversicherungsträger und überlässt ihm die erforderlichen Unterlagen in Kopie, sofern der oder die Beschäftigte eingewilligt hat“ (§ 5 Absatz 3). Die Anlässe stehen in Anhang Teil 1 Absatz 3.')),
  ('Wunschvorsorge (§ 5a, § 11 ArbSchG)', p(
    '„Über die Vorschriften des Anhangs hinaus hat der Arbeitgeber den Beschäftigten auf ihren Wunsch hin regelmäßig arbeitsmedizinische Vorsorge nach § 11 des Arbeitsschutzgesetzes zu ermöglichen, es sei denn, auf Grund der Beurteilung der Arbeitsbedingungen und der getroffenen Schutzmaßnahmen ist nicht mit einem Gesundheitsschaden zu rechnen“ (' + AM5A + '). ' + S11 + ' sagt dasselbe für das Recht, „sich je nach den Gefahren für ihre Sicherheit und Gesundheit bei der Arbeit regelmäßig arbeitsmedizinisch untersuchen zu lassen“.',
    'Das heißt: Die Wunschvorsorge ist nicht auf Anhang-Tätigkeiten beschränkt. Ablehnen darf der Arbeitgeber nur, wenn seine Beurteilung ergibt, dass kein Gesundheitsschaden zu erwarten ist. Wie oft „regelmäßig“ ist, steht nicht im Text. § 10 nennt die Wunschvorsorge nicht; die Behörde kann sie aber im Einzelfall nach ' + S22 + ' Absatz 3 anordnen.')),
  ('Die Ärztin oder der Arzt (§§ 6 und 7)', p(
    '<strong>Qualifikation.</strong> Der Arzt muss berechtigt sein, die Gebietsbezeichnung „Arbeitsmedizin“ oder die Zusatzbezeichnung „Betriebsmedizin“ zu führen. Er darf „selbst keine Arbeitgeberfunktion gegenüber dem oder der Beschäftigten ausüben“. Fehlen ihm für bestimmte Untersuchungsmethoden Fachkenntnisse, Anerkennungen oder Ausrüstung, zieht er andere Ärzte hinzu (' + AM7 + ' Absatz 1). Die Behörde kann „in begründeten Einzelfällen Ausnahmen von Absatz 1 Satz 1 zulassen“ (§ 7 Absatz 2). Für Tropen- und Auslandsaufenthalte dürfen auch Ärzte mit der Zusatzbezeichnung Tropenmedizin beauftragt werden (Anhang Teil 4 Absatz 1 Nummer 2). Eine Hausärztin ohne eine dieser Bezeichnungen erfüllt § 7 Absatz 1 Satz 1 also nicht.',
    '<strong>Betriebsarzt nach ASiG.</strong> Betriebsärzte sind schriftlich zu bestellen, „soweit dies erforderlich ist“ im Hinblick auf Betriebsart, Zahl der Beschäftigten und Betriebsorganisation (' + AS2 + ' Absatz 1). Sie sind bei der Anwendung ihrer Fachkunde weisungsfrei, „nur ihrem ärztlichen Gewissen unterworfen“ und an die Schweigepflicht gebunden (' + AS8 + ' Absatz 1). Hat Ihr Betrieb keinen bestellten Betriebsarzt, verlangt § 3 Absatz 2 ArbMedVV nur, dass Sie einen Arzt „nach § 7“ beauftragen.',
    '<strong>Pflichten des Arztes (' + AM6 + ' Absatz 1 und 2).</strong> Er verschafft sich vor der Vorsorge „die notwendigen Kenntnisse über die Arbeitsplatzverhältnisse“, prüft Untersuchungen „nach pflichtgemäßem ärztlichen Ermessen“, klärt über Inhalt, Zweck und Risiken auf und beachtet die Schweigepflicht. Biomonitoring gehört dazu, „soweit dafür arbeitsmedizinisch anerkannte Analyseverfahren und geeignete Werte zur Beurteilung zur Verfügung stehen“, aber nicht gegen den Willen der Beschäftigten. Impfungen sind anzubieten, „soweit das Risiko einer Infektion tätigkeitsbedingt und im Vergleich zur Allgemeinbevölkerung erhöht ist“, nicht bei bereits ausreichendem Immunschutz.')),
  ('Ablauf in der Praxis', ol([
    'Gefährdungsbeurteilung: Welche Beschäftigten haben welchen Anlass (Pflicht, Angebot)? (§ 3 Absatz 1)',
    'Arzt nach § 7 beauftragen und mit Auskünften zu Arbeitsplatz, Anlass und Gefährdungsbeurteilung versorgen (§ 3 Absatz 2).',
    'Termin möglichst in der Arbeitszeit, mehrere Anlässe in einem Termin (§ 3 Absatz 3).',
    'Beratungsgespräch mit Anamnese; Untersuchungen nur, wenn erforderlich und nicht abgelehnt; gegebenenfalls Biomonitoring und Impfangebot (§ 2 Absatz 1 Nummer 3, § 6).',
    'Bescheinigung an Beschäftigte und Arbeitgeber (§ 6 Absatz 3 Nummer 3).',
    'Eintrag in die Vorsorgekartei (§ 3 Absatz 4).',
    'Meldet der Arzt unzureichende Schutzmaßnahmen, handeln Sie nach ' + AM8 + ' (siehe den Abschnitt „Was der Arbeitgeber nach der Vorsorge tun muss“).'])),
  ('Befunde, Schweigepflicht und Vorsorgebescheinigung (§ 6 Absatz 3 und 4)', p('Der Arzt hat nach ' + AM6 + ' Absatz 3:'),
    ol(['„das Ergebnis sowie die Befunde der arbeitsmedizinischen Vorsorge schriftlich festzuhalten und den oder die Beschäftigte darüber zu beraten“,',
      '„dem oder der Beschäftigten auf seinen oder ihren Wunsch hin das Ergebnis zur Verfügung zu stellen“,',
      'beiden, Beschäftigter und Arbeitgeber, eine Vorsorgebescheinigung „darüber auszustellen, dass, wann und aus welchem Anlass ein arbeitsmedizinischer Vorsorgetermin stattgefunden hat; die Vorsorgebescheinigung enthält auch die Angabe, wann eine weitere arbeitsmedizinische Vorsorge aus ärztlicher Sicht angezeigt ist“.']),
    p('Der Arbeitgeber bekommt also vier Angaben: dass der Termin stattfand, wann, aus welchem Anlass und wann die nächste Vorsorge angezeigt ist. Befunde und Ergebnis bekommt er nicht; der Arzt unterliegt der Schweigepflicht (§ 6 Absatz 1 Satz 6). Ein amtliches Formular für die Bescheinigung gibt es in der ArbMedVV nicht, ebenso keine Aufbewahrungsfrist für die Bescheinigung selbst.',
      '<strong>Wann der Arzt den Arbeitgeber informiert (§ 6 Absatz 4).</strong> „Ergeben sich Anhaltspunkte dafür, dass die Maßnahmen des Arbeitsschutzes für den Beschäftigten oder die Beschäftigte oder andere Beschäftigte nicht ausreichen, so hat der Arzt oder die Ärztin dies dem Arbeitgeber mitzuteilen und Maßnahmen des Arbeitsschutzes vorzuschlagen.“ Hält er aus Gründen, „die ausschließlich in der Person des oder der Beschäftigten liegen“, einen Tätigkeitswechsel für nötig, braucht diese Mitteilung „der Einwilligung des oder der Beschäftigten“.')),
  ('Die Vorsorgekartei (§ 3 Absatz 4)', p(
    '„Der Arbeitgeber hat eine Vorsorgekartei zu führen mit Angaben, dass, wann und aus welchen Anlässen arbeitsmedizinische Vorsorge stattgefunden hat; die Kartei kann automatisiert geführt werden“ (' + AM3 + ' Absatz 4).'),
    ul(['<strong>Inhalt:</strong> drei Angaben, dass, wann und aus welchem Anlass. Keine Befunde. Die Pflicht gilt für jede stattgefundene Vorsorge, nicht nur für Pflichtvorsorge.',
      '<strong>Form:</strong> frei, auch digital. Eine Tabelle reicht (Vorlage weiter unten).',
      '<strong>Aufbewahrung:</strong> „bis zur Beendigung des Beschäftigungsverhältnisses“, dann löschen, „es sei denn, dass Rechtsvorschriften oder die nach § 9 Absatz 4 bekannt gegebenen Regeln etwas anderes bestimmen“. Eine feste Jahresfrist nennt die ArbMedVV nicht.',
      '<strong>Behörde:</strong> „Der Arbeitgeber hat der zuständigen Behörde auf Anordnung eine Kopie der Vorsorgekartei zu übermitteln.“',
      '<strong>Ausscheiden:</strong> Die Person erhält „eine Kopie der sie betreffenden Angaben“.',
      '<strong>Bußgeld:</strong> Nur das Führen selbst ist bußgeldbewehrt (§ 10 Absatz 1 Nummer 3: „nicht, nicht richtig oder nicht vollständig“), nicht Löschung oder Kopien.']),
    p('<strong>Nicht verwechseln:</strong> Das Verzeichnis nach ' + G10A + ' für Tätigkeiten mit krebserzeugenden, keimzellmutagenen oder reproduktionstoxischen Gefahrstoffen der Kategorie 1A oder 1B ist eine andere Pflicht. Es ist nach Ende der Exposition „40 Jahre“ (krebserzeugend oder keimzellmutagen) beziehungsweise „fünf Jahre“ (reproduktionstoxisch) aufzubewahren (§ 10a Absatz 2 GefStoffV). Mehr dazu in ' + GVZ + '.')),
  ('Was der Arbeitgeber nach der Vorsorge tun muss (§ 8)', ul([
    'Meldet der Arzt unzureichende Schutzmaßnahmen, „hat der Arbeitgeber die Gefährdungsbeurteilung zu überprüfen und unverzüglich die erforderlichen Maßnahmen des Arbeitsschutzes zu treffen“ (' + AM8 + ' Absatz 1 Satz 1).',
    'Wird ein Tätigkeitswechsel vorgeschlagen, weist er „nach Maßgabe der dienst- und arbeitsrechtlichen Regelungen“ eine andere Tätigkeit zu (§ 8 Absatz 1 Satz 2).',
    '„Dem Betriebs- oder Personalrat und der zuständigen Behörde sind die getroffenen Maßnahmen mitzuteilen“ (§ 8 Absatz 2).',
    'Halten Beschäftigte oder Arbeitgeber die Auswertung für unzutreffend, „so entscheidet auf Antrag die zuständige Behörde“ (§ 8 Absatz 3).',
    'Lärm, Vibrationen und Gefahrstoffe: Die Gefährdungsbeurteilung ist zu aktualisieren, „wenn sich eine Aktualisierung auf Grund der Ergebnisse der arbeitsmedizinischen Vorsorge als notwendig erweist“ (' + L3 + ' Absatz 4; ähnlich § 6 Absatz 10 GefStoffV).'])),
  ('Der Anhang im Überblick: wann Pflicht, wann Angebot', p(
    'Der Anhang „Arbeitsmedizinische Pflicht- und Angebotsvorsorge“ hat vier Teile. Die Listen fassen die wichtigsten Anlässe zusammen; Zahlenwerte stehen in Anführungszeichen, wie im Text. Maßgeblich ist allein der amtliche Wortlaut im ' + ANH + '. Begriffe wie Feuchtarbeit, extreme Hitzebelastung oder Atemschutzgeräte der Gruppen 1 bis 3 definiert der Anhang nicht.',
    '<strong>Teil 1: Gefahrstoffe</strong>'),
    ul(['<strong>32 aufgezählte Gefahrstoffe,</strong> zum Beispiel Asbest, Benzol, Hartholzstaub, Silikogener Staub, A-Staub, E-Staub, Toluol, Xylol. Pflicht, wenn der Arbeitsplatzgrenzwert „nicht eingehalten wird“, bei krebserzeugenden oder keimzellmutagenen Stoffen der Kategorie 1A oder 1B mit nicht auszuschließender wiederholter Exposition, oder wenn der Stoff hautresorptiv ist und eine Gefährdung durch Hautkontakt nicht ausgeschlossen werden kann (Absatz 1 Nummer 1). Angebot „wenn eine Exposition nicht ausgeschlossen werden kann und der Arbeitgeber keine Pflichtvorsorge zu veranlassen hat“ (Absatz 2 Nummer 1).',
      '<strong>Feuchtarbeit:</strong> Pflicht „von regelmäßig vier Stunden oder mehr je Tag“ (Absatz 1 Nummer 2 a); Angebot „von regelmäßig mehr als zwei Stunden je Tag“ (Absatz 2 Nummer 2 e).',
      '<strong>Schweißen und Trennen von Metallen:</strong> Pflicht „bei Überschreitung einer Luftkonzentration von 3 Milligramm pro Kubikmeter Schweißrauch“ (Absatz 1 Nummer 2 b); Angebot „bei Einhaltung“ dieses Werts (Absatz 2 Nummer 2 f).',
      '<strong>Getreide- und Futtermittelstäube:</strong> Pflicht „bei Überschreitung einer Luftkonzentration von 4 Milligramm pro Kubikmeter einatembarem Staub“ (Absatz 1 Nummer 2 c); Angebot „bei Überschreitung einer Luftkonzentration von 1 Milligramm je Kubikmeter einatembarem Staub“ (Absatz 2 Nummer 2 g).',
      '<strong>Isocyanate:</strong> Pflicht, wenn „ein regelmäßiger Hautkontakt nicht ausgeschlossen werden kann oder eine Luftkonzentration von 0,05 Milligramm pro Kubikmeter überschritten wird“ (Absatz 1 Nummer 2 d); Angebot, wenn „ein Hautkontakt nicht ausgeschlossen werden kann oder eine Luftkonzentration von 0,05 Milligramm pro Kubikmeter eingehalten wird“ (Absatz 2 Nummer 2 h).',
      '<strong>Blei und anorganische Bleiverbindungen (Fassung vom 11. Mai 2026):</strong> Pflicht „bei Überschreitung einer Luftkonzentration von 15 Mikrogramm pro Kubikmeter“ (Absatz 1 Nummer 2 h); Angebot „bei Einhaltung“ dieses Werts, „insbesondere für weibliche Beschäftigte im gebärfähigen Alter“ (Absatz 2 Nummer 2 i).',
      '<strong>Mehlstaub:</strong> Pflicht „bei Überschreitung einer Mehlstaubkonzentration von 4 Milligramm pro Kubikmeter Luft“ (Absatz 1 Nummer 2 j); Angebot „bei Einhaltung“ dieses Werts (Absatz 2 Nummer 2 j).',
      '<strong>Nur Pflicht:</strong> Labortierstaub; Naturgummilatexhandschuhe „mit mehr als 30 Mikrogramm Protein je Gramm im Handschuhmaterial“; unausgehärtete Epoxidharze; Hochtemperaturwollen mit Faserstäuben der Kategorie 1A oder 1B (Absatz 1 Nummer 2 e, f, g, i).',
      '<strong>Nur Angebot:</strong> Schädlingsbekämpfung; Begasungen; bestimmte Lösemittel (unter anderem n-Hexan, Methanol, Ethanol, Dichlormethan); sonstige krebserzeugende oder keimzellmutagene Stoffe der Kategorie 1A oder 1B; sonstige atemwegs- oder hautsensibilisierende Stoffe (Absatz 2 Nummer 2 a bis d, k).']),
    p('Nachgehende Vorsorge (Absatz 3) nach Tätigkeiten mit krebserzeugenden oder keimzellmutagenen Gefahrstoffen der Kategorie 1A oder 1B, mit Blei oder anorganischen Bleiverbindungen und mit Hochtemperaturwollen. Absatz 4: Vorsorge nach Teil 1 „muss nicht veranlasst oder angeboten werden, wenn und soweit“ die bekannt gegebenen Regeln „etwas anderes bestimmen“. Diese Ausnahme steht nur in Teil 1.',
      '<strong>Teil 2: Biologische Arbeitsstoffe</strong>'),
    ul(['<strong>Gezielte Tätigkeiten:</strong> Pflicht bei Risikogruppe 4 oder einem von 39 aufgezählten Erregern, etwa Hepatitis-A-, -B- und -C-Virus, Masern, Mumps, Mycobacterium tuberculosis (Absatz 1 Nummer 1). Angebot bei Risikogruppe 3 und bei Risikogruppe 2, „es sei denn, nach der Gefährdungsbeurteilung und auf Grund der getroffenen Schutzmaßnahmen ist nicht von einer Infektionsgefährdung auszugehen“ (Absatz 2 Nummer 1 a, b).',
      '<strong>Nicht gezielte Tätigkeiten:</strong> Pflicht bei Risikogruppe 4 mit Kontaktmöglichkeit (Absatz 1 Nummer 2); außerdem in 13 Bereichen (Nummer 3 a bis m), unter anderem Labore, Einrichtungen zur medizinischen Untersuchung, Behandlung und Pflege (Hepatitis B und C bei Kontakt mit Körperflüssigkeiten), Einrichtungen zur Betreuung von Menschen, vorschulische Kinderbetreuung (Keuchhusten, Masern, Mumps, Röteln, Windpocken), Rettungsdienst, Pathologie, Kläranlagen und Kanalisation (Hepatitis A), Arbeit in Wäldern, Parks und Zoos (Borrelien; FSME in Endemiegebieten). Angebot bei Schutzstufe 3 oder 2 oder vergleichbarer Gefährdung; bei Schutzstufe 2 mit derselben Ausnahme (Absatz 2 Nummer 1 a, b).',
      '<strong>Sonstiges (nur Angebot):</strong> sensibilisierend oder toxisch wirkende Biostoffe (Absatz 2 Nummer 1 c); nach Exposition mit möglicher schwerer Infektion oder erfolgter Infektion (Nummer 2); am Ende einer Tätigkeit mit Pflichtvorsorge (Nummer 3).']),
    p('Gentechnische Arbeiten mit humanpathogenen Organismen: Absatz 1 und 2 „gelten entsprechend“ (Absatz 3). Die genaue Liste der Erreger und Bereiche lesen Sie bitte im amtlichen Text.',
      '<strong>Teil 3: Physikalische Einwirkungen</strong>'),
    ul(['<strong>Lärm</strong> (Gehörschutz bleibt unberücksichtigt): Pflicht bei den oberen Auslösewerten „Lex,8h = 85 dB(A) beziehungsweise LpC,peak = 137 dB(C) erreicht oder überschritten“ (Absatz 1 Nummer 3); Angebot bei den unteren Auslösewerten „Lex,8h = 80 dB(A) beziehungsweise LpC,peak = 135 dB(C) überschritten“ (Absatz 2 Nummer 1).',
      '<strong>Vibrationen:</strong> Pflicht, wenn die Expositionsgrenzwerte erreicht oder überschritten sind: Hand-Arm „A(8) = 5 m/s2“, Ganzkörper „A(8) = 1,15 m/s2 in X- oder Y-Richtung oder A(8) = 0,8 m/s2 in Z-Richtung“ (Absatz 1 Nummer 4). Angebot, wenn die Auslösewerte überschritten sind: Hand-Arm „A(8) = 2,5 m/s2“, Ganzkörper „A(8) = 0,5 m/s2“ (Absatz 2 Nummer 2).',
      '<strong>Künstliche optische Strahlung (inkohärent):</strong> Pflicht, wenn Expositionsgrenzwerte „überschritten werden“ (Absatz 1 Nummer 6); Angebot, wenn sie „überschritten werden können“ (Absatz 2 Nummer 3).',
      '<strong>Hitze, Kälte, Tauchen (nur Pflicht):</strong> „extremer Hitzebelastung, die zu einer besonderen Gefährdung führen können“; extreme Kälte (minus 25 Grad Celsius und kälter); Taucherarbeiten (Absatz 1 Nummer 1, 2, 5).',
      '<strong>Muskel-Skelett-Belastung (nur Angebot):</strong> „wesentlich erhöhten körperlichen Belastungen“ durch Lastenhandhabung, repetitive manuelle Tätigkeiten oder Zwangshaltungen (Absatz 2 Nummer 4).',
      '<strong>Natürliche UV-Strahlung (nur Angebot):</strong> „Tätigkeiten im Freien mit intensiver Belastung durch natürliche UV-Strahlung von regelmäßig einer Stunde oder mehr je Tag“ (Absatz 2 Nummer 5).']),
    p('<strong>Teil 4: Sonstige Tätigkeiten</strong>'),
    ul(['<strong>Atemschutz:</strong> Pflicht bei „Atemschutzgeräten der Gruppen 2 und 3“ (Absatz 1 Nummer 1); Angebot bei Atemschutzgeräten „der Gruppe 1“ (Absatz 2 Nummer 2).',
      '<strong>Tropen, Subtropen, Ausland:</strong> Pflicht bei Aufenthalten „mit besonderen klimatischen Belastungen und Infektionsgefährdungen“ (Absatz 1 Nummer 2); Angebot am Ende dieser Tätigkeit (Absatz 2 Nummer 3).',
      '<strong>Bildschirmarbeit (nur Angebot):</strong> „Tätigkeiten an Bildschirmgeräten“, mit dem Angebot einer Untersuchung der Augen und des Sehvermögens; spezielle Sehhilfen sind zur Verfügung zu stellen, wenn „normale Sehhilfen nicht geeignet sind“ (Absatz 2 Nummer 1).']),
    p('<strong>Nachtarbeit steht nicht im Anhang.</strong> Nachtarbeitnehmer haben ein eigenes Recht nach ' + Z6 + ' Absatz 3: Untersuchung „vor Beginn der Beschäftigung und danach in regelmäßigen Zeitabständen von nicht weniger als drei Jahren“, nach Vollendung des 50. Lebensjahres „in Zeitabständen von einem Jahr“. Nachtarbeitnehmer ist, wer „normalerweise Nachtarbeit in Wechselschicht zu leisten“ hat oder „Nachtarbeit an mindestens 48 Tagen im Kalenderjahr“ leistet (' + Z2 + ' Absatz 5). Das ist keine Pflichtvorsorge nach der ArbMedVV und nicht von § 10 ArbMedVV erfasst.')),
  ('Fristen und die Arbeitsmedizinischen Regeln (AMR)', p(
    '<strong>Was die Verordnung sagt.</strong> Pflicht- und Angebotsvorsorge: „vor Aufnahme der Tätigkeit und anschließend in regelmäßigen Abständen“ (§ 4 Absatz 1, § 5 Absatz 1). Eine Zahl in Monaten oder Jahren steht weder dort noch im Anhang. Den Abstand im Einzelfall nennt die Bescheinigung: „wann eine weitere arbeitsmedizinische Vorsorge aus ärztlicher Sicht angezeigt ist“ (§ 6 Absatz 3 Nummer 3). Dass die Vorsorge rechtzeitig veranlasst oder angeboten wird, verantwortet der Arbeitgeber (§ 10 Absatz 1 Nummer 1 und 4: „nicht oder nicht rechtzeitig“).',
    '<strong>AMR.</strong> Der Ausschuss für Arbeitsmedizin ermittelt Regeln, „wie die in dieser Verordnung gestellten Anforderungen insbesondere zu Inhalt und Umfang von Pflicht-, Angebots- oder Wunschvorsorge erfüllt werden können“ (' + AM9 + ' Absatz 3 Nummer 2). Das Ministerium kann sie im Gemeinsamen Ministerialblatt bekannt geben (§ 9 Absatz 4). Wer sie einhält, erfüllt nach § 3 Absatz 1 Satz 3 die Anforderungen (Vermutungswirkung). Konkrete Abstände für einzelne Anlässe dürften dort stehen; den Text konnten wir nicht lesen (baua.de gesperrt). Prüfen Sie die aktuelle AMR zu Fristen selbst, bevor Sie einen Turnus festlegen. Pauschale Fristen aus Merkblättern sind kein Gesetzestext.')),
  ('Kosten und Arbeitszeit', p(
    '<strong>Kosten.</strong> Die ArbMedVV enthält keinen eigenen Kostensatz. ' + S3 + ' Absatz 3 lautet: „Kosten für Maßnahmen nach diesem Gesetz darf der Arbeitgeber nicht den Beschäftigten auferlegen.“ Die ArbMedVV beruht auf dem ArbSchG (die Änderungsverordnung vom 11. Mai 2026 nennt § 18 Absatz 1 und 2 Nummer 4 und § 19 ArbSchG als Grundlage). Nach unserer Lesart trägt daher der Arbeitgeber die Kosten; ausdrücklich steht das für die ArbMedVV nicht im Text. Ausdrücklich geregelt ist es nur für Nachtarbeitnehmer (§ 6 Absatz 3 Satz 3 ArbZG). Bei Sehhilfen für Bildschirmarbeit sagt der Anhang „zur Verfügung zu stellen“, ohne die Kosten zu nennen. Praktisch: Klären Sie die Abrechnung vorab mit dem Arzt, damit keine Beschäftigte in Vorleistung geht.',
    '<strong>Arbeitszeit.</strong> Vorsorge „soll während der Arbeitszeit stattfinden“ (§ 3 Absatz 3 Satz 1 ArbMedVV). Wegezeiten regelt der Text nicht.')),
  ('Kleinbetriebe, Beschäftigte und DGUV Vorschrift 2', p(
    '<strong>Keine Mindestgröße.</strong> Die ArbMedVV kennt keine Ausnahme nach Betriebsgröße. Arbeitgeber sind „natürliche und juristische Personen und rechtsfähige Personengesellschaften, die Personen nach Absatz 2 beschäftigen“ (' + S2 + ' Absatz 3). Wer niemanden beschäftigt, ist danach kein Arbeitgeber.',
    '<strong>Wer Beschäftigte sind.</strong> § 2 Absatz 2 ArbSchG nennt sieben Gruppen, darunter Arbeitnehmerinnen und Arbeitnehmer, „die zu ihrer Berufsbildung Beschäftigten“ (Auszubildende), arbeitnehmerähnliche Personen, Beamte und Beschäftigte in Werkstätten für Behinderte. Teilzeit- oder Minijob-Arbeitnehmer nimmt der Text nicht aus. Leiharbeitnehmer, Praktikanten und GmbH-Geschäftsführer nennt er nicht ausdrücklich; klären Sie das im Einzelfall. Bei Biostoffen gelten auch Schüler, Studierende und weitere Personen als Beschäftigte, „sofern sie Tätigkeiten mit Biostoffen durchführen“ (§ 2 Absatz 9, § 12 BiostoffV).',
    '<strong>DGUV Vorschrift 2 (Muster).</strong> Der Unternehmer bestellt Betriebsärzte und Fachkräfte für Arbeitssicherheit schriftlich (' + V2 + ' § 2 Absatz 1). Betriebe mit bis zu 20 Beschäftigten werden nach Anlage 1 betreut, größere nach Anlage 2 (§ 2 Absatz 2 und 3); Teilzeitkräfte zählen dabei anteilig (§ 2 Absatz 5). In Anlage 1 muss der Unternehmer bei besonderen Anlässen prüfen, ob eine Betreuung nötig ist, ausdrücklich auch bei „Erforderlichkeit der Durchführung der arbeitsmedizinischen Vorsorge“. In Anlage 2 steht: „Die Durchführung der arbeitsmedizinischen Vorsorge ist nicht auf die Einsatzzeiten der Grundbetreuung anzurechnen, sondern Bestandteil des betriebsspezifischen Teils der Betreuung.“',
    '<strong>Betriebsrat.</strong> Betriebsärzte sind „mit Zustimmung des Betriebsrats zu bestellen und abzuberufen“ (' + AS9 + ' Absatz 3). Nach der Vorsorge getroffene Maßnahmen sind ihm mitzuteilen (§ 8 Absatz 2 ArbMedVV).',
    '<strong>Unterweisung.</strong> Bei Gefahrstoffen, Lärm und Vibrationen sowie Biostoffen muss die Unterweisung auch über die Voraussetzungen informieren, unter denen Beschäftigte Anspruch auf Vorsorge haben (' + G14 + ' Absatz 2; ' + L11 + ' Absatz 2 Nummer 6; ' + B14 + ' Absatz 2). Ab Überschreiten der unteren Auslösewerte für Lärm und der Auslösewerte für Vibrationen ist zudem „eine allgemeine arbeitsmedizinische Beratung“ sicherzustellen, die im Rahmen der Unterweisung erfolgen kann (§ 11 Absatz 3 LärmVibrationsArbSchV). Mehr dazu in ' + GUW + '.')),
  ('Was Behörden und Berufsgenossenschaften verlangen können', ul([
    '<strong>Arbeitsschutzbehörde des Landes (' + S22 + '):</strong> Sie kann „die zur Durchführung ihrer Überwachungsaufgabe erforderlichen Auskünfte und die Überlassung von entsprechenden Unterlagen verlangen“ (Absatz 1), zu den Betriebs- und Arbeitszeiten den Betrieb betreten, besichtigen und Einsicht in geschäftliche Unterlagen nehmen (Absatz 2) und im Einzelfall anordnen, welche Maßnahmen zu treffen sind (Absatz 3).',
    '<strong>Vorsorgekartei:</strong> Kopie „auf Anordnung“ an die Behörde (§ 3 Absatz 4 Satz 3 ArbMedVV).',
    '<strong>Besichtigungsdaten:</strong> Nach Betriebsbesichtigungen übermitteln die Landesbehörden dem Unfallversicherungsträger unter anderem die „Bewertung der Arbeitsschutzorganisation einschließlich“ der arbeitsmedizinischen Vorsorge (' + S21 + ' Absatz 3a Nummer 10 Buchstabe b). Rechnen Sie also mit Fragen dazu.',
    '<strong>Unfallversicherungsträger (' + V17 + ' und § 19):</strong> Sie überwachen die Maßnahmen zur Verhütung von Arbeitsunfällen, Berufskrankheiten und arbeitsbedingten Gesundheitsgefahren und beraten (§ 17 Absatz 1). Ihre Aufsichtspersonen dürfen unter anderem Betriebsstätten betreten, Auskünfte verlangen und „geschäftliche und betriebliche Unterlagen des Unternehmers einzusehen“, soweit die Überwachung es erfordert (' + V19 + ' Absatz 2), und Anordnungen zur Erfüllung der Unfallverhütungsvorschriften treffen (§ 19 Absatz 1).',
    '<strong>ASiG:</strong> Auskünfte an die Behörde „auf deren Verlangen“ (' + AS13 + ' Absatz 1); Besichtigung der Arbeitsstätten während der üblichen Betriebs- und Arbeitszeit (§ 13 Absatz 2 ASiG).'])),
  ('Bußgelder und Strafen', p(
    '§ 10 Absatz 1 ArbMedVV: „Ordnungswidrig im Sinne des § 25 Abs. 1 Nr. 1 des Arbeitsschutzgesetzes handelt, wer vorsätzlich oder fahrlässig“ eine der folgenden Handlungen begeht. Die Beträge stehen in ' + S25 + ' Absatz 2.'),
    ul(['„entgegen § 4 Abs. 1 eine Pflichtvorsorge nicht oder nicht rechtzeitig veranlasst“ (' + AM10 + ' Absatz 1 Nummer 1 ArbMedVV, § 25 Absatz 1 Nummer 1 ArbSchG): 5.000 Euro.',
      '„entgegen § 4 Abs. 2 eine Tätigkeit ausüben lässt“, also ohne Teilnahme an der Pflichtvorsorge (§ 10 Absatz 1 Nummer 2 ArbMedVV, § 25 Absatz 1 Nummer 1 ArbSchG): 5.000 Euro.',
      '„entgegen § 3 Absatz 4 Satz 1 Halbsatz 1 eine Vorsorgekartei nicht, nicht richtig oder nicht vollständig führt“ (§ 10 Absatz 1 Nummer 3 ArbMedVV, § 25 Absatz 1 Nummer 1 ArbSchG): 5.000 Euro.',
      '„entgegen § 5 Abs. 1 Satz 1 eine Angebotsvorsorge nicht oder nicht rechtzeitig anbietet“ (§ 10 Absatz 1 Nummer 4 ArbMedVV, § 25 Absatz 1 Nummer 1 ArbSchG): 5.000 Euro.',
      'Verstoß gegen eine vollziehbare Anordnung der Behörde nach § 22 Absatz 3 ArbSchG, als Arbeitgeber oder verantwortliche Person (§ 25 Absatz 1 Nummer 2 Buchstabe a ArbSchG): 30.000 Euro.',
      'Auskunft an die Behörde nach § 13 Absatz 1 Satz 1 ASiG nicht, nicht richtig oder nicht vollständig erteilt; Besichtigung nicht geduldet (' + AS20 + ' Absatz 1 Nummer 2 und 3): 500 Euro.',
      'Verstoß gegen eine vollziehbare Anordnung nach § 12 Absatz 1 ASiG (§ 20 Absatz 1 Nummer 1 ASiG): 25.000 Euro.']),
    p('<strong>Fahrlässigkeit.</strong> Keine dieser Bußgeldnormen unterscheidet im Höchstmaß zwischen Vorsatz und Fahrlässigkeit. Dann gilt ' + O17 + ' Absatz 2: Fahrlässiges Handeln kann „im Höchstmaß nur mit der Hälfte des angedrohten Höchstbetrages der Geldbuße geahndet werden“. Bei fahrlässigen Verstößen nach § 10 ArbMedVV sind das höchstens 2.500 Euro, bei der Anordnung nach § 25 Absatz 1 Nummer 2 Buchstabe a ArbSchG höchstens 15.000 Euro. Die Fußnote zu § 17 Absatz 2 OWiG verweist zur Nichtanwendung auf § 332 Absatz 9 Satz 1 des Versicherungsaufsichtsgesetzes; das betrifft nur Verstöße nach dem Versicherungsaufsichtsrecht, nicht den Arbeitsschutz. Die Geldbuße soll außerdem „den wirtschaftlichen Vorteil, den der Täter aus der Ordnungswidrigkeit gezogen hat, übersteigen“; reicht das Höchstmaß dafür nicht aus, „so kann es überschritten werden“ (§ 17 Absatz 4 OWiG).',
      '<strong>Nicht bußgeldbewehrt nach § 10:</strong> § 3 Absatz 1 bis 3 (Gefährdungsbeurteilung, Arzt beauftragen, Arbeitszeit, ein Termin, Trennung von der Eignungsuntersuchung), § 3 Absatz 4 Sätze 2 bis 4, § 5 Absatz 2 und 3, § 5a, § 8 sowie die Pflichten des Arztes nach §§ 6 und 7. Folgenlos sind sie trotzdem nicht: Die Behörde kann sie nach § 22 Absatz 3 ArbSchG anordnen, und dann gilt die Zeile „Anordnung“ in der Liste oben.',
      '<strong>Strafe.</strong> „Wer durch eine in Absatz 1 bezeichnete vorsätzliche Handlung Leben oder Gesundheit eines oder einer Beschäftigten gefährdet, ist nach § 26 Nr. 2 des Arbeitsschutzgesetzes strafbar“ (§ 10 Absatz 2 ArbMedVV). Die Strafe: „Freiheitsstrafe bis zu einem Jahr oder ... Geldstrafe“ (' + S26 + '). Strafbar ist nach § 26 Nummer 1 ArbSchG auch, wer einen Verstoß gegen eine vollziehbare Anordnung „beharrlich wiederholt“.',
      '<strong>DGUV Vorschrift 2.</strong> Die Muster-Fassung enthält keine Bußgeldvorschrift. Ob die Fassung Ihres Unfallversicherungsträgers eine enthält, haben wir nicht geprüft.')),
  ('Häufige Fehler', ol([
    '<strong>Pflicht und Angebot verwechseln.</strong> Ab 85 dB(A) oder 137 dB(C) reicht ein Angebot nicht; dann ist Pflichtvorsorge zu veranlassen (Teil 3 Absatz 1 Nummer 3).',
    '<strong>Arbeiten lassen, bevor die Pflichtvorsorge stattgefunden hat.</strong> Eigener Bußgeldtatbestand (§ 10 Absatz 1 Nummer 2).',
    '<strong>Keine Zuordnung in der Gefährdungsbeurteilung.</strong> Ohne Liste „Tätigkeit, Anlass, Pflicht oder Angebot“ können Sie nicht belegen, dass Sie alle Anlässe erfasst haben (§ 3 Absatz 1).',
    '<strong>Befunde verlangen.</strong> Sie bekommen nur die Bescheinigung (§ 6 Absatz 3 Nummer 3).',
    '<strong>Vorsorge und Eignungsuntersuchung vermischen,</strong> ohne dass der Arzt die Zwecke offenlegt (§ 3 Absatz 3 Satz 3).',
    '<strong>Angebot nach einem Nein nicht wiederholen</strong> (§ 5 Absatz 1 Satz 3).',
    '<strong>Die Kartei nur für Pflichtvorsorge führen.</strong> § 3 Absatz 4 gilt für jede stattgefundene Vorsorge.',
    '<strong>Nachgehende Vorsorge und ehemalige Beschäftigte vergessen</strong> (§ 5 Absatz 3).',
    '<strong>Arzt ohne Arbeitsmedizin oder Betriebsmedizin beauftragen</strong> (§ 7 Absatz 1).',
    '<strong>Grenzwerte falsch lesen.</strong> „Erreicht oder überschritten“ (Pflicht bei Lärm und Vibrationen) gegen „überschritten“ (Angebot): Genau 85 dB(A) löst die Pflicht aus, genau 80 dB(A) noch kein Angebot.',
    '<strong>Eine Frist „aus der Verordnung“ zitieren, die dort nicht steht.</strong> Die ArbMedVV nennt keine Monate oder Jahre.'])),
  ('Beispiel (erfunden): Metallbau Brandt GmbH', p(
    'Betrieb, Personen und Messwerte sind erfunden. Das Beispiel zeigt nur, wie Sie Tätigkeit, Vorsorgeart und Fundstelle zuordnen. Ihre echten Werte ergibt Ihre Gefährdungsbeurteilung.',
    'Die Firma hat 14 Beschäftigte. Die Gefährdungsbeurteilung ergibt:'),
    ul(['<strong>A. Weber, Schweißerin:</strong> Schweißrauch 4 mg/m3 (über 3). Pflicht. Fundstelle: Teil 1 Absatz 1 Nummer 2 b.',
      '<strong>B. Kaya, Schweißer:</strong> Schweißrauch 2 mg/m3 (3 eingehalten). Angebot. Fundstelle: Teil 1 Absatz 2 Nummer 2 f.',
      '<strong>C. Dietz, Schleifer:</strong> Lärm 88 dB(A). Pflicht. Fundstelle: Teil 3 Absatz 1 Nummer 3.',
      '<strong>C. Dietz, zusätzlich:</strong> Hand-Arm-Vibration 3,1 m/s2 (über 2,5, unter 5). Angebot. Fundstelle: Teil 3 Absatz 2 Nummer 2 a.',
      '<strong>D. Lang, Montage auf Dächern:</strong> Lärm 82 dB(A), Spitze unter 135 dB(C); regelmäßig 2 Stunden UV im Freien. Angebot (zwei Anlässe). Fundstelle: Teil 3 Absatz 2 Nummer 1 und Nummer 5.',
      '<strong>E. Brandt, Disposition:</strong> Bildschirmarbeit. Angebot mit Augenuntersuchung. Fundstelle: Teil 4 Absatz 2 Nummer 1.',
      '<strong>F. Ivanov, Lager:</strong> wesentlich erhöhte Belastung durch Heben und Tragen. Angebot. Fundstelle: Teil 3 Absatz 2 Nummer 4 a.',
      '<strong>G. Moreno, Lackiererin:</strong> Isocyanate, regelmäßiger Hautkontakt nicht ausgeschlossen; Atemschutz der Gruppe 2. Pflicht (zwei Anlässe). Fundstelle: Teil 1 Absatz 1 Nummer 2 d; Teil 4 Absatz 1 Nummer 1.',
      '<strong>H. Stein, Reinigung:</strong> Feuchtarbeit regelmäßig 3 Stunden je Tag. Angebot. Fundstelle: Teil 1 Absatz 2 Nummer 2 e.']),
    p('<strong>Folgerungen:</strong>'),
    ul(['A. Weber, C. Dietz und G. Moreno dürfen diese Tätigkeiten erst nach Teilnahme an der Pflichtvorsorge ausüben (§ 4 Absatz 2). Bei mehreren Anlässen ein Termin (§ 3 Absatz 3 Satz 2).',
      'B. Kaya, D. Lang, E. Brandt, F. Ivanov und H. Stein erhalten ein Angebot. Wer ablehnt, bekommt später ein neues (§ 5 Absatz 1).',
      'Die Firma beauftragt eine Ärztin mit „Arbeitsmedizin“ oder „Betriebsmedizin“ (§ 7 Absatz 1) und trägt jeden Termin in die Kartei ein.']),
    p('<strong>Vorsorgekartei, Auszug (erfunden):</strong>'),
    ul(['<strong>A. Weber:</strong> Schweißrauch, Pflicht (Teil 1 Absatz 1 Nummer 2 b). Termin: Dienstag, 19.01.2027. Nächste Vorsorge laut Bescheinigung: 16.01.2029 (erfundene Angabe der Ärztin).',
      '<strong>C. Dietz:</strong> Lärm, Pflicht, und Vibrationen, Angebot; ein Termin. Termin: Mittwoch, 20.01.2027. Nächste Vorsorge: laut Bescheinigung.',
      '<strong>B. Kaya:</strong> Schweißrauch, Angebot angenommen. Termin: Donnerstag, 21.01.2027. Nächste Vorsorge: laut Bescheinigung.']),
    p('H. Stein hat das Angebot abgelehnt. Das gehört nicht in die Kartei, denn sie erfasst nur stattgefundene Vorsorge. Halten Sie das Angebot trotzdem in einer eigenen Liste fest (Vorlage C): Das nicht oder nicht rechtzeitig gemachte Angebot ist bußgeldbewehrt (§ 10 Absatz 1 Nummer 4), und ohne Nachweis können Sie es nicht belegen.')),
  ('Vorlagen zum Kopieren', p(
    '<strong>A. Zuordnung (Teil der Gefährdungsbeurteilung).</strong> Spalten: Person und Tätigkeit; Messwert oder Einschätzung; Anlass im Anhang; Pflicht, Angebot oder keine.',
    '<strong>B. Vorsorgekartei (§ 3 Absatz 4 ArbMedVV).</strong> Spalten: Name; Anlass (Fundstelle); Termin (Datum); Nächste Vorsorge laut Bescheinigung.',
    '<strong>C. Angebotsnachweis (eigene Unterlage, keine Pflichtform).</strong> Spalten: Name und Anlass; Angebot am, wie; Angenommen oder abgelehnt; Nächstes Angebot geplant.',
    '<strong>D. Checkliste vor dem Einsatz</strong>'),
    ul(['Hat jede Tätigkeit eine Zuordnung in der Gefährdungsbeurteilung (A)?',
      'Liegt bei jeder Pflichtvorsorge die Bescheinigung vor dem Einsatz vor?',
      'Ist ein Arzt mit der richtigen Bezeichnung beauftragt und informiert (§ 3 Absatz 2, § 7 Absatz 1)?',
      'Sind mehrere Anlässe einer Person in einem Termin gebündelt (§ 3 Absatz 3)?',
      'Ist die Kartei aktuell (§ 3 Absatz 4)?',
      'Sind abgelehnte Angebote zur Wiederholung vorgemerkt (§ 5 Absatz 1)?',
      'Wurden die Beschäftigten in der Unterweisung über ihren Anspruch auf Vorsorge informiert, wo das verlangt ist (siehe den Abschnitt zu Kleinbetrieben)?'])),
  ('Wie Sie das im Alltag dokumentieren', p(
    'Eine Tabelle oder ein Formular auf dem Telefon reicht, solange jeder Eintrag die drei Angaben hat: dass, wann und aus welchem Anlass Vorsorge stattgefunden hat. Die Einträge müssen bis zum Ende des Beschäftigungsverhältnisses erreichbar bleiben, und Sie müssen dann eine Kopie aushändigen können (§ 3 Absatz 4). Wer Unterweisungen, Gefährdungsbeurteilung und Vorsorgekartei an einem Ort führt, findet bei einer Besichtigung schneller, was die Behörde sehen will. Eine Zusage zur rechtlichen Wirkung einer bestimmten Software gibt dieser Leitfaden nicht.',
    'Mit Quickler beantworten Sie die Fragen der Checkliste per WhatsApp oder Telegram, als Sprachnachricht, Text oder Foto, und bekommen das Protokoll in Ihrem eigenen Format als PDF oder Word. Was nicht gesagt wurde, erfindet Quickler nicht.')),
  ('Verwandte Leitfäden', ul([
    GGB,
    GGS,
    GVZ,
    GUW,
    GIF + ' (andere Pflicht, nicht ArbMedVV)'])),
 ],
 faq=[
  ('Was ist der Unterschied zwischen Pflicht-, Angebots- und Wunschvorsorge?', 'Pflichtvorsorge muss der Arbeitgeber veranlassen (§ 4), Angebotsvorsorge anbieten (§ 5), Wunschvorsorge auf Wunsch ermöglichen (§ 5a). Nur bei der Pflichtvorsorge ist die Teilnahme Bedingung für die Tätigkeit (§ 4 Absatz 2).'),
  ('Ist Vorsorge dasselbe wie eine Einstellungs- oder Eignungsuntersuchung?', 'Nein. Vorsorge „umfasst nicht den Nachweis der gesundheitlichen Eignung“ (§ 2 Absatz 1 Nummer 5) und soll nicht mit Eignungsuntersuchungen zusammen stattfinden; geht es nicht anders, muss der Arzt die Zwecke offenlegen (§ 3 Absatz 3 Satz 3).'),
  ('Wer bezahlt die Vorsorge?', 'Nach unserer Lesart der Arbeitgeber, weil er Kosten für Arbeitsschutzmaßnahmen nicht den Beschäftigten auferlegen darf (§ 3 Absatz 3 ArbSchG). Ausdrücklich steht die Kostenregel nur im ArbZG für Nachtarbeitnehmer.'),
  ('Muss die Vorsorge in der Arbeitszeit stattfinden?', 'Sie „soll“ in der Arbeitszeit stattfinden (§ 3 Absatz 3 Satz 1). Das ist eine Sollvorschrift ohne Bußgeld.'),
  ('Muss ich als Beschäftigte zur Pflichtvorsorge gehen?', 'Ohne Teilnahme darf Ihr Arbeitgeber Sie die Tätigkeit nicht ausüben lassen (§ 4 Absatz 2). Untersuchen lassen müssen Sie sich nicht; Untersuchungen und Biomonitoring dürfen nicht gegen Ihren Willen erfolgen (§ 6 Absatz 1 Satz 5, Absatz 2 Satz 2).'),
  ('Muss ich ein Angebot annehmen?', 'Nein. Ihr Arbeitgeber muss es aber weiter regelmäßig anbieten (§ 5 Absatz 1 Satz 3).'),
  ('Erfährt mein Arbeitgeber, was der Arzt festgestellt hat?', 'Nein, er erhält nur die Bescheinigung (dass, wann, Anlass, nächster Termin). Einen Tätigkeitswechsel aus Gründen, die nur in Ihrer Person liegen, darf der Arzt nur mit Ihrer Einwilligung melden (§ 6 Absatz 4 Satz 3). Unzureichende Schutzmaßnahmen meldet er dem Arbeitgeber ohne Einwilligung (§ 6 Absatz 4 Satz 2).'),
  ('Wie oft muss die Vorsorge stattfinden?', 'Die ArbMedVV sagt „in regelmäßigen Abständen“, ohne Zahl. Den nächsten Termin nennt die Bescheinigung. Konkrete Abstände stehen voraussichtlich in den AMR; deren Text konnten wir nicht lesen.'),
  ('Reicht meine Hausärztin?', 'Nur wenn sie die Gebietsbezeichnung „Arbeitsmedizin“ oder die Zusatzbezeichnung „Betriebsmedizin“ führen darf (§ 7 Absatz 1). Die Behörde kann im Einzelfall Ausnahmen zulassen (§ 7 Absatz 2).'),
  ('Muss ich einen Betriebsarzt bestellen, nur damit Vorsorge stattfinden kann?', 'Die ArbMedVV verlangt nur die Beauftragung eines Arztes nach § 7. Ob Sie einen Betriebsarzt bestellen müssen, richtet sich nach § 2 ASiG und der DGUV Vorschrift 2 Ihres Unfallversicherungsträgers.'),
  ('Gilt die ArbMedVV auch für Kleinstbetriebe?', 'Ja, sobald Sie Beschäftigte haben. Eine Mindestgröße gibt es nicht.'),
  ('Gelten Auszubildende und Minijobber als Beschäftigte?', 'Auszubildende ja (§ 2 Absatz 2 Nummer 2 ArbSchG). Der Text unterscheidet nicht nach Arbeitszeit oder Verdienst und nimmt Teilzeitkräfte oder Minijobber nicht aus. Leiharbeitnehmer und Praktikanten nennt er nicht ausdrücklich; klären Sie das im Einzelfall.'),
  ('Wie lange muss ich die Vorsorgekartei aufbewahren?', 'Bis zum Ende des Beschäftigungsverhältnisses, danach löschen, wenn keine andere Vorschrift etwas anderes bestimmt (§ 3 Absatz 4 Satz 2). Die ausscheidende Person erhält eine Kopie ihrer Angaben.'),
  ('Gehören Befunde in die Kartei?', 'Nein. Die Kartei enthält nur, „dass, wann und aus welchen Anlässen“ Vorsorge stattgefunden hat.'),
  ('Muss der Arbeitgeber eine Bildschirmbrille bezahlen?', 'Spezielle Sehhilfen für die Bildschirmarbeit sind „zur Verfügung zu stellen“, wenn die Vorsorge ergibt, dass sie nötig und „normale Sehhilfen nicht geeignet sind“ (Anhang Teil 4 Absatz 2 Nummer 1). Wer zahlt, sagt der Text nicht ausdrücklich.'),
  ('Gilt das auch im Homeoffice?', 'Der Anhang nennt „Tätigkeiten an Bildschirmgeräten“, ohne nach dem Arbeitsort zu unterscheiden.'),
  ('Ab wann ist bei Lärm Vorsorge nötig?', 'Angebot, wenn 80 dB(A) oder 135 dB(C) überschritten werden; Pflicht, wenn 85 dB(A) oder 137 dB(C) erreicht oder überschritten werden. Gehörschutz zählt dabei nicht.'),
  ('Gibt es Vorsorge für Nachtarbeit?', 'Nicht nach der ArbMedVV. Nachtarbeitnehmer haben nach § 6 Absatz 3 ArbZG ein eigenes Recht auf Untersuchung vor Beginn der Beschäftigung und danach im Abstand von nicht weniger als drei Jahren, ab 50 jährlich.'),
  ('Was gilt bei Atemschutz?', 'Pflicht bei Atemschutzgeräten der Gruppen 2 und 3, Angebot bei Gruppe 1 (Anhang Teil 4). Die Einteilung in Gruppen steht nicht im Anhang.'),
  ('Was gilt bei Arbeit im Freien?', 'Angebot bei intensiver natürlicher UV-Strahlung „von regelmäßig einer Stunde oder mehr je Tag“ (Teil 3 Absatz 2 Nummer 5). Bei extremer Hitzebelastung mit besonderer Gefährdung ist Pflichtvorsorge zu veranlassen (Teil 3 Absatz 1 Nummer 1). Bei Arbeit in Wäldern, Parks und Zoos kann zudem Pflichtvorsorge wegen Borrelien oder FSME greifen (Teil 2 Absatz 1 Nummer 3 m).'),
  ('Muss ich mich impfen lassen?', 'Nein. Impfungen sind bei tätigkeitsbedingt erhöhtem Infektionsrisiko anzubieten (§ 6 Absatz 2 Satz 3). Eine Impfpflicht steht nicht in der ArbMedVV.'),
  ('Was ist nachgehende Vorsorge?', 'Vorsorge nach dem Ende von Tätigkeiten mit langen Latenzzeiten, etwa mit krebserzeugenden Gefahrstoffen, Blei oder Hochtemperaturwollen (§ 5 Absatz 3, Anhang Teil 1 Absatz 3). Nach dem Ausscheiden übernimmt mit Einwilligung der Person der Unfallversicherungsträger.'),
  ('Ein Beschäftigter ist erkrankt, vielleicht wegen der Arbeit. Was nun?', 'Bieten Sie ihm unverzüglich Angebotsvorsorge an, bei Anhaltspunkten auch Kollegen mit vergleichbaren Tätigkeiten (§ 5 Absatz 2).'),
  ('Wer legt fest, welche Untersuchungen der Arzt macht?', 'Der Arzt, „nach pflichtgemäßem ärztlichen Ermessen“ (§ 6 Absatz 1 Satz 4). Der Arbeitgeber gibt ihm die nötigen Auskünfte über den Arbeitsplatz (§ 3 Absatz 2).'),
  ('Was kostet ein Verstoß?', 'Bis 5.000 Euro je Ordnungswidrigkeit nach § 10 Absatz 1 ArbMedVV, bei Fahrlässigkeit bis 2.500 Euro (§ 25 Absatz 2 ArbSchG, § 17 Absatz 2 OWiG). Bei vorsätzlicher Gefährdung von Leben oder Gesundheit droht Freiheitsstrafe bis zu einem Jahr oder Geldstrafe (§ 26 Nummer 2 ArbSchG).'),
  ('Was hat sich 2026 geändert?', 'Die Verordnung vom 11. Mai 2026 (BGBl. 2026 I Nr. 136, in Kraft „am Tag nach der Verkündung“, also am 16. Mai 2026) hat im Anhang Teil 1 die Bleiwerte neu gefasst: Pflichtvorsorge „bei Überschreitung einer Luftkonzentration von 15 Mikrogramm pro Kubikmeter“, Angebotsvorsorge bei Einhaltung dieses Werts. Sie dient der Umsetzung der Richtlinie (EU) 2024/869.'),
  ('Kann ich den Rundgang mit WhatsApp oder Telegram machen?', 'Mit Quickler beantworten Sie die Fragen der Checkliste per WhatsApp oder Telegram, als Sprachnachricht, Text oder Foto, und bekommen das Protokoll in Ihrem eigenen Format als PDF oder Word. Die Vorsorge selbst führt weiterhin der Arzt durch.'),
  ('Was kostet Quickler?', PRICE),
 ])

# Das Problem / So löst Quickler das (17 Dec 2026)
solve(GUIDE,
 ptitle='Drei Arten, keine festen Monate und eine Vorsorgekartei ohne Befunde',
 ptext='Pflichtvorsorge „muss vor Aufnahme der Tätigkeit und anschließend in regelmäßigen Abständen veranlasst werden“ (ArbMedVV § 4 Absatz 1), Angebotsvorsorge muss ebenso angeboten werden, auch nach einem Nein. Feste Fristen in Monaten oder Jahren nennt die Verordnung nicht; die Bescheinigung sagt, wann die nächste Vorsorge „aus ärztlicher Sicht angezeigt ist“. Dazu führt der Arbeitgeber eine Vorsorgekartei: dass, wann und aus welchem Anlass Vorsorge stattgefunden hat, ohne Befunde.',
 stitle='Vorsorgekartei je Person: Anlass, Art und Datum festhalten',
 s1='Bauen Sie den Check aus Ihrer Vorsorgekartei. Die Fragen je Person und Tätigkeit: Anlass aus dem Anhang der ArbMedVV, Art (Pflicht, Angebot oder Wunsch), Datum der Vorsorge, Datum der nächsten Vorsorge laut Bescheinigung, Angebot gemacht (Ja oder Nein) und Antwort.',
 s2='Senden Sie den Check an die Person, die die Kartei führt, und lassen Sie ihn sich an den Tagen wiederholen, die Sie wählen. Die Abstände richten sich nach der Bescheinigung der Ärztin oder des Arztes.',
 s3='Die Person schickt ein Foto der Vorsorgebescheinigung und sagt per Sprachnachricht, ob die Vorsorge angeboten, abgelehnt oder wahrgenommen wurde.',
 s4='Je Person stehen Anlass, Art und Daten nebeneinander, mit Foto der Bescheinigung, Absender und Zeit. Befunde gehören nicht hinein, und die Bescheinigung nennt sie dem Arbeitgeber auch nicht. Ein Nein bei „Angebot gemacht“ kann nach Ihrer Regel auf die Liste zu erledigen kommen.',
 s5='Laden Sie die Kartei als Tabelle herunter oder teilen Sie den Link, den jeder ohne Login öffnen kann, nur dort, wo es nötig ist.',
 closing='Es entscheidet nicht, wer zur Vorsorge muss, ersetzt keine Ärztin und keinen Arzt, legt keinen Turnus fest und spricht nicht für den Unfallversicherungsträger.',
)
