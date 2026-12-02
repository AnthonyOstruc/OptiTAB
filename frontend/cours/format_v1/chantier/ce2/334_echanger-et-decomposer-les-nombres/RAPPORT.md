# 334 — Échanger et décomposer les nombres

## Refonte du 14 novembre 2026

Travail direct de l'agent principal seul. Source exportée en lecture seule, sauvegardée dans `334_source_initiale/source_en_ligne` avant conversion unique. Les deux encadrés objectifs mal fermés de la conversion sont remplacés par une rédaction complète ; titre de fiche aligné sur la notion.

Cours avec situation concrète, échanges dans les deux sens, collection non canonique, décompositions variées, chiffre/nombre de centaines et problème de lots complets. Fiche courte. Neuf identifiants conservés (4617 à 4625), tous réécrits ; 27 questions, méthode, raisonnement, résultat et erreur fréquente. Écriture, groupes entiers, ouverture d'un millier, retrait d'une dizaine à un millier rond, commande minimale, deux préparations d'une même quantité et diagnostic d'erreurs ont des objectifs distincts. Aucun exercice retiré ou créé.

24 figures natives compilées, deux anciennes images remplacées et 22 ajoutées. Les données restent bleues dans les énoncés et les réponses ajoutées sont vertes dans les corrigés. La collection de 35 groupes contient effectivement 3 milliers, 12 centaines, 4 dizaines et 16 unités.

## Validation avant publication

`verif_334.py` : **1 806 contrôles réussis**, dont 16 calculs extraits ; échanges, décompositions, minimum des lots, quantités et positions réellement dessinées, absence de chevauchement des carrés, maintien des neuf identifiants et des sources exportées. Vérification de format avec navigateur : OK ; 58 vues téléphone et ordinateur sans problème. Relecture visuelle des trois planches, des trois parties du cours, de la fiche, des neuf énoncés et corrigés et des solutions du premier et dernier exercice. Deux finitions : résultat initialement trop précoce retiré du schéma de lots, ponctuation isolée d'une longue formule remplacée par une formule centrée ; recompilation ciblée et nouvelles captures des exercices 4617 et 4623, contrôlées visuellement et sans problème. Dernière vérification de format : OK. Aucun chevauchement ou débordement observé. Les fichiers finaux priment sur le script initial de rédaction conservé comme historique.

Rubriques d’import normalisées sur des lignes séparées avant la simulation finale, sans changement du rendu. Simulation finale validée et sauvegarde intégrale créée avant publication.


### Publication vérifiée — 334

Mis en ligne et relu le 2026-11-14 à 00 h 10 (Paris). 1 cours, 1 fiche(s), 9 exercices ; 24 figures distinctes à 24 emplacements. **135 contrôles de relecture en production réussis** : titres, textes, énoncé affiché, dimensions, textes alternatifs et empreintes des images du stockage conformes aux fichiers validés.

Sauvegarde intégrale avant écriture : `334_integrale_avant_publication_20261114-000918.json` dans `sauvegardes/`. Sauvegarde automatique de l'import : voir `etat.json`. Retrait de 0 variantes, avec sauvegarde dans `format_v1/sauvegardes/`. Cascade simulée : {}. Journaux : `334_simulation.log`, `334_publication.log`, `334_retrait.log`, `334_relecture_publication.log` et JSON de preuve.

## Reprise des schémas — 17/11 19 h 04
Cours → 14 067 car. (nouvelle partie VI « Bilan ») ; 9 questions 4 (36 questions) ; corrigé moyen → 3 030 car. ; 9 « À retenir » ; 13 schémas ajoutés (3 cours, 1 fiche, 9 questions 4) ; verif_334 1 921/0 ; controle_pedagogie conforme

## 01/12 — Transition texte → images (CE2 2/36), en ligne à 23 h 02

- Corrigés des 9 exercices réécrits en entier (transition_334.py, ETAPES) : une méthode, une étape, un résultat et une erreur fréquente à chacune des 36 questions ; un « À retenir » par exercice.
- 19 figures nouvelles : 4 dans le cours (contenu de chaque groupe, quantité conservée après ouverture, 2 506 groupé de deux façons, boîtes de dix), 15 dans les corrigés (tableaux d'échanges, groupes entiers et restes, préparations de perles, retrait d'une dizaine, besoin rond de feuilles).
- Cours réécrit (→ 3 328 car., 12 figures) ; fiche : cinq images (1 206 car.).
- Mesures : 0,92 image/question, 193 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_334.py = verif_334_origine.py (1 975, 50 calculs extraits) + verif_transition_334.py (251) ; aucun exercice retiré.
