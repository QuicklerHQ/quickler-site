# German law guide: Explosionsschutzdokument (§ 6 Abs. 9 GefStoffV) (5 Dec 2026). Reviewed note:
# areas/website/country-notes/de-explosionsschutzdokument-gefstoffv-6-9.md, review log de-l6-review-ex.md (log wins).
# Sources as on gesetze-im-internet.de on 5 Dec 2026: GefStoffV (Zuletzt geändert durch Art. 1 V v. 19.11.2026 I Nr. 351),
# BetrSichV (Zuletzt geändert durch Art. 27 G v. 18.12.2025 I Nr. 347), ChemG (zuletzt geändert durch Art. 1 G v. 29.3.2026 I Nr. 86),
# ÜAnlG (ohne Änderungsvermerk), ArbSchG (Art. 7 G v. 22.12.2025 I Nr. 369), OWiG § 17; DGUV Regel 113-001 nur Katalogeintrag.
# baua.de (TRGS 720 ff., TRBS 1201 Teil 1) HTTP 403, nicht gelesen.
from country_guides_de_common import base, PRICE, gl, gii, ol, ul, p, a, solve

G_ = 'gefstoffv_2010/'
GV = gii(G_ + 'BJNR164400010.html', 'GefStoffV im Volltext')
G2 = gii(G_ + '__2.html', 'GefStoffV § 2')
G6 = gii(G_ + '__6.html', 'GefStoffV § 6')
G7 = gii(G_ + '__7.html', 'GefStoffV § 7')
G12 = gii(G_ + '__12.html', 'GefStoffV § 12')
G14 = gii(G_ + '__14.html', 'GefStoffV § 14')
G15 = gii(G_ + '__15.html', 'GefStoffV § 15')
G22 = gii(G_ + '__22.html', 'GefStoffV § 22')
GA1 = gii(G_ + 'BJNR164400010.html', 'GefStoffV im Volltext, Anhang I')
BV = gii('betrsichv_2015/BJNR004910015.html', 'BetrSichV im Volltext')
B14 = gii('betrsichv_2015/__14.html', 'BetrSichV § 14')
B15 = gii('betrsichv_2015/__15.html', 'BetrSichV § 15')
B16 = gii('betrsichv_2015/__16.html', 'BetrSichV § 16')
B17 = gii('betrsichv_2015/__17.html', 'BetrSichV § 17')
B18 = gii('betrsichv_2015/__18.html', 'BetrSichV § 18')
B22 = gii('betrsichv_2015/__22.html', 'BetrSichV § 22')
B23 = gii('betrsichv_2015/__23.html', 'BetrSichV § 23')
BA2 = gii('betrsichv_2015/BJNR004910015.html', 'BetrSichV im Volltext, Anhang 2')
CV = gii('chemg/BJNR017180980.html', 'ChemG im Volltext')
C26 = gii('chemg/__26.html', 'ChemG § 26')
C27 = gii('chemg/__27.html', 'ChemG § 27')
UV = gii('_anlg/BJNR316200021.html', 'ÜAnlG im Volltext')
U32 = gii('_anlg/__32.html', 'ÜAnlG § 32')
U33 = gii('_anlg/__33.html', 'ÜAnlG § 33')
AS25 = gii('arbschg/__25.html', 'ArbSchG § 25')
ASV = gii('arbschg/BJNR124610996.html', 'ArbSchG im Volltext')
O17 = gii('owig_1968/__17.html', 'OWiG § 17')
D113 = a('https://publikationen.dguv.de/regelwerk/dguv-regeln/906/explosionsschutz-regeln-ex-rl', 'DGUV Regel 113-001 „Explosionsschutz-Regeln (EX-RL)“')
GGB = gl('gefaehrdungsbeurteilung', 'unserem Leitfaden zur Gefährdungsbeurteilung')
GGS = gl('gefaehrdungsbeurteilung-gefahrstoffe-sicherheitsdatenblatt', 'unserem Leitfaden zur Gefährdungsbeurteilung für Gefahrstoffe')
GGV = gl('gefahrstoffverzeichnis', 'unserem Leitfaden zum Gefahrstoffverzeichnis')
GUW = gl('unterweisung-arbeitsschutz', 'unserem Leitfaden zur Unterweisung')
GAM = gl('pruefung-von-arbeitsmitteln-betrsichv', 'unserem Leitfaden zur Prüfung von Arbeitsmitteln')
GBR = gl('brandschutz-checkliste', 'unserem Leitfaden zum Brandschutz')

