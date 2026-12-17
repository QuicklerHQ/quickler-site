# German law guide: Leitern und Tritte prüfen (5 Dec 2026). Reviewed notes:
# areas/website/country-notes/de-leitern-und-tritte-pruefen.md, change log de-l2-review-leitern.md.
# Sources: DGUV Information 208-016 (August 2022), DGUV Vorschrift 38 (Muster, November 2019), BetrSichV, ArbSchG,
# SGB VII, OWiG as on gesetze-im-internet.de on 5 Dec 2026. TRBS text is quoted only as the DGUV Information quotes it.
from country_guides_de_common import base, PRICE, gl, gii, ol, ul, p, a, solve

I208 = a('https://publikationen.dguv.de/regelwerk/dguv-informationen/450/die-verwendung-von-leitern-und-tritten', 'DGUV Information 208-016')
V38 = a('https://publikationen.dguv.de/regelwerk/dguv-vorschriften/3794/bauarbeiten', 'DGUV Vorschrift 38')
B2 = gii('betrsichv_2015/__2.html', 'BetrSichV § 2')
B3 = gii('betrsichv_2015/__3.html', 'BetrSichV § 3')
B4 = gii('betrsichv_2015/__4.html', 'BetrSichV § 4')
B5 = gii('betrsichv_2015/__5.html', 'BetrSichV § 5')
B7 = gii('betrsichv_2015/__7.html', 'BetrSichV § 7')
B12 = gii('betrsichv_2015/__12.html', 'BetrSichV § 12')
B14 = gii('betrsichv_2015/__14.html', 'BetrSichV § 14')
B22 = gii('betrsichv_2015/__22.html', 'BetrSichV § 22')
B23 = gii('betrsichv_2015/__23.html', 'BetrSichV § 23')
BA1 = gii('betrsichv_2015/anhang_1.html', 'BetrSichV Anhang 1')
A21 = gii('arbschg/__21.html', 'ArbSchG § 21')
A25 = gii('arbschg/__25.html', 'ArbSchG § 25')
A26 = gii('arbschg/__26.html', 'ArbSchG § 26')
S17 = gii('sgb_7/__17.html', 'SGB VII § 17')
S209 = gii('sgb_7/__209.html', 'SGB VII § 209')
S210 = gii('sgb_7/__210.html', 'SGB VII § 210')
O17 = gii('owig_1968/__17.html', 'OWiG § 17')
GPA = gl('pruefung-von-arbeitsmitteln-betrsichv', 'unserem Leitfaden zur Prüfung von Arbeitsmitteln nach Betriebssicherheitsverordnung')
GUW = gl('unterweisung-arbeitsschutz', 'unserem Leitfaden zur Unterweisung')
GGB = gl('gefaehrdungsbeurteilung', 'unserem Leitfaden zur Gefährdungsbeurteilung')
GEH = gl('erste-hilfe-im-betrieb-ersthelfer', 'unserem Leitfaden zur Ersten Hilfe im Betrieb')
GV3 = gl('dguv-v3-pruefung-elektrische-anlagen', 'unserem Leitfaden zur DGUV Vorschrift 3')

