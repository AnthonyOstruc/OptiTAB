# Notion 147 — Données et enquêtes (6e) — refonte du 2026-11-16

Fait directement par le coordinateur (consigne du 11/11 : plus d'agents), règles de FILE_6E.md / FILE_5E.md.

## Programme (BO n° 16 du 17/04/2025)
6e : planifier une enquête et recueillir des données ; réaliser des mesures et les consigner dans un tableau ; construire
un tableau simple (observations, caractères) ; filtrer les données d'un tableau selon un critère. Données réelles, esprit
critique. La lecture fine des représentations (barres, circulaire, courbe) est l'objet de la notion 148 ; la moyenne est
au programme de 5e (absente ici).

## Contenu
- Cours (≈ 14 200 car., 3 figures) : vocabulaire (population, individu, caractère qualitatif/quantitatif, donnée,
  effectif), étapes, question précise, choix de la population, recueil et mesures comparables, tableaux (données,
  effectifs, double entrée, regroupement), filtrage (« au plus », « moins de »), représentations et conclusion prudente.
- Fiche : vocabulaire, étapes, tableaux, filtre, pièges ; 2 figures.
- 10 exercices (Id gardés, tous réécrits) : 3566, 3568, 3570 (Découverte) ; 3573, 3575, 3577, 3582 (Entraînement) ;
  3583, 3581 (Problème) ; 3579 (Synthèse). 11 retirés : voir exercices_retires.txt.
- Diagrammes sobres (une série, grille discrète, textes en encre) ; tableaux larges transposés pour le téléphone.

## Contrôles
- verif_147.py : 30 contrôles, 0 échec (recomptages, filtres successifs, totaux, décimaux exacts).
- controle_pedagogie.py : conforme (71 étapes, 20 attention, 11 retenir, corrigé moyen 3 044 car.).
- verifier_notion.py --navigateur : OK ; controle_apercu.mjs : aucun problème ; captures téléphone relues.
- Import du 16/11 10 h 15 ; retrait des 11 Id (sauvegarde retirer_exercices_147_20261116-101546.json) ; export : 10 exercices en base.

## Reprise des schémas — 17/11 9 h 01
- 10 schémas ajoutés : 4 dans le cours (population et groupe non représentatif, feuille de relevé, comptage par bâtons, filtre en trois critères) et 6 dans des corrigés qui n'en avaient pas (3566 Q1, 3570 Q1, 3573 Q3, 3582 Q4, 3583 Q3, 3581 Q3).
- Contrôles : verif_147 30/0 ; controle_pedagogie conforme ; verifier_notion OK ; controle_apercu OK.
- MISE EN LIGNE le 17/11 à 9 h 01 (sauvegarde avant_import_20261117-090116.json).

## 17/11 10 h 34 — Relecture question par question

10 questions des corrigés ont déjà leur schéma (diagrammes, tableau à double entrée surligné, filtrage du catalogue, repère des mesures, tableaux complétés). Les autres réponses sont des tableaux écrits dans le corrigé ou des phrases de conclusion. Aucun ajout ; rien republié.

## Reprise des schémas — 17/11 23 h 11
43 calculs refaits (comptages recomptés), aucun faux ; 10 schémas vérifiés, aucun à refaire ; 89 espaces insécables

## 01/12 — Transition texte → images (6e 19/26), en ligne à 15 h 28

- Corrigés des 10 exercices réécrits en entier (transition_147.py, ETAPES) : méthode, étape, résultat et erreur fréquente à chacune des 50 questions.
- 34 figures nouvelles : 4 dans le cours (qualitatif ou quantitatif, « au plus » et « moins de », lire un tableau à double entrée, axe qui part de 0), 9 dans les énoncés (questions d'Inès, réponses en cases de couleur, deux niveaux, critères du vélo, haricot, durées sur un axe, chaussure, collège et club, balance de la cantine), 21 dans les corrigés.
- Schémas en double évités : trois figures prévues répétaient une image déjà en place (3566, 3582, 3583) ; remplacées par la soustraction en bandes (3582) et les corrections de saisie (3583).
- Valeurs des diagrammes sur fond blanc (plus de chiffre coupé par une ligne de grille) ; figures trop larges resserrées pour le téléphone.
- Cours réécrit (14 200 → 5 490 car. lus, 11 figures) ; fiche : une troisième image (1 624 car.).
- Mesures : 0,62 image/question, 291 car./question, 90 % d'énoncés illustrés.
- Contrôles : verif_147.py = verif_147_origine.py (30) + verif_transition_147.py (260) ; aucun exercice retiré.
