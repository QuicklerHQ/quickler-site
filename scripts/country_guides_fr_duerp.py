# Guide français : document unique d'évaluation des risques professionnels (9 Dec 2026).
# Sources lues le 9 déc. 2026 : Code du travail L4121-1, L4121-3, L4121-3-1, R4121-1 à R4121-4, L4741-1, R4741-1 (code.travail.gouv.fr), INRS.
from country_guides_fr_common import base, ct, gl, fl, il, ol, ul, p, a, tbl, PRICE, NOTLAW, INRS_EVRP

GUIDE = base('document-unique-duerp-obligations',
 title='Document unique (DUERP) : obligation, contenu, mise à jour et conservation | Quickler',
 desc='Le document unique d\'évaluation des risques professionnels (DUERP) en pratique : qui doit l\'établir, ce qu\'il contient, quand le mettre à jour, combien de temps le conserver (40 ans), qui peut le consulter, les sanctions, un tableau de suivi et 12 réponses.',
 h1='Le document unique d\'évaluation des risques professionnels (DUERP) : qui doit l\'établir, quoi y mettre, quand le mettre à jour et combien de temps le garder.',
 lede='Dès que vous employez des salariés, le Code du travail vous demande d\'évaluer les risques pour leur santé et leur sécurité et de consigner les résultats dans un document unique, à mettre à jour et à conserver. Voici ce que disent les articles, avec leur numéro et un lien vers le texte officiel : le contenu, les mises à jour (au moins chaque année à partir de onze salariés), la conservation de 40 ans, le dépôt sur un portail numérique et les sanctions. ' + NOTLAW,
 take=[
  'Évaluez les risques unité de travail par unité de travail et consignez-les dans un seul document : le document unique (R4121-1).',
  'Mettez-le à jour au moins chaque année si vous avez onze salariés ou plus, et aussi après tout aménagement important ou dès qu\'une information nouvelle sur un risque vous parvient (R4121-2).',
  'Ouvrez à la suite de l\'évaluation un programme annuel de prévention (50 salariés et plus) ou une liste d\'actions de prévention et de protection (moins de 50) : L4121-3-1, III.',
  'Gardez toutes les versions pendant 40 ans et affichez comment les salariés peuvent le consulter (R4121-4).',
  'Transmettez chaque mise à jour à votre service de prévention et de santé au travail (L4121-3-1, VI) et, s\'il y a un CSE, consultez-le (L4121-3).',
  'Faites votre tour des postes avec un message vocal par poste : Quickler range les réponses et les photos dans un compte rendu à votre format.'],
 panels=[
  ('Ce que dit la loi', p(
    'La base est l\'obligation générale de sécurité : l\'employeur prend les mesures nécessaires pour protéger la santé physique et mentale des travailleurs (' + ct('L4121-1') + ').',
    'L\'' + ct('L4121-3', 'article L4121-3') + ' impose d\'évaluer les risques, y compris dans le choix des procédés, des équipements, des produits chimiques, de l\'aménagement des lieux, de l\'organisation du travail et de la définition des postes. L\'évaluation tient compte de l\'impact différencié de l\'exposition au risque selon le sexe.',
    'L\'' + ct('L4121-3-1', 'article L4121-3-1') + ' donne son nom au document : le document unique répertorie l\'ensemble des risques professionnels auxquels les travailleurs sont exposés et assure la traçabilité collective de ces expositions.',
    'Le contenu minimal figure à l\'' + ct('R4121-1') + ' : les résultats de l\'évaluation, avec <strong>un inventaire des risques identifiés dans chaque unité de travail</strong> de l\'entreprise ou de l\'établissement, y compris les risques liés aux ambiances thermiques.',
    'Pour une présentation de la démarche, voir aussi ' + INRS_EVRP + '.')),
  ('Qui doit l\'établir', p(
    'L\'obligation pèse sur l\'employeur (L4121-3 et R4121-1). Les textes lus ne fixent pas de seuil d\'effectif pour l\'évaluation elle-même : le seuil de onze salariés ne concerne que le rythme de mise à jour, et celui de cinquante salariés le programme de prévention.',
    'Des acteurs contribuent à l\'évaluation (L4121-3) : le comité social et économique (CSE) et sa commission santé, sécurité et conditions de travail s\'ils existent, le ou les salariés désignés pour s\'occuper de la protection et de la prévention des risques professionnels, et le service de prévention et de santé au travail auquel vous adhérez. Le CSE est consulté sur le document unique et sur ses mises à jour.',
    'Les organismes de branche peuvent vous accompagner avec des méthodes et des outils d\'aide à la rédaction (L4121-3-1, IV).',
    'Le texte vise « l\'employeur » sans distinguer selon le statut de la structure : une association ou un cabinet de profession libérale qui emploie du personnel est concerné comme toute entreprise (Service-Public Entreprendre : « obligatoire dans toutes les entreprises dès l\'embauche du 1er salarié », fiche vérifiée le 22 juillet 2026). Les règles de santé et de sécurité du livre premier de la quatrième partie s\'appliquent aux employeurs de droit privé (' + ct('L4111-1') + '), et les textes lus ne prévoient pas d\'exception pour les associations ou les professions libérales. Sans salarié, ces règles ne s\'appliquent pas.')),
  ('Quand le mettre à jour', p('L\'' + ct('R4121-2') + ' fixe trois cas :'),
   ul(['<strong>au moins chaque année</strong> dans les entreprises d\'au moins onze salariés ;',
       'lors de toute décision d\'aménagement important modifiant les conditions de santé et de sécurité ou les conditions de travail ;',
       'lorsqu\'une information supplémentaire intéressant l\'évaluation d\'un risque est portée à la connaissance de l\'employeur.']),
   p('Le programme annuel de prévention ou la liste des actions est mis à jour à chaque mise à jour du document, si nécessaire. Sous onze salariés, le texte ne fixe pas de rythme annuel : seuls les deux autres cas déclenchent la mise à jour.')),
  ('Ce qui découle de l\'évaluation : programme annuel ou liste d\'actions', p('Selon l\'effectif (' + ct('L4121-3-1', 'L4121-3-1, III') + ') :'),
   ul(['<strong>50 salariés et plus :</strong> un programme annuel de prévention des risques professionnels et d\'amélioration des conditions de travail. Il fixe la liste détaillée des mesures de l\'année à venir, avec pour chacune ses conditions d\'exécution, des indicateurs de résultat et l\'estimation de son coût ; il identifie les ressources mobilisables et comprend un calendrier.',
       '<strong>moins de 50 salariés :</strong> la définition d\'actions de prévention des risques et de protection des salariés, dont la liste est consignée dans le document unique et ses mises à jour.']),
   p('Dans un établissement doté d\'un CSE, le document unique sert aussi à établir le rapport annuel prévu à l\'article L2312-27 (' + ct('R4121-3') + ').')),
  ('Conservation, accès et dépôt numérique', p(
    'Le document unique et ses versions antérieures sont tenus à disposition pendant <strong>40 ans</strong> à compter de leur élaboration (' + ct('R4121-4') + '). Ont accès :'),
   ul(['les travailleurs et anciens travailleurs (pour les versions en vigueur pendant leur période d\'activité) ;',
       'les membres de la délégation du personnel du CSE ;',
       'le service de prévention et de santé au travail ;',
       'les agents de l\'inspection du travail, des services de prévention des organismes de sécurité sociale et des organismes professionnels de santé, de sécurité et des conditions de travail ;',
       'pour les rayonnements ionisants, les inspecteurs de la radioprotection et les agents mentionnés au code de la santé publique.']),
   p('Un avis indiquant comment les travailleurs accèdent au document unique est affiché à une place convenable et aisément accessible, au même emplacement que le règlement intérieur s\'il y en a un (R4121-4).',
     'Le dépôt dématérialisé sur un portail numérique est prévu par l\'' + ct('L4121-3-1', 'article L4121-3-1, V.B') + ' : à partir du 1er juillet 2023 pour les entreprises d\'au moins 150 salariés, puis à des dates fixées par décret selon les effectifs et au plus tard le 1er juillet 2024 pour les autres. Ces dates sont celles du texte de loi ; dans sa réponse du 30 novembre 2023, le ministère du Travail indiquait que le portail n\'existait pas encore et que les consultations sur la suite se poursuivaient, et la fiche Service-Public Entreprendre sur le DUERP (vérifiée le 22 juillet 2026) ne mentionne aucun dépôt en ligne : l\'employeur choisit un support papier ou numérique. En pratique, vous conservez les versions successives en interne, sur papier ou en format numérique (R4121-4).')),
  ('Sanctions', p(
    'Ne pas transcrire ou ne pas mettre à jour les résultats de l\'évaluation est puni de l\'amende prévue pour les contraventions de cinquième classe (' + ct('R4741-1') + '). La récidive est réprimée conformément au Code pénal.',
    'Plus largement, l\'article ' + ct('L4741-1', 'L4741-1') + ' punit d\'une amende de 10 000 euros l\'employeur ou son délégataire qui méconnaît par sa faute personnelle les dispositions du livre IV de la quatrième partie, et l\'amende est appliquée autant de fois qu\'il y a de travailleurs concernés. Consultez le texte à jour pour les montants et conditions exacts.')),
  ('Le tableau de suivi : ce que vous consignez, ce que vous gardez', tbl(
    ['Ce que vous consignez', 'Pourquoi', 'Base'],
    [['Unité de travail et date de l\'évaluation', 'Inventaire des risques par unité de travail', 'R4121-1'],
     ['Risque identifié, ambiance thermique comprise', 'Contenu minimal du document', 'R4121-1'],
     ['Action de prévention décidée, responsable, échéance', 'Liste d\'actions ou programme annuel', 'L4121-3-1, III'],
     ['Date de mise à jour et motif (année, aménagement, information nouvelle)', 'Déclencheurs de mise à jour', 'R4121-2'],
     ['Version conservée (toutes les versions, 40 ans)', 'Traçabilité et accès', 'R4121-4'],
     ['Transmission au service de prévention et de santé au travail', 'À chaque mise à jour', 'L4121-3-1, VI'],
     ['Avis de consultation du CSE', 'Consultation sur le document et ses mises à jour', 'L4121-3'],
     ['Affichage de l\'avis d\'accès des travailleurs', 'Information du personnel', 'R4121-4']]),
   p('Le texte ne prescrit pas de modèle ni de colonnes : ce tableau est un exemple de suivi, pas une forme imposée.')),
  ('Faire le tour des postes avec Quickler, à la voix', p(
    'La partie lourde du document unique n\'est pas la loi, c\'est la saisie : retourner au bureau, retrouver ses notes, remettre en forme. Avec Quickler, la personne qui fait le tour des postes répond par WhatsApp ou Telegram, par message vocal, texte ou photo, unité de travail après unité de travail. Les réponses se rangent à la bonne question, les photos aussi, et le compte rendu sort au format de votre entreprise en PDF ou Word. Ce que vous n\'avez pas dit, Quickler ne l\'invente pas. Les actions à mener apparaissent dans la liste de tâches (' + fl('anomalies-et-liste-de-taches', 'anomalies et liste de tâches') + ').',
    'Vous gagnez le temps de ressaisie, souvent la plus grande partie du travail : plus de notes à recopier le soir. Vous gardez la main sur l\'évaluation : Quickler n\'évalue pas les risques à votre place.',
    PRICE)),
  ('Ce que Quickler ne fait pas', p('Quickler ne décide pas du niveau de risque, ne remplace ni votre service de prévention et de santé au travail ni un conseil juridique, et ne dépose pas le document sur le portail numérique. Il fait gagner du temps sur la collecte et la mise en forme de ce que vous constatez.')),
 ],
 faq=[
  ('Le DUERP est-il obligatoire pour une entreprise d\'un seul salarié ?', 'Les textes lus (L4121-3 et R4121-1) visent l\'employeur sans seuil d\'effectif pour l\'évaluation. Le seuil de onze salariés ne règle que la mise à jour annuelle obligatoire.'),
  ('Que veut dire DUERP ?', 'Document unique d\'évaluation des risques professionnels, nom donné au document par l\'article L4121-3-1 du Code du travail.'),
  ('À quelle fréquence mettre à jour le document unique ?', 'Au moins chaque année à partir de onze salariés, et dans tous les cas lors d\'un aménagement important ou d\'une information nouvelle sur un risque (R4121-2).'),
  ('Combien de temps faut-il conserver le document unique ?', '40 ans à compter de son élaboration, versions antérieures comprises (R4121-4).'),
  ('Qui peut demander à consulter le DUERP ?', 'Les travailleurs et anciens travailleurs, les membres de la délégation du personnel du CSE, le service de prévention et de santé au travail, l\'inspection du travail et d\'autres agents énumérés à l\'article R4121-4.'),
  ('Le document unique doit-il être affiché ?', 'Le document lui-même, non. C\'est un avis indiquant les modalités d\'accès des travailleurs qui est affiché (R4121-4).'),
  ('Faut-il un programme de prévention ?', 'À partir de 50 salariés, oui : un programme annuel détaillé. En dessous, une liste d\'actions consignée dans le document unique (L4121-3-1, III).'),
  ('Quelle sanction si je n\'ai pas de document unique à jour ?', 'Une amende de contravention de cinquième classe pour défaut de transcription ou de mise à jour (R4741-1). Des sanctions plus larges existent à l\'article L4741-1 ; vérifiez les montants à jour.'),
  ('Le DUERP doit-il être déposé en ligne ?', 'L\'article L4121-3-1 prévoit un dépôt dématérialisé sur un portail numérique avec un calendrier selon la taille. Vérifiez l\'état d\'application actuel auprès du ministère du Travail avant de vous y fier.'),
  ('Le CSE a-t-il un rôle ?', 'Oui : il contribue à l\'évaluation et est consulté sur le document unique et ses mises à jour (L4121-3). Le document sert aussi au rapport annuel (R4121-3).'),
  ('Puis-je faire mon document unique avec Quickler ?', 'Quickler aide à faire le tour des postes et à consigner ce que vous constatez, à la voix, dans un compte rendu à votre format. L\'évaluation des risques reste la vôtre.'),
  ('Combien coûte Quickler ?', PRICE),
 ])

