# German law guide: ortsveränderliche elektrische Geräte prüfen (5 Dec 2026). Reviewed notes:
# areas/website/country-notes/de-ortsveraenderliche-geraete-pruefen.md, change log de-l1-review-geraete.md.
# Sources: DGUV Vorschrift 3 (Fassung 1. Januar 1997) and its Durchführungsanweisung (Tabelle 1B), DGUV Information 203-070
# (April 2026) and 203-071 (Januar 2020), BetrSichV, ArbSchG, SGB VII as on gesetze-im-internet.de on 5 Dec 2026.
from country_guides_de_common import base, PRICE, gl, il, gii, ol, ul, p, a, solve, solve

V3 = a('https://publikationen.dguv.de/regelwerk/dguv-vorschriften/1052/elektrische-anlagen-und-betriebsmittel', 'DGUV Vorschrift 3')
DA = a('https://publikationen.dguv.de/regelwerk/dguv-vorschriften/5278/elektrische-anlagen-und-betriebsmittel-durchfuehrungsanweisung', 'Durchführungsanweisung zur DGUV Vorschrift 3')
I070 = a('https://publikationen.dguv.de/regelwerk/dguv-informationen/246/wiederkehrende-pruefungen-ortsveraenderlicher-elektrischer-betriebsmittel-fachwissen-fuer-pruefpersone', 'DGUV Information 203-070')
I071 = a('https://publikationen.dguv.de/regelwerk/dguv-informationen/787/wiederkehrende-pruefungen-elektrischer-anlagen-und-betriebsmittel-organisation-durch-den-unternehme', 'DGUV Information 203-071')
MUSTER = a('https://www.dguv.de/elektro-feinmechanik', 'Sachgebiet Elektrotechnik und Feinmechanik der DGUV (Muster-Prüfprotokolle)')
B2 = gii('betrsichv_2015/__2.html', 'BetrSichV § 2')
B3 = gii('betrsichv_2015/__3.html', 'BetrSichV § 3')
B4 = gii('betrsichv_2015/__4.html', 'BetrSichV § 4')
B12 = gii('betrsichv_2015/__12.html', 'BetrSichV § 12')
B14 = gii('betrsichv_2015/__14.html', 'BetrSichV § 14')
B22 = gii('betrsichv_2015/__22.html', 'BetrSichV § 22')
B23 = gii('betrsichv_2015/__23.html', 'BetrSichV § 23')
A12 = gii('arbschg/__12.html', 'ArbSchG § 12')
A21 = gii('arbschg/__21.html', 'ArbSchG § 21')
A25 = gii('arbschg/__25.html', 'ArbSchG § 25')
A26 = gii('arbschg/__26.html', 'ArbSchG § 26')
S17 = gii('sgb_7/__17.html', 'SGB VII § 17')
S209 = gii('sgb_7/__209.html', 'SGB VII § 209')
S210 = gii('sgb_7/__210.html', 'SGB VII § 210')
GV3 = gl('dguv-v3-pruefung-elektrische-anlagen', 'unseren Leitfaden zur Prüfung elektrischer Anlagen nach DGUV Vorschrift 3')
GGB = gl('gefaehrdungsbeurteilung', 'unseren Leitfaden zur Gefährdungsbeurteilung')

