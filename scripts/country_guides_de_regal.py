# German law guide: Regalprüfung, Regale und Lagereinrichtungen prüfen (5 Dec 2026). Reviewed note:
# areas/website/country-notes/de-regalpruefung-lagereinrichtungen.md, review log de-l4-review-regal.md.
# Sources: DGUV Information 208-043 "Sicherheit von Regalen" (Ausgabe Juni 2020), DGUV Information 208-061 "Lagereinrichtungen
# und Ladungsträger" (Ausgabe November 2023, aktualisierte Fassung Juli 2024), DGUV Vorschrift 1 (November 2013),
# DGUV Information 208-016 (August 2022, nur Regalgänge); BetrSichV (zuletzt geändert durch Art. 27 G v. 18.12.2025 I Nr. 347),
# ArbSchG (Art. 7 G v. 22.12.2025 I Nr. 369), ArbStättV (Art. 10 G v. 27.3.2024 I Nr. 109), SGB VII (Art. 3 G v. 12.5.2026 I Nr. 140),
# OWiG (Art. 7 G v. 22.10.2026 I Nr. 321) as on gesetze-im-internet.de on 5 Dec 2026. DIN EN 15635, TRBS 1201/1203 and ASR not read.
from country_guides_de_common import base, PRICE, gl, gii, ol, ul, p, a, solve

B1 = gii('betrsichv_2015/__1.html', 'BetrSichV § 1')
B2 = gii('betrsichv_2015/__2.html', 'BetrSichV § 2')
B3 = gii('betrsichv_2015/__3.html', 'BetrSichV § 3')
B4 = gii('betrsichv_2015/__4.html', 'BetrSichV § 4')
B5 = gii('betrsichv_2015/__5.html', 'BetrSichV § 5')
B10 = gii('betrsichv_2015/__10.html', 'BetrSichV § 10')
B12 = gii('betrsichv_2015/__12.html', 'BetrSichV § 12')
B14 = gii('betrsichv_2015/__14.html', 'BetrSichV § 14')
B22 = gii('betrsichv_2015/__22.html', 'BetrSichV § 22')
B23 = gii('betrsichv_2015/__23.html', 'BetrSichV § 23')
BA2 = gii('betrsichv_2015/anhang_2.html', 'BetrSichV Anhang 2')
BA3 = gii('betrsichv_2015/anhang_3.html', 'BetrSichV Anhang 3')
A2 = gii('arbschg/__2.html', 'ArbSchG § 2')
A3 = gii('arbschg/__3.html', 'ArbSchG § 3')
A6 = gii('arbschg/__6.html', 'ArbSchG § 6')
A12 = gii('arbschg/__12.html', 'ArbSchG § 12')
A22 = gii('arbschg/__22.html', 'ArbSchG § 22')
A25 = gii('arbschg/__25.html', 'ArbSchG § 25')
A26 = gii('arbschg/__26.html', 'ArbSchG § 26')
AS4 = gii('arbst_ttv_2004/__4.html', 'ArbStättV § 4')
O17 = gii('owig_1968/__17.html', 'OWiG § 17')
S17 = gii('sgb_7/__17.html', 'SGB VII § 17')
S209 = gii('sgb_7/__209.html', 'SGB VII § 209')

DG = 'https://publikationen.dguv.de/regelwerk/'
I043 = a(DG + 'dguv-informationen/785/sicherheit-von-regalen', 'DGUV Information 208-043 „Sicherheit von Regalen“')
I061 = a(DG + 'dguv-informationen/4719/lagereinrichtungen-und-ladungstraeger', 'DGUV Information 208-061 „Lagereinrichtungen und Ladungsträger“')
V1 = a(DG + 'dguv-vorschriften/2909/dguv-vorschrift-1', 'DGUV Vorschrift 1 „Grundsätze der Prävention“')

GAP = gl('pruefung-von-arbeitsmitteln-betrsichv')
GGB = gl('gefaehrdungsbeurteilung')
GUW = gl('unterweisung-arbeitsschutz')
GGS = gl('gabelstapler-pruefung-flurfoerderzeuge')
GLT = gl('leitern-und-tritte-pruefen')
GBR = gl('brandschutz-checkliste')

