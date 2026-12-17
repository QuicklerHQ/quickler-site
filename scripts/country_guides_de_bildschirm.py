# German law guide: Bildschirmarbeit und Büroarbeitsplätze nach ArbStättV Anhang Nr. 6 (5 Dec 2026). Reviewed note:
# areas/website/country-notes/de-bildschirmarbeit-arbstaettv-anhang-6.md, review log de-l5-review-bildschirm.md.
# Sources as on gesetze-im-internet.de and publikationen.dguv.de on 5 Dec 2026: ArbStättV (Zuletzt geändert durch Art. 10 G v. 27.3.2024 I Nr. 109),
# ArbMedVV (Zuletzt geändert durch Art. 1 V v. 11.5.2026 I Nr. 136), ArbSchG (Zuletzt geändert durch Art. 7 G v. 22.12.2025 I Nr. 369),
# BetrVG (Zuletzt geändert durch Art. 1 G v. 19.7.2024 I Nr. 248), OWiG § 17 Abs. 2;
# DGUV Information 215-410 (Ausgabe Juli 2019), DGUV Vorschrift 1 (Musterfassung November 2013). baua.de (ASR A6, AMR 2.1, AMR 14.1): HTTP 403, nicht gelesen.
from country_guides_de_common import base, PRICE, gl, gii, ol, ul, p, a, solve, solve

AS = 'arbst_ttv_2004/'
AS1 = gii(AS + '__1.html', 'ArbStättV § 1')
AS2 = gii(AS + '__2.html', 'ArbStättV § 2')
AS3 = gii(AS + '__3.html', 'ArbStättV § 3')
AS3A = gii(AS + '__3a.html', 'ArbStättV § 3a')
AS6 = gii(AS + '__6.html', 'ArbStättV § 6')
AS9 = gii(AS + '__9.html', 'ArbStättV § 9')
ASA = gii(AS + 'anhang.html', 'ArbStättV Anhang')
AM4 = gii('arbmedvv/__4.html', 'ArbMedVV § 4')
AM5 = gii('arbmedvv/__5.html', 'ArbMedVV § 5')
AM5A = gii('arbmedvv/__5a.html', 'ArbMedVV § 5a')
AM6 = gii('arbmedvv/__6.html', 'ArbMedVV § 6')
AM10 = gii('arbmedvv/__10.html', 'ArbMedVV § 10')
AMA = gii('arbmedvv/anhang.html', 'ArbMedVV Anhang')
SC3 = gii('arbschg/__3.html', 'ArbSchG § 3')
SC5 = gii('arbschg/__5.html', 'ArbSchG § 5')
SC6 = gii('arbschg/__6.html', 'ArbSchG § 6')
SC12 = gii('arbschg/__12.html', 'ArbSchG § 12')
SC22 = gii('arbschg/__22.html', 'ArbSchG § 22')
SC25 = gii('arbschg/__25.html', 'ArbSchG § 25')
SC26 = gii('arbschg/__26.html', 'ArbSchG § 26')
O17 = gii('owig_1968/__17.html', 'OWiG § 17')
BV87 = gii('betrvg/__87.html', 'BetrVG § 87')
D215 = a('https://publikationen.dguv.de/regelwerk/dguv-informationen/409/bildschirm-und-bueroarbeitsplaetze-leitfaden-fuer-die-gestaltung', 'DGUV Information 215-410 „Bildschirm- und Büroarbeitsplätze, Leitfaden für die Gestaltung“')
DV1 = a('https://publikationen.dguv.de/regelwerk/dguv-vorschriften/2909/dguv-vorschrift-1', 'DGUV Vorschrift 1 „Grundsätze der Prävention“')
GGB = gl('gefaehrdungsbeurteilung', 'unserem Leitfaden zur Gefährdungsbeurteilung')
GUW = gl('unterweisung-arbeitsschutz', 'unserem Leitfaden zur Unterweisung')
GAV = gl('arbeitsmedizinische-vorsorge-arbmedvv', 'unserem Leitfaden zur arbeitsmedizinischen Vorsorge')
GAZ = gl('arbeitszeit-aufzeichnen-arbzg-milog', 'Arbeitszeit aufzeichnen')
GBA = gl('betriebsarzt-fachkraft-arbeitssicherheit-asig-dguv-v2', 'Betriebsarzt und Fachkraft für Arbeitssicherheit')

