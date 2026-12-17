# German law guide: Biologische Arbeitsstoffe (BioStoffV) (5 Dec 2026). Reviewed note:
# areas/website/country-notes/de-biostoffe-biostoffv.md, review log de-l6-review-bio.md.
# Sources as on gesetze-im-internet.de on 5 Dec 2026: BioStoffV (Zuletzt geändert durch Art. 2 V v. 11.5.2026 I Nr. 136),
# ArbMedVV (Zuletzt geändert durch Art. 1 V v. 11.5.2026 I Nr. 136), ArbSchG (Zuletzt geändert durch Art. 7 G v. 22.12.2025 I Nr. 369),
# OWiG § 17 Abs. 2, JArbSchG (Zuletzt geändert durch Art. 53 G v. 23.10.2024 I Nr. 323). baua.de (TRBA) HTTP 403, nicht gelesen.
from country_guides_de_common import base, PRICE, gl, gii, ol, ul, p, a, solve, solve

B = 'biostoffv_2013/'
def bs(n): return gii(B + f'__{n}.html', f'BioStoffV § {n}')
B2, B3, B4, B5, B6, B7, B8, B9, B11, B13, B14, B17, B20, B21 = [bs(n) for n in (2, 3, 4, 5, 6, 7, 8, 9, 11, 13, 14, 17, 20, 21)]
BVOLL = gii(B + 'BJNR251410013.html', 'BioStoffV im Volltext')
AMV = gii('arbmedvv/BJNR276810008.html', 'ArbMedVV im Volltext')
AMVA = gii('arbmedvv/anhang.html', 'ArbMedVV Anhang Teil 2')
ASV = gii('arbschg/BJNR124610996.html', 'ArbSchG im Volltext')
AS25 = gii('arbschg/__25.html', 'ArbSchG § 25')
AS26 = gii('arbschg/__26.html', 'ArbSchG § 26')
O17 = gii('owig_1968/__17.html', 'OWiG § 17')
JV = gii('jarbschg/BJNR009650976.html', 'JArbSchG im Volltext')
J22 = gii('jarbschg/__22.html', 'JArbSchG § 22')
GGB = gl('gefaehrdungsbeurteilung', 'unserem Leitfaden zur Gefährdungsbeurteilung')
GUW = gl('unterweisung-arbeitsschutz', 'unserem Leitfaden zur Unterweisung')
GVO = gl('arbeitsmedizinische-vorsorge-arbmedvv', 'unserem Leitfaden zur arbeitsmedizinischen Vorsorge')
GJU = gl('jugendarbeitsschutz-jarbschg-nachweise', 'unserem Leitfaden zum Jugendarbeitsschutz')

