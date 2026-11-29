# 388 — Lire et comparer des fractions

Travail du seul agent principal le 22 novembre 2026. Manuel intégral et modèles appliqués. Source réexportée en lecture seule ; sauvegarde locale `388_sauvegarde_avant_refonte_20261122/`. Programme et périmètre dans `COUVERTURE.md`.

Cours de 16 887 caractères, cinq parties, quatre figures, objectifs, prérequis, méthodes, exemples et retenir avec renvoi à la fiche. Fiche en cinq parties, une figure et cinq erreurs classiques. Lecture de plusieurs parts, numérateur, dénominateur, tout entier, parts manquantes, comparaison à même dénominateur ou à numérateur un, égalité de deux quarts et un demi. La fraction est distinguée de la quantité matérielle quand les touts ont des tailles différentes.

Dix exercices de cinq questions : trois Découverte, trois Entraînement, deux Problème et deux Synthèse. Identifiants 5119 à 5127 conservés ; 5127 devient Synthèse ; ajout `nouveau-1`, choix de la méthode pour deux cinquièmes et quatre cinquièmes, un quart et un huitième, puis le tout. Cinquante méthodes, cent étapes, cinquante erreurs expliquées et dix retenir. Corrigé moyen de 4 515 caractères. Solutions identiques aux résultats.

25 figures TikZ compilées et toutes regardées agrandies sur neuf planches. Largeurs des parts, coloriages et touts calculés à partir des données uniques ; même largeur des touts, sauf l’exercice qui étudie explicitement deux bandes différentes. Les énoncés gardent les données et masquent la comparaison réponse. Les corrigés ajoutent les fractions ou les signes en vert. Après relecture téléphone, les fractions des schémas sont agrandies avec `dfrac` ; toutes les figures sont recompilées et réexaminées. Un incident transitoire de chargement des polices MiKTeX à la première compilation de `c_egalite` est résolu ; la compilation finale de toutes les figures ne comporte aucun avertissement.

`verif_388.py` : **TOUT EST JUSTE : 1 454 contrôles**. Toutes les égalités et inégalités imprimées sont recalculées, ainsi que les réponses, parts manquantes, proportions, frontières, tailles des touts et signes des figures. Profondeur conforme ; 25 emplacements assemblés ; aucune formule à couper ; structure OK. Les 64 vues à 390 px et 1 280 px sont sans défaut détecté. Cours entier, fiche entière et énoncés/corrigés complets des exercices 1, 5 et 10 relus visuellement ; après agrandissement, les 64 vues sont recapturées et les vues représentatives relues pour confirmer la lisibilité. Preuves : `388_captures/`, neuf planches et `388_qa_*.png`.

## Liste du § 10 — état réel

- [x] Titre du catalogue conservé ; programme officiel et niveau CE1 vérifiés.
- [x] Cours ≥ 14 000 caractères, quatre figures, retenir final et renvoi à la fiche.
- [x] Fiche avec une figure et « Les 5 erreurs classiques ».
- [x] Dix exercices, types dans l’ordre, cinq questions chacun.
- [x] Chaque question : méthode, deux étapes, résultat, erreur fréquente.
- [x] Retenir final dans chaque corrigé ; corrigé moyen ≥ 3 000 caractères.
- [x] Schéma avec données sans comparaison réponse dans chaque énoncé et complété dans chaque corrigé.
- [x] Chaque schéma regardé agrandi ; données, proportions, touts et signes contrôlés.
- [x] Vérification : TOUT EST JUSTE ; profondeur conforme ; structure et rendu téléphone/ordinateur OK.
- [x] Publication par `publie.sh` autorisée le 22 novembre 2026 ; sauvegarde, simulation, import et contrôle en base exécutés. Les images distantes sont identiques aux fichiers validés. Activation spécifique non requise pour ce chapitre de mathématiques.
- [x] Suivi dans `FILE_CE1.md`, présent rapport et mises à jour au propriétaire.

Suivant : 389 « Réunir et enlever des fractions ». Aucun commit ni push.

## Publication du 22 novembre 2026

Autorisation explicite du propriétaire : publier chaque chapitre dès qu’il est prêt. Publication par `publie.sh` après les contrôles et les 64 vues téléphone/ordinateur. Sauvegarde en ligne avant écriture : `sauvegardes/avant_import_20261122-172235.json`. Simulation puis import. Contrôle en lecture seule par `chaine/controle_base.py` et comparaison intégrale : cours, fiche, dix exercices et 25 images distantes identiques aux fichiers validés. Exercice ajouté : 6431. Preuve : `388_controle_publication.json`. Vérification locale toujours reproductible après attribution des identifiants. Aucun commit ni push.