GUIDE = base('regalpruefung-lagereinrichtungen',
 title='Regalprüfung: Regale und Lagereinrichtungen prüfen | Quickler',
 desc='Regalprüfung im Betrieb: Was BetrSichV und DGUV verlangen, wer prüfen darf, wie Schäden bewertet werden und was Sie dokumentieren. Mit durchgerechnetem Beispiel und Vorlage für das Prüfprotokoll.',
 h1='Regalprüfung: Regale und Lagereinrichtungen prüfen, bewerten und dokumentieren.',
 lede='Ein Regal ist im Betrieb ein Arbeitsmittel. Eine feste gesetzliche Frist für die Regalprüfung steht in der Betriebssicherheitsverordnung nicht; das eine Jahr, das überall genannt wird, schreibt die DGUV der Norm DIN EN 15635 und der TRBS 1201 zu. Der Arbeitgeber legt Art, Umfang und Fristen selbst fest, und bei Regalen, die mit Gabelstaplern beladen werden, rechnet die DGUV mit Schäden verursachenden Einflüssen. Hier lesen Sie, was die Verordnung und die DGUV Informationen verlangen, wer prüfen darf, wie Schäden in grün, orange und rot bewertet werden, was Sie aufzeichnen und welche Bußgelder das Gesetz nennt. Mit durchgerechnetem Beispiel und Vorlage für das Prüfprotokoll. Dies ist ein praktischer Leitfaden, keine Rechtsberatung.',
 take=['Entscheiden Sie in der Gefährdungsbeurteilung, ob Ihre Regale wiederkehrend von einer befähigten Person geprüft werden, wie oft und von wem. Halten Sie die Entscheidung schriftlich fest (§ 3 Absatz 6 und 8 BetrSichV).',
  'Legen Sie fest, welche Voraussetzungen die prüfende Person erfüllen muss (§ 3 Absatz 6 Satz 6).',
  'Sorgen Sie dafür, dass Regale vor jeder Verwendung auf offensichtliche Mängel kontrolliert werden (§ 4 Absatz 5 Satz 3).',
  'Zeichnen Sie jedes Prüfergebnis mit Art, Umfang, Ergebnis sowie Name und Unterschrift der befähigten Person auf und bewahren Sie es mindestens bis zur nächsten Prüfung auf (§ 14 Absatz 7).',
  'Lassen Sie ein rot bewertetes Regal umgehend entlasten und sperren, bis die Reparatur durchgeführt wurde.',
  'Unterweisen Sie vor Aufnahme der Tätigkeit und danach mindestens einmal jährlich und halten Sie Datum und Namen schriftlich fest (§ 12 Absatz 1). Den Rundgang können Sie mit Quickler per WhatsApp oder Telegram machen.'],
 panels=[
  ('Das Wichtigste in Kürze', p(
    'Stand: 5. Dezember 2026. Alle Texte, aus denen hier zitiert wird, wurden am 5. Dezember 2026 von gesetze-im-internet.de und publikationen.dguv.de geladen und gelesen. Was wir nicht lesen konnten, steht im folgenden Abschnitt und wird im Text nicht als Tatsache behauptet.'),
    ul(['Ein Regal ist im Betrieb ein Arbeitsmittel. Die DGUV Information 208-061 sagt ausdrücklich: „Lagereinrichtungen sind Arbeitsmittel im Sinne der Betriebssicherheitsverordnung.“',
      'Eine feste gesetzliche Frist für die Regalprüfung steht in der BetrSichV nicht. Der Arbeitgeber legt Art, Umfang und Fristen der Prüfungen selbst fest (§ 3 Absatz 6). Eine wiederkehrende Prüfung durch eine zur Prüfung befähigte Person verlangt § 14 Absatz 2 für Arbeitsmittel, „die Schäden verursachenden Einflüssen ausgesetzt sind, die zu Gefährdungen der Beschäftigten führen können“.',
      'Nach der DGUV ist mit solchen Einflüssen „zum Beispiel“ zu rechnen, wenn Regale mit Gabelstaplern oder anderen Flurförderzeugen beladen werden, bei kraftbetriebenen Regalen „immer“. Bei Regalen, die von Hand beladen werden, kann „in der Regel“ auf die regelmäßige Prüfung verzichtet werden.',
      'Das eine Jahr, das überall genannt wird, steht nicht im Gesetz. Die DGUV Information 208-043 schreibt es der Norm DIN EN 15635 (Mindestprüffrist) und der TRBS 1201 (bewährte Prüffrist) zu; beide konnten wir nicht selbst lesen.',
      'Zusätzlich müssen Arbeitsmittel vor jeder Verwendung auf offensichtliche Mängel kontrolliert werden (§ 4 Absatz 5 BetrSichV).',
      'Schäden an Palettenregalen bewertet die DGUV in grüner, orangefarbener und roter Gefahrenstufe; bei Rot ist das Regal „umgehend zu entlasten und zu sperren“.',
      'Das Prüfergebnis ist mit Art, Umfang, Ergebnis sowie Name und Unterschrift der befähigten Person aufzuzeichnen und „mindestens bis zur nächsten Prüfung“ aufzubewahren (§ 14 Absatz 7).'])),
  ('Welche Quellen diese Anleitung nutzt', p('Gelesen am 5. Dezember 2026:'),
    ul([I043 + ', Ausgabe Juni 2020 (Katalog: Ausgabedatum 2020.06, 32 Seiten, frühere Nummer BGI/GUV-I 5166), vollständig.',
      I061 + ', Ausgabe November 2023, aktualisierte Fassung Juli 2024 (64 Seiten), vollständig.',
      V1 + ', Muster-Unfallverhütungsvorschrift, November 2013.',
      'DGUV Information 208-016 „Die Verwendung von Leitern und Tritten“, Ausgabe August 2022 (nur die Stelle zu Regalgängen).',
      'BetrSichV, Stand: zuletzt geändert durch Art. 27 G v. 18.12.2025 I Nr. 347; ArbSchG, zuletzt geändert durch Art. 7 G v. 22.12.2025 I Nr. 369; ArbStättV, zuletzt geändert durch Art. 10 G v. 27.3.2024 I Nr. 109; SGB VII, zuletzt geändert durch Art. 3 G v. 12.5.2026 I Nr. 140, und OWiG, zuletzt geändert durch Art. 7 G v. 22.10.2026 I Nr. 321, jeweils auf gesetze-im-internet.de.']),
    p('<strong>Zur DGUV Regel 108-007.</strong> Die DGUV Information 208-043 verweist noch auf die DGUV Regel 108-007 „Lagereinrichtungen und -geräte“ (früher BGR 234). Die Katalogseite der DGUV Information 208-061 sagt: „Die DGUV Regel 108-007 wurde zurückgezogen.“ 208-061 ist nach ihren Vorbemerkungen aus der Regel 108-007 „entstanden“. Eine Suche nach „108-007“ auf publikationen.dguv.de findet keinen Artikel mehr. Wir nutzen deshalb 208-061 für Bau, Betrieb und Prüfung von Lagereinrichtungen und 208-043 für die Prüfung von Regalen im Einzelnen.',
      '<strong>Nicht gelesen:</strong> die Norm DIN EN 15635 (kostenpflichtig), die TRBS 1201 und 1203 und die Arbeitsstättenregeln ASR A1.3, A1.8 und A2.1 (baua.de sperrt automatisierte Abrufe; wir haben die Sperre nicht umgangen). Was hier aus ihnen steht, steht nur so, wie die DGUV es wiedergibt. Bitte prüfen Sie diese Texte selbst, wenn es darauf ankommt.')),
  ('Ist ein Regal ein Arbeitsmittel?', p(
    'Die BetrSichV gilt nach ' + B1 + ' Absatz 1 „für die Verwendung von Arbeitsmitteln“. ' + B2 + ' Absatz 1 definiert: „Arbeitsmittel sind Werkzeuge, Geräte, Maschinen oder Anlagen, die für die Arbeit verwendet werden, sowie überwachungsbedürftige Anlagen.“ Regale nennt die Verordnung nicht. Das Wort kommt im ganzen Text nur einmal vor: In ' + BA2 + ' werden „Geräte und Anlagen zur Regalbedienung“ von den Aufzugsanlagen ausgenommen. Auch in ' + BA3 + ' (Krane, Flüssiggasanlagen, Veranstaltungstechnik) stehen keine Regale.',
    'Dass Regale Arbeitsmittel sind, sagen die DGUV Informationen. 208-061 stellt in Abschnitt 6.1 fest: „Lagereinrichtungen sind Arbeitsmittel im Sinne der Betriebssicherheitsverordnung.“ Lagereinrichtungen sind nach ihr „ortsfeste sowie verfahrbare Regale und Schränke“, zum Beispiel Fachbodenregale, Palettenregale, Kragarmregale, Durchlaufregale, Einfahrregale und mehrgeschossige Regaleinrichtungen. 208-043 sagt, für Betrieb und Prüfung sei die BetrSichV anzuwenden.',
    'Die BetrSichV schützt Beschäftigte. Wer das ist, bestimmt ' + A2 + ' Absatz 2 (unter anderem Arbeitnehmerinnen und Arbeitnehmer, Auszubildende, Beamtinnen und Beamte). Nach § 2 Absatz 4 BetrSichV stehen ihnen unter anderem Schülerinnen, Schüler und Studierende gleich, „sofern sie Arbeitsmittel verwenden“.')),
  ('Wer ist verpflichtet?', p(
    'Die Pflichten treffen den Arbeitgeber. § 2 Absatz 3 BetrSichV verweist auf § 2 Absatz 3 ArbSchG: Arbeitgeber sind „natürliche und juristische Personen und rechtsfähige Personengesellschaften, die Personen nach Absatz 2 beschäftigen.“ Die DGUV spricht vom Unternehmer: „Es liegt in der Verantwortung des Unternehmers, eine geeignete Person auszuwählen, die die regelmäßige beziehungsweise die interne Prüfung der Regale vornimmt.“ (208-043 Abschnitt 3)',
    'Bei Arbeitnehmerüberlassung trifft die Pflicht zur Unterweisung den Entleiher (' + A12 + ' Absatz 2). Wer bei gemieteten Regalen oder fremdem Eigentum prüft, regeln die gelesenen Texte nicht ausdrücklich; sie knüpfen an den Arbeitgeber an, dessen Beschäftigte das Regal verwenden.')),
  ('Was das Recht verlangt und was nicht', p(
    'Die Regalprüfung hat drei Ebenen, die oft vermischt werden.',
    '<strong>Ebene 1: Gefährdungsbeurteilung.</strong> Der Arbeitgeber muss „vor der Verwendung von Arbeitsmitteln die auftretenden Gefährdungen“ beurteilen (' + B3 + ' Absatz 1). Arbeitsmittel dürfen erst verwendet werden, wenn er die Gefährdungsbeurteilung durchgeführt, die Schutzmaßnahmen nach dem Stand der Technik getroffen und festgestellt hat, dass die Verwendung sicher ist (' + B4 + ' Absatz 1). Dazu gehört, „Art und Umfang erforderlicher Prüfungen von Arbeitsmitteln sowie die Fristen von wiederkehrenden Prüfungen nach den §§ 14 und 16 zu ermitteln und festzulegen, soweit diese Verordnung nicht bereits entsprechende Vorgaben enthält“ (§ 3 Absatz 6 Satz 1). Für Regale enthält die Verordnung keine Fristvorgaben, denn sie stehen weder in Anhang 2 noch in Anhang 3. Die Festlegung ist also Ihre Aufgabe.',
    '<strong>Ebene 2: wiederkehrende Prüfung durch eine befähigte Person.</strong> ' + B14 + ' Absatz 2 Satz 1: „Arbeitsmittel, die Schäden verursachenden Einflüssen ausgesetzt sind, die zu Gefährdungen der Beschäftigten führen können, hat der Arbeitgeber wiederkehrend von einer zur Prüfung befähigten Person prüfen zu lassen.“ Die Prüfung „muss entsprechend den nach § 3 Absatz 6 ermittelten Fristen stattfinden“ (Satz 2). Zeigt eine Prüfung, dass das Regal nicht bis zur nächsten Prüfung sicher betrieben werden kann, ist die Prüffrist neu festzulegen (Satz 3). Ob Ihr Regal solchen Einflüssen ausgesetzt ist, müssen Sie beurteilen. 208-043: „Der Unternehmer muss also grundsätzlich selbst prüfen, ob seine oder ihre Arbeitsmittel Schäden verursachenden Einflüssen unterliegen“ und ob solche Schäden zu gefährlichen Situationen führen können; trifft beides zu, muss er wiederkehrende Prüfungen durchführen lassen.',
    '<strong>Ebene 3: Kontrolle vor der Verwendung.</strong> Der Arbeitgeber hat dafür zu sorgen, dass Arbeitsmittel „vor ihrer jeweiligen Verwendung auf offensichtliche Mängel, die die sichere Verwendung beeinträchtigen können, kontrolliert werden“ (§ 4 Absatz 5 Satz 3). Das gilt auch, wenn wiederkehrende Prüfungen vorgeschrieben sind (Satz 4). Wer diese Kontrolle durchführt, sagt § 4 nicht.'),
    p('<strong>Wann ist die wiederkehrende Prüfung nach der DGUV nötig?</strong>'),
    ul(['<strong>Beladung mit Gabelstaplern oder sonstigen Flurförderzeugen:</strong> Mit Schäden verursachenden Einflüssen ist „zum Beispiel“ dann zu rechnen (208-043 Abschnitt 1; 208-061 Abschnitt 6.1).',
      '<strong>Kraftbetriebene Regale:</strong> Es ist „immer damit zu rechnen“, auch bei Beladung von Hand (dieselben Stellen).',
      '<strong>Beladung von Hand:</strong> „zwar nicht ausgenommen“, aber „in der Regel“ können Einflüsse oder Gefährdungen ausgeschlossen werden, so dass auf regelmäßige Prüfungen nach § 14 Absatz 2 verzichtet werden kann (208-043 Abschnitt 1).']),
    p('Das gilt laut 208-043 „grundsätzlich für alle Regale“ (genannt: Paletten-, Kragarm-, Fachboden-, Einfahr- und Durchlaufregale). „In der Regel“ ist keine Garantie: Wird ein handbeladenes Fachbodenregal in Ihrem Betrieb angefahren oder bestiegen, gehört das in die Gefährdungsbeurteilung.',
      '<strong>Gibt es eine gesetzliche Jahresfrist?</strong> Nein, nicht im Wortlaut der BetrSichV. Die zwölf Monate kommen laut DGUV Information 208-043 (Abschnitte 1 und 2) aus Norm und Technischer Regel:'),
    ul(['„Die DIN EN 15 635 gibt eine Mindestprüffrist von einem Jahr vor.“',
      'In der TRBS 1201 werde „ein Jahr als bewährte Prüffrist angegeben“.',
      'Die Norm unterscheide zwischen einer „Experteninspektion“, die mindestens alle 12 Monate durch eine „fachkundige Person“ durchzuführen sei, und Inspektionen oder Sichtkontrollen in kürzeren Abständen (wöchentlich oder in Abständen, die der Lagerverantwortliche auf Grundlage einer Risikoanalyse festlegt).']),
    p('Die DGUV Information 208-061 nennt selbst keine Frist; sie verweist für die Prüfinhalte auf DIN EN 15635 und 208-043. Nach § 4 Absatz 3 BetrSichV ist bei Einhaltung der bekannt gegebenen Regeln und Erkenntnisse (dazu gehören die TRBS) davon auszugehen, dass die Anforderungen erfüllt sind; abweichen dürfen Sie, „wenn Sicherheit und Gesundheit durch andere Maßnahmen zumindest in vergleichbarer Weise gewährleistet werden“. Wer eine längere Frist als ein Jahr wählt, sollte die Begründung in der Gefährdungsbeurteilung festhalten (unsere Empfehlung, kein Gesetzestext).',
      '<strong>Keine Zwei-Monats-Toleranz für Regale.</strong> § 14 Absatz 5 regelt Fälligkeit nach Monat und Jahr und lässt eine Prüfung als fristgerecht gelten, wenn sie „spätestens zwei Monate nach dem Fälligkeitstermin“ erfolgt. Der letzte Satz lautet aber: „Dieser Absatz ist nur anzuwenden, soweit es sich um Arbeitsmittel nach Anhang 2 Abschnitt 2 bis 4 und Anhang 3 handelt.“ Regale gehören nicht dazu. Maßstab bleibt § 3 Absatz 6 Satz 3: „Die Fristen für die wiederkehrenden Prüfungen sind so festzulegen, dass die Arbeitsmittel bis zur nächsten festgelegten Prüfung sicher verwendet werden können.“',
      'Mehr zur Prüfung von Arbeitsmitteln insgesamt in ' + GAP + ' und zur Gefährdungsbeurteilung in ' + GGB + '.')),
  ('Welche Prüfungen es gibt', ul([
    '<strong>Prüfung nach Montage.</strong> Wann: vor der erstmaligen Verwendung und „vor jeder Inbetriebnahme nach einer Montage“, wenn die Sicherheit von den Montagebedingungen abhängt. Wer: zur Prüfung befähigte Person. Quelle: § 14 Absatz 1; 208-043 Abschnitt 1.',
    '<strong>Wiederkehrende („regelmäßige“) Prüfung.</strong> Wann: nach den selbst festgelegten Fristen; die DGUV nennt ein Jahr aus Norm und TRBS. Wer: zur Prüfung befähigte Person. Quelle: § 14 Absatz 2; 208-043 Abschnitte 1 bis 3.',
    '<strong>Interne Prüfung.</strong> Wann: in kürzeren Abständen, nach Vorgaben des Lagerverantwortlichen. Wer: meist eigenes Personal, „entsprechend ihrer Prüfaufgabe“ mit den Anforderungen an eine befähigte Person. Quelle: 208-043 Abschnitte 2 und 3.2.',
    '<strong>Prüfung nach prüfpflichtiger Änderung.</strong> Wann: vor der nächsten Verwendung. Wer: zur Prüfung befähigte Person. Quelle: § 14 Absatz 3 Satz 1; § 2 Absatz 9.',
    '<strong>Außerordentliche Prüfung.</strong> Wann: nach außergewöhnlichen Ereignissen mit möglichen schädigenden Auswirkungen, vor der weiteren Verwendung. Wer: zur Prüfung befähigte Person. Quelle: § 14 Absatz 3 Satz 2 und 3.',
    '<strong>Kontrolle vor der Verwendung.</strong> Wann: vor jeder Verwendung, auf offensichtliche Mängel. Wer: in § 4 nicht bestimmt. Quelle: § 4 Absatz 5 Satz 3.']),
    p('<strong>Nach Montage.</strong> 208-043 beschreibt die Prüfung nach § 14 Absatz 1 als eine, die „grundsätzlich nach jeder Montage durchzuführen ist“, mit Schwerpunkt auf der Montage nach Herstellervorgaben.',
      '<strong>Nach Umbau.</strong> Wer Fachhöhen oder Feldweiten ändert, ändert die Tragfähigkeit: Die Tragfähigkeitsangaben müssen „den vorhandenen Feldweiten, den Fachhöhen und evtl. der Anzahl der Felder entsprechen“ (208-043 Abschnitt 4.1). Eine prüfpflichtige Änderung ist „jede Maßnahme, durch welche die Sicherheit eines Arbeitsmittels beeinflusst wird“; auch Instandsetzungen können dazu gehören (§ 2 Absatz 9). Ob eine solche vorliegt, muss der Arbeitgeber bei jeder Änderung beurteilen (' + B10 + ' Absatz 5).',
      '<strong>Nach Unfall.</strong> Als außergewöhnliche Ereignisse nennt § 14 Absatz 3 „insbesondere Unfälle, längere Zeiträume der Nichtverwendung der Arbeitsmittel oder Naturereignisse“. Ein Staplerunfall am Regal ist ein typischer Anlass, wenn er schädigende Auswirkungen auf die Sicherheit haben kann.')),
  ('Wer darf prüfen?', p(
    '§ 2 Absatz 6 BetrSichV: „Zur Prüfung befähigte Person ist eine Person, die durch ihre Berufsausbildung, ihre Berufserfahrung und ihre zeitnahe berufliche Tätigkeit über die erforderlichen Kenntnisse zur Prüfung von Arbeitsmitteln verfügt“. Weitergehende Anforderungen der Anhänge 2 und 3 gibt es für Regale nicht. Welche Voraussetzungen die Person im Einzelnen erfüllen muss, legt der Arbeitgeber fest (§ 3 Absatz 6 Satz 6).',
    'Die DGUV Informationen 208-043 (Abschnitt 3.1) und 208-061 (Abschnitt 6.3) geben dazu die TRBS 1203 wieder:'),
    ul(['Die befähigte Person muss Fachkenntnisse haben, die sie „durch eine abgeschlossene Berufsausbildung, durch Berufserfahrung sowie durch eine zeitnahe berufliche Tätigkeit im Umfeld der anstehenden Prüfung des Prüfgegenstands und eine angemessene Weiterbildung erworben haben“ muss.',
      'Sie darf bei der Prüfung „keinen fachlichen Weisungen unterliegen“ und deswegen nicht benachteiligt werden. Das steht auch in § 14 Absatz 6 BetrSichV.',
      'Diese Anforderungen erfüllen „zum Beispiel qualifizierte und erfahrene Monteure oder Monteurinnen der Hersteller und Wartungsfirmen sowie entsprechend qualifiziertes Personal des Betreibers“.']),
    p('Für die Praxis heißt das:'),
    ul(['Ein externes Prüfunternehmen ist nicht vorgeschrieben; qualifiziertes eigenes Personal kann die Anforderungen erfüllen.',
      'Ein bestimmtes Zertifikat, einen Kurs oder einen Titel wie „Regalinspekteur“ verlangt keiner der gelesenen Texte.',
      '208-043 setzt die „fachkundige Person“ der Norm mit der befähigten Person gleich. In der BetrSichV sind das verschiedene Begriffe (§ 2 Absatz 5 Fachkunde, § 2 Absatz 6 befähigte Person); für die Prüfung verlangt die Verordnung die befähigte Person.',
      'Auch die interne Prüfung muss nach 208-043 Abschnitt 3.2 „entsprechend ihrer Prüfaufgabe“ den Anforderungen an eine befähigte Person genügen. Der Umfang darf kleiner sein: Wird die Regalgeometrie nie verändert, muss bei der internen Prüfung zum Beispiel nicht kontrolliert werden, ob das Regal nach Montageanleitung aufgebaut ist.']),
    p('<strong>Instandsetzen ist nicht prüfen.</strong> Instandhaltungsmaßnahmen dürfen nur von „fachkundigen, beauftragten und unterwiesenen Beschäftigten oder von sonstigen für die Durchführung der Instandhaltungsarbeiten geeigneten Auftragnehmern mit vergleichbarer Qualifikation“ durchgeführt werden (§ 10 Absatz 2 BetrSichV; ebenso 208-061 Abschnitt 7.5).')),
  ('Was geprüft wird', p(
    'Die DGUV Information 208-043 (Abschnitt 4) nennt die wesentlichen Kriterien für regelmäßige und interne Prüfung. Inhaltlich unterscheiden sich beide „grundsätzlich nicht“; bei der internen Prüfung kann der Umfang auf die Teile reduziert werden, an denen Schäden zu erwarten sind, wofür der Lagerverantwortliche Vorgaben macht (Abschnitt 2). Geprüft wird üblicherweise von der Aufstellfläche aus; im unteren Bereich ist „mit den meisten Beschädigungen zu rechnen“. Gibt es Grund zur Annahme, dass auch weiter oben Schäden sind, muss intensiver geprüft werden.',
    'Die Prüfpunkte der DGUV 208-043, nach ihren Nummern:'),
    ul(['<strong>4.1 Aufbau nach Montageanleitung:</strong> Verbände vorhanden und richtig angeordnet; Distanzstücke und Richtung der Verbände wie in der Anleitung; Tragfähigkeitsangaben passend zu Feldweiten, Fachhöhen, Feldzahl; je nach Bauart bei nicht ausgesteiften Regalen mit weniger als vier Feldern Tragfähigkeit um bis zu 30 Prozent mindern.',
      '<strong>4.2 und 4.3 Schäden an Stützen und Verbänden:</strong> grüne, orangefarbene und rote Gefahrenstufe (siehe unten).',
      '<strong>4.4 Träger:</strong> Durchbiegung bei Nennlast höchstens 1/200 der Spannweite (5 mm je Meter); bleibende Verformung unbelastet höchstens 1/1000 (1 mm je Meter); horizontale bleibende Verformung höchstens 2,5 mm je Meter.',
      '<strong>4.5 Lotrechte Stützen:</strong> höchstens 0,5 Prozent Schiefstellung, sofern der Hersteller nichts Strengeres vorgibt.',
      '<strong>4.6 Risse:</strong> gerissene Schweißnähte nur mit genauer Werkstoffkenntnis reparieren; bei Rissen im Grundmaterial Stützen auswechseln.',
      '<strong>4.7 Sicherungen:</strong> Aushebesicherungen vollständig eingelegt (nach DIN EN 15512 mindestens 5000 Newton); Stützen gegen Verschieben gesichert; Anfahrschutz an den Ecken.',
      '<strong>4.8 Boden:</strong> zu weicher Untergrund lässt Stützen einsinken, das Regal wird schief.',
      '<strong>4.9 und 4.10 Lage der Last:</strong> unsymmetrische Last und zu tief eingelagerte Paletten überlasten Träger und Stützen; bei 1 m Trägerabstand ergeben 6 cm Versatz einer Europalette 12 Prozent mehr Beanspruchung.',
      '<strong>4.11 Belastungshinweise:</strong> vorhanden und aktuell.',
      '<strong>4.12 Überladung:</strong> maximale Fachlast nur bei Verteilung über das ganze Fach.',
      '<strong>4.13 Ladeeinheiten:</strong> Ladung und Palette in ordnungsgemäßem Zustand.',
      '<strong>4.14 Maße der Ladeeinheiten:</strong> bis 9 m Höhe seitlich mindestens 75 mm Abstand zu Stützen und zwischen Ladeeinheiten.']),
    p('<strong>Punktlasten.</strong> Die Bemessung geht von einer „reinen Streckenlast“ aus. Liegt stattdessen eine Punktlast in der Fachmitte, verdoppelt sich die Biegespannung, und es dürfte nur noch die halbe Fachlast eingelagert werden. Tabelle 1 der 208-043 (Auszug aus DIN EN 15512) nennt Trägerlastbeiwerte von 1,0 (gleichmäßig verteilt), 2,0 (eine Einzellast in der Mitte) und 1,33 (drei Einzellasten). Gleichmäßig beladene Paletten gelten „näherungsweise als Streckenlast“.',
      '<strong>Lotrecht in 208-061.</strong> Auch 208-061 (Abschnitt 4.2.6) verlangt lotrechte Aufstellung: Abweichungen dürfen „bei voller Beladung nicht mehr als 1/200 der Regalstützenhöhe betragen“. Das entspricht den 0,5 Prozent aus 208-043.',
      '<strong>Freiräume.</strong> Die Abstände in 208-043 stammen aus dem Entwurf DIN EN 15620:2020-02; 208-061 nennt die Norm in der Ausgabe 2021-11, die wir nicht gelesen haben. Maßgeblich für Ihr Regal sind die Herstellerangaben.')),
  ('Schäden bewerten: grün, orange, rot', p(
    'Die DGUV Information 208-043 (Abschnitte 4.2 und 4.3) beschreibt, dass die DIN EN 15635 bei Schäden an Stützen und Verbänden <strong>von Palettenregalen</strong> drei Gefahrenstufen unterscheidet.',
    '<strong>Grenzwerte der grünen Stufe:</strong> Stütze höchstens 3 mm Abweichung auf 1,00 m Länge quer zur Gassenrichtung, 5 mm in Gassenrichtung; Verbände 10 mm je Meter. „Werden die Werte verdoppelt, so wird der maximale Grenzwert für die orangefarbene Gefahrenstufe erreicht. Bei größeren Werten handelt es sich um die rote Gefahrenstufe.“'),
    ul(['<strong>Grün:</strong> nur Überwachung; keine Minderung der Tragfähigkeit; Bauteile gelten als sicher und betriebsfähig. Kennzeichnung (zum Beispiel farbliche Markierung) und Dokumentation „ist dennoch erforderlich“.',
      '<strong>Orange:</strong> gefährliche Beschädigung, „baldmöglichstes Handeln“. Wird das Regal entlastet, darf es vor der Instandsetzung nicht erneut belastet werden.',
      '<strong>Rot:</strong> sehr schwere Beschädigung, „umgehendes Handeln“. „Das Regal ist umgehend zu entlasten und zu sperren, bis die Reparatur durchgeführt wurde.“']),
    p('Eine Frist in Wochen für Orange nennt 208-043 nicht. Legen Sie eine fest, ist das Ihre betriebliche Regel.',
      '<strong>Regale ohne Grenzwerte.</strong> Liegen keine Angaben über zulässige Verformungen vor (genannt: Kragarm- und Einfahrregale), müssen Beschädigungen, die die Sicherheit beeinträchtigen könnten, „in jedem Fall behoben oder das Regal außer Betrieb genommen werden“.',
      '<strong>Rechtlicher Hintergrund.</strong> „Der Arbeitgeber darf Arbeitsmittel nicht zur Verfügung stellen und verwenden lassen, wenn sie Mängel aufweisen, welche die sichere Verwendung beeinträchtigen.“ (' + B5 + ' Absatz 2) Nach 208-061 (Abschnitt 5.1.5) müssen gefährdende Mängel „unverzüglich und sachgerecht behoben werden“; bis dahin sind die Lagereinrichtungen „der Benutzung zu entziehen“. Die Muster-Unfallverhütungsvorschrift DGUV Vorschrift 1 verlangt in § 11 dasselbe bei Mängeln, „durch den für die Versicherten sonst nicht abzuwendende Gefahren entstehen“. ' + AS4 + ' Absatz 1 verlangt, „dass festgestellte Mängel unverzüglich beseitigt werden“, und bei unmittelbarer erheblicher Gefahr, dass die gefährdeten Beschäftigten ihre Tätigkeit unverzüglich einstellen.')),
  ('Belastungsschilder und Tragfähigkeit', p(
    'Nach 208-061 (Abschnitt 4.2.7.1) müssen an ortsfesten und verfahrbaren Regalen und Schränken sowie an solchen mit kraftbetriebenen Inneneinrichtungen „grundsätzlich“ folgende Angaben „deutlich erkennbar und dauerhaft“ angebracht sein: Hersteller oder Einführer, Typbezeichnung, Baujahr oder Kommissionsnummer, zulässige Fach- und Feldlasten, maximale Last der Ladeeinheit und gegebenenfalls elektrische Kenndaten.'),
    ul(['Die Fachlast kann entfallen, wenn stattdessen die maximale Zahl der Ladeeinheiten je Fach und die maximale Last der Ladeeinheit angegeben sind.',
      'Bei Kragarmregalen sind die zulässigen Belastungen der einzelnen Kragarme und Stützen anzugeben (4.2.7.2).',
      'Bei Regalen und Schränken, die von Hand beladen werden und eine Fachlast unter 200 kg oder eine Feldlast unter 1000 kg haben (zum Beispiel Büroregale), kann auf die Angaben verzichtet werden. (Im Original steht „weniger 1000 kg“; das „als“ fehlt.)',
      'Die Fachlast ist die Last, die in ein Fach eingebracht werden kann; die Feldlast ist die Summe der Fachlasten eines Feldes, in der Regel gleichmäßig verteilt.']),
    p('Abschnitt 4 der 208-061 richtet sich vor allem an Hersteller. Bei der Prüfung müssen die Hinweise „vorhanden und aktuell“ sein (208-043 Abschnitt 4.11); nach der dort wiedergegebenen DIN EN 15512 gehören dazu das zulässige Gewicht der Ladeeinheit und die zulässige Feldlast, die Fachlast sei bei verstellbaren Palettenregalen „nicht mehr zwingend erforderlich“. Nach einem Umbau gilt die Musterbetriebsanweisung der 208-061: „bei Änderungen Tragfähigkeit überprüfen und ggf. Tragfähigkeitsangaben ändern“.',
      'Im Betrieb gilt 208-061 Abschnitt 5.1.2: „Die vom Hersteller vorgegebene zulässige Belastung von Lagereinrichtungen und Ladungsträgern darf nicht überschritten und ihre Standsicherheit nicht beeinträchtigt werden. Ladeeinheiten dürfen nicht stoßartig abgesetzt werden.“ Das Anfahren durch Flurförderzeuge ist bei der Bemessung nach der Norm laut 208-043 „in keiner Weise berücksichtigt worden“.')),
  ('Anfahrschutz, Stützenschutz und weitere Sicherungen', p(
    '<strong>Anfahrschutz an den Ecken.</strong> Die beiden DGUV Informationen beschreiben ihn etwas unterschiedlich:'),
    ul(['208-043 (Abschnitt 4.7, Juni 2020): An den Eckbereichen von Regalen, die mit nicht leitliniengeführten Fördermitteln beladen werden, muss ein Anfahrschutz angebracht sein, der mit dem Boden verankert ist und „nicht mit den Regalstützen verbunden sein darf“. „Die Höhe des Anfahrschutzes muss mindestens 400 Millimeter betragen.“',
      '208-061 (Abschnitt 4.2.5, 2023/2024): Ortsfeste Regale, die mit nicht leitliniengeführten Fördermitteln beladen werden, müssen an den Eckbereichen, auch an Durchfahrten, durch einen ausreichend dimensionierten, nicht mit dem Regal verbundenen, gelb-schwarz gekennzeichneten Anfahrschutz gesichert sein (nicht an den Innenseiten ortsfester Endregale bei verfahrbaren Einrichtungen). Als ausreichend dimensioniert „kann“ er gelten, wenn er den betrieblichen Anforderungen genügt, „jedoch mindestens eine kinetische Energie von 400 J aufnehmen kann und mindestens 0,3 m hoch ist“; die Stütze darf dabei nicht berührt werden. Weil Stützen auch weiter oben beschädigt werden: „Es empfiehlt sich daher, Anfahrschutz mit einer Höhe von 400 mm und im Einzelfall auch mehr zu verwenden.“ Und: „Ein defekter oder verformter Anfahrschutz ist zeitnah zu ersetzen.“']),
    p('Wer beide Texte erfüllen will, wählt mindestens 400 mm Höhe und die gelb-schwarze Kennzeichnung. Die ASR A1.3, auf die 208-061 für die Kennzeichnung verweist, haben wir nicht gelesen.',
      '<strong>Stützenschutz.</strong> Weil die Sicherheitsfaktoren der DIN EN 15512 gegenüber früher in Deutschland üblichen Werten „erheblich verringert“ wurden, haben sich laut 208-043 (Abschnitt 8) Stützenschutzeinrichtungen an allen Stützen bewährt; sie dürfen, anders als der Eck-Anfahrschutz, direkt mit den Stützen verbunden sein. Das ist eine Empfehlung.',
      '<strong>Aushebesicherungen.</strong> An Regalen, die mit Fördermitteln beladen werden, müssen die Träger „gegen eine Aushebekraft von mindestens 5000 N gesichert sein“, und die Sicherungen dürfen sich nicht unbeabsichtigt lösen (208-061 Abschnitt 4.2.3.3). 208-043 merkt an, die frühere Regel 108-007 habe mindestens 7500 und höchstens 10000 Newton gefordert.',
      '<strong>Durchschiebesicherung und Herabfallschutz.</strong> Doppelregale, die von zwei Seiten mit nicht leitliniengeführten Fördermitteln beladen werden, brauchen Durchschiebesicherungen, die bis mindestens 150 mm Höhe wirksam sind; sie entfallen bei mindestens 100 mm Sicherheitsabstand zwischen den größten Ladeeinheiten bei mittiger Einlagerung (208-061 Abschnitte 4.2.4.3 und 4.2.4.4). Die nicht zur Beladung vorgesehenen Seiten sind gegen Herabfallen zu sichern (4.2.4.1). Stützen müssen gegen Verschieben gesichert sein, zum Beispiel mit Bodenankern (208-043 Abschnitt 4.7).')),
  ('Mängel beheben und instand setzen', p(
    '<strong>Entlasten.</strong> „Die notwendige Entlastung stark beschädigter Regale muss unverzüglich erfolgen.“ Die Maßnahmen aus dem Prüfprotokoll sind „entsprechend den Vorgaben des Lagerleiters“ durchzuführen (208-043 Abschnitt 6).',
    '<strong>Reparatur durch Dritte.</strong> Nach der Wiedergabe in 208-043 (Abschnitt 7) erlaubt DIN EN 15635 (Abschnitt 9.7.1) Reparaturen nur mit Genehmigung des Lieferanten. Ein Fachausschuss der DGUV kam am 16. Februar 2011 zu dem Ergebnis, dass auch andere Firmen ohne Zustimmung des Herstellers reparieren dürfen, wenn sie dem Betreiber garantieren und bescheinigen, dass die Tragfähigkeit mindestens so gut ist wie im Neuzustand, und auf Anforderung von Behörden einen Tragfähigkeitsnachweis (Berechnung und/oder Versuche) vorlegen. 208-061 (Abschnitt 7.3) formuliert es so: Der Instandsetzer „garantiert und erbringt dem Betreiber den schriftlichen Nachweis, dass die grundlegenden Eigenschaften der Lagereinrichtung nach der Instandsetzung mindestens dem ursprünglichen Betriebszustand der Lagereinrichtung entsprechen“. Auf Anforderung von Behörden oder Unfallversicherungsträgern muss er die Tragfähigkeit nachweisen; für verstellbare Palettenregale ist die Produktnorm die DIN EN 15512.',
    '<strong>Störungen.</strong> Für die Störungsbeseitigung muss vorab ein schriftliches Konzept auf Grundlage der Gefährdungsbeurteilung und der Betriebsanleitung erstellt werden; „grundsätzlich“ nicht unter Last (208-061 Abschnitt 7.2).')),
  ('Im Alltag: Beladen, Verkehrswege, Unterweisung', p(
    'Die DGUV Information 208-061 (Abschnitt 5) enthält Betriebsregeln für jedes Lager:'),
    ul(['Lagergut, besonders Langgut, darf nicht in Verkehrswege hineinragen (5.1.4). § 4 Absatz 4 ArbStättV verlangt, „dass Verkehrswege, Fluchtwege und Notausgänge ständig freigehalten werden“.',
      'Lagereinrichtungen so beladen, dass nichts heraus- oder herabfallen kann; bei Wechsel des Lagerguts anpassen, etwa Tiefenauflagen verstellen (5.1.3).',
      'Regale nur nach Herstelleranleitung durch besonders unterwiesene Personen aufstellen und umbauen; Umbau nur unbeladen (5.2.1.1).',
      'Einfahrregale nur mit geeigneten Flurförderzeugen beladen; sie dürfen nicht betreten werden, worauf hinzuweisen ist (5.2.4), mit dem Verbotszeichen P004 „Für Fußgänger verboten“ (4.3.3.2).',
      'Verfahrbare Regale nur durch beauftragte und unterwiesene Personen in Gang setzen, und erst, wenn niemand in den zu schließenden Gängen ist (5.2.2).',
      'Die Musterbetriebsanweisung (Anhang 4) enthält unter anderem „Lagereinrichtungen nicht mit Flurförderzeugen anfahren“, „Nicht am Regal hochklettern“, „Nicht durch unbelegte Regalfächer (Null-Meter-Ebene) laufen“ und „Festgestellte Schäden an Lagereinrichtungen (betrifft auch den Anfahrschutz) sofort melden“. Sie ist an den Betrieb anzupassen.']),
    p('<strong>Betriebsanweisung und Unterweisung.</strong> Nach 208-061 (Abschnitt 5.1.1) hat der Unternehmer unter Berücksichtigung der Herstelleranleitung eine Gefährdungsbeurteilung durchzuführen und Betriebsanweisungen zu erstellen, deren Inhalte in der Unterweisung vermittelt werden. Rechtlich steht dahinter ' + B12 + ':'),
    ul(['Vor der erstmaligen Verwendung Informationen zu Gefährdungen, Schutzmaßnahmen und Verhalten bei Störungen, Unfällen und Erster Hilfe; tätigkeitsbezogene Unterweisung vor Aufnahme der Verwendung. „Danach hat er in regelmäßigen Abständen, mindestens jedoch einmal jährlich, weitere Unterweisungen durchzuführen. Das Datum einer jeden Unterweisung und die Namen der Unterwiesenen hat er schriftlich festzuhalten.“ (§ 12 Absatz 1)',
      'Eine schriftliche Betriebsanweisung vor der erstmaligen Verwendung (§ 12 Absatz 2 Satz 1). Sie kann durch eine mitgelieferte Gebrauchs- oder Betriebsanleitung ersetzt werden, die entsprechende Informationen enthält (Satz 3); sie entfällt für Arbeitsmittel, für die keine Gebrauchsanleitung nach § 3 Absatz 4 ProdSG mitgeliefert werden muss (Satz 2).',
      'DGUV Vorschrift 1 § 4 Absatz 1: Unterweisung „mindestens aber einmal jährlich“; sie „muss dokumentiert werden“.']),
    p('Mehr dazu in unserer Anleitung zur ' + GUW + '.')),
  ('Besondere Regalformen', p(
    'Abschnitt 4.3 der 208-061 richtet sich vor allem an Hersteller, ist für Sie aber bei Beschaffung und Prüfung ein Maßstab:'),
    ul(['<strong>Standsicherheit von Regalen und Schränken (4.2.1).</strong> Bei ausreichender Tragfähigkeit und lotrechter Aufstellung gelten „im Allgemeinen“ als standsicher: Schränke mit Flügeltüren, wenn die oberste Ablage nicht höher als das Vierfache der Schranktiefe liegt; Regale sowie Schränke mit Schiebe- oder Rolltüren, die von Hand beladen werden, bis zum Fünffachen der Tiefe (in der Fassung Juli 2024 von „Vierfache“ auf „Fünffache“ geändert).',
      '<strong>Kragarmregale (4.3.1).</strong> Kragarme nicht über die äußeren Abstützpunkte des Fußsockels hinaus, außer die Standsicherheit ist anders gesichert (zum Beispiel Verankerung); Langgut darf nicht herausfallen.',
      '<strong>Einfahrregale (4.3.3).</strong> Auflagemaß von 30 mm auf jeder Palettenseite darf nicht unterschritten werden; Regalgassen sind keine Verkehrswege.',
      '<strong>Mehrgeschossige Regaleinrichtungen (4.3.4.2, 5.2.1.2).</strong> Umwehrungen nach ASR A2.1: Horizontallast an der Oberkante mindestens 500 N/m; Höhe mindestens 1,0 m, ab mehr als 12 m Absturzhöhe 1,10 m; geöffnete Geländer nach dem Beladen sofort schließen.',
      '<strong>Verfahrbare Regale (4.3.5).</strong> Standsicherheit auch beim Anfahren und Abbremsen; Abstand zum Fußboden höchstens 15 mm bei Handbeladung oder im Büro- und Archivbereich, 30 mm bei mechanischer Beladung; mit Kraftantrieb Not-Halt-Einrichtung.']),
    p('Leitern in Regalgängen behandelt die DGUV Information 208-016; sie nennt „enge Regalgänge“ als Beispiel für bauliche Gegebenheiten. Siehe unsere Anleitung zu ' + GLT + '.')),
  ('Dokumentation und Aufbewahrung', p(
    '<strong>1. Gefährdungsbeurteilung.</strong> Das Ergebnis ist „vor der erstmaligen Verwendung der Arbeitsmittel zu dokumentieren“ (§ 3 Absatz 8). Mindestens anzugeben sind die Gefährdungen, die Schutzmaßnahmen, wie Sie die Anforderungen einhalten, wenn Sie von den bekannt gegebenen Regeln abweichen, „Art und Umfang der erforderlichen Prüfungen sowie die Fristen der wiederkehrenden Prüfungen“ und das Ergebnis der Wirksamkeitsprüfung. Elektronisch ist erlaubt. Hier gehört also hinein, ob Ihre Regale wiederkehrend geprüft werden, wie oft und von wem. Mehr in unserer Anleitung zur ' + GGB + '.',
    '<strong>2. Prüfergebnis.</strong> Der Arbeitgeber hat dafür zu sorgen, „dass das Ergebnis der Prüfung nach den Absätzen 1 bis 4 aufgezeichnet und mindestens bis zur nächsten Prüfung aufbewahrt wird“ (§ 14 Absatz 7 Satz 1). Mindestinhalt (Satz 2):'),
    ol(['Art der Prüfung,', 'Prüfumfang,', 'Ergebnis der Prüfung,',
      'Name und Unterschrift der zur Prüfung befähigten Person; bei ausschließlich elektronisch übermittelten Dokumenten elektronische Signatur.']),
    p('Aufzeichnungen dürfen elektronisch aufbewahrt werden. Werden Arbeitsmittel nach den Absätzen 1 und 2 an unterschiedlichen Betriebsorten verwendet, ist am Einsatzort ein Nachweis der letzten Prüfung vorzuhalten. 208-043 (Abschnitt 5) empfiehlt eine Tabelle der festgestellten Schäden und Maßnahmen und erwähnt, dass „im Netz verschiedene Apps angeboten“ werden.',
      '<strong>3. Unterweisung.</strong> Datum und Namen der Unterwiesenen schriftlich (§ 12 Absatz 1).',
      '<strong>Wie lange aufbewahren?</strong> Gesetzlich nur „mindestens bis zur nächsten Prüfung“. Wurden Reparaturen durchgeführt, hält 208-043 es für „zweckmäßig“, die Dokumentation über die gesamte Lebensdauer des Regals aufzubewahren, damit jederzeit feststellbar ist, wer was repariert hat. Das ist eine Empfehlung. Fristen aus Steuer- oder Versicherungsrecht haben wir nicht geprüft.')),
  ('Kleinbetriebe', p(
    'Eine allgemeine Ausnahme für kleine Betriebe von § 3 oder § 14 BetrSichV gibt es in den gelesenen Texten nicht. Das ArbSchG lässt den Umfang der Organisation (' + A3 + ' Absatz 2) und der Unterlagen (' + A6 + ' Absatz 1) von der „Art der Tätigkeiten und der Zahl der Beschäftigten“ abhängen; bei gleichartiger Gefährdung genügen zusammengefasste Angaben.'),
    ul(['Ein kleines Lager mit wenigen handbeladenen Regalen braucht nach der DGUV in der Regel keine wiederkehrende Prüfung durch eine befähigte Person. Die Entscheidung muss aber in der Gefährdungsbeurteilung stehen.',
      'Wo Stapler Regale beladen, gilt dasselbe wie im großen Betrieb.',
      'Die Gefährdungsbeurteilung „darf nur von fachkundigen Personen durchgeführt werden“; fehlt Ihnen das Wissen, müssen Sie sich „fachkundig beraten“ lassen (§ 3 Absatz 3 Satz 3 und 4).',
      'Für die Prüfung selbst brauchen auch Sie eine befähigte Person. Die DGUV nennt Monteure der Hersteller und Wartungsfirmen als Beispiel.'])),
  ('Was Gewerbeaufsicht und Berufsgenossenschaft verlangen können', p(
    '<strong>Staatliche Aufsicht (' + A22 + ').</strong> Die zuständige Behörde kann vom Arbeitgeber die zur Überwachung „erforderlichen Auskünfte und die Überlassung von entsprechenden Unterlagen“ verlangen (Absatz 1). Ihre Beauftragten dürfen zu den Betriebs- und Arbeitszeiten Betriebsräume betreten, besichtigen und prüfen, in geschäftliche Unterlagen Einsicht nehmen, „Betriebsanlagen, Arbeitsmittel und persönliche Schutzausrüstungen“ prüfen und Unfallursachen untersuchen; sie können die Begleitung durch den Arbeitgeber verlangen, und der Arbeitgeber hat sie zu unterstützen (Absatz 2). Auskünfte, die Sie selbst oder nahe Angehörige der Gefahr der Verfolgung wegen einer Straftat oder Ordnungswidrigkeit aussetzen würden, dürfen Sie verweigern (Absatz 1 Satz 3). Die Behörde kann im Einzelfall Maßnahmen anordnen (Absatz 3 Satz 1) und, wenn die Anordnung nicht fristgerecht befolgt wird, „die Verwendung oder den Betrieb der von der Anordnung betroffenen Arbeitsmittel untersagen“ (Absatz 3 Satz 3). Welche Behörde in Ihrem Land zuständig ist, steht nicht im Gesetz; die DGUV nennt als Beispiel die Gewerbeaufsicht.',
    '<strong>Unfallversicherungsträger.</strong> Sie überwachen die Unfallverhütung in den Unternehmen und beraten Unternehmer und Versicherte (' + S17 + ' Absatz 1). Nach der Muster-Vorschrift DGUV Vorschrift 1 müssen Sie die Besichtigung „ermöglichen“ (§ 10 Absatz 1), auf Verlangen Auskünfte erteilen (§ 10 Absatz 3) und dem Träger „alle Informationen über die im Betrieb getroffenen Maßnahmen des Arbeitsschutzes auf Wunsch zur Kenntnis zu geben“ (§ 3 Absatz 4). Maßgeblich ist die Vorschrift Ihres eigenen Trägers, die wir nicht gelesen haben.',
    'In der Praxis liegt es nahe, dass nach Gefährdungsbeurteilung, festgelegten Prüffristen, Prüfaufzeichnungen und Unterweisungsnachweisen gefragt wird, weil für sie Dokumentationspflichten bestehen; was eine Behörde konkret anfordert, steht nicht im Gesetz.')),
  ('Bußgelder und Strafen', p(
    'Die DGUV Informationen selbst enthalten keine Bußgelder. Diese ergeben sich aus der BetrSichV in Verbindung mit dem ArbSchG und aus den Unfallverhütungsvorschriften.',
    '<strong>BetrSichV.</strong> Ordnungswidrig „im Sinne des § 25 Absatz 1 Nummer 1 des Arbeitsschutzgesetzes“ handelt nur, wer vorsätzlich oder fahrlässig einen der in ' + B22 + ' Absatz 1 aufgezählten Tatbestände erfüllt. Die Geldbuße beträgt nach ' + A25 + ' Absatz 2 „bis zu fünftausend Euro“. § 25 Absatz 2 ArbSchG unterscheidet im Höchstmaß nicht zwischen Vorsatz und Fahrlässigkeit; deshalb gilt ' + O17 + ' Absatz 2: Fahrlässiges Handeln kann „im Höchstmaß nur mit der Hälfte des angedrohten Höchstbetrages“ geahndet werden, also bis 2.500 Euro.',
    'Für Regale einschlägige Nummern aus § 22 Absatz 1 BetrSichV:'),
    ul(['<strong>Nr. 1:</strong> entgegen § 3 Absatz 1 Satz 1 eine Gefährdung nicht, nicht richtig oder nicht rechtzeitig beurteilt.',
      '<strong>Nr. 5:</strong> entgegen § 3 Absatz 7 Satz 4 eine Gefährdungsbeurteilung nicht oder nicht rechtzeitig aktualisiert.',
      '<strong>Nr. 6:</strong> entgegen § 3 Absatz 8 Satz 1 ein Ergebnis nicht oder nicht rechtzeitig dokumentiert.',
      '<strong>Nr. 7:</strong> entgegen § 4 Absatz 1 ein Arbeitsmittel verwendet.',
      '<strong>Nr. 8:</strong> entgegen § 4 Absatz 4 nicht dafür sorgt, dass Arbeitsmittel, für die in § 14 Prüfungen vorgeschrieben sind, nur verwendet werden, wenn diese Prüfungen durchgeführt und dokumentiert wurden.',
      '<strong>Nr. 9:</strong> entgegen § 5 Absatz 2 ein Arbeitsmittel verwenden lässt (Mängel, die die sichere Verwendung beeinträchtigen).',
      '<strong>Nr. 26:</strong> entgegen § 12 Absatz 1 Satz 2 einen Beschäftigten nicht, nicht richtig, nicht vollständig oder nicht rechtzeitig unterweist.',
      '<strong>Nr. 27:</strong> entgegen § 12 Absatz 2 Satz 1 eine Betriebsanweisung nicht, nicht richtig, nicht vollständig oder nicht rechtzeitig zur Verfügung stellt.',
      '<strong>Nr. 28:</strong> entgegen § 14 Absatz 1 Satz 1 oder Absatz 4 Satz 1 ein Arbeitsmittel nicht oder nicht rechtzeitig prüfen lässt.',
      '<strong>Nr. 29:</strong> entgegen § 14 Absatz 3 Satz 2 ein Arbeitsmittel einer außerordentlichen Prüfung nicht oder nicht rechtzeitig unterziehen lässt.',
      '<strong>Nr. 30:</strong> entgegen § 14 Absatz 7 Satz 1 nicht dafür sorgt, dass ein Ergebnis aufgezeichnet und aufbewahrt wird.',
      '<strong>Nr. 31:</strong> entgegen § 14 Absatz 7 Satz 2 nicht dafür sorgt, dass eine Aufzeichnung die dort genannte Auskunft gibt.']),
    p('Was das für die Regalprüfung heißt:'),
    ol(['<strong>Die versäumte wiederkehrende Prüfung selbst steht nicht in der Liste.</strong> Nummer 28 nennt nur § 14 Absatz 1 Satz 1 (Prüfung vor der erstmaligen Verwendung montageabhängiger Arbeitsmittel) und § 14 Absatz 4 Satz 1 (Anhang 3). § 14 Absatz 2 und Absatz 3 Satz 1 (Prüfung nach prüfpflichtiger Änderung) sind nicht genannt.',
      '<strong>Bußgeldbewehrt ist aber die Verwendung ohne die Prüfung.</strong> Wer ein Regal, für das nach § 14 eine Prüfung vorgeschrieben ist, weiter benutzen lässt, obwohl die Prüfung nicht durchgeführt und dokumentiert wurde, kommt unter Nummer 8 in Betracht. Ob für ein handbeladenes Regal überhaupt eine Prüfung vorgeschrieben ist, hängt an der Frage der Schäden verursachenden Einflüsse.',
      '<strong>Nicht in der Liste</strong> stehen die Kontrolle vor der Verwendung (§ 4 Absatz 5) und die Instandhaltung (§ 10). Bußgeldbewehrt kann aber sein, ein mangelhaftes Regal verwenden zu lassen (Nummer 9).']),
    p('<strong>Behördliche Anordnung.</strong> Wer „als Arbeitgeber oder als verantwortliche Person“ einer vollziehbaren Anordnung nach § 22 Absatz 3 ArbSchG zuwiderhandelt, handelt ordnungswidrig (§ 25 Absatz 1 Nummer 2 Buchstabe a); Geldbuße „bis zu dreißigtausend Euro“ (§ 25 Absatz 2), bei Fahrlässigkeit nach § 17 Absatz 2 OWiG höchstens die Hälfte.',
      '<strong>Strafe.</strong> Wer durch eine in § 22 Absatz 1 BetrSichV bezeichnete vorsätzliche Handlung Leben oder Gesundheit eines Beschäftigten gefährdet, ist nach ' + A26 + ' Nummer 2 strafbar (' + B23 + ' Absatz 1): Freiheitsstrafe bis zu einem Jahr oder Geldstrafe.',
      '<strong>Unfallverhütungsvorschriften.</strong> Ordnungswidrig ist ein Verstoß nur, soweit die Unfallverhütungsvorschrift für einen bestimmten Tatbestand auf § 209 Absatz 1 Nummer 1 SGB VII verweist; Geldbuße bis zu zehntausend Euro (' + S209 + ' Absatz 3). Die Muster-Vorschrift DGUV Vorschrift 1 verweist in § 32 auf „§ 2 Abs. 5, § 12 Abs. 2, § 15 Abs. 2, § 20 Abs. 1, § 24 Abs. 6, § 25 Abs. 1, 4 Nr. 1 oder 3, § 26 Abs. 1 Satz 1 oder Abs. 2 Satz 1, § 27 Abs. 1 Satz 1 Nr. 1 oder 3, Abs. 3, § 29 Abs. 2 Satz 2 oder § 30“. Die Unterweisung (§ 4) und die Maßnahmen bei Mängeln (§ 11) stehen nicht darin. Die Vorschrift Ihres Trägers kann abweichen.',
      'Die Höhe im Einzelfall steht in keinem dieser Texte; die genannten Beträge sind Obergrenzen.')),
  ('Typische Fehler', ol([
    '<strong>Keine Entscheidung zur Prüfpflicht</strong> in der Gefährdungsbeurteilung: ob, wie oft und von wem (§ 3 Absatz 6 und 8).',
    '<strong>Prüfer ohne festgelegte Voraussetzungen</strong> (§ 3 Absatz 6 Satz 6).',
    '<strong>Protokoll ohne Umfang oder Unterschrift.</strong> Ein Zettel „Regale in Ordnung“ erfüllt § 14 Absatz 7 nicht.',
    '<strong>Grüne Schäden weder gekennzeichnet noch dokumentiert</strong>, obwohl die DGUV beides „dennoch erforderlich“ nennt.',
    '<strong>Rotes Regal bleibt beladen</strong> oder wird nur „bald“ entlastet.',
    '<strong>Umbau ohne neue Tragfähigkeitsklärung:</strong> Fachhöhen ändern sich, das Schild bleibt.',
    '<strong>Anfahrschutz an der Stütze befestigt</strong> oder verformt weiter im Einsatz.',
    '<strong>Punktlasten und zu tief eingelagerte Paletten.</strong>',
    '<strong>Schweißen oder Richten ohne Werkstoffkenntnis</strong> (208-043 Abschnitt 4.6).',
    '<strong>Zwei Monate Toleranz angenommen</strong>, obwohl § 14 Absatz 5 für Regale nicht gilt.',
    '<strong>Verweis auf die zurückgezogene DGUV Regel 108-007.</strong>',
    '<strong>Reparatur ohne schriftlichen Nachweis</strong> des Instandsetzers.'])),
  ('Beispiel, erfunden: Jahresprüfung im Lager der Muster Werkzeughandel GmbH', p(
    'Alle Namen und Zahlen sind erfunden. Die Grenzwerte sind die der DGUV 208-043; alle Rechnungen wurden mit Python geprüft.',
    '<strong>Ausgangslage.</strong> Die Muster Werkzeughandel GmbH (14 Beschäftigte) hat in Halle 2 sechs Reihen verstellbares Palettenregal, beladen mit einem Gegengewichtsstapler. Die Gefährdungsbeurteilung legt fest: wiederkehrende Prüfung durch eine befähigte Person alle 12 Monate (Begründung: Die DGUV nennt für Norm und TRBS ein Jahr), interne Sichtprüfung wöchentlich montags durch den Lagerleiter. Voraussetzungen der befähigten Person (betrieblich festgelegt): abgeschlossene Berufsausbildung, mehrjährige Erfahrung mit Palettenregalen, zeitnahe Tätigkeit, Weiterbildung.',
    '<strong>Prüftag.</strong> Donnerstag, 14. Januar 2027. Prüferin: Frau Beispiel, externe befähigte Person einer Regalwartungsfirma. Reihe 3: Stützenhöhe 6,0 m, Trägerspannweite 2,70 m, Ladeeinheit 800 mm breit.'),
    ol(['<strong>Stütze R3 F7, quer zur Gasse:</strong> 4 mm auf 1 m. Grenzwert: grün bis 3 mm, orange bis 6 mm. Bewertung: orange.',
      '<strong>Dieselbe Stütze, in Gassenrichtung:</strong> 4 mm auf 1 m. Grenzwert: grün bis 5 mm. Bewertung: grün.',
      '<strong>Diagonalverband R4:</strong> 22 mm je m. Grenzwert: grün bis 10, orange bis 20 mm je m. Bewertung: rot.',
      '<strong>Träger R3, voll beladen:</strong> 16 mm Durchbiegung. Grenzwert: 1/200 von 2.700 mm = 13,5 mm. Bewertung: überschritten, entlasten.',
      '<strong>Derselbe Träger, entlastet:</strong> 3,5 mm bleibend. Grenzwert: 1/1000 von 2.700 mm = 2,7 mm. Bewertung: überschritten, ersetzen (betriebliche Festlegung).',
      '<strong>Stütze R5, lotrecht:</strong> 36 mm auf 6.000 mm (0,6 Prozent). Grenzwert: 0,5 Prozent = 30 mm. Bewertung: überschritten, entlasten, ausrichten.',
      '<strong>Eck-Anfahrschutz R1:</strong> fehlt. Soll: vorhanden, verankert, nicht mit der Stütze verbunden. Maßnahme: montieren.',
      '<strong>Belastungsschild R5:</strong> nicht lesbar. Soll: vorhanden und aktuell. Maßnahme: erneuern.',
      '<strong>Seitliche Abstände, Feld 3:</strong> Rechenprobe. Grenzwert: mindestens 75 mm bis 9 m Höhe. 3 mal 800 mm plus 4 mal 75 mm = 2.700 mm: kein Spielraum.']),
    p('<strong>Festlegungen des Betriebs</strong> (nicht aus dem Gesetz): Position 3 sowie 4 und 5 sofort entlasten und sperren; Position 1 nach Entlastung vor der Instandsetzung nicht wieder belasten; Position 6 entlasten, ausrichten, nach Kontrolle freigeben; Positionen 7 und 8 bis Ende Januar 2027. Die Stütze repariert eine Fremdfirma mit schriftlicher Bescheinigung der Tragfähigkeit (208-043 Abschnitt 7). Frau Beispiel unterschreibt das Protokoll. Aufbewahrung bis zur nächsten Prüfung im Januar 2028, wegen der Reparatur länger.',
      '<strong>Was das Beispiel zeigt.</strong> Eine Prüfung liefert Grün, Orange und Rot nebeneinander: Rot und die Trägerschäden führen zur Sperrung, Orange zu baldigem Handeln ohne erneute Belastung, Grün zu Kennzeichnung und Dokumentation.')),
  ('Vorlage: Prüfprotokoll für Regale', p(
    'Das Gerüst folgt dem „Muster für die Dokumentation einer Prüfung“ der DGUV 208-043 (Abschnitt 6) mit erfundenen Daten. Pflichtangaben nach § 14 Absatz 7 sind mit * markiert.'),
    ul(['<strong>Betrieb, Ort, Gebäude:</strong> Muster Werkzeughandel GmbH, Musterstadt, Halle 2',
      '<strong>Regalart, Hersteller, Typ:</strong> Palettenregal, Regalbau Beispiel AG, Typ XYZ 20',
      '<strong>Max. Feldlast, max. Fachlast:</strong> 20 t, 2,25 t (Werte aus dem DGUV-Muster)',
      '<strong>Montage- und Betriebsanleitung vorhanden:</strong> ja',
      '<strong>Art der Prüfung *:</strong> wiederkehrende Prüfung nach § 14 Absatz 2 BetrSichV',
      '<strong>Prüfumfang *:</strong> Reihen 1 bis 6, Prüfpunkte 4.1 bis 4.14 der DGUV 208-043, Sicht und Messung von der Aufstellfläche',
      '<strong>Datum:</strong> 14. Januar 2027',
      '<strong>Ergebnis *:</strong> 1 Verband rot, 1 Stütze orange, Träger über Grenzwert, 1 Stütze schief, 1 Anfahrschutz fehlt, 1 Schild unlesbar',
      '<strong>Name und Unterschrift der befähigten Person *:</strong> Frau Beispiel, Unterschrift',
      '<strong>Nächste Prüfung (Monat/Jahr):</strong> Januar 2028 (betriebliche Festlegung)']),
    p('<strong>Kürzel der DGUV:</strong> Prüfgegenstand B Belastungsangaben, D Diagonalverband, E Eck-Anfahrschutz, L lotrechter Zustand, LaPa Lage Palette/Ware, S Stütze, Se seitliche Herabfallsicherung, Si Sicherungsstift, T Traverse, V Verankerung. Mangel b beschädigt, f fehlt, u unsymmetrisch eingelagert. Maßnahme i instand setzen, m montieren, e ersetzen, z zentrisch einlagern.',
      'Die Zeilen der Mängelliste im Beispiel (Position, Reihe, Platz; Gegenstand, Mangel, Stufe; Maßnahme; Bemerkung):'),
    ul(['1, R3, P7: S, b, orange; Maßnahme i; quer 4 mm je m; nicht erneut belasten.',
      '2, R4, P12: D, b, rot; Maßnahme e; 22 mm je m; sofort entlasten und sperren.',
      '3, R3, alle: T, b; Maßnahme e; 16 mm unter Last, 3,5 mm bleibend; Fach entlasten.',
      '4, R5, P9: L; Maßnahme i; 36 mm bei 6,0 m; ausrichten, Felder entlasten.',
      '5, R1, Ecke: E, f; Maßnahme m; Anfahrschutz fehlt.',
      '6, R5, alle: B, b; Maßnahme e; Schild unlesbar.']),
    p('<strong>Checkliste für die interne Sichtprüfung</strong> (unsere Zusammenstellung aus 208-043; die Abstände legt der Lagerverantwortliche fest):'),
    ul(['Stützen und Verbände verbogen, angefahren, Lack abgeschabt?',
      'Träger sichtbar durchgebogen (Blick vom Gassenende)?',
      'Aushebesicherungen vollständig eingelegt?',
      'Anfahr- und Stützenschutz vorhanden und unverformt?',
      'Paletten nicht zu tief, nicht schief, nichts überstehend?',
      'Belastungsschild vorhanden und lesbar, Fachlast eingehalten, keine Punktlasten?',
      'Verkehrswege frei?',
      'Beschädigtes Regal gekennzeichnet, gesperrt, gemeldet?'])),
  ('Wie Sie das im Alltag dokumentieren', p(
    'Protokolle, Sichtkontrollen, Meldungen und Maßnahmen können Sie auf Papier, in einer Tabelle oder digital führen; 208-043 nennt elektronische Dokumentation ausdrücklich als möglich. Entscheidend sind die Angaben nach § 14 Absatz 7 BetrSichV und bei ausschließlich elektronisch übermittelten Dokumenten die elektronische Signatur der befähigten Person. Auch eine Erfassung per Telefon, bei der die prüfende Person Fotos und Messwerte je Regalplatz einträgt, kann diese Angaben aufnehmen; ob das genügt, richtet sich nach § 14 Absatz 7, nicht nach dem Werkzeug.',
    'Mit Quickler beantworten Sie die Fragen der Checkliste per WhatsApp oder Telegram und bekommen das Protokoll als PDF oder Word. Die Prüfung durch die befähigte Person ersetzt das nicht.')),
  ('Verwandte Anleitungen', ul([GAP, GGB, GUW, GGS, GLT, GBR])),
 ],
 faq=[
  ('Ist die Regalprüfung gesetzlich vorgeschrieben?', 'Mit einer Bedingung. Der Arbeitgeber muss Art, Umfang und Fristen der Prüfungen festlegen (§ 3 Absatz 6 BetrSichV) und Arbeitsmittel, die Schäden verursachenden Einflüssen mit Gefährdungen ausgesetzt sind, wiederkehrend von einer befähigten Person prüfen lassen (§ 14 Absatz 2). Einen Satz, der jährliche Regalprüfungen anordnet, enthält die BetrSichV nicht.'),
  ('Muss jedes Regal jährlich geprüft werden?', 'Nein. Bei Staplerbeladung ist nach der DGUV „zum Beispiel“ mit schädigenden Einflüssen zu rechnen, bei kraftbetriebenen Regalen immer; bei Handbeladung kann „in der Regel“ verzichtet werden. Das eine Jahr nennt die DGUV 208-043 als Mindestfrist der DIN EN 15635 und bewährte Frist der TRBS 1201.'),
  ('Gilt das auch für Fachboden-, Laden- und Büroregale?', 'Ja, auch sie sind Lagereinrichtungen, und die Überlegung gilt laut 208-043 „grundsätzlich für alle Regale“. Werden sie von Hand beladen, ist eine wiederkehrende Prüfung in der Regel nicht nötig; die Kontrolle vor der Verwendung und die Beseitigung von Mängeln bleiben.'),
  ('Wer darf prüfen? Brauche ich ein Zertifikat?', 'Eine zur Prüfung befähigte Person (§ 2 Absatz 6), deren Voraussetzungen der Arbeitgeber festlegt (§ 3 Absatz 6 Satz 6). Ein bestimmtes Zertifikat verlangt keiner der gelesenen Texte.'),
  ('Darf mein eigener Lagerleiter prüfen?', 'Ja, wenn er die festgelegten Voraussetzungen erfüllt; die DGUV nennt „entsprechend qualifiziertes Personal des Betreibers“ ausdrücklich. Bei der Prüfung unterliegt er keinen fachlichen Weisungen und darf deswegen nicht benachteiligt werden (§ 14 Absatz 6).'),
  ('Was ist der Unterschied zwischen Kontrolle, interner Prüfung und regelmäßiger Prüfung?', 'Die Kontrolle vor jeder Verwendung betrifft „offensichtliche Mängel“ (§ 4 Absatz 5). Die interne Prüfung findet in kürzeren Abständen statt, die regelmäßige Prüfung entspricht der Experteninspektion der Norm. Inhaltlich unterscheiden sich die beiden Prüfungen „grundsätzlich nicht“, die interne darf aber im Umfang reduziert sein.'),
  ('Was bedeuten grün, orange und rot?', 'Grün: nur Überwachung, aber kennzeichnen und dokumentieren. Orange: „baldmöglichstes Handeln“, nach Entlastung nicht vor der Instandsetzung wieder belasten. Rot: umgehend entlasten und sperren, bis repariert ist.'),
  ('Wann muss ich ein Regal sofort sperren?', 'Bei Rot. Allgemein gilt: Arbeitsmittel mit Mängeln, die die sichere Verwendung beeinträchtigen, dürfen nicht verwendet werden (§ 5 Absatz 2 BetrSichV), und gefährdende Mängel sind bis zur Behebung der Benutzung zu entziehen (208-061 Abschnitt 5.1.5).'),
  ('Darf ich eine verbogene Stütze richten oder schweißen?', 'Gerissene Schweißnähte nur mit genauer Werkstoffkenntnis, bei Rissen im Grundmaterial sind Stützen auszuwechseln (208-043 Abschnitt 4.6). Eine Instandsetzung ist zulässig, wenn der Instandsetzer schriftlich nachweist, dass der ursprüngliche Zustand mindestens erreicht ist (208-061 Abschnitt 7.3). Ob Richten bei Ihrem Regaltyp zulässig ist, steht nicht in den gelesenen Texten.'),
  ('Muss an jedem Regal ein Belastungsschild hängen?', 'Nach 208-061 grundsätzlich ja; bei handbeladenen Regalen mit Fachlast unter 200 kg oder Feldlast unter 1000 kg kann darauf verzichtet werden. Ein fehlendes Schild gehört als Mangel ins Protokoll.'),
  ('Wie hoch muss der Anfahrschutz sein?', '208-043 sagt mindestens 400 mm. 208-061 nennt mindestens 0,3 m und 400 J als Maßstab für „ausreichend dimensioniert“ und empfiehlt 400 mm. Er darf nicht mit dem Regal verbunden sein; 208-061 verlangt zusätzlich die gelb-schwarze Kennzeichnung.'),
  ('Wie lange muss ich Prüfprotokolle aufbewahren?', 'Mindestens bis zur nächsten Prüfung (§ 14 Absatz 7). Bei reparierten Regalen empfiehlt 208-043 die Aufbewahrung über die gesamte Lebensdauer.'),
  ('Was muss im Protokoll stehen?', 'Art der Prüfung, Prüfumfang, Ergebnis sowie Name und Unterschrift der befähigten Person, bei ausschließlich elektronisch übermittelten Dokumenten die elektronische Signatur (§ 14 Absatz 7 Satz 2). Elektronische Aufbewahrung ist erlaubt (Satz 3).'),
  ('Was ist nach einem Umbau zu tun?', 'Tragfähigkeitsangaben an die neuen Fachhöhen und Feldweiten anpassen (208-043 Abschnitt 4.1); umbauen nur unbeladen und durch unterwiesene Personen (208-061 Abschnitt 5.2.1.1). Ist der Umbau eine prüfpflichtige Änderung, ist vor der nächsten Verwendung eine Prüfung durch eine befähigte Person nötig (§ 14 Absatz 3 Satz 1).'),
  ('Was gilt nach einem Staplerunfall am Regal?', 'Kann der Unfall die Sicherheit beeinträchtigen, ist vor der weiteren Verwendung eine außerordentliche Prüfung durch eine befähigte Person nötig (§ 14 Absatz 3 Satz 2 und 3). Wer sie unterlässt, handelt ordnungswidrig nach § 22 Absatz 1 Nummer 29.'),
  ('Gilt die Zwei-Monats-Toleranz auch für Regale?', 'Nein. § 14 Absatz 5 gilt nur für Arbeitsmittel nach Anhang 2 Abschnitt 2 bis 4 und Anhang 3.'),
  ('Was kostet eine versäumte Regalprüfung?', 'Das Versäumen der wiederkehrenden Prüfung nach § 14 Absatz 2 steht nicht in § 22 Absatz 1 BetrSichV. Wer das Regal trotzdem weiter verwenden lässt, kommt unter Nummer 8 in Betracht: bis 5.000 Euro (§ 25 Absatz 2 ArbSchG), bei Fahrlässigkeit bis 2.500 Euro (§ 17 Absatz 2 OWiG).'),
  ('Welche anderen Bußgelder drohen?', 'Unter anderem für fehlende oder fehlerhafte Gefährdungsbeurteilung (Nummern 1, 5, 6), mangelhafte Regale in Benutzung (Nummer 9), fehlende Unterweisung oder Betriebsanweisung (Nummern 26, 27) und fehlende Prüfaufzeichnungen (Nummern 30, 31), jeweils bis 5.000 Euro. Eine nicht befolgte Behördenanordnung kann bis 30.000 Euro kosten.'),
  ('Wie oft muss ich zu Regalen unterweisen?', 'Vor Aufnahme der Tätigkeit und danach mindestens einmal jährlich, mit Datum und Namen schriftlich festgehalten (§ 12 Absatz 1 BetrSichV). Eine Musterbetriebsanweisung steht in 208-061 Anhang 4.'),
  ('Was darf die Gewerbeaufsicht bei einer Kontrolle?', 'Auskünfte und Unterlagen verlangen, Betriebsräume betreten, Arbeitsmittel prüfen und in Unterlagen Einsicht nehmen (§ 22 ArbSchG). Sie kann Maßnahmen anordnen und die Verwendung eines Arbeitsmittels untersagen, wenn eine Anordnung nicht befolgt wird.'),
  ('Was darf die Berufsgenossenschaft?', 'Sie überwacht und berät (§ 17 SGB VII). Nach der Muster-Vorschrift DGUV Vorschrift 1 müssen Sie die Besichtigung ermöglichen und auf Verlangen Auskünfte geben.'),
  ('Gibt es Erleichterungen für kleine Betriebe?', 'Keine allgemeine Ausnahme. Der Aufwand der Unterlagen richtet sich nach Art der Tätigkeiten und Zahl der Beschäftigten (§ 6 Absatz 1 ArbSchG), und kleine handbeladene Regale brauchen in der Regel keine wiederkehrende Prüfung.'),
  ('Wir mieten Halle und Regale. Wer prüft?', 'Das regeln die gelesenen Texte nicht ausdrücklich. Die Pflichten treffen den Arbeitgeber, dessen Beschäftigte die Regale verwenden; wer die Prüfung organisiert und bezahlt, ist Vertragssache.'),
  ('Ist die DGUV Regel 108-007 noch gültig?', 'Nein. Laut Katalog der DGUV wurde sie zurückgezogen. Die DGUV Information 208-061 ist aus ihr entstanden.'),
  ('Was kostet Quickler?', PRICE),
 ])

