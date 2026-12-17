# German law guide: Betriebsarzt und Fachkraft für Arbeitssicherheit, ASiG und DGUV Vorschrift 2 (5 Dec 2026). Reviewed note:
# areas/website/country-notes/de-betriebsarzt-fachkraft-arbeitssicherheit-asig-dguv-v2.md, review log de-l5-review-asig.md.
# Stand of the texts on 5 Dec 2026: ASiG (gesetze-im-internet.de: "Stand:Zuletzt geändert durch Art. 3 Abs. 5 G v. 20.4.2013 I 868"),
# SGB VII (Zuletzt geändert durch Art. 3 G v. 12.5.2026 I Nr. 140), OWiG § 17, ArbSchG §§ 5, 6;
# DGUV Vorschrift 2 Muster (Titelblatt "November 2024", "Dezember 2025: formale Korrektur in § 3", Ausgabedatum 2024.11),
# DGUV Vorschrift 2 Fassung BG BAU vom 1. Januar 2011, WZ-Liste der DGUV (Ausgabedatum 2025.11).
from country_guides_de_common import base, PRICE, gl, gii, ol, ul, p, a, solve, solve

AS = 'asig/'
AS2 = gii(AS + '__2.html', 'ASiG § 2')
AS3 = gii(AS + '__3.html', 'ASiG § 3')
AS4 = gii(AS + '__4.html', 'ASiG § 4')
AS5 = gii(AS + '__5.html', 'ASiG § 5')
AS6 = gii(AS + '__6.html', 'ASiG § 6')
AS7 = gii(AS + '__7.html', 'ASiG § 7')
AS8 = gii(AS + '__8.html', 'ASiG § 8')
AS9 = gii(AS + '__9.html', 'ASiG § 9')
AS10 = gii(AS + '__10.html', 'ASiG § 10')
AS11 = gii(AS + '__11.html', 'ASiG § 11')
AS12 = gii(AS + '__12.html', 'ASiG § 12')
AS13 = gii(AS + '__13.html', 'ASiG § 13')
AS17 = gii(AS + '__17.html', 'ASiG § 17')
AS18 = gii(AS + '__18.html', 'ASiG § 18')
AS19 = gii(AS + '__19.html', 'ASiG § 19')
AS20 = gii(AS + '__20.html', 'ASiG § 20')
S2 = gii('sgb_7/__2.html', 'SGB VII § 2')
S15 = gii('sgb_7/__15.html', 'SGB VII § 15')
S17 = gii('sgb_7/__17.html', 'SGB VII § 17')
S19 = gii('sgb_7/__19.html', 'SGB VII § 19')
S22 = gii('sgb_7/__22.html', 'SGB VII § 22')
S209 = gii('sgb_7/__209.html', 'SGB VII § 209')
O17 = gii('owig_1968/__17.html', 'OWiG § 17')
AG6 = gii('arbschg/__6.html', 'ArbSchG § 6')
DV2 = a('https://publikationen.dguv.de/regelwerk/dguv-vorschriften/5054/betriebsaerztinnen-und-betriebsaerzte-sowie-fachkraefte-fuer-arbeitssicherheit', 'DGUV Vorschrift 2 (Muster, November 2024)')
BGBAU = a('https://publikationen.dguv.de/media/pdf/f1/38/3d/Vorschrift2-bgbau.pdf', 'DGUV Vorschrift 2, Fassung der BG BAU vom 1. Januar 2011')
OLD = a('https://publikationen.dguv.de/regelwerk/dguv-vorschriften/1195/betriebsaerzte-und-fachkraefte-fuer-arbeitssicherheit', 'Seite der bisherigen Fassungen bei der DGUV')
WZ = a('https://publikationen.dguv.de/praevention/allgemeine-informationen/5215/vollstaendige-liste-der-zuordnung-der-betriebsarten-zu-den-betreuungsgruppen-mit-den-angaben-aller-un', 'WZ-Liste der DGUV')
GGB = gl('gefaehrdungsbeurteilung', 'unserem Leitfaden zur Gefährdungsbeurteilung')
GVS = gl('arbeitsmedizinische-vorsorge-arbmedvv', 'Arbeitsmedizinische Vorsorge nach ArbMedVV')
GUW = gl('unterweisung-arbeitsschutz', 'Unterweisung der Beschäftigten im Arbeitsschutz')
GEH = gl('erste-hilfe-im-betrieb-ersthelfer', 'Erste Hilfe im Betrieb')
GMU = gl('mutterschutz-gefaehrdungsbeurteilung', 'Mutterschutz im Betrieb')
GPS = gl('psa-persoenliche-schutzausruestung-bereitstellen', 'Persönliche Schutzausrüstung (PSA) im Betrieb')
GAM = gl('pruefung-von-arbeitsmitteln-betrsichv', 'Prüfung von Arbeitsmitteln nach BetrSichV')
GBR = gl('brandschutz-checkliste', 'Brandschutz im Betrieb')

