# German law guide: Fahrzeuge prüfen nach DGUV Vorschrift 70 (5 Dec 2026). Reviewed notes:
# areas/website/country-notes/de-fahrzeugpruefung-dguv-v70.md, change log de-l3-review-fahrzeuge.md.
# Sources: DGUV Vorschrift 70 (Muster, 1. Oktober 1990, Fassung 1. Januar 1997, aktualisiert 2000) with Durchführungsanweisungen,
# DGUV Grundsatz 314-002 (Mai 2018), DGUV Grundsatz 314-003 (Januar 2023), BetrSichV, ArbSchG, SGB VII, OWiG, StVZO
# as on gesetze-im-internet.de on 5 Dec 2026. TRBS text is not quoted (baua.de not readable).
from country_guides_de_common import base, PRICE, gl, gii, ol, ul, p, a, solve

V70 = a('https://publikationen.dguv.de/Regelwerk/DGUV-Vorschriften/1125/Fahrzeuge', 'DGUV Vorschrift 70')
DA70 = a('https://publikationen.dguv.de/Regelwerk/DGUV-Vorschriften/5293/Fahrzeuge-Durchfuehrungsanweisung', 'Durchführungsanweisungen zur DGUV Vorschrift 70')
G002 = a('https://publikationen.dguv.de/Regelwerk/DGUV-Grundsaetze/41/Kontrolle-von-Fahrzeugen-durch-Fahrpersonal', 'DGUV Grundsatz 314-002')
G003 = a('https://publikationen.dguv.de/Regelwerk/DGUV-Grundsaetze/42/Pruefung-von-Fahrzeugen-auf-Betriebssicherheit', 'DGUV Grundsatz 314-003')
B2 = gii('betrsichv_2015/__2.html', 'BetrSichV § 2')
B3 = gii('betrsichv_2015/__3.html', 'BetrSichV § 3')
B4 = gii('betrsichv_2015/__4.html', 'BetrSichV § 4')
B5 = gii('betrsichv_2015/__5.html', 'BetrSichV § 5')
B14 = gii('betrsichv_2015/__14.html', 'BetrSichV § 14')
B22 = gii('betrsichv_2015/__22.html', 'BetrSichV § 22')
B23 = gii('betrsichv_2015/__23.html', 'BetrSichV § 23')
A22 = gii('arbschg/__22.html', 'ArbSchG § 22')
A25 = gii('arbschg/__25.html', 'ArbSchG § 25')
A26 = gii('arbschg/__26.html', 'ArbSchG § 26')
S17 = gii('sgb_7/__17.html', 'SGB VII § 17')
S209 = gii('sgb_7/__209.html', 'SGB VII § 209')
S210 = gii('sgb_7/__210.html', 'SGB VII § 210')
O17 = gii('owig_1968/__17.html', 'OWiG § 17')
Z29 = gii('stvzo_2012/__29.html', 'StVZO § 29')
Z8 = gii('stvzo_2012/anlage_viii.html', 'StVZO Anlage VIII')
GPA = gl('pruefung-von-arbeitsmitteln-betrsichv', 'unserem Leitfaden zur Prüfung von Arbeitsmitteln nach Betriebssicherheitsverordnung')
GGB = gl('gefaehrdungsbeurteilung', 'unserem Leitfaden zur Gefährdungsbeurteilung')
GUW = gl('unterweisung-arbeitsschutz', 'unserem Leitfaden zur Unterweisung')
GST = gl('gabelstapler-pruefung-flurfoerderzeuge', 'unserem Leitfaden zu Gabelstaplern und Flurförderzeugen')
GLE = gl('leitern-und-tritte-pruefen', 'unserem Leitfaden zu Leitern und Tritten')

