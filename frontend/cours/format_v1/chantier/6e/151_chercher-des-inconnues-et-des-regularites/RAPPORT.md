# Notion 151 — Chercher des inconnues et des régularités (6e) — refonte du 2026-11-16

Fait directement par le coordinateur (consigne du 11/11 : plus d'agents).

## Programme (BO n° 16 du 17/04/2025)
Algèbre 6e : modèles pré-algébriques (schémas en barres), motifs évolutifs (structure, régularité) ; quantités
inconnues par mots, dessins ou éventuellement lettres (non formalisées : cycle 4). Pas d'équations.

## Contenu
- Cours (≈ 14 200 car., 4 figures) : quantité inconnue, schémas en barres (parts égales, fois plus / de plus, somme et
  écart), balance et signe égal, motifs évolutifs (partie fixe / qui grandit, tableau, remonter, nombre impossible),
  motifs répétitifs (période, reste), chercher-tester-expliquer, vérifier ; papyrus Rhind.
- Fiche ; 2 figures. 10 exercices : 3335, 3336, 3337 (D) ; 3338, 3339, 3340, 3341 (E) ; 3349, 3354 (P) ; 3351 (S).
  11 retirés (« parcours » en double).

## Contrôles
- verif_151.py : 30 contrôles, 0 échec (solutions recherchées exhaustivement, unicité vérifiée).
- controle_pedagogie.py : conforme. verifier_notion.py --navigateur : OK ; controle_apercu.mjs : aucun problème.
- Import du 16/11 11 h 20 ; retrait des 11 Id (sauvegarde retirer_exercices_151_20261116-112101.json) ; export : 10 exercices.

## Reprise des schémas — 17/11 9 h 17
- 2 schémas ajoutés dans le cours : partie V (collier à période de trois perles) et partie VI (barres du cahier, du livre et du sac).
- Contrôles : verif_151 30/0 ; controle_pedagogie conforme ; verifier_notion OK ; controle_apercu OK.
- MISE EN LIGNE le 17/11 à 9 h 17 (sauvegarde avant_import_20261117-091654.json).

## Reprise des schémas — 17/11 10 h 05
Relecture question par question : 4 schémas ajoutés dans les étapes « expliquer avec le dessin » (3339 Q2 carrés d'allumettes, +3 en vert ; 3340 Q2 chaises par table et chaises des bouts ; 3354 Q2 carreaux blancs par carreau gris et 6 aux bouts ; 3351 Q2 groupes de 5 perles, 47e et 50e). Contrôles : pédagogie conforme, notion OK, aperçu OK, verif 30/30. Mis en ligne (sauvegarde avant_import_20261117-100526.json).

## Reprise des schémas — 17/11 23 h 17
122 calculs refaits, aucun résultat faux ; égalité fausse « 41 ÷ 4 = 10,2 » réécrite en mots (3341) ; égalités de la balance réécrites d'un seul tenant (3338) ; 12 schémas vérifiés, aucun à refaire

## 01/12 — Transition texte → images (6e 23/26), en ligne à 16 h 25

- Corrigés des 10 exercices réécrits en entier (transition_151.py, ETAPES) : méthode, étape, résultat et erreur fréquente à chacune des 50 questions.
- 31 figures nouvelles : 5 dans le cours (« fois plus » en parts, « de plus » face à « fois plus », balance résolue étape par étape, frise de triangles en allumettes, règle de la croix), 5 dans les énoncés (boîtes fermées et billes, paquets de cartes, deux équipes, trois enveloppes, paquets et crayons), 21 dans les corrigés (billes réparties dans les boîtes, cartes en paquets de 12, partage équitable, barres à l'échelle des Aigles et des Loups, balance et plateaux de 11 kg, rangée de 10 carrés, 12 tables, remontées des règles, parts des trois frères, paquets enlevés des deux côtés, paires de carreaux, groupes de perles).
- Plusieurs schémas en double évités : les corrigés montrent des objets concrets (billes, cartes) là où l'image d'origine montrait déjà le schéma en barres.
- Cours réécrit (14 927 → 4 571 car. lus, 11 figures) ; fiche : une troisième image (1 363 car.).
- Mesures : 0,62 image/question, 190 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_151.py = verif_151_origine.py (30) + verif_transition_151.py (260) ; aucun exercice retiré.
