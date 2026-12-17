# German law guide: HACCP und Temperaturkontrolle in der Lebensmittelhygiene (5 Dec 2026). Reviewed notes:
# areas/website/country-notes/de-haccp-temperaturkontrolle.md, change log de-l3-review-haccp.md.
# Sources: VO (EG) Nr. 852/2004 (EUR-Lex, consolidated 24.03.2021, the newest listed), VO (EG) Nr. 178/2002 Art. 3 and 14,
# LMHV, Tier-LMHV, LMRStV, LFGB §§ 58 to 60, OWiG § 17, IfSG § 43, TrinkwV as on gesetze-im-internet.de on 5 Dec 2026.
# No temperature number is stated as law except the Tier-LMHV numbers, always with their scope.
from country_guides_de_common import base, PRICE, gl, gii, ol, ul, p, a, solve, solve

EU852 = a('https://eur-lex.europa.eu/legal-content/DE/TXT/HTML/?uri=CELEX:02004R0852-20210324', 'VO (EG) Nr. 852/2004')
EU178 = a('https://eur-lex.europa.eu/legal-content/DE/TXT/HTML/?uri=CELEX:32002R0178', 'VO (EG) Nr. 178/2002')
L2 = gii('lmhv_2007/__2.html', 'LMHV § 2')
L3 = gii('lmhv_2007/__3.html', 'LMHV § 3')
L3A = gii('lmhv_2007/__3a.html', 'LMHV § 3a')
L4 = gii('lmhv_2007/__4.html', 'LMHV § 4')
L10 = gii('lmhv_2007/__10.html', 'LMHV § 10')
LA1 = gii('lmhv_2007/anlage_1.html', 'Anlage 1 LMHV')
T7 = gii('tier-lmhv/__7.html', 'Tier-LMHV § 7')
T16A = gii('tier-lmhv/__16a.html', 'Tier-LMHV § 16a')
T20A = gii('tier-lmhv/__20a.html', 'Tier-LMHV § 20a')
T23 = gii('tier-lmhv/__23.html', 'Tier-LMHV § 23')
T24 = gii('tier-lmhv/__24.html', 'Tier-LMHV § 24')
TA5 = gii('tier-lmhv/anlage_5.html', 'Anlage 5 Tier-LMHV')
R2 = gii('lmrstv_2006/__2.html', 'LMRStV § 2')
F58 = gii('lfgb/__58.html', 'LFGB § 58')
F59 = gii('lfgb/__59.html', 'LFGB § 59')
F60 = gii('lfgb/__60.html', 'LFGB § 60')
O17 = gii('owig_1968/__17.html', 'OWiG § 17')
I43 = gii('ifsg/__43.html', 'IfSG § 43')
TW2 = gii('trinkwv_2023/__2.html', 'TrinkwV § 2')
GIF = gl('belehrung-infektionsschutzgesetz-43', 'unserem Leitfaden zur Belehrung nach § 43 Infektionsschutzgesetz')
GLG = gl('legionellenpruefung-trinkwasserverordnung', 'unserem Leitfaden zur Legionellenprüfung nach Trinkwasserverordnung')
GGB = gl('gefaehrdungsbeurteilung', 'unserem Leitfaden zur Gefährdungsbeurteilung')
GGS = gl('gefaehrdungsbeurteilung-gefahrstoffe-sicherheitsdatenblatt', 'unserem Leitfaden zu Gefahrstoffen und Sicherheitsdatenblatt')
GPA = gl('pruefung-von-arbeitsmitteln-betrsichv', 'unserem Leitfaden zur Prüfung von Arbeitsmitteln')
GV3 = gl('dguv-v3-pruefung-elektrische-anlagen', 'unserem Leitfaden zur DGUV Vorschrift 3')
GUW = gl('unterweisung-arbeitsschutz', 'unserem Leitfaden zur Unterweisung im Arbeitsschutz')

