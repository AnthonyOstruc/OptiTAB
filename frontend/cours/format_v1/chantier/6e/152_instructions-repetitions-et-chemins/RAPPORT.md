# Notion 152 — Instructions, répétitions et chemins (6e) — refonte du 2026-11-16

Fait directement par le coordinateur (consigne du 11/11 : plus d'agents).

## Programme (BO n° 16 du 17/04/2025)
Initiation à la pensée informatique, 6e : identifier une instruction / une séquence ; produire et exécuter une séquence ;
répéter à la main une séquence ; programmer la construction d'un chemin simple ; entrées, sorties, répétitions ; avec ou
sans machine (Scratch), tableur pour les suites. Conditions (« si ») non abordées (cycle 4).

## Contenu
- Cours (≈ 14 000 car., 5 figures) : instructions, séquences, ordre, algorithmes du quotidien, informatique débranchée,
  chemins sur quadrillage, entrée / sortie / variable, événement de départ, lutin (scène, avancer / tourner), répétition,
  polygones réguliers, répétitions imbriquées, tableur, tester et déboguer, comparer deux programmes.
- Fiche ; 2 figures. 10 exercices : 3608, 3611, 3609 (D) ; 3613, 3615, 3616, 3612 (E) ; 3617, 3623 (P) ; 3628 (S).
  11 retirés (exercices_retires.txt).
- 25 figures : vrais blocs Scratch 3 (module scratch.py repris de la notion 248), tracés produits par l'exécution des
  scripts ; quadrillages calculés à partir des codes de flèches.

## Contrôles
- verif_152.py : 22 contrôles, 0 échec (scripts exécutés, positions / directions / longueurs, plus court chemin par
  parcours en largeur, obstacle rencontré au bon moment).
- controle_scratch.py : 12 figures de blocs conformes. controle_pedagogie.py : conforme.
- verifier_notion.py --navigateur : OK ; controle_apercu.mjs : aucun problème.
- Import du 16/11 11 h 43 ; retrait des 11 Id (sauvegarde retirer_exercices_152_20261116-114345.json) ; export : 10 exercices.

## Reprise des schémas — 17/11 9 h 20
- 3 schémas ajoutés : 2 dans le cours (partie I, l'ordre des instructions ; partie VI, triangle ouvert ou fermé selon le virage) et 1 dans le corrigé de 3608 Q2 (la séquence de la tartine).
- Contrôles : verif_152 22/0 ; controle_pedagogie conforme ; verifier_notion OK ; controle_apercu OK.
- MISE EN LIGNE le 17/11 à 9 h 20 (sauvegarde avant_import_20261117-092011.json).

## Reprise des schémas — 17/11 10 h 11
Relecture question par question : 2 schémas ajoutés (3609 Q5, programme remonté : 31 − 4 = 27, 27 ÷ 3 = 9 ; 3612 Q2, six bonds de 5 sur une droite graduée, un par tour). Contrôles : pédagogie conforme, notion OK, aperçu OK, verif 22/22. Mis en ligne (sauvegarde avant_import_20261117-101108.json).

## Reprise des schémas — 17/11 23 h 18
32 calculs refaits, aucun faux ; chemins exécutés case par case sur les grilles, scripts et tracés concordants ; phrase hésitante affirmée après vérification sur la grille (3623) ; 20 schémas vérifiés, aucun à refaire

## 01/12 — Transition texte → images (6e 24/26), en ligne à 16 h 35

- Corrigés des 10 exercices réécrits en entier (transition_152.py, ETAPES) : méthode, étape, résultat et erreur fréquente à chacune des 50 questions.
- 24 figures nouvelles : 4 dans le cours (orientations du lutin, repère de la scène, valeurs successives d'une variable, instructions exécutées par une répétition), 1 dans l'énoncé du 3608 (les cinq cartes de Lina), 19 dans les corrigés (séquences possibles et impossibles, flèches comptées, valeurs de r, tracés du lutin issus de l'exécution réelle des scripts, côté ajouté en orange, script sans répétition, script modifié, escaliers à 6 marches et à marches hautes, chemin sans obstacle, frise de cinq carrés).
- Chaque tracé vient de l'exécution du script par scratch.executer : aucune position placée à la main.
- Cours réécrit (14 832 → 4 627 car. lus, 11 figures) ; fiche : une troisième image (1 341 car.).
- Mesures : 0,64 image/question, 201 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_152.py = verif_152_origine.py (22) + verif_transition_152.py (262) ; aucun exercice retiré.
