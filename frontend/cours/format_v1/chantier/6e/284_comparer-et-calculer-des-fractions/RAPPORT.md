# Notion 284 — Comparer et calculer des fractions (6e) — refonte du 2026-11-16

Fait directement par le coordinateur (consigne du 11/11 : plus d'agents).

## Programme (BO n° 16 du 17/04/2025)
6e : établir des égalités de fractions ; comparer, encadrer, ordonner (fractions, nombres mixtes) ; additionner et
soustraire ; multiplier une fraction par un entier ; fraction opérateur sur un entier ; problèmes et invention de
problèmes ; prolongement historique (nombres rompus). Dénominateurs quelconques (1/2 + 1/3) : 5e, en « Pour aller plus loin ».
Le sens quotient et la demi-droite graduée sont l'objet de la notion 132.

## Contenu
- Cours (≈ 14 000 car., 4 figures), fiche (2 figures), 10 exercices : 3294, 3296, 3293 (D) ; 3299, 3301, 3306, 3295 (E) ;
  3297, 3300 (P) ; 3312 (S). 11 retirés (séries numérotées en double).

## Contrôles
- verif_284.py : 31 contrôles, 0 échec (fractions exactes, unicité de 9/16 en seizièmes).
- controle_pedagogie.py : conforme. verifier_notion.py --navigateur : OK ; controle_apercu.mjs : aucun problème.
- Import du 16/11 11 h 55 ; retrait des 11 Id (sauvegarde retirer_exercices_284_20261116-115542.json) ; export : 10 exercices.

## Reprise des schémas — 17/11 9 h 28
- 17 schémas ajoutés : 2 dans le cours (la randonnée en quarts ; un demi plus un tiers en sixièmes) et 15 dans les étapes des corrigés, question par question là où ils aident : 3294 Q5, 3296 Q2, Q3, Q5, 3293 Q3, Q5, 3299 Q3, Q4, 3306 Q2, Q3, 3297 Q1, Q4, 3300 Q1, Q4, 3312 Q3.
- Contrôles : verif_284 31/0 ; controle_pedagogie conforme ; verifier_notion OK ; controle_apercu OK.
- MISE EN LIGNE le 17/11 à 9 h 28 (sauvegarde avant_import_20261117-092803.json).

## Reprise des schémas — 17/11 23 h 21
263 calculs refaits, aucun résultat faux ; 2 égalités fausses d'erreurs fréquentes réécrites en mots (3301 : « 1 + 1/2 = 2/3 », « 11/4 = 11 + 1/4 ») ; phrase ambiguë « 2/2 = 1, ce qui est faux » reformulée (3294) ; figure 3294 Q5 refaite sur l'exemple de Tom (3/5 et 5/7) ; 92 espaces insécables

## 01/12 — Transition texte → images (6e 25/26), en ligne à 16 h 43

- Corrigés des 10 exercices réécrits en entier (transition_284.py, ETAPES) : méthode, étape, résultat et erreur fréquente à chacune des 50 questions.
- 25 figures nouvelles : 5 dans le cours (simplifier 6/9, même numérateur, 7/4 = 1 + 3/4, 1 − 3/8, 3/4 h = 45 min), 10 dans les énoncés (aucun énoncé n'avait d'image : bandes vierges, mur des fractions, réservoirs, demi-droites, bouteilles, serres, chemin de randonnée), 10 dans les corrigés (simplification en étapes, comparaisons en douzièmes, litres de lundi et mardi, erreur de Léo, quarts sur plusieurs unités, 18 quarts de jus, eau restante, partage impossible, deux tiers du trajet).
- Toutes les fractions dessinées calculées en fractions exactes.
- Cours réécrit (14 551 → 4 557 car. lus, 11 figures) ; fiche : une troisième image (1 371 car.).
- Mesures : 0,64 image/question, 169 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_284.py = verif_284_origine.py (31) + verif_transition_284.py (259) ; aucun exercice retiré.