GUIDE = base('haccp-temperaturkontrolle-lebensmittelhygiene',
 eyebrow='Leitfaden · Lebensmittelhygiene',
 title='HACCP und Temperaturkontrolle: Pflichten, Temperaturprotokoll, Schulung | Quickler',
 desc='Was Art. 5 der Verordnung (EG) Nr. 852/2004 und die Lebensmittelhygiene-Verordnung von kleinen Lebensmittelbetrieben verlangen: HACCP-Verfahren, Temperaturprotokoll, Schulung, Aufbewahrung, Bußgelder. Mit den festen Temperaturen der Tier-LMHV für Hackfleisch und rohe Eier.',
 h1='HACCP und Temperaturkontrolle: was das Gesetz verlangt, welche Temperaturen wirklich vorgeschrieben sind und was ins Protokoll gehört.',
 lede='Jeder Betrieb, der Lebensmittel herstellt, behandelt oder abgibt, braucht ein Verfahren nach den HACCP-Grundsätzen, vom Café über die Metzgerei bis zur Küche im Pflegeheim oder in der Kita. Viele glauben, das Gesetz schreibe für den Kühlschrank eine feste Gradzahl vor. Das stimmt nicht: Die Verordnung (EG) Nr. 852/2004 und die Lebensmittelhygiene-Verordnung nennen keine Zahl, die Grenzwerte legen Sie selbst fest und belegen sie. Feste Zahlen gibt es nur für bestimmte Fälle, etwa Hackfleisch im Einzelhandel und Speisen mit rohen Eiern in der Gemeinschaftsverpflegung. Hier lesen Sie, was die sieben HACCP-Grundsätze verlangen, wie ein Temperaturprotokoll aussieht, wer geschult sein muss, wie lange Sie Aufzeichnungen aufbewahren und welche Bußgelder und Strafen die Texte nennen. Mit durchgerechnetem Beispiel und Checkliste für den Rundgang. Dies ist ein praktischer Leitfaden, keine Rechtsberatung.',
 take=['Schreiben Sie eine kurze Verfahrensbeschreibung: Speisen, Arbeitsschritte, Gefahren, kritische Kontrollpunkte, Grenzwert mit Quelle, wer misst, was bei Abweichung passiert.',
  'Legen Sie für jedes Kühlgerät und jeden anderen kritischen Punkt einen Grenzwert fest. Stellen Sie Hackfleisch oder Fleischzubereitungen im Einzelhandel her, gelten die Werte der Anlage 5 Tier-LMHV.',
  'Führen Sie ein Temperaturprotokoll mit Messwert, Grenzwert, Korrekturmaßnahme, Name und Gegenzeichnung der Leitung.',
  'Schulen Sie jede Person, die leicht verderbliche Lebensmittel herstellt, behandelt oder verkauft, auch sich selbst, und halten Sie Datum, Inhalt und Teilnehmende fest.',
  'Melden Sie den Betrieb bei der zuständigen Behörde zur Registrierung an und melden Sie wichtige Änderungen.',
  'Überprüfen Sie das Verfahren bei jeder Änderung an Speisen, Abläufen oder Geräten. Den Rundgang können Sie mit Quickler per WhatsApp oder Telegram machen.'],
 panels=[
  ('Was das Gesetz verlangt', p(
    'Die Grundpflicht steht in Artikel 5 der ' + EU852 + ': „Die Lebensmittelunternehmer haben ein oder mehrere ständige Verfahren, die auf den HACCP-Grundsätzen beruhen, einzurichten, durchzuführen und aufrechtzuerhalten.“ Die Verordnung gilt unmittelbar in Deutschland. Ergänzt wird sie durch die Lebensmittelhygiene-Verordnung (LMHV) und, für bestimmte Lebensmittel tierischen Ursprungs, durch die Tierische Lebensmittel-Hygieneverordnung (Tier-LMHV).',
    'Die sieben HACCP-Grundsätze (Artikel 5 Absatz 2):'),
    ol(['Gefahren ermitteln, die vermieden, ausgeschaltet oder auf ein akzeptables Maß reduziert werden müssen,',
      'die kritischen Kontrollpunkte auf den Prozessstufen bestimmen, auf denen eine Kontrolle notwendig ist,',
      'für diese Punkte Grenzwerte festlegen, anhand deren zwischen akzeptablen und nicht akzeptablen Werten unterschieden wird,',
      'effektive Verfahren zur Überwachung der kritischen Kontrollpunkte festlegen und durchführen,',
      'Korrekturmaßnahmen für den Fall festlegen, dass die Überwachung zeigt, dass ein kritischer Kontrollpunkt nicht unter Kontrolle ist,',
      'regelmäßige Verifizierungsverfahren festlegen, um festzustellen, ob die Punkte 1 bis 5 eingehalten werden,',
      'Dokumente und Aufzeichnungen erstellen, „die der Art und Größe des Lebensmittelunternehmens angemessen sind, um nachweisen zu können“, dass die Punkte 1 bis 6 eingehalten werden.']),
    p('„Wenn Veränderungen am Erzeugnis, am Herstellungsprozess oder in den Produktionsstufen vorgenommen werden, so überprüft der Lebensmittelunternehmer das Verfahren und passt es in der erforderlichen Weise an.“ Die Dokumente zum Verfahren müssen „jederzeit auf dem neuesten Stand“ sein (Artikel 5 Absatz 4 Buchstabe b).',
      '<strong>Daneben gute Hygienepraxis.</strong> Nach Artikel 4 Absatz 2 gelten für alle Betriebe nach der Primärproduktion die allgemeinen Hygienevorschriften des Anhangs II: persönliche Hygiene, Vorschriften für Lebensmittel, Umhüllen und Verpacken, Schulung und weitere Kapitel.',
      '<strong>Lebensmittelsicherheitskultur.</strong> Anhang II Kapitel XIa, eingefügt durch die Verordnung (EU) 2021/382, verlangt, dass Sie „eine angemessene Lebensmittelsicherheitskultur einführen, aufrechterhalten und nachweisen“: Verpflichtung der Leitung und aller Beschäftigten, offene Kommunikation auch über Abweichungen, ausreichende Ressourcen, klare Zuständigkeiten, geschultes und beaufsichtigtes Personal. „Bei der Umsetzung der Lebensmittelsicherheitskultur sind Art und Größe des Lebensmittelunternehmens zu berücksichtigen.“ Eine Formvorgabe nennt der Text nicht.',
      '<strong>Allgemeine Hygieneanforderung.</strong> „Lebensmittel dürfen nur so hergestellt, behandelt oder in den Verkehr gebracht werden, dass sie bei Beachtung der im Verkehr erforderlichen Sorgfalt der Gefahr einer nachteiligen Beeinflussung nicht ausgesetzt sind“ (' + L3 + '). Zur nachteiligen Beeinflussung zählt ' + L2 + ' Absatz 1 Nummer 1 ausdrücklich auch „Temperaturen“.',
      'Quellen: ' + EU852 + ' (Artikel 4, 5, Anhang II Kapitel XIa); ' + L2 + '; ' + L3 + '.')),
  ('Wer muss das?', p(
    '<strong>Jeder Lebensmittelunternehmer nach der Primärproduktion</strong> (Artikel 5 Absatz 3). Die Verordnung gilt „für alle Produktions-, Verarbeitungs- und Vertriebsstufen von Lebensmitteln“. Eine Mindestgröße gibt es nicht: Auch wer allein Sandwiches verkauft, ist dabei. „Die Hauptverantwortung für die Sicherheit eines Lebensmittels liegt beim Lebensmittelunternehmer“ (Artikel 1 Absatz 1 Buchstabe a).',
    '<strong>Auch ohne Gewinnabsicht.</strong> Für die Begriffe verweist die Verordnung auf die ' + EU178 + '. Danach ist ein Lebensmittelunternehmen jedes Unternehmen, „gleichgültig, ob sie auf Gewinnerzielung ausgerichtet sind oder nicht und ob sie öffentlich oder privat sind“, das eine mit Produktion, Verarbeitung und Vertrieb von Lebensmitteln zusammenhängende Tätigkeit ausführt (Artikel 3 Nummer 2). Eine Kita, ein Pflegeheim oder eine Schule mit eigener Küche ist also nicht schon deshalb ausgenommen, weil sie keinen Gewinn macht.',
    '<strong>Ausgenommen</strong> sind die Primärproduktion und die Verarbeitung, Handhabung oder Lagerung für den privaten häuslichen Gebrauch sowie die direkte Abgabe kleiner Mengen von Primärerzeugnissen durch den Erzeuger an Endverbraucher oder lokale Einzelhandelsgeschäfte (Artikel 1 Absatz 2).',
    '<strong>Schulung:</strong> jede Person, die leicht verderbliche Lebensmittel herstellt, behandelt oder in den Verkehr bringt (' + L4 + ' Absatz 1), also auch die Inhaberin oder der Inhaber. Leicht verderblich ist nach ' + L2 + ' Absatz 1 Nummer 2 „ein Lebensmittel, das in mikrobiologischer Hinsicht in kurzer Zeit leicht verderblich ist und dessen Verkehrsfähigkeit nur bei Einhaltung bestimmter Temperaturen oder sonstiger Bedingungen erhalten werden kann“. Eine Liste gibt es nicht. Ausgenommen ist, wer ausschließlich verpackte Lebensmittel wiegt, misst, stempelt, bedruckt oder in den Verkehr bringt.',
    '<strong>Registrierung:</strong> Sie melden jeden Betrieb der zuständigen Behörde „in der von dieser verlangten Weise“ zwecks Registrierung und melden wichtige Veränderungen und Betriebsschließungen (Artikel 6 Absatz 2). Wo die Meldung in Ihrem Bundesland abgegeben wird, sagt Ihnen die zuständige Behörde.',
    'Quellen: ' + EU852 + ' (Artikel 1, 2, 5, 6); ' + EU178 + ' (Artikel 3); ' + L2 + '; ' + L4 + '.')),
  ('Welche Temperaturen das Gesetz vorschreibt, und welche nicht', p(
    '<strong>Für den gewöhnlichen Kühlschrank gibt es keine gesetzliche Gradzahl.</strong> Anhang II Kapitel IX Nummer 5 der ' + EU852 + ' sagt: „Rohstoffe, Zutaten, Zwischenerzeugnisse und Enderzeugnisse, die die Vermehrung pathogener Mikroorganismen oder die Bildung von Toxinen fördern können, dürfen nicht bei Temperaturen aufbewahrt werden, die einer Gesundheitsgefährdung Vorschub leisten könnten. Die Kühlkette darf nicht unterbrochen werden.“ Für begrenzte Zeit darf abgewichen werden, „sofern dies aus praktischen Gründen bei der Zubereitung, Beförderung und Lagerung sowie beim Feilhalten und beim Servieren von Lebensmitteln erforderlich ist und die Gesundheit des Verbrauchers dadurch nicht gefährdet wird“. Wie lange „begrenzt“ ist, sagt der Text nicht.',
    '<strong>Abkühlen:</strong> Speisen, die kühl vorrätig gehalten oder serviert werden, müssen nach dem Erhitzen oder nach fertiger Zubereitung „so schnell wie möglich auf eine Temperatur abgekühlt werden, die keinem Gesundheitsrisiko Vorschub leistet“ (Nummer 6). <strong>Auftauen:</strong> so, dass das Risiko von Keimwachstum und Giftbildung auf ein Mindestmaß beschränkt wird, bei einer Temperatur, die keinem Gesundheitsrisiko Vorschub leistet; Tauflüssigkeit, die ein Risiko darstellt, muss abfließen können (Nummer 7). <strong>Lagerung:</strong> Rohstoffe und Zutaten sind so zu lagern, „dass gesundheitsgefährdender Verderb verhindert wird“ (Nummer 2). Auch hier keine Zahlen.',
    '<strong>Ihre eigenen Grenzwerte.</strong> Wo eine Temperatur für Ihren Betrieb kritisch ist, legen Sie den Grenzwert fest (Artikel 5 Absatz 2 Buchstabe c) und schreiben die Quelle dazu: Herstellerangabe, Leitlinie für eine gute Verfahrenspraxis oder Rücksprache mit Ihrer Lebensmittelüberwachung. Leitlinien sind freiwillig; Sie „können diese Leitlinien jedoch auf freiwilliger Basis berücksichtigen“ (Artikel 7).',
    '<strong>Feste Zahlen für Fleisch im Einzelhandel.</strong> Wer in einem Einzelhandelsbetrieb, der nicht unter die Verordnung (EG) Nr. 853/2004 fällt, Lebensmittel tierischen Ursprungs herstellt oder behandelt, etwa eine Metzgerei mit Laden, hält die ' + TA5 + ' ein (' + T7 + ' Satz 1):'),
    ul(['Beim Zerlegen, Entbeinen, Zuschneiden, Umhüllen oder Verpacken: Nebenprodukte der Schlachtung von Huftieren, Farmwild und Großwild höchstens +3 °C, anderes Fleisch dieser Tiere höchstens +7 °C, Fleisch von Geflügel, Hasentieren und Kleinwild höchstens +4 °C (Kapitel I Nummer 2.2).',
      'Fleisch für Hackfleisch oder Fleischzubereitungen beim Herstellen: Geflügel höchstens +4 °C, Nebenprodukte der Schlachtung höchstens +3 °C, sonstiges Fleisch höchstens +7 °C, und nur nach Bedarf nach und nach in den Herstellungsraum bringen (Kapitel II Nummer 3.1).',
      'Hackfleisch oder Fleischzubereitungen, „die nicht am Ort der Herstellung an den Verbraucher abgegeben werden“: sofort umhüllen oder verpacken und auf eine Kerntemperatur von höchstens +2 °C (Hackfleisch) oder +4 °C (Fleischzubereitungen) kühlen oder auf –18 °C oder darunter gefrieren, auch bei Lagerung und Beförderung (Kapitel II Nummer 3.3). Aufgetaut nicht wieder einfrieren (Nummer 3.4).',
      'Desinfektion der Arbeitsgeräte mit Wasser von mindestens +82 °C oder einem alternativen System mit gleicher Wirkung (Kapitel I und II, jeweils Nummer 1.3).',
      'Diese Temperaturen müssen Sie nicht anwenden, wenn Sie eine nach Artikel 8 der Verordnung 852/2004 ausgearbeitete Leitlinie zur Kühlung von Lebensmitteln im Einzelhandel anwenden „und dies dokumentieren“ (Kapitel VII).',
      'Ausnahmen nach ' + T7 + ' Satz 2: „Die Anforderungen der Anlage 5 Kapitel I, II Nummer 1 und Kapitel IV Nummer 2.1 gelten nicht für 1. Verkaufsräume sowie nicht ortsfeste Verkaufsstellen, 2. an Verkaufsräume unmittelbar angrenzende Räume, in denen Lebensmittel tierischen Ursprungs zur unmittelbaren Abgabe an Verbraucher vorbereitet werden, und 3. Küchenräume von Anbietern von Gemeinschaftsverpflegung.“ Die Zahlen für Hackfleisch in Kapitel II Nummer 3 nennt diese Ausnahme nicht.']),
    p('<strong>Rohe Eier in der Gemeinschaftsverpflegung.</strong> Speisen, die dort mit rohen Eiern hergestellt und nicht erhitzt wurden, dürfen nur zum Verzehr an Ort und Stelle abgegeben werden: warme Speisen spätestens zwei Stunden nach der Herstellung; kalte Speisen innerhalb von zwei Stunden „auf eine Temperatur von höchstens + 7 °C abgekühlt, bei dieser oder einer niedrigeren Temperatur gehalten und innerhalb von 24 Stunden nach der Herstellung abgegeben“. Außer Haus nur mit dem deutlich sichtbaren Hinweis „sofort verbrauchen“. In Einrichtungen für Menschen, die „auf Grund ihres Alters, einer Erkrankung oder einer Beeinträchtigung des körpereigenen Abwehrsystems“ besonders empfindlich sind, nur nach einem Erhitzungsverfahren, das die Abtötung von Salmonellen sicherstellt (' + T20A + ').',
      '<strong>Aufgetautes Fleisch</strong>, Hackfleisch und Fleischzubereitungen, die nach der Herstellung gefroren waren, dürfen unverpackt nur mit dem gut sichtbaren Hinweis „aufgetaut“ an Verbraucher abgegeben werden (' + T16A + ').',
      'Wenn Ihnen jemand sagt „das Gesetz verlangt X Grad“, fragen Sie, welche Vorschrift gemeint ist und ob sie für Ihr Lebensmittel und Ihren Betrieb gilt.',
      'Quellen: ' + EU852 + ' (Anhang II Kapitel IX, Artikel 5, 7); ' + T7 + '; ' + TA5 + '; ' + T16A + '; ' + T20A + '.')),
  ('Wann und wie oft gemessen wird', p(
    '<strong>Eine Häufigkeit schreibt das Gesetz nicht vor.</strong> Sie legen sie in Ihrem Überwachungsverfahren fest (Artikel 5 Absatz 2 Buchstabe d) und halten sich daran. Maßstab ist, was Ihre Gefahrenanalyse ergibt: Ein Kühlgerät mit Sahnetorten verlangt mehr Aufmerksamkeit als die Getränkekühlung.',
    '<strong>Messpunkte, die in kleinen Betrieben meist sinnvoll sind:</strong> Kühlgeräte, Tiefkühlgeräte, Warenannahme bei gekühlter Ware, Warmhaltung, Abkühlen gekochter Speisen und Erhitzen, wenn Sie dafür einen Grenzwert festgelegt haben. Welche davon bei Ihnen kritisch sind, ergibt Ihre Gefahrenanalyse, nicht diese Liste.',
    '<strong>Verifizieren.</strong> Mindestens so wichtig wie das Messen ist der Blick darauf, ob das System wirkt (Buchstabe f): etwa die wöchentliche Gegenzeichnung der Protokolle durch die Leitung und eine regelmäßige Prüfung der Thermometer gegen ein Vergleichsthermometer. Eine Eichpflicht für Thermometer nennen die gelesenen Texte nicht; die Gegenprüfung ist eine praktische Empfehlung.',
    '<strong>Bei Änderungen.</strong> Neue Speisekarte, neues Kühlgerät, neuer Lieferant oder neuer Ablauf: Verfahren überprüfen und anpassen, Datum vermerken.',
    'Quellen: ' + EU852 + ' (Artikel 5 Absatz 2).')),
  ('Was ins Temperaturprotokoll gehört', p(
    'Ein Temperaturprotokoll ist die Aufzeichnung der Überwachung nach Artikel 5 Absatz 2 Buchstabe d und g. Die Form „Temperaturprotokoll“ schreibt das Gesetz nicht vor, aber wo die Temperatur ein kritischer Kontrollpunkt ist, ist es das übliche Nachweismittel. Sinnvoll sind diese Angaben:'),
    ul(['Datum und Uhrzeit,',
      'Gerät oder Messstelle, eindeutig benannt (zum Beispiel „Kühlschrank 2 Küche“),',
      'Messwert in Grad Celsius,',
      'Grenzwert laut Ihrem Verfahren, damit jede Person sofort vergleichen kann,',
      'in Ordnung oder nicht in Ordnung,',
      'Korrekturmaßnahme bei Abweichung: was mit der Ware geschieht, wann nachgemessen wurde, mit welchem Ergebnis (Buchstabe e),',
      'Name oder Kürzel der messenden Person,',
      'Gegenzeichnung der Leitung, zum Beispiel wöchentlich (Buchstabe f).']),
    p('<strong>Die Verfahrensbeschreibung</strong> dazu passt bei einem kleinen Betrieb auf eine Seite: Speisenübersicht, Arbeitsschritte, Gefahren je Schritt, kritische Kontrollpunkte, Grenzwert mit Quelle, Messmethode, Korrekturmaßnahme, wer prüft, wann zuletzt überprüft.',
      'Quellen: ' + EU852 + ' (Artikel 5 Absatz 2 und 4).')),
  ('Schulung: wer, was, wie oft', p(
    '<strong>Zwei Pflichten.</strong> Erstens ' + L4 + ' Absatz 1: „Leicht verderbliche Lebensmittel dürfen nur von Personen hergestellt, behandelt oder in den Verkehr gebracht werden, die auf Grund einer Schulung nach Anhang II Kapitel XII Nummer 1 der Verordnung (EG) Nr. 852/2004 über ihrer jeweiligen Tätigkeit entsprechende Fachkenntnisse auf den in Anlage 1 genannten Sachgebieten verfügen.“ Die Fachkenntnisse „sind auf Verlangen der zuständigen Behörde nachzuweisen“. Zweitens Anhang II Kapitel XII der ' + EU852 + ': Beschäftigte, die mit Lebensmitteln umgehen, werden „entsprechend ihrer Tätigkeit überwacht und in Fragen der Lebensmittelhygiene unterwiesen und/oder geschult“, und wer das HACCP-Verfahren entwickelt und anwendet, wird „in allen Fragen der Anwendung der HACCP-Grundsätze angemessen geschult“.',
    '<strong>Die zehn Sachgebiete</strong> der ' + LA1 + ':'),
    ol(['Eigenschaften und Zusammensetzung des jeweiligen Lebensmittels',
      'Hygienische Anforderungen an die Herstellung und Verarbeitung des jeweiligen Lebensmittels',
      'Lebensmittelrecht',
      'Warenkontrolle, Haltbarkeitsprüfung und Kennzeichnung',
      'Betriebliche Eigenkontrollen und Rückverfolgbarkeit',
      'Havarieplan, Krisenmanagement',
      'Hygienische Behandlung des jeweiligen Lebensmittels',
      'Anforderungen an Kühlung und Lagerung des jeweiligen Lebensmittels',
      'Vermeidung einer nachteiligen Beeinflussung des jeweiligen Lebensmittels beim Umgang mit Lebensmittelabfällen, ungenießbaren Nebenerzeugnissen und anderen Abfällen',
      'Reinigung und Desinfektion']),
    p('Die Inhalte richten sich nach der Tätigkeit: Wer spült, braucht nicht dasselbe wie die Küchenleitung.',
      '<strong>Wie oft?</strong> Eine Wiederholungsfrist nennen weder die LMHV noch Kapitel XII. Den Takt legen Sie fest; halten Sie Datum, Inhalt und Teilnehmende fest, damit Sie auf Verlangen nachweisen können.',
      '<strong>Wer schult?</strong> Nicht festgelegt. Bei Personen mit abgeschlossener Berufsausbildung oder wissenschaftlicher Ausbildung, in der Kenntnisse „auf dem Gebiet des Verkehrs mit Lebensmitteln einschließlich der Lebensmittelhygiene“ vermittelt werden, wird vermutet, dass sie für eine der Ausbildung entsprechende Tätigkeit geschult sind und die Fachkenntnisse haben (' + L4 + ' Absatz 2). Welche Berufe das sind, nennt die Vorschrift nicht.',
      '<strong>Nicht verwechseln:</strong> Die Belehrung nach ' + I43 + ' (Bescheinigung des Gesundheitsamts vor dem ersten Einsatz, Belehrung durch den Arbeitgeber nach Aufnahme der Tätigkeit und danach alle zwei Jahre) ist eine eigene Pflicht und ersetzt die Hygieneschulung nicht. Mehr in ' + GIF + '.',
      'Quellen: ' + L4 + '; ' + LA1 + '; ' + EU852 + ' (Anhang II Kapitel XII); ' + I43 + '.')),
  ('Ein durchgerechnetes Beispiel: Café mit fünf Beschäftigten', p(
    'Dieses Beispiel ist erfunden, Zeiten und Mengen sind Übungszahlen, keine gesetzlichen Werte. Ein Café mit kleiner Küche hat fünf Beschäftigte und ist sechs Tage in der Woche geöffnet: Sandwiches, Salate, Kuchen mit Sahne, Suppen, kein Hackfleisch, keine Speisen mit rohen Eiern. Es gibt vier Kühlgeräte. Die Inhaberin legt für jedes Gerät den Grenzwert nach Herstellerangabe und Rücksprache mit der Lebensmittelüberwachung fest und schreibt ihn in das Verfahren.',
    '<strong>Messplan.</strong> Jedes Gerät wird zweimal täglich gemessen, beim Öffnen und beim Schließen: 4 × 6 × 2 = 48 Messwerte in der Woche. Bei 26 Öffnungstagen im Monat (6 × 52 : 12 = 26) sind es 4 × 26 × 2 = 208 Messwerte. Dazu kommen drei gekühlte Lieferungen pro Woche mit je zwei Messungen bei der Annahme: 3 × 2 = 6.',
    '<strong>Zeitaufwand.</strong> Bei 30 Sekunden je Messwert: 48 × 0,5 = 24 Minuten in der Woche, im Jahr 24 × 52 : 60 = 20,8 Stunden.',
    '<strong>Schulung.</strong> Erstschulung von 45 Minuten je Person: 5 × 45 = 225 Minuten, also 3,75 Stunden. Auffrischung von 30 Minuten je Person: 5 × 30 = 150 Minuten, also 2,5 Stunden. Den Termin der Auffrischung legt die Inhaberin fest, die LMHV nennt keinen. Weil sie das HACCP-Verfahren entwickelt, besucht sie zusätzlich eine HACCP-Schulung (Kapitel XII Nummer 2).',
    '<strong>Eine Abweichung.</strong> Dienstag 7:45, Kühlschrank Theke: Der Messwert liegt über dem Grenzwert. Die Tür war nicht richtig geschlossen. Nach Schließen und Wartezeit wird nachgemessen, jetzt in Ordnung. Die Ware wird nach der im Verfahren festgelegten Regel bewertet, der Eintrag bekommt Uhrzeit, Maßnahme und Namen. Freitag zeichnet die Inhaberin das Wochenblatt gegen.',
    '<strong>Die Verfahrensbeschreibung</strong> nennt fünf kritische Kontrollpunkte: Kühlung, Warenannahme gekühlt, Abkühlen gekochter Speisen, Warmhalten, Erhitzen. Die Zahl fünf ist eine Annahme für diesen Betrieb, keine Vorgabe.',
    '<strong>Variante Metzgerei.</strong> Stellt ein Betrieb Hackfleisch her, das nicht im eigenen Laden, sondern zum Beispiel an einen Kiosk abgegeben wird, ist der Grenzwert nicht frei wählbar: Kerntemperatur höchstens +2 °C nach ' + TA5 + ' Kapitel II Nummer 3.3, auch bei Lagerung und Beförderung, es sei denn, der Betrieb wendet nach Kapitel VII eine Leitlinie nach Artikel 8 an und dokumentiert das.',
    'Quellen: ' + EU852 + ' (Artikel 5, Anhang II Kapitel XII); ' + L4 + '; ' + TA5 + '.')),
  ('Wer die Kontrollen macht', p(
    '<strong>Messen und eintragen</strong> kann jede eingewiesene Person in Ihrem Betrieb. Wichtig ist, dass im Verfahren steht, wer misst, womit und wie oft, und dass die Person weiß, was bei einer Abweichung zu tun ist.',
    '<strong>Die Verifizierung</strong> sollte jemand übernehmen, der das Verfahren kennt, meist die Leitung: Protokolle durchsehen, gegenzeichnen, Abweichungen nachverfolgen.',
    '<strong>Wer das HACCP-Verfahren entwickelt und anwendet</strong>, muss in allen Fragen der Anwendung der HACCP-Grundsätze angemessen geschult sein (Anhang II Kapitel XII Nummer 2). Ein bestimmtes Zertifikat oder einen „HACCP-Schein“ verlangt keiner der gelesenen Texte.',
    'Quellen: ' + EU852 + ' (Artikel 5, Anhang II Kapitel XII).')),
  ('Kleinbetriebe', ul([
    '<strong>Keine Ausnahme.</strong> Artikel 5 nennt keine Mindestgröße. Die Erleichterung liegt im Umfang: Aufzeichnungen „der Art und Größe des Lebensmittelunternehmens angemessen“ (Artikel 5 Absatz 2 Buchstabe g) und ein Nachweis in der Form, die die Behörde „unter Berücksichtigung der Art und Größe des Lebensmittelunternehmens“ verlangt (Absatz 4 Buchstabe a).',
    '<strong>Leitlinien nutzen.</strong> Sie können „unterstützend auf Leitlinien gemäß den Artikeln 7, 8 und 9 zurückgreifen“ (Artikel 4 Absatz 6). Eine von den Behörden geprüfte Leitlinie Ihres Verbands erspart Ihnen, Gefahrenanalyse und Grenzwerte allein zu erarbeiten. Anpassen an Ihren Betrieb müssen Sie sie trotzdem.',
    '<strong>Wenig Papier.</strong> Eine Seite Verfahrensbeschreibung, ein Protokoll pro Gerät oder ein Wochenblatt, eine Schulungsliste. Mehr verlangt das Gesetz nicht.',
    '<strong>Einrichtungen</strong> wie Kita, Pflegeheim, Schule oder Firmenkantine: Wer selbst kocht und Essen ausgibt, sollte davon ausgehen, dass die Pflichten gelten (Artikel 3 Nummer 2 ' + EU178 + '). Für Speisen mit rohen Eiern gilt dort zusätzlich ' + T20A + '.',
    '<strong>Nur verpackte Ware?</strong> Dann entfällt die Schulungspflicht nach ' + L4 + ' Absatz 1, soweit ausschließlich verpackte Lebensmittel gewogen, gemessen, gestempelt, bedruckt oder in den Verkehr gebracht werden. Lebensmittelunternehmer mit den übrigen Pflichten bleiben Sie.']),
    p('Quellen: ' + EU852 + ' (Artikel 4, 5); ' + EU178 + '; ' + L4 + '; ' + T20A + '.')),
  ('Wer kontrolliert', p(
    'Kontrolliert wird von der für Ihren Betrieb zuständigen Behörde der Lebensmittelüberwachung. Was sie nach den gelesenen Texten verlangen kann:'),
    ol(['Den Nachweis, dass Sie ein HACCP-gestütztes Verfahren haben, in der Form, die sie „unter Berücksichtigung der Art und Größe des Lebensmittelunternehmens“ verlangt (Artikel 5 Absatz 4 Buchstabe a).',
      'Aktuelle Dokumente zum Verfahren (Buchstabe b).',
      'Die übrigen Aufzeichnungen, zum Beispiel Temperaturprotokolle (Buchstabe c).',
      'Den Nachweis der Fachkenntnisse Ihrer Leute (' + L4 + ' Absatz 1 Satz 2).',
      'Den Zustand von Räumen, Ausrüstung, Lagerung und Personalhygiene nach Anhang II.',
      'Die Registrierung des Betriebs (Artikel 6 Absatz 2).',
      'Bei Fleisch, Hackfleisch und Fleischzubereitungen im Einzelhandel: die Temperaturen der ' + TA5 + ' oder die dokumentierte Anwendung einer Leitlinie nach Kapitel VII.']),
    p('Was am Tag der Kontrolle hilft: Protokolle am Ort der Messung, die Verfahrensbeschreibung, die Schulungsnachweise und eine Person, die die Fragen beantworten kann.',
      'Quellen: ' + EU852 + ' (Artikel 5, 6); ' + L4 + '; ' + TA5 + '.')),
  ('Bußgelder und Strafen', p(
    'Die Texte nennen Höchstbeträge, keine festen Sätze.',
    '<strong>LMHV.</strong> Nach ' + L10 + ' handelt ordnungswidrig im Sinne des § 60 Absatz 2 Nummer 26 Buchstabe a LFGB, wer vorsätzlich oder fahrlässig „entgegen § 3 Satz 1 Lebensmittel herstellt, behandelt oder in den Verkehr bringt“ (Nummer 1), also so, dass sie der Gefahr einer nachteiligen Beeinflussung ausgesetzt sind, oder „entgegen § 4 Absatz 1 Satz 1 ein leicht verderbliches Lebensmittel herstellt, behandelt oder in den Verkehr bringt“ (Nummer 3), also ohne die nötigen Fachkenntnisse. Rahmen: bis zu 50.000 Euro (' + F60 + ' Absatz 5 Nummer 2), bei Fahrlässigkeit höchstens die Hälfte, also bis zu 25.000 Euro (' + O17 + ' Absatz 2).',
    '<strong>Verordnung 852/2004.</strong> ' + R2 + ' nennt acht Verstöße als Ordnungswidrigkeit nach § 60 Absatz 4 Nummer 2 Buchstabe a LFGB, ebenfalls bis zu 50.000 Euro: Buchführung in der Primärproduktion, Lagerung von Reinigungs- und Desinfektionsmitteln, Vorrichtung zum Waschen von Lebensmitteln nicht sauber halten, Transportbehälter und Container, Reinigung von Gegenständen und Ausrüstungen mit Lebensmittelkontakt, Lagerung von Abfällen, Eis, und Lagerung von Rohstoffen, Zutaten und gefährlichen Stoffen entgegen Anhang II Kapitel IX Nummer 2 oder 8. Nummer 2 verlangt Lagerung so, „dass gesundheitsgefährdender Verderb verhindert wird“; ob eine zu warme Lagerung im Einzelfall darunterfällt, entscheidet die Behörde.',
    '<strong>Nicht im Katalog</strong> stehen das HACCP-Verfahren selbst (Artikel 5), die Registrierung, Kapitel IX Nummer 5 (Temperatur, Kühlkette) und die Schulung nach Kapitel XII. Das heißt nur, dass es dafür in ' + R2 + ' keinen eigenen Bußgeldtatbestand gibt. Freiwillig sind diese Pflichten deshalb nicht.',
    '<strong>Tier-LMHV.</strong> Ordnungswidrig bis zu 50.000 Euro ist unter anderem, Fleisch beim Zerlegen nicht auf den Temperaturen der Anlage 5 Kapitel I Nummer 2.2 zu halten, Hackfleisch oder Fleischzubereitungen nicht rechtzeitig zu verpacken, zu kühlen oder zu gefrieren oder die Temperaturen bei Lagerung und Beförderung nicht einzuhalten (' + T24 + ' Absatz 2 Nummer 11 Buchstabe b, h und i). Wer in der Gemeinschaftsverpflegung Speisen mit rohen Eiern entgegen ' + T20A + ' abgibt, macht sich strafbar (' + T23 + ' Absatz 1 Nummer 7, ' + F58 + ' Absatz 1 Nummer 18): Freiheitsstrafe bis zu drei Jahren oder Geldstrafe, bei Fahrlässigkeit bis zu einem Jahr oder Geldstrafe (' + F58 + ' Absatz 6). Aufgetautes Fleisch ohne den Hinweis „aufgetaut“ unverpackt abzugeben, ist eine Straftat mit Freiheitsstrafe bis zu einem Jahr oder Geldstrafe (' + T23 + ' Absatz 2 Nummer 6, ' + F59 + ' Absatz 1 Nummer 21), fahrlässig eine Ordnungswidrigkeit bis zu 50.000 Euro.',
    '<strong>Gesundheitsschädliche Lebensmittel.</strong> Wer ein Lebensmittel in den Verkehr bringt, das als nicht sicher gilt, weil davon auszugehen ist, dass es „gesundheitsschädlich“ ist (Artikel 14 ' + EU178 + '), riskiert Freiheitsstrafe bis zu drei Jahren oder Geldstrafe, fahrlässig bis zu einem Jahr (' + F58 + ' Absatz 2 Nummer 1, Absatz 1 und 6).',
    'Wie hoch ein Bußgeld im Einzelfall ausfällt, regeln diese Texte nicht.',
    'Quellen: ' + L10 + '; ' + R2 + '; ' + T23 + '; ' + T24 + '; ' + F58 + '; ' + F59 + '; ' + F60 + '; ' + O17 + '.')),
  ('Aufbewahrung', p(
    'Die übrigen Dokumente und Aufzeichnungen sind „während eines angemessenen Zeitraums aufzubewahren“ (Artikel 5 Absatz 4 Buchstabe c der ' + EU852 + '). Eine Zahl nennt die Verordnung nicht; nach Absatz 5 könnten Durchführungsvorschriften eine Dauer festlegen. Legen Sie Ihre Frist selbst fest, begründen Sie sie im Verfahren und denken Sie dabei an die Haltbarkeit der Ware, die Sie abgegeben haben.',
    'Andere Fristen gelten nicht automatisch für Temperaturprotokolle: Die zwei Jahre in § 21 Absatz 4 Tier-LMHV betreffen nur die dort genannten Nachweise, die zehn Jahre der Trinkwasserverordnung die Niederschriften über Wasseruntersuchungen des Betreibers einer Wasserversorgungsanlage.',
    'Papier ist nicht vorgeschrieben. Tabelle, Tablet oder Datenlogger sind möglich, solange die Dokumente aktuell sind und Sie sie der Behörde in der verlangten Form zeigen können.',
    'Quellen: ' + EU852 + ' (Artikel 5 Absatz 4 und 5).')),
  ('Häufige Fehler', ol([
    'Temperaturprotokoll ohne Grenzwert: Zahlen, aber nirgends steht, was richtig ist.',
    'Abweichung eingetragen, aber keine Korrekturmaßnahme.',
    'Immer dieselben Werte in derselben Handschrift: nicht gemessen, nur abgehakt.',
    'Protokoll nachträglich ausgefüllt. Nachträge mit Datum kennzeichnen.',
    'Verfahren nie überprüft, obwohl Speisen, Geräte oder Abläufe sich geändert haben.',
    'Thermometer nie gegen ein Vergleichsthermometer geprüft.',
    'Schulung gemacht, aber ohne Datum, Inhalt und Teilnehmende.',
    'Die Inhaberin oder der Inhaber selbst nicht geschult.',
    'IfSG-Belehrung mit der Hygieneschulung verwechselt.',
    'Warenannahme und Transport im Plan vergessen, obwohl die Kühlkette nicht unterbrochen werden darf.',
    'Grenzwerte aus dem Internet übernommen, ohne die Quelle zu notieren.',
    'Abkühlen gekochter Speisen und Auftauen nicht geregelt.',
    'Allergene vergessen: Geräte und Behälter für Allergene ohne Reinigung für andere Lebensmittel benutzt.',
    'Metzgerei: eigene Grenzwerte statt der Werte aus Anlage 5 Tier-LMHV, ohne dokumentierte Leitlinie.',
    'Gemeinschaftsverpflegung: Speisen mit rohen Eiern ohne die Regeln des § 20a Tier-LMHV.']),
    p('Quellen: ' + EU852 + ' (Artikel 5, Anhang II Kapitel IX und XII); ' + L4 + '; ' + TA5 + '; ' + T20A + '.')),
  ('Form und Vorlage', p(
    'Weder Artikel 5 noch die LMHV schreiben ein Formular, eine Software, ein Zertifikat oder Papier vor. Gefordert sind ein ständiges Verfahren, angemessene Aufzeichnungen und die Fähigkeit, beides der Behörde in der verlangten Form zu zeigen. Entscheidend ist, dass die Einträge echt, lesbar, datiert, zuzuordnen und griffbereit sind.',
    'Für die Prüfung im Alltag nehmen Sie das Temperaturprotokoll mit den Angaben oben. Für den Rundgang durch Küche, Lager und Ausgabe nehmen Sie die Checkliste unten.',
    'Quellen: ' + EU852 + ' (Artikel 5); ' + L4 + '.')),
  ('Die Checkliste für den Rundgang', p('Diese Fragen gehen Sie beim Rundgang durch Küche, Lager, Kühlräume und Ausgabe durch. Bei jeder Ja/Nein-Frage ist Ja die gute Antwort. Wählen Sie N/A, wenn eine Frage für Sie nicht gilt.'),
    p('<strong>Verfahren</strong>'),
    ol(['Welcher Bereich wird gerade begangen?', 'Gibt es eine aktuelle Verfahrensbeschreibung mit Gefahren, kritischen Kontrollpunkten und Grenzwerten?', 'Steht bei jedem Grenzwert, woher er stammt?', 'Wurde das Verfahren nach der letzten Änderung an Speisen, Geräten oder Abläufen überprüft?', 'Ist der Betrieb bei der zuständigen Behörde registriert?'], 1),
    p('<strong>Temperaturen</strong>'),
    ol(['Liegt für jedes Kühl- und Tiefkühlgerät hier ein Protokoll mit Grenzwert vor?', 'Sind alle Einträge der letzten Tage vollständig, mit Messwert und Namen?', 'Liegen die heutigen Messwerte innerhalb der Grenzwerte?', 'Ist bei jeder Abweichung eine Korrekturmaßnahme eingetragen?', 'Hat die Leitung die Protokolle gegengezeichnet?', 'Wurde das Thermometer zum festgelegten Termin gegengeprüft?', 'Foto des Thermometers oder der Anzeige'], 6),
    p('<strong>Lagerung und Hygiene</strong>'),
    ol(['Werden Rohstoffe und Zutaten so gelagert, dass Verderb und Kontamination verhindert werden?', 'Sind gefährliche und ungenießbare Stoffe gekennzeichnet und getrennt in verschlossenen Behältnissen?', 'Werden Reinigungs- und Desinfektionsmittel außerhalb der Bereiche gelagert, in denen mit Lebensmitteln umgegangen wird?', 'Sind Abkühlen und Auftauen im Verfahren geregelt und werden sie so gemacht?', 'Werden Geräte und Behälter nach Allergenen gereinigt, bevor sie für andere Lebensmittel benutzt werden?', 'Nur Einzelhandel mit Hackfleisch oder Fleischzubereitungen: Werden die Temperaturen der Anlage 5 Tier-LMHV eingehalten oder ist die angewandte Leitlinie dokumentiert?', 'Nur Gemeinschaftsverpflegung: Werden Speisen mit rohen Eiern nach § 20a Tier-LMHV behandelt?', 'Foto eines Mangels'], 13),
    p('<strong>Personal</strong>'),
    ol(['Sind alle, die hier mit leicht verderblichen Lebensmitteln arbeiten, geschult, mit Nachweis?', 'Hat die für das HACCP-Verfahren zuständige Person eine HACCP-Schulung?', 'Liegen die Nachweise der Belehrung nach § 43 Infektionsschutzgesetz vor?', 'Wissen die Beschäftigten, dass sie Krankheiten und Symptome sofort melden müssen?', 'Tragen alle saubere Arbeitskleidung?', 'Was ist nach diesem Rundgang zu erledigen, von wem und bis wann?'], 21),
    p('Quellen: ' + EU852 + ' (Artikel 5, 6, Anhang II Kapitel I, VIII, IX, XII); ' + L4 + '; ' + I43 + '; ' + TA5 + '; ' + T20A + '.')),
  ('Verwandte Regeln', ul([
    '<strong>Belehrung nach Infektionsschutzgesetz</strong> (Tätigkeitsverbote, Erstbelehrung, alle zwei Jahre wiederholen): ' + GIF + '.',
    '<strong>Trinkwasser.</strong> Wasser, das in Lebensmittelunternehmen zur Herstellung oder Behandlung von Lebensmitteln verwendet wird, ist Trinkwasser im Sinne der Trinkwasserverordnung (' + TW2 + ' Nummer 1 Buchstabe b); die Mindestanforderungen bestimmt die TrinkwV (' + L3A + '). Mehr in ' + GLG + '.',
    '<strong>Persönliche Hygiene und Krankheit.</strong> Wer an einer durch Lebensmittel übertragbaren Krankheit leidet oder etwa infizierte Wunden oder Durchfall hat, darf nicht mit Lebensmitteln umgehen, wenn eine Kontamination möglich ist, und meldet Krankheiten und Symptome unverzüglich (Anhang II Kapitel VIII der ' + EU852 + ').',
    '<strong>Gefährdungsbeurteilung.</strong> HACCP schützt die Gäste, die Gefährdungsbeurteilung Ihre Beschäftigten. Zwei Pflichten, zwei Dokumente: ' + GGB + '.',
    '<strong>Reinigungs- und Desinfektionsmittel</strong> sind Gefahrstoffe: ' + GGS + '.',
    '<strong>Kühlgeräte und Küchenmaschinen</strong> sind Arbeitsmittel: ' + GPA + ' und ' + GV3 + '.',
    '<strong>Unterweisung im Arbeitsschutz</strong> ist wieder etwas anderes als die Hygieneschulung: ' + GUW + '.']),
    p('Quellen: ' + EU852 + '; ' + L3A + '; ' + TW2 + '; ' + I43 + '.')),
  ('Den Rundgang mit dem Telefon und Quickler machen', p(
    'Lästig ist an der Lebensmittelhygiene selten das Messen selbst, sondern alles drumherum: Protokolle einsammeln, Lücken finden, Abweichungen nachverfolgen und für die Kontrolle alles griffbereit haben. Mit Quickler gehen Sie mit dem Telefon durch Küche, Lager und Ausgabe und beantworten die Fragen der Checkliste per WhatsApp oder Telegram, als Sprachnachricht, Text oder Foto von Thermometer, Anzeige oder Mangel. Quickler schreibt daraus das Protokoll in Ihrem eigenen Format, als PDF oder Word. Mängel landen auf der Liste Zu erledigen, mit Foto.',
    'Was nicht gesagt wurde, erfindet Quickler nicht. Wer den Rundgang macht, braucht keine neue App. Jede Änderung, die Sie im Protokoll machen, steht auch in den Downloads.',
    'Quickler ersetzt nicht Ihr HACCP-Verfahren, Ihre Grenzwerte und nicht die Schulung Ihrer Leute.',
    PRICE)),
  ('Was Quickler nicht tut', p(
    'Quickler legt keine Grenzwerte fest, beurteilt nicht, ob eine Ware noch verwendet werden darf, und entscheidet nicht, welche Punkte in Ihrem Betrieb kritisch sind. Das bleibt bei Ihnen als Lebensmittelunternehmer. Quickler erspart Ihnen, aufzuschreiben, was Sie beim Rundgang schon gesagt und fotografiert haben, und zeigt Ihnen, was noch zu erledigen ist.')),
 ],
 faq=[
  ('Braucht ein kleiner Betrieb ein HACCP-Konzept?', 'Ja. Artikel 5 der Verordnung (EG) Nr. 852/2004 verlangt von allen Lebensmittelunternehmern nach der Primärproduktion ein ständiges Verfahren nach den HACCP-Grundsätzen, ohne Mindestgröße. Die Aufzeichnungen müssen aber nur „der Art und Größe des Lebensmittelunternehmens angemessen“ sein.'),
  ('Welche Temperatur muss mein Kühlschrank haben?', 'Für den gewöhnlichen Kühlschrank nennt das Gesetz keine Zahl. Lebensmittel, die Keimwachstum oder Giftbildung fördern können, dürfen nicht bei Temperaturen aufbewahrt werden, die einer Gesundheitsgefährdung Vorschub leisten könnten (Anhang II Kapitel IX Nummer 5). Den Grenzwert legen Sie fest, zum Beispiel nach Herstellerangabe, Leitlinie oder Rücksprache mit der Behörde. Feste Zahlen gibt es in der Tier-LMHV für bestimmte Fälle, etwa Hackfleisch aus dem Einzelhandel.'),
  ('Muss ich ein Temperaturprotokoll führen?', 'Die Form schreibt das Gesetz nicht vor. Es verlangt die Überwachung der kritischen Kontrollpunkte und angemessene Aufzeichnungen (Artikel 5 Absatz 2 Buchstabe d und g). Wo die Temperatur kritisch ist, ist ein Protokoll das übliche Nachweismittel.'),
  ('Wie oft muss ich die Temperatur messen?', 'Eine Häufigkeit nennt das Gesetz nicht. Sie legen sie in Ihrem Verfahren fest und halten sich daran. Zweimal täglich je Gerät ist ein verbreitetes Beispiel, kein Gebot.'),
  ('Welche Temperaturen gelten für Hackfleisch?', 'In Einzelhandelsbetrieben nach § 7 Tier-LMHV: Fleisch zur Herstellung höchstens +7 °C (Geflügel +4 °C, Nebenprodukte der Schlachtung +3 °C). Hackfleisch, das nicht am Ort der Herstellung an Verbraucher abgegeben wird, sofort verpacken und auf höchstens +2 °C Kerntemperatur kühlen (Fleischzubereitungen +4 °C) oder auf –18 °C oder darunter gefrieren, auch bei Lagerung und Beförderung (Anlage 5 Kapitel II Nummer 3.3). Wer eine Leitlinie nach Artikel 8 zur Kühlung im Einzelhandel anwendet und das dokumentiert, muss diese Werte nicht anwenden.'),
  ('Darf unsere Kita- oder Heimküche Speisen mit rohen Eiern servieren?', 'In der Gemeinschaftsverpflegung nur nach § 20a Tier-LMHV: zum Verzehr an Ort und Stelle, warm spätestens zwei Stunden nach der Herstellung, kalt innerhalb von zwei Stunden auf höchstens +7 °C abkühlen und innerhalb von 24 Stunden abgeben. In Einrichtungen für Menschen, die wegen Alter, Erkrankung oder geschwächter Abwehr besonders empfindlich sind, nur nach einem Erhitzungsverfahren, das Salmonellen abtötet. Ein Verstoß ist eine Straftat.'),
  ('Dürfen Temperaturen zeitweise abweichen?', 'Ja, für begrenzte Zeit, wenn es aus praktischen Gründen bei Zubereitung, Beförderung, Lagerung, Feilhalten oder Servieren nötig ist und die Gesundheit der Verbraucher nicht gefährdet wird (Anhang II Kapitel IX Nummer 5). Wie lange, sagt der Text nicht; legen Sie es fest.'),
  ('Wie lange muss ich die Protokolle aufbewahren?', '„Während eines angemessenen Zeitraums“ (Artikel 5 Absatz 4 Buchstabe c). Eine Zahl nennt die Verordnung nicht. Legen Sie die Frist fest und begründen Sie sie im Verfahren.'),
  ('Wer muss eine Hygieneschulung haben?', 'Jede Person, die leicht verderbliche Lebensmittel herstellt, behandelt oder in den Verkehr bringt, auch die Inhaberin oder der Inhaber (§ 4 Absatz 1 LMHV). Ausgenommen ist, wer ausschließlich verpackte Lebensmittel wiegt, misst, stempelt, bedruckt oder verkauft.'),
  ('Wie oft muss die Hygieneschulung wiederholt werden?', 'Eine Frist nennen weder die LMHV noch die Verordnung 852/2004. Sie legen den Takt fest und halten Datum, Inhalt und Teilnehmende fest. Die Belehrung alle zwei Jahre nach § 43 Infektionsschutzgesetz ist eine andere Pflicht.'),
  ('Reicht mein Berufsabschluss als Koch?', 'Bei abgeschlossener Berufsausbildung, in der Kenntnisse über den Verkehr mit Lebensmitteln einschließlich der Lebensmittelhygiene vermittelt werden, wird vermutet, dass Sie für eine der Ausbildung entsprechende Tätigkeit geschult sind (§ 4 Absatz 2 LMHV). Welche Berufe das sind, nennt die Vorschrift nicht.'),
  ('Brauche ich einen „HACCP-Schein“ oder ein Zertifikat?', 'Nein, das verlangt keiner der gelesenen Texte. Gefordert sind die Schulung mit nachweisbaren Fachkenntnissen und ein Verfahren. Wie Sie die Fachkenntnisse nachweisen, schreibt die LMHV nicht vor.'),
  ('Ersetzt die Belehrung nach Infektionsschutzgesetz die Hygieneschulung?', 'Nein. Die Belehrung nach § 43 IfSG betrifft Tätigkeitsverbote bei bestimmten Krankheiten, die Schulung nach § 4 LMHV Fachkenntnisse in der Lebensmittelhygiene. Es sind zwei Pflichten.'),
  ('Muss ich meinen Betrieb anmelden?', 'Ja. Jeder Betrieb wird der zuständigen Behörde zwecks Registrierung gemeldet, ebenso wichtige Änderungen und Schließungen (Artikel 6 Absatz 2). Stelle und Formular hängen vom Bundesland ab.'),
  ('Gilt das auch für Kita, Pflegeheim oder Verein?', 'Lebensmittelunternehmen sind alle Unternehmen, die Lebensmittel herstellen, verarbeiten oder abgeben, „gleichgültig, ob sie auf Gewinnerzielung ausgerichtet sind oder nicht und ob sie öffentlich oder privat sind“ (Artikel 3 Nummer 2 VO 178/2002). Fehlender Gewinn nimmt Sie also nicht aus. Ob eine einmalige Veranstaltung schon dazugehört, klären Sie mit der Lebensmittelüberwachung.'),
  ('Was kostet ein Verstoß?', 'Bis zu 50.000 Euro, etwa wenn jemand ohne die nötigen Fachkenntnisse leicht verderbliche Lebensmittel herstellt (§ 10 LMHV), bei den acht Verstößen nach § 2 LMRStV oder bei falschen Temperaturen nach Anlage 5 Tier-LMHV; bei Fahrlässigkeit höchstens die Hälfte. Speisen mit rohen Eiern entgegen § 20a Tier-LMHV abzugeben, ist eine Straftat.'),
  ('Gibt es ein Bußgeld, wenn ich kein HACCP-Verfahren habe?', 'Für Artikel 5 enthält die LMRStV keinen eigenen Bußgeldtatbestand. Die Pflicht besteht trotzdem, und die Behörde verlangt den Nachweis.'),
  ('Darf ich ein HACCP-Konzept aus einer Branchenleitlinie übernehmen?', 'Leitlinien sind vorgesehen und freiwillig; Sie können „unterstützend“ auf sie zurückgreifen (Artikel 4 Absatz 6). Anpassen an Ihre Speisen und Abläufe müssen Sie das Konzept selbst.'),
  ('Was ist die Lebensmittelsicherheitskultur?', 'Eine Pflicht aus Anhang II Kapitel XIa: Leitung und Beschäftigte verpflichten sich zu sicheren Lebensmitteln, Abweichungen dürfen offen angesprochen werden, Zuständigkeiten sind klar, das Personal ist geschult. Art und Größe des Betriebs sind zu berücksichtigen; eine Form schreibt der Text nicht vor.'),
  ('Kann ich den Rundgang mit WhatsApp oder Telegram machen?', 'Mit Quickler beantworten Sie die Fragen der Checkliste per WhatsApp oder Telegram, als Sprachnachricht, Text oder Foto, und bekommen das Protokoll in Ihrem eigenen Format als PDF oder Word. Ihr HACCP-Verfahren ersetzt das nicht.'),
  ('Was kostet Quickler?', PRICE),
 ])

