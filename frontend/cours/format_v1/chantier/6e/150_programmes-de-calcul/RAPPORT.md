# Notion 150 — Programmes de calcul (6e) — refonte du 2026-11-16

Fait directement par le coordinateur (consigne du 11/11 : plus d'agents).

## Programme (BO n° 16 du 17/04/2025)
6e : calcul avec entiers et décimaux ; pensée algébrique par modèles pré-algébriques (schémas en barres), lettres non
formalisées (cycle 4). Priorités opératoires (5e) non enseignées : parenthèses = « calcul à faire d'abord » seulement.

## Contenu
- Cours (≈ 14 000 car., 3 figures) : définition, application étape par étape, tableau, écriture en une ligne avec
  parenthèses, ordre des étapes, opérations inverses et remontée, essais successifs, schéma en barres, conjecture et
  preuve, traduire une situation, comparer deux offres ; pour aller plus loin : une lettre pour le nombre choisi.
- Fiche ; 2 figures. 10 exercices : 3822, 3823, 3825 (D) ; 3824, 3826, 3828, 3829 (E) ; 3827, 3831 (P) ; 3842 (S).
  11 retirés (« parcours » en double).

## Contrôles
- verif_150.py : 38 contrôles, 0 échec (programmes appliqués et remontés en fractions exactes).
- controle_pedagogie.py : conforme. verifier_notion.py --navigateur : OK ; controle_apercu.mjs : aucun problème.
- Import du 16/11 11 h 04 ; retrait des 11 Id (sauvegarde retirer_exercices_150_20261116-110449.json) ; export : 10 exercices.

## Reprise des schémas — 17/11 9 h 14
- 10 schémas fléchés ajoutés : 4 dans le cours (même programme pour deux nombres, l'ordre des étapes, la location de vélos, la lettre n) et 6 dans des corrigés qui n'en avaient pas (3822 Q1, 3823 Q1, 3825 Q4, 3829 Q3, 3827 Q1, 3842 Q3).
- Contrôles : verif_150 38/0 ; controle_pedagogie conforme ; verifier_notion OK ; controle_apercu OK.
- MISE EN LIGNE le 17/11 à 9 h 14 (sauvegarde avant_import_20261117-091344.json).

## 17/11 10 h 36 — Relecture question par question

10 questions des corrigés ont déjà leur schéma (programmes fléchés, remontées, schéma en barres, taxi, nombre mystère, compétition). La question 5 du taxi s’appuie sur un tableau kilomètre par kilomètre, plus clair qu’un dessin en 6e. Aucun ajout ; rien republié.

## Reprise des schémas — 17/11 23 h 15
186 calculs refaits, aucun faux ; 12 schémas vérifiés, aucun à refaire ; 45 espaces insécables

## 01/12 — Transition texte → images (6e 22/26), en ligne à 16 h 16

- Corrigés des 10 exercices réécrits en entier (transition_150.py, ETAPES) : méthode, étape, résultat et erreur fréquente à chacune des 50 questions.
- 33 figures nouvelles : 4 dans le cours (opérations inverses, parenthèses avec ce que l'on calcule d'abord, recherche par essais, comparaison de deux offres), 8 dans les énoncés (schémas fléchés vides des programmes, cartes à associer, taxi et ses deux tarifs, bulle « je pense à un nombre »), 21 dans les corrigés (programmes appliqués et remontés, écritures avec et sans parenthèses, schémas en barres, associations reliées, prix des taxis comparés, erreur de Léa face à la bonne remontée, courbes des deux programmes).
- Toutes les valeurs des cases calculées en fractions exactes par le programme lui-même (appliquer, remonter).
- Cours réécrit (14 830 → 4 939 car. lus, 11 figures) ; fiche : une troisième image (1 436 car.).
- Mesures : 0,62 image/question, 221 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_150.py = verif_150_origine.py (38) + verif_transition_150.py (261) ; aucun exercice retiré.
