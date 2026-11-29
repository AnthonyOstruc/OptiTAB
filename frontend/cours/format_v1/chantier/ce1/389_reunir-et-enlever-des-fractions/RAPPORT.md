# 389 — Réunir et enlever des fractions

Travail du seul agent principal le 22 novembre 2026. Manuel intégral et modèles appliqués. Source réexportée en lecture seule ; sauvegarde locale `389_sauvegarde_avant_refonte_20261122/`. Programme et périmètre dans `COUVERTURE.md`.

Cours de 16 297 caractères, cinq parties, quatre figures, objectifs, prérequis, méthodes, exemples et retenir avec renvoi à la fiche. Fiche en cinq parties, une figure et cinq erreurs classiques. Additions, soustractions à même dénominateur, compléments au tout, complément nul et contrôles distincts du départ ou du tout. La conservation du dénominateur est expliquée par la taille inchangée des parts.

Dix exercices de cinq questions : trois Découverte, trois Entraînement, deux Problème et deux Synthèse. Identifiants 5128 à 5136 conservés ; 5136 devient Synthèse ; ajout `nouveau-1`, sept huitièmes du ruban de Maël dont on retire deux huitièmes. Cinquante méthodes, cent étapes, cinquante erreurs expliquées et dix retenir. Corrigé moyen de 4 583 caractères. Solutions identiques aux résultats. Le sens du dénominateur et la question sur le complément de la partie rouge sont précisés.

25 figures TikZ compilées sans avertissement et toutes regardées agrandies sur neuf planches. Parts et coloriages proportionnels aux données uniques ; retraits figurés en orange avec pointillés, parts conservées et réponses complétées en vert. Les exercices avec couleurs respectent les parts bleues/vertes et bleues/rouges du texte. Les énoncés ne donnent pas l’écriture du résultat ou du complément recherché. Les textes alternatifs gardent aussi les compléments inconnus masqués. La relecture agrandie a fait corriger l’espacement de quatre figures à deux calculs ; les figures corrigées sont recompilées, revues et contrôlées sur téléphone. Les fractions sont écrites en grand avec `dfrac`.

`verif_389.py` : **TOUT EST JUSTE : 1 396 contrôles**. Toutes les égalités imprimées, compléments inconnus, réponses, proportions, parts et espacements sont recalculés. Profondeur conforme ; 25 emplacements assemblés ; aucune formule à couper ; structure OK. Les 64 vues finales à 390 px et 1 280 px sont sans défaut détecté. Cours entier, fiche entière et énoncés/corrigés complets des exercices 1, 5 et 10 relus visuellement ; contrôles visuels supplémentaires des exercices 2 et 7 après les réglages. Preuves : `389_captures/`, neuf planches et `389_qa_*.png`.

## Liste du § 10 — état réel

- [x] Titre du catalogue conservé ; programme officiel et niveau CE1 vérifiés.
- [x] Cours ≥ 14 000 caractères, quatre figures, retenir final et renvoi à la fiche.
- [x] Fiche avec une figure et « Les 5 erreurs classiques ».
- [x] Dix exercices, types dans l’ordre, cinq questions chacun.
- [x] Chaque question : méthode, deux étapes, résultat, erreur fréquente.
- [x] Retenir final dans chaque corrigé ; corrigé moyen ≥ 3 000 caractères.
- [x] Schéma avec données sans résultat recherché dans chaque énoncé et complété dans chaque corrigé.
- [x] Chaque schéma regardé agrandi ; données, parts, couleurs, proportions et espacements contrôlés.
- [x] Vérification : TOUT EST JUSTE ; profondeur conforme ; structure et rendu téléphone/ordinateur OK.
- [x] Publication par `publie.sh` autorisée le 22 novembre 2026 ; sauvegarde, simulation, import et contrôle en base exécutés. Les images distantes sont identiques aux fichiers validés. Activation spécifique non requise pour ce chapitre de mathématiques.
- [x] Suivi dans `FILE_CE1.md`, présent rapport et mises à jour au propriétaire.

Suivant : 390 « Longueurs : cm, m et km ». Aucun commit ni push.

## Publication du 22 novembre 2026

Autorisation explicite du propriétaire : publier chaque chapitre dès qu’il est prêt. Publication par `publie.sh` après les contrôles et les 64 vues téléphone/ordinateur. Sauvegarde en ligne avant écriture : `sauvegardes/avant_import_20261122-173536.json`. Simulation puis import. Contrôle en lecture seule par `chaine/controle_base.py` et comparaison intégrale : cours, fiche, dix exercices et 25 images distantes identiques aux fichiers validés. Exercice ajouté : 6432. Preuve : `389_controle_publication.json`. Vérification locale toujours reproductible après attribution des identifiants. Aucun commit ni push.
