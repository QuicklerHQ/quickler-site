# German law guide: Arbeitszeit aufzeichnen (ArbZG, MiLoG, Rechtsprechung zur Zeiterfassung) (5 Dec 2026). Reviewed note:
# areas/website/country-notes/de-arbeitszeit-aufzeichnung-arbzg-16.md, review log de-l5-review-arbeitszeit.md.
# Sources as on gesetze-im-internet.de on 5 Dec 2026: ArbZG (Zuletzt geändert durch Art. 52 G v. 23.10.2024 I Nr. 323),
# MiLoG (Zuletzt geändert durch Art. 8 Abs. 3 G v. 12.5.2026 I Nr. 137), MiLoDokV (Zuletzt geändert durch Art. 2 V v. 15.12.2023 I Nr. 372),
# MiLoAufzV (Ausfertigung 26.11.2014), ArbSchG (Zuletzt geändert durch Art. 7 G v. 22.12.2025 I Nr. 369), SGB IV § 8, SchwarzArbG § 2a, OWiG § 17;
# BAG Beschluss vom 13.9.2022, 1 ABR 22/21 (Volltext und Pressemitteilung 35/22); EuGH C-55/18 (EUR-Lex).
from country_guides_de_common import base, PRICE, gl, gii, ol, ul, p, a, solve, solve

AZ = 'arbzg/'
Z2 = gii(AZ + '__2.html', 'ArbZG § 2')
Z3 = gii(AZ + '__3.html', 'ArbZG § 3')
Z4 = gii(AZ + '__4.html', 'ArbZG § 4')
Z5 = gii(AZ + '__5.html', 'ArbZG § 5')
Z6 = gii(AZ + '__6.html', 'ArbZG § 6')
Z7 = gii(AZ + '__7.html', 'ArbZG § 7')
Z9 = gii(AZ + '__9.html', 'ArbZG § 9')
Z14 = gii(AZ + '__14.html', 'ArbZG § 14')
Z15 = gii(AZ + '__15.html', 'ArbZG § 15')
Z16 = gii(AZ + '__16.html', 'ArbZG § 16')
Z17 = gii(AZ + '__17.html', 'ArbZG § 17')
Z18 = gii(AZ + '__18.html', 'ArbZG § 18')
Z21A = gii(AZ + '__21a.html', 'ArbZG § 21a')
Z22 = gii(AZ + '__22.html', 'ArbZG § 22')
Z23 = gii(AZ + '__23.html', 'ArbZG § 23')
M14 = gii('milog/__14.html', 'MiLoG § 14')
M17 = gii('milog/__17.html', 'MiLoG § 17')
M21 = gii('milog/__21.html', 'MiLoG § 21')
DOKV = gii('milodokv_2015/BJNR621200015.html', 'MiLoDokV § 1')
AUFZV = gii('miloaufzv/BJNR182400014.html', 'MiLoAufzV § 1')
SGB8 = gii('sgb_4/__8.html', 'SGB IV § 8')
SWA2A = gii('schwarzarbg_2004/__2a.html', 'SchwarzArbG § 2a')
AS3 = gii('arbschg/__3.html', 'ArbSchG § 3')
AS22 = gii('arbschg/__22.html', 'ArbSchG § 22')
AS25 = gii('arbschg/__25.html', 'ArbSchG § 25')
AS26 = gii('arbschg/__26.html', 'ArbSchG § 26')
O17 = gii('owig_1968/__17.html', 'OWiG § 17')
BAG = a('https://www.bundesarbeitsgericht.de/entscheidung/1-abr-22-21/', 'Beschluss des Bundesarbeitsgerichts vom 13. September 2022, 1 ABR 22/21')
BAGP = a('https://www.bundesarbeitsgericht.de/presse/einfuehrung-elektronischer-zeiterfassung-initiativrecht-des-betriebsrats/', 'Pressemitteilung 35/22')
EUGH = a('https://eur-lex.europa.eu/legal-content/DE/TXT/HTML/?uri=CELEX:62018CJ0055', 'Urteil des Europäischen Gerichtshofs vom 14. Mai 2019, C-55/18')
GGB = gl('gefaehrdungsbeurteilung', 'unserem Leitfaden zur Gefährdungsbeurteilung')
GUW = gl('unterweisung-arbeitsschutz', 'unserem Leitfaden zur Unterweisung')
GVO = gl('arbeitsmedizinische-vorsorge-arbmedvv', 'Arbeitsmedizinische Vorsorge nach ArbMedVV')

