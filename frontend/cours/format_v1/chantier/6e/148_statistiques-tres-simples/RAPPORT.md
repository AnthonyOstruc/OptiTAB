# Notion 148 — Statistiques très simples (6e) — refonte du 2026-11-16

Fait directement par le coordinateur (consigne du 11/11 : plus d'agents).

## Programme (BO n° 16 du 17/04/2025)
Automatismes de 6e : lire un tableau, un diagramme en barres, un diagramme circulaire ou une courbe ; données réelles
(climat, biodiversité), esprit critique et argumentation. Moyenne (5e) et pourcentages (notion 285) absents.

## Contenu
- Cours (≈ 14 000 car., 4 figures) : barres (pas de graduation, estimation, comparer « de plus » / « fois plus »,
  majorité), circulaire (repères moitié/quart, angles, construction), courbe (lecture, évolution, ne pas inventer),
  tableau, choisir une représentation, proportions « a sur b », passer d'une représentation à l'autre, esprit critique
  (axe tronqué, conclusion abusive, parts qui dépassent le tout).
- Fiche ; 2 figures. 10 exercices : 3804, 3807, 3806 (D) ; 3811, 3818, 3815, 3819 (E) ; 3816, 3820 (P) ; 3821 (S).
  11 retirés (exercices_retires.txt).
- Données réelles arrondies : banquise arctique (NSIDC), normales de Paris.

## Contrôles
- verif_148.py : 26 contrôles, 0 échec. controle_pedagogie.py : conforme (corrigé moyen 3 019 car., 23 attention).
- verifier_notion.py --navigateur : OK ; controle_apercu.mjs : aucun problème.
- Import du 16/11 10 h 38 ; retrait des 11 Id (sauvegarde retirer_exercices_148_20261116-103840.json) ; export : 10 exercices.

## Reprise des schémas — 17/11 9 h 06
- 4 schémas ajoutés : 3 dans le cours (barres des déchets, proportions de deux clubs, du diagramme au tableau) et 1 dans le corrigé de 3815 Q3 (parts d'inscrits des trois classes).
- Contrôles : verif_148 26/0 ; controle_pedagogie conforme ; verifier_notion OK ; controle_apercu OK.
- MISE EN LIGNE le 17/11 à 9 h 06 (sauvegarde avant_import_20261117-090552.json).

## Reprise des schémas — 17/11 10 h 02
Relecture question par question : 5 schémas de lecture ajoutés dans les étapes (3804 Q1 lecture de la barre des moineaux et pas de 5 ; 3807 Q1 diamètre qui montre la moitié, parts et angles ; 3811 Q2 barres « au moins 2 livres » en vert ; 3818 Q3 hausse de 1990 à 2000 en orange ; 3820 Q5 ligne des 50 mm et 8 mois en vert). Énoncé 3804 corrigé : les étiquettes « moineau » et « mésange » se touchaient (barres espacées). Contrôles : pédagogie conforme, notion OK, aperçu OK, verif 26/26. Mis en ligne (sauvegarde avant_import_20261117-100204.json).

## Reprise des schémas — 17/11 23 h 12
105 calculs refaits, aucun faux ; « environ six fois la France » → « près de sept fois » (3,7 ÷ 0,55 ≈ 6,7) ; 1 erreur fréquente rangée (3806) ; 18 schémas vérifiés, aucun à refaire

## 01/12 — Transition texte → images (6e 20/26), en ligne à 16 h 01

- Corrigés des 10 exercices réécrits en entier (transition_148.py, ETAPES) : méthode, étape, résultat et erreur fréquente à chacune des 50 questions.
- 28 figures nouvelles : 4 dans le cours (lire le pas d'une graduation, « de plus » et « fois plus », repères du disque, lire une courbe dans les deux sens), 3 dans les énoncés (inscrits à l'AS par classe, disque et légende des animaux, comptage des papillons), 21 dans les corrigés (comparaisons de barres, tiers en bandes, huitième de disque, écart de températures, hausses et baisses mois par mois, livres lus par groupe, banquise et sa moitié, groupes égaux pour simplifier, ligne des deux tiers, 15° par élève, axe coupé à 94, saisons, comptages 2024-2025).
- Valeurs des diagrammes sur fond blanc ; étiquettes trop serrées séparées.
- Cours réécrit (14 771 → 4 657 car. lus, 11 figures) ; fiche : une troisième image (1 384 car.).
- Mesures : 0,62 image/question, 232 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_148.py = verif_148_origine.py (26) + verif_transition_148.py (259) ; aucun exercice retiré.
