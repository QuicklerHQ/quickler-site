# German law guide: Mutterschutz im Betrieb (5 Dec 2026). Reviewed note:
# areas/website/country-notes/de-mutterschutz-gefaehrdungsbeurteilung.md, review log de-l4-review-mutterschutz.md.
# Sources: MuSchG, full text as on gesetze-im-internet.de on 5 Dec 2026 ("Zuletzt geaendert durch Art. 13 G v. 22.12.2025 I Nr. 371");
# ArbSchG §§ 5, 22; OWiG § 17; SGB IV § 7; ArbZG § 10; AAG § 1, same day. SGB VII § 17 and BBiG § 26 are named in text only.
from country_guides_de_common import base, PRICE, gl, gii, ol, ul, p, a, solve

def M(n, label=None): return gii(f'muschg_2018/__{n}.html', label or f'§ {n}')
M1, M2, M3, M4, M5, M6, M7 = M(1), M(2), M(3), M(4), M(5), M(6), M(7)
M9, M10, M11, M12, M13, M14, M15, M16, M17 = M(9), M(10), M(11), M(12), M(13), M(14), M(15), M(16), M(17)
M18, M19, M20, M23, M24, M25, M26, M27, M28, M29, M30, M31, M32, M33 = (M(n) for n in (18, 19, 20, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33))
AS5 = gii('arbschg/__5.html', 'ArbSchG § 5')
AS22 = gii('arbschg/__22.html', 'ArbSchG § 22')
O17 = gii('owig_1968/__17.html', 'OWiG § 17')
S7 = gii('sgb_4/__7.html', 'SGB IV § 7')
Z10 = gii('arbzg/__10.html', 'ArbZG § 10')
AAG = gii('aufag/__1.html', 'AAG § 1')
GGB = gl('gefaehrdungsbeurteilung', 'Gefährdungsbeurteilung')
GGS = gl('gefaehrdungsbeurteilung-gefahrstoffe-sicherheitsdatenblatt', 'Gefahrstoffe und Sicherheitsdatenblatt')
GGV = gl('gefahrstoffverzeichnis', 'Gefahrstoffverzeichnis')
GIF = gl('belehrung-infektionsschutzgesetz-43', 'Belehrung nach dem Infektionsschutzgesetz')
GLE = gl('leitern-und-tritte-pruefen', 'Leitern und Tritte prüfen')
GUW = gl('unterweisung-arbeitsschutz', 'Unterweisung')
GUW2 = gl('unterweisung-arbeitsschutz', 'Unterweisung im Arbeitsschutz')
GEH = gl('erste-hilfe-im-betrieb-ersthelfer', 'Erste Hilfe im Betrieb')