GUIDE = base('arbeitszeit-aufzeichnen-arbzg-milog',
 title='Arbeitszeit aufzeichnen: ArbZG, MiLoG, Zeiterfassung | Quickler',
 desc='Arbeitszeit aufzeichnen: was § 16 Abs. 2 ArbZG, § 17 MiLoG und der Beschluss des Bundesarbeitsgerichts vom 13. September 2022 verlangen, Aufbewahrung zwei Jahre, Bußgelder, Beispiel mit Rechnung. Was nicht bestätigt ist, steht dabei.',
 h1='Arbeitszeit aufzeichnen: Was gilt im Betrieb wirklich?',
 lede='Wer Beschäftigte hat, hört oft: „Die Arbeitszeit muss erfasst werden.“ Das stimmt, aber der Weg dorthin hat drei Ebenen. Das Arbeitszeitgesetz verlangt in § 16 Absatz 2 nur die Aufzeichnung der Arbeitszeit über acht Stunden werktäglich und ein Verzeichnis der Einwilligungen nach § 7 Absatz 7. Das Bundesarbeitsgericht hat am 13. September 2022 entschieden, dass Arbeitgeber nach § 3 Absatz 2 Nummer 1 Arbeitsschutzgesetz Beginn und Ende der täglichen Arbeitszeit erfassen müssen. Und für geringfügig Beschäftigte und die Branchen des § 2a Schwarzarbeitsbekämpfungsgesetz schreibt § 17 Mindestlohngesetz die vollständige Aufzeichnung ausdrücklich vor. Hier lesen Sie, was die Texte und der Beschluss sagen, wie lange Sie aufbewahren, was ein Verstoß kosten kann und wie ein einfaches Blatt aussieht, mit einem Beispiel und seiner Rechnung. Ob das Arbeitszeitgesetz gerade geändert wird, konnten wir nicht bestätigen und sagen es an der Stelle auch so. Dies ist eine Erklärung, keine Rechtsberatung.',
 take=['Legen Sie fest, wer von welcher Ebene erfasst wird: alle Beschäftigten nach dem Beschluss des Bundesarbeitsgerichts, geringfügig Beschäftigte und die Branchen nach § 2a SchwarzArbG zusätzlich nach § 17 MiLoG.',
  'Erfassen Sie Beginn und Ende der täglichen Arbeitszeit und die Pause, nicht nur die Überstunden. Ein Blatt, eine Tabelle oder eine App genügen, das Gesetz schreibt keine Form vor.',
  'Sorgen Sie dafür, dass das System tatsächlich benutzt wird. Es nur anzubieten reicht nach dem Beschluss nicht.',
  'Tragen Sie bei Minijobs, kurzfristiger Beschäftigung und in den Branchen des § 2a SchwarzArbG die Zeiten spätestens bis zum Ablauf des siebten Folgetages ein.',
  'Bewahren Sie die Aufzeichnungen mindestens zwei Jahre auf und halten Sie die Unterlagen für Behörde oder Zoll bereit.',
  'Prüfen Sie vor der Veröffentlichung Ihrer Regeln den aktuellen Text von § 16 ArbZG noch einmal: Ob eine Änderung des Gesetzes ansteht, ist nicht bestätigt.'],
 panels=[
  ('Das Wichtigste in Kürze', ul([
    '<strong>Zwei Ebenen, nicht verwechseln.</strong> (a) Das Arbeitszeitgesetz verlangt in ' + Z16 + ' Absatz 2 nur die Aufzeichnung der Arbeitszeit, die über die werktägliche Arbeitszeit von acht Stunden hinausgeht, plus ein Verzeichnis der Beschäftigten, die nach § 7 Absatz 7 in eine Verlängerung eingewilligt haben; Aufbewahrung mindestens zwei Jahre. (b) Das Bundesarbeitsgericht hat am 13. September 2022 entschieden, dass Arbeitgeber nach ' + AS3 + ' Absatz 2 Nummer 1 verpflichtet sind, Beginn und Ende der täglichen Arbeitszeit der Arbeitnehmer zu erfassen.',
    '<strong>Mindestlohngesetz.</strong> Für geringfügig Beschäftigte (Minijob bis zur Geringfügigkeitsgrenze und kurzfristige Beschäftigung, ' + SGB8 + ' Absatz 1) und für die Branchen des ' + SWA2A + ' steht die vollständige Aufzeichnung ausdrücklich im Gesetz: ' + M17 + ' Absatz 1 (Beginn, Ende und Dauer der täglichen Arbeitszeit, spätestens bis zum Ablauf des siebten Folgetages, mindestens zwei Jahre aufbewahren). Branchen sind unter anderem Baugewerbe, Gaststätten- und Beherbergungsgewerbe und Gebäudereinigung.',
    '<strong>Ausnahmen von der Aufzeichnung nach dem Mindestlohngesetz.</strong> Nach der Mindestlohndokumentationspflichtenverordnung (' + DOKV + ') sind unter anderem Beschäftigte mit mehr als 4.461 Euro brutto verstetigtem Monatsentgelt und im Betrieb arbeitende nahe Angehörige von den Pflichten nach § 17 Absatz 1 und 2 MiLoG ausgenommen; die Nachweise dafür sind bereitzuhalten.',
    '<strong>Grenzen des Arbeitszeitgesetzes zum Mitrechnen.</strong> Werktäglich höchstens acht Stunden, bis zehn Stunden, wenn innerhalb von sechs Kalendermonaten oder 24 Wochen im Durchschnitt acht Stunden werktäglich nicht überschritten werden; Pausen von 30 Minuten (mehr als sechs bis neun Stunden) und 45 Minuten (mehr als neun Stunden); eine ununterbrochene Ruhezeit von mindestens elf Stunden.',
    '<strong>Bußgelder.</strong> Nach ArbZG nicht oder nicht richtig aufgezeichnet oder nicht für die vorgeschriebene Dauer aufbewahrt: bis 30.000 Euro (' + Z22 + ' Absatz 1 Nummer 9, Absatz 2). Nach MiLoG Aufzeichnung nicht, nicht richtig, nicht vollständig oder nicht rechtzeitig erstellt oder nicht zwei Jahre aufbewahrt: bis 50.000 Euro (' + M21 + ' Absatz 1 Nummer 8, Absatz 3). Bei Fahrlässigkeit höchstens die Hälfte (' + O17 + ' Absatz 2).',
    '<strong>Die Form ist im Gesetz nicht vorgeschrieben.</strong> Das Bundesarbeitsgericht sagt: Die Erfassung muss nicht ausnahmslos elektronisch sein, je nach Tätigkeit und Unternehmen können Aufzeichnungen in Papierform genügen, und die Aufzeichnung selbst darf an die Beschäftigten delegiert werden (Randnummer 65).',
    '<strong>Nicht bestätigt:</strong> ob ein Gesetzgebungsverfahren zur Änderung des Arbeitszeitgesetzes läuft. Der gelesene Gesetzestext trägt den Stand vom 23. Oktober 2024. Mehr dazu im Abschnitt „Was wir nicht bestätigen konnten“.']),
   p('Stand der Texte: 5. Dezember 2026. Dies ist eine Erklärung der amtlichen Texte, keine Rechtsberatung. Was nicht gelesen oder nicht bestätigt werden konnte, wird im Text nicht als Tatsache behauptet.')),

  ('Quellen: was gelesen wurde, was nicht', p('Am 5. Dezember 2026 live von gesetze-im-internet.de gelesen:'),
   ul(['Arbeitszeitgesetz (ArbZG), Stand: „Zuletzt geändert durch Art. 52 G v. 23.10.2024 I Nr. 323“, §§ 2 bis 7, 9, 14, 16, 17, 18, 21a, 22, 23: ' + gii('arbzg/', 'ArbZG im Volltext'),
     'Mindestlohngesetz (MiLoG), Stand: „Zuletzt geändert durch Art. 8 Abs. 3 G v. 12.5.2026 I Nr. 137“, §§ 14, 15, 17, 21: ' + gii('milog/', 'MiLoG im Volltext'),
     'Mindestlohndokumentationspflichtenverordnung (MiLoDokV), Stand: „Zuletzt geändert durch Art. 2 V v. 15.12.2023 I Nr. 372“, § 1: ' + gii('milodokv_2015/', 'MiLoDokV im Volltext'),
     'Mindestlohnaufzeichnungsverordnung (MiLoAufzV), Ausfertigung 26.11.2014, § 1: ' + gii('miloaufzv/', 'MiLoAufzV im Volltext'),
     'Sozialgesetzbuch Viertes Buch (SGB IV), § 8 Absatz 1 (geringfügige Beschäftigung): ' + SGB8,
     'Schwarzarbeitsbekämpfungsgesetz (SchwarzArbG), § 2a Absatz 1 (Branchenliste): ' + SWA2A,
     'Arbeitsschutzgesetz (ArbSchG), Stand: „Zuletzt geändert durch Art. 7 G v. 22.12.2025 I Nr. 369“, § 3, § 22 Absatz 3, §§ 25, 26: ' + gii('arbschg/', 'ArbSchG im Volltext'),
     'Gesetz über Ordnungswidrigkeiten (OWiG), § 17: ' + O17]),
   p('Vom Bundesarbeitsgericht gelesen: der Volltext mit Randnummern des ' + BAG + ' und die ' + BAGP + '. Von EUR-Lex gelesen: das ' + EUGH + ', Randnummer 60.'),
   p('Nicht gelesen oder nicht erreicht: Ob ein Gesetzgebungsverfahren zur Änderung des ArbZG läuft, konnten wir nicht bestätigen. Das Informationssystem des Bundestags liefert ohne Skript keine Treffer, die Schnittstelle verlangt einen Schlüssel, die Suche auf recht.bund.de antwortete mit HTTP 403. Wir haben die Sperren nicht umgangen. Die Seite der Bundesanstalt für Arbeitsschutz und Arbeitsmedizin (baua.de) wurde für dieses Thema nicht gebraucht und nicht gelesen. Keine DGUV Vorschrift und keine DGUV Regel zur Arbeitszeiterfassung wurde gebraucht oder zitiert. Von § 21a ArbZG wurde nur Absatz 7 ausgewertet, von § 10 ArbZG nichts. Tarifverträge, Datenschutz und das Gesetz zur Sicherung von Arbeitnehmerrechten in der Fleischwirtschaft (GSA Fleisch) wurden nicht gelesen.')),

  ('Die drei Rechtsgrundlagen im Überblick', p('Drei Quellen verlangen etwas, jede für einen anderen Kreis und mit einem anderen Umfang:'),
   ul(['<strong>' + Z16 + ' Absatz 2 ArbZG:</strong> verlangt die Aufzeichnung der Arbeitszeit über acht Stunden werktäglich und das Verzeichnis der Einwilligungen nach § 7 Absatz 7. Gilt für Arbeitnehmer im Sinne des Gesetzes. Aufbewahrung mindestens zwei Jahre.',
     '<strong>' + AS3 + ' Absatz 2 Nummer 1 ArbSchG, wie das Bundesarbeitsgericht ihn auslegt:</strong> verlangt, Beginn und Ende der täglichen Arbeitszeit zu erfassen, für alle Arbeitnehmer, für die der Gesetzgeber keine abweichende Regelung nach Artikel 17 Absatz 1 der Richtlinie 2003/88/EG getroffen hat. Das ist eine richterliche Auslegung, der Gesetzeswortlaut nennt keine Zeiterfassung.',
     '<strong>' + M17 + ' Absatz 1 MiLoG:</strong> verlangt Beginn, Ende und Dauer der täglichen Arbeitszeit, spätestens bis zum Ablauf des siebten Folgetages, für geringfügig Beschäftigte und für die Branchen des § 2a SchwarzArbG. Mindestens zwei Jahre aufbewahren.']),
   p('Welche Ebene für welche Person gilt, hängt von Person und Branche ab. Wer die weiteste Ebene beachtet, also Beginn und Ende jedes Arbeitstages erfasst, erfüllt für die meisten Beschäftigten alle drei Ebenen in einem Zug. Die Frist des MiLoG (siebter Folgetag) ist dabei die engste und gilt nur für den dort genannten Kreis.')),

  ('§ 16 Absatz 2 ArbZG: Zeit über acht Stunden und das Einwilligungsverzeichnis',
   p('Der Wortlaut: „Der Arbeitgeber ist verpflichtet, die über die werktägliche Arbeitszeit des § 3 Satz 1 hinausgehende Arbeitszeit der Arbeitnehmer aufzuzeichnen und ein Verzeichnis der Arbeitnehmer zu führen, die in eine Verlängerung der Arbeitszeit gemäß § 7 Abs. 7 eingewilligt haben. Die Nachweise sind mindestens zwei Jahre aufzubewahren.“'),
   p('Das bedeutet nach dem Gesetzeswortlaut: Aufzuzeichnen ist nur der Teil, der über acht Stunden werktäglich liegt (§ 3 Satz 1). Das Bundesarbeitsgericht liest die Vorschrift genauso: „Auch § 16 Abs. 2 Satz 1 ArbZG lässt sich keine gesetzliche Verpflichtung der Arbeitgeberinnen entnehmen, die gesamten Arbeitszeiten ihrer Beschäftigten im Betrieb zu erfassen.“ (Randnummer 25) Die umfassende Pflicht kommt also nicht aus dieser Vorschrift, sondern aus dem Beschluss, den der nächste Abschnitt zeigt.'),
   p('<strong>Das Verzeichnis der Einwilligungen.</strong> Es betrifft ' + Z7 + ' Absatz 7: Eine Verlängerung der Arbeitszeit auf Grund einer Regelung nach § 7 Absatz 2a, auch in Verbindung mit § 7 Absatz 3 bis 5, ist nur zulässig, „wenn der Arbeitnehmer schriftlich eingewilligt hat“. Absatz 2a meint einen Tarifvertrag oder eine Betriebs- oder Dienstvereinbarung auf Grund eines Tarifvertrags, die die werktägliche Arbeitszeit „auch ohne Ausgleich über acht Stunden“ verlängert, wenn regelmäßig und in erheblichem Umfang Arbeitsbereitschaft oder Bereitschaftsdienst anfällt. Die Einwilligung kann der Beschäftigte „mit einer Frist von sechs Monaten schriftlich“ widerrufen. Für die meisten Handwerks- und Büro-Kleinbetriebe ohne eine solche Regelung ist dieses Verzeichnis leer.'),
   p('<strong>Aushang oder Bereitstellung.</strong> Nach § 16 Absatz 1 ist eine Kopie des Gesetzes und der für den Betrieb geltenden Verordnungen, Tarifverträge und Betriebs- oder Dienstvereinbarungen den Beschäftigten „über die im Betrieb oder in der Dienststelle übliche Informations- und Kommunikationstechnik zur Verfügung zu stellen oder an geeigneter Stelle im Betrieb oder in der Dienststelle zur Einsichtnahme auszulegen oder auszuhängen“. Wer das unterlässt, handelt nach § 22 Absatz 1 Nummer 8 ordnungswidrig (siehe Bußgelder).'),
   p('<strong>Wer prüft.</strong> Das Gesetz „wird von den nach Landesrecht zuständigen Behörden (Aufsichtsbehörden) überwacht“ (' + Z17 + ' Absatz 1). Die Aufsichtsbehörde kann Nachweise verlangen: „Sie kann ferner vom Arbeitgeber verlangen, die Arbeitszeitnachweise und Tarifverträge oder Betriebs- oder Dienstvereinbarungen ... sowie andere Arbeitszeitnachweise oder Geschäftsunterlagen, die mittelbar oder unmittelbar Auskunft über die Einhaltung des Arbeitszeitgesetzes geben, vorzulegen oder zur Einsicht einzusenden“ (Absatz 4 Satz 2).')),

  ('Beschluss des Bundesarbeitsgerichts vom 13. September 2022 (1 ABR 22/21)',
   p('Nach der ' + BAGP + ' lautet die Entscheidung: „Der Arbeitgeber ist nach § 3 Abs. 2 Nr. 1 ArbSchG verpflichtet, ein System einzuführen, mit dem die von den Arbeitnehmern geleistete Arbeitszeit erfasst werden kann.“ Weiter: „Bei unionsrechtskonformer Auslegung von § 3 Abs. 2 Nr. 1 ArbSchG ist der Arbeitgeber gesetzlich verpflichtet, die Arbeitszeiten der Arbeitnehmer zu erfassen.“'),
   p('Der Volltext (Leitsatz 1): „Arbeitgeber sind nach § 3 Abs. 2 Nr. 1 ArbSchG verpflichtet, Beginn und Ende der täglichen Arbeitszeit der Arbeitnehmer zu erfassen, für die der Gesetzgeber nicht auf der Grundlage von Art. 17 Abs. 1 der Richtlinie 2003/88/EG ... eine von den Vorgaben in Art. 3, 5 und 6 Buchst. b dieser Richtlinie abweichende Regelung getroffen hat.“'),
   p('<strong>Was das Gericht zur Erfassung sagt</strong> (Randnummern des Volltextes):'),
   ul(['<strong>Erfassen heißt aufzeichnen.</strong> Das System darf sich nicht darauf beschränken, „Beginn und Ende der täglichen Arbeitszeit (einschließlich der Überstunden) lediglich zu ‚erheben‘. Diese Daten müssen vielmehr auch erfasst und damit aufgezeichnet werden“ (Randnummer 23).',
     '<strong>Bereitstellen genügt nicht.</strong> Die Pflicht beschränkt sich „nicht darauf, dass der Arbeitgeber den Arbeitnehmern ein solches System zur freigestellten Nutzung zur Verfügung stellt“; der Arbeitgeber muss es auch tatsächlich verwenden (Randnummer 23).',
     '<strong>Form.</strong> Die Erfassung muss „nicht ausnahmslos und zwingend elektronisch erfolgen. Vielmehr können beispielsweise ... Aufzeichnungen in Papierform genügen.“ Gemeint ist: je nach Tätigkeit und Unternehmen. Bei der Auswahl sind die Besonderheiten der Tätigkeitsbereiche und die Eigenheiten des Unternehmens, insbesondere seine Größe, zu berücksichtigen (Randnummer 65).',
     '<strong>Delegation.</strong> Es ist „nicht ausgeschlossen, die Aufzeichnung der betreffenden Zeiten als solche an die Arbeitnehmer zu delegieren“. Einrichtung und Vorhalten des Systems bleiben Sache des Arbeitgebers (Randnummer 65).',
     '<strong>Ausnahmen.</strong> Die Pflicht gilt nicht für Arbeitnehmer, für die der Gesetzgeber auf der Grundlage von Artikel 17 Absatz 1 der Richtlinie 2003/88/EG abgewichen ist (Randnummer 56). Ob die §§ 18 bis 21 ArbZG solche Ausnahmen sind, hat das Gericht offengelassen, weil sie im Fall nicht einschlägig waren (Randnummer 57).']),
   p('<strong>Worum es im Verfahren ging.</strong> Es betraf die Mitbestimmung eines Betriebsrats. Entschieden wurde, dass dem Betriebsrat kein über einen Spruch der Einigungsstelle durchsetzbares Initiativrecht zur Einführung eines elektronischen Systems zusteht (Leitsatz 2), weil die gesetzliche Pflicht zur Erfassung schon besteht und das Mitbestimmungsrecht deshalb entfällt (Randnummer 16, § 87 Absatz 1 Eingangshalbsatz Betriebsverfassungsgesetz). Für die Ausgestaltung des Systems steht ihm nach § 87 Absatz 1 Nummer 7 Betriebsverfassungsgesetz in Verbindung mit § 3 Absatz 2 Nummer 1 ArbSchG ein Initiativrecht zu, das er aber nicht auf eine elektronische Erfassung beschränken kann (Randnummer 60). Das Gericht hat die Pflicht aus § 3 Absatz 2 Nummer 1 ArbSchG abgeleitet, nicht aus § 16 Absatz 2 ArbZG.'),
   p('<strong>Der Gesetzestext dazu.</strong> ' + AS3 + ' Absatz 2 Nummer 1 lautet: „Zur Planung und Durchführung der Maßnahmen nach Absatz 1 hat der Arbeitgeber unter Berücksichtigung der Art der Tätigkeiten und der Zahl der Beschäftigten 1. für eine geeignete Organisation zu sorgen und die erforderlichen Mittel bereitzustellen“. Von Zeiterfassung steht dort nichts; die Pflicht ist eine richterliche Auslegung.'),
   p('<strong>Europarechtliche Grundlage.</strong> Der Europäische Gerichtshof hat am 14. Mai 2019 entschieden, die Mitgliedstaaten müssten die Arbeitgeber verpflichten, „ein objektives, verlässliches und zugängliches System einzuführen, mit dem die von einem jeden Arbeitnehmer geleistete tägliche Arbeitszeit gemessen werden kann“ (C-55/18, Randnummer 60).'),
   p('<strong>Was passiert bei einem Verstoß?</strong> Eine Bußgeldvorschrift für den Verstoß gegen § 3 Absatz 2 Nummer 1 ArbSchG selbst enthält ' + AS25 + ' nicht. Er nennt nur Zuwiderhandlungen gegen Rechtsverordnungen nach § 18 Absatz 1 oder § 19, die auf die Bußgeldvorschrift verweisen, und gegen vollziehbare Anordnungen nach ' + AS22 + ' Absatz 3. Nach § 22 Absatz 3 Satz 1 Nummer 1 kann die Behörde im Einzelfall anordnen, welche Maßnahmen der Arbeitgeber zur Erfüllung seiner Pflichten aus dem ArbSchG zu treffen hat. <strong>Nach unserer Lesart</strong> (das ist unsere Auslegung, keine Aussage des Gesetzes) kann das auch eine Zeiterfassung sein. Wer eine solche vollziehbare Anordnung als Arbeitgeber nicht befolgt, handelt ordnungswidrig, bis 30.000 Euro (§ 25 Absatz 1 Nummer 2 Buchstabe a, Absatz 2). Eine beharrliche Wiederholung ist strafbar (' + AS26 + ' Nummer 1).')),

  ('§ 17 MiLoG: geringfügig Beschäftigte und Branchen nach § 2a SchwarzArbG',
   p('Der Wortlaut von ' + M17 + ' Absatz 1 Satz 1: „Ein Arbeitgeber, der Arbeitnehmerinnen und Arbeitnehmer nach § 8 Absatz 1 des Vierten Buches Sozialgesetzbuch oder in den in § 2a des Schwarzarbeitsbekämpfungsgesetzes genannten Wirtschaftsbereichen oder Wirtschaftszweigen beschäftigt, ist verpflichtet, Beginn, Ende und Dauer der täglichen Arbeitszeit dieser Arbeitnehmerinnen und Arbeitnehmer spätestens bis zum Ablauf des siebten auf den Tag der Arbeitsleistung folgenden Kalendertages aufzuzeichnen und diese Aufzeichnungen mindestens zwei Jahre beginnend ab dem für die Aufzeichnung maßgeblichen Zeitpunkt aufzubewahren.“'),
   p('<strong>Wer gemeint ist:</strong>'),
   ul(['<strong>Geringfügige Beschäftigung nach ' + SGB8 + ' Absatz 1.</strong> Das ist (Nummer 1) die Beschäftigung, bei der das Arbeitsentgelt regelmäßig die Geringfügigkeitsgrenze nicht übersteigt, oder (Nummer 2) die Beschäftigung, die innerhalb eines Kalenderjahres auf längstens drei Monate oder 70 Arbeitstage „nach ihrer Eigenart begrenzt zu sein pflegt oder im Voraus vertraglich begrenzt ist“ (kurzfristige Beschäftigung), außer wenn sie berufsmäßig ausgeübt wird und die Geringfügigkeitsgrenze übersteigt; in einem landwirtschaftlichen Betrieb gelten 15 Wochen oder 90 Arbeitstage. Beides fällt also unter § 17 MiLoG, nicht nur der klassische Minijob. Aushilfen und Saisonkräfte sind erfasst, wenn sie eine dieser Voraussetzungen erfüllen; mehrere kurzfristige Beschäftigungen sind dabei zusammenzurechnen (§ 8 Absatz 2 SGB IV).',
     '<strong>Die Branchen des ' + SWA2A + ' Absatz 1.</strong> Genannt sind: Baugewerbe, Gaststätten- und Beherbergungsgewerbe, Personenbeförderungsgewerbe, Speditions-, Transport- und damit verbundenes Logistikgewerbe einschließlich der plattformbasierten Lieferdienste, Schaustellergewerbe, Gebäudereinigungsgewerbe, Unternehmen, die sich am Auf- und Abbau von Messen und Ausstellungen beteiligen, Fleischwirtschaft (mit Ausnahme des Fleischerhandwerks), Prostitutionsgewerbe, Wach- und Sicherheitsgewerbe, Friseur- und Kosmetikgewerbe.',
     '<strong>Entleiher.</strong> Satz 1 gilt entsprechend für einen Entleiher, dem Arbeitnehmer zur Arbeitsleistung in einem dieser Wirtschaftszweige überlassen werden (§ 17 Absatz 1 Satz 2).',
     '<strong>Nicht erfasst:</strong> Minijobs im Privathaushalt. „Satz 1 gilt nicht für Beschäftigungsverhältnisse nach § 8a des Vierten Buches Sozialgesetzbuch“ (§ 17 Absatz 1 Satz 3 MiLoG).']),
   p('<strong>Bereithalten.</strong> Nach § 17 Absatz 2 sind die für die Kontrolle nötigen Unterlagen „im Inland in deutscher Sprache“ bereitzuhalten, für die gesamte Dauer der tatsächlichen Beschäftigung im Geltungsbereich des Gesetzes, „insgesamt jedoch nicht länger als zwei Jahre“. Weiter heißt es: „Auf Verlangen der Prüfbehörde sind die Unterlagen auch am Ort der Beschäftigung bereitzuhalten.“'),
   p('<strong>Wer kontrolliert.</strong> Für die Prüfung der Mindestlohnpflichten sind die Behörden der Zollverwaltung zuständig (' + M14 + '). Sie sind auch die Bußgeldbehörde (§ 21 Absatz 4 MiLoG).')),

  ('Ausnahmen und Vereinfachungen nach MiLoDokV und MiLoAufzV',
   p('Die Pflichten aus § 17 MiLoG werden durch zwei Verordnungen eingeschränkt.'),
   p('<strong>Mindestlohndokumentationspflichtenverordnung (' + DOKV + ').</strong>'),
   ul(['Die Pflichten nach § 17 Absatz 1 und 2 MiLoG gelten nicht für Arbeitnehmer, „deren verstetigtes regelmäßiges Monatsentgelt brutto 4 461 Euro überschreitet“ (Absatz 1).',
     'Sie gelten auch nicht für Arbeitnehmer über 2.974 Euro brutto, „wenn der Arbeitgeber dieses Monatsentgelt für die letzten vollen zwölf Monate nachweislich gezahlt hat“ (Absatz 1).',
     'Sie gelten ebenso nicht für im Betrieb des Arbeitgebers arbeitende Ehegatten, eingetragene Lebenspartner, Kinder und Eltern des Arbeitgebers. Ist der Arbeitgeber eine juristische Person, zählen die Angehörigen des vertretungsberechtigten Organs oder eines Mitglieds dieses Organs; ist er eine rechtsfähige Personengesellschaft, die eines vertretungsberechtigten Gesellschafters (Absatz 2).',
     'Die Unterlagen, aus denen sich diese Voraussetzungen ergeben, sind im Inland in deutscher Sprache bereitzuhalten (Absatz 3). Wer sich auf eine Ausnahme beruft, muss den Nachweis also parat haben.']),
   p('<strong>Mindestlohnaufzeichnungsverordnung (' + AUFZV + ').</strong> Bei Beschäftigten mit ausschließlich mobilen Tätigkeiten, zum Beispiel Zustellung, Abfallsammlung, Straßenreinigung, Winterdienst, Gütertransport oder Personenbeförderung, die keinen Vorgaben zu Beginn und Ende unterliegen und sich ihre tägliche Arbeitszeit eigenverantwortlich einteilen, genügt es, „nur die Dauer der tatsächlichen täglichen Arbeitszeit“ aufzuzeichnen.'),
   p('Beide Verordnungen ändern nichts an den Ebenen außerhalb des MiLoG. Dass jemand von § 17 MiLoG ausgenommen ist, sagt nichts darüber, ob der Beschluss des Bundesarbeitsgerichts für ihn gilt. Das sind getrennte Fragen.')),

  ('Die Grenzen des ArbZG zum Mitrechnen',
   p('Wer Zeiten aufzeichnet, vergleicht sie mit den Grenzen des Arbeitszeitgesetzes. Das Gesetz sagt dazu:'),
   ul(['<strong>Arbeitszeit</strong> ist „die Zeit vom Beginn bis zum Ende der Arbeit ohne die Ruhepausen; Arbeitszeiten bei mehreren Arbeitgebern sind zusammenzurechnen“ (' + Z2 + ' Absatz 1). Arbeitnehmer sind auch „die zu ihrer Berufsbildung Beschäftigten“ (§ 2 Absatz 2).',
     '<strong>Werktägliche Arbeitszeit</strong> höchstens acht Stunden. Eine Verlängerung auf bis zu zehn Stunden ist nur zulässig, wenn „innerhalb von sechs Kalendermonaten oder innerhalb von 24 Wochen im Durchschnitt acht Stunden werktäglich nicht überschritten werden“ (' + Z3 + ').',
     '<strong>Ruhepausen</strong> müssen „im voraus feststehen“: mindestens 30 Minuten bei mehr als sechs bis zu neun Stunden Arbeitszeit, 45 Minuten bei mehr als neun Stunden. Sie können in Abschnitte von jeweils mindestens 15 Minuten aufgeteilt werden. „Länger als sechs Stunden hintereinander dürfen Arbeitnehmer nicht ohne Ruhepause beschäftigt werden.“ (' + Z4 + ')',
     '<strong>Ruhezeit.</strong> Nach Beendigung der täglichen Arbeitszeit mindestens elf Stunden „ununterbrochen“ (' + Z5 + ' Absatz 1). Verkürzungen um bis zu eine Stunde sind nur in den in § 5 Absatz 2 genannten Bereichen und mit Ausgleich möglich; der Satz „elf Stunden“ gilt also nicht ohne jede Ausnahme.',
     '<strong>Nachtzeit</strong> ist die Zeit von 23 bis 6 Uhr, in Bäckereien und Konditoreien von 22 bis 5 Uhr (§ 2 Absatz 3). Für Nachtarbeitnehmer gilt: höchstens acht Stunden, bis zehn Stunden bei Ausgleich innerhalb eines Kalendermonats oder innerhalb von vier Wochen (' + Z6 + ' Absatz 2).',
     '<strong>Sonn- und Feiertage.</strong> Beschäftigungsverbot von 0 bis 24 Uhr (' + Z9 + ' Absatz 1). Ausnahmen regelt § 10; er wurde nicht ausgewertet.',
     '<strong>Wer nicht erfasst ist.</strong> Das Gesetz gilt unter anderem nicht für leitende Angestellte im Sinne des § 5 Absatz 3 Betriebsverfassungsgesetz und Chefärzte (' + Z18 + ' Absatz 1 Nummer 1). Für Personen unter 18 Jahren gilt das Jugendarbeitsschutzgesetz anstelle dieses Gesetzes (§ 18 Absatz 2).',
     '<strong>Abweichungen</strong> durch Tarifvertrag oder Betriebsvereinbarung (' + Z7 + '), in Notfällen und außergewöhnlichen Fällen (' + Z14 + ') und durch Bewilligung der Aufsichtsbehörde (' + Z15 + ') bleiben vorbehalten und sind nicht Gegenstand dieser Seite.']),
   p('Zur Arbeitsmedizin: Eine Seite zur ' + GVO + ' berührt § 6 Absatz 3 ArbZG (Nachtarbeitnehmer); die dortigen Angaben passen zum Text, den wir am 5. Dezember 2026 gelesen haben.')),

  ('Wie lange aufbewahren, wer darf einsehen',
   ul(['<strong>Arbeitszeitgesetz:</strong> „Die Nachweise sind mindestens zwei Jahre aufzubewahren.“ (§ 16 Absatz 2 Satz 2). Ab wann die zwei Jahre laufen, sagt § 16 Absatz 2 nicht.',
     '<strong>Mindestlohngesetz:</strong> mindestens zwei Jahre „beginnend ab dem für die Aufzeichnung maßgeblichen Zeitpunkt“ (§ 17 Absatz 1). Was damit genau gemeint ist, bestimmt der gelesene Text nicht näher.',
     '<strong>Einsicht:</strong> Die Aufsichtsbehörde der Länder kann nach § 17 Absatz 4 ArbZG Arbeitszeitnachweise zur Vorlage oder Einsicht verlangen. Der Zoll prüft die Mindestlohnpflichten (§ 14 MiLoG) und verlangt die Unterlagen auf Verlangen auch am Ort der Beschäftigung (§ 17 Absatz 2 MiLoG).',
     '<strong>Sicherer Weg:</strong> Wer länger als zwei Jahre aufbewahrt, ist auf der sicheren Seite, weil niemand sagen kann, ab welchem Zeitpunkt die Frist in den Randfällen läuft (siehe „Was wir nicht bestätigen konnten“). Ein Gesetz, das längeres Aufbewahren verbietet, haben wir nicht gelesen; Datenschutzfragen haben wir nicht geprüft.']),
   p('<strong>Sonderfall Straßentransport.</strong> Für Fahrer und Beifahrer nach ' + Z21A + ' gilt: „Der Arbeitgeber ist verpflichtet, die Arbeitszeit der Arbeitnehmer aufzuzeichnen. Die Aufzeichnungen sind mindestens zwei Jahre aufzubewahren.“ Auf Verlangen erhält der Arbeitnehmer eine Kopie (§ 21a Absatz 7). Der übrige § 21a wurde nicht ausgewertet.')),

  ('Beispiel, von uns erstellt, kein amtliches Muster (Handwerksbetrieb)',
   p('Der Betrieb ist erfunden: „Elektro Muster“, 12 Beschäftigte, Montageteams auf Baustellen. Wir nehmen an, dass er kein Betrieb des Baugewerbes im Sinne von § 2a SchwarzArbG ist; ob ein Elektroinstallationsbetrieb dazu zählt, haben wir nicht geprüft und sagen es nicht. Für einen Betrieb des Baugewerbes gälte § 17 MiLoG für alle Beschäftigten, soweit die MiLoDokV sie nicht ausnimmt. Alle Daten und Summen sind angenommen und wurden mit einem Skript nachgerechnet.'),
   p('<strong>Arbeitstag eines Monteurs, Dienstag, 17. November 2026:</strong> Beginn 07:00, Ende 17:15, Pause 45 Minuten, aufgeteilt in 15 + 30 Minuten und so gelegt, dass kein Arbeitsblock länger als sechs Stunden ist. Anwesenheit 10 Stunden 15 Minuten, abzüglich 45 Minuten Pause: <strong>Arbeitszeit 9 Stunden 30 Minuten</strong>. Bei mehr als neun Stunden ist eine Pause von 45 Minuten nach § 4 ausreichend. Über acht Stunden hinaus: <strong>1 Stunde 30 Minuten</strong> (nach § 3 Satz 1).'),
   p('<strong>Woche vom 16. bis 20. November 2026 (Montag bis Freitag):</strong>'),
   ul(['Montag: 8,0 Stunden Arbeitszeit, davon 0 Stunden über acht Stunden.',
     'Dienstag: 9,5 Stunden, davon 1,5 Stunden über acht Stunden.',
     'Mittwoch: 10,0 Stunden, davon 2,0 Stunden über acht Stunden.',
     'Donnerstag: 8,5 Stunden, davon 0,5 Stunden über acht Stunden.',
     'Freitag: 7,0 Stunden, davon 0 Stunden über acht Stunden.',
     'Summe: 43,0 Stunden, davon 4,0 Stunden über acht Stunden.']),
   p('Nach dem Wortlaut von § 16 Absatz 2 ArbZG wären <strong>4,0 Stunden</strong> der Woche aufzuzeichnen. Wer sich an der Entscheidung des Bundesarbeitsgerichts orientiert, erfasst <strong>Beginn und Ende jedes Tages</strong> (alle 43,0 Stunden). Die Tage über acht Stunden sind nach § 3 nur zulässig, wenn der Ausgleich auf durchschnittlich acht Stunden werktäglich innerhalb von sechs Kalendermonaten oder 24 Wochen gelingt; diese Durchschnittsrechnung machen wir hier nicht (siehe „Was wir nicht bestätigen konnten“, Werktag).'),
   p('<strong>Aufbewahrung.</strong> Nach § 16 Absatz 2 ArbZG „mindestens zwei Jahre“. Wird die Arbeitszeit des 17. November 2026 am selben Tag aufgezeichnet und ab diesem Tag gerechnet, reicht die Frist bis zum 17. November 2028. Das gilt nur, wenn die Frist ab dem Aufzeichnungstag gerechnet wird; das Gesetz sagt es nicht. § 17 Absatz 1 MiLoG rechnet „ab dem für die Aufzeichnung maßgeblichen Zeitpunkt“, den der gelesene Text nicht näher bestimmt. Wer länger aufbewahrt, ist auf der sicheren Seite.'),
   p('<strong>Frist nach MiLoG (nur wenn § 17 MiLoG gälte):</strong> Für den 17. November 2026 spätestens bis zum Ablauf des siebten folgenden Kalendertages: <strong>Dienstag, 24. November 2026</strong>.'),
   p('<strong>Das Blatt, das der Betrieb anlegt:</strong> Name, Datum, Beginn, Ende, Pause (Minuten), Arbeitszeit, Bemerkung, Einwilligung nach § 7 Absatz 7 (ja/nein). Papier, Tabelle oder App: Das Gesetz schreibt keine Form vor, und nach dem Bundesarbeitsgericht können je nach Tätigkeit und Unternehmen Aufzeichnungen in Papierform genügen (Randnummer 65).')),

  ('Bußgelder und Strafen, nur wie der Text sie nennt',
   p('Alle genannten Höchstbeträge gelten für Vorsatz. Keine der Vorschriften unterscheidet im Höchstmaß zwischen Vorsatz und Fahrlässigkeit; deshalb gilt ' + O17 + ' Absatz 2: „so kann fahrlässiges Handeln im Höchstmaß nur mit der Hälfte des angedrohten Höchstbetrages der Geldbuße geahndet werden.“ Jede Zeile nennt den Verstoß, die Vorschrift, den Höchstbetrag und in Klammern den Höchstbetrag bei Fahrlässigkeit.'),
   ul(['Aufzeichnungen nach § 16 Absatz 2 (oder § 21a Absatz 7) ArbZG nicht oder nicht richtig erstellt oder nicht für die vorgeschriebene Dauer aufbewahrt (' + Z22 + ' Absatz 1 Nummer 9, Absatz 2): bis 30.000 Euro (bei Fahrlässigkeit 15.000 Euro).',
     'Beschäftigung über die Grenzen der Arbeitszeit (§ 3, § 6 Absatz 2; § 22 Absatz 1 Nummer 1 ArbZG): bis 30.000 Euro (15.000 Euro).',
     'Ruhepausen nicht, nicht mit der Mindestdauer oder nicht rechtzeitig gewährt (§ 22 Absatz 1 Nummer 2 ArbZG): bis 30.000 Euro (15.000 Euro).',
     'Mindestruhezeit nicht gewährt (§ 22 Absatz 1 Nummer 3 ArbZG): bis 30.000 Euro (15.000 Euro).',
     'Auslage oder Aushang nach § 16 Absatz 1 nicht vorgenommen (§ 22 Absatz 1 Nummer 8 ArbZG): bis 5.000 Euro (2.500 Euro).',
     'Auskunft nicht, nicht richtig oder nicht vollständig erteilt, Unterlagen nicht oder nicht vollständig vorgelegt oder nicht eingesandt (§ 17 Absatz 4; § 22 Absatz 1 Nummer 10 ArbZG): bis 30.000 Euro (15.000 Euro).',
     'Aufzeichnung nach § 17 Absatz 1 MiLoG nicht, nicht richtig, nicht vollständig oder nicht rechtzeitig erstellt oder nicht oder nicht mindestens zwei Jahre aufbewahrt (' + M21 + ' Absatz 1 Nummer 8, Absatz 3): bis 50.000 Euro (25.000 Euro).',
     'Unterlage nach § 17 Absatz 2 MiLoG nicht, nicht richtig, nicht vollständig oder nicht in der vorgeschriebenen Weise bereitgehalten (§ 21 Absatz 1 Nummer 9, Absatz 3, „in den übrigen Fällen“): bis 30.000 Euro (15.000 Euro).',
     'Vollziehbare Anordnung der Arbeitsschutzbehörde nach § 22 Absatz 3 ArbSchG als Arbeitgeber nicht befolgt (§ 25 Absatz 1 Nummer 2 Buchstabe a, Absatz 2 ArbSchG): bis 30.000 Euro (15.000 Euro).']),
   p('<strong>Strafe nach ArbZG.</strong> Wer eine Handlung nach ' + Z23 + ' in Verbindung mit § 22 Absatz 1 Nummer 1 bis 3 oder 5 bis 7 vorsätzlich begeht und dadurch Gesundheit oder Arbeitskraft eines Arbeitnehmers gefährdet, oder sie beharrlich wiederholt, wird mit Freiheitsstrafe bis zu einem Jahr oder mit Geldstrafe bestraft (§ 23 Absatz 1). Wer die Gefahr fahrlässig verursacht, wird mit Freiheitsstrafe bis zu sechs Monaten oder mit Geldstrafe bis zu 180 Tagessätzen bestraft (§ 23 Absatz 2). Die Aufzeichnungspflicht (Nummer 9) steht nicht in dieser Strafnorm. <strong>Strafe nach ArbSchG:</strong> die beharrliche Wiederholung eines Verstoßes gegen eine vollziehbare Anordnung (§ 26 Nummer 1).'),
   p('Das sind die gesetzlichen Rahmen, keine üblichen Beträge. Welche Bußgelder tatsächlich verhängt werden, haben wir nicht festgestellt.')),

  ('Welche Ebene gilt für wen: einige Fälle',
   p('Die folgenden Fälle wenden die Texte auf erfundene Lagen an. Sie sind Lesehilfen, keine Rechtsberatung; im Zweifel fragen Sie die zuständige Behörde oder eine Beratung.'),
   ul(['<strong>Minijobber in einem Gaststättenbetrieb.</strong> Beide Merkmale treffen zu: geringfügige Beschäftigung nach § 8 Absatz 1 SGB IV und Gaststättengewerbe nach § 2a SchwarzArbG. Beginn, Ende und Dauer der täglichen Arbeitszeit, spätestens bis zum Ablauf des siebten Folgetages (§ 17 Absatz 1 MiLoG). Zusätzlich gilt die weite Pflicht nach dem Beschluss des Bundesarbeitsgerichts.',
     '<strong>Aushilfe für sechs Wochen im Sommer.</strong> Ist die Beschäftigung im Voraus vertraglich auf die sechs Wochen begrenzt (oder ihrer Eigenart nach begrenzt) und bleibt sie zusammen mit anderen kurzfristigen Beschäftigungen im Kalenderjahr bei längstens drei Monaten oder 70 Arbeitstagen, ist sie eine kurzfristige Beschäftigung nach § 8 Absatz 1 Nummer 2 SGB IV, außer wenn sie berufsmäßig ausgeübt wird und die Geringfügigkeitsgrenze übersteigt. Dann fällt sie unter § 17 MiLoG, auch wenn der Betrieb nicht in einer Branche des § 2a SchwarzArbG tätig ist. Ist keine dieser Voraussetzungen erfüllt und auch die Geringfügigkeitsgrenze überschritten, greift § 17 MiLoG außerhalb der Branchen nicht.',
     '<strong>Vollzeitkraft im Büro eines Betriebs außerhalb der Branchenliste.</strong> § 17 MiLoG greift nicht. Das Arbeitszeitgesetz verlangt nach seinem Wortlaut nur die Zeit über acht Stunden. Nach dem Beschluss des Bundesarbeitsgerichts sind Beginn und Ende der täglichen Arbeitszeit zu erfassen.',
     '<strong>Beschäftigte mit mehr als 4.461 Euro brutto verstetigtem Monatsentgelt in einer Branche nach § 2a SchwarzArbG.</strong> Nach § 1 MiLoDokV gelten die Pflichten aus § 17 Absatz 1 und 2 MiLoG für sie nicht; der Nachweis ist bereitzuhalten. Ob die Erfassungspflicht nach dem Beschluss des Bundesarbeitsgerichts für sie gilt, ist eine getrennte Frage.',
     '<strong>Die Tochter des Inhabers, die im Betrieb mitarbeitet.</strong> Ist der Inhaber selbst der Arbeitgeber, sind seine im Betrieb arbeitenden Kinder von § 17 Absatz 1 und 2 MiLoG nach § 1 Absatz 2 MiLoDokV ausgenommen. Ist der Arbeitgeber eine juristische Person, kommt es nach dem Wortlaut auf die Kinder des vertretungsberechtigten Organs oder eines seiner Mitglieder an, bei einer rechtsfähigen Personengesellschaft auf die eines vertretungsberechtigten Gesellschafters. Die Unterlagen, aus denen sich das ergibt, sind im Inland in deutscher Sprache bereitzuhalten (§ 1 Absatz 3 MiLoDokV). Auch hier bleibt die Frage nach dem Beschluss getrennt.',
     '<strong>Fahrer im Straßentransport.</strong> Nach § 21a Absatz 7 ArbZG ist die Arbeitszeit aufzuzeichnen; die Aufzeichnungen sind mindestens zwei Jahre aufzubewahren. Der übrige § 21a wurde nicht ausgewertet.',
     '<strong>Zusteller mit freier Zeiteinteilung.</strong> Gelten für ihn die Voraussetzungen der MiLoAufzV (ausschließlich mobile Tätigkeit, keine Vorgaben zu Beginn und Ende, eigenverantwortliche Einteilung), genügt es nach dieser Verordnung, nur die Dauer der tatsächlichen täglichen Arbeitszeit aufzuzeichnen.'])),

  ('Schritt für Schritt',
   ol(['Stellen Sie fest, für wen Sie Arbeitgeber sind: Beschäftigte, Auszubildende, Aushilfen, Minijobber. Entleiher bedenken: § 17 Absatz 1 Satz 2 MiLoG.',
     'Prüfen Sie je Person, ob § 17 MiLoG gilt (geringfügige Beschäftigung, Branche nach § 2a SchwarzArbG) und ob eine Ausnahme nach MiLoDokV oder MiLoAufzV in Betracht kommt. Legen Sie die Nachweise für Ausnahmen ab.',
     'Wählen Sie ein System: Blatt, Tabelle oder App. Das Gesetz schreibt keine Form vor; berücksichtigen Sie Tätigkeit und Betriebsgröße (Randnummer 65).',
     'Legen Sie fest, wer einträgt. Die Delegation an die Beschäftigten ist zulässig; Sie sorgen dafür, dass das System genutzt wird (Randnummern 23 und 65).',
     'Legen Sie die Pausen im Voraus fest und halten Sie sie ein (§ 4 ArbZG). Tragen Sie die Pause mit ein.',
     'Vergleichen Sie die Tage mit den Grenzen: acht Stunden, zehn mit Ausgleich, elf Stunden Ruhezeit (§§ 3, 5 ArbZG).',
     'Tragen Sie bei Beschäftigten, für die § 17 MiLoG gilt, die Zeiten spätestens bis zum Ablauf des siebten Folgetages ein.',
     'Bewahren Sie mindestens zwei Jahre auf und halten Sie die Unterlagen bereit; bei Beschäftigten nach § 17 MiLoG im Inland in deutscher Sprache und auf Verlangen auch am Ort der Beschäftigung.',
     'Führen Sie das Verzeichnis der Einwilligungen nach § 7 Absatz 7 ArbZG, wenn es solche Einwilligungen gibt.',
     'Hängen Sie das Gesetz und die geltenden Regelungen aus oder stellen Sie sie über die übliche Technik bereit (§ 16 Absatz 1 ArbZG).'])),

  ('Vorlage zum Kopieren: das Arbeitszeitblatt (Beispiel, erfunden)',
   p('Eine Zeile je Person und Tag. Die Spalten sind unsere Wahl, keine amtliche Vorgabe:'),
   ul(['Name: Max Muster (erfunden)',
     'Datum: Dienstag, 17. November 2026',
     'Beginn: 07:00',
     'Ende: 17:15',
     'Pause (Minuten): 45, aufgeteilt in 15 und 30',
     'Arbeitszeit: 9 Stunden 30 Minuten',
     'Bemerkung: keine',
     'Einwilligung nach § 7 Absatz 7: nein']),
   p('Die Spalten entsprechen dem Blatt aus dem Beispiel oben. Eine bestimmte Unterschrift oder Bestätigung haben wir in den gelesenen Texten nicht gefunden; ob Sie eine verlangen, entscheiden Sie nach Ihrer eigenen Regel. Die Durchschnittsrechnung über sechs Kalendermonate oder 24 Wochen haben wir nicht übernommen (siehe „Was wir nicht bestätigen konnten“).')),

  ('Häufige Fehler', ol([
    '„Das Gesetz verlangt Zeiterfassung für alle, deshalb muss jeder die Stechuhr haben.“ Das steht nicht im ArbZG-Text; die umfassende Pflicht beruht auf der Auslegung von § 3 Absatz 2 Nummer 1 ArbSchG durch das Bundesarbeitsgericht, und auch das Bundesarbeitsgericht verlangt kein bestimmtes Gerät (Randnummer 65).',
    '„Nur Überstunden zählen.“ Das ist nur die Lesart des § 16 Absatz 2 ArbZG. Für geringfügig Beschäftigte und die Branchen nach § 2a SchwarzArbG verlangt § 17 MiLoG Beginn, Ende und Dauer jedes Tages.',
    '„Ein Zeiterfassungssystem hinzustellen reicht.“ Nach dem Bundesarbeitsgericht muss es auch tatsächlich verwendet werden (Randnummer 23).',
    'Pausen werden nicht festgelegt. § 4 verlangt „im voraus feststehende“ Ruhepausen.',
    'Arbeitszeiten bei mehreren Arbeitgebern werden nicht zusammengerechnet (§ 2 Absatz 1).',
    'Aufbewahrung nur ein Jahr: Das Minimum sind zwei Jahre.',
    'Die Frist des § 17 MiLoG vergessen: spätestens bis zum Ablauf des siebten Folgetages.'])),

  ('Was Sie noch prüfen sollten', ol([
    'Ob das Arbeitszeitgesetz seit dem 5. Dezember 2026 geändert wurde oder ob ein Gesetzentwurf zur Zeiterfassung vorliegt (nicht bestätigt). Lesen Sie den aktuellen Text von ' + Z16 + ' noch einmal.',
    'Ob Ihr Tarifvertrag oder eine Betriebsvereinbarung (§ 7, § 12 ArbZG) andere Regeln enthält.',
    'Ob für Ihren Betrieb eine Branchenregelung gilt: Fleischwirtschaft; Straßentransport nach § 21a ArbZG (dort Aufzeichnung der gesamten Arbeitszeit nach Absatz 7; der übrige § 21a ist nicht ausgewertet).',
    'Datenschutz: Die Speicherung von Arbeitszeitdaten braucht eine Rechtsgrundlage; das haben wir nicht geprüft.',
    'Mitbestimmung des Betriebsrats nach § 87 Absatz 1 Nummer 7 Betriebsverfassungsgesetz bei der Ausgestaltung. Nach dem Bundesarbeitsgericht besteht ein Initiativrecht für das „Wie“, nicht für das „Ob“ (Randnummer 60); Einzelheiten haben wir nicht ausgewertet.',
    'Ob ein Beschäftigter unter die Ausnahmen der MiLoDokV fällt (Entgeltgrenzen, Angehörige) und die Nachweise dafür bereitliegen.',
    'Die aktuelle Höhe der Geringfügigkeitsgrenze: § 8 Absatz 1a SGB IV verweist auf eine Bekanntmachung im Bundesanzeiger, die wir nicht gelesen haben.'])),

  ('Wie Sie das im Alltag dokumentieren',
   p('Tragen Sie für jede Person und jeden Arbeitstag Beginn, Ende und Pause ein, am besten am selben Tag. Damit erfüllen Sie die weiteste Ebene und liegen bei den Fristen des MiLoG sicher innerhalb von sieben Tagen. Bei den Beschäftigten, für die § 17 MiLoG gilt, tragen Sie die Zeiten spätestens bis zum Ablauf des siebten Folgetages ein, bewahren sie mindestens zwei Jahre auf und halten sie für Zoll oder Aufsichtsbehörde bereit. Das Verzeichnis der Einwilligungen nach § 7 Absatz 7 führen Sie nur, wenn es solche Einwilligungen gibt.'),
   p('Beginn und Ende können Beschäftigte zum Beispiel mit Datum und Uhrzeit per WhatsApp oder Telegram mit Quickler melden; das Protokoll bekommen Sie als PDF oder Word. Ob die Beschäftigten selbst eintragen, entscheiden Sie: Das Bundesarbeitsgericht lässt die Delegation der Aufzeichnung ausdrücklich zu (Randnummer 65). Das System einzurichten, bereitzuhalten und für seine tatsächliche Nutzung zu sorgen, bleibt Ihre Aufgabe. Das ersetzt keine rechtliche Prüfung Ihres Einzelfalls, insbesondere nicht bei Tarifvertrag, Betriebsrat oder Datenschutz.')),

  ('Was wir nicht bestätigen konnten',
   p('Die folgenden Punkte konnten wir aus den gelesenen Quellen nicht bestätigen. Wir stellen sie deshalb nicht als Tatsache dar.'),
   ul(['<strong>Gesetzgebungsverfahren.</strong> Ob ein Verfahren zur Änderung des Arbeitszeitgesetzes (Zeiterfassung, Höchstarbeitszeit) läuft, ist nicht bestätigt: Das Bundestagsinformationssystem liefert ohne Skript keinen Inhalt, die Schnittstelle verlangt einen Schlüssel, die Suche auf recht.bund.de antwortet mit 403. Der gelesene Gesetzestext trägt den Stand 23. Oktober 2024; seither ist also keine Änderung in Kraft getreten, die gesetze-im-internet.de eingearbeitet hätte.',
     '<strong>Werktag.</strong> Der Begriff „Werktag“ kommt im ArbZG vor (etwa in § 11 Absatz 3), wird im gelesenen Text aber nicht bestimmt; deshalb geben wir keine Durchschnittsrechnung über sechs Monate.',
     '<strong>Beginn der Zweijahresfrist.</strong> Ob die Frist in § 16 Absatz 2 ArbZG ab Aufzeichnung, ab Arbeitstag oder ab Jahresende läuft, und was mit „dem für die Aufzeichnung maßgeblichen Zeitpunkt“ in § 17 Absatz 1 MiLoG genau gemeint ist, ist im gelesenen Text nicht geregelt.',
     '<strong>Baugewerbe.</strong> Ob ein Elektroinstallationsbetrieb zum „Baugewerbe“ im Sinne von § 2a SchwarzArbG zählt, haben wir nicht geprüft.',
     '<strong>Praxis.</strong> Zuständige Landesbehörden, die Prüfpraxis von Land und Zoll und tatsächlich verhängte Bußgelder.',
     '<strong>Datenschutz.</strong> Datenschutzrechtliche Voraussetzungen digitaler Zeiterfassung.',
     '<strong>Tarif und Fleischwirtschaft.</strong> Tarifvertragliche Besonderheiten (Bau, Gebäudereinigung, Gastronomie) und die Fleischwirtschaft (GSA Fleisch nicht gelesen).',
     '<strong>Geringfügigkeitsgrenze.</strong> Die aktuelle Höhe (§ 8 Absatz 1a SGB IV verweist auf die Bekanntmachung im Bundesanzeiger; nicht gelesen).'])),

  ('Verwandte Seiten', ul([GGB, GUW, GVO])),
 ],
 faq=[
  ('Muss ich die Arbeitszeit meiner Mitarbeiter aufzeichnen?', 'Ja, nach der Rechtsprechung: Das Bundesarbeitsgericht verlangt die Erfassung von Beginn und Ende der täglichen Arbeitszeit nach § 3 Absatz 2 Nummer 1 ArbSchG. Im Arbeitszeitgesetz selbst steht nur die Aufzeichnung der Zeit über acht Stunden (§ 16 Absatz 2). Für geringfügig Beschäftigte und die Branchen nach § 2a SchwarzArbG steht die volle Aufzeichnung in § 17 MiLoG.'),
  ('Steht die Stechuhr im Gesetz?', 'Nein. Weder das ArbZG noch das MiLoG schreiben eine Form oder ein Gerät vor. Das Bundesarbeitsgericht sagt, die Erfassung müsse nicht zwingend elektronisch sein; je nach Tätigkeit und Unternehmen könne Papier genügen (Randnummer 65).'),
  ('Was muss ich nach § 16 Absatz 2 ArbZG aufzeichnen?', 'Die über die werktägliche Arbeitszeit des § 3 Satz 1 hinausgehende Arbeitszeit sowie ein Verzeichnis der Beschäftigten, die nach § 7 Absatz 7 in eine Verlängerung eingewilligt haben.'),
  ('Wie lange muss ich die Aufzeichnungen aufbewahren?', 'Mindestens zwei Jahre (§ 16 Absatz 2 Satz 2 ArbZG; § 17 Absatz 1 MiLoG). Ab wann die zwei Jahre laufen, sagt der gelesene Text nicht; wer länger aufbewahrt, ist auf der sicheren Seite.'),
  ('Was gilt für Minijobber und Aushilfen?', 'Für geringfügig Beschäftigte nach § 8 Absatz 1 SGB IV, also Minijobs bis zur Geringfügigkeitsgrenze und kurzfristige Beschäftigungen (im Voraus vertraglich oder ihrer Eigenart nach auf höchstens drei Monate oder 70 Arbeitstage im Kalenderjahr begrenzt und nicht berufsmäßig über der Geringfügigkeitsgrenze), schreibt § 17 Absatz 1 MiLoG vor: Beginn, Ende und Dauer der täglichen Arbeitszeit, spätestens bis zum Ablauf des siebten Folgetages. Minijobs im Privathaushalt (§ 8a SGB IV) sind ausgenommen.'),
  ('Welche Branchen sind betroffen?', 'Die in § 2a SchwarzArbG genannten, unter anderem Baugewerbe, Gaststätten und Beherbergung, Gebäudereinigung, Spedition, Transport und Logistik, Wach- und Sicherheitsgewerbe, Friseur- und Kosmetikgewerbe.'),
  ('Gibt es Ausnahmen von § 17 MiLoG?', 'Ja, nach § 1 MiLoDokV: Beschäftigte mit einem verstetigten regelmäßigen Monatsentgelt über 4.461 Euro brutto, oder über 2.974 Euro brutto, wenn es die letzten vollen zwölf Monate nachweislich gezahlt wurde, sowie im Betrieb arbeitende Ehegatten, eingetragene Lebenspartner, Kinder und Eltern des Arbeitgebers. Die Nachweise dafür sind bereitzuhalten. Bei ausschließlich mobilen Tätigkeiten ohne Vorgaben zu Beginn und Ende und mit eigenverantwortlicher Einteilung der Arbeitszeit genügt nach der MiLoAufzV die Dauer.'),
  ('Wie viele Stunden darf ein Beschäftigter am Tag arbeiten?', 'Acht, verlängerbar auf zehn, wenn innerhalb von sechs Kalendermonaten oder 24 Wochen im Durchschnitt acht Stunden werktäglich nicht überschritten werden (§ 3 ArbZG).'),
  ('Wie lang müssen die Pausen sein?', '30 Minuten bei mehr als sechs bis zu neun Stunden, 45 Minuten bei mehr als neun Stunden; aufteilbar in Abschnitte von jeweils mindestens 15 Minuten; länger als sechs Stunden hintereinander darf niemand ohne Ruhepause beschäftigt werden (§ 4 ArbZG).'),
  ('Wie lang ist die Ruhezeit?', 'Mindestens elf Stunden ununterbrochen nach Beendigung der täglichen Arbeitszeit (§ 5 Absatz 1 ArbZG). Verkürzungen um bis zu eine Stunde sind nur in den in § 5 Absatz 2 genannten Bereichen möglich, mit Ausgleich.'),
  ('Zählt die Pause zur Arbeitszeit?', 'Nein, Arbeitszeit ist die Zeit „ohne die Ruhepausen“ (§ 2 Absatz 1 ArbZG).'),
  ('Was gilt bei zwei Arbeitgebern?', 'Arbeitszeiten bei mehreren Arbeitgebern sind zusammenzurechnen (§ 2 Absatz 1 ArbZG).'),
  ('Darf der Mitarbeiter seine Zeiten selbst eintragen?', 'Ja, nach dem Bundesarbeitsgericht ist es „nicht ausgeschlossen, die Aufzeichnung der betreffenden Zeiten als solche an die Arbeitnehmer zu delegieren“. Das System einzurichten und vorzuhalten bleibt Sache des Arbeitgebers, und er muss dafür sorgen, dass es tatsächlich genutzt wird (Randnummern 23 und 65).'),
  ('Gilt das auch für leitende Angestellte?', 'Das ArbZG gilt nicht für leitende Angestellte im Sinne von § 5 Absatz 3 Betriebsverfassungsgesetz und Chefärzte (§ 18 Absatz 1 Nummer 1). Ob die Erfassungspflicht nach dem Bundesarbeitsgericht für sie gilt, ist offen: Das Gericht nimmt Arbeitnehmer aus, für die der Gesetzgeber nach Artikel 17 Absatz 1 der Richtlinie 2003/88/EG abgewichen ist, hat aber ausdrücklich offengelassen, ob die §§ 18 bis 21 ArbZG solche Ausnahmen sind (Randnummern 56 und 57).'),
  ('Muss ich Zeiten für Auszubildende erfassen?', 'Arbeitnehmer im Sinne des ArbZG sind auch „die zu ihrer Berufsbildung Beschäftigten“ (§ 2 Absatz 2). Für Personen unter 18 Jahren gilt das Jugendarbeitsschutzgesetz statt des ArbZG (§ 18 Absatz 2).'),
  ('Wer kontrolliert das?', 'Die nach Landesrecht zuständigen Behörden (§ 17 Absatz 1 ArbZG); sie können Arbeitszeitnachweise zur Vorlage oder Einsicht verlangen (§ 17 Absatz 4). Die Mindestlohnpflichten prüft die Zollverwaltung (§ 14 MiLoG), die auch die Bußgelder nach § 21 MiLoG verhängt (§ 21 Absatz 4).'),
  ('Was kostet ein Verstoß?', 'Bis 30.000 Euro nach ArbZG bei fehlender oder falscher Aufzeichnung (§ 22 Absatz 1 Nummer 9, Absatz 2), bis 50.000 Euro nach MiLoG bei fehlender, unvollständiger oder verspäteter Aufzeichnung (§ 21 Absatz 1 Nummer 8, Absatz 3). Bei Fahrlässigkeit höchstens die Hälfte (§ 17 Absatz 2 OWiG). Das sind Rahmen, keine üblichen Beträge.'),
  ('Darf ich Mehrarbeit anordnen?', 'Das ArbZG erlaubt bis zu zehn Stunden werktäglich, wenn der Durchschnitt von acht Stunden innerhalb von sechs Kalendermonaten oder 24 Wochen eingehalten wird (§ 3). Darüber hinaus nur nach Tarifvertrag oder Betriebsvereinbarung (§ 7), in Not- und außergewöhnlichen Fällen (§ 14) oder mit Bewilligung der Aufsichtsbehörde (§ 15). Arbeitsvertragliche Fragen haben wir nicht geprüft.'),
  ('Was ist mit Sonn- und Feiertagen?', 'Grundsatz: Beschäftigungsverbot von 0 bis 24 Uhr (§ 9 Absatz 1 ArbZG), Ausnahmen in § 10 (nicht ausgewertet).'),
  ('Ändert sich das Gesetz bald?', 'Das konnten wir nicht bestätigen. Der Text auf gesetze-im-internet.de trägt am 5. Dezember 2026 den Stand vom 23. Oktober 2024. Prüfen Sie den aktuellen Text von § 16 ArbZG selbst.'),
  ('Was kostet Quickler?', PRICE),
 ])