GUIDE = base('explosionsschutzdokument-gefstoffv',
 title='Explosionsschutzdokument: Inhalt, Zonen, Prüfung auf Explosionssicherheit, Fristen | Quickler',
 desc='Explosionsschutzdokument nach § 6 Abs. 9 GefStoffV: was drinstehen muss, Zonen 0 bis 2 und 20 bis 22, Prüfung auf Explosionssicherheit vor Inbetriebnahme, alle sechs, drei und ein Jahr, Bußgelder. Mit Beispiel.',
 h1='Explosionsschutzdokument: Inhalt, Zoneneinteilung, Prüfung auf Explosionssicherheit und Fristen.',
 lede='Wo brennbare Gase, Dämpfe, Nebel oder Stäube mit Luft ein explosionsfähiges Gemisch bilden können, muss der Arbeitgeber die Gefährdung ermitteln und in der Dokumentation der Gefährdungsbeurteilung besonders ausweisen (Explosionsschutzdokument). Das Ergebnis heißt Explosionsschutzdokument. Dazu kommen Prüfungen auf Explosionssicherheit nach der Betriebssicherheitsverordnung: vor der ersten Inbetriebnahme, danach mindestens alle sechs Jahre, für Geräte und Schutzsysteme mindestens alle drei Jahre und für Lüftungs-, Gaswarn- und Inertisierungseinrichtungen jährlich. Hier lesen Sie, was im Dokument stehen muss, wie die Zonen eingeteilt werden, wer prüfen darf, was die Texte zu Bußgeldern sagen und wo wir etwas nicht lesen konnten. Dies ist eine Erklärung der amtlichen Texte, keine Rechtsberatung.',
 take=['Stellen Sie fest, ob bei Ihren Tätigkeiten explosionsfähige Gemische entstehen können (Gase, Dämpfe, Nebel, Stäube), und lassen Sie die Gefährdungsbeurteilung von einer fachkundigen Person durchführen.',
  'Weisen Sie die Explosionsgefährdungen im Explosionsschutzdokument besonders aus: mit den sechs Punkten aus § 6 Absatz 9 GefStoffV, vor Aufnahme der Tätigkeit.',
  'Halten Sie fest, ob und welche Bereiche Sie in Zonen eingeteilt haben, und wählen Sie Geräte mit passender Kategorie. Im Zweifelsfall gilt die strengere Zone.',
  'Lassen Sie die Anlage vor der ersten Inbetriebnahme auf Explosionssicherheit prüfen und tragen Sie die wiederkehrenden Fristen (sechs Jahre, drei Jahre, ein Jahr) mit Monat und Jahr in Ihren Terminplan ein.',
  'Überprüfen Sie die Funktion und Wirksamkeit der technischen Schutzmaßnahmen mindestens jedes dritte Jahr und zeichnen Sie das auf.',
  'Verbieten Sie Rauchen, offenes Feuer und offenes Licht, kennzeichnen Sie die Zugänge und binden Sie Fremdfirmen ein. Aktualisieren Sie das Dokument bei maßgeblichen Veränderungen umgehend.'],
 panels=[
  ('Das Wichtigste in Kürze', ul([
    'Wo brennbare Gase, Dämpfe, Nebel oder Stäube explosionsfähige Gemische bilden können, muss der Arbeitgeber die Gefährdung ermitteln und dokumentieren. Beispiele von uns, keine Liste im Gesetz: Lackierereien, Holz- und Mehlstaub, Lösemittel, Flüssiggas. Die Gefährdungen durch gefährliche explosionsfähige Gemische sind „besonders auszuweisen (Explosionsschutzdokument)“ (' + G6 + ' Absatz 9).',
    'Das Dokument ist kein eigenes Formular, sondern ein besonders ausgewiesener Teil der Dokumentation der Gefährdungsbeurteilung (§ 6 Absatz 8 und 9). Es muss „insbesondere“, also mindestens, sechs Dinge zeigen: Ermittlung und Bewertung, Explosionsschutzkonzept, ob und welche Bereiche in Zonen eingeteilt wurden, getroffene Maßnahmen, Umsetzung der Zusammenarbeit mit anderen Firmen, und welche Überprüfungen und Prüfungen durchzuführen sind (§ 6 Absatz 9 Nummer 1 bis 6).',
    'Zonen: Gas und Dampf Zonen 0, 1, 2; Staub Zonen 20, 21, 22 (' + GA1 + ' Nummer 1.7). „Im Zweifelsfall ist die strengere Zone zu wählen.“',
    'Prüfungen auf Explosionssicherheit: vor der ersten Inbetriebnahme und nach prüfpflichtigen Änderungen; wiederkehrend mindestens alle sechs Jahre; Geräte und Schutzsysteme mindestens alle drei Jahre; Lüftungs-, Gaswarn- und Inertisierungseinrichtungen jährlich (' + BA2 + ' Abschnitt 3 Nummer 4.1, 5.1 bis 5.3). Statt der Drei- und Einjahresprüfungen kann ein gleichwertiges Instandhaltungskonzept treten (Nummer 5.4).',
    'Zusätzlich: Funktion und Wirksamkeit technischer Schutzmaßnahmen mindestens jedes dritte Jahr überprüfen und aufzeichnen (' + G7 + ' Absatz 7).',
    'Bußgeld: Die Dokumentation der Gefährdungsbeurteilung (§ 6 Absatz 8 Satz 1) ist bußgeldbewehrt bis 50.000 Euro (' + G22 + ' Absatz 1 Nummer 1a, ' + C26 + ' Absatz 3), fahrlässig höchstens die Hälfte (' + O17 + ' Absatz 2). § 6 Absatz 9 selbst steht in § 22 GefStoffV nicht als eigener Tatbestand. Fehlende wiederkehrende Prüfungen nach Anhang 2 Abschnitt 3: bis 100.000 Euro (' + B22 + ' Absatz 2 Nummer 7, ' + U32 + ' Absatz 2).']),
   p('Stand der Texte: 5. Dezember 2026. Dies ist eine Erklärung der amtlichen Texte, keine Rechtsberatung. Was nicht gelesen oder nicht bestätigt werden konnte, steht in diesem Leitfaden ausdrücklich als „nicht bestätigt“ und wird nicht als Tatsache behauptet.')),

  ('Quellen: was gelesen wurde, was nicht',
   p('Am 5. Dezember 2026 live von gesetze-im-internet.de gelesen (der Stand steht jeweils dabei):'),
   ul(['Gefahrstoffverordnung (GefStoffV), Stand: „Zuletzt geändert durch Art. 1 V v. 19.11.2026 I Nr. 351“, gelesen: § 2 Absatz 10 bis 16, § 6, § 7 Absatz 1 und 7, § 12, § 14 Absatz 2, § 15, § 22, Anhang I Nummer 1.1 bis 1.8: ' + GV,
     'Betriebssicherheitsverordnung (BetrSichV), Stand: „Zuletzt geändert durch Art. 27 G v. 18.12.2025 I Nr. 347“, gelesen: § 2 Absatz 6, 9, 13, § 4 Absatz 4, §§ 14 bis 19, §§ 22 und 23, Anhang 2 Abschnitt 3 (Explosionsgefährdungen) Nummer 1 bis 5: ' + BV,
     'Gesetz über überwachungsbedürftige Anlagen (ÜAnlG), ohne Änderungsvermerk im Kopf, §§ 32 und 33: ' + UV,
     'Chemikaliengesetz (ChemG), Stand: „Neugefasst durch Bek. v. 28.8.2013 I 3498, 3991; zuletzt geändert durch Art. 1 G v. 29.3.2026 I Nr. 86“, § 26 Absatz 1 Nummer 8 Buchstabe b und Absatz 3, § 27 Absatz 2 und 4: ' + CV,
     'Arbeitsschutzgesetz (ArbSchG), Stand: „Zuletzt geändert durch Art. 7 G v. 22.12.2025 I Nr. 369“, § 25: ' + ASV,
     'Gesetz über Ordnungswidrigkeiten (OWiG) § 17: ' + O17]),
   p('Nur der Katalogeintrag gelesen: ' + D113 + ', „Ausgabedatum: 2022.12“, bisherige Nummer BGR 104, zu beziehen bei der BG RCI. Der Inhalt wurde nicht gelesen. DGUV Regeln sind Empfehlungen, kein Gesetz.'),
   p('Nicht gelesen: Die Technischen Regeln TRGS 720, 721, 722, 723, 725 und 727 und die TRBS 1201 Teil 1 auf baua.de. Der Server von baua.de antwortete mit HTTP 403; das haben wir nicht umgangen. Ihr Inhalt steht deshalb nicht als Tatsache in diesem Leitfaden. Die Richtlinien 1999/92/EG und 2014/34/EU wurden nicht im Einzelnen gelesen.')),

  ('Wer ist betroffen, und wann liegt eine Explosionsgefährdung vor?',
   p('Pflichtig ist der Arbeitgeber. Die Dokumentation der Gefährdungsbeurteilung ist „unabhängig von der Zahl der Beschäftigten erstmals vor Aufnahme der Tätigkeit“ zu erstellen (' + G6 + ' Absatz 8 Satz 1). Ob eine Anlage in einem explosionsgefährdeten Bereich liegt, hängt vom Gemisch ab, nicht von der Betriebsgröße.'),
   p('Der Arbeitgeber muss feststellen, ob die verwendeten Stoffe, Gemische und Erzeugnisse „bei Tätigkeiten, auch unter Berücksichtigung verwendeter Arbeitsmittel, Verfahren und der Arbeitsumgebung ... zu Brand- oder Explosionsgefährdungen führen können“ (§ 6 Absatz 4). Er beurteilt, ob gefährliche Mengen oder Konzentrationen auftreten, ob Zündquellen vorhanden sind und ob schädliche Auswirkungen möglich sind (§ 6 Absatz 4 Satz 2 Nummer 1 bis 3). „Insbesondere hat er zu ermitteln, ob die Stoffe, Gemische und Erzeugnisse ... explosionsfähige Gemische bilden können“ (§ 6 Absatz 4 Satz 3).'),
   p('Der Text erfasst alle Stoffe, die explosionsfähige Gemische bilden können, also auch Mehl-, Holz-, Zucker- oder Metallstaub. Eine Liste solcher Stoffe steht nicht im Gesetz; das ist Sache der Gefährdungsbeurteilung.'),
   p('„Gefährliche explosionsfähige Atmosphäre“ ist ein gefährliches explosionsfähiges Gemisch mit Luft unter atmosphärischen Bedingungen, das heißt bei einer Umgebungstemperatur von minus 20 bis plus 60 Grad Celsius und einem Druck von 0,8 bis 1,1 bar (' + G2 + ' Absatz 13). „Explosionsgefährdeter Bereich ist der Gefahrenbereich, in dem gefährliche explosionsfähige Atmosphäre auftreten kann“ (§ 2 Absatz 14).'),
   p('Die Gefährdungsbeurteilung darf nur von fachkundigen Personen durchgeführt werden; wer die Kenntnisse nicht hat, lässt sich fachkundig beraten, zum Beispiel durch die Fachkraft für Arbeitssicherheit (§ 6 Absatz 11). Allgemein zur Gefährdungsbeurteilung lesen Sie ' + GGB + ' und ' + GGS + '.')),

  ('Was gehört ins Explosionsschutzdokument? (§ 6 Absatz 9)',
   p('Der Wortlaut: „Bei der Dokumentation nach Absatz 8 hat der Arbeitgeber in Abhängigkeit der Feststellungen nach Absatz 4 die Gefährdungen durch gefährliche explosionsfähige Gemische besonders auszuweisen (Explosionsschutzdokument). Daraus muss insbesondere hervorgehen,“'),
   ol(['„dass die Explosionsgefährdungen ermittelt und einer Bewertung unterzogen worden sind,“',
     '„dass angemessene Vorkehrungen getroffen werden, um die Ziele des Explosionsschutzes zu erreichen (Darlegung eines Explosionsschutzkonzeptes),“',
     '„ob und welche Bereiche entsprechend Anhang I Nummer 1.7 in Zonen eingeteilt wurden,“',
     '„für welche Bereiche Explosionsschutzmaßnahmen nach § 12 und Anhang I Nummer 1 getroffen wurden,“',
     '„wie die Vorgaben nach § 15 umgesetzt werden und“',
     '„welche Überprüfungen nach § 7 Absatz 7 und welche Prüfungen zum Explosionsschutz nach Anhang 2 Abschnitt 3 der Betriebssicherheitsverordnung durchzuführen sind.“']),
   p('„Insbesondere“ heißt: mindestens diese sechs Punkte. Das Explosionsschutzdokument ist also ein besonders ausgewiesener Teil der Dokumentation der Gefährdungsbeurteilung, kein eigenes Formular. Vorhandene Dokumente nach anderen Rechtsvorschriften dürfen verwendet werden (§ 6 Absatz 8 Satz 3). Eine Gefährdungsbeurteilung Dritter oder Teile davon dürfen übernommen werden, wenn sie den Bedingungen im eigenen Betrieb entsprechen (§ 6 Absatz 7).'),
   p('Aktualisieren: Die Gefährdungsbeurteilung ist „regelmäßig“ zu überprüfen und bei Bedarf zu aktualisieren, und „umgehend“, wenn maßgebliche Veränderungen oder neue Informationen dies erfordern (§ 6 Absatz 10). Eine feste Frist für die Überprüfung des Dokuments nennt der Text nicht.'),
   p('Geringe Gefährdung: Bei Tätigkeiten mit geringer Gefährdung kann auf eine detaillierte Dokumentation verzichtet werden (§ 6 Absatz 10 Satz 1). Ob das für Explosionsgefährdungen jemals zutrifft, steht dort nicht; die Zonen und die Pflichten der Nummer 1.6 Absatz 2 und 3 im Anhang I knüpfen an das mögliche Auftreten gefährlicher Gemische an.')),

  ('Schutzmaßnahmen in der Rangfolge (§ 12, Anhang I Nummer 1.6)',
   ul(['§ 12 Absatz 2, Rangfolge: gefährliche Mengen oder Konzentrationen vermeiden; Zündquellen vermeiden; schädliche Auswirkungen verringern (' + G12 + ').',
     'Anhang I Nummer 1.6 Absatz 1: Stoffe einsetzen, die keine explosionsfähigen Gemische bilden, soweit nach dem Stand der Technik möglich; sonst die Bildung verhindern oder einschränken; gefährliche Gemische gefahrlos beseitigen. Die Maßnahmen sind soweit erforderlich durch technische Einrichtungen zu überwachen.',
     'Absatz 3: Kann das Auftreten nicht verhindert werden, sind Schutzmaßnahmen zur Vermeidung einer Zündung zu ergreifen; der Arbeitgeber „kann“ Bereiche in Zonen einteilen.',
     'Absatz 4: konstruktiver Explosionsschutz, wenn eine Explosion nicht sicher verhindert werden kann.',
     'Absatz 5: Zugänge zu Bereichen mit gefährlicher explosionsfähiger Atmosphäre mit dem Warnzeichen nach Anhang III der Richtlinie 1999/92/EG kennzeichnen.']),
   p('Rauchverbot (Anhang I Nummer 1.3 Absatz 2): „In Arbeitsbereichen mit Brand- oder Explosionsgefährdungen sind das Rauchen und das Verwenden von offenem Feuer und offenem Licht zu verbieten. Unbefugten ist das Betreten von Bereichen mit Brand- oder Explosionsgefährdungen zu verbieten. Auf die Verbote muss deutlich erkennbar und dauerhaft hingewiesen werden.“ Zum allgemeinen Brandschutz lesen Sie ' + GBR + '.')),

  ('Zonen und Geräte (Anhang I Nummer 1.7 und 1.8)',
   p('Die Zonen nach ihrer Häufigkeit und Dauer, in Kurzfassung:'),
   ul(['Zone 0: Gas, Dampf, Nebel ständig, über lange Zeiträume oder häufig vorhanden.',
     'Zone 1: Gas, Dampf, Nebel im Normalbetrieb gelegentlich.',
     'Zone 2: Gas, Dampf, Nebel im Normalbetrieb normalerweise nicht, wenn doch, dann nur selten und kurz.',
     'Zone 20: Staubwolke ständig, über lange Zeiträume oder häufig.',
     'Zone 21: Staubwolke im Normalbetrieb gelegentlich.',
     'Zone 22: Staubwolke im Normalbetrieb normalerweise nicht, selten und kurz.']),
   p('„Als Normalbetrieb gilt der Zustand, in dem Anlagen innerhalb ihrer Auslegungsparameter verwendet werden. Im Zweifelsfall ist die strengere Zone zu wählen. Schichten, Ablagerungen und Aufhäufungen von brennbarem Staub sind ... zu berücksichtigen. Die Zoneneinteilung ist in der Dokumentation der Gefährdungsbeurteilung (Explosionsschutzdokument) zu dokumentieren.“ (Nummer 1.7)'),
   p('Geräte nach Zone (Nummer 1.8 Absatz 3): Zone 0 oder 20 Kategorie 1; Zone 1 oder 21 Kategorie 1 oder 2; Zone 2 oder 22 Kategorie 1, 2 oder 3.'),
   p('Arbeitsmittel dürfen nur in Betrieb genommen werden, „wenn aus der Dokumentation der Gefährdungsbeurteilung hervorgeht, dass sie in explosionsgefährdeten Bereichen sicher verwendet werden können“ (Nummer 1.8 Absatz 1).'),
   p('Zonen sind keine Pflicht im Einzelfall: Der Arbeitgeber „kann“ einteilen (Nummer 1.6 Absatz 3). Im Dokument muss aber stehen, „ob und welche“ Bereiche eingeteilt wurden (§ 6 Absatz 9 Nummer 3). Für nicht in Zonen eingeteilte Bereiche, etwa bei zeitlich und örtlich begrenzten Tätigkeiten, seltenen An- und Abfahrprozessen oder Errichtungs- und Instandhaltungsarbeiten, legt der Arbeitgeber die Maßnahmen auf Grundlage der Gefährdungsbeurteilung fest (Nummer 1.8 Absatz 4).')),

  ('Prüfungen auf Explosionssicherheit (BetrSichV Anhang 2 Abschnitt 3)',
   p('Ziel der Prüfung ist der Schutz vor Gefährdungen durch Explosionen und Brände „mindestens bis zur nächsten Prüfung“; dabei sind auch Eignung und Funktionsfähigkeit der technischen Schutzmaßnahmen festzustellen (Nummer 1).'),
   ul(['Vor Inbetriebnahme (Nummer 4.1): „Anlagen in explosionsgefährdeten Bereichen sind vor der erstmaligen Inbetriebnahme und vor der Wiederinbetriebnahme nach prüfpflichtigen Änderungen auf Explosionssicherheit zu prüfen.“ Dabei sind das Explosionsschutzkonzept (§ 6 Absatz 9 Nummer 2 GefStoffV) und die Zoneneinteilung zu berücksichtigen.',
     'Wiederkehrend, Anlage insgesamt (Nummer 5.1): „Anlagen in explosionsgefährdeten Bereichen sind mindestens alle sechs Jahre auf Explosionssicherheit zu prüfen. Hierbei sind das Explosionsschutzdokument und die Zoneneinteilung zu berücksichtigen.“',
     'Geräte, Schutzsysteme, Sicherheits-, Kontroll- und Regelvorrichtungen im Sinne der Richtlinie 2014/34/EU (Nummer 5.2): „wiederkehrend mindestens alle drei Jahre zu prüfen“.',
     'Lüftungsanlagen, Gaswarneinrichtungen und Inertisierungseinrichtungen (Nummer 5.3): „wiederkehrend jährlich zu prüfen“.']),
   p('Instandhaltungskonzept (Nummer 5.4): „Auf die wiederkehrenden Prüfungen nach den Nummern 5.2 und 5.3 kann verzichtet werden“, wenn im Rahmen der Dokumentation der Gefährdungsbeurteilung ein gleichwertiges Instandhaltungskonzept festgelegt ist. Seine Eignung wird bei der Prüfung nach Nummer 4.1 bewertet; die Arbeiten sind zu dokumentieren und der Behörde auf Verlangen darzulegen.'),
   p('Nach einer Instandsetzung (Nummer 4.2): Geräte, Schutzsysteme oder Sicherheits-, Kontroll- oder Regelvorrichtungen im Sinne der Richtlinie 2014/34/EU dürfen nach der Instandsetzung eines Teils, von dem der Explosionsschutz abhängt, erst nach einer Prüfung wieder in Betrieb genommen werden. Diese Prüfung darf eine befähigte Person nach Nummer 3.2 durchführen (mit behördlicher Anerkennung). Das gilt nicht, wenn der Hersteller nach der Instandsetzung prüft und die Übereinstimmung bestätigt (Nummer 4.2 Satz 3).'),
   p('Fälligkeit (' + B14 + ' Absatz 5): Fristen werden nach Monat und Jahr gerechnet; eine wiederkehrende Prüfung gilt als fristgerecht durchgeführt, wenn sie spätestens zwei Monate nach dem Fälligkeitstermin erfolgt (§ 14 Absatz 5 Satz 6, auch § 16 Absatz 3). Diese Regel gilt für Anhang 2 Abschnitt 2 bis 4 und Anhang 3, also auch für Abschnitt 3. Sie gilt nicht für die Überprüfung nach § 7 Absatz 7 GefStoffV.'),
   p('Aufzeichnung (' + B17 + ' Absatz 1): Die Prüfungen auf Explosionssicherheit sind Prüfungen nach §§ 15 und 16, denn Anhang 2 ist „zu den §§ 15 und 16“ gefasst; die Aufzeichnungen und Prüfbescheinigungen mit den Mindestangaben sind während der gesamten Verwendungsdauer am Betriebsort aufzubewahren und der Behörde auf Verlangen vorzulegen. Für die Überprüfung nach § 7 Absatz 7 GefStoffV nennt die Verordnung keine Aufbewahrungsfrist, nur „vorzugsweise zusammen mit der Dokumentation nach § 6 Absatz 8“. Allgemein zu Prüfungen von Arbeitsmitteln lesen Sie ' + GAM + '.')),

  ('Wer darf prüfen? (Nummer 3.1 bis 3.3)',
   ul(['Nummer 4.1 (vor Inbetriebnahme) und Nummer 5.1 (alle sechs Jahre): eine zugelassene Überwachungsstelle (' + B15 + ' Absatz 3, ' + B16 + ' Absatz 4) oder eine zur Prüfung befähigte Person nach Nummer 3.3. Ausgenommen sind Anlagen nach ' + B18 + ' Absatz 1 Satz 1 Nummer 3 bis 7: Gasfüllanlagen, Lageranlagen über 10 000 Liter entzündbare Flüssigkeiten, Füllstellen, Tankstellen und Flugfeldbetankungsanlagen. Dort prüft nach Nummer 4.1 und 5.1 nur die zugelassene Überwachungsstelle.',
     'Bei der Prüfung vor Inbetriebnahme (Nummer 4.1) dürfen Lüftungsanlagen, Gaswarneinrichtungen, Inertisierungseinrichtungen und Geräte, Schutzsysteme, Sicherheits-, Kontroll- und Regelvorrichtungen auch von einer befähigten Person nach Nummer 3.1 geprüft werden, wieder außer bei Anlagen nach § 18 Absatz 1 Satz 1 Nummer 3 bis 7.',
     'Die wiederkehrenden Prüfungen nach Nummer 5.2 und 5.3 darf eine befähigte Person nach Nummer 3.1 durchführen, und zwar ausdrücklich auch bei Anlagen nach § 18 Absatz 1 Satz 1 Nummer 3 bis 7.']),
   p('Anforderungen nach Nummer 3.3: ein einschlägiges Studium, eine Berufsausbildung oder eine vergleichbare technische Qualifikation, „umfassende Kenntnisse des Explosionsschutzes einschließlich des zugehörigen Regelwerkes“, zeitnahe Berufserfahrung, Fortbildung und regelmäßiger Erfahrungsaustausch. Nummer 3.1 verlangt mindestens einjährige Erfahrung.')),

  ('Überprüfung der technischen Schutzmaßnahmen (§ 7 Absatz 7)',
   p('Der Arbeitgeber überprüft die Funktion und die Wirksamkeit der technischen Schutzmaßnahmen regelmäßig, mindestens jedes dritte Jahr, und zeichnet das auf, vorzugsweise zusammen mit der Dokumentation nach § 6 Absatz 8 (' + G7 + ' Absatz 7). Wer das nicht oder nicht rechtzeitig tut, handelt nach § 22 Absatz 1 Nummer 5 GefStoffV ordnungswidrig. Eine Zwei-Monats-Regel wie in der Betriebssicherheitsverordnung gibt es hier nicht: § 14 Absatz 5 steht in der BetrSichV und gilt nur für Anhang 2 Abschnitt 2 bis 4 und Anhang 3.')),

  ('Zusammenarbeit und Fremdfirmen (§ 15)',
   p('Der Arbeitgeber darf Tätigkeiten mit Gefahrstoffen nur Fremdfirmen übertragen, „die über die Fachkenntnisse und Erfahrungen verfügen, die für diese Tätigkeiten erforderlich sind“; er informiert sie über Gefahrenquellen und spezifische Verhaltensregeln (' + G15 + ' Absatz 1). Kann die Tätigkeit Beschäftigte anderer Arbeitgeber gefährden, wirken alle Arbeitgeber bei der Gefährdungsbeurteilung zusammen, stimmen die Schutzmaßnahmen ab und dokumentieren das (§ 15 Absatz 2). Bei erhöhter Gefährdung ist ein Koordinator zu bestellen; ein Koordinator nach der Baustellenverordnung genügt (§ 15 Absatz 4). Das Explosionsschutzdokument muss zeigen, wie das umgesetzt wird (§ 6 Absatz 9 Nummer 5).')),

  ('Beispiel, von uns erstellt, kein amtliches Muster: Schreinerei Muster GmbH',
   p('Der Betrieb ist erfunden. Die Termine sind mit einem Skript berechnet. Die Zoneneinteilung ist eine Annahme zur Veranschaulichung, keine fachliche Einstufung.'),
   p('Schreinerei Muster GmbH: eine neue Absauganlage mit Filter für Holzstaub und ein neuer Spritzstand für Lacke mit Lösemitteln. Die Prüfung auf Explosionssicherheit nach Nummer 4.1 findet am 7. Januar 2027 statt, die erstmalige Inbetriebnahme am 11. Januar 2027.'),
   ul(['Explosionsgefährdung ermitteln und Dokument erstellen: vor dem 7. Januar 2027 (die Prüfung nach Nummer 4.1 berücksichtigt das Explosionsschutzkonzept; § 6 Absatz 4, 8, 9).',
     'Prüfung auf Explosionssicherheit vor Inbetriebnahme: 7. Januar 2027 (Anhang 2 Abschnitt 3 Nummer 4.1).',
     'Lüftungsanlage des Spritzstands, jährlich: 01/2028, 01/2029, 01/2030 und so weiter (Nummer 5.3).',
     'Geräte und Schutzsysteme, alle drei Jahre: 01/2030, 01/2033 (Nummer 5.2).',
     'Anlage insgesamt, alle sechs Jahre: spätestens 01/2033 (Nummer 5.1).',
     'Funktion und Wirksamkeit technischer Schutzmaßnahmen, mindestens jedes dritte Jahr: spätestens 01/2030 (§ 7 Absatz 7).']),
   p('Annahmen (nicht Gesetz): Im Filter und im Staubsammler gilt Zone 21 oder 22, je nach Betrieb und Staubablagerung; im Spritzstand Zone 1 oder 2 für Lösemitteldämpfe. Die Einschätzung gehört in das Dokument, nicht auf diese Seite.'),
   p('Die Fälligkeitsmonate sind aus den Mindestfristen „alle sechs Jahre“, „alle drei Jahre“ und „jährlich“ gerechnet und gelten als späteste Termine, nicht als empfohlene. Die Termine sind ab Januar 2027 gerechnet, dem Monat von Prüfung und Inbetriebnahme; das ist unsere Rechnung, kein Wortlaut des Textes.'),
   p('Zwei-Monats-Regel: Für die Prüfungen nach Anhang 2 Abschnitt 3 gilt eine Prüfung noch als fristgerecht, wenn sie spätestens zwei Monate nach dem Fälligkeitstermin erfolgt (§ 14 Absatz 5 Satz 6, § 16 Absatz 3), zum Beispiel 03/2028 statt 01/2028. Für die Überprüfung nach § 7 Absatz 7 GefStoffV gibt es diese Regel nicht. „Jedes dritte Jahr“ ab 01/2027 als 01/2030 zu rechnen, ist unsere Lesart, die strengere Rechnung; der Text nennt keinen Beginn.'),
   p('Instandhaltungskonzept: Legt der Betrieb statt der Prüfungen nach Nummer 5.2 und 5.3 ein Instandhaltungskonzept fest (Nummer 5.4), muss das Konzept bei der Prüfung nach Nummer 4.1 als geeignet bewertet werden, und die Arbeiten sind zu dokumentieren.')),

  ('Bußgelder und Strafen, nur wie die Gesetze sie nennen',
   ul(['GefStoffV § 22 Absatz 1 (ordnungswidrig im Sinne des § 26 Absatz 1 Nummer 8 Buchstabe b ChemG): Ordnungswidrig handelt unter anderem, wer „entgegen § 6 Absatz 8 Satz 1 eine Gefährdungsbeurteilung nicht, nicht richtig, nicht vollständig oder nicht rechtzeitig dokumentiert“ (Nummer 1a), „entgegen § 7 Absatz 7 Satz 1 die Funktion und die Wirksamkeit der technischen Schutzmaßnahmen nicht oder nicht rechtzeitig überprüft“ (Nummer 5), „das Rauchen oder die Verwendung von offenem Feuer oder offenem Licht nicht verbietet“ (Nummer 18, Anhang I Nummer 1.3 Absatz 2 Satz 1) oder einen Bereich nach Anhang I Nummer 1.5 Absatz 4 oder Nummer 1.6 Absatz 5 „nicht oder nicht richtig kennzeichnet“ (Nummer 19). Ebenso, wer „entgegen § 7 Absatz 1 eine Tätigkeit aufnehmen lässt“ (Nummer 3), also vor der Gefährdungsbeurteilung und den Schutzmaßnahmen.',
     'Höhe (' + C26 + ' Absatz 3): Fälle „des Absatzes 1 Nummer ... 8 Buchstabe b ...“ mit einer Geldbuße „bis zu fünfzigtausend Euro“. Fahrlässig höchstens die Hälfte, also 25.000 Euro (§ 17 Absatz 2 OWiG: Droht das Gesetz für vorsätzliches und fahrlässiges Handeln Geldbuße an, ohne im Höchstmaß zu unterscheiden, kann fahrlässiges Handeln nur mit der Hälfte des Höchstbetrages geahndet werden).',
     'BetrSichV § 22 Absatz 2 Nummer 6 und 7: „entgegen § 15 Absatz 1 Satz 1 nicht sicherstellt, dass eine überwachungsbedürftige Anlage geprüft wird“ (Nummer 6; das ist die Prüfung vor Inbetriebnahme und nach prüfpflichtiger Änderung. Anhang 2 Abschnitt 3 Nummer 4.1 ist dort nicht eigens genannt, die Zuordnung ist unsere Lesart) und die wiederkehrenden Prüfungen nach „Abschnitt 3 Nummer 5.1 Satz 1 bis 3 oder 4, Nummer 5.2 Satz 1 oder Nummer 5.3 Satz 1“ (Nummer 7). Ordnungswidrigkeit nach ÜAnlG § 32 Absatz 1 Nummer 14 Buchstabe a, bis zu 100.000 Euro (ÜAnlG § 32 Absatz 2), fahrlässig höchstens 50.000 Euro.',
     'BetrSichV § 22 Absatz 1 Nummer 8: „entgegen § 4 Absatz 4 nicht dafür sorgt, dass Arbeitsmittel, für die in § 14 oder in Abschnitt 3 dieser Verordnung Prüfungen vorgeschrieben sind, nur verwendet werden, wenn diese Prüfungen durchgeführt und dokumentiert wurden“: Ordnungswidrigkeit nach ' + AS25 + ' Absatz 1 Nummer 1, bis zu 5.000 Euro (§ 25 Absatz 2), fahrlässig höchstens 2.500 Euro.',
     'BetrSichV § 22 Absatz 3: Eine Unfall- oder Schadensanzeige nach § 19 Absatz 1 bei Anlagen nach Anhang 2 Abschnitt 3 Nummer 2, die nicht, nicht richtig, nicht vollständig oder nicht rechtzeitig erstattet wird: ÜAnlG § 32 Absatz 1 Nummer 14 Buchstabe b, bis zu 10.000 Euro („in den übrigen Fällen“, § 32 Absatz 2), fahrlässig höchstens 5.000 Euro.']),
   p('§ 6 Absatz 9 (Explosionsschutzdokument) und § 6 Absatz 4 stehen in § 22 GefStoffV nicht als eigener Tatbestand; die ganze Liste Nummer 1 bis 32 wurde durchgesehen, von § 6 sind nur Absatz 8 Satz 1 und Absatz 12 Satz 1 genannt. Das Explosionsschutzdokument ist nach dem Wortlaut Teil der „Dokumentation nach Absatz 8“ (§ 6 Absatz 9 Satz 1). Fehlt es, kann das deshalb als „nicht vollständig“ dokumentierte Gefährdungsbeurteilung nach Nummer 1a gelten. Ausdrücklich steht das so nicht im Text; es ist unsere Lesart.'),
   p('Strafen: § 22 Absatz 2 GefStoffV verweist bei Gefährdung von Leben oder Gesundheit eines anderen oder fremder Sachen von bedeutendem Wert auf ' + C27 + ' Absatz 2 bis 4: vorsätzlich Freiheitsstrafe bis zu fünf Jahren oder Geldstrafe (§ 27 Absatz 2), fahrlässig bis zu zwei Jahren oder Geldstrafe (§ 27 Absatz 4 Nummer 2). Für die Prüfpflichten nach BetrSichV § 22 Absatz 2 gilt: Wer beharrlich wiederholt oder vorsätzlich handelt und dadurch Leben oder Gesundheit eines anderen oder fremde Sachen von bedeutendem Wert gefährdet, ist nach ' + U33 + ' strafbar (' + B23 + ' Absatz 2), Freiheitsstrafe bis zu einem Jahr oder Geldstrafe.'),
   p('Nicht bestätigt: tatsächlich verhängte Bußgelder und Strafen (Text gelesen, Fälle nicht) und Versicherungsfolgen.')),

  ('Häufige Fehler',
   ol(['Kein Explosionsschutzdokument, obwohl Staub oder Lösemitteldämpfe auftreten (§ 6 Absatz 4 und 9).',
     'Dokument ohne Zoneneinteilung oder ohne Aussage, ob eingeteilt wurde (§ 6 Absatz 9 Nummer 3).',
     'Geräte ohne passende Kategorie in der Zone (Anhang I Nummer 1.8 Absatz 3).',
     'Staubablagerungen nicht berücksichtigt (Nummer 1.7).',
     'Prüfung vor Inbetriebnahme versäumt (Anhang 2 Abschnitt 3 Nummer 4.1).',
     'Prüfungen von Lüftung und Gaswarneinrichtung nicht jährlich (Nummer 5.3).',
     'Dokument nach einem Umbau nicht aktualisiert (§ 6 Absatz 10).',
     'Fremdfirmen nicht eingebunden (§ 15).',
     'Kennzeichnung der Zugänge fehlt (Anhang I Nummer 1.6 Absatz 5).',
     'Prüfer ohne die geforderte Qualifikation (Nummer 3.1 bis 3.3).'])),

  ('Was Sie noch prüfen sollten',
   ol(['Die TRGS 720 ff. (Gefährliche explosionsfähige Atmosphäre), die TRBS 1201 Teil 1 (baua.de, HTTP 403, von uns nicht gelesen) und die ' + D113 + ' (Empfehlung, kein Gesetz; Inhalt nicht gelesen): Muster, Zonenbeispiele. Wer die nach § 20 Absatz 4 bekannt gegebenen Regeln einhält, kann „in der Regel“ davon ausgehen, die Anforderungen zu erfüllen (§ 7 Absatz 2 GefStoffV); weicht man ab, ist das in der Dokumentation zu begründen (§ 6 Absatz 8 Satz 2 Nummer 6).',
     'Ob Ihre Anlage unter § 18 Absatz 1 Satz 1 Nummer 3 bis 7 BetrSichV fällt (Gasfüllanlagen, Lageranlagen, Füllstellen, Tankstellen, Flugfeldbetankungsanlagen): dann gilt für die Prüfungen nach Nummer 4.1 und 5.1 die zugelassene Überwachungsstelle.',
     'Ob eine überwachungsbedürftige Anlage nach Anhang 2 Abschnitt 3 in Ihrem Betrieb tatsächlich vorliegt. Die Verordnung definiert „Anlagen in explosionsgefährdeten Bereichen“ als „die Gesamtheit der explosionsschutzrelevanten Arbeitsmittel einschließlich der Verbindungselemente sowie der explosionsschutzrelevanten Gebäudeteile“ (Nummer 2); die Abgrenzung im Einzelfall haben wir nicht geprüft.',
     'Ob Landesrecht, Brandschutzkonzept oder Versicherung zusätzliche Anforderungen stellen (Landesrecht zu Brandschutz, Baurecht und Lageranlagen nicht gelesen).',
     'Wie Ihre Berufsgenossenschaft Vorgaben macht, und ob sie Muster für das Dokument hat (nicht gelesen).',
     'Die konkreten Prüfintervalle für Geräte nach Herstellerangaben.',
     'Ob Ihr Staub oder Ihr Lösemittel explosionsfähig ist: Kenngrößen aus dem Sicherheitsdatenblatt oder von Prüfstellen (nicht gelesen).',
     'Ob das Explosionsschutzdokument bei jeder Überarbeitung als neues oder als fortgeführtes Dokument zu führen ist: Die Form ist ungeregelt.',
     'Anhang III GefStoffV (organische Peroxide) haben wir nicht gelesen.'])),

  ('Verwandte Seiten', ul([GGB, GGS, GGV, GUW, GAM, GBR,
     gl('regalpruefung-lagereinrichtungen', 'Regalprüfung: Regale und Lagereinrichtungen prüfen')])),
 ],
 faq=[
  ('Muss jeder Betrieb ein Explosionsschutzdokument haben?', 'Nein, nur wenn die Gefährdungsbeurteilung zeigt, dass gefährliche explosionsfähige Gemische auftreten können. Dann sind diese Gefährdungen im Explosionsschutzdokument „besonders auszuweisen“ (§ 6 Absatz 4 und 9 GefStoffV).'),
  ('Ist das ein eigenes Dokument oder Teil der Gefährdungsbeurteilung?', 'Ein besonders ausgewiesener Teil der Dokumentation der Gefährdungsbeurteilung. Die Zoneneinteilung „ist in der Dokumentation der Gefährdungsbeurteilung (Explosionsschutzdokument) zu dokumentieren“ (§ 6 Absatz 9; Anhang I Nummer 1.7).'),
  ('Was muss mindestens im Dokument stehen?', 'Sechs Punkte: Ermittlung und Bewertung, Explosionsschutzkonzept, Zoneneinteilung, Maßnahmen nach § 12, Umsetzung von § 15, Überprüfungen und Prüfungen (§ 6 Absatz 9 Nummer 1 bis 6).'),
  ('Wer darf es erstellen?', 'Nur fachkundige Personen; fehlt das Wissen, ist fachkundige Beratung nötig, zum Beispiel durch die Fachkraft für Arbeitssicherheit (§ 6 Absatz 11).'),
  ('Wann muss es fertig sein?', 'Die Dokumentation der Gefährdungsbeurteilung ist „erstmals vor Aufnahme der Tätigkeit“ zu erstellen (§ 6 Absatz 8 Satz 1).'),
  ('Wie oft muss ich es aktualisieren?', '„Regelmäßig“ überprüfen und bei Bedarf aktualisieren; „umgehend“ aktualisieren bei maßgeblichen Veränderungen oder neuen Informationen. Eine feste Zahl nennt die Verordnung nicht (§ 6 Absatz 10).'),
  ('Was sind Zonen?', 'Bereiche, in denen gefährliche explosionsfähige Atmosphäre auftreten kann, eingeteilt nach Häufigkeit und Dauer: Zonen 0 bis 2 für Gase, Dämpfe und Nebel, Zonen 20 bis 22 für Stäube (Anhang I Nummer 1.7).'),
  ('Muss ich zwingend Zonen einteilen?', 'Nummer 1.6 Absatz 3 sagt: Der Arbeitgeber „kann“ in Zonen einteilen. Im Dokument muss aber stehen, „ob und welche“ Bereiche eingeteilt wurden (§ 6 Absatz 9 Nummer 3). Für nicht eingeteilte Bereiche legt der Arbeitgeber die Maßnahmen aus der Gefährdungsbeurteilung fest (Nummer 1.8 Absatz 4).'),
  ('Welche Geräte darf ich in welcher Zone verwenden?', 'Zone 0 oder 20: Kategorie 1; Zone 1 oder 21: Kategorie 1 oder 2; Zone 2 oder 22: Kategorie 1, 2 oder 3 (Anhang I Nummer 1.8 Absatz 3).'),
  ('Welche Prüfungen sind Pflicht?', 'Auf Explosionssicherheit vor Inbetriebnahme und nach prüfpflichtiger Änderung; wiederkehrend alle sechs Jahre; Geräte und Schutzsysteme alle drei Jahre; Lüftung, Gaswarneinrichtung und Inertisierung jährlich (BetrSichV Anhang 2 Abschnitt 3 Nummer 4.1, 5.1 bis 5.3).'),
  ('Gilt das auch für kleine Betriebe?', 'Ja, die Dokumentation gilt „unabhängig von der Zahl der Beschäftigten“ (§ 6 Absatz 8 Satz 1). Ob eine Anlage in einem explosionsgefährdeten Bereich liegt, hängt vom Gemisch ab, nicht von der Betriebsgröße.'),
  ('Wer darf die Prüfungen durchführen?', 'Für Nummer 4.1 und 5.1 eine zugelassene Überwachungsstelle oder eine zur Prüfung befähigte Person mit den Qualifikationen der Nummer 3.3. Bei der Prüfung vor Inbetriebnahme genügt für Lüftungs-, Gaswarn- und Inertisierungseinrichtungen und für Geräte, Schutzsysteme und Vorrichtungen eine Person nach Nummer 3.1. Bei Anlagen nach § 18 Absatz 1 Satz 1 Nummer 3 bis 7 BetrSichV (Gasfüllanlagen, Lageranlagen, Füllstellen, Tankstellen, Flugfeldbetankungsanlagen) prüft nach Nummer 4.1 und 5.1 nur die zugelassene Überwachungsstelle; die wiederkehrenden Prüfungen nach Nummer 5.2 und 5.3 darf auch dort eine befähigte Person nach Nummer 3.1 durchführen.'),
  ('Kann ich die jährlichen und dreijährigen Prüfungen ersetzen?', 'Ja, durch ein gleichwertiges, dokumentiertes Instandhaltungskonzept, dessen Eignung bei der Prüfung nach Nummer 4.1 bewertet wird (Nummer 5.4).'),
  ('Was ist mit der Prüfung nach einer Reparatur?', 'Geräte, Schutzsysteme und Sicherheits-, Kontroll- oder Regelvorrichtungen im Sinne der Richtlinie 2014/34/EU dürfen nach der Instandsetzung eines Teils, von dem der Explosionsschutz abhängt, erst nach einer Prüfung wieder in Betrieb genommen werden. Sie darf eine behördlich anerkannte befähigte Person nach Nummer 3.2 durchführen. Das gilt nicht, wenn der Hersteller prüft und die Übereinstimmung bestätigt (Nummer 4.2).'),
  ('Was gilt für Fremdfirmen im Ex-Bereich?', 'Nur Firmen mit den erforderlichen Fachkenntnissen und Erfahrungen beauftragen, über Gefahrenquellen und spezifische Verhaltensregeln informieren, Gefährdungsbeurteilungen abstimmen und das dokumentieren; bei erhöhter Gefährdung einen Koordinator bestellen (§ 15 GefStoffV).'),
  ('Muss ich den Ex-Bereich kennzeichnen?', 'Ja, an den Zugängen mit dem Warnzeichen nach Anhang III der Richtlinie 1999/92/EG (Anhang I Nummer 1.6 Absatz 5).'),
  ('Darf in einem Ex-Bereich geraucht werden?', 'Nein. In Arbeitsbereichen mit Brand- oder Explosionsgefährdungen sind Rauchen, offenes Feuer und offenes Licht zu verbieten, Unbefugten ist das Betreten zu verbieten, und auf die Verbote ist deutlich erkennbar und dauerhaft hinzuweisen. Fehlt das Verbot, ist das eine Ordnungswidrigkeit (Anhang I Nummer 1.3 Absatz 2; § 22 Absatz 1 Nummer 18 GefStoffV).'),
  ('Wie lange muss ich Prüfunterlagen aufbewahren?', 'Aufzeichnungen und Prüfbescheinigungen der Prüfungen auf Explosionssicherheit während der gesamten Verwendungsdauer am Betriebsort; sie sind der Behörde auf Verlangen vorzulegen (§ 17 Absatz 1 BetrSichV). Das gilt, weil diese Prüfungen solche nach §§ 15 und 16 sind (Anhang 2 ist „zu den §§ 15 und 16“). Für die Überprüfung nach § 7 Absatz 7 GefStoffV nennt die Verordnung keine Aufbewahrungsfrist, nur „vorzugsweise zusammen mit der Dokumentation nach § 6 Absatz 8“.'),
  ('Welche Fristen gelten für die Funktion technischer Schutzmaßnahmen?', 'Regelmäßig, mindestens jedes dritte Jahr, aufzeichnen und vorzugsweise zusammen mit der Dokumentation aufbewahren (§ 7 Absatz 7 GefStoffV). Eine Zwei-Monats-Regel gibt es dafür nicht.'),
  ('Was kostet ein Verstoß?', 'Dokumentation der Gefährdungsbeurteilung und Wirksamkeitsprüfung: bis 50.000 Euro, fahrlässig bis 25.000 Euro (§ 22 Absatz 1 Nummer 1a und 5 GefStoffV, § 26 Absatz 3 ChemG, § 17 Absatz 2 OWiG). Fehlende Prüfung auf Explosionssicherheit: bis 100.000 Euro, fahrlässig bis 50.000 Euro (BetrSichV § 22 Absatz 2 Nummer 6 und 7; ÜAnlG § 32 Absatz 2). Weitere Fälle und Strafen stehen im Abschnitt zu den Bußgeldern.'),
  ('Gilt das für Mehl, Holz, Zucker, Metallstaub?', 'Es gilt für alle Stoffe, die explosionsfähige Gemische bilden können (§ 6 Absatz 4 Satz 3). Welche Stoffe das konkret sind, ist keine Liste im Gesetz; das ist Sache der Gefährdungsbeurteilung.'),
  ('Was kostet Quickler?', PRICE),
 ])

