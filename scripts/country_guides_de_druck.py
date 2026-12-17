# German law guide: Druckbehälter und Druckluftanlagen prüfen (BetrSichV, ÜAnlG) (5 Dec 2026). Reviewed note:
# areas/website/country-notes/de-druckbehaelter-druckanlagen-betrsichv.md, review log de-l6-review-druck.md.
# Sources as on gesetze-im-internet.de on 5 Dec 2026: BetrSichV (Zuletzt geändert durch Art. 27 G v. 18.12.2025 I Nr. 347),
# ÜAnlG (27.7.2021, in Kraft 16.7.2021, kein Änderungsvermerk), ArbSchG §§ 25, 26, OWiG § 17; EUR-Lex Originaltexte RL 2014/68/EU und 2014/29/EU.
# baua.de (TRBS) HTTP 403, nicht gelesen. Keine DGUV-Schrift.
from country_guides_de_common import base, PRICE, gl, gii, ol, ul, p, a, solve

B = 'betrsichv_2015/'
BV = gii(B + 'BJNR004910015.html', 'BetrSichV im Volltext')
BA2 = gii(B + 'anhang_2.html', 'BetrSichV Anhang 2')
B2 = gii(B + '__2.html', 'BetrSichV § 2')
B3 = gii(B + '__3.html', 'BetrSichV § 3')
B12 = gii(B + '__12.html', 'BetrSichV § 12')
B14 = gii(B + '__14.html', 'BetrSichV § 14')
B15 = gii(B + '__15.html', 'BetrSichV § 15')
B16 = gii(B + '__16.html', 'BetrSichV § 16')
B17 = gii(B + '__17.html', 'BetrSichV § 17')
B18 = gii(B + '__18.html', 'BetrSichV § 18')
B19 = gii(B + '__19.html', 'BetrSichV § 19')
B22 = gii(B + '__22.html', 'BetrSichV § 22')
B23 = gii(B + '__23.html', 'BetrSichV § 23')
U = '_anlg/'
UV = gii(U + 'BJNR316200021.html', 'ÜAnlG im Volltext')
U2 = gii(U + '__2.html', 'ÜAnlG § 2')
U7 = gii(U + '__7.html', 'ÜAnlG § 7')
U8 = gii(U + '__8.html', 'ÜAnlG § 8')
U10 = gii(U + '__10.html', 'ÜAnlG § 10')
U11 = gii(U + '__11.html', 'ÜAnlG § 11')
U32 = gii(U + '__32.html', 'ÜAnlG § 32')
U33 = gii(U + '__33.html', 'ÜAnlG § 33')
AS25 = gii('arbschg/__25.html', 'ArbSchG § 25')
AS26 = gii('arbschg/__26.html', 'ArbSchG § 26')
O17 = gii('owig_1968/__17.html', 'OWiG § 17')
E68 = a('https://eur-lex.europa.eu/legal-content/DE/TXT/HTML/?uri=CELEX:32014L0068', 'Richtlinie 2014/68/EU (Druckgeräte)')
E29 = a('https://eur-lex.europa.eu/legal-content/DE/TXT/HTML/?uri=CELEX:32014L0029', 'Richtlinie 2014/29/EU (einfache Druckbehälter)')
GAM = gl('pruefung-von-arbeitsmitteln-betrsichv', 'unserem Leitfaden zur Prüfung von Arbeitsmitteln')
GGB = gl('gefaehrdungsbeurteilung', 'unserem Leitfaden zur Gefährdungsbeurteilung')
GUW = gl('unterweisung-arbeitsschutz', 'unserem Leitfaden zur Unterweisung')

