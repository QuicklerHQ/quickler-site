# German law guide: Unterweisung der Beschäftigten im Arbeitsschutz (5 Dec 2026).
# Reviewed notes: areas/website/country-notes/de-unterweisung.md, review log de-l2-review-unterweisung.md.
# Sources: ArbSchG, ArbStättV, BetrSichV, GefStoffV, ChemG, BioStoffV, LärmVibrationsArbSchV, LasthandhabV, JArbSchG, ASiG,
# SGB VII, OWiG as on gesetze-im-internet.de on 5 Dec 2026; DGUV Vorschrift 1 (Muster, November 2013), DGUV Information
# 205-001, 205-023, 208-016 and the catalogue page of 211-005 on publikationen.dguv.de.
from country_guides_de_common import base, PRICE, gl, gii, ol, ul, p, a, solve

A2 = gii('arbschg/__2.html', '§ 2 ArbSchG')
A3 = gii('arbschg/__3.html', '§ 3 ArbSchG')
A12 = gii('arbschg/__12.html', '§ 12 ArbSchG')
A13 = gii('arbschg/__13.html', '§ 13 ArbSchG')
A15 = gii('arbschg/__15.html', '§ 15 ArbSchG')
A16 = gii('arbschg/__16.html', '§ 16 ArbSchG')
A21 = gii('arbschg/__21.html', '§ 21 ArbSchG')
A22 = gii('arbschg/__22.html', '§ 22 ArbSchG')
A25 = gii('arbschg/__25.html', '§ 25 ArbSchG')
A26 = gii('arbschg/__26.html', '§ 26 ArbSchG')
S6 = gii('arbst_ttv_2004/__6.html', '§ 6 ArbStättV')
S9 = gii('arbst_ttv_2004/__9.html', '§ 9 ArbStättV')
B12 = gii('betrsichv_2015/__12.html', '§ 12 BetrSichV')
B22 = gii('betrsichv_2015/__22.html', '§ 22 BetrSichV')
B23 = gii('betrsichv_2015/__23.html', '§ 23 BetrSichV')
G14 = gii('gefstoffv_2010/__14.html', '§ 14 GefStoffV')
G22 = gii('gefstoffv_2010/__22.html', '§ 22 GefStoffV')
C26 = gii('chemg/__26.html', '§ 26 Chemikaliengesetz')
BIO14 = gii('biostoffv_2013/__14.html', '§ 14 BioStoffV')
BIO20 = gii('biostoffv_2013/__20.html', '§ 20 BioStoffV')
L11 = gii('l_rmvibrationsarbschv/__11.html', '§ 11 LärmVibrationsArbSchV')
L16 = gii('l_rmvibrationsarbschv/__16.html', '§ 16 LärmVibrationsArbSchV')
LH4 = gii('lasthandhabv/__4.html', '§ 4 LasthandhabV')
J2 = gii('jarbschg/__2.html', '§ 2 JArbSchG')
J29 = gii('jarbschg/__29.html', '§ 29 JArbSchG')
J59 = gii('jarbschg/__59.html', '§ 59 JArbSchG')
ASIG = gii('asig/__1.html', '§ 1 Arbeitssicherheitsgesetz')
SGB17 = gii('sgb_7/__17.html', '§ 17 SGB VII')
SGB209 = gii('sgb_7/__209.html', '§ 209 SGB VII')
OW17 = gii('owig_1968/__17.html', '§ 17 OWiG')
V1 = a('https://publikationen.dguv.de/regelwerk/dguv-vorschriften/2909/dguv-vorschrift-1', 'DGUV Vorschrift 1')
I205001 = a('https://publikationen.dguv.de/regelwerk/dguv-informationen/324/betrieblicher-brandschutz-in-der-praxis', 'DGUV Information 205-001')
I205023 = a('https://publikationen.dguv.de/regelwerk/dguv-informationen/2848/brandschutzhelfer', 'DGUV Information 205-023')
I208016 = a('https://publikationen.dguv.de/regelwerk/dguv-informationen/450/die-verwendung-von-leitern-und-tritten', 'DGUV Information 208-016')
I211005 = a('https://publikationen.dguv.de/regelwerk/dguv-informationen/292/unterweisung-bestandteil-des-betrieblichen-arbeitsschutzes', 'Katalogseite der DGUV Information 211-005')
GB = gl('gefaehrdungsbeurteilung', 'unserem Leitfaden zur Gefährdungsbeurteilung')
GB_GS = gl('gefaehrdungsbeurteilung-gefahrstoffe-sicherheitsdatenblatt', 'unserem Leitfaden zur Gefährdungsbeurteilung für Gefahrstoffe')
EH = gl('erste-hilfe-im-betrieb-ersthelfer', 'unserem Leitfaden zur Ersten Hilfe im Betrieb')
BS = gl('brandschutz-checkliste', 'unserer Brandschutz-Checkliste')
AM = gl('pruefung-von-arbeitsmitteln-betrsichv', 'unserem Leitfaden zur Prüfung von Arbeitsmitteln')
LT = gl('leitern-und-tritte-pruefen', 'unserem Leitfaden zu Leitern und Tritten')

V1NOTE = ('Gelesen haben wir die Muster-Fassung der DGUV Vorschrift 1 vom November 2013. Verbindlich ist die Fassung Ihrer '
          'Berufsgenossenschaft oder Unfallkasse; Paragraphen und Wortlaut können dort abweichen.')

def q(label): return 'Quellen: ' + label + '.'

