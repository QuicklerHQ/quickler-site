# German law guide: Krane, Lastaufnahmemittel und Anschlagmittel prüfen (5 Dec 2026). Reviewed note:
# areas/website/country-notes/de-krane-lastaufnahmemittel-anschlagmittel.md, review log de-l6-review-krane.md.
# Sources as read on 5 Dec 2026: BetrSichV (Zuletzt geändert durch Art. 27 G v. 18.12.2025 I Nr. 347), SGB VII §§ 15, 209,
# ArbSchG §§ 25, 26, OWiG § 17, JArbSchG § 22 (gesetze-im-internet.de); DGUV Vorschrift 52 "Krane" (Fassung 2000.10) and
# DGUV Regel 109-017 (Ausgabe Dezember 2020, Empfehlung) as PDF from publikationen.dguv.de.
from country_guides_de_common import base, PRICE, gl, gii, ol, ul, p, a, solve

B = 'betrsichv_2015/'
B2 = gii(B + '__2.html', 'BetrSichV § 2')
B3 = gii(B + '__3.html', 'BetrSichV § 3')
B4 = gii(B + '__4.html', 'BetrSichV § 4')
B5 = gii(B + '__5.html', 'BetrSichV § 5')
B12 = gii(B + '__12.html', 'BetrSichV § 12')
B14 = gii(B + '__14.html', 'BetrSichV § 14')
B19 = gii(B + '__19.html', 'BetrSichV § 19')
B22 = gii(B + '__22.html', 'BetrSichV § 22')
B23 = gii(B + '__23.html', 'BetrSichV § 23')
BA1 = gii(B + 'anhang_1.html', 'BetrSichV Anhang 1')
BA3 = gii(B + 'anhang_3.html', 'BetrSichV Anhang 3')
BV = gii(B + 'BJNR004910015.html', 'BetrSichV im Volltext')
S209 = gii('sgb_7/__209.html', 'SGB VII § 209')
S15 = gii('sgb_7/__15.html', 'SGB VII § 15')
AS25 = gii('arbschg/__25.html', 'ArbSchG § 25')
AS26 = gii('arbschg/__26.html', 'ArbSchG § 26')
O17 = gii('owig_1968/__17.html', 'OWiG § 17')
J22 = gii('jarbschg/__22.html', 'JArbSchG § 22')
V52 = a('https://publikationen.dguv.de/regelwerk/dguv-vorschriften/1157/krane', 'DGUV Vorschrift 52 „Krane“')
R109 = a('https://publikationen.dguv.de/regelwerk/dguv-regeln/3920/betreiben-von-lastaufnahmemitteln-und-anschlagmitteln-im-hebezeugbetrieb', 'DGUV Regel 109-017 „Betreiben von Lastaufnahmemitteln und Anschlagmitteln im Hebezeugbetrieb“')
GAM = gl('pruefung-von-arbeitsmitteln-betrsichv', 'unserem Leitfaden zur Prüfung von Arbeitsmitteln')
GGB = gl('gefaehrdungsbeurteilung', 'unserem Leitfaden zur Gefährdungsbeurteilung')
GUW = gl('unterweisung-arbeitsschutz', 'unserem Leitfaden zur Unterweisung')