GUIDE = base('druckbehaelter-druckluft-pruefung-betrsichv',
 title='Druckbehälter und Druckluftanlagen prüfen: Zuständigkeit, Fristen, Bescheinigung | Quickler',
 desc='Druckluftbehälter und Kompressor-Kessel prüfen nach BetrSichV Anhang 2 Abschnitt 4: ZÜS oder befähigte Person (Tabellen 4 und 7), Prüffristen, Prüfbescheinigung mit neun Angaben, Mängel, Bußgelder bis 100.000 Euro. Mit Beispiel.',
 h1='Druckbehälter und Druckluftanlagen prüfen: Wer prüft, wann und was Sie aufbewahren müssen.',
 lede='Ein Druckluftbehälter am Kompressor kann eine überwachungsbedürftige Anlage nach der Betriebssicherheitsverordnung und dem Gesetz über überwachungsbedürftige Anlagen sein und dann geprüft werden müssen. Ob und von wem, hängt von Bauart, Fluid, Druck und Volumen ab: Das Produkt aus höchstzulässigem Druck in bar und Volumen in Litern entscheidet mit, ob eine zugelassene Überwachungsstelle (ZÜS) oder eine zur Prüfung befähigte Person prüft. Hier lesen Sie, welche Prüfungen vorgeschrieben sind, wie die Fristen laufen, was in die Prüfbescheinigung gehört, was bei Mängeln gilt, welche Bußgelder die Gesetze nennen und was wir nicht lesen konnten. Dies ist eine Erklärung der amtlichen Texte, keine Rechtsberatung.',
 take=['Erfassen Sie jeden Druckbehälter mit Typenschild: höchstzulässiger Druck PS, Volumen V, Baujahr, Fluid und die Richtlinie, nach der er in Verkehr gebracht wurde (laut Konformitätserklärung, unser Hinweis). Rechnen Sie PS mal V aus.',
  'Klären Sie die Bauart: Ein serienmäßig geschweißter Behälter für Luft oder Stickstoff bis 30 bar kann ein „einfacher Druckbehälter“ sein (Tabelle 7), andere Druckbehälter für Luft gehören meist in Tabelle 4.',
  'Entnehmen Sie der Tabelle, ob für die Prüfung vor Inbetriebnahme und die wiederkehrende Prüfung eine ZÜS oder eine befähigte Person zuständig ist, und beauftragen Sie sie.',
  'Ermitteln Sie die Prüffrist in der Gefährdungsbeurteilung, spätestens innerhalb von sechs Monaten nach der Inbetriebnahme, höchstens zehn Jahre, und führen Sie die Fälligkeit mit Monat und Jahr.',
  'Lassen Sie jede Prüfung aufzeichnen, verlangen Sie von der ZÜS eine Prüfbescheinigung mit den neun Mindestangaben und bewahren Sie sie während der gesamten Verwendungsdauer am Betriebsort auf.',
  'Betreiben Sie keinen Behälter mit gefährdenden Mängeln, beseitigen Sie festgestellte Mängel spätestens binnen eines Jahres, beauftragen Sie Nachprüfungen und unterweisen Sie die Beschäftigten mindestens einmal jährlich (§ 12 Absatz 1 Satz 3 BetrSichV).'],
 panels=[
  ('Das Wichtigste in Kürze', ul([
    'Betroffen sind Druckluftbehälter (Kompressor-Kessel), Dampf- und Heißwassererzeuger, Druckgasbehälter und bestimmte Rohrleitungen. Sie sind „Druckanlagen“ im Sinne von Anhang 2 Abschnitt 4 BetrSichV und damit überwachungsbedürftige Anlagen, wenn sie zugleich Druckgeräte nach der Richtlinie 2014/68/EU (außer Artikel 4 Absatz 3), ortsbewegliche Druckgeräte oder einfache Druckbehälter mit mehr als 50 bar mal Liter sind oder enthalten (' + BA2 + ' Nummer 2.1; ' + B2 + ' Absatz 13).',
    'Geprüft wird vor der ersten Inbetriebnahme, nach prüfpflichtigen Änderungen und wiederkehrend (' + B15 + ', ' + B16 + '; Anhang 2 Abschnitt 4 Nummer 4 und 5).',
    'Wer prüft, hängt von Bauart, Volumen, Druck und Fluid ab: eine zugelassene Überwachungsstelle (ZÜS) oder eine zur Prüfung befähigte Person („bP“) nach den Tabellen 2 bis 11. Ein Kompressor-Kessel kann ein „einfacher Druckbehälter“ nach Richtlinie 2014/29/EU sein (geschweißter Serienbehälter für Luft oder Stickstoff, höchstens 30 bar); dann gilt Tabelle 7, für andere Druckbehälter mit Luft Tabelle 4.',
    'Fristen: Der Arbeitgeber legt die Prüffrist in der Gefährdungsbeurteilung fest und muss sie „spätestens innerhalb von sechs Monaten nach der Inbetriebnahme“ ermitteln (Nummer 5.4). Sie darf zehn Jahre nicht überschreiten (Nummer 5.3). Für Teile, die eine ZÜS prüft, gelten Höchstfristen: Druckbehälter äußere Prüfung 2 Jahre, innere 5 Jahre, Festigkeitsprüfung 10 Jahre; einfache Druckbehälter innere 5 Jahre, Festigkeitsprüfung 10 Jahre, äußere entfällt (Tabelle 1).',
    'Aufzeichnung: Prüfaufzeichnung oder Prüfbescheinigung mit neun Mindestangaben, aufzubewahren „während der gesamten Verwendungsdauer am Betriebsort“ (' + B17 + ' Absatz 1).',
    'Mängel: Eine Anlage mit Mängeln, die die Sicherheit und Gesundheit gefährden, darf nicht betrieben werden (' + U8 + '). Festgestellte Mängel sind „innerhalb eines angemessenen Zeitraums, spätestens innerhalb eines Jahres“ zu beseitigen (' + U7 + ' Absatz 3).',
    'Fehlende Prüfung vor Inbetriebnahme oder wiederkehrende Prüfung (auch: Prüffrist nicht binnen sechs Monaten ermittelt) und Betrieb trotz gefährdender Mängel sind Ordnungswidrigkeiten mit Bußgeld bis zu 100.000 Euro, bei Fahrlässigkeit höchstens die Hälfte (siehe „Bußgelder und Strafen“).']),
   p('Stand der Texte: 5. Dezember 2026. Dies ist eine Erklärung der amtlichen Texte, keine Rechtsberatung. Was wir nicht lesen oder nicht bestätigen konnten, steht an der jeweiligen Stelle ausdrücklich dabei und wird nicht als Tatsache behauptet.')),

  ('Quellen: was gelesen wurde, was nicht',
   p('Am 5. Dezember 2026 mit einfachen Abrufen von gesetze-im-internet.de geladen und gelesen (der Stand steht jeweils dabei):'),
   ul(['Betriebssicherheitsverordnung (BetrSichV), Stand: „Zuletzt geändert durch Art. 27 G v. 18.12.2025 I Nr. 347“. Gelesen: §§ 1, 2, 3 Absatz 6, 12, 14 bis 19, 22, 23; Anhang 2 Abschnitt 4 (Druckanlagen) Nummer 1 bis 7, Tabellen 1 bis 11, aus Tabelle 12 die Zeilen 7.3, 7.6, 7.7, 7.8, 7.10, 7.14 und 7.25 bis 7.30, sonst nur die Überschriften. Die Tabellen wurden zusätzlich aus dem HTML-Quelltext Zeile für Zeile gelesen, weil der Fließtext sie verstümmelt: ' + BV + ' und ' + BA2,
     'Gesetz über überwachungsbedürftige Anlagen (ÜAnlG) vom 27. Juli 2021 (BGBl. I S. 3146, 3162), in Kraft seit 16.7.2021, ohne Änderungsvermerk im Kopf. Gelesen: §§ 1 bis 11, 32, 33: ' + UV,
     'Arbeitsschutzgesetz §§ 25, 26 (Bußgeld, Strafe): ' + AS25 + ' und ' + AS26,
     'Gesetz über Ordnungswidrigkeiten § 17 (Höhe der Geldbuße, Fahrlässigkeit): ' + O17,
     'EUR-Lex, Originaltexte (spätere Änderungen nicht geprüft): ' + E68 + ' Artikel 1 Absatz 2, Artikel 4 Absatz 1 und 3, Artikel 13; ' + E29 + ' Artikel 1.']),
   p('Die Katalogsuche auf publikationen.dguv.de nach „Druckbehälter“, „Druckluft“ und „Kompressor“ ergab am 5. Dezember 2026 keine DGUV Vorschrift zu Druckbehältern; dieser Leitfaden stützt sich auf keine DGUV-Schrift.'),
   p('Nicht gelesen: Die Technischen Regeln für Betriebssicherheit (TRBS 1201, TRBS 1115, TRBS 2141 und weitere) auf baua.de. Der Server antwortete mit HTTP 403 (die Seite zur TRBS 1201 am 5. Dezember 2026 zweimal geprüft); das haben wir nicht umgangen. Was in der Praxis über die Verordnung hinaus gilt, etwa Prüfinhalte der TRBS, Prüfberichte und Betriebsanweisung nach TRBS, steht deshalb nicht als Tatsache in diesem Leitfaden. Ebenfalls nicht gelesen: die Druckgeräterichtlinie über die genannten Artikel hinaus (Anhänge, Kategorien) und das Produktsicherheitsgesetz.')),

  ('Ist mein Behälter prüfpflichtig?',
   p('Anhang 2 Abschnitt 4 Nummer 2.1 nennt vier Gruppen von Druckanlagen: a) Dampfkesselanlagen mit beheizten überhitzungsgefährdeten Druckgeräten zur Erzeugung von Dampf oder Heißwasser mit mehr als 110 Grad Celsius, b) „Druckbehälteranlagen außer Dampfkesselanlagen“, c) Füllanlagen für verdichtete, verflüssigte oder unter Druck gelöste Gase, d) Rohrleitungsanlagen unter innerem Überdruck für bestimmte nach CLP gekennzeichnete Stoffe (zum Beispiel entzündbare Gase H220 und H221, ätzend H314).'),
   p('Druckanlagen müssen zugleich Druckgeräte im Sinne der Richtlinie 2014/68/EU (mit Ausnahme der Druckgeräte nach Artikel 4 Absatz 3), ortsbewegliche Druckgeräte im Sinne der Richtlinie 2010/35/EU oder einfache Druckbehälter sein oder enthalten; ausgenommen sind einfache Druckbehälter mit höchstens 50 bar mal Liter (Nummer 2.1 Satz 2).'),
   p('Fluidgruppe 1 umfasst unter anderem entzündbare Gase und Flüssigkeiten (H220, H221, H224 bis H226), akut toxische Stoffe (H300, H310, H330), oxidierende Gase (H270) und Flüssigkeiten (H271, H272) sowie explosive Stoffe. „Die Fluidgruppe 2 umfasst alle Fluide, die nicht unter Fluidgruppe 1 genannt sind“ (Nummer 2.3 Buchstabe b). Druckluft fällt nach dieser Definition in Fluidgruppe 2; das ist unsere Einordnung, die Verordnung nennt Druckluft nicht ausdrücklich.'),
   p('So rechnen Sie: Das Produkt PS mal V ist der höchstzulässige Druck in bar mal das Volumen in Litern (Spaltenüberschrift „PS ⋅ V [Bar ⋅ Liter]“ der Tabellen). Beispiel: 11 bar mal 500 Liter sind 5.500 bar mal Liter. Die Rechnung ist unsere. Einfache Druckbehälter mit höchstens 50 bar mal Liter sind ausgenommen; Tabelle 7 und Zeile 1 der Tabelle 4 beginnen bei mehr als 50 bar mal Liter; Zeile 4 der Tabelle 4 (V höchstens 1 Liter, PS über 1.000 bar) nennt keine Untergrenze für PS mal V.')),

  ('Wer darf prüfen: ZÜS oder befähigte Person',
   p('Grundregel (Nummer 6): Die Prüfungen „sind von einer zugelassenen Überwachungsstelle durchzuführen. Abweichend ... können die Prüfungen von zur Prüfung befähigten Personen durchgeführt werden, wenn dies in Tabelle 2 bis 11 oder in Nummer 7 Tabelle 12 vorgesehen ist“. Die ZÜS ist eine von der Zulassungsbehörde zugelassene Prüfstelle (' + U2 + ' Nummer 4). Besteht eine Druckanlage nur aus Anlagenteilen, die eine befähigte Person prüfen darf, darf sie auch die ganze Anlage prüfen (Nummer 6 Satz 3).'),
   p('Erst die Bauart klären: Ein „einfacher Druckbehälter“ im Sinne der ' + E29 + ' ist ein serienmäßig hergestellter, geschweißter Behälter, der „Luft oder Stickstoff aufzunehmen“ bestimmt ist, aus unlegiertem Qualitätsstahl oder Aluminium, mit höchstens 30 bar und PS mal V höchstens 10.000 bar mal Liter (Artikel 1 Absatz 1). Solche Behälter fallen nicht unter die Druckgeräterichtlinie (' + E68 + ' Artikel 1 Absatz 2 Buchstabe c) und werden nach Tabelle 7 zugeordnet. Ein Kompressor-Kessel kann also ein einfacher Druckbehälter sein. Andere Druckbehälter für Luft sind in der Regel Druckgeräte nach der Richtlinie 2014/68/EU und gehören in Tabelle 4. Ausnahmen nennt Artikel 1 Absatz 2 der Richtlinie, zum Beispiel Geräte, die höchstens unter Kategorie I fallen würden und von der Maschinenrichtlinie 2006/42/EG erfasst werden (Buchstabe f). Ob solche Behälter dann überhaupt Druckanlagen nach Nummer 2.1 sind, ist nicht bestätigt.'),
   p('Welche Richtlinie gilt, steht in der Konformitätserklärung oder auf dem Typenschild; das ist unser Hinweis, die Verordnung sagt es nicht so.'),
   p('Tabelle 7 (einfache Druckbehälter), alle vier Zeilen. Bereich in PS mal V (bar mal Liter), Prüfung vor Inbetriebnahme, wiederkehrende Prüfung:'),
   ul(['Mehr als 50 bis 200 (PS mehr als 0,5 bis 30 bar): zur Prüfung befähigte Person, zur Prüfung befähigte Person.',
     'Mehr als 200 bis 10.000 bei PS mehr als 0,5 bis 1 bar: zur Prüfung befähigte Person, zur Prüfung befähigte Person.',
     'Mehr als 200 bis 1.000 (PS mehr als 1 bis 30 bar): ZÜS, zur Prüfung befähigte Person.',
     'Mehr als 1.000 bis 10.000 (PS mehr als 1 bis 30 bar): ZÜS, ZÜS.']),
   p('Tabelle 4 (Druckbehälter, Gase und Dämpfe der Fluidgruppe 2), alle fünf Zeilen in der Reihenfolge der Verordnung. Bedingungen, vor Inbetriebnahme, wiederkehrend (Nummer 4 und 5):'),
   ul(['Zeile 1: V mehr als 1 bis 200 Liter, PS mehr als 0,5 bar, PS mal V mehr als 50 bis 200: zur Prüfung befähigte Person, zur Prüfung befähigte Person.',
     'Zeile 2: V mehr als 200 Liter, PS mehr als 0,5 bis 1 bar (die Tabelle nennt hier keinen Wert für PS mal V): zur Prüfung befähigte Person, zur Prüfung befähigte Person.',
     'Zeile 3: V mehr als 1 Liter, PS mehr als 1 bar, PS mal V mehr als 200 bis 1.000: ZÜS, zur Prüfung befähigte Person.',
     'Zeile 4: V höchstens 1 Liter, PS mehr als 1.000 bar: ZÜS, ZÜS.',
     'Zeile 5: V mehr als 1 Liter, PS mehr als 1 bar, PS mal V mehr als 1.000: ZÜS, ZÜS.']),
   p('Die Zeilen enthalten weitere Bedingungen für Volumen und Druck; vollständig steht das in der Tabelle selbst (' + BA2 + '). Lesen Sie dort nach, statt unsere Zusammenfassung zu übernehmen. Ähnliche Tabellen: Tabelle 2 (Dampf- und Heißwassererzeuger), Tabelle 3 (Fluidgruppe 1 Gase, untere Grenze 25 bar mal Liter), Tabellen 5 und 6 (nicht überhitzte Flüssigkeiten), Tabellen 8 bis 11 (Rohrleitungen).'),
   p('Anforderungen an die zur Prüfung befähigte Person im Bereich Druckanlagen (Nummer 3): einschlägige technische Berufsausbildung oder ausreichende technische Qualifikation, Kenntnis des zugehörigen Regelwerks, „mindestens einjährige Erfahrung“ mit Herstellung, Zusammenbau, Betrieb oder Instandhaltung der zu prüfenden Anlagen und Wissen auf aktuellem Stand durch Schulungen. Sie unterliegt bei der Prüfung keinen fachlichen Weisungen des Arbeitgebers und darf wegen ihrer Prüftätigkeit nicht benachteiligt werden (' + B14 + ' Absatz 6). Allgemein zur Person: ' + GAM + '.')),

  ('Prüfung vor Inbetriebnahme und nach Änderung',
   ul(['Der Arbeitgeber stellt sicher, dass überwachungsbedürftige Anlagen „vor erstmaliger Inbetriebnahme und vor Wiederinbetriebnahme nach prüfpflichtigen Änderungen geprüft werden“ (' + B15 + ' Absatz 1). Geprüft wird, ob die technischen Unterlagen (zum Beispiel die Betriebsanleitung) vorhanden und plausibel sind, ob die Anlage vorschriftsmäßig errichtet wurde und sicher ist, und ob technische Maßnahmen geeignet und funktionsfähig und organisatorische Maßnahmen geeignet sind (Nummer 4.2).',
     'Festzustellen ist auch, ob die Fristen für die nächsten wiederkehrenden Prüfungen „zutreffend festgelegt wurden“ (§ 15 Absatz 2 Satz 1). Bei Druckanlagen, deren Frist erst nach Nummer 5.4 ermittelt wird, ist diese Feststellung „unmittelbar nach deren Ermittlung durchzuführen“ (Satz 2).',
     '„Prüfpflichtige Änderung“ ist „jede Maßnahme, durch welche die Sicherheit eines Arbeitsmittels beeinflusst wird. Auch Instandsetzungsarbeiten können solche Maßnahmen sein“ (' + B2 + ' Absatz 9). Ein neuer Verdichter oder der Austausch eines Sicherheitsventils kann dazugehören.',
     'Kompressor als fertige Maschine: Bei Maschinen mit eingebauten Druckgeräten oder einfachen Druckbehältern beschränkt sich die Prüfung vor der erstmaligen Inbetriebnahme auf die Prüfung der technischen Unterlagen, wenn aus ihnen die richtige Auswahl und sichere Montage hervorgeht und die Sicherheit nicht von den Aufstellungsbedingungen abhängt (Tabelle 12 Nummer 7.25 Buchstabe b, Fußnote 1). Wiederkehrende Prüfungen bleiben (Zuständigkeit nach den Tabellen 2 bis 7, Fristen nach Nummer 5.8 und 5.9).',
     'Dampfkessel, die länger als zwei Jahre außer Betrieb waren, dürfen erst nach innerer Prüfung wieder in Betrieb genommen werden (Nummer 4.1 Satz 2).',
     'Bei ortsveränderlichen Anlagen, die an einem neuen Standort aufgestellt werden, kann eine befähigte Person prüfen (§ 15 Absatz 3 Satz 4); nicht für erlaubnispflichtige Dampfkesselanlagen (Satz 5).',
     'Eine Erlaubnis der Behörde brauchen nur bestimmte Anlagen, zum Beispiel bestimmte Dampfkessel und Füllanlagen mit mehr als 10 Kilogramm Füllkapazität je Stunde (' + B18 + ' Absatz 1 Nummer 1 und 2). Ein normaler Druckluftbehälter ist dort nicht genannt. Ob eine örtliche Genehmigung nötig ist, wurde nicht geprüft.'])),

  ('Wiederkehrende Prüfungen und Fristen',
   ul(['Druckanlagen und ihre Anlagenteile sind wiederkehrend zu prüfen (Nummer 5.1). Anlagenteile werden äußerlich geprüft, innerlich geprüft und auf Festigkeit (Nummer 5.5).',
     'Die Prüffrist der Druckanlage legt der Arbeitgeber in der Gefährdungsbeurteilung fest, höchstens zehn Jahre (Nummer 5.3). Er ermittelt sie spätestens innerhalb von sechs Monaten nach der Inbetriebnahme (Nummer 5.4). Die Fristen sind so festzulegen, dass das Arbeitsmittel bis zur nächsten Prüfung sicher verwendet werden kann (' + B3 + ' Absatz 6 Satz 3). Mehr zur Gefährdungsbeurteilung in ' + GGB + '.',
     'Höchstfristen bei Prüfung durch eine ZÜS (Tabelle 1): Dampfkessel äußere Prüfung 1 Jahr, innere 3 Jahre, Festigkeitsprüfung 9 Jahre; Druckbehälter (Tabellen 3 bis 6) äußere 2 Jahre (Ausnahmen nach Nummer 5.6 Satz 1), innere 5 Jahre, Festigkeit 10 Jahre; einfache Druckbehälter (Tabelle 7) äußere entfällt, innere 5 Jahre, Festigkeit 10 Jahre; Rohrleitungen äußere 5 Jahre, Festigkeit 5 Jahre, innere entfällt.',
     'Äußere Prüfungen können bei Druckbehältern entfallen, es sei denn, sie sind feuerbeheizt, abgasbeheizt oder elektrisch beheizt (Nummer 5.6 Satz 1 Buchstabe a), und bei einfachen Druckbehältern (Buchstabe b). Bei Rohrleitungen können innere Prüfungen entfallen (Satz 2).',
     'Für Anlagenteile, die eine befähigte Person prüfen darf (Tabellen 2 bis 9), beträgt die vom Arbeitgeber festzulegende Prüffrist höchstens zehn Jahre. Die Festigkeitsprüfung kann auf 15 Jahre verlängert werden, wenn bei der äußeren oder inneren Prüfung nachgewiesen wird, dass sicher betrieben werden kann; der Nachweis gehört in die Dokumentation der Gefährdungsbeurteilung (Nummer 5.9).',
     'Fälligkeit: Sie wird mit Monat und Jahr angegeben. Eine Prüfung gilt als fristgerecht, wenn sie spätestens zwei Monate nach dem Fälligkeitstermin durchgeführt wurde. Eine Anlage, die zum Fälligkeitstermin außer Betrieb ist, darf erst nach der Prüfung wieder in Betrieb (' + B16 + ' Absatz 3 in Verbindung mit ' + B14 + ' Absatz 5). Wird früher geprüft, beginnt die neue Frist mit dem Monat der Prüfung; bei Prüffristen über zwei Jahren aber nur, wenn mehr als zwei Monate vor Fälligkeit geprüft wurde (§ 14 Absatz 5 Satz 3 und 4).',
     'Besondere Prüfanforderungen für 30 Anlagenarten stehen in Nummer 7 Tabelle 12, zum Beispiel Kälteanlagen (7.2), Heizung und Wassererwärmung (7.3), Atemschutzflaschen (7.6), Feuerlöscher-Druckbehälter (7.10) und verwendungsfertige Maschinen (7.25). Wir haben die Titel und die Zeilen 7.3, 7.6, 7.7, 7.8, 7.10, 7.14 und 7.25 bis 7.30 gelesen. Beispiele: Atemschutzflaschen äußere, innere und Festigkeitsprüfung je 5 Jahre; Tauchflaschen äußere und innere Prüfung 2,5 Jahre, Festigkeitsprüfung 5 Jahre, jeweils ZÜS. Ausdehnungsgefäße in Heizungs- und Kälteanlagen (Nummer 7.3 Buchstabe b, Wasser- oder Heizmitteltemperaturen höchstens 120 Grad Celsius): vor Inbetriebnahme und wiederkehrend die befähigte Person, Höchstfrist für die Anlage 10 Jahre, äußere Prüfung entfällt, innere und Festigkeitsprüfung je 10 Jahre.'])),

  ('Aufzeichnungen und Prüfbescheinigung (§ 17)',
   p('Der Arbeitgeber sorgt dafür, dass das Prüfergebnis aufgezeichnet wird; bei Prüfung durch eine ZÜS ist von dieser eine Prüfbescheinigung zu fordern (' + B17 + ' Absatz 1). Die Mindestangaben nach dem Wortlaut: „1. Anlagenidentifikation, 2. Prüfdatum, 3. Art der Prüfung, 4. Prüfungsgrundlagen, 5. Prüfumfang, 6. Eignung und Funktionsfähigkeit der technischen Maßnahmen sowie Eignung der organisatorischen Maßnahmen, 7. Ergebnis der Prüfung, 8. die Fristen für die nächsten wiederkehrenden Prüfungen ... sowie 9. Name und Unterschrift des Prüfers“.'),
   p('Aufzubewahren sind die Unterlagen „während der gesamten Verwendungsdauer am Betriebsort“. Sie sind der Behörde auf Verlangen vorzulegen. Die elektronische Aufbewahrung ist zulässig.')),

  ('Mängel, Betriebsverbot, Anzeige',
   ul(['Betriebsverbot: „Der Betreiber darf eine überwachungsbedürftige Anlage nicht betreiben, wenn sie Mängel aufweist, die die Sicherheit und Gesundheit Beschäftigter oder anderer Personen im Gefahrenbereich der Anlage gefährden“ (' + U8 + ').',
     'Mängelbeseitigung: „innerhalb eines angemessenen Zeitraums, spätestens innerhalb eines Jahres“ (' + U7 + ' Absatz 3 Satz 1); § 10 bleibt unberührt.',
     'Gefährlicher Mangel: Die ZÜS benachrichtigt die Behörde und informiert den Betreiber, dass die Anlage nicht betrieben werden darf, zu kennzeichnen ist und erst nach Nachprüfung wieder in Betrieb darf (' + U10 + ' Absatz 1).',
     'Sicherheitserheblicher Mangel: Die ZÜS teilt dem Betreiber mit, dass sie innerhalb der von ihr gesetzten Frist mit einer Nachprüfung zu beauftragen ist (§ 10 Absatz 2). Der Betreiber hat sicherzustellen, dass die Nachprüfungen durchgeführt werden (§ 7 Absatz 1 Satz 2). Beauftragt er nicht, benachrichtigt die ZÜS nach Fristablauf binnen 14 Tagen die Behörde (§ 10 Absatz 3).',
     'Anzeige: Unverzüglich bei der Behörde (bei Arbeitsmitteln nach den Anhängen 2 und 3) bei jedem Unfall mit Toten oder erheblich Verletzten und bei jedem Schadensfall, bei dem Bauteile oder sicherheitstechnische Einrichtungen versagt haben (' + B19 + ' Absatz 1). Die Behörde kann eine sicherheitstechnische Beurteilung durch eine ZÜS verlangen (§ 19 Absatz 2) und eine außerordentliche Prüfung anordnen (§ 19 Absatz 5). Sie kann Fristen im Einzelfall verkürzen oder verlängern (§ 19 Absatz 6).',
     'Betreiber ist, wer „bestimmenden Einfluss auf die Errichtung, die Änderung oder den Betrieb“ ausübt (' + U2 + ' Nummer 3). Dem Arbeitgeber steht gleich, wer, ohne Arbeitgeber zu sein, zu gewerblichen oder wirtschaftlichen Zwecken eine überwachungsbedürftige Anlage verwendet (' + B2 + ' Absatz 3 Nummer 1). Das Verhältnis zum Vermieter ergibt sich aus dem Vertrag (nicht geprüft).'])),

  ('Beispiel, von uns erstellt, kein amtliches Muster: Karosserie Muster GmbH',
   p('Der Betrieb ist erfunden. Alle Produkte und Monate wurden mit einem Skript nachgerechnet. Annahmen: Druckluft gehört zur Fluidgruppe 2; die drei Behälter sind unbeheizte, serienmäßig geschweißte Stahlbehälter für Luft mit höchstens 30 bar, laut Konformitätserklärung einfache Druckbehälter nach Richtlinie 2014/29/EU, also Tabelle 7. Wären es Druckgeräte nach Richtlinie 2014/68/EU (Tabelle 4), käme für diese drei Behälter dieselbe Zuständigkeit heraus (Zeilen 5, 3 und 1).'),
   p('Die „Karosserie Muster GmbH“ betreibt drei Druckluftbehälter. Behälter, V, PS, PS mal V, Zeile der Tabelle 7, Zuständigkeit vor Inbetriebnahme und wiederkehrend:'),
   ul(['Kompressor Halle: 500 Liter, 11 bar, 5.500 bar mal Liter, Zeile 4 (mehr als 1.000 bis 10.000): ZÜS und ZÜS.',
     'Lackierkabine: 90 Liter, 10 bar, 900 bar mal Liter, Zeile 3 (mehr als 200 bis 1.000): ZÜS und befähigte Person.',
     'Werkstatt: 20 Liter, 8 bar, 160 bar mal Liter, Zeile 1 (mehr als 50 bis 200): befähigte Person und befähigte Person.']),
   p('Frist: Erste Inbetriebnahme des Hallenkompressors am 16. März 2026. Die Prüffrist ist „spätestens innerhalb von sechs Monaten nach der Inbetriebnahme“, also bis 16. September 2026, in der Gefährdungsbeurteilung zu ermitteln (Nummer 5.4); die ZÜS stellt unmittelbar danach fest, ob sie zutrifft (§ 15 Absatz 2 Satz 2). Höchstfristen für den Hallenbehälter (Tabelle 1, einfache Druckbehälter): äußere Prüfung entfällt, innere Prüfung 5 Jahre, Festigkeitsprüfung 10 Jahre. Gerechnet ab dem Inbetriebnahmemonat ergibt das Fälligkeit 03/2031 und 03/2036; fristgerecht bleibt die Prüfung bis 05/2031 beziehungsweise 05/2036 (§ 16 Absatz 3 in Verbindung mit § 14 Absatz 5 Satz 6). Für die Lackierkabine und die Werkstatt legt der Betrieb die Fristen selbst fest, höchstens zehn Jahre (Nummer 5.9 Satz 1). Jede Prüfung wird nach § 17 Absatz 1 aufgezeichnet; für die ZÜS-Prüfungen ist eine Prüfbescheinigung zu fordern. Alles bleibt während der gesamten Verwendungsdauer am Betriebsort.'),
   p('Die Fälligkeitsmonate sind unsere Rechnung, keine amtlich vorgegebenen Termine. Der Startpunkt der ersten Frist (hier: Monat der Inbetriebnahme) ist unsere Annahme; die Verordnung regelt nur, dass die Frist danach mit dem Fälligkeitstermin der letzten Prüfung beginnt (§ 14 Absatz 5 Satz 2). Tabelle 1 nennt Höchstfristen; die tatsächliche Frist legt der Arbeitgeber nach § 3 Absatz 6 fest und darf sie nicht überschreiten (§ 3 Absatz 6 Satz 5), die ZÜS prüft, ob sie zutrifft (§ 16 Absatz 2). Wird der Kompressor als fertige Maschine geliefert, beschränkt sich die Prüfung vor Inbetriebnahme unter den Bedingungen der Nummer 7.25 Buchstabe b auf die Unterlagen.')),

  ('Bußgelder und Strafen, nur wie die Gesetze sie nennen',
   p('Alle Beträge sind Höchstbeträge. Keine der Bußgeldnormen unterscheidet im Höchstmaß zwischen Vorsatz und Fahrlässigkeit; daher gilt: „fahrlässiges Handeln [kann] im Höchstmaß nur mit der Hälfte des angedrohten Höchstbetrages der Geldbuße geahndet werden“ (' + O17 + ' Absatz 2). Verstoß, Vorschrift, Höchstbetrag, bei Fahrlässigkeit (nur Druckanlagen):'),
   ul(['Keine Prüfung vor Inbetriebnahme oder nach prüfpflichtiger Änderung (' + B22 + ' Absatz 2 Nummer 6; ' + U32 + ' Absatz 1 Nummer 14 Buchstabe a, Absatz 2): 100.000 Euro, bei Fahrlässigkeit 50.000 Euro.',
     'Keine wiederkehrende Prüfung nach Anhang 2 Abschnitt 4 Nummer 5.1, 5.2 bis 5.5, 5.7 Satz 3, 5.8 oder 5.9 Satz 1, darunter die Frist nicht binnen sechs Monaten ermittelt (§ 22 Absatz 2 Nummer 7; ÜAnlG wie oben): 100.000 Euro, bei Fahrlässigkeit 50.000 Euro.',
     'Erlaubnispflichtige Anlage ohne Erlaubnis; angeordnete außerordentliche Prüfung missachtet (§ 22 Absatz 2 Nummer 8 und 9; ÜAnlG wie oben): 100.000 Euro, bei Fahrlässigkeit 50.000 Euro.',
     'Anlage trotz gefährdender Mängel betrieben (ÜAnlG § 8 Satz 1, § 32 Absatz 1 Nummer 8, Absatz 2): 100.000 Euro, bei Fahrlässigkeit 50.000 Euro.',
     'Unfall oder Schadensfall nicht angezeigt (§ 22 Absatz 3, Abschnitt 4 Nummer 2.1, 2.2, 2.3; ÜAnlG § 32 Absatz 1 Nummer 14 Buchstabe b, Absatz 2): 10.000 Euro, bei Fahrlässigkeit 5.000 Euro.',
     'Ungeprüftes Arbeitsmittel verwendet (§ 4 Absatz 4), Information, Unterweisung vor Aufnahme der Verwendung oder Betriebsanweisung fehlt (§ 12 Absatz 1 Satz 1 und 2, Absatz 2 Satz 1), Unterlagen nicht an die Behörde (§ 19 Absatz 3) (§ 22 Absatz 1 Nummer 8, 25 bis 27, 33; ' + AS25 + ' Absatz 1 Nummer 1, Absatz 2): 5.000 Euro, bei Fahrlässigkeit 2.500 Euro.']),
   ul(['Die jährliche Wiederholungsunterweisung steht in § 12 Absatz 1 Satz 3 BetrSichV („mindestens jedoch einmal jährlich“); § 22 Absatz 1 Nummer 26 nennt nur Satz 2 (Unterweisung vor Aufnahme der Verwendung).',
     'Wer einer vollziehbaren Anordnung der Behörde nach § 22 Absatz 3 ArbSchG zuwiderhandelt: bis 30.000 Euro (§ 25 Absatz 1 Nummer 2 Buchstabe a, Absatz 2 ArbSchG).',
     'Die Geldbuße soll den wirtschaftlichen Vorteil übersteigen; reicht das Höchstmaß nicht, kann es überschritten werden (OWiG § 17 Absatz 4).',
     'Strafe: Freiheitsstrafe bis zu einem Jahr oder Geldstrafe, wer eine Handlung nach § 22 Absatz 2 BetrSichV vorsätzlich beharrlich wiederholt oder dadurch vorsätzlich „Leben oder Gesundheit eines anderen oder fremde Sachen von bedeutendem Wert“ gefährdet (' + B23 + ' Absatz 2, ' + U33 + '; ebenso für § 32 Absatz 1 Nummer 8 ÜAnlG). Für Handlungen nach § 22 Absatz 1 BetrSichV mit vorsätzlicher Gefährdung von Leben oder Gesundheit eines Beschäftigten: ' + AS26 + ' Nummer 2 (BetrSichV § 23 Absatz 1).',
     'Mängel nicht binnen eines Jahres beseitigt (ÜAnlG § 7 Absatz 3): in § 32 ÜAnlG nicht genannt.',
     'Tatsächlich verhängte Bußgelder, Haftung und Versicherung: nicht bekannt.'])),

  ('Häufige Fehler',
   ol(['Behälter weder inventarisiert noch eingestuft: Das Produkt PS mal V wurde nie ausgerechnet.',
     'Die Prüffrist wurde nicht innerhalb von sechs Monaten ermittelt (Nummer 5.4); auch das ist in § 22 Absatz 2 Nummer 7 genannt.',
     'Die Prüfbescheinigung liegt nicht am Betriebsort (§ 17 Absatz 1).',
     'Die Prüfung nach einer Änderung wurde vergessen, zum Beispiel neuer Verdichter oder Austausch des Sicherheitsventils (§ 15; § 2 Absatz 9).',
     'Ein Behälter mit festgestelltem Mangel wurde weiter betrieben (ÜAnlG § 8).',
     'Nach einem sicherheitserheblichen Mangel gab es keinen Nachprüfungsauftrag (ÜAnlG § 7 Absatz 1 Satz 2 mit § 10 Absatz 2).',
     'Die Prüfung machte eine Person ohne die geforderte Befähigung (Nummer 3) oder eine befähigte Person, wo die Tabelle die ZÜS verlangt (Nummer 6).',
     'Die Fälligkeit wurde als Datum statt als Monat und Jahr geführt (§ 14 Absatz 5).'])),

  ('Was Sie noch prüfen sollten',
   ol(['Die Tabellen 3 bis 7 und 12 selbst, mit allen Spalten; die Zuordnung Ihres Behälters hängt von Bauart (einfacher Druckbehälter oder Druckgerät), Fluidgruppe, Volumen, Druck und Temperatur ab.',
     'Typenschild und Konformitätserklärung: höchstzulässiger Druck PS, Volumen V, Baujahr, Fluid und die Richtlinie (2014/29/EU oder 2014/68/EU), nach der der Behälter in Verkehr gebracht wurde.',
     'Ob Sie nach Nummer 2.4 den Betriebsdruck PB statt PS ansetzen; dann in der Gefährdungsbeurteilung und Prüfbescheinigung dokumentieren.',
     'Die Sonderregeln der Nummer 7 Tabelle 12 für Ihre Anlagenart (Kälte, Heizung, Atemluft, Feuerlöscher, ortsveränderliche Anlagen, verwendungsfertige Maschinen Nummer 7.25).',
     'TRBS 1201, 2141 und weitere (baua.de HTTP 403, von uns nicht gelesen) für Prüfumfang und Betriebsanweisung.',
     'Ob Ihre Versicherung oder Landesbehörde zusätzliche Anforderungen stellt.',
     'Ob die Anlage zusätzlich unter die Erlaubnispflicht nach § 18 fällt (Füllanlagen, Dampfkessel Kategorie IV).',
     'Ob ein Anlagenkataster Ihres Landes die Anlage erfasst (' + U11 + ': Die Länder führen ein Anlagenkataster, die Daten übermitteln die ZÜS).'])),

  ('Verwandte Seiten', ul([GAM, GGB, GUW,
     gl('aufzugsanlagen-pruefung-betrsichv', 'Aufzugsanlagen prüfen nach Betriebssicherheitsverordnung'),
     gl('regalpruefung-lagereinrichtungen', 'Regalprüfung: Regale und Lagereinrichtungen prüfen'),
     gl('explosionsschutzdokument-gefstoffv', 'Explosionsschutzdokument: Inhalt, Zonen, Prüfung auf Explosionssicherheit, Fristen')])),
 ],
 faq=[
  ('Muss mein Kompressor-Kessel geprüft werden?', 'Wenn er eine Druckanlage im Sinne von Anhang 2 Abschnitt 4 ist: ja. Einfache Druckbehälter mit höchstens 50 bar mal Liter sind ausdrücklich ausgenommen (Nummer 2.1 Satz 2 Buchstabe c). Tabelle 7 (einfache Druckbehälter) beginnt bei mehr als 50 bar mal Liter; in Tabelle 4 (Druckbehälter für Gase der Fluidgruppe 2) beginnt Zeile 1 bei mehr als 50 bar mal Liter, Zeile 4 (V höchstens 1 Liter, PS über 1.000 bar) nennt keine Untergrenze. Ein Kompressor-Kessel kann ein einfacher Druckbehälter sein.'),
  ('Wie berechne ich das Produkt PS mal V?', 'Höchstzulässiger Druck in bar mal Volumen in Litern; Beispiel: 11 bar mal 500 Liter gleich 5.500 bar mal Liter. Grundlage ist die Spaltenüberschrift „PS ⋅ V [Bar ⋅ Liter]“ der Tabellen; die Rechnung ist unsere.'),
  ('Wer darf einen Druckluftbehälter prüfen?', 'Je nach Tabelle eine zugelassene Überwachungsstelle (ZÜS) oder eine zur Prüfung befähigte Person. Einfache Druckbehälter (Tabelle 7): mehr als 50 bis 200 bar mal Liter beide Prüfungen die befähigte Person; mehr als 200 bis 10.000 bei PS mehr als 0,5 bis 1 bar ebenso; mehr als 200 bis 1.000 bei PS mehr als 1 bis 30 bar vor Inbetriebnahme die ZÜS und wiederkehrend die befähigte Person; mehr als 1.000 bis 10.000 bei PS mehr als 1 bis 30 bar beide Male die ZÜS. Andere Druckbehälter für Luft (Tabelle 4): Zeile 1 und 2 beide Male die befähigte Person; Zeile 3 (PS mal V mehr als 200 bis 1.000) vor Inbetriebnahme die ZÜS, wiederkehrend die befähigte Person; Zeile 4 und 5 (V höchstens 1 Liter und PS über 1.000 bar, oder PS mal V über 1.000) beide Male die ZÜS. Die genauen Bedingungen je Zeile stehen oben und in der Tabelle selbst.'),
  ('Wann muss geprüft werden?', 'Vor der ersten Inbetriebnahme, vor Wiederinbetriebnahme nach prüfpflichtigen Änderungen, wiederkehrend, nach außergewöhnlichen Ereignissen und auf behördliche Anordnung (BetrSichV §§ 15, 16, 19 Absatz 5; ÜAnlG § 7 Absatz 1 Satz 1 Nummer 1 bis 4).'),
  ('Wie oft muss ich prüfen lassen?', 'Die Frist legt der Arbeitgeber in der Gefährdungsbeurteilung fest, höchstens zehn Jahre; bei Prüfung durch eine ZÜS gelten Höchstfristen je Prüfart (Tabelle 1; Nummer 5.3, 5.8, 5.9).'),
  ('Wann muss ich die Frist festlegen?', 'Spätestens innerhalb von sechs Monaten nach der Inbetriebnahme (Nummer 5.4). Fehlt das, kann das ein Bußgeld bis 100.000 Euro sein (§ 22 Absatz 2 Nummer 7).'),
  ('Was gilt, wenn die Prüfung überfällig ist?', 'Eine Prüfung gilt als fristgerecht, wenn sie spätestens zwei Monate nach dem Fälligkeitstermin durchgeführt wird. Ist die Anlage zum Fälligkeitstermin außer Betrieb, darf sie erst nach der Prüfung wieder in Betrieb (§ 14 Absatz 5 in Verbindung mit § 16 Absatz 3).'),
  ('Was muss in der Prüfbescheinigung stehen?', 'Neun Mindestangaben von der Anlagenidentifikation bis zu Name und Unterschrift des Prüfers (§ 17 Absatz 1).'),
  ('Wie lange muss ich Prüfunterlagen aufbewahren?', 'Während der gesamten Verwendungsdauer am Betriebsort (§ 17 Absatz 1).'),
  ('Darf ich Aufzeichnungen digital führen?', 'Ja, die elektronische Aufbewahrung ist zulässig (§ 17 Absatz 1 letzter Satz).'),
  ('Was ist eine zur Prüfung befähigte Person?', 'Jemand mit entsprechender Berufsausbildung, Berufserfahrung und zeitnaher beruflicher Tätigkeit; für Druckanlagen zusätzlich mindestens ein Jahr einschlägige Erfahrung und aktuelle Schulung (§ 2 Absatz 6; Anhang 2 Abschnitt 4 Nummer 3).'),
  ('Darf ich als Arbeitgeber meinen Mitarbeiter prüfen lassen?', 'Die Verordnung verlangt Befähigung, nicht Unabhängigkeit vom Betrieb. Die befähigte Person unterliegt aber keinen fachlichen Weisungen und darf nicht benachteiligt werden (§ 14 Absatz 6).'),
  ('Was passiert bei einem festgestellten Mangel?', 'Gefährliche Mängel: Anlage nicht betreiben, kennzeichnen, erst nach Nachprüfung durch die ZÜS wieder in Betrieb. Sicherheitserhebliche Mängel: Nachprüfung innerhalb der von der ZÜS gesetzten Frist beauftragen. Festgestellte Mängel sind innerhalb eines angemessenen Zeitraums, spätestens innerhalb eines Jahres, zu beseitigen (ÜAnlG § 7 Absatz 1 Satz 2, Absatz 3, §§ 8, 10).'),
  ('Muss ich Unfälle melden?', 'Ja, unverzüglich der Behörde bei einem Unfall mit Toten oder erheblich Verletzten und bei einem Schadensfall mit Versagen von Bauteilen oder sicherheitstechnischen Einrichtungen (§ 19 Absatz 1 BetrSichV).'),
  ('Brauche ich eine Erlaubnis für meinen Kompressor?', 'Nicht nach der Liste des § 18 Absatz 1 (Dampfkessel Kategorie IV, Füllanlagen mit mehr als 10 kg je Stunde und Ähnliches); ein normaler Druckluftbehälter ist dort nicht genannt. Ob eine örtliche Genehmigung nötig ist, wurde nicht geprüft.'),
  ('Wird ein Kompressor als fertige Maschine anders geprüft?', 'Vor der erstmaligen Inbetriebnahme beschränkt sich die Prüfung auf die technischen Unterlagen, wenn daraus die richtige Auswahl und sichere Montage hervorgeht und die Sicherheit nicht von den Aufstellungsbedingungen abhängt (Tabelle 12 Nummer 7.25 Buchstabe b). Wiederkehrende Prüfungen bleiben.'),
  ('Was gilt bei Atemschutz- oder Tauchflaschen?', 'Nummer 7.6, Prüfung durch die ZÜS: Flaschen für Atemschutzgeräte äußere, innere und Festigkeitsprüfung je 5 Jahre; Flaschen für Tauchgeräte äußere und innere Prüfung 2,5 Jahre, Festigkeitsprüfung 5 Jahre. Nach der Prüfung sind das aktuelle und das nächste Prüfdatum auf dem Flaschenkörper anzugeben; eine Sammelprüfbescheinigung beim Arbeitgeber reicht (Tabelle 12 Nummer 7.6).'),
  ('Gilt das auch für das Ausdehnungsgefäß der Heizung?', 'Wenn es eine Druckanlage nach Nummer 2.1 ist, gilt die Sonderregel Nummer 7.3 (Wasser- oder Heizmitteltemperaturen höchstens 120 Grad Celsius): Ausdehnungsgefäße in Heizungs- und Kälteanlagen prüft die befähigte Person vor Inbetriebnahme und wiederkehrend; Höchstfrist für die Anlage 10 Jahre, äußere Prüfung entfällt, innere und Festigkeitsprüfung je 10 Jahre (Tabelle 12 Nummer 7.3 Buchstabe b).'),
  ('Was kostet ein Verstoß?', 'Für fehlende Prüfung vor Inbetriebnahme oder wiederkehrende Prüfung und für den Betrieb trotz gefährdender Mängel: Bußgeld bis zu 100.000 Euro, bei Fahrlässigkeit bis 50.000 Euro (§ 22 Absatz 2 Nummer 6, 7 BetrSichV; § 32 Absatz 1 Nummer 8, 14 Buchstabe a, Absatz 2 ÜAnlG; § 17 Absatz 2 OWiG). Für die fehlende Anzeige nach § 19 Absatz 1: bis 10.000 Euro, fahrlässig bis 5.000 Euro (§ 22 Absatz 3 BetrSichV).'),
  ('Wer ist der Betreiber?', 'Wer „bestimmenden Einfluss auf die Errichtung, die Änderung oder den Betrieb“ ausübt (ÜAnlG § 2 Nummer 3). Dem Arbeitgeber steht gleich, wer zu gewerblichen oder wirtschaftlichen Zwecken eine überwachungsbedürftige Anlage verwendet (§ 2 Absatz 3 Nummer 1 BetrSichV).'),
  ('Was ist eine prüfpflichtige Änderung?', 'Prüfpflichtige Änderung ist „jede Maßnahme, durch welche die Sicherheit eines Arbeitsmittels beeinflusst wird. Auch Instandsetzungsarbeiten können solche Maßnahmen sein“ (§ 2 Absatz 9).'),
  ('Gilt die Verordnung auch für Mieter?', 'Dem Arbeitgeber steht gleich, wer, ohne Arbeitgeber zu sein, zu gewerblichen oder wirtschaftlichen Zwecken eine überwachungsbedürftige Anlage verwendet (§ 2 Absatz 3 Nummer 1). Das Verhältnis zum Vermieter ergibt sich aus dem Vertrag (nicht geprüft).'),
  ('Was kostet Quickler?', PRICE),
 ])