GUIDE = base('fahrzeugpruefung-dguv-vorschrift-70',
 title='Fahrzeuge prüfen nach DGUV Vorschrift 70: Abfahrtskontrolle und jährliche Prüfung | Quickler',
 desc='Was Sie bei Firmenfahrzeugen prüfen müssen: die Kontrolle vor jeder Schicht, die jährliche Prüfung durch einen Sachkundigen, das Verhältnis zur HU, was ins Protokoll gehört und was ein Verstoß kostet. Nach DGUV Vorschrift 70, DGUV Grundsatz 314-003 und Betriebssicherheitsverordnung.',
 h1='Fahrzeuge prüfen nach DGUV Vorschrift 70: Abfahrtskontrolle, jährliche Prüfung und was die HU nicht abdeckt.',
 lede='Transporter, Firmenwagen und Anhänger sind Arbeitsmittel. Neben der Hauptuntersuchung verlangt die Unfallverhütungsvorschrift „Fahrzeuge“ (DGUV Vorschrift 70) zwei eigene Pflichten: Die Person am Steuer kontrolliert das Fahrzeug vor jeder Arbeitsschicht, und mindestens einmal im Jahr prüft ein Sachkundiger, ob es betriebssicher ist, also verkehrssicher und arbeitssicher. Hier lesen Sie, für welche Fahrzeuge das gilt, was vor der Abfahrt kontrolliert wird, was die jährliche Prüfung umfasst, wann die HU einen Teil davon abdeckt, wer prüfen darf, was ins Protokoll gehört, was die Aufsicht sehen will und welche Bußgelder die Texte nennen. Mit durchgerechnetem Beispiel und Checkliste für den Rundgang. Dies ist ein praktischer Leitfaden, keine Rechtsberatung.',
 take=['Führen Sie eine Liste aller Fahrzeuge, auch der Anhänger, mit dem Datum der letzten Prüfung auf Betriebssicherheit.',
  'Lassen Sie jedes Fahrzeug spätestens zwölf Monate nach der letzten Prüfung von einem Sachkundigen prüfen, bei Bedarf früher.',
  'Verlassen Sie sich nicht auf die HU-Plakette: Die HU deckt im Wesentlichen nur die Verkehrssicherheit ab, und bei Transportern bis 3,5 t ist sie nur alle 24 Monate fällig.',
  'Unterweisen Sie Ihre Leute in der Kontrolle vor jeder Schicht und geben Sie ihnen eine kurze Prüfliste für ihr Fahrzeug.',
  'Bestimmen Sie, wer welches Fahrzeug fahren darf, und halten Sie es am besten schriftlich fest.',
  'Heben Sie jedes Prüfprotokoll mindestens bis zur nächsten Prüfung auf, mit Datum, Umfang, Ergebnis, Name und Unterschrift. Den Rundgang können Sie mit Quickler per WhatsApp oder Telegram machen.'],
 panels=[
  ('Was das Gesetz verlangt', p(
    'Für Firmenfahrzeuge gelten zwei Regelwerke nebeneinander: die Unfallverhütungsvorschrift ' + V70 + ' „Fahrzeuge“ Ihrer Berufsgenossenschaft und die Betriebssicherheitsverordnung. Der ' + G003 + ' sagt ausdrücklich: „Fahrzeuge sind Arbeitsmittel gemäß § 2 Abs. 1 BetrSichV.“ Die wichtigsten Pflichten:'),
    ul(['<strong>V 70 § 36 Absatz 1:</strong> „Der Fahrzeugführer hat vor Beginn jeder Arbeitsschicht die Wirksamkeit der Betätigungs- und Sicherheitseinrichtungen zu prüfen“; während der Schicht achtet er auf augenfällige Mängel.',
      '<strong>V 70 § 36 Absatz 2:</strong> Festgestellte Mängel meldet die Person am Steuer dem zuständigen Aufsichtführenden, beim Fahrerwechsel auch dem Ablöser. „Bei Mängeln, die die Betriebssicherheit gefährden, hat der Fahrzeugführer den Betrieb einzustellen.“',
      '<strong>V 70 § 57 Absatz 1:</strong> „Der Unternehmer hat Fahrzeuge bei Bedarf, mindestens jedoch einmal jährlich, durch einen Sachkundigen auf ihren betriebssicheren Zustand prüfen zu lassen.“',
      '<strong>V 70 § 57 Absatz 2:</strong> „Die Ergebnisse der Prüfung nach Absatz 1 sind schriftlich niederzulegen und mindestens bis zur nächsten Prüfung aufzubewahren.“',
      '<strong>' + B14 + ' Absatz 2:</strong> Arbeitsmittel, die Schäden verursachenden Einflüssen ausgesetzt sind, lässt der Arbeitgeber wiederkehrend von einer zur Prüfung befähigten Person prüfen. Der Grundsatz 314-003 wendet das auf Fahrzeuge an: „Die gleiche Forderung ergibt sich aus § 57 DGUV Vorschrift 70 und 71“.',
      '<strong>' + B4 + ' Absatz 4 und 5:</strong> Arbeitsmittel, für die in § 14 Prüfungen vorgeschrieben sind, dürfen nur verwendet werden, wenn diese Prüfungen durchgeführt und dokumentiert wurden; vor jeder Verwendung werden sie auf offensichtliche Mängel kontrolliert, auch wenn sie wiederkehrend geprüft werden.',
      '<strong>' + B5 + ' Absatz 2:</strong> „Der Arbeitgeber darf Arbeitsmittel nicht zur Verfügung stellen und verwenden lassen, wenn sie Mängel aufweisen, welche die sichere Verwendung beeinträchtigen.“']),
    p('Gelesen haben wir den Mustertext der DGUV (vom 1. Oktober 1990, Fassung 1. Januar 1997, aktualisiert 2000). Verbindlich ist die Fassung, die Ihre Berufsgenossenschaft erlassen hat; der DGUV-Text zeigt selbst, dass einzelne Berufsgenossenschaften Paragraphen abweichend gefasst haben. Für Unternehmen bei einer Unfallkasse gibt es die gleichnamige DGUV Vorschrift 71; die DGUV-Grundsätze gelten für beide.',
      'Quellen: ' + V70 + ' (§ 36, § 57); ' + G003 + ' (Abschnitte 2 und 3.1); ' + B4 + '; ' + B5 + '; ' + B14 + '.')),
  ('Wer muss das, und für welche Fahrzeuge?', p(
    '<strong>Der Unternehmer und die Person am Steuer.</strong> Die jährliche Prüfung und die Auswahl der Fahrer sind Sache des Unternehmers, die Kontrolle vor der Schicht macht die Person, die fährt. Eine Mindestzahl von Beschäftigten oder Fahrzeugen nennen weder die V 70 noch die Betriebssicherheitsverordnung. Ein Betrieb mit einem Transporter ist genauso erfasst wie einer mit zwanzig.',
    '<strong>Welche Fahrzeuge.</strong> „Fahrzeuge im Sinne dieser BG-Vorschrift sind maschinell angetriebene, nicht an Schienen gebundene Landfahrzeuge und deren Anhängefahrzeuge“ (V 70 § 2 Absatz 1), dazu der fahrzeugtechnische Teil selbstfahrender oder verfahrbarer Arbeitsmaschinen (Absatz 2). Für einen kleinen Betrieb heißt das: Transporter, Kasten- und Pritschenwagen, Pkw und Kombi, Lkw jeder Größe und Anhänger, mit und ohne Zulassung für den Straßenverkehr.'),
    p('<strong>Was ausgenommen ist (V 70 § 1 Absatz 2).</strong> Unter anderem:'),
    ul(['Fahrzeuge mit einer Höchstgeschwindigkeit nach Bauart von nicht mehr als 8 km/h und ihre Anhänger,',
      'Bagger, Lader, Planiergeräte, Schürfgeräte und Spezialmaschinen des Erdbaus, Straßenwalzen und Bodenverdichter,',
      'Flurförderzeuge wie Gabelstapler und ihre Anhänger; dafür gilt die DGUV Vorschrift 68, siehe ' + GST + ',',
      'land- oder forstwirtschaftliche Fahrzeuge, Bodengeräte der Luftfahrt, Pistenraupen, Krankenfahrstühle,',
      '„dienstlich oder geschäftlich genutzte Privatfahrzeuge“.']),
    p('<strong>Zu den Privatfahrzeugen.</strong> Weder die Vorschrift noch ihre Durchführungsanweisungen erklären den Begriff. Nach dem Wortlaut meint er Fahrzeuge, die privat gehören und dienstlich genutzt werden, etwa den eigenen Wagen einer Beschäftigten auf einer Dienstfahrt. Ein Fahrzeug, das Ihrer Firma gehört oder das sie least oder mietet und Beschäftigten überlässt, ist nach diesem Verständnis kein Privatfahrzeug. Das ist unsere Lesart, keine bestätigte Auslegung der Berufsgenossenschaft; fragen Sie im Zweifel dort nach.',
      'Quellen: ' + V70 + ' (§ 1, § 2); ' + DA70 + '; ' + G003 + ' (Abschnitt 2).')),
  ('Vor jeder Schicht: die Abfahrtskontrolle', p(
    'Die Kontrolle nach V 70 § 36 ist eine kurze Sicht- und Funktionskontrolle durch die Person am Steuer, keine Werkstattprüfung. Der ' + G002 + ' „Kontrolle von Fahrzeugen durch Fahrpersonal“ (Mai 2018) listet die Punkte. Sie sind so formuliert, „dass ein mit „Nein“ zu beantwortender Prüfpunkt einen Mangel aufzeigt“, und werden um Punkte aus den Betriebsanleitungen der Fahrzeug- und Aufbauhersteller ergänzt. Werden Sicherheitseinrichtungen elektronisch überwacht, genügt eine Prüfung anhand der Warn- und Kontrolleinrichtungen.'),
    ul(['<strong>Licht:</strong> Scheinwerfer, Begrenzungsleuchten, Blinker, Schluss- und Bremsleuchten, Kennzeichenbeleuchtung, auch am Anhänger.',
      '<strong>Räder und Reifen:</strong> Radmuttern vorhanden und fest (Sichtprüfung), keine Reifenschäden, Hauptprofil am ganzen Umfang mindestens 1,6 mm, bei Winterreifen „sollte“ es mindestens 4 mm sein, Winterreifen bei Glätte, kein erkennbarer Minderdruck.',
      '<strong>Bremsen:</strong> Bremsflüssigkeit, Dichtheit, keine ABS-Störung, Bremsprobe gleichmäßig und ausreichend, Feststellbremse, Abreißseil der Auflaufbremse.',
      '<strong>Motor und Lenkung:</strong> Kraftstoff, Öl, Kühlflüssigkeit, keine Tropfen oder Lachen, Lenkspiel in den Grenzen des Herstellers, leichtgängige Lenkung.',
      '<strong>Fahrerassistenz:</strong> eingeschaltet, nicht beeinträchtigt, Sensoren sauber und eisfrei.',
      '<strong>Führerhaus:</strong> Hupe, Spiegel, Scheibenwischer, freie Sicht, Scheiben, Sicherheitsgurte, Fußmatten gegen Verrutschen gesichert, Pedalwege frei.',
      '<strong>Aufbau und Ladung:</strong> Kennzeichen lesbar, Bordwände und Türen gesichert, Dach frei von Schnee und Eis, Zurrpunkte unbeschädigt, Achslasten nicht überschritten, Ladung gegen Verrutschen gesichert.',
      '<strong>Anhänger:</strong> Kupplung geschlossen und gesichert, Leitungen angeschlossen, Abreißseil eingehängt, Zuggabel mindestens 200 mm über dem Boden.',
      '<strong>Zubehör:</strong> Unterlegkeile, wo erforderlich, Hilfsmittel zur Ladungssicherung, Warndreieck. Ein Unterlegkeil ist nach dem Grundsatz unter anderem bei Kraftfahrzeugen über 4000 kg zulässigem Gesamtgewicht und bei zweiachsigen Anhängern über 750 kg erforderlich (ausgenommen Sattel- und Starrdeichselanhänger, für die eigene Regeln gelten).']),
    p('<strong>Zusätzlich kontrollieren</strong> nach Gelände- und Wasserdurchfahrten, nach dem Beladen und nach dem Ankuppeln eines Anhängers (314-002, Abschnitt 1).',
      '<strong>Unterweisen.</strong> Der Arbeitgeber hat die Beschäftigten „so ausreichend und so angemessen zu unterweisen, dass sie in der Lage sind, diese Kontrollen vor und während der Arbeit durchzuführen und dabei Mängel zu erkennen“ (314-002). Die Kontrolle entfällt nicht, weil das Fahrzeug jährlich geprüft wird (' + B4 + ' Absatz 5 Satz 4).',
      '<strong>Aufschreiben?</strong> Eine Pflicht, die tägliche Kontrolle schriftlich abzuhaken, steht weder in § 36 noch in ' + B4 + ' Absatz 5. Der Grundsatz 314-002 enthält in Anhang 1 eine Muster-Prüfliste, „die als Grundlage einer auf das jeweilige Fahrzeug angepassten Prüfliste angewandt werden kann“. Eine kurze Liste hilft Ihnen zu zeigen, dass Sie die Kontrolle organisiert und unterwiesen haben.',
      'Quellen: ' + V70 + ' (§ 36); ' + G002 + ' (Abschnitte 1 und 2, Anhang 1); ' + B4 + '; ' + B5 + '.')),
  ('Mindestens jährlich: die Prüfung auf Betriebssicherheit', p(
    '<strong>Die Frist.</strong> Die V 70 sagt „bei Bedarf, mindestens jedoch einmal jährlich“. Der Grundsatz 314-003 (Abschnitt 4) wird genauer: „spätestens jedoch 12 Monate nach der erstmaligen Verwendung oder der letzten Prüfung“. Wir lesen das so: Rechnen Sie vom tatsächlichen Datum der letzten Prüfung zwölf Monate weiter.',
    '<strong>Keine Nachfrist.</strong> Die Regeln zu Monat und Jahr und die zwei Monate Spielraum in ' + B14 + ' Absatz 5 gelten nach Satz 7 nur für Arbeitsmittel nach Anhang 2 Abschnitt 2 bis 4 und Anhang 3, nicht für normale Fahrzeuge. Eine Toleranz nach der Fälligkeit sehen auch die V 70 und der Grundsatz nicht vor.',
    '<strong>„Bei Bedarf“ früher.</strong> Gründe für eine kürzere Frist sind nach dem Grundsatz die Einsatzbedingungen (besondere Belastungen, Nutzungszeit je Tag), Hinweise in der Betriebsanleitung, Erfahrungen mit Verschleiß und Ausfällen sowie Unfälle oder gehäufte Mängel an vergleichbaren Fahrzeugen. Die Prüfperson „sollte“ eine Frist empfehlen; die Verantwortung bleibt bei Ihnen.',
    '<strong>Sie legen fest.</strong> Art, Umfang und Fristen der Prüfungen ermittelt und legt der Arbeitgeber fest, so dass die Arbeitsmittel „bis zur nächsten festgelegten Prüfung sicher verwendet werden können“ (' + B3 + ' Absatz 6). Zeigt eine Prüfung, dass ein Fahrzeug nicht so lange sicher bleibt, wird die Frist neu festgelegt (' + B14 + ' Absatz 2). Die zwölf Monate sind die Obergrenze aus der Unfallverhütungsvorschrift; die Gefährdungsbeurteilung kann eine kürzere Frist ergeben, keine längere.',
    '<strong>Nach einem Unfall</strong> oder einer längeren Standzeit ist vor der weiteren Verwendung eine außerordentliche Prüfung durch eine befähigte Person fällig (' + B14 + ' Absatz 3: „Außergewöhnliche Ereignisse können insbesondere Unfälle, längere Zeiträume der Nichtverwendung der Arbeitsmittel oder Naturereignisse sein.“). Nach prüfpflichtigen Änderungen wird vor der nächsten Verwendung geprüft.',
    '<strong>Mit Inspektion oder HU verbinden.</strong> Der Grundsatz empfiehlt: Wenn nichts dagegen spricht, „sollten aus organisatorischen Gründen die wiederkehrenden Prüfungen in Zusammenhang mit den Fahrzeuginspektionen oder den Hauptuntersuchungen nach § 29 Straßenverkehrs-Zulassungs-Ordnung (StVZO) erfolgen“. Das ist eine Empfehlung, keine Pflicht.',
    'Quellen: ' + V70 + ' (§ 57); ' + G003 + ' (Abschnitt 4); ' + B3 + '; ' + B14 + '.')),
  ('Die HU ersetzt die Prüfung nicht', p(
    '„Betriebssicherheit = Verkehrssicherheit + Arbeitssicherheit“, schreibt der Grundsatz 314-003. Hauptuntersuchungen und Sicherheitsprüfungen nach § 29 StVZO „sind nicht zu verwechseln mit Prüfungen auf Betriebssicherheit“; sie beinhalten „im Wesentlichen Prüfpunkte der Verkehrssicherheit aber nicht der Arbeitssicherheit“.',
    '<strong>Mit mängelfreier HU</strong> kann sich die Prüfung auf Betriebssicherheit „auf den Bereich der Arbeitssicherheit beschränken“ (314-003, Abschnitt 6.1). Die Durchführungsanweisung zu § 57 sagt ähnlich, der verkehrssichere Teil sei auch erbracht, „wenn ein mängelfreies Ergebnis einer Sachverständigenprüfung nach der StVZO vorliegt“.',
    '<strong>Ohne aktuelle HU</strong> wird beides geprüft. Der Grundsatz nennt als Beispiele „Personenkraftwagen und Lastkraftwagen mit einer zulässigen Gesamtmasse ≤ 3,5 t“, und der Kopf seiner Prüfliste für Pkw sagt: „Wenn keine HU innerhalb der letzten 12 Monate, dann zusätzlich Prüfliste „Verkehrssicherheit und Antriebssystem“.“ Der Grund steht in ' + Z8 + ' Nummer 2.1:'),
    ul(['Pkw: erste HU nach 36 Monaten, danach alle 24 Monate,',
      'Lkw und andere Fahrzeuge zur Güterbeförderung bis 3,5 t zulässige Gesamtmasse, also die typischen Transporter: alle 24 Monate,',
      'Lkw über 3,5 t bis 7,5 t: alle 12 Monate,',
      'Anhänger bis 0,75 t oder ohne eigene Bremse: erste HU nach 36 Monaten, danach alle 24 Monate; Anhänger über 0,75 t bis 3,5 t: alle 24 Monate.']),
    p('Die Prüfung auf Betriebssicherheit ist aber jedes Jahr fällig. Beim Transporter liegt also in jedem zweiten Jahr keine aktuelle HU vor, und der Sachkundige prüft dann Verkehrs- und Arbeitssicherheit. Lassen Sie sich im Protokoll bestätigen, welchen Umfang die Prüfung hatte.',
      '<strong>Firmen-Pkw.</strong> Für Pkw gilt eine Prüfung auf Betriebssicherheit auch als durchgeführt, wenn eine vom Hersteller vorgeschriebene Inspektion einer qualifizierten Fachwerkstatt den verkehrssicheren Zustand nachweist, „welcher auch die Prüfung auf arbeitssicheren Zustand (z. B. der Einrichtungen zur Ladungssicherung) ausweist“ (314-003, 6.1). Die Durchführungsanweisung nennt als Beispiel auch die Warnkleidung. Eine normale Inspektionsrechnung ohne diesen Punkt reicht nach dem Wortlaut nicht.',
      '<strong>Bordcomputer.</strong> „Betriebsabhängige Inspektionsabstände nach Vorgabe von Bordcomputersystemen entbinden nicht von der Ermittlung und Festlegung der Prüffristen“. Zeigt der Wagen 24 Monate bis zur nächsten Inspektion, bleibt es für die Prüfung auf Betriebssicherheit bei höchstens zwölf.',
      'Quellen: ' + G003 + ' (Vorbemerkung, Abschnitte 6.1, 7.2, 7.3); ' + DA70 + ' (zu § 57); ' + Z29 + '; ' + Z8 + '.')),
  ('Was bei der Prüfung angesehen wird', p(
    'Die Prüfung auf Betriebssicherheit besteht nach dem Grundsatz 314-003 (Abschnitt 3.3) aus der Ordnungsprüfung und der technischen Prüfung.',
    '<strong>Ordnungsprüfung.</strong> Festgestellt wird insbesondere, ob'),
    ul(['die nötigen Unterlagen, etwa Betriebs- und Prüfanleitungen von Auf- und Anbauten, vorhanden und schlüssig sind,',
      'die Aufzeichnungen der letzten Prüfung und der Prüfungen von An- und Aufbauten wie Hubladebühnen oder Ladekranen vorhanden sind,',
      'Aufzeichnungen über die vom Hersteller vorgegebenen Wartungsarbeiten vorliegen,',
      'Prüfumfang und Prüffrist festgelegt sind,',
      'das Fahrzeug mit seinen Unterlagen übereinstimmt, etwa mit der Zulassungsbescheinigung Teil I,',
      'sich Beschaffenheit oder Einsatzbedingungen seit der letzten Prüfung geändert haben, auch durch den Tausch sicherheitsrelevanter Teile wie Hydraulik-Schlauchleitungen.']),
    p('<strong>Technische Prüfung.</strong> Die sicherheitsrelevanten Merkmale werden „auf Zustand, Vorhandensein und gegebenenfalls Funktion am Objekt selbst mit geeigneten Verfahren geprüft“: Sichtprüfung, Funktions- und Wirksamkeitsprüfung, Prüfung mit Mess- und Prüfmitteln wie Bremskraftmessgeräten, zerstörungsfreie Prüfung. Mess- und Prüfmittel müssen nach Herstellervorgaben gewartet, kalibriert und überprüft sein.',
      '<strong>Sollzustand.</strong> Den legt der Unternehmer fest, aus der Gefährdungsbeurteilung, mit V 70, Stand der Technik, Herstellerangaben, Art der Arbeiten, Umgebung und Betriebsabläufen. „Der Zustand zum Zeitpunkt der erstmaligen Inbetriebnahme / Verwendung ist nicht zwangsläufig der Sollzustand.“',
      '<strong>Prüflisten.</strong> Der Grundsatz bringt getrennte Listen für Arbeitssicherheit und Verkehrssicherheit, unter anderem für Pkw und Pkw-Kombi, für Transporter und Kastenwagen, für Lkw- und Anhänger-Grundfahrzeuge und Ergänzungslisten für Aufbauten.',
      '<strong>Aufbauten.</strong> „An-, Ein- oder Aufbauten, für die die DGUV Vorschrift 70 und 71 „Fahrzeuge“ nicht gilt, z. B. Ladekrane, Hubladebühnen, Druckbehälter, sind nach den für sie zutreffenden Vorschriften zu prüfen.“ Fehlen die Nachweise dieser Prüfungen am oder im Fahrzeug, ist das nach dem Grundsatz als Mangel zu bewerten.',
      '<strong>Elektro- und Hybridfahrzeuge.</strong> Die Prüfung eines Fahrzeugs mit Hochvoltsystem setzt nach dem Grundsatz „z. B. eine Qualifikation nach der DGUV Information 209-093“ voraus, „auch wenn keine elektrotechnischen Arbeiten durchgeführt werden“.',
      'Quellen: ' + G003 + ' (Abschnitte 3, 5.1, 7); ' + DA70 + ' (zu § 57).')),
  ('Ein durchgerechnetes Beispiel: SHK-Betrieb mit neun Beschäftigten', p(
    'Dieses Beispiel ist erfunden. Ein Sanitär-, Heizungs- und Klimabetrieb mit neun Beschäftigten hat vier Transporter bis 3,5 t (T1 bis T4), einen Firmen-Pkw und einen Anhänger. Heute ist der 5. Dezember 2026. Die letzten Prüfungen auf Betriebssicherheit und der späteste nächste Termin, zwölf Monate später:'),
    ul(['T1, T2 und Anhänger: geprüft am 12.03.2026, fällig spätestens am 12.03.2027, in 97 Tagen.',
      'T3: geprüft am 18.06.2026, fällig spätestens am 18.06.2027, in 195 Tagen.',
      'T4: geprüft am 09.12.2025, fällig spätestens am 09.12.2026, in 4 Tagen.',
      'Pkw (Inspektion mit Nachweis der Arbeitssicherheit): am 23.09.2026, fällig spätestens am 23.09.2027, in 292 Tagen.']),
    p('<strong>Schritt 1: dringend.</strong> T4 ist in vier Tagen fällig, eine Nachfrist gibt es nicht. Ist T4 am 10. Dezember noch nicht geprüft, ist die Frist des § 57 überschritten, und ohne durchgeführte und dokumentierte Prüfung darf T4 nicht verwendet werden (' + B4 + ' Absatz 4). Der Betrieb bucht sofort einen Werkstatttermin.',
      '<strong>Schritt 2: bündeln.</strong> Früher prüfen ist immer erlaubt. Zieht der Betrieb T3 auf den 12.03.2027 vor, kommt die Prüfung 98 Tage früher (18.06.2027 minus 12.03.2027). Dafür gibt es eine Werkstatt, einen Termin, einen Bericht. T3 wird künftig im März geprüft; die Frist wird damit einmal kürzer, nie länger.',
      '<strong>Schritt 3: HU beachten.</strong> Die Transporter haben die HU nur alle 24 Monate. In den Jahren ohne aktuelle HU prüft der Sachkundige Verkehrs- und Arbeitssicherheit, in den Jahren mit mängelfreier HU kann er sich auf die Arbeitssicherheit beschränken. Die Monate der HU stehen auf der Plakette am Kennzeichen.',
      '<strong>Schritt 4: Pkw.</strong> Der Firmenwagen läuft über die Herstellerinspektion. Das Protokoll muss die Arbeitssicherheit ausweisen, etwa Warnkleidung und Ladungssicherung. Frist bleibt der 23.09.2027, auch wenn der Bordcomputer die nächste Inspektion später anzeigt.',
      '<strong>Schritt 5: Abfahrtskontrolle.</strong> Fünf Fahrzeuge werden selbst gefahren; der Anhänger wird mit dem Zugfahrzeug kontrolliert. Angenommen sind 220 Arbeitstage und fünf Minuten je Kontrolle: 5 × 220 = 1.100 Kontrollen im Jahr, 1.100 × 5 = 5.500 Minuten, rund 91,7 Stunden. Teilen sich alle neun die Fahrten gleich, sind das rund 10,2 Stunden je Person im Jahr, verteilt auf wenige Minuten vor der Abfahrt.',
      '<strong>Schritt 6: Fahrer und Unterweisung.</strong> Der Betrieb hält schriftlich fest, wer welches Fahrzeug fahren darf, und unterweist alle neun einmal im Jahr zu Abfahrtskontrolle, Ladungssicherung und Meldung von Mängeln.',
      'Die Tage sind nachgerechnet. Quellen: ' + V70 + ' (§ 57); ' + G003 + ' (Abschnitte 4 und 6.1); ' + Z8 + '; ' + B4 + '.')),
  ('Wer prüfen darf', p(
    '<strong>Der Sachkundige.</strong> Die V 70 verlangt einen „Sachkundigen“, die Betriebssicherheitsverordnung eine „zur Prüfung befähigte Person“. Für Fahrzeuge verbindet der Grundsatz 314-003 beides (Abschnitt 2): „Sachkundiger / Sachkundige gemäß § 57 DGUV Vorschrift 70 und 71 „Fahrzeuge“ ist, wer die Anforderungen an zur Prüfung von Fahrzeugen befähigte Personen gemäß § 2 Abs. 6 BetrSichV erfüllt.“ Diese Gleichsetzung steht im DGUV-Grundsatz, nicht in der Vorschrift oder der Verordnung selbst.',
    '<strong>Die Anforderungen.</strong> Eine zur Prüfung befähigte Person hat durch „Berufsausbildung, ihre Berufserfahrung und ihre zeitnahe berufliche Tätigkeit“ die nötigen Kenntnisse (' + B2 + ' Absatz 6). Der Grundsatz nennt für Fahrzeuge eine abgeschlossene Ausbildung, zum Beispiel als Kfz-Mechaniker, Kfz-Mechatroniker oder Landmaschinen-Mechatroniker, oder ein Studium wie Maschinenbau oder Fahrzeugtechnik; praktische Erfahrung mit Fahrzeugen über einen angemessenen Zeitraum; und zeitnahe Tätigkeit, wozu „die Durchführung von oder Beteiligung an mehreren Prüfungen pro Jahr (Erhalt der Prüfpraxis)“ gehört.',
    '<strong>Sie legen fest.</strong> Welche Voraussetzungen Ihre Prüfperson erfüllen muss, ermitteln und legen Sie fest (' + B3 + ' Absatz 6).',
    '<strong>Eigene Leute oder Werkstatt.</strong> Beides geht. Der Unternehmer kann „auch externe Personen oder Unternehmen beauftragen“; die Verantwortung für die Qualifikation bleibt bei ihm. Eigene Prüfpersonen sind bei der Prüfung an keine fachlichen Weisungen gebunden und dürfen wegen ihrer Prüftätigkeit nicht benachteiligt werden (' + B14 + ' Absatz 6). Sie dürfen auch mehrere Prüfpersonen mit klar abgegrenzten Aufgaben beauftragen, müssen aber sicherstellen, dass das Fahrzeug als Ganzes im festgelegten Umfang und fristgerecht geprüft wird.',
    '<strong>Der Auftrag.</strong> Bei der Vergabe sind „Prüfart, -tiefe und -umfang sowie die Zulässigkeitsgrenzen der beabsichtigten Prüfverfahren“ abzustimmen (314-003, 6.2). Schreiben Sie in den Auftrag: Kennzeichen und Fahrgestellnummer, „Prüfung auf Betriebssicherheit nach § 57 DGUV Vorschrift 70 und DGUV Grundsatz 314-003, Arbeitssicherheit und Verkehrssicherheit“, die Aufbauten und das Datum der letzten Prüfung.',
    'Quellen: ' + G003 + ' (Abschnitte 2, 5, 6.2); ' + B2 + '; ' + B3 + '; ' + B14 + '.')),
  ('Wer fahren darf', p(
    'Mit dem selbstständigen Führen von Fahrzeugen darf der Unternehmer nur Versicherte beschäftigen (V 70 § 35 Absatz 1),'),
    ol(['„die das 18. Lebensjahr vollendet haben“,',
      '„die körperlich und geistig geeignet sind“,',
      '„die im Führen des Fahrzeuges unterwiesen sind und ihre Befähigung hierzu gegenüber dem Unternehmer nachgewiesen haben“ und',
      '„von denen zu erwarten ist, dass sie die ihnen übertragenen Aufgaben zuverlässig erfüllen“.']),
    p('„Sie müssen vom Unternehmer zum Führen des Fahrzeuges bestimmt sein.“ Von der Altersgrenze darf für die Ausbildung zum Berufskraftfahrer unter Aufsicht abgewichen werden (Absatz 2). Eine Schriftform verlangt § 35 nicht; die Durchführungsanweisung hält es für „zweckmäßig, den Auftrag zum Führen des Fahrzeuges schriftlich zu erteilen“.',
      '<strong>Betriebsanweisung.</strong> Der Unternehmer sorgt dafür, dass die Betriebsanleitungen des Herstellers befolgt werden. Müssen zur Verhütung von Unfällen besondere Regeln beachtet werden, stellt er Betriebsanweisungen „in verständlicher Form und Sprache“ auf und bringt sie den Versicherten zur Kenntnis (§ 34). Mögliche Inhalte sind laut Durchführungsanweisung etwa innerbetriebliche Verkehrsregeln, Höchstgeschwindigkeiten, Achslasten, Nutzlast, Anhängelast, Ladungssicherung und das Verhalten bei Betriebsstörungen.',
      '<strong>Unterweisung.</strong> Die Prüfpunkte des Grundsatzes 314-002 können „auch als Grundlage für eine Unterweisung der Fahrzeugführerinnen oder Fahrzeugführer verwendet werden“. Wie Sie unterweisen, steht in ' + GUW + '.',
      'Quellen: ' + V70 + ' (§ 34, § 35); ' + DA70 + ' (zu § 34 und § 35); ' + G002 + '.')),
  ('Kleinbetriebe', ul([
    '<strong>Keine Ausnahme nach Größe.</strong> Weder V 70 noch Betriebssicherheitsverordnung befreien kleine Betriebe. Die Pflicht gilt ab dem ersten Fahrzeug.',
    '<strong>Prüfung vergeben ist normal.</strong> Ohne eigene Kfz-Fachkraft geht die Prüfung an eine Werkstatt. Der Grundsatz erlaubt das ausdrücklich; die Verantwortung bleibt bei Ihnen.',
    '<strong>Rechnung ist kein Protokoll.</strong> Die Werkstattrechnung muss die Mindestangaben enthalten oder durch ein Protokoll ergänzt werden.',
    '<strong>Anhänger nicht vergessen.</strong> Sie sind „Anhängefahrzeuge“ im Sinne von § 2 und prüfpflichtig, auch ohne Motor.',
    '<strong>Gleichartige Fahrzeuge</strong> können Sie in einer gemeinsamen Gefährdungsbeurteilung „Firmenfahrzeuge“ erfassen und die Besonderheiten (Anhänger, Aufbau, Dachträger) ergänzen; das ist unser Vorschlag. Wie die Beurteilung aufgebaut wird, steht in ' + GGB + '.',
    '<strong>Geleast oder gemietet.</strong> Wer Fahrzeuge Beschäftigten zur Verfügung stellt und verwenden lässt, hat nach dem Wortlaut von ' + B5 + ' die Pflichten des Arbeitgebers, auch bei Leasing und Miete. Wer die Prüfung nach § 57 beauftragt, regeln die gelesenen Texte nicht; lassen Sie sich den Nachweis schriftlich geben.',
    '<strong>Firmenwagen auch privat genutzt?</strong> Nach unserer Lesart bleibt er Arbeitsmittel; ausdrücklich sagt das kein Text.']),
    p('Quellen: ' + V70 + ' (§ 2, § 57); ' + G003 + ' (Abschnitt 5.1); ' + B5 + '.')),
  ('Wer kontrolliert', p(
    'Zwei Stellen dürfen kommen:'),
    ul(['<strong>Ihre Berufsgenossenschaft oder Unfallkasse.</strong> Sie überwacht die Unfallverhütung und berät (' + S17 + ') und ist Bußgeldbehörde für ihre Unfallverhütungsvorschriften (' + S210 + ').',
      '<strong>Die Arbeitsschutzbehörde Ihres Landes.</strong> Sie darf Auskünfte und Unterlagen verlangen, Betriebsstätten zu den Betriebs- und Arbeitszeiten betreten, besichtigen und prüfen und Arbeitsmittel prüfen (' + A22 + ').']),
    p('Was dort gefragt werden kann, leiten wir aus den Pflichten ab; eine amtliche Liste haben wir nicht gelesen:'),
    ol(['Liegt für jedes Fahrzeug das letzte Prüfprotokoll vor, mit Art, Umfang, Ergebnis, Name und Unterschrift?',
      'Erfüllt die Prüfperson die Anforderungen, und haben Sie die Voraussetzungen festgelegt?',
      'Stehen die Prüffristen in der Gefährdungsbeurteilung?',
      'Gibt es, wo nötig, eine Betriebsanweisung, und sind die Fahrer unterwiesen?',
      'Ist festgelegt, wer welches Fahrzeug fahren darf?',
      'Ist bei Fahrzeugen im Außeneinsatz ein Nachweis der letzten Prüfung dabei?',
      'Sind festgestellte Mängel beseitigt und ist das belegt?',
      'Sind Aufbauten wie Ladebordwand, Kran oder Flüssiggasanlage eigens geprüft?']),
    p('Quellen: ' + S17 + '; ' + S210 + '; ' + A22 + '.')),
  ('Bußgelder und Strafen', p(
    'Die Texte nennen Höchstbeträge, keine festen Sätze.',
    '<strong>Unfallverhütungsvorschrift.</strong> Nach § 58 des Mustertextes handelt ordnungswidrig im Sinne des ' + S209 + ' Absatz 1 Nummer 1, wer vorsätzlich oder fahrlässig unter anderem diesen Bestimmungen zuwiderhandelt:'),
    ul(['§ 36, der Kontrolle vor der Schicht und dem Einstellen des Betriebs bei gefährlichen Mängeln,',
      '§ 57, der jährlichen Prüfung durch den Sachkundigen und der schriftlichen Aufzeichnung,',
      '§ 35 Absatz 1 Satz 1 Nummer 1 oder 3 und Satz 2: Fahrer unter 18, nicht unterwiesen oder ohne nachgewiesene Befähigung, nicht vom Unternehmer bestimmt,',
      'außerdem zum Beispiel § 37 Absatz 2 (Fahrzeuge beim Be- und Entladen gegen Fortrollen und Kippen sichern), § 56 (Instandhaltung, Warnkleidung) und vielen Bestimmungen zu Bau und Ausrüstung.']),
    p('Nicht in der Liste stehen § 34 (Betriebsanweisung) und § 35 Absatz 1 Nummer 2 und 4. Die Geldbuße beträgt bis zu 10.000 Euro (' + S209 + ' Absatz 3), bei Fahrlässigkeit höchstens die Hälfte, also 5.000 Euro (' + O17 + ' Absatz 2). Ob die Liste in der Fassung Ihrer Berufsgenossenschaft gleich ist, sehen Sie dort.',
      '<strong>Betriebssicherheitsverordnung.</strong> Ordnungswidrig im Sinne des Arbeitsschutzgesetzes handelt nach ' + B22 + ' Absatz 1 unter anderem, wer'),
    ul(['nicht dafür sorgt, dass Arbeitsmittel, für die in § 14 Prüfungen vorgeschrieben sind, nur verwendet werden, wenn die Prüfungen durchgeführt und dokumentiert wurden (Nummer 8),',
      'ein Arbeitsmittel mit Mängeln verwenden lässt (Nummer 9),',
      'eine außerordentliche Prüfung, etwa nach einem Unfall, nicht oder nicht rechtzeitig machen lässt (Nummer 29),',
      'ein Prüfergebnis nicht aufzeichnen und aufbewahren lässt (Nummer 30) oder die Mindestangaben weglässt (Nummer 31).']),
    p('Die überschrittene Frist der wiederkehrenden Prüfung ist in § 22 nicht als eigener Tatbestand genannt; wer ein Fahrzeug ohne durchgeführte und dokumentierte Prüfung weiter fahren lässt, fällt nach dem Wortlaut unter Nummer 8. Rahmen: bis zu 5.000 Euro (' + A25 + ' Absatz 2), bei Fahrlässigkeit höchstens 2.500 Euro (' + O17 + ' Absatz 2).',
      '<strong>Straftat.</strong> Wer durch einen vorsätzlichen Verstoß nach § 22 Absatz 1 Leben oder Gesundheit eines Beschäftigten gefährdet, macht sich strafbar (' + B23 + ' Absatz 1, ' + A26 + ' Nummer 2): Freiheitsstrafe bis zu einem Jahr oder Geldstrafe.',
      'Was ein Verstoß im Einzelfall kostet und welche Folgen ein Unfall mit ungeprüftem Fahrzeug für Haftung und Versicherung hat, regeln diese Texte nicht.',
      'Quellen: ' + V70 + ' (§ 58); ' + S209 + '; ' + O17 + '; ' + B22 + '; ' + B23 + '; ' + A25 + '; ' + A26 + '.')),
  ('Aufbewahrung', p(
    'Die Ergebnisse der Prüfung werden „schriftlich niedergelegt“ und „mindestens bis zur nächsten Prüfung“ aufbewahrt (V 70 § 57 Absatz 2, ' + B14 + ' Absatz 7). Nach der Verordnung gibt die Aufzeichnung mindestens Auskunft über Art der Prüfung, Prüfumfang, Ergebnis sowie Name und Unterschrift der zur Prüfung befähigten Person, „bei ausschließlich elektronisch übermittelten Dokumenten elektronische Signatur“. Aufzeichnungen dürfen elektronisch aufbewahrt werden.',
    '<strong>Was der Grundsatz 314-003 dazu nennt (6.4):</strong> Kenndaten von Fahrzeug und Aufbau, aktuelle Betriebsdaten wie Kilometerstand oder Betriebsstunden, Datum, Prüfgrundlagen (etwa „DGUV Grundsatz 314-003“), Prüfumfang (Gesamtfahrzeug, Grundfahrzeug oder Aufbau), Ergebnis, Bewertung der Mängel mit Aussage zum Weiterbetrieb, Name und gegebenenfalls Anschrift der Prüfperson. Die Prüfperson unterschreibt, und Sie bekommen die Aufzeichnung zur Kenntnis.',
    '<strong>Nachweis unterwegs.</strong> Werden Arbeitsmittel an unterschiedlichen Betriebsorten verwendet, ist „am Einsatzort ein Nachweis über die Durchführung der letzten Prüfung vorzuhalten“ (' + B14 + ' Absatz 7). Der Grundsatz überträgt das auf Fahrzeuge im Einsatz außerhalb der Betriebsstätte: Nachweis „am oder im Fahrzeug“. Prüfplaketten haben sich bewährt, dürfen aber nicht mit der HU-Plakette oder der Prüfmarke der Sicherheitsprüfung verwechselbar sein.',
    '<strong>Wie lange?</strong> Eine längere Frist in Jahren nennen die gelesenen Texte nicht. Viele Betriebe heben die Protokolle länger auf, etwa für Rückfragen nach einem Unfall oder beim Verkauf; das ist Ihre Entscheidung.',
    'Quellen: ' + V70 + ' (§ 57); ' + B14 + '; ' + G003 + ' (Abschnitt 6.4); ' + DA70 + ' (zu § 57 Absatz 2).')),
  ('Häufige Fehler', ol([
    'Die HU-Plakette gilt als Prüfnachweis. Die HU deckt im Wesentlichen nur die Verkehrssicherheit ab.',
    'Beim Transporter bis 3,5 t wird im Jahr ohne HU nur die Arbeitssicherheit geprüft.',
    'Die Werkstattrechnung wird ohne Protokoll abgeheftet; Umfang, Ergebnis, Name und Unterschrift fehlen.',
    'Der Anhänger wird vergessen.',
    'Die Frist wird bis zum Monatsende gerechnet statt zwölf Monate ab der letzten Prüfung.',
    'Eine Nachfrist von zwei Monaten wird unterstellt; die gilt für normale Fahrzeuge nicht.',
    'Die Herstellerinspektion beim Firmen-Pkw weist die Arbeitssicherheit nicht aus.',
    'Der Bordcomputer bestimmt die Prüffrist.',
    'Niemand hat die Kontrolle vor der Abfahrt unterwiesen.',
    'Mängel werden nur mündlich gemeldet, und ihre Beseitigung wird nicht geprüft und nicht belegt.',
    'Die Prüfperson erfüllt die Anforderungen nicht, oder die Voraussetzungen sind nicht festgelegt.',
    'Ladebordwand, Ladekran oder Flüssiggasanlage werden nicht eigens geprüft.',
    'Elektro- und Hybridfahrzeuge werden ohne Hochvolt-Qualifikation geprüft.',
    'Ein Fahrzeug mit offensichtlichen Mängeln fährt weiter.',
    'Es ist nicht festgelegt, wer welches Fahrzeug fahren darf.']),
    p('Quellen: ' + V70 + '; ' + G003 + '; ' + B5 + '; ' + B14 + '.')),
  ('Form und Vorlage', p(
    'Eine bestimmte Form schreibt § 57 nicht vor, nur „schriftlich niederzulegen“. Die Durchführungsanweisung nennt als Beispiele „Prüfbuch, Prüfkartei oder Prüfbericht“. Die Prüflisten des Grundsatzes 314-003 „können als Aufzeichnung verwendet werden“, andere Formen sind nicht ausgeschlossen. Elektronisch aufbewahren dürfen Sie nach ' + B14 + ' Absatz 7.',
    'Für die Kontrolle vor der Schicht ist die Muster-Prüfliste in Anhang 1 des Grundsatzes 314-002 eine gute Grundlage, angepasst an Ihr Fahrzeug. Für den Rundgang durch den Fuhrpark, also die Kontrolle der Organisation, nehmen Sie die Checkliste unten.',
    'Quellen: ' + DA70 + ' (zu § 57 Absatz 2); ' + G003 + ' (Abschnitt 6.4); ' + G002 + ' (Anhang 1); ' + B14 + '.')),
  ('Die Checkliste für den Rundgang', p('Diese Fragen gehen Sie beim Rundgang über Hof und Fuhrpark durch, Fahrzeug für Fahrzeug. Bei jeder Ja/Nein-Frage ist Ja die gute Antwort. Wählen Sie N/A, wenn eine Frage für ein Fahrzeug nicht gilt, etwa die Fragen zum Anhänger beim Pkw.'),
    p('<strong>Fahrzeug</strong>'),
    ol(['Welches Fahrzeug wird gerade angesehen (Kennzeichen)?', 'Steht das Fahrzeug auf der Fahrzeugliste, auch wenn es geleast, gemietet oder ein Anhänger ist?', 'Foto des Kennzeichens'], 1),
    p('<strong>Prüfstatus</strong>'),
    ol(['Wurde das Fahrzeug in den letzten zwölf Monaten auf Betriebssicherheit geprüft?', 'Liegt das Protokoll mit Datum, Umfang, Ergebnis, Name und Unterschrift vor?', 'Hat die letzte Prüfung auch die Verkehrssicherheit umfasst, falls keine aktuelle mängelfreie HU vorlag?', 'Ist die HU-Plakette gültig?', 'Liegt im Fahrzeug ein Nachweis der letzten Prüfung, etwa eine Prüfplakette oder eine Kopie?', 'Sind Aufbauten wie Ladebordwand, Kran oder Flüssiggasanlage mit eigenem Nachweis geprüft?', 'Sind die Mängel aus der letzten Prüfung beseitigt und ist das belegt?'], 4),
    p('<strong>Zustand</strong>'),
    ol(['Funktionieren Licht, Blinker und Bremsleuchten?', 'Sind die Reifen ohne sichtbare Schäden und mit ausreichendem Profil?', 'Ist das Fahrzeug ohne erkennbare Öl- oder Kraftstoffverluste?', 'Sind Spiegel, Scheiben und Scheibenwischer in Ordnung?', 'Sind Zurrpunkte und Hilfsmittel zur Ladungssicherung vorhanden und unbeschädigt?', 'Sind Warndreieck und, wo erforderlich, Unterlegkeile an Bord?', 'Sind beim Anhänger Kupplung, Abreißseil und Leitungen in Ordnung?', 'Foto eines Mangels'], 11),
    p('<strong>Organisation</strong>'),
    ol(['Ist festgelegt, wer dieses Fahrzeug fahren darf?', 'Gibt es eine Prüfliste für die Kontrolle vor der Schicht, und wird sie genutzt?', 'Sind die Fahrer im letzten Jahr zu Abfahrtskontrolle und Ladungssicherung unterwiesen worden?', 'Wissen die Fahrer, wem sie Mängel melden?', 'Steht die Prüffrist für dieses Fahrzeug in der Gefährdungsbeurteilung?', 'Was ist nach diesem Rundgang zu erledigen, von wem und bis wann?'], 19),
    p('Quellen: ' + V70 + ' (§ 35, § 36, § 57); ' + G002 + '; ' + G003 + '; ' + B14 + '.')),
  ('Verwandte Regeln', ul([
    '<strong>Prüfung von Arbeitsmitteln:</strong> Fristen, befähigte Person und Aufzeichnungen für alle Arbeitsmittel, ausführlich in ' + GPA + '. Für einen Ladekran oder eine Flüssiggasanlage auf dem Fahrzeug können nach Anhang 3 der Verordnung zusätzliche feste Fristen gelten.',
    '<strong>Gabelstapler und andere Flurförderzeuge</strong> fallen nicht unter die V 70, sondern unter die DGUV Vorschrift 68: ' + GST + '.',
    '<strong>Gefährdungsbeurteilung.</strong> Dort stehen Sollzustand und Prüffristen Ihrer Fahrzeuge: ' + GGB + '.',
    '<strong>Unterweisung</strong> zu Abfahrtskontrolle, Ladungssicherung und Betriebsanweisung: ' + GUW + '.',
    '<strong>Leitern im Fahrzeug:</strong> Der Grundsatz 314-002 nennt die Anlegeleiter als Zubehör, wo sie erforderlich ist. Als Arbeitsmittel wird sie eigens geprüft: ' + GLE + '.',
    '<strong>Ladung.</strong> Die V 70 regelt das Be- und Entladen in § 37; der Grundsatz 314-002 verweist für die Ladungssicherung auf die VDI-Richtlinie 2700.',
    '<strong>Unfallkassen:</strong> Für den öffentlichen Dienst gilt die gleichnamige DGUV Vorschrift 71.']),
    p('Quellen: ' + V70 + ' (§ 1, § 37); ' + G002 + '; ' + B3 + '; ' + B14 + '.')),
  ('Den Rundgang mit dem Telefon und Quickler machen', p(
    'Lästig ist beim Fuhrpark selten die Prüfung in der Werkstatt, sondern alles drumherum: wissen, welches Fahrzeug wann fällig ist, ob der Nachweis im Wagen liegt, welche Mängel noch offen sind, und hinterher alles abtippen. Mit Quickler gehen Sie mit dem Telefon über den Hof und beantworten die Fragen der Checkliste per WhatsApp oder Telegram, als Sprachnachricht, Text oder Foto von Kennzeichen, Plakette oder Schaden. Quickler schreibt daraus das Protokoll in Ihrem eigenen Format, als PDF oder Word. Mängel landen auf der Liste Zu erledigen, mit Foto.',
    'Was nicht gesagt wurde, erfindet Quickler nicht. Wer den Rundgang macht, braucht keine neue App. Jede Änderung, die Sie im Protokoll machen, steht auch in den Downloads.',
    'Quickler ersetzt nicht den Sachkundigen, nicht die Werkstatt und nicht die Fachkraft für Arbeitssicherheit, die Sie berät. Achten Sie darauf, dass jedes Prüfprotokoll die Angaben aus § 14 Absatz 7 enthält, auch Name und Unterschrift der Prüfperson.',
    PRICE)),
  ('Was Quickler nicht tut', p(
    'Quickler prüft keine Fahrzeuge, entscheidet nicht, ob ein Fahrzeug betriebssicher ist, und legt keine Prüffristen fest. Das bleibt bei der Prüfperson und bei Ihnen als Unternehmer. Quickler erspart Ihnen, aufzuschreiben, was Sie beim Rundgang schon gesagt und fotografiert haben, und zeigt Ihnen, was noch zu erledigen ist.')),
 ],
 faq=[
  ('Muss ich meine Firmenfahrzeuge jedes Jahr prüfen lassen?', 'Ja. Nach § 57 DGUV Vorschrift 70 lässt der Unternehmer Fahrzeuge „bei Bedarf, mindestens jedoch einmal jährlich“ durch einen Sachkundigen auf ihren betriebssicheren Zustand prüfen. Eine Mindestzahl von Fahrzeugen oder Beschäftigten gibt es nicht.'),
  ('Ist die HU gleichzeitig die Prüfung nach § 57?', 'Nein, nicht allein. Eine mängelfreie HU kann den verkehrssicheren Teil abdecken; die Arbeitssicherheit wird zusätzlich geprüft. Bei Pkw und Transportern bis 3,5 t ist die HU nur alle 24 Monate fällig, im Jahr dazwischen gehört auch die Verkehrssicherheit in die Prüfung (DGUV Grundsatz 314-003, Abschnitt 6.1; StVZO Anlage VIII).'),
  ('Reicht beim Firmen-Pkw die Herstellerinspektion?', 'Ja, wenn die Inspektion vom Hersteller vorgeschrieben ist, von einer qualifizierten Fachwerkstatt gemacht wurde und das Ergebnis auch die Prüfung auf arbeitssicheren Zustand ausweist, etwa die Einrichtungen zur Ladungssicherung (314-003, 6.1). Eine Rechnung ohne diesen Punkt reicht nicht.'),
  ('Muss die Prüfung genau zwölf Monate nach der letzten sein?', 'Spätestens dann. Der Grundsatz 314-003 sagt: „spätestens jedoch 12 Monate nach der erstmaligen Verwendung oder der letzten Prüfung“. Früher geht immer. Eine Nachfrist gibt es nicht; die Zwei-Monats-Regel in § 14 Absatz 5 BetrSichV gilt nur für Anhang 2 Abschnitt 2 bis 4 und Anhang 3.'),
  ('Wer ist Sachkundiger für Fahrzeuge?', 'Nach dem Grundsatz 314-003, wer die Anforderungen an eine zur Prüfung befähigte Person nach § 2 Absatz 6 BetrSichV erfüllt: passende Berufsausbildung, etwa Kfz-Mechatroniker, Berufserfahrung mit Fahrzeugen und zeitnahe Prüfpraxis.'),
  ('Darf mein eigener Kfz-Mechaniker die Fahrzeuge prüfen?', 'Ja, wenn er die Anforderungen erfüllt, die Sie festgelegt haben. Bei der Prüfung ist er an keine fachlichen Weisungen gebunden und darf wegen der Prüfung nicht benachteiligt werden (§ 14 Absatz 6 BetrSichV).'),
  ('Gilt die Pflicht auch für Anhänger ohne Motor?', 'Ja. Fahrzeuge im Sinne der V 70 sind „maschinell angetriebene, nicht an Schienen gebundene Landfahrzeuge und deren Anhängefahrzeuge“ (§ 2 Absatz 1).'),
  ('Gilt sie für den privaten Wagen einer Beschäftigten auf Dienstfahrt?', 'Nach dem Wortlaut sind „dienstlich oder geschäftlich genutzte Privatfahrzeuge“ vom Geltungsbereich der V 70 ausgenommen (§ 1 Absatz 2 Nummer 12). Eine Auslegung der Berufsgenossenschaft dazu liegt uns nicht vor.'),
  ('Gilt die V 70 für Gabelstapler?', 'Nein. Flurförderzeuge und ihre Anhänger sind ausgenommen (§ 1 Absatz 2 Nummer 4); für sie gilt die DGUV Vorschrift 68.'),
  ('Muss die Abfahrtskontrolle jeden Tag aufgeschrieben werden?', 'Eine Pflicht dazu steht weder in § 36 V 70 noch in § 4 Absatz 5 BetrSichV. Der Grundsatz 314-002 enthält eine Muster-Prüfliste, die Sie für Ihr Fahrzeug anpassen können.'),
  ('Was prüft der Fahrer vor der Abfahrt?', 'Licht, Reifen, Bremsen, Motor, Lenkung, Fahrerassistenz, Führerhaus, Aufbau, Ladungssicherung, Anhängerkupplung und Zubehör, nach den Prüfpunkten 2.1 bis 2.11 des Grundsatzes 314-002, ergänzt um die Betriebsanleitung.'),
  ('Was passiert, wenn der Fahrer einen Mangel findet?', 'Er meldet ihn dem zuständigen Aufsichtführenden, beim Fahrerwechsel auch dem Ablöser. Gefährdet der Mangel die Betriebssicherheit, stellt er den Betrieb ein (§ 36 Absatz 2 V 70). Der Arbeitgeber darf mangelhafte Fahrzeuge nicht verwenden lassen (§ 5 Absatz 2 BetrSichV).'),
  ('Wie lange muss ich das Prüfprotokoll aufbewahren?', 'Mindestens bis zur nächsten Prüfung (§ 57 Absatz 2 V 70, § 14 Absatz 7 BetrSichV). Eine längere Frist in Jahren nennen die Texte nicht.'),
  ('Was gehört ins Prüfprotokoll?', 'Nach der Verordnung mindestens Art der Prüfung, Prüfumfang, Ergebnis sowie Name und Unterschrift der Prüfperson. Der Grundsatz 314-003 nennt dazu Kenndaten, Betriebsdaten wie den Kilometerstand, Datum, Prüfgrundlage, Bewertung der Mängel und eine Aussage zum Weiterbetrieb.'),
  ('Muss der Nachweis im Fahrzeug liegen?', 'Werden Arbeitsmittel an unterschiedlichen Betriebsorten verwendet, ist am Einsatzort ein Nachweis der letzten Prüfung vorzuhalten (§ 14 Absatz 7 BetrSichV). Für Fahrzeuge heißt das nach dem Grundsatz 314-003: am oder im Fahrzeug. Prüfplaketten haben sich bewährt, dürfen aber nicht mit der HU-Plakette verwechselbar sein.'),
  ('Wer darf ein Firmenfahrzeug fahren?', 'Wer mindestens 18 ist, körperlich und geistig geeignet, im Führen unterwiesen, seine Befähigung nachgewiesen hat, zuverlässig ist und vom Unternehmer zum Fahren bestimmt wurde (§ 35 V 70). Für die Ausbildung zum Berufskraftfahrer gibt es eine Ausnahme von der Altersgrenze.'),
  ('Muss ich den Fahrauftrag schriftlich erteilen?', 'Vorgeschrieben ist es in der V 70 nicht. Die Durchführungsanweisung hält es für „zweckmäßig“. Bei Gabelstaplern mit Fahrersitz oder Fahrerstand verlangt die DGUV Vorschrift 68 dagegen einen schriftlichen Auftrag.'),
  ('Was ist nach einem Unfall?', 'Vor der weiteren Verwendung ist eine außerordentliche Prüfung durch eine befähigte Person fällig; Unfälle nennt § 14 Absatz 3 BetrSichV ausdrücklich als außergewöhnliches Ereignis.'),
  ('Muss ich bei Elektrofahrzeugen etwas beachten?', 'Ja. Die Prüfung eines Fahrzeugs mit Hochvoltsystem setzt nach dem Grundsatz 314-003 zum Beispiel eine Qualifikation nach DGUV Information 209-093 voraus, auch wenn keine elektrotechnischen Arbeiten gemacht werden.'),
  ('Was kostet ein Verstoß?', 'Nach der Unfallverhütungsvorschrift mit § 209 SGB VII bis zu 10.000 Euro, etwa für eine fehlende Prüfung nach § 57 oder fehlende Kontrolle nach § 36; bei Fahrlässigkeit höchstens die Hälfte. Nach der Betriebssicherheitsverordnung bis zu 5.000 Euro, etwa für ein Fahrzeug ohne dokumentierte Prüfung im Einsatz. Wer vorsätzlich Leben oder Gesundheit gefährdet, macht sich strafbar.'),
  ('Kann ich den Rundgang mit WhatsApp oder Telegram machen?', 'Mit Quickler beantworten Sie die Fragen der Checkliste per WhatsApp oder Telegram, als Sprachnachricht, Text oder Foto, und bekommen das Protokoll in Ihrem eigenen Format als PDF oder Word. Die Prüfung durch den Sachkundigen ersetzt das nicht.'),
  ('Was kostet Quickler?', PRICE),
 ])