GUIDE = base('krane-anschlagmittel-pruefung',
 title='Krane und Anschlagmittel prüfen: Fristen, Prüfer, Nachweis | Quickler',
 desc='Krane, Lastaufnahmemittel und Anschlagmittel prüfen nach BetrSichV Anhang 3 und DGUV Vorschrift 52: Prüffristen je Kranart, Prüfsachverständige, Kontrolle vor jeder Verwendung, Unterweisung, Aufzeichnungen, Bußgelder. Mit Beispiel.',
 h1='Krane und Anschlagmittel prüfen: Wer prüft, wie oft, und was Sie aufbewahren müssen.',
 lede='Für Krane legt die Betriebssicherheitsverordnung in Anhang 3 Abschnitt 1 je Kranart fest, wer vor der ersten Inbetriebnahme und wer wiederkehrend prüft. Für Anschlagmittel und Lastaufnahmemittel legt der Arbeitgeber die Prüffristen selbst in der Gefährdungsbeurteilung fest; die DGUV Regel 109-017 empfiehlt dafür längstens ein Jahr, ist aber kein Gesetz. Vor jeder Verwendung ist auf offensichtliche Mängel zu kontrollieren. Hier lesen Sie, was der Text für Ihre Kranart verlangt, was nur Empfehlung ist, was Sie aufzeichnen, wie lange, was die Texte zu Bußgeldern sagen und wo wir etwas nicht lesen konnten. Dies ist eine Erklärung der amtlichen Texte, keine Rechtsberatung.',
 take=['Ordnen Sie jeden Kran einer Kranart aus Tabelle 1 oder Tabelle 2 zu und tragen Sie ein, wer vor der ersten Inbetriebnahme und wer wiederkehrend prüft.',
  'Legen Sie für Anschlagmittel und Lastaufnahmemittel Art, Umfang und Fristen der Prüfungen in der Gefährdungsbeurteilung fest und dokumentieren Sie sie.',
  'Lassen Sie wiederkehrend nur von einer zur Prüfung befähigten Person prüfen, für die Sie die Voraussetzungen festgelegt haben, bei den dafür vorgesehenen Kranen von einem Prüfsachverständigen.',
  'Kontrollieren Sie Arbeitsmittel vor jeder Verwendung auf offensichtliche Mängel und lassen Sie Arbeitsmittel mit Mängeln, die die sichere Verwendung beeinträchtigen, nicht verwenden.',
  'Beauftragen Sie Kranführer und unterweisen Sie die Beschäftigten vor der ersten Verwendung und danach mindestens einmal jährlich, mit Datum und Namen schriftlich.',
  'Bewahren Sie die Aufzeichnungen über Krane über die gesamte Verwendungsdauer auf, die über Anschlagmittel mindestens bis zur nächsten Prüfung, und zeigen Sie der Behörde unverzüglich an, wenn an einem Kran ein Mensch getötet oder erheblich verletzt wird oder Bauteile oder sicherheitstechnische Einrichtungen versagen.'],
 panels=[
  ('Das Wichtigste in Kürze', ul([
    'Krane (Hallenkran, Brückenkran, Auslegerkran, Lkw-Ladekran, Turmdrehkran) werden nach ' + BA3 + ' Abschnitt 1 wiederkehrend „mindestens jährlich durch eine zur Prüfung befähigte Person“ geprüft; fahrbare Auto-Turmdrehkrane mindestens halbjährlich. Vor der ersten Inbetriebnahme prüft je nach Kranart ein Prüfsachverständiger (zum Beispiel bei Brücken-, Portal- und Schwenkarmkranen), eine befähigte Person (Turmdrehkrane), oder die Prüfung „entfällt wegen § 14 Absatz 1 Satz 3“ (zum Beispiel bei Fahrzeug- und Lkw-Ladekranen). Bestimmte Kranarten werden zusätzlich mindestens alle vier Betriebsjahre von einem Prüfsachverständigen geprüft (Tabelle 1).',
    'Aufzeichnungen über Krane sind „über die gesamte Verwendungsdauer des Arbeitsmittels aufzubewahren“ (Anhang 3 Abschnitt 1 Nummer 3.3).',
    'Anschlagmittel und Lastaufnahmemittel (Ketten, Hebebänder, Rundschlingen, Seile, Traversen, Klemmen, Haken): Die Verordnung verlangt wiederkehrende Prüfungen von Arbeitsmitteln, die Schäden verursachenden Einflüssen ausgesetzt sind, nach den vom Arbeitgeber festgelegten Fristen (' + B3 + ' Absatz 6, ' + B14 + ' Absatz 2) und die Aufzeichnung des Ergebnisses (§ 14 Absatz 7). Eine feste Jahresfrist steht nicht in der Verordnung. Als Empfehlung nennt sie die ' + R109 + ': „in Abständen von längstens einem Jahr durch eine zur Prüfung befähigte Person“ (Kapitel 8.2). Die Regel nennt sich selbst „fachliche Empfehlungen“ und sagt: „Eine Vermutungswirkung entsteht bei DGUV Regeln nicht.“',
    'Kontrolle vor jeder Verwendung (Gesetz): Der Arbeitgeber sorgt dafür, „dass Arbeitsmittel vor ihrer jeweiligen Verwendung auf offensichtliche Mängel, die die sichere Verwendung beeinträchtigen können, kontrolliert werden“ (' + B4 + ' Absatz 5 Satz 3). Arbeitsmittel mit solchen Mängeln dürfen nicht verwendet werden (' + B5 + ' Absatz 2). Die DGUV Regel 109-017 (Empfehlung) konkretisiert: Sind augenfällige Mängel erkennbar, nicht verwenden; bei Zweifeln der Nutzung entziehen (Kapitel 5.3). Beim Heben von Beschäftigten sind Lastaufnahmemittel „an jedem Arbeitstag auf einwandfreien Zustand zu kontrollieren“ (' + BA1 + ' Nummer 2.4 Buchstabe a).',
    'Beauftragung: Kranführer nur ab 18 Jahren, geeignet, unterwiesen, mit nachgewiesener Befähigung, zuverlässig und beauftragt (' + V52 + ' § 29 Absatz 1, eine Unfallverhütungsvorschrift; nicht für handbetriebene Krane). Für Anschläger empfiehlt die DGUV Regel 109-017 (Kapitel 3.4, Empfehlung, nicht Gesetz) dieselben Voraussetzungen. Unterweisung vor der ersten Verwendung, danach „in regelmäßigen Abständen, mindestens jedoch einmal jährlich“, mit Datum und Namen schriftlich (' + B12 + ' Absatz 1; die Jahresfrist steht hier in der Verordnung selbst).',
    'Arbeitsmittel zum Heben von Lasten, zum Beispiel Krane, müssen mit einem deutlich sichtbaren Hinweis auf die zulässige Tragfähigkeit versehen sein; Lastaufnahmeeinrichtungen sind so zu kennzeichnen, dass ihre für eine sichere Verwendung grundlegenden Eigenschaften zu erkennen sind (Anhang 1 Nummer 2.2).',
    'Unfälle, bei denen ein Mensch getötet oder erheblich verletzt worden ist, und Schadensfälle, bei denen Bauteile oder sicherheitstechnische Einrichtungen versagt haben, sind bei Kranen der zuständigen Behörde unverzüglich anzuzeigen (' + B19 + ' Absatz 1).',
    'Bußgeld: Einen Kran nicht oder nicht rechtzeitig nach Anhang 3 prüfen zu lassen, ist nach ' + B22 + ' Absatz 1 Nummer 28 in Verbindung mit ArbSchG § 25 Absatz 1 Nummer 1 und Absatz 2 mit bis zu 5.000 Euro bedroht. Die wiederkehrende Prüfung von Anschlagmitteln nach § 14 Absatz 2 ist in Nummer 28 nicht genannt; Verwenden ohne durchgeführte und dokumentierte Prüfung ist Nummer 8 (§ 4 Absatz 4). Verstöße gegen DGUV Vorschrift 52 § 26 Absatz 1 bis 3: Ordnungswidrigkeit nach SGB VII § 209 Absatz 1 Nummer 1, bis zu 10.000 Euro (Einschränkung im Abschnitt zu den Bußgeldern).']),
   p('Stand der Texte: 5. Dezember 2026. Dies ist eine Erklärung der amtlichen Texte, keine Rechtsberatung. Was nicht gelesen oder nicht bestätigt werden konnte, steht in diesem Leitfaden ausdrücklich als nicht bestätigt und wird nicht als Tatsache behauptet.')),

  ('Quellen: was gelesen wurde, was nicht',
   p('Am 5. Dezember 2026 mit einfachen Abrufen gelesen (der Stand steht jeweils dabei):'),
   ul(['Betriebssicherheitsverordnung (BetrSichV), Stand: „Zuletzt geändert durch Art. 27 G v. 18.12.2025 I Nr. 347“, gelesen: §§ 2, 3 Absatz 6 und 8, 4 Absatz 4 und 5, 5 Absatz 2, 12, 14, 19 Absatz 1, 22, 23; Anhang 1 Nummer 2 (Besondere Vorschriften für die Verwendung von Arbeitsmitteln zum Heben von Lasten) Nummer 2.1 bis 2.7; Anhang 3 Abschnitt 1 (Krane) Nummer 1 bis 3 mit den Tabellen 1 und 2: ' + BV,
     'Sozialgesetzbuch VII (SGB VII) § 209 Absätze 1 und 3 (Bußgeld für Verstöße gegen Unfallverhütungsvorschriften): ' + S209 + '; § 15 Absatz 1 (Erlass von Unfallverhütungsvorschriften): ' + S15,
     'Arbeitsschutzgesetz (ArbSchG) §§ 25 und 26 (Bußgeld, Strafe): ' + AS25 + ' und ' + AS26,
     'Gesetz über Ordnungswidrigkeiten (OWiG) § 17: ' + O17,
     'Jugendarbeitsschutzgesetz (JArbSchG) § 22: ' + J22,
     'Das Gesetz über überwachungsbedürftige Anlagen ist nicht einschlägig: Krane sind in Anhang 3 der BetrSichV geregelt, nicht in Anhang 2.']),
   p('Als PDF von publikationen.dguv.de gelesen, in den hier zitierten Abschnitten:'),
   ul(['' + V52 + ', Ausgabedatum 1974.12, aktualisierte Fassung 2000.10, 40 Seiten (bisherige Nummer BGV D 6), gelesen: §§ 1, 2, 3a, 25 bis 31, 34 bis 36, 44 bis 46. Der Katalog vermerkt: „Die für Sie gültige Vorschrift erhalten Sie bei Ihrem zuständigen Unfallversicherungsträger“. Verbindlich ist also die Fassung Ihrer Berufsgenossenschaft oder Unfallkasse; die hier gelesene Fassung ist die von 2000.',
     '' + R109 + ', Ausgabe Dezember 2020 (47 Seiten laut Katalog), gelesen: Vorwort, Kapitel 1 bis 3, 5, 6.1, 8, 9 und Anhang B. Das ist eine Empfehlung, kein Gesetz: Die Regel nennt sich selbst „fachliche Empfehlungen“ und sagt: „Eine Vermutungswirkung entsteht bei DGUV Regeln nicht.“ Wo wir sie nennen, steht deshalb „Empfehlung“ dabei.']),
   p('Nicht gelesen: die DGUV Informationen 209-013 „Anschläger“ und 209-021 (Belastungstabellen; DGUV Informationen sind Empfehlungen, kein Gesetz), die DGUV Regel 100-500 Kapitel 2.8 (Empfehlung), die DGUV Vorschrift 53 sowie die Anhänge A und C bis F der DGUV Regel 109-017 (Empfehlung). Ihr Inhalt steht nicht als Tatsache in diesem Leitfaden.')),

  ('Was ist ein Kran, was ein Anschlagmittel?',
   p('Die ' + V52 + ' (§ 2 Absatz 1) definiert Krane als „Hebezeuge, die Lasten mit einem Tragmittel heben und zusätzlich in eine oder mehrere Richtungen bewegen können“. Ob ein Hebezeug wie ein Kettenzug oder eine Winde ein Kran im Sinne der Tabellen ist, haben wir nicht geklärt: Dafür gelten nach dem gelesenen Text andere Vorschriften (DGUV Vorschrift 54, nicht gelesen). Nicht bestätigt: die Einstufung eines konkreten Krans, zum Beispiel eines Wand- oder Konsolkrans oder eines Handkettenzugs.'),
   p('Nach der DGUV Regel 109-017 (Empfehlung, Kapitel 2) gilt: „Lastaufnahmeeinrichtungen sind Lastaufnahmemittel, Anschlagmittel und Tragmittel.“ Lastaufnahmemittel sind zum Beispiel Traversen, Klemmen, Zangen, Vakuumheber und Krangabeln. Anschlagmittel sind zum Beispiel Hebebänder, Rundschlingen, Hakenketten, Ringketten, Seilgehänge und Schäkel. Tragmittel sind mit dem Hebezeug dauernd verbunden, zum Beispiel der Lasthaken des Hebezeugs.'),
   p('Zum Hebezeugbetrieb zählen nach Kapitel 2 Nummer 1 Buchstabe d und f der Regel (Empfehlung) auch Teleskopstapler und Bagger, die mit Anschlagmitteln eingesetzt werden; Bagger nur, soweit sie zum Heben von Einzellasten bestimmt sind und Personen beim Anschlagen mithelfen.')),

  ('Krane: Prüfung vor der ersten Inbetriebnahme und wiederkehrend',
   p('Geltungsbereich (' + BA3 + ' Abschnitt 1 Nummer 1.1): Die Prüfvorschriften gelten für „Laufkatzen, Ausleger-, Dreh-, Derrick-, Brücken-, Wandlauf-, Portal-, Schwenkarm-, Turmdreh-, Fahrzeug-, Lkw-Lade-, Lkw-Anbau-, Schwimm-, Offshore- und Kabelkrane“. Für Lkw-Ladekrane mit mehr als 300 Kilonewtonmeter Lastmoment oder mehr als 15 Meter Auslegerlänge gelten die Prüfvorschriften für Fahrzeugkrane.'),
   p('Für kraftbetriebene Krane gelten „die in Tabelle 1 festgelegten Prüffristen und Prüfzuständigkeiten“ (Nummer 3.1). Die Spalte vor der ersten Inbetriebnahme heißt amtlich „Prüfung nach der Montage, Installation und vor der ersten Inbetriebnahme“. „Jährlich“ steht dort immer als „mindestens jährlich“. Tabelle 1 im Überblick, je Kranart:'),
   ul(['Brücken- und Wandlaufkrane: vor der ersten Inbetriebnahme Prüfsachverständiger; wiederkehrend mindestens jährlich befähigte Person.',
     'Ausleger- und Drehkrane: vor der ersten Inbetriebnahme Prüfsachverständiger; wiederkehrend mindestens jährlich befähigte Person.',
     'Portalkrane, Laufkatzen und Schwenkarmkrane: vor der ersten Inbetriebnahme Prüfsachverständiger; wiederkehrend mindestens jährlich befähigte Person.',
     'Turmdrehkrane: vor der ersten Inbetriebnahme befähigte Person; wiederkehrend mindestens jährlich befähigte Person, zusätzlich „mindestens alle 4 Betriebsjahre, im 14. und 16. Betriebsjahr und danach mindestens jährlich“ Prüfsachverständiger.',
     'Fahrbare Turmdrehkrane (Auto-Turmdrehkrane): vor der ersten Inbetriebnahme entfällt wegen § 14 Absatz 1 Satz 3; wiederkehrend mindestens halbjährlich befähigte Person, dazu mindestens alle 4 Betriebsjahre, im 14. und 16. Betriebsjahr und danach mindestens jährlich Prüfsachverständiger (wie bei Turmdrehkranen).',
     'Fahrzeugkrane: vor der ersten Inbetriebnahme entfällt wegen § 14 Absatz 1 Satz 3; wiederkehrend mindestens jährlich befähigte Person, zusätzlich mindestens alle 4 Betriebsjahre, im 13. Betriebsjahr und danach mindestens jährlich Prüfsachverständiger.',
     'Lkw-Ladekrane (grundsätzlich): vor der ersten Inbetriebnahme entfällt wegen § 14 Absatz 1 Satz 3; wiederkehrend mindestens jährlich befähigte Person.',
     'Lkw-Ladekrane über 300 Kilonewtonmeter oder über 15 Meter Ausleger: vor der ersten Inbetriebnahme entfällt wegen § 14 Absatz 1 Satz 3; wiederkehrend mindestens jährlich befähigte Person, zusätzlich mindestens alle 4 Betriebsjahre, im 13. Betriebsjahr und danach mindestens jährlich Prüfsachverständiger.',
     'Lkw-Anbaukrane: vor der ersten Inbetriebnahme entfällt wegen § 14 Absatz 1 Satz 3; wiederkehrend mindestens jährlich befähigte Person, zusätzlich mindestens alle 4 Betriebsjahre Prüfsachverständiger.',
     'Derrickkrane: vor der ersten Inbetriebnahme entfällt wegen § 14 Absatz 1 Satz 3; wiederkehrend mindestens jährlich befähigte Person, zusätzlich mindestens alle 4 Betriebsjahre Prüfsachverständiger.',
     'Kabelkrane: vor der ersten Inbetriebnahme entfällt wegen § 14 Absatz 1 Satz 3; wiederkehrend mindestens jährlich befähigte Person.',
     'Offshorekrane und Schwimmkrane unter Offshorebedingungen: wiederkehrend mindestens jährlich befähigte Person, dazu mindestens alle 4 Betriebsjahre, im 14. und 16. Betriebsjahr und danach mindestens jährlich Prüfsachverständiger. Schwimmkrane unter sonstigen Bedingungen: mindestens jährlich befähigte Person. Vor der ersten Inbetriebnahme jeweils Prüfsachverständiger, falls Einbau oder Aufbau vor Ort erfolgen.']),
   p('Tabelle 2 (Nummer 3.2), handbetriebene oder teilkraftbetriebene Krane: mehr als 1 Tonne Tragfähigkeit vor der ersten Inbetriebnahme Prüfsachverständiger, wiederkehrend mindestens jährlich befähigte Person; bis 1 Tonne in beiden Fällen befähigte Person.'),
   p('Weitere Regeln aus Anhang 3 Abschnitt 1 und der Verordnung:'),
   ul(['Ist in Tabelle 1 eine wiederkehrende Prüfung durch einen Prüfsachverständigen vorgeschrieben, „muss nicht zusätzlich eine Prüfung durch eine zur Prüfung befähigte Person durchgeführt werden“ (Nummer 3.1).',
     'Nach außergewöhnlichen Ereignissen prüft eine befähigte Person, nach prüfpflichtigen Änderungen ein Prüfsachverständiger (Nummer 3.4; „§ 14 Absatz 3 Satz 1 findet insoweit keine Anwendung“).',
     'Bei der Festlegung der Fristen für die wiederkehrenden Prüfungen nach § 14 Absatz 2 Satz 1 für die in Anhang 3 genannten Arbeitsmittel, also für Krane, „dürfen die dort genannten Prüffristen nicht überschritten werden“ (' + B3 + ' Absatz 6 Satz 4).',
     'Werden Krane an unterschiedlichen Betriebsorten verwendet, zum Beispiel ein Lkw-Ladekran, „ist am Einsatzort ein Nachweis über die Durchführung der letzten Prüfung vorzuhalten“ (§ 14 Absatz 7 Satz 4).',
     'Unfälle mit Getöteten oder erheblich Verletzten und Schadensfälle, bei denen Bauteile oder sicherheitstechnische Einrichtungen versagt haben, zeigt der Arbeitgeber der zuständigen Behörde unverzüglich an (' + B19 + ' Absatz 1; gilt für Arbeitsmittel nach Anhang 2 und 3).',
     'Aufzeichnungen sind abweichend von § 14 Absatz 7 Satz 1 „über die gesamte Verwendungsdauer des Arbeitsmittels aufzubewahren“ (Nummer 3.3).',
     'Fälligkeit (' + B14 + ' Absatz 5): maßgeblich sind Monat und Jahr; eine wiederkehrende Prüfung „gilt als fristgerecht durchgeführt, wenn sie spätestens zwei Monate nach dem Fälligkeitstermin durchgeführt wurde“. Die Regel gilt „nur ... soweit es sich um Arbeitsmittel nach Anhang 2 Abschnitt 2 bis 4 und Anhang 3 handelt“, also für Krane.',
     'Die zur Prüfung befähigte Person unterliegt keinen fachlichen Weisungen des Arbeitgebers (§ 14 Absatz 6).'])),

  ('Prüfsachverständige und befähigte Personen',
   p('Zur Prüfung befähigte Person (' + B2 + ' Absatz 6): eine Person mit Berufsausbildung, Berufserfahrung und zeitnaher beruflicher Tätigkeit für die Prüfung des Arbeitsmittels. Der Arbeitgeber legt die Voraussetzungen fest (§ 3 Absatz 6 Satz 6).'),
   p('Prüfsachverständiger (Anhang 3 Abschnitt 1 Nummer 2): eine zur Prüfung befähigte Person, die zusätzlich eine abgeschlossene Ausbildung als Ingenieur hat oder vergleichbare Kenntnisse und Erfahrungen in der Fachrichtung aufweist, mindestens drei Jahre Erfahrung in der Konstruktion, dem Bau, der Instandhaltung oder der Prüfung von Kranen hat und davon mindestens ein halbes Jahr an der Prüftätigkeit eines Prüfsachverständigen beteiligt war, ausreichenden Kenntnissen der einschlägigen Vorschriften, geeigneten Prüfeinrichtungen und aktuellem Kenntnisstand.'),
   p('Nach der ' + V52 + ' (Fassung 2000, § 28) gelten als Sachverständige für die Prüfung von Kranen neben den Sachverständigen der Technischen Überwachung nur die von der Berufsgenossenschaft ermächtigten Sachverständigen. Die Vorschrift spricht von „Sachverständigen“ und „Sachkundigen“, die BetrSichV von Prüfsachverständigen und befähigten Personen; die Begriffe sind nicht deckungsgleich.')),

  ('DGUV Vorschrift 52: die Unfallverhütungsvorschrift für Krane',
   p('Die ' + V52 + ' in der gelesenen Fassung (Oktober 2000) regelt Krane ebenfalls. Sie ist älter als die geltende BetrSichV (2015) und enthält teils abweichende Begriffe. Verbindlich ist die Fassung Ihres Unfallversicherungsträgers.'),
   ul(['Prüfung vor der ersten Inbetriebnahme und nach wesentlichen Änderungen durch einen „Sachverständigen“ bei kraftbetriebenen Kranen, bei handbetriebenen oder teilkraftbetriebenen Kranen über 1000 Kilogramm und bei teilkraftbetriebenen Turmdrehkranen. Vor der ersten Inbetriebnahme nicht erforderlich bei betriebsbereit angelieferten Kranen mit Typprüfung (Baumusterprüfung) oder EG-Konformitätserklärung (§ 25 Absatz 1 und 4).',
     'Wiederkehrend „nach Bedarf, jährlich jedoch mindestens einmal, durch einen Sachkundigen“ (§ 26 Absatz 1). Turmdrehkrane zusätzlich bei jeder Aufstellung und nach jedem Umrüsten (§ 26 Absatz 2). Kraftbetriebene Turmdrehkrane, kraftbetriebene Fahrzeugkrane, ortsveränderliche kraftbetriebene Derrickkrane und Lkw-Anbaukrane mindestens alle 4 Jahre durch einen Sachverständigen (§ 26 Absatz 3); Turmdrehkrane zusätzlich im 14. und 16. Betriebsjahr, Fahrzeugkrane im 13. Betriebsjahr und danach jährlich (§ 26 Absatz 4). Absatz 3 gilt nicht für Lkw-Ladekrane (§ 26 Absatz 5).',
     'Prüfbuch (§ 27): Die Ergebnisse der Prüfungen sind in ein Prüfbuch einzutragen. Kenntnisnahme und Abstellung von Mängeln werden im Prüfbuch bestätigt. Bei Bedenken gegen den Weiterbetrieb ist der Kran außer Betrieb zu setzen. Bei ortsveränderlichen Kranen liegt eine Kopie des letzten Prüfberichts beim Kran (§ 27 Absatz 3).',
     'Kranführer (§ 29 Absatz 1): mindestens 18 Jahre, körperlich und geistig geeignet, im Führen des Krans unterwiesen und Befähigung nachgewiesen, zuverlässig. Der Unternehmer „muss Kranführer und Instandhaltungspersonal mit ihren Aufgaben beauftragen“; bei ortsveränderlichen kraftbetriebenen Kranen schriftlich. Das gilt nicht für handbetriebene Krane (§ 29 Absatz 2).',
     'Bei Arbeitsbeginn prüft der Kranführer die Funktion der Bremsen und Notendhalteinrichtungen und beobachtet den Zustand des Krans auf augenfällige Mängel (§ 30 Absatz 1).',
     'Betriebsanweisung, wenn die betrieblichen Verhältnisse oder die durchzuführenden Arbeiten dies erfordern (§ 34).']),
   p('Welches der beiden Regelwerke bei Abweichungen gilt, ist nicht abschließend geklärt. ' + S15 + ' Absatz 1 erlaubt Unfallverhütungsvorschriften nur, „soweit ... staatliche Arbeitsschutzvorschriften hierüber keine Regelung treffen“. Das regelt den Erlass, sagt aber im gelesenen Text nicht, ob die ältere DGUV Vorschrift 52 neben der BetrSichV weiter anzuwenden ist. Handeln Sie als Betreiber nach beiden und lesen Sie die Fassung Ihres Unfallversicherungsträgers. Nicht bestätigt: wie sich die Prüfregelung des § 26 der Vorschrift zur Prüftabelle der BetrSichV verhält; der Text weicht ab, zum Beispiel Sachkundiger gegenüber befähigter Person und Prüfsachverständigem.')),

  ('Anschlagmittel und Lastaufnahmemittel: Pflichten und Prüfung',
   p('Pflichten nach ' + BA1 + ' Nummer 2 (Heben von Lasten):'),
   ul(['Arbeitsmittel zum Heben von Lasten brauchen einen deutlich sichtbaren Hinweis auf die zulässige Tragfähigkeit; Lastaufnahmeeinrichtungen sind so zu kennzeichnen, dass ihre grundlegenden Eigenschaften erkennbar sind (Nummer 2.2).',
     'Lasten sind sicher anzuschlagen und dürfen sich nicht unbeabsichtigt lösen oder verschieben; die Beschäftigten bekommen angemessene Informationen über Eigenschaften und zulässige Einsatzgebiete; die Auswahl richtet sich nach Last, Greifpunkten, Witterung und Art des Anschlagens; kraftschlüssige Lastaufnahmemittel dürfen nicht über ungeschützten Beschäftigten bewegt werden (Nummer 2.5).',
     'Aufbewahrung so, dass sie nicht beschädigt werden und die Funktion nicht beeinträchtigt wird (Nummer 2.6).',
     'Heben von Beschäftigten: Lastaufnahmemittel sind „an jedem Arbeitstag auf einwandfreien Zustand zu kontrollieren“ (Nummer 2.4 Buchstabe a).']),
   p('Prüfungen, Rechtsgrundlage:'),
   ul(['Der Arbeitgeber ermittelt Art, Umfang und Fristen der Prüfungen in der Gefährdungsbeurteilung (§ 3 Absatz 6). Arbeitsmittel, die schädigenden Einflüssen ausgesetzt sind, sind „wiederkehrend von einer zur Prüfung befähigten Person prüfen zu lassen“ (' + B14 + ' Absatz 2). Das Ergebnis ist aufzuzeichnen und „mindestens bis zur nächsten Prüfung“ aufzubewahren, mit Art und Umfang der Prüfung, Ergebnis, Name und Unterschrift (§ 14 Absatz 7).',
     'Der Arbeitgeber dokumentiert Art und Umfang der erforderlichen Prüfungen und die Fristen der wiederkehrenden Prüfungen in der Gefährdungsbeurteilung (§ 3 Absatz 8 Satz 2 Nummer 4) und sorgt dafür, dass prüfpflichtige Arbeitsmittel nur verwendet werden, wenn die Prüfungen durchgeführt und dokumentiert wurden (§ 4 Absatz 4).',
     'Vor jeder Verwendung wird auf offensichtliche Mängel kontrolliert (§ 4 Absatz 5 Satz 3). Arbeitsmittel mit Mängeln, welche die sichere Verwendung beeinträchtigen, dürfen weder zur Verfügung gestellt noch verwendet werden (§ 5 Absatz 2; bußgeldbewehrt nach § 22 Absatz 1 Nummer 9).']),
   p('Empfehlung der DGUV Regel 109-017, Kapitel 8 (nicht Gesetz; die Regel formuliert: „Die folgenden Prüfungen haben sich bei der langjährigen Präventionsarbeit ... bewährt“):'),
   ul(['Vor der ersten Verwendung: Unterlagen vollständig, Mittel, deren Sicherheit von den Montagebedingungen abhängt, durch eine befähigte Person prüfen (8.1). Das ist eine Prüfung, keine bloße Sichtkontrolle.',
     'Wiederkehrend „in Abständen von längstens einem Jahr durch eine zur Prüfung befähigte Person“, kürzere Abstände bei besonders häufigem Einsatz, erhöhtem Verschleiß, Korrosion oder Hitzeeinwirkung (8.2 Nummer 1).',
     'Rundstahlketten als Anschlagmittel: zerstörungsfreie Prüfung auf Rissfreiheit „längstens drei Jahre“, bei Hafenarbeit ein Jahr (8.2 Nummer 2).',
     'Hebebänder mit aufvulkanisierter Umhüllung: besondere Prüfung „längstens drei Jahre“ (8.2 Nummer 3).',
     'Außerordentliche Prüfung nach Schadensfällen oder Instandsetzung (8.3). Der Prüfumfang ist im Wesentlichen Sicht- und Funktionsprüfung (8.4). Das Prüfergebnis aufzeichnen und mindestens bis zur nächsten Prüfung aufbewahren (8.5).']),
   p('Mängel: Gesetzlich dürfen Arbeitsmittel „nicht zur Verfügung stellen und verwenden lassen, wenn sie Mängel aufweisen, welche die sichere Verwendung beeinträchtigen“ (§ 5 Absatz 2). Die DGUV Regel (Empfehlung) sagt dasselbe für Prüfbefunde: „Werden bei einer Prüfung ... sicherheitsrelevante Mängel festgestellt, darf der Unternehmer ... das Lastaufnahme- oder Anschlagmittel nicht weiterverwenden lassen. Vor Wiederverwendung hat ... die Mängel beseitigen zu lassen.“ (Kapitel 8).'),
   p('Angaben am Einsatzort (DGUV Regel, Empfehlung, Kapitel 3.5): Tragfähigkeit, Eigengewicht (wenn über 5 Prozent der Tragfähigkeit oder 50 Kilogramm) und weitere Kenndaten, eindeutig zuzuordnen, sofern nicht dauerhaft am Mittel angebracht. Zur Kennzeichnung nennt die Regel (Empfehlung, Kapitel 5.2) als Beispiele ein Typenschild bei Lastaufnahmemitteln, einen Metallanhänger bei Anschlagketten und ein Etikett bei textilen Anschlagmitteln.')),

  ('Beauftragung und Unterweisung',
   ul(['Selbstständiges Anschlagen (DGUV Regel 109-017, Empfehlung, nicht Gesetz): nur Personen, die das 18. Lebensjahr vollendet haben, körperlich und geistig geeignet, qualifiziert mit nachgewiesener Befähigung und zuverlässig; unter 18 zu Ausbildungszwecken unter Anleitung und ständiger Aufsicht erfahrener Anschläger; „Es wird empfohlen, die Beauftragung schriftlich zu erteilen.“ (Kapitel 3.4). Die Regel verlangt zudem, eine erfolgreiche Qualifizierung zu dokumentieren, mit inhaltlichem und zeitlichem Umfang (Anhang B; Beispiele 6 bis 31,5 Lehreinheiten, Tabelle B.1; Empfehlung).',
     'Gesetz für Jugendliche (' + J22 + '): Arbeiten, „die mit Unfallgefahren verbunden sind, von denen anzunehmen ist, daß Jugendliche sie wegen mangelnden Sicherheitsbewußtseins oder mangelnder Erfahrung nicht erkennen oder nicht abwenden können“, sind verboten (Absatz 1 Nummer 3), außer soweit zur Erreichung des Ausbildungsziels erforderlich und unter Aufsicht eines Fachkundigen (Absatz 2). Ob Anschlagen im Einzelfall darunter fällt, ist eine Frage Ihrer Gefährdungsbeurteilung (unsere Lesart).',
     'Unterweisung nach ' + B12 + ' Absatz 1: vor der erstmaligen Verwendung Information und tätigkeitsbezogene Unterweisung, danach „in regelmäßigen Abständen, mindestens jedoch einmal jährlich“. „Das Datum einer jeden Unterweisung und die Namen der Unterwiesenen hat er schriftlich festzuhalten.“ Bei besonderen Gefährdungen dürfen Arbeitsmittel nur von hierzu beauftragten Beschäftigten verwendet werden (§ 12 Absatz 3). Die Jahresfrist steht hier in der Verordnung selbst, anders als bei manchen anderen Unterweisungen, für die nur DGUV Regeln eine Zahl nennen.',
     'Kranführer nach DGUV Vorschrift 52 § 29: siehe den Abschnitt zur Unfallverhütungsvorschrift. Zur Unterweisung allgemein lesen Sie ' + GUW + '.'])),

  ('Beispiel, von uns erstellt, kein amtliches Muster: Stahlbau Muster GmbH',
   p('Der Betrieb ist erfunden. Die Termine haben wir mit einem Skript berechnet (03/2026 plus 12 Monate gleich 03/2027; plus 2 Monate Nachfrist gleich 05/2027; 03/2026 plus 36 Monate gleich 03/2029; am 5. Dezember 2026 nachgerechnet).'),
   p('Die Stahlbau Muster GmbH hat einen Hallen-Brückenkran mit 5 Tonnen Tragfähigkeit (kraftbetrieben), vier Hebebänder, zwei Anschlagketten und eine Traverse. Der Kran wurde am 9. März 2026 vor der ersten Inbetriebnahme von einem Prüfsachverständigen geprüft (Tabelle 1, Brückenkrane). Daraus folgt:'),
   ul(['Brückenkran, vor der ersten Inbetriebnahme: Prüfsachverständiger, 03/2026, durchgeführt (Anhang 3 Abschnitt 1 Tabelle 1).',
     'Brückenkran, wiederkehrend: jährlich durch eine befähigte Person, fällig 03/2027; fristgerecht bis spätestens 05/2027 (Tabelle 1; § 14 Absatz 5).',
     'Hebebänder (4): Sicht- und Funktionsprüfung durch eine befähigte Person, jährlich nach Festlegung in der Gefährdungsbeurteilung, Orientierung 03/2027 (§ 3 Absatz 6, § 14 Absatz 2; DGUV Regel 109-017, 8.2, Empfehlung).',
     'Anschlagketten (2): wie die Hebebänder, zusätzlich Rissprüfung spätestens 03/2029 (3 Jahre nach 03/2026 angenommen; DGUV Regel 109-017, 8.2 Nummer 2, Empfehlung).',
     'Anschläger (3 Personen): Unterweisung mit Datum und Namen mindestens einmal jährlich (§ 12 Absatz 1).',
     'Kranführer (2): Beauftragung. Sie ist nach § 29 Absatz 1 Satz 2 der DGUV Vorschrift 52 Pflicht; schriftlich vorgeschrieben ist sie nur bei ortsveränderlichen kraftbetriebenen Kranen (Satz 3).']),
   p('Hinweise zum Beispiel: Die Frist 03/2027 für die Hebebänder und 03/2029 für die Rissprüfung der Ketten sind unsere Rechnung aus der Empfehlung der DGUV Regel. Der Betrieb legt die Fristen in seiner Gefährdungsbeurteilung so fest, dass die Mittel bis zur nächsten Prüfung sicher verwendet werden können (§ 3 Absatz 6 Satz 3), und dokumentiert sie (§ 3 Absatz 8 Satz 2 Nummer 4). Die Zweimonatsfrist nach § 14 Absatz 5 gilt für den Kran (Anhang 3), nicht ausdrücklich für Anschlagmittel nach Anhang 1; ob sie dort angewendet werden darf, ist aus dem Text nicht belegt. Der Beispielkran ist ein Brückenkran: Nach DGUV Vorschrift 52 § 26 Absatz 3 wäre eine Sachverständigenprüfung mindestens alle 4 Jahre nur für Turmdreh-, Fahrzeug-, Derrick- und Anbaukrane vorgesehen; Brückenkrane sind dort nicht genannt.')),

  ('Bußgelder und Strafen, nur wie die Texte sie nennen',
   p('BetrSichV ' + B22 + ' Absatz 1: „Ordnungswidrig im Sinne des § 25 Absatz 1 Nummer 1 des Arbeitsschutzgesetzes handelt, wer vorsätzlich oder fahrlässig“ gegen die genannten Pflichten verstößt. Für Krane und Anschlagmittel einschlägig sind:'),
   ul(['Nummer 6: Ergebnis der Gefährdungsbeurteilung nach § 3 Absatz 8 Satz 1 nicht dokumentiert.',
     'Nummer 8 (§ 4 Absatz 4): Arbeitsmittel verwendet, ohne dass die vorgeschriebenen Prüfungen durchgeführt und dokumentiert wurden.',
     'Nummer 9 (§ 5 Absatz 2): Arbeitsmittel mit Mängeln verwenden lassen.',
     'Nummern 16 und 17 (Anhang 1 Nummer 2.1): Standsicherheit, Aufstellen.',
     'Nummer 18 (Anhang 1 Nummer 2.2 Satz 1): Hinweis auf die Tragfähigkeit.',
     'Nummer 21 (Anhang 1 Nummer 2.5 Buchstabe b oder c): Lasten nicht sicher angeschlagen oder nicht gegen unbeabsichtigtes Lösen gesichert.',
     'Nummer 26: „entgegen § 12 Absatz 1 Satz 2 einen Beschäftigten nicht, nicht richtig, nicht vollständig oder nicht rechtzeitig unterweist“. Das betrifft nur die Unterweisung vor Aufnahme der Verwendung, nicht die jährliche Wiederholung nach Satz 3.',
     'Nummer 28: „entgegen § 14 Absatz 1 Satz 1 oder Absatz 4 Satz 1 ein Arbeitsmittel nicht oder nicht rechtzeitig prüfen lässt“. Das deckt Krane nach Anhang 3, nicht die wiederkehrende Prüfung von Anschlagmitteln nach § 14 Absatz 2.',
     'Nummer 29 (§ 14 Absatz 3 Satz 2): außerordentliche Prüfung.',
     'Nummer 30: „entgegen § 14 Absatz 7 Satz 1 nicht dafür sorgt, dass ein Ergebnis aufgezeichnet und aufbewahrt wird“.',
     'Nummer 31 (§ 14 Absatz 7 Satz 2): Mindestangaben der Aufzeichnung.',
     'Nummer 32 (§ 19 Absatz 1): Anzeige bei einem Arbeitsmittel nach Anhang 3 Abschnitt 1 Nummer 1.1, also bei Kranen.']),
   p('Höhe: ' + AS25 + ' Absatz 2: „in den Fällen des Absatzes 1 Nr. 1 ... mit einer Geldbuße bis zu fünftausend Euro“. Das ergibt für die genannten BetrSichV-Verstöße bis zu 5.000 Euro; § 22 Absatz 1 BetrSichV verweist selbst auf § 25 Absatz 1 Nummer 1 ArbSchG.'),
   p(O17 + ' Absatz 2: „Droht das Gesetz für vorsätzliches und fahrlässiges Handeln Geldbuße an, ohne im Höchstmaß zu unterscheiden, so kann fahrlässiges Handeln im Höchstmaß nur mit der Hälfte des angedrohten Höchstbetrages der Geldbuße geahndet werden.“ ArbSchG § 25 Absatz 2 und SGB VII § 209 Absatz 3 unterscheiden nicht; fahrlässig also höchstens 2.500 Euro beziehungsweise 5.000 Euro. Nach § 17 Absatz 4 OWiG kann das Höchstmaß überschritten werden, um den wirtschaftlichen Vorteil abzuschöpfen.'),
   p('DGUV Vorschrift 52 § 44 (gelesen): Ordnungswidrig im Sinne des § 209 Absatz 1 Nummer 1 SGB VII handelt, wer unter anderem § 25 Absatz 1, § 26 Absatz 1 bis 3 oder § 27 (Prüfbuch) zuwiderhandelt, außerdem § 28a in Verbindung mit § 29 Absatz 1 (Kranführer) und § 30 Absatz 1 bis 6 (Pflichten des Kranführers). § 26 Absatz 4 (13., 14., 16. Betriebsjahr) ist in § 44 nicht genannt. ' + S209 + ' Absatz 3: „in den Fällen des Absatzes 1 Nummer 1 bis 3a mit einer Geldbuße bis zu zehntausend Euro“. Einschränkung: Die Fassung der DGUV Vorschrift 52 Ihres Unfallversicherungsträgers ist maßgeblich; die gelesene Fassung ist die Muster-Fassung von 2000. Ob die Unfallverhütungsvorschrift neben der neueren BetrSichV in gleicher Weise angewendet wird, wurde nicht geprüft.'),
   p('Strafen: ' + B23 + ' Absatz 1: „Wer durch eine in § 22 Absatz 1 bezeichnete vorsätzliche Handlung Leben oder Gesundheit eines Beschäftigten gefährdet, ist nach § 26 Nummer 2 des Arbeitsschutzgesetzes strafbar.“ ' + AS26 + ': „Mit Freiheitsstrafe bis zu einem Jahr oder mit Geldstrafe“.'),
   p('Nicht bestätigt: Ob die Überschreitung einer selbst festgelegten Frist nach § 14 Absatz 2 (Anschlagmittel) eigenständig verfolgt wird; § 22 nennt sie nicht als Tatbestand. Tatsächlich verhängte Bußgelder und Folgen für die Unfallversicherung (Regress) sind uns nicht bekannt.')),

  ('Häufige Fehler',
   ol(['Kran jährlich geprüft, aber keine Aufzeichnung über die gesamte Verwendungsdauer aufbewahrt (Anhang 3 Nummer 3.3).',
     'Anschlagmittel ohne Prüfnachweis (§ 14 Absatz 7) oder ohne Kennzeichnung ihrer grundlegenden Eigenschaften (Anhang 1 Nummer 2.2); Angaben zur Tragfähigkeit am Einsatzort: DGUV Regel 109-017, Kapitel 3.5, als Empfehlung.',
     'Beschädigte Hebebänder oder Ketten weiterverwendet (BetrSichV § 5 Absatz 2; DGUV Regel 109-017, Kapitel 5.3 und 8, Empfehlung).',
     'Lasthaken ohne Aushängesicherung: Lasten dürfen nicht „unbeabsichtigt ausgehakt werden können“ (Anhang 1 Nummer 2.3 Buchstabe b). Die DGUV Regel 109-017 (Kapitel 6.1 Nummer 2, Empfehlung) nennt Hakenmaulsicherung oder Sicherungsklappe.',
     'Unterweisung der Anschläger nicht jährlich oder ohne Namensliste (§ 12 Absatz 1).',
     'Anschlagen durch nicht beauftragte oder unter 18-jährige Personen ohne Aufsicht (DGUV Regel 109-017, Kapitel 3.4, als Empfehlung; für Jugendliche JArbSchG § 22).',
     'Prüfung durch eine Person, für die der Arbeitgeber die Voraussetzungen nicht festgelegt hat (§ 2 Absatz 6, § 3 Absatz 6 Satz 6).',
     'Lkw-Ladekran mit mehr als 300 Kilonewtonmeter oder 15 Meter Ausleger wie ein kleiner Ladekran behandelt (Anhang 3 Nummer 1.1).',
     'Mängel am Kran im Prüfbuch nicht bestätigt (DGUV Vorschrift 52 § 27 Absatz 2).',
     'Tödlicher oder erheblicher Unfall oder Schadensfall mit Versagen von Bauteilen oder Sicherheitseinrichtungen am Kran nicht unverzüglich der Behörde angezeigt (§ 19 Absatz 1).'])),

  ('Was Sie noch prüfen sollten',
   ol(['Welche Fassung der DGUV Vorschrift 52 Ihre Berufsgenossenschaft hat und ob sie neben BetrSichV Anhang 3 Abschnitt 1 weitergilt.',
     'Die DGUV Informationen 209-013 „Anschläger“ und 209-021 „Belastungstabellen“ (Empfehlungen, kein Gesetz; nicht gelesen, Inhalt nicht bestätigt).',
     'Die Herstellerangaben zu Prüfintervallen und Ablegereife Ihrer Anschlagmittel und Krane.',
     'Ob Ihr Kran ein Fahrzeugkran, Lkw-Ladekran oder Turmdrehkran ist: Die zusätzliche Prüfung durch den Prüfsachverständigen (zum Beispiel mindestens alle 4 Betriebsjahre) hängt von der Kranart ab (Tabelle 1).',
     'Ob Sie Personen heben oder fortbewegen (Anhang 1 Nummer 2.4: besondere Maßnahmen; ein Bergungsplan wird verlangt, wenn Beschäftigte ausnahmsweise mit nicht dafür vorgesehenen Arbeitsmitteln gehoben werden).',
     'Ob Teleskopstapler oder Bagger mit Anschlagmitteln eingesetzt werden: Sie gehören nach der Begriffsbestimmung der DGUV Regel 109-017 (Empfehlung, Kapitel 2 Nummer 1 Buchstabe d und f) zum Hebezeugbetrieb, Bagger nur, soweit sie zum Heben von Einzellasten bestimmt sind und Personen beim Anschlagen mithelfen.',
     'Betriebsanweisungen für Kran und Anschlagmittel (DGUV Vorschrift 52 § 34: wenn die betrieblichen Verhältnisse oder die Arbeiten dies erfordern).',
     'Ob die Zweimonatsfrist des § 14 Absatz 5 für Anschlagmittel gilt: nicht bestätigt.',
     ])),

  ('Verwandte Seiten', ul([GAM, GGB, GUW,
     gl('gabelstapler-pruefung-flurfoerderzeuge', 'Gabelstapler und Flurförderzeuge prüfen'),
     gl('regalpruefung-lagereinrichtungen', 'Regalprüfung: Regale und Lagereinrichtungen prüfen'),
     gl('aufzugsanlagen-pruefung-betrsichv', 'Aufzugsanlagen prüfen nach Betriebssicherheitsverordnung')])),
 ],
 faq=[
  ('Muss mein Hallenkran jährlich geprüft werden?', 'Ja, bei einem kraftbetriebenen Brückenkran: wiederkehrend mindestens jährlich durch eine zur Prüfung befähigte Person; vor der ersten Inbetriebnahme durch einen Prüfsachverständigen (BetrSichV Anhang 3 Abschnitt 1 Tabelle 1, Brückenkrane). Für andere Kranarten gilt die jeweilige Zeile der Tabelle.'),
  ('Wer ist eine zur Prüfung befähigte Person?', 'Eine Person mit Berufsausbildung, Berufserfahrung und zeitnaher beruflicher Tätigkeit für die Prüfung des Arbeitsmittels; der Arbeitgeber legt die Voraussetzungen fest (§ 2 Absatz 6, § 3 Absatz 6 BetrSichV).'),
  ('Was ist ein Prüfsachverständiger?', 'Eine zur Prüfung befähigte Person, die zusätzlich Ingenieur ist oder vergleichbare Kenntnisse und Erfahrungen hat, mindestens drei Jahre Erfahrung in Konstruktion, Bau, Instandhaltung oder Prüfung von Kranen (davon ein halbes Jahr an der Prüftätigkeit eines Prüfsachverständigen beteiligt) und die erforderlichen Prüfeinrichtungen und Unterlagen (Anhang 3 Abschnitt 1 Nummer 2).'),
  ('Wie lange müssen Kranprüfungen aufbewahrt werden?', 'Über die gesamte Verwendungsdauer des Krans (Anhang 3 Abschnitt 1 Nummer 3.3).'),
  ('Gilt das auch für kleine Krane?', 'Ja, auch für handbetriebene oder teilkraftbetriebene Krane: Bis 1 Tonne Tragfähigkeit prüft vor der ersten Inbetriebnahme eine befähigte Person, darüber ein Prüfsachverständiger; wiederkehrend mindestens jährlich (Tabelle 2).'),
  ('Und mein Lkw-Ladekran?', 'Wiederkehrend mindestens jährlich durch eine befähigte Person. Bei mehr als 300 Kilonewtonmeter Lastmoment oder mehr als 15 Meter Auslegerlänge zusätzlich mindestens alle vier Betriebsjahre, im 13. Betriebsjahr und danach mindestens jährlich durch einen Prüfsachverständigen. Wird er an wechselnden Orten eingesetzt, muss am Einsatzort ein Nachweis über die letzte Prüfung vorliegen (Tabelle 1; Nummer 1.1; § 14 Absatz 7 Satz 4).'),
  ('Wie oft müssen Anschlagmittel geprüft werden?', 'Die BetrSichV verlangt für Arbeitsmittel, die Schäden verursachenden Einflüssen ausgesetzt sind, wiederkehrende Prüfungen nach den vom Arbeitgeber in der Gefährdungsbeurteilung festgelegten Fristen (§ 3 Absatz 6, § 14 Absatz 2). Die DGUV Regel 109-017 empfiehlt: längstens ein Jahr durch eine befähigte Person (Kapitel 8.2).'),
  ('Ist die Jahresfrist für Hebebänder Pflicht?', 'Als feste Frist steht sie nicht in der Verordnung. Die DGUV Regel nennt sich eine fachliche Empfehlung ohne Vermutungswirkung. Pflicht ist: Sie legen die Frist in der Gefährdungsbeurteilung so fest, dass die Mittel bis zur nächsten Prüfung sicher verwendet werden können, und dokumentieren sie (§ 3 Absatz 6 Satz 3, Absatz 8 Satz 2 Nummer 4 BetrSichV).'),
  ('Was gilt für Rundstahlketten?', 'Zusätzlich zur empfohlenen jährlichen Prüfung eine zerstörungsfreie Rissprüfung in Abständen von längstens drei Jahren (bei Hafenarbeit ein Jahr), so die DGUV Regel 109-017 (Empfehlung, Kapitel 8.2 Nummer 2).'),
  ('Muss ich Anschlagmittel vor jedem Einsatz kontrollieren?', 'Ja: Arbeitsmittel sind „vor ihrer jeweiligen Verwendung auf offensichtliche Mängel“ zu kontrollieren (§ 4 Absatz 5 Satz 3 BetrSichV). Die DGUV Regel (Empfehlung, Kapitel 5.3) ergänzt: Sind augenfällige Mängel erkennbar, nicht verwenden; bei Zweifeln der Nutzung entziehen. Beim Heben von Beschäftigten ist an jedem Arbeitstag zu kontrollieren (Anhang 1 Nummer 2.4 Buchstabe a).'),
  ('Was darf ich mit beschädigten Anschlagmitteln tun?', 'Nicht verwenden lassen, solange Mängel die sichere Verwendung beeinträchtigen (§ 5 Absatz 2 BetrSichV; ein Verstoß ist nach § 22 Absatz 1 Nummer 9 bußgeldbewehrt). Die DGUV Regel empfiehlt: vor der Wiederverwendung die Mängel beseitigen lassen (Kapitel 8).'),
  ('Was muss auf einem Anschlagmittel stehen?', 'Nach Anhang 1 Nummer 2.2 sind Lastaufnahmeeinrichtungen so zu kennzeichnen, dass ihre für eine sichere Verwendung grundlegenden Eigenschaften zu erkennen sind; den deutlich sichtbaren Hinweis auf die zulässige Tragfähigkeit verlangt die Vorschrift für Arbeitsmittel zum Heben von Lasten. Die DGUV Regel 109-017 nennt als Beispiele ein Typenschild bei Lastaufnahmemitteln, einen Metallanhänger bei Anschlagketten und ein Etikett bei textilen Anschlagmitteln (Kapitel 5.2, Empfehlung).'),
  ('Wer darf Lasten anschlagen?', 'Die DGUV Regel 109-017 (Empfehlung, nicht Gesetz) nennt: Personen ab 18, körperlich und geistig geeignet, qualifiziert mit nachgewiesener Befähigung und zuverlässig; unter 18 nur zu Ausbildungszwecken unter Anleitung und ständiger Aufsicht erfahrener Anschläger (Kapitel 3.4). Gesetzlich gilt für Jugendliche JArbSchG § 22: Arbeiten mit Unfallgefahren, die sie mangels Erfahrung nicht erkennen können, sind verboten, außer soweit zum Ausbildungsziel erforderlich und unter Aufsicht eines Fachkundigen; ob Anschlagen darunter fällt, ist eine Frage Ihrer Gefährdungsbeurteilung.'),
  ('Muss ich Anschläger schriftlich beauftragen?', 'Für Anschläger empfiehlt es die Regel (Kapitel 3.4, Empfehlung). Kranführer müssen nach DGUV Vorschrift 52 § 29 Absatz 1 beauftragt werden, bei ortsveränderlichen kraftbetriebenen Kranen schriftlich.'),
  ('Wie oft muss unterwiesen werden?', 'Vor der ersten Verwendung und danach „in regelmäßigen Abständen, mindestens jedoch einmal jährlich“, mit Datum und Namen schriftlich (§ 12 Absatz 1 BetrSichV).'),
  ('Was ist ein Prüfbuch?', 'DGUV Vorschrift 52 § 27 verlangt die Eintragung der Prüfergebnisse in ein Prüfbuch und die Bestätigung der Abstellung von Mängeln. Die BetrSichV nennt Aufzeichnungen mit Art und Umfang der Prüfung, Ergebnis, Name und Unterschrift (§ 14 Absatz 7). Ob beides in einer Form geführt werden kann, ist offen.'),
  ('Gilt die Zweimonatsfrist für die Prüfung?', 'Für Arbeitsmittel nach Anhang 2 Abschnitt 2 bis 4 und Anhang 3, zu denen Krane gehören: Eine wiederkehrende Prüfung gilt als fristgerecht, wenn sie spätestens zwei Monate nach dem Fälligkeitstermin erfolgt (§ 14 Absatz 5). Für Anschlagmittel ist das nicht bestätigt.'),
  ('Darf ein Kran bei Mängeln weiter betrieben werden?', 'Nach DGUV Vorschrift 52 § 27 Absatz 2 ist der Kran bei Bedenken gegen den Weiterbetrieb außer Betrieb zu setzen, bis Mängel behoben und Nachprüfungen durchgeführt sind.'),
  ('Was kostet es, wenn ich nicht prüfen lasse?', 'Beim Kran bis zu 5.000 Euro nach BetrSichV § 22 Absatz 1 Nummer 28 in Verbindung mit ArbSchG § 25 (fahrlässig höchstens die Hälfte, § 17 Absatz 2 OWiG). Bei Anschlagmitteln nennt Nummer 28 die wiederkehrende Prüfung nicht; bußgeldbewehrt ist aber, sie ohne durchgeführte und dokumentierte Prüfung zu verwenden (Nummer 8) oder mit Mängeln verwenden zu lassen (Nummer 9). Für Verstöße gegen DGUV Vorschrift 52 § 26 Absatz 1 bis 3 und § 27 bis zu 10.000 Euro nach SGB VII § 209 (prüfen Sie, welche Fassung der Vorschrift für Sie gilt).'),
  ('Was kostet Quickler?', PRICE),
 ])

