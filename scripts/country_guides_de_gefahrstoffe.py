# German guide: Gefährdungsbeurteilung für Gefahrstoffe mit dem Sicherheitsdatenblatt (5 Dec 2026).
# Source notes: areas/website/country-notes/de-gefahrstoffe-sicherheitsdatenblatt.md, reviewed in de-l1-review-gefahrstoffe.md.
# Checked against GefStoffV (current text incl. Dec 2024 amendment), ChemG §§ 21, 26, 27, SGB VII § 17, REACH consolidated 23 June 2025.
from country_guides_de_common import base, PRICE, gl, il, gii, ol, ul, p, a, solve, solve

def gs(n, label): return gii(f'gefstoffv_2010/__{n}.html', label)
G2 = gs('2', 'GefStoffV § 2')
G5A = gs('5a', 'GefStoffV § 5a')
G6 = gs('6', 'GefStoffV § 6')
G7 = gs('7', 'GefStoffV § 7')
G8 = gs('8', 'GefStoffV § 8')
G9 = gs('9', 'GefStoffV § 9')
G10A = gs('10a', 'GefStoffV § 10a')
G14 = gs('14', 'GefStoffV § 14')
G19 = gs('19', 'GefStoffV § 19')
G22 = gs('22', 'GefStoffV § 22')
C21 = gii('chemg/__21.html', 'ChemG § 21')
C26 = gii('chemg/__26.html', 'ChemG § 26')
C27 = gii('chemg/__27.html', 'ChemG § 27')
A5 = gii('arbschg/__5.html', 'ArbSchG § 5')
A22 = gii('arbschg/__22.html', 'ArbSchG § 22')
S17 = gii('sgb_7/__17.html', 'SGB VII § 17')
REACH = a('https://eur-lex.europa.eu/legal-content/DE/TXT/HTML/?uri=CELEX:02006R1907-20250623', 'REACH-Verordnung, Artikel 31, 35 und 36 (EUR-Lex)')
ANH2 = a('https://eur-lex.europa.eu/legal-content/DE/TXT/HTML/?uri=CELEX:32020R0878', 'Anhang II REACH in der Fassung der Verordnung (EU) 2020/878 (EUR-Lex)')
BGBAU = a('https://www.bgbau.de/themen/sicherheit-und-gesundheit/gefahrstoffe/uebergeordnete-gefahrstoffthemen/gefaehrdungsbeurteilung-gefahrstoffe', 'BG BAU, Gefährdungsbeurteilung Gefahrstoffe')
DGUV = a('https://www.dguv.de/de/praevention/themen-a-z/gefahrstoffe/index.jsp', 'DGUV, Themenseite Gefahrstoffe')
D205 = a('https://publikationen.dguv.de/regelwerk/dguv-informationen/324/betrieblicher-brandschutz-in-der-praxis', 'DGUV Information 205-001')
D110 = a('https://publikationen.dguv.de/regelwerk/dguv-regeln/1338/branche-kuechenbetriebe', 'DGUV Regel 110-003')
GBA = gl('gefaehrdungsbeurteilung', 'Leitfaden zur Gefährdungsbeurteilung nach dem Arbeitsschutzgesetz')
GVZ = gl('gefahrstoffverzeichnis', 'Leitfaden zum Gefahrstoffverzeichnis')

def q(s): return f'<p><em>„{s}“</em></p>'