# Das Problem / So löst Quickler das (17 Dec 2026)
solve(GUIDE,
 ptitle='Vor jeder Schicht, einmal im Jahr und nicht nur die HU',
 ptext='Nach V 70 § 57 lässt der Unternehmer Fahrzeuge „bei Bedarf, mindestens jedoch einmal jährlich, durch einen Sachkundigen auf ihren betriebssicheren Zustand prüfen zu lassen“, und die Person am Steuer prüft vor jeder Arbeitsschicht die Betätigungs- und Sicherheitseinrichtungen (§ 36). Die HU ersetzt das nicht. Bei mehreren Fahrzeugen und Fahrenden müssen Abfahrtskontrolle, Mängelmeldung und das Datum der letzten Prüfung je Fahrzeug zusammenfinden.',
 stitle='Abfahrtskontrolle und Datum der Jahresprüfung je Fahrzeug festhalten',
 s1='Bauen Sie den Check aus Ihrer Prüfliste für das Fahrzeug. Die Fragen: Kennzeichen, Betätigungs- und Sicherheitseinrichtungen wirksam, augenfällige Mängel, Datum der letzten Prüfung durch den Sachkundigen.',
 s2='Senden Sie den Check zu Schichtbeginn an die Person am Steuer und lassen Sie ihn sich an den Arbeitstagen wiederholen, die Sie wählen.',
 s3='Die Person schickt ein Foto des Fahrzeugs oder des Mangels und sagt per Sprachnachricht, was beim Rundgang auffiel.',
 s4='Je Fahrzeug und Schicht steht die Antwort mit Foto, Fahrer und Zeit da. Ein Mangel kommt nach Ihrer Regel mit einem Satz aus der Sprachnachricht auf die Liste zu erledigen, sodass die Aufsichtführenden ihn sehen.',
 s5='Laden Sie die Kontrollen als Tabelle herunter oder teilen Sie den Link, den jeder ohne Login öffnen kann.',
 closing='Es besichtigt kein Fahrzeug, entscheidet nicht, ob ein Mangel die Betriebssicherheit gefährdet, und spricht nicht für die Berufsgenossenschaft.',
)