GUIDE = base('betriebsarzt-fachkraft-arbeitssicherheit-asig-dguv-v2',
 title='Betriebsarzt und Fachkraft für Arbeitssicherheit bestellen (ASiG, DGUV Vorschrift 2) | Quickler',
 desc='Betriebsarzt und Fachkraft für Arbeitssicherheit: schriftliche Bestellung nach ASiG, Schwelle 20 oder 10 Beschäftigte je nach Fassung der DGUV Vorschrift 2, Einsatzzeiten, Arbeitsschutzausschuss, Sicherheitsbeauftragte, Bußgelder. Mit Beispielrechnung.',
 h1='Betriebsarzt und Fachkraft für Arbeitssicherheit: Wann und wie Sie sie bestellen',
 lede='Jeder Arbeitgeber mit Beschäftigten muss nach dem Arbeitssicherheitsgesetz (ASiG) Betriebsärzte und Fachkräfte für Arbeitssicherheit schriftlich bestellen, soweit das nach Betriebsart, Zahl der Beschäftigten und Betriebsorganisation erforderlich ist. Eine Mindestgröße nennt das Gesetz nicht. Wie viel Betreuung nötig ist, regelt die DGUV Vorschrift 2 Ihres Unfallversicherungsträgers (UVT): im Muster von 2024 gilt die Grenze 20 Beschäftigte, in älteren Fassungen wie der der BG BAU von 2011 die Grenze 10. Hier lesen Sie, welche Fassung für Sie maßgeblich ist, wie die Betreuung bis und über der Grenze aussieht, was Arbeitsschutzausschuss und Sicherheitsbeauftragte verlangen, was in die Akte gehört und welche Bußgelder die Texte nennen, mit einer erfundenen Beispielrechnung. Was wir nicht bestätigen konnten, steht ausdrücklich dabei. Dies ist ein praktischer Leitfaden, keine Rechtsberatung.',
 take=['Bestellen Sie Betriebsärztin oder Betriebsarzt und Fachkraft für Arbeitssicherheit schriftlich, mit Datum, und legen Sie die Bestellung in die Akte. Haben Sie einen Betriebsrat, holen Sie dessen Zustimmung vorher ein.',
  'Fragen Sie Ihren Unfallversicherungsträger (UVT), welche Fassung der DGUV Vorschrift 2 für Sie gilt: Die Schwelle liegt je nach Fassung bei 20 oder bei 10 Beschäftigten. Legen Sie die Antwort ab.',
  'Zählen Sie Ihre Beschäftigten nach den Regeln Ihrer Fassung (Teilzeit zählt mit 0,5, 0,75 oder 1,0) und prüfen Sie, ob Sie in Anlage 1 (anlassbezogene Betreuung) oder in Anlage 2 (Grundbetreuung mit Einsatzzeiten) fallen.',
  'Vereinbaren Sie die Aufgaben und Einsatzzeiten elektronisch oder schriftlich mit den Betreuenden und verlangen Sie regelmäßig Berichte, auch mit Nachweisen über deren Fortbildungen.',
  'Bilden Sie ab mehr als 20 Beschäftigten einen Arbeitsschutzausschuss, der mindestens einmal vierteljährlich tagt, und prüfen Sie, ob Sie Sicherheitsbeauftragte brauchen (ab regelmäßig 50 Beschäftigten, bei mehr als 20 und weniger als 50 nur bei besonderer Gefährdung). In Kitas und Schulen zählen die Kinder und Schüler mit.',
  'Informieren Sie die Beschäftigten über die Art der Betreuung und die Betreuenden, und halten Sie die Nachweise bereit: Die Aufsicht kann sie verlangen.'],
 panels=[
  ('Das Wichtigste in Kürze', ul([
    'Jeder Arbeitgeber muss nach dem ASiG Betriebsärzte und Fachkräfte für Arbeitssicherheit „schriftlich“ bestellen, „soweit dies erforderlich ist“ im Hinblick auf Betriebsart, Zahl der Beschäftigten und Betriebsorganisation (' + AS2 + ' Absatz 1, ' + AS5 + ' Absatz 1). Eine Untergrenze steht im Gesetz nicht. Das Gesetz gilt nicht für Beschäftigte im Haushalt (' + AS17 + ' Absatz 1).',
    'Wie viel Betreuung nötig ist, regelt die DGUV Vorschrift 2 Ihres Unfallversicherungsträgers. Im Muster von 2024 gilt: bis 20 Beschäftigte Anlage 1 (Unterstützung bei der Gefährdungsbeurteilung und anlassbezogene Betreuung), über 20 Beschäftigte Anlage 2 (Grundbetreuung mit festen Einsatzzeiten plus betriebsspezifische Betreuung). In älteren Fassungen, zum Beispiel der der BG BAU von 2011, liegt die Schwelle bei 10.',
    'Einsatzzeiten der Grundbetreuung (Muster 2024 und BG BAU 2011 gleich): Gruppe I 2,5, Gruppe II 1,5, Gruppe III 0,5 Stunden je Beschäftigtem und Jahr. Jede der beiden Professionen, Betriebsarzt und Fachkraft, bekommt mindestens 20 Prozent. Die Fassung der BG BAU von 2011 sagt zusätzlich: nicht weniger als 0,2 Stunden je Beschäftigtem und Jahr.',
    'Alternative Betreuung: Anlage 3 (im Muster bis höchstens 50 Beschäftigte) und Anlage 4 über Kompetenzzentren (im Muster bis 20 Beschäftigte) kann der Unternehmer wählen, wenn er „aktiv in das Betriebsgeschehen eingebunden ist“ und die Beschäftigtenzahl die Obergrenze seines UVT nicht übersteigt. Voraussetzung sind Informations- und Motivationsmaßnahmen (bei Anlage 3 auch Fortbildung) und Nachweise.',
    'Arbeitsschutzausschuss: in Betrieben mit mehr als zwanzig Beschäftigten, mindestens einmal vierteljährlich (' + AS11 + ').',
    'Sicherheitsbeauftragte: ab regelmäßig 50 Beschäftigten; bei mehr als 20 und weniger als 50 nur bei besonderer Gefährdung (' + S22 + '). Kinder in Tageseinrichtungen, Schüler, Studierende und Lernende zählen als Beschäftigte mit. Wer entgegen § 22 keinen Sicherheitsbeauftragten bestellt, handelt ordnungswidrig (§ 209 Absatz 1 Nummer 3a SGB VII, bis zu 10.000 Euro).',
    'Die Bestellung und die Berichte der Betreuenden gehören in die Akte. Die Nichtbestellung von Betriebsarzt und Fachkraft ist im ASiG nicht unmittelbar bußgeldbewehrt. Bußgeldbewehrt ist der Verstoß gegen eine vollziehbare Anordnung der Behörde (§ 20 ASiG, bis zu 25.000 Euro) oder einer Aufsichtsperson des UVT (§ 209 Absatz 1 Nummer 2 SGB VII, bis zu 10.000 Euro) sowie Auskunft und Besichtigung nach § 13 ASiG (bis zu 500 Euro).']),
   p('Stand der Texte: 5. Dezember 2026. Dies ist eine Erklärung der amtlichen Texte, keine Rechtsberatung. Was nicht gelesen oder nicht bestätigt werden konnte, wird im Text nicht als Tatsache behauptet. Prüfen Sie die Fassung Ihres UVT: Die für Sie gültige Vorschrift erhalten Sie dort.')),

  ('Quellen: was gelesen wurde, was nicht', p('Am 5. Dezember 2026 live von gesetze-im-internet.de gelesen:'),
   ul(['Arbeitssicherheitsgesetz (ASiG), §§ 1 bis 20; die Seite zeigt am 5. Dezember 2026 „Stand:Zuletzt geändert durch Art. 3 Abs. 5 G v. 20.4.2013 I 868“: ' + gii('asig/', 'ASiG im Volltext'),
     'SGB VII §§ 2, 15, 17, 19, 22 und 209, Stand „Zuletzt geändert durch Art. 3 G v. 12.5.2026 I Nr. 140“: ' + S22 + ', ' + S209 + ' und die übrigen Paragrafen auf ' + gii('sgb_7/', 'SGB VII im Volltext'),
     'OWiG § 17 (Höhe der Geldbuße): ' + O17,
     'Arbeitsschutzgesetz (ArbSchG), §§ 5 und 6: ' + gii('arbschg/', 'ArbSchG im Volltext')]),
   p('Von publikationen.dguv.de gelesen:'),
   ul(['' + DV2 + ': Muster-Unfallverhütungsvorschrift, Titelblatt „November 2024“ mit dem Vermerk „Dezember 2025: formale Korrektur in § 3“, Ausgabedatum 2024.11, 54 Seiten.',
     '' + BGBAU + '.',
     '' + OLD + ' (Übersicht der bisherigen UVT-Fassungen).',
     '' + WZ + ' (Zuordnung der Betriebsarten zu den Betreuungsgruppen, Ausgabedatum 2025.11, 15 Seiten).']),
   p('Wichtig: Die DGUV Vorschrift 2 gibt es als Muster der DGUV und in je einer Fassung der Unfallversicherungsträger. Verbindlich ist die Fassung Ihres UVT: „Die für Sie gültige Vorschrift erhalten Sie bei Ihrem zuständigen Unfallversicherungsträger.“ Gelesen wurden zwei Texte: das Muster vom November 2024 (Schwelle 20 Beschäftigte) und die Fassung der BG BAU vom 1. Januar 2011 (Schwelle 10 Beschäftigte). Welche Fassung für welchen Betrieb gilt, hängt vom UVT ab. Gelesen sind nur diese zwei Texte und die Listen auf den beiden DGUV-Seiten.'),
   p('Nicht gelesen oder nicht bestätigt: die Fassungen aller anderen Unfallversicherungsträger, die trägerspezifischen WZ-Auszüge, die DGUV Regel 100-002 (Empfehlungen, keine Vorschrift), Übergangsbestimmungen einzelner UVT, Bußgeldvorschriften in anderen UVT-Fassungen und Gerichtsentscheidungen. Die Einzelheiten stehen im Abschnitt „Was wir nicht bestätigen konnten“. Was dort steht, behauptet diese Seite nicht als Tatsache.')),

  ('Wer muss bestellen?',
   p('Das Gesetz sagt es für beide Professionen fast gleichlautend. Für Betriebsärzte: „Der Arbeitgeber hat Betriebsärzte schriftlich zu bestellen und ihnen die in § 3 genannten Aufgaben zu übertragen, soweit dies erforderlich ist im Hinblick auf“ die Betriebsart und die damit für die Arbeitnehmer verbundenen Unfall- und Gesundheitsgefahren, die Zahl und Zusammensetzung der Arbeitnehmer und die Betriebsorganisation (' + AS2 + ' Absatz 1). Für Fachkräfte für Arbeitssicherheit gilt dasselbe (' + AS5 + ' Absatz 1), mit einem vierten Gesichtspunkt: „die Kenntnisse und die Schulung des Arbeitgebers oder der nach § 13 Abs. 1 Nr. 1, 2 oder 3 des Arbeitsschutzgesetzes verantwortlichen Personen in Fragen des Arbeitsschutzes“.'),
   p('<strong>Keine Untergrenze im Gesetz.</strong> Das ASiG nennt keine Mindestgröße. Der Satz „Wir sind zu klein“ steht dort nicht. Wie die Betreuung in Kleinstbetrieben erfüllt wird, regelt die DGUV Vorschrift 2 Ihres UVT: über Anlage 1 (anlassbezogene Betreuung) oder über die alternative Betreuung.'),
   p('<strong>Der Arbeitgeber bleibt in der Pflicht.</strong> Er hat „dafür zu sorgen, daß die von ihm bestellten Betriebsärzte ihre Aufgaben erfüllen“, und er hat sie zu unterstützen (' + AS2 + ' Absatz 2, ' + AS5 + ' Absatz 2). Er muss die Fortbildung der Betreuenden ermöglichen, und: „Die Kosten der Fortbildung trägt der Arbeitgeber.“ (§ 2 Absatz 3, § 5 Absatz 3).'),
   p('<strong>Überbetriebliche Dienste.</strong> „Die Verpflichtung des Arbeitgebers, Betriebsärzte und Fachkräfte für Arbeitssicherheit zu bestellen, kann auch dadurch erfüllt werden, daß der Arbeitgeber einen überbetrieblichen Dienst von Betriebsärzten oder Fachkräften für Arbeitssicherheit zur Wahrnehmung der Aufgaben nach § 3 oder § 6 verpflichtet“ (' + AS19 + '). Ein überbetrieblicher Dienst kann die Pflicht also vollständig übernehmen. Der Vertrag mit dem Dienst sollte erkennen lassen, welche Aufgaben und welche Einsatzzeiten vereinbart sind.'),
   p('<strong>Weisungsfreiheit.</strong> „Betriebsärzte und Fachkräfte für Arbeitssicherheit sind bei der Anwendung ihrer arbeitsmedizinischen und sicherheitstechnischen Fachkunde weisungsfrei.“ Sie dürfen deswegen nicht benachteiligt werden und „unterstehen unmittelbar dem Leiter des Betriebs“ (' + AS8 + ' Absatz 1 und 2). Der Arbeitgeber kann ihnen also Aufgaben übertragen und sie unterstützen, aber nicht vorschreiben, zu welchem fachlichen Ergebnis sie kommen.'),
   p('<strong>Betriebsrat.</strong> „Die Betriebsärzte und Fachkräfte für Arbeitssicherheit sind mit Zustimmung des Betriebsrats zu bestellen und abzuberufen“ (' + AS9 + ' Absatz 3 Satz 1). Das gilt auch, wenn die Aufgaben erweitert oder eingeschränkt werden (Satz 2). Vor der Verpflichtung oder Entpflichtung eines freiberuflich tätigen Arztes, einer freiberuflich tätigen Fachkraft für Arbeitssicherheit oder eines überbetrieblichen Dienstes ist der Betriebsrat zu hören (Satz 3). Besteht kein Betriebsrat, entfällt diese Beteiligung.'),
   p('<strong>Haushalt.</strong> „Dieses Gesetz ist nicht anzuwenden, soweit Arbeitnehmer im Haushalt beschäftigt werden.“ (' + AS17 + ' Absatz 1).'),
   p('Quellen: ' + AS2 + '; ' + AS5 + '; ' + AS8 + '; ' + AS9 + '; ' + AS17 + '; ' + AS19 + '.')),

  ('Was machen Betriebsarzt und Fachkraft?',
   p('<strong>Betriebsärzte</strong> haben die Aufgabe, „den Arbeitgeber beim Arbeitsschutz und bei der Unfallverhütung in allen Fragen des Gesundheitsschutzes zu unterstützen“ (' + AS3 + ' Absatz 1). Dazu gehören unter anderem die Beurteilung der Arbeitsbedingungen, die Organisation der Ersten Hilfe, die Auswahl von Körperschutzmitteln und die Pausenregelung. Sie untersuchen, beurteilen und beraten Arbeitnehmer, sie begehen die Arbeitsstätten „in regelmäßigen Abständen“, teilen festgestellte Mängel dem Arbeitgeber oder der verantwortlichen Person mit und achten auf die Benutzung der Körperschutzmittel. „Zu den Aufgaben der Betriebsärzte gehört es nicht, Krankmeldungen der Arbeitnehmer auf ihre Berechtigung zu überprüfen.“ (§ 3 Absatz 3).'),
   p('<strong>Fachkräfte für Arbeitssicherheit</strong> haben die Aufgabe, den Arbeitgeber „in allen Fragen der Arbeitssicherheit einschließlich der menschengerechten Gestaltung der Arbeit zu unterstützen“ (' + AS6 + '). Sie überprüfen die Betriebsanlagen und die technischen Arbeitsmittel „insbesondere vor der Inbetriebnahme“ sicherheitstechnisch, begehen die Arbeitsstätten, untersuchen Arbeitsunfälle und wirken bei der Schulung der Sicherheitsbeauftragten mit.'),
   p('<strong>Zusammenarbeit.</strong> Beide arbeiten zusammen. „Dazu gehört es insbesondere, gemeinsame Betriebsbegehungen vorzunehmen.“ (' + AS10 + '). Für die Praxis empfehlen wir: Planen Sie die gemeinsame Begehung fest ein und lassen Sie ihr Ergebnis im Bericht der Betreuenden festhalten.'),
   p('Zur Gefährdungsbeurteilung, die in der Regelbetreuung eine große Rolle spielt, siehe ' + GGB + '. Zur arbeitsmedizinischen Vorsorge, die nicht auf die Einsatzzeiten der Grundbetreuung angerechnet wird, siehe ' + GVS + '.'),
   p('Quellen: ' + AS3 + '; ' + AS6 + '; ' + AS10 + '.')),

  ('Welche Fassung der DGUV Vorschrift 2 gilt für mich?',
   p('Die DGUV Vorschrift 2 wurde nach der Seite der DGUV „erstmalig im Januar 2011 in Kraft gesetzt“. Die Mitgliederversammlung der DGUV „beschloss“ in ihrer Sitzung 2/2024 am 28./29. November 2024 „einen angepassten Mustertext“. Dazu steht dort: „Die Inkraftsetzung erfolgt durch die Unfallversicherungsträger und wird in der Regel auf deren Internetseite bekanntgegeben.“ Das Muster allein bindet also noch keinen Betrieb. Maßgeblich ist, was Ihr UVT in Kraft gesetzt hat.'),
   p('Auf der Seite der DGUV waren am 5. Dezember 2026 neun Unfallversicherungsträger mit neuer Fassung gelistet: BGETEM, BGHM, BGHW, BGN, VBG, UKH, UKNRW, UKS und UVB. Dazu steht dort: „Für Mitgliedsbetriebe anderer Unfallversicherungsträger gilt nach wie vor die bisherige DGUV Vorschrift 2“. Die ' + OLD + ' nennt 20 Unfallversicherungsträger mit Namen, darunter die Berufsgenossenschaft der Bauwirtschaft (Text vom 1. Januar 2011), die BGW und die BG RCI, und verlinkt zusätzlich ohne Namen eine Datei der BG Verkehr. UKNRW und UKS stehen auf beiden Seiten. Ob die BG BAU inzwischen eine neue Fassung hat, steht auf der DGUV-Seite am 5. Dezember 2026 nicht; die Seite der BG BAU wurde nicht gelesen. Für Ihren Betrieb gilt der Text Ihres UVT: Fragen Sie im Zweifel dort nach und legen Sie die Antwort ab.'),
   p('<strong>Die wesentlichen Unterschiede der beiden gelesenen Texte:</strong>'),
   ul(['<strong>Regelbetreuung ohne feste Einsatzzeiten (Anlage 1).</strong> BG BAU 2011: „Betrieben mit bis zu 10 Beschäftigten“. Muster 2024: „Betrieben mit bis zu 20 Beschäftigten“.',
     '<strong>Grundbetreuung mit Einsatzzeiten (Anlage 2).</strong> BG BAU 2011: mehr als 10 Beschäftigte. Muster 2024: mehr als 20 Beschäftigte.',
     '<strong>Einsatzzeiten Gruppe I, II, III.</strong> Beide Texte: 2,5, 1,5 und 0,5 Stunden je Beschäftigtem und Jahr, Mindestanteil 20 Prozent je Leistungserbringer. BG BAU 2011 zusätzlich: „jedoch nicht weniger als 0,2 Std./Jahr pro Beschäftigtem/r“.',
     '<strong>Wiederholung in Anlage 1.</strong> BG BAU 2011: „Die Grundbetreuung wird bei maßgeblicher Änderung der Arbeitsverhältnisse, spätestens aber nach 2 Jahren wiederholt.“ Muster 2024: Die Unterstützung bei der Gefährdungsbeurteilung ist „bei maßgeblicher Änderung der Arbeitsbedingungen, spätestens aber nach … Jahren zu wiederholen“; die Zahl setzt der UVT ein, als Orientierung nennt das Muster für Gruppe I höchstens ein Jahr, für Gruppe II höchstens drei Jahre, für Gruppe III höchstens fünf Jahre.',
     '<strong>Alternative Betreuung.</strong> BG BAU 2011: Anlage 3 bis 50 Beschäftigte, Anlage 4 (Kompetenzzentren) bis 10. Muster 2024: Anlage 3 bis höchstens 50, Anlage 4 (Kompetenzzentren) bis 20; die konkrete Obergrenze setzt der UVT.',
     '<strong>Schulung des Unternehmers (Anlage 3).</strong> BG BAU 2011: 24 Lehreinheiten in Präsenz und 8 als Selbstlernmaßnahme binnen 3 Jahren, danach Fortbildung alle höchstens 3 Jahre mit mindestens 8 Lehreinheiten. Muster 2024: Die Fristen setzt der UVT, jeweils höchstens 5 Jahre; der Umfang in Lehreinheiten bleibt offen.',
     '<strong>Bericht (§ 5).</strong> BG BAU 2011: „regelmäßig schriftlich“. Muster 2024: „regelmäßig elektronisch oder schriftlich“, mit Nachweisen über erforderliche Fortbildungen.',
     '<strong>Digitale Betreuung.</strong> BG BAU 2011: keine Regel (das Inhaltsverzeichnis nennt die §§ 1 bis 7). Muster 2024: Präsenz ist der Grundsatz; in der Regelbetreuung ist bis zu ein Drittel der Leistungen digital möglich, wenn der Betrieb durch eine Erstbegehung bekannt ist (§ 6 Absatz 2).',
     '<strong>Teilzeit.</strong> BG BAU 2011: Verweis auf „§ 6 Abs. 1 Satz 4 des Arbeitsschutzgesetzes“; diesen Satz enthält der heutige ' + AG6 + ' nicht mehr (siehe „Was wir nicht bestätigen konnten“). Muster 2024: 0,5, 0,75 und 1,0 (§ 2 Absatz 5).']),
   p('<strong>Die kurze Regel:</strong> Wer bei der Grenze 20 liegt, muss die Fassung seines UVT kennen. Ein Betrieb mit 15 Beschäftigten ist nach dem Muster 2024 in Anlage 1, nach der Fassung der BG BAU von 2011 aber schon in Anlage 2. Das ändert, ob feste Einsatzzeiten gelten. Die DGUV beschreibt die Änderung selbst so: „Die Betreuungsformen für Kleinstbetriebe mit bis zu 10 Beschäftigten (Anlage 1 und Anlage 4 DGUV Vorschrift 2) werden in der angepassten Fassung der DGUV Vorschrift 2 auf Kleinbetriebe mit bis zu 20 Beschäftigten ausgeweitet.“'),
   p('Quellen: ' + DV2 + '; ' + BGBAU + '; ' + OLD + '.')),

  ('Betriebe bis 20 (Muster 2024) beziehungsweise bis 10 Beschäftigte (BG BAU 2011): Anlage 1',
   p('Im Muster 2024 gilt: „Bei Betrieben mit bis zu 20 Beschäftigten richtet sich der Umfang der betriebsärztlichen und sicherheitstechnischen Betreuung nach Anlage 1.“ Die Betreuung umfasst „die Unterstützung des Unternehmers bei der Erstellung und Aktualisierung der Beurteilung der Arbeitsbedingungen (Gefährdungsbeurteilung) und die Durchführung anlassbezogener Betreuungen“. Bei der Gefährdungsbeurteilung „muss der Sachverstand von Betriebsärztinnen oder Betriebsärzten sowie Fachkräften für Arbeitssicherheit einbezogen werden“. Die Unterstützung ist bei maßgeblicher Änderung der Arbeitsbedingungen zu wiederholen, spätestens nach der Zahl von Jahren, die Ihr UVT einsetzt.'),
   p('<strong>Anlassbezogene Betreuung.</strong> „Der Unternehmer ist verpflichtet, sich bei besonderen Anlässen durch eine Betriebsärztin oder einen Betriebsarzt oder eine Fachkraft für Arbeitssicherheit mit branchenspezifischen Kenntnissen“ betreuen zu lassen. Bei den folgenden Anlässen (Auszug aus dem Muster) „hat der Unternehmer zu prüfen, ob eine Betreuung durch die Betriebsärztin oder den Betriebsarzt, durch die Fachkraft für Arbeitssicherheit oder durch beide Professionen erforderlich ist“:'),
   ul(['Planung, Errichtung und Änderung von Betriebsanlagen',
     'Einführung neuer Arbeitsmittel mit erhöhtem Gefährdungspotenzial',
     'grundlegende Änderung von Arbeitsverfahren',
     'Einführung neuer Arbeitsstoffe mit erhöhtem Gefährdungspotenzial',
     'Tätigkeit von Personen mit besonderem Schutzbedürfnis, insbesondere Schwangere, Stillende, Jugendliche und schwerbehinderte Menschen',
     'Untersuchung von Unfällen und Berufskrankheiten',
     'Erstellung von Notfall-, Hygiene-, Pandemie- und Alarmplänen',
     'Erforderlichkeit der Durchführung der arbeitsmedizinischen Vorsorge']),
   p('Die Pflicht lautet also nicht, bei jedem dieser Anlässe automatisch jemanden zu rufen, sondern zu prüfen, ob und durch welche Profession eine Betreuung erforderlich ist. Eine Pflicht, diese Prüfung aufzuschreiben, steht in Anlage 1 des Musters nicht. Wir empfehlen trotzdem, sie festzuhalten: Anlass, Datum, Ergebnis, gegebenenfalls Name der betreuenden Person. Siehe auch ' + GMU + ' und ' + GVS + '.'),
   p('<strong>BG BAU 2011.</strong> Dieselbe Regelbetreuung gilt dort in „Betrieben mit bis zu 10 Beschäftigten“, und „Die Grundbetreuung wird bei maßgeblicher Änderung der Arbeitsverhältnisse, spätestens aber nach 2 Jahren wiederholt.“'),
   p('Quellen: ' + DV2 + '; ' + BGBAU + '.')),

  ('Betriebe über 20 (Muster 2024) beziehungsweise über 10 Beschäftigte (BG BAU 2011): Anlage 2',
   p('Im Muster 2024: „Bei Betrieben mit mehr als 20 Beschäftigten gelten die Bestimmungen nach Anlage 2.“ Die Betreuung besteht aus Grundbetreuung und betriebsspezifischer Betreuung. Die Aufgaben sind mit den Betreuenden „elektronisch oder schriftlich“ zu vereinbaren.'),
   p('<strong>Grundbetreuung.</strong> Das Muster kennt drei Betreuungsgruppen mit festen Einsatzzeiten, angegeben in Stunden pro Beschäftigtem und Jahr:'),
   ul(['Gruppe I: 2,5 Stunden',
     'Gruppe II: 1,5 Stunden',
     'Gruppe III: 0,5 Stunden']),
   p('„Bei der Aufteilung der Zeiten auf die Betriebsärztin oder den Betriebsarzt und die Fachkraft für Arbeitssicherheit ist in der Grundbetreuung ein Mindestanteil von 20 Prozent für jeden dieser Leistungserbringer anzusetzen.“ „Wegezeiten können nicht als Einsatzzeiten angerechnet werden.“ Die arbeitsmedizinische Vorsorge ist „nicht auf die Einsatzzeiten der Grundbetreuung anzurechnen“, sie gehört zur betriebsspezifischen Betreuung.'),
   p('<strong>Betriebsspezifische Betreuung.</strong> Sie hat keine festen Stunden. „Der Unternehmer muss ermitteln und prüfen, welche Leistungen in der betriebsspezifischen Betreuung erforderlich sind und welcher Personalaufwand dafür benötigt wird“ (Anlage 2 Abschnitt III). Für betriebsartenspezifische Besonderheiten kann der UVT in der DGUV Regel 100-002 Betreuungszeiten „empfehlen“. Das ist eine Empfehlung, keine Vorschrift; die Regel wurde nicht gelesen. Bei der Ermittlung „hat er sich von einer Betriebsärztin oder einem Betriebsarzt sowie einer Fachkraft für Arbeitssicherheit beraten zu lassen“; auf der Grundlage des ermittelten Personalaufwandes legt er die Leistungen mit ihnen fest und vereinbart sie „elektronisch oder schriftlich“ (Anlage 2 Abschnitt III).'),
   p('<strong>Welche Gruppe?</strong> Die Zuordnung der Betriebsart zur Gruppe erfolgt über den WZ-Schlüssel (Anlage 2 Abschnitt IV). Das Muster enthält einen Auszug; die vollständige Liste führt die DGUV: „Die Unfallversicherungsträger veröffentlichen in ihren Fassungen der DGUV Vorschrift 2 trägerspezifische Auszüge der nachfolgenden Liste“. Beispiele aus der ' + WZ + ' (Ausgabe 2025.11; die Gruppenspalte wurde per Skript aus der Position des Kreuzes im PDF gelesen):'),
   ul(['41.2 Bau von Gebäuden: Gruppe I',
     '43.21 Elektroinstallation und 43.22 Gas-, Wasser-, Heizungs- sowie Lüftungs- und Klimainstallation: Gruppe II',
     '56.1 Restaurants, Gaststätten: Gruppe II',
     '81.21 Allgemeine Gebäudereinigung, 85.1 Kindertageseinrichtungen und Vorschulen, 87.1 Pflegeheime: Gruppe III']),
   p('Maßgeblich ist der Auszug in der Fassung Ihres UVT; für UVT mit der bisherigen Fassung gilt deren eigener Auszug. Diese Auszüge konnten wir nicht lesen (siehe „Was wir nicht bestätigen konnten“).'),
   p('<strong>Wie Teilzeit zählt.</strong> Teilzeitbeschäftigte zählen bei der Berechnung der Schwellenwerte nach Muster § 2 Absatz 5 mit 0,5 (bis 20 Wochenstunden), 0,75 (mehr als 20 bis 30 Wochenstunden) und 1,0 (mehr als 30 Wochenstunden). Das Muster legt „jährliche Durchschnittszahlen“ zugrunde.'),
   p('<strong>BG BAU 2011.</strong> Dort gilt Anlage 2 für Betriebe mit mehr als 10 Beschäftigten. Die Einsatzzeiten sind dieselben (2,5, 1,5 und 0,5 Stunden je Beschäftigtem und Jahr), der Mindestanteil beträgt 20 Prozent der Grundbetreuung, „jedoch nicht weniger als 0,2 Std./Jahr pro Beschäftigtem/r“.'),
   p('<strong>Abweichungen im Einzelfall.</strong> Ihr UVT kann im Einzelfall Abweichungen zulassen (Muster § 2 Absatz 6).'),
   p('Quellen: ' + DV2 + '; ' + BGBAU + '; ' + WZ + '.')),

  ('Alternative Betreuung (Anlage 3 und 4)',
   p('Der Unternehmer kann „ein alternatives Betreuungsmodell wählen, wenn er aktiv in das Betriebsgeschehen eingebunden ist“ und die Zahl der Beschäftigten bis zur Obergrenze des UVT beträgt (Muster § 2 Absatz 4). Das Muster nennt für Anlage 3 höchstens 50 Beschäftigte und für Anlage 4 (Betreuung über Kompetenzzentren) höchstens 20; die konkrete Obergrenze setzt der UVT. Bei der BG BAU 2011 sind es 50 für Anlage 3 und 10 für Anlage 4.'),
   p('<strong>Pflichten des Unternehmers.</strong> Er muss an Informations-, Motivations- und Fortbildungsmaßnahmen teilnehmen (bei Anlage 4 an Informations- und Motivationsmaßnahmen) und hat im Betrieb „zur Einsichtnahme durch die zuständigen Aufsichtsorgane“ vorzuhalten:'),
   ul(['den „Teilnahmenachweis an den Maßnahmen zur Motivation, Information sowie der Fortbildung“,',
     '„aktuelle Unterlagen über die im Betrieb durchgeführte Beurteilung der Arbeitsbedingungen“ und',
     'die Berichte nach § 5.']),
   p('„Erfüllt der Unternehmer seine Verpflichtungen im Rahmen der alternativen Betreuungsform nicht, unterliegt er mit seinem Betrieb der Regelbetreuung“ nach § 2 Absatz 2 oder 3 (Anlage 3 Abschnitt IV). Wer die Nachweise nicht führt, riskiert also den Rückfall in die Regelbetreuung.'),
   p('<strong>Fristen.</strong> Die Einzelheiten setzt der UVT ein. Das Muster gibt für Anlage 3 nur vor, dass die Motivations- und Informationsmaßnahmen innerhalb von höchstens 5 Jahren zu absolvieren sind und die Fortbildung danach im Abstand von höchstens 5 Jahren folgt; der Umfang in Lehreinheiten bleibt offen. Bei der BG BAU 2011 sind es „insgesamt 24 Lehreinheiten in Präsenz sowie 8 Lehreinheiten als Selbstlernmaßnahme“ binnen drei Jahren, danach mindestens 8 Lehreinheiten alle höchstens drei Jahre. Bei Anlage 4 betreut ein Kompetenzzentrum; der Unternehmer nimmt an Informations- und Motivationsmaßnahmen teil.'),
   p('<strong>Digitale Betreuung.</strong> In der alternativen Betreuung entscheidet der Unternehmer auf Grundlage seiner Gefährdungsbeurteilung über Art und Umfang digitaler Betreuung (Muster § 6 Absatz 3).'),
   p('<strong>Wird man dadurch selbst Fachkraft?</strong> Nein. In der alternativen Betreuung werden Sie als Unternehmer geschult und legen den Betreuungsbedarf selbst fest, holen aber bei besonderen Anlässen Betriebsarzt, Fachkraft oder Kompetenzzentrum hinzu. Fachkraft für Arbeitssicherheit werden Sie dadurch nicht. Ob und bis zu welcher Größe Ihr UVT die alternative Betreuung anbietet, steht in seiner Fassung.'),
   p('Quellen: ' + DV2 + '; ' + BGBAU + '.')),

  ('Digitale Betreuung nach dem Muster 2024',
   p('Das Muster 2024 sagt: „Betriebsärztliche und sicherheitstechnische Betreuung muss grundsätzlich in Präsenz erbracht werden.“ In der Regelbetreuung (Anlage 1 und 2) sind „jeweils bis zu einem Drittel der Leistungen“ digital möglich, wenn der Betrieb durch eine Erstbegehung bekannt ist (§ 6 Absatz 1 und 2). Ihr UVT kann einen höheren Anteil vorsehen, der aber „einen Anteil von 50 % der Gesamtleistungen nicht überschreiten“ darf. In der alternativen Betreuung entscheiden Sie anhand der Gefährdungsbeurteilung (§ 6 Absatz 3).'),
   p('Digitale Leistungen sind im Bericht zu dokumentieren (Muster § 6 Absatz 5). In der Regelbetreuung darf die digitale Betreuung also nur den im Muster oder bei Ihrem UVT genannten Anteil ausmachen. Nicht möglich ist sie, wenn Sachgründe eine Betreuung in Präsenz im Betrieb erfordern (Muster § 6 Absatz 1). Die bisherige Fassung der BG BAU von 2011 regelt digitale Betreuung nicht.'),
   p('Quellen: ' + DV2 + '; ' + BGBAU + '.')),

  ('Qualifikation: wer darf bestellt werden?',
   p('<strong>Betriebsärzte</strong> müssen berechtigt sein, den ärztlichen Beruf auszuüben, und die erforderliche arbeitsmedizinische Fachkunde besitzen (' + AS4 + '). Nach der DGUV Vorschrift 2 kann der Unternehmer die Fachkunde als gegeben ansehen bei Ärzten mit der Gebietsbezeichnung „Arbeitsmedizin“ oder der Zusatzbezeichnung „Betriebsmedizin“ (Muster § 3).'),
   p('<strong>Fachkräfte für Arbeitssicherheit</strong> sind Sicherheitsingenieure, -techniker und -meister mit sicherheitstechnischer Fachkunde. „Der Sicherheitsingenieur muß berechtigt sein, die Berufsbezeichnung Ingenieur zu führen“ (' + AS7 + '). Das Muster der DGUV Vorschrift 2 beschreibt Ausbildung, praktische Tätigkeit von mindestens zwei Jahren und einen Qualifizierungslehrgang (§ 4 Absatz 2, 4 und 5). Neu öffnet § 4 Absatz 6 den Weg für Studienabschlüsse unter anderem in Physik, Chemie, Biologie sowie Arbeits- und Organisationspsychologie; an Stelle eines Sicherheitsingenieurs ist das nur mit einer Zulassung im Einzelfall nach § 7 Absatz 2 ASiG möglich.'),
   p('<strong>Noch nicht fachkundig.</strong> Die Behörde kann nach ' + AS18 + ' gestatten, Personen zu bestellen, die die Fachkunde noch nicht haben, wenn der Arbeitgeber sich zur Fortbildung innerhalb einer festzulegenden Frist verpflichtet.'),
   p('<strong>Darf ich mich selbst als Fachkraft bestellen?</strong> Nur wenn Sie selbst die Anforderungen nach § 7 ASiG erfüllen. Davon zu unterscheiden ist die alternative Betreuung (siehe oben): Sie machen Sie nicht zur Fachkraft.'),
   p('Quellen: ' + AS4 + '; ' + AS7 + '; ' + AS18 + '; ' + DV2 + '.')),

  ('Bericht und Nachweise',
   p('„Der Unternehmer muss die gemäß § 2 … bestellten Betriebsärztinnen oder Betriebsärzte sowie Fachkräfte für Arbeitssicherheit verpflichten, über die Erfüllung der übertragenen Aufgaben regelmäßig elektronisch oder schriftlich zu berichten.“ „Zudem müssen die Berichte Nachweise über die von Betriebsärztinnen oder Betriebsärzten sowie Fachkräften für Arbeitssicherheit absolvierten Fortbildungen enthalten, die zur Erfüllung der übertragenen Aufgaben erforderlich sind“ (Muster § 5 Satz 3). Für Verträge, die vor dem Inkrafttreten von § 5 Satz 3 geschlossen wurden und dazu keine oder eine abweichende Regelung enthalten, gilt das nach § 7 Absatz 3 erst ab dem 1. Januar des Jahres, das der UVT einsetzt (drei Jahre nach Inkrafttreten von § 5 Satz 3).'),
   p('Die Beschäftigten sind über die Art der Betreuung und die Betreuenden zu informieren (Muster § 2 Absatz 7). „Der Unternehmer hat auf Verlangen nachzuweisen, wie er die Verpflichtung nach Satz 1 erfüllt hat“ (Muster § 2 Absatz 1 Satz 2). Bei der BG BAU 2011 ist der Nachweis „dem Unfallversicherungsträger auf Verlangen“ zu erbringen.'),
   p('Je nach Betreuungsform verlangt die Aufsicht also: die Bestellung, die Berichte (Muster § 5) und bei alternativer Betreuung den Teilnahmenachweis und die aktuelle Gefährdungsbeurteilung (Anlage 3 Abschnitt IV).'),
   p('Quellen: ' + DV2 + '; ' + BGBAU + '.')),

  ('Arbeitsschutzausschuss und Sicherheitsbeauftragte',
   p('<strong>Arbeitsschutzausschuss (' + AS11 + ').</strong> „Soweit in einer sonstigen Rechtsvorschrift nichts anderes bestimmt ist“, hat der Arbeitgeber „in Betrieben mit mehr als zwanzig Beschäftigten einen Arbeitsschutzausschuß zu bilden“. Teilzeitbeschäftigte zählen mit einer regelmäßigen wöchentlichen Arbeitszeit von nicht mehr als 20 Stunden mit 0,5 und von nicht mehr als 30 Stunden mit 0,75. Mitglieder sind der Arbeitgeber oder ein Beauftragter, zwei Betriebsratsmitglieder, Betriebsärzte, Fachkräfte für Arbeitssicherheit und Sicherheitsbeauftragte nach § 22 SGB VII. „Der Arbeitsschutzausschuß tritt mindestens einmal vierteljährlich zusammen.“ Ein Protokoll schreibt § 11 nicht vor; wir empfehlen, Einladung und Protokoll jeder Sitzung aufzubewahren.'),
   p('<strong>Sicherheitsbeauftragte (' + S22 + ').</strong>'),
   ul(['Regelmäßig 50 oder mehr Beschäftigte: Der Unternehmer hat unter Beteiligung des Betriebsrates oder Personalrates Sicherheitsbeauftragte zu bestellen, „unter Berücksichtigung der im Unternehmen für die Beschäftigten bestehenden Unfall- und Gesundheitsgefahren und der Zahl der Beschäftigten“.',
     'Regelmäßig mehr als 20 und weniger als 50 Beschäftigte: einen Sicherheitsbeauftragten, „wenn unter Zugrundelegung der Beurteilung der Arbeitsbedingungen nach § 5 des Arbeitsschutzgesetzes eine besondere Gefährdung für Leben und Gesundheit besteht“.',
     'Regelmäßig weniger als 250 Beschäftigte und keine besondere Gefährdung: Der Unternehmer erfüllt die Voraussetzungen nach Satz 1, wenn er einen Sicherheitsbeauftragten bestellt. Der UVT kann bei besonderer Gefährdung anordnen (Satz 5).',
     '<strong>Wer zählt:</strong> „Als Beschäftigte gelten auch die nach § 2 Absatz 1 Nummer 2, 8 und 12 Versicherten“ (Absatz 1 Satz 2). Das sind nach ' + S2 + ' Absatz 1 Nummer 2, 8 und 12 unter anderem Lernende in der beruflichen Aus- und Fortbildung, Kinder in Tageseinrichtungen, Schüler und Studierende sowie ehrenamtliche Helfer bei Unglücksfällen oder im Zivilschutz. Für Kitas und Schulen zählen die Kinder und Schüler also mit: Eine Kita mit 15 Beschäftigten und 40 Kindern liegt weit über 50. Wie Teilzeitkräfte zählen, sagt § 22 nicht (nicht bestätigt).',
     'Aufgaben: den Unternehmer unterstützen, „insbesondere sich von dem Vorhandensein und der ordnungsgemäßen Benutzung der vorgeschriebenen Schutzeinrichtungen und persönlichen Schutzausrüstungen zu überzeugen“ und auf Unfall- und Gesundheitsgefahren aufmerksam zu machen (Absatz 2).',
     'Sie „dürfen ab der Bestellung bis zum Widerruf der Bestellung wegen der Erfüllung der ihnen übertragenen Aufgaben nicht benachteiligt werden“ (Absatz 3).',
     'Bußgeld: Ordnungswidrig handelt, wer „entgegen § 22 Absatz 1 Satz 1, 3 oder 4 keinen Sicherheitsbeauftragten bestellt“ (§ 209 Absatz 1 Nummer 3a SGB VII), bis zu 10.000 Euro (§ 209 Absatz 3).']),
   p('Zu PSA und Unterweisung, die die Sicherheitsbeauftragten im Alltag begleiten, siehe ' + GPS + ' und ' + GUW + '.'),
   p('Quellen: ' + AS11 + '; ' + S22 + '; ' + S2 + '; ' + S209 + '.')),

  ('Was in die Akte gehört',
   p('Eine feste Aktenliste steht in keinem der gelesenen Texte. Vorgeschrieben ist, auf Verlangen nachzuweisen, wie Sie die Bestellungspflicht erfüllt haben (Muster § 2 Absatz 1 Satz 2), und bei alternativer Betreuung die Nachweise nach Anlage 3 Abschnitt IV vorzuhalten. Die folgende Liste ist unsere Empfehlung dafür:'),
   ul(['Die schriftliche Bestellung von Betriebsärztin oder Betriebsarzt und Fachkraft mit Datum.',
     'Der Nachweis der Qualifikation: Gebietsbezeichnung „Arbeitsmedizin“ oder Zusatzbezeichnung „Betriebsmedizin“; bei der Fachkraft der Nachweis der Fachkunde nach § 7 ASiG, etwa der Lehrgang.',
     'Bei Zustimmungspflicht: die Zustimmung des Betriebsrats nach § 9 Absatz 3 ASiG.',
     'Der Vertrag mit den Betreuenden oder dem überbetrieblichen Dienst, mit den vereinbarten Aufgaben und Einsatzzeiten (bei Anlage 2 elektronisch oder schriftlich zu vereinbaren).',
     'Die Berichte der Betreuenden, nach dem Muster mit Nachweisen über deren Fortbildungen, und die Dokumentation digitaler Leistungen.',
     'Die Gefährdungsbeurteilung und bei alternativer Betreuung der Teilnahmenachweis.',
     'Die Protokolle des Arbeitsschutzausschusses (vierteljährlich).',
     'Die Bestellung der Sicherheitsbeauftragten.',
     'Der Nachweis, dass die Beschäftigten über die Art der Betreuung und die Betreuenden informiert wurden.',
     'Ihre Ermittlung der betriebsspezifischen Betreuung (Anlage 2 Abschnitt III) und die Antwort Ihres UVT zur geltenden Fassung.'])),

  ('Beispiel, von uns erstellt, kein amtliches Muster',
   p('Der Betrieb ist erfunden: „Elektro Muster“ mit 31 Beschäftigten nach Köpfen. Alle Zahlen sind angenommen und mit einem Skript nachgerechnet. Angenommen ist, dass der UVT des Betriebs eine Fassung nach dem Muster 2024 in Kraft gesetzt hat. Betreuungsgruppe II: In der WZ-Liste der DGUV und im Auszug des Musters steht 43.21 Elektroinstallation in Gruppe II; maßgeblich bleibt der Auszug Ihres UVT.'),
   p('<strong>Zahl der Beschäftigten (nach ' + AS11 + ' und Muster § 2 Absatz 5).</strong> 20 Vollzeitkräfte (mehr als 30 Stunden, Faktor 1,0), 6 Beschäftigte mit 25 Wochenstunden (0,75) und 5 mit 15 Wochenstunden (0,5): 20 + 4,5 + 2,5 = <strong>27,0 Beschäftigte</strong>. Angenommen ist die Zahl über das ganze Jahr gleich; das Muster legt „jährliche Durchschnittszahlen“ zugrunde. Das ist mehr als 20, also Anlage 2 (Muster) und ein Arbeitsschutzausschuss. (Dass Vollzeitkräfte mit Faktor 1 zählen, folgt aus dem Text von § 11 nur mittelbar: § 11 nennt Abschläge nur für Teilzeit; das Muster nennt 1,0 für mehr als 30 Stunden.)'),
   p('<strong>Grundbetreuung (Muster 2024, Gruppe II).</strong> 27,0 × 1,5 = <strong>40,5 Stunden pro Jahr</strong>. Davon mindestens 20 Prozent je Leistungserbringer: 8,1 Stunden für den Betriebsarzt und 8,1 Stunden für die Fachkraft; die übrigen 24,3 Stunden teilen die Vertragspartner nach Bedarf auf. Hinzu kommt die betriebsspezifische Betreuung, deren Umfang der Unternehmer ermittelt (Muster Anlage 2 Abschnitt III), und die arbeitsmedizinische Vorsorge, die nicht in die 40,5 Stunden eingerechnet wird.'),
   p('<strong>Sicherheitsbeauftragte.</strong> 31 Beschäftigte nach Köpfen (§ 22 SGB VII sagt nicht, wie Teilzeit zählt; gewichtet wären es 27,0, das Ergebnis bleibt gleich), also „mehr als 20 und weniger als 50“: Ein Sicherheitsbeauftragter ist nur bei besonderer Gefährdung für Leben und Gesundheit nach der Gefährdungsbeurteilung nötig. Der Betrieb stuft die Montage auf Baustellen als besondere Gefährdung ein (Annahme) und bestellt einen Sicherheitsbeauftragten unter Beteiligung des Betriebsrats (angenommen: vorhanden).'),
   p('<strong>Akte.</strong> Bestellung (schriftlich) von Betriebsärztin und Fachkraft mit Datum, Qualifikationsnachweis (Gebietsbezeichnung „Arbeitsmedizin“ oder Zusatzbezeichnung „Betriebsmedizin“; Fachkraft-Lehrgang), Vertrag mit vereinbarten Einsatzzeiten, Berichte, Protokolle des Arbeitsschutzausschusses (vierteljährlich), Bestellung des Sicherheitsbeauftragten, Information der Beschäftigten über die Betreuung.'),
   p('Hinweis: Alle Namen und Zahlen sind erfunden. Bei einem anderen UVT oder einer älteren Fassung kann die Rechnung anders ausfallen, etwa mit der Grenze 10 statt 20 und, nach der Fassung der BG BAU von 2011, mit dem zusätzlichen Mindestwert von 0,2 Stunden je Beschäftigtem und Jahr. Dieser Mindestwert läge hier bei 27,0 × 0,2 = 5,4 Stunden und hätte keine Wirkung, weil der Mindestanteil von 8,1 Stunden höher liegt.')),

  ('Bußgelder und Strafen',
   p('Nur wie die Texte sie nennen. Keine Höchstgrenze unten unterscheidet zwischen Vorsatz und Fahrlässigkeit. Dann gilt ' + O17 + ' Absatz 2: Fahrlässiges Handeln kann „im Höchstmaß nur mit der Hälfte des angedrohten Höchstbetrages der Geldbuße geahndet werden“. Jede Zeile nennt deshalb den Höchstbetrag und die Hälfte bei Fahrlässigkeit.'),
   ul(['Vollziehbare Anordnung der Behörde nach § 12 Absatz 1 ASiG nicht befolgt, zum Beispiel zur Bestellung (' + AS20 + ' Absatz 1 Nummer 1): bis zu 25.000 Euro (§ 20 Absatz 2), bei Fahrlässigkeit höchstens 12.500 Euro.',
     'Auskunft nach § 13 Absatz 1 Satz 1 ASiG nicht, nicht richtig oder nicht vollständig erteilt (§ 20 Absatz 1 Nummer 2): bis zu 500 Euro, bei Fahrlässigkeit höchstens 250 Euro.',
     'Besichtigung nach § 13 Absatz 2 Satz 1 ASiG nicht geduldet (§ 20 Absatz 1 Nummer 3): bis zu 500 Euro, bei Fahrlässigkeit höchstens 250 Euro.',
     'Vollziehbare Anordnung einer Aufsichtsperson des UVT nach § 19 Absatz 1 SGB VII nicht befolgt, zum Beispiel zur Erfüllung der DGUV Vorschrift 2 (' + S209 + ' Absatz 1 Nummer 2): bis zu 10.000 Euro (§ 209 Absatz 3), bei Fahrlässigkeit höchstens 5.000 Euro.',
     'Entgegen § 22 Absatz 1 Satz 1, 3 oder 4 SGB VII keinen Sicherheitsbeauftragten bestellt (§ 209 Absatz 1 Nummer 3a): bis zu 10.000 Euro (§ 209 Absatz 3), bei Fahrlässigkeit höchstens 5.000 Euro.']),
   p('Der Wortlaut zum Rahmen in § 209 lautet: „in den Fällen des Absatzes 1 Nummer 1 bis 3a mit einer Geldbuße bis zu zehntausend Euro“. Der Wortlaut in § 20 ASiG: „mit einer Geldbuße bis zu fünfundzwanzigtausend Euro, eine Ordnungswidrigkeit nach Absatz 1 Nr. 2 und 3 mit einer Geldbuße bis zu fünfhundert Euro geahndet werden“.'),
   p('<strong>Die Nichtbestellung selbst.</strong> Das ASiG bewehrt die Nichtbestellung von Betriebsarzt und Fachkraft nicht unmittelbar, sondern erst die Nichtbefolgung einer behördlichen Anordnung. Nach ' + AS12 + ' kann die Behörde „insbesondere hinsichtlich der Bestellung von Betriebsärzten und Fachkräften für Arbeitssicherheit“ anordnen, welche Maßnahmen der Arbeitgeber zu treffen hat. Vorher hört sie den Arbeitgeber und den Betriebsrat und gibt dem UVT Gelegenheit zur Stellungnahme; es gilt eine Frist nach § 12 Absatz 3. Ebenso kann die Aufsichtsperson des UVT im Einzelfall anordnen, welche Maßnahmen „zur Erfüllung ihrer Pflichten aufgrund der Unfallverhütungsvorschriften nach § 15“ zu treffen sind (' + S19 + ' Absatz 1 Nummer 1). Die DGUV Vorschrift 2 ist eine solche Vorschrift (' + S15 + ' Absatz 1 Satz 1 Nummer 6, die „Maßnahmen, die der Unternehmer zur Erfüllung der sich aus dem Gesetz über Betriebsärzte, Sicherheitsingenieure und andere Fachkräfte für Arbeitssicherheit ergebenden Pflichten zu treffen hat“).'),
   p('Weder das Muster der DGUV Vorschrift 2 (Inhaltsverzeichnis §§ 1 bis 8) noch die Fassung der BG BAU von 2011 enthält eine eigene Bußgeldvorschrift nach § 209 Absatz 1 Nummer 1 SGB VII. In der BG-BAU-Fassung nennt nur der im Anhang 5 abgedruckte Text des ASiG Geldbußen (§ 20 ASiG). Andere UVT-Fassungen wurden nicht geprüft. Tatsächlich verhängte Bußgelder haben wir nicht untersucht; eine übliche Höhe nennt kein Text.'),
   p('Die Fußnote zu § 17 Absatz 2 OWiG verweist auf § 332 Absatz 9 Satz 1 des Versicherungsaufsichtsgesetzes und betrifft den Arbeitsschutz nicht.'),
   p('Quellen: ' + AS12 + '; ' + AS13 + '; ' + AS20 + '; ' + S15 + '; ' + S19 + '; ' + S209 + '; ' + O17 + '.')),

  ('Häufige Fehler', ol([
    'Sich für zu klein halten. Das ASiG nennt keine Mindestgröße. Kleinstbetriebe nutzen Anlage 1 oder die alternative Betreuung des UVT.',
    'Die Bestellung nur mündlich vornehmen. § 2 Absatz 1 und § 5 Absatz 1 ASiG verlangen Schriftform.',
    'Den Betriebsrat nicht beteiligen, obwohl einer besteht (§ 9 Absatz 3 ASiG).',
    'Die Fassung der DGUV Vorschrift 2 nicht prüfen: Die Schwelle liegt je nach UVT bei 10 oder 20 Beschäftigten.',
    'Die arbeitsmedizinische Vorsorge in die Grundbetreuung einrechnen. Nach dem Muster ist sie getrennt und gehört zur betriebsspezifischen Betreuung (Anlage 2 Abschnitt I).',
    'Keine Berichte der Betreuenden anfordern (Muster § 5).',
    'Den Arbeitsschutzausschuss vergessen: Er ist ab mehr als 20 Beschäftigten zu bilden und tagt mindestens vierteljährlich (§ 11 ASiG).',
    'Die Sicherheitsbeauftragten falsch zählen: In Kitas und Schulen zählen Kinder und Schüler als Beschäftigte (§ 22 Absatz 1 Satz 2 SGB VII).'])),

  ('Was Sie noch prüfen sollten', ol([
    'Welche Fassung der DGUV Vorschrift 2 Ihr UVT in Kraft gesetzt hat (Webseite des UVT): Schwelle, Alternativmodell und dessen Obergrenze, Wiederholungsfrist, digitale Anteile. Legen Sie die Antwort ab.',
    'Ihre Betreuungsgruppe im WZ-Auszug Ihres UVT. Die vollständige Liste führt die DGUV (Webcode p022860).',
    'Die DGUV Regel 100-002 (Empfehlungen zur DGUV Vorschrift 2, keine Vorschrift): Wir haben sie nicht gelesen.',
    'Ob Ihre Betreuung ein überbetrieblicher Dienst ist (§ 19 ASiG) und ob der Vertrag Einsatzzeiten enthält.',
    'Ob ein Betriebsrat besteht (Zustimmung nach § 9 Absatz 3 ASiG).',
    'Ob eine besondere Gefährdung für Sicherheitsbeauftragte (§ 22 SGB VII) vorliegt, nach Ihrer Gefährdungsbeurteilung.'])),

  ('Wie Sie das im Alltag dokumentieren',
   p('Eine einfache Ordnung genügt: eine Akte je Betrieb mit den Abschnitten Bestellung, Qualifikation, Vertrag, Berichte, Arbeitsschutzausschuss, Sicherheitsbeauftragte, Information der Beschäftigten und Schriftwechsel mit dem UVT. Tragen Sie die Termine in Ihren Kalender ein: die vierteljährlichen Sitzungen des Arbeitsschutzausschusses, die Berichte der Betreuenden, die Wiederholung der Unterstützung bei der Gefährdungsbeurteilung (nach der Frist Ihres UVT, bei der BG BAU 2011 spätestens nach 2 Jahren), die Fortbildungsfristen bei alternativer Betreuung und die gemeinsame Betriebsbegehung von Betriebsarzt und Fachkraft.'),
   p('Halten Sie bei jeder Begehung, jedem Anlass nach Anlage 1 und jeder digitalen Leistung fest: Datum, Anlass, Name der betreuenden Person, Ergebnis, nächste Schritte. So können Sie auf Verlangen nachweisen, wie Sie die Pflicht erfüllt haben (Muster § 2 Absatz 1 Satz 2). Für die Schulungsseite siehe ' + GUW + ', für die Ersthelfer ' + GEH + '.')),

  ('Was wir nicht bestätigen konnten', ol([
    'Die trägerspezifischen WZ-Auszüge der einzelnen UVT. Gelesen wurden der Muster-Auszug, die vollständige DGUV-Liste und der BG-BAU-Auszug 2011. Die Gruppenspalte wurde per Skript aus der Position des Kreuzes im PDF bestimmt; nur die oben genannten Zeilen werden zitiert.',
    'Die Fassungen der UVT außer den zwei gelesenen (Muster 2024, BG BAU 2011), also auch deren Obergrenzen, Wiederholungsfristen, Lehreinheiten und digitale Anteile. Ob die BG BAU inzwischen eine neue Fassung hat: Auf der DGUV-Seite stand am 5. Dezember 2026 keine; die Seite der BG BAU wurde nicht gelesen.',
    'Die DGUV Regel 100-002 (Empfehlungen, nicht gelesen).',
    'Was die Übergangsbestimmungen einzelner UVT zu bisherigen Unternehmermodellen sagen. Die Übergangsbestimmung des Musters (§ 7 Absatz 2) erwähnt bisherige Unternehmermodelle (dort in Anführungszeichen), ohne sie zu definieren; die Regelung ergänzt der UVT.',
    'Bußgeldvorschriften in anderen UVT-Fassungen (Muster und BG BAU 2011 haben keine).',
    'Tatsächlich verhängte Bußgelder.',
    'Wie Vollzeitkräfte nach § 11 ASiG zählen: Der Text nennt nur die Abschläge für Teilzeit.',
    'Wie Teilzeitkräfte bei Fassungen zählen, die wie die der BG BAU von 2011 auf „§ 6 Abs. 1 Satz 4 des Arbeitsschutzgesetzes“ verweisen: Diesen Satz enthält der heutige § 6 ArbSchG nicht mehr.',
    'Wie Teilzeitkräfte bei § 22 SGB VII zählen: Der Text sagt es nicht.',
    'Gerichtsentscheidungen zum Thema: nicht gesucht.'])),

  ('Verwandte Seiten', ul([GGB, GVS, GUW, GEH, GMU, GPS, GAM, GBR])),
 ],
 faq=[
  ('Muss auch ein Betrieb mit drei Mitarbeitern einen Betriebsarzt bestellen?', 'Das ASiG verlangt die Bestellung „soweit dies erforderlich ist“ nach Betriebsart, Zahl der Beschäftigten und Betriebsorganisation (§ 2 Absatz 1, § 5 Absatz 1). Eine Mindestgröße nennt das Gesetz nicht. Wie die Betreuung für Kleinstbetriebe erfüllt wird, regelt die DGUV Vorschrift 2 Ihres UVT (Anlage 1 oder alternative Betreuung).'),
  ('Muss die Bestellung schriftlich sein?', 'Ja, „schriftlich“ (§ 2 Absatz 1, § 5 Absatz 1 ASiG; DGUV Vorschrift 2 § 2 Absatz 1).'),
  ('Darf ich mich selbst als Fachkraft bestellen?', 'Nur wenn Sie selbst die Anforderungen nach § 7 ASiG erfüllen (Sicherheitsingenieur, -techniker oder -meister mit sicherheitstechnischer Fachkunde). Davon zu unterscheiden ist die alternative Betreuung (Anlage 3 und 4): Dort werden Sie als Unternehmer geschult und legen den Betreuungsbedarf selbst fest, holen aber bei besonderen Anlässen Betriebsarzt, Fachkraft oder Kompetenzzentrum hinzu; Fachkraft werden Sie dadurch nicht. Die Übergangsbestimmung des Musters (§ 7 Absatz 2) erwähnt bisherige Unternehmermodelle, ohne sie zu definieren; die Regelung ergänzt der UVT. Ob und bis zu welcher Größe Ihr UVT die alternative Betreuung anbietet, steht in seiner Fassung.'),
  ('Welche Qualifikation hat ein Betriebsarzt?', 'Gebietsbezeichnung „Arbeitsmedizin“ oder Zusatzbezeichnung „Betriebsmedizin“ (DGUV Vorschrift 2 § 3).'),
  ('Wie viele Stunden muss die Betreuung umfassen?', 'Bis 20 Beschäftigte (Muster) keine festen Stunden, sondern Unterstützung bei der Gefährdungsbeurteilung und anlassbezogene Betreuung; darüber Grundbetreuung mit 2,5, 1,5 oder 0,5 Stunden je Beschäftigtem und Jahr je nach Gruppe plus betriebsspezifischer Teil ohne feste Stunden. Im bisherigen Mustertext lag die Grenze bei 10 Beschäftigten (so auch BG BAU 2011); gilt bei Ihrem UVT noch die bisherige Fassung, prüfen Sie dort. Ihr UVT kann im Einzelfall Abweichungen zulassen (Muster § 2 Absatz 6).'),
  ('Wie zähle ich Teilzeitkräfte?', 'Nach Muster § 2 Absatz 5: bis 20 Stunden 0,5, mehr als 20 bis 30 Stunden 0,75, mehr als 30 Stunden 1,0. § 11 ASiG nennt 0,5 und 0,75. Für § 22 SGB VII sagt der Text nichts zur Zählung von Teilzeit (nicht bestätigt).'),
  ('Wer gehört in den Arbeitsschutzausschuss?', 'Arbeitgeber oder Beauftragter, zwei Betriebsratsmitglieder, Betriebsärzte, Fachkräfte für Arbeitssicherheit und Sicherheitsbeauftragte (§ 11 ASiG).'),
  ('Wie oft tagt er?', 'Mindestens einmal vierteljährlich (§ 11 ASiG).'),
  ('Wann brauche ich Sicherheitsbeauftragte?', 'Ab regelmäßig 50 Beschäftigten; bei mehr als 20 und weniger als 50 nur bei besonderer Gefährdung (§ 22 SGB VII). Lernende, Kinder in Tageseinrichtungen, Schüler und Studierende zählen mit. Fehlt ein vorgeschriebener Sicherheitsbeauftragter, droht ein Bußgeld bis zu 10.000 Euro (§ 209 Absatz 1 Nummer 3a, Absatz 3 SGB VII), bei Fahrlässigkeit höchstens 5.000 Euro.'),
  ('Wer bezahlt die Fortbildung der Betreuenden?', 'Der Arbeitgeber trägt die Kosten (§ 2 Absatz 3, § 5 Absatz 3 ASiG).'),
  ('Darf ich dem Betriebsarzt Weisungen geben?', 'Bei Anwendung der Fachkunde sind Betriebsärzte und Fachkräfte „weisungsfrei“ (§ 8 Absatz 1 ASiG).'),
  ('Brauche ich die Zustimmung des Betriebsrats?', 'Ja, wenn ein Betriebsrat besteht: Bestellung und Abberufung nur mit Zustimmung, ebenso wenn die Aufgaben erweitert oder eingeschränkt werden; vor der Verpflichtung eines freiberuflichen Arztes, einer freiberuflichen Fachkraft oder eines überbetrieblichen Dienstes ist er zu hören (§ 9 Absatz 3 ASiG).'),
  ('Kann ein überbetrieblicher Dienst alles übernehmen?', 'Ja, die Pflicht kann dadurch erfüllt werden (§ 19 ASiG).'),
  ('Was heißt „anlassbezogene Betreuung“?', 'Betreuung bei besonderen Anlässen wie neuen Arbeitsmitteln, neuen Arbeitsstoffen, Unfällen, Schwangeren oder Jugendlichen im Betrieb (Muster Anlage 1). Der Unternehmer hat bei diesen Anlässen zu prüfen, ob eine Betreuung durch Betriebsarzt, Fachkraft oder beide erforderlich ist.'),
  ('Darf die Betreuung per Videokonferenz erfolgen?', 'Nach dem Muster 2024: grundsätzlich in Präsenz; in der Regelbetreuung (Anlage 1 und 2) bis zu einem Drittel der Leistungen digital, wenn der Betrieb durch eine Erstbegehung bekannt ist (§ 6 Absatz 1 und 2). Ihr UVT kann einen höheren Anteil vorsehen, höchstens 50 Prozent der Gesamtleistungen (Muster § 6 Absatz 2). In der alternativen Betreuung entscheiden Sie anhand der Gefährdungsbeurteilung (§ 6 Absatz 3). Die bisherige Fassung (BG BAU 2011) regelt digitale Betreuung nicht.'),
  ('Welche Nachweise verlangt die Aufsicht?', 'Je nach Betreuungsform: Bestellung, Berichte (Muster § 5), bei alternativer Betreuung der Teilnahmenachweis und die aktuelle Gefährdungsbeurteilung (Anlage 3 Abschnitt IV).'),
  ('Was passiert, wenn ich keine Betreuung habe?', 'Die Behörde kann anordnen (§ 12 ASiG); wer einer vollziehbaren Anordnung zuwiderhandelt, begeht eine Ordnungswidrigkeit bis zu 25.000 Euro (§ 20 ASiG). Auch die Aufsichtsperson des UVT kann anordnen (§ 19 Absatz 1 SGB VII); der Verstoß gegen eine vollziehbare Anordnung kostet bis zu 10.000 Euro (§ 209 Absatz 1 Nummer 2, Absatz 3 SGB VII). Bei Fahrlässigkeit gilt höchstens die Hälfte (§ 17 Absatz 2 OWiG): 12.500 Euro beziehungsweise 5.000 Euro.'),
  ('Gilt das für Haushaltskräfte?', 'Nicht, „soweit Arbeitnehmer im Haushalt beschäftigt werden“ (§ 17 Absatz 1 ASiG).'),
  ('Wer kontrolliert, ob ich die Betreuung habe?', 'Die zuständige Arbeitsschutzbehörde (§§ 12, 13 ASiG) und der Unfallversicherungsträger, der die Durchführung der Maßnahmen zur Verhütung von Arbeitsunfällen überwacht (§ 17 Absatz 1 SGB VII) und dessen Aufsichtspersonen Auskünfte verlangen und Unterlagen einsehen dürfen (§ 19 Absatz 2 SGB VII). Nach der DGUV Vorschrift 2 müssen Sie auf Verlangen nachweisen, wie Sie die Bestellungspflicht erfüllt haben (Muster § 2 Absatz 1 Satz 2).'),
  ('Was gilt, wenn mein UVT noch die alte Fassung hat?', 'Dann gilt dessen Text. Beispiel BG BAU 2011: Regelbetreuung ohne feste Einsatzzeiten bis 10 Beschäftigte, die Grundbetreuung in Anlage 1 spätestens nach 2 Jahren wiederholen, keine digitale Betreuung geregelt. Fragen Sie Ihren UVT, welche Fassung für Sie gilt.'),
  ('Was kostet Quickler?', PRICE),
 ])

