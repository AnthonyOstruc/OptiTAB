# 327 — Triangles et quadrilatères

## Refonte du 13 novembre 2026

Travail de l'agent principal seul. Source initiale conservée dans `sauvegardes/327_source_initiale/`, puis conversion unique. Le cours 328 remplace notamment l'ancien encadré objectifs non fermé ; la fiche 266 prend le titre exact de la notion.

Dix exercices et trente questions, progression découverte, entraînement, problème et synthèse. Les propriétés de côtés, parallélisme et angles sont travaillées avec les définitions, codes et instruments. Les exercices de construction restent distincts : isocèle, équilatéral avec programme en désordre, rectangle, triangle rectangle, carré incliné et cercle, losange au compas, trois supports, assemblage. Les anciennes méthodes génériques ou inadaptées sont remplacées par des consignes précises. Cinq retraits motivés dans `exercices_retires.txt`.

La capacité de l'ancien 4509 de 326 est reprise dans 4524 : rectangle quadrillé de cinq intervalles sur trois et diagonale, triangle sur papier pointé, puis construction sur papier uni. Le corrigé explique le comptage des intervalles et les contrôles. Les figures d'énoncé ne portent pas les constructions ou codes demandés ; les compléments du corrigé sont verts.

Vingt-sept figures natives compilées, relues sur trois planches puis sur téléphone. L'espacement des légendes, le placement d'un sommet nommé au-dessus des arcs et l'alignement exact du quadrillage ont été corrigés avant validation. Un échec transitoire du cache de police pour le contrôle sans texte d'une figure a été résolu par recompilation de cette seule figure, sans modification de l'outil partagé. Les 352 contrôles exacts réussissent. Format et navigateur : aucun problème. Les 64 vues téléphone et ordinateur ne présentent ni débordement, ni formule en erreur, ni image manquante. Les quatre parties du cours, la fiche, les dix énoncés, les dix corrigés détaillés et deux solutions ont été relus visuellement sur téléphone. Chapitre prêt pour sauvegarde complète, simulation et publication contrôlée.


### Publication vérifiée — 327

Mis en ligne et relu le 2026-11-13 à 16 h 15 (Paris). 1 cours, 1 fiche(s), 10 exercices ; 27 figures distinctes à 27 emplacements. **150 contrôles de relecture en production réussis** : titres, textes, énoncé affiché, dimensions, textes alternatifs et empreintes des images du stockage conformes aux fichiers validés.

Sauvegarde intégrale avant écriture : `327_integrale_avant_publication_20261113-161416.json` dans `sauvegardes/`. Sauvegarde automatique de l'import : voir `etat.json`. Retrait de 5 variantes, avec sauvegarde dans `format_v1/sauvegardes/`. Cascade simulée : {'curriculum.Exercice': 5}. Journaux : `327_simulation.log`, `327_publication.log`, `327_retrait.log`, `327_relecture_publication.log` et JSON de preuve.

## Refonte au niveau 6e du 16 novembre 2026 (coordinateur, « tout refaire » + « des schémas partout »)

- Avant : cours ≈ 7 600 car., corrigés ≈ 1 600 car. en moyenne, 0 « À retenir », 30 questions, fiche avec une seule figure.
- Figures : 27 conservées (vérifiées) + **13 nouvelles** : cours (polygones ou non, triangle rectangle isocèle, étapes de construction d'un rectangle) et un schéma vert dans le corrigé de chaque question 4 (KLM rectangle isocèle, figure 4 carré, isocèle 4-4-3, équilatéral de 4 cm, UVW rectangle isocèle, carré EFGH et diagonales, deux cercles à ne pas confondre, losange de 5 cm, carré 4 × 4 sur quadrillage, assemblage rectangle + triangle de 26 cm) ; fiche 266 : deux figures.
- Cours 328 (≈ 14 100 car.), conforme à COUVERTURE.md (pas de degrés, pas de Pythagore) ; schéma dans chaque partie.
- Exercices : mêmes 10 Id ; 10 questions ajoutées (40) ; « À retenir », erreurs fréquentes et points méthode partout (corrigé moyen ≈ 3 100 car.).
- Contrôles : verif_327 419/0 ; controle_pedagogie conforme ; verifier_notion --navigateur OK ; controle_apercu aucun problème.
- MISE EN LIGNE le 16/11 à 20 h 48 (sauvegarde avant_import_20261116-204822.json).

## Reprise des schémas — 17/11 20 h 53
21 calculs refaits justes ; 30 figures relues (proportions et codes vérifiés) ; point « diagonales » remis sous la bonne question (4519) ; 3 erreurs fréquentes réécrites ou retirées (4514, 4521, 4524) ; 8 replacées ; 419 contrôles OK

## 01/12 — Transition texte → images (CM1 16/21), en ligne à 22 h 09

- Corrigés des 10 exercices réécrits en entier (transition_327.py, ETAPES) : une méthode, une étape, un résultat et une erreur fréquente à chacune des 40 questions ; un « À retenir » par exercice ; 18 calculs extraits et vérifiés.
- 16 figures nouvelles : 3 dans le cours (triangle isocèle, losange, le carré à la fois rectangle et losange), 13 dans les corrigés (vérifier un triangle sans code, côtés opposés et angles, rectangle et ses diagonales, croquis et angles du triangle isocèle, ordre des actions, compas ouvert à 4 cm, angle droit en R, croquis et côtés parallèles du rectangle, carré incliné, sommet C du losange, figures sur papier uni).
- Relecture : quatre figures reprises (texte débordant des cases, arcs qui touchaient le titre, arc peu lisible, étiquette collée).
- Cours réécrit (14 056 → 3 712 car., 12 figures) ; fiche : quatre images.
- Mesures : 0,82 image/question, 251 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_327.py = verif_327_origine.py (481) + verif_transition_327.py (257) ; MathJax 144 formules, 0 erreur ; aucun exercice retiré.
