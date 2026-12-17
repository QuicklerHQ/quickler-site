# German law guide: Belehrung nach § 43 Infektionsschutzgesetz (5 Dec 2026). Reviewed notes:
# areas/website/country-notes/de-belehrung-ifsg-43.md, change log de-l3-review-ifsg.md.
# Sources: IfSG §§ 33, 34, 42, 43, 54, 73, 74, 75, OWiG § 17, BGB § 126b, LMHV § 4, ArbSchG § 12 as on
# gesetze-im-internet.de on 5 Dec 2026; Reg. (EG) Nr. 852/2004 (consolidated 24.03.2021) on eur-lex.europa.eu.
from country_guides_de_common import base, PRICE, gl, gii, ol, ul, p, a, solve

I33 = gii('ifsg/__33.html', 'IfSG § 33')
I34 = gii('ifsg/__34.html', 'IfSG § 34')
I42 = gii('ifsg/__42.html', 'IfSG § 42')
I43 = gii('ifsg/__43.html', 'IfSG § 43')
I54 = gii('ifsg/__54.html', 'IfSG § 54')
I73 = gii('ifsg/__73.html', 'IfSG § 73')
I74 = gii('ifsg/__74.html', 'IfSG § 74')
I75 = gii('ifsg/__75.html', 'IfSG § 75')
O17 = gii('owig_1968/__17.html', 'OWiG § 17')
B126 = gii('bgb/__126b.html', 'BGB § 126b')
L4 = gii('lmhv_2007/__4.html', 'LMHV § 4')
A12 = gii('arbschg/__12.html', 'ArbSchG § 12')
EU852 = a('https://eur-lex.europa.eu/legal-content/DE/TXT/HTML/?uri=CELEX:02004R0852-20210324', 'Verordnung (EG) Nr. 852/2004')
GHA = gl('haccp-temperaturkontrolle-lebensmittelhygiene', 'unserem Leitfaden zu HACCP und Temperaturkontrolle in der Lebensmittelhygiene')
GUW = gl('unterweisung-arbeitsschutz', 'unserem Leitfaden zur Unterweisung')