GUIDE = base('mutterschutz-gefaehrdungsbeurteilung',
 eyebrow='Leitfaden · Mutterschutz',
 title='Mutterschutz im Betrieb: Gefährdungsbeurteilung, Meldung, Fristen | Quickler',
 desc='Anlasslose Gefährdungsbeurteilung nach § 10 MuSchG, Schutzmaßnahmen in fester Rangfolge, unverzügliche Meldung an die Aufsichtsbehörde, Arbeitszeit, Schutzfristen, Aufbewahrung und Bußgelder bis 30.000 Euro, mit Gesetzesstand vom 5. Dezember 2026.',
 h1='Mutterschutz im Betrieb: Gefährdungsbeurteilung, Schutzmaßnahmen, Meldung und Fristen nach dem MuSchG.',
 lede='Die Gefährdungsbeurteilung nach dem Mutterschutzgesetz ist für jede Tätigkeit zu machen, auch wenn keine Mitarbeiterin schwanger ist. Sobald eine Frau mitteilt, dass sie schwanger ist oder stillt, muss der Arbeitgeber unverzüglich Schutzmaßnahmen festlegen und die Aufsichtsbehörde benachrichtigen. Hier lesen Sie, für wen das Gesetz gilt, was die Beurteilung enthält, in welcher Rangfolge Sie schützen, was Sie melden, dokumentieren und wie lange Sie aufbewahren, wie Arbeitszeit, Schutzfristen und Kündigungsverbot geregelt sind und welche Bußgelder das Gesetz nennt. Mit erfundenem Beispiel, Vorlage und Checkliste. Grundlage ist das MuSchG, wie gesetze-im-internet.de es am 5. Dezember 2026 zeigt. Dies ist ein praktischer Leitfaden, keine Rechtsberatung.',
 take=['Beurteilen Sie jede Tätigkeit nach Art, Ausmaß und Dauer der Gefährdung für schwangere und stillende Frauen und ihre Kinder, auch ohne dass jemand schwanger ist (§ 10 Abs. 1). Bei gleichartigen Arbeitsbedingungen reicht eine Beurteilung.',
  'Legen Sie nach der Mitteilung einer Frau unverzüglich die Schutzmaßnahmen fest und bieten Sie ihr ein Gespräch an. Bis dahin darf sie nur Tätigkeiten ausüben, für die die Schutzmaßnahmen getroffen sind (§ 10 Abs. 2 und 3).',
  'Halten Sie die Rangfolge ein: erst Umgestaltung, dann Arbeitsplatzwechsel, zuletzt das betriebliche Beschäftigungsverbot (§ 13 Abs. 1).',
  'Benachrichtigen Sie die Aufsichtsbehörde unverzüglich über Schwangerschaft oder Stillen (§ 27 Abs. 1). Welche Behörde zuständig ist, bestimmt das Landesrecht.',
  'Dokumentieren Sie Beurteilung, Maßnahmen, Überprüfung und Gesprächsangebot und informieren Sie alle Beschäftigten über das Ergebnis (§ 14).',
  'Bewahren Sie die Unterlagen mindestens bis zum Ablauf von zwei Jahren nach der letzten Eintragung auf (§ 27 Abs. 5). Die Einträge können Sie mit Quickler per WhatsApp oder Telegram erfassen.'],
 panels=[
  ('Die Antwort in Kürze', ul([
    'Die Gefährdungsbeurteilung nach dem MuSchG ist <strong>anlasslos</strong>: Sie gehört zur Beurteilung der Arbeitsbedingungen nach ' + AS5 + ' und ist „für jede Tätigkeit“ zu machen (' + M10 + ' Abs. 1), nicht erst, wenn eine Mitarbeiterin schwanger ist. Eine Mindestzahl von Beschäftigten oder eine Ausnahme für kleine Betriebe nennt das Gesetz nicht.',
    'Sobald eine Frau mitteilt, dass sie schwanger ist oder stillt, muss der Arbeitgeber <strong>unverzüglich</strong> die erforderlichen Schutzmaßnahmen festlegen und ihr ein Gespräch über weitere Anpassungen anbieten (§ 10 Abs. 2). Bis dahin darf sie nur Tätigkeiten ausüben, für die die Schutzmaßnahmen getroffen sind (§ 10 Abs. 3).',
    'Die Schutzmaßnahmen haben eine feste Rangfolge: erst <strong>Umgestaltung</strong>, dann <strong>Arbeitsplatzwechsel</strong>, zuletzt das <strong>betriebliche Beschäftigungsverbot</strong> (' + M13 + ' Abs. 1).',
    'Der Arbeitgeber muss die <strong>Aufsichtsbehörde unverzüglich benachrichtigen</strong>, wenn eine Frau ihm die Schwangerschaft oder das Stillen mitgeteilt hat (' + M27 + ' Abs. 1). Welche Behörde zuständig ist, bestimmt das Landesrecht (' + M29 + ' Abs. 1).',
    'Die Unterlagen nach § 27 Abs. 3 sind „mindestens bis zum Ablauf von zwei Jahren nach der letzten Eintragung“ aufzubewahren (§ 27 Abs. 5).',
    'Verstöße sind Ordnungswidrigkeiten mit Geldbußen bis 5.000 Euro oder bis 30.000 Euro je nach Tatbestand (' + M32 + ' Abs. 2). Bestimmte vorsätzliche Verstöße, die die Gesundheit von Frau oder Kind gefährden, sind Straftaten (' + M33 + ').']),
   p('Stand: 5. Dezember 2026. Dies ist eine Erklärung, keine Rechtsberatung. Grundlage ist das Mutterschutzgesetz (MuSchG) in der Fassung, die gesetze-im-internet.de am 5. Dezember 2026 zeigt („Zuletzt geändert durch Art. 13 G v. 22.12.2025 I Nr. 371“). Paragraphen ohne Gesetzesangabe sind solche des MuSchG. Was wir nicht lesen konnten, steht am Ende unter „Was wir nicht bestätigen können“ und wird im Text nicht als Tatsache behauptet.'),
   p('<strong>Gelesen</strong> haben wir das MuSchG im vollständigen Text sowie ' + AS5 + ', ArbSchG § 6 und ' + AS22 + ', ' + O17 + ', ' + S7 + ', ' + Z10 + ' und ' + AAG + ', alle am 5. Dezember 2026 auf gesetze-im-internet.de. <strong>Nicht gelesen</strong> haben wir die Regeln des Ausschusses für Mutterschutz im Gemeinsamen Ministerialblatt, Landesrecht und Formulare der Länder sowie Handreichungen von Ministerien und Berufsgenossenschaften. Ihr Inhalt wird hier nicht behauptet.')),

  ('1. Für wen gilt das Gesetz und wer ist Arbeitgeber?', p(
    '<strong>Die Frauen.</strong> Das Gesetz „schützt die Gesundheit der Frau und ihres Kindes am Arbeits-, Ausbildungs- und Studienplatz während der Schwangerschaft, nach der Entbindung und in der Stillzeit“ (' + M1 + ' Abs. 1 Satz 1). Es gilt „für Frauen in einer Beschäftigung im Sinne von § 7 Absatz 1 des Vierten Buches Sozialgesetzbuch“ (§ 1 Abs. 2 Satz 1). Dort heißt es: „Beschäftigung ist die nichtselbständige Arbeit, insbesondere in einem Arbeitsverhältnis. Anhaltspunkte für eine Beschäftigung sind eine Tätigkeit nach Weisungen und eine Eingliederung in die Arbeitsorganisation des Weisungsgebers.“ Eine Mindeststundenzahl oder Betriebsgröße nennt § 1 nicht.',
    '<strong>Weitere Gruppen</strong> (§ 1 Abs. 2 Satz 2), unabhängig von einem Beschäftigungsverhältnis:'),
   ol(['Frauen in betrieblicher Berufsbildung und Praktikantinnen im Sinne von § 26 BBiG,',
    'Frauen mit Behinderung in einer Werkstatt für behinderte Menschen,',
    'Entwicklungshelferinnen (ohne §§ 18 bis 22),',
    'Freiwillige nach dem Jugendfreiwilligendienstegesetz oder dem Bundesfreiwilligendienstgesetz,',
    'Mitglieder geistlicher Genossenschaften, Diakonissen und ähnliche,',
    'Frauen in Heimarbeit und Gleichgestellte, soweit sie am Stück mitarbeiten (die §§ 10 und 14 gelten für sie nicht),',
    'arbeitnehmerähnliche Personen (ohne §§ 18, 19 Abs. 2 und 20),',
    'Schülerinnen und Studentinnen, soweit die Ausbildungsstelle Ort, Zeit und Ablauf der Ausbildungsveranstaltung verpflichtend vorgibt oder sie ein verpflichtend vorgegebenes Praktikum ableisten (ohne §§ 17 bis 24).']),
   p('<strong>Nicht erfasst.</strong> „Das Gesetz gilt nicht für Beamtinnen und Richterinnen“ (§ 1 Abs. 3 Satz 1); für Soldatinnen nur, wenn sie „aufgrund dienstlicher Anordnung oder Gestattung außerhalb des Geschäftsbereiches des Bundesministeriums der Verteidigung tätig“ werden (Satz 2). Selbstständige sind in § 1 Abs. 2 nicht aufgezählt. Minijobs, Geschäftsführerinnen und Leiharbeit nennt das MuSchG nicht; die Einordnung folgt dem Maßstab des ' + S7 + ' Abs. 1.',
    '<strong>Jede Person.</strong> „Dieses Gesetz gilt für jede Person, die schwanger ist, ein Kind geboren hat oder stillt“ (§ 1 Abs. 4 Satz 1).',
    '<strong>Arbeitgeber</strong> ist „die natürliche oder juristische Person oder die rechtsfähige Personengesellschaft, die Personen nach § 1 Absatz 2 Satz 1 beschäftigt“ (' + M2 + ' Abs. 1 Satz 1). Gleichgestellt sind unter anderem der Ausbildungsbetrieb, der Träger der Werkstatt, die Einrichtung des Freiwilligendienstes, Auftraggeber und Zwischenmeister bei Heimarbeit und die Ausbildungsstelle bei Schülerinnen und Studentinnen (Satz 2).',
    '<strong>Wichtige Begriffe.</strong>'),
   ul(['<em>Beschäftigungsverbot</em> ist „nur ein Beschäftigungsverbot nach den §§ 3 bis 6, 10 Absatz 3, § 13 Absatz 1 Nummer 3 und § 16“ (§ 2 Abs. 3 Satz 1).',
    '<em>Alleinarbeit</em> liegt vor, „wenn der Arbeitgeber eine Frau an einem Arbeitsplatz in seinem räumlichen Verantwortungsbereich beschäftigt, ohne dass gewährleistet ist, dass sie jederzeit den Arbeitsplatz verlassen oder Hilfe erreichen kann“ (§ 2 Abs. 4).',
    '<em>Entbindung</em> ist „eine Lebend- oder eine Totgeburt“; die Regeln zur Entbindung gelten bei einer Fehlgeburt ab der 13. Schwangerschaftswoche entsprechend, soweit nichts Abweichendes geregelt ist (§ 2 Abs. 6).'])),

  ('2. Die anlasslose Gefährdungsbeurteilung (§ 10 Abs. 1)', p(
    '<strong>Was verlangt ist.</strong> „Im Rahmen der Beurteilung der Arbeitsbedingungen nach § 5 des Arbeitsschutzgesetzes hat der Arbeitgeber für jede Tätigkeit“'),
   ol(['„die Gefährdungen nach Art, Ausmaß und Dauer zu beurteilen, denen eine schwangere oder stillende Frau oder ihr Kind ausgesetzt ist oder sein kann“, und',
    'zu ermitteln, ob für eine schwangere oder stillende Frau oder ihr Kind voraussichtlich (a) keine Schutzmaßnahmen erforderlich sein werden, (b) eine Umgestaltung der Arbeitsbedingungen nach § 13 Abs. 1 Nr. 1 erforderlich sein wird oder (c) eine Fortführung der Tätigkeit der Frau an diesem Arbeitsplatz nicht möglich sein wird.']),
   p('Das Wort „anlasslos“ steht nicht im Gesetz. Es beschreibt, dass Absatz 1 keine Mitteilung voraussetzt („ausgesetzt ist oder sein kann“), während Absatz 2 ausdrücklich an die Mitteilung anknüpft.',
    '<strong>Gleichartige Tätigkeiten.</strong> „Bei gleichartigen Arbeitsbedingungen ist die Beurteilung eines Arbeitsplatzes oder einer Tätigkeit ausreichend“ (§ 10 Abs. 1 Satz 2; gleichlautend ' + AS5 + ' Abs. 2 Satz 2). Mehr zur allgemeinen Beurteilung in unserem Leitfaden zur ' + GGB + '.',
    '<strong>Wann sie entfällt.</strong> Die Pflicht entfällt, „wenn gemäß einer zu diesem Zweck nach § 30 Absatz 4 veröffentlichten Regel oder Erkenntnis des Ausschusses für Mutterschutz eine schwangere oder stillende Frau die Tätigkeit nicht ausüben oder einer Arbeitsbedingung nicht ausgesetzt sein darf“ (§ 10 Abs. 1 Satz 3). Welche solchen Regeln es gibt, haben wir nicht gelesen.',
    '<strong>Wie oft?</strong> Eine Wiederholungsfrist nennt das Gesetz nicht. Der Arbeitgeber hat die Maßnahmen aber „auf ihre Wirksamkeit zu überprüfen und erforderlichenfalls den sich ändernden Gegebenheiten anzupassen“ (' + M9 + ' Abs. 1 Satz 2). Anlass zur Überarbeitung sind also Änderungen (neue Tätigkeit, neue Arbeitsmittel oder Stoffe, neue Schichten), kein Kalenderdatum.',
    '<strong>Wer beurteilt?</strong> Verpflichtet ist der Arbeitgeber. Er „kann zuverlässige und fachkundige Personen schriftlich damit beauftragen, ihm obliegende Aufgaben nach diesem Unterabschnitt in eigener Verantwortung wahrzunehmen“ (§ 9 Abs. 5). Der Unterabschnitt umfasst die §§ 9 bis 15. „Fachkundig“ definiert das MuSchG nicht; Fachkraft für Arbeitssicherheit und Betriebsarzt kommen im Gesetzestext nicht vor. Ob sie nach anderen Vorschriften einzubeziehen sind, haben wir nicht geprüft.',
    '<strong>Maßstab.</strong> Maßnahmen und Beurteilung müssen „dem Stand der Technik, der Arbeitsmedizin und der Hygiene sowie den sonstigen gesicherten wissenschaftlichen Erkenntnissen entsprechen“ (§ 9 Abs. 4 Satz 1). Die vom Ausschuss für Mutterschutz veröffentlichten Regeln sind „zu berücksichtigen; bei Einhaltung dieser Regeln und bei Beachtung dieser Erkenntnisse ist davon auszugehen, dass die in diesem Gesetz gestellten Anforderungen erfüllt sind“ (§ 9 Abs. 4 Satz 2).')),

  ('3. Die unverantwortbare Gefährdung und die Gestaltungspflichten (§ 9)', p(
    'Der Arbeitgeber hat die Arbeitsbedingungen „so zu gestalten, dass Gefährdungen einer schwangeren oder stillenden Frau oder ihres Kindes möglichst vermieden werden und eine unverantwortbare Gefährdung ausgeschlossen wird“ (§ 9 Abs. 2 Satz 1). „Eine Gefährdung ist unverantwortbar, wenn die Eintrittswahrscheinlichkeit einer Gesundheitsbeeinträchtigung angesichts der zu erwartenden Schwere des möglichen Gesundheitsschadens nicht hinnehmbar ist“ (Satz 2). Sie „gilt als ausgeschlossen, wenn der Arbeitgeber alle Vorgaben einhält, die aller Wahrscheinlichkeit nach dazu führen, dass die Gesundheit einer schwangeren oder stillenden Frau oder ihres Kindes nicht beeinträchtigt wird“ (Satz 3).',
    'Weitere Pflichten aus § 9:'),
   ul(['<strong>Weiterarbeit ermöglichen</strong> (Abs. 1 Satz 3): „Soweit es nach den Vorschriften dieses Gesetzes verantwortbar ist, ist der Frau auch während der Schwangerschaft, nach der Entbindung und in der Stillzeit die Fortführung ihrer Tätigkeiten zu ermöglichen.“ Nachteile „sollen vermieden oder ausgeglichen werden“ (Satz 4).',
    '<strong>Unterbrechen und Ausruhen</strong> (Abs. 3): Die Frau muss ihre Tätigkeit, soweit erforderlich, kurz unterbrechen und sich „während der Pausen und Arbeitsunterbrechungen unter geeigneten Bedingungen hinlegen, hinsetzen und ausruhen“ können.',
    '<strong>Kosten</strong> (Abs. 6): „Kosten für Maßnahmen nach diesem Gesetz darf der Arbeitgeber nicht den Personen auferlegen, die bei ihm beschäftigt sind.“ Zeugnisse, die die Frau auf Verlangen des Arbeitgebers vorlegt, bezahlt der Arbeitgeber.'])),

  ('4. Die Prüfliste: was §§ 11 und 12 verbieten', p(
    'Die §§ 11 (Schwangere) und 12 (Stillende) sind die Checkliste für jede Tätigkeit. Die meisten Verbote gelten „in einem Maß“, das „eine unverantwortbare Gefährdung darstellt“; sie gelten also nicht für jeden Kontakt, sondern ab diesem Maß. Die Beispiele in den Absätzen 1 bis 5 stehen unter „insbesondere“ und sind nicht abschließend; die Liste der Tempoarbeiten (§ 11 Abs. 6, § 12 Abs. 5) ist dagegen fest.',
    '<strong>Schwangere Frauen (' + M11 + ').</strong>',
    '<strong>Gefahrstoffe (Abs. 1).</strong> Eine unverantwortbare Gefährdung liegt insbesondere vor bei Gefahrstoffen, die nach Anhang I der Verordnung (EG) Nr. 1272/2008 zu bewerten sind als reproduktionstoxisch (Kategorie 1A, 1B oder 2 oder Zusatzkategorie Laktation), keimzellmutagen (1A, 1B), karzinogen (1A, 1B), spezifisch zielorgantoxisch nach einmaliger Exposition (Kategorie 1) oder akut toxisch (Kategorie 1, 2 oder 3); außerdem bei Blei und Bleiderivaten, soweit sie vom Körper aufgenommen werden können, und bei Stoffen, die auch bei Einhaltung der arbeitsplatzbezogenen Vorgaben möglicherweise fruchtschädigend sind. Satz 3 nennt, wann die Gefährdung insbesondere als ausgeschlossen gilt (Einhaltung der arbeitsplatzbezogenen Vorgaben bei als sicher bewerteten Stoffen oder keine Überwindung der Plazentaschranke, jeweils nur ohne Laktationseinstufung). Die Einstufungen stehen im Sicherheitsdatenblatt; siehe ' + GGS + ' und ' + GGV + '.',
    '<strong>Biostoffe (Abs. 2).</strong> Verboten ist der Kontakt mit Biostoffen der Risikogruppe 2, 3 oder 4 „in einem Maß“, das eine unverantwortbare Gefährdung darstellt, insbesondere mit Risikogruppe 4 sowie „mit Rötelnvirus oder mit Toxoplasma“. Das gilt auch, wenn der Kontakt therapeutische Maßnahmen nötig machen kann, die selbst unverantwortbar gefährden. Die Gefährdung gilt insbesondere als ausgeschlossen, „wenn die schwangere Frau über einen ausreichenden Immunschutz verfügt“. Für Lebensmittelbetriebe siehe zusätzlich ' + GIF + '.',
    '<strong>Physikalische Einwirkungen (Abs. 3):</strong> insbesondere „ionisierende und nicht ionisierende Strahlungen“, „Erschütterungen, Vibrationen und Lärm“ sowie „Hitze, Kälte und Nässe“.',
    '<strong>Belastende Arbeitsumgebung (Abs. 4):</strong> insbesondere Räume mit Überdruck im Sinne von § 2 der Druckluftverordnung, Räume mit sauerstoffreduzierter Atmosphäre, Bergbau unter Tage.',
    '<strong>Körperliche Belastungen (Abs. 5).</strong> Insbesondere keine Tätigkeiten, bei denen'),
   ol(['sie „ohne mechanische Hilfsmittel regelmäßig Lasten von mehr als 5 Kilogramm Gewicht oder gelegentlich Lasten von mehr als 10 Kilogramm Gewicht von Hand heben, halten, bewegen oder befördern muss“,',
    'sie mit mechanischen Hilfsmitteln arbeitet und die Beanspruchung der nach Nr. 1 entspricht,',
    'sie „nach Ablauf des fünften Monats der Schwangerschaft überwiegend bewegungsarm ständig stehen muss und wenn diese Tätigkeit täglich vier Stunden überschreitet“,',
    'sie sich „häufig erheblich strecken, beugen, dauernd hocken, sich gebückt halten oder sonstige Zwangshaltungen einnehmen muss“,',
    'sie auf Beförderungsmitteln eingesetzt wird, wenn das unverantwortbar gefährdet,',
    '„Unfälle, insbesondere durch Ausgleiten, Fallen oder Stürzen, oder Tätlichkeiten zu befürchten sind“, die unverantwortbar gefährden,',
    'sie eine Schutzausrüstung tragen muss und das Tragen eine Belastung darstellt,',
    '„eine Erhöhung des Drucks im Bauchraum zu befürchten ist, insbesondere bei Tätigkeiten mit besonderer Fußbeanspruchung“.']),
   p('Leitern nennt § 11 nicht eigens; Arbeiten auf Leitern sind nach Nr. 6 (Sturz) zu beurteilen, siehe ' + GLE + '.',
    '<strong>Tempoarbeit (Abs. 6).</strong> Verboten sind Akkordarbeit „oder sonstige Arbeiten, bei denen durch ein gesteigertes Arbeitstempo ein höheres Entgelt erzielt werden kann“, Fließarbeit und „getaktete Arbeit mit vorgeschriebenem Arbeitstempo, wenn die Art der Arbeit oder das Arbeitstempo für die schwangere Frau oder für ihr Kind eine unverantwortbare Gefährdung darstellt“. Von Akkord und Fließarbeit kann die Aufsichtsbehörde Ausnahmen bewilligen (' + M29 + ' Abs. 3 Satz 2 Nr. 8).',
    '<strong>Stillende Frauen (' + M12 + ').</strong> Die Liste ist kürzer: Gefahrstoffe mit Laktationseinstufung und Blei (Abs. 1); Biostoffe der Risikogruppen 2 bis 4 in unverantwortbarem Maß, insbesondere Risikogruppe 4 (Abs. 2; Röteln und Toxoplasma nennt § 12 nicht); insbesondere Strahlung (Abs. 3); Überdruck und Bergbau unter Tage (Abs. 4; sauerstoffreduzierte Atmosphäre nennt § 12 nicht); Akkord, Fließarbeit, getaktete Arbeit wie bei Schwangeren (Abs. 5). Lastgrenzen und Stehzeiten wie in § 11 Abs. 5 enthält § 12 nicht; hier gelten § 9 und die Beurteilung nach § 10.')),

  ('5. Schutzmaßnahmen: die Rangfolge (§ 13) und das ärztliche Verbot (§ 16)', p(
    '„Werden unverantwortbare Gefährdungen im Sinne von § 9, § 11 oder § 12 festgestellt, hat der Arbeitgeber für jede Tätigkeit einer schwangeren oder stillenden Frau Schutzmaßnahmen in folgender Rangfolge zu treffen“ (' + M13 + ' Abs. 1):'),
   ol(['<strong>Umgestaltung:</strong> Arbeitsbedingungen „durch Schutzmaßnahmen nach Maßgabe des § 9 Absatz 2 umzugestalten“.',
    '<strong>Arbeitsplatzwechsel:</strong> wenn Stufe 1 nicht ausreicht oder „wegen des nachweislich unverhältnismäßigen Aufwandes nicht zumutbar“ ist, Einsatz an einem anderen geeigneten Arbeitsplatz, „wenn er einen solchen Arbeitsplatz zur Verfügung stellen kann und dieser Arbeitsplatz der schwangeren oder stillenden Frau zumutbar ist“.',
    '<strong>Betriebliches Beschäftigungsverbot:</strong> wenn weder Stufe 1 noch Stufe 2 die Gefährdung ausschließt, „darf er die schwangere oder stillende Frau nicht weiter beschäftigen“.']),
   p('Für die Praxis heißt das:'),
   ol(['Wer Stufe 1 wegen des Aufwands überspringt, muss den unverhältnismäßigen Aufwand <strong>nachweisen</strong> können. Halten Sie die Abwägung schriftlich fest.',
    'Das Beschäftigungsverbot ist das <strong>letzte Mittel</strong>. Für seine Dauer außerhalb der Schutzfristen zahlt der Arbeitgeber Mutterschutzlohn (' + M18 + ').',
    'Die Rangfolge gilt <strong>je Tätigkeit</strong>: Eine Frau kann eine Tätigkeit nicht mehr ausüben, eine andere aber weiter.']),
   p('Bei Heimarbeit darf keine Heimarbeit ausgegeben werden, wenn Umgestaltung die Gefährdung nicht ausschließt (§ 13 Abs. 2).',
    '<strong>Ärztliches Beschäftigungsverbot.</strong> Unabhängig davon gilt: „Der Arbeitgeber darf eine schwangere Frau nicht beschäftigen, soweit nach einem ärztlichen Zeugnis ihre Gesundheit oder die ihres Kindes bei Fortdauer der Beschäftigung gefährdet ist“ (' + M16 + ' Abs. 1). Nach der Entbindung darf eine Frau, die nach ärztlichem Zeugnis nicht voll leistungsfähig ist, nicht mit Arbeiten beschäftigt werden, die ihre Leistungsfähigkeit übersteigen (Abs. 2).')),

  ('6. Nach der Mitteilung (§§ 10 Abs. 2 und 3, 14 Abs. 3, 15)', p(
    '<strong>Wie die Frau mitteilt.</strong> „Eine schwangere Frau soll ihrem Arbeitgeber ihre Schwangerschaft und den voraussichtlichen Tag der Entbindung mitteilen, sobald sie weiß, dass sie schwanger ist“ (' + M15 + ' Abs. 1 Satz 1). Eine stillende Frau soll es „so früh wie möglich“ mitteilen (Satz 2). „Soll“ heißt: keine erzwingbare Pflicht; Form und Frist nennt das Gesetz nicht. Auf Verlangen des Arbeitgebers soll sie ein ärztliches Zeugnis oder das Zeugnis einer Hebamme oder eines Entbindungspflegers vorlegen (§ 15 Abs. 2); die Kosten trägt der Arbeitgeber (§ 9 Abs. 6 Satz 2).',
    '<strong>Unverzüglich festlegen.</strong> „Sobald eine Frau dem Arbeitgeber mitgeteilt hat, dass sie schwanger ist oder stillt, hat der Arbeitgeber unverzüglich die nach Maßgabe der Gefährdungsbeurteilung nach Absatz 1 oder nach Maßgabe des § 13 erforderlichen Schutzmaßnahmen festzulegen“ (§ 10 Abs. 2 Satz 1). Eine Zahl von Tagen nennt das Gesetz nicht.',
    '<strong>Gespräch anbieten.</strong> „Zusätzlich hat der Arbeitgeber der Frau ein Gespräch über weitere Anpassungen ihrer Arbeitsbedingungen anzubieten“ (Satz 2). Pflicht ist das Angebot; dokumentiert wird das Angebot oder der Zeitpunkt des Gesprächs (' + M14 + ' Abs. 1 Satz 1 Nr. 3).',
    '<strong>Nur geschützte Tätigkeiten.</strong> „Der Arbeitgeber darf eine schwangere oder stillende Frau nur diejenigen Tätigkeiten ausüben lassen, für die er die erforderlichen Schutzmaßnahmen nach Absatz 2 Satz 1 getroffen hat“ (§ 10 Abs. 3). Das ist ein Beschäftigungsverbot im Sinne von § 2 Abs. 3.',
    '<strong>Frau informieren.</strong> Sie ist über die Gefährdungsbeurteilung „und über die damit verbundenen für sie erforderlichen Schutzmaßnahmen“ zu informieren (§ 14 Abs. 3).')),

  ('7. Meldung an die Aufsichtsbehörde (§ 27 Abs. 1)', p(
    'Der Arbeitgeber hat die Aufsichtsbehörde „unverzüglich zu benachrichtigen“,'),
   ol(['wenn eine Frau ihm mitgeteilt hat, (a) dass sie schwanger ist oder (b) dass sie stillt, „es sei denn, er hat die Aufsichtsbehörde bereits über die Schwangerschaft dieser Frau benachrichtigt“, oder',
    'wenn er beabsichtigt, eine schwangere oder stillende Frau zu beschäftigen (a) „bis 22 Uhr nach den Vorgaben des § 5 Absatz 2 Satz 2 und 3“ (das ist die Regel für Schülerinnen und Studentinnen), (b) an Sonn- und Feiertagen nach § 6 Abs. 1 Satz 2 und 3 oder Abs. 2 Satz 2 und 3, oder (c) mit getakteter Arbeit im Sinne von § 11 Abs. 6 Nr. 3 oder § 12 Abs. 5 Nr. 3.']),
   p('„Er darf diese Informationen nicht unbefugt an Dritte weitergeben“ (§ 27 Abs. 1 Satz 2).',
    '<strong>Welche Behörde?</strong> Die Aufsicht obliegt „den nach Landesrecht zuständigen Behörden (Aufsichtsbehörden)“ (' + M29 + ' Abs. 1). Das MuSchG nennt weder Namen noch Adresse. Ob Ihr Land ein Formular oder Online-Verfahren vorgibt, haben wir nicht gelesen; suchen Sie bei der Arbeitsschutzverwaltung Ihres Landes.',
    '<strong>In welcher Form?</strong> § 27 sagt nichts zu Form oder Übermittlungsweg. ' + M31 + ' Nr. 7 erlaubt der Bundesregierung, das per Rechtsverordnung zu regeln; auf gesetze-im-internet.de ist am 5. Dezember 2026 keine solche Verordnung verzeichnet. Melden Sie deshalb unverzüglich und nachweisbar und notieren Sie, wann und wie.')),

  ('8. Dokumentation, Information und Aushang (§§ 14, 26)', p(
    '<strong>Was zu dokumentieren ist.</strong> Die Unterlagen müssen erkennen lassen (§ 14 Abs. 1 Satz 1):'),
   ol(['das Ergebnis der Beurteilung nach § 10 Abs. 1 Satz 1 Nr. 1 und den Bedarf an Schutzmaßnahmen nach Nr. 2,',
    'die Festlegung der Schutzmaßnahmen nach § 10 Abs. 2 Satz 1 und das Ergebnis ihrer Überprüfung nach § 9 Abs. 1 Satz 2,',
    'das Angebot eines Gesprächs nach § 10 Abs. 2 Satz 2 „oder der Zeitpunkt eines solchen Gesprächs“.']),
   p('<strong>Erleichterung.</strong> Ergibt die Beurteilung keine Gefährdung im Sinne von § 9 Abs. 2, „reicht es aus, diese Feststellung in einer für den Arbeitsplatz der Frau oder für die Tätigkeit der Frau bereits erstellten Dokumentation der Beurteilung der Arbeitsbedingungen nach § 5 des Arbeitsschutzgesetzes zu vermerken“ (§ 14 Abs. 1 Satz 2). Anders als ArbSchG § 6 Abs. 1 staffelt § 14 nicht nach der Zahl der Beschäftigten.',
    '<strong>Alle Beschäftigten informieren.</strong> Der Arbeitgeber hat „alle Personen, die bei ihm beschäftigt sind, über das Ergebnis der Gefährdungsbeurteilung nach § 10 Absatz 1 Satz 1 Nummer 1 und über den Bedarf an Schutzmaßnahmen nach § 10 Absatz 1 Satz 1 Nummer 2 zu informieren“ (§ 14 Abs. 2), auch wenn niemand schwanger ist. Eine Form ist nicht vorgeschrieben; Aushang oder ' + GUW + ' sind gängige Wege (Praxis, nicht Gesetzestext).',
    '<strong>Aushang des Gesetzes.</strong> „In Betrieben und Verwaltungen, in denen regelmäßig mehr als drei Frauen beschäftigt werden, hat der Arbeitgeber eine Kopie dieses Gesetzes an geeigneter Stelle zur Einsicht auszulegen oder auszuhängen“ (' + M26 + ' Abs. 1 Satz 1). Das entfällt, wenn das Gesetz in einem elektronischen Verzeichnis jederzeit zugänglich ist (Satz 2).')),

  ('9. Aufbewahrung und was die Behörde verlangen darf (§§ 27, 29)', p(
    '<strong>Vorlage.</strong> Auf Verlangen muss der Arbeitgeber der Behörde die Angaben machen, die sie für ihre Aufgaben braucht, „wahrheitsgemäß, vollständig und rechtzeitig“ (' + M27 + ' Abs. 2), und Unterlagen vorlegen oder einsenden über (1) die Namen der schwangeren oder stillenden Frauen, (2) Art und zeitlichen Umfang ihrer Beschäftigung, (3) die gezahlten Entgelte, (4) „die Ergebnisse der Beurteilung der Arbeitsbedingungen nach § 10“ und (5) alle sonstigen erforderlichen Angaben (§ 27 Abs. 3). Fragen, deren Beantwortung Sie oder nahe Angehörige der Verfolgung wegen einer Straftat oder Ordnungswidrigkeit aussetzen würde, dürfen Sie verweigern; darauf ist hinzuweisen (§ 27 Abs. 4).',
    '<strong>Aufbewahrung.</strong> „Der Arbeitgeber hat die in Absatz 3 genannten Unterlagen mindestens bis zum Ablauf von zwei Jahren nach der letzten Eintragung aufzubewahren“ (§ 27 Abs. 5). Die Frist läuft ab der letzten Eintragung, nicht ab Geburt oder Ende des Arbeitsverhältnisses. Andere Aufbewahrungsfristen (Steuer, Lohn) haben wir nicht geprüft.',
    '<strong>Befugnisse.</strong> Die Aufsichtsbehörden haben „dieselben Befugnisse wie die nach § 22 Absatz 2 und 3 des Arbeitsschutzgesetzes mit der Überwachung beauftragten Personen“ (' + M29 + ' Abs. 2). Sie dürfen also „zu den Betriebs- und Arbeitszeiten Betriebsstätten, Geschäfts- und Betriebsräume zu betreten, zu besichtigen und zu prüfen sowie in die geschäftlichen Unterlagen der auskunftspflichtigen Person Einsicht zu nehmen“, Arbeitsverfahren untersuchen und messen (' + AS22 + ' Abs. 2). Nach § 29 Abs. 3 kann die Behörde im Einzelfall Maßnahmen anordnen, insbesondere:'),
   ul(['Ausnahmen von der Mehrarbeit und von der Nachtarbeit auch zwischen 22 und 6 Uhr bewilligen (Nr. 1),',
    'verbieten, dass eine Frau „nach § 5 Absatz 2 Satz 2 zwischen 20 Uhr und 22 Uhr“ (Ausbildung) oder nach § 6 an Sonn- und Feiertagen beschäftigt wird (Nr. 2),',
    'Einzelheiten zum Stillen und zu Stillräumen anordnen (Nr. 3),',
    'Schutzmaßnahmen nach § 9 Abs. 1 bis 3 und § 13 anordnen (Nr. 5),',
    '„Einzelheiten zu Art und Umfang der Beurteilung der Arbeitsbedingungen nach § 10 anordnen“ (Nr. 6),',
    'bestimmte Tätigkeiten nach § 11 oder § 12 verbieten (Nr. 7),',
    'Einzelheiten zu Dokumentation und Information nach § 14 anordnen (Nr. 9).']),
   p('Die Behörde berät außerdem Arbeitgeber und Beschäftigte, nicht aber zu den §§ 18 bis 22 (§ 29 Abs. 4).')),

  ('10. Arbeitszeit, Nachtarbeit, Sonn- und Feiertage (§§ 4 bis 6, 28)', p(
    '<strong>Höchstarbeitszeit und Ruhezeit (' + M4 + ').</strong>'),
   ul(['Ab 18 Jahren nicht über „achteinhalb Stunden täglich oder über 90 Stunden in der Doppelwoche“ (§ 4 Abs. 1 Satz 1); unter 18 nicht über „acht Stunden täglich oder über 80 Stunden in der Doppelwoche“ (Satz 2). „In die Doppelwoche werden die Sonntage eingerechnet“ (Satz 3).',
    'Zusätzlich nicht in einem Umfang, „der die vertraglich vereinbarte wöchentliche Arbeitszeit im Durchschnitt des Monats übersteigt“ (Satz 4). „Bei mehreren Arbeitgebern sind die Arbeitszeiten zusammenzurechnen“ (Satz 5).',
    'Nach Ende der täglichen Arbeitszeit „eine ununterbrochene Ruhezeit von mindestens elf Stunden“ (§ 4 Abs. 2).']),
   p('Beide Grenzen gelten nebeneinander: Tages- und Doppelwochengrenze sowie Monatsdurchschnitt der vertraglichen Zeit. Wie der Monatsdurchschnitt zu rechnen ist, sagt das Gesetz nicht. Ausnahmen kann die Aufsichtsbehörde „in besonders begründeten Einzelfällen“ bewilligen, wenn die Frau sich ausdrücklich bereit erklärt und nach ärztlichem Zeugnis nichts dagegen spricht (§ 29 Abs. 3 Satz 2 Nr. 1).',
    '<strong>Nachtarbeit (' + M5 + ', ' + M28 + ').</strong> „Der Arbeitgeber darf eine schwangere oder stillende Frau nicht zwischen 20 Uhr und 6 Uhr beschäftigen“ (§ 5 Abs. 1 Satz 1). Das Verbot beginnt um 20 Uhr, nicht um 22 Uhr; auch ein Arbeitsbeginn vor 6 Uhr ist erfasst.',
    '<strong>20 bis 22 Uhr mit Genehmigung (§ 28).</strong> Die Behörde kann auf Antrag genehmigen, dass die Frau bis 22 Uhr arbeitet, wenn sie sich ausdrücklich bereit erklärt, nach ärztlichem Zeugnis nichts dagegen spricht und „insbesondere eine unverantwortbare Gefährdung für die schwangere Frau oder ihr Kind durch Alleinarbeit ausgeschlossen ist“ (Abs. 1 Satz 1). Dem Antrag ist die Dokumentation nach § 14 Abs. 1 beizufügen (Satz 2). Die Frau kann ihre Erklärung jederzeit für die Zukunft widerrufen (Satz 3). Schon während des Verfahrens gilt: „Solange die Aufsichtsbehörde den Antrag nicht ablehnt oder die Beschäftigung zwischen 20 Uhr und 22 Uhr nicht vorläufig untersagt, darf der Arbeitgeber die Frau unter den Voraussetzungen des Absatzes 1 beschäftigen“ (Abs. 2 Satz 1). Lehnt die Behörde „nicht innerhalb von sechs Wochen nach Eingang des vollständigen Antrags“ ab, gilt die Genehmigung als erteilt (Abs. 3 Satz 1).',
    '<strong>22 bis 6 Uhr</strong> nur mit Ausnahmebewilligung der Behörde „in besonders begründeten Einzelfällen“ unter denselben drei Voraussetzungen (§ 29 Abs. 3 Satz 2 Nr. 1).',
    'Für Schülerinnen und Studentinnen gilt § 5 Abs. 2: Teilnahme an Ausbildungsveranstaltungen bis 22 Uhr, wenn die Frau zustimmt, es zu Ausbildungszwecken erforderlich ist und Gefährdung durch Alleinarbeit ausgeschlossen ist; das ist vorher zu melden (§ 27 Abs. 1 Satz 1 Nr. 2 Buchstabe a).',
    '<strong>Sonn- und Feiertage (' + M6 + ').</strong> „Der Arbeitgeber darf eine schwangere oder stillende Frau nicht an Sonn- und Feiertagen beschäftigen“ (§ 6 Abs. 1 Satz 1). Ausnahme nur, wenn <strong>alle vier</strong> Voraussetzungen erfüllt sind (Satz 2):'),
   ol(['„sich die Frau dazu ausdrücklich bereit erklärt“,',
    '„eine Ausnahme vom allgemeinen Verbot der Arbeit an Sonn- und Feiertagen nach § 10 des Arbeitszeitgesetzes zugelassen ist“,',
    '„der Frau in jeder Woche im Anschluss an eine ununterbrochene Nachtruhezeit von mindestens elf Stunden ein Ersatzruhetag gewährt wird“ und',
    '„insbesondere eine unverantwortbare Gefährdung für die schwangere Frau oder ihr Kind durch Alleinarbeit ausgeschlossen ist“.']),
   p('Die Erklärung ist jederzeit widerruflich (Satz 3). ' + Z10 + ' erlaubt Sonntagsarbeit nur in den dort genannten Bereichen, etwa Krankenhäusern, Gaststätten oder Verkehrsbetrieben; für Bäckereien und Konditoreien „für bis zu drei Stunden“ (§ 10 Abs. 3 ArbZG). Das erfüllt nur Voraussetzung 2. Die Beschäftigung ist vorher zu melden (§ 27 Abs. 1 Satz 1 Nr. 2 Buchstabe b), und die Behörde kann sie verbieten (§ 29 Abs. 3 Satz 2 Nr. 2 Buchstabe b).')),

  ('11. Schutzfristen (§ 3)', ul([
    '<strong>Vor der Entbindung</strong> (' + M3 + ' Abs. 1): keine Beschäftigung „in den letzten sechs Wochen vor der Entbindung“, „soweit sie sich nicht zur Arbeitsleistung ausdrücklich bereit erklärt“; die Erklärung ist jederzeit widerruflich. Maßgeblich ist der voraussichtliche Entbindungstag laut ärztlichem oder Hebammenzeugnis; bei früherer oder späterer Geburt verkürzt oder verlängert sich die Frist.',
    '<strong>Nach der Entbindung</strong> (Abs. 2): keine Beschäftigung „bis zum Ablauf von acht Wochen nach der Entbindung“, ohne Verzichtsmöglichkeit. Zwölf Wochen bei Frühgeburten, Mehrlingsgeburten und, auf Antrag der Frau, wenn vor Ablauf von acht Wochen eine Behinderung des Kindes ärztlich festgestellt wird. Bei vorzeitiger Entbindung verlängert sich die Frist „um den Zeitraum der Verkürzung der Schutzfrist vor der Entbindung“. Die Verlängerung auf zwölf Wochen gilt nicht bei einer Totgeburt.',
    '<strong>Nach dem Tod des Kindes</strong> (Abs. 4): Beschäftigung schon nach zwei Wochen, wenn die Frau es ausdrücklich verlangt und nach ärztlichem Zeugnis nichts dagegen spricht.',
    '<strong>Nach einer Fehlgeburt</strong> (Abs. 5): keine Beschäftigung, soweit sie sich nicht ausdrücklich bereit erklärt, bis zum Ablauf von zwei Wochen (Fehlgeburt ab der 13. Schwangerschaftswoche), sechs Wochen (ab der 17.) oder acht Wochen (ab der 20.). Die Erklärung ist jederzeit widerruflich.'])),

  ('12. Freistellung für Untersuchungen und zum Stillen (§§ 7, 23)', p(
    '<strong>Untersuchungen.</strong> Der Arbeitgeber hat die Frau „für die Zeit freizustellen, die zur Durchführung der Untersuchungen im Rahmen der Leistungen der gesetzlichen Krankenversicherung bei Schwangerschaft und Mutterschaft erforderlich sind“; für nicht gesetzlich Versicherte gilt das entsprechend (' + M7 + ' Abs. 1).',
    '<strong>Stillen.</strong> Eine stillende Frau ist auf Verlangen in den ersten zwölf Monaten nach der Entbindung „für die zum Stillen erforderliche Zeit freizustellen, mindestens aber zweimal täglich für eine halbe Stunde oder einmal täglich für eine Stunde“ (§ 7 Abs. 2 Satz 1). Bei mehr als acht Stunden zusammenhängender Arbeitszeit „soll“ auf Verlangen zweimal mindestens 45 Minuten oder, ohne Stillgelegenheit in der Nähe, einmal mindestens 90 Minuten gewährt werden (Satz 2). Zusammenhängend ist die Arbeitszeit, wenn sie nicht durch eine Ruhepause von mehr als zwei Stunden unterbrochen wird (Satz 3).',
    '<strong>Entgelt.</strong> Durch die Freistellung „darf bei der schwangeren oder stillenden Frau kein Entgeltausfall eintreten“; die Zeiten sind „weder vor- noch nachzuarbeiten“ und werden nicht auf Ruhepausen angerechnet (' + M23 + ' Abs. 1).')),

  ('13. Kündigungsverbot (§ 17)', p(
    'Die Kündigung ist unzulässig (1) „während ihrer Schwangerschaft“, (2) „bis zum Ablauf von vier Monaten nach einer Fehlgeburt nach der zwölften Schwangerschaftswoche“ und (3) „bis zum Ende ihrer Schutzfrist nach der Entbindung, mindestens jedoch bis zum Ablauf von vier Monaten nach der Entbindung“, wenn dem Arbeitgeber die Schwangerschaft, Fehlgeburt oder Entbindung „zum Zeitpunkt der Kündigung“ bekannt ist oder „innerhalb von zwei Wochen nach Zugang der Kündigung mitgeteilt wird“ (' + M17 + ' Abs. 1 Satz 1). Eine spätere Mitteilung schadet nicht, wenn die Frau die Verspätung nicht zu vertreten hat und sie unverzüglich nachholt (Satz 2). Das gilt auch für Vorbereitungsmaßnahmen einer Kündigung (Satz 3).',
    'Nur die für den Arbeitsschutz zuständige oberste Landesbehörde oder die von ihr bestimmte Stelle kann „in besonderen Fällen“, die nicht mit dem Zustand der Frau zusammenhängen, die Kündigung ausnahmsweise für zulässig erklären; die Kündigung bedarf dann der Schriftform und muss den Grund angeben (§ 17 Abs. 2).',
    'Eine Mindestbetriebsgröße nennt § 17 nicht; die Stillzeit nennt er nicht. Für Schülerinnen und Studentinnen gilt er nicht. Befristungen und Aufhebungsverträge regelt § 17 nicht. Ein Bußgeld für die verbotene Kündigung sieht § 32 nicht vor; die Folgen richten sich nach Zivilrecht, das wir nicht geprüft haben.')),

  ('14. Geld: Mutterschutzlohn, Mutterschaftsgeld, Zuschuss, Erstattung', ul([
    '<strong>Mutterschutzlohn (' + M18 + '):</strong> Wer „wegen eines Beschäftigungsverbots außerhalb der Schutzfristen vor oder nach der Entbindung teilweise oder gar nicht beschäftigt werden darf“, erhält vom Arbeitgeber „das durchschnittliche Arbeitsentgelt der letzten drei abgerechneten Kalendermonate vor dem Eintritt der Schwangerschaft“.',
    '<strong>Mutterschaftsgeld (' + M19 + '):</strong> für die Schutzfristen und den Entbindungstag; für Kassenmitglieder nach SGB V, sonst „insgesamt höchstens 210 Euro“ vom Bundesamt für Soziale Sicherung auf Antrag.',
    '<strong>Zuschuss (' + M20 + '):</strong> „der Unterschiedsbetrag zwischen 13 Euro und dem um die gesetzlichen Abzüge verminderten durchschnittlichen kalendertäglichen Arbeitsentgelt der letzten drei abgerechneten Kalendermonate vor Beginn der Schutzfrist vor der Entbindung“.',
    '<strong>Erstattung (' + AAG + ' Abs. 2):</strong> Die Krankenkassen (außer der landwirtschaftlichen) erstatten den Arbeitgebern „in vollem Umfang“ den Zuschuss nach § 20 Abs. 1, den Mutterschutzlohn nach § 18 und die darauf entfallenden Arbeitgeberbeiträge (U2-Verfahren). Eine Größengrenze wie beim U1-Verfahren (Absatz 1) steht in Absatz 2 nicht.',
    '<strong>Urlaub (' + M24 + '):</strong> Ausfallzeiten wegen eines Beschäftigungsverbots gelten als Beschäftigungszeiten; Resturlaub kann im laufenden oder nächsten Urlaubsjahr genommen werden.',
    '<strong>Rückkehr (' + M25 + '):</strong> Die Frau hat das Recht, „entsprechend den vertraglich vereinbarten Bedingungen beschäftigt zu werden“.'])),

  ('15. Ausschuss für Mutterschutz und Berufsgenossenschaften', p(
    'Beim Bundesministerium für Familie, Senioren, Frauen und Jugend besteht ein Ausschuss für Mutterschutz mit höchstens 15 ehrenamtlichen Mitgliedern (' + M30 + ' Abs. 1). Er ermittelt unverantwortbare Gefährdungen nach wissenschaftlichen Erkenntnissen und stellt „sicherheitstechnische, arbeitsmedizinische und arbeitshygienische Regeln“ auf (Abs. 3). Das Ministerium kann sie im Gemeinsamen Ministerialblatt veröffentlichen (Abs. 4). Welche Regeln veröffentlicht sind, haben wir nicht gelesen.',
    'Die Unfallversicherungsträger überwachen nach § 17 Abs. 1 SGB VII die Verhütung von Arbeitsunfällen und arbeitsbedingten Gesundheitsgefahren und beraten. Die Aufsicht über das MuSchG liegt aber bei den Landesbehörden (§ 29 Abs. 1); eine Rolle der Berufsgenossenschaften nennt das MuSchG nicht.')),

  ('16. Bußgelder und Strafe (§§ 32, 33)', p(
    '„Ordnungswidrig handelt, wer vorsätzlich oder fahrlässig“ einen der Tatbestände des § 32 Abs. 1 erfüllt. Die Geldbuße beträgt „in den Fällen des Absatzes 1 Nummer 1 bis 5, 8, 16 und 17“ bis zu 30.000 Euro, „in den übrigen Fällen“ bis zu 5.000 Euro (' + M32 + ' Abs. 2). Das sind Höchstbeträge. Die Tatbestände, gekürzt:'),
   ul(['<strong>Nr. 1, bis 30.000 Euro:</strong> Beschäftigung entgegen § 3 Abs. 1 Satz 1, Abs. 2 Satz 1, Abs. 3 Satz 1 oder Abs. 5 Satz 1 (Schutzfristen), § 4 Abs. 1 Satz 1, 2 oder 4 (Mehrarbeit), § 5 Abs. 1 Satz 1 (Nacht), § 6 Abs. 1 Satz 1 (Sonn- und Feiertag), § 13 Abs. 1 Nr. 3 oder § 16.',
    '<strong>Nr. 2, bis 30.000 Euro:</strong> Ruhezeit nach § 4 Abs. 2 „nicht, nicht richtig oder nicht rechtzeitig“ gewährt.',
    '<strong>Nr. 3, bis 30.000 Euro:</strong> Ausbildungsstelle lässt entgegen § 5 Abs. 2 Satz 1 oder § 6 Abs. 2 Satz 1 tätig werden.',
    '<strong>Nr. 4, bis 30.000 Euro:</strong> keine Freistellung nach § 7 Abs. 1 Satz 1 oder Abs. 2 Satz 1.',
    '<strong>Nr. 5, bis 30.000 Euro:</strong> Heimarbeit entgegen § 8 oder § 13 Abs. 2 ausgegeben.',
    '<strong>Nr. 6, bis 5.000 Euro:</strong> Gefährdung nach § 10 Abs. 1 Satz 1 nicht, nicht richtig oder nicht rechtzeitig beurteilt oder Ermittlung nicht durchgeführt.',
    '<strong>Nr. 7, bis 5.000 Euro:</strong> Schutzmaßnahme nach § 10 Abs. 2 Satz 1 nicht, nicht richtig oder nicht rechtzeitig festgelegt.',
    '<strong>Nr. 8, bis 30.000 Euro:</strong> entgegen § 10 Abs. 3 eine andere als die geschützte Tätigkeit ausüben lassen.',
    '<strong>Nr. 11, bis 5.000 Euro:</strong> Aufsichtsbehörde entgegen § 27 Abs. 1 Satz 1 nicht, nicht richtig oder nicht rechtzeitig benachrichtigt.',
    '<strong>Nr. 12, bis 5.000 Euro:</strong> Information entgegen § 27 Abs. 1 Satz 2 weitergegeben.',
    '<strong>Nr. 13, bis 5.000 Euro:</strong> Angabe nach § 27 Abs. 2 nicht, nicht richtig, nicht vollständig oder nicht rechtzeitig gemacht.',
    '<strong>Nr. 14, bis 5.000 Euro:</strong> Unterlage nach § 27 Abs. 3 nicht oder nicht rechtzeitig vorgelegt oder eingesandt.',
    '<strong>Nr. 15, bis 5.000 Euro:</strong> Unterlage entgegen § 27 Abs. 5 „nicht oder nicht mindestens zwei Jahre aufbewahrt“.',
    '<strong>Nr. 16, bis 30.000 Euro:</strong> vollziehbarer Anordnung nach § 29 Abs. 3 Satz 1 zuwidergehandelt.']),
   p('<strong>Nr. 9, 10 und 17 fehlen bewusst.</strong> Nr. 9 (Dokumentation nach § 14 Abs. 1) und Nr. 10 (Information nach § 14 Abs. 2 oder 3) greifen nur „in Verbindung mit einer Rechtsverordnung nach § 31 Nummer 5“, Nr. 17 nur bei einer Verordnung nach § 31 Nr. 4, „soweit die Rechtsverordnung für einen bestimmten Tatbestand auf diese Bußgeldvorschrift verweist“. Auf gesetze-im-internet.de ist am 5. Dezember 2026 keine Verordnung nach § 31 MuSchG verzeichnet. Eine fehlende Dokumentation ist deshalb nach dem gelesenen Bundesrecht nicht selbst bußgeldbewehrt. Die Pflicht aus § 14 besteht trotzdem: Die Behörde kann Einzelheiten anordnen (§ 29 Abs. 3 Satz 2 Nr. 9), der Verstoß gegen die Anordnung fällt unter Nr. 16, und ohne Unterlagen ist eine richtige Beurteilung (Nr. 6) kaum nachzuweisen.',
    '<strong>Fahrlässigkeit.</strong> § 32 Abs. 2 unterscheidet im Höchstmaß nicht zwischen Vorsatz und Fahrlässigkeit. Dann gilt ' + O17 + ' Abs. 2: „so kann fahrlässiges Handeln im Höchstmaß nur mit der Hälfte des angedrohten Höchstbetrages der Geldbuße geahndet werden“. Bei Fahrlässigkeit also höchstens 15.000 Euro statt 30.000 Euro und höchstens 2.500 Euro statt 5.000 Euro.',
    '<strong>Nicht in § 32 Abs. 1</strong> stehen unter anderem die Gestaltungspflichten des § 9, die Verbote der §§ 11 und 12 als solche, die Mitteilung der Frau (§ 15), der Aushang (§ 26) und die verbotene Kündigung (§ 17). Wer eine Frau trotz einer Gefährdung nach § 11 weiter einsetzt, ohne Schutzmaßnahmen getroffen zu haben, kann aber nach der Mitteilung unter Nr. 7 oder Nr. 8 fallen, und eine Beurteilung, die eine solche Gefährdung übersieht, unter Nr. 6, und Anordnungen der Behörde sind über Nr. 16 bewehrt.',
    '<strong>Strafe (' + M33 + ').</strong> „Wer eine in § 32 Absatz 1 Nummer 1 bis 5, 8, 16 und 17 bezeichnete vorsätzliche Handlung begeht und dadurch die Gesundheit der Frau oder ihres Kindes gefährdet, wird mit Freiheitsstrafe bis zu einem Jahr oder mit Geldstrafe bestraft.“ Strafbar ist also nur Vorsatz plus konkrete Gesundheitsgefährdung. Die fehlende Beurteilung (Nr. 6) und die fehlende Meldung (Nr. 11) gehören nicht dazu.')),

  ('17. Kleine Betriebe', p(
    'Das MuSchG kennt keine Kleinbetriebsausnahme: Schon eine einzige Mitarbeiterin im Sinne von § 1 Abs. 2 löst § 10 aus. Entlastung bringen nur die gleichartigen Arbeitsbedingungen (§ 10 Abs. 1 Satz 2), der Vermerk für ungefährliche Tätigkeiten (§ 14 Abs. 1 Satz 2), die Schwelle von „regelmäßig mehr als drei Frauen“ beim Aushang (§ 26 Abs. 1) und die Erstattung von Mutterschutzlohn und Zuschuss „in vollem Umfang“ (§ 1 Abs. 2 AAG).')),

  ('18. Beispiel (erfunden): Bäckerei Muster GmbH', p(
    '<strong>Beispiel, erfunden.</strong> Die Bäckerei Muster GmbH hat neun Beschäftigte, davon sechs Frauen: vier im Verkauf, eine in der Backstube, eine im Büro. Niemand ist schwanger. Die Inhaberin macht die anlasslose Beurteilung am 12. Januar 2027.',
    '<strong>Schritt 1: Tätigkeiten erfassen.</strong> Verkauf Theke, Verkauf Spätschicht allein, Backstube, Büro, Reinigung. Jede wird nach Art, Ausmaß und Dauer beurteilt (§ 10 Abs. 1 Satz 1 Nr. 1).',
    '<strong>Schritt 2: Prüfliste anwenden</strong> (fiktive Ergebnisse, kein Standard; Ergebnis a, b oder c wie in § 10 Abs. 1 Satz 1 Nr. 2):'),
   ul(['<strong>Verkauf Theke:</strong> ständiges Stehen über vier Stunden täglich ab dem sechsten Monat (§ 11 Abs. 5 Satz 2 Nr. 3); Sitz- und Ruhemöglichkeit (§ 9 Abs. 3). Ergebnis b. Maßnahme: Hocker an der Kasse, Wechsel mit Tätigkeiten in Bewegung, Stehzeit unter vier Stunden.',
    '<strong>Verkauf Spätschicht allein:</strong> Arbeit nach 20 Uhr (§ 5 Abs. 1) und Alleinarbeit (§ 2 Abs. 4). Ergebnis c. Maßnahme: kein Einsatz in der Spätschicht, kein Antrag nach § 28.',
    '<strong>Backstube:</strong> Mehlsäcke 25 kg ohne Hilfsmittel (§ 11 Abs. 5 Satz 2 Nr. 1), Hitze (§ 11 Abs. 3 Satz 2 Nr. 3), Beginn 4 Uhr (§ 5 Abs. 1). Ergebnis c. Maßnahme: Wechsel in Verkauf oder Büro; sonst betriebliches Beschäftigungsverbot (§ 13 Abs. 1 Nr. 3).',
    '<strong>Büro:</strong> Bildschirmarbeit, kein Befund nach §§ 11, 12. Ergebnis a. Maßnahme: Vermerk in der Beurteilung (§ 14 Abs. 1 Satz 2).',
    '<strong>Reinigung:</strong> Annahme: ein Reiniger ist akut toxisch Kategorie 3 (§ 11 Abs. 1). Ergebnis b. Maßnahme: Ersatz durch ein nicht so eingestuftes Mittel (§ 13 Abs. 1 Nr. 1).']),
   p('<strong>Schritt 3: Information.</strong> Am 20. Januar 2027 werden alle Beschäftigten über das Ergebnis informiert (§ 14 Abs. 2). Eine Kopie des MuSchG liegt aus, weil regelmäßig mehr als drei Frauen beschäftigt sind (§ 26 Abs. 1).',
    '<strong>Schritt 4: Mitteilung.</strong> Am 15. Februar 2027 teilt Verkäuferin Frau A mit, dass sie schwanger ist; voraussichtlicher Entbindungstag laut Zeugnis: 12. Mai 2027. Die Inhaberin benachrichtigt am selben Tag die Aufsichtsbehörde (§ 27 Abs. 1 Satz 1 Nr. 1 Buchstabe a), legt die Maßnahmen aus Schritt 2 fest (§ 10 Abs. 2 Satz 1), bietet ein Gespräch an und notiert das Angebot mit Datum (§ 10 Abs. 2 Satz 2, § 14 Abs. 1 Satz 1 Nr. 3).',
    '<strong>Schritt 5: Daten (nachgerechnet, Rechenhilfe).</strong> Sechs Wochen vor dem 12. Mai 2027 ist der 31. März 2027; ab dann gilt die Schutzfrist, wenn Frau A sich nicht ausdrücklich zur Arbeit bereit erklärt (§ 3 Abs. 1). Bei einer Geburt am 12. Mai 2027 enden acht Wochen am 7. Juli 2027, zwölf Wochen (Früh- oder Mehrlingsgeburt) am 4. August 2027. Der Kündigungsschutz reicht mindestens vier Monate nach der Entbindung, also bis etwa 12. September 2027 (§ 17 Abs. 1 Satz 1 Nr. 3). Ob der Geburtstag mitzählt, regelt das MuSchG nicht.',
    '<strong>Schritt 6: Arbeitszeit.</strong> Frau A ist über 18 und hat 40 Wochenstunden vertraglich. Ein Plan mit abwechselnd 40 und 42,5 Stunden (fünfmal 8 und fünfmal 8,5 Stunden) ergibt 82,5 Stunden je Doppelwoche, unter 90 (§ 4 Abs. 1 Satz 1). Der Durchschnitt von 41,25 Stunden je Woche liegt aber über der vertraglichen Zeit von 40 Stunden (Satz 4). Der Plan muss so geändert werden, dass der Monatsdurchschnitt 40 Stunden nicht übersteigt.',
    '<strong>Schritt 7: Aufbewahrung.</strong> Ist die letzte Eintragung am 30. September 2027, sind die Unterlagen mindestens bis 30. September 2029 aufzubewahren (§ 27 Abs. 5).')),

  ('19. Vorlage: Beurteilung je Tätigkeit', p(
    'Übernehmen Sie die folgenden Angaben in Ihre vorhandene Gefährdungsbeurteilung. Die Felder folgen § 10 Abs. 1 und § 14 Abs. 1: Tätigkeit; Gefährdung nach Art, Ausmaß und Dauer mit Prüfpunkt im Gesetz; Ergebnis a, b oder c; Maßnahme, wer, bis wann, überprüft am. Die Beispielzeilen sind erfunden.'),
   ul(['<strong>Verkauf Theke:</strong> Stehen, täglich 6 Stunden, ab 6. Monat; § 11 Abs. 5 Satz 2 Nr. 3. Ergebnis b. Maßnahme: Hocker, Wechsel; Inhaberin; sofort; überprüft 1.3.2027.',
    '<strong>Büro:</strong> Bildschirmarbeit, 8 Stunden; §§ 11, 12 durchgesehen. Ergebnis a. Maßnahme: Vermerk; Inhaberin; 12.1.2027.']),
   p('Ergebnis: a = keine Schutzmaßnahmen, b = Umgestaltung, c = Fortführung an diesem Arbeitsplatz nicht möglich.',
    '<strong>Checkliste, wenn eine Frau Schwangerschaft oder Stillen mitteilt:</strong>'),
   ol(['Datum der Mitteilung festhalten.',
    'Aufsichtsbehörde unverzüglich benachrichtigen (§ 27 Abs. 1).',
    'Schutzmaßnahmen je Tätigkeit festlegen, bevor sie weiterarbeitet (§ 10 Abs. 2 und 3).',
    'Gespräch anbieten, Angebot oder Termin notieren (§ 10 Abs. 2 Satz 2, § 14 Abs. 1 Satz 1 Nr. 3).',
    'Frau über Beurteilung und Maßnahmen informieren (§ 14 Abs. 3).',
    'Arbeitszeit prüfen: 8,5 Stunden täglich, 90 Stunden je Doppelwoche, Monatsdurchschnitt, 11 Stunden Ruhezeit, nicht 20 bis 6 Uhr, nicht sonn- und feiertags (§§ 4 bis 6).',
    'Freistellung für Untersuchungen und Stillen einplanen (§ 7).',
    'Wirksamkeit prüfen und das Ergebnis dokumentieren (§ 9 Abs. 1 Satz 2, § 14 Abs. 1 Satz 1 Nr. 2).',
    'Unterlagen mindestens zwei Jahre ab der letzten Eintragung aufbewahren (§ 27 Abs. 5).'])),

  ('20. Häufige Fehler', ol([
    '<strong>Warten, bis jemand schwanger ist.</strong> § 10 Abs. 1 gilt „für jede Tätigkeit“, ohne Mitteilung.',
    '<strong>Nur einen Arbeitsplatz beurteilen.</strong> Eine Beurteilung reicht nur bei gleichartigen Arbeitsbedingungen.',
    '<strong>Beschäftigungsverbot als erste Maßnahme.</strong> Zuerst Umgestaltung, dann Wechsel (§ 13 Abs. 1).',
    '<strong>Meldung vergessen.</strong> § 27 Abs. 1 verpflichtet den Arbeitgeber, nicht die Frau.',
    '<strong>Weiterarbeiten lassen, bevor die Maßnahmen stehen</strong> (§ 10 Abs. 3).',
    '<strong>Gespräch nicht anbieten oder nicht notieren</strong> (§ 10 Abs. 2 Satz 2, § 14 Abs. 1 Satz 1 Nr. 3).',
    '<strong>Monatsdurchschnitt übersehen</strong> (§ 4 Abs. 1 Satz 4).',
    '<strong>Nachtarbeit erst ab 22 Uhr rechnen.</strong> Das Verbot beginnt um 20 Uhr.',
    '<strong>Freistellung nacharbeiten lassen</strong> (§ 23 Abs. 1).',
    '<strong>Zeugniskosten auf die Frau abwälzen</strong> (§ 9 Abs. 6).',
    '<strong>Unterlagen zu früh vernichten</strong> (§ 27 Abs. 5).',
    '<strong>Belegschaft nicht über das Ergebnis informieren</strong> (§ 14 Abs. 2).'])),

  ('Wie Sie das im Alltag dokumentieren', p(
    'Beurteilung je Tätigkeit, Datum der Mitteilung, Gesprächsangebot, Maßnahmen und Überprüfung lassen sich in einer Liste wie oben führen. Mit Quickler kann der Eintrag auch per WhatsApp oder Telegram mit Datum erfasst werden, das Protokoll gibt es als PDF oder Word. Das Gesetz schreibt keine Form vor; entscheidend ist, dass die Angaben nach § 14 Abs. 1 aus den Unterlagen ersichtlich sind.',
    'Weiterführend: ' + GGB + ', ' + GUW2 + ', ' + GGV + ', ' + GEH + '.')),

  ('Was wir nicht bestätigen können', ul([
    'Regeln und Erkenntnisse des Ausschusses für Mutterschutz im Gemeinsamen Ministerialblatt (§ 30 Abs. 4): Titel, Inhalt, Stand nicht gelesen; damit auch nicht, für welche Tätigkeiten § 10 Abs. 1 Satz 3 greift.',
    'Zuständige Behörde je Bundesland, Meldeformular oder Online-Verfahren (Landesrecht, § 29 Abs. 1): nicht gelesen.',
    'Verordnungen nach § 31 MuSchG: auf gesetze-im-internet.de am 5.12.2026 keine verzeichnet (alle Teillisten durchsucht). Eine nur im Bundesgesetzblatt veröffentlichte, nicht ins Portal übernommene Verordnung können wir nicht ausschließen; sie würde § 32 Abs. 1 Nr. 9, 10, 17 und die Form der Meldung betreffen.',
    'Ob Fachkraft für Arbeitssicherheit oder Betriebsarzt einzubeziehen sind (ASiG, DGUV Vorschrift 2): nicht gelesen.',
    'AAG über § 1 hinaus (Verfahren, Ausnahmen, Umlage): nicht gelesen.',
    'Fristberechnung nach BGB (Mitzählen des Geburtstags) und zivilrechtliche Folgen einer verbotenen Kündigung: nicht gelesen; Beispieldaten sind Rechenhilfen.',
    'Aufbewahrungsfristen außerhalb des MuSchG (Steuer, Lohn, Sozialversicherung): nicht gelesen.',
    'Einordnung von Minijobs, Geschäftsführerinnen, Leiharbeit und Scheinselbstständigkeit: steht nicht im MuSchG; nicht geprüft.',
    'Wer neben dem Arbeitgeber im Bußgeldverfahren verantwortlich ist (z. B. § 9 OWiG, § 13 ArbSchG): nicht geprüft.',
    'Hinweise von Berufsgenossenschaften und Landesbehörden zur Mutterschutz-Gefährdungsbeurteilung: nicht gelesen.'])),
 ],
 faq=[
  ('Muss ich die Beurteilung machen, wenn keine Mitarbeiterin schwanger ist?', 'Ja. § 10 Abs. 1 verlangt sie „für jede Tätigkeit“ und für Gefährdungen, denen eine Frau „ausgesetzt ist oder sein kann“. Die Mitteilung löst erst die Pflichten aus § 10 Abs. 2 aus.'),
  ('Gilt das auch für sehr kleine Betriebe?', 'Ja. Das Gesetz nennt keine Mindestzahl. Erleichterungen gibt es nur bei gleichartigen Arbeitsbedingungen (§ 10 Abs. 1 Satz 2) und für ungefährliche Tätigkeiten (Vermerk, § 14 Abs. 1 Satz 2).'),
  ('Wie oft muss ich sie wiederholen?', 'Eine Frist gibt es nicht. Maßnahmen sind auf Wirksamkeit zu prüfen und bei geänderten Gegebenheiten anzupassen (§ 9 Abs. 1 Satz 2).'),
  ('Brauche ich eine Fachkraft für Arbeitssicherheit?', 'Das MuSchG verlangt das nicht. Der Arbeitgeber kann „zuverlässige und fachkundige Personen schriftlich“ beauftragen (§ 9 Abs. 5). Ob andere Vorschriften Fachkraft oder Betriebsarzt verlangen, haben wir nicht geprüft.'),
  ('Wie schnell muss ich nach der Mitteilung handeln?', '„Unverzüglich“ (§ 10 Abs. 2 Satz 1, § 27 Abs. 1). Eine Zahl von Tagen nennt das Gesetz nicht. Bis die Maßnahmen getroffen sind, darf die Frau nur geschützte Tätigkeiten ausüben (§ 10 Abs. 3).'),
  ('Muss die Frau die Schwangerschaft mitteilen?', 'Sie „soll“ es, sobald sie es weiß (§ 15 Abs. 1). Eine Form oder Frist gibt es nicht. Ihre Pflichten als Arbeitgeber nach § 10 Abs. 2 und § 27 beginnen mit der Mitteilung.'),
  ('Darf ich einen Nachweis verlangen?', 'Ja. Sie soll auf Verlangen ein ärztliches oder Hebammenzeugnis vorlegen (§ 15 Abs. 2). Die Kosten tragen Sie (§ 9 Abs. 6).'),
  ('Wem melde ich die Schwangerschaft?', 'Der nach Landesrecht zuständigen Aufsichtsbehörde (§ 29 Abs. 1), unverzüglich (§ 27 Abs. 1). Eine Form schreibt das Bundesrecht nicht vor.'),
  ('Darf ich Kollegen von der Schwangerschaft erzählen?', 'Nicht unbefugt (§ 27 Abs. 1 Satz 2). Die unbefugte Weitergabe ist bußgeldbewehrt (§ 32 Abs. 1 Nr. 12, bis 5.000 Euro). Wer im Betrieb davon wissen muss, um Schutzmaßnahmen umzusetzen, regelt das Gesetz nicht näher.'),
  ('Was ist eine unverantwortbare Gefährdung?', 'Eine, bei der „die Eintrittswahrscheinlichkeit einer Gesundheitsbeeinträchtigung angesichts der zu erwartenden Schwere des möglichen Gesundheitsschadens nicht hinnehmbar ist“ (§ 9 Abs. 2 Satz 2).'),
  ('In welcher Reihenfolge treffe ich Schutzmaßnahmen?', 'Umgestaltung, dann Arbeitsplatzwechsel, zuletzt betriebliches Beschäftigungsverbot (§ 13 Abs. 1). Zum Wechsel kommt es nur, wenn Umgestaltung nicht ausreicht oder „wegen des nachweislich unverhältnismäßigen Aufwandes nicht zumutbar“ ist.'),
  ('Wer spricht ein Beschäftigungsverbot aus?', 'Das betriebliche Verbot folgt aus Ihrer Beurteilung (§ 13 Abs. 1 Nr. 3). Das ärztliche Verbot beruht auf einem ärztlichen Zeugnis (§ 16).'),
  ('Wer zahlt während eines Beschäftigungsverbots?', 'Außerhalb der Schutzfristen Sie als Mutterschutzlohn (§ 18); die Krankenkasse erstattet ihn im U2-Verfahren voll (§ 1 Abs. 2 AAG). In den Schutzfristen gibt es Mutterschaftsgeld (§ 19) und Ihren Zuschuss (§ 20), der ebenfalls erstattet wird.'),
  ('Wie lange darf eine Schwangere arbeiten?', 'Ab 18 Jahren höchstens 8,5 Stunden täglich und 90 Stunden je Doppelwoche, unter 18 Jahren 8 und 80 Stunden, und nicht mehr als die vertragliche Wochenzeit im Monatsdurchschnitt (§ 4 Abs. 1). Danach mindestens elf Stunden Ruhezeit (§ 4 Abs. 2).'),
  ('Bis wann darf sie abends arbeiten?', 'Bis 20 Uhr. Bis 22 Uhr nur mit Genehmigung nach § 28 (gilt als erteilt, wenn die Behörde nicht binnen sechs Wochen nach vollständigem Antrag ablehnt). Zwischen 22 und 6 Uhr nur mit Ausnahmebewilligung (§ 29 Abs. 3 Satz 2 Nr. 1).'),
  ('Darf sie sonntags arbeiten?', 'Nur wenn alle vier Voraussetzungen des § 6 Abs. 1 Satz 2 erfüllt sind, darunter ihre ausdrückliche Bereitschaft und eine Ausnahme nach § 10 ArbZG. Sie müssen das vorher melden (§ 27 Abs. 1 Satz 1 Nr. 2 Buchstabe b).'),
  ('Wie viel darf sie tragen?', 'Ohne Hilfsmittel regelmäßig nicht mehr als 5 kg, gelegentlich nicht mehr als 10 kg (§ 11 Abs. 5 Satz 2 Nr. 1). Mit Hilfsmitteln gilt dasselbe, wenn die Beanspruchung vergleichbar ist (Nr. 2). Für Stillende nennt § 12 keine Gewichtsgrenze.'),
  ('Darf sie an der Kasse stehen?', 'Ab dem sechsten Monat nicht „überwiegend bewegungsarm ständig“ mehr als vier Stunden täglich (§ 11 Abs. 5 Satz 2 Nr. 3). Sitz- und Ruhemöglichkeiten müssen immer bestehen (§ 9 Abs. 3).'),
  ('Muss ich Arzttermine freigeben?', 'Ja, für die Zeit, die für die Untersuchungen im Rahmen der Leistungen der gesetzlichen Krankenversicherung bei Schwangerschaft und Mutterschaft erforderlich ist (§ 7 Abs. 1), ohne Entgeltausfall und ohne Nacharbeit (§ 23 Abs. 1).'),
  ('Wie viel Stillzeit steht ihr zu?', 'In den ersten zwölf Monaten auf Verlangen die erforderliche Zeit, mindestens zweimal täglich eine halbe Stunde oder einmal eine Stunde (§ 7 Abs. 2 Satz 1), bezahlt (§ 23 Abs. 1).'),
  ('Gilt die Schutzfrist auch nach einer Fehlgeburt?', 'Ja, ab der 13. Schwangerschaftswoche: zwei, sechs oder acht Wochen je nach Schwangerschaftswoche, außer die Frau erklärt sich ausdrücklich zur Arbeit bereit (§ 3 Abs. 5). Kündigungsschutz besteht vier Monate nach einer Fehlgeburt nach der zwölften Woche (§ 17 Abs. 1 Satz 1 Nr. 2).'),
  ('Darf ich einer Schwangeren kündigen?', 'Nein, wenn Ihnen die Schwangerschaft zum Zeitpunkt der Kündigung bekannt ist oder binnen zwei Wochen nach Zugang mitgeteilt wird (§ 17 Abs. 1). Ausnahmen erklärt nur die oberste Landesbehörde oder die von ihr bestimmte Stelle für zulässig (§ 17 Abs. 2).'),
  ('Was droht, wenn die Gefährdungsbeurteilung fehlt?', 'Eine Geldbuße bis 5.000 Euro (§ 32 Abs. 1 Nr. 6, Abs. 2), bei Fahrlässigkeit höchstens 2.500 Euro (§ 17 Abs. 2 OWiG). Setzen Sie eine schwangere Frau ohne festgelegte Schutzmaßnahmen ein, droht nach Nr. 8 bis 30.000 Euro.'),
  ('Ist eine fehlende Dokumentation bußgeldbewehrt?', 'Nr. 9 und 10 greifen nur zusammen mit einer Verordnung nach § 31 Nr. 5, und eine solche ist auf gesetze-im-internet.de nicht verzeichnet (Stand 5. Dezember 2026). Die Pflicht aus § 14 bleibt; eine Anordnung der Behörde dazu ist über Nr. 16 bis 30.000 Euro bewehrt.'),
  ('Wie lange muss ich die Unterlagen aufbewahren?', 'Mindestens zwei Jahre nach der letzten Eintragung (§ 27 Abs. 5). Dazu gehören die Ergebnisse der Beurteilung (§ 27 Abs. 3 Nr. 4).'),
  ('Muss ich das Mutterschutzgesetz aushängen?', 'Wenn regelmäßig mehr als drei Frauen beschäftigt sind, ja, außer es ist elektronisch jederzeit zugänglich (§ 26 Abs. 1).'),
  ('Gilt das für Auszubildende, Praktikantinnen und Minijobberinnen?', 'Für Auszubildende und Praktikantinnen nach § 26 BBiG ausdrücklich (§ 1 Abs. 2 Satz 2 Nr. 1). Minijobs nennt das Gesetz nicht; maßgeblich ist, ob eine Beschäftigung nach § 7 Abs. 1 SGB IV vorliegt, und eine Mindeststundenzahl nennt § 1 nicht.'),
  ('Kann ich die Aufgaben abgeben?', 'Ja, schriftlich an zuverlässige und fachkundige Personen, die sie „in eigener Verantwortung“ wahrnehmen (§ 9 Abs. 5). Wie weit das Ihre eigene Verantwortung im Bußgeldverfahren mindert, sagt das MuSchG nicht.'),
  ('Was kostet Quickler?', PRICE),
 ])