GUIDE = base('bildschirmarbeit-arbstaettv-anhang-6',
 title='Bildschirmarbeit und Büroarbeitsplätze (ArbStättV): Pflichten, Augenvorsorge, Telearbeit | Quickler',
 desc='Bildschirmarbeitsplatz nach ArbStättV Anhang Nr. 6: Gefährdungsbeurteilung mit Augen und Psyche, Unterweisung mindestens jährlich, Angebotsvorsorge für die Augen, Telearbeit und mobiles Arbeiten, Bußgelder. DGUV-Werte wie 500 Lux nur als Empfehlung.',
 h1='Bildschirmarbeitsplatz: Was der Arbeitgeber tun muss und was Beschäftigte verlangen können.',
 lede='Die Bildschirmarbeitsverordnung gibt es laut DGUV Information 215-410 seit dem 3. Dezember 2016 nicht mehr. Ihr Inhalt steht heute in der Arbeitsstättenverordnung (Anhang Nummer 6) und, für die Augenvorsorge, in der Verordnung zur arbeitsmedizinischen Vorsorge. Wer Beschäftigte an Bildschirmen arbeiten lässt, braucht eine dokumentierte Gefährdungsbeurteilung, die bei Bildschirmarbeit besonders Augen und Sehvermögen beachtet, eine Unterweisung vor Beginn und danach mindestens jährlich, ein Angebot der Augenvorsorge und Arbeitsplätze, die die Anforderungen des Anhangs erfüllen. Hier lesen Sie, was die Texte sagen, was nur eine Empfehlung der DGUV ist (zum Beispiel 500 Lux und 1600 x 800 mm), wie es bei Telearbeit und mobilem Arbeiten steht und welche Bußgelder die Texte nennen. Was wir nicht lesen konnten, steht ausdrücklich dabei. Dies ist ein praktischer Leitfaden, keine Rechtsberatung.',
 take=[
  'Prüfen Sie, ob Ihre Gefährdungsbeurteilung für Büro und Bildschirm die physischen und psychischen Belastungen und, bei Bildschirmarbeit, besonders Augen und Sehvermögen enthält, und ob sie dokumentiert ist, bevor die Tätigkeit beginnt.',
  'Gehen Sie jeden Bildschirmarbeitsplatz mit einer Checkliste durch (Blendung, Bildschirm, getrennte Tastatur, Software, Notebook, Platz) und halten Sie Mängel und Abhilfe schriftlich fest.',
  'Unterweisen Sie vor Aufnahme der Tätigkeit und danach mindestens jährlich, und dokumentieren Sie die Unterweisung.',
  'Bieten Sie die Angebotsvorsorge für die Augen vor Aufnahme der Tätigkeit und danach in regelmäßigen Abständen an, auch wenn jemand ablehnt, und führen Sie die Vorsorgekartei.',
  'Klären Sie für das Homeoffice, ob es ein Telearbeitsplatz im Sinne des § 2 Absatz 7 ArbStättV ist (vom Arbeitgeber fest eingerichtet, Arbeitszeit und Dauer vereinbart) oder mobiles Arbeiten, und legen Sie die Vereinbarung ab.',
  'Behandeln Sie 500 Lux, 1600 x 800 mm und die Fristen der Augenvorsorge in Monaten als Empfehlungen der DGUV Information 215-410 von 2019, nicht als Verordnungstext, und prüfen Sie, ob Ihre Quelle noch aktuell ist.'],
 panels=[
  ('Das Wichtigste in Kürze', ul([
    'Die Bildschirmarbeitsverordnung ist laut ' + D215 + ' seit dem 3. Dezember 2016 außer Kraft; ihr Inhalt steht heute in der Arbeitsstättenverordnung (' + ASA + ' Nummer 6), zusammen mit der Verordnung zur arbeitsmedizinischen Vorsorge (ArbMedVV). Die Seite gesetze-im-internet.de/bildscharbv/ lieferte bei unserem Abruf HTTP 404.',
    'Der Arbeitgeber berücksichtigt in der Gefährdungsbeurteilung „die physischen und psychischen Belastungen sowie bei Bildschirmarbeitsplätzen insbesondere die Belastungen der Augen oder die Gefährdung des Sehvermögens“ (' + AS3 + ' Absatz 1 Satz 3) und dokumentiert sie „vor Aufnahme der Tätigkeiten“ (§ 3 Absatz 3).',
    'Anhang Nummer 6 verlangt unter anderem: Unterbrechung der Bildschirmarbeit „insbesondere durch andere Tätigkeiten oder regelmäßige Erholungszeiten“, Raum für wechselnde Arbeitshaltungen, Freiheit von störenden Reflexionen und Blendungen, bei ortsgebundenen Geräten eine vom Bildschirm getrennte Tastatur, geeignete Software und keine Kontrolle der Arbeitsergebnisse ohne Wissen der Beschäftigten.',
    'Unterweisung vor Aufnahme der Tätigkeit und danach mindestens jährlich (' + AS6 + ' Absatz 4), mit arbeitsplatzspezifischen Maßnahmen „an Bildschirmgeräten“ (§ 6 Absatz 1 Nummer 4).',
    'Angebotsvorsorge für „Tätigkeiten an Bildschirmgeräten“: das Angebot einer angemessenen Untersuchung der Augen und des Sehvermögens; spezielle Sehhilfen, wenn nötig und normale nicht geeignet (' + AMA + ' Teil 4 Absatz 2 Nummer 1).',
    'Telearbeitsplätze (vom Arbeitgeber fest eingerichtet und ausgestattet, mit vereinbarter Wochenarbeitszeit und Dauer) unterliegen nur § 3 bei der erstmaligen Beurteilung, § 6 und Anhang Nummer 6, soweit sie vom Arbeitsplatz im Betrieb abweichen und soweit anwendbar (' + AS1 + ' Absatz 4). Mobiles Arbeiten unterliegt laut DGUV Information „grundsätzlich nicht der Arbeitsstättenverordnung“; es gilt das Arbeitsschutzgesetz.',
    'Zahlen wie 500 Lux oder 1600 mm x 800 mm stehen nicht im Verordnungstext, sondern als Empfehlung in der DGUV Information 215-410 (Ausgabe Juli 2019). Die gesetzliche Vermutung des § 3a Absatz 1 Satz 3 ArbStättV gilt für bekannt gemachte Arbeitsstättenregeln, nicht für DGUV Informationen.']),
   p('Stand der Texte: 5. Dezember 2026. Dies ist eine Erklärung der amtlichen Texte, keine Rechtsberatung. Was nicht gelesen oder nicht bestätigt werden konnte, wird im Text nicht als Tatsache behauptet.')),

  ('Quellen: was gelesen wurde, was nicht',
   p('Alle folgenden Texte wurden am 5. Dezember 2026 mit einfachen Abrufen von gesetze-im-internet.de und publikationen.dguv.de geladen und gelesen:'),
   ul(['Arbeitsstättenverordnung (ArbStättV), Stand: „Zuletzt geändert durch Art. 10 G v. 27.3.2024 I Nr. 109“, gelesen § 1 Absatz 4 und 5, § 2 Absatz 5 bis 7, §§ 3, 3a, 6, 9 und Anhang Nummer 6: ' + gii(AS + 'BJNR217910004.html', 'ArbStättV im Volltext'),
     'Verordnung zur arbeitsmedizinischen Vorsorge (ArbMedVV), Stand: „Zuletzt geändert durch Art. 1 V v. 11.5.2026 I Nr. 136“, gelesen §§ 2 bis 6, 10 und Anhang Teil 4 Absatz 2 Nummer 1: ' + gii('arbmedvv/BJNR276810008.html', 'ArbMedVV im Volltext'),
     'Arbeitsschutzgesetz (ArbSchG), Stand: „Zuletzt geändert durch Art. 7 G v. 22.12.2025 I Nr. 369“, gelesen §§ 3, 5, 6, 12, 22, 25, 26: ' + gii('arbschg/BJNR124610996.html', 'ArbSchG im Volltext'),
     'Gesetz über Ordnungswidrigkeiten (OWiG), gelesen § 17 Absatz 2: ' + O17,
     'Betriebsverfassungsgesetz (BetrVG), Stand: „Zuletzt geändert durch Art. 1 G v. 19.7.2024 I Nr. 248“, gelesen § 87 Absatz 1: ' + BV87,
     D215 + ', Ausgabe Juli 2019 (96 Seiten, früher BGI 650; im DGUV-Katalog am 5. Dezember 2026 weiter lieferbar, Ausgabedatum 2019.07), das PDF vollständig gelesen.',
     DV1 + ', Musterfassung November 2013, gelesen §§ 2, 4, 32 und Anlage 1. Verbindlich ist die Fassung Ihres Unfallversicherungsträgers.']),
   p('<strong>Nicht gelesen:</strong> Die Arbeitsstättenregel ASR A6 „Bildschirmarbeit“ und die Arbeitsmedizinischen Regeln AMR 2.1 und AMR 14.1 liegen auf der Seite der Bundesanstalt für Arbeitsschutz und Arbeitsmedizin. Diese Seite antwortet unserem Server mit HTTP 403; wir haben das nicht umgangen und verlinken sie deshalb nicht. Diese Regeln sind daher nicht gelesen. Ob und mit welchem Inhalt eine ASR A6 bekannt gemacht ist, ist hier nicht bestätigt.'),
   p('Auch den Wortlaut der Aufhebung der Bildschirmarbeitsverordnung im Bundesgesetzblatt haben wir nicht gelesen: Das Archiv nennt die „Verordnung zur Änderung von Arbeitsschutzverordnungen“, BGBl. I 2016 Nr. 56 vom 02.12.2016, Seite 2681, das PDF lieferte aber HTTP 403. Das Datum 3. Dezember 2016 steht deshalb hier nur nach der DGUV Information 215-410. Die DGUV Vorschrift 1 nennt in Anlage 1 der Musterfassung vom November 2013 die Bildschirmarbeitsverordnung noch in ihrer Liste staatlicher Vorschriften; das zeigt, dass Musterfassungen veraltet sein können.')),

  ('Was ist ein Bildschirmarbeitsplatz?',
   p('Die Begriffe stehen in ' + AS2 + ' ArbStättV:'),
   ul(['„Bildschirmarbeitsplätze sind Arbeitsplätze, die sich in Arbeitsräumen befinden und die mit Bildschirmgeräten und sonstigen Arbeitsmitteln ausgestattet sind.“ (§ 2 Absatz 5)',
       '„Bildschirmgeräte sind Funktionseinheiten, zu denen insbesondere Bildschirme zur Darstellung von visuellen Informationen, Einrichtungen zur Datenein- und -ausgabe, sonstige Steuerungs- und Kommunikationseinheiten (Rechner) sowie eine Software zur Steuerung und Umsetzung der Arbeitsaufgabe gehören.“ (§ 2 Absatz 6)']),
   p('Zu einem Bildschirmgerät gehört nach dieser Definition auch die Software. Das ist für die Praxis wichtig, weil Anhang Nummer 6.5 eigene Anforderungen an Software stellt (siehe unten).'),
   p('<strong>Wofür Anhang Nummer 6 nicht gilt</strong> (' + AS1 + ' Absatz 5):'),
   ol(['„Bedienerplätze von Maschinen oder Fahrerplätze von Fahrzeugen mit Bildschirmgeräten“,',
       '„tragbare Bildschirmgeräte für die ortsveränderliche Verwendung, die nicht regelmäßig an einem Arbeitsplatz verwendet werden“,',
       '„Rechenmaschinen, Registrierkassen oder andere Arbeitsmittel mit einer kleinen Daten- oder Messwertanzeigevorrichtung, die zur unmittelbaren Benutzung des Arbeitsmittels erforderlich ist“,',
       '„Schreibmaschinen klassischer Bauart mit einem Display“.']),
   p('Als tragbare Geräte nennt die DGUV Information 215-410 „zum Beispiel“ Notebooks und Tablets (Abschnitt 1, Fußnote). Entscheidend ist die zweite Ausnahme: Sie betrifft tragbare Geräte, die nicht regelmäßig an einem Arbeitsplatz verwendet werden. Wer sein Notebook jeden Tag am selben Schreibtisch nutzt, fällt nicht unter diese Ausnahme; für ihn gelten die Nummern 6.4 und 6.1 (siehe unten).')),

  ('Gefährdungsbeurteilung: Augen, Körper, Psyche',
   p('„Bei der Gefährdungsbeurteilung hat er die physischen und psychischen Belastungen sowie bei Bildschirmarbeitsplätzen insbesondere die Belastungen der Augen oder die Gefährdung des Sehvermögens der Beschäftigten zu berücksichtigen.“ (' + AS3 + ' Absatz 1 Satz 3)'),
   p('„Der Arbeitgeber hat die Gefährdungsbeurteilung vor Aufnahme der Tätigkeiten zu dokumentieren. In der Dokumentation ist anzugeben, welche Gefährdungen am Arbeitsplatz auftreten können und welche Maßnahmen nach Absatz 1 Satz 4 durchgeführt werden müssen.“ (§ 3 Absatz 3)'),
   p('Zur Fachkunde: „Der Arbeitgeber hat sicherzustellen, dass die Gefährdungsbeurteilung fachkundig durchgeführt wird. Verfügt der Arbeitgeber nicht selbst über die entsprechenden Kenntnisse, hat er sich fachkundig beraten zu lassen.“ (§ 3 Absatz 2)'),
   p('Allgemein gilt außerdem ' + SC5 + ' ArbSchG. Eine Gefährdung kann sich danach unter anderem aus der Gestaltung des Arbeitsplatzes, der Arbeitsmittel und der Arbeitszeit sowie aus „psychische[n] Belastungen bei der Arbeit“ ergeben (§ 5 Absatz 3 Nummer 1, 3, 4 und 6). Bei gleichartigen Arbeitsbedingungen reicht die Beurteilung eines Arbeitsplatzes (§ 5 Absatz 2 Satz 2). Zu den Unterlagen siehe ' + SC6 + ' Absatz 1. Mehr zur Gefährdungsbeurteilung im Allgemeinen lesen Sie in ' + GGB + '.'),
   p('<strong>Welche Methode?</strong> Nach der DGUV Information 215-410 (Abschnitt 4.2, Empfehlung) gilt: „Eine rechtlich verbindliche Methode zur Durchführung einer Gefährdungsbeurteilung ist nicht vorgegeben.“ „Häufig genügt ein Soll-Ist-Vergleich zwischen den Arbeitsbedingungen durch eine Inaugenscheinnahme vor Ort und den Anforderungen aus dem Vorschriften- und Regelwerk“, nach der DGUV Information zum Beispiel mithilfe einer Checkliste.'),
   p('<strong>Wann wiederholen?</strong> Die Beurteilung „ist in regelmäßigen Zeitabständen zu wiederholen“, ebenso bei wesentlichen Änderungen (neue Arbeitsmittel, auch Software, Umgestaltung von Arbeitsplatz und Arbeitsumgebung) und bei Beschwerden, die auf die Bildschirmarbeit zurückgeführt werden können. Diese Wiederholungsanlässe stammen aus der DGUV Information, nicht aus § 3 ArbStättV. Sie sind eine Empfehlung, aber eine, die sich in der Praxis leicht umsetzen lässt: Wer jeden Neukauf eines Bildschirms und jede Umräumung kurz in der Beurteilung vermerkt, hat die Anlässe im Griff.'),
   p('<strong>Psychische Belastung:</strong> Das Gesetz nennt sie ausdrücklich, aber sie ist ein eigenes Thema mit eigener Methodik. Die Gefährdungsbeurteilung psychischer Belastung behandeln wir hier nicht; sie braucht eine eigene Darstellung.')),

  ('Die Anforderungen aus Anhang Nummer 6 im Überblick',
   p('Anhang Nummer 6 ArbStättV („Maßnahmen zur Gestaltung von Bildschirmarbeitsplätzen“) wurde Wort für Wort gelesen. Die folgende Übersicht gibt eine Auswahl, mit Wortlaut dort, wo er belegt ist, und der Fundstelle in Klammern. Sie ersetzt den Text nicht.'),
   p('<strong>Nummer 6.1: Allgemeines</strong>'),
   ul(['<strong>Grundsatz</strong> (6.1 Absatz 1): Bildschirmarbeitsplätze sind „so einzurichten und zu betreiben, dass die Sicherheit und der Schutz der Gesundheit der Beschäftigten gewährleistet sind“; die Grundsätze der Ergonomie sind anzuwenden.',
       '<strong>Unterbrechung</strong> (6.1 Absatz 2): Die Tätigkeiten an Bildschirmgeräten müssen „insbesondere durch andere Tätigkeiten oder regelmäßige Erholungszeiten unterbrochen“ werden.',
       '<strong>Raum</strong> (6.1 Absatz 3): „Für die Beschäftigten ist ausreichend Raum für wechselnde Arbeitshaltungen und -bewegungen vorzusehen.“',
       '<strong>Blendung</strong> (6.1 Absatz 4 und 5): Oberflächen „frei von störenden Reflexionen und Blendungen“; Tische reflexionsarm.',
       '<strong>Arbeitsfläche</strong> (6.1 Absatz 6): Eingabemittel variabel anordnen; „Die Arbeitsfläche vor der Tastatur muss ein Auflegen der Handballen ermöglichen.“',
       '<strong>Fußstütze und Manuskripthalter</strong> (6.1 Absatz 7): „Auf Wunsch der Beschäftigten hat der Arbeitgeber eine Fußstütze und einen Manuskripthalter zur Verfügung zu stellen, wenn eine ergonomisch günstige Arbeitshaltung auf andere Art und Weise nicht erreicht werden kann.“',
       '<strong>Beleuchtung</strong> (6.1 Absatz 8): „Die Beleuchtung muss der Art der Arbeitsaufgabe entsprechen und an das Sehvermögen der Beschäftigten angepasst sein“; angemessener Kontrast. Einen Zahlenwert nennt der Text nicht.',
       '<strong>Mehrere Bildschirme</strong> (6.1 Absatz 9): Sie „müssen ergonomisch angeordnet sein“; Eingabegeräte müssen eindeutig zuordenbar sein.',
       '<strong>Wärme</strong> (6.1 Absatz 10): „Die Arbeitsmittel dürfen nicht zu einer erhöhten, gesundheitlich unzuträglichen Wärmebelastung am Arbeitsplatz führen.“']),
   p('<strong>Nummer 6.2 und 6.3: Bildschirm und Tastatur</strong>'),
   ul(['<strong>Bildschirm</strong> (6.2 Absatz 1 bis 3): „Die Zeichengröße und der Zeilenabstand müssen auf dem Bildschirm individuell eingestellt werden können.“ „Das auf dem Bildschirm dargestellte Bild muss flimmerfrei sein.“ Helligkeit und Kontrast müssen einfach einstellbar sein.',
       '<strong>Ortsgebundener Bildschirm</strong> (6.3 Absatz 1): „frei und leicht dreh- und neigbar“ und reflexionsarm.',
       '<strong>Ortsgebundene Tastatur</strong> (6.3 Absatz 2): Sie muss eine „vom Bildschirm getrennte Einheit“ sein, neigbar und reflexionsarm. Diese Nummer gilt für die ortsgebundene Verwendung.']),
   p('<strong>Nummer 6.4: Tragbare Bildschirmgeräte</strong>'),
   ul(['Tragbare Geräte „ohne Trennung zwischen Bildschirm und externem Eingabemittel“, insbesondere Geräte ohne Tastatur, „dürfen nur an Arbeitsplätzen betrieben werden, an denen die Geräte nur kurzzeitig verwendet werden oder an denen die Arbeitsaufgaben mit keinen anderen Bildschirmgeräten ausgeführt werden können“ (6.4 Absatz 3). Beide Alternativen gelten, nicht nur die erste.',
       '„Werden tragbare Bildschirmgeräte ortsgebunden an Arbeitsplätzen verwendet, gelten zusätzlich die Anforderungen nach Nummer 6.1.“ (6.4 Absatz 5)']),
   p('<strong>Nummer 6.5: Software und Kontrolle</strong>'),
   ul(['<strong>Software</strong> (6.5 Absatz 1 bis 4): Der Arbeitgeber hat „insbesondere geeignete Softwaresysteme bereitzustellen“; die Software muss anpassbar sein, und die Dialogabläufe müssen beeinflussbar sein.',
       '<strong>Leistungskontrolle</strong> (6.5 Absatz 5): „Eine Kontrolle der Arbeit hinsichtlich der qualitativen oder quantitativen Ergebnisse darf ohne Wissen der Beschäftigten nicht durchgeführt werden.“']),
   p('<strong>Wichtig zur Rechtswirkung:</strong> Die Zahlen, die in der Praxis oft genannt werden (500 Lux, Tischfläche 1600 mm x 800 mm, Sehabstand), stehen nicht im Verordnungstext, sondern in der DGUV Information 215-410 (siehe unten). Rechtlich gilt: Der Arbeitgeber hat die vom Bundesarbeitsministerium „nach § 7 Absatz 4 bekannt gemachten Regeln und Erkenntnisse zu berücksichtigen“; „Bei Einhaltung der bekannt gemachten Regeln ist davon auszugehen, dass die in dieser Verordnung gestellten Anforderungen diesbezüglich erfüllt sind“ (' + AS3A + ' Absatz 1 Satz 2 und 3). Diese Vermutung gilt für die Arbeitsstättenregeln (ASR), nicht für DGUV Informationen. Ob eine ASR A6 „Bildschirmarbeit“ bekannt gemacht ist und was sie verlangt, konnten wir nicht lesen (siehe Quellen); das ist nicht bestätigt.')),

  ('Arbeitsorganisation und Pausen',
   p('Die Verordnung verlangt in Nummer 6.1 Absatz 2, dass die Tätigkeit an Bildschirmgeräten „insbesondere durch andere Tätigkeiten oder regelmäßige Erholungszeiten unterbrochen“ wird. Eine Mindestdauer oder eine Zahl von Minuten nennt der Text nicht. Das Wort „insbesondere“ zeigt, dass andere Tätigkeiten und Erholungszeiten die genannten Beispiele für eine Unterbrechung sind.'),
   p('Die DGUV Information 215-410 (Abschnitt 6, Empfehlung) sagt dazu: „Mehrere kürzere Erholungszeiten haben einen höheren Erholungseffekt als wenige längere Erholungszeiten gleicher Gesamtdauer.“ Und: „Das Zusammenziehen oder das Aufsparen von Erholungszeiten zur Verkürzung der täglichen Gesamtarbeitszeit hat keinen Erholungseffekt und ist deshalb ungeeignet.“ Auch die DGUV nennt an der gelesenen Stelle keine feste Zahl an Minuten.'),
   p('Für die Praxis heißt das: Dokumentieren Sie in der Gefährdungsbeurteilung, wie Ihre Beschäftigten ihre Bildschirmarbeit unterbrechen, zum Beispiel durch Telefonate, Ablage, Besprechungen oder Wege, und ob das für alle Rollen gilt. Wer den ganzen Tag ohne Unterbrechung am Bildschirm sitzt, etwa bei reiner Dateneingabe, braucht eine andere Lösung als jemand, dessen Tag ohnehin abwechslungsreich ist. Die Arbeitszeitvorschriften zu gesetzlichen Ruhepausen sind ein anderes Thema; dazu lesen Sie ' + GAZ + '.')),

  ('Praxiswerte aus der DGUV Information 215-410 (Empfehlungen, kein Gesetz)',
   p('Die ' + D215 + ' sagt von sich: „Die Unternehmen können bei Beachtung der hier wiedergegebenen Informationen davon ausgehen, dass die Anforderungen und Schutzziele der Arbeitsstättenverordnung in Bezug auf Bildschirmarbeit eingehalten beziehungsweise erreicht ... werden.“ Das ist die Aussage der DGUV, keine gesetzliche Vermutung (siehe § 3a Absatz 1 Satz 3 ArbStättV oben). Die Ausgabe ist von 2019. Einige Beispiele:'),
   ul(['<strong>Beleuchtung</strong> (Abschnitt 8.4.2): „Ein ausreichendes Beleuchtungsniveau erfordert am Arbeitsplatz einen Mindestwert der Beleuchtungsstärke von 500 Lux“, im Umgebungsbereich 300 Lux. Das ist eine Empfehlung der DGUV, nicht Verordnungstext.',
       '<strong>Arbeitsfläche</strong> (Abschnitt 8.3.1): „Ausreichend groß ist eine Arbeitsfläche, wenn ihre Maße mindestens 1600 mm x 800 mm (Breite x Tiefe) betragen“. Ausnahme nach derselben Stelle: Bei nur einem Bildschirmgerät, wenig Schriftgut und ohne wechselnde Tätigkeiten kann die Breite „ausnahmsweise“ bis auf 1200 mm verringert werden; die nutzbare Fläche muss mindestens 0,96 m² betragen. Auch das ist eine Empfehlung der DGUV, nicht Verordnungstext.',
       '<strong>Tischhöhe</strong> (Abschnitt 8.3.1, Abbildung 30): Verstellbare Tische sind „Gut anpassbar für wechselnde Benutzer“, feste Tische im Sitzen „Bedingt anpassbar“. Eine Pflicht zum höhenverstellbaren Tisch steht weder in der Verordnung noch in der gelesenen Stelle.',
       '<strong>Notebooks</strong> (Abschnitt 2): Notebooks und Tablets, die die Anforderungen der Information nicht erfüllen, „insbesondere bezüglich der Tastaturausführung, der Trennung der Tastatur vom Bildschirm“, sind „nicht für die regelmäßige Benutzung an einem Büroarbeitsplatz geeignet“. Abhilfe schafft zum Beispiel eine externe Tastatur, eine Maus und gegebenenfalls ein zusätzlicher Bildschirm über eine Dockingstation.',
       '<strong>Pausen</strong> (Abschnitt 6): mehrere kürzere statt weniger langer Erholungszeiten; eine feste Zahl an Minuten nennt die gelesene Stelle nicht.',
       '<strong>Sehabstand bei mobiler Arbeit</strong> (Abschnitt 9): „circa 500 mm bis 600 mm“.']),
   p('Behandeln Sie diese Werte als gute Orientierung für Ihre Checkliste, aber schreiben Sie in Ihre Unterlagen „Empfehlung DGUV Information 215-410, Ausgabe 2019“ und nicht „gesetzlich vorgeschrieben“. Wer darunter liegt, verstößt damit nicht automatisch gegen die Verordnung; er sollte aber begründen können, warum der Arbeitsplatz trotzdem sicher und gesundheitsgerecht ist. Ob die Zahlen der Ausgabe von 2019 heute noch dem Stand entsprechen, ist nicht bestätigt; die Information ist im Katalog weiter lieferbar.')),

  ('Unterweisung',
   p('Nach ' + AS6 + ' Absatz 1 ArbStättV erfolgen Information und Unterweisung anhand der Gefährdungsbeurteilung, auch zu „arbeitsplatzspezifische[n] Maßnahmen, insbesondere bei Tätigkeiten auf Baustellen oder an Bildschirmgeräten“ (§ 6 Absatz 1 Nummer 4).'),
   p('„Die Unterweisungen müssen vor Aufnahme der Tätigkeit stattfinden. Danach sind sie mindestens jährlich zu wiederholen.“ (§ 6 Absatz 4 Satz 1 und 2) Eine unverzügliche Wiederholung ist nötig, wenn sich Tätigkeiten, Arbeitsorganisation, Verfahren oder Einrichtungen wesentlich verändern und das mit zusätzlichen Gefährdungen verbunden ist (§ 6 Absatz 4 Satz 4). Die Unterweisung findet während der Arbeitszeit statt (' + SC12 + ' Absatz 1 Satz 1).'),
   p('<strong>Dokumentation:</strong> § 6 ArbStättV sagt dazu nichts. Die ' + DV1 + ' (Musterfassung) verlangt in § 4 Absatz 1: „die Unterweisung muss erforderlichenfalls wiederholt werden, mindestens aber einmal jährlich erfolgen; sie muss dokumentiert werden.“ Die DGUV Information 215-410 (Abschnitt 5.1) wiederholt: „Die Unterweisung ist zu dokumentieren.“ Verbindlich ist die Fassung der DGUV Vorschrift 1 Ihres Unfallversicherungsträgers; gelesen wurde die Musterfassung.'),
   p('<strong>Inhalte</strong> laut DGUV Information (Empfehlung): die richtige Einstellung von Stuhl und gegebenenfalls Tisch, die Anordnung der Arbeitsmittel und der Umgang mit der eingesetzten Software. Allgemeines zur Unterweisung finden Sie in ' + GUW + '.')),

  ('Augenvorsorge nach ArbMedVV',
   p('Für „Tätigkeiten an Bildschirmgeräten“ sieht der Anhang der ArbMedVV (Teil 4 Absatz 2 Nummer 1) eine Angebotsvorsorge vor. Der Wortlaut: „Die Angebotsvorsorge enthält das Angebot auf eine angemessene Untersuchung der Augen und des Sehvermögens. Erweist sich auf Grund der Angebotsvorsorge eine augenärztliche Untersuchung als erforderlich, so ist diese zu ermöglichen. § 5 Abs. 2 gilt entsprechend für Sehbeschwerden. Den Beschäftigten sind im erforderlichen Umfang spezielle Sehhilfen für ihre Arbeit an Bildschirmgeräten zur Verfügung zu stellen, wenn Ergebnis der Angebotsvorsorge ist, dass spezielle Sehhilfen notwendig und normale Sehhilfen nicht geeignet sind“.'),
   p('Der Verweis auf § 5 Absatz 2 bedeutet: Erfährt der Arbeitgeber von Sehbeschwerden, die mit der Tätigkeit zusammenhängen können, bietet er „unverzüglich“ Angebotsvorsorge an, auch Beschäftigten mit vergleichbaren Tätigkeiten, wenn Anhaltspunkte für eine Gefährdung bestehen.'),
   p('<strong>Wann anbieten?</strong> „Angebotsvorsorge muss vor Aufnahme der Tätigkeit und anschließend in regelmäßigen Abständen angeboten werden. Das Ausschlagen eines Angebots entbindet den Arbeitgeber nicht von der Verpflichtung, weiter regelmäßig Angebotsvorsorge anzubieten.“ (' + AM5 + ' Absatz 1 Satz 2 und 3) Die Vorsorgebescheinigung nennt, „wann eine weitere arbeitsmedizinische Vorsorge aus ärztlicher Sicht angezeigt ist“ (' + AM6 + ' Absatz 3 Nummer 3). Zur Vorsorgekartei siehe § 3 Absatz 4 ArbMedVV. Eine Wunschvorsorge ist auf Wunsch regelmäßig zu ermöglichen, es sei denn, nach der Beurteilung der Arbeitsbedingungen und den getroffenen Schutzmaßnahmen ist nicht mit einem Gesundheitsschaden zu rechnen (' + AM5A + ').'),
   p('<strong>Fristen in Monaten:</strong> Sie stehen nicht in der Verordnung. Die DGUV Information 215-410 (Ausgabe 2019, Abschnitt 7) gibt sie unter Verweis auf die AMR 2.1 so an: „Die erste Vorsorge erfolgt nach der Arbeitsmedizinischen Regel 2.1 ... innerhalb von drei Monaten vor Aufnahme der Tätigkeit. Die zweite Vorsorge muss innerhalb von 12 Monaten nach Aufnahme einer Tätigkeit am Bildschirm, jede weitere Vorsorge spätestens 36 Monate nach der vorausgegangenen Vorsorge angeboten werden.“ Die AMR 2.1 selbst haben wir nicht gelesen (HTTP 403); ob sie heute noch so lautet, ist nicht bestätigt. Lesen Sie die Regel im Original, bevor Sie Ihre Fristen festlegen.'),
   p('<strong>Kosten:</strong> Die ArbMedVV hat keinen eigenen Kostensatz. Nach § 3 Absatz 3 ArbSchG gilt: „Kosten für Maßnahmen nach diesem Gesetz darf der Arbeitgeber nicht den Beschäftigten auferlegen.“ Die DGUV Information sagt ausdrücklich: „Die Kosten für die arbeitsmedizinische Vorsorge trägt der Arbeitgeber“, und: „Auch die Kosten für spezielle Sehhilfen hat der Arbeitgeber im erforderlichen Umfang zu übernehmen.“ (Abschnitt 7)'),
   p('<strong>Teilnahme:</strong> Nur bei Pflichtvorsorge knüpft die ArbMedVV die Tätigkeit an die Teilnahme (' + AM4 + ' Absatz 2). Für die Angebotsvorsorge gibt es keine solche Regel; die Beschäftigten können ablehnen. Untersuchungen dürfen „nicht gegen den Willen des oder der Beschäftigten durchgeführt werden“ (§ 6 Absatz 1 Satz 5). Mehr zur arbeitsmedizinischen Vorsorge insgesamt lesen Sie in ' + GAV + '.')),

  ('Telearbeit und mobiles Arbeiten',
   p('<strong>Telearbeitsplatz.</strong> „Telearbeitsplätze sind vom Arbeitgeber fest eingerichtete Bildschirmarbeitsplätze im Privatbereich der Beschäftigten, für die der Arbeitgeber eine mit den Beschäftigten vereinbarte wöchentliche Arbeitszeit und die Dauer der Einrichtung festgelegt hat.“ (' + AS2 + ' Absatz 7 Satz 1) Ein Telearbeitsplatz ist erst eingerichtet, wenn die Bedingungen arbeitsvertraglich oder in einer Vereinbarung festgelegt sind und die benötigte Ausstattung (Mobiliar, Arbeitsmittel, Kommunikationseinrichtungen) vom Arbeitgeber oder einer von ihm beauftragten Person bereitgestellt und installiert ist (Satz 2).'),
   p('Für Telearbeitsplätze gelten nur: § 3 „bei der erstmaligen Beurteilung der Arbeitsbedingungen und des Arbeitsplatzes“ sowie § 6 und Anhang Nummer 6, diese beiden „soweit der Arbeitsplatz von dem im Betrieb abweicht“. Alle drei gelten nur, soweit die Anforderungen „unter Beachtung der Eigenart von Telearbeitsplätzen“ anwendbar sind (' + AS1 + ' Absatz 4).'),
   p('<strong>Mobiles Arbeiten.</strong> Die DGUV Information sagt: „Mobiles Arbeiten zeichnet sich dadurch aus, dass es weder an das Büro, noch an den häuslichen Arbeitsplatz (z. B. Telearbeitsplatz) gebunden ist.“ „Mobiles Arbeiten unterliegt grundsätzlich nicht der Arbeitsstättenverordnung.“ (Abschnitt 2) „Die Beurteilung der Arbeitsbedingungen für mobiles Arbeiten unterliegt den Vorgaben des Arbeitsschutzgesetzes.“ (Abschnitt 9) Beispiele für Maßnahmen dort: sichere und ergonomische Arbeitsmittel bereitstellen, eine spezielle Unterweisung durchführen und Umgebungsbedingungen benennen, unter denen keine mobile Arbeit verrichtet werden darf.'),
   p('Die Angebotsvorsorge nach ArbMedVV nennt „Tätigkeiten an Bildschirmgeräten“, ohne nach dem Arbeitsort zu unterscheiden. Die Pflicht, Vorsorge anzubieten, hängt also nach dem Wortlaut nicht davon ab, ob die Person im Büro, im Telearbeitsplatz oder unterwegs arbeitet.'),
   p('<strong>Betriebsrat.</strong> Die „Ausgestaltung von mobiler Arbeit, die mittels Informations- und Kommunikationstechnik erbracht wird“, ist mitbestimmungspflichtig (' + BV87 + ' Absatz 1 Nummer 14). Ob für mobile Arbeit im Einzelfall mehr gilt, wurde nicht geprüft.'),
   p('Praktisch bedeutet das: Entscheiden Sie für jede Person im Homeoffice, ob ein Telearbeitsplatz im Sinne des Gesetzes vorliegt. Wenn Sie den Arbeitsplatz fest einrichten und ausstatten und Arbeitszeit und Dauer vereinbaren, ist er einer; dann beurteilen Sie ihn erstmalig und unterweisen. Fehlt eine dieser Voraussetzungen, ist es kein Telearbeitsplatz im Sinne der ArbStättV; dann gilt das Arbeitsschutzgesetz mit seiner Gefährdungsbeurteilung, wie die DGUV Information es für mobiles Arbeiten beschreibt.')),

  ('Beispiel, von uns erstellt, kein amtliches Muster: Planungsbüro Muster',
   p('Der Betrieb ist erfunden („Planungsbüro Muster“, 9 Bildschirmarbeitsplätze, davon 1 Telearbeitsplatz). Alle Angaben sind angenommen. Daten und Wochentage wurden mit einem Skript geprüft. Es ist kein amtliches Muster und kein Formular einer Behörde.'),
   p('<strong>Rundgang-Blatt je Arbeitsplatz (Auszug)</strong>'),
   ul(['Bildschirm reflexionsarm, Zeichengröße einstellbar: ja/nein',
       'Tastatur getrennt vom Bildschirm: ja/nein',
       'Tischfläche mindestens 1600 mm x 800 mm (Empfehlung DGUV 215-410, gemessen am Platz): Maß eintragen',
       'Beleuchtung am Platz mindestens 500 Lux (Empfehlung DGUV 215-410, gemessen mit Luxmeter): Messwert und Messdatum eintragen',
       'Blendung: ja/nein',
       'Fußstütze auf Wunsch gestellt: ja/nein (Anhang 6.1 Absatz 7)',
       'Notebook mit externer Tastatur und Bildschirm (Empfehlung DGUV 215-410): ja/nein',
       'Software anpassbar: ja/nein',
       'Beschwerden gemeldet: ja/nein']),
   p('<strong>Augenvorsorge einer neuen Kollegin (angenommen)</strong>'),
   ul(['Beginn der Tätigkeit: Montag, 2. Februar 2026.',
       'Erstes Angebot: innerhalb von drei Monaten davor, zum Beispiel Dienstag, 13. Januar 2026.',
       'Zweites Angebot: innerhalb von 12 Monaten nach Aufnahme, also bis zum 2. Februar 2027 (Dienstag); angenommen wahrgenommen am Dienstag, 19. Januar 2027.',
       'Weiteres Angebot spätestens 36 Monate nach der vorausgegangenen Vorsorge: 19. Januar 2030 (laut Kalender ein Samstag; der Betrieb plant einen Termin davor).']),
   p('Die Fristen stammen aus der DGUV Information 215-410 (nach AMR 2.1, nicht im Original gelesen). Das Beispiel zeigt die Rechnung, nicht Ihre Fristen: Ihre Fristen hängen von der Regel ab, die Sie im Original gelesen haben.'),
   p('<strong>Unterweisung</strong>'),
   p('Vor Aufnahme der Tätigkeit, danach mindestens jährlich (§ 6 Absatz 4 ArbStättV). Inhalte: Einstellung von Stuhl und Tisch, Bildschirmabstand, Pausen, Software, Meldung von Beschwerden. Dokumentiert, denn die DGUV Vorschrift 1 § 4 Absatz 1 verlangt: „sie muss dokumentiert werden“.'),
   p('<strong>Telearbeitsplatz</strong>'),
   p('Die Ausstattung (Tisch, Stuhl, Bildschirm) wird vom Betrieb gestellt und installiert, wöchentliche Arbeitszeit und Dauer sind vereinbart. Dann liegt ein „Telearbeitsplatz“ im Sinne von § 2 Absatz 7 vor. Sonst liegt kein Telearbeitsplatz vor, und es gilt das Arbeitsschutzgesetz.')),

  ('Pflicht, Vermutung, Empfehlung: drei Stufen auseinanderhalten',
   p('Bei Bildschirmarbeit werden drei Arten von Aussagen oft vermischt. Für Ihre Unterlagen lohnt es sich, sie zu trennen:'),
   ol(['<strong>Pflicht aus dem Text.</strong> Was in der ArbStättV (einschließlich Anhang Nummer 6), der ArbMedVV oder dem Arbeitsschutzgesetz steht, ist verbindlich. Beispiele: Gefährdungsbeurteilung mit Augen und Psyche, Unterweisung vor Aufnahme und mindestens jährlich, Angebot der Augenvorsorge, getrennte Tastatur bei ortsgebundener Nutzung, keine heimliche Leistungskontrolle. Dazu zählt auch, dass „Beleuchtung“ der Aufgabe entsprechen und an das Sehvermögen angepasst sein muss; ein Zahlenwert steht dort nicht.',
       '<strong>Vermutung bei bekannt gemachten Regeln.</strong> Nach § 3a Absatz 1 Satz 3 ArbStättV ist bei Einhaltung der vom Bundesarbeitsministerium bekannt gemachten Regeln davon auszugehen, dass die Anforderungen der Verordnung diesbezüglich erfüllt sind. Das betrifft die Arbeitsstättenregeln. Ob und mit welchem Inhalt eine ASR A6 bekannt gemacht ist, konnten wir nicht bestätigen.',
       '<strong>Empfehlung der DGUV.</strong> Die DGUV Information 215-410 sagt von sich, Unternehmen könnten bei Beachtung der Informationen davon ausgehen, dass die Anforderungen und Schutzziele der Arbeitsstättenverordnung eingehalten werden. Das ist die Aussage der DGUV und keine gesetzliche Vermutung. Hierher gehören 500 Lux, 1600 mm x 800 mm, die Fristen der Augenvorsorge in Monaten (nach AMR 2.1) und der Sehabstand von 500 mm bis 600 mm bei mobiler Arbeit.']),
   p('Wer eine Empfehlung nicht einhält, sollte in der Gefährdungsbeurteilung begründen können, wie er die Schutzziele auf anderem Weg erreicht. Wer eine Pflicht aus dem Text nicht einhält, riskiert eine Anordnung der Behörde und, soweit der Verstoß im Bußgeldkatalog steht, die Bußgelder des nächsten Abschnitts; nicht jede Pflicht ist dort genannt.')),

  ('Was Beschäftigte verlangen können',
   p('Die Überschrift dieser Seite fragt auch, was Beschäftigte verlangen können. Aus den gelesenen Texten ergibt sich:'),
   ul(['Eine Fußstütze und einen Manuskripthalter „Auf Wunsch der Beschäftigten“, wenn eine ergonomisch günstige Arbeitshaltung auf andere Art und Weise nicht erreicht werden kann (Anhang 6.1 Absatz 7).',
       'Ein Angebot der Augenvorsorge vor Aufnahme der Tätigkeit und danach in regelmäßigen Abständen, bei Sehbeschwerden, die mit der Tätigkeit zusammenhängen können, unverzüglich (ArbMedVV § 5 Absatz 1 und 2, Anhang Teil 4 Absatz 2 Nummer 1).',
       'Eine Wunschvorsorge: Der Arbeitgeber hat den Beschäftigten auf ihren Wunsch hin regelmäßig arbeitsmedizinische Vorsorge zu ermöglichen, es sei denn, nach der Beurteilung der Arbeitsbedingungen und den getroffenen Schutzmaßnahmen ist nicht mit einem Gesundheitsschaden zu rechnen (§ 5a ArbMedVV).',
       'Spezielle Sehhilfen für die Arbeit an Bildschirmgeräten im erforderlichen Umfang, wenn das Ergebnis der Angebotsvorsorge ist, dass sie notwendig und normale Sehhilfen nicht geeignet sind.',
       'Dass die Kosten für Maßnahmen des Arbeitsschutzes nicht ihnen auferlegt werden (§ 3 Absatz 3 ArbSchG).',
       'Dass ihre Arbeit nicht ohne ihr Wissen hinsichtlich der qualitativen oder quantitativen Ergebnisse kontrolliert wird (Anhang 6.5 Absatz 5).',
       'Eine Unterweisung während der Arbeitszeit (§ 12 Absatz 1 Satz 1 ArbSchG).']),
   p('Das Wort „verlangen“ ist hier ein Alltagswort: Bei der Fußstütze und der Wunschvorsorge knüpfen die Texte ausdrücklich an den Wunsch der Beschäftigten an, bei den anderen Punkten ist es die Pflicht des Arbeitgebers, die unabhängig von einem Wunsch besteht. Wie ein Anspruch im Streitfall durchzusetzen wäre, haben wir nicht geprüft.')),

  ('Rundgang Schritt für Schritt',
   p('Die Texte schreiben keine Methode vor (DGUV Information 215-410, Abschnitt 4.2). Der folgende Ablauf ist unser Vorschlag, der die genannten Pflichten in eine Reihenfolge bringt:'),
   ol(['Alle Bildschirmarbeitsplätze erfassen und nach Art gruppieren: Standardplatz, Platz mit mehreren Bildschirmen, Notebook am festen Platz, Telearbeitsplatz. Ausgenommen sind nur die Fälle des § 1 Absatz 5 ArbStättV.',
       'Für jede Art die Gefährdungsbeurteilung schreiben: Augen und Sehvermögen, körperliche Belastung (Haltung, Raum, Arbeitsfläche), psychische Belastung, Software, Arbeitsorganisation und Unterbrechung.',
       'Jeden Platz mit der Checkliste prüfen: Blendung und Reflexionen, Bildschirm einstellbar und flimmerfrei, Tastatur getrennt, Arbeitsfläche, Beleuchtung am Platz, Notebook mit externen Geräten, Hitze durch Arbeitsmittel, Software.',
       'Maßnahmen festlegen, wer sie bis wann umsetzt, und nach der Umsetzung den Platz erneut ansehen.',
       'Unterweisen und die Unterweisung dokumentieren.',
       'Die Augenvorsorge anbieten, Kartei führen, Termine eintragen.',
       'Anlässe für eine Wiederholung vormerken: neue Arbeitsmittel (auch Software), Umgestaltung, Beschwerden, die auf die Bildschirmarbeit zurückgeführt werden können (Empfehlung der DGUV Information), und für die Unterweisung wesentliche Änderungen mit zusätzlichen Gefährdungen (§ 6 Absatz 4 Satz 4 ArbStättV).']),
   p('Den ersten Rundgang können Sie auch von einer fachkundigen Person begleiten lassen; § 3 Absatz 2 ArbStättV verlangt, dass die Gefährdungsbeurteilung fachkundig durchgeführt wird und der Arbeitgeber sich, wenn er die Kenntnisse nicht selbst hat, fachkundig beraten lässt. Zu Betriebsarzt und Fachkraft für Arbeitssicherheit lesen Sie ' + GBA + '.')),

  ('Bußgelder und Strafen, nur wie die Texte sie nennen',
   p('Die folgenden Rahmen stammen aus den gelesenen Texten. Welche Summe tatsächlich verhängt wird, nennen die Texte nicht; tatsächlich verhängte Bußgelder haben wir nicht untersucht.'),
   ul(['Eine Gefährdungsbeurteilung „nicht richtig, nicht vollständig oder nicht rechtzeitig“ dokumentiert (' + AS9 + ' Absatz 1 Nummer 1, bezogen auf § 3 Absatz 3; ' + SC25 + ' Absatz 1 Nummer 1 ArbSchG): bis 5.000 Euro, bei Fahrlässigkeit bis 2.500 Euro.',
       'Nicht dafür gesorgt, dass die Arbeitsstätte nach § 3a Absatz 1 Satz 1 eingerichtet oder betrieben wird, also Gefährdungen möglichst vermieden und verbleibende gering gehalten werden (§ 9 Absatz 1 Nummer 2 ArbStättV, § 25 Absatz 1 Nummer 1 ArbSchG): bis 5.000 Euro, bei Fahrlässigkeit bis 2.500 Euro.',
       'Nicht sichergestellt, dass „vor Aufnahme der Tätigkeit unterwiesen“ wird (§ 9 Absatz 1 Nummer 9 ArbStättV, bezogen auf § 6 Absatz 4 Satz 1; § 25 Absatz 1 Nummer 1 ArbSchG): bis 5.000 Euro, bei Fahrlässigkeit bis 2.500 Euro.',
       'Angebotsvorsorge „nicht oder nicht rechtzeitig“ angeboten (' + AM10 + ' Absatz 1 Nummer 4 ArbMedVV, § 25 Absatz 1 Nummer 1 ArbSchG): bis 5.000 Euro, bei Fahrlässigkeit bis 2.500 Euro.',
       'Vorsorgekartei „nicht, nicht richtig oder nicht vollständig“ geführt (§ 10 Absatz 1 Nummer 3 ArbMedVV, § 25 Absatz 1 Nummer 1 ArbSchG): bis 5.000 Euro, bei Fahrlässigkeit bis 2.500 Euro.',
       'Eine vollziehbare Anordnung der Behörde (' + SC22 + ' Absatz 3 ArbSchG) als Arbeitgeber oder verantwortliche Person nicht befolgt (§ 25 Absatz 1 Nummer 2 Buchstabe a ArbSchG): bis 30.000 Euro, bei Fahrlässigkeit bis 15.000 Euro.']),
   p('Die fahrlässigen Werte folgen aus ' + O17 + ' Absatz 2 OWiG: Unterscheidet das Gesetz im Höchstmaß nicht, kann fahrlässiges Handeln „im Höchstmaß nur mit der Hälfte des angedrohten Höchstbetrages“ geahndet werden. Der § 25 Absatz 2 ArbSchG unterscheidet nicht; deshalb 2.500 und 15.000 Euro.'),
   p('<strong>Was die Texte nicht ausdrücklich sagen:</strong> Einzelne Anforderungen des Anhangs Nummer 6 sind in § 9 ArbStättV nicht eigens aufgeführt, anders als zum Beispiel die Toiletten, Pausenräume und Unterkünfte in den Nummern 3 bis 4b über § 3a Absatz 1 Satz 2. Ob ein Verstoß gegen Anhang Nummer 6 unter Nummer 2 fällt, sagt der Text nicht; das ist nicht bestätigt. Der sichere Weg für die Behörde ist die Anordnung nach § 22 Absatz 3 ArbSchG, deren Missachtung die letzte Zeile oben betrifft. Die jährliche Wiederholung der Unterweisung (§ 6 Absatz 4 Satz 2) ist in § 9 nicht genannt; Nummer 9 erfasst nur „vor Aufnahme der Tätigkeit“. Auch § 4 der DGUV Vorschrift 1 (Unterweisung, Dokumentation) steht nicht in der Liste des § 32 der Musterfassung.'),
   p('<strong>Strafe:</strong> Wer durch eine vorsätzliche Handlung nach § 9 Absatz 1 ArbStättV oder § 10 Absatz 1 ArbMedVV Leben oder Gesundheit von Beschäftigten gefährdet, ist nach ' + SC26 + ' Nummer 2 ArbSchG strafbar (§ 9 Absatz 2 ArbStättV, § 10 Absatz 2 ArbMedVV): Freiheitsstrafe bis zu einem Jahr oder Geldstrafe. Ebenso strafbar ist der beharrlich wiederholte Verstoß gegen eine vollziehbare Anordnung (§ 26 Nummer 1 ArbSchG).')),

  ('Häufige Fehler', ol([
    'Die Gefährdungsbeurteilung „Büro“ behandelt nur Brandschutz oder Stolperfallen. § 3 Absatz 1 Satz 3 ArbStättV verlangt physische und psychische Belastungen und bei Bildschirmarbeit insbesondere Augen und Sehvermögen.',
    'Das Notebook ist dauerhaft der einzige Arbeitsplatz, ohne externe Tastatur und Bildschirm. Wird ein tragbares Gerät ortsgebunden genutzt, gilt zusätzlich Nummer 6.1 (6.4 Absatz 5); Geräte ohne Trennung von Bildschirm und externem Eingabemittel sind nur kurzzeitig zulässig oder wenn die Aufgabe mit keinem anderen Gerät erledigt werden kann (6.4 Absatz 3). Die DGUV Information empfiehlt externe Tastatur, Maus und gegebenenfalls Bildschirm.',
    'Keine Augenvorsorge angeboten. Die Angebotsvorsorge ist Pflicht des Arbeitgebers (das Angebot), auch wenn Beschäftigte ablehnen können; ein Ausschlagen beendet die Pflicht nicht.',
    'Ein Telearbeitsplatz ohne erstmalige Beurteilung des Arbeitsplatzes (§ 1 Absatz 4 Nummer 1).',
    'Die Software wird nicht berücksichtigt, obwohl Nummer 6.5 Absatz 1 geeignete Softwaresysteme verlangt.',
    'Heimliche Leistungskontrolle: Nummer 6.5 Absatz 5 verbietet eine Kontrolle der Arbeitsergebnisse ohne Wissen der Beschäftigten.',
    'Unterweisung nur beim Einstellen und dann nie wieder: Sie muss mindestens jährlich stattfinden und dokumentiert sein (DGUV Vorschrift 1 § 4 Absatz 1).'])),

  ('Was Sie noch prüfen sollten', ol([
    'Ob eine ASR A6 „Bildschirmarbeit“ bekannt gemacht ist und was sie konkret verlangt. Die Seite der Bundesanstalt antwortete unserem Server mit HTTP 403, die Regel ist nicht gelesen. Wer bekannt gemachte Regeln einhält, für den gilt die Vermutung nach § 3a Absatz 1 Satz 3 ArbStättV.',
    'Die AMR 2.1 und die AMR 14.1: Lesen Sie die Fristen und den Umfang der Augenvorsorge im Original.',
    'Die DGUV Regel 115-401 „Branche Bürobetriebe“ und die DGUV Information 215-441 „Büroraumplanung“: Wir haben sie nur als Verweise in der Information gesehen.',
    'Die DGUV Information 215-410 ist von 2019: Prüfen Sie Lux-Werte, Beispiele und Verweise auf Normen auf Aktualität.',
    'Ob für Ihre Beschäftigten im Homeoffice eine Vereinbarung zur Telearbeit besteht.',
    'Die Mitbestimmung des Betriebsrats: § 87 Absatz 1 Nummer 6 BetrVG (technische Einrichtungen, „die dazu bestimmt sind, das Verhalten oder die Leistung der Arbeitnehmer zu überwachen“), Nummer 7 (Gesundheitsschutz) und Nummer 14 (mobile Arbeit). Wie weit das im Einzelfall reicht (Rechtsprechung), haben wir nicht geprüft.',
    'Die Gefährdungsbeurteilung psychischer Belastung: ein eigenes Thema.',
    'Die Fassung der DGUV Vorschrift 1 Ihres Unfallversicherungsträgers; wir haben die Musterfassung gelesen.',
    'Nicht bestätigt sind außerdem: der Wortlaut der Aufhebung der Bildschirmarbeitsverordnung im Bundesgesetzblatt, ob ein Verstoß gegen einzelne Anforderungen des Anhangs Nummer 6 unter § 9 Absatz 1 Nummer 2 ArbStättV fällt, und tatsächlich verhängte Bußgelder.'])),

  ('Wie Sie das im Alltag dokumentieren',
   p('Die Texte verlangen eine dokumentierte Gefährdungsbeurteilung vor Aufnahme der Tätigkeit (§ 3 Absatz 3 ArbStättV) und eine dokumentierte Unterweisung (DGUV Vorschrift 1 § 4 Absatz 1). Ein Format schreiben sie nicht vor. Eine einfache Ordnung, die diese Pflichten abbildet, sieht so aus:'),
   ol(['<strong>Beurteilung:</strong> eine Seite je Arbeitsplatzart (Standardplatz, Platz mit zwei Bildschirmen, Notebook am festen Platz, Telearbeitsplatz), mit Augen, Körper und Psyche, den Maßnahmen und dem Datum. Bei gleichartigen Arbeitsbedingungen reicht ein Arbeitsplatz je Art (§ 5 Absatz 2 Satz 2 ArbSchG).',
       '<strong>Rundgang:</strong> das Blatt aus dem Beispiel, je Platz ausgefüllt, mit Mängeln, Abhilfe und Datum. Heften Sie es zur Beurteilung.',
       '<strong>Unterweisung:</strong> Datum, Inhalte, Namen der Unterwiesenen, Name der unterweisenden Person; mindestens jährlich, bei neuen Beschäftigten vor Aufnahme der Tätigkeit.',
       '<strong>Augenvorsorge:</strong> je Person das Datum des Angebots, ob es angenommen oder ausgeschlagen wurde, und der nächste Termin laut Vorsorgebescheinigung oder Ihrer Frist. Ein ausgeschlagenes Angebot notieren Sie ebenfalls; die Pflicht, später erneut anzubieten, bleibt.',
       '<strong>Telearbeit:</strong> Vereinbarung mit Arbeitszeit und Dauer, Liste der gestellten Ausstattung, erstmalige Beurteilung.',
       '<strong>Quellenvermerk:</strong> Schreiben Sie bei jedem Wert dazu, woher er stammt: Verordnung, ASR oder DGUV Information mit Ausgabe. So ist später klar, was Pflicht und was Empfehlung war.']),
   p('Wenn Sie Quickler nutzen, können Sie einen solchen Rundgang als Check per WhatsApp oder Telegram erfassen lassen; jeder Rundgang entsteht als Record mit Link. Das ersetzt nicht die Pflicht, die Maßnahmen umzusetzen.')),

  ('Verwandte Seiten', ul([GGB, GUW, GAV, GBA, GAZ])),
 ],
 faq=[
  ('Gibt es noch die Bildschirmarbeitsverordnung?', 'Nein. Laut DGUV Information 215-410 ist sie am 3. Dezember 2016 außer Kraft getreten, weil sie in die Arbeitsstättenverordnung integriert wurde. Auf gesetze-im-internet.de steht sie nicht mehr (HTTP 404). Den Wortlaut der Aufhebung im Bundesgesetzblatt konnten wir nicht lesen; das Datum steht hier nach der DGUV Information.'),
  ('Wo steht heute, was für Bildschirmarbeitsplätze gilt?', 'In der ArbStättV (§ 3, § 6, Anhang Nummer 6) und der ArbMedVV (Anhang Teil 4 Absatz 2 Nummer 1), daneben im Arbeitsschutzgesetz.'),
  ('Was ist ein Bildschirmarbeitsplatz?', 'Ein Arbeitsplatz in einem Arbeitsraum, ausgestattet mit Bildschirmgeräten und sonstigen Arbeitsmitteln (§ 2 Absatz 5 ArbStättV).'),
  ('Muss ich eine Gefährdungsbeurteilung für Büroarbeit machen?', 'Ja, vor Aufnahme der Tätigkeiten dokumentiert (§ 3 Absatz 3 ArbStättV; §§ 5 und 6 ArbSchG).'),
  ('Was gehört hinein?', 'Physische und psychische Belastungen und bei Bildschirmarbeit insbesondere Belastungen der Augen oder Gefährdung des Sehvermögens (§ 3 Absatz 1 Satz 3 ArbStättV).'),
  ('Wie genau muss die Methode sein?', 'Eine rechtlich verbindliche Methode gibt es nicht; ein Soll-Ist-Vergleich mit Checkliste genügt häufig (DGUV Information 215-410, Abschnitt 4.2, Empfehlung).'),
  ('Brauche ich Pausenregelungen?', 'Die Tätigkeit muss „insbesondere durch andere Tätigkeiten oder regelmäßige Erholungszeiten“ unterbrochen werden (Anhang 6.1 Absatz 2). Eine Mindestdauer nennt der Text nicht. Die DGUV Information empfiehlt mehrere kurze statt weniger langer Erholungszeiten.'),
  ('Wie hell muss das Büro sein?', 'Die Verordnung nennt keinen Wert. Die DGUV Information 215-410 empfiehlt am Arbeitsplatz mindestens 500 Lux, im Umgebungsbereich 300 Lux. Das ist eine Empfehlung, nicht Verordnungstext.'),
  ('Wie groß muss der Schreibtisch sein?', 'Die Verordnung nennt keine Maße. Die DGUV Information empfiehlt mindestens 1600 mm x 800 mm, ausnahmsweise 1200 mm Breite bei nur einem Bildschirm, wenig Schriftgut und ohne wechselnde Tätigkeiten (nutzbare Fläche dann mindestens 0,96 m²).'),
  ('Brauche ich einen höhenverstellbaren Tisch?', 'In der Verordnung steht es nicht. Die DGUV Information bewertet verstellbare Tische als „Gut anpassbar für wechselnde Benutzer“ (Abbildung 30), schreibt sie aber nicht vor.'),
  ('Darf das Notebook allein genutzt werden?', 'Tragbare Geräte ohne Trennung von Bildschirm und externem Eingabemittel nur kurzzeitig oder wenn die Aufgabe mit keinem anderen Bildschirmgerät erledigt werden kann (Anhang 6.4 Absatz 3). Bei ortsgebundener Verwendung gelten zusätzlich die Anforderungen nach 6.1 (6.4 Absatz 5). Für regelmäßige Büroarbeit empfiehlt die DGUV Information externe Tastatur, Maus und gegebenenfalls einen Bildschirm.'),
  ('Muss ich eine Fußstütze stellen?', 'Auf Wunsch der Beschäftigten, wenn eine ergonomisch günstige Haltung anders nicht erreichbar ist (Anhang 6.1 Absatz 7).'),
  ('Wie oft Unterweisung?', 'Vor Aufnahme der Tätigkeit, danach mindestens jährlich (§ 6 Absatz 4 ArbStättV), dokumentiert (DGUV Vorschrift 1 § 4 Absatz 1).'),
  ('Muss ich Beschäftigten eine Augenuntersuchung zahlen?', 'Sie müssen eine angemessene Untersuchung der Augen und des Sehvermögens anbieten (Angebotsvorsorge). Kosten für Arbeitsschutzmaßnahmen dürfen nicht den Beschäftigten auferlegt werden (§ 3 Absatz 3 ArbSchG); die DGUV Information sagt ausdrücklich, dass der Arbeitgeber die Kosten der Vorsorge trägt.'),
  ('Wer bekommt eine Bildschirmbrille?', 'Wer nach dem Ergebnis der Angebotsvorsorge spezielle Sehhilfen braucht, weil normale nicht geeignet sind (ArbMedVV Anhang Teil 4 Absatz 2 Nummer 1). Die Kosten im erforderlichen Umfang trägt laut DGUV Information der Arbeitgeber.'),
  ('Wie oft Augenvorsorge?', 'Die ArbMedVV sagt „in regelmäßigen Abständen“ ohne Zahl. Laut DGUV Information 215-410 (nach AMR 2.1, Ausgabe 2019): erste Vorsorge innerhalb von drei Monaten vor Tätigkeitsbeginn, zweite innerhalb von 12 Monaten nach Aufnahme, danach spätestens 36 Monate nach der vorherigen. Die AMR 2.1 selbst ist nicht gelesen; ob sie heute noch so lautet, ist nicht bestätigt.'),
  ('Müssen Beschäftigte teilnehmen?', 'Bei Angebotsvorsorge nicht; das Ausschlagen entbindet den Arbeitgeber aber nicht von weiteren Angeboten (§ 5 Absatz 1 ArbMedVV).'),
  ('Gilt das auch im Homeoffice?', 'Die ArbStättV gilt dort nur für Telearbeitsplätze im Sinne von § 2 Absatz 7 (fest eingerichtet, vom Arbeitgeber ausgestattet, vereinbarte Arbeitszeit und Dauer), und auch dann nur § 3 bei der erstmaligen Beurteilung, § 6 und Anhang Nummer 6 (§ 1 Absatz 4). Mobiles Arbeiten unterliegt laut DGUV Information grundsätzlich nicht der ArbStättV; das Arbeitsschutzgesetz gilt aber, und die Angebotsvorsorge nennt Bildschirmtätigkeit ohne Ortsbezug.'),
  ('Darf ich die Arbeit am Bildschirm überwachen?', 'Eine Kontrolle der Arbeit hinsichtlich qualitativer oder quantitativer Ergebnisse darf nicht ohne Wissen der Beschäftigten erfolgen (Anhang 6.5 Absatz 5). Gibt es einen Betriebsrat, bestimmt er bei technischen Überwachungseinrichtungen mit (§ 87 Absatz 1 Nummer 6 BetrVG). Wie weit das im Einzelfall reicht, haben wir nicht geprüft.'),
  ('Was kostet es, wenn ich nichts dokumentiere?', 'Ordnungswidrig ist eine nicht richtig, nicht vollständig oder nicht rechtzeitig dokumentierte Gefährdungsbeurteilung: bis 5.000 Euro, bei Fahrlässigkeit bis 2.500 Euro (§ 9 Absatz 1 Nummer 1 ArbStättV; § 25 Absatz 2 ArbSchG; § 17 Absatz 2 OWiG). Tatsächlich verhängte Beträge nennen die Texte nicht.'),
  ('Was ist eine Wunschvorsorge?', 'Der Arbeitgeber hat den Beschäftigten auf ihren Wunsch hin regelmäßig arbeitsmedizinische Vorsorge zu ermöglichen, es sei denn, nach der Beurteilung der Arbeitsbedingungen und den getroffenen Schutzmaßnahmen ist nicht mit einem Gesundheitsschaden zu rechnen (§ 5a ArbMedVV).'),
  ('Gilt die ASR A6 für mich?', 'Das konnten wir nicht bestätigen. Die Seite mit der ASR A6 „Bildschirmarbeit“ antwortete unserem Server mit HTTP 403; ob und mit welchem Inhalt sie bekannt gemacht ist, ist nicht bestätigt. Bei Einhaltung bekannt gemachter Regeln ist nach § 3a Absatz 1 Satz 3 ArbStättV davon auszugehen, dass die Anforderungen der Verordnung diesbezüglich erfüllt sind. Prüfen Sie die Regel selbst.'),
  ('Ist die jährliche Unterweisung bußgeldbewehrt?', 'Der Katalog in § 9 Absatz 1 ArbStättV nennt in Nummer 9 nur die Unterweisung „vor Aufnahme der Tätigkeit“; die jährliche Wiederholung (§ 6 Absatz 4 Satz 2) ist dort nicht genannt. Auch § 4 der DGUV Vorschrift 1 steht nicht in der Liste des § 32 der Musterfassung. Die Pflicht besteht trotzdem.'),
  ('Was kostet Quickler?', PRICE),
 ])