# Das Problem / So löst Quickler das (17 Dec 2026)
solve(GUIDE,
 ptitle='Bestellung, Einsatzzeiten und Berichte an drei Orten',
 ptext='Der Arbeitgeber muss Betriebsärzte und Fachkräfte für Arbeitssicherheit „schriftlich“ bestellen, „soweit dies erforderlich ist“ (ASiG § 2 Absatz 1, § 5 Absatz 1). Wie viel Betreuung das ist, regelt die DGUV Vorschrift 2 Ihres Unfallversicherungsträgers, mit einer Schwelle bei 20 oder bei 10 Beschäftigten je nach Fassung. Bestellung, vereinbarte Einsatzzeiten und Berichte der Betreuenden liegen schnell an verschiedenen Orten, und die Aufsicht kann die Unterlagen verlangen.',
 stitle='Bestellung, Einsatzzeiten und Berichte der Betreuenden an einer Stelle',
 s1='Bauen Sie den Check aus Ihrer Akte zur Betreuung. Die Fragen: schriftliche Bestellung von Betriebsarzt und Fachkraft liegt vor (Ja oder Nein), Datum der Bestellung, welche Fassung der DGUV Vorschrift 2 Ihr Unfallversicherungsträger nennt, Zahl der Beschäftigten, vereinbarte Einsatzzeiten, Datum des letzten Berichts, letzte Sitzung des Arbeitsschutzausschusses.',
 s2='Senden Sie den Check an die Person, die die Akte führt, und lassen Sie ihn sich an den Tagen wiederholen, die Sie wählen, zum Beispiel alle drei Monate.',
 s3='Die Person schickt ein Foto oder Dokument der Bestellung und des letzten Berichts und sagt per Sprachnachricht, was sich geändert hat.',
 s4='Jede Antwort steht mit ihrem Foto oder Dokument da, dazu wer sie wann geschickt hat. Ein Nein bei „Bestellung liegt vor“ kann nach Ihrer Regel als Mangel auf die Liste zu erledigen kommen.',
 s5='Teilen Sie den Link, den jeder ohne Login öffnen kann, oder laden Sie das Protokoll als PDF oder Word herunter, wenn die Aufsicht die Unterlagen verlangt.',
 closing='Es bestellt niemanden, sagt nicht, welche Fassung der DGUV Vorschrift 2 für Sie gilt, und spricht nicht für Ihren Unfallversicherungsträger.',
)
