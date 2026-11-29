# 399 — Plans et déplacements

Travail du seul agent principal le 23 novembre 2026. Manuel et modèles appliqués. Source réexportée en lecture seule et sauvegardée dans `399_sauvegarde_avant_refonte_20261123/`. Programme et périmètre dans `COUVERTURE.md`.

Cours de 18 573 caractères en cinq parties : plan d’un espace familier, positions relatives, avancées et quarts de tour, programmes, vérification et correction. Quatre figures et retenir final avec renvoi à la fiche. Fiche avec une figure et cinq erreurs classiques. Les exemples de plans sont à adapter ; les schémas de comparaison ne prétendent pas être une photographie réelle. La limite officielle CE1 de quinze instructions et quatre virages est distinguée de la contrainte plus courte de l’exercice 5223.

Dix exercices de cinq questions, trois Découverte, trois Entraînement, deux Problème et deux Synthèse. Identifiants 5218–5226 conservés dans l’ordre pédagogique de la source ; 5226 devient Synthèse ; ajout du trajet de Lina. Cinquante méthodes, cent étapes, cinquante erreurs expliquées, dix retenir ; corrigé moyen de 4 191 caractères. Résultats et solutions identiques. Les exercices de manipulation ouverts gardent des réponses adaptées à l’espace réel.

25 figures TikZ compilées sans refus final, toutes regardées agrandies sur neuf planches. Les cases, déplacements et rotations sont calculés depuis les mêmes instructions que le texte. Les énoncés ne montrent que les repères initiaux ; les corrigés montrent trajet et regard final en vert. La flèche initiale est retirée des corrigés pour ne pas se superposer à la flèche finale lors du retour en D. Une légende de la pièce a été déplacée et le D du pion regardant à gauche décalé pour éviter les traits ; les images ont été recompilées et revues.

`verif_399.py` : **TOUT EST JUSTE : 650 contrôles**. Cinquante réponses, simulation indépendante des états après chaque instruction, rotations sur place, segments tracés, regards finaux, limites et dispositions des plans vérifiés. Profondeur conforme, aucune formule trop large, 25 emplacements assemblés, structure OK. Les 64 vues téléphone/ordinateur sont conformes. Cours et fiche entiers, énoncés/corrigés des exercices 1, 5 et 10 relus visuellement. Preuves : `399_captures/`, `399_qa_*.png`, planches et images finales.

## Liste du § 10 — état réel

- [x] Titre du catalogue conservé ; programme officiel et niveau CE1 vérifiés.
- [x] Cours ≥ 14 000 caractères, quatre figures, retenir final et renvoi à la fiche.
- [x] Fiche avec une figure et « Les 5 erreurs classiques ».
- [x] Dix exercices, types dans l’ordre, cinq questions chacun.
- [x] Chaque question : méthode, deux étapes, résultat, erreur fréquente.
- [x] Retenir final dans chaque corrigé ; corrigé moyen ≥ 3 000 caractères.
- [x] Schéma avec les données seules dans chaque énoncé, complété dans chaque corrigé.
- [x] Chaque schéma regardé agrandi ; données, orientations et trajets contrôlés.
- [x] Vérification : TOUT EST JUSTE ; profondeur conforme ; structure et rendu téléphone/ordinateur OK.
- [x] Publication par `publie.sh` autorisée le 22 novembre 2026 ; sauvegarde, simulation, import et contrôle en base exécutés. Les images distantes sont identiques aux fichiers validés. Activation spécifique non requise pour ce chapitre de mathématiques.
- [x] Rapport rédigé ; suivi et compte rendu actualisés à la publication.

Suivant : 400 « Enquêter et construire un graphique ». Aucun commit ni push.

## Publication du 23 novembre 2026

Autorisation explicite du propriétaire : publier chaque chapitre dès qu’il est prêt. Publication par `publie.sh` après les contrôles et les 64 vues téléphone/ordinateur. Sauvegarde en ligne avant écriture : `sauvegardes/avant_import_20261123-092731.json`. Simulation puis import. Contrôle en lecture seule par `chaine/controle_base.py` et comparaison intégrale : cours, fiche, dix exercices et 25 images distantes identiques aux fichiers validés. Exercice ajouté : 6490. Preuve : `399_controle_publication.json`. Vérification locale toujours reproductible après attribution des identifiants. Aucun commit ni push.