# Das Problem / So löst Quickler das (17 Dec 2026)
solve(GUIDE,
 ptitle='Augen, Blendung und Unterweisung an jedem Bildschirmarbeitsplatz',
 ptext='Die Gefährdungsbeurteilung muss bei Bildschirmarbeit „insbesondere die Belastungen der Augen oder die Gefährdung des Sehvermögens“ berücksichtigen und „vor Aufnahme der Tätigkeiten“ dokumentiert sein (ArbStättV § 3). Dazu kommt die Unterweisung mindestens jährlich und das Angebot der Augenvorsorge. Bei mehreren Büros heißt das einen Rundgang je Arbeitsplatz, dessen Notizen jemand zusammenführen muss.',
 stitle='Jeden Bildschirmarbeitsplatz anhand derselben Fragen durchgehen',
 s1='Bauen Sie den Check aus Ihrer Checkliste für den Büroarbeitsplatz. Die Fragen: Blendung und Reflexionen, Bildschirm, getrennte Tastatur, Software, Notebook, Platz für wechselnde Arbeitshaltungen, Datum der letzten Unterweisung, Angebot der Augenvorsorge gemacht.',
 s2='Senden Sie den Check an die Person am Arbeitsplatz oder an die, die die Büros betreut, und lassen Sie ihn sich an den Tagen wiederholen, die Sie wählen, zum Beispiel einmal im Jahr.',
 s3='Die Person fotografiert den Arbeitsplatz, auch den Bildschirm im Verhältnis zum Fenster, und sagt per Sprachnachricht, was ihr auffällt.',
 s4='Je Arbeitsplatz stehen die Antworten mit Foto, Datum und Absender da. Ein Mangel, etwa eine Blendung, kann nach Ihrer Regel mit einem Satz zur Abhilfe auf die Liste zu erledigen kommen. Für Homeoffice halten Sie die Vereinbarung als Dokument fest.',
 s5='Teilen Sie den Link, den jeder ohne Login öffnen kann, oder laden Sie die Antworten aller Arbeitsplätze als Tabelle herunter.',
 closing='Es beurteilt nicht, ob ein Arbeitsplatz geeignet ist, ersetzt weder die Gefährdungsbeurteilung noch die Augenvorsorge und spricht nicht für die Behörde.',
)
