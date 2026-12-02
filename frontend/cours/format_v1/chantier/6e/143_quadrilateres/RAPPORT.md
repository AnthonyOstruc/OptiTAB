# Notion 143 — Quadrilatères (6e) — refonte du 2026-11-16

Fait directement par le coordinateur (consigne du 11/11 : plus d'agents), règles de FILE_6E.md / FILE_5E.md.

## Programme (BO n° 16 du 17/04/2025)
Les quadrilatères particuliers (définitions, propriétés des côtés et des angles, constructions) sont au CM2 ;
en 6e, automatismes (reconnaître carré, rectangle ; axes de symétrie) et réinvestissement avec les outils de 6e
(cercle, perpendiculaires/parallèles, angles, symétrie, programme de construction).
Les propriétés des **diagonales** (même longueur, perpendiculaires, même milieu) sont au programme de **5e**
(parallélogrammes) : elles ne figurent qu'en « Pour aller plus loin », sans servir de justification.

## Contenu
- Cours (14 290 car., 6 figures) : vocabulaire et nom d'un quadrilatère ; définitions (rectangle, losange, carré,
  trapèze, trapèze rectangle) ; justifier « On sait que / Or / Donc » ; propriétés des côtés et des angles ;
  axes de symétrie ; constructions (rectangle, carré, losange au compas, papier quadrillé, trapèze rectangle) ;
  programme de construction ; pour aller plus loin : diagonales.
- Fiche : définitions (tableau), propriétés, axes, constructions, pièges ; 2 figures.
- 10 exercices (Id gardés, tous réécrits) : 3776, 3768, 3778 (Découverte) ; 3769, 3771, 3770, 3773 (Entraînement) ;
  3779, 3775 (Problème) ; 3774 (Synthèse). Retirés : 3772 (fusionné dans 3773), 3777 (aire/périmètre → 136, 137).
- 27 figures neuves (énoncés sans réponse, corrigés en vert), aucun texte sur un trait.

## Contrôles
- verif_143.py : 66 contrôles, 0 échec (figures, longueurs, angles, périmètres, noms, symétries).
- controle_pedagogie.py : conforme (84 étapes, 18 attention, 10 retenir, 13 figures dans les corrigés, corrigé moyen 3 168 car.).
- verifier_notion.py --navigateur : OK ; controle_apercu.mjs : 76 vues, aucun problème ; captures téléphone relues.

## Reprise des schémas — 17/11 8 h 49
- 1 schéma ajouté dans le cours : partie V, carré EFGH construit en suivant le programme (étapes numérotées).
- Contrôles : verif_143 66/0 ; controle_pedagogie conforme ; verifier_notion OK ; controle_apercu OK.
- MISE EN LIGNE le 17/11 à 8 h 49 (sauvegarde avant_import_20261117-084850.json).

## 17/11 10 h 31 — Relecture question par question

13 questions des corrigés ont déjà leur schéma (dont le diagramme des familles de quadrilatères et chaque construction). Les autres questions s’appuient sur ces figures ou sont des calculs. Aucun ajout ; rien republié.

## Reprise des schémas — 17/11 23 h 02
21 calculs refaits, aucun faux (SU ≈ 5,3 ; BC ≈ 3,6 ; 56° ; PH ≈ 2,9 cm recalculés) ; figure 3774 : « 8 m » et « 6 m » semblaient désigner des demi-côtés → flèches de cote sur les côtés entiers ; « se fera au collège, plus tard » → « en 4e » ; « exactement deux angles droits » corrigé ; 169 espaces insécables

## 01/12 — Transition texte → images (6e 15/26), en ligne à 14 h 16

- Corrigés des 10 exercices réécrits en entier (transition_143.py, ETAPES) : méthode, étape, résultat et erreur fréquente à chacune des 50 questions.
- 25 figures nouvelles : 4 dans le cours (nommer en suivant le contour, parallélisme dans le rectangle, périmètre 2 × (7 + 4), losange sur quadrillage), 2 dans les énoncés (fiches de données des 3769 et 3770), 19 dans les corrigés (côtés et parcours du contour, carré par le codage, familles rectangles / losanges, contre-exemple 5 × 3, axes du rectangle et du carré, parallèles, périmètres, U et S sur deux cercles, axes du losange, trapèze rectangle, angle de 56°, programme de Tom bloqué, programme numéroté, échelle du terrain, distance du joueur, symétries du jardin).
- Toutes les figures recompilées avec la règle de lisibilité ; noms des points écartés des axes de symétrie à la relecture.
- Cours réécrit (14 301 → 4 538 car. lus, 11 figures) ; fiche raccourcie (1 966 → 1 279 car., 3 images).
- Mesures : 0,64 image/question, 260 car./question, 90 % d'énoncés illustrés (3778 : vrai ou faux sans figure, pour ne pas donner la réponse).
- Contrôles : verif_143.py = verif_143_origine.py (66) + verif_transition_143.py (260) ; aucun exercice retiré.
