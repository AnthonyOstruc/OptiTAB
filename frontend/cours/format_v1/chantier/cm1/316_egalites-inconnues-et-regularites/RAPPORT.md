# 316 — Égalités, inconnues et régularités

## Refonte du 11 novembre 2026

Travail direct par Codex, sans sous-agent, dans le GO de terminer tous les chapitres CM1 un par un et d’annoncer chaque publication vérifiée. Aucun git ni intervention dans les chantiers 6e et MPSI. AGENTS, consigne primaire, GUIDE, FORMAT et consigne de chapitre appliqués.

Source de production conservée dans `source_en_ligne/`, copie intégrale dans `sauvegardes/316_source_initiale/`. Conversion unique, puis réécriture du cours 317, de la fiche 255 et des exercices ; les encadrés initialement non fermés sont remplacés. Programme et livre/corrigé CM1 relus ; voir `COUVERTURE.md`.

Exercices gardés : 4347, 4348, 4350, 4351, 4354, 4355, 4357, 4358, 4359, 4360. Retraits : 4349, 4352, 4353, 4356, 4361, avec raisons dans `exercices_retires.txt`. Les calculs sont réintégrés dans les tâches gardées ; le déplacement spatial sera traité dans 329. L’ancien exercice 4361 possède une image : sa suppression doit être sauvegardée et incluse dans la cascade simulée. Trois images anciennes à remplacer, vingt-quatre créations pour vingt-sept emplacements.

## Pédagogie et figures

Sens de l’égalité, inconnues et lettre générique distingués. Programmes exécutés puis inversés, toujours limités à deux calculs. Suites à ajout ou multiplication, deux règles possibles et alternance. Les pesées utilisent l’élimination des objets communs par raisonnement ; les objets communs sont alignés sur les deux lignes. Les motifs distinguent ajout constant et ajout variable. Les allumettes partagées ne sont dessinées qu’une fois ; les nouvelles portions sont vertes. Les points des trois nouvelles lignes sont verts, les lignes déjà présentes restent bleues.

Vingt-sept figures compilées avec deux tâches et verrous partagés. Deux figures de pesées ajustées pour aligner les objets communs et espacer le sac et le signe plus avant la relecture téléphone.

## Contrôles

`verif_316.py` : 407 contrôles exacts et 107 calculs extraits. Inconnues résolues indépendamment avec substitution, programmes réellement exécutés, deux étapes contrôlées, suites prolongées, pesées et prix recalculés. Les propositions fausses à examiner sont explicitement vérifiées comme fausses. Analyse du TikZ effectif : valeurs, instructions, termes de suites, objets communs alignés, côtés uniques des carrés, couleurs des extensions, points et positions de chaque ligne, absence de doublons. Sources initiales et correspondances contrôlées.

Relecture des trois planches : aucune collision de texte, aucun chevauchement, chaque motif et nombre vérifiés. Validation navigateur et 64 vues contrôlées automatiquement : zéro problème. Relecture visuelle du cours entier sur téléphone, de la fiche et des dix énoncés et corrigés : figures lisibles, espaces suffisants, aucun débordement. Publication autorisée sur cette seule notion, après sauvegarde intégrale et simulation incluant l’image de l’exercice retiré.


### Publication vérifiée — 316

Mis en ligne et relu le 2026-11-11 à 11 h 43 (Paris). 1 cours, 1 fiche(s), 10 exercices ; 27 figures distinctes à 27 emplacements. **150 contrôles de relecture en production réussis** : titres, textes, énoncé affiché, dimensions, textes alternatifs et empreintes des images du stockage conformes aux fichiers validés.

Sauvegarde intégrale avant écriture : `316_integrale_avant_publication_20261111-114130.json` dans `sauvegardes/`. Sauvegarde automatique de l'import : voir `etat.json`. Retrait de 5 variantes, avec sauvegarde dans `format_v1/sauvegardes/`. Cascade simulée : {'curriculum.Exercice': 5, 'curriculum.ExerciceImage': 1}. Journaux : `316_simulation.log`, `316_publication.log`, `316_retrait.log`, `316_relecture_publication.log` et JSON de preuve.

## Refonte au niveau 6e du 16 novembre 2026 (coordinateur, « tout refaire » + « des schémas partout »)

- Avant : cours 4 810 car., corrigés 1 070 car. en moyenne, 0 « À retenir », 30 questions, fiche sans figure.
- Figures : 27 conservées (toutes vérifiées) + **14 nouvelles** : cours (balance qui penche 32/33, tableau N → prix, sauts de la suite +5, remonter un programme) et un schéma vert dans le corrigé de chaque question 4 (balance 25 + 17 = ? + 20, barre 600, remonter jusqu'à 25, du rang 1 au rang 10, alternance jusqu'au 11e terme, trois carrés de 9, tableau de prix, cinq boîtes et deux sacs, 46 allumettes, points de l'étape 8) ; fiche 255 : balance et programme.
- Cours 317 (≈ 14 000 car.), conforme à COUVERTURE.md (programmes à deux étapes au plus, pas de transformation formelle d'équations).
- Exercices : mêmes 10 Id ; 10 questions ajoutées (40) ; « À retenir », erreurs fréquentes et points méthode partout (corrigé moyen 3 072 car.).
- Contrôles : verif_316 609/0 (257 calculs) ; controle_pedagogie conforme ; verifier_notion --navigateur OK ; controle_apercu aucun problème.
- MISE EN LIGNE le 16/11 à 17 h 11 (sauvegarde avant_import_20261116-171126.json). **Arrêt demandé par le propriétaire après ce chapitre.**

## Reprise des schémas — 17/11 20 h 20
Calculs : 255 refaits, 0 faux (seule égalité fausse : la chaîne de Lou, voulue). 41 schémas relus : justes. Texte aligné sur le dessin (4355 : « le nombre 4 », pas un carré) ; 7 doublons retirés (4347, 4355, 4357, 4358) ; 8 erreurs fréquentes replacées.

## 01/12 — Transition texte → images (CM1 5/21), en ligne à 20 h 38

- Corrigés des 10 exercices réécrits en entier (transition_316.py, ETAPES) : une méthode, une étape, un résultat et une erreur fréquente à chacune des 40 questions ; un « À retenir » par exercice ; 148 calculs extraits et vérifiés par le contrôle.
- 15 figures nouvelles : 2 dans le cours (suite alternée + 6 / − 2 en chaîne de cases, deux règles possibles après 3 ; 6), 13 dans les corrigés (balance 32/33, deux égalités séparées, nombres cachés en barres, remonter un programme, ordre des étapes, suite A, deux règles après 4 ; 8, deux places = + 4, triangle en barre, nombre de boîtes, pesées alignées, dix carrés d'allumettes).
- Une figure refaite à la relecture : la suite alternée n'est plus placée sur une droite graduée (valeurs non rangées).
- figures.py : écriture de correspondance.json réservée au lancement direct.
- Cours réécrit (14 007 → 3 824 car., 13 figures) ; fiche : quatre images.
- Mesures : 0,82 image/question, 216 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_316.py = verif_316_origine.py (558) + verif_transition_316.py (262) ; MathJax 433 formules, 0 erreur ; aucun exercice retiré.
