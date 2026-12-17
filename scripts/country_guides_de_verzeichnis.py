# German guide: Gefahrstoffverzeichnis nach § 6 Absatz 12 GefStoffV (5 Dec 2026).
# Reviewed notes: areas/website/country-notes/de-gefahrstoffverzeichnis.md, review log de-l1-review-verzeichnis.md.
# All paragraph references checked on gesetze-im-internet.de on 5 Dec 2026 (GefStoffV last changed 19.11.2026).
from country_guides_de_common import base, PRICE, gl, gii, ol, ul, p, a, solve

G6 = gii('gefstoffv_2010/__6.html', '§ 6 GefStoffV')
G6_12 = gii('gefstoffv_2010/__6.html', '§ 6 Absatz 12 GefStoffV')
G1 = gii('gefstoffv_2010/__1.html', '§ 1 GefStoffV')
G2 = gii('gefstoffv_2010/__2.html', '§ 2 GefStoffV')
G7 = gii('gefstoffv_2010/__7.html', '§ 7 GefStoffV')
G8 = gii('gefstoffv_2010/__8.html', '§ 8 GefStoffV')
G10A = gii('gefstoffv_2010/__10a.html', '§ 10a GefStoffV')
G14 = gii('gefstoffv_2010/__14.html', '§ 14 GefStoffV')
G20 = gii('gefstoffv_2010/__20.html', '§ 20 GefStoffV')
G22 = gii('gefstoffv_2010/__22.html', '§ 22 GefStoffV')
C21 = gii('chemg/__21.html', '§ 21 Chemikaliengesetz')
C26 = gii('chemg/__26.html', '§ 26 Chemikaliengesetz')
C27 = gii('chemg/__27.html', '§ 27 Chemikaliengesetz')
C23 = gii('chemg/__23.html', '§ 23 Chemikaliengesetz')
G18 = gii('gefstoffv_2010/__18.html', '§ 18 GefStoffV')
ASIG = gii('asig/__1.html', '§ 1 Arbeitssicherheitsgesetz')
OW17 = gii('owig_1968/__17.html', '§ 17 Gesetz über Ordnungswidrigkeiten')
AS2 = gii('arbschg/__2.html', '§ 2 Arbeitsschutzgesetz')
AS21 = gii('arbschg/__21.html', '§ 21 Arbeitsschutzgesetz')
AS22 = gii('arbschg/__22.html', '§ 22 Arbeitsschutzgesetz')
SGB17 = gii('sgb_7/__17.html', '§ 17 SGB VII')
SDB = a('https://eur-lex.europa.eu/legal-content/DE/TXT/HTML/?uri=CELEX:32020R0878', 'Verordnung (EU) 2020/878, Aufbau des Sicherheitsdatenblatts')
BGBAU = a('https://www.bgbau.de/themen/sicherheit-und-gesundheit/gefahrstoffe/uebergeordnete-gefahrstoffthemen/gefaehrdungsbeurteilung-gefahrstoffe', 'BG BAU, Gefährdungsbeurteilung Gefahrstoffe')
DGUV = a('https://www.dguv.de/de/praevention/themen-a-z/gefahrstoffe/index.jsp', 'DGUV, Gefahrstoffe')
GB_GS = gl('gefaehrdungsbeurteilung-gefahrstoffe-sicherheitsdatenblatt', 'unseren Leitfaden zur Gefährdungsbeurteilung für Gefahrstoffe')
GB = gl('gefaehrdungsbeurteilung', 'unseren Leitfaden zur Gefährdungsbeurteilung nach Arbeitsschutzgesetz')

def q(label): return 'Quellen: ' + label + '.'

