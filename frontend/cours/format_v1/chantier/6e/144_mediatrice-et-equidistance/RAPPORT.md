# Notion 144 — Médiatrice et équidistance (6e) — refonte du 2026-11-16

Fait directement par le coordinateur (consigne du 11/11 : plus d'agents), règles de FILE_6E.md / FILE_5E.md.

## Programme (BO n° 16 du 17/04/2025)
6e : connaître la définition de la médiatrice d'un segment ; comprendre et utiliser sa propriété caractéristique ;
résoudre des problèmes avec cette propriété. Les médiatrices concourantes et le cercle circonscrit relèvent de la
notion 142 : ici seulement en « Pour aller plus loin ». Les distances et le milieu relèvent de 140.

## Contenu
- Cours (≈ 17 000 car., 4 figures) : définition et reconnaissance (deux codages) ; construction à l'équerre et au
  compas (pourquoi ça marche, erreurs classiques) ; propriété caractéristique dans les deux sens, rédaction
  « On sait que / Or / Donc » ; triangle isocèle ; problèmes d'équidistance (intersection avec une autre ligne,
  demi-plans « plus près de A ») ; pour aller plus loin : point équidistant de trois points.
- Fiche : définition, deux constructions, propriété, isocèle, problèmes, pièges ; 3 figures.
- 10 exercices (Id gardés, tous réécrits) : 3461, 3462, 3464 (Découverte) ; 3467, 3470, 3468 (Entraînement) ;
  3473, 3476, 3479 (Problème) ; 3475 (Synthèse). 11 retirés (doublons numériques) : voir exercices_retires.txt.
- 19 figures neuves (énoncés sans réponse, corrigés en vert), aucun texte sur un trait.

## Contrôles
- verif_144.py : 73 contrôles, 0 échec.
- controle_pedagogie.py : conforme (94 étapes, 20 attention, 10 retenir, 10 figures dans les corrigés, corrigé moyen 3 511 car.).
- verifier_notion.py --navigateur : OK ; controle_apercu.mjs : 76 vues, aucun problème ; captures téléphone relues.
- Import du 16/11 09 h 10 (sauvegarde avant_import_20261116-091024.json) ; retrait des 11 Id (sauvegarde
  retirer_exercices_144_20261116-091100.json) ; export de contrôle : 10 exercices en base.

## Reprise des schémas — 17/11 8 h 52
- 2 schémas ajoutés dans le cours : partie V (l'abri au bord du ruisseau, intersection médiatrice / droite) et « Pour aller plus loin » (deux médiatrices, cercle par trois points).
- Contrôles : verif_144 73/0 ; controle_pedagogie conforme ; verifier_notion OK ; controle_apercu OK.
- MISE EN LIGNE le 17/11 à 8 h 52 (sauvegarde avant_import_20261117-085217.json).

## Reprise des schémas — 17/11 10 h 32
Relecture question par question : 1 schéma ajouté (3467 Q1, arcs de rayon 4 cm qui ne se rejoignent pas sur un segment de 9 cm : il reste 1 cm). Les autres questions visuelles avaient déjà leur schéma (dont les trois cas 5, 4 et 3 cm du 3476). Contrôles : notion OK, aperçu OK, verif 73/73. Mis en ligne (sauvegarde avant_import_20261117-103225.json).

## Reprise des schémas — 17/11 23 h 05
14 calculs refaits, aucun faux (NA ≈ 4,6 ; AH ≈ 4,9 ; KA ≈ 4,2 ; CD ≈ 9 ; OA ≈ 4,2 cm recalculés) ; figure 3468 : « 7 cm » sous la moitié [BH] → cote sur tout [BC] ; figure 3461 : « 1 cm » décollé du trait ; 1 erreur fréquente rangée (3467) ; « K = intersection » réécrit ; 258 espaces insécables

## 01/12 — Transition texte → images (6e 16/26), en ligne à 14 h 32

- Corrigés des 10 exercices réécrits en entier (transition_144.py, ETAPES) : méthode, étape, résultat et erreur fréquente à chacune des 52 questions.
- 32 figures nouvelles : 5 dans le cours (reconnaître une médiatrice, construction à l'équerre, deux points à tester, triangle isocèle de base donnée, plus près de A ou de B), 5 dans les énoncés (segments donnés, sans construction), 22 dans les corrigés (pas au milieu, pas perpendiculaire, codages à ajouter, milieu à 3,5 cm, N à égale distance, droite de Tom, triangle MAB, P du côté de A, quatre rayons de 6 cm, autre écartement même droite, F et G, C à 5 cm, deux positions du sommet, AH ≈ 4,9, borne sur la route, milieu loin de la route, cercle tangent, cercle trop petit, cerf-volant, fontaine et banc du square).
- Toutes les figures recompilées avec la règle de lisibilité ; chevauchements corrigés à la relecture des planches.
- Cours réécrit (16 969 → 4 560 car. lus, 11 figures) ; fiche raccourcie (2 365 → 1 143 car., 3 images).
- Mesures : 0,63 image/question, 237 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_144.py = verif_144_origine.py (73) + verif_transition_144.py (268) ; aucun exercice retiré.