GUIDE = base('unterweisung-arbeitsschutz',
 title='Unterweisung im Arbeitsschutz: wann, wie oft, Nachweis | Quickler',
 desc='Wann Sie Ihre Beschäftigten nach § 12 ArbSchG, DGUV Vorschrift 1, ArbStättV, BetrSichV und GefStoffV unterweisen müssen, was hineingehört, wie Sie es dokumentieren, was für Jugendliche gilt und was ein Versäumnis kosten kann. Mit Beispiel, Vorlage, Checkliste und 26 Fragen.',
 h1='Die Unterweisung im Arbeitsschutz: wann, wie oft, mit welchem Inhalt und wie Sie sie nachweisen.',
 lede='Jeder Arbeitgeber muss seine Beschäftigten über Sicherheit und Gesundheitsschutz unterweisen, vor der ersten Arbeit, bei Neuerungen und danach regelmäßig. Das Arbeitsschutzgesetz sagt nur "erforderlichenfalls regelmäßig". Die Jahresfrist steht in der DGUV Vorschrift 1, der Arbeitsstättenverordnung, der Betriebssicherheitsverordnung und der Gefahrstoffverordnung; für Jugendliche gilt halbjährlich. Hier lesen Sie, welche Vorschrift was verlangt, was in die Unterweisung gehört, wie der Nachweis aussehen sollte und welche Bußgelder die Texte nennen. Mit einem durchgerechneten Beispiel, einer Vorlage und einer Checkliste. Dies ist ein praktischer Leitfaden, keine Rechtsberatung.',
 take=[
  'Unterweisen Sie jede neue Person vor dem ersten Arbeitstag an ihrem Arbeitsplatz, auch Aushilfen, Auszubildende und Leiharbeitskräfte.',
  'Wiederholen Sie die Unterweisung spätestens zwölf Monate nach der letzten, bei Jugendlichen unter 18 spätestens nach sechs Monaten.',
  'Unterweisen Sie zusätzlich vor jedem neuen Arbeitsmittel, jeder neuen Technologie und jeder Änderung im Aufgabenbereich.',
  'Leiten Sie den Inhalt aus Ihrer Gefährdungsbeurteilung und Ihren Betriebsanweisungen ab, bei Gefahrstoffen und Biostoffen mündlich.',
  'Halten Sie Datum, Inhalt, Namen und Unterschriften der Unterwiesenen fest und tragen Sie den nächsten Termin gleich in den Kalender ein.',
  'Machen Sie den Rundgang mit dem Telefon: Mit Quickler beantworten Sie die Fragen per WhatsApp oder Telegram und bekommen das Protokoll in Ihrem eigenen Format.'],
 panels=[
  ('Was das Gesetz verlangt', p(
    'Die Grundpflicht steht in ' + A12 + ', Absatz 1: "Der Arbeitgeber hat die Beschäftigten über Sicherheit und Gesundheitsschutz bei der Arbeit während ihrer Arbeitszeit ausreichend und angemessen zu unterweisen." Die Unterweisung umfasst "Anweisungen und Erläuterungen, die eigens auf den Arbeitsplatz oder den Aufgabenbereich der Beschäftigten ausgerichtet sind". Sie muss bei der Einstellung, bei Veränderungen im Aufgabenbereich, bei der Einführung neuer Arbeitsmittel oder einer neuen Technologie vor Aufnahme der Tätigkeit erfolgen, an die Gefährdungsentwicklung angepasst sein und "erforderlichenfalls regelmäßig wiederholt werden".',
    'Konkreter werden andere Vorschriften. Sie gelten nebeneinander, und für Sie zählt jeweils die strengste, die auf Ihren Betrieb passt:'),
    ul([
     '<strong>' + V1 + ', § 4 Absatz 1:</strong> unterweisen entsprechend § 12 ArbSchG; "die Unterweisung muss erforderlichenfalls wiederholt werden, mindestens aber einmal jährlich erfolgen; sie muss dokumentiert werden."',
     '<strong>' + S6 + ':</strong> Unterweisung zur Arbeitsstätte, zu Notfällen, Erster Hilfe und Brandschutz, vor Aufnahme der Tätigkeit und danach "mindestens jährlich".',
     '<strong>' + B12 + ':</strong> Unterweisung zu Arbeitsmitteln vor Aufnahme der Verwendung, danach "in regelmäßigen Abständen, mindestens jedoch einmal jährlich"; Datum und Namen schriftlich.',
     '<strong>' + G14 + ':</strong> mündliche Unterweisung zu Gefahrstoffen anhand der Betriebsanweisung, vor Aufnahme der Beschäftigung und danach mindestens jährlich; Inhalt und Zeitpunkt schriftlich, mit Unterschrift der Unterwiesenen.',
     '<strong>' + BIO14 + ':</strong> dasselbe für Tätigkeiten mit Biostoffen, etwa in Pflege, Reinigung und Entsorgung.',
     '<strong>' + L11 + ' und ' + LH4 + ':</strong> zusätzliche Inhalte bei Lärm, Vibrationen und dem Heben und Tragen von Lasten.',
     '<strong>' + J29 + ':</strong> für Jugendliche unter 18 eine Wiederholung "mindestens aber halbjährlich".']),
    p(V1NOTE, q(A12 + '; ' + V1 + '; ' + S6 + '; ' + B12 + '; ' + G14 + '; ' + BIO14 + '; ' + L11 + '; ' + LH4 + '; ' + J29))),
  ('Wer unterweisen muss, und wen', ul([
    '<strong>Der Arbeitgeber.</strong> Das sind natürliche und juristische Personen und rechtsfähige Personengesellschaften, die Beschäftigte haben (' + A2 + ', Absatz 3). Verantwortlich sind daneben unter anderem der gesetzliche Vertreter, das vertretungsberechtigte Organ und Personen, die mit der Leitung des Betriebs beauftragt sind (' + A13 + ', Absatz 1).',
    '<strong>Alle Beschäftigten.</strong> Nach ' + A2 + ', Absatz 2 sind das unter anderem Arbeitnehmerinnen und Arbeitnehmer, Auszubildende und arbeitnehmerähnliche Personen. Das Gesetz unterscheidet nicht nach Stunden: Teilzeitkräfte, Aushilfen und Minijobber gehören dazu. Die DGUV Vorschrift 1 spricht von den "Versicherten" und reicht damit so weit wie der Schutz Ihrer Berufsgenossenschaft oder Unfallkasse.',
    '<strong>Leiharbeitskräfte.</strong> Bei Arbeitnehmerüberlassung trifft die Pflicht zur Unterweisung den Entleiher, also Sie, wenn die Person in Ihrem Betrieb arbeitet. Sie unterweisen "unter Berücksichtigung der Qualifikation und der Erfahrung" der überlassenen Person; die übrigen Pflichten des Verleihers bleiben (' + A12 + ', Absatz 2; ebenso DGUV Vorschrift 1, § 4 Absatz 1).',
    '<strong>Jugendliche</strong> sind alle, die 15, aber noch nicht 18 Jahre alt sind (' + J2 + ', Absatz 2). Für sie gilt zusätzlich ' + J29 + '.',
    '<strong>Soloselbstständige ohne Beschäftigte</strong> sind keine Arbeitgeber im Sinne von § 2 Absatz 3 ArbSchG und müssen niemanden nach § 12 unterweisen. Ob die DGUV Vorschrift 1 Ihrer Berufsgenossenschaft Sie als Unternehmer selbst erfasst, hängt von deren Satzung und Ihrer Versicherung ab; das haben wir nicht geprüft.']),
    p(q(A2 + '; ' + A12 + '; ' + A13 + '; ' + J2 + '; ' + V1))),
  ('Wann und wie oft', p(
    '<strong>Vor der ersten Arbeit.</strong> Ohne Unterweisung darf niemand anfangen: "vor Aufnahme der Tätigkeit" (§ 12 Absatz 1 Satz 3 ArbSchG, § 6 Absatz 4 Satz 1 ArbStättV), "vor Aufnahme der Verwendung von Arbeitsmitteln" (§ 12 Absatz 1 Satz 2 BetrSichV), "vor Aufnahme der Beschäftigung" (§ 14 Absatz 2 GefStoffV).',
    '<strong>Bei Anlässen, sofort.</strong> Bei Veränderungen im Aufgabenbereich, neuen Arbeitsmitteln oder einer neuen Technologie (§ 12 ArbSchG). Nach ' + S6 + ', Absatz 4 Satz 4 ist "unverzüglich" zu wiederholen, wenn sich Tätigkeiten, Arbeitsorganisation, Arbeits- und Fertigungsverfahren oder Einrichtungen und Betriebsweisen wesentlich ändern und das mit zusätzlichen Gefährdungen verbunden ist. Für Leitern nennt die ' + I208016 + ' als besondere Anlässe zum Beispiel einen Unfall oder den Einsatz neuer Leiterbauarten.',
    '<strong>Wiederholung mindestens einmal jährlich</strong> nach DGUV Vorschrift 1 § 4 Absatz 1, § 6 Absatz 4 Satz 2 ArbStättV, § 12 Absatz 1 Satz 3 BetrSichV, § 14 Absatz 2 GefStoffV und § 14 Absatz 3 BioStoffV. Die LärmVibrationsArbSchV verlangt "regelmäßige Abstände" und immer eine neue Unterweisung bei wesentlichen Änderungen der belastenden Tätigkeit.',
    '<strong>Was "jährlich" heißt.</strong> Keiner der Texte sagt, ob das Kalenderjahr oder zwölf Monate seit dem letzten Termin gemeint sind. Sicher sind Sie mit zwölf Monaten: Dann erfüllen Sie beide Lesarten. War die letzte Unterweisung am 12. März 2026, ist die nächste spätestens am 12. März 2027 fällig.',
    '<strong>Jugendliche.</strong> Unterweisung vor Beginn der Beschäftigung und bei wesentlicher Änderung der Arbeitsbedingungen, außerdem vor der erstmaligen Arbeit an Maschinen, an gefährlichen Arbeitsstellen oder mit gesundheitsgefährdenden Stoffen "über die besonderen Gefahren dieser Arbeiten sowie über das bei ihrer Verrichtung erforderliche Verhalten" (' + J29 + ', Absatz 1). Wiederholung "in angemessenen Zeitabständen, mindestens aber halbjährlich" (Absatz 2).',
    q(A12 + '; ' + S6 + '; ' + B12 + '; ' + G14 + '; ' + BIO14 + '; ' + L11 + '; ' + J29 + '; ' + V1 + '; ' + I208016))),
  ('Was in die Unterweisung gehört', p(
    '<strong>Die Grundregel:</strong> zugeschnitten auf den Arbeitsplatz und die Aufgaben der Person, nicht eine allgemeine Sicherheitsrede. Den Stoff liefert Ihre Gefährdungsbeurteilung: Die ArbStättV und die BetrSichV verlangen beide ausdrücklich Informationen "anhand der Gefährdungsbeurteilung". Wie Sie die Beurteilung machen, steht in ' + GB + '. Die Bausteine, je nachdem, was in Ihrem Betrieb vorkommt:'),
    ol([
     '<strong>Arbeitsstätte</strong> (' + S6 + ', Absatz 1): das bestimmungsgemäße Betreiben der Arbeitsstätte, alle gesundheits- und sicherheitsrelevanten Fragen der Tätigkeit, die nötigen Schutzmaßnahmen und arbeitsplatzspezifische Maßnahmen, "insbesondere bei Tätigkeiten auf Baustellen oder an Bildschirmgeräten".',
     '<strong>Notfall und Erste Hilfe</strong> (§ 6 Absatz 2 ArbStättV): Bedienung der Sicherheits- und Warneinrichtungen, die Erste Hilfe mit den vorgehaltenen Mitteln und Einrichtungen, der innerbetriebliche Verkehr. Dazu passen die Aushänge mit Notruf, Ersthelfern und Erste-Hilfe-Einrichtungen nach DGUV Vorschrift 1, § 24 Absatz 5. Mehr in ' + EH + '.',
     '<strong>Brandschutz</strong> (§ 6 Absatz 3 ArbStättV): Brandverhütung und Verhalten im Brandfall, "insbesondere die Nutzung der Fluchtwege und Notausgänge". Wer Aufgaben der Brandbekämpfung übernimmt, lernt die Bedienung der Feuerlöscheinrichtungen. Die ' + I205023 + ' nennt für alle Beschäftigten: die Brandgefahren und Brandschutzeinrichtungen im eigenen Arbeitsbereich und das Verhalten im Gefahrenfall mit Evakuierung, Flucht- und Rettungswegen und Sammelstelle. Mehr in ' + BS + '.',
     '<strong>Arbeitsmittel</strong> (' + B12 + '): Gefährdungen bei der Verwendung, auch durch die Arbeitsumgebung, Schutzmaßnahmen und Verhaltensregeln, Maßnahmen bei Betriebsstörungen, Unfällen und zur Ersten Hilfe. Dazu die schriftliche Betriebsanweisung oder eine gleichwertige Gebrauchsanleitung des Herstellers; auf sie nehmen Sie bei jeder Wiederholung Bezug. Arbeitsmittel mit besonderen Gefährdungen dürfen nur beauftragte Beschäftigte verwenden (Absatz 3).',
     '<strong>Gefahrstoffe</strong> (' + G14 + '): mündlich anhand der Betriebsanweisung über alle Gefährdungen und Schutzmaßnahmen, mit einer allgemeinen arbeitsmedizinisch-toxikologischen Beratung, die auch über den Anspruch auf arbeitsmedizinische Vorsorge informiert. Die Beschäftigten brauchen Zugang zu den Sicherheitsdatenblättern. Mehr in ' + GB_GS + '.',
     '<strong>Biostoffe</strong> (' + BIO14 + '): mündlich anhand der aktuellen Betriebsanweisung, so, "dass bei den Beschäftigten ein Sicherheitsbewusstsein geschaffen wird", mit Hinweis auf die arbeitsmedizinische Vorsorge und einer allgemeinen arbeitsmedizinischen Beratung.',
     '<strong>Lärm und Vibrationen</strong> (' + L11 + '): ab den unteren Auslösewerten für Lärm beziehungsweise den Auslösewerten für Vibrationen, mit acht Mindestinhalten, darunter Art der Gefährdung, Messergebnisse, Gehörschutz, Anspruch auf Vorsorge und wie man Gesundheitsschäden erkennt und meldet.',
     '<strong>Lasten</strong> (' + LH4 + '): körperliche Eignung berücksichtigen und, "soweit dies möglich ist", genaue Angaben zur sachgemäßen Handhabung und zu den Gefahren bei unsachgemäßer Ausführung.',
     '<strong>Leitern und Tritte</strong> (' + I208016 + '): in der Regel Hinweise zur bestimmungsgemäßen Verwendung, bauartspezifische Hinweise und Hinweise auf zusätzliche Gefährdungen wie Verkehr, Witterung oder elektrische Anlagen. Mehr in ' + LT + '.',
     '<strong>Pflichten der Beschäftigten</strong> (' + A15 + ' und ' + A16 + '): nach Unterweisung und Weisung für die eigene Sicherheit sorgen, Arbeitsmittel und Schutzausrüstung bestimmungsgemäß verwenden, Gefahren und Defekte an Schutzsystemen unverzüglich melden. Sagen Sie also immer auch, wem man was meldet.']),
    p('Außerdem sind den Versicherten "die für ihren Arbeitsbereich oder für ihre Tätigkeit relevanten Inhalte" der Unfallverhütungsvorschriften und des staatlichen Regelwerks "in verständlicher Weise zu vermitteln" (DGUV Vorschrift 1, § 4 Absatz 2). Gesetzestexte aushändigen müssen Sie nicht, den Inhalt erklären schon.',
      q(S6 + '; ' + B12 + '; ' + G14 + '; ' + BIO14 + '; ' + L11 + '; ' + LH4 + '; ' + A15 + '; ' + A16 + '; ' + V1 + '; ' + I205023 + '; ' + I208016))),
  ('Wie Sie unterweisen: Arbeitszeit, Sprache, Ort', ul([
    '<strong>Während der Arbeitszeit.</strong> So steht es in § 12 Absatz 1 Satz 1 ArbSchG. Eine Unterweisung in der unbezahlten Pause oder nach Feierabend erfüllt das nicht. Die Kosten dürfen Sie nicht den Beschäftigten auferlegen (' + A3 + ', Absatz 3).',
    '<strong>Verständlich.</strong> "In einer für die Beschäftigten verständlichen Form und Sprache" verlangen ArbStättV, BetrSichV, GefStoffV, BioStoffV und LärmVibrationsArbSchV. Die ' + I205001 + ' sagt zu Betriebsanweisungen: verständliche Sprache, "jedoch nicht zwangsläufig in deren Muttersprache". Versteht jemand kaum Deutsch, brauchen Sie einen Weg, der ankommt: Bilder, Vorführen, eine Kollegin, die übersetzt. Entscheidend ist, dass die Person es verstanden hat.',
    '<strong>Mündlich bei Gefahrstoffen und Biostoffen.</strong> ' + G14 + ', Absatz 2 und ' + BIO14 + ', Absatz 2 schreiben die mündliche Unterweisung vor. Ein Aushang oder ein verteiltes Blatt allein genügt dort nicht.',
    '<strong>Arbeitsplatzbezogen.</strong> Das Wort steht in § 14 GefStoffV und § 14 BioStoffV, "tätigkeitsbezogen" in § 12 BetrSichV. An der Maschine, im Fahrzeug oder im Lager zeigen Sie mehr als am Besprechungstisch. Ein Raum außerhalb ist nicht verboten, der Inhalt muss aber den Arbeitsplatz treffen.',
    '<strong>Elektronische Lernprogramme.</strong> Ob ein Online-Kurs die allgemeine Unterweisung ersetzen kann, regelt keiner der Texte, die wir gelesen haben. Sicher ist nur: Bei Gefahrstoffen und Biostoffen ist mündlich vorgeschrieben. Die einschlägige DGUV Information 211-005 ist derzeit nicht erhältlich.',
    '<strong>Verständnis prüfen.</strong> Vorgeschrieben ist es in den gelesenen Texten nicht, aber sinnvoll: Stellen Sie am Ende zwei, drei Fragen und vermerken Sie das im Nachweis.']),
    p(q(A12 + '; ' + A3 + '; ' + S6 + '; ' + B12 + '; ' + G14 + '; ' + BIO14 + '; ' + L11 + '; ' + I205001 + '; ' + I211005))),
  ('Was in den Nachweis gehört', p(
    '<strong>Was die Texte verlangen:</strong>'),
    ul([
     '<strong>DGUV Vorschrift 1, § 4 Absatz 1:</strong> "sie muss dokumentiert werden". Wie, steht dort nicht.',
     '<strong>' + B12 + ', Absatz 1 Satz 4:</strong> "Das Datum einer jeden Unterweisung und die Namen der Unterwiesenen hat er schriftlich festzuhalten."',
     '<strong>' + G14 + ', Absatz 2 Satz 7:</strong> "Inhalt und Zeitpunkt der Unterweisung sind schriftlich festzuhalten und von den Unterwiesenen durch Unterschrift zu bestätigen." Ebenso ' + BIO14 + ', Absatz 3.',
     '<strong>ArbSchG und ArbStättV</strong> schreiben selbst keine Dokumentation vor. Über die DGUV Vorschrift 1 und schon aus Beweisgründen sollten Sie trotzdem jede Unterweisung festhalten.']),
    p('<strong>Sinnvolle Mindestangaben</strong>, aus diesen Vorschriften zusammengesetzt:'),
    ol(['Datum, Beginn und Ende', 'Anlass: Erstunterweisung, Wiederholung, neues Arbeitsmittel, Änderung, Unfall', 'Themen und Inhalt, so konkret, dass ein Dritter erkennt, was besprochen wurde', 'bei Gefahrstoffen und Biostoffen die besprochenen Betriebsanweisungen', 'Name der unterweisenden Person', 'Namen der Unterwiesenen mit Unterschrift']),
    p(q(V1 + '; ' + B12 + '; ' + G14 + '; ' + BIO14))),
  ('Ein durchgerechnetes Beispiel: Haustechnikbetrieb mit neun Beschäftigten', p(
    '<strong>Dieses Beispiel ist erfunden.</strong> Betrieb, Minuten und Termine sind Annahmen. Alle Summen haben wir mit einem Skript nachgerechnet.',
    'Die "Haustechnik Muster" macht Elektro und Sanitär: acht erwachsene Beschäftigte und ein Auszubildender, der am 1. September 2026 mit 16 Jahren anfängt und erst im Mai 2028 volljährig wird. Gearbeitet wird in der Werkstatt, im Fahrzeug und beim Kunden. Die Inhaberin plant pro Person und Termin vier Module:'),
    ol(['Allgemein: Arbeitsplatz, Notfall, Brandschutz, Erste Hilfe, 45 Minuten (§ 12 ArbSchG, § 6 ArbStättV, DGUV Vorschrift 1 § 4)',
        'Leitern und Tritte, 20 Minuten (§ 12 BetrSichV, DGUV Information 208-016)',
        'Gefahrstoffe (Flussmittel, Reiniger, Kleber) mündlich anhand der Betriebsanweisungen, 30 Minuten (§ 14 GefStoffV)',
        'Elektrische Gefahren und Arbeitsmittel, 30 Minuten (§ 12 BetrSichV)']),
    p('<strong>Zeit pro Termin:</strong> 45 + 20 + 30 + 30 = 125 Minuten, also gut 2 Stunden.',
      '<strong>Zeit pro Jahr:</strong> acht Erwachsene je einmal, 8 × 125 = 1.000 Minuten (16,7 Stunden). Der Auszubildende halbjährlich, also zweimal, 2 × 125 = 250 Minuten (4,2 Stunden). Zusammen 1.250 Minuten oder 20,8 Stunden bezahlte Arbeitszeit im Jahr.',
      '<strong>Termine.</strong> Der Auszubildende wird am 1. September 2026 vor Arbeitsbeginn unterwiesen, seine nächste Unterweisung ist spätestens am 1. März 2027 fällig. Die Erwachsenen hatten ihre letzte am 12. März 2026, also spätestens am 12. März 2027. Die Inhaberin legt einen Haupttermin für alle neun auf den 25. Februar 2027; er liegt vor beiden Stichtagen. Für den Auszubildenden folgt ein zweiter Termin spätestens am 25. August 2027. Der nächste Haupttermin ist spätestens am 25. Februar 2028.',
      '<strong>Nachweis.</strong> Pro Termin eine Liste mit Datum, Themen, Betriebsanweisungen und Unterschriften: neun Zeilen im Februar, eine im August, zusammen 9 + 1 = 10 Unterschriften im Jahr. Wer jedes Modul einzeln unterschreiben lässt, kommt auf 4 × 10 = 40. Beides ist in Ordnung, solange Datum, Inhalt und Namen erkennbar sind.',
      '<strong>Außer der Reihe.</strong> Im Mai kommt ein neuer Kernbohrer mit Wasserabsaugung. Vor dem ersten Einsatz legt die Inhaberin die Betriebsanweisung oder die gleichwertige Herstelleranleitung bereit (§ 12 Absatz 2 BetrSichV) und unterweist die beiden Monteure, die ihn verwenden (§ 12 Absatz 1 Satz 2 BetrSichV). Der Termin kommt zu den übrigen hinzu und bekommt seine eigene Zeile im Nachweis.')),
  ('Wer unterweisen darf', ul([
    '<strong>Der Arbeitgeber selbst</strong> oder eine Person, die er beauftragt. Nach ' + A13 + ', Absatz 2 kann er "zuverlässige und fachkundige Personen schriftlich damit beauftragen", Aufgaben nach dem Arbeitsschutzgesetz in eigener Verantwortung wahrzunehmen. Die Meisterin oder der Vorarbeiter darf also unterweisen, wenn die Beauftragung schriftlich vorliegt.',
    '<strong>Fachkundig</strong> definiert § 13 ArbSchG nicht näher, und eine eigene Prüfung oder einen Schein für Unterweisende verlangen die gelesenen Texte nicht. Praktisch sollte die Person den Arbeitsplatz, die Gefährdungen und die Schutzmaßnahmen kennen, über die sie spricht.',
    '<strong>Fachkraft für Arbeitssicherheit und Betriebsarzt</strong> beraten und können mitwirken. Bei Jugendlichen beteiligt der Arbeitgeber sie an Planung, Durchführung und Überwachung (' + J29 + ', Absatz 3). Bei Gefahrstoffen ist die arbeitsmedizinisch-toxikologische Beratung, falls erforderlich, unter Beteiligung der Ärztin oder des Arztes nach der Verordnung zur arbeitsmedizinischen Vorsorge durchzuführen (§ 14 Absatz 2 GefStoffV).',
    '<strong>Die Verantwortung bleibt beim Arbeitgeber.</strong> Er steht weiter an erster Stelle in § 13 Absatz 1 ArbSchG.']),
    p(q(A13 + '; ' + J29 + '; ' + G14))),
  ('Kleinbetriebe', ul([
    '<strong>Keine Untergrenze.</strong> § 12 ArbSchG, § 6 ArbStättV, § 12 BetrSichV und § 14 GefStoffV gelten ab der ersten beschäftigten Person, auch für die Minijobberin im Laden.',
    '<strong>Ein einfacher Jahreskalender reicht:</strong> ein Haupttermin im Jahr, ein Termin bei jeder Neueinstellung, einer bei jedem neuen Arbeitsmittel, bei Jugendlichen alle sechs Monate.',
    '<strong>Beratung.</strong> Auch kleine Betriebe müssen Betriebsärzte und Fachkräfte für Arbeitssicherheit bestellen (' + ASIG + '). Fragen Sie dort und bei Ihrer Berufsgenossenschaft nach Unterweisungshilfen für Ihre Branche; viele bieten Material an.',
    '<strong>Ein Blatt genügt.</strong> Für fünf Beschäftigte ist der Nachweis eine Seite pro Termin. Wichtig ist, dass Themen und Unterschriften darauf stehen.']),
    p(q(A12 + '; ' + S6 + '; ' + B12 + '; ' + G14 + '; ' + ASIG))),
  ('Wer kontrolliert', ul([
    '<strong>Die Arbeitsschutzbehörde Ihres Landes</strong>, je nach Land etwa Gewerbeaufsicht oder Amt für Arbeitsschutz. Die Überwachung ist staatliche Aufgabe (' + A21 + ', Absatz 1); ab 2026 müssen die Länder jedes Jahr mindestens 5 Prozent der Betriebe besichtigen (Absatz 1a). Die Behörde darf Auskünfte und Unterlagen verlangen und zu den Betriebs- und Arbeitszeiten die Betriebsräume betreten (' + A22 + ', Absatz 1 und 2).',
    '<strong>Die Berufsgenossenschaft oder Unfallkasse</strong> überwacht die Maßnahmen zur Verhütung von Arbeitsunfällen und berät (' + SGB17 + ').',
    '<strong>Was gefragt werden kann</strong> (aus den Pflichten abgeleitet, keine amtliche Prüfliste): Wurde jede Person vor der ersten Arbeit unterwiesen? Gibt es einen Nachweis mit Datum, Inhalt und Unterschrift? Liegt die letzte Unterweisung höchstens zwölf Monate zurück, bei Jugendlichen sechs? Passt der Inhalt zur Gefährdungsbeurteilung? Gibt es die Betriebsanweisungen, und sind sie zugänglich? Wurde nach einer neuen Maschine oder einem Unfall außer der Reihe unterwiesen? Sind Leiharbeitskräfte unterwiesen?']),
    p(q(A21 + '; ' + A22 + '; ' + SGB17))),
  ('Bußgelder und Strafen', p(
    '§ 12 ArbSchG hat keine eigene Bußgeldvorschrift. Bußgeldbewehrt sind einzelne Pflichten aus den Verordnungen, und zwar nur die, die dort ausdrücklich genannt sind. Die Texte nennen Höchstbeträge, keine festen Sätze:'),
    ul([
     '<strong>Arbeitsmittel:</strong> ' + B22 + ', Absatz 1 Nummer 25 bis 27 (Information nicht gegeben, Beschäftigte entgegen § 12 Absatz 1 Satz 2 nicht, nicht richtig, nicht vollständig oder nicht rechtzeitig unterwiesen, Betriebsanweisung fehlt). Rahmen bis 5.000 Euro (' + A25 + ', Absatz 2). Nummer 26 betrifft die Unterweisung vor Aufnahme der Verwendung; die jährliche Wiederholung und die schriftliche Aufzeichnung stehen in § 22 nicht als eigener Tatbestand.',
     '<strong>Arbeitsstätte:</strong> ' + S9 + ', Absatz 1 Nummer 9, wer nicht sicherstellt, dass die Beschäftigten "vor Aufnahme der Tätigkeit unterwiesen werden". Bis 5.000 Euro. Für die jährliche Wiederholung nennt § 9 keinen Tatbestand.',
     '<strong>Gefahrstoffe:</strong> ' + G22 + ', Absatz 1 Nummer 24 (Betriebsanweisung nicht zugänglich gemacht) und Nummer 25 (mündliche Unterweisung nicht sichergestellt). § 22 verweist auf § 26 Absatz 1 Nummer 8 Buchstabe b des Chemikaliengesetzes; dafür nennt ' + C26 + ', Absatz 3 eine Geldbuße bis zu 50.000 Euro. Bei Fahrlässigkeit höchstens die Hälfte, also bis 25.000 Euro (' + OW17 + ', Absatz 2). Jahresfrist und Unterschrift sind dort nicht als eigener Tatbestand genannt.',
     '<strong>Biostoffe:</strong> ' + BIO20 + ', Absatz 1 Nummer 22 (Betriebsanweisung nicht erstellt) und 23 (Unterweisung nicht sichergestellt). Bis 5.000 Euro.',
     '<strong>Lärm und Vibrationen:</strong> ' + L16 + ', Absatz 1 Nummer 11. Bis 5.000 Euro.',
     '<strong>Jugendliche:</strong> ' + J59 + ', Absatz 1 Nummer 3, wer einen Jugendlichen "über Gefahren nicht, nicht richtig oder nicht rechtzeitig unterweist". Bis 5.000 Euro (Absatz 3).',
     '<strong>Behördliche Anordnung:</strong> Die Behörde kann im Einzelfall anordnen, was zu tun ist (§ 22 Absatz 3 ArbSchG), auch eine Unterweisung. Wer einer vollziehbaren Anordnung nicht folgt, riskiert bis 30.000 Euro (§ 25 Absatz 1 Nummer 2 Buchstabe a, Absatz 2 ArbSchG).',
     '<strong>DGUV Vorschrift 1:</strong> § 32 der Muster-Fassung zählt die bußgeldbewehrten Paragraphen auf (unter anderem § 2 Absatz 5, § 12 Absatz 2, § 24 Absatz 6). § 4, die Unterweisung, steht nicht in dieser Liste. Prüfen Sie die Fassung Ihrer Berufsgenossenschaft. Für die dort genannten Verstöße gilt ein Rahmen bis 10.000 Euro (' + SGB209 + ', Absatz 3).',
     '<strong>Strafe:</strong> Wer durch eine vorsätzliche Handlung nach den genannten Verordnungen zum Arbeitsschutzgesetz Leben oder Gesundheit eines Beschäftigten gefährdet, macht sich strafbar, mit Freiheitsstrafe bis zu einem Jahr oder Geldstrafe (' + A26 + ' Nummer 2, über ' + B23 + ', Absatz 1, § 9 Absatz 2 ArbStättV und § 16 Absatz 2 LärmVibrationsArbSchV).']),
    p(q(B22 + '; ' + B23 + '; ' + S9 + '; ' + G22 + '; ' + C26 + '; ' + OW17 + '; ' + BIO20 + '; ' + L16 + '; ' + J59 + '; ' + A25 + '; ' + A26 + '; ' + V1 + '; ' + SGB209))),
  ('Aufbewahrung', ul([
    '<strong>Eine gesetzliche Frist</strong> für Unterweisungsnachweise haben wir in keiner der gelesenen Vorschriften gefunden.',
    '<strong>Das Muster in der ' + I205001 + '</strong> (Abbildung 24, Unterweisung zu Gefahrstoffen) trägt den Satz "Dieser Nachweis der Unterweisung ist mindestens 2 Jahre aufzubewahren." Das ist ein Hinweis auf einem Muster, keine Vorschrift.',
    '<strong>Unsere Empfehlung:</strong> mindestens so lange, wie Sie für jede Person den lückenlosen Jahresrhythmus belegen wollen, und länger, wenn es um Gefahrstoffe, Biostoffe oder einen Unfall geht. Ein Nachweis, den man nicht mehr hat, beweist nichts.',
    '<strong>Nicht verwechseln:</strong> Die Erste-Hilfe-Dokumentation ist fünf Jahre verfügbar zu halten (DGUV Vorschrift 1, § 24 Absatz 6); das ist eine andere Pflicht.']),
    p(q(I205001 + '; ' + V1))),
  ('Häufige Fehler', ol([
    '<strong>Nur Unterschriften, kein Inhalt.</strong> Eine Liste ohne Thema belegt nicht, worüber unterwiesen wurde. GefStoffV und BioStoffV verlangen den Inhalt ausdrücklich.',
    '<strong>Jahresfrist verpasst.</strong> Die letzte Unterweisung liegt 14 Monate zurück. Tragen Sie den nächsten Termin ein, sobald der letzte vorbei ist.',
    '<strong>Jugendliche nur einmal im Jahr.</strong> Für sie gilt halbjährlich.',
    '<strong>Neues Gerät, keine Unterweisung.</strong> Sie gehört vor die erste Verwendung, nicht in die zweite Woche.',
    '<strong>Betriebsanweisung nur im Büroordner.</strong> Gefahrstoff-Betriebsanweisungen müssen den Beschäftigten zugänglich gemacht werden (§ 14 Absatz 1 GefStoffV), dort, wo gearbeitet wird.',
    '<strong>Unterweisung nach Feierabend.</strong> Sie gehört in die Arbeitszeit.',
    '<strong>Aushang statt Gespräch bei Gefahrstoffen.</strong> Mündlich ist vorgeschrieben.',
    '<strong>Dieselbe Folie für alle.</strong> Büro, Werkstatt und Baustelle haben verschiedene Gefährdungen.',
    '<strong>"Erst mal einarbeiten", unterwiesen wird später.</strong> Die Unterweisung kommt vor der ersten Arbeit.',
    '<strong>Aushilfen und Leiharbeitskräfte vergessen.</strong> Aushilfen sind Beschäftigte, Leiharbeitskräfte unterweist der Entleiher.',
    '<strong>Keine schriftliche Beauftragung</strong> der Meisterin, die unterweist (§ 13 Absatz 2 ArbSchG).',
    '<strong>Unverständliche Sprache.</strong> Ein Text, den die Person nicht lesen kann, ist keine Unterweisung.']),
    p(q(G14 + '; ' + BIO14 + '; ' + A12 + '; ' + A13 + '; ' + J29))),
  ('Form und Vorlage', p(
    '<strong>Die Form ist frei.</strong> Keine der gelesenen Vorschriften schreibt ein Formular vor. Papierliste, Tabelle oder Software sind möglich, solange die verlangten Angaben drinstehen (Datum, Namen, Inhalt, Unterschrift, wo verlangt) und Sie den Nachweis auf Verlangen vorlegen können. Die ' + I205001 + ' zeigt in Abbildung 24 ein Beispiel für einen Unterweisungsnachweis zu Gefahrstoffen; es ist ein Beispiel, kein Pflichtformular.',
    '<strong>Eine Vorlage zum Übernehmen:</strong>'),
    ol(['Betrieb, Standort, Arbeitsbereich', 'Datum, Beginn und Ende', 'Anlass: Erstunterweisung, Wiederholung (jährlich, bei Jugendlichen halbjährlich), Änderung im Aufgabenbereich, neues Arbeitsmittel, neue Technologie, Unfall oder Beinahe-Unfall',
        'Themen: Arbeitsplatz, Notfall und Erste Hilfe, Brandschutz und Fluchtwege, Arbeitsmittel, Gefahrstoffe, Biostoffe, Lärm und Vibrationen, Lasten, Leitern und Tritte, Sonstiges',
        'Bezug zur Gefährdungsbeurteilung (Dokument, Stand)', 'Besprochene Betriebsanweisungen (Titel, Datum)', 'Arbeitsmedizinische Beratung bei Gefahrstoffen oder Biostoffen erfolgt',
        'Unterweisende Person und Datum der schriftlichen Beauftragung', 'Form: mündlich, am Arbeitsplatz, Vorführung, Sprache und Verständnishilfe', 'Verständnis geprüft, wie',
        'Teilnehmende: Name, Funktion, unter 18 ja oder nein, Leiharbeit ja oder nein, Unterschrift', 'Abwesende und Nachholtermin', 'Nächster Termin spätestens', 'Abgeleitete Maßnahmen: was, wer, bis wann']),
    p(q(I205001 + '; ' + B12 + '; ' + G14))),
  ('Die Checkliste für den Rundgang', p('Mit diesen Fragen prüfen Sie regelmäßig, zum Beispiel einmal im Quartal, ob Ihre Unterweisungen auf Stand sind, am besten beim Gang durch Werkstatt, Lager und Fahrzeuge. Bei jeder Ja/Nein-Frage ist Ja die gute Antwort. Wählen Sie N/A, wenn eine Frage für Sie nicht gilt.'),
    p('<strong>Grundlagen</strong>'),
    ol(['Welcher Standort oder Bereich wird geprüft?', 'Gibt es für jede beschäftigte Person einen Nachweis der Erstunterweisung vor dem ersten Arbeitstag?', 'Liegt bei allen Erwachsenen die letzte Unterweisung höchstens zwölf Monate zurück?', 'Liegt bei allen Jugendlichen unter 18 die letzte Unterweisung höchstens sechs Monate zurück?', 'Sind Aushilfen, Auszubildende und Leiharbeitskräfte erfasst?'], 1),
    p('<strong>Inhalt</strong>'),
    ol(['Passt der Inhalt der letzten Unterweisung zur aktuellen Gefährdungsbeurteilung?', 'Wurden Notfall, Erste Hilfe, Brandschutz und Fluchtwege behandelt?', 'Gibt es für die verwendeten Arbeitsmittel Betriebsanweisungen oder gleichwertige Herstelleranleitungen?', 'Gibt es für jeden verwendeten Gefahrstoff eine Betriebsanweisung, die am Arbeitsplatz zugänglich ist?', 'Wurde zu Gefahrstoffen mündlich unterwiesen, mit arbeitsmedizinisch-toxikologischer Beratung?', 'Foto der Betriebsanweisung am Arbeitsplatz'], 6),
    p('<strong>Anlässe</strong>'),
    ol(['Wurde vor jedem neuen Arbeitsmittel seit der letzten Unterweisung unterwiesen?', 'Wurde nach Unfällen oder Beinahe-Unfällen seit der letzten Unterweisung außer der Reihe unterwiesen?', 'Wurde bei geänderten Aufgaben oder Abläufen neu unterwiesen?'], 12),
    p('<strong>Nachweis und Organisation</strong>'),
    ol(['Stehen auf jedem Nachweis Datum, Themen, unterweisende Person und Unterschriften?', 'Liegt für jede Person, die im Auftrag unterweist, eine schriftliche Beauftragung vor?', 'Fand die Unterweisung während der Arbeitszeit statt?', 'Wurde in einer Sprache unterwiesen, die alle verstehen?', 'Steht der nächste Termin für jede Person im Kalender?', 'Foto des letzten Unterweisungsnachweises', 'Was ist nach diesem Rundgang noch zu erledigen, von wem und bis wann?'], 15),
    p(q(A12 + '; ' + A13 + '; ' + S6 + '; ' + B12 + '; ' + G14 + '; ' + J29))),
  ('Verwandte Regeln', ul([
    '<strong>Gefährdungsbeurteilung</strong> (§ 5 und § 6 ArbSchG): Aus ihr kommt der Inhalt jeder Unterweisung. Ausführlich in ' + GB + '.',
    '<strong>Gefahrstoffe und Sicherheitsdatenblatt</strong> (§ 6 und § 14 GefStoffV): Grundlage der Betriebsanweisung, siehe ' + GB_GS + ' und den Leitfaden zum ' + gl('gefahrstoffverzeichnis', 'Gefahrstoffverzeichnis') + '.',
    '<strong>Prüfung von Arbeitsmitteln</strong> (§ 14 BetrSichV): Prüfergebnisse und neue Geräte fließen in die Unterweisung ein, siehe ' + AM + '.',
    '<strong>Erste Hilfe</strong> (DGUV Vorschrift 1, § 24): Aushänge, Ersthelfer, Dokumentation, siehe ' + EH + '.',
    '<strong>Brandschutz</strong> (§ 6 Absatz 3 ArbStättV): Fluchtwege, Feuerlöscher, Brandschutzhelfer, siehe ' + BS + '.',
    '<strong>Leitern und Tritte</strong> (DGUV Information 208-016): eigene Unterweisungsinhalte, siehe ' + LT + '.',
    '<strong>Änderungen in Sicht:</strong> Laut ' + I211005 + ' werden die DGUV Vorschrift 1 und die DGUV Regel 100-001 überarbeitet; dabei werde "das Thema Unterweisungen in einigen Aspekten neu bzw. anders geregelt". Die Veröffentlichung ist für 2027 geplant. Bis dahin gilt die Fassung Ihrer Berufsgenossenschaft.']),
    p(q(G14 + '; ' + S6 + '; ' + V1 + '; ' + I208016 + '; ' + I211005))),
  ('Den Rundgang mit dem Telefon und Quickler machen', p(
    'Lästig ist selten die Unterweisung selbst, sondern alles drumherum: wissen, wer wann fällig ist, sehen, wo eine Betriebsanweisung fehlt, und hinterher alles abtippen. Mit Quickler gehen Sie mit dem Telefon durch Werkstatt, Lager und Fahrzeuge und beantworten die Fragen der Checkliste per WhatsApp oder Telegram, als Sprachnachricht, Text oder Foto von Aushang, Betriebsanweisung oder Nachweis. Quickler schreibt daraus das Protokoll in Ihrem eigenen Format, als PDF oder Word. Mängel landen auf der Liste Zu erledigen, mit Foto.',
    'Was nicht gesagt wurde, erfindet Quickler nicht. Wer den Rundgang macht, braucht keine neue App. Jede Änderung, die Sie im Protokoll machen, steht auch in den Downloads.',
    'Die Unterweisung selbst halten Sie oder Ihre beauftragte Person, im Gespräch mit den Beschäftigten. Quickler ersetzt sie nicht und ersetzt auch nicht die Fachkraft für Arbeitssicherheit, die Sie berät.',
    PRICE)),
  ('Was Quickler nicht tut', p('Quickler unterweist niemanden, legt keine Inhalte oder Fristen fest und ersetzt weder die Gefährdungsbeurteilung noch die Fachkraft für Arbeitssicherheit oder den Betriebsarzt. Die Verantwortung für die Unterweisung bleibt bei Ihnen als Arbeitgeber. Quickler erspart Ihnen, aufzuschreiben, was Sie beim Rundgang schon gesagt und fotografiert haben, und zeigt Ihnen, was noch zu erledigen ist.')),
 ],
 faq=[
  ('Wie oft muss ich meine Beschäftigten unterweisen?', 'Vor der ersten Arbeit, bei Anlässen wie einem neuen Arbeitsmittel und danach mindestens einmal jährlich. Das Arbeitsschutzgesetz sagt nur "erforderlichenfalls regelmäßig"; die Jahresfrist steht in DGUV Vorschrift 1 § 4, § 6 Absatz 4 ArbStättV, § 12 Absatz 1 BetrSichV und § 14 Absatz 2 GefStoffV.'),
  ('Gilt das auch, wenn ich nur eine Angestellte habe?', 'Ja. § 12 ArbSchG, § 6 ArbStättV, § 12 BetrSichV und § 14 GefStoffV nennen keine Mindestzahl. Arbeitgeber ist, wer mindestens eine beschäftigte Person hat (§ 2 Absatz 3 ArbSchG).'),
  ('Muss ich als Soloselbstständiger jemanden unterweisen?', 'Nach § 12 ArbSchG nicht, denn ohne Beschäftigte sind Sie kein Arbeitgeber im Sinne von § 2 Absatz 3. Sobald Sie eine Aushilfe oder einen Auszubildenden haben, gilt die Pflicht.'),
  ('Muss die Unterweisung dokumentiert werden?', 'Ja. Die DGUV Vorschrift 1 sagt in § 4 Absatz 1 "sie muss dokumentiert werden". Bei Arbeitsmitteln verlangt § 12 BetrSichV Datum und Namen schriftlich, bei Gefahrstoffen und Biostoffen verlangen § 14 GefStoffV und § 14 BioStoffV Inhalt, Zeitpunkt und Unterschrift.'),
  ('Gibt es ein vorgeschriebenes Formular?', 'Nein. Eine Liste mit Datum, Themen, unterweisender Person, Namen und Unterschriften genügt, solange die verlangten Angaben drinstehen. Die DGUV Information 205-001 zeigt ein Beispiel (Abbildung 24).'),
  ('Wie lange muss ich die Nachweise aufbewahren?', 'Eine gesetzliche Frist haben wir in den gelesenen Vorschriften nicht gefunden. Das Muster in der DGUV Information 205-001 nennt "mindestens 2 Jahre"; das ist ein Hinweis, keine Vorschrift. Bewahren Sie die Nachweise so lange auf, wie Sie den Jahresrhythmus jeder Person belegen wollen, besser länger.'),
  ('Darf die Unterweisung außerhalb der Arbeitszeit stattfinden?', 'Nein. § 12 Absatz 1 Satz 1 ArbSchG sagt "während ihrer Arbeitszeit", und die Kosten dürfen Sie nicht den Beschäftigten auferlegen (§ 3 Absatz 3 ArbSchG).'),
  ('Wer darf unterweisen?', 'Der Arbeitgeber oder eine zuverlässige und fachkundige Person, die er schriftlich beauftragt hat (§ 13 Absatz 2 ArbSchG), etwa die Meisterin. Die Verantwortung bleibt beim Arbeitgeber.'),
  ('Reicht ein Online-Kurs?', 'Das regelt keiner der Texte, die wir gelesen haben, für die allgemeine Unterweisung. Bei Gefahrstoffen und Biostoffen ist die Unterweisung mündlich vorgeschrieben (§ 14 Absatz 2 GefStoffV, § 14 Absatz 2 BioStoffV); ein Online-Kurs allein genügt dort nicht.'),
  ('Was gilt für Jugendliche?', 'Unterweisung vor Beginn der Beschäftigung, bei wesentlichen Änderungen und vor der ersten Arbeit an Maschinen, gefährlichen Arbeitsstellen oder mit gesundheitsgefährdenden Stoffen, und eine Wiederholung "mindestens aber halbjährlich" (§ 29 JArbSchG). Ein Versäumnis kann bis 5.000 Euro kosten (§ 59 Absatz 1 Nummer 3 und Absatz 3 JArbSchG).'),
  ('Müssen Auszubildende unterwiesen werden?', 'Ja. Sie sind Beschäftigte (§ 2 Absatz 2 Nummer 2 ArbSchG). Sind sie unter 18, gilt zusätzlich die Halbjahresfrist aus § 29 JArbSchG.'),
  ('Wer unterweist Leiharbeitskräfte?', 'Der Entleiher, also der Betrieb, in dem sie arbeiten, unter Berücksichtigung ihrer Qualifikation und Erfahrung (§ 12 Absatz 2 ArbSchG, DGUV Vorschrift 1 § 4 Absatz 1).'),
  ('In welcher Sprache muss ich unterweisen?', 'In einer Form und Sprache, die die Beschäftigten verstehen (§ 6 ArbStättV, § 12 BetrSichV, § 14 GefStoffV). Die DGUV Information 205-001 sagt zu Betriebsanweisungen: verständlich, "jedoch nicht zwangsläufig in deren Muttersprache".'),
  ('Was gehört in die Unterweisung zu Gefahrstoffen?', 'Mündlich anhand der schriftlichen Betriebsanweisung: welche Gefahrstoffe vorkommen, welche Gefährdungen und Schutzmaßnahmen gelten, Hygiene, Schutzausrüstung, Verhalten bei Störungen und Unfällen, dazu eine allgemeine arbeitsmedizinisch-toxikologische Beratung. Vor Aufnahme der Beschäftigung und danach mindestens jährlich, mit Unterschrift (§ 14 GefStoffV).'),
  ('Muss ich bei einem neuen Werkzeug neu unterweisen?', 'Ja, vor der ersten Verwendung (§ 12 Absatz 1 Satz 3 ArbSchG, § 12 Absatz 1 Satz 2 BetrSichV). Die Betriebsanweisung oder eine gleichwertige Herstelleranleitung muss schon vorher bereitliegen (§ 12 Absatz 2 BetrSichV).'),
  ('Wie oft muss zum Brandschutz unterwiesen werden?', 'Mindestens einmal jährlich für alle, als Teil der Unterweisung nach § 6 Absatz 3 und 4 ArbStättV; die DGUV Information 205-023 sagt dasselbe und verlangt die Dokumentation. Brandschutzhelfer werden zusätzlich ausgebildet.'),
  ('Muss die Unterweisung am Arbeitsplatz stattfinden?', 'Sie muss arbeitsplatzbezogen sein (§ 14 GefStoffV, § 14 BioStoffV) beziehungsweise tätigkeitsbezogen (§ 12 BetrSichV). Ein Besprechungsraum ist nicht verboten, aber der Inhalt muss den Arbeitsplatz treffen, und Vorführen an der Maschine wirkt besser.'),
  ('Was kostet es, wenn ich nicht unterweise?', 'Je nach Vorschrift bis 5.000 Euro (BetrSichV, ArbStättV vor der ersten Arbeit, BioStoffV, LärmVibrationsArbSchV, JArbSchG) oder bis 50.000 Euro bei Gefahrstoffen (§ 22 Absatz 1 Nummer 24 und 25 GefStoffV mit § 26 Absatz 3 ChemG), bei Fahrlässigkeit bis 25.000 Euro. Wer einer behördlichen Anordnung nicht folgt, riskiert bis 30.000 Euro.'),
  ('Ist auch die verpasste jährliche Wiederholung bußgeldbewehrt?', 'In den Verordnungen meist nicht als eigener Tatbestand: § 9 ArbStättV, § 22 BetrSichV und § 22 GefStoffV nennen die Unterweisung vor der ersten Arbeit beziehungsweise die mündliche Unterweisung, nicht die Jahresfrist. Die Pflicht gilt trotzdem, die Behörde kann sie anordnen, und bei Jugendlichen erfasst § 59 JArbSchG auch die nicht rechtzeitige Unterweisung nach § 29, zu dem die Halbjahresfrist gehört.'),
  ('Steht die Unterweisung in der Bußgeldliste der DGUV Vorschrift 1?', 'In der Muster-Fassung nicht: § 32 nennt unter anderem § 2 Absatz 5, § 12 Absatz 2, § 24 Absatz 6 und § 25 Absatz 1, aber nicht § 4. Maßgeblich ist die Fassung Ihrer Berufsgenossenschaft oder Unfallkasse.'),
  ('Können sich Beschäftigte weigern, an der Unterweisung teilzunehmen?', 'Sie sind verpflichtet, gemäß der Unterweisung und Weisung des Arbeitgebers für ihre Sicherheit zu sorgen (§ 15 Absatz 1 ArbSchG). Welche arbeitsrechtlichen Folgen eine Weigerung hat, regeln die hier gelesenen Texte nicht.'),
  ('Muss ich über arbeitsmedizinische Vorsorge informieren?', 'Bei Gefahrstoffen, Biostoffen sowie Lärm und Vibrationen ja, im Rahmen der Unterweisung (§ 14 Absatz 2 GefStoffV, § 14 Absatz 2 BioStoffV, § 11 Absatz 2 LärmVibrationsArbSchV).'),
  ('Ändert sich bald etwas?', 'Laut DGUV werden die DGUV Vorschrift 1 und die DGUV Regel 100-001 überarbeitet, und das Thema Unterweisung soll "in einigen Aspekten neu bzw. anders" geregelt werden. Die Veröffentlichung ist für 2027 geplant. Bis dahin gelten die bisherigen Texte.'),
  ('Wer kontrolliert die Unterweisung?', 'Die Arbeitsschutzbehörde Ihres Landes (§ 21 und § 22 ArbSchG) und Ihre Berufsgenossenschaft oder Unfallkasse (§ 17 SGB VII). Beide können die Nachweise sehen wollen.'),
  ('Kann ich den Rundgang per WhatsApp oder Telegram machen?', 'Ja. Mit Quickler beantworten Sie die Fragen der Checkliste per Sprachnachricht, Text und Foto und bekommen das Protokoll in Ihrem eigenen Format als PDF oder Word. Die Unterweisung selbst halten weiterhin Sie oder Ihre beauftragte Person.'),
  ('Was kostet Quickler?', PRICE),
 ])

