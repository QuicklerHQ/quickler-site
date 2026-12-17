# German guide: Prüfung elektrischer Anlagen und Betriebsmittel nach DGUV Vorschrift 3 (5 Dec 2026).
# Sources: country-notes/de-dguv-v3-elektrische-anlagen.md (reviewed, change log de-l1-review-dguv_v3.md).
# Tables 1A to 1C checked against the Durchführungsanweisungen (April 1997, Nachdruck Januar 2005, p022924).
from country_guides_de_common import base, PRICE, gl, il, gii, ol, ul, p, a, solve

V3 = a('https://publikationen.dguv.de/regelwerk/dguv-vorschriften/1052/elektrische-anlagen-und-betriebsmittel', 'DGUV Vorschrift 3')
V4 = a('https://publikationen.dguv.de/regelwerk/dguv-vorschriften/1457/elektrische-anlagen-und-betriebsmittel', 'DGUV Vorschrift 4')
DA = a('https://publikationen.dguv.de/regelwerk/dguv-vorschriften/5278/elektrische-anlagen-und-betriebsmittel-durchfuehrungsanweisung', 'Durchführungsanweisungen zur DGUV Vorschrift 3')
I071 = a('https://publikationen.dguv.de/regelwerk/dguv-informationen/787/wiederkehrende-pruefungen-elektrischer-anlagen-und-betriebsmittel-organisation-durch-den-unternehme', 'DGUV Information 203-071')
I070 = a('https://publikationen.dguv.de/regelwerk/dguv-informationen/246/wiederkehrende-pruefungen-ortsveraenderlicher-elektrischer-betriebsmittel-fachwissen-fuer-pruefpersone', 'DGUV Information 203-070')
V1 = a('https://publikationen.dguv.de/regelwerk/dguv-vorschriften/2909/dguv-vorschrift-1', 'DGUV Vorschrift 1')
B2 = gii('betrsichv_2015/__2.html', 'BetrSichV § 2')
B3 = gii('betrsichv_2015/__3.html', 'BetrSichV § 3')
B4 = gii('betrsichv_2015/__4.html', 'BetrSichV § 4')
B14 = gii('betrsichv_2015/__14.html', 'BetrSichV § 14')
B22 = gii('betrsichv_2015/__22.html', 'BetrSichV § 22')
B23 = gii('betrsichv_2015/__23.html', 'BetrSichV § 23')
BA3 = gii('betrsichv_2015/anhang_3.html', 'BetrSichV Anhang 3')
AS22 = gii('arbschg/__22.html', 'ArbSchG § 22')
AS25 = gii('arbschg/__25.html', 'ArbSchG § 25')
AS26 = gii('arbschg/__26.html', 'ArbSchG § 26')
S19 = gii('sgb_7/__19.html', 'SGB VII § 19')
S209 = gii('sgb_7/__209.html', 'SGB VII § 209')

ORTSV = gl('ortsveraenderliche-elektrische-geraete-pruefen', 'unseren Leitfaden zu ortsveränderlichen elektrischen Geräten')
GBU = gl('gefaehrdungsbeurteilung', 'unseren Leitfaden zur Gefährdungsbeurteilung')

def q(*src): return p('Quellen: ' + '; '.join(src) + '.')