# Das Problem / So löst Quickler das (17 Dec 2026)
solve(GUIDE,
 ptitle='Eine Beurteilung ohne Anlass und ein Ablauf, wenn eine Frau es mitteilt',
 ptext='Die Gefährdungsbeurteilung nach dem MuSchG ist „für jede Tätigkeit“ zu machen (§ 10 Absatz 1), nicht erst, wenn eine Mitarbeiterin schwanger ist. Teilt eine Frau mit, dass sie schwanger ist oder stillt, muss der Arbeitgeber unverzüglich Schutzmaßnahmen festlegen und die Aufsichtsbehörde benachrichtigen; welche Behörde zuständig ist, bestimmt das Landesrecht. Die Unterlagen sind „mindestens bis zum Ablauf von zwei Jahren nach der letzten Eintragung“ aufzubewahren (§ 27 Absatz 5).',
 stitle='Beurteilung je Tätigkeit und die Schritte nach einer Mitteilung festhalten',
 s1='Bauen Sie den Check aus Ihrer Beurteilung je Tätigkeit, mit den Fragen nach Art, Ausmaß und Dauer der Gefährdung. Für den Fall einer Mitteilung kann ein zweiter Check die Schritte festhalten: Datum der Mitteilung, Schutzmaßnahmen festgelegt, Gespräch angeboten, Aufsichtsbehörde benachrichtigt.',
 s2='Senden Sie den ersten Check an die Person, die die Tätigkeit kennt, und lassen Sie ihn sich an den Tagen wiederholen, die Sie wählen. Den zweiten Check senden Sie jetzt an die Person, die den Fall begleitet.',
 s3='Die Person beschreibt per Sprachnachricht die Tätigkeit und die Maßnahmen, die getroffen sind, und fotografiert bei Bedarf den Arbeitsplatz.',
 s4='Je Tätigkeit stehen Beurteilung, Maßnahmen und Datum der Überprüfung nebeneinander, jede Antwort mit Absender und Zeit. Im zweiten Check stehen die Daten der Schritte nach der Mitteilung. Der Änderungsverlauf zeigt jede Korrektur.',
 s5='Der Link ist für jeden ohne Login zu öffnen; geben Sie ihn nur dort weiter, wo es nötig ist. Oder laden Sie das Protokoll als PDF oder Word herunter.',
 closing='Es beurteilt keine Gefährdung für schwangere oder stillende Frauen, benachrichtigt die Aufsichtsbehörde nicht und spricht nicht für sie.',
)
