# 322 — Longueurs et périmètres

## Refonte du 11 novembre 2026

Agent principal seul. Source initiale copiée dans `sauvegardes/322_source_initiale/` avant conversion unique. Deux anciens encadrés non fermés sont remplacés avec la réécriture complète du cours 323 et de la fiche 261.

Dix exercices réécrits, cinq variantes retirées explicitement. Progression : repères, règle décalée, conversions, comparaison, mesure d'une construction, reports au compas, puis problèmes de jardin, photo, figures de même périmètre et cadre à construire. Les problèmes distinguent les données connues, les étapes et la réponse avec unité.

Vingt-six figures natives, énoncés sans résultats ajoutés, corrigés complétés en vert. Figures à proportions cohérentes, jardin annoncé sans échelle. Les tâches de mesurage se font sur papier pour éviter la confusion avec le redimensionnement des écrans.

## Finition et contrôles du 13 novembre 2026

`verif_322.py` : 317 contrôles réussis, dont 50 calculs extraits des textes. Conversions, périmètres, comparaison des stocks, côtés réellement dessinés du triangle, 71 graduations des règles et reports bout à bout vérifiés. La source initiale reste intacte.

26/26 figures compilées. Les trois planches ont été regardées ; les figures retouchées ont ensuite été regardées individuellement. La comparaison au compas a été clarifiée : départs O et O' alignés verticalement sur deux lignes parallèles. Sa mise en page a été resserrée horizontalement pour agrandir les lettres sur téléphone. Le carré et le rectangle ont été disposés verticalement pour améliorer leur lisibilité. Les sommets ABCD sont ajoutés au cadre.

Un premier contrôle navigateur avait été lancé avant la fin de la compilation : il signalait des images encore absentes. Après compilation complète et corrections, nouveau contrôle navigateur et captures finales : aucun problème. Les 64 vues téléphone/ordinateur ont zéro débordement, formule en erreur ou image manquante. Cours complet, fiche, dix énoncés et dix corrigés détaillés relus sur téléphone ; toutes les vues modifiées ont été revues après correction. Les solutions courtes sont cohérentes avec les corrigés.

Prêt pour sauvegarde complète, simulation puis publication limitée à la notion 322 et ses cinq retraits explicites.


### Publication vérifiée — 322

Mis en ligne et relu le 2026-11-13 à 14 h 54 (Paris). 1 cours, 1 fiche(s), 10 exercices ; 26 figures distinctes à 26 emplacements. **147 contrôles de relecture en production réussis** : titres, textes, énoncé affiché, dimensions, textes alternatifs et empreintes des images du stockage conformes aux fichiers validés.

Sauvegarde intégrale avant écriture : `322_integrale_avant_publication_20261113-145139.json` dans `sauvegardes/`. Sauvegarde automatique de l'import : voir `etat.json`. Retrait de 5 variantes, avec sauvegarde dans `format_v1/sauvegardes/`. Cascade simulée : {'curriculum.Exercice': 5, 'curriculum.ExerciceImage': 1}. Journaux : `322_simulation.log`, `322_publication.log`, `322_retrait.log`, `322_relecture_publication.log` et JSON de preuve.

## Refonte au niveau 6e du 16 novembre 2026 (coordinateur, « tout refaire » + « des schémas partout »)

- Avant : cours ≈ 6 300 car., corrigés ≈ 1 250 car. en moyenne, 0 « À retenir », 30 questions, fiche avec une seule figure.
- Figures : 26 conservées (vérifiées ; « 35 cm » de cours_bande sorti de sa case) + **13 nouvelles** : cours (demi-kilomètre, carré de 4 cm, côté retrouvé d'un rectangle de 18 cm) et un schéma vert dans le corrigé de chaque question 4 (chaîne km → m, règle décalée 0,7 → 4,3, bande 1,5 m, étiquettes E/F/G, carré de 3,5 cm, reports triangle/carré, jardin carré avec portail, photo carrée de 13 cm, carré et rectangle de 16 cm, cadre de 30 cm) ; fiche 261 : deux figures.
- Cours 323 (≈ 14 000 car.), conforme à COUVERTURE.md (pas de formule imposée, pas de millièmes) ; schémas dans chaque partie.
- Exercices : mêmes 10 Id ; 10 questions ajoutées (40) ; « À retenir », erreurs fréquentes et points méthode partout (corrigé moyen ≈ 3 040 car.).
- Contrôles : verif_322 446/0 (128 calculs) ; controle_pedagogie conforme ; verifier_notion --navigateur OK ; controle_apercu aucun problème.
- MISE EN LIGNE le 16/11 à 19 h 55 (sauvegarde avant_import_20261116-195528.json).

## Reprise des schémas — 17/11 20 h 40
95 calculs refaits justes ; 30 figures relues ; figure 4450 refaite (côte à côte, contour sous chaque forme) et Q4 alignée ; « 115 cm = 115 cm » retiré ; contour détaillé sur 2 figures ; 2 erreurs fréquentes en double corrigées, 1 ajoutée (4450 Q4) ; 446 contrôles OK

## 01/12 — Transition texte → images (CM1 11/21), en ligne à 21 h 31

- Corrigés des 10 exercices réécrits en entier (transition_322.py, ETAPES) : une méthode, une étape, un résultat et une erreur fréquente à chacune des 40 questions ; un « À retenir » par exercice ; 84 calculs extraits et vérifiés par le contrôle.
- 18 figures nouvelles : 4 dans le cours (choisir une unité, tableau de conversion de 2,35 m, comparer après conversion, rectangle de 16 cm), 14 dans les corrigés (unités des objets, estimations, règle décalée 13 → 68 mm, tableau de conversion 12,3 hm / 41 cm, conversions entre unités voisines, rouleaux réunis et leur écart, rectangle de 14 cm, écart de deux contours, jardin de 41 m, quatre rouleaux et reste, ruban B, rectangle de 5 cm sur 1 cm, ruban des dix cadres).
- Relecture : titres de deux figures corrigés (estimations, conversions) ; traits de colonnes retirés des tableaux de conversion.
- Cours réécrit (14 106 → 3 546 car., 12 figures) ; fiche : quatre images.
- Mesures : 0,85 image/question, 201 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_322.py = verif_322_origine.py (474) + verif_transition_322.py (263) ; aucun exercice retiré.
