# 397 — Construire avec les instruments

Travail du seul agent principal le 23 novembre 2026. Manuel et modèles appliqués. Source réexportée en lecture seule et sauvegardée dans `397_sauvegarde_avant_refonte_20261123/`. Programme et périmètre dans `COUVERTURE.md`.

Cours de 17 926 caractères : cinq parties, quatre figures, objectifs, prérequis, méthodes, exemples et retenir avec renvoi à la fiche. Fiche en cinq parties avec une figure et cinq erreurs classiques. Règle, équerre et compas ; reproduction sur quadrillage ; carré oblique ; rectangles commencés ou construits sur papier uni ; carré partagé par AC et superposition par pliage ; triangle rectangle ; rectangle avec cercle ; instructions précises et contrôle complet. Le placement de C précise le même côté de AB que D.

Dix exercices de cinq questions : trois Découverte, trois Entraînement, deux Problème et deux Synthèse. Identifiants 5200 à 5208 conservés ; 5208 devient Synthèse ; ajout du carré du plan à compléter. Cinquante méthodes, cent étapes, cinquante erreurs expliquées, dix retenir ; corrigé moyen de 3 992 caractères. Solutions identiques aux résultats. La diagonale est décrite comme segment intérieur sans exiger ce vocabulaire du CE2.

25 figures TikZ compilées sans avertissement final et toutes regardées agrandies sur neuf planches. Positions des sommets, déplacements, longueurs, angles droits et cercle de centre A passant par D calculés depuis les données du texte. Copies sur quadrillage avec modèle et cible à compléter ; seuls les éléments annoncés apparaissent dans les constructions d’énoncé. Corrigés avec codes et conclusions en vert. Les lettres du carré oblique ont été décalées dans les cases pour éviter les lignes du quadrillage ; les trois figures concernées ont été recompilées et revues. Les dimensions des assemblages respectent les proportions annoncées.

`verif_397.py` : **TOUT EST JUSTE : 805 contrôles**. Cinquante réponses, côtés opposés et angles droits, déplacements de chaque sommet, fermeture des contours, données seules dans les énoncés, superposition des triangles par pliage AC et passage du cercle par D contrôlés. Profondeur conforme ; 25 emplacements assemblés ; aucune formule trop large ; structure OK. Les 64 vues finales téléphone/ordinateur sont conformes. Cours entier, fiche entière et énoncés/corrigés des exercices 1, 5 et 10 relus visuellement. Preuves : `397_captures/`, neuf planches et `397_qa_*.png`.

## Liste du § 10 — état réel

- [x] Titre du catalogue conservé ; programme officiel et niveau CE1 vérifiés.
- [x] Cours ≥ 14 000 caractères, quatre figures, retenir final et renvoi à la fiche.
- [x] Fiche avec une figure et « Les 5 erreurs classiques ».
- [x] Dix exercices, types dans l’ordre, cinq questions chacun.
- [x] Chaque question : méthode, deux étapes, résultat, erreur fréquente.
- [x] Retenir final dans chaque corrigé ; corrigé moyen ≥ 3 000 caractères.
- [x] Schéma avec les données seules dans chaque énoncé, complété dans chaque corrigé.
- [x] Chaque schéma regardé agrandi ; données, longueurs, positions et angles contrôlés.
- [x] Vérification : TOUT EST JUSTE ; profondeur conforme ; structure et rendu téléphone/ordinateur OK.
- [x] Publication par `publie.sh` autorisée le 22 novembre 2026 ; sauvegarde, simulation, import et contrôle en base exécutés. Les images distantes sont identiques aux fichiers validés. Activation spécifique non requise pour ce chapitre de mathématiques.
- [x] Suivi dans `FILE_CE1.md`, présent rapport et mises à jour au propriétaire.

Suivant : 398 « Solides, faces, arêtes et sommets ». Aucun commit ni push.

## Publication du 23 novembre 2026

Autorisation explicite du propriétaire : publier chaque chapitre dès qu’il est prêt. Publication par `publie.sh` après les contrôles et les 64 vues téléphone/ordinateur. Sauvegarde en ligne avant écriture : `sauvegardes/avant_import_20261123-085615.json`. Simulation puis import. Contrôle en lecture seule par `chaine/controle_base.py` et comparaison intégrale : cours, fiche, dix exercices et 25 images distantes identiques aux fichiers validés. Exercice ajouté : 6464. Preuve : `397_controle_publication.json`. Vérification locale toujours reproductible après attribution des identifiants. Aucun commit ni push.

Contrôle complémentaire : le premier suivi a rencontré un journal temporaire partagé contenant des lignes d’une autre publication. L’import était déjà confirmé. Le contrôle a été repris sans nouvelle écriture distante : journal propre au chapitre, 64 vues conformes, comparaison intégrale en base et des 25 images distantes. Le lanceur CE1 utilise désormais cette preuve indépendante pour éviter la lecture d’un journal partagé.