GUIDE = base('gefaehrdungsbeurteilung-gefahrstoffe-sicherheitsdatenblatt',
 title='Gefährdungsbeurteilung Gefahrstoffe mit dem Sicherheitsdatenblatt | Quickler',
 desc='Wie Sie die Gefährdungsbeurteilung für Gefahrstoffe nach GefStoffV § 6 mit dem Sicherheitsdatenblatt erstellen: wer, wann, Inhalt der Dokumentation, die 16 SDB-Abschnitte, Betriebsanweisung, Unterweisung, Fachkunde, Aufbewahrung, Bußgeld bis 50.000 Euro. Mit Beispiel, Checkliste und 26 Fragen.',
 h1='Gefährdungsbeurteilung für Gefahrstoffe: so nutzen Sie das Sicherheitsdatenblatt richtig.',
 lede='Arbeiten Ihre Leute mit Reinigern, Desinfektionsmitteln, Klebern, Lacken, Ölen oder Kraftstoff, oder entstehen bei der Arbeit Staub, Rauch oder Abgase? Dann verlangt die Gefahrstoffverordnung eine Gefährdungsbeurteilung, und zwar bevor die Arbeit beginnt und unabhängig von der Betriebsgröße. Die wichtigste Quelle dafür ist das Sicherheitsdatenblatt des Lieferanten. Hier lesen Sie, was § 6 GefStoffV genau verlangt, wie Sie das Sicherheitsdatenblatt Abschnitt für Abschnitt auswerten, was in Betriebsanweisung und Unterweisung gehört, wer die Beurteilung machen darf, was Sie wie lange aufheben und was ein Verstoß kosten kann. Mit Paragrafen, Zitaten und einem durchgerechneten Beispiel. Dies ist ein praktischer Leitfaden, keine Rechtsberatung.',
 take=[
  'Erfassen Sie alle Produkte, mit denen Ihre Leute arbeiten, und alle Stoffe, die bei der Arbeit entstehen (Staub, Rauch, Abgase). Fordern Sie für jedes gefährliche Produkt das aktuelle Sicherheitsdatenblatt auf Deutsch an; der Lieferant muss es kostenlos liefern.',
  'Beurteilen Sie je Produkt und Tätigkeit die Gefahren, die Menge, die Dauer und die Wege (Einatmen, Haut, Augen) und dokumentieren Sie das, bevor die Arbeit beginnt (GefStoffV § 6 Absatz 8).',
  'Prüfen Sie zuerst, ob ein weniger gefährliches Produkt oder Verfahren geht, und halten Sie das Ergebnis fest. Danach Technik, dann Organisation, Schutzausrüstung zuletzt (§ 7).',
  'Schreiben Sie für jedes Produkt oder jede Produktgruppe eine Betriebsanweisung in verständlicher Sprache und unterweisen Sie mündlich: vor dem ersten Einsatz, dann mindestens jährlich, mit Unterschrift (§ 14).',
  'Führen Sie das Gefahrstoffverzeichnis und prüfen Sie Absaugungen und Lüftungen mindestens alle drei Jahre (§ 6 Absatz 12, § 7 Absatz 7).',
  'Überprüfen Sie die Beurteilung bei jedem neuen Produkt und jedem überarbeiteten Sicherheitsdatenblatt. Mit Quickler machen Sie den Rundgang mit dem Telefon per WhatsApp oder Telegram und bekommen das Protokoll in Ihrem eigenen Format.'],
 panels=[
  ('Was das Gesetz verlangt', p(
    'Die Kernvorschrift ist ' + G6 + '. Absatz 1 macht die Gefahrstoffbeurteilung zum Teil der allgemeinen Gefährdungsbeurteilung nach ' + A5 + ' und sagt, wonach zu beurteilen ist:'),
    ul(['gefährliche Eigenschaften der Stoffe oder Gemische, auch ihre physikalisch-chemischen Wirkungen (Brand, Explosion),',
      'Informationen des Lieferanten zum Gesundheitsschutz und zur Sicherheit, „insbesondere im Sicherheitsdatenblatt“,',
      'bei Arbeiten an Gebäuden und technischen Anlagen die Informationen des Auftraggebers (Veranlassers) nach ' + G5A + ',',
      'Art und Ausmaß der Exposition über alle Wege,',
      'Möglichkeiten einer Substitution,',
      'Arbeitsbedingungen und Verfahren, Arbeitsmittel und Gefahrstoffmenge,',
      'Grenzwerte, Wirksamkeit der Schutzmaßnahmen, Erkenntnisse aus der arbeitsmedizinischen Vorsorge.']),
    p('Weitere Pflichten aus § 6, kurz gefasst:'),
    ul(['<strong>Absatz 2:</strong> Sie müssen sich die Informationen beschaffen, beim Lieferanten oder aus anderen zumutbar zugänglichen Quellen. Dazu gehören ausdrücklich die Sicherheitsdatenblätter.',
      '<strong>Absatz 3:</strong> Was Sie selbst mischen oder ansetzen, müssen Sie selbst einstufen, mindestens aber die Gefährdungen ermitteln.',
      '<strong>Absatz 4:</strong> Brand- und Explosionsgefährdungen gesondert prüfen.',
      '<strong>Absatz 6:</strong> Einatmen, Hautkontakt und physikalisch-chemische Gefährdungen „unabhängig voneinander“ beurteilen und dann zusammenführen.',
      '<strong>Absatz 7:</strong> Eine fertige Beurteilung von Dritten dürfen Sie ganz oder teilweise übernehmen, wenn sie zu Ihren Arbeitsbedingungen, Verfahren und Mengen passt.',
      '<strong>Absatz 14:</strong> Fehlen Prüfdaten, behandeln Sie den Stoff vorsichtig, wie in bestimmten Gefahrenklassen eingestuft.']),
    p('Und ' + G7 + ' Absatz 1 stellt klar:'),
    q('Der Arbeitgeber darf eine Tätigkeit mit Gefahrstoffen erst aufnehmen lassen, nachdem eine Gefährdungsbeurteilung nach § 6 durchgeführt und die erforderlichen Schutzmaßnahmen nach Abschnitt 4 ergriffen worden sind.'),
    p('Quellen: ' + G6 + '; ' + G7 + '; ' + G5A + '; ' + A5 + '.')),

  ('Wer muss das machen?', p(
    'Jeder Arbeitgeber, dessen Beschäftigte mit Gefahrstoffen arbeiten oder bei dessen Arbeiten Gefahrstoffe entstehen oder freigesetzt werden können. Gefahrstoffe sind nach ' + G2 + ' Absatz 1 vor allem:'),
    ul(['gefährliche Stoffe und Gemische, also solche, die die Kriterien der CLP-Verordnung erfüllen. Sie erkennen sie an der Einstufung in Abschnitt 2 des Sicherheitsdatenblatts und an den Gefahrenpiktogrammen auf dem Etikett,',
      'explosionsfähige Stoffe, Gemische und Erzeugnisse,',
      'Stoffe, die erst bei der Arbeit entstehen oder freigesetzt werden, zum Beispiel Schweißrauch, Holzstaub oder Abgase,',
      'Stoffe, die wegen der Art ihrer Verwendung die Gesundheit gefährden können, auch ohne Einstufung,',
      'alle Stoffe mit einem Arbeitsplatzgrenzwert.']),
    p('Die DGUV nennt als Gefahrstoffe „nicht nur Chemikalien, sondern auch Holzstaub, Ottokraftstoff, Dieselmotoremissionen, Schweißrauche, Ozon, Narkosegase“. Und „Tätigkeit“ ist weit gefasst (§ 2 Absatz 5): auch Lagern, Umfüllen, Mischen, Entsorgen und innerbetriebliches Befördern zählen.',
      'Typische Betriebe: Gebäudereinigung, Sanitär- und Heizungshandwerk, Elektrohandwerk, Pflege und Praxen, Hausmeisterdienste, Kfz- und andere Werkstätten, Schulen mit Werkräumen. Auch wer nur ein paar Reinigungsmittel im Schrank hat, ist dabei, sobald diese als gefährlich eingestuft sind.',
      'Quellen: ' + G2 + '; ' + G6 + '; ' + DGUV + '.')),

  ('Wann und wie oft?', ul([
    '<strong>Vor Aufnahme der Tätigkeit</strong>, auch bei jedem neuen Produkt und jeder neuen Tätigkeit (§ 7 Absatz 1). Dokumentiert wird „erstmals vor Aufnahme der Tätigkeit“ (§ 6 Absatz 8).',
    '<strong>Regelmäßig überprüfen</strong> und bei Bedarf aktualisieren. <strong>Umgehend</strong> aktualisieren, wenn maßgebliche Veränderungen oder neue Informationen es erfordern oder die arbeitsmedizinische Vorsorge es nahelegt (§ 6 Absatz 10). Eine feste Frist in Jahren nennt die Verordnung nicht.',
    '<strong>Grenzwert überschritten:</strong> Beurteilung „unverzüglich“ erneut durchführen (§ 9 Absatz 3).',
    '<strong>Technische Schutzmaßnahmen</strong> wie Absaugung und Lüftung: Funktion und Wirksamkeit „regelmäßig, mindestens jedoch jedes dritte Jahr“ prüfen und das Ergebnis aufzeichnen (§ 7 Absatz 7).',
    '<strong>Unterweisung:</strong> vor Aufnahme der Beschäftigung und danach mindestens jährlich (§ 14 Absatz 2).',
    '<strong>Betriebsanweisung:</strong> bei jeder maßgeblichen Veränderung der Arbeitsbedingungen anpassen (§ 14 Absatz 1).',
    '<strong>Neues Sicherheitsdatenblatt:</strong> Der Lieferant muss das SDB unverzüglich überarbeiten, wenn es neue Informationen zu Gefahren oder Schutzmaßnahmen gibt, und die neue Fassung mit dem Vermerk „Überarbeitet am“ kostenlos an alle Abnehmer der letzten zwölf Monate schicken (REACH Artikel 31 Absatz 9). Abschnitt 16 nennt, was sich geändert hat. Für Sie ist das eine neue Information im Sinne von § 6 Absatz 10: lesen, Beurteilung, Betriebsanweisung und Verzeichnis prüfen.']),
    p('Quellen: ' + G6 + '; ' + G7 + '; ' + G9 + '; ' + G14 + '; ' + REACH + '.')),

  ('Das Sicherheitsdatenblatt: was der Lieferant liefern muss', p(
    'Die Pflichten des Lieferanten stehen in Artikel 31 der REACH-Verordnung:'),
    ul(['<strong>Wann:</strong> für jeden Stoff und jedes Gemisch, das nach der CLP-Verordnung als gefährlich einzustufen ist (Absatz 1), auf Verlangen auch für bestimmte nicht eingestufte Gemische, zum Beispiel mit einem Stoff, für den es einen EU-Arbeitsplatzgrenzwert gibt (Absatz 3).',
      '<strong>Kostenlos und rechtzeitig:</strong> auf Papier oder elektronisch, „spätestens an dem Tag, an dem der Stoff oder das Gemisch erstmals geliefert wird“ (Absatz 8).',
      '<strong>Sprache:</strong> in einer Amtssprache des Mitgliedstaats, in dem das Produkt in Verkehr gebracht wird (Absatz 5). In Deutschland ist das Deutsch.',
      '<strong>Produkte aus Supermarkt oder Baumarkt:</strong> Ist das Etikett ausreichend, muss das SDB nicht automatisch mitkommen, „sofern dies nicht von einem nachgeschalteten Anwender oder Händler verlangt wird“ (Absatz 4). Ein Betrieb, der das Produkt beruflich verwendet, ist nachgeschalteter Anwender (Artikel 3 Nummer 13). Sie dürfen es also verlangen.',
      '<strong>Form:</strong> datiert, mit 16 festen Abschnitten (Absatz 6), in einfacher, klarer und präziser Sprache (Anhang II).']),
    p('Ihre Beschäftigten müssen Zugang zu den Sicherheitsdatenblättern haben (REACH Artikel 35, GefStoffV § 14 Absatz 1). Praktisch heißt das: Ordner im Lager, Mappe im Fahrzeug oder digital auf dem Telefon, dort, wo gearbeitet wird.',
      'Quellen: ' + REACH + '; ' + G14 + '.')),

  ('Das Sicherheitsdatenblatt Abschnitt für Abschnitt', p(
    'Jedes SDB hat dieselben 16 Abschnitte. So nutzen Sie sie für die Beurteilung:'),
    ol(['<strong>Bezeichnung des Stoffs bzw. Gemischs und des Unternehmens:</strong> Produktname, Lieferant, Notrufnummer, und vor allem die identifizierten Verwendungen und Verwendungen, von denen abgeraten wird. Passt Ihre Tätigkeit dazu?',
      '<strong>Mögliche Gefahren:</strong> Einstufung, Piktogramme, Signalwort, Gefahren- und Sicherheitshinweise. Anhang II verlangt, die Wirkungen so zu beschreiben, „dass Laien die mit einem Stoff oder Gemisch verbundenen Gefahren erkennen können“.',
      '<strong>Zusammensetzung/Angaben zu Bestandteilen:</strong> gefährliche Inhaltsstoffe.',
      '<strong>Erste-Hilfe-Maßnahmen:</strong> für Betriebsanweisung und Unterweisung.',
      '<strong>Maßnahmen zur Brandbekämpfung:</strong> für Brandschutz und Notfall.',
      '<strong>Maßnahmen bei unbeabsichtigter Freisetzung:</strong> für den Teil „Betriebsstörungen“ der Betriebsanweisung.',
      '<strong>Handhabung und Lagerung:</strong> soll Sie bei der Festlegung geeigneter Arbeitsabläufe unterstützen; Lagerbedingungen, Zusammenlagerung.',
      '<strong>Begrenzung und Überwachung der Exposition/Persönliche Schutzausrüstung:</strong> Grenzwerte, Lüftung, das richtige Handschuhmaterial, Augen- und Atemschutz.',
      '<strong>Physikalische und chemische Eigenschaften:</strong> Flammpunkt, pH-Wert und anderes.',
      '<strong>Stabilität und Reaktivität:</strong> gefährliche Reaktionen, etwa beim Mischen zweier Reiniger.',
      '<strong>Toxikologische Angaben:</strong> was der Stoff im Körper bewirkt.',
      '<strong>Umweltbezogene Angaben.</strong>',
      '<strong>Hinweise zur Entsorgung:</strong> Reste und leere Gebinde.',
      '<strong>Angaben zum Transport.</strong>',
      '<strong>Rechtsvorschriften:</strong> Zulassungen, Beschränkungen, besondere Vorschriften.',
      '<strong>Sonstige Angaben:</strong> was gegenüber der Vorversion geändert wurde, Abkürzungen, der volle Wortlaut der Gefahren- und Sicherheitshinweise, Hinweise auf geeignete Schulungen.']),
    p('<strong>Praktische Reihenfolge:</strong> 1 (Ihr Produkt, Ihre Verwendung?), 2 (wie gefährlich?), 3 und 11 (was steckt drin, was bewirkt es?), 9 und 10 (brennbar, reaktiv?), 7 und 8 (Handhabung, Schutzausrüstung), 4 bis 6 (Notfall), 13 (Entsorgung), 16 (was ist neu?). Schreiben Sie das Ergebnis in die Beurteilung, nicht nur „SDB liegt vor“.',
      '<strong>Kein SDB vorhanden?</strong> Für gefährliche Produkte beim Lieferanten anfordern. Für Stoffe, die bei der Arbeit entstehen (Staub, Rauch, Abgase), gibt es kein SDB; sie gehören trotzdem in die Beurteilung. Für Produkte ohne SDB-Pflicht muss der Lieferant Ihnen auf Anfrage die nötigen Informationen geben (GefStoffV § 6 Absatz 2).',
      'Quellen: ' + ANH2 + '; ' + REACH + '; ' + G6 + '.')),

  ('Was in die Dokumentation gehört', p(
    'Nach § 6 Absatz 8 ist die Beurteilung „unabhängig von der Zahl der Beschäftigten erstmals vor Aufnahme der Tätigkeit zu dokumentieren“. Anzugeben sind:'),
    ol(['die Gefährdungen bei den Tätigkeiten mit Gefahrstoffen,',
      'das Ergebnis der Prüfung auf Substitution,',
      'eine Begründung, wenn auf einen technisch möglichen Ersatz verzichtet wird und zusätzliche Schutzmaßnahmen nach § 9 oder § 10 nötig sind,',
      'die Schutzmaßnahmen, auch die zusätzlichen und die für später geplanten,',
      'bei krebserzeugenden oder keimzellmutagenen Stoffen der Kategorie 1A oder 1B eine Begründung, wenn Beschäftigte nicht ins Expositionsverzeichnis aufgenommen wurden,',
      'eine Begründung, wenn Sie von den Technischen Regeln für Gefahrstoffe (TRGS) abweichen,',
      'die Ermittlungsergebnisse, die belegen, dass der Grenzwert eingehalten wird oder, ohne Grenzwert, dass die technischen Schutzmaßnahmen wirken.']),
    p('Dokumente aus anderen Pflichten dürfen Sie mitverwenden. Gibt es explosionsfähige Gemische, kommt das Explosionsschutzdokument hinzu (§ 6 Absatz 9).',
      '<strong>Die Rangfolge der Maßnahmen</strong> (§ 7 Absatz 3 und 4): zuerst ersetzen, wo möglich; dann geeignete Verfahren und emissionsarme Verwendungsformen; dann technische Schutzmaßnahmen an der Quelle wie Absaugung und Lüftung und organisatorische Maßnahmen; erst zuletzt persönliche Schutzausrüstung. Belastende Schutzausrüstung darf keine Dauermaßnahme sein (§ 7 Absatz 5).',
      '<strong>Allgemeine Maßnahmen</strong>, die immer gelten (' + G8 + '): nur die Tagesmenge am Arbeitsplatz, alle Gebinde identifizierbar und gefährliche gekennzeichnet, auch umgefüllte Sprühflaschen; verschließbare Behälter; nichts in Getränkeflaschen; nicht neben Lebensmitteln lagern; kein Essen und Trinken in exponierten Bereichen, dafür eigene Bereiche; akut giftige Stoffe unter Verschluss.',
      '<strong>Zusätzliche Maßnahmen</strong>, wenn das nicht reicht (' + G9 + '): zum Beispiel getrennte Aufbewahrung von Arbeits- und Straßenkleidung, Reinigung verunreinigter Arbeitskleidung durch den Arbeitgeber, Schutzausrüstung bei Haut- und Augengefährdung, zusätzliche Maßnahmen oder Aufsicht bei Alleinarbeit.',
      'Quellen: ' + G6 + '; ' + G7 + '; ' + G8 + '; ' + G9 + '.')),

  ('Betriebsanweisung und Unterweisung', p(
    '<strong>Betriebsanweisung</strong> (' + G14 + ' Absatz 1): schriftlich, auf der Gefährdungsbeurteilung aufbauend, „in einer für die Beschäftigten verständlichen Form und Sprache“ zugänglich. Mindestinhalt:'),
    ol(['die Gefahrstoffe am Arbeitsplatz: Bezeichnung, Kennzeichnung, mögliche Gefährdungen,',
      'Vorsichtsmaßregeln: Hygienevorschriften, Maßnahmen gegen Exposition, Tragen und Verwenden von Schutzausrüstung und Schutzkleidung,',
      'Maßnahmen bei Betriebsstörungen, Unfällen und Notfällen und zu deren Verhütung.']),
    p('Bei jeder maßgeblichen Veränderung der Arbeitsbedingungen aktualisieren. Details stehen in der TRGS 555 „Betriebsanweisung und Information der Beschäftigten“ (BAuA).',
      '<strong>Unterweisung</strong> (§ 14 Absatz 2): mündlich, anhand der Betriebsanweisung, über alle Gefährdungen und Schutzmaßnahmen, mit einer allgemeinen arbeitsmedizinisch-toxikologischen Beratung, auch über den Anspruch auf arbeitsmedizinische Vorsorge. Sie findet „vor Aufnahme der Beschäftigung und danach mindestens jährlich arbeitsplatzbezogen“ statt, in verständlicher Sprache. „Inhalt und Zeitpunkt der Unterweisung sind schriftlich festzuhalten und von den Unterwiesenen durch Unterschrift zu bestätigen.“',
      'Quellen: ' + G14 + '; ' + REACH + '.')),

  ('Ein durchgerechnetes Beispiel', p(
    '<em>Der Betrieb, die Produkte und alle Angaben „aus dem Sicherheitsdatenblatt“ sind erfunden und dienen nur zur Veranschaulichung. Für jedes echte Produkt gilt das echte SDB.</em>',
    '„Glanz Gebäudereinigung“ hat sechs Beschäftigte und reinigt Büros, Praxen und Treppenhäuser. Im Einsatz sind vier Produkte:'),
    ul(['<strong>A, saurer Sanitärreiniger:</strong> laut Abschnitt 2 verursacht er schwere Verätzungen, laut Abschnitt 10 nicht mit chlorhaltigen Reinigern mischen. Ergebnis: Handschuhe und Schutzbrille nach Abschnitt 8, Mischverbot in die Betriebsanweisung, Ersatz durch ein milderes Produkt prüfen und das Ergebnis festhalten.',
      '<strong>B, Allzweckreiniger als Konzentrat:</strong> verursacht schwere Augenreizung. Ergebnis: Dosierhilfe und Schutzbrille beim Ansetzen; die verdünnte Anwendung voraussichtlich mit geringer Gefährdung, begründet.',
      '<strong>C, alkoholhaltiger Glasreiniger:</strong> entzündbar. Ergebnis: fern von Zündquellen lagern, nur die Tagesmenge auf dem Reinigungswagen.',
      '<strong>D, Desinfektionsreiniger:</strong> Abschnitt 8 nennt ein bestimmtes Handschuhmaterial. Ergebnis: genau dieses Material beschaffen, Hautschutz regeln.']),
    p('<strong>Die Termine, nachgerechnet:</strong>'),
    ul(['Erste Unterweisung am 12. Januar 2026, vor Arbeitsbeginn. Nächste spätestens am 12. Januar 2027 („mindestens jährlich“).',
      'Neue Mitarbeiterin ab 3. März 2026: Unterweisung am 3. März 2026 vor dem ersten Einsatz, nächste spätestens am 3. März 2027.',
      'Absaugung im Lager am 20. Juni 2026 geprüft: nächste Prüfung spätestens am 20. Juni 2029 („mindestens jedoch jedes dritte Jahr“).',
      'Am 10. September 2026 kommt ein überarbeitetes SDB für Produkt D; Abschnitt 16 meldet Änderungen in Abschnitt 8. Beurteilung und Betriebsanweisung werden umgehend angepasst, das Team wird informiert.']),
    p('<strong>Der Ablauf:</strong> Bestandsaufnahme in Lager und Fahrzeugen, aktuelle SDB anfordern, je Produkt und Tätigkeit beurteilen (Haut und Einatmen getrennt), Substitution prüfen, Maßnahmen in der Rangfolge festlegen, Betriebsanweisungen schreiben, unterweisen und unterschreiben lassen, ' + GVZ + ' folgen, Termine setzen.')),

  ('Wer ist fachkundig?', p(
    '§ 6 Absatz 11: „Die Gefährdungsbeurteilung darf nur von fachkundigen Personen durchgeführt werden.“ Fehlen Ihnen die Kenntnisse, müssen Sie sich fachkundig beraten lassen; fachkundig „können insbesondere die Fachkraft für Arbeitssicherheit und die Betriebsärztin oder der Betriebsarzt sein“.',
    'Die Verordnung sagt auch, was fachkundig heißt (' + G2 + ' Absatz 16): Wer für die Aufgabe die erforderlichen Fachkenntnisse hat. Die Anforderungen hängen von der Aufgabe ab; dazu zählen eine entsprechende Berufsausbildung oder Berufserfahrung oder eine zeitnah ausgeübte entsprechende berufliche Tätigkeit sowie die Teilnahme an spezifischen Fortbildungen.',
    'Die BG BAU schreibt, die Beurteilung erfordere „ggf. ein hohes Maß an Fachkunde, das der Komplexität der Gefahrstoffthematik gerecht wird“. In der Praxis: Bei wenigen, gut gekennzeichneten Reinigungsmitteln schaffen viele Betriebe die Beurteilung mit den Hilfen ihrer Berufsgenossenschaft selbst. Bei ätzenden, giftigen oder krebserzeugenden Stoffen, bei Stäuben und Rauchen oder wenn Sie unsicher sind, holen Sie die Fachkraft für Arbeitssicherheit oder die Betriebsärztin dazu. Die Verantwortung bleibt immer beim Arbeitgeber.',
    'Quellen: ' + G6 + '; ' + G2 + '; ' + BGBAU + '.')),

  ('Kleinbetriebe', ul([
    '<strong>Keine Ausnahme nach Größe.</strong> Dokumentiert wird „unabhängig von der Zahl der Beschäftigten“ (§ 6 Absatz 8). Auch ein Betrieb mit zwei Aushilfen braucht die Beurteilung.',
    '<strong>Geringe Gefährdung:</strong> Ergibt die Beurteilung wegen der Eigenschaften, einer geringen Menge, einer niedrigen und kurzen Exposition und der Arbeitsbedingungen insgesamt nur eine geringe Gefährdung, und reichen die allgemeinen Maßnahmen nach § 8, dann kann auf eine detaillierte Dokumentation verzichtet werden (§ 6 Absatz 10 und 13). Werden nur solche Tätigkeiten ausgeübt, entfällt auch das Gefahrstoffverzeichnis (§ 6 Absatz 12). Die Beurteilung selbst entfällt nie.',
    '<strong>Fertige Hilfen übernehmen:</strong> Eine passende Beurteilung von Dritten dürfen Sie übernehmen (§ 6 Absatz 7). Die BG BAU stellt zum Beispiel am Ende ihrer GISBAU-Informationen zu bauchemischen Produkten eine Word-Vorlage für die Dokumentation und ausgefüllte Beispiele bereit; die Dokumentation kann auf diese Angaben verweisen.']),
    p('Quellen: ' + G6 + '; ' + BGBAU + '.')),

  ('Wer kontrolliert?', ul([
    '<strong>Die Arbeitsschutzbehörde des Landes.</strong> Sie überwacht Chemikaliengesetz und Gefahrstoffverordnung (ChemG § 21 Absatz 1). Je nach Land heißt sie Gewerbeaufsichtsamt, Amt für Arbeitsschutz oder ähnlich. Ihre Beauftragten dürfen zu Betriebs- und Geschäftszeiten Betriebsräume betreten, Proben nehmen, Unterlagen einsehen und Arbeitsschutzmittel prüfen (ChemG § 21 Absatz 4; für das Arbeitsschutzgesetz ' + A22 + '). Sie kann im Einzelfall Maßnahmen anordnen (' + G19 + ' Absatz 3).',
    '<strong>Die Berufsgenossenschaft oder Unfallkasse.</strong> Sie überwacht die Prävention in den Unternehmen und berät (' + S17 + ').',
    '<strong>Was sie sehen wollen</strong> (abgeleitet aus den Pflichten, keine amtliche Liste): die dokumentierte Beurteilung, das Gefahrstoffverzeichnis, Betriebsanweisungen, Unterweisungsnachweise mit Unterschrift, aktuelle SDB am Arbeitsplatz, gekennzeichnete Gebinde, ordentliche Lagerung, Pausenbereich, Schutzausrüstung, den Prüfnachweis der Absaugung.']),
    p('Quellen: ' + C21 + '; ' + A22 + '; ' + G19 + '; ' + S17 + '.')),

  ('Bußgelder und Strafen', p(
    'Die Bußgeldtatbestände stehen in ' + G22 + ' Absatz 1. Ordnungswidrig handelt, wer vorsätzlich oder fahrlässig unter anderem:'),
    ul(['die Gefährdungsbeurteilung nicht, nicht richtig, nicht vollständig oder nicht rechtzeitig dokumentiert (Nummer 1a),',
      'das Gefahrstoffverzeichnis nicht, nicht richtig oder nicht vollständig führt (Nummer 2),',
      'eine Tätigkeit ohne vorherige Beurteilung und Schutzmaßnahmen aufnehmen lässt (Nummer 3),',
      'belastende Schutzausrüstung als Dauermaßnahme einsetzt (Nummer 4),',
      'technische Schutzmaßnahmen nicht oder nicht rechtzeitig prüft (Nummer 5),',
      'mit nicht gekennzeichneten Stoffen arbeiten lässt (Nummer 6),',
      'keinen Bereich für Essen und Trinken einrichtet (Nummer 7),',
      'Gefahrstoffe in Behältern lagert, die mit Lebensmitteln verwechselt werden können (Nummer 8),',
      'Schutzausrüstung nicht oder nicht rechtzeitig bereitstellt (Nummer 15) oder keine getrennte Aufbewahrung für Arbeits- und Straßenkleidung bietet (Nummer 15a),',
      'die Betriebsanweisung nicht zugänglich macht (Nummer 24) oder die mündliche Unterweisung nicht sicherstellt (Nummer 25).']),
    p('<strong>Wie viel?</strong> Der Rahmen steht im Chemikaliengesetz. § 22 GefStoffV verweist auf ' + C26 + ' Absatz 1 Nummer 8 Buchstabe b, und § 26 Absatz 3 ChemG nennt dafür „eine Geldbuße bis zu fünfzigtausend Euro“. Einen festen Betrag für den Einzelfall nennt das Gesetz nicht.',
      '<strong>Strafbar</strong> wird es, wenn durch eine dieser Handlungen Leben oder Gesundheit eines anderen oder fremde Sachen von bedeutendem Wert gefährdet werden (§ 22 Absatz 2 GefStoffV mit ' + C27 + ' Absatz 2 bis 4): bei Vorsatz Freiheitsstrafe bis zu fünf Jahren oder Geldstrafe, bei Fahrlässigkeit bis zu zwei Jahren oder Geldstrafe.',
      'Quellen: ' + G22 + '; ' + C26 + '; ' + C27 + '.')),

  ('Wie lange aufbewahren?', ul([
    '<strong>Gefährdungsbeurteilung:</strong> Die GefStoffV nennt keine Frist. Sie muss aktuell vorliegen, solange die Tätigkeit läuft. Ältere Fassungen aufzuheben ist sinnvoll, damit Sie zeigen können, was wann galt.',
    '<strong>Prüfung technischer Schutzmaßnahmen:</strong> Ergebnis aufzeichnen und vorzugsweise bei der Dokumentation aufbewahren (§ 7 Absatz 7); eine Frist nennt die Verordnung nicht.',
    '<strong>Mess- und Ermittlungsergebnisse:</strong> aufzeichnen, aufbewahren und den Beschäftigten zugänglich machen (§ 7 Absatz 8); ohne Frist.',
    '<strong>Unterweisungsnachweise:</strong> schriftlich mit Unterschrift (§ 14 Absatz 2); die GefStoffV nennt keine Frist. Bewahren Sie sie mindestens bis zur nächsten Unterweisung auf, besser länger.',
    '<strong>Sicherheitsdatenblätter:</strong> Nach REACH Artikel 36 Absatz 1 hält jeder nachgeschaltete Anwender die nach REACH erforderlichen Informationen „während eines Zeitraums von mindestens zehn Jahren nach der letzten ... Verwendung des Stoffes oder des Gemischs zur Verfügung“. Dazu gehören die SDB.',
    '<strong>Expositionsverzeichnis</strong> bei krebserzeugenden, keimzellmutagenen oder reproduktionstoxischen Stoffen der Kategorie 1A oder 1B: 40 Jahre nach Ende der Exposition, bei reproduktionstoxischen fünf Jahre; beim Ausscheiden bekommen Beschäftigte einen Auszug (' + G10A + ' Absatz 2).']),
    p('Quellen: ' + G7 + '; ' + G14 + '; ' + G10A + '; ' + REACH + '.')),

  ('Häufige Fehler', ol([
    'Das SDB liegt im Ordner, aber niemand hat es gelesen. In der Beurteilung steht nur „SDB vorhanden“.',
    'Stoffe, die bei der Arbeit entstehen (Staub, Rauch, Abgase), fehlen, weil es kein SDB für sie gibt.',
    'Kein Gefahrstoffverzeichnis (§ 6 Absatz 12).',
    'Die Betriebsanweisung fehlt oder ist in einer Sprache, die das Team nicht versteht (§ 14 Absatz 1).',
    'Unterweisung ohne Unterschrift oder seit über einem Jahr nicht wiederholt (§ 14 Absatz 2).',
    'Umgefüllte Sprühflaschen und Eimer ohne Etikett (§ 8 Absatz 2).',
    'Reiniger werden gemischt. Abschnitt 10 des SDB nennt gefährliche Reaktionen.',
    'Die Substitution wurde nie geprüft oder nicht festgehalten (§ 6 Absatz 8).',
    'Die Haut wird vergessen; Einatmen und Hautkontakt sind getrennt zu beurteilen (§ 6 Absatz 6).',
    'Schutzhandschuhe irgendeiner Art statt des Materials aus Abschnitt 8.',
    'Lagerung neben Lebensmitteln oder in Getränkeflaschen (§ 8 Absatz 5).',
    'Nach einem neuen Produkt oder einer neuen SDB-Fassung wird die Beurteilung nicht angepasst (§ 6 Absatz 10).',
    'Alleinarbeit ohne zusätzliche Maßnahmen oder Aufsicht (§ 9 Absatz 7).',
    'Die Arbeit beginnt, bevor die Beurteilung fertig ist (§ 7 Absatz 1).']),
    p('Quellen: ' + G6 + '; ' + G7 + '; ' + G8 + '; ' + G9 + '; ' + G14 + '.')),

  ('Gibt es eine vorgeschriebene Form oder Vorlage?', p(
    'Nein. Die Verordnung verlangt eine Dokumentation mit den Angaben aus § 6 Absatz 8, aber keine bestimmte Form. Die BG BAU formuliert es so: Der Gesetzgeber schreibt eine schriftliche Dokumentation der Ergebnisse vor, „aber es gibt keine vorgeschriebene Form“. Tabelle, Formular, Software oder die Word-Vorlage Ihrer Berufsgenossenschaft: Alles ist zulässig, solange der Inhalt stimmt und aktuell ist.',
    'Die Technischen Regeln für Gefahrstoffe geben den Stand der Technik wieder; wer sie einhält, kann in der Regel davon ausgehen, die Verordnung zu erfüllen (§ 7 Absatz 2). Die Regel für die Beurteilung selbst ist die TRGS 400 „Gefährdungsbeurteilung für Tätigkeiten mit Gefahrstoffen“ (BAuA).',
    'Quellen: ' + BGBAU + '; ' + G7 + '; ' + D205 + '.')),

  ('Die Checkliste für den Rundgang', p(
    'Diese Fragen deckt eine gute Vorlage ab. Sie gehen sie am besten vor Ort durch, am Regal, im Lager und am Fahrzeug.'),
    p('<strong>Allgemein</strong>'),
    ul(['Welcher Betrieb, welcher Bereich oder welche Tätigkeit, welches Datum?', 'Wer beurteilt, wer hat beraten (Fachkraft für Arbeitssicherheit, Betriebsarzt)?']),
    p('<strong>Je Produkt</strong>'),
    ul(['Name, Hersteller, Gebindegröße, Lagerort?', 'Liegt das aktuelle SDB auf Deutsch vor? Datum der Fassung?', 'Einstufung und Piktogramme laut Abschnitt 2?', 'Gibt es einen Arbeitsplatzgrenzwert (Abschnitt 8)?', 'Sind alle Gebinde, auch umgefüllte, gekennzeichnet?']),
    p('<strong>Tätigkeit und Exposition</strong>'),
    ul(['Verfahren, Menge, Dauer, Häufigkeit, Raum, Lüftung?', 'Einatmen, Haut und Augen, Verschlucken: getrennt beurteilt?', 'Entstehen bei der Arbeit Staub, Rauch oder Abgase?', 'Brand- und Explosionsgefahr, gefährliche Reaktionen beim Mischen?']),
    p('<strong>Substitution und Maßnahmen</strong>'),
    ul(['Ersatz geprüft? Ergebnis, Begründung bei Verzicht?', 'Absaugung oder Lüftung vorhanden, zuletzt geprüft wann?', 'Nur die Tagesmenge am Arbeitsplatz, Zugang geregelt, Alleinarbeit abgesichert?', 'Schutzausrüstung nach Abschnitt 8 vorhanden und in Ordnung?', 'Lagerung verschließbar, getrennt von Lebensmitteln, akut Giftiges unter Verschluss?', 'Pausen- und Essbereich außerhalb der Arbeitsbereiche?']),
    p('<strong>Ergebnis und Organisation</strong>'),
    ul(['Nur geringe Gefährdung nach § 6 Absatz 13? Begründung?', 'Krebserzeugende, keimzellmutagene oder reproduktionstoxische Stoffe der Kategorie 1A oder 1B? Expositionsverzeichnis?', 'Betriebsanweisung vorhanden, verständlich, am Arbeitsplatz?', 'Unterweisung: Datum, Teilnehmer, Unterschriften, nächster Termin?', 'Gefahrstoffverzeichnis aktuell?', 'Nächste Überprüfung und was eine frühere auslöst?', 'Abweichungen von den TRGS begründet?']),
    p('Quellen: ' + G6 + '; ' + G7 + '; ' + G8 + '; ' + G9 + '; ' + G14 + '; ' + ANH2 + '.')),

  ('Verwandte Regeln', ul([
    '<strong>Gefahrstoffverzeichnis</strong> (§ 6 Absatz 12): was hinein muss und wer es braucht, steht im ' + GVZ + '.',
    '<strong>Allgemeine Gefährdungsbeurteilung</strong> nach §§ 5 und 6 ArbSchG: die Gefahrstoffbeurteilung ist ein Teil davon. Siehe den ' + GBA + '.',
    '<strong>Technische Regeln für Gefahrstoffe:</strong> TRGS 400 (Gefährdungsbeurteilung), TRGS 401 (Hautkontakt), TRGS 402 (Einatmen), TRGS 510 (Lagerung in ortsbeweglichen Behältern), TRGS 555 (Betriebsanweisung). Die Texte veröffentlicht die BAuA; die Nummern und Titel nennen auch ' + D205 + ' und ' + D110 + '.',
    '<strong>Krebserzeugende, keimzellmutagene und reproduktionstoxische Stoffe</strong> der Kategorie 1A oder 1B: zusätzlich ein Expositionsverzeichnis (' + G10A + ').',
    '<strong>Explosionsschutzdokument</strong>, wenn gefährliche explosionsfähige Gemische auftreten können (§ 6 Absatz 9).',
    '<strong>Arbeiten an Gebäuden und technischen Anlagen</strong>, etwa wegen Asbest: Der Auftraggeber muss vorhandene Informationen und das Baujahr mitteilen, auch private Haushalte (' + G5A + '); der ausführende Betrieb prüft nach § 6 Absatz 2a bis 2c.',
    '<strong>Arbeitsmedizinische Vorsorge:</strong> Erkenntnisse fließen in die Beurteilung ein, und die Unterweisung informiert über den Anspruch (§ 6 Absatz 1, § 14 Absatz 2).']),
    p('Quellen: ' + G6 + '; ' + G5A + '; ' + G10A + '; ' + D205 + '; ' + D110 + '.')),

  ('Den Rundgang mit dem Telefon und Quickler machen', p(
    'Das Mühsame an der Gefahrstoffbeurteilung ist selten das Gesetz, sondern das Abtippen: Produkte, Etiketten, SDB-Fassungen, Mängel, Termine. Mit Quickler gehen Sie oder Ihre Leute den Rundgang am Regal, im Lager und am Fahrzeug durch und beantworten die Fragen des Checks per WhatsApp oder Telegram, als Sprachnachricht, Text oder Foto, zum Beispiel vom Etikett oder von Abschnitt 8 des Sicherheitsdatenblatts.',
    'Quickler ordnet alles ein und schreibt das Protokoll in Ihrem eigenen Format, als PDF oder Word. Mängel wie ein fehlendes Etikett oder ein veraltetes SDB landen auf der Liste Zu erledigen. Was nicht gesagt wurde, erfindet Quickler nicht. Wer den Rundgang macht, braucht keine neue App.',
    'Quickler ersetzt nicht die Fachkraft für Arbeitssicherheit, den Betriebsarzt oder Ihre fachkundige Beurteilung. Es nimmt Ihnen das Aufschreiben ab.',
    PRICE)),

  ('Was Quickler nicht tut', p(
    'Quickler stuft keine Stoffe ein, misst keine Exposition, prüft keine Absaugung und beurteilt nicht, ob eine Gefährdung gering ist. Es ersetzt nicht, dass eine fachkundige Person das Sicherheitsdatenblatt auswertet, und es erfindet keine Angaben. Die Gefährdungsbeurteilung, die Betriebsanweisung, die Unterweisung und die Verantwortung bleiben bei Ihrem Betrieb. Quickler macht aus dem, was beim Rundgang gesagt und fotografiert wurde, ein sauberes Protokoll.')),
 ],
 faq=[
  ('Muss ich auch für ein einfaches Reinigungsmittel eine Gefährdungsbeurteilung machen?', 'Ja, wenn es als gefährlich eingestuft ist oder auf andere Weise ein Gefahrstoff ist. Bei geringer Gefährdung darf die Dokumentation schlanker ausfallen, die Beurteilung selbst entfällt aber nicht (GefStoffV § 6 Absatz 10 und 13).'),
  ('Woher weiß ich, ob ein Produkt ein Gefahrstoff ist?', 'Schauen Sie in Abschnitt 2 des Sicherheitsdatenblatts und auf das Etikett: Einstufung und Gefahrenpiktogramme zeigen, dass die Kriterien der CLP-Verordnung erfüllt sind (§ 2 Absatz 1a). Auch Staub, Rauch und Abgase, die bei der Arbeit entstehen, sind Gefahrstoffe (§ 2 Absatz 1 Nummer 3).'),
  ('Muss der Lieferant mir ein Sicherheitsdatenblatt geben?', 'Für gefährliche Stoffe und Gemische ja: kostenlos, auf Papier oder elektronisch, spätestens am Tag der ersten Lieferung (REACH Artikel 31 Absatz 1 und 8).'),
  ('Bekomme ich auch für Produkte aus dem Supermarkt oder Baumarkt ein SDB?', 'Es wird nicht automatisch mitgeliefert, wenn das Etikett ausreichend informiert. Als Betrieb, der das Produkt beruflich verwendet, sind Sie aber nachgeschalteter Anwender und können das SDB verlangen (REACH Artikel 31 Absatz 4, Artikel 3 Nummer 13).'),
  ('Muss das Sicherheitsdatenblatt auf Deutsch sein?', 'Es muss in einer Amtssprache des Mitgliedstaats vorliegen, in dem das Produkt in Verkehr gebracht wird (REACH Artikel 31 Absatz 5). In Deutschland ist das Deutsch. Fordern Sie eine deutsche Fassung an, wenn Sie nur eine fremdsprachige haben.'),
  ('Wie erfahre ich, dass sich ein SDB geändert hat?', 'Der Lieferant muss das SDB unverzüglich überarbeiten, wenn es neue Informationen gibt, und die neue Fassung mit „Überarbeitet am“ an alle Abnehmer der letzten zwölf Monate schicken (Artikel 31 Absatz 9). Abschnitt 16 nennt, was sich geändert hat.'),
  ('Welche Abschnitte des Sicherheitsdatenblatts sind am wichtigsten?', 'Für die Beurteilung vor allem Abschnitt 2 (Gefahren), 7 (Handhabung und Lagerung), 8 (Grenzwerte und Schutzausrüstung), 9 und 10 (Eigenschaften und Reaktionen), 11 (Wirkungen auf den Menschen), dazu 4 bis 6 für den Notfall und 16 für Änderungen.'),
  ('Wie oft muss ich die Gefährdungsbeurteilung erneuern?', 'Eine feste Frist gibt es nicht. Sie ist regelmäßig zu überprüfen und umgehend zu aktualisieren, wenn sich etwas Wesentliches ändert oder neue Informationen vorliegen, etwa ein neues Produkt oder ein überarbeitetes SDB (§ 6 Absatz 10).'),
  ('Gilt das auch für einen Betrieb mit zwei Beschäftigten?', 'Ja. Die Beurteilung ist „unabhängig von der Zahl der Beschäftigten“ zu dokumentieren (§ 6 Absatz 8). Eine Ausnahme für Kleinbetriebe gibt es nicht.'),
  ('Was ist eine Tätigkeit mit geringer Gefährdung?', 'Eine Tätigkeit, bei der die Beurteilung wegen der Eigenschaften des Stoffs, einer geringen Menge, einer niedrigen und kurzen Exposition und der Arbeitsbedingungen insgesamt nur eine geringe Gefährdung ergibt und die allgemeinen Maßnahmen nach § 8 ausreichen (§ 6 Absatz 13).'),
  ('Brauche ich ein Gefahrstoffverzeichnis, auch bei wenigen Produkten?', 'Ja, außer wenn nur Tätigkeiten mit geringer Gefährdung vorkommen (§ 6 Absatz 12). Mehr dazu im ' + GVZ + '.'),
  ('Wer darf die Gefährdungsbeurteilung machen?', 'Nur fachkundige Personen (§ 6 Absatz 11). Wer die Kenntnisse nicht hat, lässt sich beraten, zum Beispiel von der Fachkraft für Arbeitssicherheit oder dem Betriebsarzt. Was fachkundig heißt, definiert § 2 Absatz 16 GefStoffV.'),
  ('Darf ich eine fertige Beurteilung übernehmen?', 'Ja, ganz oder teilweise, wenn sie zu Ihren Arbeitsbedingungen, Verfahren, Arbeitsmitteln und Mengen passt (§ 6 Absatz 7). Prüfen Sie das und halten Sie Abweichungen fest.'),
  ('Gibt es eine vorgeschriebene Form?', 'Nein. Dokumentiert werden muss, aber eine Form ist nicht vorgeschrieben (§ 6 Absatz 8; so auch die BG BAU). Entscheidend ist, dass die Angaben aus § 6 Absatz 8 enthalten sind.'),
  ('Wie oft muss ich zu Gefahrstoffen unterweisen?', 'Vor Aufnahme der Beschäftigung und danach mindestens jährlich, mündlich, anhand der Betriebsanweisung. Inhalt und Zeitpunkt werden schriftlich festgehalten und von den Unterwiesenen unterschrieben (§ 14 Absatz 2).'),
  ('Was muss in der Betriebsanweisung stehen?', 'Die Gefahrstoffe am Arbeitsplatz mit Bezeichnung, Kennzeichnung und Gefährdungen, die Vorsichtsmaßregeln mit Hygiene und Schutzausrüstung sowie das Verhalten bei Störungen, Unfällen und Notfällen. Und zwar in einer Form und Sprache, die Ihre Beschäftigten verstehen (§ 14 Absatz 1).'),
  ('Muss ich ein weniger gefährliches Produkt nehmen?', 'Sie müssen prüfen, ob ein Ersatz möglich ist, und die Substitution hat Vorrang (§ 7 Absatz 3). Verzichten Sie auf einen technisch möglichen Ersatz und sind zusätzliche Schutzmaßnahmen nötig, müssen Sie das in der Dokumentation begründen (§ 6 Absatz 8 Nummer 3).'),
  ('Dürfen meine Leute am Arbeitsplatz essen und trinken?', 'Nicht in Bereichen, in denen sie Gefahrstoffen ausgesetzt sein können. Dafür müssen Sie vor Beginn der Arbeiten geeignete Bereiche einrichten (§ 8 Absatz 3).'),
  ('Darf ich Reiniger in Sprühflaschen umfüllen?', 'Ja, aber jeder Behälter muss innerbetrieblich gekennzeichnet sein, vorzugsweise wie nach der CLP-Verordnung. Behälter, die mit Lebensmitteln verwechselt werden können, also etwa Getränkeflaschen, sind verboten (§ 8 Absatz 2 und 5).'),
  ('Muss ich Arbeitskleidung stellen und waschen?', 'Wenn die allgemeinen Maßnahmen nicht reichen: Sie stellen getrennte Aufbewahrung für Arbeits- und Straßenkleidung bereit und reinigen durch Gefahrstoffe verunreinigte Arbeitskleidung (§ 9 Absatz 5).'),
  ('Was mache ich mit Staub, Rauch oder Abgasen, für die es kein SDB gibt?', 'Sie gehören trotzdem in die Beurteilung (§ 2 Absatz 1 Nummer 3, § 6 Absatz 1). Informationen beschaffen Sie aus anderen zugänglichen Quellen, etwa bei Ihrer Berufsgenossenschaft (§ 6 Absatz 2).'),
  ('Wie lange muss ich Sicherheitsdatenblätter aufbewahren?', 'Mindestens zehn Jahre nach der letzten Verwendung des Produkts (REACH Artikel 36 Absatz 1). Für die Gefährdungsbeurteilung selbst nennt die GefStoffV keine Frist; sie muss aktuell vorliegen, solange die Tätigkeit läuft.'),
  ('Wer kontrolliert das?', 'Die Arbeitsschutzbehörde Ihres Landes (ChemG § 21) und Ihre Berufsgenossenschaft oder Unfallkasse (SGB VII § 17). Beide dürfen den Betrieb besichtigen und Unterlagen einsehen.'),
  ('Wie hoch ist das Bußgeld?', 'Fehlt zum Beispiel die Dokumentation, das Gefahrstoffverzeichnis, die Betriebsanweisung oder die Unterweisung, ist das eine Ordnungswidrigkeit nach § 22 Absatz 1 GefStoffV. Der Rahmen liegt bei bis zu 50.000 Euro (ChemG § 26 Absatz 3). Werden dadurch Menschen gefährdet, kann es eine Straftat sein (ChemG § 27).'),
  ('Kann ich den Rundgang mit WhatsApp oder Telegram machen?', 'Mit Quickler ja: Sie beantworten die Fragen des Checks per Sprachnachricht, Text und Foto und bekommen das Protokoll in Ihrem eigenen Format als PDF oder Word. Die Beurteilung selbst bleibt bei Ihnen und Ihrer Fachkraft.'),
  ('Was kostet Quickler?', PRICE),
 ])

