# German law guide: Lärm und Vibrationen am Arbeitsplatz (LärmVibrationsArbSchV) (5 Dec 2026). Reviewed note:
# areas/website/country-notes/de-laerm-vibrationen-laermvibrationsarbschv.md, review log de-l5-review-laerm.md.
# Sources as on gesetze-im-internet.de on 5 Dec 2026: LärmVibrationsArbSchV (Zuletzt geändert durch Art. 3 V v. 21.7.2021 I 3115),
# ArbMedVV (Zuletzt geändert durch Art. 1 V v. 11.5.2026 I Nr. 136), ArbSchG (Zuletzt geändert durch Art. 7 G v. 22.12.2025 I Nr. 369),
# OWiG § 17 Abs. 2, ArbStättV § 6 Abs. 4; DGUV Vorschrift 1 § 4 Abs. 1 (PDF gelesen); DGUV Regel 112-194 (Ausgabe September 2024, Empfehlung);
# EUR-Lex Original VO (EU) 2016/425 Anhang I und Art. 8. baua.de (TRLV, AMR 2.1) HTTP 403, nicht gelesen.
from country_guides_de_common import base, PRICE, gl, gii, ol, ul, p, a, solve

L = 'l_rmvibrationsarbschv/'
L1 = gii(L + '__1.html', 'LärmVibrationsArbSchV § 1')
L2 = gii(L + '__2.html', 'LärmVibrationsArbSchV § 2')
L3 = gii(L + '__3.html', 'LärmVibrationsArbSchV § 3')
L4 = gii(L + '__4.html', 'LärmVibrationsArbSchV § 4')
L5 = gii(L + '__5.html', 'LärmVibrationsArbSchV § 5')
L6 = gii(L + '__6.html', 'LärmVibrationsArbSchV § 6')
L7 = gii(L + '__7.html', 'LärmVibrationsArbSchV § 7')
L8 = gii(L + '__8.html', 'LärmVibrationsArbSchV § 8')
L9 = gii(L + '__9.html', 'LärmVibrationsArbSchV § 9')
L10 = gii(L + '__10.html', 'LärmVibrationsArbSchV § 10')
L11 = gii(L + '__11.html', 'LärmVibrationsArbSchV § 11')
L15 = gii(L + '__15.html', 'LärmVibrationsArbSchV § 15')
L16 = gii(L + '__16.html', 'LärmVibrationsArbSchV § 16')
LAN = gii(L + 'anhang.html', 'Anhang der LärmVibrationsArbSchV')
LVOLL = gii(L + 'BJNR026110007.html', 'LärmVibrationsArbSchV im Volltext')
AMV = gii('arbmedvv/BJNR276810008.html', 'ArbMedVV im Volltext')
AMV3 = gii('arbmedvv/__3.html', 'ArbMedVV § 3')
AMV4 = gii('arbmedvv/__4.html', 'ArbMedVV § 4')
AMV5 = gii('arbmedvv/__5.html', 'ArbMedVV § 5')
AMV10 = gii('arbmedvv/__10.html', 'ArbMedVV § 10')
AMVA = gii('arbmedvv/anhang.html', 'ArbMedVV Anhang Teil 3')
ASV = gii('arbschg/BJNR124610996.html', 'ArbSchG im Volltext')
AS2 = gii('arbschg/__2.html', 'ArbSchG § 2')
AS3 = gii('arbschg/__3.html', 'ArbSchG § 3')
AS25 = gii('arbschg/__25.html', 'ArbSchG § 25')
AS26 = gii('arbschg/__26.html', 'ArbSchG § 26')
O17 = gii('owig_1968/__17.html', 'OWiG § 17')
ST6 = gii('arbst_ttv_2004/__6.html', 'ArbStättV § 6')
D1 = a('https://publikationen.dguv.de/regelwerk/dguv-vorschriften/2909/dguv-vorschrift-1', 'DGUV Vorschrift 1 „Grundsätze der Prävention“')
D112 = a('https://publikationen.dguv.de/regelwerk/dguv-regeln/1012/benutzung-von-gehoerschutz', 'DGUV Regel 112-194 „Benutzung von Gehörschutz“')
EUPSA = a('https://eur-lex.europa.eu/legal-content/DE/TXT/HTML/?uri=CELEX:32016R0425', 'Verordnung (EU) 2016/425')
GGB = gl('gefaehrdungsbeurteilung', 'unserem Leitfaden zur Gefährdungsbeurteilung')
GUW = gl('unterweisung-arbeitsschutz', 'unserem Leitfaden zur Unterweisung')
GVO = gl('arbeitsmedizinische-vorsorge-arbmedvv', 'unserem Leitfaden zur arbeitsmedizinischen Vorsorge')
GPSA = gl('psa-persoenliche-schutzausruestung-bereitstellen', 'unserem Leitfaden zur persönlichen Schutzausrüstung')

