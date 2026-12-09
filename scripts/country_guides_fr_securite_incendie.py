# Guide français : registre de sécurité incendie, ERP et entreprise (9 Dec 2026).
# Sources lues le 9 déc. 2026 : Code du travail R4227-1, R4227-29, R4227-34, R4227-37 à R4227-39 (code.travail.gouv.fr), Service-Public Entreprendre F31684 (ERP).
from country_guides_fr_common import base, ct, gl, fl, il, ol, ul, p, a, tbl, PRICE, NOTLAW, SP_ERP

GUIDE = base('registre-securite-incendie-erp-entreprise',
 title='Registre de sécurité incendie : ERP, entreprise, contenu et exercices tous les six mois | Quickler',
 desc='Registre de sécurité incendie : ce que doit tenir l\'exploitant d\'un ERP (contenu, contrôles, commission de sécurité) et ce que le Code du travail exige dans une entreprise (consigne, exercices tous les six mois, registre), avec un tableau et 10 réponses.',
 h1='Registre de sécurité incendie : ce que doit tenir l\'exploitant d\'un ERP, et ce que le Code du travail demande à toute entreprise.',
 lede='Deux cas se confondent souvent sous le nom de « registre de sécurité ». Dans un établissement recevant du public (ERP), l\'exploitant tient un registre de sécurité qu\'il présente à la commission de sécurité. Dans une entreprise, le Code du travail impose une consigne incendie et des exercices au moins tous les six mois, consignés sur un registre à disposition de l\'inspection du travail. Voici les deux, avec les articles et les liens. ' + NOTLAW,
 take=[
  'Déterminez si vous êtes un ERP : un bâtiment où le public est admis, classé par catégorie (selon la capacité d\'accueil) et par type (selon l\'activité) : Service-Public Entreprendre.',
  'Si oui, tenez le registre de sécurité (papier ou numérique), mis à jour dès qu\'une information change, et présentez-le à la commission de sécurité.',
  'Dans tous les cas avec salariés, établissez et affichez une consigne de sécurité incendie (R4227-37 et R4227-38).',
  'Faites des essais et exercices au moins tous les six mois et consignez la date et les observations sur un registre (R4227-39).',
  'Conservez les procès-verbaux des vérifications des installations (électricité, éclairage, alarme, désenfumage, ascenseurs, extincteurs) à disposition de la commission.',
  'Notez chaque exercice et chaque vérification par message vocal : Quickler remplit la fiche et garde les photos des équipements.'],
 panels=[
  ('Deux registres à ne pas confondre', tbl(
    ['', 'ERP (établissement recevant du public)', 'Entreprise avec salariés (Code du travail)'],
    [['Qui', 'L\'exploitant', 'L\'employeur'],
     ['Nom courant', 'Registre de sécurité', 'Registre des exercices et essais'],
     ['Contenu', 'Personnel du service d\'incendie, consignes, évacuation, dates des contrôles, travaux', 'Date et observations des exercices et essais périodiques'],
     ['Fréquence', 'Mis à jour dès qu\'une information change', 'Exercices et essais au moins tous les six mois'],
     ['À qui le montrer', 'Commission consultative départementale de sécurité et d\'accessibilité (CCDSA)', 'Inspection du travail'],
     ['Texte', 'Code de la construction et de l\'habitation, art. R143-44 (selon Service-Public)', 'Code du travail, art. R4227-39']]),
   p('Un ERP qui emploie du personnel relève des deux : les dispositions plus contraignantes pour les ERP s\'ajoutent au chapitre du Code du travail (' + ct('R4227-1') + ').')),
  ('Le registre de sécurité d\'un ERP', p(
    'Selon ' + SP_ERP + ', l\'exploitant d\'un ERP a l\'obligation de tenir un registre de sécurité où figurent les informations indispensables au fonctionnement du service de sécurité :'),
   ul(['la liste du personnel chargé du service d\'incendie ;',
       'les consignes générales et particulières en cas d\'incendie ;',
       'les consignes d\'évacuation prenant en compte les différents types de handicap ;',
       'les dates des divers contrôles et vérifications, avec les observations auxquelles ils ont donné lieu ;',
       'les dates des travaux d\'aménagement et de transformation, leur nature, le nom des entrepreneurs et, s\'il y a lieu, de l\'architecte ou du technicien chargé de surveiller les travaux.']),
   p('Le registre peut être sur papier ou dématérialisé. Il est mis à jour dès que des informations changent et il est systématiquement présenté à la CCDSA lors d\'un contrôle. La même page cite l\'article R143-44 du Code de la construction et de l\'habitation pour le registre de sécurité et l\'arrêté du 25 juin 1980 pour le règlement de sécurité. Le classement en catégories (1 à 5) dépend de la capacité d\'accueil et les obligations varient selon la catégorie et le type : <strong>vérifiez votre classement auprès de la mairie ou du SDIS</strong>.')),
  ('Contrôles de l\'ERP', p(
    'D\'après la même page : la CCDSA contrôle les ERP en cours d\'exploitation tous les 3 ou 5 ans selon le type d\'activité et la catégorie ; les ERP de catégorie 5 sans locaux d\'hébergement ne sont pas soumis à la visite périodique de la CCDSA. L\'exploitant est tenu d\'assister à la visite ou de s\'y faire représenter par une personne qualifiée.',
    'Les installations et équipements (électricité, éclairage, alarme, désenfumage, ascenseurs, extincteurs) sont vérifiés régulièrement par des personnes ou organismes agréés ; leurs procès-verbaux sont tenus à la disposition des membres de la CCDSA et communiqués au maire. La périodicité relève du règlement de sécurité (arrêté du 25 juin 1980). Pour les extincteurs, le tableau des vérifications périodiques de la Ville de Strasbourg indique une vérification <strong>tous les ans</strong> par un technicien compétent ou un organisme agréé, au titre de l\'article MS 73 (' + a('https://www.strasbourg.eu/documents/976405/1555661/principales-verifications-periodiques.pdf/02bc0865-338d-59a1-6c41-1992d7fe50bf', 'principales vérifications périodiques') + '). Les périodicités des autres installations sont à lire dans le tableau du règlement à jour.')),
  ('Dans l\'entreprise : consigne, exercices, registre', p('Le Code du travail demande notamment :'),
   ul(['<strong>Consigne de sécurité incendie</strong>, établie et affichée de manière très apparente dans les établissements équipés d\'un système d\'alarme sonore : dans chaque local pour les locaux de plus de cinq personnes, ou dans chaque local ou dégagement desservant un groupe de locaux dans les autres cas (' + ct('R4227-37') + '). Elle indique le matériel d\'extinction et de secours, les personnes chargées de le mettre en action, de diriger l\'évacuation et d\'aviser les sapeurs-pompiers, les moyens d\'alerte, l\'adresse et le numéro du service de secours (' + ct('R4227-38') + ').',
       '<strong>Essais et exercices</strong> : la consigne prévoit des essais et visites périodiques du matériel et des exercices ; ils ont lieu <strong>au moins tous les six mois</strong>, et leur date et les observations sont consignées sur un registre tenu à la disposition de l\'inspection du travail (' + ct('R4227-39') + ').',
       '<strong>Alarme sonore</strong> dans les établissements où peuvent se trouver habituellement plus de cinquante personnes, ou où sont mises en œuvre des matières inflammables (' + ct('R4227-34') + ').',
       '<strong>Extincteurs</strong> en nombre suffisant et en bon état : au moins un extincteur portatif à eau pulvérisée de 6 litres pour 200 m² de plancher, et un appareil par niveau (' + ct('R4227-29') + ').'])),
  ('Le tableau du registre des exercices et vérifications', tbl(
    ['Date', 'Type', 'Résultat et observations', 'Qui', 'Suite'],
    [['jj/mm/aaaa', 'Exercice d\'évacuation', 'Temps d\'évacuation, anomalies', 'Responsable', 'Action et date'],
     ['jj/mm/aaaa', 'Essai de l\'alarme', 'Audible dans tous les locaux ?', 'Responsable', 'Réparation éventuelle'],
     ['jj/mm/aaaa', 'Visite du matériel (extincteurs, issues)', 'État, signalisation', 'Responsable', 'Remplacement éventuel'],
     ['jj/mm/aaaa', 'Vérification par un organisme', 'Référence du rapport', 'Organisme', 'Levée des observations'],
     ['jj/mm/aaaa', 'Travaux d\'aménagement (ERP)', 'Nature, entreprise', 'Exploitant', 'Mise à jour du registre']]),
   p('Seul l\'exercice au moins tous les six mois avec date et observations est prescrit pour l\'entreprise (R4227-39). Les colonnes ci-dessus sont un exemple.')),
  ('Tenir le registre avec Quickler, à la voix', p(
    'Un exercice ou une ronde de sécurité se note debout, dans les couloirs. Avec Quickler, la personne responsable répond aux questions de la fiche par WhatsApp ou Telegram, par message vocal ou photo : issue dégagée, extincteur en place, alarme audible, observation. Chaque réponse va à la bonne question et chaque photo aussi (' + fl('photos-placees-automatiquement-bonne-question', 'photos à la bonne question') + '). Les contrôles reviennent à la bonne date par rappel (' + fl('controles-programmes-envoi-immediat-rappels', 'contrôles programmés et rappels') + '), par exemple tous les six mois pour l\'exercice, et la fiche se télécharge pour votre registre.',
    'Vous gagnez la ressaisie et la chasse aux dates oubliées. Quickler ne décide pas de la conformité de votre établissement.',
    PRICE)),
 ],
 faq=[
  ('Qu\'est-ce que le registre de sécurité incendie ?', 'Dans un ERP, le registre où l\'exploitant consigne les informations nécessaires au service de sécurité : personnel d\'incendie, consignes, évacuation, dates des contrôles et travaux (Service-Public Entreprendre).'),
  ('Une entreprise qui n\'est pas un ERP doit-elle avoir un registre de sécurité ?', 'Le Code du travail impose un registre des exercices et essais périodiques, à disposition de l\'inspection du travail (R4227-39), et une consigne de sécurité incendie affichée (R4227-37).'),
  ('À quelle fréquence faire un exercice d\'évacuation ?', 'Au moins tous les six mois, avec la date et les observations consignées sur un registre (R4227-39).'),
  ('Le registre de sécurité peut-il être numérique ?', 'Pour un ERP, oui : papier ou dématérialisé (Service-Public Entreprendre).'),
  ('Qui peut demander à voir le registre ?', 'La commission consultative départementale de sécurité et d\'accessibilité (ERP) ; l\'inspection du travail (registre des exercices).'),
  ('Qui signe ou tient le registre ?', 'Les textes consultés ne désignent pas un signataire unique du registre. Le modèle de registre ERP prévoit, pour chaque vérification d\'extincteurs, la date, le nom du vérificateur et de sa société, et son visa (' + a('https://www.service-public.pf/dca/wp-content/uploads/sites/26/2022/05/Modele-registre-securite..pdf', 'modèle de registre de sécurité') + '). Les rapports de vérification y sont annexés. L\'exploitant (ERP) ou l\'employeur reste responsable de la tenue du registre.'),
  ('Que contient la consigne de sécurité incendie ?', 'Le matériel d\'extinction et de secours, les personnes chargées de l\'utiliser, de diriger l\'évacuation et d\'alerter les pompiers, les moyens d\'alerte, l\'adresse et le téléphone du secours, et le devoir de donner l\'alarme (R4227-38).'),
  ('À quelle fréquence la commission de sécurité visite-t-elle un ERP ?', 'Tous les 3 ou 5 ans selon le type et la catégorie. Pas de visite périodique pour les ERP de catégorie 5 sans hébergement (Service-Public Entreprendre).'),
  ('Quickler remplace-t-il le registre officiel ?', 'Quickler consigne vos constats à la voix dans une fiche à votre format, que vous pouvez télécharger. À vous de vérifier avec votre SDIS que la forme convient à votre établissement.'),
  ('Combien coûte Quickler ?', PRICE),
 ])
