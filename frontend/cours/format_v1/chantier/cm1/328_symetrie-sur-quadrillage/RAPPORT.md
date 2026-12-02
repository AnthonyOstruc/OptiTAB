# 328 — Symétrie sur quadrillage

## Refonte du 13 novembre 2026

Agent principal seul. Source initiale conservée dans `sauvegardes/328_source_initiale/` avant conversion unique. Cours 329 entièrement réécrit ; ancien encadré objectifs non fermé remplacé. Fiche 267 réécrite avec le titre exact de la notion.

Dix exercices, trente questions et cinq retraits motivés. Progression du pliage et de la reconnaissance aux points, segments, compléments sur quadrillage et papier pointé, diagnostic d'erreur, cases colorées, double axe, puis triangle de synthèse. Les détails intérieurs sont toujours pris en compte. Les constructions de segments et triangles restent d'un seul côté d'un axe horizontal ou vertical ; les axes inclinés relèvent seulement de la reconnaissance par pliage.

Vingt-cinq figures natives compilées, avec énoncés sans réponses et compléments verts dans les corrigés. Les noms de points proches du pli, des segments ou des correspondances ont été déplacés ; les légendes des trois tests de pliage ont été espacées. Relecture des trois planches finales, puis des trois parties du cours, de la fiche, des dix énoncés et corrigés détaillés et de deux solutions sur téléphone terminée. Les 495 contrôles exacts réussissent, dont 14 calculs extraits des textes et le contrôle des neuf axes réellement dessinés. Format et navigateur : aucun problème. Les 64 vues téléphone et ordinateur ne présentent ni débordement, ni formule en erreur, ni image manquante. Chapitre prêt pour sauvegarde complète, simulation et publication contrôlée.


### Publication vérifiée — 328

Mis en ligne et relu le 2026-11-13 à 16 h 31 (Paris). 1 cours, 1 fiche(s), 10 exercices ; 25 figures distinctes à 25 emplacements. **144 contrôles de relecture en production réussis** : titres, textes, énoncé affiché, dimensions, textes alternatifs et empreintes des images du stockage conformes aux fichiers validés.

Sauvegarde intégrale avant écriture : `328_integrale_avant_publication_20261113-162905.json` dans `sauvegardes/`. Sauvegarde automatique de l'import : voir `etat.json`. Retrait de 5 variantes, avec sauvegarde dans `format_v1/sauvegardes/`. Cascade simulée : {'curriculum.Exercice': 5}. Journaux : `328_simulation.log`, `328_publication.log`, `328_retrait.log`, `328_relecture_publication.log` et JSON de preuve.

## Refonte au niveau 6e du 16 novembre 2026 (coordinateur, « tout refaire » + « des schémas partout »)

- Avant : cours ≈ 5 600 car., corrigés ≈ 1 450 car. en moyenne, 0 « À retenir », 30 questions, fiche avec une seule figure, partie III du cours sans schéma.
- Figures : 25 conservées (vérifiées) + **13 nouvelles** : cours (triangle et son symétrique, symétrique retourné contre copie glissée, motif complété suivant deux axes) et un schéma vert dans le corrigé de chaque question 4 (dessin 4 avec deux points, axes du losange, D′, segment [C′D′], demi-sapin complété, R′ sur papier pointé, triangle GHI, trois cases contre le pli, point M et ses trois images, triangle au-dessus d'un axe horizontal) ; fiche 267 : deux figures.
- Cours 329 (≈ 14 100 car.), conforme à COUVERTURE.md (axes horizontaux ou verticaux pour les constructions ; inclinés seulement pour reconnaître) ; schéma dans chaque partie.
- Exercices : mêmes 10 Id ; 10 questions ajoutées (40) ; « À retenir », erreurs fréquentes et points méthode partout (corrigé moyen ≈ 3 010 car.).
- verif_328 : contrôle « exactement 14 calculs » assoupli en « au moins 14 » (les nouveaux textes en contiennent 28, tous exacts).
- Contrôles : verif_328 560/0 ; controle_pedagogie conforme ; verifier_notion --navigateur OK ; controle_apercu aucun problème.
- MISE EN LIGNE le 16/11 à 20 h 58 (sauvegarde avant_import_20261116-205815.json).

## Reprise des schémas — 17/11 20 h 55
29 calculs refaits justes ; 30 figures relues (chaque image recomptée au carreau près) ; note pour l'enseignant retirée des erreurs fréquentes (4528) ; 3 doublons retirés ; 5 erreurs fréquentes propres à la question ajoutées ; 6 replacées ; 561 contrôles OK

## 01/12 — Transition texte → images (CM1 17/21), en ligne à 22 h 18

- Corrigés des 10 exercices réécrits en entier (transition_328.py, ETAPES) : une méthode, une étape, un résultat et une erreur fréquente à chacune des 40 questions ; un « À retenir » par exercice ; 23 calculs extraits et vérifiés.
- 18 figures nouvelles : 5 dans le cours (pliage d'une maison, même distance au pli, axe horizontal, point du pli fixe, cases jumelles), 13 dans les corrigés (diagonale du rectangle qui n'est pas un axe, axes du carré et du rectangle, distances AA' et BB', point une ligne trop haut, même colonne, sommets et largeurs de la maison, intervalles sur papier pointé, contrôle de X, cases correspondantes, premier reflet du motif, copie glissée fausse pour F).
- Lisibilité : les deux figures signalées « LISIBILITÉ À REPRENDRE » (328_cours_glisser, tr4530_q2) corrigées, étiquettes sorties des traits du quadrillage ; republication du chapitre après correction.
- Cours réécrit (14 060 → 3 748 car., 12 figures) ; fiche : quatre images.
- Mesures : 0,82 image/question, 244 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_328.py = verif_328_origine.py (626) + verif_transition_328.py (260) ; MathJax 119 formules, 0 erreur ; aucun exercice retiré.