GUIDE = base('gefahrstoffverzeichnis',
 title='Gefahrstoffverzeichnis: Pflichtangaben, Ausnahmen, Vorlage | Quickler',
 desc='Was nach § 6 Absatz 12 Gefahrstoffverordnung im Gefahrstoffverzeichnis stehen muss, wann die Ausnahme bei geringer Gefährdung greift, wer Zugang hat, wie Sie es pflegen und was ein fehlendes Verzeichnis kostet. Mit Beispiel, Vorlage, Checkliste und 25 Fragen.',
 h1='Das Gefahrstoffverzeichnis: was hineingehört, wer es führen muss und wie Sie es aktuell halten.',
 lede='Arbeiten Ihre Leute mit Reinigungsmitteln, Klebern, Lacken, Lösungsmitteln, Montageschaum oder Kraftstoff, oder entsteht bei der Arbeit Staub oder Rauch? Dann verlangt die Gefahrstoffverordnung ein Verzeichnis der im Betrieb verwendeten Gefahrstoffe, mit fünf Mindestangaben pro Produkt. Hier lesen Sie, was genau hineingehört, wann Sie es nicht brauchen, wer es einsehen darf, wie Sie es pflegen und was die Behörde bei einem fehlenden Verzeichnis verhängen kann. Mit den Paragraphen, einem durchgerechneten Beispiel und einer Vorlage. Dies ist ein praktischer Leitfaden, keine Rechtsberatung.',
 take=[
  'Gehen Sie Werkstatt, Lager, Fahrzeuge und Baustellen ab und schreiben Sie jedes Produkt auf, das ein Gefahrstoff ist, auch umgefüllte und selbst angemischte Mittel.',
  'Tragen Sie pro Gefahrstoff die fünf Pflichtangaben ein: Bezeichnung, Einstufung, Mengenbereich, Arbeitsbereiche und einen Verweis auf das Sicherheitsdatenblatt (§ 6 Absatz 12 GefStoffV).',
  'Legen Sie fest, welche Mengenbereiche Sie verwenden, und schreiben Sie die Einteilung als Legende über die Liste.',
  'Sorgen Sie dafür, dass alle betroffenen Beschäftigten und der Betriebsrat Bezeichnung, Einstufung, Arbeitsbereiche und Datenblatt-Verweis einsehen können.',
  'Nehmen Sie jedes neue Produkt vor dem ersten Einsatz auf, streichen Sie, was nicht mehr verwendet wird, und sehen Sie die Liste mindestens einmal im Jahr durch.',
  'Machen Sie den Rundgang mit dem Telefon: Mit Quickler beantworten Sie die Fragen per WhatsApp oder Telegram und bekommen das Protokoll in Ihrem eigenen Format.'],
 panels=[
  ('Was die Verordnung verlangt', p(
    'Die Pflicht steht in ' + G6_12 + '. Satz 1 lautet: "Der Arbeitgeber hat ein Verzeichnis der im Betrieb verwendeten Gefahrstoffe zu führen." Nach Satz 2 muss das Verzeichnis "mindestens folgende Angaben enthalten":'),
    ol(['Bezeichnung des Gefahrstoffs,', 'Einstufung des Gefahrstoffs oder Angaben zu den gefährlichen Eigenschaften,', 'Angaben zu den im Betrieb verwendeten Mengenbereichen,',
        'Bezeichnung der Arbeitsbereiche, in denen Beschäftigte gegenüber dem Gefahrstoff exponiert sein können, und', 'einen Verweis auf die entsprechenden Sicherheitsdatenblätter.']),
    p('<strong>Satz 3, die Ausnahme:</strong> "Die Sätze 1 und 2 gelten nicht, wenn nur Tätigkeiten mit geringer Gefährdung nach Absatz 13 ausgeübt werden."',
      '<strong>Satz 4, der Zugang:</strong> Die Angaben nach Nummer 1, 2, 4 und 5 "müssen allen betroffenen Beschäftigten und ihrer Vertretung zugänglich sein".',
      '<strong>Was ist ein Gefahrstoff?</strong> Nach ' + G2 + ', Absatz 1: gefährliche Stoffe und Gemische; explosionsfähige Stoffe, Gemische und Erzeugnisse; Stoffe, Gemische und Erzeugnisse, aus denen bei der Herstellung oder Verwendung solche Stoffe entstehen oder freigesetzt werden; Stoffe und Gemische, die wegen ihrer Eigenschaften und der Art, wie sie am Arbeitsplatz verwendet werden, die Gesundheit und Sicherheit der Beschäftigten gefährden können; und alle Stoffe mit Arbeitsplatzgrenzwert. Im Alltag sind das zum Beispiel Reinigungs- und Desinfektionsmittel, Lacke, Kleber, Dichtstoffe, Montageschaum, Flussmittel, Lösungsmittel, Öle und Kraftstoffe, aber auch Staub sowie Schweiß- und Lötrauch.',
      '<strong>Das Verzeichnis gehört zur Gefährdungsbeurteilung.</strong> Es steht im selben Paragraphen, und seine Angaben kommen zum großen Teil aus ihr. Wie Sie die Gefährdungsbeurteilung für Gefahrstoffe machen, lesen Sie in ' + GB_GS + '.',
      q(G6 + '; ' + G2))),
  ('Wer ein Gefahrstoffverzeichnis führen muss', ul([
    '<strong>Jeder Arbeitgeber, dessen Beschäftigte mit Gefahrstoffen arbeiten.</strong> Eine Mindestzahl an Beschäftigten oder Produkten nennt die Verordnung nicht. Auch der Handwerksbetrieb mit zwei Gesellen, die Arztpraxis und das Reinigungsunternehmen fallen darunter.',
    '<strong>Beschäftigte</strong> sind unter anderem Arbeitnehmerinnen und Arbeitnehmer und die zu ihrer Berufsbildung Beschäftigten, also auch Auszubildende (' + AS2 + ', Absatz 2). Aushilfen und Minijobber sind Arbeitnehmer. Den Beschäftigten gleichgestellt sind nach ' + G2 + ', Absatz 7 auch Heimarbeiter, Schülerinnen und Schüler sowie Studierende, die mit Gefahrstoffen arbeiten.',
    '<strong>Soloselbstständige.</strong> ' + G2 + ', Absatz 7 stellt den Unternehmer ohne Beschäftigte dem Arbeitgeber gleich, und nach ' + G1 + ', Absatz 3 gilt der Teil mit § 6 auch, wenn durch seine Tätigkeiten andere Personen gefährdet sein können. Wer allein beim Kunden arbeitet, ist mit einem Verzeichnis auf der sicheren Seite. Wie weit die Pflicht im Einzelfall reicht, sagt der Text nicht ausdrücklich; fragen Sie im Zweifel Ihre Behörde.',
    '<strong>Private Haushalte</strong> sind von der Verordnung ausgenommen (' + G1 + ', Absatz 4).',
    '<strong>Die Ausnahme:</strong> Sie brauchen kein Verzeichnis, wenn in Ihrem Betrieb nur Tätigkeiten mit geringer Gefährdung ausgeübt werden. Dazu mehr im Abschnitt über die geringe Gefährdung.']),
    p(q(G6 + '; ' + G1 + '; ' + G2 + '; ' + AS2))),
  ('Wann und wie oft', ul([
    '<strong>Laufend.</strong> Die Verordnung sagt "führen", nicht "einmal erstellen". Das Verzeichnis muss also jederzeit zeigen, welche Gefahrstoffe tatsächlich im Betrieb verwendet werden. Eine feste Frist (monatlich, jährlich) nennt sie nicht.',
    '<strong>Vor dem ersten Einsatz.</strong> Eine Tätigkeit mit Gefahrstoffen darf erst beginnen, wenn die Gefährdungsbeurteilung gemacht ist und die Schutzmaßnahmen stehen (' + G7 + ', Absatz 1). Die Gefährdungsbeurteilung ist "unabhängig von der Zahl der Beschäftigten erstmals vor Aufnahme der Tätigkeit zu dokumentieren" (§ 6 Absatz 8). Nehmen Sie ein neues Produkt deshalb gleich mit ins Verzeichnis auf.',
    '<strong>Bei Veränderungen.</strong> Die Gefährdungsbeurteilung ist regelmäßig zu überprüfen und umgehend zu aktualisieren, wenn maßgebliche Veränderungen oder neue Informationen es erfordern (§ 6 Absatz 10). Ein neues Produkt, ein neues Sicherheitsdatenblatt oder ein neuer Arbeitsbereich ist so eine Veränderung, auch für das Verzeichnis.',
    '<strong>Einmal im Jahr durchsehen.</strong> Das schreibt die Verordnung für das Verzeichnis nicht vor, ist aber praktisch: Die Unterweisung zu Gefahrstoffen muss ohnehin mindestens jährlich stattfinden (' + G14 + ', Absatz 2). Gehen Sie dabei die Liste durch, streichen Sie, was nicht mehr verwendet wird, und prüfen Sie die Fassungsdaten der Sicherheitsdatenblätter.']),
    p(q(G6 + '; ' + G7 + '; ' + G14))),
  ('Die fünf Pflichtangaben im Einzelnen', ol([
    '<strong>Bezeichnung des Gefahrstoffs.</strong> Der Handelsname, wie er auf dem Etikett steht, bei reinen Stoffen auch der Stoffname. Den Hersteller oder Lieferanten dazuzuschreiben hilft, das Produkt wiederzufinden. Die Angaben stehen im Sicherheitsdatenblatt, Abschnitt 1.',
    '<strong>Einstufung oder gefährliche Eigenschaften.</strong> Gefahrenpiktogramme, Signalwort und Gefahrenhinweise (H-Sätze) aus Abschnitt 2 des Sicherheitsdatenblatts; den vollen Wortlaut der H-Sätze finden Sie in Abschnitt 16. Ist ein Gefahrstoff nicht eingestuft, etwa weil er erst bei der Arbeit gefährlich wird, beschreiben Sie die gefährlichen Eigenschaften in Worten.',
    '<strong>Mengenbereiche.</strong> Verlangt sind Mengenbereiche, keine genauen Mengen. Eine Einteilung legt der Verordnungstext nicht fest. Wählen Sie eine einfache, zum Beispiel: A unter 1 kg oder Liter, B 1 bis 10, C 10 bis 100, D über 100, jeweils pro Jahr. Das ist ein Vorschlag, keine Vorschrift. Schreiben Sie die Einteilung als Legende über die Liste.',
    '<strong>Arbeitsbereiche.</strong> Wo Beschäftigte dem Stoff ausgesetzt sein können: Werkstatt, Lager, Fahrzeug, Baustelle, Küche, Station, Behandlungsraum. Das ergibt sich aus Ihrer Gefährdungsbeurteilung.',
    '<strong>Verweis auf das Sicherheitsdatenblatt.</strong> Wo das Datenblatt liegt (Ordner, Fahrzeugmappe, Ordner auf dem Server) und welche Fassung, mit Datum.']),
    p('<strong>Umgefüllte und selbst angemischte Mittel.</strong> Was Sie selbst herstellen oder verdünnen, müssen Sie selbst einstufen oder zumindest die Gefährdungen ermitteln (§ 6 Absatz 3). Alle verwendeten Stoffe und Gemische müssen identifizierbar sein, gefährliche müssen innerbetrieblich gekennzeichnet sein; vorher dürfen Sie damit nicht arbeiten lassen (' + G8 + ', Absatz 2). Die Sprühflasche mit verdünntem Reiniger gehört also ins Verzeichnis und braucht ein Etikett.',
      '<strong>Stoffe, die bei der Arbeit entstehen.</strong> Lötrauch, Schweißrauch, Holz- oder Quarzstaub sind Gefahrstoffe (§ 2 Absatz 1 Nummer 3). Die Verordnung spricht beim Verzeichnis von "verwendeten" Gefahrstoffen und regelt entstehende Stoffe dort nicht ausdrücklich. Nehmen Sie sie trotzdem auf, mit dem Vermerk "entsteht bei der Arbeit" statt einer Menge. Das schadet nicht und zeigt, dass Sie daran gedacht haben.',
      '<strong>Einzelheiten</strong> regeln die Technischen Regeln für Gefahrstoffe (TRGS), die das Bundesministerium für Arbeit und Soziales bekannt gibt (' + G20 + ', Absatz 4) und die die BAuA veröffentlicht. Wer sie einhält, erfüllt in der Regel die Anforderungen der Verordnung (§ 7 Absatz 2).',
      q(G6 + '; ' + G8 + '; ' + G20 + '; ' + SDB))),
  ('Die Ausnahme bei geringer Gefährdung', p(
    'Kein Verzeichnis brauchen Sie, "wenn nur Tätigkeiten mit geringer Gefährdung nach Absatz 13 ausgeübt werden" (§ 6 Absatz 12 Satz 3). Eine geringe Gefährdung liegt nach § 6 Absatz 13 vor, wenn die Gefährdungsbeurteilung für bestimmte Tätigkeiten aufgrund'),
    ol(['der gefährlichen Eigenschaften des Gefahrstoffs,', 'einer geringen verwendeten Stoffmenge,', 'einer nach Höhe und Dauer niedrigen Exposition und', 'der Arbeitsbedingungen']),
    p('insgesamt nur eine geringe Gefährdung ergibt und die allgemeinen Schutzmaßnahmen nach § 8 ausreichen. Dann müssen keine weiteren Maßnahmen des Abschnitts 4 ergriffen werden.',
      '<strong>Achten Sie auf das Wort "nur".</strong> Sobald in Ihrem Betrieb auch nur eine Tätigkeit mit mehr als geringer Gefährdung vorkommt, greift die Ausnahme nicht. Ob dann auch die gering gefährlichen Produkte ins Verzeichnis gehören, sagt der Wortlaut nicht ausdrücklich. Nehmen Sie im Zweifel alle auf; eine vollständige Liste ist leichter zu erklären als eine lückenhafte.',
      '<strong>Ohne Gefährdungsbeurteilung keine Ausnahme.</strong> Ob Ihre Tätigkeiten gering gefährlich sind, ist selbst ein Ergebnis der Gefährdungsbeurteilung. Diese entfällt nicht. Bei geringer Gefährdung dürfen Sie lediglich auf eine detaillierte Dokumentation verzichten (§ 6 Absatz 10). Ob das für Ihren Betrieb gilt, entscheidet Ihre Beurteilung, nicht ein Bauchgefühl.',
      q(G6 + '; ' + G8))),
  ('Wer das Verzeichnis einsehen darf', ul([
    '<strong>Beschäftigte und ihre Vertretung.</strong> Bezeichnung, Einstufung, Arbeitsbereiche und Datenblatt-Verweis "müssen allen betroffenen Beschäftigten und ihrer Vertretung zugänglich sein" (§ 6 Absatz 12 Satz 4). Vertretung heißt Betriebsrat oder Personalrat. Die Mengenbereiche sind davon ausgenommen.',
    '<strong>Praktisch</strong> heißt das: ein Ausdruck in der Werkstatt, eine Kopie in der Fahrzeugmappe oder eine Datei, die alle öffnen können. Wenn Sie die Mengen nicht zeigen wollen, lassen Sie die Spalte in der ausgehängten Fassung weg.',
    '<strong>Sicherheitsdatenblätter.</strong> Unabhängig vom Verzeichnis müssen die Beschäftigten Zugang zu den Sicherheitsdatenblättern der Stoffe haben, mit denen sie arbeiten (' + G14 + ', Absatz 1).',
    '<strong>Die Behörde.</strong> Sie kann Auskünfte und Unterlagen verlangen, den Betrieb betreten und in die Unterlagen Einsicht nehmen (' + AS22 + '; ' + C21 + ', Absatz 3 und 4). Auf Verlangen müssen Sie ihr unter anderem das Ergebnis der Gefährdungsbeurteilung mit ihrer Dokumentation und die Tätigkeiten mitteilen, bei denen Beschäftigte Gefahrstoffen ausgesetzt sind, mit deren Anzahl (' + G18 + ', Absatz 2).']),
    p(q(G6 + '; ' + G14 + '; ' + G18 + '; ' + AS22 + '; ' + C21))),
  ('Ein durchgerechnetes Beispiel: SHK-Betrieb mit sieben Beschäftigten', p(
    '<strong>Dieses Beispiel ist erfunden.</strong> Betrieb, Produkte und Einstufungen sind Übungswerte. Ihr echtes Verzeichnis nimmt die Angaben aus Ihren Sicherheitsdatenblättern.',
    'Die "Haustechnik Beispiel GmbH" macht Sanitär, Heizung und Klima, hat sieben Beschäftigte, eine Werkstatt, zwei Fahrzeuge und wechselnde Baustellen. Die Inhaberin geht Regal, Lager und beide Fahrzeuge ab und legt diese Legende fest: A unter 1 kg oder Liter, B 1 bis 10, C 10 bis 100, D über 100, jeweils pro Jahr.'),
    ol(['<strong>Löt-Flussmittel (Paste).</strong> Einstufung: reizend, kann allergische Hautreaktionen verursachen. Menge: A. Arbeitsbereiche: Werkstatt, Baustelle. Datenblatt: Ordner Werkstatt, Fassung 03/2025.',
      '<strong>Heizungsreiniger (Konzentrat).</strong> Einstufung: ätzend. Menge: B. Arbeitsbereich: Baustelle. Datenblatt: Fahrzeugmappe, Fassung 11/2024.',
      '<strong>PVC-Kleber für Rohre.</strong> Einstufung: leicht entzündbar, reizend. Menge: B. Arbeitsbereiche: Baustelle, Werkstatt. Datenblatt: Fahrzeugmappe, Fassung 06/2025.',
      '<strong>Montageschaum (Dose).</strong> Einstufung: extrem entzündbares Aerosol, gesundheitsschädlich beim Einatmen. Menge: C. Arbeitsbereich: Baustelle. Datenblatt: Fahrzeugmappe, Fassung 01/2026.',
      '<strong>Kältemittel (Flasche).</strong> Einstufung: Gas unter Druck. Menge: B. Arbeitsbereich: Baustelle. Datenblatt: Ordner Werkstatt, Fassung 02/2025.',
      '<strong>Reinigungsbenzin.</strong> Einstufung: leicht entzündbar, gesundheitsschädlich. Menge: B. Arbeitsbereich: Werkstatt. Datenblatt: Ordner Werkstatt, Fassung 05/2025.',
      '<strong>Lötrauch (entsteht beim Weichlöten).</strong> Eigenschaften: Rauch mit Bestandteilen des Flussmittels, reizend. Menge: entsteht bei der Arbeit. Arbeitsbereiche: Werkstatt, Baustelle. Datenblatt: siehe Nummer 1.']),
    p('<strong>Geprüft und nicht aufgenommen:</strong> die Silikon-Dichtmasse. Sie ist laut Datenblatt nicht eingestuft und hat keinen Arbeitsplatzgrenzwert (Übungswert). Die Inhaberin vermerkt das in ihrer Produktliste, damit niemand sie im nächsten Jahr noch einmal prüft.',
      '<strong>Die Kontrolle.</strong> Sieben Zeilen: sechs Produkte und ein Stoff, der bei der Arbeit entsteht. Mengenbereiche der Produkte: A einmal (Nummer 1), B viermal (Nummer 2, 3, 5 und 6), C einmal (Nummer 4); 1 + 4 + 1 = 6, jedes Produkt hat also genau einen Mengenbereich. Die Baustelle steht in sechs Zeilen (1, 2, 3, 4, 5 und 7), die Werkstatt in vier (1, 3, 6 und 7). Entscheidend für die Behörde ist aber nicht die Zählung, sondern dass jede Zeile alle fünf Pflichtangaben hat.',
      '<strong>Die Pflege.</strong> Im März kommt ein anderer Rohrkleber. Vor dem ersten Einsatz: Datenblatt anfordern, Gefährdungsbeurteilung ergänzen, Zeile 8 anlegen, Betriebsanweisung anpassen, die Monteure unterweisen. Der alte Kleber wird aufgebraucht und danach in Zeile 3 mit Datum gestrichen. Im Januar sieht die Inhaberin die ganze Liste durch und prüft die Fassungsdaten.')),
  ('Wer es macht und wer fachkundig sein muss', ul([
    '<strong>Verantwortlich ist der Arbeitgeber</strong> (§ 6 Absatz 12 Satz 1). Die Arbeit kann er übertragen, etwa an das Büro, den Meister oder die Fachkraft für Arbeitssicherheit. Die Verantwortung dafür, dass es richtig gemacht wird, behält er.',
    '<strong>Die Gefährdungsbeurteilung</strong>, aus der Arbeitsbereiche und die Frage der geringen Gefährdung stammen, "darf nur von fachkundigen Personen durchgeführt werden". Hat der Arbeitgeber die Kenntnisse nicht selbst, muss er sich fachkundig beraten lassen; fachkundig können insbesondere die Fachkraft für Arbeitssicherheit und die Betriebsärztin oder der Betriebsarzt sein (§ 6 Absatz 11).',
    '<strong>Fachkundig</strong> ist, wer die erforderlichen Fachkenntnisse hat. Dazu zählen eine entsprechende Berufsausbildung oder Berufserfahrung oder eine zeitnah ausgeübte entsprechende berufliche Tätigkeit sowie spezifische Fortbildung (' + G2 + ', Absatz 16).',
    '<strong>Das Ausfüllen selbst</strong>, also Bezeichnung, Einstufung und Fassungsdatum aus dem Datenblatt abschreiben, kann jede sorgfältige Person. Die Bewertung dahinter braucht Fachkunde.']),
    p(q(G6 + '; ' + G2))),
  ('Kleinbetriebe', ul([
    '<strong>Keine Größenausnahme.</strong> Die Pflicht gilt ab dem ersten Beschäftigten. Eine Erleichterung für Kleinbetriebe gibt es beim Gefahrstoffverzeichnis nicht; die einzige Ausnahme ist die geringe Gefährdung.',
    '<strong>Wenig Aufwand.</strong> Für einen kleinen Betrieb mit einem Dutzend Produkten ist das Verzeichnis eine Seite. Die meiste Arbeit steckt darin, alle Datenblätter zusammenzubekommen.',
    '<strong>Fahrzeuge und Baustellen nicht vergessen.</strong> In kleinen Handwerksbetrieben liegen die meisten Gefahrstoffe nicht im Lager, sondern im Transporter.',
    '<strong>Beratung.</strong> Auch kleine Betriebe müssen Betriebsärzte und Fachkräfte für Arbeitssicherheit bestellen (' + ASIG + '). Wie die Betreuung im Kleinbetrieb aussieht, regelt die DGUV Vorschrift 2 Ihrer Berufsgenossenschaft oder Unfallkasse. Von dort bekommen Sie auch Hilfe bei der Beurteilung.']),
    p(q(G6 + '; ' + ASIG))),
  ('Wer kontrolliert', ul([
    '<strong>Die Arbeitsschutzbehörde Ihres Landes.</strong> Je nach Land heißt sie zum Beispiel Gewerbeaufsicht oder Amt für Arbeitsschutz. Sie überwacht das Chemikaliengesetz und die Gefahrstoffverordnung (' + C21 + ', Absatz 1) sowie das Arbeitsschutzgesetz (' + AS21 + ').',
    '<strong>Mehr Besichtigungen.</strong> Ab dem Kalenderjahr 2026 müssen die Länder jedes Jahr mindestens 5 Prozent der Betriebe besichtigen (' + AS21 + ', Absatz 1a).',
    '<strong>Die Berufsgenossenschaft oder Unfallkasse.</strong> Sie überwacht die Maßnahmen zur Verhütung von Arbeitsunfällen und Berufskrankheiten in den Unternehmen und berät Unternehmer und Versicherte (' + SGB17 + ').',
    '<strong>Was Sie vorzeigen können sollten:</strong> das Verzeichnis mit allen fünf Angaben, die Sicherheitsdatenblätter an dem Ort, auf den das Verzeichnis verweist, gekennzeichnete Gebinde, die Betriebsanweisungen, die Nachweise der Unterweisung und die Gefährdungsbeurteilung. Diese Liste ist aus den Pflichten abgeleitet; eine amtliche Prüfliste ist sie nicht.']),
    p(q(C21 + '; ' + AS21 + '; ' + AS22 + '; ' + SGB17))),
  ('Bußgelder', p(
    '<strong>Der Tatbestand.</strong> Ordnungswidrig handelt nach ' + G22 + ', Absatz 1 Nummer 2, wer vorsätzlich oder fahrlässig "entgegen § 6 Absatz 12 Satz 1 ein Gefahrstoffverzeichnis nicht, nicht richtig oder nicht vollständig führt". Es reicht also schon ein Verzeichnis, in dem Produkte oder Pflichtangaben fehlen.',
    '<strong>Der Rahmen.</strong> § 22 verweist auf § 26 Absatz 1 Nummer 8 Buchstabe b des Chemikaliengesetzes. Dafür sieht ' + C26 + ', Absatz 3 "eine Geldbuße bis zu fünfzigtausend Euro" vor. Bei Fahrlässigkeit ist es höchstens die Hälfte, also bis 25.000 Euro (' + OW17 + ', Absatz 2). Wie hoch das Bußgeld im Einzelfall ausfällt, richtet sich nach der Bedeutung des Verstoßes, dem Vorwurf und den wirtschaftlichen Verhältnissen (§ 17 Absatz 3 OWiG). Eine feste Summe pro Verstoß nennt das Gesetz nicht.',
    '<strong>Wenn jemand zu Schaden kommen kann.</strong> Wer durch einen solchen Verstoß das Leben oder die Gesundheit eines anderen oder fremde Sachen von bedeutendem Wert gefährdet, macht sich strafbar (§ 22 Absatz 2 GefStoffV in Verbindung mit ' + C27 + ', Absatz 2 bis 4): bei Vorsatz bis zu fünf Jahre Freiheitsstrafe oder Geldstrafe, bei Fahrlässigkeit bis zu zwei Jahre oder Geldstrafe.',
    '<strong>Was oft zusammen auffällt.</strong> Im selben Katalog stehen unter anderem: die Gefährdungsbeurteilung nicht, nicht richtig, nicht vollständig oder nicht rechtzeitig dokumentiert (Nummer 1a), eine Tätigkeit vor der Gefährdungsbeurteilung aufnehmen lassen (Nummer 3), mit nicht gekennzeichneten oder nicht identifizierbaren Stoffen arbeiten lassen (Nummer 6), die Betriebsanweisung nicht zugänglich (Nummer 24) und keine mündliche Unterweisung (Nummer 25).',
    '<strong>Der Zugang nach Satz 4</strong> ist im Katalog nicht als eigener Tatbestand genannt. Die Behörde kann aber im Einzelfall anordnen, was zur Beseitigung eines Verstoßes nötig ist (' + C23 + ', Absatz 1).',
    q(G22 + '; ' + C26 + '; ' + C27 + '; ' + C23 + '; ' + OW17))),
  ('Aufbewahrung', ul([
    '<strong>Das Gefahrstoffverzeichnis</strong> hat keine Aufbewahrungsfrist. Es muss den aktuellen Stand zeigen. Heben Sie ältere Fassungen trotzdem auf: Wird jemand Jahre später krank, können Sie zeigen, womit wann gearbeitet wurde.',
    '<strong>Das Expositionsverzeichnis</strong> nach ' + G10A + ' ist etwas anderes: eine Liste der Beschäftigten, die mit krebserzeugenden, keimzellmutagenen oder reproduktionstoxischen Stoffen der Kategorie 1A oder 1B arbeiten, mit Tätigkeit, Höhe und Dauer der Exposition. Es ist während der Exposition stets aktuell zu halten und danach aufzubewahren: 40 Jahre bei krebserzeugenden oder keimzellmutagenen Stoffen, fünf Jahre bei reproduktionstoxischen Stoffen. Beim Ausscheiden erhalten die Beschäftigten einen Auszug. Statt selbst aufzubewahren, können Sie die Daten an den Unfallversicherungsträger übermitteln (§ 10a Absatz 3).',
    '<strong>Unterweisungen</strong> sind mit Inhalt und Zeitpunkt schriftlich festzuhalten und von den Unterwiesenen zu unterschreiben (' + G14 + ', Absatz 2). Eine Frist nennt die Verordnung dafür nicht.',
    '<strong>Sicherheitsdatenblätter:</strong> Halten Sie die aktuelle Fassung bereit und notieren Sie das Fassungsdatum im Verzeichnis.']),
    p(q(G10A + '; ' + G14 + '; ' + G6))),
  ('Häufige Fehler', ol([
    '<strong>Nur ein Ordner mit Datenblättern.</strong> Der Ordner ist die Ablage, das Verzeichnis ist die Übersicht. Beides ist nötig.',
    '<strong>Pflichtangaben fehlen</strong>, meistens die Mengenbereiche, die Arbeitsbereiche oder der Verweis auf das Datenblatt.',
    '<strong>Veraltet:</strong> Produkte stehen drin, die es längst nicht mehr gibt, neue fehlen.',
    '<strong>Alte Datenblätter</strong> ohne erkennbares Fassungsdatum.',
    '<strong>Nur im Büro der Chefin.</strong> Die Beschäftigten müssen die Angaben einsehen können.',
    '<strong>Umgefüllte und angemischte Mittel fehlen</strong>, und die Sprühflasche hat kein Etikett.',
    '<strong>Rauch und Staub vergessen</strong>, obwohl sie Gefahrstoffe sind.',
    '<strong>Verwechslung mit dem Expositionsverzeichnis</strong> nach § 10a.',
    '<strong>"Geringe Gefährdung" behauptet</strong>, ohne Gefährdungsbeurteilung, die das belegt.',
    '<strong>Mengenbereiche ohne Legende.</strong> Niemand weiß, was "B" bedeutet.',
    '<strong>Nur die Werkstatt erfasst</strong>, nicht die Fahrzeuge und Baustellen.']),
    p(q(G6 + '; ' + G8))),
  ('Form und Vorlage', p(
    '<strong>Die Form ist frei.</strong> Die Verordnung schreibt kein Formular vor. Eine Tabelle auf Papier, eine Tabellenkalkulation, eine Software oder das Gefahrstoffinformationssystem Ihrer Berufsgenossenschaft sind möglich, solange die fünf Pflichtangaben enthalten sind und die Beschäftigten Zugang haben. Eine amtliche Vorlage für das Verzeichnis haben wir in den gelesenen Quellen nicht gefunden.',
    '<strong>Hilfen der Berufsgenossenschaften.</strong> Die BG BAU bietet zum Beispiel das Gefahrstoffinformationssystem WINGIS mit GISBAU-Informationen zu Bauprodukten sowie eine Word-Dokumentvorlage zur Dokumentation der Gefährdungsbeurteilung mit ausgefüllten Beispielen.',
    '<strong>Eine Vorlage zum Übernehmen</strong>, Spalten von links nach rechts:'),
    ol(['Laufende Nummer', 'Bezeichnung (Produkt, Hersteller)', 'Einstufung oder gefährliche Eigenschaften', 'Mengenbereich (laut Legende)', 'Arbeitsbereiche, in denen Beschäftigte exponiert sein können', 'Sicherheitsdatenblatt (Ablageort, Fassungsdatum)', 'Aufgenommen am', 'Zuletzt durchgesehen (Datum, Name)', 'Bemerkung, zum Beispiel "Ersatzstoff geprüft" oder "gestrichen am"']),
    p('Die Spalten 2 bis 6 entsprechen den fünf Pflichtangaben aus § 6 Absatz 12 Satz 2. Die übrigen sind Ergänzungen, die die Pflege erleichtern.',
      q(G6 + '; ' + BGBAU))),
  ('Die Checkliste für den Rundgang', p('Diese Fragen gehen Sie beim Rundgang durch Lager, Werkstatt und Fahrzeuge durch. Bei jeder Ja/Nein-Frage ist Ja die gute Antwort. Wählen Sie N/A, wenn eine Frage für Sie nicht gilt.'),
    p('<strong>Grundlagen</strong>'),
    ol(['Welcher Standort, welches Fahrzeug oder welcher Bereich wird geprüft?', 'Gibt es ein Gefahrstoffverzeichnis für diesen Bereich?', 'Wann wurde das Verzeichnis zuletzt aktualisiert?', 'Steht über der Liste eine Legende, die die Mengenbereiche erklärt?', 'Falls kein Verzeichnis geführt wird: Belegt die Gefährdungsbeurteilung, dass nur Tätigkeiten mit geringer Gefährdung ausgeübt werden?'], 1),
    p('<strong>Am Regal, im Lager und im Fahrzeug</strong>'),
    ol(['Steht jedes Produkt, das Sie hier sehen, im Verzeichnis?', 'Sind umgefüllte und selbst angemischte Mittel erfasst und mit einem Etikett versehen?', 'Sind Stoffe erfasst, die bei der Arbeit entstehen, etwa Rauch oder Staub?', 'Sind Produkte, die nicht mehr verwendet werden, gestrichen oder entsorgt?', 'Foto vom Regal oder Fahrzeug'], 6),
    p('<strong>Pro Eintrag</strong>'),
    ol(['Hat jeder Eintrag alle fünf Angaben: Bezeichnung, Einstufung, Mengenbereich, Arbeitsbereiche und Verweis auf das Sicherheitsdatenblatt?', 'Liegt zu jedem Produkt das Sicherheitsdatenblatt an dem Ort, auf den das Verzeichnis verweist?', 'Ist das Fassungsdatum jedes Datenblatts notiert?', 'Liegen die Datenblätter auf Deutsch vor?', 'Foto vom Etikett eines Produkts'], 11),
    p('<strong>Zugang</strong>'),
    ol(['Können alle betroffenen Beschäftigten und der Betriebsrat Bezeichnung, Einstufung, Arbeitsbereiche und Datenblatt-Verweis einsehen?', 'Wissen die Beschäftigten, wo die Sicherheitsdatenblätter liegen?'], 16),
    p('<strong>Verbindungen zu anderen Pflichten</strong>'),
    ol(['Gibt es für jedes Produkt oder jede Produktgruppe eine Betriebsanweisung?', 'Wurden die Beschäftigten im letzten Jahr unterwiesen, mit Unterschrift?', 'Ist jede Tätigkeit mit diesen Stoffen in der Gefährdungsbeurteilung erfasst?', 'Gibt es krebserzeugende, keimzellmutagene oder reproduktionstoxische Stoffe der Kategorie 1A oder 1B, und wird dann das Expositionsverzeichnis geführt?', 'Was ist nach diesem Rundgang noch zu erledigen, von wem und bis wann?'], 18),
    p(q(G6 + '; ' + G8 + '; ' + G10A + '; ' + G14))),
  ('Verwandte Regeln', ul([
    '<strong>Gefährdungsbeurteilung für Gefahrstoffe</strong> (§ 6 GefStoffV): Das Verzeichnis entsteht aus ihr. Ausführlich in ' + GB_GS + '.',
    '<strong>Gefährdungsbeurteilung nach Arbeitsschutzgesetz</strong> (§ 5 und § 6 ArbSchG), der Rahmen für alle Gefährdungen: ' + GB + '.',
    '<strong>Betriebsanweisung und Unterweisung</strong> (' + G14 + '): schriftliche Betriebsanweisung in verständlicher Form und Sprache, mündliche Unterweisung vor Aufnahme der Beschäftigung und danach mindestens jährlich, mit Unterschrift.',
    '<strong>Kennzeichnung und Lagerung</strong> (' + G8 + '): identifizierbare Stoffe, innerbetriebliche Kennzeichnung, keine Behälter, die mit Lebensmitteln verwechselt werden können.',
    '<strong>Expositionsverzeichnis</strong> (' + G10A + ') bei krebserzeugenden, keimzellmutagenen und reproduktionstoxischen Stoffen der Kategorie 1A oder 1B.',
    '<strong>Technische Regeln für Gefahrstoffe (TRGS)</strong>: die Einzelheiten zur Verordnung, bekannt gegeben nach ' + G20 + ', Absatz 4.']),
    p(q(G6 + '; ' + G8 + '; ' + G10A + '; ' + G14 + '; ' + DGUV))),
  ('Den Rundgang mit dem Telefon und Quickler machen', p(
    'Schwierig am Gefahrstoffverzeichnis ist selten die Verordnung, sondern das Abtippen. Mit Quickler gehen Sie Lager, Werkstatt und Fahrzeuge ab und beantworten die Fragen der Checkliste per WhatsApp oder Telegram, mit Sprachnachricht, Text oder Fotos von Etiketten und Datenblättern. Quickler schreibt daraus das Protokoll in Ihrem eigenen Format, als PDF oder Word, und sammelt offene Punkte als Mängel auf der Liste "Zu erledigen".',
    'Was nicht gesagt wurde, erfindet Quickler nicht. Wer den Rundgang macht, muss keine neue App installieren. Jede Änderung, die Sie im Protokoll vornehmen, steht auch in den Downloads.',
    'Ob ein Stoff gefährlich ist, ob eine Tätigkeit gering gefährlich ist und welche Schutzmaßnahme greift, bleibt Ihre Entscheidung und die Ihrer Fachkraft für Arbeitssicherheit.',
    PRICE)),
  ('Was Quickler nicht tut', p('Quickler stuft keine Stoffe ein, macht keine Gefährdungsbeurteilung und ersetzt weder die Fachkraft für Arbeitssicherheit noch die Betriebsärztin oder den Betriebsarzt. Verzeichnis, Beurteilung und Verantwortung bleiben in Ihrem Betrieb. Quickler erspart Ihnen, noch einmal aufzuschreiben, was Sie beim Rundgang schon gesagt und fotografiert haben.')),
 ],
 faq=[
  ('Muss auch ein kleiner Betrieb ein Gefahrstoffverzeichnis führen?', 'Ja. § 6 Absatz 12 GefStoffV kennt keine Mindestgröße. Die Pflicht entfällt nur, wenn ausschließlich Tätigkeiten mit geringer Gefährdung ausgeübt werden, und das muss Ihre Gefährdungsbeurteilung zeigen.'),
  ('Was muss mindestens im Gefahrstoffverzeichnis stehen?', 'Fünf Angaben pro Gefahrstoff: Bezeichnung, Einstufung oder gefährliche Eigenschaften, Mengenbereiche, Arbeitsbereiche, in denen Beschäftigte exponiert sein können, und ein Verweis auf das Sicherheitsdatenblatt (§ 6 Absatz 12 Satz 2 GefStoffV).'),
  ('Wie genau muss ich die Mengen angeben?', 'Verlangt sind Mengenbereiche, keine genauen Mengen. Die Verordnung legt keine Einteilung fest. Bestimmen Sie selbst eine einfache Einteilung, etwa A unter 1 kg oder Liter bis D über 100 pro Jahr, und erklären Sie sie in einer Legende.'),
  ('Muss ein Reinigungsmittel mit nur einem Piktogramm hinein?', 'Ja, wenn es ein Gefahrstoff ist und in Ihrem Betrieb nicht nur Tätigkeiten mit geringer Gefährdung vorkommen. Ein Piktogramm auf dem Etikett heißt, dass das Produkt eingestuft ist.'),
  ('Wann gilt eine Tätigkeit als gering gefährlich?', 'Wenn die Gefährdungsbeurteilung wegen der Eigenschaften des Stoffs, der geringen Menge, der niedrigen Exposition nach Höhe und Dauer und der Arbeitsbedingungen insgesamt nur eine geringe Gefährdung ergibt und die allgemeinen Schutzmaßnahmen nach § 8 ausreichen (§ 6 Absatz 13 GefStoffV).'),
  ('Wer darf das Verzeichnis einsehen?', 'Alle betroffenen Beschäftigten und ihre Vertretung, also Betriebsrat oder Personalrat, müssen Bezeichnung, Einstufung, Arbeitsbereiche und Datenblatt-Verweis einsehen können (§ 6 Absatz 12 Satz 4). Die Mengen sind ausgenommen. Die Behörde kann Unterlagen verlangen und einsehen (§ 22 ArbSchG).'),
  ('Muss das Verzeichnis auf Papier oder elektronisch sein?', 'Die Form ist frei. Wichtig ist, dass es vollständig und aktuell ist und die Beschäftigten Zugang haben.'),
  ('Wie oft muss ich das Verzeichnis aktualisieren?', 'Laufend: bei jedem neuen und bei jedem entfallenen Produkt. Eine feste Frist nennt die Verordnung nicht. Eine Durchsicht einmal im Jahr, zum Beispiel zusammen mit der jährlichen Unterweisung nach § 14 Absatz 2, ist eine gute Gewohnheit.'),
  ('Wie lange muss ich das Verzeichnis aufbewahren?', 'Für das Gefahrstoffverzeichnis nennt die Verordnung keine Frist; es muss den aktuellen Stand zeigen. Alte Fassungen aufzuheben ist trotzdem sinnvoll. Feste Fristen gelten für das Expositionsverzeichnis nach § 10a: 40 Jahre bei krebserzeugenden oder keimzellmutagenen, fünf Jahre bei reproduktionstoxischen Stoffen der Kategorie 1A oder 1B.'),
  ('Ist das Gefahrstoffverzeichnis dasselbe wie das Expositionsverzeichnis?', 'Nein. Das Gefahrstoffverzeichnis listet die Stoffe. Das Expositionsverzeichnis nach § 10a listet die Beschäftigten, die mit krebserzeugenden, keimzellmutagenen oder reproduktionstoxischen Stoffen der Kategorie 1A oder 1B arbeiten, mit Tätigkeit, Höhe und Dauer der Exposition.'),
  ('Gehören Rauch und Staub, die bei der Arbeit entstehen, ins Verzeichnis?', 'Sie sind Gefahrstoffe (§ 2 Absatz 1 Nummer 3 GefStoffV). Beim Verzeichnis spricht die Verordnung von "verwendeten" Gefahrstoffen und regelt entstehende Stoffe nicht ausdrücklich. Nehmen Sie sie auf, mit dem Vermerk "entsteht bei der Arbeit" statt einer Menge.'),
  ('Wo finde ich die Einstufung?', 'Im Sicherheitsdatenblatt, Abschnitt 2 (Einstufung und Kennzeichnung). Den vollen Wortlaut der Gefahrenhinweise finden Sie in Abschnitt 16.'),
  ('Was mache ich, wenn der Lieferant kein Sicherheitsdatenblatt schickt?', 'Fordern Sie es schriftlich an. Sie müssen sich die nötigen Informationen beschaffen, und wo REACH keine Informationspflicht vorsieht, muss der Lieferant sie Ihnen auf Anfrage geben (§ 6 Absatz 2 GefStoffV).'),
  ('Muss ich selbst verdünnte oder umgefüllte Mittel eintragen?', 'Ja. Selbst hergestellte Gemische müssen Sie selbst einstufen oder zumindest ihre Gefährdungen ermitteln (§ 6 Absatz 3), und gefährliche Stoffe und Gemische müssen innerbetrieblich gekennzeichnet sein (§ 8 Absatz 2). Sie gehören zu den verwendeten Gefahrstoffen.'),
  ('Reicht die Datenbank meiner Berufsgenossenschaft?', 'Sie hilft bei Einstufung, Betriebsanweisung und Beurteilung, zum Beispiel WINGIS bei der BG BAU. Das Verzeichnis Ihres eigenen Betriebs, mit Ihren Mengen und Arbeitsbereichen, müssen Sie trotzdem selbst führen.'),
  ('Wer ist für das Verzeichnis verantwortlich?', 'Der Arbeitgeber (§ 6 Absatz 12 Satz 1). Er kann die Arbeit übertragen, die Verantwortung behält er.'),
  ('Muss die Fachkraft für Arbeitssicherheit das Verzeichnis führen?', 'Nein. Das Ausfüllen kann jede sorgfältige Person übernehmen. Die Gefährdungsbeurteilung dahinter muss aber fachkundig sein; die Fachkraft für Arbeitssicherheit kann dabei beraten (§ 6 Absatz 11).'),
  ('Was passiert, wenn ich kein Verzeichnis führe?', 'Das ist eine Ordnungswidrigkeit nach § 22 Absatz 1 Nummer 2 GefStoffV, auch wenn das Verzeichnis nur unvollständig ist. Der Rahmen liegt bei bis zu 50.000 Euro (§ 26 Absatz 3 ChemG), bei Fahrlässigkeit bis zu 25.000 Euro (§ 17 Absatz 2 OWiG).'),
  ('Reicht ein Ordner mit allen Sicherheitsdatenblättern?', 'Nein. Der Ordner ersetzt die Übersicht nicht. Das Verzeichnis verlangt zusätzlich Mengenbereiche und Arbeitsbereiche und verweist auf die Datenblätter.'),
  ('Müssen auch Auszubildende und Aushilfen Zugang haben?', 'Ja, wenn sie betroffen sind. Auszubildende sind Beschäftigte (§ 2 Absatz 2 ArbSchG), Aushilfen und Minijobber sind Arbeitnehmer.'),
  ('Brauche ich als Soloselbstständiger ein Verzeichnis?', 'Die Gefahrstoffverordnung stellt den Unternehmer ohne Beschäftigte dem Arbeitgeber gleich (§ 2 Absatz 7) und gilt auch, wenn durch Ihre Tätigkeiten andere Personen gefährdet sein können (§ 1 Absatz 3). Ein Verzeichnis ist deshalb ratsam. Wie weit die Pflicht im Einzelfall reicht, klären Sie im Zweifel mit Ihrer Behörde.'),
  ('Ich habe mehrere Standorte und Fahrzeuge. Ein Verzeichnis oder mehrere?', 'Die Verordnung schreibt das nicht vor. Wichtig ist, dass für jeden Gefahrstoff die Arbeitsbereiche genannt sind. Ein gemeinsames Verzeichnis mit einer Spalte für Standort und Fahrzeug oder ein Verzeichnis je Standort sind beide möglich.'),
  ('Wer kontrolliert das Gefahrstoffverzeichnis?', 'Die Arbeitsschutzbehörde Ihres Landes, je nach Land etwa Gewerbeaufsicht oder Amt für Arbeitsschutz (§ 21 ChemG, § 21 ArbSchG), und Ihre Berufsgenossenschaft oder Unfallkasse (§ 17 SGB VII).'),
  ('Kann ich den Rundgang für das Verzeichnis per WhatsApp oder Telegram machen?', 'Ja. Mit Quickler beantworten Sie die Fragen der Checkliste per Sprachnachricht, Text und Foto und bekommen das Protokoll in Ihrem eigenen Format als PDF oder Word. Einstufung und Beurteilung bleiben bei Ihnen und Ihrer Fachkraft.'),
  ('Was kostet Quickler?', PRICE),
 ])

