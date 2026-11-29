# 398 — Solides, faces, arêtes et sommets

Travail du seul agent principal le 23 novembre 2026. Manuel et modèles appliqués. Source réexportée en lecture seule et sauvegardée dans `398_sauvegarde_avant_refonte_20261123/`. Périmètre officiel dans `COUVERTURE.md`.

Cours de 17 808 caractères en cinq parties, quatre figures, méthodes et exemples, retenir et renvoi à la fiche. Fiche avec une figure et cinq erreurs classiques. Reconnaissance des six solides, comptages méthodiques sur cube, pavé et pyramide à base carrée, modèles avec faces ou squelette, assemblage et éléments cachés. Les vues en perspective sont distinguées des modèles à assembler.

Dix exercices de cinq questions : trois Découverte, trois Entraînement, deux Problème et deux Synthèse. Les identifiants 5209–5217 sont conservés ; ajout du squelette d’une pyramide. Cinquante méthodes, cent étapes, cinquante erreurs expliquées, dix retenir ; corrigé moyen de 4 010 caractères. Les résultats sont identiques aux solutions.

25 figures TikZ calculées et regardées agrandies sur neuf planches. Projection des sommets, faces visibles et arêtes cachées, tangentes exactes du cône, compatibilité des cinq faces à assembler et positions des trois cubes contrôlées. Une légende du cylindre trop proche du contour a été déplacée ; les deux figures d’objets ont été recompilées sans refus et revues. Les figures d’énoncé ne portent pas les réponses rédigées ; les corrections sont complétées en vert.

`verif_398.py` : **TOUT EST JUSTE : 3207 contrôles**. Les cinquante réponses, toutes les égalités du texte et les données géométriques sont vérifiées. Profondeur conforme ; structure OK ; aucune formule trop large ; 25 emplacements assemblés. Les 64 vues téléphone/ordinateur sont conformes. Cours et fiche entiers, énoncés et corrigés des exercices 1, 5 et 10 relus visuellement. Preuves : `398_captures/`, `398_qa_*.png` et planches.

## Liste du § 10 — état réel

- [x] Titre du catalogue conservé ; programme officiel et niveau CE1 vérifiés.
- [x] Cours ≥ 14 000 caractères, quatre figures, retenir final et renvoi à la fiche.
- [x] Fiche avec une figure et « Les 5 erreurs classiques ».
- [x] Dix exercices, types dans l’ordre, cinq questions chacun.
- [x] Chaque question : méthode, deux étapes, résultat, erreur fréquente.
- [x] Retenir final dans chaque corrigé ; corrigé moyen ≥ 3 000 caractères.
- [x] Schéma avec les données seules dans chaque énoncé, complété dans chaque corrigé.
- [x] Chaque schéma regardé agrandi ; données et géométrie contrôlées.
- [x] Vérification : TOUT EST JUSTE ; profondeur conforme ; structure et rendu téléphone/ordinateur OK.
- [x] Publication par `publie.sh` autorisée le 22 novembre 2026 ; sauvegarde, simulation, import et contrôle en base exécutés. Les images distantes sont identiques aux fichiers validés. Activation spécifique non requise pour ce chapitre de mathématiques.
- [x] Rapport rédigé ; suivi et compte rendu actualisés à la publication.

Suivant : 399 « Plans et déplacements ». Aucun commit ni push.

## Publication du 23 novembre 2026

Autorisation explicite du propriétaire : publier chaque chapitre dès qu’il est prêt. Publication par `publie.sh` après les contrôles et les 64 vues téléphone/ordinateur. Sauvegarde en ligne avant écriture : `sauvegardes/avant_import_20261123-091428.json`. Simulation puis import. Contrôle en lecture seule par `chaine/controle_base.py` et comparaison intégrale : cours, fiche, dix exercices et 25 images distantes identiques aux fichiers validés. Exercice ajouté : 6477. Preuve : `398_controle_publication.json`. Vérification locale toujours reproductible après attribution des identifiants. Aucun commit ni push.
