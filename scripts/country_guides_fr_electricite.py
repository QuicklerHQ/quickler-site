# Guide français : vérifications des installations électriques (9 Dec 2026).
# Sources lues le 9 déc. 2026 : Code du travail R4226-14 à R4226-21, R4226-6, R4215-2 (code.travail.gouv.fr), INRS, Service-Public (ERP).
from country_guides_fr_common import base, ct, gl, fl, il, ol, ul, p, a, tbl, PRICE, NOTLAW, INRS_ELEC, SP_ERP

GUIDE = base('verification-installations-electriques-code-du-travail',
 title='Vérification des installations électriques au travail : rapports et registre (R4226) | Quickler',
 desc='Vérification initiale et périodique des installations électriques dans les lieux de travail : articles R4226-14 à R4226-21 du Code du travail, qui peut vérifier, périodicité, registre et rapports à conserver, cas des ERP, un tableau de suivi et 10 réponses.',
 h1='Vérifications des installations électriques au travail : ce que le Code du travail exige, qui vérifie, et le registre à tenir.',
 lede='Si vous employez des salariés dans des locaux, vous devez faire vérifier les installations électriques à la mise en service et après une modification de structure, puis périodiquement. Les résultats vont dans un registre, rapports de l\'organisme accrédité annexés. Voici les articles R4226-14 à R4226-21 en clair, avec les liens vers le texte officiel et la périodicité fixée par l\'arrêté du 26 décembre 2011. ' + NOTLAW,
 take=[
  'Faites faire la vérification initiale par un organisme accrédité, à la mise en service et après une modification de structure (R4226-14 et R4226-15).',
  'Faites vérifier périodiquement les installations (R4226-16) : par un organisme accrédité, ou par une personne qualifiée de l\'entreprise dont vous appréciez la compétence (R4226-17).',
  'Tenez un registre où figurent les résultats des vérifications et les justificatifs des travaux faits pour corriger les défauts relevés (R4226-19).',
  'Annexez au registre les rapports de l\'organisme accrédité (R4226-19).',
  'Respectez la périodicité de l\'arrêté du 26 décembre 2011 (renvoi de R4226-18) : un an à compter de la vérification initiale, portée à deux ans sous conditions (article 3).',
  'À la visite, notez par message vocal les constats et les corrections : Quickler les met dans la fiche, avec la photo du défaut et du tableau.'],
 panels=[
  ('Ce que dit le Code du travail', p(
    'Les vérifications des installations électriques sont traitées aux articles R4226-14 à R4226-21 du Code du travail (' + INRS_ELEC + ').'),
   ul(['<strong>Vérification initiale</strong> à la mise en service et après une modification de structure, pour s\'assurer que les installations sont conformes aux prescriptions de sécurité du chapitre (' + ct('R4226-14') + '). Elle est réalisée par un organisme accrédité à cet effet (' + ct('R4226-15') + ').',
       '<strong>Vérification périodique</strong> : l\'employeur procède ou fait procéder, périodiquement, à la vérification pour s\'assurer que les installations restent conformes aux règles de santé et de sécurité qui leur sont applicables (' + ct('R4226-16') + ').',
       '<strong>Modalités, périodicité et contenu des rapports</strong> : fixés par arrêté des ministres chargés du travail et de l\'agriculture (' + ct('R4226-18') + '). L\'INRS cite l\'arrêté du 26 décembre 2011 pour les méthodes, l\'étendue, la périodicité et le contenu des rapports.',
       '<strong>Installations temporaires</strong> (chantiers, stands, structures de foire) : les articles R4226-18 à R4226-20 s\'appliquent et l\'employeur applique un processus de vérification spécifique (' + ct('R4226-21') + ').'])),
  ('Qui peut faire la vérification', p(
    'La vérification initiale est faite par un organisme accrédité (R4226-15). Pour les vérifications périodiques, l\'' + ct('R4226-17', 'article R4226-17') + ' prévoit deux possibilités : soit un organisme accrédité, soit une personne qualifiée appartenant à l\'entreprise, dont la compétence est appréciée par l\'employeur au regard de critères fixés par un arrêté.',
    'Selon l\'INRS, l\'accréditation est celle du Comité français d\'accréditation ou d\'un organisme reconnu au niveau européen (arrêté du 21 décembre 2011), et les critères de compétence de la personne qualifiée sont fixés par l\'arrêté du 22 décembre 2011.')),
  ('À quelle fréquence', p(
    'Le Code du travail dit « périodiquement » (R4226-16) et renvoie la périodicité à un arrêté (R4226-18). L\'article 3 de l\'arrêté du 26 décembre 2011 (' + a('https://sstie.ineris.fr/node/1348/printable/pdf', 'texte publié par l\'INERIS') + ') fixe la périodicité à <strong>un an</strong>, le point de départ étant la date de la vérification initiale.',
    'Exception : le chef d\'établissement peut porter le délai entre deux vérifications à <strong>deux ans</strong> si le rapport précédent ne présente aucune observation, ou si, avant l\'échéance, il a fait réaliser les travaux de mise en conformité répondant aux observations du rapport. Il en informe alors l\'inspecteur du travail par lettre recommandée avec accusé de réception, avec les éléments prouvant l\'absence de non-conformité ou sa levée, et l\'avis des membres du comité social et économique ou des délégués du personnel le cas échéant. Dans un établissement recevant du public, d\'autres vérifications par des organismes ou personnes agréés s\'ajoutent, y compris pour l\'électricité et l\'éclairage de sécurité (' + SP_ERP + ').')),
  ('Le registre et les rapports', p(
    'L\'' + ct('R4226-19') + ' impose de consigner sur un registre les résultats des vérifications (initiale et périodiques) ainsi que les justifications des travaux et modifications faits pour porter remède aux défectuosités constatées. Quand l\'organisme est accrédité, ses rapports sont annexés au registre.',
    'Le registre et les rapports peuvent être tenus et conservés dans les conditions prévues à l\'article L8113-6 (' + ct('R4226-20') + '). Le dossier technique des installations, établi par le maître d\'ouvrage et transmis à l\'employeur, fait partie du dossier de maintenance des lieux de travail (' + ct('R4215-2') + '), et l\'employeur le complète à chaque adjonction ou modification (' + ct('R4226-6') + ').',
    'Le texte lu ne fixe pas de durée de conservation du registre : voir l\'article L8113-6 et, pour votre cas, l\'inspection du travail.')),
  ('Le tableau du registre', tbl(
    ['Colonne', 'À consigner', 'Base'],
    [['Date et type de vérification', 'Initiale, périodique ou après modification', 'R4226-14, R4226-16'],
     ['Qui a vérifié', 'Organisme accrédité (nom) ou personne qualifiée de l\'entreprise', 'R4226-17'],
     ['Installation vérifiée', 'Bâtiment, local, tableau, installation temporaire', 'R4226-18'],
     ['Résultat', 'Conforme ou défauts relevés', 'R4226-19'],
     ['Travaux ou modifications faits', 'Justification des corrections, date, entreprise', 'R4226-19'],
     ['Rapport', 'Référence et annexe du rapport de l\'organisme accrédité', 'R4226-19'],
     ['Prochaine échéance', 'Un an après la dernière vérification, ou deux ans si l\'exception ci-dessus s\'applique (arrêté du 26 décembre 2011, article 3)', 'R4226-18']]),
   p('Le texte ne prescrit pas de colonnes : ce tableau est un exemple, pas une forme imposée.')),
  ('Après le rapport : les corrections avec Quickler', p(
    'Le plus long, après une vérification, est de suivre les défauts : qui corrige quoi, quand, et la preuve que c\'est fait. Avec Quickler, la personne qui reçoit le rapport ou fait la visite interne décrit chaque constat par WhatsApp ou Telegram, par message vocal ou photo. Chaque défaut va dans la liste de tâches (' + fl('anomalies-et-liste-de-taches', 'anomalies et liste de tâches') + ') avec sa photo, et la fiche se télécharge en PDF, Word ou Excel (' + fl('telecharger-fiches-pdf-word-excel-csv', 'téléchargements') + ') pour être annexée à votre registre.',
    'Vous gagnez la ressaisie et la recherche des photos. Quickler ne remplace pas l\'organisme accrédité et ne juge pas la conformité de l\'installation.',
    PRICE)),
 ],
 faq=[
  ('Quels articles du Code du travail traitent des vérifications électriques ?', 'Les articles R4226-14 à R4226-21 : vérification initiale, vérification périodique, qui vérifie, arrêté, registre et installations temporaires.'),
  ('La vérification électrique est-elle obligatoire dans toutes les entreprises avec salariés ?', 'Le Code du travail la met à la charge de l\'employeur qui utilise des installations électriques sur les lieux de travail (R4226-14 et R4226-16). Vérifiez avec l\'INRS ou l\'inspection du travail si votre situation (par exemple un local dont vous n\'êtes que locataire) appelle une précision.'),
  ('Qui peut faire la vérification périodique ?', 'Un organisme accrédité, ou une personne qualifiée de l\'entreprise dont l\'employeur apprécie la compétence selon les critères d\'un arrêté (R4226-17).'),
  ('Qui fait la vérification initiale ?', 'Un organisme accrédité à cet effet (R4226-15).'),
  ('Quelle est la périodicité ?', 'Le Code renvoie à un arrêté (R4226-18). L\'article 3 de l\'arrêté du 26 décembre 2011 la fixe à un an à compter de la vérification initiale ; le chef d\'établissement peut la porter à deux ans si le rapport précédent est sans observation ou si les travaux de mise en conformité sont faits, en informant l\'inspecteur du travail.'),
  ('Que doit contenir le registre ?', 'Les résultats des vérifications et les justifications des travaux et modifications effectués pour corriger les défauts, avec les rapports de l\'organisme accrédité en annexe (R4226-19).'),
  ('Le registre peut-il être numérique ?', 'L\'article R4226-20 prévoit que le registre et les rapports peuvent être tenus et conservés dans les conditions de l\'article L8113-6. Vérifiez ces conditions dans le texte à jour.'),
  ('Et pour un ERP ?', 'Des vérifications par des organismes ou personnes agréés s\'ajoutent, et leurs procès-verbaux sont tenus à la disposition de la commission de sécurité. Voir le guide sur le registre de sécurité : ' + gl('registre-securite-incendie-erp-entreprise', 'registre de sécurité incendie') + '.'),
  ('Quickler remplace-t-il le contrôleur ?', 'Non. Quickler sert à consigner et suivre les constats et corrections à la voix, dans une fiche à votre format.'),
  ('Combien coûte Quickler ?', PRICE),
 ])
