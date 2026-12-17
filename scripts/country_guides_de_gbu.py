# German guide: Gefährdungsbeurteilung nach Arbeitsschutzgesetz (5 Dec 2026). Source: country-notes/de-gefaehrdungsbeurteilung.md,
# reviewed in de-l1-review-gbu.md (ArbSchG Stand Art. 7 G v. 22.12.2025; DGUV V1 Nov 2013; DGUV V2 Muster Nov 2024; DGUV I 206-026 Juli 2026).
from country_guides_de_common import base, gii, gl, il, ol, ul, p, a, PRICE, solve, solve

AS = lambda n, label=None: gii(f'arbschg/__{n}.html', label or f'§ {n} ArbSchG')
BS = lambda n, label: gii(f'betrsichv_2015/__{n}.html', label)
GS = lambda n, label: gii(f'gefstoffv_2010/__{n}.html', label)
AST3 = gii('arbst_ttv_2004/__3.html', '§ 3 ArbStättV')
AST9 = gii('arbst_ttv_2004/__9.html', '§ 9 ArbStättV')
MU10 = gii('muschg_2018/__10.html', '§ 10 MuSchG')
MU14 = gii('muschg_2018/__14.html', '§ 14 MuSchG')
MU32 = gii('muschg_2018/__32.html', '§ 32 MuSchG')
JA28 = gii('jarbschg/__28a.html', '§ 28a JArbSchG')
JA29 = gii('jarbschg/__29.html', '§ 29 JArbSchG')
ASIG2 = gii('asig/__2.html', '§ 2 ASiG')
ASIG5 = gii('asig/__5.html', '§ 5 ASiG')
SG22 = gii('sgb_7/__22.html', '§ 22 SGB VII')
SG193 = gii('sgb_7/__193.html', '§ 193 SGB VII')
SG209 = gii('sgb_7/__209.html', '§ 209 SGB VII')
CHEM26 = gii('chemg/__26.html', '§ 26 ChemG')
V1 = a('https://publikationen.dguv.de/regelwerk/dguv-vorschriften/2909/dguv-vorschrift-1', 'DGUV Vorschrift 1 "Grundsätze der Prävention"')
V2 = a('https://publikationen.dguv.de/regelwerk/dguv-vorschriften/5054/betriebsaerztinnen-und-betriebsaerzte-sowie-fachkraefte-fuer-arbeitssicherheit', 'DGUV Vorschrift 2 (Muster-Unfallverhütungsvorschrift)')
I206 = a('https://publikationen.dguv.de/regelwerk/dguv-informationen/3476/psychische-belastung-der-schritt-der-risikobeurteilung.-fachinformation-fuer-die-praevention', 'DGUV Information 206-026 "Psychische Belastung, der Schritt der Risikobeurteilung"')
DGUVGB = a('https://www.dguv.de/de/praevention/themen-a-z/gefaehrdungsbeurteilung/index.jsp', 'DGUV, Themenseite Gefährdungsbeurteilung')

GST = 'gefaehrdungsbeurteilung-gefahrstoffe-sicherheitsdatenblatt'
GSV = 'gefahrstoffverzeichnis'
V3 = 'dguv-v3-pruefung-elektrische-anlagen'
ORT = 'ortsveraenderliche-elektrische-geraete-pruefen'

