# Notion 285 — Proportions et pourcentages (6e) — refonte du 2026-11-16

Fait directement par le coordinateur (consigne du 11/11 : plus d'agents).

## Programme (BO n° 16 du 17/04/2025)
6e : pourcentage comme fraction de dénominateur 100 ; écritures fractionnaire, décimale, en pourcentage ;
calculer une proportion, appliquer un pourcentage (calcul mental 10, 25, 50, 75, 1 %), comparer des proportions.
Pas de nombres négatifs : les remises sont écrites « remise de 30 % » et non « −30 % ». Augmentations et
pourcentages d'évolution : plus tard (seule remarque « plus de 100 % ? » dans le cours).

## Contenu
- Cours (≈ 14 000 car., 3 figures : grille de 100 cases, repères, 20 % de 45 €), fiche (2 figures), 10 exercices :
  3315, 3320, 3317 (D) ; 3314, 3322, 3327, 3321 (E) ; 3333, 3323 (P) ; 3324 (S). 11 retirés (doublons numérotés).
- Pièges travaillés : partie/tout inversés, remise ≠ prix payé, moyenne des pourcentages ≠ pourcentage de l'ensemble,
  pourcentage ≠ quantité.

## Contrôles
- verif_285.py : 34 contrôles, 0 échec (fractions exactes).
- controle_pedagogie.py : conforme. verifier_notion.py --navigateur : OK ; controle_apercu.mjs : aucun problème.
- Import du 16/11 12 h 10 (sauvegarde avant_import_20261116-121018.json) ; retrait des 11 Id
  (retirer_exercices_285_20261116-121048.json) ; export : 10 exercices.

## Reprise des schémas — 17/11 9 h 37
Reprise des schémas : 3 schémas de cours ajoutés (proportion des filles, deux écoles comparées, « pourcentage de quoi ? ») et 9 schémas dans les étapes des corrigés (3317 Q1, 3320 Q2 et Q5, 3327 Q3 et Q4, 3333 Q2 et Q4, 3315 Q5, 3324 Q4). Erreur corrigée dans 3324 Q4 (« Comparer deux mois » annonçait 20 % et 80 kg en octobre au lieu de 35 % et 140 kg). Contrôles : pédagogie conforme, notion OK, aperçu OK, verif 34/34. Mis en ligne (sauvegarde avant_import_20261117-093622.json).

## Reprise des schémas — 17/11 23 h 26
106 calculs refaits, aucun résultat faux ; 3 égalités fausses d'erreurs fréquentes réécrites en mots (« 2/5 = 2,5 % », « 0,6 = 6 % », « 33/60 = 33 % ») ; paragraphe hors sujet (paniers/tirs dans un exercice de natation) réécrit (3322) ; « année scolaire de douze mois » corrigé ; 13 raccourcis « 30 % = 24 € » réécrits « 30 % de 80 € = 24 € » (exercices, cours, 12 figures) ; 6e TERMINÉE

## 01/12 — Transition texte → images (6e 26/26), en ligne à 16 h 53

- Corrigés des 10 exercices réécrits en entier (transition_285.py, ETAPES) : méthode, étape, résultat et erreur fréquente à chacune des 50 questions.
- 33 figures nouvelles : cours (ligne de 10 % et case de 1 %, remise, décomposer 35 %, piège de la moyenne des pourcentages, bande de 10 cm), énoncés (grille de 100 cases, collège, classe, enquête, clubs, étiquettes, situations, budget, classes, déchets) et corrigés (grilles coloriées, bandes de pourcentage, comparaisons de clubs, prix soldés, surfaces, budget, tri des déchets).
- Tous les pourcentages et quantités dessinés calculés en fractions exactes.
- Cours réécrit (14 157 → 4 882 car., 11 figures, exemples de la vie courante) ; fiche : une troisième image (1 188 car.).
- Mesures : 0,64 image/question, 144 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_285.py = verif_285_origine.py (34) + verif_transition_285.py (262) ; MathJax 622 formules, 0 erreur ; aucun exercice retiré.