GUIDE = base('ortsveraenderliche-elektrische-geraete-pruefen',
 title='Ortsveränderliche elektrische Geräte prüfen: Fristen, Ablauf, Protokoll | Quickler',
 desc='Wie oft Sie Elektrowerkzeuge, Verlängerungsleitungen, Ladegeräte und Bürogeräte prüfen lassen müssen, wer prüfen darf, was ins Protokoll gehört und was ein Verstoß kostet. Nach DGUV Vorschrift 3, Tabelle 1B, DGUV Information 203-070 und 203-071 und Betriebssicherheitsverordnung.',
 h1='Ortsveränderliche elektrische Geräte prüfen: wie oft, wer prüft und was ins Protokoll gehört.',
 lede='Bohrmaschine, Staubsauger, Verlängerungsleitung, Ladegerät, Wasserkocher in der Teeküche: Alles, was mit Stecker im Betrieb benutzt wird, muss regelmäßig geprüft werden. Die Pflicht steht in § 5 DGUV Vorschrift 3 und in § 14 Betriebssicherheitsverordnung, die Zahlen stehen in Tabelle 1B der Durchführungsanweisung, und wie eine gute Prüfung abläuft, beschreibt die DGUV Information 203-070. Hier lesen Sie, welche Fristen gelten und wann Sie sie verlängern dürfen, wer prüfen darf, was gemessen wird, was ins Protokoll gehört, was die Aufsicht sehen will und welche Bußgelder die Texte nennen. Mit durchgerechnetem Beispiel und Checkliste für den Rundgang. Dies ist ein praktischer Leitfaden, keine Rechtsberatung.',
 take=['Erstellen Sie eine Geräteliste: jedes ortsveränderliche Gerät mit Inventarnummer und Standort, auch Privatgeräte, die Sie dulden, und Miet- oder Leihgeräte.',
  'Legen Sie die Prüffristen in der Gefährdungsbeurteilung fest. Richtwert nach Tabelle 1B: 6 Monate, auf Baustellen 3 Monate. Verlängern dürfen Sie nur bei einer Fehlerquote unter 2 Prozent, höchstens auf ein Jahr (Werkstatt, Baustelle) oder zwei Jahre (Büro).',
  'Beauftragen Sie eine Elektrofachkraft, die zur Prüfung befähigt ist, oder einen Prüfdienst, und lassen Sie sich die Befähigung vorher bestätigen.',
  'Sorgen Sie dafür, dass jede Prüfung aufgezeichnet wird: Art, Umfang, Ergebnis, Name und Unterschrift, am besten mit Messwerten. Aufbewahren mindestens bis zur nächsten Prüfung.',
  'Ziehen Sie durchgefallene Geräte sofort aus dem Verkehr und lassen Sie reparierte Geräte prüfen, bevor sie wieder benutzt werden.',
  'Unterweisen Sie Ihre Leute, Geräte vor jeder Benutzung anzusehen und Mängel zu melden. Den Rundgang können Sie mit Quickler per WhatsApp oder Telegram machen.'],
 panels=[
  ('Was verlangen die Vorschriften genau?', p(
    'Zwei Regelwerke greifen ineinander, und beide gelten:'),
    ul(['<strong>' + V3 + ', § 5 Absatz 1:</strong> Der Unternehmer hat dafür zu sorgen, dass elektrische Anlagen und Betriebsmittel auf ihren ordnungsgemäßen Zustand geprüft werden, „vor der ersten Inbetriebnahme und nach einer Änderung oder Instandsetzung vor der Wiederinbetriebnahme“ durch eine Elektrofachkraft oder unter ihrer Leitung und Aufsicht, und „in bestimmten Zeitabständen“. Dazu: „Die Fristen sind so zu bemessen, dass entstehende Mängel, mit denen gerechnet werden muss, rechtzeitig festgestellt werden.“',
      '<strong>§ 5 Absatz 2 bis 4:</strong> Bei der Prüfung sind die elektrotechnischen Regeln zu beachten. Auf Verlangen der Berufsgenossenschaft ist ein Prüfbuch zu führen. Die Prüfung vor der ersten Inbetriebnahme entfällt, wenn Hersteller oder Errichter bestätigen, dass die Betriebsmittel den Bestimmungen der Unfallverhütungsvorschrift entsprechen.',
      '<strong>' + B14 + ' Absatz 2:</strong> Arbeitsmittel, die Schäden verursachenden Einflüssen ausgesetzt sind, lässt der Arbeitgeber wiederkehrend von einer zur Prüfung befähigten Person prüfen, nach den Fristen, die er nach § 3 Absatz 6 ermittelt hat. Zeigt eine Prüfung, dass ein Gerät nicht bis zur nächsten Prüfung sicher bleibt, wird die Frist neu festgelegt.',
      '<strong>' + B3 + ' Absatz 6:</strong> Art und Umfang der Prüfungen und die Fristen legt der Arbeitgeber fest, so dass die Arbeitsmittel bis zur nächsten Prüfung sicher verwendet werden können. Er legt auch fest, welche Voraussetzungen die befähigten Personen erfüllen müssen.',
      '<strong>' + B4 + ' Absatz 4 und 5:</strong> Prüfpflichtige Arbeitsmittel dürfen nur verwendet werden, wenn die Prüfungen durchgeführt und dokumentiert wurden. Und vor jeder Verwendung werden sie „auf offensichtliche Mängel, die die sichere Verwendung beeinträchtigen können, kontrolliert“.',
      '<strong>' + B14 + ' Absatz 7:</strong> Das Ergebnis wird aufgezeichnet und „mindestens bis zur nächsten Prüfung aufbewahrt“.']),
    p('Feste Fristen in Monaten stehen in keinem Gesetz. Die Zahlen kommen aus Tabelle 1B der ' + DA + ' und sind Richtwerte. Wie die Prüfung praktisch abläuft, beschreibt die ' + I070 + ' für die Prüfperson; die ' + I071 + ' erklärt dem Unternehmer, wie er das organisiert.',
      'Für ortsfeste Anlagen und Geräte (Elektroinstallation, fest angeschlossene Maschinen, Tabelle 1A) lesen Sie ' + GV3 + '.',
      'Quellen: ' + V3 + '; ' + DA + '; ' + B3 + '; ' + B4 + '; ' + B14 + '.')),
  ('Welche Geräte sind gemeint?', p(
    'Ortsveränderlich sind laut ' + I071 + ' (Abschnitt 2.14) elektrische Betriebsmittel, „die während des Betriebes bewegt oder leicht von einem Platz zum anderen gebracht werden können, während sie an den Versorgungsstromkreis angeschlossen sind“. Als Beispiele nennt der Text:'),
    ul(['handgeführte Elektrowerkzeuge, Elektromotorgeräte und Elektrowärmegeräte,',
      'Leuchten, Leitungsroller, Verlängerungsleitungen, Tischsteckdosen, Geräteanschlussleitungen,',
      'Netzgeräte, Ladegeräte, Trenn- und Kleinspannungstransformatoren,',
      'Unterhaltungselektronik, IT-Geräte, Telefone und Büromaschinen,',
      'Laborgeräte sowie Mess-, Steuer- und Regelgeräte.']),
    p('<strong>Transportable Geräte</strong> wie Baustellenkreissäge, Baustromverteiler oder mobiler Stromerzeuger werden laut 203-071 (2.20) wie ortsveränderliche Geräte behandelt.',
      '<strong>Privatgeräte, Mietgeräte, Leihgeräte.</strong> Die 203-071 gilt für Geräte, die dem Betrieb gehören, „angemietet oder geliehen sind“, und ebenso für „geduldete Privatgeräte der Beschäftigten, wie z. B. Kaffeemaschinen, Wasserkocher oder Rundfunkgeräte“ (Kapitel 1). Der mitgebrachte Wasserkocher gehört also auf die Liste.',
      '<strong>Ortsfest</strong> sind fest angebrachte Geräte oder schwere Geräte ohne Tragevorrichtung, auch vorübergehend fest angebrachte Geräte mit beweglicher Anschlussleitung (Durchführungsanweisung). Für sie gilt Tabelle 1A mit anderen Fristen.',
      '<strong>Sonderbereiche.</strong> Für Geräte in explosionsgefährdeten Bereichen, im Bergbau und für Medizinprodukte gelten weitergehende Anforderungen aus anderen Regelwerken (203-070, Kapitel 1). Pflegedienste und Praxen klären die Prüfung medizinischer Geräte gesondert; dieser Leitfaden behandelt sie nicht.',
      'Quellen: ' + I071 + '; ' + I070 + '; ' + DA + '.')),
  ('Wer ist verantwortlich?', ul([
    '<strong>Der Unternehmer.</strong> Er sorgt dafür, dass geprüft wird, legt die Fristen fest, wählt die Prüfperson aus und kontrolliert, dass alles vollständig ist. Die 203-071 spricht von Organisations-, Auswahl- und Kontrollverantwortung (Kapitel 3). Aufgaben kann er schriftlich übertragen; die Gesamtverantwortung bleibt bei ihm.',
    '<strong>Die Prüfperson.</strong> Sie trägt die fachliche Verantwortung für die Prüfung, legt Art und Umfang fest und wählt die Prüfgeräte (203-071, 5.1). Über die Weiterverwendung eines Geräts entscheidet der Unternehmer.',
    '<strong>Die Beschäftigten.</strong> Sie sehen sich Geräte vor der Benutzung an und melden Mängel. Dafür müssen sie unterwiesen sein (' + A12 + ', ' + B12 + ').',
    '<strong>Ein externer Prüfdienst</strong> nimmt Ihnen die Arbeit ab, nicht die Verantwortung. Die 203-071 empfiehlt, sich die Befähigung der Prüfperson vor der Vergabe bestätigen zu lassen (Anhang D).']),
    p('Quellen: ' + I071 + '; ' + A12 + '; ' + B12 + '.')),
  ('Wer darf prüfen?', p(
    'Hier stehen zwei DGUV-Texte nebeneinander, und der neuere ist strenger:'),
    ul(['<strong>Durchführungsanweisung zu § 5:</strong> Die Verantwortung liegt bei einer Elektrofachkraft. Für ortsveränderliche Geräte darf die Verantwortung „auch eine elektrotechnisch unterwiesene Person übernehmen, wenn geeignete Mess- und Prüfgeräte verwendet werden“.',
      '<strong>DGUV Information 203-071 (Januar 2020), Abschnitt 5.1:</strong> Die Prüfperson „muss immer die Anforderungen an die Elektrofachkraft hinsichtlich der jeweiligen Prüfaufgabe erfüllen“ und wird für Prüfungen nach § 14 BetrSichV als „zur Prüfung befähigte Person“ beauftragt. Elektrotechnisch unterwiesene Personen und Elektrofachkräfte für festgelegte Tätigkeiten dürfen nicht eigenverantwortlich prüfen, aber die Prüfperson im Prüfteam unterstützen.']),
    p('<strong>Was heißt „zur Prüfung befähigt“?</strong> Nach ' + B2 + ' Absatz 6 eine Person, die durch Berufsausbildung, Berufserfahrung und zeitnahe berufliche Tätigkeit die nötigen Kenntnisse hat. Die 203-071 wird konkreter: abgeschlossene elektrotechnische Fachausbildung, mindestens einjährige Berufserfahrung, zeitnahe Tätigkeit mit solchen Prüfungen und aktuelle Kenntnisse der Vorschriften.',
      '<strong>Unabhängig.</strong> Bei der Prüfung ist die befähigte Person nicht an fachliche Weisungen des Arbeitgebers gebunden und darf wegen ihrer Prüftätigkeit nicht benachteiligt werden (' + B14 + ' Absatz 6).',
      '<strong>In der Praxis:</strong> Haben Sie keine eigene Elektrofachkraft, beauftragen Sie einen Prüfdienst. Wer selbst ein Prüfgerät kauft, aber keine elektrotechnische Ausbildung hat, darf damit nicht eigenverantwortlich prüfen.',
      'Quellen: ' + DA + '; ' + I071 + '; ' + B2 + '; ' + B14 + '.')),
  ('Wann und wie oft?', p(
    '<strong>Vor der ersten Benutzung.</strong> Neue anschlussfertige Geräte werden „immer mindestens einer Prüfung auf augenscheinliche Mängel, z. B. Transportschäden“ unterzogen, dabei wird gleich die Eignung für den Einsatz geprüft (203-071, Anhang A.1.2). Ob die CE-Kennzeichnung eine weitergehende Prüfung ersetzt, entscheiden Sie mit Ihrer Prüfperson. Das CE-Kennzeichen ist laut DGUV „kein Prüfzeichen für Sicherheit und Qualität“.',
    '<strong>Nach jeder Reparatur.</strong> Nach einer prüfpflichtigen Instandsetzung wird immer vollständig geprüft. Wurde das Gehäuse geöffnet oder der Stecker getauscht, ist das immer eine prüfpflichtige Instandsetzung.',
    '<strong>Wiederkehrend.</strong> Tabelle 1B der Durchführungsanweisung nennt für ortsveränderliche Geräte, Verlängerungs- und Geräteanschlussleitungen:'),
    ul(['<strong>Richtwert:</strong> 6 Monate, auf Baustellen 3 Monate.',
      '<strong>Verlängerung:</strong> „Wird bei den Prüfungen eine Fehlerquote &lt; 2 % erreicht, kann die Prüffrist entsprechend verlängert werden.“',
      '<strong>Maximalwert</strong> auf Baustellen, in Fertigungsstätten und Werkstätten oder unter ähnlichen Bedingungen: ein Jahr.',
      '<strong>Maximalwert</strong> in Büros oder unter ähnlichen Bedingungen: zwei Jahre.']),
    p('<strong>Richtwerte, keine Wunschfristen.</strong> Die Werte gelten für normale Bedingungen und „haben einen orientierenden Charakter“. Wer sie ungeprüft übernimmt, riskiert bei zu langen Fristen, dass gefährliche Mängel unentdeckt bleiben. „Prüffristen sind keine Wunschfristen!“ Die Fristen gehören in die Gefährdungsbeurteilung, Abweichungen von den Richtwerten werden begründet (203-071, Kapitel 7). Je nach Betrieb kann das kürzere Fristen bedeuten oder längere erlauben.',
      '<strong>Wonach Sie die Frist bemessen:</strong> Herstellerhinweise, eigene Erfahrungen, Einsatzbedingungen, wie lange und wie oft ein Gerät benutzt wird, mechanische, chemische und thermische Belastung, Witterung, Verschleiß, Ausfälle, Unfälle mit vergleichbaren Geräten, Wartung und wie erfahren die Benutzer sind (203-071, Kapitel 7). Lassen Sie sich dabei von der Prüfperson beraten (203-070, Kapitel 4).',
      '<strong>Die Fehlerquote</strong> ist „das prozentuale Verhältnis auftretender Mängel innerhalb einer gegebenen Anzahl von Prüfungen in einem betrachteten Bereich“, mit vergleichbaren Bedingungen, zum Beispiel Baustelle, Werkstatt, Verwaltung (203-071, 2.10). Geräte, die schon beim Ansehen aussortiert und weggeworfen oder repariert wurden, zählen mit (7.1).',
      '<strong>Vor jeder Benutzung</strong> kontrollieren die Benutzer das Gerät auf offensichtliche Mängel (' + B4 + ' Absatz 5). Das ersetzt die Prüfung nicht.',
      '<strong>Außer der Reihe</strong> wird geprüft, wenn ein Gerät von einem außergewöhnlichen Ereignis betroffen war, etwa einem Unfall, langer Nichtbenutzung oder einem Naturereignis (' + B14 + ' Absatz 3).',
      '<strong>Strengere Vorgaben</strong> können sich aus Prüfverordnungen der Länder oder Bedingungen Ihres Sachversicherers ergeben (203-071, Kapitel 7).',
      'Quellen: ' + DA + '; ' + I071 + '; ' + I070 + '; ' + B4 + '; ' + B14 + '.')),
  ('Was bei der Prüfung passiert', p(
    'Die ' + I070 + ' beschreibt den Ablauf für die Prüfperson. Zum Prüfumfang gehören Besichtigen, Messen, Erproben, die Bewertung, die Empfehlung des nächsten Termins und die Dokumentation. „Jede Einzelprüfung am Prüfling muss mit positivem Ergebnis abgeschlossen worden sein.“',
    '<strong>Zuerst die Schutzklasse.</strong> Sie bestimmt, was gemessen wird. Schutzklasse II (schutzisoliert) und III (Schutzkleinspannung) tragen ein Symbol. Schutzklasse I hat keine eigene Kennzeichnung: Ist auf dem Typschild nichts zu erkennen, muss Schutzklasse I angenommen werden. Akkugeräte haben keine Schutzklasse; ihr Ladegerät wird nach seiner Schutzklasse geprüft.'),
    ol(['<strong>Besichtigen.</strong> Der wichtigste Schritt, „da ca. 80 % aller Mängel bereits durch die Sichtprüfung erkannt werden“. Am Netzstecker beginnen. Geprüft werden Stecker und Kupplung, die Anschlussleitung mit Handprobe (Zugentlastung, Knickschutz, Querschnitt, passende Leitungsart), Gehäuse und Typschild (Berührungsschutz, keine Brüche, keine unzulässigen Änderungen, Kühlöffnungen frei, Aufschriften lesbar) und Schutzvorrichtungen wie Schutzhaube, Spaltkeil oder Absaugung. Verdacht auf Fälschung, schlechte Verarbeitung, Fehlgebrauch oder Manipulation notiert die Prüfperson und meldet ihn Ihnen.',
      '<strong>Messen.</strong> Je nach Schutzklasse: Schutzleiterwiderstand, Isolationswiderstand, Schutzleiterstrom, Berührungsstrom, bei Netzteilen und Ladegeräten auch die Ausgangsspannung.',
      '<strong>Erproben.</strong> Nur soweit nötig: Schalter, Not-Aus, Verriegelungen, Kontrollleuchten, Testtaste der Fehlerstrom-Schutzeinrichtung, Drehfeld. Schleifgeräusche, Klappern, Bürstenfeuer, Rauch, Schmorgeruch, Vibration und Erwärmung sind Mängel, die „grundsätzlich nur durch menschliche Sinne wahrnehmbar“ sind.',
      '<strong>Bewerten und kennzeichnen.</strong> Die Prüfperson bewertet und empfiehlt den nächsten Termin. Eine Plakette zeigt, wann die nächste Prüfung fällig ist; sie ist „nur bei Prüflingen sinnvoll, welche die Prüfung bestanden haben“.',
      '<strong>Dokumentieren.</strong> Siehe den Abschnitt zum Protokoll.']),
    p('<strong>Grenzwerte nach Tabelle 1 der DGUV Information 203-070 (Ausgabe April 2026):</strong>'),
    ul(['Schutzleiterwiderstand (Schutzklasse I): höchstens 0,3 Ohm bei Leitungen bis 5 m und bis 1,5 mm², je weitere 7,5 m zusätzlich 0,1 Ohm, insgesamt höchstens 1 Ohm; bei größerem Querschnitt gilt der berechnete Wert.',
      'Isolationswiderstand: Schutzklasse I mindestens 1 Megaohm (2 Megaohm für den Nachweis der Trennung, etwa beim Trenntransformator; 0,3 Megaohm bei Geräten mit Heizelementen), Schutzklasse II mindestens 2 Megaohm, Schutzklasse III mindestens 0,25 Megaohm.',
      'Schutzleiterstrom (Schutzklasse I): höchstens 3,5 mA; bei Heizelementen über 3,5 kW 1 mA je kW, höchstens 10 mA.',
      'Berührungsstrom: höchstens 0,5 mA an berührbaren leitfähigen Teilen (Schutzklasse I an Teilen ohne Schutzleiterverbindung, Schutzklasse II).',
      'Ausgangsspannung bei SELV- und PELV-Stromkreisen, etwa an Ladegeräten und Netzteilen: höchstens 25 V Wechselspannung oder 60 V Gleichspannung.']),
    p('Die Werte beruhen laut DGUV auf den bei Veröffentlichung geltenden elektrotechnischen Regeln. Weicht ein Gerät ab, etwa wegen eines Frequenzumrichters, prüft die Prüfperson Produktnorm oder Herstellerangaben und begründet ihre Entscheidung im Protokoll. Zum Vergleich nennt die DGUV übliche Werte: Schutzleiterwiderstand 0,06 bis 0,12 Ohm bei Leitungen bis 2,5 m, Isolationswiderstand 300 Megaohm und mehr bei intakten Geräten. Ein Wert knapp unter dem Grenzwert ist ein Grund, genauer hinzusehen.',
      'Die Prüfgeräte selbst werden regelmäßig geprüft und kalibriert; „hierfür hat sich ein Zeitraum von 1 bis 3 Jahren“ als sinnvoll herausgestellt (203-070, 5.3).',
      'Quellen: ' + I070 + '; ' + I071 + '.')),
  ('Verlängerungsleitungen, Ladegeräte, Akkus und Ladekabel', ul([
    '<strong>Verlängerungsleitungen, Leitungsroller, Mehrfachsteckdosen</strong> stehen ausdrücklich in Tabelle 1B und gelten als ortsveränderliche Betriebsmittel. Viele Geräte haben ab Werk eine PVC-Schlauchleitung (H05VV-F), die für Baustellen und Werkstätten nicht geeignet ist. Eine Verlängerungsleitung für diese Bereiche muss laut 203-070 mindestens eine mittelschwere Gummischlauchleitung H07RN-F sein oder der Bauart H07BQ-F entsprechen. Netzanschlussleitungen von Elektrohandwerkzeugen im gewerblichen Einsatz mindestens H05RN-F oder H05BQ-F.',
    '<strong>Ladegeräte und Netzteile</strong> mit berührbarem Ausgang bekommen zusätzliche Messungen, zum Beispiel Isolationswiderstand zwischen Eingang und Ausgang von mindestens 2 Megaohm (203-070, Abbildung 4 und Abschnitt 7.3). Ein Laptop-Netzteil mit Schutzkontaktstecker ist oft schutzisoliert; der Schutzleiter dient dann nur als Funktionserde und muss den Grenzwert für den Schutzleiterwiderstand nicht einhalten.',
    '<strong>Akkugeräte</strong> (203-070, 7.7): Beim Besichtigen wird auf Zeichen eines beschädigten Akkus geachtet, etwa Verformung oder Verfärbung durch Hitze, und darauf, ob Teile mit 60 V Gleichspannung oder mehr gleichzeitig berührbar sind. Ist das nicht so, sind am Akkugerät keine weiteren Messungen nötig. Das Ladegerät wird gemessen.',
    '<strong>Ladekabel für Elektroautos</strong> (203-070, 7.8): Ortsveränderliche Ladeleitungen „müssen als ortsveränderliche elektrische Betriebsmittel wiederkehrend geprüft werden“. Fest an Wallbox oder Ladesäule angeschlossene Leitungen gehören zur Anlage. Mobile Ladeeinrichtungen für die Haushaltssteckdose haben eine Schutzeinrichtung in der Leitung und brauchen weitere Prüfschritte.',
    '<strong>Ortsveränderliche Fehlerstrom-Schutzschalter (PRCD)</strong> gibt es in vielen Bauarten; die Prüfperson richtet sich nach den Herstellerangaben (203-070, 7.6).',
    '<strong>Schweißgeräte</strong> brauchen ein eigenes Prüfgerät und weitergehende Kenntnisse; Prüfgrundlage ist VDE 0544-4 (203-070, 7.5).',
    '<strong>Geräte mit unzugänglichem Schutzleiter</strong>, etwa manche Kaffeemaschinen, Drucker oder Tauchpumpen: Der Schutzleiterwiderstand muss dann nicht nachgewiesen werden, die übrigen Messungen schon (203-070, 7.2.1).']),
    p('Quellen: ' + DA + '; ' + I070 + '.')),
  ('Und die VDE 0701-0702?', p(
    'Die Prüfnorm ist kostenpflichtig, deshalb steht hier nur, was die DGUV selbst über sie schreibt. Die ' + I071 + ' (Januar 2020) nennt in ihrer Literaturliste die DIN VDE 0701-0702 (VDE 0701-0702):2008-06. Die neuere ' + I070 + ' (April 2026) hat nach eigenen Angaben „alle neuen Begriffe, Methoden und Messgrundlagen“ aus der VDE 0702:2021-06 übernommen, etwa die Namen „direkte Methode“, „Differenzstrommethode“ und „alternative Methode“ für die Strommessung. In ihrem Literaturverzeichnis trägt die VDE 0702:2021-06 den Titel „Wiederholungsprüfung für elektrische Geräte“; bei den Prüfgeräten spricht sie von Geräten für Prüfungen „nach VDE 0701 und VDE 0702“.',
    'Für Sie heißt das: Lassen Sie die Prüfgrundlage, also Norm und Ausgabe, ins Protokoll schreiben. Dann ist klar, nach welchem Stand geprüft wurde.',
    'Quellen: ' + I070 + '; ' + I071 + '.')),
  ('Was ins Protokoll gehört', p(
    '<strong>Gesetzlich mindestens</strong> (' + B14 + ' Absatz 7): Art der Prüfung, Prüfumfang, Ergebnis, Name und Unterschrift der zur Prüfung befähigten Person, bei rein elektronischen Dokumenten eine elektronische Signatur. Elektronisch aufbewahren ist erlaubt.',
    '<strong>Was die DGUV empfiehlt</strong> (203-070, Abschnitt 3.7, und 203-071, Kapitel 8):'),
    ul(['Gerät eindeutig: Typ, Hersteller, Inventarnummer oder Barcode,',
      'Verwendungsort,',
      'Datum, Anlass (vor der ersten Inbetriebnahme, wiederkehrend, nach Instandsetzung) und Umfang der Prüfung mit Normgrundlage,',
      'verwendetes Prüf- oder Messgerät,',
      'Messverfahren und Messwerte,',
      'Prüfergebnis und nächste Prüffrist,',
      'Prüfperson oder Prüfteam,',
      'Unterschrift oder elektronische Signatur, die „auch nachvollziehbar für mehrere Prüflinge erfolgen“ kann.']),
    p('Lässt die Prüfperson einen Prüfschritt aus, begründet sie das im Protokoll. Sicherheitstechnische Bedenken ohne festgestellten Mangel werden ebenfalls vermerkt.',
      '<strong>Geräte an wechselnden Einsatzorten:</strong> Am Einsatzort muss ein Nachweis über die letzte Prüfung vorliegen (' + B14 + ' Absatz 7). Eine Plakette ist dafür ein üblicher Weg, aber laut 203-071 „wird in den Regelwerken nicht verlangt“, sie generell anzubringen.',
      'Quellen: ' + B14 + '; ' + I070 + '; ' + I071 + '.')),
  ('Ein durchgerechnetes Beispiel: Gebäudereinigung mit sechs Beschäftigten', p(
    'Dieses Beispiel ist erfunden. „Glanz Gebäudereinigung“ hat sechs Beschäftigte und reinigt Büros, Praxen und Mehrfamilienhäuser. Die Zuordnung zu „Werkstatt“ und „Büro“ ist eine Annahme des Betriebs, die er in seiner Gefährdungsbeurteilung begründet; die Durchführungsanweisung nennt Reinigungsbetriebe nicht ausdrücklich.',
    '<strong>Die Geräteliste:</strong>'),
    ul(['8 Staubsauger (Schutzklasse II),', '3 Einscheibenmaschinen (Schutzklasse I),', '2 Nass- und Trockensauger (Schutzklasse I),', '1 Hochdruckreiniger (Schutzklasse I),', '12 Verlängerungsleitungen und Leitungsroller,', '4 Ladegeräte für Akkusauger (Schutzklasse II),', '4 Geräte im eigenen Büro: Laptop-Netzteil, Drucker, Wasserkocher, Kaffeemaschine.']),
    p('Objektgeräte: 8 + 3 + 2 + 1 + 12 + 4 = 30. Dazu 4 Bürogeräte, zusammen 34.',
      '<strong>Fristen am Anfang.</strong> Die Objektgeräte werden transportiert, nass benutzt und stark beansprucht; der Betrieb behandelt sie wie Werkstattgeräte (Maximalwert ein Jahr). Die Bürogeräte ordnet er dem Büro zu (Maximalwert zwei Jahre). Weil es noch keine Fehlerquote gibt, startet er für beide Gruppen mit dem Richtwert von 6 Monaten. Das sind 30 × 2 + 4 × 2 = 68 Prüfungen im Jahr.',
      '<strong>Erste Runde.</strong> Bei den 30 Objektgeräten findet der Prüfdienst 4 Mängel: zwei Verlängerungsleitungen mit defektem Stecker, ein Staubsaugerkabel mit Knick, ein Ladegerät mit Gehäusebruch. Das Ladegerät wurde schon beim Ansehen aussortiert und zählt trotzdem mit. Fehlerquote 4 von 30 = 13,3 Prozent: keine Verlängerung. Der Betrieb sucht die Ursache (Kabel werden überfahren und am Kabel aus der Steckdose gezogen) und unterweist neu. Im Büro: 0 Mängel.',
      '<strong>Zweite Runde nach 6 Monaten.</strong> 1 Mangel bei 30 Objektgeräten = 3,3 Prozent: wieder keine Verlängerung. Bei nur 30 Geräten ist schon ein einziger Mangel mehr als 2 Prozent; unter 2 Prozent kommt die Gruppe nur mit null Mängeln. Über welchen Zeitraum und welche Gruppengröße die Quote zu bilden ist, sagt die Durchführungsanweisung nicht. Legen Sie es nachvollziehbar fest und schreiben Sie es auf.',
      '<strong>Dritte Runde.</strong> 0 Mängel bei den Objektgeräten, 0 im Büro. Jetzt verlängert der Betrieb mit Begründung: Objektgeräte auf 12 Monate, das ist ihr Maximalwert. Bürogeräte ebenfalls auf 12 Monate; die zwei Jahre wären erlaubt, aber bei nur 4 Geräten will er erst mehr Erfahrung sammeln. Ergebnis: 30 + 4 = 34 Prüfungen im Jahr statt 68. Zeigt eine spätere Runde wieder Mängel, verkürzt er die Frist.',
      '<strong>Der Auftrag.</strong> Der Betrieb lässt sich vorab bestätigen, dass die Prüfperson Elektrofachkraft und zur Prüfung befähigt ist, und vereinbart: Prüfgrundlage im Protokoll, Plakette mit Prüfdatum und nächstem Termin, Protokolle mit Messwerten, durchgefallene Geräte deutlich kennzeichnen. Er bildet Gerätegruppen (Leitungen, Sauger, Ladegeräte); das erleichtert laut 203-071 den Vergleich von Angeboten.',
      '<strong>Jeden Tag.</strong> Jede Reinigungskraft sieht sich Kabel, Stecker und Gehäuse vor dem Einstecken an. Beschädigte Geräte werden gekennzeichnet, aus dem Fahrzeug genommen und gemeldet. So steht es in der Unterweisung.',
      'Quellen: ' + DA + '; ' + I071 + '; ' + B4 + '.')),
  ('Kleine Betriebe', ul([
    '<strong>Keine Ausnahme.</strong> § 5 DGUV Vorschrift 3 und § 14 BetrSichV gelten für jeden Betrieb mit Beschäftigten, egal wie klein.',
    '<strong>Selbst prüfen</strong> kann nur, wer eine passend qualifizierte Elektrofachkraft im Betrieb hat. Sonst beauftragen Sie einen Prüfdienst.',
    '<strong>Eine einfache Liste genügt.</strong> Die DGUV nennt Gerätekartei und Prüfprotokoll ausdrücklich als Form des Nachweises. Teure Software brauchen Sie nicht.',
    '<strong>Wenige Geräte</strong> prüft ein Dienstleister meist an einem Termin. Übernehmen Sie die Richtwerte nicht ungeprüft, sondern begründen Sie Ihre Fristen.',
    '<strong>Kleine Gruppen</strong> machen die Fehlerquote grob, siehe Beispiel. Begründen Sie jede Verlängerung sorgfältig.']),
    p('Quellen: ' + V3 + '; ' + B14 + '; ' + I070 + '.')),
  ('Wer kontrolliert, und was dort gefragt werden kann', p(
    'Zwei Stellen dürfen kommen:'),
    ul(['<strong>Die Arbeitsschutzbehörde Ihres Landes</strong> (je nach Land Gewerbeaufsicht oder Amt für Arbeitsschutz). Die Überwachung des Arbeitsschutzes ist „staatliche Aufgabe“ (' + A21 + '); dazu gehört die Betriebssicherheitsverordnung.',
      '<strong>Ihre Berufsgenossenschaft oder Unfallkasse.</strong> Sie überwacht die Unfallverhütung und berät (' + S17 + '), ist Bußgeldbehörde für ihre Unfallverhütungsvorschriften wie die DGUV Vorschrift 3 (' + S210 + ') und kann ein Prüfbuch verlangen (§ 5 Absatz 3 DGUV Vorschrift 3).']),
    p('Was dabei typischerweise gefragt werden kann, ergibt sich aus den Pflichten:'),
    ol(['Gibt es eine Geräteliste?',
      'Stehen Art, Umfang und Fristen der Prüfungen in der Gefährdungsbeurteilung, und sind Abweichungen von den Richtwerten begründet?',
      'Gibt es Aufzeichnungen mit Art, Umfang, Ergebnis und Unterschrift?',
      'Ist die Prüfperson qualifiziert und beauftragt?',
      'Liegt bei Geräten an wechselnden Einsatzorten ein Nachweis der letzten Prüfung vor Ort vor?',
      'Sind durchgefallene Geräte aus dem Verkehr gezogen?',
      'Sind beschädigte Geräte, Kabel oder Stecker in Benutzung?',
      'Sind die Beschäftigten unterwiesen?']),
    p('Quellen: ' + A21 + '; ' + S17 + '; ' + S210 + '; ' + B14 + '.')),
  ('Was ein Verstoß kosten kann', p('Die Texte nennen Höchstbeträge, keine festen Sätze:'),
    ul(['<strong>DGUV Vorschrift 3:</strong> Wer vorsätzlich oder fahrlässig gegen § 5 Absatz 1 bis 3 verstößt, handelt ordnungswidrig (§ 9 DGUV Vorschrift 3). Geldbuße bis 10.000 Euro (' + S209 + ' Absatz 3). Zuständig ist die Berufsgenossenschaft oder Unfallkasse.',
      '<strong>Betriebssicherheitsverordnung:</strong> bis 5.000 Euro (' + A25 + ' Absatz 2) für die in ' + B22 + ' Absatz 1 genannten Verstöße, für ortsveränderliche Geräte vor allem: Gefährdung nicht beurteilt (Nummer 1), prüfpflichtige Arbeitsmittel verwendet, ohne dass die Prüfungen durchgeführt und dokumentiert wurden (Nummer 8), Beschäftigte nicht unterwiesen (Nummer 26), außerordentliche Prüfung unterlassen (Nummer 29), Ergebnis nicht aufgezeichnet oder aufbewahrt (Nummer 30), Aufzeichnung ohne die Mindestangaben (Nummer 31).',
      '<strong>Anordnung missachtet:</strong> Wer einer vollziehbaren Anordnung der Arbeitsschutzbehörde nicht folgt, riskiert bis 30.000 Euro (' + A25 + '). Bei einer vollziehbaren Anordnung der Berufsgenossenschaft sind es bis 10.000 Euro (' + S209 + ').',
      '<strong>Straftat:</strong> Wer durch einen vorsätzlichen Verstoß nach § 22 Absatz 1 BetrSichV Leben oder Gesundheit eines Beschäftigten gefährdet, macht sich strafbar (' + B23 + ', ' + A26 + '): Freiheitsstrafe bis zu einem Jahr oder Geldstrafe.']),
    p('Wie hoch ein Bußgeld im Einzelfall ausfällt und welche Folgen ein Unfall für Haftung und Versicherung hat, regeln diese Texte nicht.',
      'Quellen: ' + V3 + '; ' + S209 + '; ' + B22 + '; ' + B23 + '; ' + A25 + '; ' + A26 + '.')),
  ('Wie lange aufbewahren?', p(
    'Die Betriebssicherheitsverordnung verlangt, das Ergebnis „mindestens bis zur nächsten Prüfung“ aufzubewahren, auch elektronisch (' + B14 + ' Absatz 7). Die DGUV empfiehlt, Messwerte länger aufzuheben: So sehen Sie, wie sich ein Gerät verändert, und können Prüffristen bestätigen oder korrigieren (203-071, Kapitel 8). Eine feste Frist in Jahren nennen die Texte für ortsveränderliche Geräte nicht. Praktisch heißt das: Werfen Sie alte Protokolle nicht weg, wenn Sie Fristen verlängern wollen, denn sie sind Ihre Begründung.',
    'Quellen: ' + B14 + '; ' + I071 + '.')),
  ('Häufige Fehler', ol([
    'Es gibt keine Geräteliste. Privatgeräte, Mietgeräte und Leihgeräte fehlen.',
    'Nur gemessen, nicht richtig angesehen, obwohl das Besichtigen rund 80 Prozent der Mängel findet.',
    'Falsche Schutzklasse angenommen. Ohne Kennzeichnung gilt Schutzklasse I.',
    'Ungeeignete Verlängerungsleitung, etwa eine PVC-Schlauchleitung auf der Baustelle oder in der Werkstatt.',
    'Reparierte Geräte ohne Prüfung wieder im Einsatz.',
    'Plakette am Gerät, aber kein Protokoll, oder ein Protokoll ohne Messwerte und Unterschrift.',
    'Fehlerquote ohne die beim Ansehen aussortierten Geräte gerechnet.',
    'Im Büro gleich zwei Jahre angesetzt. Zwei Jahre sind der Maximalwert nach einer niedrigen Fehlerquote, nicht der Startwert.',
    'Eine unterwiesene Person prüft allein und eigenverantwortlich.',
    'Durchgefallene Geräte nur mit einem Zettel markiert; sie bleiben im Fahrzeug und werden weiter benutzt.',
    'Das Prüfgerät ist seit Jahren nicht kalibriert.',
    'Es wird gar nicht geprüft, „weil das Gerät ja noch läuft“.',
    'Keine Kontrolle vor der Benutzung, und niemand weiß, wem er einen Mangel meldet.']),
    p('Quellen: ' + I070 + '; ' + I071 + '; ' + DA + '.')),
  ('Gibt es eine Vorlage?', p(
    'Eine vorgeschriebene Form gibt es nicht. Gerätekartei, Prüfprotokoll, Tabelle, Prüfbuch oder Datenbank, auch mit Barcode oder RFID, sind möglich (203-070, 3.7; 203-071, Kapitel 8). Entscheidend sind die Angaben aus ' + B14 + ' Absatz 7 und die Unterschrift der Prüfperson. Die ' + I070 + ' enthält in Kapitel 10 Muster-Prüfprotokolle, ein allgemeines und eines für Geräte mit Spannungsausgang; zum Herunterladen stehen sie laut DGUV beim ' + MUSTER + '.',
    'Für den Rundgang im Betrieb, also die Kontrolle zwischen den Prüfungen, nehmen Sie die Checkliste unten.',
    'Quellen: ' + I070 + '; ' + I071 + '; ' + B14 + '.')),
  ('Die Checkliste für den Rundgang', p(
    'Diese Fragen helfen Ihnen beim Rundgang durch Büro, Lager, Werkstatt oder Fahrzeug. Sie ersetzen nicht die Prüfung durch die Elektrofachkraft, zeigen aber, ob die Organisation stimmt und ob beschädigte Geräte im Umlauf sind.'),
    p('<strong>Ort und Bestand</strong>'),
    ol(['Welcher Bereich, welches Objekt oder welches Fahrzeug wird gerade begangen?', 'Gibt es für diesen Bereich eine aktuelle Geräteliste?', 'Steht jedes Gerät, das Sie hier sehen, auf der Liste, auch Privatgeräte, Miet- und Leihgeräte?', 'Foto der Geräteliste oder eines Geräts mit Inventarnummer'], 1),
    p('<strong>Prüfstatus</strong>'),
    ol(['Ist an jedem Gerät erkennbar, wann die nächste Prüfung fällig ist?', 'Ist bei einem Gerät der Termin überschritten? Bei welchem?', 'Liegt für Geräte an wechselnden Einsatzorten ein Nachweis der letzten Prüfung vor Ort vor?', 'Foto einer Prüfplakette'], 5),
    p('<strong>Zustand</strong>'),
    ol(['Sind Stecker, Kupplungen und Gehäuse unbeschädigt?', 'Sind die Leitungen ohne Knicke, Quetschungen, Schnitte oder Flickstellen, und hält die Zugentlastung?', 'Sind die Verlängerungsleitungen für den Einsatz geeignet, auf Baustellen und in Werkstätten also keine PVC-Leitungen?', 'Sind Mehrfachsteckdosen nicht hintereinandergesteckt?', 'Sind Schutzhauben, Spaltkeile und andere Schutzvorrichtungen vorhanden und in Ordnung?', 'Foto eines Mangels'], 9),
    p('<strong>Organisation</strong>'),
    ol(['Sind durchgefallene oder beschädigte Geräte deutlich gekennzeichnet und aus dem Verkehr gezogen?', 'Sehen sich die Beschäftigten Geräte vor der Benutzung an, und wissen sie, wem sie Mängel melden?', 'Stehen die Prüffristen in der Gefährdungsbeurteilung, mit Begründung?', 'Wurden reparierte Geräte geprüft, bevor sie wieder benutzt wurden?', 'Ist die Fehlerquote der letzten Prüfung bekannt, mit den aussortierten Geräten gerechnet?', 'Was ist nach diesem Rundgang zu erledigen, und wer macht es?'], 15),
    p('Quellen: ' + B4 + '; ' + B14 + '; ' + I070 + '; ' + I071 + '.')),
  ('Verwandte Regeln', ul([
    '<strong>Ortsfeste Anlagen und Geräte</strong> (Elektroinstallation, fest angeschlossene Maschinen, Fehlerstrom-Schutzschalter, Tabelle 1A): ' + GV3 + '.',
    '<strong>Gefährdungsbeurteilung.</strong> Dort gehören die Prüffristen hin: ' + GGB + '.',
    '<strong>Betriebssicherheitsverordnung:</strong> § 3 (Gefährdungsbeurteilung und Fristen), § 4 (Verwendung nur nach Prüfung, Kontrolle vor der Verwendung), § 12 (Unterweisung), § 14 (Prüfung und Aufzeichnung).',
    '<strong>Unterweisung</strong> nach ' + A12 + ': auch zum sicheren Umgang mit Geräten und zum Melden von Mängeln.',
    '<strong>DGUV Information 203-005 und 203-006</strong> zur Auswahl von Geräten nach Einsatzbedingungen (Kategorien K1 und K2) und für Baustellen, wie in der 203-070 genannt.',
    '<strong>Technische Regeln für Betriebssicherheit</strong> TRBS 1201 (Prüfungen) und TRBS 1203 (befähigte Personen), herausgegeben von der BAuA.',
    '<strong>Medizinprodukte</strong> unterliegen eigenen Regeln.']),
    p('Quellen: ' + B3 + '; ' + B4 + '; ' + B12 + '; ' + B14 + '; ' + A12 + '; ' + I070 + '.')),
  ('Den Rundgang mit dem Telefon und Quickler machen', p(
    'Lästig ist selten die Prüfung selbst, sondern alles drumherum: die Geräteliste aktuell halten, sehen, wo der Termin überschritten ist, beschädigte Kabel festhalten und hinterher alles abtippen. Mit Quickler gehen Sie mit dem Telefon durch Büro, Lager, Werkstatt oder Fahrzeug und beantworten die Fragen der Checkliste per WhatsApp oder Telegram, als Sprachnachricht, Text oder Foto von Plakette, Typschild oder Schaden. Quickler schreibt daraus das Protokoll in Ihrem eigenen Format, als PDF oder Word. Mängel landen auf der Liste Zu erledigen, mit Foto.',
    'Was nicht gesagt wurde, erfindet Quickler nicht. Wer den Rundgang macht, braucht keine neue App. Jede Änderung, die Sie im Protokoll machen, steht auch in den Downloads.',
    'Quickler ersetzt nicht die Elektrofachkraft, die misst, und nicht die Fachkraft für Arbeitssicherheit, die Sie berät. Die Messprotokolle des Prüfdienstes bleiben, was sie sind.',
    PRICE)),
  ('Was Quickler nicht tut', p(
    'Quickler misst nichts, legt keine Prüffristen fest und bewertet nicht, ob ein Gerät sicher ist. Das bleibt bei der Elektrofachkraft und bei Ihnen als Unternehmer. Quickler erspart Ihnen, aufzuschreiben, was Sie beim Rundgang schon gesagt und fotografiert haben, und zeigt Ihnen, was noch zu erledigen ist.')),
 ],
 faq=[
  ('Muss jedes Elektrogerät im Betrieb geprüft werden?', 'Ortsveränderliche Geräte ja, und zwar wiederkehrend: Werkzeuge, Leuchten, Verlängerungsleitungen, Ladegeräte, Büro- und IT-Geräte, auch geduldete Privatgeräte und Miet- oder Leihgeräte. Ortsfeste Anlagen haben eigene Fristen nach Tabelle 1A der Durchführungsanweisung zur DGUV Vorschrift 3.'),
  ('Wie oft müssen ortsveränderliche Geräte geprüft werden?', 'Richtwert nach Tabelle 1B: 6 Monate, auf Baustellen 3 Monate. Liegt die Fehlerquote unter 2 Prozent, dürfen Sie verlängern, höchstens auf ein Jahr (Baustellen, Werkstätten, Fertigungsstätten) oder zwei Jahre (Büros). Die Frist legen Sie in der Gefährdungsbeurteilung fest.'),
  ('Sind das gesetzliche Fristen?', 'Nein. Es sind Richtwerte mit orientierendem Charakter. Gesetzlich vorgeschrieben ist, dass Sie Fristen festlegen, die Mängel rechtzeitig erkennen lassen (§ 5 DGUV Vorschrift 3, § 3 Absatz 6 BetrSichV). Abweichungen von den Richtwerten begründen Sie.'),
  ('Darf ich Bürogeräte gleich alle zwei Jahre prüfen lassen?', 'Zwei Jahre sind der Maximalwert für Büros, wenn die Fehlerquote unter 2 Prozent liegt. Der Richtwert ist 6 Monate. Längere Fristen begründen Sie mit Ihren eigenen Prüfergebnissen.'),
  ('Was ist die Fehlerquote, und wie rechne ich sie?', 'Mängel geteilt durch Prüfungen in einem Bereich mit vergleichbaren Bedingungen, in Prozent. Geräte, die schon beim Ansehen aussortiert wurden, zählen mit. Beispiel: 3 Mängel bei 140 Prüfungen sind 2,14 Prozent, also keine Verlängerung.'),
  ('Wer darf die Prüfung machen?', 'Eine Elektrofachkraft, die als zur Prüfung befähigte Person beauftragt ist: elektrotechnische Ausbildung, mindestens ein Jahr Berufserfahrung, zeitnahe Tätigkeit, aktuelle Kenntnisse. Die DGUV Information 203-071 lässt elektrotechnisch unterwiesene Personen nur als Unterstützung im Prüfteam zu.'),
  ('Kann ich mit einem gekauften Prüfgerät selbst prüfen?', 'Nur wenn Sie selbst die Anforderungen an die Prüfperson erfüllen und das Gerät für die Messungen geeignet ist. Ohne elektrotechnische Ausbildung dürfen Sie nicht eigenverantwortlich prüfen. Die Sichtkontrolle vor der Benutzung kann dagegen jeder machen.'),
  ('Was passiert bei der Prüfung?', 'Besichtigen, Messen (je nach Schutzklasse Schutzleiterwiderstand, Isolationswiderstand, Schutzleiterstrom, Berührungsstrom), Erproben (Schalter, Not-Aus, Testtaste), Bewerten, nächsten Termin empfehlen, Dokumentieren. Rund 80 Prozent der Mängel findet die Prüfperson schon beim Ansehen.'),
  ('Welche Grenzwerte gelten?', 'Tabelle 1 der DGUV Information 203-070 nennt zum Beispiel: Schutzleiterwiderstand höchstens 0,3 Ohm bei Leitungen bis 5 m und 1,5 mm², Isolationswiderstand mindestens 1 Megaohm bei Schutzklasse I und 2 Megaohm bei Schutzklasse II, Schutzleiterstrom höchstens 3,5 mA, Berührungsstrom höchstens 0,5 mA.'),
  ('Woran erkenne ich die Schutzklasse?', 'Schutzklasse II und III haben je ein Symbol auf dem Typschild. Schutzklasse I hat keine eigene Kennzeichnung; ist keine zu erkennen, gilt Schutzklasse I. Akkugeräte haben keine Schutzklasse, ihr Ladegerät schon.'),
  ('Muss eine Prüfplakette auf jedes Gerät?', 'Nein, das generelle Anbringen von Plaketten verlangen die Regelwerke nicht. Für Geräte an wechselnden Einsatzorten muss aber ein Nachweis der letzten Prüfung vor Ort vorliegen (§ 14 Absatz 7 BetrSichV). Eine Plakette ist dafür der einfachste Weg.'),
  ('Was sollte auf der Plakette stehen?', 'Die DGUV schlägt als Vertragspunkt für Prüfdienste mindestens Prüfdatum, nächsten Prüftermin und Prüfgrundlage vor. Abgelaufene Plaketten werden entfernt.'),
  ('Was passiert mit einem Gerät, das durchfällt?', 'Es wird deutlich als unsicher gekennzeichnet und aus dem Verkehr gezogen. Wird es repariert, wird es danach vollständig geprüft, bevor es wieder benutzt wird.'),
  ('Müssen neue Geräte vor der ersten Benutzung geprüft werden?', 'Mindestens auf sichtbare Mängel wie Transportschäden und auf Eignung für den Einsatz. Die volle Prüfung entfällt, wenn der Hersteller bestätigt, dass das Gerät der Unfallverhütungsvorschrift entspricht (§ 5 Absatz 4 DGUV Vorschrift 3). Das CE-Zeichen allein ist laut DGUV kein Prüfzeichen für Sicherheit.'),
  ('Gilt das auch für den Wasserkocher, den eine Mitarbeiterin mitgebracht hat?', 'Ja. Geduldete Privatgeräte sind den Geräten des Betriebs gleichgestellt. Wenn Sie das nicht wollen, verbieten Sie private Geräte und kontrollieren das.'),
  ('Gilt das für gemietete oder geliehene Geräte?', 'Ja, laut DGUV Information 203-071 auch für angemietete oder geliehene Betriebsmittel.'),
  ('Wie lange muss ich die Protokolle aufbewahren?', 'Mindestens bis zur nächsten Prüfung (§ 14 Absatz 7 BetrSichV). Die DGUV empfiehlt, Messwerte länger aufzuheben, weil sie zeigen, wie sich Geräte verändern, und Ihre Fristen begründen.'),
  ('Was muss im Prüfprotokoll stehen?', 'Gesetzlich: Art der Prüfung, Umfang, Ergebnis, Name und Unterschrift der Prüfperson. Die DGUV empfiehlt zusätzlich Gerät mit Inventarnummer, Ort, Datum, Anlass, Prüfgerät, Messverfahren, Messwerte und nächste Frist.'),
  ('Welche Verlängerungsleitung brauche ich auf der Baustelle oder in der Werkstatt?', 'Mindestens eine mittelschwere Gummischlauchleitung H07RN-F oder die Bauart H07BQ-F. PVC-Schlauchleitungen wie H05VV-F sind dafür laut DGUV Information 203-070 ungeeignet.'),
  ('Müssen Ladekabel für Elektroautos geprüft werden?', 'Ja, ortsveränderliche Ladeleitungen werden als ortsveränderliche Betriebsmittel wiederkehrend geprüft. Fest an Wallbox oder Ladesäule angeschlossene Leitungen gehören zur Anlage.'),
  ('Gibt es zwei Monate Spielraum, wenn der Termin knapp verpasst ist?', 'Nicht für gewöhnliche ortsveränderliche Geräte. Die Regel zum Fälligkeitstermin in § 14 Absatz 5 BetrSichV gilt nur für überwachungsbedürftige Anlagen nach Anhang 2 und Arbeitsmittel nach Anhang 3.'),
  ('Gibt es Ausnahmen für kleine Betriebe?', 'Nein. Die Pflichten gelten für jeden Betrieb mit Beschäftigten. Eine einfache Geräteliste und die Protokolle eines Prüfdienstes reichen aber als Nachweis.'),
  ('Wer kontrolliert das?', 'Die Arbeitsschutzbehörde Ihres Landes (Gewerbeaufsicht oder Amt für Arbeitsschutz) und Ihre Berufsgenossenschaft oder Unfallkasse. Die Berufsgenossenschaft kann auch ein Prüfbuch verlangen.'),
  ('Wie hoch ist das Bußgeld, wenn ich nicht prüfen lasse?', 'Bis 10.000 Euro für Verstöße gegen § 5 DGUV Vorschrift 3, bis 5.000 Euro für die in § 22 Absatz 1 BetrSichV genannten Verstöße, etwa wenn Geräte ohne dokumentierte Prüfung benutzt werden, und bis 30.000 Euro, wenn Sie eine vollziehbare Anordnung der Behörde missachten.'),
  ('Was kostet eine Prüfung durch einen Prüfdienst?', 'Dazu nennen die amtlichen Texte keine Zahl. Die DGUV Information 203-071 rät, Angebote nach Gerätegruppen zu vergleichen, den Stundensatz der Prüfperson zu erfragen und Anfahrt, Plaketten, Protokolle und Datenverwaltung einzeln ausweisen zu lassen.'),
  ('Kann ich den Rundgang mit WhatsApp oder Telegram machen?', 'Mit Quickler beantworten Sie die Fragen der Checkliste per WhatsApp oder Telegram, als Sprachnachricht, Text oder Foto, und bekommen das Protokoll in Ihrem eigenen Format als PDF oder Word. Die Messung durch die Elektrofachkraft ersetzt das nicht.'),
  ('Was kostet Quickler?', PRICE),
 ])