GUIDE = base('belehrung-infektionsschutzgesetz-43',
 eyebrow='Leitfaden · Lebensmittelhygiene',
 title='Belehrung nach § 43 IfSG: Erstbelehrung, alle zwei Jahre, Nachweis | Quickler',
 desc='Wer in der Küche oder mit Fleisch, Milch, Salaten und anderen Lebensmitteln arbeitet, braucht die Bescheinigung des Gesundheitsamts und danach alle zwei Jahre eine Belehrung durch den Arbeitgeber. Was das Infektionsschutzgesetz verlangt, was Sie dokumentieren und aufbewahren und was ein Verstoß kostet.',
 h1='Belehrung nach § 43 Infektionsschutzgesetz: Bescheinigung, Wiederholung alle zwei Jahre und was Sie aufbewahren.',
 lede='Wer in einer Gaststättenküche, in der Kantine oder mit Fleisch, Milch, Eiprodukten oder Feinkostsalaten arbeitet, darf das erstmals nur mit einer Bescheinigung des Gesundheitsamts tun. Danach ist der Arbeitgeber dran: Er belehrt nach Aufnahme der Tätigkeit und dann alle zwei Jahre, dokumentiert die Teilnahme und hält die Nachweise an der Betriebsstätte bereit. Hier lesen Sie, wen das betrifft, wie alt die Bescheinigung sein darf, was in die Belehrung gehört, was Sie aufbewahren, was die Aufsicht sehen will und welche Bußgelder das Gesetz nennt. Mit durchgerechnetem Beispiel und Checkliste für den Rundgang. Dies ist ein praktischer Leitfaden, keine Rechtsberatung.',
 take=['Stellen Sie fest, wer bei Ihnen mit den Lebensmitteln aus § 42 Absatz 2 IfSG in Berührung kommt oder in der Küche arbeitet, auch Aushilfen, Teilzeit- und Saisonkräfte.',
  'Lassen Sie niemanden erstmals anfangen, bevor die Bescheinigung des Gesundheitsamts vorliegt. Sie darf bei Arbeitsbeginn nicht älter als drei Monate sein.',
  'Belehren Sie jede dieser Personen nach Aufnahme der Tätigkeit und dann alle zwei Jahre über die Tätigkeitsverbote und die Pflicht, Hinderungsgründe sofort zu melden.',
  'Dokumentieren Sie die Teilnahme an jeder Belehrung.',
  'Bewahren Sie die Bescheinigungen und die letzte Dokumentation auf und halten Sie beides an der Betriebsstätte bereit.',
  'Führen Sie eine Liste mit Eintritt, Datum der Bescheinigung, letzter Belehrung und nächstem Termin. Den Rundgang können Sie mit Quickler per WhatsApp oder Telegram machen.'],
 panels=[
  ('Was das Gesetz verlangt', p(
    'Die Regeln stehen im Infektionsschutzgesetz, in ' + I42 + ' (Tätigkeitsverbote) und ' + I43 + ' (Belehrung, Bescheinigung des Gesundheitsamtes). Es gibt zwei Belehrungen mit zwei Verantwortlichen:'),
    ul(['<strong>Die erste Belehrung</strong> macht das Gesundheitsamt oder ein vom Gesundheitsamt beauftragter Arzt. Darüber gibt es eine Bescheinigung. Personen dürfen die Tätigkeiten „erstmalig nur dann ausüben und mit diesen Tätigkeiten erstmalig nur dann beschäftigt werden“, wenn diese Bescheinigung vorliegt und „nicht mehr als drei Monate alt“ ist (§ 43 Absatz 1 Satz 1).',
      '<strong>Die wiederkehrende Belehrung</strong> macht der Arbeitgeber: „Der Arbeitgeber hat Personen, die eine der in § 42 Abs. 1 Satz 1 oder 2 genannten Tätigkeiten ausüben, nach Aufnahme ihrer Tätigkeit und im Weiteren alle zwei Jahre über die in § 42 Abs. 1 genannten Tätigkeitsverbote und über die Verpflichtung nach Absatz 2 zu belehren“ (§ 43 Absatz 4 Satz 1). In der Praxis heißt sie oft Folgebelehrung.',
      '<strong>Dokumentation:</strong> „Die Teilnahme an der Belehrung ist zu dokumentieren“ (§ 43 Absatz 4 Satz 2).',
      '<strong>Aufbewahrung:</strong> Die Bescheinigung und die letzte Dokumentation der Belehrung sind beim Arbeitgeber aufzubewahren, an der Betriebsstätte verfügbar zu halten und der Behörde auf Verlangen vorzulegen (§ 43 Absatz 5).',
      '<strong>Melden und handeln:</strong> Wer nach Aufnahme der Tätigkeit einen Hinderungsgrund bekommt, teilt das dem Arbeitgeber unverzüglich mit (§ 43 Absatz 2). Der Arbeitgeber leitet unverzüglich die nötigen Maßnahmen ein (§ 43 Absatz 3).']),
    p('Quellen: ' + I42 + '; ' + I43 + '.')),
  ('Wer muss das, und für wen?', p(
    '<strong>Welche Tätigkeiten.</strong> § 42 Absatz 1 Satz 1 nennt zwei Arten: Tätigkeit „beim Herstellen, Behandeln oder Inverkehrbringen der in Absatz 2 genannten Lebensmittel, wenn sie dabei mit diesen in Berührung kommen“, und Tätigkeit „in Küchen von Gaststätten und sonstigen Einrichtungen mit oder zur Gemeinschaftsverpflegung“. Nach Satz 2 gilt das entsprechend für Personen, die mit Bedarfsgegenständen für diese Tätigkeiten so in Berührung kommen, dass eine Übertragung von Krankheitserregern auf die Lebensmittel zu befürchten ist. Was Bedarfsgegenstände im Einzelnen sind, definiert § 42 nicht.'),
    p('<strong>Die neun Lebensmittelgruppen</strong> aus § 42 Absatz 2:'),
    ol(['Fleisch, Geflügelfleisch und Erzeugnisse daraus',
      'Milch und Erzeugnisse auf Milchbasis',
      'Fische, Krebse oder Weichtiere und Erzeugnisse daraus',
      'Eiprodukte',
      'Säuglings- und Kleinkindernahrung',
      'Speiseeis und Speiseeishalberzeugnisse',
      'Backwaren mit nicht durchgebackener oder durcherhitzter Füllung oder Auflage',
      'Feinkost-, Rohkost- und Kartoffelsalate, Marinaden, Mayonnaisen, andere emulgierte Soßen, Nahrungshefen',
      'Sprossen und Keimlinge zum Rohverzehr sowie Samen zur Herstellung von Sprossen und Keimlingen zum Rohverzehr']),
    p('<strong>Wer verpflichtet ist.</strong> Der Arbeitgeber, für Dienstherren entsprechend (§ 43 Absatz 4 Satz 3). Wer selbständig arbeitet, für den gelten die Arbeitgeberpflichten entsprechend (§ 43 Absatz 6 Satz 3). Kocht die Inhaberin selbst, hält sie auch die sie betreffende Bescheinigung an der Betriebsstätte bereit (§ 43 Absatz 5 Satz 2).',
      '<strong>Keine Mindestgröße.</strong> Eine Mindestzahl von Beschäftigten nennt das Gesetz nicht. Auch eine einzige Person in der Küche ist erfasst. Der Text unterscheidet nicht nach Beschäftigungsumfang: Aushilfen, Teilzeitkräfte und Saisonkräfte zählen mit, sobald sie eine dieser Tätigkeiten ausüben.',
      '<strong>Geschäftsunfähige und beschränkt Geschäftsfähige.</strong> Bei ihnen treffen die schriftliche Erklärung bei der ersten Belehrung und die Mitteilungspflicht denjenigen, „dem die Sorge für die Person zusteht“, und ebenso den Betreuer, soweit das zu seinem Aufgabenkreis gehört (§ 43 Absatz 6 Satz 1 und 2).',
      '<strong>Nicht erfasst</strong> ist der private hauswirtschaftliche Bereich (§ 42 Absatz 1 Satz 3). Wer ausschließlich verpackte Ware einräumt, die nicht unter Absatz 2 fällt, etwa Konserven oder Getränkeflaschen, übt nach dem Wortlaut keine Tätigkeit nach Buchstabe a aus. Im Einzelfall entscheidet das Gesundheitsamt. Personen, die in amtlicher Eigenschaft mit den Lebensmitteln in Berührung kommen, haben in § 42 Absatz 3 ein eigenes Tätigkeitsverbot; § 43 nennt sie nicht ausdrücklich.',
      'Das Bundesministerium für Gesundheit kann den Kreis der Krankheiten, Erreger und Lebensmittel durch Rechtsverordnung einschränken oder erweitern (§ 42 Absatz 5). Auf gesetze-im-internet.de haben wir am 5. Dezember 2026 keine solche Verordnung gefunden.',
      'Quellen: ' + I42 + '; ' + I43 + '.')),
  ('Wann und wie oft belehrt wird', p(
    '<strong>Die Bescheinigung kommt vor dem ersten Arbeitstag.</strong> Sie muss vorliegen, bevor jemand die Tätigkeit erstmals ausübt, und darf dann nicht älter als drei Monate sein. Wie die drei Monate gezählt werden, sagt das Gesetz nicht. Wir rechnen vorsichtig in Kalendermonaten ab dem Ausstellungsdatum: Eine Bescheinigung vom 20. November 2026 reicht bis zum 20. Februar 2027.',
    '<strong>Was die Bescheinigung bestätigt.</strong> Die Person wurde über die Tätigkeitsverbote nach § 42 Absatz 1 und über die Verpflichtungen nach § 43 Absatz 2, 4 und 5 belehrt und hat danach „in Textform erklärt, dass ihnen keine Tatsachen für ein Tätigkeitsverbot bei ihnen bekannt sind“. Liegen Anhaltspunkte für einen Hinderungsgrund vor, wird die Bescheinigung erst ausgestellt, wenn ein ärztliches Zeugnis zeigt, dass Hinderungsgründe nicht oder nicht mehr bestehen (§ 43 Absatz 1 Satz 2). Termine, Gebühren und Online-Angebote regelt das Gesetz nicht; fragen Sie Ihr Gesundheitsamt.',
    '<strong>Die erste Belehrung durch den Arbeitgeber</strong> kommt „nach Aufnahme ihrer Tätigkeit“. Eine Frist in Tagen nennt der Text nicht. Am einfachsten erledigen Sie sie in den ersten Tagen im Betrieb; das ist ein Vorschlag, keine Gesetzesfrist.',
    '<strong>Danach alle zwei Jahre.</strong> Ob ab der letzten Belehrung oder nach Kalenderjahren gezählt wird, regelt das Gesetz nicht. Sicher sind Sie, wenn Sie vom Datum der letzten Belehrung zwei Jahre rechnen und die nächste spätestens an diesem Kalendertag ansetzen.',
    '<strong>Neuer Arbeitgeber.</strong> Das Wort „erstmalig“ ist im Gesetz nicht näher bestimmt. Ob eine ältere Bescheinigung beim Wechsel genügt, folgt aus dem Wortlaut nicht. Fragen Sie im Zweifel das Gesundheitsamt.',
    'Quellen: ' + I43 + '.')),
  ('Was in die Belehrung gehört', p(
    'Das Gesetz verlangt zwei Inhalte, nicht mehr:'),
    ol(['<strong>Die Tätigkeitsverbote nach § 42 Absatz 1.</strong> Nicht tätig sein oder beschäftigt werden dürfen Personen, die „an Typhus abdominalis, Paratyphus, Cholera, Shigellenruhr, Salmonellose, einer anderen infektiösen Gastroenteritis oder Virushepatitis A oder E erkrankt oder dessen verdächtig sind“, die „an infizierten Wunden oder an Hautkrankheiten erkrankt sind, bei denen die Möglichkeit besteht, dass deren Krankheitserreger über Lebensmittel übertragen werden können“, oder die „die Krankheitserreger Shigellen, Salmonellen, enterohämorrhagische Escherichia coli oder Choleravibrionen ausscheiden“. Dazu gehört, für welche Tätigkeiten das gilt (Lebensmittel nach Absatz 2, Küchen, Bedarfsgegenstände).',
      '<strong>Die Mitteilungspflicht nach § 43 Absatz 2.</strong> Treten nach Aufnahme der Tätigkeit Hinderungsgründe auf, sind die Beschäftigten „verpflichtet, dies ihrem Arbeitgeber oder Dienstherrn unverzüglich mitzuteilen“.']),
    p('<strong>Durchfall.</strong> Das Wort steht nicht in § 42; dort stehen die infektiöse Gastroenteritis und der Verdacht darauf. Die ' + EU852 + ' (Anhang II Kapitel VIII Nummer 2) nennt Diarrhöe ausdrücklich: Betroffenen ist der Umgang mit Lebensmitteln „generell verboten, wenn die Möglichkeit einer direkten oder indirekten Kontamination besteht“, und sie melden Krankheiten und Symptome „unverzüglich“.',
      '<strong>Form, Dauer, Medium, Sprache:</strong> regelt das Gesetz nicht. Ob eine Online-Belehrung genügt, steht nicht im Text. Die Pflicht heißt „belehren“, die Person soll die Inhalte also tatsächlich erfahren. Halten Sie die Belehrung deshalb in einer Sprache, die die Person versteht, und geben Sie Gelegenheit für Rückfragen; das ist eine Empfehlung, keine Textstelle.',
      '<strong>Andere Schulungen getrennt halten.</strong> Wenn Sie am selben Termin Hygiene nach ' + L4 + ' schulen, weisen Sie die Belehrung nach § 43 in der Dokumentation getrennt aus. So bleibt erkennbar, was die Pflichtbelehrung war.',
      'Quellen: ' + I42 + '; ' + I43 + '; ' + EU852 + '.')),
  ('Wenn jemand krank ist: Mitteilung und Maßnahmen', p(
    '<strong>Der Arbeitgeber handelt sofort.</strong> „Werden dem Arbeitgeber oder Dienstherrn Anhaltspunkte oder Tatsachen bekannt, die ein Tätigkeitsverbot nach § 42 Abs. 1 begründen, so hat dieser unverzüglich die zur Verhinderung der Weiterverbreitung der Krankheitserreger erforderlichen Maßnahmen einzuleiten“ (§ 43 Absatz 3). Welche Maßnahmen das sind, zählt das Gesetz nicht auf. Naheliegend ist, die Person nicht mehr an die betroffene Tätigkeit zu lassen, den Dienstplan anzupassen und bei Verdacht auf einen Ausbruch das Gesundheitsamt zu fragen.',
    '<strong>Das Verbot trifft beide Seiten.</strong> Die Personen „dürfen nicht tätig sein oder beschäftigt werden“ (§ 42 Absatz 1). Wer trotzdem beschäftigt oder tätig ist, macht sich strafbar (' + I75 + ' Absatz 1 Nummer 2).',
    '<strong>Ausnahmen</strong> kann nur das Gesundheitsamt zulassen, „wenn Maßnahmen durchgeführt werden, mit denen eine Übertragung der aufgeführten Erkrankungen und Krankheitserreger verhütet werden kann“ (§ 42 Absatz 4). Eine eigene Einschätzung ersetzt das nicht. Eine Ausnahme von der Belehrungspflicht selbst, etwa für kurze Einsätze, enthält § 43 nicht.',
    'Quellen: ' + I42 + '; ' + I43 + '; ' + I75 + '.')),
  ('Ein durchgerechnetes Beispiel: Imbiss mit sechs Beschäftigten', p(
    'Dieses Beispiel ist erfunden. Ein Imbiss mit Frühstück und Mittagstisch bereitet kalte Salate und Mayonnaise-Soßen zu (§ 42 Absatz 2 Nummer 8), dazu Fleisch (Nummer 1) und Eiprodukte (Nummer 4). Alle sechs Personen üben Tätigkeiten nach § 42 Absatz 1 aus. Stichtag der Bestandsaufnahme ist der 5. Dezember 2026. Gerechnet wird zwei Jahre ab der letzten Belehrung durch den Arbeitgeber.'),
    ul(['<strong>Frau Becker</strong>, Inhaberin, kocht selbst: letzte Belehrung 6. März 2023, fällig spätestens 6. März 2025, 639 Tage überfällig.',
      '<strong>Herr Yilmaz</strong>, Koch: letzte Belehrung 13. Mai 2024, fällig spätestens 13. Mai 2026, 206 Tage überfällig.',
      '<strong>Frau Novak</strong>, Küchenhilfe in Teilzeit: letzte Belehrung 1. September 2025, fällig 1. September 2027, in 270 Tagen.',
      '<strong>Herr Schulz</strong>, Aushilfe am Wochenende: letzte Belehrung 14. Februar 2026, fällig 14. Februar 2028, in 436 Tagen.',
      '<strong>Frau Okafor</strong>, Service, bereitet Salate zu: letzte Belehrung 1. Oktober 2026, fällig 1. Oktober 2028, in 666 Tagen.',
      '<strong>Herr Brandt</strong>, Reinigung der Küche, Eintritt 16. November 2026: erste Belehrung durch den Arbeitgeber am ersten Arbeitstag, fällig 16. November 2028, in 712 Tagen.']),
    p('<strong>Befund.</strong> Frau Becker und Herr Yilmaz sind überfällig. Das ist der typische Fall: Die Bescheinigung vom Gesundheitsamt war da, die Wiederholung wurde vergessen. Wer noch gar keine Belehrung durch den Arbeitgeber hatte, ist nicht „in zwei Jahren fällig“, sondern sofort.',
      '<strong>Vorgehen.</strong> Ein gemeinsamer Termin am 10. Dezember 2026 für alle sechs. Protokoll mit sechs Zeilen, Datum, Inhalten und Bestätigung der Teilnahme. Nächster Termin für alle spätestens am 10. Dezember 2028. Wer neu anfängt, kommt mit dem Datum der Bescheinigung und der ersten Belehrung auf die Liste.',
      '<strong>Bescheinigung von Herrn Brandt.</strong> Übt er die Tätigkeit erstmals aus, musste am 16. November 2026 eine Bescheinigung vorliegen, die nicht älter als drei Monate war. Eine vom 12. August 2026 hätte nach unserer Rechnung nur bis zum 12. November 2026 gereicht. Eine vom 20. November 2026 kommt zu spät, weil sie am ersten Arbeitstag noch nicht vorlag.',
      '<strong>Reinigungskraft.</strong> Ob jemand, der nur die Küche reinigt, erfasst ist, sagt der Wortlaut nicht ausdrücklich. Er nennt die Küche als Ort der Tätigkeit, das spricht für die Einbeziehung; das letzte Wort hat das Gesundheitsamt. Im Beispiel ist Herr Brandt aus Vorsicht dabei.',
      'Quellen: ' + I42 + '; ' + I43 + '.')),
  ('Wer belehren darf', p(
    '<strong>Die erste Belehrung</strong> gibt nur das Gesundheitsamt oder ein vom Gesundheitsamt beauftragter Arzt (§ 43 Absatz 1).',
    '<strong>Die Wiederholung</strong> schuldet der Arbeitgeber: „Der Arbeitgeber hat … zu belehren.“ Ob Sie persönlich belehren müssen oder ob Küchenleitung, Hygienebeauftragte oder ein externer Dienstleister das übernehmen darf, sagt das Gesetz nicht, ebenso wenig, welche Qualifikation die belehrende Person braucht. Die Verantwortung bleibt nach dem Wortlaut bei Ihnen. Wenn Sie die Belehrung übertragen, halten Sie den Auftrag schriftlich fest und lassen Sie sich die Durchführung bestätigen.',
    'Quellen: ' + I43 + '.')),
  ('Kleinbetriebe', ul([
    '<strong>Keine Ausnahme.</strong> Die Pflichten gelten unabhängig von der Betriebsgröße.',
    '<strong>Allein im Betrieb.</strong> Wer ohne Beschäftigte selbst kocht, braucht die Bescheinigung für sich selbst; die Arbeitgeberpflichten gelten entsprechend (§ 43 Absatz 6 Satz 3).',
    '<strong>Ein Termin für alle.</strong> Kleine Betriebe können alle gemeinsam belehren, wie im Beispiel. Dann gilt für alle derselbe nächste Termin.',
    '<strong>Aushilfen und Saisonkräfte</strong> zählen mit, sobald sie eine Tätigkeit nach § 42 Absatz 1 ausüben.',
    '<strong>Wenig Aufwand.</strong> Eine Liste mit Eintrittsdatum, Datum der Bescheinigung, Datum der letzten Belehrung und nächstem Termin, dazu die Unterschriftsblätter. Mehr braucht ein kleiner Betrieb nicht, um die Nachweise greifbar zu haben.']),
    p('Quellen: ' + I43 + '.')),
  ('Wer kontrolliert', p(
    'Welche Behörde zuständig ist, bestimmen die Länder: „Die Landesregierungen bestimmen durch Rechtsverordnung die zuständigen Behörden im Sinne dieses Gesetzes, soweit eine landesrechtliche Regelung nicht besteht“ (' + I54 + ' Satz 1). Die zuständige Behörde und ihre Beauftragten dürfen nach § 43 Absatz 5 Satz 2 verlangen, dass Sie vorlegen:'),
    ul(['die Bescheinigung jeder Person, die eine Tätigkeit nach § 42 Absatz 1 ausübt,',
      'die Bescheinigung der Inhaberin oder des Inhabers, wenn sie oder er selbst eine solche Tätigkeit ausübt,',
      'die letzte Dokumentation der Belehrung nach Absatz 4.']),
    p('Die Unterlagen müssen an der Betriebsstätte greifbar sein. Wer sie nur zu Hause oder beim Steuerberater ablegt, hat sie nach dem Wortlaut nicht verfügbar. Welche Prüfpunkte die Behörde in Ihrem Land verwendet, regeln die gelesenen Texte nicht.',
      'Quellen: ' + I43 + '; ' + I54 + '.')),
  ('Bußgelder und Strafen', p(
    'Ordnungswidrig handelt nach ' + I73 + ' Absatz 1a, wer vorsätzlich oder fahrlässig'),
    ul(['entgegen § 43 Absatz 2 „eine Mitteilung nicht, nicht richtig, nicht vollständig oder nicht rechtzeitig macht“ (Nummer 16a; das betrifft die Beschäftigten): bis zu 25.000 Euro,',
      'entgegen § 43 Absatz 4 Satz 1 „eine Belehrung nicht, nicht richtig, nicht vollständig oder nicht rechtzeitig durchführt“ (Nummer 16b): bis zu 25.000 Euro,',
      'entgegen § 43 Absatz 1 Satz 1 „eine Person beschäftigt“, also ohne die nötige Bescheinigung (Nummer 20): bis zu 25.000 Euro,',
      'entgegen § 43 Absatz 5 Satz 2 „einen Nachweis oder eine Bescheinigung nicht oder nicht rechtzeitig vorlegt“ (Nummer 21): bis zu 2.500 Euro.']),
    p('<strong>Rahmen.</strong> § 73 Absatz 2 nennt 2.500 Euro unter anderem für Nummer 21, „in den übrigen Fällen“ 25.000 Euro. Bei Fahrlässigkeit höchstens die Hälfte, also 12.500 Euro beziehungsweise 1.250 Euro (' + O17 + ' Absatz 2). Das sind Höchstbeträge; wie hoch ein Bußgeld im Einzelfall ausfällt, regeln diese Texte nicht.',
      '<strong>Straftat: Arbeit trotz Tätigkeitsverbot.</strong> Wer entgegen § 42 Absatz 1 „eine Person beschäftigt oder eine Tätigkeit ausübt“, wird mit Freiheitsstrafe bis zu zwei Jahren oder mit Geldstrafe bestraft (' + I75 + ' Absatz 1 Nummer 2), bei Fahrlässigkeit bis zu einem Jahr oder Geldstrafe (Absatz 4). Wird dadurch eine in § 6 Absatz 1 Nummer 1 genannte Krankheit oder ein in § 7 genannter Erreger verbreitet, drohen drei Monate bis fünf Jahre (Absatz 3).',
      '<strong>Wenn sich eine Krankheit verbreitet.</strong> Führt ein vorsätzlicher Verstoß nach Nummer 16a, 16b oder 20 dazu, dass sich eine in § 6 Absatz 1 Satz 1 Nummer 1 genannte Krankheit oder ein in § 7 genannter Erreger verbreitet, droht Freiheitsstrafe bis zu fünf Jahren oder Geldstrafe (' + I74 + ' Absatz 1). Nummer 21 ist dort nicht genannt.',
      'Quellen: ' + I73 + '; ' + I74 + '; ' + I75 + '; ' + O17 + '.')),
  ('Aufbewahrung', p(
    '„Die Bescheinigung nach Absatz 1 und die letzte Dokumentation der Belehrung nach Absatz 4 sind beim Arbeitgeber aufzubewahren“ (§ 43 Absatz 5 Satz 1). Beides halten Sie an der Betriebsstätte verfügbar (Satz 2). „Bei Tätigkeiten an wechselnden Standorten genügt die Vorlage einer beglaubigten Abschrift oder einer beglaubigten Kopie“ (Satz 3), etwa bei Marktstand oder Catering. Wer beglaubigen darf, regelt § 43 nicht.',
    '<strong>Wie lange.</strong> Verlangt ist nur „die letzte Dokumentation“; eine Frist für ältere nennt das Gesetz nicht. Für die Bescheinigung nennt es gar keine Dauer; naheliegend ist, sie aufzubewahren, solange die Person bei Ihnen tätig ist. Ältere Unterlagen länger zu behalten, kann bei Nachfragen helfen. Zum Vergleich: In Gemeinschaftseinrichtungen wie Kitas und Schulen verlangt ' + I34 + ' Absatz 5a für das Protokoll der dortigen Belehrung ausdrücklich drei Jahre.',
    '<strong>Vertraulich.</strong> Die Bescheinigung hat Gesundheitsbezug. Bewahren Sie sie verschlossen oder mit beschränktem Zugriff auf. Wie lange Sie solche Daten speichern dürfen, haben wir nicht geprüft.',
    'Quellen: ' + I34 + '; ' + I43 + '.')),
  ('Häufige Fehler', ol([
    'Die Wiederholung vergessen, weil nach einem ordentlichen Start nichts mehr im Kalender steht (Nummer 16b, bis 25.000 Euro).',
    'Jemanden anfangen lassen, bevor die Bescheinigung vorliegt (Nummer 20).',
    'Die Bescheinigung ist bei Arbeitsbeginn älter als drei Monate.',
    'Nur die Stammkräfte belehrt; Aushilfen, Teilzeit- und Saisonkräfte fehlen.',
    'Belehrt, aber die Teilnahme nicht dokumentiert (§ 43 Absatz 4 Satz 2).',
    'Bescheinigungen und Dokumentation liegen im Büro zu Hause statt an der Betriebsstätte (§ 43 Absatz 5 Satz 2).',
    'Bei Marktstand oder Catering keine beglaubigte Kopie dabei (§ 43 Absatz 5 Satz 3).',
    'Krankmeldung nicht ernst genommen: Wer mit Verdacht auf eine infektiöse Gastroenteritis weiter Salat zubereitet, verstößt gegen § 42 Absatz 1; Beschäftigen oder Tätigsein trotz Verbots ist strafbar (§ 75 Absatz 1 Nummer 2).',
    'Belehrung und Hygieneschulung nach LMHV vermischt, so dass nicht mehr erkennbar ist, was die Belehrung nach § 43 war.',
    'Annehmen, mit der Bescheinigung sei alles erledigt. Sie belegt die erste Belehrung; danach belehrt der Arbeitgeber alle zwei Jahre.']),
    p('Quellen: ' + I42 + '; ' + I43 + '; ' + I73 + '; ' + I75 + '.')),
  ('Form und Vorlage', p(
    'Eine Form für die Wiederholung schreibt das Gesetz nicht vor: kein Formular, keine Dauer, keinen Ort, keine Unterschrift. Verlangt sind die Belehrung über die beiden Inhalte, die Dokumentation der Teilnahme und die Aufbewahrung der letzten Dokumentation. Papier oder elektronisch, beides ist nach dem Text möglich, solange die Dokumentation bei einer Kontrolle vorgelegt werden kann.',
    'Vorgeschrieben ist eine Form nur bei der ersten Belehrung: Die Erklärung der Person erfolgt in Textform. Das ist nach ' + B126 + ' „eine lesbare Erklärung, in der die Person des Erklärenden genannt ist, auf einem dauerhaften Datenträger“; eine eigenhändige Unterschrift verlangt diese Begriffsbestimmung nicht.',
    '<strong>Was ein gutes Protokoll zeigt</strong> (Praxis, nicht Gesetz): wer belehrt wurde und mit welcher Tätigkeit, wann, durch wen, worüber (Tätigkeitsverbote nach § 42 Absatz 1, Mitteilungspflicht nach § 43 Absatz 2) und die Bestätigung der Teilnahme, üblicherweise mit Unterschrift.',
    'Quellen: ' + I43 + '; ' + B126 + '.')),
  ('Die Checkliste für den Rundgang', p('Diese Fragen gehen Sie beim Rundgang durch Küche, Ausgabe und Ablage durch. Bei jeder Ja/Nein-Frage ist Ja die gute Antwort. Wählen Sie N/A, wenn eine Frage für Sie nicht gilt, etwa die Frage zu wechselnden Standorten.'),
    p('<strong>Personen und Bescheinigungen</strong>'),
    ol(['Welche Betriebsstätte wird gerade begangen?',
      'Steht jede Person, die mit Lebensmitteln nach § 42 Absatz 2 in Berührung kommt oder in der Küche arbeitet, auf der Personalliste, auch Aushilfen, Teilzeit- und Saisonkräfte?',
      'Liegt für jede dieser Personen die Bescheinigung des Gesundheitsamts vor?',
      'War jede Bescheinigung bei Arbeitsbeginn nicht älter als drei Monate?',
      'Liegt die Bescheinigung der Inhaberin oder des Inhabers vor, wenn sie oder er selbst in der Küche arbeitet?'], 1),
    p('<strong>Belehrung durch den Arbeitgeber</strong>'),
    ol(['Hat jede Person nach Aufnahme der Tätigkeit eine Belehrung durch den Arbeitgeber erhalten?',
      'Liegt die letzte Belehrung jeder Person weniger als zwei Jahre zurück?',
      'Ging die Belehrung auf die Tätigkeitsverbote nach § 42 Absatz 1 und auf die Mitteilungspflicht ein?',
      'Ist die Teilnahme jeder Person dokumentiert?',
      'Steht der nächste Termin fest?'], 6),
    p('<strong>Nachweise</strong>'),
    ol(['Liegen die Bescheinigungen und die letzte Dokumentation an der Betriebsstätte?',
      'Gibt es bei Tätigkeiten an wechselnden Standorten eine beglaubigte Kopie oder Abschrift?',
      'Sind die Bescheinigungen verschlossen oder mit beschränktem Zugriff aufbewahrt?',
      'Foto des Ablageorts'], 11),
    p('<strong>Im laufenden Betrieb</strong>'),
    ol(['Wissen alle, dass sie Hinderungsgründe sofort melden müssen, und wem?',
      'Arbeitet heute niemand mit einem gemeldeten Hinderungsgrund in den erfassten Tätigkeiten?',
      'Wurde nach jeder Mitteilung sofort gehandelt, und ist das festgehalten?',
      'Was ist nach diesem Rundgang zu erledigen, von wem und bis wann?'], 15),
    p('Quellen: ' + I42 + '; ' + I43 + '.')),
  ('Verwandte Regeln', ul([
    '<strong>Hygieneschulung nach ' + L4 + ':</strong> Leicht verderbliche Lebensmittel dürfen nur Personen herstellen, behandeln oder in den Verkehr bringen, die aufgrund einer Schulung über die nötigen Fachkenntnisse verfügen; auf Verlangen der Behörde nachzuweisen. Das ist eine andere Pflicht als die Belehrung nach § 43. Mehr in ' + GHA + '.',
    '<strong>Persönliche Hygiene nach EU-Recht:</strong> ' + EU852 + ', Anhang II Kapitel VIII Nummer 2: Umgangsverbot bei Krankheiten, die durch Lebensmittel übertragen werden können, bei infizierten Wunden, Hautinfektionen oder Diarrhöe, wenn eine Kontamination möglich ist, und unverzügliche Meldung an den Lebensmittelunternehmer. Die EU-Regel ergänzt das Infektionsschutzgesetz, sie ersetzt es nicht.',
    '<strong>Gemeinschaftseinrichtungen</strong> wie Kitas, Schulen, Heime und Ferienlager (' + I33 + '): Wer dort lehrt, erzieht, pflegt, beaufsichtigt oder sonst regelmäßig tätig ist und Kontakt mit den Betreuten hat, wird „vor erstmaliger Aufnahme ihrer Tätigkeit und im Weiteren mindestens im Abstand von zwei Jahren“ vom Arbeitgeber belehrt, mit Protokoll, das drei Jahre aufzubewahren ist (' + I34 + ' Absatz 5a). Eine Kita-Köchin kann beide Belehrungen brauchen: § 43 für die Küche, § 34 Absatz 5a, wenn sie regelmäßig Kontakt mit den Kindern hat. Dokumentieren Sie beide getrennt.',
    '<strong>Unterweisung im Arbeitsschutz</strong> nach ' + A12 + ' ist eine eigene Pflicht: ' + GUW + '.']),
    p('Quellen: ' + L4 + '; ' + EU852 + '; ' + I33 + '; ' + I34 + '; ' + A12 + '.')),
  ('Den Rundgang mit dem Telefon und Quickler machen', p(
    'Lästig ist bei der Belehrung selten die Belehrung selbst, sondern alles drumherum: wissen, wer wann zuletzt belehrt wurde, sehen, wessen Termin überschritten ist, die Bescheinigung der neuen Aushilfe nicht vergessen und hinterher alles abtippen. Mit Quickler gehen Sie mit dem Telefon durch Küche und Ablage und beantworten die Fragen der Checkliste per WhatsApp oder Telegram, als Sprachnachricht, Text oder Foto. Quickler schreibt daraus das Protokoll in Ihrem eigenen Format, als PDF oder Word. Was fehlt, landet auf der Liste Zu erledigen.',
    'Was nicht gesagt wurde, erfindet Quickler nicht. Wer den Rundgang macht, braucht keine neue App. Jede Änderung, die Sie im Protokoll machen, steht auch in den Downloads.',
    'Quickler ersetzt nicht die Bescheinigung des Gesundheitsamts und nicht die Belehrung selbst. Achten Sie darauf, dass die Teilnahme an jeder Belehrung dokumentiert ist.',
    PRICE)),
  ('Was Quickler nicht tut', p(
    'Quickler belehrt Ihre Leute nicht, stellt keine Bescheinigung aus und entscheidet nicht, ob eine Person unter § 42 fällt oder ob ein Tätigkeitsverbot besteht. Das bleibt beim Gesundheitsamt und bei Ihnen als Arbeitgeber. Quickler erspart Ihnen, aufzuschreiben, was Sie beim Rundgang schon gesagt und fotografiert haben, und zeigt Ihnen, was noch zu erledigen ist.')),
 ],
 faq=[
  ('Wie oft muss die Belehrung nach § 43 IfSG wiederholt werden?', 'Der Arbeitgeber belehrt nach Aufnahme der Tätigkeit und im Weiteren alle zwei Jahre (§ 43 Absatz 4 Satz 1 IfSG). Wie genau die zwei Jahre gezählt werden, sagt das Gesetz nicht; sicher sind Sie mit zwei Jahren ab der letzten Belehrung.'),
  ('Wer macht die erste Belehrung?', 'Das Gesundheitsamt oder ein vom Gesundheitsamt beauftragter Arzt. Darüber gibt es eine Bescheinigung (§ 43 Absatz 1 IfSG).'),
  ('Wie alt darf die Bescheinigung sein?', 'Bei der erstmaligen Tätigkeit nicht älter als drei Monate (§ 43 Absatz 1 Satz 1 IfSG). Wie die drei Monate gezählt werden, sagt der Text nicht.'),
  ('Was bestätigt die Bescheinigung?', 'Dass die Person über die Tätigkeitsverbote nach § 42 Absatz 1 und die Pflichten nach § 43 Absatz 2, 4 und 5 belehrt wurde und danach in Textform erklärt hat, dass ihr keine Tatsachen für ein Tätigkeitsverbot bekannt sind.'),
  ('Für welche Lebensmittel gilt das?', 'Für die neun Gruppen in § 42 Absatz 2 IfSG, darunter Fleisch, Milch, Fisch, Eiprodukte, Speiseeis, bestimmte Backwaren, Feinkost- und Kartoffelsalate, Mayonnaisen und Sprossen. Dazu kommt jede Tätigkeit in Küchen von Gaststätten und Einrichtungen der Gemeinschaftsverpflegung.'),
  ('Gilt es für Aushilfen, Minijobber und Praktikanten?', 'Das Gesetz unterscheidet nicht nach Beschäftigungsumfang. Maßgeblich ist, ob die Person eine Tätigkeit nach § 42 Absatz 1 ausübt.'),
  ('Gilt die Pflicht auch für Ehrenamtliche, etwa beim Vereinsfest?', 'Das beantwortet der Text nicht. § 43 Absatz 1 spricht von „gewerbsmäßig“, Absatz 4 vom Arbeitgeber. Fragen Sie das Gesundheitsamt.'),
  ('Betrifft es Reinigungskräfte in der Küche?', 'Der Wortlaut nennt die Küche als Ort der Tätigkeit, das spricht für die Einbeziehung. Im Zweifel entscheidet das Gesundheitsamt.'),
  ('Brauche ich bei einem neuen Arbeitgeber eine neue Bescheinigung?', 'Das regelt der Wortlaut nicht eindeutig. Die Dreimonatsfrist hängt an der „erstmaligen“ Tätigkeit, aufbewahrt wird die Bescheinigung „beim Arbeitgeber“. Fragen Sie im Zweifel das Gesundheitsamt.'),
  ('Muss ich die Wiederholung selbst halten?', 'Verpflichtet ist der Arbeitgeber (§ 43 Absatz 4). Ob eine beauftragte Person oder ein externer Dienstleister belehren darf, sagt das Gesetz nicht; die Verantwortung bleibt bei Ihnen.'),
  ('Wie lange muss die Belehrung dauern, und geht sie online?', 'Eine Dauer nennt das Gesetz nicht, ein Medium auch nicht. Ob eine Online-Belehrung genügt, steht nicht im Text.'),
  ('Brauche ich eine Unterschrift?', 'Zu dokumentieren ist die Teilnahme (§ 43 Absatz 4 Satz 2). Eine Unterschrift schreibt das Gesetz nicht vor; sie ist gängige Praxis.'),
  ('Wie lange muss ich die Nachweise aufbewahren?', 'Aufzubewahren sind die Bescheinigung und die letzte Dokumentation der Belehrung (§ 43 Absatz 5 Satz 1). Eine Frist in Jahren nennt das Gesetz nicht. In Gemeinschaftseinrichtungen gilt für das Protokoll nach § 34 Absatz 5a ausdrücklich drei Jahre.'),
  ('Wo müssen die Nachweise liegen?', 'An der Betriebsstätte, verfügbar für die Behörde (§ 43 Absatz 5 Satz 2). Bei wechselnden Standorten genügt eine beglaubigte Abschrift oder Kopie.'),
  ('Was kostet es, wenn ich die Wiederholung vergesse?', 'Das kann eine Ordnungswidrigkeit nach § 73 Absatz 1a Nummer 16b IfSG sein, mit Geldbuße bis zu 25.000 Euro, bei Fahrlässigkeit bis zu 12.500 Euro (§ 73 Absatz 2 IfSG, § 17 Absatz 2 OWiG).'),
  ('Was droht, wenn jemand ohne Bescheinigung anfängt?', 'Wer entgegen § 43 Absatz 1 Satz 1 eine Person beschäftigt, handelt ordnungswidrig nach § 73 Absatz 1a Nummer 20: bis zu 25.000 Euro, bei Fahrlässigkeit bis zu 12.500 Euro.'),
  ('Und wenn ich die Bescheinigung bei der Kontrolle nicht zeigen kann?', 'Nachweis oder Bescheinigung nicht oder nicht rechtzeitig vorgelegt ist § 73 Absatz 1a Nummer 21: bis zu 2.500 Euro, bei Fahrlässigkeit bis zu 1.250 Euro.'),
  ('Was muss ein Mitarbeiter tun, wenn er Durchfall hat?', '§ 42 Absatz 1 Nummer 1 nennt die infektiöse Gastroenteritis und den Verdacht darauf. Liegt ein solcher Hinderungsgrund vor, meldet er ihn dem Arbeitgeber unverzüglich (§ 43 Absatz 2) und arbeitet nicht in den erfassten Tätigkeiten. Die Verordnung (EG) Nr. 852/2004 nennt Diarrhöe ausdrücklich: Umgang mit Lebensmitteln verboten, wenn eine Kontamination möglich ist.'),
  ('Was muss ich tun, wenn ich davon erfahre?', 'Unverzüglich die Maßnahmen einleiten, die nötig sind, um die Weiterverbreitung zu verhindern (§ 43 Absatz 3). Welche, nennt das Gesetz nicht.'),
  ('Gibt es Ausnahmen vom Tätigkeitsverbot?', 'Nur durch das Gesundheitsamt, wenn Maßnahmen die Übertragung verhüten (§ 42 Absatz 4).'),
  ('Gilt das auch, wenn ich zu Hause für die Familie koche?', 'Nein. Der private hauswirtschaftliche Bereich ist ausgenommen (§ 42 Absatz 1 Satz 3).'),
  ('Ist die Belehrung dasselbe wie die Hygieneschulung nach LMHV?', 'Nein. § 4 LMHV verlangt eine Schulung über Fachkenntnisse für leicht verderbliche Lebensmittel; § 43 IfSG verlangt die Belehrung über Tätigkeitsverbote und Mitteilungspflicht. Beides kann am selben Tag stattfinden, bleibt aber getrennt.'),
  ('Braucht die Kita-Köchin die Belehrung nach § 43 und nach § 34?', 'Nach § 43 für die Küche; nach § 34 Absatz 5a, wenn sie regelmäßig Kontakt mit den Betreuten hat. Beides getrennt dokumentieren.'),
  ('Gilt die Pflicht auch für Inhaber, die selbst kochen?', 'Ja, entsprechend: § 43 Absatz 6 Satz 3 erstreckt die Arbeitgeberpflichten auf Selbständige, und Absatz 5 Satz 2 nennt die eigene Bescheinigung des Inhabers.'),
  ('Wer zahlt die Belehrung beim Gesundheitsamt?', 'Das regelt das Infektionsschutzgesetz nicht. Fragen Sie Ihr Gesundheitsamt.'),
  ('Kann ich den Rundgang mit WhatsApp oder Telegram machen?', 'Mit Quickler beantworten Sie die Fragen der Checkliste per WhatsApp oder Telegram, als Sprachnachricht, Text oder Foto, und bekommen das Protokoll in Ihrem eigenen Format als PDF oder Word. Die Belehrung selbst ersetzt das nicht.'),
  ('Was kostet Quickler?', PRICE),
 ])

