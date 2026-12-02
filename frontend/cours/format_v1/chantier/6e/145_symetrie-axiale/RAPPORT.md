# Notion 145 — Symétrie axiale (6e) — refonte du 2026-11-16

Fait directement par le coordinateur (consigne du 11/11 : plus d'agents), règles de FILE_6E.md / FILE_5E.md.

## Programme (BO n° 16 du 17/04/2025)
6e : définition du symétrique d'un point par rapport à une droite ; propriétés de la symétrie axiale pour construire ;
supports papier quadrillé, pointé et uni ; automatisme : reconnaître les axes de symétrie d'une figure.
Le mot « parallélogramme » (5e) n'apparaît que comme vocabulaire annoncé, jamais comme notion utilisée.

## Contenu
- Cours (≈ 14 300 car., 7 figures) : figures symétriques ; symétrique d'un point (médiatrice) ; constructions sur
  quadrillage (axe vertical, horizontal, diagonal, raccourci de l'échange des coordonnées), à l'équerre et au compas,
  au compas seul (justification par la médiatrice) ; propriétés de conservation, images des figures usuelles, points
  de l'axe ; compléter une figure ; axes de symétrie des figures usuelles (tableau), lettres, bissectrice.
- Fiche : définition, constructions, propriétés, tableau des axes, pièges ; 3 figures.
- 10 exercices (Id gardés, tous réécrits) : 3524, 3530, 3543 (Découverte) ; 3527, 3533, 3525, 3536 (Entraînement) ;
  3539, 3540 (Problème) ; 3538 (Synthèse : le billard). 11 retirés (doublons) : voir exercices_retires.txt.
- 20 figures d'exercices + 7 de cours, neuves (énoncés sans réponse, corrigés en vert), aucun texte sur un trait.

## Contrôles
- verif_145.py : 103 contrôles, 0 échec (symétries recalculées, axes testés sur chaque figure, longueurs, aires).
- controle_pedagogie.py : conforme (84 étapes, 15 attention, 11 retenir, 11 figures dans les corrigés, corrigé moyen 3 252 car.).
- verifier_notion.py --navigateur : OK ; controle_apercu.mjs : 76 vues, aucun problème ; captures téléphone relues.
- Import du 16/11 09 h 36 ; retrait des 11 Id (sauvegarde retirer_exercices_145_20261116-093647.json) ; export de contrôle : 10 exercices en base.

## Reprise des schémas — 17/11 9 h 57
Reprise des schémas question par question : le schéma des axes de l'exercice 3543 est remonté de la question 5 à la question 1 (il répond aux questions 1 à 5). Les autres questions visuelles avaient déjà leur schéma. Contrôles : pédagogie conforme, notion OK, aperçu OK, verif 103/103. Mis en ligne (sauvegarde avant_import_20261117-095613.json).

## Reprise des schémas — 17/11 23 h 07
13 calculs refaits, aucun faux (axe en diagonale et billard vérifiés case par case) ; figure 3525 : « M′ » décollé de l'arc ; 1 erreur fréquente rangée (3538) ; 61 espaces insécables ; verif mis à jour

## 01/12 — Transition texte → images (6e 17/26), en ligne à 14 h 48

- Corrigés des 10 exercices réécrits en entier (transition_145.py, ETAPES) : méthode, étape, résultat et erreur fréquente à chacune des 50 questions.
- 25 figures nouvelles : 4 dans le cours (équerre et compas, axe en diagonale, triangle conservé, cœur complété), 21 dans les corrigés (compter les carreaux, médiatrice de [AA'], symétriques ou non, axes de la croix et du H, sapin, pas en diagonale, cercle symétrique, retrouver l'axe, billard).
- Relecture des planches : une erreur corrigée avant publication (3533 : le symétrique de B est à 1 pas de l'axe, pas 2).
- Toutes les figures recompilées avec la règle de lisibilité.
- Cours réécrit (14 272 → 4 665 car. lus, 11 figures) ; fiche inchangée (2 057 car., 3 images).
- Mesures : 0,62 image/question, 241 car./question, 90 % d'énoncés illustrés.
- Contrôles : verif_145.py = verif_145_origine.py (103) + verif_transition_145.py (257) ; verif_insecables.py traite aussi les espaces insécables écrites dans le code des verif ; aucun exercice retiré.
