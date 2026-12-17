# German law guide: Aufzugsanlagen prüfen nach BetrSichV (5 Dec 2026). Reviewed note:
# areas/website/country-notes/de-aufzugsanlagen-pruefung-betrsichv.md, review log de-l4-review-aufzug.md.
# Sources as on gesetze-im-internet.de on 5 Dec 2026: BetrSichV (Zuletzt geändert durch Art. 27 G v. 18.12.2025 I Nr. 347),
# ÜAnlG v. 27.7.2021 (kein Änderungsvermerk im Kopf), 12. ProdSV (Art. 5 V v. 2.3.2026 I Nr. 54), ArbSchG (Art. 7 G v. 22.12.2025 I Nr. 369),
# SGB VII (Art. 3 G v. 12.5.2026 I Nr. 140), OWiG (Art. 7 G v. 22.10.2026 I Nr. 321); EUR-Lex Originaltexte 2014/33/EU, 2006/42/EG;
# DGUV Information 209-053 (Ausgabe Februar 2017), DGUV Grundsatz 309-011 (Ausgabe Januar 2017).
from country_guides_de_common import base, PRICE, gl, gii, ol, ul, p, a, solve, solve

B = 'betrsichv_2015/'
B1 = gii(B + '__1.html', 'BetrSichV § 1')
B2 = gii(B + '__2.html', 'BetrSichV § 2')
B3 = gii(B + '__3.html', 'BetrSichV § 3')
B4 = gii(B + '__4.html', 'BetrSichV § 4')
B5 = gii(B + '__5.html', 'BetrSichV § 5')
B10 = gii(B + '__10.html', 'BetrSichV § 10')
B11 = gii(B + '__11.html', 'BetrSichV § 11')
B12 = gii(B + '__12.html', 'BetrSichV § 12')
B13 = gii(B + '__13.html', 'BetrSichV § 13')
B14 = gii(B + '__14.html', 'BetrSichV § 14')
B15 = gii(B + '__15.html', 'BetrSichV § 15')
B16 = gii(B + '__16.html', 'BetrSichV § 16')
B17 = gii(B + '__17.html', 'BetrSichV § 17')
B19 = gii(B + '__19.html', 'BetrSichV § 19')
B22 = gii(B + '__22.html', 'BetrSichV § 22')
B23 = gii(B + '__23.html', 'BetrSichV § 23')
B24 = gii(B + '__24.html', 'BetrSichV § 24')
BA1 = gii(B + 'anhang_1.html', 'BetrSichV Anhang 1')
BA2 = gii(B + 'anhang_2.html', 'BetrSichV Anhang 2')
U2 = gii('_anlg/__2.html', 'ÜAnlG § 2')
U4 = gii('_anlg/__4.html', 'ÜAnlG § 4')
U5 = gii('_anlg/__5.html', 'ÜAnlG § 5')
U6 = gii('_anlg/__6.html', 'ÜAnlG § 6')
U7 = gii('_anlg/__7.html', 'ÜAnlG § 7')
U8 = gii('_anlg/__8.html', 'ÜAnlG § 8')
U10 = gii('_anlg/__10.html', 'ÜAnlG § 10')
U11 = gii('_anlg/__11.html', 'ÜAnlG § 11')
U16 = gii('_anlg/__16.html', 'ÜAnlG § 16')
U17 = gii('_anlg/__17.html', 'ÜAnlG § 17')
U26 = gii('_anlg/__26.html', 'ÜAnlG § 26')
U27 = gii('_anlg/__27.html', 'ÜAnlG § 27')
U32 = gii('_anlg/__32.html', 'ÜAnlG § 32')
U33 = gii('_anlg/__33.html', 'ÜAnlG § 33')
PS1 = gii('prodsg2011v_12/__1.html', '12. ProdSV § 1')
PS5 = gii('prodsg2011v_12/__5.html', '12. ProdSV § 5')
PS6 = gii('prodsg2011v_12/__6.html', '12. ProdSV § 6')
A2 = gii('arbschg/__2.html', 'ArbSchG § 2')
A13 = gii('arbschg/__13.html', 'ArbSchG § 13')
A22 = gii('arbschg/__22.html', 'ArbSchG § 22')
A25 = gii('arbschg/__25.html', 'ArbSchG § 25')
A26 = gii('arbschg/__26.html', 'ArbSchG § 26')
S15 = gii('sgb_7/__15.html', 'SGB VII § 15')
S17 = gii('sgb_7/__17.html', 'SGB VII § 17')
S19 = gii('sgb_7/__19.html', 'SGB VII § 19')
O10 = gii('owig_1968/__10.html', 'OWiG § 10')
O17 = gii('owig_1968/__17.html', 'OWiG § 17')
EU33 = a('https://eur-lex.europa.eu/legal-content/DE/TXT/HTML/?uri=CELEX:32014L0033', 'Richtlinie 2014/33/EU')
EU42 = a('https://eur-lex.europa.eu/legal-content/DE/TXT/HTML/?uri=CELEX:32006L0042', 'Richtlinie 2006/42/EG')
D209 = a('https://publikationen.dguv.de/regelwerk/dguv-informationen/538/taetigkeiten-an-aufzugsanlagen', 'DGUV Information 209-053 „Tätigkeiten an Aufzugsanlagen“')
GAM = gl('pruefung-von-arbeitsmitteln-betrsichv', 'unserem Leitfaden zur Prüfung von Arbeitsmitteln')
GGB = gl('gefaehrdungsbeurteilung', 'unserem Leitfaden zur Gefährdungsbeurteilung')
GUW = gl('unterweisung-arbeitsschutz', 'unserem Leitfaden zur Unterweisung')
GEH = gl('erste-hilfe-im-betrieb-ersthelfer', 'Erste Hilfe im Betrieb')
GBR = gl('brandschutz-checkliste', 'Brandschutz im Betrieb')
GEL = gl('dguv-v3-pruefung-elektrische-anlagen', 'Prüfung elektrischer Anlagen')