# Das Problem / So löst Quickler das (17 Dec 2026)
solve(GUIDE,
 ptitle='Kranprüfung mit fester Frist, Anschlagmittel mit einer Frist, die Sie selbst festlegen',
 ptext='Krane werden wiederkehrend „mindestens jährlich durch eine zur Prüfung befähigte Person“ geprüft, und Aufzeichnungen sind „über die gesamte Verwendungsdauer des Arbeitsmittels aufzubewahren“ (Anhang 3 Abschnitt 1). Für Anschlagmittel nennt die Verordnung keine feste Jahresfrist; der Arbeitgeber legt sie fest, und die DGUV Regel 109-017 empfiehlt längstens ein Jahr, ohne Gesetz zu sein. Kranart, Prüfperson und Frist sind je Gerät verschieden.',
 stitle='Sichtkontrolle und Prüfdaten je Kran und Anschlagmittel festhalten',
 s1='Bauen Sie den Check aus Ihrer Liste der Krane und Anschlagmittel. Die Fragen: Kranart aus Tabelle 1 oder 2, Datum der letzten wiederkehrenden Prüfung, wer geprüft hat, Anschlagmittel mit Kennung, offensichtliche Mängel vor der Verwendung.',
 s2='Senden Sie den Check an die Person, die den Kran bedient oder die Anschlagmittel ausgibt, und lassen Sie ihn sich an den Tagen wiederholen, die Sie wählen, zum Beispiel vor Schichtbeginn.',
 s3='Die Person fotografiert Haken, Kette oder Hebeband und sagt per Sprachnachricht, was beschädigt aussieht.',
 s4='Je Kran und je Anschlagmittel stehen Prüfdatum und Prüfperson mit dem Foto da, dazu wer es wann geschickt hat. Ein Mangel kommt nach Ihrer Regel auf die Liste zu erledigen. Die Aufzeichnungen zum Kran halten Sie im Protokoll beisammen.',
 s5='Teilen Sie den Link, den jeder ohne Login öffnen kann, oder laden Sie die Kontrollen als Tabelle herunter.',
 closing='Es prüft keinen Kran und kein Anschlagmittel, ordnet keine Kranart zu und spricht nicht für die Behörde.',
)
