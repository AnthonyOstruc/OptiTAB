# 401 — Lire les tableaux et les graphiques

Travail du seul agent principal le 23 novembre 2026. Manuel et modèles appliqués. Source réexportée en lecture seule et sauvegardée dans `401_sauvegarde_avant_refonte_20261123/`. Programme et périmètre dans `COUVERTURE.md`.

Cours de 18 438 caractères en cinq parties : contexte des données, double entrée, totaux et écarts, diagrammes en barres et vérifications. Quatre figures et retenir final avec renvoi à la fiche. Fiche avec une figure et cinq erreurs classiques. Les deux transports du tableau ne sont pas présentés comme toute la classe ; deux jours ne sont pas additionnés comme des personnes toutes distinctes. Lecture directe, total et écart sont distingués. L’ajout des nouveaux votes est traité à part et contrôlé de deux façons.

Dix exercices de cinq questions : trois Découverte, trois Entraînement, deux Problème et deux Synthèse. Les identifiants 5236–5244 sont conservés dans l’ordre pédagogique de la source ; 5242 devient Synthèse ; ajout des deux équipes à la bibliothèque. Les données originales 8/10, 5/7 et 4/3/6 sont conservées. Cinquante méthodes, cent étapes, cinquante erreurs expliquées et dix retenir ; corrigé moyen de 4 491 caractères. Résultats et solutions identiques.

25 figures TikZ compilées et toutes regardées agrandies sur neuf planches. Tableaux à trois colonnes, positions et valeurs des cases calculées ; cellule pertinente mise en évidence seulement au corrigé. Pour la lecture de barres, les hauteurs bleues constituent les données de l’énoncé ; les nombres verts au sommet sont réservés au corrigé. Un avertissement transitoire de contrôle des chevauchements de l’image ex7_cor a conduit à sa recompilation ciblée : contrôle complet sans avertissement, puis image revue agrandie. Données, zéro, graduation de un en un et largeur des barres contrôlés.

`verif_401.py` : **TOUT EST JUSTE : 954 contrôles**. Cinquante réponses indépendantes, toutes les égalités recalculées, totaux, écarts, ajout de deux votes, effectifs des équipes, vraies cases et barres effectivement tracées vérifiés. Profondeur conforme, aucune formule trop large, 25 emplacements assemblés, structure OK. Les 64 vues téléphone/ordinateur sont conformes. Cours et fiche entiers, énoncés et corrigés des exercices 1, 5 et 10 relus visuellement. Preuves : `401_captures/`, `401_qa_*.png`, planches et images finales.

## Liste du § 10 — état réel

- [x] Titre du catalogue conservé ; programme officiel et niveau CE1 vérifiés.
- [x] Cours ≥ 14 000 caractères, quatre figures, retenir final et renvoi à la fiche.
- [x] Fiche avec une figure et « Les 5 erreurs classiques ».
- [x] Dix exercices, types dans l’ordre, cinq questions chacun.
- [x] Chaque question : méthode, deux étapes, résultat, erreur fréquente.
- [x] Retenir final dans chaque corrigé ; corrigé moyen ≥ 3 000 caractères.
- [x] Données seules dans chaque énoncé, schéma complété dans chaque corrigé.
- [x] Chaque schéma regardé agrandi ; données, cases, hauteurs et graduations contrôlées.
- [x] Vérification : TOUT EST JUSTE ; profondeur conforme ; structure et rendu téléphone/ordinateur OK.
- [x] Publication par `publie.sh` autorisée le 22 novembre 2026 ; sauvegarde, simulation, import et contrôle en base exécutés. Les images distantes sont identiques aux fichiers validés. Activation spécifique non requise pour ce chapitre de mathématiques.
- [x] Rapport rédigé ; suivi et compte rendu actualisés à la publication.

Dernier chapitre du chantier CE1 370–401. Aucun commit ni push.

## Publication du 23 novembre 2026

Autorisation explicite du propriétaire : publier chaque chapitre dès qu’il est prêt. Publication par `publie.sh` après les contrôles et les 64 vues téléphone/ordinateur. Sauvegarde en ligne avant écriture : `sauvegardes/avant_import_20261123-141216.json`. Simulation puis import. Contrôle en lecture seule par `chaine/controle_base.py` et comparaison intégrale : cours, fiche, dix exercices et 25 images distantes identiques aux fichiers validés. Exercice ajouté : 6600. Preuve : `401_controle_publication.json`. Vérification locale toujours reproductible après attribution des identifiants. Aucun commit ni push.

## Clôture du chantier CE1

Inventaire final du 23 novembre 2026 : 32 statuts `importe`, 32 listes du § 10 cochées sans case en attente, sauvegardes présentes et 32 preuves de publication conformes. Les 320 identifiants sont numériques, uniques dans chaque chapitre et identiques à ceux des contrôles distants ; 1 600 questions et 806 images contrôlées à la publication. Aucune anomalie dans `../BILAN_CE1_20261123.json`. Suivi global : `../../../FILE_CE1.md`. Aucun chapitre CE1 restant. Aucun commit ni push.