GUIDE = base('aufzugsanlagen-pruefung-betrsichv',
 title='Aufzugsanlagen prüfen (BetrSichV): ZÜS, Fristen, Plakette, Notruf | Quickler',
 desc='Aufzug prüfen nach BetrSichV: Prüfung vor Inbetriebnahme, Hauptprüfung höchstens alle 2 Jahre durch die ZÜS, Zwischenprüfung in der Mitte, Prüfplakette in der Kabine, Notruf und Notfallplan, Bußgelder. Mit Terminrechnung und Vorlagen.',
 h1='Aufzugsanlagen prüfen nach BetrSichV: Prüfung durch die ZÜS, Fristen, Prüfplakette, Notruf und Betreiberpflichten.',
 lede='Ein Aufzug im Betrieb ist eine überwachungsbedürftige Anlage. Vor der ersten Inbetriebnahme und nach prüfpflichtigen Änderungen prüft eine zugelassene Überwachungsstelle (ZÜS), danach wiederkehrend als Hauptprüfung mit einer Frist von höchstens zwei Jahren und mit einer Zwischenprüfung in der Mitte. In der Kabine muss eine Kennzeichnung zeigen, wann die nächste Prüfung fällig ist, und bei Personenaufzügen muss der Notruf wirksam sein. Hier lesen Sie, welche Anlagen gemeint sind, wer verpflichtet ist, wie die Fristen laufen, was Sie aufbewahren, was bei Mängeln gilt und welche Bußgelder die Texte nennen, mit Terminrechnung und Vorlagen. Was wir nicht lesen konnten, steht ausdrücklich dabei. Dies ist ein praktischer Leitfaden, keine Rechtsberatung.',
 take=['Klären Sie, ob Ihre Anlage unter Anhang 2 Abschnitt 2 Nummer 2 BetrSichV fällt und ob Sie Arbeitgeber oder gleichgestellter Verwender sind. Bei Zweifeln fragen Sie Hersteller, ZÜS oder Behörde und legen die Antwort ab.',
  'Legen Sie je Anlage eine Akte an: Konformitätserklärung, Betriebsanleitung, Prüfbescheinigungen, Notfallplan, Notbefreiungsanleitung, Wartungs- und Kontrollnachweise.',
  'Legen Sie die Hauptprüfungsfrist fest (höchstens zwei Jahre) und schreiben Sie sie in die Dokumentation der Gefährdungsbeurteilung.',
  'Beauftragen Sie eine für Aufzüge zugelassene ZÜS mit Haupt- und Zwischenprüfung und tragen Sie die Fälligkeiten (Monat und Jahr) in Ihren Terminplan ein.',
  'Sorgen Sie für einen wirksamen Notruf, geben Sie den Notfallplan dem Notdienst und stellen Sie Notbefreiungsanleitung und Befreiungseinrichtungen in unmittelbarer Nähe bereit.',
  'Beseitigen Sie Mängel fristgerecht. Bei gefährlichen Mängeln bleibt der Aufzug außer Betrieb bis zur Nachprüfung.'],
 panels=[
  ('Das Wichtigste in Kürze', ul([
    'Aufzugsanlagen sind „überwachungsbedürftige Anlagen“ im Sinne der Betriebssicherheitsverordnung (BetrSichV). Die Prüfvorschriften stehen in ' + BA2 + ' Abschnitt 2, dazu die §§ 15 bis 17 BetrSichV.',
    'Vor der ersten Inbetriebnahme und vor der Wiederinbetriebnahme nach prüfpflichtigen Änderungen prüft eine zugelassene Überwachungsstelle, kurz ZÜS (Anhang 2 Abschnitt 2 Nummer 3.1 und 3.2).',
    'Wiederkehrend gibt es zwei Prüfungen, beide durch eine ZÜS: die Hauptprüfung (Nummer 4.1) und „in der Mitte des Prüfzeitraums“ die Zwischenprüfung (Nummer 4.3). Die Frist legt der Arbeitgeber fest; „Die Prüffrist darf zwei Jahre nicht überschreiten.“',
    'In der Kabine muss eine Kennzeichnung, zum Beispiel eine Prüfplakette, „deutlich sichtbar und dauerhaft“ Monat und Jahr der nächsten wiederkehrenden Prüfung und die prüfende Stelle zeigen (' + B17 + ' Absatz 2).',
    'Bei Aufzügen nach Buchstabe a muss im Fahrkorb ein Zweiwege-Kommunikationssystem wirksam sein, über das ein Notdienst ständig erreichbar ist; dazu kommen Notfallplan, Notbefreiungsanleitung und Befreiungseinrichtungen (' + BA1 + ' Nummer 4.1).',
    'Prüfaufzeichnungen und Prüfbescheinigungen bleiben „während der gesamten Verwendungsdauer am Betriebsort“ und werden der Behörde auf Verlangen vorgelegt (§ 17 Absatz 1).',
    'Verpflichtet ist der Arbeitgeber und, ihm gleichgestellt, wer „zu gewerblichen oder wirtschaftlichen Zwecken“ eine überwachungsbedürftige Anlage verwendet (§ 2 Absatz 3). Vermieter und Hausverwaltungen nennt der Text nicht.',
    'Eine versäumte Prüfung ist eine Ordnungswidrigkeit nach ' + B22 + ' Absatz 2 Nummer 6 oder 7 BetrSichV in Verbindung mit § 32 Absatz 1 Nummer 14 Buchstabe a und Absatz 2 des Gesetzes über überwachungsbedürftige Anlagen (ÜAnlG): bis zu 100.000 Euro (alle Beträge im Abschnitt Bußgelder und Strafen).']),
   p('Stand der Texte: 5. Dezember 2026. Dies ist eine Erklärung der amtlichen Texte, keine Rechtsberatung. Was nicht gelesen oder nicht bestätigt werden konnte, wird im Text nicht als Tatsache behauptet.')),

  ('Quellen: was gelesen wurde, was nicht', p('Am 5. Dezember 2026 live von gesetze-im-internet.de gelesen:'),
   ul(['BetrSichV, Stand: „Zuletzt geändert durch Art. 27 G v. 18.12.2025 I Nr. 347“, §§ 1 bis 6, 10 bis 17, 19, 21 bis 24, Anhang 1 Nummer 4, Anhang 2 Abschnitt 1 und 2: ' + gii('betrsichv_2015/', 'BetrSichV im Volltext'),
     'ÜAnlG vom 27. Juli 2021 (der Kopf der Volltextseite zeigt keinen Änderungsvermerk), §§ 1 bis 11, 16, 17, 26, 27, 31 bis 34: ' + gii('_anlg/', 'ÜAnlG im Volltext'),
     'Aufzugsverordnung (12. ProdSV), Stand: „Zuletzt geändert durch Art. 5 V v. 2.3.2026 I Nr. 54“, §§ 1, 5, 6: ' + gii('prodsg2011v_12/', '12. ProdSV im Volltext'),
     'Produktsicherheitsgesetz (ProdSG), Stand: „Zuletzt geändert durch Art. 1 G v. 3.2.2026 I Nr. 29“, nur § 2: ' + gii('prodsg_2021/', 'ProdSG im Volltext'),
     'Arbeitsschutzgesetz (ArbSchG), Stand: „Zuletzt geändert durch Art. 7 G v. 22.12.2025 I Nr. 369“, §§ 2, 13, 22, 25, 26: ' + gii('arbschg/', 'ArbSchG im Volltext'),
     'SGB VII, Stand: „Zuletzt geändert durch Art. 3 G v. 12.5.2026 I Nr. 140“, §§ 15, 17, 19, 209: ' + gii('sgb_7/', 'SGB VII im Volltext'),
     'OWiG, Stand: „Zuletzt geändert durch Art. 7 G v. 22.10.2026 I Nr. 321“, §§ 10, 17: ' + gii('owig_1968/', 'OWiG im Volltext')]),
   p('Von publikationen.dguv.de gelesen: ' + D209 + ' (Ausgabe: Februar 2017) und DGUV Grundsatz 309-011 „Qualifizierung und Beauftragung von Beschäftigten aufzugsfremder Unternehmen für Arbeiten an Aufzugsanlagen“ (Ausgabe: Januar 2017). Beide richten sich an Unternehmen, die an Aufzügen arbeiten; die Betreiberprüfungen regeln sie nicht. Die Suche nach „Aufzug“ im DGUV-Katalog ergab am 5. Dezember 2026 keine Unfallverhütungsvorschrift (DGUV Vorschrift) zu Aufzügen.'),
   p('Nicht gelesen: die Technischen Regeln für Betriebssicherheit (TRBS), darunter TRBS 1201 Teil 4 und TRBS 3121. baua.de sperrt den Zugriff von unserem Server (HTTP 403); die Sperre wurde nicht umgangen. Was dort steht, behauptet diese Seite nicht. Von EUR-Lex gelesen: ' + EU33 + ' Artikel 1 und 2 und ' + EU42 + ' Anhang IV Ziffer 17, jeweils im Originaltext; spätere Änderungen dieser Richtlinien wurden nicht geprüft. Normen wie DIN EN 81 wurden nicht gelesen.')),

  ('Welche Anlagen sind gemeint', p(BA2 + ' Abschnitt 2 Nummer 2 BetrSichV nennt drei Gruppen:'),
   ol(['Buchstabe a: „Aufzugsanlagen im Sinne der Richtlinie 2014/33/EU“ (die Aufzugsrichtlinie, in Deutschland umgesetzt durch die 12. ProdSV).',
     'Buchstabe b: Maschinen im Sinne von Anhang IV Ziffer 17 der Maschinenrichtlinie, die entweder vorübergehend ein- oder angebaut werden, um Personen oder Personen und Güter während Bau- oder Instandsetzungsarbeiten „auf die unterschiedlichen Stockwerksebenen eines Gebäudes oder Ebenen eines Gerüsts oder Bauwerks zu befördern (Baustellenaufzüge)“, oder die „ortsfest und dauerhaft montiert, installiert und verwendet werden“, ausdrücklich einschließlich Fassadenbefahranlagen.',
     'Buchstabe c: Personen-Umlaufaufzüge.']),
   p('Ausgenommen sind Schiffshebewerke, Geräte und Anlagen zur Regalbedienung, Fahrtreppen und Fahrsteige, „Schrägbahnen, jedoch nicht Schrägaufzüge“, handbetriebene Aufzugsanlagen, mit Kranen fest verbundene Fördereinrichtungen für Kranführer und versenkbare Steuerhäuser auf Binnenschiffen.'),
   p('Zur Prüfung gehören auch „alle aufzugsexternen Sicherheitseinrichtungen, die für die sichere Verwendung der Aufzugsanlage erforderlich sind, wie Überdrucklüftungsanlage oder Notstromversorgung von Feuerwehraufzügen“ (Nummer 1).'),
   p('<strong>Treppenlift, Plattformlift, Lastenaufzug.</strong> Diese Wörter stehen in keinem gelesenen Text. Die Einordnung folgt aus den Definitionen der beiden EU-Richtlinien (Originaltexte auf EUR-Lex gelesen):'),
   ul(['Buchstabe a, Aufzugsrichtlinie 2014/33/EU: Sie gilt für Aufzüge, „die Gebäude und Bauten dauerhaft bedienen“ (Artikel 1 Absatz 1). „Aufzug“ ist ein Hebezeug, „das zwischen festgelegten Ebenen mittels eines Lastträgers verkehrt, der sich an starren, gegenüber der Horizontalen um mehr als 15° geneigten Führungen entlang fortbewegt“ (Artikel 2 Nummer 1). Sie gilt nicht für „Hebezeuge mit einer Fahrgeschwindigkeit von bis zu 0,15 m/s“, Baustellenaufzüge, Fahrtreppen und Fahrsteige (Artikel 1 Absatz 2). Reine Güteraufzüge fallen nur darunter, wenn der Lastträger betretbar ist und die Steuerung innen oder in Reichweite einer Person darin liegt (Artikel 1 Absatz 1 Buchstabe c; gleichlautend ' + PS1 + ' Absatz 1 12. ProdSV).',
     'Buchstabe b verweist auf Anhang IV Ziffer 17 der Maschinenrichtlinie 2006/42/EG: „Maschinen zum Heben von Personen oder von Personen und Gütern, bei denen die Gefährdung eines Absturzes aus einer Höhe von mehr als 3 m besteht.“ Davon erfasst die BetrSichV nur Baustellenaufzüge und ortsfest dauerhaft montierte Anlagen.',
     'Handbetriebene Aufzugsanlagen, Fahrtreppen und Fahrsteige sind ausdrücklich ausgenommen.']),
   p('Ein Treppen- oder Plattformlift, der höchstens 0,15 m/s fährt, fällt danach nicht unter Buchstabe a; unter Buchstabe b nur, wenn er ortsfest dauerhaft montiert ist und eine Absturzgefahr aus mehr als 3 m Höhe besteht. Die Geschwindigkeit entnehmen Sie den Herstellerangaben. Fragen Sie im Zweifel Hersteller oder ZÜS, nach welcher Richtlinie die Anlage in Verkehr gebracht wurde. Fällt sie nicht unter Anhang 2 Abschnitt 2, gelten die allgemeinen Prüfregeln für Arbeitsmittel (' + B14 + ' BetrSichV, siehe ' + GAM + ').'),
   p('Quellen: ' + BA2 + '; ' + EU33 + '; ' + EU42 + '; ' + PS1 + '.')),

  ('Wer ist verpflichtet', p('<strong>Arbeitgeber und gleichgestellte Verwender</strong>'),
   ul(['Arbeitgeber ist, wer nach ' + A2 + ' Absatz 3 Arbeitgeber ist: „natürliche und juristische Personen und rechtsfähige Personengesellschaften, die Personen nach Absatz 2 beschäftigen“ (' + B2 + ' Absatz 3 Satz 1 BetrSichV mit § 2 Absatz 3 ArbSchG).',
     '„Dem Arbeitgeber steht gleich, wer, ohne Arbeitgeber zu sein, zu gewerblichen oder wirtschaftlichen Zwecken eine überwachungsbedürftige Anlage verwendet“ (§ 2 Absatz 3 Satz 2 Nummer 1).',
     '„Verwendung“ umfasst „jegliche Tätigkeit“, ausdrücklich auch Betreiben, Instandhalten und Prüfen (§ 2 Absatz 2).',
     'Das ÜAnlG spricht vom „Betreiber“: wer „unter Berücksichtigung der rechtlichen, wirtschaftlichen und tatsächlichen Umstände bestimmenden Einfluss auf die Errichtung, die Änderung oder den Betrieb“ der Anlage ausübt (' + U2 + ' Nummer 3 ÜAnlG). Überwachungsbedürftig sind nach § 2 Nummer 1 ÜAnlG nur Anlagen, „die gewerblichen oder wirtschaftlichen Zwecken dienen oder durch die Beschäftigte gefährdet werden können“ und die eine Rechtsverordnung (hier die BetrSichV) als überwachungsbedürftig bestimmt.']),
   p('<strong>Vermieter, Eigentümergemeinschaft, Hausverwaltung</strong>'),
   p('Diese Wörter kommen in den gelesenen Texten nicht vor. Ob das Bereithalten eines Aufzugs in einem vermieteten Haus eine Verwendung „zu gewerblichen oder wirtschaftlichen Zwecken“ ist, sagt der Text nicht; das entscheidet im Streit die Aufsichtsbehörde. Zwei Stellen helfen bei der Einordnung:'),
   ol(['Die BetrSichV schützt bei überwachungsbedürftigen Anlagen auch „andere Personen im Gefahrenbereich“, soweit sie durch die Verwendung „durch Arbeitgeber im Sinne des § 2 Absatz 3“ gefährdet werden können (' + B1 + ' Absatz 1 Satz 4), also etwa Besucher oder Kunden (Begriff in § 2 Absatz 15).',
     'Ein Aufzug, der weder gewerblichen oder wirtschaftlichen Zwecken dient noch Beschäftigte gefährden kann, erfüllt die Definition in § 2 Nummer 1 ÜAnlG nach dem Wortlaut nicht.']),
   p('Praktisch: Arbeiten Beschäftigte im Gebäude oder dient der Aufzug einem Geschäftszweck, behandeln Sie die Pflichten dieser Seite als Ihre. Sind Sie unsicher, fragen Sie vor dem nächsten Prüftermin die Aufsichtsbehörde und lassen sich die Antwort schriftlich geben.'),
   p('<strong>Aufgaben übertragen</strong>'),
   ul(['Der Arbeitgeber kann „zuverlässige und fachkundige Personen schriftlich damit beauftragen, ihm obliegende Aufgaben nach diesem Gesetz in eigener Verantwortung wahrzunehmen“ (' + A13 + ' Absatz 2 ArbSchG). Verantwortlich sind daneben unter anderem gesetzliche Vertreter, vertretungsberechtigte Organe und mit der Leitung beauftragte Personen im Rahmen ihrer Aufgaben (§ 13 Absatz 1).',
     'Instandhaltung dürfen nur „fachkundige, beauftragte und unterwiesene Beschäftigte“ oder „sonstige für die Durchführung der Instandhaltungsarbeiten geeignete Auftragnehmer mit vergleichbarer Qualifikation“ durchführen (' + B10 + ' Absatz 2 Satz 2 BetrSichV).',
     'Fremdfirmen müssen „über die für die geplanten Arbeiten erforderliche Fachkunde verfügen“; Auftraggeber und Auftragnehmer informieren sich gegenseitig über Gefährdungen (' + B13 + ' Absatz 1).']),
   p('Quellen: ' + B2 + '; ' + U2 + '; ' + A2 + '; ' + A13 + '; ' + B10 + '; ' + B13 + '.')),

  ('Überblick: welche Prüfungen es gibt', ul([
    '<strong>Vor erstmaliger Inbetriebnahme:</strong> vor der ersten Inbetriebnahme, durch die ZÜS (' + B15 + ' Absatz 1, Anhang 2 Abschnitt 2 Nummer 3.1).',
    '<strong>Nach prüfpflichtiger Änderung:</strong> vor Wiederinbetriebnahme, durch die ZÜS (§ 15 Absatz 1, Nummer 3.2).',
    '<strong>Hauptprüfung:</strong> wiederkehrend, Frist höchstens zwei Jahre, durch die ZÜS (' + B16 + ', Nummer 4.1).',
    '<strong>Zwischenprüfung:</strong> in der Mitte zwischen zwei Hauptprüfungen, durch die ZÜS (Nummer 4.3).',
    '<strong>Nach außergewöhnlichen Ereignissen:</strong> nach dem Ereignis, durch die ZÜS, soweit eine Verordnung nichts anderes bestimmt (' + U7 + ' Absatz 1 und 6 ÜAnlG).',
    '<strong>Behördlich angeordnet:</strong> bei besonderem Anlass, wie angeordnet (' + B19 + ' Absatz 5 BetrSichV, ' + U27 + ' Absatz 5 Nummer 5 ÜAnlG).',
    '<strong>Kontrolle auf offensichtliche Mängel:</strong> regelmäßig, durch den Betreiber (Anhang 1 Nummer 4.6).']),
   p('Die allgemeinen Prüfregeln des § 14 Absatz 1 bis 3 gelten für überwachungsbedürftige Anlagen nicht, „soweit entsprechende Prüfungen in den §§ 15 und 16 vorgeschrieben sind“; § 14 Absatz 7 (Aufzeichnungen) gilt nicht, soweit § 17 Aufzeichnungen vorschreibt (§ 14 Absatz 8). Eine Prüfung nach außergewöhnlichen Ereignissen steht nicht in den §§ 15 und 16, wohl aber in § 7 Absatz 1 Satz 1 Nummer 3 ÜAnlG.'),
   p('Quellen: ' + B14 + '; ' + B15 + '; ' + B16 + '; ' + U7 + '.')),

  ('Prüfung vor Inbetriebnahme und nach Änderungen', ul([
    '„Der Arbeitgeber hat sicherzustellen, dass überwachungsbedürftige Anlagen vor erstmaliger Inbetriebnahme und vor Wiederinbetriebnahme nach prüfpflichtigen Änderungen geprüft werden.“ (' + B15 + ' Absatz 1 Satz 1)',
    '„Aufzugsanlagen im Sinne von Nummer 2 Satz 1 sind vor erstmaliger Inbetriebnahme von einer zugelassenen Überwachungsstelle zu prüfen.“ (Anhang 2 Abschnitt 2 Nummer 3.1); ebenso vor Wiederinbetriebnahme nach prüfpflichtigen Änderungen (Nummer 3.2).',
    'Geprüft wird nach Nummer 3.3, ob a) die technischen Unterlagen, „wie beispielsweise die EG-Konformitätserklärung und der Notfallplan“, vorhanden sind und der Inhalt der Notbefreiungsanleitung plausibel ist, b) die Anlage verordnungsgemäß errichtet wurde und sicher verwendet werden kann und c) die elektrische Anlage vorschriftsmäßig und, „soweit erforderlich, die Notrufweiterleitung an eine ständig besetzte Stelle gewährleistet ist“.',
    'Festgestellt wird auch, ob die Fristen der nächsten wiederkehrenden Prüfungen zutreffend festgelegt sind; im Streitfall entscheidet die Behörde (§ 15 Absatz 2 Satz 1 und 3). Was im Konformitätsbewertungsverfahren geprüft und dokumentiert wurde, muss nicht erneut geprüft werden (§ 15 Absatz 1 Satz 4).',
    'Der Montagebetrieb muss jedem Aufzug die EU-Konformitätserklärung beifügen (' + PS5 + ' Absatz 2 Satz 3 12. ProdSV) und die Betriebsanleitung „in deutscher Sprache“ (' + PS6 + ' Absatz 3).']),
   p('<strong>Was ist eine prüfpflichtige Änderung?</strong> „Prüfpflichtige Änderung ist jede Maßnahme, durch welche die Sicherheit eines Arbeitsmittels beeinflusst wird. Auch Instandsetzungsarbeiten können solche Maßnahmen sein.“ (§ 2 Absatz 9) Ob eine Änderung prüfpflichtig ist, beurteilt der Arbeitgeber selbst (§ 10 Absatz 5 Satz 3); er prüft auch, ob er dabei Herstellerpflichten nach dem ProdSG übernimmt (Satz 4). Eine Liste für Aufzüge gibt der Text nicht. Nach einer Änderung darf sich die Prüfung „darauf beschränken zu prüfen, ob die Aufzugsanlage vorschriftsmäßig geändert wurde und sicher funktioniert“ (Nummer 3.3 letzter Satz).'),
   p('Eine Unschärfe: Nummer 3.2 nennt für die Prüfung nach Änderungen die ZÜS. § 15 Absatz 3 Satz 3 sagt allgemein: „Darüber hinaus können alle Prüfungen nach prüfpflichtigen Änderungen, die nicht die Bauart oder die Betriebsweise einer überwachungsbedürftigen Anlage beeinflussen, von einer zur Prüfung befähigten Person durchgeführt werden.“ Wie beides zusammenpasst, sagt der Text nicht. Sicher ist die ZÜS; wer eine befähigte Person einsetzen will, klärt das vorher schriftlich mit ZÜS oder Behörde.'),
   p('Quellen: ' + B15 + '; ' + B2 + '; ' + B10 + '; ' + BA2 + '; ' + PS5 + '; ' + PS6 + '.')),

  ('Wiederkehrende Prüfung: Hauptprüfung und Zwischenprüfung', p('<strong>Hauptprüfung (Nummer 4.1 und 4.2)</strong>'),
   ul(['„Aufzugsanlagen im Sinne von Nummer 2 sind regelmäßig wiederkehrend von einer zugelassenen Überwachungsstelle zu prüfen (Hauptprüfung).“ Die elektrische Anlage ist eingeschlossen, soweit für die sichere Verwendung erforderlich.',
     '„Die Fristen für die wiederkehrenden Prüfungen sind vom Arbeitgeber nach § 3 Absatz 6 unter Berücksichtigung der erforderlichen Instandhaltungsmaßnahmen nach Anhang 1 Nummer 4.2 festzulegen. Die Prüffrist darf zwei Jahre nicht überschreiten.“',
     'Hält die ZÜS die Frist für unzutreffend, verkürzt der Arbeitgeber sie „in Abstimmung mit der zugelassenen Überwachungsstelle“; ist er nicht einverstanden, hat er „eine Entscheidung der zuständigen Behörde herbeizuführen“.',
     'Festgestellt wird, ob die Unterlagen, „insbesondere die EG-Konformitätserklärung und der Notfallplan“, vorhanden sind, die Notbefreiungsanleitung plausibel ist und die Anlage sich in einem verordnungsgemäßen Zustand befindet und sicher verwendet werden kann (Nummer 4.2). Eine Bauteilliste (Fangvorrichtung, Türen, Seile) enthält der Verordnungstext nicht.']),
   p('Zwei Jahre sind die Höchstfrist, keine Regelfrist. Die Frist ist so festzulegen, „dass die Arbeitsmittel bis zur nächsten festgelegten Prüfung sicher verwendet werden können“ (' + B3 + ' Absatz 6 Satz 3), und gehört in die Dokumentation der Gefährdungsbeurteilung (§ 3 Absatz 8 Satz 2 Nummer 4). Die Pflicht zur Fristfestlegung gilt ausdrücklich „auch für Aufzugsanlagen“ (§ 3 Absatz 6 Satz 2). Die Behörde kann die Fristen im Einzelfall verkürzen oder, wenn die Sicherheit anders gewährleistet ist, verlängern (' + B19 + ' Absatz 6).'),
   p('<strong>Zwischenprüfung (Nummer 4.3)</strong>'),
   p('„Zusätzlich zu der Prüfung nach Nummer 4.1 ist in der Mitte des Prüfzeitraums zwischen zwei Prüfungen nach Nummer 4.1 eine Prüfung durchzuführen (Zwischenprüfung). § 14 Absatz 5 gilt entsprechend.“ Sie umfasst „Sicht- und einfache Funktionsprüfungen sicherheitstechnischer Einrichtungen und die Prüfung ausgewählter sicherheitsrelevanter Bauteile“ und „ist von einer zugelassenen Überwachungsstelle durchzuführen“. Bei 24 Monaten Frist liegt die Mitte rechnerisch bei 12 Monaten; eine Monatszahl nennt der Text nicht.'),
   p('<strong>Fälligkeit und zwei Monate Spielraum</strong> (' + B14 + ' Absatz 5, über ' + B16 + ' Absatz 3). § 16 Absatz 3 Satz 1: „§ 14 Absatz 5 gilt entsprechend.“ Danach:'),
   ul(['Der Fälligkeitstermin wird „jeweils mit dem Monat und dem Jahr angegeben“ (Satz 1).',
     'Die nächste Frist beginnt mit dem Fälligkeitstermin der letzten Prüfung (Satz 2); bei Prüfung vor dem Fälligkeitstermin mit Monat und Jahr der Durchführung (Satz 3). Die Ausnahme in Satz 4 betrifft nur Prüffristen „von mehr als zwei Jahren“, also nicht Aufzüge.',
     'War die Anlage zum Fälligkeitstermin außer Betrieb gesetzt, darf sie erst nach der Prüfung wieder in Betrieb; die neue Frist beginnt mit dem Prüftermin (Satz 5).',
     '„Eine wiederkehrende Prüfung gilt als fristgerecht durchgeführt, wenn sie spätestens zwei Monate nach dem Fälligkeitstermin durchgeführt wurde.“ (Satz 6)',
     'Nach einer behördlich angeordneten Prüfung beginnt die Frist mit deren Monat und Jahr, „wenn diese der wiederkehrenden Prüfung entspricht“ (§ 16 Absatz 3 Satz 2).']),
   p('Wie eine vorgezogene Zwischenprüfung die Fälligkeit der nächsten Hauptprüfung beeinflusst, sagt der Text nicht; stimmen Sie das mit der ZÜS ab und halten Sie es fest.'),
   p('Quellen: ' + BA2 + '; ' + B3 + '; ' + B14 + '; ' + B16 + '; ' + B19 + '.')),

  ('Wer darf prüfen', ul([
    'Zugelassene Überwachungsstellen sind „die in Anhang 2 Abschnitt 1 genannten Stellen“ (' + B2 + ' Absatz 14), also Prüfstellen, „die von der Zulassungsbehörde für einen bestimmten Aufgabenbereich als Prüfstellen für überwachungsbedürftige Anlagen zugelassen sind“ (§ 2 Nummer 4 ÜAnlG). Zusätzlich verlangt Anhang 2 Abschnitt 1 Nummer 1 unter anderem eine Haftpflichtversicherung „mit einer Deckungssumme von mindestens 2,5 Millionen Euro“, ein Qualitätssicherungssystem mit regelmäßiger interner Auditierung und eine Vergütung der Prüfer, die nicht von Anzahl oder Ergebnis der Prüfungen abhängt.',
    'Prüfstellen von Unternehmen dürfen „nur für Prüfungen an überwachungsbedürftigen Anlagen im Sinne der Abschnitte 3 und 4 zugelassen werden“ (Abschnitt 1 Nummer 2), also nicht für Aufzüge.',
    'Die ZÜS und ihre Prüfer müssen „unabhängig und unparteilich“ sein gegenüber Unternehmen und Personen, die unter anderem „am Betrieb oder an der Instandhaltung“ der zu prüfenden Anlagen beteiligt sind (' + U16 + ' Absatz 1 ÜAnlG). Ihre Prüfer brauchen nach ' + U17 + ' ÜAnlG unter anderem die nötigen Kenntnisse aus Ausbildung, Erfahrung und Weiterbildung und fachliche Unabhängigkeit.',
    'Eine bloß „zur Prüfung befähigte Person“ (§ 2 Absatz 6) sieht Anhang 2 Abschnitt 2 für Aufzüge nicht vor (zur Ausnahme bei Änderungen siehe oben).']),
   p('Welche Stelle für Aufzüge zugelassen ist, steht nicht im Verordnungstext. Fragen Sie bei der Beauftragung nach der Zulassung für Aufzugsanlagen. Kosten regelt der Text nicht.'),
   p('Quellen: ' + B2 + '; ' + BA2 + '; ' + U2 + '; ' + U16 + '; ' + U17 + '.')),

  ('Prüfplakette, Aufzeichnungen, Prüfbescheinigung',
   p('§ 17 Absatz 2: „Unbeschadet der Aufzeichnungen und Prüfbescheinigungen nach Absatz 1 muss in der Kabine von Aufzugsanlagen eine Kennzeichnung, zum Beispiel in Form einer Prüfplakette, deutlich sichtbar und dauerhaft angebracht sein, aus der sich Monat und Jahr der nächsten wiederkehrenden Prüfung sowie der prüfenden Stelle ergibt.“ Die Plakette ist nur ein Beispiel; ein Format ist nicht vorgeschrieben. Ob sie die nächste Haupt- oder Zwischenprüfung zeigt, sagt der Text nicht ausdrücklich; beide sind wiederkehrende Prüfungen. Klären Sie das mit der ZÜS.'),
   p('<strong>§ 17 Absatz 1</strong>'),
   ul(['Der Arbeitgeber sorgt dafür, dass das Ergebnis jeder Prüfung nach §§ 15 und 16 aufgezeichnet wird; von der ZÜS „ist ... eine Prüfbescheinigung über das Ergebnis der Prüfung zu fordern“ (Sätze 1 und 2).',
     'Mindestinhalt (Satz 3 Nummer 1 bis 9): Anlagenidentifikation, Prüfdatum, Art der Prüfung, Prüfungsgrundlagen, Prüfumfang, Eignung und Funktionsfähigkeit der technischen sowie Eignung der organisatorischen Maßnahmen, Ergebnis, Fristen der nächsten wiederkehrenden Prüfungen, Name und Unterschrift des Prüfers mit Name der ZÜS; bei ausschließlich elektronisch übermittelten Dokumenten die elektronische Signatur.',
     '„Aufzeichnungen und Prüfbescheinigungen sind während der gesamten Verwendungsdauer am Betriebsort der überwachungsbedürftigen Anlage aufzubewahren und der zuständigen Behörde auf Verlangen vorzulegen. Sie können auch in elektronischer Form aufbewahrt werden.“ (Sätze 4 und 5)']),
   p('Das Wort „Prüfbuch“ kommt im Text nicht vor. Die Form (Ordner, Prüfbuch, elektronische Akte) ist frei, solange Mindestinhalt, Aufbewahrung am Betriebsort und Vorlage an die Behörde gesichert sind.'),
   p('Quelle: ' + B17 + '.')),

  ('Notruf und Befreiung eingeschlossener Personen (Anhang 1 Nummer 4.1)', ul([
    'Satz 1: „Wer eine Aufzugsanlage nach Anhang 2 Abschnitt 2 Nummer 2 Buchstabe a betreibt, hat dafür zu sorgen, dass im Fahrkorb der Aufzugsanlage ein Zweiwege-Kommunikationssystem wirksam ist, über das ein Notdienst ständig erreicht werden kann.“',
    'Satz 2: Ein Notfallplan ist „anzufertigen und einem Notdienst vor der Inbetriebnahme zur Verfügung zu stellen, damit dieser auf Notrufe unverzüglich angemessen reagieren und umgehend sachgerechte Hilfemaßnahmen einleiten kann“.',
    'Satz 3: „Sofern kein Notdienst vorhanden sein muss, ist der Notfallplan nach Satz 2 in der Nähe der Aufzugsanlage anzubringen.“',
    'Satz 4: Der Notfallplan „muss mindestens enthalten“: a) Standort der Aufzugsanlage, b) Angaben zum verantwortlichen Arbeitgeber, c) Angaben zu den Personen, die Zugang zu allen Einrichtungen der Anlage haben, d) Angaben zu den Personen, die eine Befreiung Eingeschlossener vornehmen können, e) Kontaktdaten der Personen, die Erste Hilfe leisten können (zum Beispiel Notarzt oder Feuerwehr), f) Angaben zum voraussichtlichen Beginn einer Befreiung, g) die Notbefreiungsanleitung.',
    'Satz 5: „Die Notbefreiungsanleitung und die zur Befreiung Eingeschlossener erforderlichen Einrichtungen sind vor der Inbetriebnahme in unmittelbarer Nähe der Anlage bereitzustellen.“',
    'Sätze 6 und 7: Bei Anlagen nach Buchstabe b, „in der eine Person eingeschlossen werden kann“, muss diese „Hilfe herbeirufen“ können; die Sätze 2 bis 5 gelten entsprechend.']),
   p('Was „ständig erreicht“ technisch heißt, wie oft der Notruf zu testen ist, welche Qualifikation die befreiende Person braucht und wie schnell befreit werden muss, sagt der gelesene Text nicht. „Wirksam“ heißt aber: Ein defekter Notruf erfüllt die Pflicht nicht. Für Personen-Umlaufaufzüge (Buchstabe c) nennt Nummer 4.1 keine Notrufpflicht; für sie gilt Nummer 4.4 (nur eingewiesene Beschäftigte, andere Personen nur mit Schutzmaßnahmen).'),
   p('<strong>Altanlagen:</strong> Aufzüge nach Buchstabe a, die vor dem 30. Juni 1999, und nach Buchstabe b, die vor dem 31. Dezember 1996 erstmals zur Verfügung gestellt wurden, mussten Nummer 4.1 „spätestens am 31. Dezember 2020“ erfüllen; das gilt „nicht für den Notfallplan“ (' + B24 + ' Absatz 2).'),
   p('Allgemein gilt außerdem: Beschäftigte und andere Personen müssen bei einem Unfall oder Notfall „unverzüglich gerettet und ärztlich versorgt werden können“, und die Notfallinformationen müssen auch Rettungsdiensten zur Verfügung stehen (' + B11 + ' Absatz 2 und 3). Zur Ersten Hilfe im Betrieb siehe ' + GEH + '.'),
   p('Quellen: ' + BA1 + '; ' + B24 + '; ' + B11 + '.')),

  ('Betrieb: Instandhaltung, Kontrolle, Meldung', ul([
    '<strong>Instandhaltung:</strong> „Wer eine Aufzugsanlage nach Anhang 2 Abschnitt 2 Nummer 2 betreibt, hat Instandhaltungsmaßnahmen nach § 10 unter Berücksichtigung von Art und Intensität der Nutzung der Anlage zu treffen.“ (Anhang 1 Nummer 4.2) Herstellerangaben sind zu berücksichtigen, notwendige Maßnahmen „unverzüglich“ durchzuführen (' + B10 + ' Absatz 1). Das ÜAnlG verlangt, dass die Anlage „durch Instandhaltungsmaßnahmen dauerhaft in einem sicheren Zustand gehalten“ wird (' + U5 + ' Absatz 4 ÜAnlG).',
    '<strong>Kontrolle:</strong> Der Betreiber hat die Anlage „regelmäßig auf offensichtliche Mängel, die die sichere Verwendung beeinträchtigen können, zu kontrollieren“ (Anhang 1 Nummer 4.6). Allgemein sind Arbeitsmittel „vor ihrer jeweiligen Verwendung“ auf offensichtliche Mängel zu kontrollieren und Schutz- und Sicherheitseinrichtungen regelmäßig auf Funktionsfähigkeit; das gilt auch bei Anlagen mit wiederkehrenden Prüfungen nach § 16 (' + B4 + ' Absatz 5 Sätze 3 und 4). Wie oft „regelmäßig“ ist, legt der Betreiber in der Gefährdungsbeurteilung fest.',
    '<strong>Umgebung und Triebwerksraum:</strong> Im unmittelbaren Bereich dürfen „keine Einrichtungen vorhanden sein, die den sicheren Betrieb gefährden können“ (Nummer 4.3); der Triebwerksraum darf „nur zugangsberechtigten Personen zugänglich sein“ (Nummer 4.5).',
    '<strong>Arbeiten fremder Gewerke:</strong> Für Reinigung, Maler- oder RWA-Arbeiten im Schacht durch aufzugsfremde Firmen gibt es den DGUV Grundsatz 309-011 (Ausgabe Januar 2017) mit Vorgaben zu Qualifizierung, Beauftragung und Einweisung „durch eine fachkundige Person an der Anlage“; er verweist auf die ' + D209 + '. Beides sind Empfehlungen der DGUV, keine Gesetze.',
    '<strong>Meldung:</strong> Bei Anlagen nach Anhang 2 ist der Behörde „unverzüglich“ anzuzeigen „jeden Unfall, bei dem ein Mensch getötet oder erheblich verletzt worden ist“ und „jeden Schadensfall, bei dem Bauteile oder sicherheitstechnische Einrichtungen versagt haben“ (' + B19 + ' Absatz 1). Die Behörde kann eine sicherheitstechnische Beurteilung durch eine ZÜS auf Kosten des Arbeitgebers verlangen (§ 19 Absatz 2).',
    '<strong>Zusammenarbeit:</strong> Arbeiten Beschäftigte mehrerer Arbeitgeber am Aufzug, stimmen sie Gefährdungsbeurteilungen und Schutzmaßnahmen ab (' + B13 + ' Absatz 2); Betreiber benachbarter überwachungsbedürftiger Anlagen ebenso (' + U6 + ' ÜAnlG).']),
   p('Quellen: ' + BA1 + '; ' + B4 + '; ' + B10 + '; ' + B13 + '; ' + B19 + '; ' + U5 + '; ' + U6 + '.')),

  ('Gefährdungsbeurteilung und Unterweisung', ul([
    '„Für Aufzugsanlagen gilt Satz 1 nur, wenn sie von einem Arbeitgeber im Sinne des § 2 Absatz 3 Satz 1 verwendet werden.“ (' + B3 + ' Absatz 1 Satz 3) Die Pflicht zur Gefährdungsbeurteilung trifft für Aufzüge also nach der BetrSichV den Arbeitgeber im engeren Sinn, nicht den nur gleichgestellten Verwender; die Fristfestlegung gilt dagegen für alle Aufzüge (§ 3 Absatz 6 Satz 2). Das ÜAnlG verlangt vom Betreiber eine dokumentierte Gefährdungsbeurteilung „vorbehaltlich einer abweichenden Regelung“ in einer Verordnung (' + U4 + ' ÜAnlG). Ob § 3 Absatz 1 Satz 3 diese abweichende Regelung ist, sagt der Text nicht; dokumentieren Sie im Zweifel.',
    'Nur fachkundige Personen dürfen die Gefährdungsbeurteilung durchführen; fehlt die Kenntnis, muss sich der Arbeitgeber beraten lassen (§ 3 Absatz 3). Dokumentiert werden mindestens Gefährdungen, Schutzmaßnahmen, Art und Umfang der Prüfungen mit Fristen und das Ergebnis der Wirksamkeitsprüfung, auch elektronisch (§ 3 Absatz 8). Siehe ' + GGB + '.',
    'Unterweisung: vor der ersten Verwendung, danach „in regelmäßigen Abständen, mindestens jedoch einmal jährlich“; Datum und Namen schriftlich (' + B12 + ' Absatz 1). Wie weit das für Beschäftigte gilt, die den Aufzug nur als Fahrgast nutzen, sagt der Text nicht. Siehe ' + GUW + '.']),
   p('Quellen: ' + B3 + '; ' + B12 + '; ' + U4 + '.')),

  ('Mängel und Betriebsverbot', ul([
    '„Der Betreiber darf eine überwachungsbedürftige Anlage nicht betreiben, wenn sie Mängel aufweist, die die Sicherheit und Gesundheit Beschäftigter oder anderer Personen im Gefahrenbereich der Anlage gefährden. Dies gilt insbesondere, wenn bei einer Prüfung entsprechende Mängel festgestellt wurden.“ (' + U8 + ' ÜAnlG)',
    '<strong>Gefährlicher Mangel:</strong> Die ZÜS benachrichtigt unverzüglich die Behörde, teilt dem Betreiber mit, dass die Anlage nicht betrieben werden darf und „in geeigneter Weise entsprechend zu kennzeichnen ist“, und dass sie erst nach einer Nachprüfung wieder in Betrieb darf (' + U10 + ' Absatz 1 ÜAnlG).',
    '<strong>Sicherheitserheblicher Mangel:</strong> Die ZÜS setzt eine Frist, innerhalb der sie mit einer Nachprüfung zu beauftragen ist (§ 10 Absatz 2); der Betreiber hat die Nachprüfung sicherzustellen (' + U7 + ' Absatz 1 Satz 2). Wird sie nicht beauftragt oder ist der Mangel nicht beseitigt, benachrichtigt die ZÜS die Behörde „innerhalb von 14 Tagen“ (§ 10 Absatz 3).',
    '<strong>Übrige Mängel:</strong> „innerhalb eines angemessenen Zeitraums, spätestens innerhalb eines Jahres, zu beseitigen“ (§ 7 Absatz 3 ÜAnlG).',
    'Auf Verlangen der ZÜS stellt der Betreiber unverzüglich Hilfskräfte und Hilfsmittel, erteilt Auskünfte und legt Unterlagen vor (§ 7 Absatz 5 ÜAnlG).',
    'Die BetrSichV verbietet, Arbeitsmittel mit Mängeln, „welche die sichere Verwendung beeinträchtigen“, zur Verfügung zu stellen (' + B5 + ' Absatz 2), und Anlagen mit vorgeschriebenen Prüfungen zu verwenden, wenn diese nicht durchgeführt und dokumentiert wurden (§ 4 Absatz 4).',
    'Die ZÜS meldet Standort, Betreiber und nach jeder Prüfung den Prüfstatus an das Anlagenkataster der Länder (' + U11 + ' Absatz 2 ÜAnlG).']),
   p('Quellen: ' + U7 + '; ' + U8 + '; ' + U10 + '; ' + U11 + '; ' + B4 + '; ' + B5 + '.')),

  ('Was Behörde und Berufsgenossenschaft verlangen können', ul([
    'Aufsicht führen die Landesbehörden (' + U26 + ' Absatz 1 ÜAnlG); welche Behörde, regelt das Landesrecht. Sie kann Auskünfte und Unterlagen verlangen, die Anlage zu Betriebs- und Geschäftszeiten besichtigen, in Geschäftsunterlagen Einsicht nehmen, Unfallursachen untersuchen und Begleitung verlangen; der Betreiber hat das zu dulden (' + U27 + ' Absatz 1, 2 und 4 ÜAnlG). Auskünfte, die ihn oder nahe Angehörige der Verfolgung aussetzen würden, darf er verweigern (§ 27 Absatz 1 Satz 2).',
    'Anordnen kann sie unter anderem Maßnahmen zur Pflichterfüllung und zur Gefahrenabwehr, die Untersagung des Betriebs bis zur Befolgung, die Stilllegung oder Beseitigung einer Anlage „ohne eine nach § 7 Absatz 1 erforderliche Prüfung“ und eine außerordentliche Prüfung (§ 27 Absatz 5 Nummer 1 bis 5 ÜAnlG; ebenso § 19 Absatz 5 BetrSichV).',
    'Auf Verlangen sind ihr die Dokumentation der Gefährdungsbeurteilung, Angaben zu den verantwortlichen Personen und zu den Schutzmaßnahmen einschließlich der Betriebsanweisung zu übermitteln (§ 19 Absatz 3 BetrSichV), außerdem Aufzeichnungen und Prüfbescheinigungen (§ 17 Absatz 1).',
    'Nach dem ArbSchG kann die Behörde Auskünfte verlangen, Betriebsstätten betreten und Arbeitsmittel prüfen (' + A22 + ' Absatz 1 und 2) sowie im Einzelfall Maßnahmen anordnen und bei Nichtausführung die Verwendung der Arbeitsmittel untersagen (§ 22 Absatz 3).',
    'Die Unfallversicherungsträger (Berufsgenossenschaften, Unfallkassen) überwachen die Prävention in den Unternehmen und beraten (' + S17 + ' Absatz 1 SGB VII); ihre Aufsichtspersonen dürfen Betriebsstätten betreten, Auskünfte verlangen, Unterlagen einsehen und Arbeitsmittel prüfen (' + S19 + ' Absatz 2 SGB VII). Unfallverhütungsvorschriften dürfen nur erlassen werden, soweit „staatliche Arbeitsschutzvorschriften hierüber keine Regelung treffen“ (' + S15 + ' Absatz 1 SGB VII); die Aufzugsprüfung regelt die BetrSichV.']),
   p('Quellen: ' + U26 + '; ' + U27 + '; ' + B19 + '; ' + A22 + '; ' + S15 + '; ' + S17 + '; ' + S19 + '.')),

  ('Bußgelder und Strafen',
   p('Fahrlässigkeit wird nur geahndet, wenn das Gesetz es ausdrücklich sagt (' + O10 + '); alle Tatbestände unten nennen „vorsätzlich oder fahrlässig“. Keine der Höchstgrenzen unterscheidet zwischen Vorsatz und Fahrlässigkeit. Deshalb gilt § 17 Absatz 2 OWiG: Fahrlässiges Handeln kann „im Höchstmaß nur mit der Hälfte des angedrohten Höchstbetrages“ geahndet werden. Jede Zeile nennt den Verstoß, die Bußgeldnorm, den Höchstbetrag und den Betrag bei Fahrlässigkeit.'),
   ul(['Prüfung vor Inbetriebnahme oder nach Änderung nicht sichergestellt (§ 22 Absatz 2 Nummer 6): § 32 Absatz 1 Nummer 14a, Absatz 2 ÜAnlG; 100.000 Euro, bei Fahrlässigkeit 50.000 Euro.',
     'Haupt- oder Zwischenprüfung nicht sichergestellt (§ 22 Absatz 2 Nummer 7): wie oben; 100.000 Euro, bei Fahrlässigkeit 50.000 Euro.',
     'Notruf nicht wirksam, Notfallplan, Befreiungseinrichtungen, Hilfe herbeirufen (§ 22 Absatz 2 Nummer 1 bis 4): wie oben; 100.000 Euro, bei Fahrlässigkeit 50.000 Euro.',
     'Personen-Umlaufaufzug (§ 22 Absatz 2 Nummer 5, 5a): wie oben; 100.000 Euro, bei Fahrlässigkeit 50.000 Euro.',
     'Vollziehbare Anordnung einer außerordentlichen Prüfung nach § 19 Absatz 5 Satz 1 nicht befolgt (§ 22 Absatz 2 Nummer 9): wie oben; 100.000 Euro, bei Fahrlässigkeit 50.000 Euro.',
     'Unfall- oder Schadensanzeige nach § 19 Absatz 1 (§ 22 Absatz 3): § 32 Absatz 1 Nummer 14b, Absatz 2 ÜAnlG; 10.000 Euro, bei Fahrlässigkeit 5.000 Euro.',
     'Betrieb trotz Betriebsverbot (§ 8 Satz 1 ÜAnlG): § 32 Absatz 1 Nummer 8 ÜAnlG; 100.000 Euro, bei Fahrlässigkeit 50.000 Euro.',
     'Angeordnete Prüfung nicht unverzüglich durchführen lassen (§ 7 Absatz 4 ÜAnlG): § 32 Absatz 1 Nummer 5 ÜAnlG; 100.000 Euro, bei Fahrlässigkeit 50.000 Euro.',
     'Vollziehbare Anordnung nach § 27 Absatz 5 Nummer 2 bis 5 ÜAnlG nicht befolgt: § 32 Absatz 1 Nummer 12b ÜAnlG; 100.000 Euro, bei Fahrlässigkeit 50.000 Euro.',
     'Instandhaltung: Anlage nicht in sicherem Zustand gehalten (§ 5 Absatz 4 ÜAnlG): § 32 Absatz 1 Nummer 2 ÜAnlG; 10.000 Euro, bei Fahrlässigkeit 5.000 Euro.',
     'Hilfskräfte, Auskünfte oder Unterlagen für die ZÜS (§ 7 Absatz 5 ÜAnlG): § 32 Absatz 1 Nummer 6, 7 ÜAnlG; 10.000 Euro, bei Fahrlässigkeit 5.000 Euro.',
     'Gefährdungsbeurteilung, Aktualisierung, Dokumentation (§ 22 Absatz 1 Nummer 1, 5, 6): § 25 Absatz 1 Nummer 1, Absatz 2 ArbSchG; 5.000 Euro, bei Fahrlässigkeit 2.500 Euro.',
     'Verwendung ohne durchgeführte und dokumentierte Prüfung (§ 22 Absatz 1 Nummer 8): wie oben; 5.000 Euro, bei Fahrlässigkeit 2.500 Euro.',
     'Arbeitsmittel mit Mängeln verwenden lassen (§ 22 Absatz 1 Nummer 9): wie oben; 5.000 Euro, bei Fahrlässigkeit 2.500 Euro.',
     'Information, erste Unterweisung, Betriebsanweisung (§ 22 Absatz 1 Nummer 25 bis 27): wie oben; 5.000 Euro, bei Fahrlässigkeit 2.500 Euro.',
     'Unterlagen nach § 19 Absatz 3 nicht übermittelt (§ 22 Absatz 1 Nummer 33): wie oben; 5.000 Euro, bei Fahrlässigkeit 2.500 Euro.',
     'Vollziehbare Anordnung nach § 22 Absatz 3 ArbSchG nicht befolgt (Arbeitgeber, verantwortliche Person): § 25 Absatz 1 Nummer 2a, Absatz 2 ArbSchG; 30.000 Euro, bei Fahrlässigkeit 15.000 Euro.']),
   p('<strong>Hinweise zur Liste</strong>'),
   ul(['Nummer 26 erfasst nur die Unterweisung vor Aufnahme der Verwendung (§ 12 Absatz 1 Satz 2), nicht die jährliche Wiederholung (Satz 3).',
     'Nicht als eigener Tatbestand genannt sind Anhang 1 Nummer 4.3, 4.5 und 4.6 (Umgebung, Triebwerksraum, Kontrolle) und § 17 (Aufzeichnungen, Plakette). Die Behörde kann ihre Erfüllung anordnen (§ 27 Absatz 5 Nummer 1 ÜAnlG, § 22 Absatz 3 ArbSchG). Ein Verstoß gegen eine Anordnung nach § 27 Absatz 5 Nummer 1 ÜAnlG steht nicht in § 32 Absatz 1 Nummer 12 ÜAnlG; gegen eine Anordnung nach § 22 Absatz 3 ArbSchG gilt die letzte Zeile der Liste.',
     'Eine versäumte Prüfung kann zugleich unter § 22 Absatz 1 Nummer 8 und Absatz 2 Nummer 6 oder 7 fallen; welche Vorschrift die Behörde heranzieht, entscheidet sie.',
     'Die Höhe im Einzelfall richtet sich nach Bedeutung der Tat, Vorwurf und wirtschaftlichen Verhältnissen (' + O17 + ' Absatz 3 OWiG). Die Geldbuße „soll den wirtschaftlichen Vorteil, den der Täter aus der Ordnungswidrigkeit gezogen hat, übersteigen“; dafür darf das Höchstmaß überschritten werden (§ 17 Absatz 4 OWiG).']),
   p('<strong>Strafen:</strong> Wer eine vorsätzliche Handlung nach § 22 Absatz 2 „beharrlich wiederholt“ oder dadurch „Leben oder Gesundheit eines anderen oder fremde Sachen von bedeutendem Wert gefährdet“, ist nach ' + U33 + ' ÜAnlG strafbar: Freiheitsstrafe bis zu einem Jahr oder Geldstrafe (' + B23 + ' Absatz 2 BetrSichV). Wer durch eine vorsätzliche Handlung nach § 22 Absatz 1 Leben oder Gesundheit eines Beschäftigten gefährdet, ist nach ' + A26 + ' Nummer 2 ArbSchG strafbar, mit demselben Strafrahmen (§ 23 Absatz 1 BetrSichV).'),
   p('Quellen: ' + B22 + '; ' + B23 + '; ' + U32 + '; ' + U33 + '; ' + A25 + '; ' + A26 + '; ' + O10 + '; ' + O17 + '.')),

  ('Schritt für Schritt', ol([
    'Klären Sie, ob Ihre Anlage unter Anhang 2 Abschnitt 2 Nummer 2 fällt und ob Sie Arbeitgeber oder gleichgestellter Verwender sind. Bei Zweifeln Hersteller, ZÜS oder Behörde fragen und die Antwort ablegen.',
    'Legen Sie je Anlage eine Akte an: Konformitätserklärung, Betriebsanleitung, Prüfbescheinigungen, Notfallplan, Notbefreiungsanleitung, Wartungs- und Kontrollnachweise.',
    'Legen Sie die Hauptprüfungsfrist fest (höchstens zwei Jahre) und schreiben Sie sie in die Dokumentation der Gefährdungsbeurteilung.',
    'Beauftragen Sie eine für Aufzüge zugelassene ZÜS mit Haupt- und Zwischenprüfung; tragen Sie die Fälligkeiten (Monat und Jahr) in Ihren Terminplan ein.',
    'Prüfen Sie nach jeder Prüfung die Kennzeichnung in der Kabine.',
    'Sorgen Sie für einen wirksamen Notruf, geben Sie den Notfallplan dem Notdienst und stellen Sie Notbefreiungsanleitung und Befreiungseinrichtungen in unmittelbarer Nähe bereit.',
    'Lassen Sie fachkundig instand halten und kontrollieren Sie regelmäßig auf offensichtliche Mängel.',
    'Beseitigen Sie Mängel fristgerecht; bei gefährlichen Mängeln bleibt der Aufzug außer Betrieb bis zur Nachprüfung.',
    'Melden Sie Unfälle mit Toten oder erheblich Verletzten und Schadensfälle unverzüglich der Behörde.'])),

  ('Beispiel, erfunden: Terminrechnung',
   p('Beispiel, erfunden: Die Muster Hausverwaltung GmbH betreibt im fiktiven Bürohaus Hafenhof in Musterstadt einen Personenaufzug (Buchstabe a). Ihre Beschäftigten arbeiten im Haus; sie ist Arbeitgeber nach § 2 Absatz 3 Satz 1. In der Gefährdungsbeurteilung legt sie 24 Monate als Hauptprüfungsfrist fest, die zulässige Höchstfrist.'),
   ul(['Hauptprüfung: 03/2025 (angenommen).',
     'Zwischenprüfung: 03/2026 (Mitte: 12 Monate nach 03/2025).',
     'Nächste Hauptprüfung fällig: 03/2027 (03/2025 plus 24 Monate).',
     'Letzter fristgerechter Monat: 05/2027 („spätestens zwei Monate nach dem Fälligkeitstermin“, § 14 Absatz 5 Satz 6).',
     'Prüfung vorgezogen auf 01/2027: nächste Fälligkeit 01/2029 (Frist ab Monat der Durchführung, Satz 3).',
     'Prüfung in 05/2027 (noch fristgerecht): nächste Fälligkeit 03/2029 (Frist ab letztem Fälligkeitstermin, Satz 2).']),
   p('Findet bis Ende 05/2027 keine Hauptprüfung statt, kommt ein Verstoß nach § 22 Absatz 2 Nummer 7 BetrSichV in Betracht: Höchstbetrag 100.000 Euro, bei Fahrlässigkeit 50.000 Euro. Das ist der gesetzliche Rahmen, keine übliche Höhe. Bei einer kürzeren Frist verschieben sich alle Termine.')),

  ('Vorlagen zum Kopieren', p('<strong>Aufzugsakte (Beispiel, erfunden)</strong>'),
   ul(['EU-/EG-Konformitätserklärung: Anhang 2 Abschnitt 2 Nummer 3.3, 4.2; § 5 Absatz 2 12. ProdSV. Ablage: Reiter 1. Stand: vorhanden.',
     'Betriebsanleitung (deutsch): § 6 Absatz 3 12. ProdSV. Ablage: Reiter 1. Stand: vorhanden.',
     'Prüfbescheinigungen: § 17 Absatz 1, gesamte Verwendungsdauer. Ablage: Reiter 2. Stand: 03/2025, 03/2026.',
     'Gefährdungsbeurteilung mit Prüffrist: § 3 Absatz 6 und 8. Ablage: Reiter 3. Stand: 24 Monate.',
     'Notfallplan: Anhang 1 Nummer 4.1. Ablage: Notdienst und Reiter 4. Stand: aktuell.',
     'Notbefreiungsanleitung, Befreiungseinrichtung: Anhang 1 Nummer 4.1 Satz 5. Ablage: Technikraum, Schrank 2. Stand: vorhanden.',
     'Instandhaltungsnachweise: Anhang 1 Nummer 4.2, § 10. Ablage: Reiter 5. Stand: laufend.',
     'Kontrollen auf offensichtliche Mängel: Anhang 1 Nummer 4.6. Ablage: Reiter 6. Stand: laufend.',
     'Kennzeichnung in der Kabine: § 17 Absatz 2. Ablage: Kabine. Stand: 03/2027, prüfende Stelle.']),
   p('<strong>Notfallplan nach Anhang 1 Nummer 4.1 (Beispiel, erfunden)</strong>'),
   ul(['a) Standort: Hafenhof, Musterstraße 1, Musterstadt, Aufzug A, Treppenhaus Nord.',
     'b) Verantwortlicher Arbeitgeber: Muster Hausverwaltung GmbH, Frau Beispiel, Telefon 0000 000000.',
     'c) Personen mit Zugang zu allen Einrichtungen: Hausmeister Herr Muster; Beispiel Aufzüge GmbH.',
     'd) Personen, die befreien können: Techniker der Beispiel Aufzüge GmbH, Bereitschaft 0000 000001.',
     'e) Erste Hilfe: Notruf 112 (Notarzt, Feuerwehr).',
     'f) Voraussichtlicher Beginn einer Befreiung: wie mit dem Notdienst vereinbart (hier eintragen).',
     'g) Notbefreiungsanleitung: beigefügt, Fassung des Herstellers.'])),

  ('Häufige Fehler', ol([
    'Zwei Jahre als feste Frist verstehen. Es ist die Höchstfrist; die Frist muss kürzer sein, wenn die Anlage sonst nicht bis zur nächsten Prüfung sicher ist (§ 3 Absatz 6).',
    'Die Zwischenprüfung vergessen. Sie ist eine eigene ZÜS-Prüfung in der Mitte des Prüfzeitraums.',
    'Plakette fehlt, ist abgelaufen oder hängt nicht in der Kabine (§ 17 Absatz 2).',
    'Nur die Plakette beachten und die Prüfbescheinigung nicht aufbewahren (§ 17 Absatz 1).',
    'Notruf einrichten, aber nie auf Wirksamkeit achten (Anhang 1 Nummer 4.1 Satz 1).',
    'Kein Notfallplan beim Notdienst oder keine Notbefreiungsanleitung vor Ort.',
    'Die Wartungsfirma für die Prüfstelle halten. Die ZÜS muss von der Instandhaltung unabhängig sein (§ 16 Absatz 1 ÜAnlG).',
    'Nach Umbau oder sicherheitsrelevanter Reparatur ohne Prüfung wieder in Betrieb gehen (§ 15 Absatz 1, Nummer 3.2).',
    'Mängel liegen lassen: Gefährliche Mängel verbieten den Betrieb (§ 8 ÜAnlG), andere sind spätestens in einem Jahr zu beseitigen (§ 7 Absatz 3 ÜAnlG).',
    'Einen Unfall oder Schadensfall nicht melden (§ 19 Absatz 1).'])),

  ('Wie Sie das im Alltag dokumentieren',
   p('Prüfbescheinigungen, Notfallplan, Wartungs- und Kontrollnachweise brauchen Sie als Nachweis für die Behörde. Eine Aufzeichnung mit dem Mindestinhalt des § 17, die am Betriebsort verfügbar ist, genügt dem Text; die elektronische Form ist zulässig. Kontrollen und Termine können Sie zum Beispiel mit Datum und Namen per WhatsApp oder Telegram mit Quickler erfassen, das Protokoll bekommen Sie als PDF oder Word. Das ersetzt weder die Prüfbescheinigung der ZÜS noch die Kennzeichnung in der Kabine.')),

  ('Verwandte Seiten', ul([GGB, GAM, GUW, GEH, GBR, GEL])),
 ],
 faq=[
  ('Muss mein Aufzug geprüft werden?', 'Ja, wenn er unter Anhang 2 Abschnitt 2 Nummer 2 fällt und Sie Arbeitgeber oder gleichgestellter Verwender sind: vor der Inbetriebnahme, nach prüfpflichtigen Änderungen und wiederkehrend (§§ 15, 16).'),
  ('Wie oft muss ein Aufzug geprüft werden?', 'Die Hauptprüfungsfrist legen Sie fest, höchstens zwei Jahre; in der Mitte folgt die Zwischenprüfung (Nummer 4.1 und 4.3). Bei 24 Monaten heißt das rechnerisch alle 12 Monate eine ZÜS-Prüfung.'),
  ('Was ist der Unterschied zwischen Haupt- und Zwischenprüfung?', 'Die Hauptprüfung prüft Unterlagen, Zustand und sichere Verwendung samt elektrischer Anlage (Nummer 4.1, 4.2). Die Zwischenprüfung umfasst „Sicht- und einfache Funktionsprüfungen sicherheitstechnischer Einrichtungen und die Prüfung ausgewählter sicherheitsrelevanter Bauteile“ (Nummer 4.3). Beide macht eine ZÜS.'),
  ('Was bedeutet ZÜS?', '„Zugelassene Überwachungsstelle“, definiert in § 2 Absatz 14 BetrSichV und § 2 Nummer 4 ÜAnlG. Die Abkürzung selbst verwendet die BetrSichV nur in Anhang 2 Abschnitt 4.'),
  ('Darf die Wartungsfirma prüfen?', 'Nicht als ZÜS für eine Anlage, an deren Instandhaltung sie beteiligt ist: Die ZÜS muss „unabhängig und unparteilich“ sein (§ 16 Absatz 1 ÜAnlG).'),
  ('Was muss auf der Prüfplakette stehen?', 'Monat und Jahr der nächsten wiederkehrenden Prüfung und die prüfende Stelle, deutlich sichtbar und dauerhaft in der Kabine (§ 17 Absatz 2). Ein Format ist nicht vorgeschrieben.'),
  ('Muss ich ein Prüfbuch führen?', 'Das Wort steht nicht im Text. Verlangt sind Aufzeichnungen und Prüfbescheinigungen mit dem Mindestinhalt des § 17 Absatz 1 Satz 3, in beliebiger Form.'),
  ('Wie lange muss ich Prüfbescheinigungen aufbewahren?', '„Während der gesamten Verwendungsdauer am Betriebsort“ (§ 17 Absatz 1 Satz 4), elektronisch zulässig. Das „mindestens bis zur nächsten Prüfung“ des § 14 Absatz 7 gilt hier nicht (§ 14 Absatz 8 Satz 2).'),
  ('Darf ich alles digital führen?', 'Ja: „Sie können auch in elektronischer Form aufbewahrt werden.“ (§ 17 Absatz 1 Satz 5) Die Kennzeichnung in der Kabine bleibt trotzdem Pflicht.'),
  ('Was passiert, wenn jemand stecken bleibt?', 'Bei Aufzügen nach Buchstabe a erreicht die Person über das Zweiwege-Kommunikationssystem den Notdienst, der den Notfallplan hat; Notbefreiungsanleitung und Befreiungseinrichtungen liegen in unmittelbarer Nähe (Anhang 1 Nummer 4.1). Eine Befreiungsfrist nennt der Text nicht; der Notfallplan gibt den „voraussichtlichen Beginn einer Befreiung“ an.'),
  ('Darf unser Hausmeister Eingeschlossene befreien?', 'Der Notfallplan muss die Personen nennen, „die eine Befreiung Eingeschlossener vornehmen können“ (Buchstabe d). Welche Qualifikation sie brauchen, sagt der gelesene Text nicht; fragen Sie Hersteller oder Wartungsfirma und halten Sie die Unterweisung fest.'),
  ('Braucht jeder Aufzug einen Notruf?', 'Buchstabe a: ja, mit ständig erreichbarem Notdienst. Buchstabe b: Wer eingeschlossen werden kann, muss „Hilfe herbeirufen“ können (Sätze 6 und 7). Für Personen-Umlaufaufzüge regelt Nummer 4.1 nichts; dort gilt Nummer 4.4.'),
  ('Wer ist verantwortlich, wenn ich nur Vermieter oder Hausverwaltung bin?', 'Der Text nennt beide nicht. Verpflichtet ist der Arbeitgeber und, gleichgestellt, wer die Anlage „zu gewerblichen oder wirtschaftlichen Zwecken“ verwendet (§ 2 Absatz 3). Fragen Sie im Zweifel die Behörde schriftlich.'),
  ('Gilt das für den Aufzug im eigenen Einfamilienhaus?', 'Dient er weder gewerblichen oder wirtschaftlichen Zwecken noch können Beschäftigte gefährdet werden, ist die Definition des § 2 Nummer 1 ÜAnlG nach dem Wortlaut nicht erfüllt. Ob das etwa bei Pflegekräften im Haus anders ist, sagt der Text nicht.'),
  ('Gilt das für Treppenlifte und Lastenaufzüge?', 'Bis 0,15 m/s Fahrgeschwindigkeit nicht als Aufzug nach Buchstabe a (Artikel 1 Absatz 2 Richtlinie 2014/33/EU); als Maschine nach Buchstabe b nur bei ortsfester Montage und Absturzgefahr aus mehr als 3 m (Anhang IV Ziffer 17 Richtlinie 2006/42/EG). Reine Güteraufzüge nur mit betretbarem Lastträger und Steuerung innen. Sonst gilt § 14 BetrSichV.'),
  ('Was gilt für einen Aufzug von vor 1999?', 'Die Notrufpflichten der Nummer 4.1 galten für ihn spätestens ab dem 31. Dezember 2020, ohne den Notfallplan (§ 24 Absatz 2). Eine Befreiung alter Anlagen von Prüfungen oder Kennzeichnung steht nicht im Text.'),
  ('Wann muss nach Umbau oder Reparatur erneut geprüft werden?', 'Vor der Wiederinbetriebnahme nach einer prüfpflichtigen Änderung, also jeder Maßnahme, „durch welche die Sicherheit eines Arbeitsmittels beeinflusst wird“ (§ 2 Absatz 9, § 15 Absatz 1). Ob das vorliegt, beurteilen Sie selbst (§ 10 Absatz 5 Satz 3).'),
  ('Ich habe den Termin um einen Monat überschritten. Was nun?', 'Bis zwei Monate nach dem Fälligkeitstermin gilt die Prüfung als fristgerecht (§ 14 Absatz 5 Satz 6); die nächste Frist läuft dann ab dem alten Fälligkeitstermin. Danach kommt § 22 Absatz 2 Nummer 7 in Betracht.'),
  ('Was gilt nach einem Unfall?', 'Unfälle mit Toten oder erheblich Verletzten und Schadensfälle mit versagenden Bauteilen sind unverzüglich anzuzeigen (§ 19 Absatz 1). Die Behörde kann eine Beurteilung durch eine ZÜS auf Ihre Kosten und eine außerordentliche Prüfung verlangen (§ 19 Absatz 2 und 5).'),
  ('Was passiert, wenn die ZÜS einen Mangel findet?', 'Gefährlicher Mangel: Betriebsverbot bis zur Nachprüfung (§ 8, § 10 Absatz 1 ÜAnlG). Sicherheitserheblicher Mangel: Nachprüfung in der gesetzten Frist (§ 10 Absatz 2). Sonst: Beseitigung spätestens innerhalb eines Jahres (§ 7 Absatz 3).'),
  ('Muss ich eine Gefährdungsbeurteilung für den Aufzug machen?', 'Als Arbeitgeber im Sinne des § 2 Absatz 3 Satz 1: ja (§ 3 Absatz 1 Satz 3). Die Prüffrist müssen Sie in jedem Fall festlegen (§ 3 Absatz 6 Satz 2).'),
  ('Gelten die TRBS 1201 Teil 4 und TRBS 3121?', 'Bekannt gegebene Regeln sind zu berücksichtigen; bei ihrer Einhaltung „ist davon auszugehen, dass die in dieser Verordnung gestellten Anforderungen erfüllt sind“ (§ 4 Absatz 3). Den Inhalt dieser TRBS konnten wir nicht lesen (baua.de gesperrt); prüfen Sie ihn selbst.'),
  ('Wie hoch ist das Bußgeld für eine versäumte Prüfung?', 'Bis zu 100.000 Euro, bei Fahrlässigkeit bis zu 50.000 Euro (§ 22 Absatz 2 Nummer 6 oder 7 BetrSichV, § 32 Absatz 1 Nummer 14 Buchstabe a und Absatz 2 ÜAnlG, § 17 Absatz 2 OWiG). Eine übliche Höhe nennt der Text nicht.'),
  ('Kann die Behörde den Aufzug stilllegen?', 'Ja, unter anderem bei Betrieb ohne die nach § 7 Absatz 1 erforderliche Prüfung (§ 27 Absatz 5 Nummer 4 ÜAnlG) und mit einer Betriebsuntersagung bis zur Befolgung von Anordnungen (Nummer 3).'),
  ('Gibt es Besonderes für Feuerwehraufzüge?', 'Zur Prüfung gehören auch aufzugsexterne Sicherheitseinrichtungen wie „Überdrucklüftungsanlage oder Notstromversorgung von Feuerwehraufzügen“ (Anhang 2 Abschnitt 2 Nummer 1). Mehr steht im gelesenen Text nicht.'),
  ('Was kostet Quickler?', PRICE),
 ])

