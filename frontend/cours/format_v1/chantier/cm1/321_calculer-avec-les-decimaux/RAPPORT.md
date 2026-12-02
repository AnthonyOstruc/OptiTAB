# 321 — Calculer avec les décimaux

## Refonte du 11 novembre 2026

Travail par l'agent principal seul. Source initiale conservée dans `sauvegardes/321_source_initiale/`. Cours 322, fiche 260 et dix exercices réécrits au format v1 ; cinq variantes à retirer sont motivées dans `exercices_retires.txt`.

Progression : calcul mental, addition, soustraction avec échanges, changement de rang, produit par un entier à un chiffre, compléments, puis problèmes de monnaie, ruban, distances et synthèse. Chaque question possède méthode, étapes et résultat ; les corrigés signalent les erreurs fréquentes et contrôlent les résultats.

Les 28 figures natives ont été compilées puis relues sur les quatre planches : alignements, virgules, retenues, flèches, proportions et espacement contrôlés. Aucun résultat ajouté aux énoncés ; réponses vertes dans les corrigés. Les exemples du cours diffèrent des exercices.

`verif_321.py` : 442 contrôles réussis, dont 104 calculs extraits des textes ; conservations, données réellement dessinées, retenues, rangs et correspondance des images vérifiés. Le seuil de comptage initial du vérificateur a été ajusté au nombre effectivement extractible, sans modifier les calculs.

Contrôle navigateur sans problème. Captures téléphone et ordinateur : 64 vues contrôlées sans débordement, formule en erreur ou image manquante. Les trois parties du cours, la fiche, les dix énoncés et les dix corrigés détaillés ont été regardés sur téléphone. Les solutions courtes des premier et dernier exercices ont aussi été relues. Après la correction du prix écrit 5,6 dans l'énoncé de synthèse (pour rendre l'erreur de Tom cohérente), sa figure a été recompilée et ses six vues revérifiées : aucun problème. Espacement et lisibilité validés.

Prêt pour sauvegarde complète, simulation puis publication limitée à la notion 321 et ses cinq retraits explicites.


### Publication vérifiée — 321

Mis en ligne et relu le 2026-11-11 à 14 h 49 (Paris). 1 cours, 1 fiche(s), 10 exercices ; 28 figures distinctes à 28 emplacements. **153 contrôles de relecture en production réussis** : titres, textes, énoncé affiché, dimensions, textes alternatifs et empreintes des images du stockage conformes aux fichiers validés.

Sauvegarde intégrale avant écriture : `321_integrale_avant_publication_20261111-144825.json` dans `sauvegardes/`. Sauvegarde automatique de l'import : voir `etat.json`. Retrait de 5 variantes, avec sauvegarde dans `format_v1/sauvegardes/`. Cascade simulée : {'curriculum.Exercice': 5}. Journaux : `321_simulation.log`, `321_publication.log`, `321_retrait.log`, `321_relecture_publication.log` et JSON de preuve.

## Refonte au niveau 6e du 16 novembre 2026 (coordinateur, « tout refaire » + « des schémas partout »)

- Avant : cours ≈ 5 900 car., corrigés ≈ 1 300 car. en moyenne, 0 « À retenir », 30 questions, fiche avec une seule figure.
- Figures : 28 conservées (vérifiées) + **13 nouvelles** : cours (regrouper 3,7 + 0,3 = 4, échanges par dix unité/dixièmes/centièmes, quatre morceaux de 6,24 m) et un schéma vert dans le corrigé de chaque question 4 (boulier 3,52 + 0,04, addition posée 6,58 + 2,70, soustraction 7,00 − 2,64 avec échanges, 5,2 ÷ 10, produit 2,35 × 4, bande 0,72 + 0,28, paliers 13,80 → 20, ruban 3,5 m, jour 4 = 2,8 + 1,25 km, addition 11,20 + 2,14) ; fiche 260 : deux figures.
- Cours 322 (≈ 14 000 car.), conforme à COUVERTURE.md (multiplicateur entier < 10, pas de produit de deux décimaux, pas de millièmes) ; schémas dans chaque partie.
- Exercices : mêmes 10 Id ; 10 questions ajoutées (40) ; « À retenir », erreurs fréquentes et points méthode partout (corrigé moyen ≈ 3 020 car.).
- Contrôles : verif_321 633/0 (244 calculs) ; controle_pedagogie conforme ; verifier_notion --navigateur OK ; controle_apercu aucun problème.
- MISE EN LIGNE le 16/11 à 19 h 40 (sauvegarde avant_import_20261116-194040.json).

## Reprise des schémas — 17/11 20 h 36
88 calculs refaits justes ; 30 figures relues ; échanges ajoutés en vert dans le corrigé de 4423 (10,00 − 3,48) ; 2 erreurs fréquentes en double retirées, 1 scindée (4436) ; 9 replacées ; 633 contrôles OK

## 01/12 — Transition texte → images (CM1 10/21), en ligne à 21 h 23

- Corrigés des 10 exercices réécrits en entier (transition_321.py, ETAPES) : une méthode, une étape, un résultat et une erreur fréquente à chacune des 40 questions ; un « À retenir » par exercice ; 150 calculs extraits et vérifiés par le contrôle.
- 15 figures nouvelles : 2 dans le cours (estimation 20,7 / 21, complément jusqu'à 10 par paliers), 13 dans les corrigés (dizaines et centaines, boulier + 0,2, addition posée de trois nombres, soustraction 8 − 2,35 avec échanges, ÷ 10 et × 10, 17,3 × 8 posé, regroupement, complément de 4,76, somme payée reconstituée, ruban et reste de 0,05 m, objectif de 10 km, trois carnets).
- Relecture : une figure reprise (texte trop serré dans la barre des 10 km) ; trois erreurs fréquentes reformulées (aucune égalité fausse, aucun millième) ; contrôle de toutes les formules en une passe ajouté à la chaîne (toutes_formules.py).
- Publication avec relance automatique de l'import s'il ne se fait pas (publier_chapitre.sh).
- Cours réécrit (14 174 → 3 594 car., 12 figures) ; fiche : quatre images.
- Mesures : 0,82 image/question, 201 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_321.py = verif_321_origine.py (601) + verif_transition_321.py (259) ; MathJax 399 formules, 0 erreur ; aucun exercice retiré.