# Das Problem / So löst Quickler das (17 Dec 2026)
solve(GUIDE,
 ptitle='Jedes Gerät mit Stecker, mit Inventarnummer und eigenem Prüfdatum',
 ptext='Alles mit Stecker muss geprüft werden, von der Bohrmaschine bis zum Wasserkocher in der Teeküche. Als Richtwert nennt Tabelle 1B sechs Monate, auf Baustellen drei, und verlängern dürfen Sie nur bei einer Fehlerquote unter 2 Prozent. Dazu werden Arbeitsmittel vor jeder Verwendung „auf offensichtliche Mängel, die die sichere Verwendung beeinträchtigen können, kontrolliert“ (BetrSichV § 4 Absatz 5). Mit vielen Geräten und Standorten steht die Geräteliste schnell nicht mehr auf dem Stand der Prüfungen.',
 stitle='Geräteliste, Sichtkontrolle und Prüfaufkleber zusammenhalten',
 s1='Bauen Sie den Check aus Ihrer Geräteliste. Die Fragen je Gerät: Inventarnummer, Standort, Sichtkontrolle ohne Mangel, Datum auf dem Prüfaufkleber, Ergebnis der letzten Prüfung.',
 s2='Senden Sie den Check an die Person je Standort und lassen Sie ihn sich an den Tagen wiederholen, die Sie wählen, zum Beispiel monatlich. Der Prüfabstand je Gerätegruppe steht in Ihrer Gefährdungsbeurteilung.',
 s3='Die Person fotografiert den Prüfaufkleber und das Gerät und sagt per Sprachnachricht, welche Geräte beschädigt aussehen.',
 s4='Je Gerät stehen Inventarnummer, Aufkleberdatum und Foto beisammen, dazu wer es wann geschickt hat. Ein beschädigtes Gerät kommt nach Ihrer Regel auf die Liste zu erledigen, bis es geprüft ist.',
 s5='Laden Sie die Geräteliste als Tabelle oder CSV herunter oder teilen Sie den Link, den jeder ohne Login öffnen kann.',
 closing='Es misst nichts, bewertet keine Messwerte, rechnet keine Fehlerquote und spricht nicht für die Berufsgenossenschaft.',
)