GUIDE = base('dguv-v3-pruefung-elektrische-anlagen',
 title='DGUV V3 Prüfung: Fristen, Prüfer und Protokoll für elektrische Anlagen | Quickler',
 desc='Was DGUV Vorschrift 3 und die Betriebssicherheitsverordnung zur Prüfung elektrischer Anlagen und Betriebsmittel verlangen: Prüffristen aus den Tabellen 1A bis 1C, Fehlerquote, wer prüfen darf, was ins Protokoll gehört und welche Bußgelder drohen. Mit Rechenbeispiel, Checkliste und 24 Fragen.',
 h1='Elektrische Anlagen und Betriebsmittel prüfen nach DGUV Vorschrift 3: Fristen, Prüfer, Protokoll.',
 lede='Jeder Betrieb, der Strom nutzt, muss seine elektrischen Anlagen und Geräte prüfen lassen: vor der ersten Inbetriebnahme, nach Reparaturen und danach in regelmäßigen Abständen. So steht es in § 5 der DGUV Vorschrift 3 und, mit eigenen Pflichten, in der Betriebssicherheitsverordnung. Feste Fristen nennt die Vorschrift nicht. Die Tabellen in den Durchführungsanweisungen geben Werte vor, an denen sich fast alle orientieren, und genau die zeigen wir hier, Zeile für Zeile aus dem amtlichen Text. Dazu: wer prüfen darf, wie die Fehlerquote funktioniert, was im Protokoll stehen muss, wie lange Sie es aufbewahren und was ein Verstoß kosten kann. Dies ist ein praktischer Leitfaden, keine Rechtsberatung.',
 take=[
  'Erfassen Sie alles, was mit Strom läuft: die feste Installation, Maschinen, Geräte, Verlängerungsleitungen, auch gemietete, geliehene und geduldete private Geräte der Beschäftigten.',
  'Legen Sie in der Gefährdungsbeurteilung für jede Gruppe fest, wie oft und in welchem Umfang geprüft wird (BetrSichV § 3 Abs. 6 und 8). Die Tabellen 1A und 1B der Durchführungsanweisungen sind der Ausgangspunkt, keine Garantie.',
  'Beauftragen Sie eine Elektrofachkraft als zur Prüfung befähigte Person. Unterwiesene Personen ohne Elektroausbildung prüfen nicht eigenverantwortlich.',
  'Lassen Sie jedes Ergebnis aufzeichnen: Art und Umfang der Prüfung, Ergebnis, Name und Unterschrift der Prüfperson. Aufbewahren mindestens bis zur nächsten Prüfung, besser länger.',
  'Nehmen Sie Geräte mit Mangel sofort aus dem Verkehr, kennzeichnen Sie sie als unsicher und lassen Sie den Mangel unverzüglich beheben.',
  'Werten Sie die Fehlerquote einmal im Jahr je Bereich aus, aussortierte Geräte eingerechnet, und passen Sie die Fristen an. Mit Quickler erledigen Sie den Rundgang per WhatsApp oder Telegram und bekommen das Protokoll in Ihrem eigenen Format.'],
 panels=[
  ('Was die Vorschrift verlangt', p(
    'Die ' + V3 + ' heißt "Elektrische Anlagen und Betriebsmittel" und ist eine Unfallverhütungsvorschrift (Fassung vom 1. Januar 1997, früher BGV A3). Die Prüfpflicht steht in § 5 Absatz 1: Der Unternehmer hat dafür zu sorgen, dass die elektrischen Anlagen und Betriebsmittel auf ihren ordnungsgemäßen Zustand geprüft werden'),
    ol(['"vor der ersten Inbetriebnahme und nach einer Änderung oder Instandsetzung vor der Wiederinbetriebnahme durch eine Elektrofachkraft oder unter Leitung und Aufsicht einer Elektrofachkraft und"',
      '"in bestimmten Zeitabständen."']),
    p('Gleich danach: "Die Fristen sind so zu bemessen, dass entstehende Mängel, mit denen gerechnet werden muss, rechtzeitig festgestellt werden." Eine Zahl steht in der Vorschrift nicht.'),
    ul(['<strong>§ 5 Abs. 2:</strong> Bei der Prüfung sind die elektrotechnischen Regeln zu beachten (in der Praxis die VDE-Bestimmungen).',
      '<strong>§ 5 Abs. 3:</strong> Auf Verlangen der Berufsgenossenschaft ist ein Prüfbuch mit bestimmten Eintragungen zu führen.',
      '<strong>§ 5 Abs. 4:</strong> Die Prüfung vor der ersten Inbetriebnahme entfällt, wenn Hersteller oder Errichter bestätigen, dass die Anlagen und Betriebsmittel der Vorschrift entsprechen.',
      '<strong>§ 3 Abs. 1:</strong> Errichten, ändern und instand halten darf nur eine Elektrofachkraft oder jemand unter ihrer Leitung und Aufsicht.',
      '<strong>§ 3 Abs. 2:</strong> Ein festgestellter Mangel ist unverzüglich zu beheben. Besteht bis dahin dringende Gefahr, darf die Anlage oder das Gerät nicht verwendet werden.']),
    p('<strong>Die Betriebssicherheitsverordnung kommt dazu.</strong> Sie gilt für alle Arbeitsmittel, also auch für elektrische. Der Arbeitgeber legt in der Gefährdungsbeurteilung Art und Umfang der Prüfungen und die Fristen fest (' + B3 + ' Abs. 6), lässt Arbeitsmittel, die schädigenden Einflüssen ausgesetzt sind, wiederkehrend von einer zur Prüfung befähigten Person prüfen (' + B14 + ' Abs. 2) und lässt das Ergebnis aufzeichnen (§ 14 Abs. 7). Vor jeder Verwendung sind Arbeitsmittel auf offensichtliche Mängel zu kontrollieren (' + B4 + ' Abs. 5).',
      '<strong>Was heißt "elektrisches Betriebsmittel"?</strong> Nach § 2 Abs. 1 alle Gegenstände, die dem Anwenden elektrischer Energie oder dem Übertragen und Verarbeiten von Informationen dienen. Also praktisch alles mit Stecker oder Anschluss: Bohrmaschine, Wasserkocher, Laptop-Netzteil, Leuchte, Verlängerungsleitung, Maschine, Verteilung. Elektrische Anlagen entstehen durch den Zusammenschluss solcher Betriebsmittel.'),
    q(V3, DA, B3, B4, B14)),
  ('Wer verantwortlich ist', ul([
    '<strong>Der Unternehmer, also der Arbeitgeber.</strong> Er trägt nach ' + I071 + ' "die Gesamtverantwortung, also auch die für den Arbeitsschutz". Er muss nicht selbst prüfen, aber dafür sorgen, dass geprüft wird.',
    '<strong>Aufgaben übertragen geht, die Verantwortung bleibt.</strong> Nach § 13 der ' + V1 + ' kann der Unternehmer zuverlässige und fachkundige Personen schriftlich beauftragen. Die Beauftragung legt Verantwortungsbereich und Befugnisse fest und wird vom Beauftragten unterschrieben. An der Gesamtverantwortung ändert das nichts.',
    '<strong>Die Prüfperson</strong> legt Art und Umfang der Prüfung fest, bewertet das Ergebnis und ist dabei fachlich nicht an Weisungen gebunden (' + B14 + ' Abs. 6).',
    '<strong>Die Beschäftigten</strong> kontrollieren Geräte vor der Benutzung auf sichtbare Schäden und drücken die Prüftaste der Fehlerstrom-Schutzschalter, wenn der Arbeitgeber das so organisiert hat.']),
    p('<strong>Welche Geräte zählen?</strong> Die DGUV Information 203-071 nennt Betriebsmittel im Eigentum des Unternehmens, angemietete und geliehene, und ausdrücklich auch "die an der Arbeitsstelle/im Unternehmen geduldeten Privatgeräte der Beschäftigten, wie z. B. Kaffeemaschinen, Wasserkocher oder Rundfunkgeräte".',
      '<strong>DGUV Vorschrift 3 oder 4?</strong> Unter beiden Nummern steht dieselbe Überschrift, und die DGUV-Informationen sprechen von "DGUV Vorschrift 3 und 4". Welche bei Ihnen gilt, hängt von Ihrem Unfallversicherungsträger ab. Die DGUV schreibt dazu: "Die für Sie gültige Vorschrift erhalten Sie bei Ihrem zuständigen Unfallversicherungsträger." Fragen Sie im Zweifel bei Ihrer Berufsgenossenschaft oder Unfallkasse nach.'),
    q(I071, V1, V3, V4, B14)),
  ('Wann geprüft wird', ul([
    '<strong>Vor der ersten Inbetriebnahme.</strong> Bei einer neuen Installation bestätigt das in der Regel der Errichter, also der Elektrobetrieb, der sie gebaut hat. Die Durchführungsanweisung sagt, diese Bestätigung kann "in der Regel nur vom Errichter abgegeben werden". Bei neuen anschlussfertigen Geräten genügt die Lieferbestätigung, etwa eine Konformitätserklärung. Eine Sichtprüfung auf Transportschäden empfiehlt die DGUV Information 203-071 trotzdem immer. Das CE-Kennzeichen ist laut DGUV "kein Prüfzeichen für Sicherheit und Qualität".',
    '<strong>Nach Änderung oder Instandsetzung,</strong> bevor das Gerät oder die Anlage wieder in Betrieb geht. Wer einen Stecker tauscht oder das Gehäuse öffnet, hat eine prüfpflichtige Instandsetzung durchgeführt (203-071, Anhang A).',
    '<strong>Wiederkehrend</strong> nach den Fristen, die Sie in der Gefährdungsbeurteilung festgelegt haben.',
    '<strong>Außerordentlich</strong> nach Ereignissen, die die Sicherheit beeinträchtigen können, "insbesondere Unfälle, längere Zeiträume der Nichtverwendung der Arbeitsmittel oder Naturereignisse" (' + B14 + ' Abs. 3). Denken Sie an Wasserschaden, Brand, Sturz vom Gerüst oder ein Gerät, das zwei Jahre im Keller lag.',
    '<strong>Vor jeder Benutzung</strong> eine Kontrolle auf offensichtliche Mängel durch den Benutzer (' + B4 + ' Abs. 5). Das ist keine Prüfung durch die Elektrofachkraft, aber Pflicht.']),
    p('<strong>Keine Zwei-Monats-Toleranz.</strong> § 14 Abs. 5 BetrSichV lässt eine Prüfung bis zu zwei Monate nach dem Fälligkeitstermin noch als fristgerecht gelten. Das gilt laut Satz 7 aber nur für Arbeitsmittel nach Anhang 2 Abschnitt 2 bis 4 und ' + BA3 + ': Aufzugsanlagen, explosionsgefährdete Bereiche, Druckanlagen, Krane, Flüssiggasanlagen und Veranstaltungstechnik. Für die normale Elektroanlage und die Geräte in Büro und Werkstatt gilt Ihr festgelegter Termin.'),
    q(V3, DA, I071, B4, B14, BA3)),
  ('Die Prüffristen: Tabellen 1A bis 1C', p(
    'Die ' + DA + ' (April 1997, Nachdruck Januar 2005) enthalten zu § 5 drei Tabellen. Sie gelten, "wenn die elektrischen Anlagen und Betriebsmittel normalen Beanspruchungen durch Umgebungstemperatur, Staub, Feuchtigkeit oder dergleichen ausgesetzt sind". Die DGUV Information 203-071 nennt sie "Richtwerte für normale Betriebs- und Umgebungsbedingungen" mit "orientierendem Charakter", warnt "Prüffristen sind keine Wunschfristen!" und verlangt: Abweichungen von den Richtwerten sind zu begründen.',
    '<strong>Tabelle 1A: ortsfeste Anlagen und Betriebsmittel</strong> (fest installiert oder so schwer, dass man sie nicht leicht bewegt):'),
    ul(['Elektrische Anlagen und ortsfeste Betriebsmittel: <strong>4 Jahre</strong>, Prüfung auf ordnungsgemäßen Zustand, durch eine Elektrofachkraft.',
      'Dasselbe in "Betriebsstätten, Räumen und Anlagen besonderer Art" (DIN VDE 0100 Gruppe 700): <strong>1 Jahr</strong>, Elektrofachkraft.',
      'Schutzmaßnahmen mit Fehlerstrom-Schutzeinrichtungen in nichtstationären Anlagen (etwa auf Baustellen): <strong>1 Monat</strong>, Prüfung auf Wirksamkeit, durch eine Elektrofachkraft oder eine elektrotechnisch unterwiesene Person mit geeigneten Mess- und Prüfgeräten.',
      'Fehlerstrom-, Differenzstrom- und Fehlerspannungs-Schutzschalter: in stationären Anlagen <strong>6 Monate</strong>, in nichtstationären Anlagen <strong>arbeitstäglich</strong>, Prüfung auf einwandfreie Funktion durch Drücken der Prüftaste, durch den Benutzer.']),
    p('Stationär sind nach der Durchführungsanweisung Anlagen, die mit ihrer Umgebung fest verbunden sind, "z. B. Installationen in Gebäuden, Baustellenwagen, Containern und auf Fahrzeugen". Nichtstationär sind Anlagen, die nach dem Einsatz abgebaut und anderswo wieder aufgebaut werden, etwa auf Bau- und Montagestellen.',
      'Ortsfeste Anlagen, die von Elektrofachkräften ständig instand gehalten und im laufenden Betrieb messtechnisch überwacht werden (zum Beispiel durch Überwachen des Isolationswiderstands), gelten als "ständig überwacht"; dann ist die Forderung auch so erfüllt. Für Geräte der Tabellen 1B und 1C gilt das nicht.',
      '<strong>Tabelle 1B: ortsveränderliche Betriebsmittel</strong> (soweit benutzt), dazu Verlängerungs- und Geräteanschlussleitungen mit Steckvorrichtungen, Anschlussleitungen mit Stecker und bewegliche Leitungen mit Stecker und Festanschluss:'),
    ul(['Richtwert: <strong>6 Monate, auf Baustellen 3 Monate</strong>.',
      '"Wird bei den Prüfungen eine Fehlerquote &lt; 2 % erreicht, kann die Prüffrist entsprechend verlängert werden."',
      'Maximalwerte: auf Baustellen, in Fertigungsstätten und Werkstätten oder unter ähnlichen Bedingungen <strong>ein Jahr</strong>, in Büros oder unter ähnlichen Bedingungen <strong>zwei Jahre</strong>.',
      'Prüfer: Elektrofachkraft, "bei Verwendung geeigneter Mess- und Prüfgeräte auch elektrotechnisch unterwiesene Person".']),
    p('Wichtig: Die zwei Jahre im Büro sind die Obergrenze, nicht der Startwert. Auch im Büro beginnt die Tabelle bei 6 Monaten. Länger wird es nur, wenn Ihre Prüfergebnisse eine niedrige Fehlerquote belegen. Mehr zur Praxis bei Geräten steht in ' + ORTSV + '.',
      '<strong>Tabelle 1C: Schutz- und Hilfsmittel</strong> für Arbeiten in elektrischen Anlagen, vor allem für Elektrobetriebe:'),
    ul(['Isolierende Schutzbekleidung: vor jeder Benutzung auf augenfällige Mängel durch den Benutzer; dazu alle 12 Monate, isolierende Handschuhe alle 6 Monate, auf Einhaltung der Grenzwerte durch eine Elektrofachkraft.',
      'Isolierte Werkzeuge, Kabelschneidgeräte, isolierende Schutzvorrichtungen, Betätigungs- und Erdungsstangen: vor jeder Benutzung auf äußerlich erkennbare Schäden durch den Benutzer.',
      'Spannungsprüfer und Phasenvergleicher: vor jeder Benutzung auf Funktion durch den Benutzer; für Nennspannungen über 1 kV zusätzlich alle 6 Jahre auf Einhaltung der Grenzwerte durch eine Elektrofachkraft.']),
    p('<strong>Andere Vorschriften können kürzere Fristen setzen.</strong> Die DGUV Information 203-071 nennt Prüfverordnungen der Bundesländer und Regelungen der Sachversicherer, und Bereiche wie Versammlungsstätten, Krankenhäuser, Beherbergungsstätten, medizinisch genutzte Bereiche und explosionsgefährdete Bereiche. Schauen Sie dort gesondert nach.'),
    q(DA, I071)),
  ('Die Fehlerquote richtig rechnen', p(
    'Die Durchführungsanweisung misst an der Fehlerquote, ob Ihre Fristen für ortsveränderliche Geräte reichen: dem Anteil der Geräte mit Abweichungen von den Grenzwerten in einem Betriebsbereich. "Beträgt die Fehlerquote höchstens 2 %, kann die Prüffrist als ausreichend angesehen werden." Unter 2 % dürfen Sie verlängern, bis zum Maximalwert.',
    'Die DGUV Information 203-071 definiert sie als "das prozentuale Verhältnis auftretender Mängel innerhalb einer gegebenen Anzahl von Prüfungen in einem betrachteten Bereich", mit vergleichbaren Bedingungen, zum Beispiel Baustelle, Werkstatt, Verwaltung. Rechnen Sie also je Bereich, nicht über den ganzen Betrieb.',
    '<strong>Der häufigste Rechenfehler:</strong> Geräte mit Gehäusebruch oder beschädigter Leitung werden gleich entsorgt oder in die Reparatur gegeben und tauchen in der Statistik nicht auf. Die DGUV sagt dazu (203-071, Abschnitt 7.1): Geräte, die die Sichtprüfung nicht bestanden haben, "müssen deshalb bei der Ermittlung der Fehlerquote berücksichtigt werden". Sonst sieht die Quote besser aus, als sie ist, und die Frist wird zu lang.'),
    q(DA, I071)),
  ('Beispiel: ein kleiner Elektrobetrieb rechnet seine Fristen', p(
    '<em>Der Betrieb und alle Zahlen sind erfunden.</em> "Elektro Beispiel" hat fünf Beschäftigte, eine Werkstatt mit Büro, zwei Fahrzeuge und Baustellen. Der Meister ist Elektrofachkraft, hat mehr als ein Jahr Berufserfahrung und prüft regelmäßig. Er ist damit zur Prüfung befähigte Person.',
    '<strong>Die feste Installation.</strong> Tabelle 1A nennt 4 Jahre. Die letzte Prüfung war im März 2025, nach Tabelle wäre also März 2029 fällig. In der Werkstatt fällt aber viel Staub an, das ist keine normale Beanspruchung. Der Betrieb legt in der Gefährdungsbeurteilung 3 Jahre fest, die nächste Prüfung ist im März 2028, und er schreibt die Begründung dazu.',
    '<strong>Die Fehlerstrom-Schutzschalter.</strong> In Werkstatt und Fahrzeugen (stationär) drücken die Beschäftigten alle 6 Monate die Prüftaste. Am Baustromverteiler auf der Baustelle (nichtstationär) arbeitstäglich, und einmal im Monat misst der Meister die Wirksamkeit.',
    '<strong>Die Geräte.</strong> 96 Stück: 40 auf Baustellen, 30 in der Werkstatt, 26 im Büro. Mit den Richtwerten aus Tabelle 1B (Baustelle 3 Monate, Werkstatt und Büro 6 Monate) sind das im Jahr 40 x 4 = 160, 30 x 2 = 60 und 26 x 2 = 52 Prüfungen, zusammen 272.',
    '<strong>Die Fehlerquote.</strong> In der Werkstatt wurden 140 Prüfungen ausgewertet. Zwei Geräte fielen beim Messen durch, ein drittes war schon vorher wegen Gehäusebruchs aussortiert worden. Alle drei zählen: 3 von 140 sind 2,14 %. Das liegt über 2 %. Die Frist darf nicht verlängert werden, und der Betrieb prüft, ob 6 Monate überhaupt reichen. Hätte er das aussortierte Gerät weggelassen, wären es 2 von 140 gewesen, also 1,43 %, und er hätte zu Unrecht verlängert.',
    '<strong>Was eine gute Quote wert ist.</strong> Lägen alle drei Bereiche dauerhaft unter 2 % und ginge der Betrieb mit Begründung auf die Maximalwerte (Baustelle und Werkstatt 1 Jahr, Büro 2 Jahre), wären es 40 + 30 + 13 = 83 Prüfungen im Jahr statt 272.',
    '<strong>Die Unterlagen.</strong> Für jedes Gerät ein Protokoll mit Inventarnummer, Datum, Prüfanlass, Normengrundlage, Ergebnis, nächstem Termin, Prüfperson, Messgerät und Unterschrift. Dazu eine Plakette mit dem nächsten Termin und einmal im Jahr die Auswertung je Bereich.'),
    q(DA, I071, B3, B14)),
  ('Wer prüfen darf', p(
    '<strong>Elektrofachkraft</strong> ist nach § 2 Abs. 3 DGUV Vorschrift 3, wer "aufgrund seiner fachlichen Ausbildung, Kenntnisse und Erfahrungen sowie Kenntnis der einschlägigen Bestimmungen die ihm übertragenen Arbeiten beurteilen und mögliche Gefahren erkennen kann". Nachgewiesen wird das laut Durchführungsanweisung "im Regelfall" durch eine abgeschlossene Ausbildung, zum Beispiel als Elektroingenieur, Elektrotechniker, Elektromeister oder Elektrogeselle. Auch eine mehrjährige Tätigkeit mit Ausbildung in Theorie und Praxis kann reichen, nach Überprüfung durch eine Elektrofachkraft und mit dokumentiertem Nachweis.',
    '<strong>Zur Prüfung befähigte Person</strong> ist nach ' + B2 + ' Abs. 6, wer "durch ihre Berufsausbildung, ihre Berufserfahrung und ihre zeitnahe berufliche Tätigkeit über die erforderlichen Kenntnisse zur Prüfung von Arbeitsmitteln verfügt". Für elektrische Betriebsmittel heißt das nach der DGUV Information 203-071: "eine Elektrofachkraft, die durch ihre elektrotechnische Fachausbildung, mindestens einjährige Berufserfahrung und ihre zeitnahe berufliche Tätigkeit über die für die jeweilige Prüftätigkeit erforderlichen Fachkenntnisse verfügt". Welche Voraussetzungen Ihre Prüfperson erfüllen muss, legen Sie in der Gefährdungsbeurteilung fest (' + B3 + ' Abs. 6).',
    '<strong>Elektrotechnisch unterwiesene Personen</strong> sind von einer Elektrofachkraft für bestimmte Aufgaben unterrichtet und eingewiesen worden. Hier widersprechen sich die Texte ein Stück weit. Die Durchführungsanweisungen von 1997 erlauben ihnen das Prüfen mit geeigneten Mess- und Prüfgeräten unter Leitung und Aufsicht einer Elektrofachkraft, bei ortsveränderlichen Geräten sogar die Verantwortung. Die neuere DGUV Information 203-071 (2020) sagt dagegen, unterwiesene Personen und Elektrofachkräfte für festgelegte Tätigkeiten erfüllen nicht die Anforderungen, "um wiederkehrende Prüfungen von elektrischen Anlagen und Betriebsmitteln eigenverantwortlich durchführen zu können". Sie dürfen die Prüfperson im Prüfteam unterstützen. Unser Rat: Beauftragen Sie für die eigenverantwortliche Prüfung eine Elektrofachkraft.',
    '<strong>Elektrofachkraft für festgelegte Tätigkeiten</strong>: eine Zusatzqualifikation für gleichartige, wiederkehrende Arbeiten, die der Unternehmer in einer Arbeitsanweisung beschreibt, nur bis 1000 V Wechsel- oder 1500 V Gleichspannung und grundsätzlich nur im freigeschalteten Zustand. Die Ausbildung kann "über mehrere Monate" dauern.',
    '<strong>Einen amtlichen Prüferschein</strong> sehen die DGUV-Texte nicht vor. Der Unternehmer prüft die Qualifikation selbst, zum Beispiel anhand von Nachweisen, und lässt sie sich bei externen Dienstleistern vor der Auftragsvergabe bestätigen (203-071, Anhang D). Für Versammlungsstätten nach Baurecht oder für Prüfungen nach VdS-Richtlinien können weitergehende Anforderungen gelten.'),
    q(V3, DA, I071, B2, B3)),
  ('Was zur Prüfung gehört', p(
    'Nach der DGUV Information 203-071 hat jede Prüfung drei Schritte:'),
    ol(['<strong>Besichtigen</strong>, immer zuerst: Leitung, Stecker, Gehäuse, Abdeckungen, Aufschriften. "Die Praxis zeigt, dass bereits durch eine sorgfältige Sichtprüfung der größte Teil der Mängel festgestellt werden kann."',
      '<strong>Messen</strong>, unter anderem die Durchgängigkeit der Schutzleiterverbindungen und den Isolationswiderstand, mit Messgeräten nach der passenden Norm, zum Beispiel DIN EN 61557 (VDE 0413).',
      '<strong>Erproben</strong>, zum Beispiel Not-Halt oder Not-Aus, Verriegelungen, Prüftaste des Fehlerstrom-Schutzschalters, Rechtsdrehfeld an Steckdosen.']),
    p('Fehlen die Ergebnisse früherer Prüfungen mit Messwerten, muss die nächste Prüfung "in der Regel dem Umfang der Erstprüfung" entsprechen (203-071, Anhang A). Heben Sie deshalb Errichterbescheinigung, Protokolle mit Messwerten und Schaltpläne auf.',
      '<strong>Auch die Prüfung selbst braucht eine Gefährdungsbeurteilung.</strong> "Ohne eine Gefährdungsbeurteilung zur Prüftätigkeit darf nicht geprüft werden!" (203-071, Kapitel 4). Prüft jemand allein, sorgen Sie für technische und organisatorische Maßnahmen, damit im Notfall Hilfe kommt. Die DGUV stellt Muster unter www.dguv.de mit dem Webcode d138299 bereit.'),
    q(I071)),
  ('Was ins Protokoll gehört', p(
    'Die Betriebssicherheitsverordnung verlangt in ' + B14 + ' Abs. 7 eine Aufzeichnung mit mindestens:'),
    ol(['Art der Prüfung,', 'Prüfumfang,', 'Ergebnis der Prüfung,',
      'Name und Unterschrift der zur Prüfung befähigten Person; bei ausschließlich elektronisch übermittelten Dokumenten eine elektronische Signatur.']),
    p('Die DGUV Information 203-071 empfiehlt darüber hinaus: eindeutige Identifikation (Typ, Hersteller, Inventarnummer, Barcode), Datum und Normengrundlage, Prüfanlass (Erstprüfung, Wiederholungsprüfung, nach Instandsetzung), Prüffrist, Prüfteam und das verwendete Messgerät. Messwerte aufzuschreiben ist "sinnvoll", weil Sie so Veränderungen erkennen.',
      'Werden Geräte an wechselnden Orten eingesetzt, etwa auf Baustellen oder beim Kunden, muss am Einsatzort ein Nachweis über die letzte Prüfung vorliegen (§ 14 Abs. 7). Auf Verlangen der Berufsgenossenschaft führen Sie außerdem ein Prüfbuch (§ 5 Abs. 3 DGUV Vorschrift 3).',
      '<strong>Brauche ich eine Prüfplakette?</strong> "Das generelle Anbringen von Prüfplaketten wird in den Regelwerken nicht verlangt" (203-071, Kapitel 8). Für Geräte an wechselnden Orten sieht die TRBS 1201 laut DGUV die Plakette als eine Möglichkeit für den Nachweis vor. Empfehlenswert ist sie immer, denn so sieht jeder Benutzer den nächsten Termin. Eine Plakette ersetzt aber kein Protokoll.'),
    q(B14, I071, V3)),
  ('Aufbewahrung', p(
    'Gesetzlich gilt: aufbewahren "mindestens bis zur nächsten Prüfung" (' + B14 + ' Abs. 7). Elektronisch ist ausdrücklich erlaubt.',
    'Die DGUV rät zu mehr: "Durch ein längerfristiges Aufbewahren der Messwerte lassen sich Veränderungen des Zustandes der elektrischen Anlage bzw. des Betriebsmittels darstellen und Prüffristen bestätigen oder korrigieren" (203-071). Wer alte Protokolle wegwirft, kann die Fehlerquote nicht belegen und zahlt bei der nächsten Anlagenprüfung unter Umständen den Umfang einer Erstprüfung. Die Gefährdungsbeurteilung mit den festgelegten Fristen bewahren Sie auf, solange sie gilt, und vermerken jede Überprüfung mit Datum (' + B3 + ' Abs. 7).'),
    q(B14, B3, I071)),
  ('Kleine Betriebe', ul([
    '<strong>Es gibt keine Ausnahme nach Betriebsgröße.</strong> Weder DGUV Vorschrift 3 noch §§ 3 und 14 BetrSichV nehmen kleine Betriebe aus. Der Ein-Personen-Betrieb mit einer Aushilfe hat dieselbe Prüfpflicht wie der Konzern.',
    '<strong>Spielraum haben Sie bei den Fristen</strong> (über die Gefährdungsbeurteilung, mit Begründung) und bei der Form: Eine einfache Gerätekartei oder Tabelle genügt.',
    '<strong>Ohne eigene Elektrofachkraft</strong> beauftragen Sie einen Elektrobetrieb oder Prüfdienstleister. Die DGUV Information 203-071 (Anhang D) rät: Befähigung der Prüfperson vor der Auftragsvergabe bestätigen lassen, Bestandslisten aktuell halten, Gerätegruppen mit vergleichbarem Prüfaufwand bilden (zum Beispiel Verlängerungsleitungen, Handwerkzeuge, Handleuchten), Angebote auf vergleichbaren Prüfumfang prüfen.',
    '<strong>Die Verantwortung bleibt bei Ihnen,</strong> auch wenn ein Dienstleister prüft: Sie wählen ihn aus, kontrollieren das Ergebnis und sorgen dafür, dass Mängel behoben werden.',
    '<strong>In gemieteten Räumen</strong> regelt meist der Mietvertrag, wer sich um die feste Installation kümmert. Ihre eigenen, gemieteten und geliehenen Geräte prüfen in jedem Fall Sie.']),
    q(V3, B3, B14, I071)),
  ('Wer kontrolliert', ul([
    '<strong>Die Arbeitsschutzbehörde des Landes</strong> (je nach Land unterschiedlich benannt, zum Beispiel Gewerbeaufsicht oder Amt für Arbeitsschutz) überwacht die Betriebssicherheitsverordnung. Sie darf Auskünfte und Unterlagen verlangen, Betriebsräume betreten, Arbeitsmittel prüfen und Anordnungen treffen (' + AS22 + ').',
    '<strong>Ihre Berufsgenossenschaft oder Unfallkasse</strong> überwacht die Unfallverhütungsvorschriften. Ihre Aufsichtspersonen dürfen den Betrieb betreten, besichtigen, prüfen und Anordnungen treffen (' + S19 + '). Bußgelder wegen Verstößen gegen die DGUV Vorschrift 3 verhängt der Unfallversicherungsträger selbst (§ 210 SGB VII).']),
    p('Vorzeigen sollten Sie können: die Gefährdungsbeurteilung mit Prüfarten, Fristen und Anforderungen an die Prüfperson, die Prüfprotokolle, den Qualifikationsnachweis der Prüfperson, gegebenenfalls das Prüfbuch, die Nachweise am Einsatzort, die Kennzeichnung durchgefallener Geräte sowie Errichterbescheinigung und Schaltpläne der Anlage.'),
    q(AS22, S19, B3, B14)),
  ('Bußgelder und Strafen', p(
    '<strong>DGUV Vorschrift 3.</strong> § 9 der Vorschrift lautet: "Ordnungswidrig im Sinne des § 209 Abs. 1 Nr. 1 Siebtes Buch Sozialgesetzbuch (SGB VII) handelt, wer vorsätzlich oder fahrlässig den Vorschriften der § 3, § 5 Abs. 1 bis 3, §§ 6, 7 zuwiderhandelt." Dazu gehören also die unterlassene Prüfung, das fehlende Prüfbuch auf Verlangen und der nicht behobene Mangel. Nach ' + S209 + ' Abs. 3 beträgt die Geldbuße bis zu 10.000 Euro. Ebenso hoch ist der Rahmen, wenn Sie eine vollziehbare Anordnung der Aufsichtsperson nicht befolgen.',
    '<strong>Betriebssicherheitsverordnung.</strong> ' + B22 + ' Abs. 1 listet die Verstöße, die als Ordnungswidrigkeit nach § 25 Abs. 1 Nr. 1 ArbSchG gelten. Für dieses Thema sind das vor allem:'),
    ul(['Gefährdung nicht, nicht richtig oder nicht rechtzeitig beurteilt (Nr. 1), Ergebnis nicht oder nicht rechtzeitig dokumentiert (Nr. 6),',
      'Arbeitsmittel verwendet, obwohl die Voraussetzungen nach § 4 Abs. 1 fehlen (Nr. 7),',
      'nicht dafür gesorgt, dass prüfpflichtige Arbeitsmittel nur verwendet werden, wenn die Prüfungen durchgeführt und dokumentiert wurden (Nr. 8),',
      'Prüfung vor der erstmaligen Verwendung montageabhängiger Arbeitsmittel nicht oder nicht rechtzeitig (Nr. 28), außerordentliche Prüfung nach einem besonderen Ereignis versäumt (Nr. 29),',
      'Prüfergebnis nicht aufgezeichnet und aufbewahrt (Nr. 30) oder ohne die Mindestangaben (Nr. 31).']),
    p('Der Rahmen nach ' + AS25 + ' Abs. 2: bis zu 5.000 Euro. Wer als Arbeitgeber eine vollziehbare Anordnung der Behörde nicht befolgt, riskiert bis zu 30.000 Euro.',
      '<strong>Strafbar</strong> wird es nach ' + B23 + ' Abs. 1 und ' + AS26 + ' Nr. 2, wenn jemand durch einen vorsätzlichen Verstoß aus § 22 Abs. 1 Leben oder Gesundheit eines Beschäftigten gefährdet: Freiheitsstrafe bis zu einem Jahr oder Geldstrafe.',
      'Das sind Höchstbeträge. Wie viel im Einzelfall verhängt wird und welche Folgen ein Unfall für Versicherung und Regress hat, regeln die Gesetze nicht in festen Zahlen.'),
    q(V3, S209, B22, AS25, B23, AS26)),
  ('Häufige Fehler', ol([
    'Die Tabellenwerte werden als feste gesetzliche Fristen behandelt oder ungeprüft übernommen, obwohl Staub, Nässe oder harter Einsatz kürzere Fristen verlangen.',
    'Die zwei Jahre für Büros werden als Startwert genommen. Der Richtwert ist 6 Monate.',
    'Die Fehlerquote wird ohne die gleich aussortierten Geräte gerechnet.',
    'Es klebt eine Plakette, aber es gibt kein Protokoll.',
    'Eine unterwiesene Person ohne Elektroausbildung prüft allein und eigenverantwortlich.',
    'Für die Prüftätigkeit selbst gibt es keine Gefährdungsbeurteilung, und bei Alleinarbeit ist nicht geregelt, wie Hilfe kommt.',
    'Ein Gerät mit neuem Stecker geht ohne Prüfung zurück in den Betrieb.',
    'Private Wasserkocher, Radios und Ladegeräte der Beschäftigten werden vergessen, ebenso gemietete und geliehene Geräte.',
    'Ein Mangel wird festgestellt, das Gerät bleibt trotzdem im Einsatz.',
    'Alte Protokolle werden weggeworfen. Ohne Messwerte wird die nächste Anlagenprüfung so aufwendig wie eine Erstprüfung.',
    'Räume besonderer Art (DIN VDE 0100 Gruppe 700) werden mit 4 statt mit 1 Jahr geprüft.',
    'Die Prüftaste der Fehlerstrom-Schutzschalter wird nie gedrückt.',
    'Man verlässt sich auf die Zwei-Monats-Toleranz aus § 14 Abs. 5 BetrSichV, die für normale Elektrogeräte nicht gilt.']),
    q(DA, I071, B14)),
  ('Form und Vorlage', p(
    'Eine bestimmte Form schreiben weder die DGUV Vorschrift 3 noch die Betriebssicherheitsverordnung vor. Die DGUV Information 203-071 nennt Prüfprotokoll oder Prüfbericht, Prüfbuch, Gerätekartei, Anlagenordner und Datenbank. Papier, Tabelle oder Software: Entscheidend sind die Mindestangaben aus § 14 Abs. 7, die Unterschrift oder elektronische Signatur der Prüfperson und dass Sie die Unterlagen schnell finden.',
    'Die Prüffristen selbst gehören in die Dokumentation der Gefährdungsbeurteilung (' + B3 + ' Abs. 8 Nr. 4). Die DGUV erlaubt, sie in getrennten Dokumenten wie Prüflisten zu führen.'),
    q(B3, B14, I071)),
  ('Die Checkliste für den Rundgang', p('<strong>Vor dem Rundgang</strong>'),
    ol(['Bereich, Standort und Datum notiert?', 'Anlass: Erstprüfung, wiederkehrende Prüfung, nach Änderung oder Reparatur, nach besonderem Ereignis?',
      'Prüfperson benannt und als zur Prüfung befähigte Person beauftragt, Qualifikation belegt?',
      'Gefährdungsbeurteilung für die Prüftätigkeit vorhanden, Hilfe bei Alleinarbeit geregelt?',
      'Bestandsliste aktuell, auch Privatgeräte, gemietete und geliehene Geräte?']),
    p('<strong>Je Gerät oder Anlagenteil</strong>'),
    ol(['Bezeichnung, Hersteller, Inventarnummer, Standort?', 'Ortsfest oder ortsveränderlich, Einsatzbereich Büro, Werkstatt oder Baustelle?',
      'Schutzklasse?', 'Frühere Protokolle und Unterlagen vorhanden?',
      'Besichtigen: Leitung, Stecker, Gehäuse, Abdeckungen, Aufschriften in Ordnung?',
      'Messen: Schutzleiter, Isolationswiderstand und weitere Werte je nach Gerät, mit welchem Messgerät?',
      'Erproben: Prüftaste Fehlerstrom-Schutzschalter, Not-Halt, Drehfeld?',
      'Ergebnis: bestanden, Mangel oder unsicher, und welche Maßnahme?',
      'Nächster Prüftermin und Prüfgrundlage?', 'Plakette angebracht?', 'Unterschrift oder elektronische Signatur der Prüfperson?'], start=6),
    p('<strong>Laufend im Betrieb</strong>'),
    ol(['Prüftaste der Fehlerstrom-Schutzschalter gedrückt (6 Monate stationär, arbeitstäglich auf der Baustelle)?',
      'Sichtkontrolle vor jeder Benutzung organisiert und unterwiesen?',
      'Durchgefallene Geräte als unsicher gekennzeichnet und weggeschlossen?'], start=17),
    p('<strong>Auswertung</strong>'),
    ol(['Prüfungen und Mängel je Bereich gezählt, aussortierte Geräte eingerechnet?',
      'Fehlerquote über oder unter 2 %, Frist halten, verkürzen oder verlängern, Begründung notiert?',
      'Jeder Mangel: wer behebt ihn, bis wann, erledigt am?',
      'Gefährdungsbeurteilung angepasst?'], start=20),
    p('Diese Fragen können Sie als Check in Quickler anlegen. Jeder Mangel landet dann mit Foto auf der Liste "Zu erledigen".'),
    q(DA, I071, B4, B14)),
  ('Verwandte Regeln', ul([
    '<strong>Ortsveränderliche Geräte:</strong> Ablauf, Messwerte und Prüfgrundlagen in ' + ORTSV + '. Fachwissen für Prüfpersonen in der ' + I070 + '.',
    '<strong>Gefährdungsbeurteilung:</strong> ArbSchG § 5 und BetrSichV § 3, siehe ' + GBU + '.',
    '<strong>Betriebssicherheitsverordnung:</strong> § 4 (Grundpflichten), § 10 (Instandhaltung), § 12 (Unterweisung), § 14 (Prüfung).',
    '<strong>VDE-Normen</strong>, wie sie die DGUV nennt: DIN VDE 0100-600 (Prüfungen beim Errichten), DIN VDE 0105-100 (Betrieb elektrischer Anlagen), VDE 0701-0702 (als Prüfgrundlage für Geräte genannt), DIN EN 61557 (VDE 0413) für die Messgeräte.',
    '<strong>Weitere DGUV Informationen:</strong> 203-005 (ortsveränderliche Betriebsmittel nach Einsatzbedingungen, Kennzeichnung K1 und K2) und 203-006 (Bau- und Montagestellen).',
    '<strong>Pflichtenübertragung:</strong> § 13 DGUV Vorschrift 1.',
    '<strong>Landesrecht und Versicherer:</strong> Prüfverordnungen der Länder für Sonderbauten und die Bedingungen Ihres Sachversicherers können eigene Fristen setzen.',
    '<strong>Gefahrstoffe:</strong> ' + gl('gefaehrdungsbeurteilung-gefahrstoffe-sicherheitsdatenblatt') + ' und ' + gl('gefahrstoffverzeichnis') + '.']),
    q(I071, I070, B3, B14, V1)),
  ('Den Rundgang mit dem Telefon und Quickler machen', p(
    'Das Mühsame an der Prüfung ist selten das Messen, sondern das Aufschreiben: Gerät für Gerät Inventarnummer, Ergebnis und Mangel notieren und abends alles ins Protokoll übertragen. Mit Quickler geht die Person, die den Rundgang macht, durch Werkstatt, Büro und Lager und beantwortet die Fragen des Checks per WhatsApp oder Telegram, mit Sprachnachricht, Text und Fotos von Typenschild, Plakette oder Schaden.',
    'Quickler sortiert jede Antwort an die richtige Stelle und erstellt das Protokoll in Ihrem eigenen Format, als PDF oder Word. Was nicht gesagt wurde, erfindet Quickler nicht. Jeder Mangel kommt mit Foto auf die Liste "Zu erledigen". Eine neue App braucht niemand, WhatsApp oder Telegram ist schon auf dem Telefon.',
    'Die Messungen und die Bewertung bleiben Sache der Elektrofachkraft. Quickler ersetzt weder sie noch Ihre Fachkraft für Arbeitssicherheit.',
    PRICE)),
  ('Was Quickler nicht tut', p(
    'Quickler misst nicht, prüft keine Geräte und bewertet nicht, ob ein Gerät sicher ist. Quickler legt keine Prüffristen fest und ist keine zur Prüfung befähigte Person. Die Entscheidungen und die Verantwortung bleiben bei Ihrem Betrieb und Ihrer Elektrofachkraft. Quickler erspart Ihnen das Abtippen dessen, was beim Rundgang schon gesagt und fotografiert wurde.')),
 ],
 faq=[
  ('Muss ich meine Elektrik wirklich prüfen lassen?', 'Ja. Nach § 5 Abs. 1 DGUV Vorschrift 3 müssen elektrische Anlagen und Betriebsmittel vor der ersten Inbetriebnahme, nach Änderung oder Instandsetzung und in bestimmten Zeitabständen geprüft werden. Die Betriebssicherheitsverordnung verlangt zusätzlich, Prüfungen und Fristen in der Gefährdungsbeurteilung festzulegen (§ 3 Abs. 6).'),
  ('Wie oft muss die feste Elektroanlage geprüft werden?', 'Tabelle 1A der Durchführungsanweisungen nennt 4 Jahre für elektrische Anlagen und ortsfeste Betriebsmittel und 1 Jahr in Betriebsstätten, Räumen und Anlagen besonderer Art (DIN VDE 0100 Gruppe 700). Bei Staub, Nässe oder starker Beanspruchung legen Sie kürzere Fristen fest.'),
  ('Wie oft müssen Bohrmaschine, Wasserkocher und Verlängerungskabel geprüft werden?', 'Tabelle 1B nennt als Richtwert 6 Monate, auf Baustellen 3 Monate. Liegt die Fehlerquote unter 2 %, dürfen Sie verlängern, höchstens auf 1 Jahr (Baustellen, Fertigungsstätten, Werkstätten) oder 2 Jahre (Büros). Ausführlich in unserem Leitfaden zu ortsveränderlichen Geräten.'),
  ('Sind die Fristen aus den Tabellen Pflicht?', 'Die Vorschrift selbst nennt keine Zahl. Die Tabellen gelten für normale Bedingungen; die DGUV nennt sie Richtwerte mit orientierendem Charakter. Weichen Sie ab, begründen Sie das in der Gefährdungsbeurteilung. Wer die Werte ungeprüft übernimmt, obwohl die Bedingungen härter sind, riskiert, dass Mängel zu spät auffallen. Genau das soll § 5 verhindern.'),
  ('Darf ich Büro-Geräte gleich alle zwei Jahre prüfen?', 'Nicht ohne Weiteres. Zwei Jahre ist der Maximalwert für Büros. Der Richtwert ist auch dort 6 Monate. Verlängern dürfen Sie, wenn Ihre Prüfergebnisse eine Fehlerquote unter 2 % zeigen, und das dokumentieren Sie.'),
  ('Was ist die Fehlerquote?', 'Der Anteil der Geräte mit Mängeln an allen Prüfungen in einem Bereich mit vergleichbaren Bedingungen, etwa Baustelle, Werkstatt oder Verwaltung. Geräte, die schon bei der Sichtprüfung aussortiert wurden, zählen mit (DGUV Information 203-071, Abschnitt 7.1).'),
  ('Wer darf die Prüfung durchführen?', 'Eine Elektrofachkraft, die nach der Betriebssicherheitsverordnung als zur Prüfung befähigte Person beauftragt ist: elektrotechnische Ausbildung, mindestens ein Jahr Berufserfahrung und zeitnahe Tätigkeit in dem Bereich (DGUV Information 203-071).'),
  ('Darf ein Mitarbeiter ohne Elektroausbildung mit einem Prüfgerät prüfen?', 'Nur als elektrotechnisch unterwiesene Person und nicht eigenverantwortlich. Die Durchführungsanweisungen von 1997 erlauben das Prüfen mit geeigneten Geräten unter Leitung und Aufsicht einer Elektrofachkraft. Die neuere DGUV Information 203-071 sieht unterwiesene Personen nur als Unterstützung im Prüfteam. Sicher sind Sie mit einer Elektrofachkraft.'),
  ('Darf ich als Inhaber selbst prüfen?', 'Wenn Sie Elektrofachkraft sind und die Anforderungen an eine zur Prüfung befähigte Person erfüllen, ja. Ohne elektrotechnische Ausbildung nicht. Dann beauftragen Sie einen Elektrobetrieb oder Prüfdienstleister.'),
  ('Brauche ich eine Prüfplakette?', 'Nein, generell verlangt kein Regelwerk eine Plakette (DGUV Information 203-071, Kapitel 8). Für Geräte an wechselnden Orten verlangt die BetrSichV aber einen Nachweis der letzten Prüfung am Einsatzort (§ 14 Abs. 7). Eine Plakette ist dafür praktisch und hilft jedem Benutzer, ersetzt aber nicht das Protokoll.'),
  ('Was muss im Prüfprotokoll stehen?', 'Mindestens Art der Prüfung, Prüfumfang, Ergebnis sowie Name und Unterschrift der Prüfperson (§ 14 Abs. 7 BetrSichV). Die DGUV empfiehlt zusätzlich Gerätekennung, Datum, Normengrundlage, Prüfanlass, nächste Frist, Prüfteam und Messgerät.'),
  ('Wie lange muss ich Prüfprotokolle aufbewahren?', 'Gesetzlich mindestens bis zur nächsten Prüfung (§ 14 Abs. 7 BetrSichV). Die DGUV empfiehlt längeres Aufbewahren, weil Sie nur so Veränderungen und Ihre Fehlerquote belegen können.'),
  ('Darf das Protokoll digital sein?', 'Ja. Aufzeichnungen dürfen elektronisch aufbewahrt werden. Wird ein Dokument ausschließlich elektronisch übermittelt, braucht es statt der Unterschrift eine elektronische Signatur der Prüfperson (§ 14 Abs. 7 BetrSichV).'),
  ('Müssen auch private Geräte der Beschäftigten geprüft werden?', 'Ja, wenn sie im Betrieb geduldet werden. Die DGUV Information 203-071 nennt ausdrücklich Kaffeemaschinen, Wasserkocher und Rundfunkgeräte der Beschäftigten.'),
  ('Gilt das für gemietete und geliehene Geräte?', 'Ja. Die DGUV Information 203-071 erfasst Betriebsmittel im Eigentum des Unternehmens ebenso wie angemietete und geliehene.'),
  ('Müssen neue Geräte vor dem ersten Einsatz geprüft werden?', 'Die Prüfung vor der ersten Inbetriebnahme entfällt, wenn Hersteller oder Errichter bestätigen, dass die Geräte den Bestimmungen entsprechen (§ 5 Abs. 4 DGUV Vorschrift 3). Eine Sichtprüfung auf Transportschäden empfiehlt die DGUV trotzdem immer. Das CE-Kennzeichen allein ist kein Prüfzeichen.'),
  ('Was gilt nach einer Reparatur?', 'Vor der Wiederinbetriebnahme wird geprüft (§ 5 Abs. 1 Nr. 1). Auch ein neuer Stecker oder ein geöffnetes Gehäuse gilt als prüfpflichtige Instandsetzung (DGUV Information 203-071, Anhang A).'),
  ('Was passiert, wenn ein Gerät durchfällt?', 'Der Mangel ist unverzüglich zu beheben. Besteht bis dahin dringende Gefahr, darf das Gerät nicht verwendet werden (§ 3 Abs. 2 DGUV Vorschrift 3). Die DGUV rät, es deutlich als unsicher zu kennzeichnen und aus dem Verkehr zu ziehen.'),
  ('Wie oft muss ich die Prüftaste am FI-Schalter drücken?', 'In stationären Anlagen, also Gebäuden, Containern, Fahrzeugen, alle 6 Monate. In nichtstationären Anlagen wie auf Baustellen arbeitstäglich. Das macht der Benutzer (Tabelle 1A der Durchführungsanweisungen).'),
  ('Gilt die Zwei-Monats-Toleranz der Betriebssicherheitsverordnung auch hier?', 'Nein. Sie gilt nach § 14 Abs. 5 Satz 7 BetrSichV nur für Aufzugsanlagen, explosionsgefährdete Bereiche, Druckanlagen, Krane, Flüssiggasanlagen und Veranstaltungstechnik. Für normale Elektroanlagen und Geräte gilt Ihr festgelegter Termin.'),
  ('Muss ich ein Prüfbuch führen?', 'Nur wenn die Berufsgenossenschaft es verlangt (§ 5 Abs. 3 DGUV Vorschrift 3). Die Protokolle nach § 14 Abs. 7 BetrSichV brauchen Sie in jedem Fall.'),
  ('Gilt das auch für kleine Betriebe?', 'Ja. Es gibt keine Ausnahme nach Betriebsgröße. Spielraum haben Sie nur bei den Fristen, mit Begründung in der Gefährdungsbeurteilung, und bei der Form der Dokumentation.'),
  ('Wie hoch ist das Bußgeld, wenn ich nicht prüfen lasse?', 'Verstöße gegen § 3 und § 5 Abs. 1 bis 3 DGUV Vorschrift 3 können mit bis zu 10.000 Euro geahndet werden (§ 209 SGB VII). Die in § 22 BetrSichV genannten Verstöße, etwa ungeprüfte Arbeitsmittel weiter verwenden zu lassen (Nr. 8), kosten bis zu 5.000 Euro (§ 25 ArbSchG). Wer dabei vorsätzlich Leben oder Gesundheit eines Beschäftigten gefährdet, macht sich strafbar.'),
  ('Was kostet Quickler?', PRICE),
 ])

