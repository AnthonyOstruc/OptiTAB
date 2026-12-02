# 329 — Solides, patrons et espace

## Refonte du 13 novembre 2026

Agent principal seul. Source initiale conservée dans `sauvegardes/329_source_initiale/` avant conversion unique. Cours 330 réécrit, ancien encadré objectifs non fermé remplacé ; fiche 268 réécrite avec le titre exact de la notion.

Dix exercices distincts, trente et une questions et cinq retraits motivés. Sept solides sont effectivement présentés à nommer. Les quatre polyèdres sont décrits et fabriqués dans des activités à pièces compatibles. Trois dispositions de patron sont testées ; une amorce est complétée ; un patron est construit à l'arête donnée ; les paires opposées sont obtenues par pliage. Le dé est intégré à ce travail. L'assemblage a des hauteurs explicites qui lèvent l'ambiguïté des cubes cachés ; deux comptages et des vues sont comparés. Le plan de ville et le programme sur quadrillage suivent départ et orientation. Le repérage A1-C1-C3 de l'ancien 4361 est repris dans 4555.

Le script vérifie indépendamment les orientations des six faces après pliage, la compatibilité géométrique des pièces de carton, les nombres d'éléments des polyèdres et les états successifs des déplacements. Les constructions physiques restent des activités d'élève, pas des manipulations prétendument réalisées par l'assistant.

Trente-cinq figures natives compilées et relues sur quatre planches puis sur téléphone. Les arêtes cachées du prisme ont été séparées des traits pleins ; les lieux des plans sont marqués à leurs adresses exactes avec légendes déportées ; les légendes des modèles ont été espacées. Les trois figures de solides courbes, volontairement en colonne, sont étroites mais leurs dessins et noms sont bien lisibles sur téléphone. Les 424 contrôles exacts réussissent, dont 17 calculs extraits des textes. Format et navigateur : aucun problème ; 64 vues téléphone et ordinateur sans débordement, formule en erreur ou image manquante. Le tableau du cours, trop large à la première relecture manuelle, a été réparti en deux tableaux entièrement visibles puis contrôlé à nouveau. Relecture des quatre parties du cours, de la fiche, des dix énoncés et corrigés détaillés et de deux solutions terminée ; les longues captures ont été découpées en vues locales de contrôle pour garder les textes lisibles lors de la relecture. Deux clarifications finales du vocabulaire des déplacements ont été recapturées sur téléphone et ordinateur. Chapitre prêt pour sauvegarde complète, simulation puis publication contrôlée.


### Publication vérifiée — 329

Mis en ligne et relu le 2026-11-13 à 19 h 52 (Paris). 1 cours, 1 fiche(s), 10 exercices ; 35 figures distinctes à 35 emplacements. **174 contrôles de relecture en production réussis** : titres, textes, énoncé affiché, dimensions, textes alternatifs et empreintes des images du stockage conformes aux fichiers validés.

Sauvegarde intégrale avant écriture : `329_integrale_avant_publication_20261113-194942.json` dans `sauvegardes/`. Sauvegarde automatique de l'import : voir `etat.json`. Retrait de 5 variantes, avec sauvegarde dans `format_v1/sauvegardes/`. Cascade simulée : {'curriculum.Exercice': 5, 'curriculum.ExerciceImage': 4}. Journaux : `329_simulation.log`, `329_publication.log`, `329_retrait.log`, `329_relecture_publication.log` et JSON de preuve.

## Refonte au niveau 6e du 16 novembre 2026 (coordinateur, « tout refaire » + « des schémas partout »)

- Avant : cours ≈ 7 500 car., corrigés ≈ 1 700 car. en moyenne, 0 « À retenir », 31 questions (4545 en avait déjà 4), fiche avec une seule figure, partie II du cours sans schéma.
- Figures : 35 conservées (vérifiées) + **12 nouvelles** : cours (face, arête, sommet sur un cube ; pièces d'un pavé de 5 × 3 × 2 cm ; six carrés qui ne forment pas un patron) et un schéma vert dans le corrigé de chaque nouvelle question 4 (objets du quotidien, squelette de 60 cm, pièces d'une boîte 6 × 2 × 2, bande de six carrés, F sous D, dé A = 4 / C = 3, plan de hauteurs de 6 cubes, trajet D3 → D1, programme E2 → G3) ; fiche 268 : deux figures.
- Cours 330 (≈ 14 050 car.), conforme à COUVERTURE.md ; schéma dans chaque partie.
- Exercices : mêmes 10 Id ; 9 questions ajoutées (40 ; 4545 garde ses 4) ; « À retenir », erreurs fréquentes et points méthode partout (corrigé moyen ≈ 3 100 car.).
- Contrôles : verif_329 495/0 (40 calculs) ; controle_pedagogie conforme ; verifier_notion --navigateur OK ; controle_apercu aucun problème.
- MISE EN LIGNE le 16/11 à 21 h 09 (sauvegarde avant_import_20261116-210904.json).

## Reprise des schémas — 17/11 20 h 57
37 calculs refaits justes ; 47 figures relues (patrons pliés, trajets rejoués) ; pièces du prisme remises à la même échelle (4545) ; 2 erreurs fréquentes en double retirées ; 1 répétition retirée ; 7 replacées ; 492 contrôles OK

## 01/12 — Transition texte → images (CM1 18/21), en ligne à 22 h 23

- Corrigés des 10 exercices réécrits en entier (transition_329.py, ETAPES) : une méthode, une étape, un résultat et une erreur fréquente à chacune des 40 questions ; un « À retenir » par exercice.
- 12 figures nouvelles : 3 dans le cours (deux familles de solides, adresse d'une case, codes de déplacement), 9 dans les corrigés (squelettes du cube, faces arêtes sommets, pyramide, prisme, faces opposées du dé, cubes à compléter, retour codé, trajet du musée, demi-tour et recul).
- Cours réécrit (14 112 → 3 556 car., 12 figures) ; fiche : quatre images.
- Mesures : 0,82 image/question, 232 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_329.py = verif_329_origine.py (539) + verif_transition_329.py (260) ; trajets codés recalculés pas à pas ; MathJax 167 formules, 0 erreur ; aucun exercice retiré.