# problem/solve (17 Dec 2026): Philip 11:52 and 12:10, every guide explains how Quickler solves the issue.
GUIDE['problem'] = {"eyebrow": "Le problème", "heading": "Un inventaire par unité de travail, à tenir à jour et à garder 40 ans", "html": "<p>Le document unique répertorie « l'ensemble des risques professionnels », avec « un inventaire des risques identifiés dans chaque unité de travail » (R4121-1). Il se met à jour « au moins chaque année » à partir de onze salariés, et toutes les versions se gardent 40 ans (R4121-4). Les notes de visite et les photos, elles, restent à ressaisir unité par unité.</p>"}
GUIDE['solve'] = {"eyebrow": "Comment Quickler le résout", "heading": "Faire le tour des postes à la voix, unité de travail après unité de travail", "html": "<ol><li><strong>Préparer le Check une fois.</strong> Construisez-le à partir de votre document unique actuel ou de vos notes de visite. Questions : unité de travail, date de l'évaluation, risque identifié (ambiance thermique comprise), action de prévention prévue (oui ou non), motif de la mise à jour.</li><li><strong>L'envoyer à la bonne personne.</strong> Envoyez le Check maintenant à la personne qui fait le tour, ou répétez-le sur les jours que vous choisissez, par exemple chaque année pour les entreprises d'au moins onze salariés. Les personnes qui n'ont pas répondu sont relancées sur WhatsApp, et vos responsables reçoivent un e-mail quand la relance part.</li><li><strong>La personne sur le terrain répond dans WhatsApp ou Telegram.</strong> Elle envoie, poste par poste, un message vocal, un texte ou des photos. Après chaque message, Quickler montre ce qu'elle n'a pas encore mentionné. Rien n'est classé tant qu'elle n'a pas dit « Terminé ».</li><li><strong>Le Rapport garde les réponses.</strong> Chaque risque est gardé avec sa photo, l'unité de travail, qui l'a dit et quand. Un « Non » sur « action de prévention prévue » peut aller sur la liste de tâches si vous fixez cette règle, et l'historique des modifications est conservé.</li><li><strong>Le remettre.</strong> Partagez le lien, que chacun ouvre sans connexion, ou téléchargez le compte rendu en PDF ou Word, à votre format, pour le classer avec vos versions.</li></ol><p>Ce que cela fait gagner, c'est la rédaction. Un client a mesuré la sienne après une visite de site : de 1 à 2 heures au bureau à 12 à 22 minutes pour vérifier et envoyer. Quickler enregistre ce que votre équipe lui dit. Il ne décide pas du niveau de risque, n'évalue pas les risques à votre place, ne dépose rien sur le portail numérique et ne parle pas pour l'inspection du travail ni pour votre service de prévention et de santé au travail.</p>"}