# Das Problem / So löst Quickler das (17 Dec 2026)
solve(GUIDE,
 ptitle='Drei Ebenen, und die Zeiten stehen auf dem Zettel in der Werkstatt',
 ptext='Welche Aufzeichnung gilt, hängt von der Ebene ab: nach ArbZG § 16 Absatz 2 die Zeit über acht Stunden, nach dem Beschluss des Bundesarbeitsgerichts vom 13. September 2022 Beginn und Ende der täglichen Arbeitszeit, bei Minijobs und den Branchen nach § 2a SchwarzArbG nach § 17 MiLoG spätestens bis zum Ablauf des siebten Folgetages. Wer die Stunden erst am Monatsende aus Zetteln zusammensucht, kommt bei der letzten Ebene mit der Frist in Konflikt.',
 stitle='Beginn, Ende und Pause jeden Tag festhalten, statt am Monatsende zu sammeln',
 s1='Bauen Sie den Check aus Ihrem Arbeitszeitblatt oder einer Tabelle. Die Fragen: Name, Datum, Beginn, Ende, Pause. Das Gesetz schreibt keine Form vor.',
 s2='Senden Sie den Check an jede Person, die erfasst werden muss, und lassen Sie ihn sich an den Tagen wiederholen, die Sie wählen, etwa jeden Arbeitstag.',
 s3='Die Person sagt oder schreibt, wann sie angefangen und aufgehört hat und wie lang die Pause war. Eine Sprachnachricht wird in Text umgeschrieben.',
 s4='Jede Antwort steht mit Name, Datum und der Zeit, zu der sie geschickt wurde, im Protokoll, ein Protokoll je Person und Tag. Auf der Protokollseite können Sie ein Wort ändern, der Änderungsverlauf zeigt wer, was und wann.',
 s5='Laden Sie die Zeiten als Tabelle oder CSV herunter oder teilen Sie den Link, den jeder ohne Login öffnen kann.',
 closing='Es entscheidet nicht, welche Ebene für wen gilt, rechnet die Grenzen des Arbeitszeitgesetzes nicht nach und spricht nicht für die Behörde oder den Zoll.',
)
