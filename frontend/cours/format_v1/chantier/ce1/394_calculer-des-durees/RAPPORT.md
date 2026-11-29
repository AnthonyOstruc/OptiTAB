# 394 — Calculer des durées

Travail du seul agent principal le 23 novembre 2026. Manuel et modèles appliqués. Source réexportée en lecture seule et sauvegardée dans `394_sauvegarde_avant_refonte_20261123/`. Programme et périmètre dans `COUVERTURE.md`.

Cours de 17 461 caractères : cinq parties, quatre figures, objectifs, prérequis, méthodes, exemples et retenir avec renvoi à la fiche. Fiche en cinq parties, une figure et cinq erreurs classiques. Distinction instants/durées, relation heure/minutes, conversions et comparaisons, bonds aux passages d’heure, activités successives, heure de fin, début retrouvé et vérification inverse.

Dix exercices de cinq questions : trois Découverte, trois Entraînement, deux Problème et deux Synthèse. Identifiants 5173 à 5181 conservés ; 5181 devient Synthèse ; ajout de l’atelier de l’après-midi. Cinquante méthodes, cent étapes, cinquante erreurs expliquées, dix retenir ; corrigé moyen de 3 865 caractères. Les solutions reprennent les résultats.

25 figures TikZ compilées sans avertissement et regardées agrandies sur neuf planches. Frises et bandes proportionnelles aux minutes ; positions calculées depuis les mêmes horaires que le texte. Horaires et durées recherchés masqués dans les énoncés. La relecture a retiré l’indication du sens du calcul dans l’énoncé du film ; sa figure finale a été recompilée et revue. Les corrigés complètent les valeurs en vert.

`verif_394.py` : **TOUT EST JUSTE : 810 contrôles**. Toutes les égalités imprimées avec leurs unités, les cinquante réponses, conversions, totaux, écarts, horaires et proportions des figures sont contrôlés. Profondeur conforme, 25 emplacements assemblés, aucune formule trop large, structure OK. Les 64 vues téléphone/ordinateur sont conformes ; les six vues de l’exercice modifié ont été reconfirmées. Cours entier, fiche entière, énoncés/corrigés des exercices 1, 5 et 10 relus visuellement. Preuves dans `394_captures/`, les neuf planches et `394_qa_*.png`.

## Liste du § 10 — état réel

- [x] Titre du catalogue conservé ; programme officiel et niveau CE1 vérifiés.
- [x] Cours ≥ 14 000 caractères, quatre figures, retenir final et renvoi à la fiche.
- [x] Fiche avec une figure et « Les 5 erreurs classiques ».
- [x] Dix exercices, types dans l’ordre, cinq questions chacun.
- [x] Chaque question : méthode, deux étapes, résultat, erreur fréquente.
- [x] Retenir final dans chaque corrigé ; corrigé moyen ≥ 3 000 caractères.
- [x] Schéma sans réponse recherchée dans chaque énoncé, complété dans chaque corrigé.
- [x] Chaque schéma regardé agrandi ; données et proportions contrôlées.
- [x] Vérification : TOUT EST JUSTE ; profondeur conforme ; structure et rendu téléphone/ordinateur OK.
- [x] Publication par `publie.sh` autorisée le 22 novembre 2026 ; sauvegarde, simulation, import et contrôle en base exécutés. Les images distantes sont identiques aux fichiers validés. Activation spécifique non requise pour ce chapitre de mathématiques.
- [x] Suivi dans `FILE_CE1.md`, présent rapport et mises à jour au propriétaire.

Suivant : 395 « Formes et angles ». Aucun commit ni push.

## Publication du 23 novembre 2026

Autorisation explicite du propriétaire : publier chaque chapitre dès qu’il est prêt. Publication par `publie.sh` après les contrôles et les 64 vues téléphone/ordinateur. Sauvegarde en ligne avant écriture : `sauvegardes/avant_import_20261123-081511.json`. Simulation puis import. Contrôle en lecture seule par `chaine/controle_base.py` et comparaison intégrale : cours, fiche, dix exercices et 25 images distantes identiques aux fichiers validés. Exercice ajouté : 6449. Preuve : `394_controle_publication.json`. Vérification locale toujours reproductible après attribution des identifiants. Aucun commit ni push.