GUIDE = base('leitern-und-tritte-pruefen',
 title='Leitern und Tritte prüfen: Pflichten, Fristen, Kontrollblatt | Quickler',
 desc='Wann Sie eine Leiter als Arbeitsplatz verwenden dürfen, wie oft Leitern und Tritte geprüft werden, wer prüfen darf, was ins Protokoll gehört und was ein Verstoß kostet. Nach Betriebssicherheitsverordnung, DGUV Information 208-016 und DGUV Vorschrift 38.',
 h1='Leitern und Tritte prüfen: wann die Leiter erlaubt ist, wie oft geprüft wird und was ins Protokoll gehört.',
 lede='Leitern gehören zu den Arbeitsmitteln, mit denen am häufigsten etwas schiefgeht, und schon ein Sturz aus geringer Höhe kann bleibende Folgen haben. Die Betriebssicherheitsverordnung behandelt Leitern deshalb als Notlösung: erlaubt nur, wenn ein sichereres Arbeitsmittel nicht verhältnismäßig ist. Wie das im Alltag aussieht, erklärt die DGUV Information 208-016 „Die Verwendung von Leitern und Tritten“ (Ausgabe August 2022). Hier lesen Sie, bis zu welcher Höhe und wie lange Sie auf einer Leiter arbeiten dürfen, wie oft Leitern und Tritte geprüft werden, wer prüfen darf, was ins Protokoll gehört, was die Aufsicht sehen will und welche Bußgelder die Texte nennen. Mit durchgerechnetem Beispiel und Checkliste für den Rundgang. Dies ist ein praktischer Leitfaden, keine Rechtsberatung.',
 take=['Begründen Sie in der Gefährdungsbeurteilung, wo eine Leiter als Arbeitsplatz oder als Aufstieg verwendet wird und warum kein sichereres Arbeitsmittel in Frage kommt.',
  'Halten Sie die Grenzen ein: als Arbeitsplatz bis 2 m Standhöhe, zwischen 2 und 5 m nur zeitweilig, also höchstens 2 Stunden je Arbeitsschicht, immer mit beiden Füßen auf einer Stufe oder Plattform.',
  'Nummerieren Sie alle Leitern und Tritte, auch die in den Fahrzeugen, und führen Sie eine Liste.',
  'Legen Sie Art, Umfang und Fristen der wiederkehrenden Prüfung fest. Eine Zahl schreibt das Gesetz nicht vor; die DGUV empfiehlt mindestens einmal im Jahr.',
  'Bestimmen Sie eine zur Prüfung befähigte Person und lassen Sie jede Prüfung aufzeichnen: Art, Umfang, Ergebnis, Name und Unterschrift.',
  'Unterweisen Sie Ihre Leute vor der ersten Benutzung und dann mindestens jährlich, mit Kontrolle vor jeder Benutzung und klarem Meldeweg für Mängel. Den Rundgang können Sie mit Quickler per WhatsApp oder Telegram machen.'],
 panels=[
  ('Was das Gesetz verlangt', p(
    'Leitern und Tritte sind Arbeitsmittel im Sinne der Betriebssicherheitsverordnung (' + B2 + ' Absatz 1). Damit gelten für sie dieselben Grundpflichten wie für jede Maschine, dazu besondere Vorschriften in Anhang 1:'),
    ul(['<strong>' + BA1 + ' Nummer 3.1.4:</strong> „Die Verwendung von Leitern als hoch gelegene Arbeitsplätze […] ist nur in solchen Fällen zulässig, in denen a) wegen der geringen Gefährdung und wegen der geringen Dauer der Verwendung die Verwendung anderer, sichererer Arbeitsmittel nicht verhältnismäßig ist und b) die Gefährdungsbeurteilung ergibt, dass die Arbeiten sicher durchgeführt werden können.“',
      '<strong>Anhang 1 Nummer 3.3:</strong> Nur Leitern, „die nach ihrer Bauart für die jeweils auszuführende Tätigkeit geeignet sind“; standsicher und sicher begehbar aufgestellt; tragbare Leitern auf tragfähigem, unbeweglichem Untergrund, so dass die Stufen waagerecht bleiben; Verrutschen der Leiterfüße verhindern; Aufstiege müssen „weit genug über die Austrittsstelle hinausragen“; Leitern so verwenden, dass Beschäftigte „jederzeit sicher stehen und sich sicher festhalten können“.',
      '<strong>' + B3 + ' Absatz 6:</strong> Art und Umfang der Prüfungen und die Fristen der wiederkehrenden Prüfungen legt der Arbeitgeber fest, ebenso die Voraussetzungen der Prüfperson.',
      '<strong>' + B14 + ' Absatz 2:</strong> Arbeitsmittel, die Schäden verursachenden Einflüssen ausgesetzt sind, lässt der Arbeitgeber wiederkehrend von einer zur Prüfung befähigten Person prüfen.',
      '<strong>' + B4 + ' Absatz 4 und 5:</strong> Prüfpflichtige Arbeitsmittel dürfen nur verwendet werden, wenn die Prüfungen durchgeführt und dokumentiert wurden; vor jeder Verwendung werden sie auf offensichtliche Mängel kontrolliert.',
      '<strong>' + B5 + ' Absatz 2:</strong> „Der Arbeitgeber darf Arbeitsmittel nicht zur Verfügung stellen und verwenden lassen, wenn sie Mängel aufweisen, welche die sichere Verwendung beeinträchtigen.“',
      '<strong>' + B12 + ' Absatz 1:</strong> Unterweisung vor der ersten Verwendung, danach mindestens einmal jährlich, schriftlich festgehalten.']),
    p('Die Einzelheiten stehen in der Technischen Regel TRBS 2121 Teil 2. Deren Text konnten wir auf den amtlichen Seiten nicht lesen; was hier zu Standhöhen, zwei Stunden und einem Meter Überstand steht, zitieren wir so, wie die ' + I208 + ' die TRBS wiedergibt. Nach der DGUV kann der Unternehmer, der die TRBS 2121 Teil 2 beachtet, davon ausgehen, dass er geeignete Maßnahmen zur Umsetzung der Betriebssicherheitsverordnung getroffen hat.',
      'Quellen: ' + BA1 + '; ' + B2 + '; ' + B3 + '; ' + B4 + '; ' + B5 + '; ' + B12 + '; ' + B14 + '; ' + I208 + '.')),
  ('Wer muss das, und für welche Leitern?', p(
    '<strong>Der Arbeitgeber.</strong> Die DGUV Information richtet sich an Unternehmer, „die tragbare Leitern und Tritte für ihre Beschäftigten zur Verfügung stellen oder selbst verwenden“. Eine Mindestzahl von Beschäftigten gibt es nicht. Wer einmal im Jahr eine Leuchte wechselt, hat dieselben Grundpflichten wie ein Betrieb mit zwanzig Leitern.',
    '<strong>Welche Aufstiege?</strong> Anlegeleitern, Schiebeleitern, Mehrzweckleitern, Stehleitern, Podest- und Plattformleitern, Steckleitern, Tritte und Zubehör. Ortsfeste Steigleitern behandelt die 208-016 nicht; Gerüste, Fahrgerüste und Hubarbeitsbühnen sind andere Arbeitsmittel mit eigenen Regeln.',
    '<strong>Die Beschäftigten</strong> tragen nach der DGUV „eine Mitwirkungspflicht für Sicherheit und Gesundheitsschutz“: Sie kontrollieren die Leiter vor der Benutzung und melden Mängel.',
    '<strong>Private Leitern.</strong> Der Arbeitgeber hat dafür zu sorgen, „dass Beschäftigte nur die Arbeitsmittel verwenden, die er ihnen zur Verfügung gestellt hat oder deren Verwendung er ihnen ausdrücklich gestattet hat“ (' + B5 + ' Absatz 4). Die eigene Leiter von zu Hause ist also ohne ausdrückliche Erlaubnis tabu; erlauben Sie sie, gehört sie auf die Liste und wird geprüft wie jede andere.',
    'Quellen: ' + I208 + ' (Abschnitte 1 und 5.1); ' + B5 + '.')),
  ('Zuerst die Frage: Muss es überhaupt eine Leiter sein?', p(
    'Bevor eine Leiter als hoch gelegener Arbeitsplatz oder als Zugang verwendet wird, ermitteln Sie in der Gefährdungsbeurteilung, „welches Arbeitsmittel für die auszuführende Arbeit geeignet und sicher ist“ (208-016, Abschnitt 2). Zu berücksichtigen sind Arbeitsmittel, Arbeitsverfahren und Arbeitsumgebung.',
    '<strong>Sicherere Alternativen</strong> nennt die DGUV ausdrücklich: Kleingerüste, fahrbare Arbeitsbühnen, Gerüste, Hubarbeitsbühnen, Arbeitsbühnen mit Gabelstapler, andere Arbeitsverfahren wie teleskopierbare Verlängerungen in der Gebäudereinigung, Arbeitspodeste. Für den Zugang: Personenaufzüge, Rampen und Laufstege, Treppen, Treppentürme, Steigleitern.',
    '<strong>Wann die Leiter trotzdem in Frage kommt.</strong> Bei baulichen Gegebenheiten, die Sie nicht ändern können: enge Treppenhäuser und Wendeltreppen, enge Räume wie Toiletten oder Haustechnikräume, enge Regalgänge, beengte Zugänge zu Dächern, Stellen, an die Fahrgerüst oder Hubarbeitsbühne wegen Stufen, Absätzen oder Untergrund nicht herankommen.',
    '<strong>Die richtige Leiter auswählen.</strong> Die DGUV nennt als Kriterien unter anderem Arbeitsaufgabe, Traglast, Leiterlänge, Verwendung als Arbeitsplatz oder Aufstieg, Werkzeug und Material, Standfläche und zusätzliche Gefährdungen wie elektrische Anlagen, Explosionsgefahr, Absturzkanten oder Krane. Seit dem 1. Januar 2018 gibt es zwei Leiterklassen, für den beruflichen und den nicht beruflichen Gebrauch. Die DGUV empfiehlt Leitern nach den geltenden Normen, etwa DIN EN 131, und rät von nicht normkonformen Leitern ab. GS-Zeichen oder DGUV Test Zeichen bedeuten, dass eine Baumusterprüfung stattgefunden hat.',
    '<strong>Genug Leitern bereitstellen.</strong> Die Zahl richtet sich nach Arbeitsaufgaben, Häufigkeit und Wegen. Ziel ist, dass niemand wegen langer Wege zu Stuhl, Kiste oder Regal greift (208-016, 3.2).',
    'Wie Sie die Gefährdungsbeurteilung insgesamt aufbauen, steht in ' + GGB + '.',
    'Quellen: ' + BA1 + '; ' + I208 + ' (Abschnitte 2 und 3).')),
  ('Die Leiter als Arbeitsplatz: Höhe und Dauer', p(
    'Die ' + I208 + ' zitiert die TRBS 2121 Teil 2: „Die Verwendung von Leitern als hoch gelegener Arbeitsplatz ist nur zulässig bis zu einer Standhöhe von 2 m und bei einer Standhöhe zwischen 2 m und 5 m, wenn nur zeitweilige Arbeiten ausgeführt werden“, wenn andere, sicherere Arbeitsmittel nicht verhältnismäßig sind und die Gefährdungsbeurteilung ergibt, dass die Arbeiten sicher durchgeführt werden können.'),
    ul(['<strong>Bis 2 m Standhöhe:</strong> zeitlich nicht begrenzt. Die Bedingungen aus Anhang 1 Nummer 3.1.4 (Verhältnismäßigkeit, Gefährdungsbeurteilung) gelten trotzdem.',
      '<strong>Zwischen 2 und 5 m:</strong> nur zeitweilige Arbeiten. Das sind nach der DGUV Tätigkeiten auf der Leiter, „die insgesamt nicht länger als 2 Stunden je Arbeitsschicht dauern“, etwa Wartung, Instandhaltung, Inspektion, Messen oder Montage.',
      '<strong>Über 5 m:</strong> Eine Leiter ist als Arbeitsplatz nicht zulässig. Nehmen Sie eine Hubarbeitsbühne oder ein Gerüst.',
      '<strong>In jeder Höhe:</strong> Tragbare Leitern dürfen als Arbeitsplatz nur verwendet werden, „wenn der Beschäftigte mit beiden Füßen auf einer Stufe oder Plattform steht und der Standplatz auf der Leiter nicht höher als 5 m über der Aufstellfläche liegt“. Auf Sprossen nur „in besonders begründeten Ausnahmefällen (z. B. Arbeiten in engen Schächten oder bei der Ernte im Obstbau)“, und die Gründe dokumentiert der Arbeitgeber in der Gefährdungsbeurteilung.']),
    p('<strong>Stufe oder Sprosse?</strong> Eine Stufe ist mindestens 80 mm breit, eine Sprosse mindestens 20 mm und weniger als 80 mm. Als Arbeitsplatz eignen sich Podest- und Plattformleitern, Stufenleitern und Sprossenleitern mit Einhängepodest oder Aufsetzstufen; Einhängepodeste und Aufsetzstufen sind laut DGUV aber „nur bedingt zu empfehlen“.',
      '<strong>Die zwei Stunden lassen sich nicht stückeln.</strong> Das Beispiel der DGUV: Eine Reparatur in über 2 m Höhe ist mit 8 Stunden veranschlagt, sie darf nicht von der Leiter aus gemacht werden. „Auch eine Aufteilung auf mehrere Tage mit jeweils 2 Stunden oder auf verschiedene Personen je 2 Stunden ist unzulässig, da dies eine Umgehung der 2-Stunden-Grenze bedeuten würde.“',
      '<strong>Wetter.</strong> Im Freien dürfen Arbeiten auf Leitern „nicht begonnen oder fortgesetzt werden, wenn witterungsbedingt, insbesondere durch starken oder böigen Wind, Vereisung oder Schneeglätte, die Möglichkeit besteht, dass Beschäftigte abstürzen oder durch herabfallende oder umfallende Teile verletzt werden“ (Anhang 1 Nummer 3.1.8).',
      'Quellen: ' + I208 + ' (Abschnitt 2); ' + BA1 + '.')),
  ('Die Leiter als Aufstieg', p(
    'Als Zugang zu einem hoch gelegenen Arbeitsplatz ist die Leiter nach der von der DGUV zitierten TRBS zulässig, „wenn der zu überwindende Höhenunterschied maximal 5 m beträgt“, sicherere Arbeitsmittel nicht verhältnismäßig sind und die Gefährdungsbeurteilung ergibt, dass Zugang und Abgang sicher sind. Wird die Leiter „sehr selten benutzt, darf der zu überbrückende Höhenunterschied auch mehr als 5 m betragen“.',
    '<strong>Ein Meter Überstand.</strong> „Leitern, die als Aufstieg verwendet werden, müssen so beschaffen sein, dass sie mindestens 1 m über die Austrittsstelle hinausragen, sofern nicht andere Vorrichtungen ein sicheres Festhalten erlauben.“ Die Verordnung selbst sagt „weit genug“ (Anhang 1 Nummer 3.3.3); den Meter nennt die DGUV.',
    '<strong>Keine neuen Absturzstellen.</strong> Die Leiter darf nicht neben einer offenen Öffnung, neben Geländern oder Absturzkanten im Verkehrsbereich oder auf nicht durchbruchsicheren Abdeckungen stehen.',
    '<strong>Bei Bauarbeiten</strong> sind Aufstiege nach ' + V38 + ' § 8 Absatz 7 grundsätzlich als Treppen oder Laufstege auszuführen. Tragbare Leitern als Verkehrsweg nur, wenn der Höhenunterschied nicht mehr als 5,00 m beträgt und der Aufstieg nur für kurzzeitige Bauarbeiten gebraucht wird, oder wenn die Arbeitsplätze in beengten Bereichen wie Schächten liegen und eine Treppe nicht eingebaut werden kann.',
    'Quellen: ' + I208 + ' (Abschnitt 2); ' + BA1 + '; ' + V38 + '.')),
  ('Bauarbeiten: DGUV Vorschrift 38', p(
    'Für Bauarbeiten gilt zusätzlich die Unfallverhütungsvorschrift ' + V38 + ' „Bauarbeiten“. Gelesen haben wir die Muster-Fassung der DGUV von November 2019; verbindlich ist die Fassung Ihrer Berufsgenossenschaft oder Unfallkasse. Bauarbeiten sind dort nicht nur Neubau, sondern nach § 2 Absatz 1 auch Instandhaltung, Umbau, Malerarbeiten, Reparatur, Reinigung und Wartung an baulichen Anlagen.'),
    ul(['<strong>§ 8 Absatz 7:</strong> Die Verwendung einer Leiter als Arbeitsplatz oder Verkehrsweg wird in der Gefährdungsbeurteilung „unter Berücksichtigung der Gefährdung, der Dauer der Verwendung und der vorhandenen baulichen Gegebenheiten begründet“. Sicherere Arbeitsmittel haben Vorrang.',
      '<strong>Arbeitsplatz:</strong> Standhöhe nicht mehr als 2,00 m; über 2,00 m bis 5,00 m nur zeitweilige Arbeiten; beide Füße auf Stufe oder Plattform. „Ein Arbeiten auf tragbaren Leitern mit Sprossen ist nur dann zulässig, wenn die Gefährdungsbeurteilung ergibt, dass kein anderes sichereres Arbeitsmittel verwendet werden kann.“',
      '<strong>§ 2 Absatz 3:</strong> Zeitweilige Bauarbeiten sind Arbeiten, „die einen Zeitraum von 2 Stunden je Arbeitsschicht nicht überschreiten“. Hier steht die Zwei-Stunden-Grenze also in einer Unfallverhütungsvorschrift selbst.']),
    p('Quellen: ' + V38 + ' (§ 2, § 8 Absatz 7).')),
  ('Sicher auf der Leiter: die Regeln für den Alltag', p(
    'Die ' + I208 + ' (Abschnitt 5) fasst zusammen, was Beschäftigte wissen müssen. Das Wichtigste:'),
    ul(['<strong>Festhalten.</strong> Dreipunkt-Methode: beide Hände und ein Fuß oder beide Füße und eine Hand haben gleichzeitig Kontakt mit der Leiter. Auf der Plattform einer Stufenstehleiter darf man sich an die Haltevorrichtung lehnen. Der Körperschwerpunkt bleibt zwischen den Holmen; seitliches Hinauslehnen ist eine häufige Unfallursache.',
      '<strong>Höchstens 10 kg.</strong> „Das Gewicht des mitzuführenden Werkzeugs und Materials darf 10 kg nicht überschreiten.“ Werkzeugtaschen und Gürtel haben sich bewährt.',
      '<strong>Traglast.</strong> Nur mit der auf der Leiter angegebenen maximalen Belastung, „in der Regel 150 kg“, und nur von einer Person betreten. Geschlossene Schuhe; offene Schuhe ohne Fersenriemen sind ungeeignet.',
      '<strong>Untergrund.</strong> Eben, tragfähig, unverschiebbar, rutschhemmend. Kisten, einzelne Ziegel, Steinstapel, Tische und lose Unterlagen sind ungeeignet. Nicht hinter Türen, nicht auf Gerüsten oder fahrbaren Arbeitsbühnen.',
      '<strong>Keine zusätzlichen Gefahren.</strong> Keine heißen oder ätzenden Flüssigkeiten, keine Geräte mit erheblicher Krafteinwirkung wie Bohrhämmer, keine seitlichen Belastungen wie seitliches Bohren in feste Werkstoffe. Nicht bei Wind, Eis oder Schnee, nicht mit verschmutzter Leiter.',
      '<strong>Strom.</strong> Leiter nicht verwenden, wenn Risiken durch elektrischen Strom bestehen; bei unvermeidbaren Arbeiten unter Spannung oder in der Nähe aktiver Teile nichtleitende Leitern.',
      '<strong>Anlegeleitern:</strong> Leitern mit Stufen im Winkel von 60 bis 70 Grad zur Waagerechten anlegen, Leitern mit Sprossen von 65 bis 75 Grad. „Zu flaches Anlegen kann zum Wegrutschen, zu steiles Anlegen zum Umkippen führen.“ Bei Anlege- und Schiebeleitern dürfen die obersten drei Stufen oder Sprossen nicht betreten werden, bei der Mehrzweckleiter in Stellung „Stehleiter mit aufgesetzter Schiebeleiter“ die oberen vier Stufen des Schiebeleiterteils nicht. Nur an sichere Flächen anlegen, nicht an Glasscheiben, Masten, Stangen oder unverschlossene Türen.',
      '<strong>Stehleitern und Podestleitern:</strong> nur mit vollständig gespannten Spreizsicherungen; ohne Haltevorrichtung nur bis zur drittobersten Stufe; nicht als Anlegeleiter benutzen; nicht von ihnen auf hoch gelegene Arbeitsplätze übersteigen.',
      '<strong>Tritte</strong> haben in der Regel bis zu vier Stufen und eine Standhöhe von höchstens 1 m. Hier dürfen die oberste Stufe oder die Plattform betreten werden.',
      '<strong>Transport und Lagerung:</strong> schwere Leitern zu zweit tragen oder Transportrollen nutzen, auf dem Fahrzeug sichern, geschützt vor Witterung, Feuchtigkeit, Säuren und Laugen lagern.']),
    p('Quellen: ' + I208 + ' (Abschnitte 3.1, 5.2 bis 5.4).')),
  ('Wann und wie oft geprüft wird', p(
    'Bei Leitern gibt es drei Ebenen:'),
    ol(['<strong>Vor jeder Benutzung</strong> sieht sich die benutzende Person die Leiter an (' + B4 + ' Absatz 5 Satz 3). „Vor jeder Verwendung müssen Leitern und Tritte visuell auf Schäden kontrolliert werden. Bei Auffälligkeiten dürfen diese Aufstiege bis zur Klärung durch eine zur Prüfung befähigte Person oder vom Unternehmer zur Prüfung benannte Person nicht verwendet werden.“ Mängel werden der oder dem Vorgesetzten gemeldet.',
      '<strong>Wiederkehrend</strong> lassen Sie Leitern und Tritte von einer zur Prüfung befähigten Person prüfen, als Sicht- und Funktionsprüfung (' + B14 + ' Absatz 2; 208-016, Abschnitt 6).',
      '<strong>Nach einer Reparatur</strong>, die die Sicherheit beeinträchtigen kann, und nach außergewöhnlichen Ereignissen wie einem Unfall wird vor der nächsten Verwendung geprüft (' + B14 + ' Absatz 3; „Auch Instandsetzungsarbeiten können solche Maßnahmen sein“, ' + B2 + ' Absatz 9).']),
    p('<strong>Die Frist.</strong> Eine feste Zahl steht weder in der Verordnung noch in der DGUV Information. Die DGUV schreibt: „Die Zeitabstände für die Prüfung richten sich nach den Betriebsverhältnissen, insbesondere nach der Nutzungshäufigkeit, der Beanspruchung bei der Verwendung sowie der Häufigkeit und Schwere festgestellter Mängel bei vorangegangenen Prüfungen. Eine mindestens jährliche Prüfung wird empfohlen.“ Die Frist legen Sie fest und schreiben sie in die Gefährdungsbeurteilung (' + B3 + ' Absatz 6 und 8). Zeigt eine Prüfung, dass eine Leiter nicht bis zur nächsten Prüfung sicher bleibt, wird die Frist neu festgelegt (' + B14 + ' Absatz 2).',
      '<strong>Keine zwei Monate Spielraum.</strong> Die Regeln zum Fälligkeitstermin nach Monat und Jahr und die Nachfrist von zwei Monaten in ' + B14 + ' Absatz 5 gelten ausdrücklich nur für Arbeitsmittel nach Anhang 2 Abschnitt 2 bis 4 und Anhang 3, also etwa Aufzüge, Druckanlagen und Krane. Für Leitern gilt die Frist, die Sie festgelegt haben. Notieren Sie trotzdem Monat und Jahr der nächsten Prüfung; das Kontrollblatt der DGUV sieht genau das vor.',
      'Mehr zu Fristen und Aufzeichnungen bei allen Arbeitsmitteln in ' + GPA + '.',
      'Quellen: ' + I208 + ' (Abschnitte 5.1 und 6); ' + B2 + '; ' + B3 + '; ' + B4 + '; ' + B14 + '.')),
  ('Was bei der Prüfung angesehen wird', p(
    'Besonders zu achten ist laut DGUV auf Verschleiß, Verformung und Zerstörung von Bauteilen, fehlende Bauteile und die Funktion der Verbindungselemente. Das Kontrollblatt im Anhang 2 der ' + I208 + ' listet 14 Punkte. Geprüft wird, dass'),
    ol(['Holme oder Schenkel nicht verbogen, gekrümmt, verdreht, verbeult, gerissen, korrodiert oder verrottet sind,',
      'Holme oder Schenkel um die Fixierpunkte für andere Teile in gutem Zustand sind,',
      'Befestigungen wie Nieten, Schrauben und Bolzen nicht fehlen, nicht lose und nicht korrodiert sind,',
      'Sprossen oder Stufen nicht fehlen und nicht lose, stark abgenutzt, korrodiert oder beschädigt sind,',
      'Gelenke zwischen Vorder- und Rückseite nicht beschädigt, lose oder korrodiert sind,',
      'Spreizsicherungen, hintere Querstrebe und Eckaussteifungen vorhanden und unbeschädigt sind,',
      'Sprossenhaken vorhanden und unbeschädigt sind und sich richtig einhaken lassen,',
      'Führungsbügel vorhanden und unbeschädigt sind und richtig in den Holm greifen,',
      'Leiterfüße, Fußkappen und Rollen vorhanden und nicht lose, stark abgenutzt oder beschädigt sind,',
      'die ganze Leiter frei von Schmutz, Farbe, Öl oder Fett ist,',
      'Verriegelungsschnapper, falls vorhanden, unbeschädigt sind und funktionieren,',
      'an der Plattform, falls vorhanden, keine Teile fehlen und sie nicht beschädigt ist,',
      'die Sicherheitskennzeichnung gut lesbar und vollständig ist,',
      'vorhandenes Zubehör vollständig ist und sicher befestigt werden kann.']),
    p('Das Ergebnis wird angekreuzt: „Leiter/Tritt i.O. und verwendungsfähig“, „Reparatur notwendig“ oder „Leiter/Tritt sofort aussondern“, dazu Bemerkungen, nächste Prüfung (Monat/Jahr), Datum und Unterschrift. Im Kopf stehen Inventarnummer, Standort, Zahl der Sprossen oder Stufen, Hersteller, Typ, Anschaffungsdatum, Name der beauftragten oder befähigten Person, Aufstiegsart und Werkstoff. Das Blatt hat Spalten für sechs Prüfungen.',
      'Quellen: ' + I208 + ' (Abschnitt 6 und Anhang 2).')),
  ('Reparieren oder aussondern', ul([
    '<strong>Kleine Reparaturen</strong> dürfen „Personen mit ausreichenden handwerklichen Kenntnissen und Fertigkeiten“ machen, zum Beispiel Leiterfüße tauschen, die Leiter bei beschädigten Holmenden kürzen oder einschraubbare Sprossen ersetzen.',
    '<strong>Verboten:</strong> „das Anlegen von Bandagen um gebrochene Leiterholme“. Sprossen und Stufen nur durch gleichartige ersetzen. Holzleitern nur mit durchscheinenden Lacken oder Lasuren behandeln, damit Schäden sichtbar bleiben.',
    '<strong>Größere Reparaturen</strong> wie Einbördeln von Sprossen oder Schweißarbeiten „sollten von Fachbetrieben oder dem Hersteller“ gemacht werden.',
    '<strong>Danach prüfen.</strong> Nach einer Reparatur, die die Sicherheit beeinträchtigen kann, prüft eine befähigte Person die Leiter, bevor sie wieder benutzt wird.',
    '<strong>Aussondern.</strong> Schadhafte Leitern und Tritte werden der Verwendung entzogen und so aufbewahrt, „dass die Weiterverwendung bis zur sachgerechten Instandsetzung bzw. Entsorgung nicht möglich ist“. Ein Zettel an der Leiter im Fahrzeug reicht dafür nicht.']),
    p('Quellen: ' + I208 + ' (Abschnitte 6 und 7); ' + B5 + '.')),
  ('Ein durchgerechnetes Beispiel: Haustechnik mit sieben Beschäftigten', p(
    'Dieses Beispiel ist erfunden, Zeiten und Gewichte sind Übungszahlen. Ein Elektro- und SHK-Betrieb mit sieben Beschäftigten hat 13 Aufstiege: 5 Stufenstehleitern, 3 Stufen-Anlegeleitern, 1 Mehrzweckleiter und 4 Tritte (5 + 3 + 1 + 4 = 13). Jeder bekommt eine Inventarnummer.',
    '<strong>Wie oft prüfen?</strong> Der Betrieb legt 12 Monate fest und begründet das in der Gefährdungsbeurteilung mit Nutzung und Beanspruchung: 13 Prüfungen im Jahr. Zeigt die erste Runde viele Mängel, verkürzt er auf 6 Monate: 2 × 13 = 26 Prüfungen im Jahr. Das DGUV-Kontrollblatt hat Spalten für sechs Prüfungen, bei jährlicher Prüfung also Platz für sechs Jahre, bei halbjährlicher für drei.',
    '<strong>Aufgabe A: drei Leuchten in einem engen Treppenhaus, Standhöhe 2,5 m.</strong> Je 35 Minuten: 3 × 35 = 105 Minuten. Das liegt unter der Grenze von 2 Stunden, also 120 Minuten. Zulässig, aber nur von einer Stufen- oder Plattformleiter aus, mit beiden Füßen auf Stufe oder Plattform, und nur weil ein Fahrgerüst im engen Treppenhaus nicht aufgestellt werden kann. Das steht so in der Gefährdungsbeurteilung.',
    '<strong>Aufgabe B: vier Leuchten am selben Ort.</strong> 4 × 35 = 140 Minuten, also mehr als 120. Nicht von der Leiter. Die Arbeit auf zwei Monteure zu je 70 Minuten zu verteilen, wäre nach der DGUV eine unzulässige Umgehung. Der Betrieb nimmt eine fahrbare Arbeitsbühne.',
    '<strong>Aufgabe C: Reparatur an einer Anlage in 3 m Höhe, 8 Stunden.</strong> 8 × 60 = 480 Minuten, das Vierfache von 120. Nicht von der Leiter, wie im Beispiel der DGUV.',
    '<strong>Anlegewinkel.</strong> Die Stufen-Anlegeleiter ist 6,0 m lang. Bei 60 Grad steht der Fuß 6,0 × cos 60° = 3,00 m von der Wand, bei 70 Grad 6,0 × cos 70° = 2,05 m. Die Leiter liegt dann in 5,20 m bis 5,64 m Höhe an. Das ist vereinfachte Geometrie; in der Praxis hilft die Ellbogenmethode, die die DGUV abbildet.',
    '<strong>Oberste Stufen.</strong> Die Anlegeleiter hat 12 Stufen, die obersten drei sind tabu: 12 − 3 = 9 Stufen sind nutzbar. Die Stehleiter ohne Haltevorrichtung hat 8 Stufen; höchste Standstufe ist die drittoberste, also die sechste (8 − 2 = 6).',
    '<strong>Gewicht.</strong> Ein Monteur mit 85 kg nimmt 8 kg Werkzeug mit: 93 kg, unter der Traglast von 150 kg, und 8 kg liegen unter der 10-kg-Grenze. Ein Kollege mit 80 kg will einen Heizkörper von 31 kg hochtragen: 111 kg liegen zwar unter der Traglast, aber 31 kg weit über 10 kg. Der Heizkörper wird angereicht oder mit einem Seil hochgezogen.',
    '<strong>Befund bei der Prüfung.</strong> Eine Stehleiter hat eine lose Befestigung am Spreizer, ein Tritt eine gebrochene Stufe. Der Tritt wird ausgesondert und weggeschlossen. Die Stehleiter repariert ein Monteur (kleine Reparatur), danach prüft die befähigte Person sie erneut, bevor sie wieder ins Fahrzeug kommt. Im Protokoll stehen Art, Umfang, Ergebnis, Name und Unterschrift.',
    'Quellen: ' + I208 + ' (Abschnitte 2, 5, 6, 7 und Anhang 2); ' + B14 + '.')),
  ('Wer prüfen darf', p(
    '<strong>Eine zur Prüfung befähigte Person.</strong> Das ist nach ' + B2 + ' Absatz 6 jemand, der durch Berufsausbildung, Berufserfahrung und zeitnahe berufliche Tätigkeit die nötigen Kenntnisse hat. Welche Voraussetzungen das für Ihre Leitern konkret sind, legen Sie selbst fest (' + B3 + ' Absatz 6). Die DGUV schreibt dazu: „Der Unternehmer hat die notwendigen Voraussetzungen zu ermitteln und festzulegen, welche die Person erfüllen muss, die mit der Prüfung von Leitern zu beauftragen ist“, und verweist für die Qualifikation auf TRBS 1201 und TRBS 1203.',
    '<strong>Eigene Beschäftigte</strong> können prüfen, wenn sie die festgelegten Voraussetzungen erfüllen und beauftragt sind. Bei der Prüfung sind sie nicht an fachliche Weisungen gebunden und dürfen wegen ihrer Prüftätigkeit nicht benachteiligt werden (' + B14 + ' Absatz 6). Alternativ beauftragen Sie einen Prüfdienst.',
    '<strong>Die Kontrolle vor der Benutzung</strong> macht jede Person, die die Leiter benutzt. Sie ersetzt die wiederkehrende Prüfung nicht.',
    '<strong>Wer die Gefährdungsbeurteilung macht</strong>, muss fachkundig sein; fehlt Ihnen das Wissen, lassen Sie sich beraten (' + B3 + ' Absatz 3).',
    'Quellen: ' + B2 + '; ' + B3 + '; ' + B14 + '; ' + I208 + ' (Abschnitt 6).')),
  ('Kleinbetriebe', ul([
    '<strong>Keine Ausnahme.</strong> Gefährdungsbeurteilung, Prüfung und Unterweisung hängen nicht von der Betriebsgröße ab.',
    '<strong>Vereinfachte Vorgehensweise.</strong> Nach ' + B7 + ' können Sie auf weitere Maßnahmen nach §§ 8 und 9 verzichten, wenn die Leitern den Marktvorschriften entsprechen, nur bestimmungsgemäß nach Herstellerangaben verwendet werden und keine zusätzlichen Gefährdungen auftreten. Bedingung ist aber, dass die Prüfungen nach § 14 durchgeführt werden. Die Prüfung entfällt also nicht.',
    '<strong>Wenig Aufwand.</strong> Nummern auf die Leitern, eine Liste, das Kontrollblatt der DGUV als Vorlage. Den Prüfer kann ein geeigneter eigener Beschäftigter stellen.',
    '<strong>Fahrzeuge.</strong> Wird eine Leiter an wechselnden Orten eingesetzt, muss am Einsatzort ein Nachweis über die letzte Prüfung vorliegen (' + B14 + ' Absatz 7). Bei Monteuren heißt das: Nachweis im Fahrzeug oder abrufbar.',
    '<strong>Gemietete oder geliehene Leitern</strong> müssen genauso sicher sein (' + B5 + ' Absatz 2). Sehen Sie sie bei Übernahme an. Wer bei Mietleitern die wiederkehrende Prüfung schuldet, regeln die gelesenen Texte nicht ausdrücklich; klären Sie das mit dem Verleiher.']),
    p('Quellen: ' + B5 + '; ' + B7 + '; ' + B14 + '.')),
  ('Wer kontrolliert', p(
    'Zwei Stellen dürfen kommen:'),
    ul(['<strong>Die Arbeitsschutzbehörde Ihres Landes</strong>, je nach Land Gewerbeaufsicht oder Amt für Arbeitsschutz. Die Überwachung des Arbeitsschutzes ist „staatliche Aufgabe“ (' + A21 + '); dazu gehört die Betriebssicherheitsverordnung.',
      '<strong>Ihre Berufsgenossenschaft oder Unfallkasse.</strong> Sie überwacht die Unfallverhütung und berät (' + S17 + ') und ist Bußgeldbehörde für ihre Unfallverhütungsvorschriften, bei Bauarbeiten etwa die DGUV Vorschrift 38 (' + S210 + ').']),
    p('Was dort gefragt werden kann, ergibt sich aus den Pflichten:'),
    ol(['Gibt es eine Gefährdungsbeurteilung, die begründet, wo Leitern verwendet werden?',
      'Werden Leitern als Arbeitsplatz nur bis 2 m oder zeitweilig bis 5 m benutzt, mit beiden Füßen auf Stufe oder Plattform?',
      'Sind die Leitern für die Aufgabe geeignet?',
      'Sind Art, Umfang und Fristen der Prüfung und die Voraussetzungen der Prüfperson festgelegt?',
      'Gibt es Aufzeichnungen mit Art, Umfang, Ergebnis, Name und Unterschrift?',
      'Liegt bei Leitern im Fahrzeug oder auf der Baustelle ein Nachweis der letzten Prüfung vor?',
      'Sind beschädigte Leitern im Einsatz, etwa mit losen Sprossen, fehlenden Füßen oder bandagierten Holmen?',
      'Sind die Beschäftigten unterwiesen, und wissen sie, wem sie Mängel melden?']),
    p('Quellen: ' + A21 + '; ' + S17 + '; ' + S210 + '.')),
  ('Bußgelder und Strafen', p(
    'Die Texte nennen Höchstbeträge, keine festen Sätze. Ordnungswidrig im Sinne des Arbeitsschutzgesetzes handelt nach ' + B22 + ' Absatz 1, wer vorsätzlich oder fahrlässig unter anderem'),
    ul(['eine Gefährdung nicht, nicht richtig oder nicht rechtzeitig beurteilt (Nummer 1),',
      'ein Arbeitsmittel ohne Gefährdungsbeurteilung und Schutzmaßnahmen verwendet (Nummer 7),',
      'nicht dafür sorgt, dass prüfpflichtige Arbeitsmittel nur verwendet werden, „wenn diese Prüfungen durchgeführt und dokumentiert wurden“ (Nummer 8),',
      'ein Arbeitsmittel mit Mängeln verwenden lässt (Nummer 9),',
      'nicht dafür sorgt, dass Beschäftigte nur gestellte oder ausdrücklich erlaubte Arbeitsmittel verwenden (Nummer 10),',
      'Beschäftigte vor der ersten Verwendung nicht oder nicht richtig unterweist (Nummer 26),',
      'eine außerordentliche Prüfung unterlässt (Nummer 29), ein Prüfergebnis nicht aufzeichnet und aufbewahrt (Nummer 30) oder die Aufzeichnung ohne die Mindestangaben führt (Nummer 31).']),
    p('<strong>Rahmen:</strong> bis zu 5.000 Euro (' + A25 + ' Absatz 2), bei Fahrlässigkeit höchstens die Hälfte (' + O17 + ' Absatz 2). Wer einer vollziehbaren Anordnung der Behörde nicht folgt, riskiert bis zu 30.000 Euro (' + A25 + ').',
      '<strong>Überfällige Prüfung.</strong> Die überschrittene Frist selbst ist in § 22 nicht als eigener Tatbestand genannt. Wer eine Leiter weiter benutzen lässt, deren Prüfung nicht durchgeführt und dokumentiert ist, fällt aber nach dem Wortlaut unter Nummer 8. Die Nummer 28 („nicht prüfen lässt“) betrifft dagegen nur montageabhängige Arbeitsmittel und solche nach Anhang 3, nicht Leitern.',
      '<strong>Bauarbeiten.</strong> Nach § 12 der Muster-DGUV Vorschrift 38 sind Verstöße gegen § 8 Absatz 7 Satz 3 (Leiter als Arbeitsplatz nur bis 2,00 m oder zeitweilig bis 5,00 m), Satz 8 (Aufstiege als Treppen oder Laufstege) und Satz 9 (Leitern als Verkehrsweg nur in den genannten Fällen) Ordnungswidrigkeiten; Geldbuße bis zu 10.000 Euro (' + S209 + ' Absatz 3). Prüfen Sie in der Fassung Ihrer Berufsgenossenschaft, ob die Liste gleich ist.',
      '<strong>Straftat:</strong> Wer durch einen vorsätzlichen Verstoß nach § 22 Absatz 1 Leben oder Gesundheit eines Beschäftigten gefährdet, macht sich strafbar (' + B23 + ' Absatz 1, ' + A26 + ' Nummer 2): Freiheitsstrafe bis zu einem Jahr oder Geldstrafe.',
      'Die einzelnen Leiterregeln aus Anhang 1 Nummer 3.3 stehen in § 22 nicht als eigene Tatbestände; sie wirken über die Gefährdungsbeurteilung und die genannten Nummern. Wie hoch ein Bußgeld im Einzelfall ausfällt und welche Folgen ein Sturz für Haftung und Versicherung hat, regeln diese Texte nicht.',
      'Quellen: ' + B22 + '; ' + B23 + '; ' + A25 + '; ' + A26 + '; ' + O17 + '; ' + V38 + '; ' + S209 + '.')),
  ('Aufbewahrung', p(
    'Das Ergebnis jeder Prüfung wird aufgezeichnet und „mindestens bis zur nächsten Prüfung aufbewahrt“ (' + B14 + ' Absatz 7). Mindestens enthalten sein müssen Art der Prüfung, Prüfumfang, Ergebnis sowie Name und Unterschrift der zur Prüfung befähigten Person; „bei ausschließlich elektronisch übermittelten Dokumenten elektronische Signatur“. Aufzeichnungen dürfen elektronisch aufbewahrt werden.',
    'Die Unterweisung halten Sie mit Datum und Namen der Unterwiesenen schriftlich fest (' + B12 + ' Absatz 1). Die Gefährdungsbeurteilung dokumentieren Sie vor der ersten Verwendung, mit Art, Umfang und Fristen der Prüfungen (' + B3 + ' Absatz 8).',
    'Eine längere Frist in Jahren nennen die Texte für Leitern nicht. Die DGUV empfiehlt, die Kontrollblätter zu einem Kontrollbuch zusammenzufassen. Alte Blätter aufzuheben, lohnt sich: Sie zeigen, wie sich eine Leiter entwickelt, und begründen Ihre Frist.',
    'Quellen: ' + B3 + '; ' + B12 + '; ' + B14 + '; ' + I208 + ' (Abschnitt 6).')),
  ('Häufige Fehler', ol([
    'Keine Gefährdungsbeurteilung für Leitern; die Leiter wird benutzt, weil sie gerade da ist.',
    'Die Zwei-Stunden-Grenze wird umgangen, indem eine längere Arbeit auf Tage oder Personen verteilt wird.',
    'Von einer Sprossenleiter aus gearbeitet, ohne dokumentierten Ausnahmegrund.',
    'Über 5 m Standhöhe auf der Leiter gearbeitet.',
    'Die obersten Stufen betreten: die oberen drei der Anlegeleiter, über die drittoberste der Stehleiter hinaus.',
    'Falscher Anlegewinkel: zu flach rutscht weg, zu steil kippt um.',
    'Stehleiter als Anlegeleiter benutzt oder von der Stehleiter aufs Dach oder Gerüst übergestiegen.',
    'Gebrochener Holm mit Klebeband oder Bandage „repariert“.',
    'Niemand ist als Prüfperson bestimmt, oder die Voraussetzungen sind nicht festgelegt.',
    'Geprüft, aber nichts aufgeschrieben, oder das Protokoll hat keine Unterschrift.',
    'Die beschädigte Leiter bleibt im Fahrzeug und wird weiter benutzt.',
    'Schweres Material auf der Leiter getragen, über 10 kg.',
    'Leiter auf Kiste, Tisch oder losen Unterlagen aufgestellt.',
    'Bei Wind, Eis oder Schnee weitergearbeitet.',
    'Mit einer leitfähigen Leiter in der Nähe aktiver elektrischer Teile gearbeitet.',
    'Die Unterweisung vergessen, oder sie wurde nicht festgehalten.']),
    p('Quellen: ' + I208 + '; ' + B14 + '.')),
  ('Form und Vorlage', p(
    'Ein Formular schreiben weder die Betriebssicherheitsverordnung noch die DGUV vor. Die DGUV schreibt nur, die systematische Prüfung „lässt sich z. B. mit Hilfe einer Checkliste (Anhang 2) durchführen“. Kontrollbuch, Tabelle oder digitale Prüfung sind möglich, solange die Angaben nach ' + B14 + ' Absatz 7 enthalten sind. Das Kontrollblatt aus Anhang 2 der ' + I208 + ' ist eine gute Vorlage für die Prüfung jeder einzelnen Leiter.',
    'Für den Rundgang im Betrieb, also die Kontrolle der Organisation zwischen den Prüfungen, nehmen Sie die Checkliste unten.',
    'Quellen: ' + I208 + ' (Abschnitt 6 und Anhang 2); ' + B14 + '.')),
  ('Die Checkliste für den Rundgang', p('Diese Fragen gehen Sie beim Rundgang durch Lager, Werkstatt, Technikräume und Fahrzeuge durch. Bei jeder Ja/Nein-Frage ist Ja die gute Antwort. Wählen Sie N/A, wenn eine Frage für Sie nicht gilt.'),
    p('<strong>Bestand</strong>'),
    ol(['Welcher Bereich oder welches Fahrzeug wird gerade begangen?', 'Hat jede Leiter und jeder Tritt hier eine Inventarnummer?', 'Steht jeder Aufstieg, den Sie hier sehen, auf der Liste, auch Miet- oder Leihleitern und erlaubte Privatleitern?', 'Gibt es genug geeignete Aufstiege, so dass niemand auf Stühle, Kisten oder Regale steigt?', 'Foto der Leiter mit Inventarnummer'], 1),
    p('<strong>Prüfstatus</strong>'),
    ol(['Ist erkennbar, wann jede Leiter zuletzt geprüft wurde und wann die nächste Prüfung fällig ist?', 'Ist bei einer Leiter der Termin überschritten? Bei welcher?', 'Liegt für Leitern in Fahrzeugen und auf Baustellen ein Nachweis der letzten Prüfung vor?', 'Wurden reparierte Leitern geprüft, bevor sie wieder benutzt wurden?'], 6),
    p('<strong>Zustand</strong>'),
    ol(['Sind Holme und Schenkel gerade, ohne Risse, Beulen oder Korrosion?', 'Sind alle Sprossen und Stufen fest und unbeschädigt?', 'Sind Leiterfüße und Fußkappen vollständig und nicht abgenutzt?', 'Funktionieren Spreizsicherungen, Gelenke und Verriegelungen?', 'Ist die Sicherheitskennzeichnung lesbar?', 'Ist die Leiter frei von Farbe, Öl und Schmutz?', 'Foto eines Mangels'], 10),
    p('<strong>Verwendung und Organisation</strong>'),
    ol(['Sind beschädigte Leitern gekennzeichnet und so weggeschlossen, dass niemand sie benutzt?', 'Werden Leitern als Arbeitsplatz nur bis 2 m Standhöhe oder zeitweilig bis 5 m benutzt, mit beiden Füßen auf Stufe oder Plattform?', 'Werden Leitern sicher gelagert und auf Fahrzeugen gesichert transportiert?', 'Sehen sich die Beschäftigten die Leiter vor der Benutzung an, und wissen sie, wem sie Mängel melden?', 'Sind die Beschäftigten im letzten Jahr unterwiesen worden, mit Nachweis?', 'Stehen Leiterverwendung, Prüffrist und Prüfperson in der Gefährdungsbeurteilung?', 'Was ist nach diesem Rundgang zu erledigen, von wem und bis wann?'], 17),
    p('Quellen: ' + I208 + '; ' + B4 + '; ' + B12 + '; ' + B14 + '.')),
  ('Verwandte Regeln', ul([
    '<strong>Prüfung von Arbeitsmitteln:</strong> Fristen, befähigte Person und Aufzeichnungen für alle Arbeitsmittel, ausführlich in ' + GPA + '.',
    '<strong>Gefährdungsbeurteilung.</strong> Dort wird die Verwendung von Leitern begründet: ' + GGB + '.',
    '<strong>Unterweisung</strong> vor der ersten Verwendung und mindestens jährlich: ' + GUW + '.',
    '<strong>Erste Hilfe und Rettung nach einem Sturz</strong> (' + gii('betrsichv_2015/__11.html', 'BetrSichV § 11') + ' Absatz 2): ' + GEH + '.',
    '<strong>Elektrische Gefährdungen:</strong> nichtleitende Leitern bei Arbeiten in der Nähe aktiver Teile; zur Prüfung elektrischer Anlagen ' + GV3 + '.',
    '<strong>Gerüste und Absturzsicherungen:</strong> ' + BA1 + ' Nummer 3.1.5 und 3.2.',
    '<strong>Bauarbeiten:</strong> ' + V38 + ' in der Fassung Ihrer Berufsgenossenschaft.']),
    p('Quellen: ' + BA1 + '; ' + B3 + '; ' + B12 + '; ' + B14 + '; ' + V38 + '.')),
  ('Den Rundgang mit dem Telefon und Quickler machen', p(
    'Lästig ist bei Leitern selten die Prüfung selbst, sondern alles drumherum: wissen, welche Leiter in welchem Fahrzeug steckt, sehen, wo der Termin überschritten ist, beschädigte Leitern festhalten und hinterher alles abtippen. Mit Quickler gehen Sie mit dem Telefon durch Lager, Werkstatt oder Fahrzeug und beantworten die Fragen der Checkliste per WhatsApp oder Telegram, als Sprachnachricht, Text oder Foto von Inventarnummer, Kennzeichnung oder Schaden. Quickler schreibt daraus das Protokoll in Ihrem eigenen Format, als PDF oder Word. Mängel landen auf der Liste Zu erledigen, mit Foto.',
    'Was nicht gesagt wurde, erfindet Quickler nicht. Wer den Rundgang macht, braucht keine neue App. Jede Änderung, die Sie im Protokoll machen, steht auch in den Downloads.',
    'Quickler ersetzt nicht die zur Prüfung befähigte Person und nicht die Fachkraft für Arbeitssicherheit, die Sie berät. Achten Sie darauf, dass jedes Prüfprotokoll die Angaben aus § 14 Absatz 7 enthält, auch Name und Unterschrift der Prüfperson.',
    PRICE)),
  ('Was Quickler nicht tut', p(
    'Quickler entscheidet nicht, ob eine Leiter sicher ist, legt keine Prüffristen fest und beurteilt nicht, ob eine Arbeit von der Leiter aus gemacht werden darf. Das bleibt bei der Prüfperson und bei Ihnen als Unternehmer. Quickler erspart Ihnen, aufzuschreiben, was Sie beim Rundgang schon gesagt und fotografiert haben, und zeigt Ihnen, was noch zu erledigen ist.')),
 ],
 faq=[
  ('Muss ich meine Leitern prüfen lassen?', 'Ja. Leitern und Tritte sind Arbeitsmittel, die wiederkehrend von einer zur Prüfung befähigten Person geprüft werden, als Sicht- und Funktionsprüfung. Art, Umfang und Fristen legen Sie in der Gefährdungsbeurteilung fest (§ 3 Absatz 6 und § 14 Absatz 2 BetrSichV, DGUV Information 208-016, Abschnitt 6).'),
  ('Wie oft müssen Leitern geprüft werden?', 'Eine gesetzliche Zahl gibt es nicht. Die DGUV empfiehlt mindestens einmal im Jahr. Die Frist richtet sich nach Nutzungshäufigkeit, Beanspruchung und den Mängeln früherer Prüfungen; bei viel Gebrauch oder vielen Mängeln kürzer.'),
  ('Gibt es zwei Monate Spielraum, wenn die Prüfung knapp verpasst ist?', 'Nein. Die Zwei-Monats-Regel in § 14 Absatz 5 BetrSichV gilt nur für Arbeitsmittel nach Anhang 2 Abschnitt 2 bis 4 und Anhang 3, etwa Aufzüge, Druckanlagen und Krane, nicht für Leitern.'),
  ('Wer darf Leitern prüfen?', 'Eine zur Prüfung befähigte Person: jemand mit passender Berufsausbildung, Berufserfahrung und zeitnaher Tätigkeit (§ 2 Absatz 6 BetrSichV). Welche Voraussetzungen sie erfüllen muss, legen Sie fest. Die DGUV verweist dazu auf TRBS 1201 und 1203.'),
  ('Darf ein eigener Mitarbeiter die Leitern prüfen?', 'Ja, wenn er die von Ihnen festgelegten Voraussetzungen erfüllt und beauftragt ist. Bei der Prüfung ist er an keine fachlichen Weisungen gebunden und darf wegen der Prüfung nicht benachteiligt werden (§ 14 Absatz 6 BetrSichV).'),
  ('Reicht die Kontrolle vor der Benutzung?', 'Nein. Sie ist zusätzlich Pflicht (§ 4 Absatz 5 BetrSichV), ersetzt aber nicht die wiederkehrende Prüfung durch die befähigte Person.'),
  ('Was muss im Prüfprotokoll stehen?', 'Mindestens Art der Prüfung, Prüfumfang, Ergebnis sowie Name und Unterschrift der Prüfperson; bei ausschließlich elektronisch übermittelten Dokumenten eine elektronische Signatur (§ 14 Absatz 7 BetrSichV). Das DGUV-Kontrollblatt sieht dazu Inventarnummer, 14 Prüfpunkte, Ergebnis und nächste Prüfung vor.'),
  ('Wie lange muss ich die Protokolle aufbewahren?', 'Mindestens bis zur nächsten Prüfung, auch elektronisch. Bei Leitern an wechselnden Einsatzorten muss vor Ort ein Nachweis der letzten Prüfung vorliegen (§ 14 Absatz 7 BetrSichV).'),
  ('Brauche ich eine Prüfplakette an jeder Leiter?', 'Vorgeschrieben ist sie nicht. Die DGUV empfiehlt, Leitern zu nummerieren und die Kontrollblätter in einem Kontrollbuch zu sammeln. Für Leitern in Fahrzeugen ist eine Plakette ein einfacher Weg, den Nachweis am Einsatzort zu haben.'),
  ('Bis zu welcher Höhe darf ich auf der Leiter arbeiten?', 'Als Arbeitsplatz bis 2 m Standhöhe ohne Zeitgrenze, zwischen 2 und 5 m nur zeitweilig, also höchstens 2 Stunden je Arbeitsschicht. Über 5 m ist die Leiter als Arbeitsplatz nicht zulässig. Immer gilt: andere Arbeitsmittel nicht verhältnismäßig, Gefährdungsbeurteilung, beide Füße auf Stufe oder Plattform.'),
  ('Was heißt „zeitweilige Arbeiten“?', 'Tätigkeiten auf der Leiter, die insgesamt nicht länger als 2 Stunden je Arbeitsschicht dauern, etwa Wartung, Inspektion, Messen oder Montage. Eine längere Arbeit auf mehrere Tage oder Personen zu verteilen, ist nach der DGUV eine unzulässige Umgehung.'),
  ('Darf ich auf einer Sprossenleiter arbeiten?', 'Nur in besonders begründeten Ausnahmefällen, etwa in engen Schächten, und die Gründe stehen in der Gefährdungsbeurteilung. Bei Bauarbeiten nur, wenn die Gefährdungsbeurteilung ergibt, dass kein anderes sichereres Arbeitsmittel verwendet werden kann (DGUV Vorschrift 38, § 8 Absatz 7).'),
  ('Wie weit muss die Leiter über den Austritt hinausragen?', 'Nach der DGUV mindestens 1 m, wenn keine anderen Vorrichtungen ein sicheres Festhalten erlauben. Die Verordnung selbst sagt „weit genug“ (Anhang 1 Nummer 3.3.3 BetrSichV).'),
  ('In welchem Winkel stelle ich die Anlegeleiter an?', 'Leitern mit Stufen in 60 bis 70 Grad zur Waagerechten, Leitern mit Sprossen in 65 bis 75 Grad. Zu flach rutscht die Leiter weg, zu steil kippt sie um.'),
  ('Bis zu welcher Stufe darf ich hochsteigen?', 'Bei Anlege- und Schiebeleitern bleiben die obersten drei Stufen oder Sprossen frei. Stehleitern ohne Haltevorrichtung nur bis zur drittobersten Stufe. Bei Tritten dürfen die oberste Stufe oder die Plattform betreten werden.'),
  ('Wie viel darf ich auf der Leiter mitnehmen?', 'Werkzeug und Material höchstens 10 kg, und die Gesamtlast nur bis zur angegebenen Traglast, in der Regel 150 kg. Schwereres wird angereicht oder hochgezogen.'),
  ('Darf ich auf der Leiter bohren?', 'Geräte mit erheblicher Krafteinwirkung wie Bohrhämmer sind tabu, ebenso Arbeiten mit seitlicher Belastung, etwa seitliches Bohren in feste Werkstoffe. Planen Sie dafür ein anderes Arbeitsmittel ein.'),
  ('Darf ich eine kaputte Leiter selbst reparieren?', 'Kleine Reparaturen wie neue Leiterfüße oder einschraubbare Sprossen dürfen handwerklich geübte Personen machen; größere wie Schweißarbeiten Fachbetrieb oder Hersteller. Bandagen um gebrochene Holme sind verboten. Danach prüft eine befähigte Person die Leiter.'),
  ('Was mache ich mit einer defekten Leiter?', 'Sofort aus dem Verkehr ziehen und so aufbewahren, dass sie bis zur Reparatur oder Entsorgung nicht mehr benutzt werden kann.'),
  ('Darf ein Mitarbeiter seine eigene Leiter mitbringen?', 'Nur wenn Sie das ausdrücklich erlauben (§ 5 Absatz 4 BetrSichV). Dann gehört sie auf die Liste und wird geprüft wie die Leitern des Betriebs.'),
  ('Welche Leiter ist die richtige?', 'Als Arbeitsplatz Podest-, Plattform- oder Stufenleitern oder Sprossenleitern mit Einhängepodest oder Aufsetzstufen. Achten Sie auf die Leiterklasse für den beruflichen Gebrauch, die Normen und ein GS- oder DGUV Test Zeichen.'),
  ('Wie oft muss ich zu Leitern unterweisen?', 'Vor der ersten Benutzung und dann mindestens einmal im Jahr, dazu bei besonderen Anlässen wie einem Unfall oder neuen Leiterbauarten. Datum und Namen halten Sie schriftlich fest (§ 12 BetrSichV).'),
  ('Gibt es Erleichterungen für kleine Betriebe?', 'Die Pflichten gelten unabhängig von der Größe. Die vereinfachte Vorgehensweise nach § 7 BetrSichV spart Maßnahmen nach §§ 8 und 9, aber nur, wenn die Prüfungen nach § 14 durchgeführt werden.'),
  ('Gilt das auch auf der Baustelle?', 'Ja, dort zusätzlich die DGUV Vorschrift 38 in der Fassung Ihrer Berufsgenossenschaft: Begründung in der Gefährdungsbeurteilung, Vorrang sichererer Arbeitsmittel, 2,00 m und zeitweilig bis 5,00 m, Aufstiege grundsätzlich als Treppen oder Laufstege.'),
  ('Was kostet ein Verstoß?', 'Bis 5.000 Euro für die in § 22 Absatz 1 BetrSichV genannten Verstöße, etwa eine mangelhafte Leiter in Gebrauch oder Leitern ohne dokumentierte Prüfung; bei Bauarbeiten bis 10.000 Euro nach DGUV Vorschrift 38 mit § 209 SGB VII. Wer vorsätzlich Leben oder Gesundheit gefährdet, macht sich strafbar.'),
  ('Kann ich den Rundgang mit WhatsApp oder Telegram machen?', 'Mit Quickler beantworten Sie die Fragen der Checkliste per WhatsApp oder Telegram, als Sprachnachricht, Text oder Foto, und bekommen das Protokoll in Ihrem eigenen Format als PDF oder Word. Die Prüfung durch die befähigte Person ersetzt das nicht.'),
  ('Was kostet Quickler?', PRICE),
 ])