# Das Problem / So löst Quickler das (17 Dec 2026)
solve(GUIDE,
 ptitle='Sechs, drei, ein und drei Jahre: vier Fristen für ein Dokument',
 ptext='Explosionsgefährdungen sind „besonders auszuweisen (Explosionsschutzdokument)“ (GefStoffV § 6 Absatz 9), und das Dokument muss auch zeigen, welche Überprüfungen und Prüfungen durchzuführen sind. Die Fristen laufen nebeneinander: Prüfung auf Explosionssicherheit mindestens alle sechs Jahre, Geräte und Schutzsysteme mindestens alle drei Jahre, Lüftungs-, Gaswarn- und Inertisierungseinrichtungen jährlich, die Überprüfung der Schutzmaßnahmen mindestens jedes dritte Jahr. Statt der Drei- und Einjahresprüfungen kann ein gleichwertiges Instandhaltungskonzept treten.',
 stitle='Zonen, Prüfungen und Überprüfungen je Bereich festhalten',
 s1='Bauen Sie den Check aus Ihrem Explosionsschutzdokument. Die Fragen je Bereich: in Zonen eingeteilt und in welche, Geräte mit Kategorie, Datum der letzten Prüfung auf Explosionssicherheit, Monat und Jahr der nächsten, Datum der Überprüfung der Schutzmaßnahmen.',
 s2='Senden Sie den Check an die Person, die den Bereich betreut, und lassen Sie ihn sich an den Tagen wiederholen, die Sie wählen, zum Beispiel jährlich.',
 s3='Die Person fotografiert die Kennzeichnung der Zugänge und die Typenschilder der Geräte und sagt per Sprachnachricht, ob sich im Bereich etwas verändert hat.',
 s4='Je Bereich stehen Zone, Gerätekategorie und die Daten der Prüfungen nebeneinander, jede Antwort mit Foto, Absender und Zeit. Eine Veränderung im Bereich steht im Protokoll, damit Sie daran sehen, ob das Dokument zu aktualisieren ist.',
 s5='Teilen Sie den Link, den jeder ohne Login öffnen kann, mit der Fremdfirma oder dem Prüfer, oder laden Sie das Protokoll als PDF oder Word herunter.',
 closing='Es teilt keine Zonen ein, wählt keine Geräte, prüft nicht auf Explosionssicherheit und spricht nicht für die Behörde oder die Berufsgenossenschaft.',
)