GUIDE = base('laerm-und-vibrationen-laermvibrationsarbschv',
 title='Lärm und Vibrationen am Arbeitsplatz: Auslösewerte, Gehörschutz, Lärmbereich | Quickler',
 desc='Lärm und Vibrationen im Betrieb nach LärmVibrationsArbSchV: Auslösewerte 80 und 85 dB(A), 135 und 137 dB(C), Gehörschutz, Lärmbereich, Unterweisung, Vorsorge, 30 Jahre Messergebnisse, Bußgelder. Mit Beispielrechnung.',
 h1='Lärm und Vibrationen am Arbeitsplatz: Pflichten, Auslösewerte, Gehörschutz und Nachweise.',
 lede='Wer Beschäftigte an lauten Maschinen oder mit vibrierenden Geräten arbeiten lässt, muss nach der Lärm- und Vibrations-Arbeitsschutzverordnung zuerst feststellen, ob Lärm oder Vibrationen vorkommen, und die Gefährdung beurteilen. Danach hängen die einzelnen Pflichten an festen Werten: bei Lärm an 80 dB(A) und 135 dB(C) (untere Auslösewerte) und an 85 dB(A) und 137 dB(C) (obere Auslösewerte), bei Vibrationen an Auslösewerten und Expositionsgrenzwerten. Hier lesen Sie, welche Pflicht bei welchem Wert beginnt, was Sie dokumentieren und wie lange Sie Messergebnisse aufbewahren, was die Texte zu Bußgeldern sagen und wo wir etwas nicht lesen konnten. Dies ist eine Erklärung der amtlichen Texte, keine Rechtsberatung.',
 take=['Stellen Sie je Arbeitsplatz fest, ob Beschäftigte Lärm oder Vibrationen ausgesetzt sind oder sein können, und halten Sie das in der Gefährdungsbeurteilung schriftlich fest, auch als kleiner Betrieb.',
  'Holen Sie Herstellerangaben zu Lärm und Vibrationen der Maschinen ein. Lässt sich die Einhaltung der Werte damit nicht sicher ermitteln, lassen Sie von einer fachkundigen Person messen.',
  'Ordnen Sie jeden Arbeitsplatz ein: unter 80 dB(A) und 135 dB(C), bei oder über den unteren Werten, bei oder über den oberen Werten. Die Dämmung des Gehörschutzes zählt dabei nicht mit.',
  'Stellen Sie Gehörschutz zur Verfügung, sorgen Sie bei Erreichen oder Überschreiten der oberen Werte für die Benutzung, kennzeichnen Sie Lärmbereiche und prüfen Sie den Zustand des Gehörschutzes regelmäßig.',
  'Unterweisen Sie vor Aufnahme der Beschäftigung, danach in regelmäßigen Abständen und bei wesentlichen Änderungen, und veranlassen oder bieten Sie arbeitsmedizinische Vorsorge je nach Wert an.',
  'Bewahren Sie Messergebnisse mindestens 30 Jahre in einer Form auf, die spätere Einsichtnahme ermöglicht, und tragen Sie Termine für Unterweisung und Vorsorge in einen Plan ein.'],
 panels=[
  ('Das Wichtigste in Kürze', ul([
    'Die Verordnung gilt „zum Schutz der Beschäftigten vor tatsächlichen oder möglichen Gefährdungen ihrer Gesundheit und Sicherheit durch Lärm oder Vibrationen bei der Arbeit“ (' + L1 + ' Absatz 1). Sie gilt für jeden Arbeitgeber, auch für kleine Betriebe; eine Mindestgröße gibt der Text nicht an.',
    'Ob Beschäftigte Lärm oder Vibrationen ausgesetzt sind, muss der Arbeitgeber zuerst feststellen. Ist das der Fall, ermittelt und bewertet er die Exposition (' + L3 + ' Absatz 1). Er kann sich Informationen „beim Hersteller oder Inverkehrbringer von Arbeitsmitteln oder bei anderen ohne weiteres zugänglichen Quellen“ beschaffen; lässt sich die Einhaltung der Werte nicht sicher ermitteln, muss er messen lassen.',
    'Die Gefährdungsbeurteilung wird „unabhängig von der Zahl der Beschäftigten“ dokumentiert (§ 3 Absatz 4 Satz 1).',
    'Lärm-Auslösewerte (' + L6 + '): untere 80 dB(A) und 135 dB(C) Spitzenschalldruckpegel; obere 85 dB(A) und 137 dB(C). Die dämmende Wirkung des Gehörschutzes zählt dabei nicht mit.',
    'Untere Werte: Eine Unterweisung ist sicherzustellen, wenn die unteren Auslösewerte erreicht oder überschritten werden können (' + L11 + ' Absatz 1). Gehörschutz zur Verfügung stellen, allgemeine arbeitsmedizinische Beratung und Angebotsvorsorge sind dagegen erst fällig, wenn die unteren Werte überschritten werden (§ 8 Absatz 1, § 11 Absatz 3, ArbMedVV Anhang Teil 3 Absatz 2 Nummer 1).',
    'Obere Werte: Der Gehörschutz muss benutzt werden und Pflichtvorsorge ist zu veranlassen, wenn die oberen Werte erreicht oder überschritten werden (§ 8 Absatz 3, ArbMedVV Anhang Teil 3 Absatz 1 Nummer 3). Wo ein oberer Wert überschritten werden kann, ist ein Lärmbereich zu kennzeichnen und, falls technisch möglich, abzugrenzen (§ 7 Absatz 4). Ein Maßnahmenprogramm ist nötig, wenn ein oberer Wert überschritten wird (§ 7 Absatz 5).',
    'Schutzmaßnahmen nach dem Stand der Technik, die in der Gefährdungsbeurteilung festgelegt wurden, gelten schon unterhalb der Auslösewerte (§ 7 Absatz 1, § 10 Absatz 1).',
    'Vibrationen: Auslösewert Hand-Arm 2,5 m/s², Ganzkörper 0,5 m/s²; Expositionsgrenzwerte Hand-Arm 5 m/s², Ganzkörper 1,15 m/s² (X, Y) und 0,8 m/s² (Z) (' + L9 + '). Grenzwerte dürfen nicht überschritten werden (§ 10 Absatz 3).',
    'Messergebnisse: mindestens 30 Jahre aufbewahren (' + L4 + ' Absatz 1 Satz 4).']),
   p('Stand der Texte: 5. Dezember 2026. Dies ist eine Erklärung der amtlichen Texte, keine Rechtsberatung. Was nicht gelesen oder nicht bestätigt werden konnte, steht in diesem Leitfaden ausdrücklich als „nicht bestätigt“ und wird nicht als Tatsache behauptet.')),

  ('Quellen: was gelesen wurde, was nicht',
   p('Am 5. Dezember 2026 live von gesetze-im-internet.de gelesen (der Stand steht jeweils dabei):'),
   ul(['Lärm- und Vibrations-Arbeitsschutzverordnung (LärmVibrationsArbSchV), Stand: „Zuletzt geändert durch Art. 3 V v. 21.7.2021 I 3115“, §§ 1 bis 17 und Anhang Vibrationen: ' + LVOLL,
     'Verordnung zur arbeitsmedizinischen Vorsorge (ArbMedVV), Stand: „Zuletzt geändert durch Art. 1 V v. 11.5.2026 I Nr. 136“, §§ 3, 4, 5, 10 und Anhang Teil 3: ' + AMV,
     'Arbeitsschutzgesetz (ArbSchG), Stand: „Zuletzt geändert durch Art. 7 G v. 22.12.2025 I Nr. 369“, §§ 2, 3, 4, 6, 25, 26: ' + ASV,
     'Gesetz über Ordnungswidrigkeiten (OWiG) § 17 Absatz 2: ' + O17,
     'Arbeitsstättenverordnung (ArbStättV) § 6 Absatz 4: ' + ST6,
     'Original der ' + EUPSA + ' über persönliche Schutzausrüstungen, Anhang I (Risikokategorien) und Artikel 8; spätere Änderungen der Verordnung wurden nicht geprüft.']),
   p('Als PDF von publikationen.dguv.de gelesen, in den hier zitierten Abschnitten:'),
   ul(['' + D1 + ' (Muster-Unfallverhütungsvorschrift), § 4 Absatz 1. Verbindlich ist die Fassung Ihrer Berufsgenossenschaft oder Unfallkasse.',
     '' + D112 + ', Ausgabe September 2024 (124 Seiten). Das ist eine Empfehlung, kein Gesetz: Die Regel nennt sich selbst „fachliche Empfehlungen“ und sagt: „Eine Vermutungswirkung entsteht bei diesen DGUV Regeln nicht.“ Wo wir sie nennen, steht deshalb „Empfehlung“ dabei.']),
   p('Nicht gelesen: Die Technischen Regeln zur Lärm- und Vibrations-Arbeitsschutzverordnung (TRLV Lärm und TRLV Vibrationen) auf baua.de. Der Server von baua.de antwortete mit HTTP 403; das haben wir nicht umgangen. Ihr Inhalt steht deshalb nicht als Tatsache in diesem Leitfaden, sie kommen nur als Verweis in der DGUV Regel vor. Ebenfalls nicht gelesen: die Arbeitsmedizinische Regel AMR 2.1 mit den Vorsorgefristen.')),

  ('Wer ist betroffen?',
   p('Die Verordnung gilt „zum Schutz der Beschäftigten vor tatsächlichen oder möglichen Gefährdungen ihrer Gesundheit und Sicherheit durch Lärm oder Vibrationen bei der Arbeit“ (' + L1 + ' Absatz 1). Eine Mindestzahl von Beschäftigten oder eine Branche nennt der Text nicht. Pflichtig ist der Arbeitgeber. Das gilt für eine Tischlerei mit neun Beschäftigten ebenso wie für einen Betrieb mit Gabelstaplern, Baumaschinen oder einem Lager.'),
   p('Beschäftigte sind nach dem Arbeitsschutzgesetz auch „die zu ihrer Berufsbildung Beschäftigten“ (' + AS2 + ' Absatz 2 Nummer 2), also Auszubildende im Betrieb. In Ausbildungseinrichtungen gilt eine Gleichstellung: Schülerinnen und Schüler, Studierende und sonstige in Ausbildungseinrichtungen tätige Personen, die bei ihren Tätigkeiten Lärm und Vibrationen ausgesetzt sind, stehen den Beschäftigten gleich (' + L2 + ' Absatz 9).'),
   p('Nicht bestätigt: Wie die Schwellen für Jugendliche unter 18 Jahren, Schwangere und Leiharbeiter aussehen, haben wir nicht geprüft; dafür gelten eigene Vorschriften (Jugendarbeitsschutz, Mutterschutz). Zur Schwangerschaft lesen Sie unseren Leitfaden ' + gl('mutterschutz-gefaehrdungsbeurteilung', 'Mutterschutz im Betrieb') + '. Ebenfalls nicht bestätigt: ob Landesrecht oder Vorschriften Ihrer Berufsgenossenschaft für Ihre Branche abweichende Anforderungen stellen.')),

  ('Schritt 1: Feststellen, ob Lärm oder Vibration vorkommt',
   p('Bei der Beurteilung der Arbeitsbedingungen nach dem Arbeitsschutzgesetz hat der Arbeitgeber „zunächst“ festzustellen, ob Beschäftigte Lärm oder Vibrationen ausgesetzt sind oder ausgesetzt sein können (' + L3 + ' Absatz 1). Erst wenn das der Fall ist, beurteilt er „alle hiervon ausgehenden Gefährdungen“, ermittelt und bewertet die Expositionen am Arbeitsplatz und legt Schutzmaßnahmen „nach dem Stand der Technik“ fest. Allgemein zur Gefährdungsbeurteilung finden Sie mehr in ' + GGB + '.'),
   p('Für den Alltag bedeutet das: Gehen Sie Arbeitsplatz für Arbeitsplatz durch. Wo stehen Sägen, Fräsen, Schleifmaschinen, Kompressoren, Pressen, Schlagbohrer, Stampfer, Gabelstapler oder Baumaschinen? Wer arbeitet dort und wie lange am Tag? Auch Warnsignale, deren Wahrnehmung nötig ist, sind bei der Beurteilung zu beachten (§ 3 Absatz 3).'),
   p('Beschaffung von Informationen: Der Arbeitgeber kann sich die notwendigen Informationen „beim Hersteller oder Inverkehrbringer von Arbeitsmitteln oder bei anderen ohne weiteres zugänglichen Quellen“ beschaffen (§ 3 Absatz 1 Satz 4). Die Lärmangaben aus der Betriebsanleitung einer Maschine sind also ein zulässiger Ausgangspunkt; sie ersetzen nicht die Frage, wie lange und unter welchen Bedingungen die Beschäftigten tatsächlich an der Maschine arbeiten.'),
   p('Fachkunde (' + L5 + '): Die Beurteilung darf „nur von fachkundigen Personen“ durchgeführt werden. Fehlt dem Arbeitgeber das Wissen, muss er sich „fachkundig beraten“ lassen. „Fachkundige Personen können insbesondere der Betriebsarzt und die Fachkraft für Arbeitssicherheit sein.“')),

  ('Die Beurteilung im Einzelnen (§ 3)',
   p('Die Beurteilung umfasst bei Lärm insbesondere (' + L3 + ' Absatz 2 Nummer 1):'),
   ul(['Art, Ausmaß und Dauer der Exposition,',
     'die Auslösewerte nach § 6 und die Expositionswerte nach § 8 Absatz 2,',
     'die Verfügbarkeit alternativer Arbeitsmittel und Ausrüstungen, die zu einer geringeren Exposition führen („Substitutionsprüfung“),',
     'Erkenntnisse aus der arbeitsmedizinischen Vorsorge,',
     'die zeitliche Ausdehnung der Exposition über eine Achtstundenschicht hinaus,',
     'Verfügbarkeit und Wirksamkeit von Gehörschutz,',
     'besonders gefährdete Gruppen,',
     'Herstellerangaben zu Lärmemissionen.']),
   p('Für Vibrationen gilt Entsprechendes (Nummer 2), einschließlich „besonderer Arbeitsbedingungen, wie zum Beispiel Tätigkeiten bei niedrigen Temperaturen“.'),
   p('Lärm und Vibration werden „unabhängig voneinander“ beurteilt und dann zusammengeführt. Wechsel- und Kombinationswirkungen sind zu berücksichtigen, insbesondere bei gleichzeitiger Belastung durch Lärm, „arbeitsbedingten ototoxischen Substanzen oder Vibrationen“ (§ 3 Absatz 3).'),
   p('Dokumentation (§ 3 Absatz 4): „Der Arbeitgeber hat die Gefährdungsbeurteilung unabhängig von der Zahl der Beschäftigten zu dokumentieren.“ Die Beurteilung ist zu aktualisieren, wenn maßgebliche Veränderungen der Arbeitsbedingungen dies erforderlich machen. Für die Dokumentation nach dem Arbeitsschutzgesetz verlangt das Gesetz Unterlagen, „aus denen das Ergebnis der Gefährdungsbeurteilung, die von ihm festgelegten Maßnahmen des Arbeitsschutzes und das Ergebnis ihrer Überprüfung ersichtlich sind“ (§ 6 Absatz 1 ArbSchG).')),

  ('Schritt 2: Messen oder nicht messen',
   p('Messen muss der Arbeitgeber nur, wenn sich die Einhaltung der Werte „nicht sicher ermitteln“ lässt (' + L3 + ' Absatz 1 Satz 5). Dann ist der Umfang der Exposition durch Messungen nach § 4 festzustellen.'),
   p('Wie gemessen wird (' + L4 + ' Absatz 1): Der Arbeitgeber hat sicherzustellen, dass Messungen „nach dem Stand der Technik“ durchgeführt werden. Verfahren und Geräte müssen den Arbeitsplatz- und Expositionsbedingungen angepasst und geeignet sein, die Einhaltung der Auslöse- und Expositionsgrenzwerte zu entscheiden. Die Messungen können auch eine Stichprobenerhebung umfassen, die für die persönliche Exposition der Beschäftigten repräsentativ ist.'),
   p('Wer misst (' + L5 + '): Der Arbeitgeber darf mit der Durchführung von Messungen nur Personen beauftragen, die über die dafür notwendige Fachkunde und die erforderlichen Einrichtungen verfügen. Für Vibrationen gelten zusätzlich die Nummern 1.2 und 2.2 des Anhangs; bei beidhändig geführten Geräten wird zum Beispiel an jeder Hand gemessen und der höhere Wert verwendet.'),
   p('Aufbewahrung: „Der Arbeitgeber hat die Dokumentation über die ermittelten Messergebnisse mindestens 30 Jahre in einer Form aufzubewahren, die eine spätere Einsichtnahme ermöglicht.“ Wer die Messergebnisse nicht speichert, handelt nach § 16 Absatz 1 Nummer 3 ordnungswidrig (siehe Bußgelder und Strafen).'),
   p('Nicht bestätigt: Die Technischen Regeln (TRLV Lärm, TRLV Vibrationen) konkretisieren den „Stand der Technik“ für Messverfahren, Beispiele und Zeitmittelung. Sie waren auf baua.de nicht lesbar (HTTP 403), deshalb sagen wir zu Messverfahren und Mittelungsverfahren im Einzelnen nichts. Fragen Sie die messende Stelle, welche Regeln sie anwendet, und lassen Sie sich das im Messprotokoll bestätigen.')),

  ('Die Zahlen: Auslösewerte und Grenzwerte',
   p('Lärm (' + L6 + '): Es gibt für den Tages-Lärmexpositionspegel und für den Spitzenschalldruckpegel je einen unteren und einen oberen Auslösewert. Der Spitzenschalldruckpegel ist der Höchstwert des momentanen Schalldruckpegels (' + L2 + ' Absatz 4).'),
   ul(['Untere Auslösewerte: Tages-Lärmexpositionspegel 80 dB(A), Spitzenschalldruckpegel 135 dB(C).',
     'Obere Auslösewerte: Tages-Lärmexpositionspegel 85 dB(A), Spitzenschalldruckpegel 137 dB(C).']),
   p('„Bei der Anwendung der Auslösewerte wird die dämmende Wirkung eines persönlichen Gehörschutzes der Beschäftigten nicht berücksichtigt“ (§ 6 Satz 2). Ein Arbeitsplatz mit 91 dB(A) bleibt also ein Arbeitsplatz mit 91 dB(A), auch wenn alle Gehörschutz tragen. Die Dämmung zählt erst bei der Auswahl des Gehörschutzes nach § 8 Absatz 2.'),
   p('Vibrationen (' + L9 + '): Die Werte beziehen sich auf den auf acht Stunden normierten Tages-Vibrationsexpositionswert A(8).'),
   ul(['Hand-Arm-Vibrationen: Auslösewert A(8) = 2,5 m/s², Expositionsgrenzwert A(8) = 5 m/s².',
     'Ganzkörper-Vibrationen: Auslösewert A(8) = 0,5 m/s², Expositionsgrenzwert A(8) = 1,15 m/s² in X- und Y-Richtung und A(8) = 0,8 m/s² in Z-Richtung.']),
   p('Bewertung der Vibrationsexposition (Anhang Nummer 1.1 und 2.1): Die Bewertung „kann mittels einer Schätzung anhand der Herstellerangaben“ und Beobachtung oder durch Messung vorgenommen werden. Der Anhang sagt, woraus A(8) gebildet wird: bei Hand-Arm-Vibrationen aus dem Gesamtwert, der Quadratwurzel aus der Summe der Quadrate der drei Richtungen; bei Ganzkörper-Vibrationen aus dem korrigierten Wert 1,4 awx, 1,4 awy oder awz, der am schnellsten zur Überschreitung führt. Eine Rechenformel für die Zeitnormierung auf acht Stunden steht nicht im Gesetzestext; das ist nicht bestätigt, und wir geben keine eigene Formel an. Die Messstelle muss Ihnen den A(8)-Wert nennen.')),

  ('Was bei welchem Wert zu tun ist',
   p('Die Pflichten der Verordnung beginnen nicht alle am selben Punkt. Der Text unterscheidet „erreicht oder überschritten“ von „überschritten“ und von „überschritten werden kann“. Das ist kein Detail: Bei genau 85 dB(A) gilt eine Pflicht schon, bei genau 80 dB(A) die Angebotsvorsorge noch nicht.'),
   p('Unter den Auslösewerten:'),
   ul(['Die in der Gefährdungsbeurteilung festgelegten Schutzmaßnahmen nach dem Stand der Technik sind durchzuführen (' + L7 + ' Absatz 1, ' + L10 + ' Absatz 1). Der Text nennt dafür keine Schwelle.']),
   p('Untere Auslösewerte (80 dB(A) und 135 dB(C); bei Vibrationen die Auslösewerte):'),
   ul(['Unterweisung sicherstellen, wenn die unteren Auslösewerte „erreicht oder überschritten werden“ können (§ 11 Absatz 1). Bei Vibrationen gilt das für die Auslösewerte.',
     'Geeigneten Gehörschutz zur Verfügung stellen, wenn die unteren Auslösewerte trotz der Maßnahmen nach § 7 Absatz 1 nicht eingehalten werden (§ 8 Absatz 1).',
     'Allgemeine arbeitsmedizinische Beratung bei Überschreiten (§ 11 Absatz 3). Sie kann im Rahmen der Unterweisung erfolgen.',
     'Angebotsvorsorge, wenn die unteren Auslösewerte überschritten werden (ArbMedVV Anhang Teil 3 Absatz 2 Nummer 1); bei Vibrationen, wenn die Auslösewerte überschritten werden (Nummer 2).']),
   p('Obere Auslösewerte (85 dB(A) und 137 dB(C)):'),
   ul(['Der Arbeitgeber trägt dafür Sorge, dass die Beschäftigten den Gehörschutz bestimmungsgemäß verwenden, wenn die Exposition einen oberen Auslösewert erreicht oder überschreitet (§ 8 Absatz 3).',
     'Pflichtvorsorge, wenn die oberen Auslösewerte erreicht oder überschritten werden (ArbMedVV Anhang Teil 3 Absatz 1 Nummer 3).',
     'Arbeitsbereiche, in denen ein oberer Auslösewert überschritten werden kann, sind als Lärmbereiche zu kennzeichnen und, falls technisch möglich, abzugrenzen (§ 7 Absatz 4).',
     'Ein Programm mit technischen und organisatorischen Maßnahmen zur Verringerung der Lärmexposition ist auszuarbeiten und durchzuführen, wenn ein oberer Auslösewert überschritten wird (§ 7 Absatz 5).']),
   p('Vibrationen:'),
   ul(['Wird ein Auslösewert überschritten, braucht der Arbeitgeber ein Programm mit technischen und organisatorischen Maßnahmen zur Verringerung der Exposition durch Vibrationen (§ 10 Absatz 4).',
     'Expositionsgrenzwerte dürfen nicht überschritten werden. Werden sie trotz der Maßnahmen überschritten, muss der Arbeitgeber „unverzüglich die Gründe zu ermitteln und weitere Maßnahmen zu ergreifen“ (§ 10 Absatz 3).',
     'Pflichtvorsorge, wenn die Expositionsgrenzwerte erreicht oder überschritten werden (ArbMedVV Anhang Teil 3 Absatz 1 Nummer 4).'])),

  ('Rangfolge der Maßnahmen bei Lärm (§ 7)',
   p('Die Verordnung gibt die Reihenfolge vor (' + L7 + ' Absatz 1): Die Lärmemission ist am Entstehungsort zu verhindern oder zu verringern. „Technische Maßnahmen haben Vorrang vor organisatorischen Maßnahmen.“ Beides hat Vorrang vor der Verwendung von Gehörschutz: „Die Maßnahmen nach Nummer 1 haben Vorrang vor der Verwendung von Gehörschutz nach § 8.“ Auch das Arbeitsschutzgesetz sagt, individuelle Schutzmaßnahmen seien nachrangig zu anderen Maßnahmen (§ 4 Nummer 5 ArbSchG).'),
   p('Beispiele aus dem Text (§ 7 Absatz 2): alternative Arbeitsverfahren, lärmarme Arbeitsmittel, lärmmindernde Gestaltung der Arbeitsplätze, Abschirmungen oder Kapselungen, Wartungsprogramme sowie die Begrenzung von Dauer und Ausmaß der Exposition.'),
   p('Beispiele für Vibrationen (' + L10 + ' Absatz 2): schwingungsgedämpfte Maschinen, Sitze, die Ganzkörper-Vibrationen wirkungsvoll dämpfen, Wartungsprogramme auch für Fahrbahnen, Begrenzung von Dauer und Intensität der Exposition und „die Bereitstellung von Kleidung für gefährdete Beschäftigte zum Schutz vor Kälte und Nässe“.')),

  ('Gehörschutz: Auswahl, Benutzung, Zustand',
   p('Zur Verfügung stellen (' + L8 + ' Absatz 1): Werden die unteren Auslösewerte trotz der Maßnahmen nach § 7 Absatz 1 nicht eingehalten, hat der Arbeitgeber den Beschäftigten einen geeigneten persönlichen Gehörschutz zur Verfügung zu stellen. Die Kosten darf er nicht den Beschäftigten auferlegen: „Kosten für Maßnahmen nach diesem Gesetz darf der Arbeitgeber nicht den Beschäftigten auferlegen“ (' + AS3 + ' Absatz 3).'),
   p('Auswahl (§ 8 Absatz 2): „Dabei muss unter Einbeziehung der dämmenden Wirkung des Gehörschutzes sichergestellt werden, dass der auf das Gehör des Beschäftigten einwirkende Lärm die maximal zulässigen Expositionswerte“ nicht überschreitet. Diese Werte sind 85 dB(A) und 137 dB(C). Der Gehörschutz muss also so gewählt sein, dass am Ohr höchstens diese Werte ankommen.'),
   p('Benutzung (§ 8 Absatz 3): Erreicht oder überschreitet die Exposition einen oberen Auslösewert, „hat der Arbeitgeber dafür Sorge zu tragen, dass die Beschäftigten den persönlichen Gehörschutz bestimmungsgemäß verwenden“. Zwischen den unteren und den oberen Werten muss der Gehörschutz bereitstehen; die Benutzung schreibt § 8 Absatz 3 dort nicht vor.'),
   p('Zustand (§ 8 Absatz 4): „Der Zustand des ausgewählten persönlichen Gehörschutzes ist in regelmäßigen Abständen zu überprüfen.“ Die Abstände nennt die Verordnung nicht. Die ' + D112 + ' (Empfehlung, kein Gesetz) nennt Sichtprüfungen der Gehörschützer und der Tragegewohnheiten „in regelmäßigen Abständen in Abhängigkeit von den Einsatzbedingungen (mindestens einmal jährlich)“ (Abschnitt 7.10) und eine Sichtprüfung „vor jeder Benutzung“ (Abschnitt 7.11).'),
   p('Die Prüfung der Dämmwirkung beschreibt die DGUV Regel 112-194 (Empfehlung) in Anhang 1 („Rechnerisches Verfahren zur Prüfung auf Einhaltung der MZE“) und Anhang 2 („Methoden der Auswahl von geeignetem Gehörschutz“). Genannt sind dort Oktavband-, HML-, HML-Check- und Spitzenpegel-Methode; die SNR-Methode steht in Abschnitt 6.2.3. Lesen Sie diese Anhänge, wenn Sie Gehörschutz auswählen.'),
   p('CE-Kennzeichnung und Konformitätserklärung: Gehörschutz gegen Risiken durch „schädlicher Lärm“ gehört zur Kategorie III der ' + EUPSA + ' (Anhang I Buchstabe m). Das betrifft das Konformitätsverfahren des Herstellers: Er stellt die EU-Konformitätserklärung aus und bringt die CE-Kennzeichnung an (Artikel 8 Absatz 2) und legt die Erklärung bei oder nennt die Internet-Adresse, unter der sie abrufbar ist (Artikel 8 Absatz 8). Unsere Empfehlung für Ihren Betrieb, keine Pflicht aus der Lärm-Verordnung: Gehörschutz mit CE-Kennzeichnung kaufen und die Konformitätserklärung ablegen. Mehr dazu in ' + GPSA + '.')),

  ('Lärmbereiche kennzeichnen',
   p('Arbeitsbereiche, in denen einer der oberen Auslösewerte überschritten werden kann, sind „als Lärmbereiche zu kennzeichnen und, falls technisch möglich, abzugrenzen“ (' + L7 + ' Absatz 4 Satz 1). Das Wort „kann“ ist wichtig: Die Pflicht hängt nicht daran, dass der Wert jeden Tag überschritten wird, sondern daran, dass er in dem Bereich überschritten werden kann.'),
   p('Aufenthalt: „In diesen Bereichen dürfen sich Beschäftigte nur aufhalten, wenn das Arbeitsverfahren dies erfordert und die Beschäftigten eine geeignete persönliche Schutzausrüstung verwenden“ (§ 7 Absatz 4 Satz 2). Beide Bedingungen müssen erfüllt sein: Ohne Notwendigkeit aus dem Arbeitsverfahren ist der Aufenthalt nicht erlaubt, und wer sich dort aufhält, trägt geeignete persönliche Schutzausrüstung.'),
   p('Praxis nach DGUV Regel 112-194 (Empfehlung, kein Gesetz): Lärmbereiche sind durch das Gebotszeichen M003 „Gehörschutz benutzen“ gekennzeichnet; bei ortsveränderlichen Lärmbereichen wird das Zeichen am Arbeitsmittel angebracht (Abschnitt 5.1.2).'),
   p('Maßnahmenprogramm (§ 7 Absatz 5): Wird ein oberer Auslösewert überschritten, hat der Arbeitgeber „ein Programm mit technischen und organisatorischen Maßnahmen zur Verringerung der Lärmexposition auszuarbeiten und durchzuführen“. Der Text verlangt also nicht nur das Ausarbeiten, sondern auch das Durchführen; wer das Programm nicht durchführt, handelt nach § 16 Absatz 1 Nummer 6 ordnungswidrig.')),

  ('Unterweisung und arbeitsmedizinische Beratung (§ 11)',
   p('Wenn bei Lärm die unteren Auslösewerte oder bei Vibrationen die Auslösewerte „erreicht oder überschritten werden“ können, stellt der Arbeitgeber sicher, dass die Beschäftigten eine Unterweisung auf Grundlage der Gefährdungsbeurteilung erhalten (' + L11 + ' Absatz 1). Sie muss „vor Aufnahme der Beschäftigung und danach in regelmäßigen Abständen, jedoch immer bei wesentlichen Änderungen der belastenden Tätigkeit“ erfolgen.'),
   p('Wie oft? Die Lärm- und Vibrations-Verordnung nennt keine Jahresfrist; der Wortlaut ist „in regelmäßigen Abständen“. Eine Jahresfrist steht in anderen Texten, die daneben gelten: in ' + ST6 + ' Absatz 4 („Danach sind sie mindestens jährlich zu wiederholen“) für die Unterweisung zur Arbeitsstätte nach der ArbStättV und in § 4 Absatz 1 der ' + D1 + ' für alle Versicherten („mindestens aber einmal jährlich“, die Unterweisung „muss dokumentiert werden“). Die Muster-Fassung ist nicht überall verbindlich; verbindlich ist die Fassung Ihrer Berufsgenossenschaft oder Unfallkasse. Für den Gehörschutz empfiehlt zusätzlich die DGUV Regel 112-194 (Empfehlung) mindestens einmal jährlich eine Unterweisung mit praktischen Übungen zum Einsetzen und Verwenden (Abschnitt 7.2). In Abschnitt 9.2 verweist sie dafür auf § 4 der DGUV Vorschrift 1.'),
   p('Bei „qualifizierter Benutzung“ nennt die Regel eine Unterweisung mit praktischen Übungen, „mindestens viermal jährlich“ wiederholt, als Voraussetzung; die Durchführung „muss dokumentiert werden“. Ab LEX,8h = 110 dB(A) nennt die Regel nach TRLV Lärm „besondere Schutzmaßnahmen“. Beides ist eine Empfehlung der DGUV Regel; den Inhalt der TRLV Lärm haben wir nicht gelesen.'),
   p('Mindestinhalt (§ 11 Absatz 2):'),
   ul(['Art der Gefährdung,', 'die getroffenen Maßnahmen,', 'Expositionsgrenzwerte und Auslösewerte,', 'die Ergebnisse der Ermittlung der Exposition mit Erläuterung,', 'sachgerechte Verwendung der persönlichen Schutzausrüstung,', 'die Voraussetzungen, unter denen die Beschäftigten Anspruch auf arbeitsmedizinische Vorsorge haben, und deren Zweck,', 'die Handhabung der Arbeitsmittel,', 'Hinweise zur Erkennung und Meldung möglicher Gesundheitsschäden.']),
   p('Die Unterweisung muss „in einer für die Beschäftigten verständlichen Form und Sprache“ erfolgen. Allgemein zur Unterweisung lesen Sie ' + GUW + '.'),
   p('Beratung (§ 11 Absatz 3): Ab dem Überschreiten der unteren Auslösewerte (Lärm) beziehungsweise der Auslösewerte (Vibrationen) müssen die Beschäftigten „eine allgemeine arbeitsmedizinische Beratung erhalten“. „Die arbeitsmedizinische Beratung kann im Rahmen der Unterweisung nach Absatz 1 erfolgen.“')),

  ('Arbeitsmedizinische Vorsorge (ArbMedVV Anhang Teil 3)',
   ul(['Pflichtvorsorge: Lärm, wenn die oberen Auslösewerte (85 dB(A) beziehungsweise 137 dB(C)) erreicht oder überschritten werden; Vibrationen, wenn die Expositionsgrenzwerte erreicht oder überschritten werden (Teil 3 Absatz 1 Nummer 3 und 4).',
     'Angebotsvorsorge: Lärm, wenn die unteren Auslösewerte überschritten werden; Vibrationen, wenn die Auslösewerte überschritten werden (Teil 3 Absatz 2 Nummer 1 und 2).']),
   p('Der Gehörschutz zählt bei diesen Werten nicht mit. Bei Pflichtvorsorge darf der Arbeitgeber „eine Tätigkeit nur ausüben lassen“, wenn der oder die Beschäftigte an der Pflichtvorsorge teilgenommen hat (' + AMV4 + ' Absatz 2). Die Pflichtvorsorge muss „vor Aufnahme der Tätigkeit und anschließend in regelmäßigen Abständen“ veranlasst werden (§ 4 Absatz 1).'),
   p('Angebotsvorsorge (' + AMV5 + ' Absatz 1): Der Arbeitgeber muss sie anbieten. „Das Ausschlagen eines Angebots entbindet den Arbeitgeber nicht von der Verpflichtung, weiter regelmäßig Angebotsvorsorge anzubieten.“'),
   p('Vorsorgekartei (' + AMV3 + ' Absatz 4): Die Angaben sind bis zur Beendigung des Beschäftigungsverhältnisses aufzubewahren und anschließend zu löschen, „es sei denn, dass Rechtsvorschriften oder die nach § 9 Absatz 4 bekannt gegebenen Regeln etwas anderes bestimmen“.'),
   p('Nicht bestätigt: Konkrete Fristen in Monaten stehen nicht im Verordnungstext, sondern in der Arbeitsmedizinischen Regel AMR 2.1, die wir nicht gelesen haben. Fragen Sie Ihre Betriebsärztin oder Ihren Betriebsarzt nach den Terminen. Mehr zur Vorsorge allgemein in ' + GVO + '.')),

  ('Was Sie aufbewahren müssen und wie lange',
   ul(['Messergebnisse: mindestens 30 Jahre, „in einer Form aufzubewahren, die eine spätere Einsichtnahme ermöglicht“ (' + L4 + ' Absatz 1 Satz 4). Wer sie nicht speichert, begeht eine Ordnungswidrigkeit (§ 16 Absatz 1 Nummer 3).',
     'Gefährdungsbeurteilung: dokumentieren, unabhängig von der Zahl der Beschäftigten, und aktualisieren bei maßgeblichen Veränderungen der Arbeitsbedingungen (§ 3 Absatz 4). Eine feste Aufbewahrungsfrist für die Beurteilung selbst nennt der gelesene Text nicht.',
     'Unterweisung: Nach § 4 Absatz 1 der DGUV Vorschrift 1 (Muster-Fassung) „muss“ sie dokumentiert werden. Die Lärm-Verordnung selbst nennt keinen Nachweis über die Unterweisung.',
     'Vorsorgekartei: bis zur Beendigung des Beschäftigungsverhältnisses, mit dem genannten Vorbehalt anderer Vorschriften (ArbMedVV § 3 Absatz 4).',
     'Konformitätserklärung des Gehörschutzes: unsere Empfehlung, kein Gesetzestext der Lärm-Verordnung.']),
   p('Die 30 Jahre gelten für die Dokumentation über die ermittelten Messergebnisse, zum Beispiel das Messprotokoll. Welche Angaben das Protokoll enthalten muss, schreibt die Verordnung nicht vor. Eine kürzere Aufbewahrung, etwa nach fünf Jahren, erfüllt die Pflicht nicht.')),

  ('Beispiel, von uns erstellt, kein amtliches Muster: Tischlerei Muster',
   p('Der Betrieb ist erfunden („Tischlerei Muster“, 9 Beschäftigte). Alle Zahlen sind angenommene Messwerte, keine Messungen. Das Zeitmittel rechnet die Zeit mit dem Energiemittel, wie es die Definition des Tages-Lärmexpositionspegels als „der über die Zeit gemittelte Lärmexpositionspegel bezogen auf eine Achtstundenschicht“ (' + L2 + ' Absatz 2) nahelegt. Der Gesetzestext nennt keine Formel; die Rechnung ist unsere und nicht amtlich bestätigt. Alle Ergebnisse wurden mit einem Skript gerechnet.'),
   p('Tätigkeiten eines Tischlers an einem Tag in der Werkstatt (angenommen):'),
   ul(['Tischkreissäge und Hobelmaschine: 2,0 Stunden bei 96 dB(A).', 'Schleifen, Handmaschinen: 3,0 Stunden bei 88 dB(A).', 'Montage und Lager: 3,0 Stunden bei 78 dB(A).']),
   p('Ergebnis: Die Teilbeiträge 90,0 dB(A), 83,7 dB(A) und 73,7 dB(A) energetisch addiert ergeben LEX,8h = 91,0 dB(A). Das liegt über dem oberen Auslösewert von 85 dB(A).'),
   p('Ein ruhigerer Tag (Kreissäge nur 0,5 Stunden, Schleifen 3,0 Stunden, Montage 4,5 Stunden): LEX,8h = 87,2 dB(A), also immer noch über 85 dB(A). Die Verordnung nennt außer § 15 Absatz 2 (Wochen-Lärmexpositionspegel, nur mit Behördenzulassung) keine Mittelungsregel über mehrere Tage. Unsere vorsichtige Annahme für das Beispiel: Der Betrieb richtet sich nach den lauten Tagen und stuft als „oberer Auslösewert“ ein. Beide Tage liegen ohnehin über 85 dB(A).'),
   p('Was daraus folgt (nach dem Gesetzestext):'),
   ol(['Die Werkstatt wird als Lärmbereich gekennzeichnet (Gebotszeichen M003 nach DGUV Regel 112-194, Empfehlung) und, falls technisch möglich, abgegrenzt (§ 7 Absatz 4).',
     'Der Betrieb schreibt ein Maßnahmenprogramm (§ 7 Absatz 5), zum Beispiel: Absaugung kapseln, Sägeblätter warten, die lauteste Maschine ersetzen.',
     'Der Betrieb wählt Gehörschutz so aus, dass unter Einbeziehung der Dämmung am Ohr 85 dB(A) nicht überschritten werden, und stellt die Benutzung sicher (§ 8 Absatz 2 und 3). Die Prüfung der Dämmwirkung beschreibt die DGUV Regel 112-194 (Empfehlung) in ihren Anhängen 1 und 2; für das Beispiel wurde sie nicht nachgerechnet.',
     'Pflichtvorsorge nach ArbMedVV für alle Tischler in der Werkstatt, bevor sie dort arbeiten (§ 4 Absatz 2 ArbMedVV); Unterweisung nach § 11; Vorsorgekartei.',
     'Das Messprotokoll mit Datum, Ort, Gerät und Messfirma wird abgelegt. Gemessen am 14. Oktober 2026 heißt: Aufbewahrung mindestens bis zum 14. Oktober 2056.']),
   p('Für die Übersicht legt der Betrieb eine Tabelle an mit den Spalten: Arbeitsplatz, Pegel, Messdatum, Messfirma, Lärmbereich ja oder nein, Gehörschutz-Typ, Unterweisung am, Vorsorge am.')),

  ('Bußgelder und Strafen, nur wie der Text sie nennt',
   p('Rahmen: Nach ' + L16 + ' Absatz 1 LärmVibrationsArbSchV handelt „im Sinne des § 25 Abs. 1 Nr. 1 des Arbeitsschutzgesetzes“ ordnungswidrig, wer vorsätzlich oder fahrlässig gegen die genannten Pflichten verstößt. Der Rahmen steht in § 25 Absatz 2 ArbSchG (' + AS25 + '): Geldbuße bis zu fünftausend Euro. Fahrlässiges Handeln kann im Höchstmaß nur mit der Hälfte geahndet werden, also bis 2.500 Euro (' + O17 + ' Absatz 2: „so kann fahrlässiges Handeln im Höchstmaß nur mit der Hälfte des angedrohten Höchstbetrages der Geldbuße geahndet werden“).'),
   p('Die Tatbestände in § 16 Absatz 1 (die Nummern 12 und 13 sind weggefallen):'),
   ul(['Nummer 1 (§ 3 Absatz 1 Satz 2): Exposition nicht ermittelt und bewertet.',
     'Nummer 2 (§ 3 Absatz 4): Gefährdungsbeurteilung nicht dokumentiert oder Angaben fehlen.',
     'Nummer 3 (§ 4 Absatz 1): Messungen nicht nach dem Stand der Technik oder Messergebnisse nicht gespeichert.',
     'Nummer 4 (§ 5): Gefährdungsbeurteilung nicht von Fachkundigen oder Messungen nicht von Fachkundigen durchgeführt.',
     'Nummer 5 (§ 7 Absatz 4 Satz 1): Lärmbereiche nicht gekennzeichnet oder abgegrenzt.',
     'Nummer 6 (§ 7 Absatz 5 Satz 1): Lärm-Maßnahmenprogramm nicht durchgeführt.',
     'Nummer 7 (§ 8 Absatz 1 mit Absatz 2): Gehörschutz nicht zur Verfügung gestellt.',
     'Nummer 8 (§ 8 Absatz 3): Benutzung des Gehörschutzes nicht sichergestellt.',
     'Nummer 9 (§ 10 Absatz 3 Satz 1): Vibrations-Expositionsgrenzwerte überschritten.',
     'Nummer 10 (§ 10 Absatz 4 Satz 1): Vibrations-Maßnahmenprogramm nicht durchgeführt.',
     'Nummer 11 (§ 11 Absatz 1): Unterweisung nicht sichergestellt.']),
   p('Nicht in der Liste (geprüft): § 8 Absatz 4 (Zustand des Gehörschutzes prüfen) und § 11 Absatz 3 (arbeitsmedizinische Beratung), ebenso § 7 Absatz 4 Satz 2 und § 10 Absatz 3 Satz 2. Eine Pflicht ohne Bußgeldtatbestand ist trotzdem eine Pflicht.'),
   p('Vorsorge (' + AMV10 + ' Absatz 1): Wer Pflichtvorsorge nicht oder nicht rechtzeitig veranlasst, eine Tätigkeit ohne Pflichtvorsorge ausüben lässt, die Vorsorgekartei nicht, nicht richtig oder nicht vollständig führt oder Angebotsvorsorge nicht oder nicht rechtzeitig anbietet, handelt ebenfalls „im Sinne des § 25 Abs. 1 Nr. 1“ ArbSchG ordnungswidrig. Der Rahmen ist derselbe: bis fünftausend Euro, bei Fahrlässigkeit bis 2.500 Euro (§ 17 Absatz 2 OWiG).'),
   p('Strafe: Wer durch eine dieser Handlungen, wenn sie vorsätzlich begangen wird, Leben oder Gesundheit eines Beschäftigten gefährdet, ist nach § 26 Nummer 2 ArbSchG strafbar (Freiheitsstrafe bis zu einem Jahr oder Geldstrafe) (§ 16 Absatz 2 LärmVibrationsArbSchV, § 10 Absatz 2 ArbMedVV, ' + AS26 + ').'),
   p('Ausnahmen (' + L15 + '): Die zuständige Behörde kann „auf schriftlichen oder elektronischen Antrag“ Ausnahmen von den §§ 7 und 10 zulassen, wenn die Durchführung der Vorschrift „im Einzelfall zu einer unverhältnismäßigen Härte führen würde und die Abweichung mit dem Schutz der Beschäftigten vereinbar ist“. Beide Bedingungen müssen vorliegen. Die Ausnahmen sind „spätestens nach vier Jahren zu überprüfen“. Ausnahmen von anderen Paragrafen sieht § 15 Absatz 1 nicht vor. § 15 Absatz 2 erlaubt auf Antrag nur, statt des Tages- den Wochen-Lärmexpositionspegel zu verwenden (höchstens 85 dB(A), durch Messung nachgewiesen).'),
   p('Nicht bestätigt: Welche Bußgelder tatsächlich verhängt werden, steht in keinem gelesenen Text. Wir nennen nur die Rahmen aus dem Gesetz.')),

  ('So lesen Sie „erreicht“, „überschritten“ und „überschritten werden kann“',
   p('Die Verordnung benutzt für den Beginn der Pflichten drei verschiedene Wendungen. Wer sie verwechselt, ordnet einen Arbeitsplatz falsch ein. Die folgende Lesehilfe hält sich an den Wortlaut der gelesenen Texte; die Folgerungen für genau 80 und genau 85 dB(A) ergeben sich aus diesem Wortlaut.'),
   ul(['„erreicht oder überschritten werden“ können (§ 11 Absatz 1, Unterweisung): Die Pflicht beginnt schon, wenn nach der Beurteilung möglich ist, dass die unteren Auslösewerte erreicht werden.',
     '„überschritten werden kann“ (§ 7 Absatz 4, Lärmbereich): Maßgeblich ist ein oberer Auslösewert, und zwar die Möglichkeit der Überschreitung im Arbeitsbereich.',
     'Nur „überschritten“ (§ 7 Absatz 5, Maßnahmenprogramm; § 8 Absatz 1, Gehörschutz zur Verfügung stellen, dort „nicht eingehalten“; § 11 Absatz 3, Beratung, „ab dem Überschreiten“; ArbMedVV Teil 3 Absatz 2, Angebotsvorsorge): Die Pflicht beginnt erst oberhalb des Wertes. Bei genau 80 dB(A) ist also die Angebotsvorsorge noch nicht fällig.',
     '„Erreicht oder überschreitet“ (§ 8 Absatz 3, Benutzung des Gehörschutzes) und „erreicht oder überschritten werden“ (ArbMedVV Teil 3 Absatz 1 Nummer 3, Pflichtvorsorge): Die Pflicht beginnt schon beim Wert selbst. Bei genau 85 dB(A) gilt also die Pflichtvorsorge.']),
   p('Für den Spitzenschalldruckpegel gelten dieselben Wendungen mit den Werten 135 dB(C) und 137 dB(C). Der Tages-Lärmexpositionspegel und der Spitzenschalldruckpegel sind getrennte Kriterien: § 7 Absatz 4 spricht von „einer der oberen Auslösewerte für Lärm (LEX,8h, LpC,peak)“, die ArbMedVV von 85 dB(A) „beziehungsweise“ 137 dB(C). Bei den Vibrationen ersetzen die Auslösewerte (2,5 m/s² Hand-Arm, 0,5 m/s² Ganzkörper) die unteren Lärmwerte, und die Expositionsgrenzwerte (5 m/s² Hand-Arm, 1,15 m/s² in X- und Y-Richtung und 0,8 m/s² in Z-Richtung Ganzkörper) bilden die Obergrenze, die nicht überschritten werden darf.')),

  ('Der Ablauf im Betrieb in sieben Schritten',
   p('Die folgende Reihenfolge ergibt sich aus den gelesenen Texten; die Gliederung in Schritte ist unsere Hilfe, kein amtliches Verfahren.'),
   ol(['Feststellen, ob Beschäftigte Lärm oder Vibrationen ausgesetzt sind oder sein können (§ 3 Absatz 1).',
     'Informationen beschaffen: Herstellerangaben und andere ohne weiteres zugängliche Quellen. Ist die Einhaltung der Werte damit nicht sicher zu ermitteln, von fachkundigen Personen messen lassen (§§ 3, 4, 5).',
     'Jeden Arbeitsplatz einordnen, ohne Berücksichtigung des Gehörschutzes (§ 6 Satz 2), und die Gefährdungsbeurteilung dokumentieren (§ 3 Absatz 4).',
     'Technische Maßnahmen vor organisatorischen, beide vor Gehörschutz (§ 7 Absatz 1); bei Vibrationen die Maßnahmen nach § 10 Absatz 2.',
     'Gehörschutz auswählen und zur Verfügung stellen (§ 8 Absätze 1 und 2), bei oberen Werten die Benutzung sicherstellen (§ 8 Absatz 3), Lärmbereiche kennzeichnen (§ 7 Absatz 4) und das Maßnahmenprogramm ausarbeiten und durchführen (§ 7 Absatz 5, § 10 Absatz 4).',
     'Unterweisen (§ 11 Absatz 1), arbeitsmedizinisch beraten (§ 11 Absatz 3) und Vorsorge veranlassen oder anbieten (ArbMedVV).',
     'Messergebnisse 30 Jahre aufbewahren, den Gehörschutz in regelmäßigen Abständen prüfen und die Beurteilung bei maßgeblichen Veränderungen aktualisieren (§ 4 Absatz 1, § 8 Absatz 4, § 3 Absatz 4).']),
   p('Lärm und Vibration werden „unabhängig voneinander“ beurteilt und erst danach in der Gefährdungsbeurteilung zusammengeführt (§ 3 Absatz 3); Gehörschutz und Lärmbereich betreffen nur den Lärm, für Vibrationen gelten die Maßnahmen nach § 10. Bei gleichzeitiger Belastung durch Lärm, ototoxische Substanzen oder Vibrationen sind mögliche Wechsel- oder Kombinationswirkungen zu berücksichtigen.')),

  ('Vibrationen: Was Sie tun, wenn die Werte erreicht sind',
   p('Für Vibrationen nennt die Verordnung kein Gehörschutz-Gegenstück, sondern Maßnahmen an der Quelle (' + L10 + ' Absatz 2): schwingungsgedämpfte Maschinen, Sitze, die Ganzkörper-Vibrationen wirkungsvoll dämpfen, Wartungsprogramme auch für Fahrbahnen, Begrenzung von Dauer und Intensität der Exposition und die Bereitstellung von Kleidung für gefährdete Beschäftigte zum Schutz vor Kälte und Nässe. Die Beurteilung nennt ausdrücklich besondere Arbeitsbedingungen wie Tätigkeiten bei niedrigen Temperaturen.'),
   p('Wird ein Auslösewert überschritten, ist ein Programm mit technischen und organisatorischen Maßnahmen auszuarbeiten und durchzuführen (§ 10 Absatz 4); wer es nicht durchführt, handelt nach § 16 Absatz 1 Nummer 10 ordnungswidrig. Wird ein Expositionsgrenzwert trotz Maßnahmen überschritten, sind unverzüglich die Gründe zu ermitteln und weitere Maßnahmen zu ergreifen (§ 10 Absatz 3 Satz 2). Das Überschreiten eines Expositionsgrenzwertes ist selbst ein Bußgeldtatbestand (§ 16 Absatz 1 Nummer 9); die Ermittlung der Gründe nach Satz 2 steht dagegen nicht im Katalog.'),
   p('Bei beidhändig geführten Geräten wird an jeder Hand gemessen und der höhere Wert verwendet (Anhang Nummer 1.2). Bei Gabelstaplern, Baumaschinen und anderen Fahrzeugen prüfen Sie die Ganzkörper-Werte; Ganzkörper-Vibrationen sind Schwingungen, die auf den gesamten Körper übertragen werden (§ 2 Absatz 5 Nummer 2). Wie bei Hand-Arm-Vibrationen gilt, dass die Bewertung mittels einer Schätzung anhand der Herstellerangaben und Beobachtung oder durch Messung erfolgen kann (Anhang Nummer 1.1 und 2.1). Nicht bestätigt: die Formel zur Zeitnormierung auf acht Stunden.')),

  ('Häufige Fehler',
   ol(['„Wir haben nur wenige Mitarbeiter, also keine Dokumentation.“ Falsch: Die Dokumentation gilt „unabhängig von der Zahl der Beschäftigten“ (§ 3 Absatz 4).',
     'Gehörschutz wird ausgegeben, aber der Lärmbereich nicht gekennzeichnet. Wo ein oberer Auslösewert überschritten werden kann, ist zu kennzeichnen (§ 7 Absatz 4).',
     'Die Dämmung des Gehörschutzes wird bei der Einstufung mitgerechnet. § 6 Satz 2 verbietet das; die Dämmung zählt erst bei der Auswahl nach § 8 Absatz 2.',
     'Messprotokolle werden nach fünf Jahren entsorgt. Gefordert sind mindestens 30 Jahre.',
     'Vorsorge nur „angeboten“, obwohl sie Pflicht ist: Pflichtvorsorge gilt, wenn 85 dB(A) oder 137 dB(C) erreicht oder überschritten werden (ArbMedVV Anhang Teil 3 Absatz 1 Nummer 3).',
     'Keine Unterweisung, weil es „nur ein paar Minuten laut“ ist. Entscheidend ist der Tages-Lärmexpositionspegel; zusätzlich zählt der Spitzenschalldruckpegel (135 beziehungsweise 137 dB(C)).',
     'Vibrationen vergessen (Schlagbohrer, Stampfer, Gabelstapler, Baumaschinen): Hand-Arm und Ganzkörper sind eigene Werte.'])),

  ('Was Sie noch prüfen sollten',
   ol(['Die TRLV Lärm und die TRLV Vibrationen auf baua.de (vom Server aus HTTP 403, von uns nicht gelesen): Messverfahren, Beispiele, Zeitmittelung. Sie konkretisieren die Verordnung („Stand der Technik“).',
     'Die Arbeitsmedizinische Regel AMR 2.1 (Fristen für die Vorsorge) auf baua.de oder bei Ihrer Berufsgenossenschaft.',
     'DGUV Regel 112-194 (Empfehlung) Anhang 1 (Prüfung auf Einhaltung der maximal zulässigen Expositionswerte) und Anhang 2 (Auswahlmethoden), wenn Sie Gehörschutz auswählen; die SNR-Methode steht in Abschnitt 6.2.3.',
     'Ob Ihre Berufsgenossenschaft branchenspezifische Lärmlisten hat, zum Beispiel für Holz und Metall. Das haben wir nicht gelesen.',
     'Die Schwellen für Jugendliche, Schwangere (Mutterschutz) und Leiharbeiter: Dafür gelten eigene Vorschriften.',
     'Ob die ArbMedVV oder die LärmVibrationsArbSchV seit dem 5. Dezember 2026 geändert wurden.'])),

  ('Wie Sie das im Alltag dokumentieren',
   p('Der Gesetzestext schreibt kein Formular vor. Er verlangt eine dokumentierte Gefährdungsbeurteilung, gespeicherte Messergebnisse und, über die DGUV Vorschrift 1 und die ArbMedVV, einen Unterweisungsnachweis und eine Vorsorgekartei. Eine praktische Ordnung ist eine Zeile je Arbeitsplatz. Das ist unsere Empfehlung, kein amtliches Muster.'),
   ul(['Arbeitsplatz oder Maschine und die Beschäftigten, die dort arbeiten,',
     'Pegel (Tages-Lärmexpositionspegel und Spitzenschalldruckpegel) beziehungsweise A(8) bei Vibrationen, mit Quelle: Herstellerangabe oder Messung,',
     'Messdatum, messende Stelle, und das Datum, bis zu dem das Protokoll aufbewahrt wird (Messdatum plus 30 Jahre),',
     'Einstufung: unter den unteren Werten, bei oder über den unteren, bei oder über den oberen Werten,',
     'Lärmbereich ja oder nein und Art der Kennzeichnung,',
     'Gehörschutz-Typ, Datum der letzten Zustandsprüfung,',
     'Unterweisung am, Vorsorge am (Pflicht- oder Angebotsvorsorge).']),
   p('Tragen Sie die Termine für Unterweisung, Zustandsprüfung des Gehörschutzes und Vorsorge in einen Terminplan ein und halten Sie fest, wenn sich der Arbeitsplatz wesentlich ändert. Eine neue Maschine, ein anderes Arbeitsverfahren oder eine längere Einsatzdauer können maßgebliche Veränderungen der Arbeitsbedingungen sein, bei denen die Gefährdungsbeurteilung zu aktualisieren ist (§ 3 Absatz 4); bei wesentlichen Änderungen der belastenden Tätigkeit ist „immer“ zu unterweisen (§ 11 Absatz 1).'),
   p('Eine solche Übersicht ersetzt weder die Messung durch eine fachkundige Person noch die Pflichten aus den oben genannten Texten. Sie hilft nur, bei einer Nachfrage der Behörde oder der Berufsgenossenschaft zu zeigen, was Sie wann festgestellt und veranlasst haben.')),

  ('Verwandte Seiten', ul([GGB, GUW, GVO, GPSA,
     gl('mutterschutz-gefaehrdungsbeurteilung', 'Mutterschutz im Betrieb: Gefährdungsbeurteilung, Meldung und Fristen'),
     gl('gabelstapler-pruefung-flurfoerderzeuge', 'Gabelstapler und Flurförderzeuge prüfen'),
     gl('betriebsarzt-fachkraft-arbeitssicherheit-asig-dguv-v2', 'Betriebsarzt und Fachkraft für Arbeitssicherheit')])),
 ],
 faq=[
  ('Gilt die Verordnung auch für mein Kleinunternehmen?', 'Ja. Sie gilt für „die Beschäftigten“, ohne Mindestgröße (§ 1 Absatz 1). Die Dokumentationspflicht gilt ausdrücklich „unabhängig von der Zahl der Beschäftigten“ (§ 3 Absatz 4).'),
  ('Ab wann muss ich überhaupt etwas tun?', 'Sie müssen zuerst feststellen, ob Lärm oder Vibrationen vorkommen, und die Gefährdung beurteilen (§ 3 Absatz 1). Die festgelegten Schutzmaßnahmen nach dem Stand der Technik sind dann durchzuführen (§ 7 Absatz 1, § 10 Absatz 1), auch unterhalb der Auslösewerte. Zusätzliche Pflichten (Gehörschutz, Unterweisung, Lärmbereich, Maßnahmenprogramm, Vorsorge) hängen an den Auslösewerten und Grenzwerten (§§ 6 bis 11, ArbMedVV).'),
  ('Was bedeuten 80 und 85 dB(A)?', 'Das sind die unteren und oberen Auslösewerte für den Tages-Lärmexpositionspegel (§ 6). Die Dämmung des Gehörschutzes wird dabei nicht abgezogen.'),
  ('Was sind 135 und 137 dB(C)?', 'Auslösewerte für den Spitzenschalldruckpegel, also den höchsten momentanen Schalldruckpegel (§ 2 Absatz 4, § 6).'),
  ('Muss ich messen lassen?', 'Nur wenn sich die Einhaltung der Werte nicht sicher ermitteln lässt; Informationen vom Hersteller dürfen genutzt werden (§ 3 Absatz 1). Messungen dürfen nur fachkundige Personen mit geeigneten Einrichtungen durchführen (§ 5).'),
  ('Wer darf die Gefährdungsbeurteilung machen?', 'Fachkundige Personen; das können Betriebsarzt und Fachkraft für Arbeitssicherheit sein (§ 5). Haben Sie das Wissen nicht selbst, lassen Sie sich beraten.'),
  ('Wie lange muss ich Messergebnisse aufbewahren?', 'Mindestens 30 Jahre, in einer Form, die spätere Einsichtnahme ermöglicht (§ 4 Absatz 1 Satz 4).'),
  ('Muss ich Gehörschutz zahlen?', 'Der Arbeitgeber muss ihn „zur Verfügung stellen“ (§ 8 Absatz 1). Kosten für Maßnahmen nach dem Arbeitsschutzgesetz darf der Arbeitgeber nicht den Beschäftigten auferlegen (§ 3 Absatz 3 ArbSchG).'),
  ('Ab wann ist Gehörschutz Pflicht für die Beschäftigten?', 'Erreicht oder überschreitet die Exposition einen oberen Auslösewert (85 dB(A) oder 137 dB(C)), muss der Arbeitgeber dafür sorgen, dass er „bestimmungsgemäß“ verwendet wird (§ 8 Absatz 3). Über den unteren, aber unter den oberen Werten muss er ihn zur Verfügung stellen (§ 8 Absatz 1); die Benutzung schreibt § 8 Absatz 3 dann nicht vor.'),
  ('Was ist ein Lärmbereich?', 'Ein Arbeitsbereich, in dem einer der oberen Auslösewerte überschritten werden kann; er ist zu kennzeichnen und, falls technisch möglich, abzugrenzen (§ 7 Absatz 4). Die DGUV Regel 112-194 (Empfehlung) nennt als Kennzeichen das Gebotszeichen M003.'),
  ('Darf sich jemand im Lärmbereich aufhalten, der keinen Gehörschutz trägt?', 'Aufenthalt nur, wenn das Arbeitsverfahren dies erfordert und geeignete persönliche Schutzausrüstung benutzt wird (§ 7 Absatz 4 Satz 2).'),
  ('Muss ich den Gehörschutz kontrollieren?', 'Ja, „in regelmäßigen Abständen“ (§ 8 Absatz 4). Die Abstände nennt die Verordnung nicht. Die DGUV Regel 112-194 (Empfehlung) nennt Sichtprüfungen der Gehörschützer und der Tragegewohnheiten „in regelmäßigen Abständen in Abhängigkeit von den Einsatzbedingungen (mindestens einmal jährlich)“ (Abschnitt 7.10) und eine Sichtprüfung „vor jeder Benutzung“ (Abschnitt 7.11).'),
  ('Wie oft muss ich unterweisen?', 'Vor Aufnahme der Beschäftigung, danach „in regelmäßigen Abständen“ und immer bei wesentlichen Änderungen (§ 11 Absatz 1). Eine feste Frist nennt die LärmVibrationsArbSchV nicht. Mindestens jährlich verlangen aber andere Vorschriften die Unterweisung: § 4 Absatz 1 DGUV Vorschrift 1 (Muster; verbindlich ist die Fassung Ihrer Berufsgenossenschaft oder Unfallkasse) für alle Versicherten und § 6 Absatz 4 ArbStättV für die Unterweisung zur Arbeitsstätte. Die DGUV Regel 112-194 (Empfehlung) rät für den Gehörschutz mindestens einmal jährlich zu einer Unterweisung mit praktischen Übungen.'),
  ('Wann ist arbeitsmedizinische Vorsorge Pflicht?', 'Pflichtvorsorge, wenn bei Lärm 85 dB(A) oder 137 dB(C) „erreicht oder überschritten“ werden, bei Vibrationen die Expositionsgrenzwerte. Angebotsvorsorge, wenn bei Lärm 80 dB(A) oder 135 dB(C) „überschritten“ werden, bei Vibrationen die Auslösewerte (ArbMedVV Anhang Teil 3 Absatz 1 Nummer 3 und 4, Absatz 2 Nummer 1 und 2). Gehörschutz zählt dabei nicht mit.'),
  ('Was heißt „Angebotsvorsorge“?', 'Sie müssen die Vorsorge anbieten; das Ausschlagen entbindet nicht von weiterem regelmäßigem Angebot (§ 5 Absatz 1 ArbMedVV).'),
  ('Darf ich jemanden ohne Pflichtvorsorge arbeiten lassen?', 'Nein. „Der Arbeitgeber darf eine Tätigkeit nur ausüben lassen, wenn der oder die Beschäftigte an der Pflichtvorsorge teilgenommen hat“ (§ 4 Absatz 2 ArbMedVV).'),
  ('Was gilt bei Vibrationen von Handmaschinen?', 'Hand-Arm-Vibrationen: Auslösewert 2,5 m/s², Grenzwert 5 m/s² (§ 9 Absatz 1). Die Bewertung kann über Herstellerangaben und Beobachtung erfolgen (Anhang 1.1).'),
  ('Und bei Staplern und Baumaschinen?', 'Ganzkörper-Vibrationen: Auslösewert 0,5 m/s², Grenzwerte 1,15 m/s² (X, Y) und 0,8 m/s² (Z) (§ 9 Absatz 2). Schwingungsdämpfende Sitze sind als Beispielmaßnahme genannt (§ 10 Absatz 2 Nummer 3).'),
  ('Was passiert, wenn ich nichts dokumentiere?', 'Eine nicht dokumentierte Gefährdungsbeurteilung ist ordnungswidrig, Geldbuße bis fünftausend Euro, bei Fahrlässigkeit bis 2.500 Euro (§ 16 Absatz 1 Nummer 2 LärmVibrationsArbSchV, § 25 Absatz 2 ArbSchG, § 17 Absatz 2 OWiG).'),
  ('Gilt das auch für Schüler und Auszubildende?', 'Schülerinnen und Schüler, Studierende und sonstige in Ausbildungseinrichtungen tätige Personen, die bei ihren Tätigkeiten Lärm und Vibrationen ausgesetzt sind, stehen den Beschäftigten gleich (§ 2 Absatz 9). Auszubildende im Betrieb sind „die zu ihrer Berufsbildung Beschäftigten“ und damit Beschäftigte nach § 2 Absatz 2 Nummer 2 ArbSchG.'),
  ('Kann die Behörde mich befreien?', 'Ausnahmen von den §§ 7 und 10 sind auf schriftlichen oder elektronischen Antrag möglich, wenn die Vorschrift im Einzelfall zu einer unverhältnismäßigen Härte führen würde und die Abweichung mit dem Schutz der Beschäftigten vereinbar ist; sie sind spätestens nach vier Jahren zu überprüfen (§ 15 Absatz 1).'),
  ('Was kostet Quickler?', PRICE),
 ])