# Das Problem / So löst Quickler das (17 Dec 2026)
solve(GUIDE,
 ptitle='Ein Verzeichnis mit fünf Angaben je Produkt, das mit dem Betrieb Schritt halten muss',
 ptext='„Der Arbeitgeber hat ein Verzeichnis der im Betrieb verwendeten Gefahrstoffe zu führen“ (§ 6 Absatz 12 GefStoffV), und es muss „mindestens folgende Angaben enthalten“: Bezeichnung, Einstufung, Mengenbereich, Arbeitsbereiche und einen Verweis auf das Sicherheitsdatenblatt. Betroffene Beschäftigte müssen die Angaben einsehen können. Wer die Liste pflegt, braucht die Angaben aus Werkstatt, Lager, Fahrzeugen und Baustellen, auch zu neuen oder umgefüllten Produkten.',
 stitle='Das Verzeichnis aus dem Rundgang durch Werkstatt, Lager und Fahrzeuge aufbauen',
 s1='Bauen Sie den Check aus dem Aufbau Ihres Verzeichnisses. Die Fragen je Produkt: Bezeichnung, Einstufung oder Gefahrenpiktogramm, Mengenbereich nach Ihrer Legende, Arbeitsbereich, Sicherheitsdatenblatt vorhanden.',
 s2='Senden Sie den Check an die Person je Werkstatt, Lager oder Fahrzeug und lassen Sie ihn sich an den Tagen wiederholen, die Sie wählen, zum Beispiel einmal im Jahr. Mehrere Personen können denselben Check gleichzeitig beantworten.',
 s3='Die Person fotografiert das Etikett jedes Produkts und das Datenblatt und sagt per Sprachnachricht, wo und wie oft es gebraucht wird.',
 s4='Je Produkt stehen Etikett, Mengenbereich, Arbeitsbereich und Datenblatt-Verweis zusammen, dazu wer es wann geschickt hat. Ein Nein bei „Sicherheitsdatenblatt vorhanden“ kann nach Ihrer Regel auf die Liste zu erledigen kommen.',
 s5='Laden Sie die Antworten aller Produkte als Tabelle oder CSV herunter und bauen Sie daraus Ihr Verzeichnis, oder teilen Sie den Link, den jeder ohne Login öffnen kann.',
 closing='Es stuft keinen Stoff ein, entscheidet nicht, ob die Ausnahme bei geringer Gefährdung gilt, und spricht nicht für die Behörde.',
)