GUIDE = base('gefaehrdungsbeurteilung',
 title='Gefährdungsbeurteilung nach ArbSchG: Pflichten, Inhalt, Muster und Fristen | Quickler',
 desc='Gefährdungsbeurteilung nach §§ 3 bis 6 Arbeitsschutzgesetz: wer sie machen muss, wann und wie oft, was in die Dokumentation gehört, psychische Belastung, DGUV Vorschrift 1 und 2, Bußgelder, ein durchgerechnetes Beispiel, eine Checkliste und 25 Antworten.',
 h1='Die Gefährdungsbeurteilung nach Arbeitsschutzgesetz: wer sie machen muss, was hineingehört und wie Sie sie aktuell halten.',
 lede='Sobald Sie eine einzige Person beschäftigen, müssen Sie beurteilen, welche Gefährdungen mit ihrer Arbeit verbunden sind, Maßnahmen festlegen, prüfen, ob sie wirken, und das alles in Unterlagen festhalten. So steht es in den §§ 3 bis 6 des Arbeitsschutzgesetzes. Hier lesen Sie, was das Gesetz genau verlangt, wann und wie oft Sie die Beurteilung machen, wie Sie psychische Belastung einbeziehen, wer fachkundig sein muss, welche Rolle Betriebsarzt und Fachkraft für Arbeitssicherheit nach der DGUV Vorschrift 2 spielen, was die Aufsicht sehen will und was ein Verstoß kosten kann. Mit den Paragraphen, einem durchgerechneten Beispiel und einer Checkliste. Dies ist ein praktischer Leitfaden, keine Rechtsberatung.',
 take=[
  'Beurteilen Sie für jede Tätigkeit, welche Gefährdungen es gibt: Arbeitsstätte, Einwirkungen, Arbeitsmittel, Abläufe und Arbeitszeit, Qualifikation und Unterweisung, psychische Belastung (§ 5 Absatz 3 ArbSchG). Gleichartige Arbeitsplätze dürfen Sie zusammenfassen.',
  'Halten Sie in Unterlagen fest: das Ergebnis, die Maßnahmen und das Ergebnis der Wirksamkeitsprüfung (§ 6 Absatz 1). Papier oder digital, die Form ist frei.',
  'Beurteilen Sie für jede Tätigkeit auch, was sie für eine schwangere oder stillende Frau bedeuten würde (§ 10 MuSchG), nicht erst, wenn eine Schwangerschaft gemeldet wird.',
  'Klären Sie die Betreuung durch Betriebsarzt und Fachkraft für Arbeitssicherheit nach der DGUV Vorschrift 2 Ihrer Berufsgenossenschaft, als Regelbetreuung oder alternatives Modell.',
  'Unterweisen Sie alle vor Aufnahme der Tätigkeit und danach mindestens einmal im Jahr, und dokumentieren Sie es (DGUV Vorschrift 1 § 4).',
  'Überprüfen Sie die Beurteilung bei jeder Änderung und zu einem festen Termin, am besten einmal im Jahr. Mit Quickler machen Sie den Rundgang mit dem Telefon per WhatsApp oder Telegram und bekommen das Protokoll in Ihrem eigenen Format.'],
 panels=[
  ('Was das Gesetz verlangt', p(
    'Die Kernpflicht steht in ' + AS(5) + ' Absatz 1: "Der Arbeitgeber hat durch eine Beurteilung der für die Beschäftigten mit ihrer Arbeit verbundenen Gefährdung zu ermitteln, welche Maßnahmen des Arbeitsschutzes erforderlich sind."',
    'Absatz 2: "Der Arbeitgeber hat die Beurteilung je nach Art der Tätigkeiten vorzunehmen. Bei gleichartigen Arbeitsbedingungen ist die Beurteilung eines Arbeitsplatzes oder einer Tätigkeit ausreichend."',
    'Absatz 3 nennt, woraus sich eine Gefährdung insbesondere ergeben kann:'),
   ol(['die Gestaltung und die Einrichtung der Arbeitsstätte und des Arbeitsplatzes,',
     'physikalische, chemische und biologische Einwirkungen,',
     'die Gestaltung, die Auswahl und den Einsatz von Arbeitsmitteln, insbesondere von Arbeitsstoffen, Maschinen, Geräten und Anlagen sowie den Umgang damit,',
     'die Gestaltung von Arbeits- und Fertigungsverfahren, Arbeitsabläufen und Arbeitszeit und deren Zusammenwirken,',
     'unzureichende Qualifikation und Unterweisung der Beschäftigten,',
     'psychische Belastungen bei der Arbeit.']),
   p('<strong>Dokumentation.</strong> Nach ' + AS(6) + ' Absatz 1 muss der Arbeitgeber "über die je nach Art der Tätigkeiten und der Zahl der Beschäftigten erforderlichen Unterlagen verfügen, aus denen das Ergebnis der Gefährdungsbeurteilung, die von ihm festgelegten Maßnahmen des Arbeitsschutzes und das Ergebnis ihrer Überprüfung ersichtlich sind". Bei gleichartiger Gefährdungssituation genügen zusammengefasste Angaben. Absatz 2: Unfälle mit Tod oder mit mehr als drei Tagen völliger oder teilweiser Arbeitsunfähigkeit sind zu erfassen.',
    '<strong>Grundpflichten.</strong> ' + AS(3) + ': Maßnahmen treffen, "auf ihre Wirksamkeit zu überprüfen und erforderlichenfalls sich ändernden Gegebenheiten anzupassen", für Organisation und Mittel sorgen. Die Kosten dürfen Sie nicht den Beschäftigten auferlegen (Absatz 3).',
    '<strong>Grundsätze.</strong> ' + AS(4) + ': Gefährdungen für Leben sowie physische und psychische Gesundheit möglichst vermeiden, Gefahren an der Quelle bekämpfen, den Stand der Technik berücksichtigen, individuelle Schutzmaßnahmen nachrangig, besonders schutzbedürftige Gruppen berücksichtigen, geeignete Anweisungen erteilen. Für Arbeitsmittel steht die Rangfolge wörtlich in ' + BS(4, '§ 4 Absatz 2 BetrSichV') + ': technische vor organisatorischen, diese vor personenbezogenen Schutzmaßnahmen.',
    '<strong>Unfallversicherung.</strong> Die ' + V1 + ' übernimmt die Pflicht in § 3 für alle Versicherten und verweist auf § 5 Absatz 2 und 3 ArbSchG. Im öffentlichen Bereich gilt sie damit auch für Kinder in Kitas, Schülerinnen und Schüler und Studierende (' + DGUVGB + ').',
    'Quellen: ' + AS(3) + '; ' + AS(4) + '; ' + AS(5) + '; ' + AS(6) + '; ' + V1 + '.')),
  ('Wer die Gefährdungsbeurteilung machen muss', p(
    'Verpflichtet ist der Arbeitgeber, also jeder, der Beschäftigte hat (' + AS(2) + ' Absatz 3). Beschäftigte sind unter anderem Arbeitnehmerinnen und Arbeitnehmer, Auszubildende und arbeitnehmerähnliche Personen (§ 2 Absatz 2). Teilzeitkräfte, Aushilfen und Minijobber sind Arbeitnehmer und zählen mit. Die Pflicht gilt für die Gebäudereinigung mit drei Leuten genauso wie für den Elektrobetrieb mit zwölf oder den Pflegedienst mit acht.',
    '<strong>Ausnahme:</strong> Für Hausangestellte in privaten Haushalten gilt das Arbeitsschutzgesetz nicht (§ 1 Absatz 2).',
    '<strong>Wer noch verantwortlich ist.</strong> Neben dem Arbeitgeber auch gesetzliche Vertreter, Geschäftsführung und Personen, die einen Betrieb leiten, im Rahmen ihrer Aufgaben (' + AS(13) + ' Absatz 1). Sie können zuverlässige und fachkundige Personen schriftlich beauftragen, Aufgaben in eigener Verantwortung zu übernehmen (Absatz 2).',
    '<strong>Mutterschutz.</strong> Im Rahmen derselben Beurteilung müssen Sie für jede Tätigkeit beurteilen, welchen Gefährdungen eine schwangere oder stillende Frau oder ihr Kind ausgesetzt ist oder sein kann, und ermitteln, ob Schutzmaßnahmen nötig wären (' + MU10 + ' Absatz 1). Das hängt nicht davon ab, ob gerade eine Frau schwanger ist.',
    '<strong>Jugendliche.</strong> Vor Beginn der Beschäftigung Jugendlicher und bei wesentlicher Änderung der Arbeitsbedingungen beurteilen Sie die Gefährdungen Jugendlicher gesondert (' + JA28 + ').',
    '<strong>Ohne Beschäftigte.</strong> Das Arbeitsschutzgesetz knüpft an Beschäftigte an. Ob für Sie als Soloselbstständige andere Regeln gelten, etwa auf Baustellen oder nach der Satzung Ihrer Berufsgenossenschaft, klären Sie dort.',
    'Quellen: ' + AS(2) + '; ' + AS(13) + '; ' + MU10 + '; ' + JA28 + '; ' + DGUVGB + '.')),
  ('Wann und wie oft', ul([
    '<strong>Vor Aufnahme der Tätigkeit.</strong> Arbeitsmittel dürfen erst verwendet werden, nachdem die Gefährdungsbeurteilung gemacht ist (' + BS(4, '§ 4 Absatz 1 BetrSichV') + '). Tätigkeiten mit Gefahrstoffen dürfen erst danach aufgenommen werden (§ 7 Absatz 1 GefStoffV). Die Beurteilung der Arbeitsstätte ist vor Aufnahme der Tätigkeiten zu dokumentieren (' + AST3 + ' Absatz 3).',
    '<strong>Laufend.</strong> Maßnahmen sind auf Wirksamkeit zu prüfen und bei veränderten Gegebenheiten anzupassen (' + AS(3) + ' Absatz 1). Die DGUV Vorschrift 1: Die Beurteilung ist "insbesondere dann zu überprüfen, wenn sich die betrieblichen Gegebenheiten hinsichtlich Sicherheit und Gesundheitsschutz verändert haben" (§ 3 Absatz 2).',
    '<strong>Arbeitsmittel.</strong> "Regelmäßig zu überprüfen", unter Berücksichtigung des Stands der Technik. Unverzüglich aktualisieren bei sicherheitsrelevanten Veränderungen einschließlich der Änderung von Arbeitsmitteln, bei neuen Erkenntnissen aus dem Unfallgeschehen oder der arbeitsmedizinischen Vorsorge und wenn Maßnahmen nicht wirken. Ist nichts zu ändern, vermerken Sie das mit Datum (' + BS(3, '§ 3 Absatz 7 BetrSichV') + ').',
    '<strong>Gefahrstoffe.</strong> "Regelmäßig zu überprüfen und bei Bedarf zu aktualisieren", "umgehend" bei maßgeblichen Veränderungen (' + GS(6, '§ 6 Absatz 10 GefStoffV') + ').',
    '<strong>Betreuung.</strong> In der Regelbetreuung für Betriebe bis 20 Beschäftigte wird die Unterstützung durch Betriebsarzt und Fachkraft für Arbeitssicherheit bei maßgeblicher Änderung wiederholt, spätestens nach einer Zahl von Jahren, die Ihre Berufsgenossenschaft oder Unfallkasse festlegt. Die Muster-Vorschrift nennt als Orientierung höchstens ein, drei oder fünf Jahre, je nach Gefährdungsgruppe der Branche (' + V2 + ', Anlage 1).']),
   p('Ein festes Intervall für die Beurteilung selbst nennt das Arbeitsschutzgesetz nicht. Unsere Empfehlung, keine Rechtsvorgabe: einmal im Jahr ein fester Termin, an dem Sie alles durchgehen und mit Datum "geprüft, keine Änderung" oder "geändert" vermerken. Dazu sofort aktualisieren bei jedem Anlass: neues Objekt, neues Gerät, neuer Stoff, Unfall oder Beinahe-Unfall, neue Arbeitszeiten, Mitteilung einer Schwangerschaft.',
    'Quellen: ' + AS(3) + '; ' + BS(3, '§ 3 BetrSichV') + '; ' + GS(6, '§ 6 GefStoffV') + '; ' + AST3 + '; ' + V1 + '; ' + V2 + '.')),
  ('Inhalt Schritt für Schritt', p('Das Gesetz schreibt keine Schritte vor. Bewährt ist der Ablauf in sieben Schritten, den auch die DGUV Information 203-071 (Kapitel 4) zeigt, mit der Dokumentation über alle Schritte hinweg:'),
   ol(['<strong>Vorbereiten.</strong> Tätigkeiten und Bereiche festlegen, nach Arbeitsplatz, Tätigkeit, Objekt oder Baustelle. Gleichartiges zusammenfassen. Die Beschäftigten einbeziehen: Sie kennen ihre Arbeit am besten.',
     '<strong>Ermitteln.</strong> Die sechs Gruppen aus § 5 Absatz 3 durchgehen. Dazu die Quellen, die Sie ohnehin haben: Unfälle und Beinahe-Unfälle, Hinweise der Beschäftigten, Betriebsanleitungen, Sicherheitsdatenblätter, Prüfberichte, Branchenhilfen Ihrer Berufsgenossenschaft.',
     '<strong>Bewerten.</strong> Wie wahrscheinlich ist ein Schaden, wie schwer wäre er? Ein Verfahren ist nicht vorgeschrieben. Verbreitet ist die Risikomatrix: Risiko gleich Wahrscheinlichkeit mal Folgen. Eine nachvollziehbare Einstufung in gering, mittel und hoch reicht als Rangfolge.',
     '<strong>Maßnahmen festlegen.</strong> Erst die Gefahr beseitigen oder an der Quelle verringern, dann technische, dann organisatorische, zuletzt personenbezogene Maßnahmen wie Schutzausrüstung. Zu jeder Maßnahme: wer, bis wann, womit.',
     '<strong>Durchführen.</strong> Maßnahmen umsetzen und unterweisen. Nach ' + AS(12) + ' während der Arbeitszeit, ausreichend und angemessen, bei Einstellung, bei Veränderungen im Aufgabenbereich und bei neuen Arbeitsmitteln oder neuer Technologie vor Aufnahme der Tätigkeit. Die DGUV Vorschrift 1 verlangt, dass die Unterweisung "mindestens aber einmal jährlich erfolgen" und dokumentiert werden muss (§ 4 Absatz 1).',
     '<strong>Wirksamkeit prüfen.</strong> Hat die Maßnahme gewirkt, ist sie im Alltag wirklich da? Liegen die Handschuhe bereit, ist die Leiter geprüft, wird die Regel für Alleinarbeit gelebt? Das Ergebnis aufschreiben.',
     '<strong>Fortschreiben.</strong> Bei jedem Anlass und zum festen Termin.']),
   p('Quellen: ' + AS(5) + '; ' + AS(6) + '; ' + AS(12) + '; ' + V1 + '.')),
  ('Psychische Belastung', p(
    'Psychische Belastungen bei der Arbeit stehen ausdrücklich in ' + AS(5) + ' Absatz 3 Nummer 6, laut DGUV seit der Novellierung von 2013. Gemeint ist nach DIN EN ISO 10075-1, wie die DGUV sie zitiert, "die Gesamtheit von erfassbaren, äußeren Einflüssen, die auf Wahrnehmung, Denken, Fühlen und Verhalten einwirken". Es geht um Arbeitsbedingungen, nicht um Diagnosen und nicht um einzelne Menschen.',
    '<strong>Sechs Gestaltungsbereiche</strong> nach der Gemeinsamen Deutschen Arbeitsschutzstrategie (GDA): Arbeitsinhalt und Arbeitsaufgabe, Arbeitsorganisation, Arbeitszeit, soziale Beziehungen, Arbeitsmittel, Arbeitsumgebung.',
    '<strong>Fünf Schlüsselfaktoren</strong>, die nach GDA "in der Gefährdungsbeurteilung immer berücksichtigt werden müssen": Arbeitsintensität, Arbeitszeit, Handlungsspielraum, soziale Beziehungen (insbesondere zu Vorgesetzten) und Arbeitsumgebungsbedingungen (insbesondere Lärm).',
    '<strong>Wie ermitteln?</strong> Es gibt drei Wege: Beobachtung oder Beobachtungsinterview, standardisierte Mitarbeiterbefragung und moderierter Analyseworkshop. Die DGUV schreibt: "Grundsätzlich haben die Unternehmen hier freie Hand, es gibt keine vorgeschriebene Reihenfolge".'),
   ul(['<strong>Analyseworkshop:</strong> Beschäftigte beurteilen gemeinsam, moderiert. In kleinen Teams gut machbar, braucht eine offene Gesprächskultur.',
     '<strong>Beobachtungsinterview:</strong> geschulte Personen beobachten und fragen nach. Braucht geschulte Beobachter.',
     '<strong>Befragung:</strong> standardisierter Fragebogen. Zur Sicherung der Anonymität ist eine Mindestgröße pro Auswertungseinheit nötig, in sehr kleinen Teams kaum zu erreichen.']),
   p('In einem Betrieb mit fünf Leuten liegt deshalb ein moderierter Workshop nahe, etwa eine Stunde mit Leitfragen zu den fünf Schlüsselfaktoren. Das ist unsere Folgerung, keine Vorgabe. Für branchenspezifische Instrumente empfiehlt die DGUV, beim eigenen Unfallversicherungsträger nachzufragen.',
    'Die GDA beschreibt sieben Schritte: Vorbereitung, Tätigkeiten und Bereiche festlegen, ermitteln, beurteilen, Maßnahmen entwickeln und umsetzen, Wirksamkeit kontrollieren, aktualisieren und fortschreiben, dokumentieren. Einzelne Konflikte oder Krankheitsfälle gehören nicht in die Gefährdungsbeurteilung, sondern in andere Verfahren, zum Beispiel das betriebliche Eingliederungsmanagement.',
    'Quellen: ' + AS(5) + '; ' + I206 + '.')),
  ('Dokumentation und Aufbewahrung', p(
    '<strong>Was hineingehört.</strong> Drei Dinge nach ' + AS(6) + ' Absatz 1: das Ergebnis der Beurteilung, die festgelegten Maßnahmen und das Ergebnis ihrer Überprüfung. Für Teilbereiche nennen die Verordnungen Mindestangaben:'),
   ul(['<strong>Arbeitsstätte:</strong> vor Aufnahme der Tätigkeiten, welche Gefährdungen auftreten können und welche Maßnahmen nötig sind (' + AST3 + ' Absatz 3).',
     '<strong>Arbeitsmittel:</strong> vor der ersten Verwendung, mindestens Gefährdungen, Schutzmaßnahmen, Art, Umfang und Fristen der Prüfungen und das Ergebnis der Wirksamkeitsprüfung (' + BS(3, '§ 3 Absatz 8 BetrSichV') + ').',
     '<strong>Gefahrstoffe:</strong> "unabhängig von der Zahl der Beschäftigten erstmals vor Aufnahme der Tätigkeit" (' + GS(6, '§ 6 Absatz 8 GefStoffV') + '). Mehr im ' + gl(GST, 'Leitfaden zur Gefährdungsbeurteilung für Gefahrstoffe') + '.',
     '<strong>Mutterschutz:</strong> das Ergebnis der Beurteilung nach § 10 und der Bedarf an Schutzmaßnahmen (' + MU14 + ' Absatz 1).']),
   p('<strong>Form.</strong> Keine vorgeschrieben: Papier, Tabelle, Software, Fotos. Für Arbeitsmittel steht ausdrücklich: "Die Dokumentation kann auch in elektronischer Form vorgenommen werden" (§ 3 Absatz 8 BetrSichV).',
    '<strong>Wie lange aufbewahren?</strong> Für die Gefährdungsbeurteilung nach Arbeitsschutzgesetz nennt das Gesetz keine Frist in Jahren. Sie müssen über die aktuellen Unterlagen "verfügen". Alte Fassungen aufzuheben ist sinnvoll, damit Sie später zeigen können, was wann beurteilt war. Feste Fristen haben andere Unterlagen:'),
   ul(['Erste-Hilfe-Leistungen: dokumentieren und fünf Jahre verfügbar halten (DGUV Vorschrift 1 § 24 Absatz 6).',
     'Prüfaufzeichnungen für Arbeitsmittel: mindestens bis zur nächsten Prüfung (§ 14 Absatz 7 BetrSichV).',
     'Expositionsverzeichnis bei krebserzeugenden oder keimzellmutagenen Gefahrstoffen der Kategorie 1A oder 1B: 40 Jahre nach Ende der Exposition, bei reproduktionstoxischen fünf Jahre (§ 10a Absatz 2 GefStoffV).']),
   p('<strong>Unfälle.</strong> Unfälle mit Tod oder mehr als drei Tagen Arbeitsunfähigkeit erfassen Sie nach ' + AS(6) + ' Absatz 2. Zusätzlich zeigen Sie sie der Berufsgenossenschaft oder Unfallkasse an, binnen drei Tagen, nachdem Sie davon erfahren haben (' + SG193 + ' Absatz 1 und 4). Eine Durchschrift geht an die Arbeitsschutzbehörde, und Fachkraft für Arbeitssicherheit und Betriebsarzt werden informiert.',
    'Quellen: ' + AS(6) + '; ' + AST3 + '; ' + BS(3, '§ 3 BetrSichV') + '; ' + GS(6, '§ 6 GefStoffV') + '; ' + MU14 + '; ' + SG193 + '; ' + V1 + '.')),
  ('Ein durchgerechnetes Beispiel: Gebäudereinigung mit sechs Beschäftigten', p(
    'Der Betrieb ist erfunden, die Zahlen sind Übungszahlen. Methode: die Risikomatrix, die die DGUV Information 206-026 als Beispiel zeigt. Risiko R = Wahrscheinlichkeit W mal Folgen F. W reicht von 0 "nie" über 1 "ausnahmsweise", 2 "gelegentlich", 3 "wahrscheinlich" bis 4 "immer". F hat die Stufen 0 "ohne Folgen", 1 "gering", 2 "mäßig", 4 "hoch" und 8 "Extremfall (Tod)". Wie Sie die Werte in Dringlichkeit übersetzen, legen Sie selbst fest und schreiben es dazu.',
    '<strong>"Glanz Gebäudereinigung"</strong> (fiktiv): zwei Vollzeit- und vier Teilzeitkräfte, drei Objekte (Büro, Arztpraxis, Mehrfamilienhaus), Fenster bis zum ersten Obergeschoss, ein Kleintransporter.'),
   ol(['Nassreinigung Flur, Ausrutschen: W 3 x F 2 = <strong>6</strong>. Warnschild, rutschhemmende Schuhe, in Abschnitten wischen.',
     'Fensterreinigung, Sturz von der Leiter: W 1 x F 4 = <strong>4</strong>. Teleskopstange statt Leiter, geprüfte Leiter, Unterweisung.',
     'Sanitärreinigung, Hautkontakt mit Reiniger: W 3 x F 2 = <strong>6</strong>. Milderes Mittel prüfen (Substitution), Handschuhe, Hautschutzplan.',
     'Sanitärreinigung, Mischen von Reinigern: W 1 x F 4 = <strong>4</strong>. Nie mischen, Originalgebinde, Betriebsanweisung.',
     'Treppenreinigung, Heben und Tragen des Saugers: W 3 x F 1 = <strong>3</strong>. Leichteres Gerät, ein Gerät pro Etage.',
     'Abendreinigung, Alleinarbeit: W 3 x F 2 = <strong>6</strong>. Vereinbarte Rückmeldung per Telefon, Notrufmöglichkeit.',
     'Alle Tätigkeiten, Zeitdruck durch knappe Zeitvorgaben: W 3 x F 2 = <strong>6</strong>. Zeitansätze mit den Kräften abgleichen, Puffer einplanen.',
     'Fahrten zwischen den Objekten, Verkehrsunfall: W 2 x F 4 = <strong>8</strong>. Realistische Fahrzeiten, Ladungssicherung, Pausen.']),
   p('<strong>Rangfolge:</strong> Nr. 8 (8), dann Nr. 1, 3, 6 und 7 (je 6), dann Nr. 2 und 4 (je 4), zuletzt Nr. 5 (3). Die Fahrten stehen oben, obwohl sie im Alltag niemand als Arbeitsschutzthema sieht. Genau dafür ist eine Rangfolge da.',
    '<strong>Die Unterlagen</strong> können so kurz sein: ein Deckblatt mit Betrieb, Datum und Beteiligten (Inhaberin, zwei Kräfte, die Fachkraft für Arbeitssicherheit nach dem Betreuungsmodell der Berufsgenossenschaft), die Liste oben mit den Spalten "wer, bis wann, erledigt am, Wirksamkeit geprüft am", der Vermerk zum Mutterschutz je Tätigkeit, eine Unterschrift. Dazu gehören die Beurteilung der Reinigungsmittel und das ' + gl(GSV) + '.',
    '<strong>Nach einem halben Jahr</strong> könnte eine Zeile lauten: "Nr. 3: Handschuhe waren aufgebraucht, jetzt feste Bestellposition, geprüft am 12.6., Haut der Kräfte unauffällig, Maßnahme wirksam." Genau das meint § 6 Absatz 1 mit dem "Ergebnis ihrer Überprüfung".',
    'Die DGUV weist darauf hin, dass sich die Matrix nicht eins zu eins auf psychische Faktoren übertragen lässt. Für Nr. 7 ist sie hier nur eine grobe Einordnung.',
    'Quellen: ' + I206 + '; ' + AS(6) + '.')),
  ('Wer fachkundig sein muss, und ob Sie es selbst dürfen', p(
    'Für die Beurteilung nach § 5 nennt das Arbeitsschutzgesetz keine bestimmte Qualifikation. Für wichtige Teile verlangen die Verordnungen aber Fachkunde:'),
   ul(['<strong>Arbeitsstätte:</strong> Der Arbeitgeber hat sicherzustellen, dass die Gefährdungsbeurteilung fachkundig durchgeführt wird. Fehlen ihm die Kenntnisse, muss er sich fachkundig beraten lassen (' + AST3 + ' Absatz 2).',
     '<strong>Arbeitsmittel:</strong> Die Gefährdungsbeurteilung "darf nur von fachkundigen Personen durchgeführt werden" (' + BS(3, '§ 3 Absatz 3 BetrSichV') + '). Fachkundig ist, wer die nötigen Fachkenntnisse durch Berufsausbildung, Berufserfahrung oder zeitnahe berufliche Tätigkeit hat und sie durch Schulungen aktuell hält (§ 2 Absatz 5 BetrSichV).',
     '<strong>Gefahrstoffe:</strong> ebenso. "Fachkundig können insbesondere die Fachkraft für Arbeitssicherheit und die Betriebsärztin oder der Betriebsarzt sein" (' + GS(6, '§ 6 Absatz 11 GefStoffV') + ').']),
   p('<strong>Betriebsarzt und Fachkraft für Arbeitssicherheit.</strong> Jeder Arbeitgeber muss sie schriftlich bestellen, soweit das nach Betriebsart, Zahl der Beschäftigten und Organisation erforderlich ist (' + ASIG2 + ', ' + ASIG5 + '). Wie, regelt die DGUV Vorschrift 2 Ihrer Berufsgenossenschaft oder Unfallkasse. Nach der Muster-Fassung:'),
   ul(['<strong>Regelbetreuung bis 20 Beschäftigte (Anlage 1):</strong> "Bei der Erstellung bzw. der Aktualisierung der Gefährdungsbeurteilung muss der Sachverstand von Betriebsärztinnen oder Betriebsärzten sowie Fachkräften für Arbeitssicherheit einbezogen werden." Dazu kommt anlassbezogene Betreuung, zum Beispiel bei neuen Arbeitsmitteln oder Arbeitsstoffen mit erhöhtem Gefährdungspotenzial, neuen Arbeitsverfahren, der Tätigkeit von Schwangeren, Stillenden, Jugendlichen oder schwerbehinderten Menschen, der Untersuchung von Unfällen und grundlegend geänderten Arbeitszeit- und Schichtsystemen.',
     '<strong>Alternative Betreuung (Anlage 3 bis höchstens 50, Anlage 4 bis 20 Beschäftigte):</strong> möglich, wenn Sie als Unternehmerin oder Unternehmer aktiv im Betrieb mitarbeiten und Ihr Träger das Modell anbietet. Sie nehmen an Informations-, Motivations- und Fortbildungsmaßnahmen teil und legen anhand Ihrer Gefährdungsbeurteilung fest, wann Sie sich anlassbezogen betreuen lassen.',
     '<strong>Über 20 Beschäftigte:</strong> Anlage 2, mit Grundbetreuung und betriebsspezifischer Betreuung.',
     '<strong>Zählen:</strong> Teilzeitkräfte mit bis zu 20 Wochenstunden zählen 0,5, mit bis zu 30 Stunden 0,75, darüber 1,0 (§ 2 Absatz 5).']),
   p('<strong>Kurz:</strong> Sie dürfen die Gefährdungsbeurteilung selbst schreiben und sollten die Beschäftigten einbeziehen. Für Arbeitsstätte, Arbeitsmittel und Gefahrstoffe brauchen Sie Fachkunde oder fachkundige Beratung, und je nach Betreuungsmodell muss der Sachverstand von Betriebsarzt und Fachkraft für Arbeitssicherheit einfließen. Die Aufsichtspersonen der Berufsgenossenschaften und Unfallkassen beraten auf Anfrage.',
    'Quellen: ' + AST3 + '; ' + BS(3, '§ 3 BetrSichV') + '; ' + GS(6, '§ 6 GefStoffV') + '; ' + ASIG2 + '; ' + ASIG5 + '; ' + V2 + '; ' + DGUVGB + '.')),
  ('Was für kleine Betriebe gilt', ul([
    '<strong>Keine Ausnahme von der Pflicht.</strong> Das Gesetz nennt keine Mindestzahl an Beschäftigten. Bei Gefahrstoffen steht ausdrücklich "unabhängig von der Zahl der Beschäftigten".',
    '<strong>Weniger Umfang.</strong> Die Unterlagen richten sich nach Art der Tätigkeiten und Zahl der Beschäftigten (§ 6 Absatz 1). Bei drei gleichartigen Arbeitsplätzen kann eine Tabelle oder eine Seite genügen.',
    '<strong>Zusammenfassen.</strong> Gleichartige Arbeitsbedingungen beurteilen Sie einmal (§ 5 Absatz 2) und dokumentieren zusammengefasst (§ 6 Absatz 1 Satz 2).',
    '<strong>Branchenhilfen nutzen.</strong> Laut DGUV stellen Berufsgenossenschaften und Unfallkassen "eine Vielzahl ganz konkreter und branchen- und bereichsspezifischer Handlungshilfen" bereit, weil weder Gesetz noch DGUV Vorschrift 1 das Verfahren im Detail regeln.',
    '<strong>Betreuung.</strong> Regelbetreuung oder alternatives Unternehmermodell nach der DGUV Vorschrift 2 Ihres Trägers.',
    '<strong>Sicherheitsbeauftragte</strong> brauchen Sie erst ab regelmäßig mehr als 20 Beschäftigten bei besonderer Gefährdung, sonst ab 50 (' + SG22 + ' Absatz 1).']),
   p('Quellen: ' + AS(5) + '; ' + AS(6) + '; ' + GS(6, '§ 6 GefStoffV') + '; ' + SG22 + '; ' + DGUVGB + '.')),
  ('Was die Aufsicht prüft', p(
    '<strong>Wer prüft.</strong> Die Arbeitsschutzbehörde Ihres Bundeslandes (je nach Land Gewerbeaufsicht, Amt für Arbeitsschutz oder ähnlich genannt) und Ihre Berufsgenossenschaft oder Unfallkasse. Die Überwachung ist "staatliche Aufgabe" (' + AS(21) + ' Absatz 1). Ab dem Kalenderjahr 2026 müssen die Länder jedes Jahr mindestens 5 Prozent der Betriebe besichtigen (§ 21 Absatz 1a). Nach einer Besichtigung meldet die Behörde unter anderem ihre Bewertung der Gefährdungsbeurteilung an den Unfallversicherungsträger: Ermittlung und Maßnahmen, Umsetzung und Wirksamkeit, Dokumentation (§ 21 Absatz 3a Nummer 11).',
    '<strong>Befugnisse</strong> nach ' + AS(22) + ':'),
   ul(['Auskünfte und "die Überlassung von entsprechenden Unterlagen" verlangen (Absatz 1).',
     'Zu den Betriebs- und Arbeitszeiten Betriebsstätten, Geschäfts- und Betriebsräume betreten, besichtigen und prüfen, in geschäftliche Unterlagen einsehen, Arbeitsmittel und Schutzausrüstung prüfen, Abläufe untersuchen, messen und Unfallursachen klären (Absatz 2). Eine Anmeldung ist dort nicht vorgesehen.',
     'Ihre Begleitung verlangen; Sie müssen die Prüfer unterstützen. Außerhalb der Betriebszeiten und in Wohnungen nur mit Einverständnis oder zur Verhütung dringender Gefahren.',
     'Im Einzelfall anordnen, welche Maßnahmen Sie treffen müssen, mit angemessener Frist. Wird die Anordnung nicht umgesetzt, kann die betroffene Arbeit oder das Arbeitsmittel untersagt werden (Absatz 3).',
     'Auskunft verweigern dürfen Sie auf Fragen und Unterlagen, die Sie selbst oder nahe Angehörige der Gefahr der Verfolgung wegen einer Straftat oder Ordnungswidrigkeit aussetzen würden. Darauf muss die Behörde hinweisen (Absatz 1).']),
   p('Der Berufsgenossenschaft müssen Sie auf Wunsch alle Informationen über Ihre Maßnahmen des Arbeitsschutzes geben (DGUV Vorschrift 1 § 3 Absatz 4).',
    '<strong>Was sie sehen wollen</strong>, abgeleitet aus dem Gesetz: Unterlagen mit Ergebnis, Maßnahmen und Wirksamkeitsprüfung; Nachweise der Unterweisungen; die Unfallerfassung; die Bestellung von Betriebsarzt und Fachkraft für Arbeitssicherheit oder den Nachweis des alternativen Modells.',
    'Quellen: ' + AS(21) + '; ' + AS(22) + '; ' + V1 + '.')),
  ('Bußgelder und Strafen', p(
    'Das Arbeitsschutzgesetz selbst ahndet das Fehlen der Beurteilung nach § 5 nicht direkt. Bußgelder ergeben sich aus einer Anordnung der Behörde und aus den Verordnungen. Die Höchstbeträge, so wie die Texte sie nennen:'),
   ul(['<strong>Bis 30.000 Euro:</strong> Sie handeln als Arbeitgeber oder verantwortliche Person einer vollziehbaren Anordnung nach § 22 Absatz 3 zuwider (' + AS(25) + ' Absatz 1 Nummer 2 a, Absatz 2).',
     '<strong>Bis 5.000 Euro:</strong> Gefährdung bei Arbeitsmitteln nicht, nicht richtig oder nicht rechtzeitig beurteilt, nicht aktualisiert oder das Ergebnis nicht dokumentiert (' + BS(22, '§ 22 Absatz 1 Nummer 1, 5 und 6 BetrSichV') + ' mit § 25 Absatz 1 Nummer 1 ArbSchG).',
     '<strong>Bis 5.000 Euro:</strong> Gefährdungsbeurteilung der Arbeitsstätte nicht richtig, nicht vollständig oder nicht rechtzeitig dokumentiert (' + AST9 + ' Absatz 1 Nummer 1 mit § 25 Absatz 1 Nummer 1 ArbSchG).',
     '<strong>Bis 5.000 Euro:</strong> Beurteilung nach dem Mutterschutzgesetz nicht, nicht richtig oder nicht rechtzeitig vorgenommen (' + MU32 + ' Absatz 1 Nummer 6, Absatz 2).',
     '<strong>Bis 50.000 Euro:</strong> Gefährdungsbeurteilung für Gefahrstoffe nicht oder nicht richtig dokumentiert (' + GS(22, '§ 22 Absatz 1 Nummer 1a GefStoffV') + ' mit ' + CHEM26 + ' Absatz 3). Mehr im ' + gl(GST, 'Leitfaden zu Gefahrstoffen') + '.',
     '<strong>Bis 10.000 Euro:</strong> Erste-Hilfe-Leistungen nicht dokumentiert oder nicht fünf Jahre verfügbar gehalten (DGUV Vorschrift 1 § 32 mit § 24 Absatz 6 und ' + SG209 + ' Absatz 3).',
     '<strong>Bis 2.500 Euro:</strong> Unfallanzeige an die Berufsgenossenschaft nicht oder nicht rechtzeitig erstattet (§ 209 Absatz 1 Nummer 9 SGB VII).']),
   p('<strong>Straftat.</strong> Wer eine Zuwiderhandlung gegen eine vollziehbare Anordnung beharrlich wiederholt oder durch eine vorsätzliche Zuwiderhandlung Leben oder Gesundheit eines Beschäftigten gefährdet, wird mit Freiheitsstrafe bis zu einem Jahr oder Geldstrafe bestraft (' + AS(26) + ').',
    'Bußgeldkataloge der Länder und die übliche Höhe in der Praxis nennen wir nicht. Entscheidend sind die Umstände des Einzelfalls.',
    'Quellen: ' + AS(25) + '; ' + AS(26) + '; ' + BS(22, '§ 22 BetrSichV') + '; ' + AST9 + '; ' + MU32 + '; ' + CHEM26 + '; ' + SG209 + '.')),
  ('Häufige Fehler', ol([
    '<strong>Keine Unterlagen</strong>, nur gute Gewohnheiten. In der Kontrolle können Sie dann nichts vorzeigen.',
    '<strong>Eine Mustervorlage, die nicht passt.</strong> Beurteilt wird "je nach Art der Tätigkeiten", also Ihre Tätigkeiten.',
    '<strong>Psychische Belastung fehlt</strong>, obwohl § 5 Absatz 3 Nummer 6 sie nennt.',
    '<strong>Mutterschutz erst bei einer Schwangerschaft.</strong> § 10 MuSchG verlangt die Beurteilung für jede Tätigkeit vorab.',
    '<strong>Maßnahmen ohne Verantwortliche und ohne Termin.</strong> Dann prüft auch niemand die Wirksamkeit.',
    '<strong>Die Wirksamkeitsprüfung fehlt.</strong> § 6 Absatz 1 verlangt ihr Ergebnis.',
    '<strong>Nicht aktualisiert</strong> nach neuem Gerät, neuem Stoff, neuem Objekt oder einem Unfall.',
    '<strong>Unterweisung nicht jährlich oder nicht dokumentiert</strong> (DGUV Vorschrift 1 § 4).',
    '<strong>Gefahrstoffe und Arbeitsmittel ohne Bezug zur allgemeinen Beurteilung.</strong> Die Gefahrstoff-Beurteilung ist ausdrücklich "Bestandteil der Beurteilung der Arbeitsbedingungen nach § 5 des Arbeitsschutzgesetzes" (§ 6 Absatz 1 GefStoffV).',
    '<strong>Leiharbeitskräfte und Aushilfen vergessen.</strong> Bei Arbeitnehmerüberlassung unterweist der Entleiher (§ 12 Absatz 2 ArbSchG).',
    '<strong>Verlass auf das CE-Zeichen.</strong> Es "entbindet nicht von der Pflicht zur Durchführung einer Gefährdungsbeurteilung" (§ 3 Absatz 1 BetrSichV).',
    '<strong>Weder Betriebsarzt noch Fachkraft bestellt</strong> und kein alternatives Modell gewählt.',
    '<strong>Unfall nur ins Verbandbuch</strong> geschrieben, aber nicht der Berufsgenossenschaft angezeigt (§ 193 SGB VII).']),
   p('Quellen: ' + AS(5) + '; ' + AS(6) + '; ' + AS(12) + '; ' + MU10 + '; ' + GS(6, '§ 6 GefStoffV') + '; ' + BS(3, '§ 3 BetrSichV') + '; ' + SG193 + '.')),
  ('Vorlage und Formfreiheit', p(
    'Eine Form schreibt das Gesetz nicht vor, weder Papier noch Software noch einen bestimmten Aufbau. Entscheidend ist, dass Ergebnis, Maßnahmen und Wirksamkeitsprüfung aus den Unterlagen "ersichtlich" sind (' + AS(6) + ' Absatz 1). Eine Tabelle, ein Ordner, eine Software oder ein Protokoll mit Fotos sind gleichermaßen zulässig.',
    'Gute Ausgangspunkte sind die Branchenhilfen Ihrer Berufsgenossenschaft oder Unfallkasse. Eine Vorlage aus dem Internet hilft beim Start, muss aber an Ihre Tätigkeiten angepasst werden. Sie dürfen vorhandene Beurteilungen übernehmen, wenn sie zu Ihren Arbeitsmitteln, Arbeitsbedingungen und Verfahren passen (§ 3 Absatz 5 BetrSichV, § 6 Absatz 7 GefStoffV).',
    'Die Fragen im nächsten Abschnitt sind die Felder, die eine gute Vorlage abdecken sollte.',
    'Quellen: ' + AS(6) + '; ' + BS(3, '§ 3 BetrSichV') + '; ' + GS(6, '§ 6 GefStoffV') + '; ' + DGUVGB + '.')),
  ('Die Checkliste für den Rundgang', p('Diese Fragen können Sie beim Rundgang beantworten. Bei den meisten ist Ja die gute Antwort; wo eine Frage nicht passt, notieren Sie das.'),
   p('<strong>Betrieb und Beteiligte</strong>'),
   ol(['Welcher Betrieb, welcher Standort oder welches Objekt wird gerade beurteilt?', 'Wie viele Beschäftigte arbeiten hier, und welche Tätigkeiten kommen vor?', 'Wer hat mitgewirkt: Beschäftigte, Fachkraft für Arbeitssicherheit, Betriebsarzt?', 'Ist die Betreuung durch Betriebsarzt und Fachkraft geregelt, als Regelbetreuung oder alternatives Modell?'], 1),
   p('<strong>Gefährdungen ermitteln</strong>'),
   ol(['Sind Arbeitsstätte und Arbeitsplatz beurteilt: Wege, Böden, Beleuchtung, Klima, Bildschirmarbeit?', 'Sind physikalische, chemische und biologische Einwirkungen beurteilt, etwa Lärm, Reinigungsmittel, Keime?', 'Sind alle Arbeitsmittel erfasst und beurteilt, einschließlich Leitern und elektrischer Geräte?', 'Sind Abläufe und Arbeitszeit beurteilt, einschließlich Alleinarbeit und Fahrten?', 'Haben alle die nötige Qualifikation und Unterweisung für ihre Aufgaben?', 'Ist die psychische Belastung beurteilt, mindestens zu Arbeitsintensität, Arbeitszeit, Handlungsspielraum, sozialen Beziehungen und Arbeitsumgebung?', 'Ist für jede Tätigkeit vermerkt, was sie für eine schwangere oder stillende Frau bedeuten würde?', 'Sind Jugendliche, Beschäftigte mit Behinderung und Leiharbeitskräfte berücksichtigt?', 'Foto einer Stelle, an der Sie eine Gefährdung sehen'], 5),
   p('<strong>Bewerten und Maßnahmen</strong>'),
   ol(['Ist jede Gefährdung nachvollziehbar eingestuft, mit angegebenem Verfahren?', 'Wurde zuerst geprüft, ob sich die Gefahr beseitigen oder an der Quelle verringern lässt?', 'Hat jede Maßnahme eine verantwortliche Person und einen Termin?', 'Sind die Maßnahmen umgesetzt, die bis heute fällig waren?', 'Ist die Wirksamkeit der umgesetzten Maßnahmen geprüft und das Ergebnis notiert?'], 14),
   p('<strong>Unterweisung, Notfall und Unfälle</strong>'),
   ol(['Sind alle vor Aufnahme der Tätigkeit unterwiesen worden?', 'Liegt die letzte Unterweisung weniger als ein Jahr zurück, und ist sie mit Unterschrift dokumentiert?', 'Sind Ersthelfer und Personen für Brandbekämpfung und Evakuierung benannt?', 'Werden Erste-Hilfe-Leistungen dokumentiert und fünf Jahre aufbewahrt?', 'Sind Unfälle seit dem letzten Rundgang erfasst und meldepflichtige Unfälle der Berufsgenossenschaft angezeigt?'], 19),
   p('<strong>Verknüpfungen und Abschluss</strong>'),
   ol(['Gibt es eine Gefährdungsbeurteilung für die Gefahrstoffe und ein Gefahrstoffverzeichnis?', 'Gibt es einen Prüfplan mit Fristen für Arbeitsmittel und elektrische Betriebsmittel?', 'Wann ist der nächste feste Überprüfungstermin?', 'Was muss nach diesem Rundgang noch erledigt werden, und wer macht es?'], 24),
   p('Quellen: ' + AS(5) + '; ' + AS(6) + '; ' + AS(10) + '; ' + AS(12) + '; ' + MU10 + '; ' + V1 + '; ' + V2 + '; ' + I206 + '.')),
  ('Verwandte Regeln', ul([
    '<strong>Gefahrstoffe:</strong> Gefährdungsbeurteilung nach § 6 GefStoffV, mit Sicherheitsdatenblatt, Substitutionsprüfung und Unterweisung mindestens jährlich (§ 14 Absatz 2). Siehe ' + gl(GST) + ' und ' + gl(GSV) + '.',
    '<strong>Elektrische Anlagen und Geräte:</strong> Prüffristen legen Sie in der Gefährdungsbeurteilung fest (§ 3 Absatz 6 BetrSichV). Siehe ' + gl(V3) + ' und ' + gl(ORT) + '.',
    '<strong>Arbeitsstätte:</strong> ' + AST3 + ', physische und psychische Belastungen, bei Bildschirmarbeit Augen und Sehvermögen, fachkundig, vor Aufnahme der Tätigkeiten dokumentiert.',
    '<strong>Mutterschutz:</strong> ' + MU10 + ' und ' + MU14 + ', Beurteilung je Tätigkeit und Dokumentation.',
    '<strong>Jugendliche:</strong> ' + JA28 + ' (Beurteilung vor Beginn) und ' + JA29 + ' (Unterweisung, mindestens halbjährlich wiederholt).',
    '<strong>Erste Hilfe und Notfall:</strong> ' + AS(10) + ', Beschäftigte benennen, Betriebs- oder Personalrat vorher hören. Der Arbeitgeber kann die Aufgaben selbst übernehmen, wenn er Ausbildung und Ausrüstung hat.',
    '<strong>Unterweisung:</strong> ' + AS(12) + ' und DGUV Vorschrift 1 § 4.',
    '<strong>Betreuung:</strong> Arbeitssicherheitsgesetz und ' + V2 + '.',
    '<strong>Unfallanzeige:</strong> ' + SG193 + '.']),
   p('Quellen: ' + GS(6, '§ 6 GefStoffV') + '; ' + BS(3, '§ 3 BetrSichV') + '; ' + AST3 + '; ' + MU10 + '; ' + JA29 + '; ' + AS(10) + '; ' + V1 + '.')),
  ('Den Rundgang mit dem Telefon und Quickler machen', p(
    'Das Schwierige an der Gefährdungsbeurteilung ist selten das Gesetz, sondern das Aufschreiben: Notizen vom Rundgang, Fotos, Zurufe der Beschäftigten, und am Ende soll ein ordentliches Protokoll daraus werden. Mit Quickler gehen Sie durch den Betrieb oder das Objekt und beantworten die Fragen des Checks per WhatsApp oder Telegram, mit Sprachnachricht, Text oder Foto.',
    'Quickler ordnet jede Antwort der richtigen Frage zu und schreibt das Protokoll in Ihrem eigenen Format, als PDF oder Word. Mängel kommen auf die Liste Zu erledigen, damit Sie Verantwortliche und Termine nachhalten können. Was nicht gesagt wurde, erfindet Quickler nicht. Wer den Rundgang macht, braucht keine neue App.',
    'Quickler ersetzt weder die Fachkraft für Arbeitssicherheit noch den Betriebsarzt noch die Elektrofachkraft. Welche Gefährdung wie schwer wiegt und welche Maßnahme Sie treffen, entscheiden Sie mit Ihren Fachleuten.',
    PRICE)),
  ('Was Quickler nicht tut', p(
    'Quickler beurteilt keine Gefährdungen und gibt keine Rechtsberatung. Es ersetzt weder Fachkraft für Arbeitssicherheit noch Betriebsarzt noch Elektrofachkraft und prüft keine Geräte. Die Gefährdungsbeurteilung und die Verantwortung bleiben bei Ihnen als Arbeitgeber. Quickler erspart Ihnen, noch einmal abzutippen, was Sie beim Rundgang schon gesagt und fotografiert haben.')),
 ],
 faq=[
  ('Muss ein Betrieb mit zwei Beschäftigten eine Gefährdungsbeurteilung haben?', 'Ja. § 5 Absatz 1 ArbSchG gilt für jeden Arbeitgeber. Wie umfangreich die Unterlagen sein müssen, richtet sich nach Art der Tätigkeiten und Zahl der Beschäftigten (§ 6 Absatz 1).'),
  ('Gibt es eine Ausnahme für Kleinbetriebe?', 'Nein. Das Gesetz nennt keine Mindestzahl an Beschäftigten. Kleine Betriebe dürfen aber gleichartige Arbeitsplätze zusammenfassen und kürzere Unterlagen führen. Für Gefahrstoffe gilt die Dokumentation ausdrücklich "unabhängig von der Zahl der Beschäftigten".'),
  ('Muss die Gefährdungsbeurteilung schriftlich sein?', 'Sie brauchen Unterlagen, aus denen Ergebnis, Maßnahmen und Wirksamkeitsprüfung hervorgehen (§ 6 Absatz 1 ArbSchG). Papier oder digital, die Form ist frei.'),
  ('Wie oft muss ich die Gefährdungsbeurteilung aktualisieren?', 'Das Arbeitsschutzgesetz nennt kein festes Intervall. Sie prüfen die Wirksamkeit und passen bei Veränderungen an (§ 3 Absatz 1). Für Arbeitsmittel und Gefahrstoffe verlangen BetrSichV und GefStoffV eine regelmäßige Überprüfung. Die DGUV Vorschrift 2 Ihrer Berufsgenossenschaft kann außerdem festlegen, nach wie vielen Jahren Betriebsarzt und Fachkraft spätestens wieder unterstützen. Wir empfehlen einen festen Termin im Jahr.'),
  ('Darf ich die Gefährdungsbeurteilung selbst machen?', 'Ja. Für Arbeitsstätte, Arbeitsmittel und Gefahrstoffe brauchen Sie aber Fachkunde oder müssen sich fachkundig beraten lassen (§ 3 ArbStättV, § 3 BetrSichV, § 6 GefStoffV). In der Regelbetreuung nach DGUV Vorschrift 2 muss der Sachverstand von Betriebsarzt und Fachkraft für Arbeitssicherheit einbezogen werden.'),
  ('Was gehört zwingend in die Dokumentation?', 'Das Ergebnis der Beurteilung, die festgelegten Maßnahmen und das Ergebnis ihrer Überprüfung (§ 6 Absatz 1 ArbSchG). Für Arbeitsstätte, Arbeitsmittel, Gefahrstoffe und Mutterschutz nennen die Verordnungen zusätzliche Mindestangaben.'),
  ('Muss ich psychische Belastung beurteilen?', 'Ja. Psychische Belastungen bei der Arbeit stehen ausdrücklich in § 5 Absatz 3 Nummer 6 ArbSchG. Wie Sie sie ermitteln, ist frei: Workshop, Beobachtungsinterview oder Befragung.'),
  ('Wie beurteile ich psychische Belastung in einem Betrieb mit fünf Leuten?', 'Ein moderierter Workshop liegt nahe, etwa eine Stunde mit Leitfragen zu Arbeitsintensität, Arbeitszeit, Handlungsspielraum, sozialen Beziehungen und Arbeitsumgebung. Befragungen brauchen für die Anonymität eine Mindestgröße pro Auswertungseinheit, die sehr kleine Teams kaum erreichen (DGUV Information 206-026).'),
  ('Beurteile ich damit einzelne Beschäftigte?', 'Nein. Beurteilt werden Tätigkeiten, Arbeitsplätze und Arbeitsbedingungen (§ 5 Absatz 2 ArbSchG), nicht Personen.'),
  ('Muss ich auch an Schwangere denken, wenn niemand schwanger ist?', 'Ja. Nach § 10 Absatz 1 MuSchG beurteilen Sie für jede Tätigkeit, welchen Gefährdungen eine schwangere oder stillende Frau oder ihr Kind ausgesetzt sein kann. Ein Verstoß kann bis 5.000 Euro kosten (§ 32 MuSchG).'),
  ('Reicht eine Vorlage aus dem Internet?', 'Als Start ja, allein nicht. Beurteilt wird "je nach Art der Tätigkeiten" (§ 5 Absatz 2), also Ihre Tätigkeiten. Gute Vorlagen haben die Berufsgenossenschaften und Unfallkassen.'),
  ('Wie lange muss ich die Gefährdungsbeurteilung aufbewahren?', 'Das Arbeitsschutzgesetz nennt keine Frist in Jahren; Sie müssen über die aktuellen Unterlagen verfügen. Alte Fassungen aufzuheben ist sinnvoll. Feste Fristen haben andere Unterlagen, etwa fünf Jahre für Erste-Hilfe-Dokumentation (DGUV Vorschrift 1 § 24) oder 40 Jahre für das Expositionsverzeichnis bei krebserzeugenden Gefahrstoffen (§ 10a GefStoffV).'),
  ('Muss ich Unfälle aufschreiben und melden?', 'Ja. Unfälle mit Tod oder mehr als drei Tagen Arbeitsunfähigkeit erfassen Sie (§ 6 Absatz 2 ArbSchG) und zeigen sie binnen drei Tagen der Berufsgenossenschaft oder Unfallkasse an (§ 193 SGB VII).'),
  ('Wie oft muss ich unterweisen?', 'Vor Aufnahme der Tätigkeit, bei Veränderungen und neuen Arbeitsmitteln (§ 12 ArbSchG) und nach DGUV Vorschrift 1 § 4 mindestens einmal im Jahr, dokumentiert. Jugendliche mindestens halbjährlich (§ 29 JArbSchG).'),
  ('Was kostet es, wenn ich keine Gefährdungsbeurteilung habe?', 'Das Arbeitsschutzgesetz ahndet das Fehlen nicht direkt. Bis 5.000 Euro drohen etwa bei fehlender Beurteilung von Arbeitsmitteln (§ 22 BetrSichV), fehlender Dokumentation der Arbeitsstätte (§ 9 ArbStättV) oder fehlender Mutterschutz-Beurteilung (§ 32 MuSchG), bis 50.000 Euro bei fehlender Dokumentation für Gefahrstoffe. Wer eine vollziehbare Anordnung der Behörde missachtet, riskiert bis 30.000 Euro (§ 25 ArbSchG).'),
  ('Darf die Behörde unangemeldet kommen?', 'Die Prüfer dürfen zu den Betriebs- und Arbeitszeiten Betriebsstätten betreten, besichtigen und prüfen (§ 22 Absatz 2 ArbSchG). Eine Anmeldung ist dort nicht vorgesehen. Außerhalb der Betriebszeiten und in Wohnungen gelten engere Grenzen.'),
  ('Wie oft kommt die Arbeitsschutzbehörde?', 'Ab dem Kalenderjahr 2026 müssen die Länder jedes Jahr mindestens 5 Prozent der Betriebe besichtigen (§ 21 Absatz 1a ArbSchG). Ob Ihr Betrieb dabei ist, hängt auch vom Gefährdungspotenzial ab.'),
  ('Muss ich der Behörde meine Unterlagen geben?', 'Ja, die Behörde kann Auskünfte und die Überlassung von Unterlagen verlangen (§ 22 Absatz 1 ArbSchG). Verweigern dürfen Sie nur, was Sie oder nahe Angehörige der Gefahr der Verfolgung wegen einer Straftat oder Ordnungswidrigkeit aussetzen würde.'),
  ('Wer zahlt die Maßnahmen?', 'Der Arbeitgeber. Kosten für Maßnahmen nach dem Arbeitsschutzgesetz dürfen nicht den Beschäftigten auferlegt werden (§ 3 Absatz 3 ArbSchG).'),
  ('Brauche ich einen Betriebsarzt und eine Fachkraft für Arbeitssicherheit?', 'Ja, nach dem Arbeitssicherheitsgesetz und der DGUV Vorschrift 2 Ihrer Berufsgenossenschaft oder Unfallkasse. In kleinen Betrieben als Regelbetreuung oder, wenn Ihr Träger es anbietet und Sie aktiv mitarbeiten, als alternatives Unternehmermodell mit eigener Schulung.'),
  ('Gilt das auch für Auszubildende, Aushilfen und Minijobber?', 'Ja. Beschäftigte sind unter anderem Arbeitnehmer und die zu ihrer Berufsbildung Beschäftigten (§ 2 Absatz 2 ArbSchG). Aushilfen und Minijobber sind Arbeitnehmer.'),
  ('Kann ich die Gefährdungsbeurteilung eines anderen Betriebs übernehmen?', 'Für Arbeitsmittel und Gefahrstoffe ja, wenn sie zu Ihren Arbeitsmitteln, Arbeitsbedingungen und Verfahren passt (§ 3 Absatz 5 BetrSichV, § 6 Absatz 7 GefStoffV). Prüfen Sie jede Zeile gegen Ihren Betrieb.'),
  ('Kann ich die Gefährdungsbeurteilung delegieren?', 'Die Aufgabe ja: Sie können zuverlässige und fachkundige Personen schriftlich beauftragen (§ 13 Absatz 2 ArbSchG). Ihre eigene Verantwortung als Arbeitgeber bleibt trotzdem bestehen (§ 13 Absatz 1).'),
  ('Kann ich den Rundgang per WhatsApp oder Telegram machen?', 'Mit Quickler beantworten Sie die Fragen der Checkliste per WhatsApp oder Telegram, mit Sprachnachricht, Text und Foto, und bekommen das Protokoll in Ihrem eigenen Format als PDF oder Word. Die Beurteilung selbst bleibt bei Ihnen und Ihren Fachleuten.'),
  ('Was kostet Quickler?', PRICE),
 ])