# Das Problem / So löst Quickler das (17 Dec 2026)
solve(GUIDE,
 ptitle='Ein Sicherheitsdatenblatt, eine Betriebsanweisung, eine Unterweisung: je Produkt',
 ptext='Die Beurteilung muss vor Beginn der Arbeit vorliegen (GefStoffV § 7 Absatz 1), mit den Informationen des Lieferanten, „insbesondere im Sicherheitsdatenblatt“ (§ 6 Absatz 1). Einatmen, Hautkontakt und physikalisch-chemische Gefährdungen sind „unabhängig voneinander“ zu beurteilen (§ 6 Absatz 6). Wer mit vielen Reinigern, Klebern und Lacken arbeitet, braucht je Produkt Sicherheitsdatenblatt, Betriebsanweisung, Unterweisung und einen Eintrag im Verzeichnis.',
 stitle='Das Datenblatt und die Beurteilung je Produkt festhalten',
 s1='Bauen Sie den Check aus Ihrer Produktliste und dem Sicherheitsdatenblatt. Die Fragen je Produkt: Name und Stand des Datenblatts, Tätigkeit, Menge und Dauer, Einatmen, Haut und Augen, weniger gefährliches Produkt geprüft, Betriebsanweisung vorhanden.',
 s2='Senden Sie den Check jetzt an die Person, die mit dem Produkt arbeitet, oder lassen Sie ihn sich an den Tagen wiederholen, die Sie wählen. Mehrere Produkte können mehrere Checks sein.',
 s3='Die Person fotografiert das Etikett und das Datenblatt und sagt per Sprachnachricht, wie lange und wie viel sie damit arbeitet.',
 s4='Je Produkt stehen Etikett, Datenblatt und die Antworten zu Menge, Dauer und Wegen zusammen, dazu wer sie wann geschickt hat. Ein Nein bei „Betriebsanweisung vorhanden“ kann nach Ihrer Regel auf die Liste zu erledigen kommen.',
 s5='Laden Sie die Antworten aller Produkte als Tabelle herunter oder teilen Sie den Link, den jeder ohne Login öffnen kann.',
 closing='Es stuft keinen Stoff ein, entscheidet nicht über Ersatzstoffe und spricht nicht für die Arbeitsschutzbehörde oder die Berufsgenossenschaft.',
)