GUIDE = base('biostoffe-biostoffverordnung-betriebsanweisung',
 title='Biostoffe am Arbeitsplatz: Gefährdungsbeurteilung, Betriebsanweisung, Vorsorge | Quickler',
 desc='Biostoffverordnung für Pflege, Kita und Reinigung: gelesen und erklärt. Gefährdungsbeurteilung, Biostoffverzeichnis, Betriebsanweisung, jährliche Unterweisung, Vorsorge, Bußgelder. Mit Beispiel und Quellenangaben.',
 h1='Biologische Arbeitsstoffe: Gefährdungsbeurteilung, Betriebsanweisung, Unterweisung und Vorsorge.',
 lede='Wer in Pflege, Kita, Reinigung oder Abfall und Abwasser arbeiten lässt, hat es oft mit Biostoffen zu tun, auch wenn niemand im Labor steht. Die Biostoffverordnung verlangt vor Aufnahme der Tätigkeit eine dokumentierte Gefährdungsbeurteilung, eine schriftliche Betriebsanweisung, eine Unterweisung mindestens jährlich mit Unterschrift und, je nach Tätigkeit, arbeitsmedizinische Vorsorge. Hier lesen Sie, was der Text sagt, welche Fristen er nennt, welche Verstöße als Ordnungswidrigkeit aufgeführt sind und was wir nicht lesen konnten. Dies ist eine Erklärung der amtlichen Texte, keine Rechtsberatung.',
 take=['Prüfen Sie, ob bei der Arbeit Biostoffe auftreten oder freigesetzt werden können und Ihre Beschäftigten damit in Kontakt kommen können. Dann gilt die Verordnung, auch ohne Labor und ohne Mindestbetriebsgröße.',
  'Beurteilen Sie die Gefährdung vor Aufnahme der Tätigkeit, fachkundig, und dokumentieren Sie sie. Überprüfen Sie sie mindestens jedes zweite Jahr und vermerken Sie das Datum der Überprüfung.',
  'Führen Sie ein Biostoffverzeichnis, soweit die Biostoffe bekannt sind, mit Risikogruppe und sensibilisierenden oder toxischen Wirkungen.',
  'Erstellen Sie eine schriftliche Betriebsanweisung, arbeitsbereichs- und biostoffbezogen, und unterweisen Sie mündlich vor Aufnahme der Beschäftigung und danach mindestens jährlich. Halten Sie Inhalt und Zeitpunkt schriftlich fest und lassen Sie unterschreiben.',
  'Prüfen Sie die Funktion technischer Schutzmaßnahmen regelmäßig, die Wirksamkeit mindestens jedes zweite Jahr, und vermerken Sie Ergebnis und Datum in der Dokumentation.',
  'Legen Sie ein Verfahren für Unfallmeldungen und Nadelstichverletzungen fest, und veranlassen oder bieten Sie arbeitsmedizinische Vorsorge nach dem Anhang der ArbMedVV an.'],
 panels=[
  ('Das Wichtigste in Kürze', ul([
    'Die Verordnung gilt für Tätigkeiten mit Biostoffen, also auch für Arbeiten, bei denen Biostoffe nur auftreten oder freigesetzt werden (' + B2 + ' Absatz 7 Nummer 2), zum Beispiel Reinigung, Abfall und Abwasser (Beispiele in ' + B6 + ' Absatz 1) und Pflege (§ 2 Absatz 14, § 9 Absatz 5). Eine Mindestbetriebsgröße gibt es nicht.',
    'Der Arbeitgeber beurteilt die Gefährdung „vor Aufnahme der Tätigkeit“, fachkundig (' + B4 + ' Absatz 1), überprüft sie „mindestens jedes zweite Jahr“ und aktualisiert sie bei Bedarf (§ 4 Absatz 2) und dokumentiert sie „unabhängig von der Zahl der Beschäftigten“ (' + B7 + ' Absatz 1).',
    'Zur Dokumentation gehört ein Biostoffverzeichnis, soweit die Stoffe bekannt sind, mit Risikogruppe und sensibilisierenden oder toxischen Wirkungen (§ 7 Absatz 2).',
    'Schriftliche Betriebsanweisung, arbeitsbereichs- und biostoffbezogen, vor Aufnahme der Tätigkeit (' + B14 + ' Absatz 1). Unterweisung mündlich, vor Aufnahme der Beschäftigung und „danach mindestens jährlich“; Inhalt und Zeitpunkt schriftlich festhalten, Unterschrift der Unterwiesenen (§ 14 Absatz 2 und 3).',
    'Die Funktion technischer Schutzmaßnahmen „regelmäßig“ und deren Wirksamkeit „mindestens jedes zweite Jahr“ prüfen; Ergebnis und Datum in der Dokumentation vermerken (' + B8 + ' Absatz 6).',
    'Arbeitsmedizinische Vorsorge: Pflichtvorsorge oder Angebotsvorsorge je nach Tätigkeit (' + AMVA + '); in Pflegeeinrichtungen und Kitas nennt der Anhang konkrete Tätigkeiten und Krankheitserreger.',
    'Bußgeld: Die Verordnung nennt die Tatbestände (' + B20 + ' Absatz 1); die Höhe steht im Arbeitsschutzgesetz: bis zu 5.000 Euro (' + AS25 + ' Absatz 2 für Fälle nach Absatz 1 Nummer 1), bei Fahrlässigkeit bis 2.500 Euro (' + O17 + ' Absatz 2). Die jährliche Wiederholung und die Unterschrift (§ 14 Absatz 3) stehen nicht in der Bußgeldliste.']),
   p('Stand der Texte: 5. Dezember 2026. Dies ist eine Erklärung der amtlichen Texte, keine Rechtsberatung. Was wir nicht lesen konnten oder dem Text nicht entnehmen konnten, steht ausdrücklich dabei und wird nicht als Tatsache behauptet.')),

  ('Quellen: was gelesen wurde, was nicht',
   p('Am 5. Dezember 2026 live von gesetze-im-internet.de gelesen (der Stand steht jeweils dabei):'),
   ul(['Biostoffverordnung (BioStoffV) vom 15. Juli 2013, Stand: „Zuletzt geändert durch Art. 2 V v. 11.5.2026 I Nr. 136“, §§ 1 bis 17, 19 Absatz 4, 20 bis 22: ' + BVOLL,
     'Verordnung zur arbeitsmedizinischen Vorsorge (ArbMedVV), Stand: „Zuletzt geändert durch Art. 1 V v. 11.5.2026 I Nr. 136“, §§ 4, 5, 10 und Anhang Teil 2 (Tätigkeiten mit biologischen Arbeitsstoffen): ' + AMV + ' und ' + AMVA,
     'Arbeitsschutzgesetz (ArbSchG), Stand: „Zuletzt geändert durch Art. 7 G v. 22.12.2025 I Nr. 369“, §§ 25, 26: ' + ASV,
     'Gesetz über Ordnungswidrigkeiten (OWiG) § 17 Absatz 2: ' + O17,
     'Jugendarbeitsschutzgesetz (JArbSchG), Stand: „Zuletzt geändert durch Art. 53 G v. 23.10.2024 I Nr. 323“, § 22: ' + JV]),
   p('Nicht gelesen: Die Technischen Regeln für Biologische Arbeitsstoffe (TRBA 250 „Biologische Arbeitsstoffe im Gesundheitsdienst und in der Wohlfahrtspflege“, TRBA 400 „Handlungsanleitung zur Gefährdungsbeurteilung“, TRBA 500, TRBA 466 Einstufungen) auf baua.de. Der Server antwortete mit HTTP 403; das haben wir nicht umgangen. Ihr Inhalt steht deshalb nicht als Tatsache in diesem Leitfaden. Die Verordnung räumt den nach § 19 Absatz 4 Nummer 1 bekannt gegebenen Regeln Vermutungswirkung ein (§ 8 Absatz 5), nennt aber die TRBA nicht beim Namen. Ebenfalls nicht gelesen: Anhang III der Richtlinie 2000/54/EG (Einstufungsliste der Risikogruppen), DGUV Regeln und Informationen zu Biostoffen und das Infektionsschutzgesetz im Einzelnen.')),

  ('Was ist ein Biostoff, was ist eine Tätigkeit?',
   p('Biostoffe sind Mikroorganismen, Zellkulturen und Endoparasiten, „die den Menschen durch Infektionen, infektionsbedingte akute oder chronische Krankheiten, Toxinbildung oder sensibilisierende Wirkungen gefährden können“ (' + B2 + ' Absatz 1).'),
   p('Tätigkeiten umfassen das Verwenden von Biostoffen und „die berufliche Arbeit mit Menschen, Tieren, Pflanzen, Produkten, Gegenständen oder Materialien, wenn aufgrund dieser Arbeiten Biostoffe auftreten oder freigesetzt werden und Beschäftigte damit in Kontakt kommen können“ (§ 2 Absatz 7 Nummer 2). Das sind nicht gezielte Tätigkeiten (§ 2 Absatz 8 Satz 3). Wer pflegt oder reinigt, hat deshalb in der Regel eine Tätigkeit mit Biostoffen, auch wenn er keinen Biostoff „verwendet“.'),
   p('Ohne Schutzstufenzuordnung sind Tätigkeiten außerhalb von Laboratorien, Versuchstierhaltung, Biotechnologie und Einrichtungen des Gesundheitsdienstes. Als Beispiele nennt ' + B6 + ' Absatz 1 „Reinigungs- und Sanierungsarbeiten, Tätigkeiten in der Veterinärmedizin, der Land-, Forst-, Abwasser- und Abfallwirtschaft sowie in Biogasanlagen und Betrieben der Futter- und Nahrungsmittelproduktion einschließlich Schlachtbetrieben“.'),
   p('Einrichtungen des Gesundheitsdienstes sind „Arbeitsstätten, in denen Menschen stationär medizinisch untersucht, behandelt oder gepflegt werden oder ambulant medizinisch untersucht oder behandelt werden“ (§ 2 Absatz 14). Dort sind die Tätigkeiten einer Schutzstufe zuzuordnen (' + B5 + ' Absatz 1). Ob ein ambulanter Pflegedienst oder eine Kita darunter fällt, ergibt sich aus dieser Definition nicht eindeutig; ambulante Pflege wird dort nicht ausdrücklich genannt. Offen bleibt auch, ob eine Reinigungsfirma darunter fällt.'),
   p('Es gibt vier Risikogruppen nach dem Infektionsrisiko (' + B3 + ' Absatz 1). Die Einstufungsliste steht in Anhang III der Richtlinie 2000/54/EG (§ 3 Absatz 2); wir haben sie nicht gelesen. Schülerinnen, Schüler, Studierende und sonstige Personen stehen den Beschäftigten gleich, wenn sie Tätigkeiten mit Biostoffen durchführen (§ 2 Absatz 9).')),

  ('Gefährdungsbeurteilung und Dokumentation',
   ul(['Zeitpunkt und Qualifikation: vor Aufnahme der Tätigkeit, fachkundig; wer die Kenntnisse nicht hat, lässt sich beraten (' + B4 + ' Absatz 1). Die Tätigkeit darf erst aufgenommen werden, nachdem die Beurteilung durchgeführt und die erforderlichen Maßnahmen ergriffen wurden (§ 8 Absatz 3).',
     'Inhalt der Ermittlung: Identität, Risikogruppe und Übertragungswege der Biostoffe, sensibilisierende und toxische Wirkungen; Art der Tätigkeit; Art, Dauer und Häufigkeit der Exposition; Prüfung, ob sich Biostoffe ersetzen lassen; tätigkeitsbezogene Erkenntnisse einschließlich psychischer Belastungen und aus der arbeitsmedizinischen Vorsorge (§ 4 Absatz 3). Infektionsgefährdung und Gefährdung durch sensibilisierende oder toxische Wirkungen werden „unabhängig voneinander“ beurteilt und zu einer Gesamtbeurteilung zusammengeführt (§ 4 Absatz 4).',
     'Aktualisierung „unverzüglich“ bei maßgeblichen Veränderungen, bei neuen Informationen (zum Beispiel Unfallberichten) oder wenn die Wirksamkeitsprüfung zeigt, dass Maßnahmen nicht wirksam sind. „Ansonsten hat der Arbeitgeber die Gefährdungsbeurteilung mindestens jedes zweite Jahr zu überprüfen und bei Bedarf zu aktualisieren.“ Ergibt die Überprüfung keinen Aktualisierungsbedarf, ist dies „unter Angabe des Datums der Überprüfung in der Dokumentation“ zu vermerken (§ 4 Absatz 2).',
     'Dokumentation: „unabhängig von der Zahl der Beschäftigten erstmals vor Aufnahme der Tätigkeit“ und bei jeder Aktualisierung. Angaben: Art der Tätigkeit und Expositionsbedingungen, Ergebnis der Prüfung auf Ersatz, festgelegte Schutzstufen, Schutzmaßnahmen und eine Begründung, wenn Sie von den bekannt gegebenen Regeln abweichen (' + B7 + ' Absatz 1).',
     'Biostoffverzeichnis: „Als Bestandteil der Dokumentation“ ein Verzeichnis der verwendeten oder auftretenden Biostoffe, „soweit diese bekannt sind“, mit Angaben zur Risikogruppe und zu sensibilisierenden und toxischen Wirkungen; es muss für alle betroffenen Beschäftigten und ihre Vertretungen zugänglich sein (§ 7 Absatz 2). Verzichten dürfen Sie, wenn ausschließlich Tätigkeiten mit Risikogruppe 1 ohne sensibilisierende oder toxische Wirkungen durchgeführt werden (§ 7 Absatz 4).',
     'Ein Beschäftigtenverzeichnis ist nur bei Schutzstufe 3 oder 4 zu führen und mindestens zehn Jahre nach Ende der Tätigkeit aufzubewahren (§ 7 Absatz 3).',
     'Bei Produkten mit Biostoffen, über die Sie keine Informationen ermitteln können, holen Sie sie beim Hersteller, Einführer oder Inverkehrbringer ein; das gilt nicht für Fertigerzeugnisse für den Endverbraucher bei Lebensmitteln (§ 4 Absatz 5).',
     'Bei Tätigkeiten ohne Schutzstufenzuordnung, bei denen das Spektrum der Biostoffe oder die Exposition schwankt, ermitteln Sie Informationen aus Bekanntmachungen nach § 19 Absatz 4, aus Erfahrungen mit vergleichbaren Tätigkeiten oder aus gesicherten arbeitswissenschaftlichen Erkenntnissen (' + B6 + ' Absatz 2).']),
   p('Mehr zur allgemeinen Gefährdungsbeurteilung lesen Sie in ' + GGB + '.')),

  ('Schutzmaßnahmen und Hygiene',
   ul(['Rangfolge (' + B8 + ' Absatz 4): gefährliche Biostoffe durch weniger gefährliche ersetzen, Verfahren so wählen, dass Biostoffe nicht frei werden, die Exposition durch bauliche, technische und organisatorische Maßnahmen minimieren und zusätzlich persönliche Schutzausrüstung zur Verfügung stellen. Belastende Schutzausrüstung ist nicht als Dauermaßnahme vorgesehen.',
     'Die Maßnahmen richten sich nach dem Stand der Technik. Bei Einhaltung der nach § 19 Absatz 4 Nummer 1 im Gemeinsamen Ministerialblatt bekannt gegebenen Regeln und Erkenntnisse ist davon auszugehen, dass die Anforderungen erfüllt sind („Vermutungswirkung“, § 8 Absatz 5). Die Verordnung nennt diese Regeln nicht beim Namen; gemeint sind nach allgemeinem Verständnis die TRBA, deren Text wir nicht gelesen haben (baua.de HTTP 403).',
     'Wirksamkeitsprüfung: „Der Arbeitgeber hat die Funktion der technischen Schutzmaßnahmen regelmäßig und deren Wirksamkeit mindestens jedes zweite Jahr zu überprüfen. Die Ergebnisse und das Datum der Wirksamkeitsprüfung sind in der Dokumentation nach § 7 zu vermerken.“ (§ 8 Absatz 6).',
     'Allgemeine Hygiene bei allen Tätigkeiten: saubere, regelmäßig gereinigte Arbeitsplätze und Arbeitsmittel, leicht zu reinigende Böden und Oberflächen, Waschgelegenheiten und, wenn Arbeitskleidung erforderlich ist, getrennte Umkleidemöglichkeiten (' + B9 + ' Absatz 1).',
     'Wenn die Tätigkeiten nicht ausschließlich Risikogruppe 1 ohne sensibilisierende und toxische Wirkungen betreffen, gelten weitergehende Maßnahmen, unter anderem: Verfahren und Arbeitsmittel, die Exposition und Stich- und Schnittverletzungen verhindern oder minimieren; Staub und Aerosole vermeiden, auch bei Reinigungsverfahren; die Zahl der Exponierten begrenzen; Desinfektion und sichere Entsorgung; Schutzausrüstung reinigen und warten; sicheres Ablegen; kein Essen und Trinken in Arbeitsbereichen mit Biostoffen, dafür gesonderte Bereiche (§ 9 Absatz 3).']),
   p('Einrichtungen des Gesundheitsdienstes und Pflege außerhalb davon (§ 9 Absatz 5, ' + B11 + ' Absatz 2 bis 5): Spitze und scharfe Instrumente sind durch sicherere zu ersetzen, „soweit dies technisch möglich und zur Vermeidung einer Infektionsgefährdung erforderlich ist“. Gebrauchte Kanülen dürfen nicht in die Schutzkappen zurückgesteckt werden (Ausnahme mit einhändigem Verfahren). Es braucht stich- und bruchfeste, eindeutig erkennbare Abfallbehälter. Beschäftigte und Vertretungen sind zeitnah über Verletzungen durch gebrauchte spitze oder scharfe Instrumente zu unterrichten, „die organisatorische oder technische Ursachen haben“, und die Vorgehensweise dafür ist festzulegen.'),
   p('Für die Pflege außerhalb von Einrichtungen des Gesundheitsdienstes, zum Beispiel einen ambulanten Pflegedienst, regelt § 9 Absatz 5 gesondert: „Bei der medizinischen Untersuchung, Behandlung und Pflege von Patienten außerhalb von Einrichtungen des Gesundheitsdienstes findet § 11 Absatz 2 bis 5 Anwendung“, also die eben genannten Regeln zu sichereren Instrumenten, Kanülen, Abfallbehältern und Unterrichtung über Verletzungen. Zusätzlich legt der Arbeitgeber in Arbeitsanweisungen Schutzausrüstung, Arbeitskleidung, Hygiene und Desinfektion fest. Ob ein ambulanter Pflegedienst eine Einrichtung des Gesundheitsdienstes ist, sagt § 2 Absatz 14 nicht ausdrücklich (siehe oben).')),

  ('Betriebsanweisung, Unterweisung und Unfälle',
   ul(['Betriebsanweisung: „auf der Grundlage der Gefährdungsbeurteilung“ vor Aufnahme der Tätigkeit eine schriftliche Betriebsanweisung „arbeitsbereichs- und biostoffbezogen“ (' + B14 + ' Absatz 1). Sie ist nicht nötig, wenn ausschließlich Risikogruppe 1 ohne sensibilisierende oder toxische Wirkungen vorliegt. Sie muss in verständlicher Form und Sprache abgefasst und den Beschäftigten zur Verfügung gestellt werden.',
     'Inhalt: Gefahren (Art der Tätigkeit, Biostoffe mit Risikogruppe, Übertragungswege, Wirkungen), Schutzmaßnahmen und Verhaltensregeln (Hygiene, Verhütung von Exposition, Schutzausrüstung), Verhalten bei Verletzungen, Unfällen und Betriebsstörungen (Meldung, Erste Hilfe), Inaktivierung und Entsorgung. Bei jeder maßgeblichen Veränderung der Arbeitsbedingungen ist sie zu aktualisieren.',
     'Unterweisung: mündlich, auf Grundlage der aktuellen Betriebsanweisung, über Gefährdungen und Schutzmaßnahmen. Dazu gehört die Information über den Anspruch auf arbeitsmedizinische Vorsorge und auf allgemeine arbeitsmedizinische Beratung, zum Beispiel bei verminderter Immunabwehr (§ 14 Absatz 2).',
     'Zeitpunkt und Nachweis: „vor Aufnahme der Beschäftigung und danach mindestens jährlich arbeitsplatzbezogen“, in verständlicher Form und Sprache. „Inhalt und Zeitpunkt der Unterweisung hat der Arbeitgeber schriftlich festzuhalten und sich von den unterwiesenen Beschäftigten durch Unterschrift bestätigen zu lassen.“ (§ 14 Absatz 3).',
     'Arbeitsanweisungen sind zusätzlich bei Schutzstufe 3 und 4 und bei bestimmten Tätigkeiten mit erhöhter Infektionsgefährdung zu erstellen (§ 14 Absatz 4).',
     'Betriebsstörungen und Unfälle: Vor Aufnahme von Tätigkeiten der Schutzstufen 2 bis 4 sind Maßnahmen festzulegen (Erste Hilfe, postexpositionelle Prophylaxe, Verschleppung verhindern, Desinfektion) und Bestandteil der Betriebsanweisung (' + B13 + ' Absatz 1). Vor Aufnahme der Tätigkeiten ist ein Verfahren für Unfallmeldungen und Unfalluntersuchungen festzulegen, das bei Nadelstichverletzungen organisatorische und technische Ursachen erkennen lässt, sodass „individuelle Schuldzuweisungen vermieden werden“ (§ 13 Absatz 5).',
     'Die Behörde ist unverzüglich zu unterrichten über Unfälle und Betriebsstörungen bei Risikogruppe 3 oder 4 und über Krankheits- und Todesfälle, die auf Tätigkeiten mit Biostoffen zurückzuführen sind (' + B17 + ' Absatz 1).']),
   p('Mehr zur Unterweisung im Allgemeinen lesen Sie in ' + GUW + '.')),

  ('Arbeitsmedizinische Vorsorge',
   p('Pflichtvorsorge nennt der Anhang bei bestimmten gezielten Tätigkeiten und bei konkret aufgeführten nicht gezielten Tätigkeiten (' + AMVA + '). Beispiele aus Teil 2 Absatz 1 Nummer 3:'),
   ul(['Einrichtungen zur medizinischen Untersuchung, Behandlung und Pflege von Menschen, bei regelmäßigem direkten Kontakt zu erkrankten oder krankheitsverdächtigen Personen (Keuchhusten, Hepatitis A, Masern, Mumps, Röteln; Buchstabe c aa) sowie bei Tätigkeiten, bei denen es „regelmäßig und in größerem Umfang zu Kontakt mit Körperflüssigkeiten, Körperausscheidungen oder Körpergewebe kommen kann“, hinsichtlich Hepatitis B und C (Buchstabe c bb).',
     'Buchstabe c bb gilt „auch für Bereiche, die der Versorgung oder der Aufrechterhaltung dieser Einrichtungen dienen“. Das kann nach unserer Lesart des Wortlauts auch Reinigung in solchen Einrichtungen erfassen; der Text sagt das nicht ausdrücklich.',
     '„Einrichtungen ausschließlich zur Betreuung von Menschen“, bei Tätigkeiten mit regelmäßigem Kontakt in größerem Umfang zu Körperflüssigkeiten, hinsichtlich Hepatitis A, B und C (Buchstabe e).',
     'Einrichtungen zur vorschulischen Betreuung von Kindern, bei regelmäßigem direkten Kontakt zu Kindern, hinsichtlich Keuchhusten, Masern, Mumps, Röteln und Windpocken (Buchstabe f).',
     'Kläranlagen oder Kanalisation, bei regelmäßigem Kontakt zu fäkalienhaltigen Abwässern, hinsichtlich Hepatitis A (Buchstabe i).',
     'Notfall- und Rettungsdienste (Buchstabe g).']),
   p('Angebotsvorsorge (Teil 2 Absatz 2), wenn keine Pflichtvorsorge zu veranlassen ist:'),
   ul(['bei gezielten Tätigkeiten mit Risikogruppe 3 und nicht gezielten Tätigkeiten der Schutzstufe 3; bei Risikogruppe 2 und Schutzstufe 2, „es sei denn, nach der Gefährdungsbeurteilung und auf Grund der getroffenen Schutzmaßnahmen ist nicht von einer Infektionsgefährdung auszugehen“; bei Exposition gegenüber sensibilisierend oder toxisch wirkenden Biostoffen (Nummer 1);',
     '„§ 5 Abs. 2 gilt entsprechend“, das heißt unverzüglich Angebotsvorsorge, wenn nach einer Exposition mit einer schweren Infektionskrankheit gerechnet werden muss und eine postexpositionelle Prophylaxe möglich ist oder eine Infektion erfolgt ist (Nummer 2);',
     'am Ende einer Tätigkeit mit Pflichtvorsorge (Nummer 3).']),
   p('Pflicht- und Angebotsvorsorge sind „vor Aufnahme der Tätigkeit und anschließend in regelmäßigen Abständen“ zu veranlassen oder anzubieten; bei Pflichtvorsorge darf die Tätigkeit nur ausgeübt werden, wenn die Person teilgenommen hat (ArbMedVV § 4 Absatz 1 und 2, § 5 Absatz 1). Feste Abstände nennt die ArbMedVV nicht. Die ArbMedVV gilt auch für die den Beschäftigten gleichgestellten Personen (§ 12 BioStoffV). Zur Vorsorge selbst lesen Sie ' + GVO + '.')),

  ('Beispiel, von uns erstellt, kein amtliches Muster: Pflegeheim Muster gGmbH',
   p('Der Betrieb ist erfunden, die Termine haben wir mit einem Skript berechnet. Die Einordnung als Einrichtung des Gesundheitsdienstes und die Schutzstufe sind Annahmen zur Veranschaulichung. „Pflegeheim Muster gGmbH“: 40 Beschäftigte, Pflege von Menschen stationär. Gefährdungsbeurteilung Biostoffe erstmals dokumentiert am 15. Januar 2027 vor Aufnahme der Tätigkeit.'),
   '<table><thead><tr><th>Pflicht</th><th>Termin</th><th>Grundlage</th></tr></thead><tbody>'
   '<tr><td>Gefährdungsbeurteilung erstellen und dokumentieren (Tätigkeiten der Pflege, Schutzstufe angenommen 2)</td><td>vor Aufnahme der Tätigkeit</td><td>§ 4 Abs. 1, § 5, § 7 Abs. 1</td></tr>'
   '<tr><td>Biostoffverzeichnis (soweit Biostoffe bekannt)</td><td>mit der Dokumentation</td><td>§ 7 Abs. 2</td></tr>'
   '<tr><td>Betriebsanweisung Pflege (arbeitsbereichs- und biostoffbezogen)</td><td>vor Aufnahme der Tätigkeit</td><td>§ 14 Abs. 1</td></tr>'
   '<tr><td>Unterweisung aller Pflegekräfte mit Unterschrift</td><td>15. Januar 2027; danach spätestens 15. Januar 2028</td><td>§ 14 Abs. 3</td></tr>'
   '<tr><td>Überprüfung der Gefährdungsbeurteilung (Datum vermerken, auch wenn keine Änderung)</td><td>spätestens 15. Januar 2029</td><td>§ 4 Abs. 2 Satz 3, 4</td></tr>'
   '<tr><td>Wirksamkeit technischer Schutzmaßnahmen (zum Beispiel Sicherheitskanülen, Abwurfbehälter)</td><td>spätestens 15. Januar 2029, Datum und Ergebnis dokumentieren</td><td>§ 8 Abs. 6</td></tr>'
   '<tr><td>Vorsorge: Pflichtvorsorge, wenn es regelmäßig und in größerem Umfang zu Kontakt mit Körperflüssigkeiten kommen kann (Hepatitis B, C); sonst Angebotsvorsorge</td><td>vor Aufnahme der Tätigkeit, dann in regelmäßigen Abständen</td><td>ArbMedVV § 4 Abs. 1; Anh. Teil 2 Abs. 1 Nr. 3 c bb; Abs. 2</td></tr>'
   '<tr><td>Nadelstichverletzung: Verfahren für Meldung und Untersuchung festlegen</td><td>vor Aufnahme der Tätigkeit</td><td>§ 13 Abs. 5</td></tr></tbody></table>',
   p('Annahmen, nicht Gesetz: Ob regelmäßig „in größerem Umfang“ Kontakt zu Körperflüssigkeiten besteht, hängt von der Tätigkeit ab und entscheidet die Gefährdungsbeurteilung zusammen mit der Betriebsärztin oder dem Betriebsarzt. Ob ein Pflegeheim unter Buchstabe c (medizinische Pflege) oder Buchstabe e („ausschließlich zur Betreuung“, dann auch Hepatitis A) fällt, sagt der Anhang nicht; das Beispiel nimmt c an. Der Text sagt nicht, ob „jährlich“ das Kalenderjahr oder zwölf Monate meint und ob „jedes zweite Jahr“ Kalenderjahre oder 24 Monate meint; wer spätestens zwölf beziehungsweise 24 Monate nach dem letzten Termin handelt, erfüllt beide Lesarten. Die Überprüfungsfrist von zwei Jahren ist eine Mindestanforderung; eine jährliche Überprüfung wäre zulässig.')),

  ('Bußgelder und Strafen, nur wie die Gesetze sie nennen',
   ul(['' + B20 + ' Absatz 1: „Ordnungswidrig im Sinne des § 25 Absatz 1 Nummer 1 des Arbeitsschutzgesetzes handelt, wer vorsätzlich oder fahrlässig“ unter anderem die Gefährdung nicht beurteilt (Nummer 1), die Gefährdungsbeurteilung nicht oder nicht rechtzeitig aktualisiert (Nummer 2) oder nicht überprüft (Nummer 3), nicht dokumentiert (Nummer 4), die Wirksamkeit nicht oder nicht rechtzeitig überprüft (Nummer 7a), keine Waschgelegenheit (Nummer 8) oder Umkleidemöglichkeit (Nummer 9) bereitstellt, keine gesonderten Bereiche für Essen und Trinken einrichtet (Nummer 11), ein spitzes oder scharfes Instrument nicht ersetzt (Nummer 16), nicht sicherstellt, dass Kanülen nicht zurückgesteckt werden (Nummer 17), Instrumente nicht sicher entsorgt (Nummer 18), Maßnahmen für Unfälle nach § 13 Absatz 1 nicht festlegt (Nummer 19), kein Verfahren für Unfallmeldungen festlegt (Nummer 21), die Betriebsanweisung nicht erstellt (Nummer 22), nicht sicherstellt, dass ein Beschäftigter unterwiesen wird (Nummer 23, nur § 14 Absatz 2 Satz 1) oder die Behörde nicht unterrichtet (Nummer 26).',
     'Nicht in § 20 Absatz 1 aufgeführt: § 7 Absatz 2 (Biostoffverzeichnis) und § 14 Absatz 3 (jährliche Wiederholung, schriftliche Dokumentation und Unterschrift). Ob ein fehlendes Biostoffverzeichnis die Dokumentation „nicht vollständig“ im Sinne von Nummer 4 macht, sagt der Text nicht.',
     'Höhe: ' + AS25 + ' Absatz 2: „in den Fällen des Absatzes 1 Nr. 1 und 2 Buchstabe b mit einer Geldbuße bis zu fünftausend Euro“. Damit gelten bis zu 5.000 Euro für die Tatbestände des § 20 Absatz 1 BioStoffV, bei Fahrlässigkeit bis 2.500 Euro (' + O17 + ' Absatz 2: fahrlässiges Handeln „im Höchstmaß nur mit der Hälfte des angedrohten Höchstbetrages“). Gleiches gilt für die Vorsorge-Tatbestände der ArbMedVV (§ 10 Absatz 1: Pflichtvorsorge nicht veranlasst, Tätigkeit ohne Teilnahme ausüben lassen, Vorsorgekartei, Angebotsvorsorge nicht angeboten).',
     'Wer als Arbeitgeber einer vollziehbaren Anordnung der Behörde nach § 22 Absatz 3 ArbSchG zuwiderhandelt: bis zu 30.000 Euro (ArbSchG § 25 Absatz 1 Nummer 2 Buchstabe a, Absatz 2), fahrlässig bis 15.000 Euro.',
     'Strafe: ' + B21 + ' Absatz 1: Wer durch eine in § 20 Absatz 1 bezeichnete vorsätzliche Handlung „Leben oder Gesundheit eines Beschäftigten gefährdet, ist nach § 26 Nummer 2 des Arbeitsschutzgesetzes strafbar.“ ' + AS26 + ': „Mit Freiheitsstrafe bis zu einem Jahr oder mit Geldstrafe“.',
     'Tatsächlich verhängte Bußgelder sind uns nicht bekannt.'])),

  ('Häufige Fehler',
   ol(['Keine Gefährdungsbeurteilung Biostoffe, weil „wir nur putzen oder pflegen“ (§ 2 Absatz 7 Nummer 2; § 6).',
     'Nach der ersten Beurteilung nie wieder angesehen; die Überprüfung nach zwei Jahren ohne Datumsvermerk (§ 4 Absatz 2).',
     'Betriebsanweisung nicht arbeitsbereichs- und biostoffbezogen, nur ein allgemeiner Hygieneplan (§ 14 Absatz 1).',
     'Unterweisung nicht jährlich oder ohne Unterschrift (§ 14 Absatz 3).',
     'Wirksamkeitsprüfung technischer Maßnahmen, zum Beispiel von Sicherheitskanülen, nicht dokumentiert (§ 8 Absatz 6).',
     'Nadelstichverletzungen ohne festgelegtes Meldeverfahren (§ 13 Absatz 5).',
     'Essen und Trinken im Arbeitsbereich ohne gesonderte Bereiche (§ 9 Absatz 3 Nummer 7).',
     'Vorsorge nicht angeboten oder bei Pflichtvorsorge nicht veranlasst (ArbMedVV Anhang Teil 2).',
     'Jugendliche mit Biostoffen beschäftigt, ohne § 22 JArbSchG zu prüfen.'])),

  ('Was Sie noch prüfen sollten',
   ol(['TRBA 250 (Gesundheitsdienst und Wohlfahrtspflege), TRBA 400, TRBA 500 (Grundlegende Hygienemaßnahmen) und TRBA 466 (Einstufung): baua.de antwortete mit HTTP 403, wir haben sie nicht gelesen.',
     'Ob Ihre Einrichtung (Pflegeheim, ambulanter Dienst, Kita, Reinigungsfirma) unter § 2 Absatz 14 oder unter § 6 fällt und welche Schutzstufe gilt.',
     'Die Einstufung Ihrer Erreger in Risikogruppen (Richtlinie 2000/54/EG Anhang III und Bekanntmachungen).',
     'Die Vorsorgefälle im ArbMedVV Anhang Teil 2 für Ihre Tätigkeit; die ArbMedVV regelt zusätzlich Verfahren und Dokumentation.',
     'Impfangebote und Meldepflichten nach dem Infektionsschutzgesetz (nicht gelesen).',
     'Landesrechtliche Heimaufsicht und Hygieneanforderungen für Pflege und Kita (Landesrecht, nicht Gegenstand dieses Leitfadens).'])),

  ('Verwandte Seiten', ul([GGB, GUW, GVO, GJU,
     gl('erste-hilfe-im-betrieb-ersthelfer', 'Erste Hilfe im Betrieb: Ersthelfer, Verbandkasten, Verbandbuch'),
     gl('haccp-temperaturkontrolle-lebensmittelhygiene', 'HACCP und Temperaturkontrolle in der Lebensmittelhygiene')])),
 ],
 faq=[
  ('Gilt die Biostoffverordnung auch für mein Reinigungsunternehmen?', 'Ja, wenn bei der Arbeit Biostoffe auftreten oder freigesetzt werden können und Beschäftigte damit in Kontakt kommen können; § 6 Absatz 1 nennt Reinigungs- und Sanierungsarbeiten ausdrücklich als Beispiel für Tätigkeiten ohne Schutzstufenzuordnung (§ 2 Absatz 7 Nummer 2, § 6 Absatz 1).'),
  ('Brauche ich eine eigene Gefährdungsbeurteilung für Biostoffe?', 'Die Biostoff-Gefährdung ist im „Rahmen der Gefährdungsbeurteilung nach § 5 des Arbeitsschutzgesetzes“ zu beurteilen, vor Aufnahme der Tätigkeit, fachkundig. Ein getrenntes Dokument verlangt der Text nicht, wohl aber die Angaben nach § 7 (§ 4 Absatz 1, § 7 Absatz 1).'),
  ('Wie oft muss ich sie überprüfen?', 'Mindestens jedes zweite Jahr und bei Bedarf aktualisieren; „unverzüglich“ aktualisieren bei maßgeblichen Veränderungen, neuen Informationen oder unwirksamen Schutzmaßnahmen. Ist keine Aktualisierung nötig, vermerken Sie das Datum der Überprüfung in der Dokumentation (§ 4 Absatz 2).'),
  ('Muss ich das dokumentieren, auch bei kleiner Belegschaft?', 'Ja, „unabhängig von der Zahl der Beschäftigten“ (§ 7 Absatz 1).'),
  ('Was gehört in die Dokumentation?', 'Art der Tätigkeit und Expositionsbedingungen, Prüfung auf Ersatz, festgelegte Schutzstufen, Schutzmaßnahmen und eine Begründung bei Abweichung von den bekannt gegebenen Regeln (§ 7 Absatz 1 Satz 2).'),
  ('Was ist ein Biostoffverzeichnis?', 'Ein Verzeichnis der verwendeten oder auftretenden Biostoffe, soweit bekannt, mit Risikogruppe und sensibilisierenden oder toxischen Wirkungen, zugänglich für die Beschäftigten (§ 7 Absatz 2).'),
  ('Wann kann ich darauf verzichten?', 'Wenn ausschließlich Tätigkeiten mit Biostoffen der Risikogruppe 1 ohne sensibilisierende oder toxische Wirkungen vorliegen. Dann entfallen auch die Angaben zur Prüfung auf Ersatz und zur Begründung von Abweichungen; die Dokumentation selbst bleibt (§ 7 Absatz 4).'),
  ('Brauche ich eine Betriebsanweisung?', 'Ja, schriftlich, arbeitsbereichs- und biostoffbezogen, vor Aufnahme der Tätigkeit; nicht bei ausschließlich Risikogruppe 1 ohne sensibilisierende oder toxische Wirkungen (§ 14 Absatz 1).'),
  ('Wie oft muss ich unterweisen?', 'Vor Aufnahme der Beschäftigung und danach mindestens jährlich, arbeitsplatzbezogen (§ 14 Absatz 3). Ob „jährlich“ das Kalenderjahr oder zwölf Monate meint, sagt der Text nicht; wer spätestens zwölf Monate nach dem letzten Termin unterweist, erfüllt beide Lesarten.'),
  ('Muss die Unterweisung unterschrieben werden?', 'Inhalt und Zeitpunkt sind schriftlich festzuhalten und von den Beschäftigten durch Unterschrift bestätigen zu lassen (§ 14 Absatz 3 Satz 2).'),
  ('Was gehört in die Unterweisung noch?', 'Die Information über den Anspruch auf arbeitsmedizinische Vorsorge und eine allgemeine arbeitsmedizinische Beratung, zum Beispiel bei verminderter Immunabwehr (§ 14 Absatz 2).'),
  ('Muss die Unterweisung mündlich sein?', 'Der Wortlaut sagt „mündlich unterwiesen“. Ob ein Merkblatt allein genügt, sagt § 14 nicht; die Betriebsanweisung ist Grundlage der mündlichen Unterweisung (§ 14 Absatz 1 und 2).'),
  ('Was ist die Wirksamkeitsprüfung?', 'Die Prüfung, ob technische Schutzmaßnahmen wirken: die Funktion regelmäßig, die Wirksamkeit mindestens jedes zweite Jahr, Ergebnis und Datum in der Dokumentation (§ 8 Absatz 6).'),
  ('Was muss ich bei Nadelstichverletzungen tun?', 'Vorher ein Verfahren für Unfallmeldungen und Unfalluntersuchungen festlegen, das Ursachen erkennen lässt, sodass „individuelle Schuldzuweisungen“ vermieden werden; Beschäftigte und Vertretungen zeitnah über Verletzungen unterrichten, die organisatorische oder technische Ursachen haben; bei Tätigkeiten der Schutzstufen 2 bis 4 Erste Hilfe und postexpositionelle Prophylaxe festlegen (§ 13 Absatz 1 und 5, § 11 Absatz 5).'),
  ('Muss ich Essen und Trinken im Arbeitsbereich verbieten?', 'Bei Tätigkeiten, die nicht ausschließlich Risikogruppe 1 ohne sensibilisierende oder toxische Wirkungen betreffen: ja, Beschäftigte dürfen in Arbeitsbereichen mit Biostoffen keine Nahrungs- und Genussmittel zu sich nehmen; es sind gesonderte Bereiche einzurichten (§ 9 Absatz 3 Nummer 7).'),
  ('Muss ich Waschgelegenheiten und Umkleiden bereitstellen?', 'Waschgelegenheiten immer; getrennte Umkleidemöglichkeiten, sofern Arbeitskleidung erforderlich ist (§ 9 Absatz 1 Nummer 3 und 4).'),
  ('Wer bekommt arbeitsmedizinische Vorsorge in der Pflege?', 'In Einrichtungen zur medizinischen Untersuchung, Behandlung und Pflege: Pflichtvorsorge bei regelmäßigem direkten Kontakt zu erkrankten oder krankheitsverdächtigen Personen (Keuchhusten, Hepatitis A, Masern, Mumps, Röteln) und wenn es regelmäßig und in größerem Umfang zu Kontakt mit Körperflüssigkeiten kommen kann (Hepatitis B und C). In Einrichtungen ausschließlich zur Betreuung von Menschen bei solchem Kontakt hinsichtlich Hepatitis A, B und C. Sonst Angebotsvorsorge je nach Risikogruppe oder Schutzstufe (ArbMedVV Anhang Teil 2 Absatz 1 Nummer 3 c und e, Absatz 2).'),
  ('Und in der Kita?', 'Pflichtvorsorge für Tätigkeiten mit regelmäßigem direkten Kontakt zu Kindern hinsichtlich Keuchhusten, Masern, Mumps, Röteln und Windpocken in Einrichtungen zur vorschulischen Betreuung (Anhang Teil 2 Absatz 1 Nummer 3 Buchstabe f).'),
  ('Darf ich Jugendliche mit Biostoffen arbeiten lassen?', 'Grundsätzlich nicht bei schädlichen Einwirkungen; Ausnahmen nur, soweit zur Erreichung des Ausbildungsziels erforderlich und unter Aufsicht eines Fachkundigen; nicht bei gezielten Tätigkeiten mit Risikogruppe 3 und 4 und nicht bei Schutzstufe 3 oder 4 (§ 22 Absatz 1 Nummer 7, Absatz 2 JArbSchG).'),
  ('Was kostet ein Verstoß?', 'Bußgeld bis zu 5.000 Euro für die Tatbestände des § 20 Absatz 1 BioStoffV (§ 25 Absatz 2 ArbSchG), bei Fahrlässigkeit bis 2.500 Euro (§ 17 Absatz 2 OWiG). Bei vorsätzlicher Gefährdung von Leben oder Gesundheit Freiheitsstrafe bis zu einem Jahr oder Geldstrafe (§ 21 Absatz 1 BioStoffV, § 26 Nummer 2 ArbSchG).'),
  ('Gelten die Regeln auch für Praktikanten und Schüler?', 'Sie stehen den Beschäftigten gleich, sofern sie Tätigkeiten mit Biostoffen durchführen; die Regeln über die Beteiligung der Vertretungen gelten für sie nicht (§ 2 Absatz 9).'),
  ('Muss ich Unfälle der Behörde melden?', 'Unverzüglich bei Unfällen und Betriebsstörungen mit Risikogruppe 3 oder 4 und bei Krankheits- und Todesfällen, die auf Tätigkeiten mit Biostoffen zurückzuführen sind (§ 17 Absatz 1).'),
  ('Was kostet Quickler?', PRICE),
 ])