# Das Problem / So löst Quickler das (17 Dec 2026)
solve(GUIDE,
 ptitle='Plakette in der Kabine, Bescheinigung am Betriebsort, Hauptprüfung nach höchstens zwei Jahren',
 ptext='In der Kabine muss eine Kennzeichnung „deutlich sichtbar und dauerhaft“ Monat und Jahr der nächsten wiederkehrenden Prüfung zeigen, und Prüfaufzeichnungen und Prüfbescheinigungen bleiben „während der gesamten Verwendungsdauer am Betriebsort“ (BetrSichV § 17). Die Frist legt der Arbeitgeber fest, höchstens zwei Jahre, mit einer Zwischenprüfung in der Mitte. Bei mehreren Anlagen an mehreren Standorten ist Plakette, Bescheinigung und Notruf je Anlage im Blick zu halten.',
 stitle='Plakette, Bescheinigung und Notruf je Aufzug festhalten',
 s1='Bauen Sie den Check aus der letzten Prüfbescheinigung der ZÜS. Die Fragen je Anlage: Standort, Monat und Jahr auf der Plakette, prüfende Stelle, Hauptprüfung oder Zwischenprüfung, Notruf erreichbar, Notfallplan und Notbefreiungsanleitung vorhanden.',
 s2='Senden Sie den Check an die Person, die den Aufzug im Haus betreut, und lassen Sie ihn sich an den Tagen wiederholen, die Sie wählen, zum Beispiel monatlich. Die Termine der Prüfungen legen Sie selbst fest.',
 s3='Die Person fotografiert die Plakette in der Kabine und die Notbefreiungsanleitung und sagt per Sprachnachricht, ob der Notruf eine Verbindung gab.',
 s4='Monat und Jahr der Plakette stehen mit ihrem Foto da, dazu die prüfende Stelle, wer es wann geschickt hat und die Antwort zum Notruf. Ein Nein beim Notruf kann nach Ihrer Regel auf die Liste zu erledigen kommen. Die Prüfbescheinigung hängen Sie als Foto oder Dokument an.',
 s5='Teilen Sie den Link, den jeder ohne Login öffnen kann, damit die Behörde das Protokoll auf Verlangen einsehen kann, oder laden Sie es als PDF herunter.',
 closing='Es führt keine Haupt- oder Zwischenprüfung durch, rechnet keine Fälligkeit aus und spricht nicht für die zugelassene Überwachungsstelle oder die Behörde.',
)