# Das Problem / So löst Quickler das (17 Dec 2026)
solve(GUIDE,
 ptitle='Keine feste gesetzliche Frist, aber eine Bewertung je Regal',
 ptext='Eine feste gesetzliche Frist für die Regalprüfung steht in der BetrSichV nicht; der Arbeitgeber legt Art, Umfang und Fristen selbst fest (§ 3 Absatz 6). Das eine Jahr, das überall genannt wird, schreibt die DGUV der Norm DIN EN 15635 und der TRBS 1201 zu, die wir nicht selbst lesen konnten. Ein rot bewertetes Regal ist „umgehend zu entlasten und zu sperren“. Bei vielen Regalen und Gängen muss jede Bewertung ihrem Regal zugeordnet bleiben.',
 stitle='Bewertung grün, orange oder rot je Regal und Gang festhalten',
 s1='Bauen Sie den Check aus Ihrem Prüfprotokoll für Regale. Die Fragen je Regal oder Gang: Nummer, Belastungsschild vorhanden, Schäden an Stützen und Traversen, Bewertung (grün, orange, rot), Datum der letzten Prüfung durch die befähigte Person.',
 s2='Senden Sie den Check an die Person im Lager und lassen Sie ihn sich an den Tagen wiederholen, die Sie wählen, zum Beispiel monatlich. Die Frist der Prüfung durch die befähigte Person legen Sie selbst fest.',
 s3='Die Person fotografiert jeden Schaden mit dem Regal im Bild und sagt per Sprachnachricht, in welchem Gang er ist.',
 s4='Je Regal stehen Bewertung und Foto mit Datum da, dazu wer es wann geschickt hat. Eine rote Bewertung kommt nach Ihrer Regel sofort auf die Liste zu erledigen, mit dem Satz aus der Sprachnachricht.',
 s5='Teilen Sie den Link, den jeder ohne Login öffnen kann, oder laden Sie das Protokoll als PDF oder Tabelle herunter.',
 closing='Es bewertet keinen Schaden, ersetzt nicht die befähigte Person und spricht nicht für die Gewerbeaufsicht oder die Berufsgenossenschaft.',
)