# Das Problem / So löst Quickler das (17 Dec 2026)
solve(GUIDE,
 ptitle='Beurteilung, Betriebsanweisung und Unterweisung: drei Daten pro Bereich',
 ptext='Die Biostoffverordnung verlangt die Beurteilung „vor Aufnahme der Tätigkeit“, die Überprüfung „mindestens jedes zweite Jahr“ und die Unterweisung „danach mindestens jährlich“, mit schriftlich festgehaltenem Inhalt und Zeitpunkt (BioStoffV § 4, § 14). In Pflege, Kita oder Reinigung hat jeder Bereich eigene Biostoffe, eine eigene Betriebsanweisung und eigene Daten, die jemand im Blick behalten muss.',
 stitle='Datum der Überprüfung, Betriebsanweisung und Unterweisung je Bereich festhalten',
 s1='Bauen Sie den Check aus Ihrer Gefährdungsbeurteilung Biostoffe. Die Fragen je Bereich: Biostoffe und Risikogruppe, Datum der Beurteilung und der letzten Überprüfung, Betriebsanweisung vorhanden, Datum und Inhalt der Unterweisung, Ergebnis der Funktionsprüfung der Schutzmaßnahmen.',
 s2='Senden Sie den Check an die Bereichsleitung und lassen Sie ihn sich an den Tagen wiederholen, die Sie wählen, zum Beispiel jährlich zur Unterweisung.',
 s3='Die Person fotografiert die Betriebsanweisung am Aushangort und sagt per Sprachnachricht, wer unterwiesen wurde und worüber.',
 s4='Je Bereich stehen Daten und Inhalt der Unterweisung, die Betriebsanweisung als Foto und das Datum der Überprüfung nebeneinander, dazu wer es wann geschickt hat. Ein Nein bei der Betriebsanweisung kann nach Ihrer Regel auf die Liste zu erledigen kommen.',
 s5='Teilen Sie den Link, den jeder ohne Login öffnet, oder laden Sie das Protokoll als PDF oder Word in Ihrem Layout herunter.',
 closing='Es stuft keine Biostoffe ein, entscheidet nicht, welche Schutzstufe gilt, und ersetzt nicht die Unterschrift der Unterwiesenen, die § 14 nennt.',
)