# Das Problem / So löst Quickler das (17 Dec 2026)
solve(GUIDE,
 ptitle='Bescheinigung, Folgebelehrung alle zwei Jahre und die Dokumentation dazu',
 ptext='Die erste Belehrung macht das Gesundheitsamt, danach ist der Arbeitgeber dran: Er belehrt „nach Aufnahme ihrer Tätigkeit und im Weiteren alle zwei Jahre“, und „Die Teilnahme an der Belehrung ist zu dokumentieren“ (§ 43 Absatz 4). Bescheinigung und letzte Dokumentation müssen an der Betriebsstätte verfügbar sein. Bei Aushilfen, Teilzeit- und Saisonkräften hat jede Person ein eigenes Datum für Eintritt, Bescheinigung und nächste Belehrung.',
 stitle='Belehrungen und Bescheinigungen je Person an einer Stelle festhalten',
 s1='Bauen Sie den Check aus Ihrer Liste der Beschäftigten. Die Fragen je Person: Eintritt, Bescheinigung des Gesundheitsamts liegt vor (Ja oder Nein), Datum der Bescheinigung, Datum der letzten Belehrung, Inhalt der Belehrung (Tätigkeitsverbote, Pflicht zur Meldung), wer belehrt hat.',
 s2='Senden Sie den Check an die Person, die belehrt, und lassen Sie ihn sich in dem Abstand wiederholen, den Sie wählen, etwa alle 24 Monate.',
 s3='Die Person sagt per Sprachnachricht, wer teilgenommen hat und worüber belehrt wurde, und schickt ein Foto der Bescheinigung des Gesundheitsamts.',
 s4='Je Person stehen Bescheinigung und Datum der Belehrung nebeneinander, dazu wer es wann geschickt hat. Ein Nein bei „Bescheinigung liegt vor“ kann nach Ihrer Regel auf die Liste zu erledigen kommen. Der Änderungsverlauf zeigt jede Korrektur.',
 s5='Teilen Sie den Link, den jeder ohne Login öffnen kann, oder laden Sie die Liste als Tabelle herunter, um sie an der Betriebsstätte bereitzuhalten.',
 closing='Es belehrt niemanden, stellt keine Bescheinigung aus und spricht nicht für das Gesundheitsamt.',
)