# Das Problem / So löst Quickler das (17 Dec 2026)
solve(GUIDE,
 ptitle='Ergebnis, Maßnahme und Überprüfung in einer Unterlage zeigen',
 ptext='§ 6 ArbSchG verlangt Unterlagen, „aus denen das Ergebnis der Gefährdungsbeurteilung, die von ihm festgelegten Maßnahmen des Arbeitsschutzes und das Ergebnis ihrer Überprüfung ersichtlich sind“. Beurteilt wird je Tätigkeit, überprüft bei jeder Änderung und zu einem festen Termin. Stehen Rundgang, Maßnahmenliste und Überprüfung in getrennten Dateien, ist schwer zu zeigen, dass sie zusammengehören.',
 stitle='Rundgang, Maßnahmen und Überprüfung je Tätigkeit zusammenhalten',
 s1='Bauen Sie den Check aus Ihrer bisherigen Gefährdungsbeurteilung. Die Fragen folgen § 5 Absatz 3 ArbSchG: Arbeitsstätte, Einwirkungen, Arbeitsmittel, Abläufe und Arbeitszeit, Qualifikation und Unterweisung, psychische Belastung, dazu Maßnahme und Termin der Überprüfung.',
 s2='Senden Sie den Check an die Person, die die Tätigkeit kennt, und lassen Sie ihn sich an den Tagen wiederholen, die Sie wählen, zum Beispiel einmal im Jahr.',
 s3='Die Person fotografiert den Arbeitsplatz und beschreibt per Sprachnachricht, was bei der Tätigkeit gefährlich werden kann und was schon getroffen ist.',
 s4='Je Tätigkeit stehen Ergebnis, Maßnahme und Datum der Überprüfung nebeneinander, jede Antwort mit Foto, Absender und Zeit. Auf der Protokollseite kann jedes Wort geändert werden, der Verlauf zeigt wer, was und wann.',
 s5='Laden Sie das Protokoll als PDF oder Word in Ihrem eigenen Format herunter oder teilen Sie den Link, den jeder ohne Login öffnen kann.',
 closing='Es beurteilt keine Gefährdung, legt keine Maßnahmen fest und spricht nicht für die Aufsicht oder die Berufsgenossenschaft.',
)