# Das Problem / So löst Quickler das (17 Dec 2026)
solve(GUIDE,
 ptitle='Typenschild, Tabelle, Frist und Bescheinigung müssen je Behälter zusammenpassen',
 ptext='Ob ein Druckluftbehälter prüfpflichtig ist und wer prüft, hängt von Bauart, Druck, Volumen und Fluid ab. Der Arbeitgeber muss die Prüffrist „spätestens innerhalb von sechs Monaten nach der Inbetriebnahme“ ermitteln, sie darf zehn Jahre nicht überschreiten, und Prüfaufzeichnung oder Prüfbescheinigung bleiben „während der gesamten Verwendungsdauer am Betriebsort“ (BetrSichV § 17 Absatz 1). Bei mehreren Kompressoren verteilen sich Typenschilder, Fristen und Bescheinigungen leicht.',
 stitle='Typenschild, Frist und Prüfbescheinigung je Druckbehälter festhalten',
 s1='Bauen Sie den Check aus den Typenschildern und der letzten Prüfbescheinigung. Die Fragen je Behälter: höchstzulässiger Druck PS und Volumen V wie auf dem Typenschild, Baujahr, Fluid, wer prüft (ZÜS oder befähigte Person), Monat und Jahr der nächsten Prüfung, Prüfbescheinigung vorhanden.',
 s2='Senden Sie den Check jetzt an die Person, die den Kompressorraum betreut, oder lassen Sie ihn sich an den Tagen wiederholen, die Sie wählen.',
 s3='Die Person fotografiert das Typenschild und die Prüfbescheinigung und sagt per Sprachnachricht, ob der Behälter Mängel zeigt.',
 s4='Das Typenschild steht mit seinem Foto bei den Angaben des Behälters. Die Frist aus der Gefährdungsbeurteilung und die Monat-und-Jahr-Angabe stehen als eigene Antworten daneben. Ein Mangel kann nach Ihrer Regel auf die Liste zu erledigen kommen.',
 s5='Teilen Sie den Link, den jeder ohne Login öffnen kann, oder laden Sie das Protokoll als PDF herunter, damit die Bescheinigung am Betriebsort nachzulesen ist.',
 closing='Es entscheidet nicht, ob ein Behälter prüfpflichtig ist, ordnet keine Tabelle zu, prüft nichts selbst und spricht nicht für die zugelassene Überwachungsstelle.',
)