# Das Problem / So löst Quickler das (17 Dec 2026)
solve(GUIDE,
 ptitle='Keine feste Gradzahl im Gesetz, aber jede Messung gehört ins Protokoll',
 ptext='Die Verordnung (EG) Nr. 852/2004 verlangt ein ständiges Verfahren nach den HACCP-Grundsätzen, und die Dokumente dazu müssen „jederzeit auf dem neuesten Stand“ sein. Eine feste Gradzahl für den Kühlschrank nennt sie nicht: Die Grenzwerte legen Sie selbst fest und belegen sie. In das Temperaturprotokoll gehören für jedes Kühlgerät Messwert, Grenzwert, Korrekturmaßnahme und Name der messenden Person.',
 stitle='Messwert, Grenzwert und Korrekturmaßnahme je Kühlgerät festhalten',
 s1='Bauen Sie den Check aus Ihrem Temperaturprotokoll. Die Fragen je Kühlgerät: Messwert, Grenzwert laut Ihrem Verfahren, Grenzwert eingehalten (Ja oder Nein), Korrekturmaßnahme bei Abweichung.',
 s2='Senden Sie den Check an die Person der Schicht und lassen Sie ihn sich an den Tagen und zu der Uhrzeit wiederholen, die Sie wählen, zum Beispiel morgens und abends.',
 s3='Die Person sagt den Messwert an oder schickt ein Foto des Displays und nennt die Korrekturmaßnahme, wenn eine nötig war.',
 s4='Je Gerät stehen Messwert, Antwort zum Grenzwert und Korrekturmaßnahme mit Datum und Namen der Person da. Ein Nein beim Grenzwert kommt nach Ihrer Regel mit der genannten Korrekturmaßnahme auf die Liste zu erledigen.',
 s5='Laden Sie die Messungen als Tabelle oder CSV herunter oder teilen Sie den Link, den jeder ohne Login öffnen kann, mit der Kontrolle.',
 closing='Es misst keine Temperatur, legt keinen Grenzwert fest und spricht nicht für die Behörde.',
)
