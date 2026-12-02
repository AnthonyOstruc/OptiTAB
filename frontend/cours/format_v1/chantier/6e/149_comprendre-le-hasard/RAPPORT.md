# Notion 149 — Comprendre le hasard (6e) — refonte du 2026-11-16

Fait directement par le coordinateur (consigne du 11/11 : plus d'agents).

## Programme (BO n° 16 du 17/04/2025)
6e : probabilité = nombre entre 0 et 1 ; passer de « a chances sur b » au quotient a/b (fraction, décimal, pourcentage) ;
calculer en situation d'équiprobabilité ; comparer fréquences observées et probabilité (approche fréquentiste).
Vocabulaire (issue, évènement) employé sans être exigé. Deux épreuves (CM2) : seulement « Pour aller plus loin ».

## Contenu
- Cours (≈ 14 000 car., 4 figures) : expériences aléatoires, issues, impossible/certain, hasard sans mémoire, échelle,
  écritures d'une probabilité, calcul en équiprobabilité, roue inégale, contraire, jeu de 32 cartes, comparaison,
  jeu équitable, fréquence et probabilité, simulation, histoire ; pour aller plus loin : deux étapes.
- Fiche ; 2 figures. 10 exercices : 3588, 3589, 3590 (D) ; 3591, 3599, 3596, 3594 (E) ; 3597, 3602 (P) ; 3600 (S).
  11 retirés (exercices_retires.txt).

## Contrôles
- verif_149.py : 29 contrôles, 0 échec (toutes les probabilités recalculées en fractions exactes).
- controle_pedagogie.py : conforme. verifier_notion.py --navigateur : OK ; controle_apercu.mjs : aucun problème.
- Import du 16/11 10 h 52 ; retrait des 11 Id (sauvegarde retirer_exercices_149_20261116-105313.json) ; export : 10 exercices.

## Reprise des schémas — 17/11 9 h 10
- 7 schémas ajoutés : 3 dans le cours (issues et évènement sur les faces du dé, deux sacs à comparer, arbre de deux lancers) et 4 dans des corrigés qui n'en avaient pas (3590 Q5, 3596 Q3, 3594 Q3, 3602 Q1).
- Contrôles : verif_149 29/0 ; controle_pedagogie conforme ; verifier_notion OK ; controle_apercu OK.
- MISE EN LIGNE le 17/11 à 9 h 10 (sauvegarde avant_import_20261117-091015.json).

## Reprise des schémas — 17/11 10 h 08
Relecture question par question : 1 schéma ajouté (3591 Q4, roue : le secteur 6, seul rouge et pair, entouré en vert). Les autres questions (dé, sacs, cartes) se comptent sans dessin ou ont déjà leur schéma. Contrôles : pédagogie conforme, notion OK, aperçu OK, verif 29/29. Mis en ligne (sauvegarde avant_import_20261117-100755.json).

## Reprise des schémas — 17/11 23 h 14
71 calculs refaits, aucun faux ; erreur fréquente « 5 chances sur 3 » reformulée (3589) ; « 21,5/100 » remplacé par 43 ÷ 200 (3600) ; 12 schémas vérifiés (roue, sacs, urne recomptés), aucun à refaire

## 01/12 — Transition texte → images (6e 21/26), en ligne à 16 h 08

- Corrigés des 10 exercices réécrits en entier (transition_149.py, ETAPES) : méthode, étape, résultat et erreur fréquente à chacune des 50 questions.
- 32 figures nouvelles : 4 dans le cours (billes favorables entourées, un quart = 25 cases sur 100, évènement contraire, le hasard sans mémoire), 6 dans les énoncés (faces du dé, dé en perspective avec ses points, trois sacs, vingt cartes, pièce pile et face, règle du jeu de Lina et Tom), 22 dans les corrigés (faces favorables, bandes de 100 %, « au moins » et « au plus », secteurs comptés un par un, roue équitable à 120°, droites graduées des probabilités, cartes marquées, lancers de pièce, groupes de billes, prévu et observé).
- Dé dessiné en perspective : faces 1, 2 et 3 autour d'un même sommet, points aplatis selon la face.
- Cours réécrit (14 814 → 4 504 car. lus, 11 figures) ; fiche : une troisième image (1 418 car.).
- Mesures : 0,62 image/question, 208 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_149.py = verif_149_origine.py (29) + verif_transition_149.py (260) ; aucun exercice retiré.