# Das Problem / So löst Quickler das (17 Dec 2026)
solve(GUIDE,
 ptitle='Keine feste Frist in der Vorschrift, aber ein Prüfdatum für jedes Betriebsmittel',
 ptext='Die DGUV Vorschrift 3 verlangt die Prüfung der elektrischen Anlagen und Betriebsmittel „vor der ersten Inbetriebnahme“ und „in bestimmten Zeitabständen“. Eine Zahl steht in § 5 nicht; die Fristen sind so zu bemessen, dass „entstehende Mängel, mit denen gerechnet werden muss, rechtzeitig festgestellt werden“. Maschinen, Installation und Verlängerungsleitungen haben damit jeweils ein eigenes Datum, und auf Verlangen der Berufsgenossenschaft ist ein Prüfbuch zu führen (§ 5 Absatz 3).',
 stitle='Prüfdatum, Ergebnis und Prüfperson je Anlage und Gerätegruppe festhalten',
 s1='Bauen Sie den Check aus Ihrem letzten Prüfbericht der Elektrofachkraft. Die Fragen je Anlage oder Gerätegruppe: Standort, Art und Umfang der Prüfung, Prüfdatum, Ergebnis, Name der Prüfperson, Mangel vorhanden, Gerät aus dem Verkehr genommen.',
 s2='Senden Sie den Check an die Elektrofachkraft oder an die Person, die die Prüfung begleitet, und lassen Sie ihn sich in dem Abstand wiederholen, den Sie in der Gefährdungsbeurteilung für die Gruppe festgelegt haben.',
 s3='Die Person schickt ein Foto des Prüfaufklebers oder des Typenschilds und sagt per Sprachnachricht, was gemessen oder gesehen wurde.',
 s4='Je Anlage steht das Prüfdatum mit dem Foto da, dazu Ergebnis, Prüfperson und wer es wann geschickt hat. Ein Mangel kommt nach Ihrer Regel mit einem Satz aus der Sprachnachricht auf die Liste zu erledigen. So haben Sie beisammen, was in ein Prüfbuch gehört; ob Ihre Berufsgenossenschaft es in dieser Form will, klären Sie dort.',
 s5='Teilen Sie den Link, den jeder ohne Login öffnen kann, oder laden Sie die Ergebnisse als Tabelle oder PDF herunter.',
 closing='Es prüft keine Anlage, legt keine Fristen fest und spricht nicht für die Berufsgenossenschaft.',
)