# Das Problem / So löst Quickler das (17 Dec 2026)
solve(GUIDE,
 ptitle='Fünf Werte, eine Einordnung je Arbeitsplatz',
 ptext='Die Gefährdungsbeurteilung wird „unabhängig von der Zahl der Beschäftigten“ dokumentiert (§ 3 Absatz 4). Die Pflichten hängen an festen Werten: bei Lärm 80 und 85 dB(A) sowie 135 und 137 dB(C), und die dämmende Wirkung des Gehörschutzes zählt dabei nicht mit. Je nach Wert kommen Gehörschutz, Lärmbereich, Unterweisung und Vorsorge hinzu, und Messergebnisse sind mindestens 30 Jahre aufzubewahren. Diese Einordnung muss je Arbeitsplatz nachvollziehbar bleiben.',
 stitle='Einordnung, Gehörschutz und Lärmbereich je Arbeitsplatz festhalten',
 s1='Bauen Sie den Check aus Ihrer Gefährdungsbeurteilung. Die Fragen je Arbeitsplatz: Maschine und Herstellerangabe zum Lärm, Einordnung (unter den unteren Werten, bei oder über den unteren, bei oder über den oberen), Gehörschutz zur Verfügung gestellt und benutzt, Lärmbereich gekennzeichnet, Datum der Unterweisung.',
 s2='Senden Sie den Check an die Person der Abteilung und lassen Sie ihn sich an den Tagen wiederholen, die Sie wählen, zum Beispiel einmal im Jahr.',
 s3='Die Person fotografiert das Typenschild der Maschine, das Schild am Lärmbereich und den Gehörschutz und sagt per Sprachnachricht, wie lange die Maschine läuft.',
 s4='Je Arbeitsplatz stehen die Einordnung und die Antworten zu Gehörschutz und Kennzeichnung mit Foto und Datum da. Messwerte, die eine fachkundige Person nennt, erscheinen so, wie sie genannt wurden. Ein Nein bei „Lärmbereich gekennzeichnet“ kann nach Ihrer Regel auf die Liste zu erledigen kommen.',
 s5='Teilen Sie den Link, den jeder ohne Login öffnen kann, oder laden Sie die Protokolle als Tabelle und PDF herunter.',
 closing='Es misst keinen Lärm, rechnet keinen Expositionswert aus und spricht nicht für die Behörde oder die Berufsgenossenschaft.',
)