# Das Problem / So löst Quickler das (17 Dec 2026)
solve(GUIDE,
 ptitle='Jede Leiter mit eigener Nummer, eigenem Zustand und eigener Prüfung',
 ptext='Leitern als hoch gelegene Arbeitsplätze sind „nur in solchen Fällen zulässig“, in denen ein sichereres Arbeitsmittel nicht verhältnismäßig ist und die Gefährdungsbeurteilung ergibt, dass sicher gearbeitet werden kann (Anhang 1 Nummer 3.1.4). Für die wiederkehrende Prüfung schreibt das Gesetz keine Zahl vor; die DGUV empfiehlt mindestens einmal im Jahr. Leitern in Fahrzeugen, im Lager und auf Baustellen werden von verschiedenen Personen benutzt, und jede braucht ihr eigenes Prüfergebnis.',
 stitle='Nummer, Zustand und Prüfdatum je Leiter und Tritt festhalten',
 s1='Bauen Sie den Check aus Ihrer Liste der Leitern und Tritte. Die Fragen je Leiter: Nummer, Standort oder Fahrzeug, Sichtkontrolle von Holmen, Sprossen und Füßen, Datum der letzten Prüfung durch die befähigte Person, Verwendung in der Gefährdungsbeurteilung begründet.',
 s2='Senden Sie den Check an die Person je Fahrzeug oder Lager und lassen Sie ihn sich an den Tagen wiederholen, die Sie wählen, zum Beispiel monatlich.',
 s3='Die Person fotografiert die Leiter mit ihrer Nummer und jeden Schaden und sagt per Sprachnachricht, ob sie benutzt wurde.',
 s4='Je Leiter stehen Nummer, Zustand und Prüfdatum mit Foto da, dazu wer es wann geschickt hat. Ein Schaden kommt nach Ihrer Regel mit einem Satz aus der Sprachnachricht auf die Liste zu erledigen, bis die Leiter repariert oder ausgesondert ist.',
 s5='Laden Sie die Leiterliste als Tabelle herunter oder teilen Sie den Link, den jeder ohne Login öffnen kann.',
 closing='Es prüft keine Leiter, beurteilt nicht, ob eine Leiter verwendet werden darf, und spricht nicht für die Berufsgenossenschaft.',
)
