# 335 — Comparer, ranger et graduer

## Refonte du 14 novembre 2026

Agent principal seul. Source exportée conservée en lecture seule, sauvegardée avant conversion unique dans `335_source_initiale/source_en_ligne`. Les anciens objectifs mal fermés sont remplacés ; cours 336 et fiche 274 réécrits. Titre de fiche aligné sur la notion.

Neuf exercices distincts, 27 questions, conservant les identifiants 4626 à 4634 : graduation de cent en cent, signes dont égalité, cinq cartes dans les deux ordres, encadrement à trois échelles, deux pas différents, lecture et placement, numéros strictement intérieurs avec cas impossible, point et distance depuis zéro, synthèse de deux erreurs. Toutes les corrections expliquent la méthode, les étapes, le résultat et une erreur fréquente, avec solution courte séparée.

24 figures compilées : cinq dans le cours, une dans la fiche, deux par exercice. Quatre anciennes images seront remplacées et vingt ajoutées. Énoncés sans réponses ajoutées, corrections en vert, étiquettes de graduations alternées sur deux lignes pour rester lisibles. Non publié.

## Pause demandée par le propriétaire — 14 novembre 2026

707 contrôles exacts réussis, dont 14 calculs extraits. Format + navigateur OK ; après finition des espaces insécables, format OK et 58 vues téléphone/ordinateur sans problème détecté. Compilation complète après reprise ciblée d'une erreur de cache LuaTeX. Trois planches regardées, cours et fiche relus visuellement, exercices 1 à 6 énoncé/étapes et solution 1 regardés. Il reste la relecture visuelle finale des exercices 7 à 9, solution 9, puis la sauvegarde/simulation/publication et la relecture en production. Ne pas marquer prêt ni importé à ce stade. Point de reprise détaillé : `format_v1/REPRISE_PRIMAIRE.md`. Aucun processus de cette tâche laissé en cours.

## Reprise et validation finale — 14 novembre 2026

Reprise explicitement autorisée. Relecture des exercices 7, 8 et 9, énoncés et étapes, de la solution 9 et de l'énoncé 1 avec espaces insécables : correcte. Finition de lisibilité : nombres des axes en 16 points et noms des points en 14 points ; quinze figures d'axes recompilées, 2 puis 13 productions réussies. Trois planches complètes régénérées et regardées ; aucun chevauchement. L'image point_corrige fait 912 pixels, légèrement au-dessus du conseil de 900 : elle se réduit correctement sur téléphone et ses nombres restent lisibles ; aucune coupure observée.

`verif_335.py` : **707 contrôles réussis**, 14 calculs extraits. `335_verification_axes.log` : format et navigateur OK. `335_captures_axes.log` : **58 vues téléphone et ordinateur, aucun problème détecté**. Nouvelles captures du cours (axes et origine), des corrigés 1, 4, 6, 7, 8 et 9 regardées à taille téléphone après agrandissement : espacements conservés, étiquettes lisibles et réponses vertes. Les figures sans axes et leurs textes ne changent pas depuis leur précédente relecture. Chapitre prêt à publier avec sauvegarde intégrale et simulation préalables.


### Publication vérifiée — 335

Mis en ligne et relu le 2026-11-14 à 09 h 17 (Paris). 1 cours, 1 fiche(s), 9 exercices ; 24 figures distinctes à 24 emplacements. **135 contrôles de relecture en production réussis** : titres, textes, énoncé affiché, dimensions, textes alternatifs et empreintes des images du stockage conformes aux fichiers validés.

Sauvegarde intégrale avant écriture : `335_integrale_avant_publication_20261114-091447.json` dans `sauvegardes/`. Sauvegarde automatique de l'import : voir `etat.json`. Retrait de 0 variantes, avec sauvegarde dans `format_v1/sauvegardes/`. Cascade simulée : {}. Journaux : `335_simulation.log`, `335_publication.log`, `335_retrait.log`, `335_relecture_publication.log` et JSON de preuve.

## Reprise des schémas — 17/11 19 h 12
Cours 4 783 → 14 171 car. (partie VI « Bilan : comparer de trois façons ») ; 9 questions 4 (36) ; corrigé moyen 1 167 → 3 043 car. ; 9 « À retenir » ; 12 schémas ajoutés (2 cours, 1 fiche, 9 questions 4) ; verif_335 889/0 ; erreurs volontaires écrites en mots

## 01/12 — Transition texte → images (CE2 3/36), en ligne

- Corrigés des 9 exercices réécrits en entier (transition_335.py, ETAPES) : une méthode, une étape, un résultat et une erreur fréquente à chacune des 36 questions ; un « À retenir » par exercice.
- 20 figures nouvelles : 5 dans le cours (premier rang différent, nombre de chiffres, croissant et décroissant, six traits et cinq intervalles, placer un nombre), 15 dans les corrigés (graduations lues et complétées, rangs décisifs, intercalations, encadrements, passages du millier, bornes exclues, distances depuis l'origine).
- Cours réécrit (→ 3 171 car., 12 figures) ; fiche : cinq images (1 267 car.).
- Mesures : 0,92 image/question, 194 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_335.py = verif_335_origine.py (881, 53 calculs extraits) + verif_transition_335.py (250) ; aucun exercice retiré.