# Das Problem / So löst Quickler das (17 Dec 2026)
solve(GUIDE,
 ptitle='Wer wurde wann worüber unterwiesen, und wann ist die nächste Unterweisung dran?',
 ptext='Das Arbeitsschutzgesetz sagt nur, die Unterweisung müsse „erforderlichenfalls regelmäßig wiederholt werden“. Die DGUV Vorschrift 1 wird konkreter: Die Unterweisung „muss erforderlichenfalls wiederholt werden, mindestens aber einmal jährlich erfolgen; sie muss dokumentiert werden“ (§ 4 Absatz 1). Für Jugendliche gilt halbjährlich. Mit neuen Personen, Aushilfen und Leiharbeitskräften hat jeder ein eigenes Datum, und der Inhalt soll aus Ihrer Gefährdungsbeurteilung kommen.',
 stitle='Datum, Inhalt und Teilnehmende jeder Unterweisung festhalten',
 s1='Bauen Sie den Check aus Ihrem bisherigen Unterweisungsnachweis. Die Fragen: Datum, Thema und Inhalt (aus der Gefährdungsbeurteilung und den Betriebsanweisungen), wer unterwiesen hat, wer teilgenommen hat, Datum der nächsten Unterweisung.',
 s2='Senden Sie den Check an die Person, die unterweist, und lassen Sie ihn sich in dem Abstand wiederholen, den Sie wählen, zum Beispiel alle zwölf Monate, für Jugendliche unter 18 alle sechs.',
 s3='Die Person sagt per Sprachnachricht, worüber sie unterwiesen hat und wer dabei war, und schickt bei Bedarf ein Foto der Unterlage.',
 s4='Je Unterweisung stehen Datum, Inhalt und Namen der Teilnehmenden mit Absender und Zeit da. Auf der Protokollseite kann jedes Wort geändert werden, der Verlauf zeigt wer, was und wann. Wer fehlte, kann nach Ihrer Regel auf die Liste zu erledigen kommen.',
 s5='Teilen Sie den Link, den jeder ohne Login öffnen kann, oder laden Sie die Nachweise als Tabelle oder PDF herunter.',
 closing='Es unterweist niemanden, ersetzt keine Unterschrift, die eine Vorschrift verlangt, und spricht nicht für die Berufsgenossenschaft.',
)
