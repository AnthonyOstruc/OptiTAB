# 330 — La proportionnalité

## Refonte du 13 novembre 2026

Agent principal seul. Source conservée avant conversion unique dans `sauvegardes/330_source_initiale/`. Cours 331 et fiche 269 entièrement réécrits ; titre de fiche ramené à l'intitulé exact. Dix exercices distincts, trente questions, cinq retraits motivés regroupés dans les situations conservées.

La progression fait verbaliser le lien multiplicatif direct, puis l'applique aux prix, ingrédients, durées et volumes. Les arrêts, frais fixes, comparaisons de lots et surfaces apportent de vrais diagnostics, sans répéter dix fois la même recette numérique. Chaque question possède méthode, calcul expliqué et résultat ; les solutions sont numérotées. Le retour intermédiaire par l'unité de l'ancien ruban est supprimé au profit d'une conversion suivie d'un lien unique.

Vingt-cinq figures natives compilées et relues : deux anciennes images remplacées, vingt-trois ajoutées. Les énoncés gardent les inconnues ; les corrigés apportent les réponses en vert. Les légendes des frais fixes ont été espacées et les longueurs de leurs segments vérifiées ; celles des carrés ont été placées au-dessus des grilles pour éviter tout contact avec les traits. Les pictogrammes de ruban ne portent pas de subdivisions trompeuses ; les réservoirs initialement vides ne sont pas dessinés à moitié pleins.

359 contrôles exacts réussis, dont 39 calculs extraits des textes. Vérificateur de format et navigateur : aucun problème. Les 64 vues téléphone et ordinateur ne présentent ni débordement, ni erreur de formule, ni image manquante. Relecture visuelle des trois parties du cours sur téléphone, de la fiche, des dix énoncés et corrigés détaillés, ainsi que des première et dernière solutions. Les trois longs corrigés ont été découpés en captures locales lisibles. Chapitre prêt pour sauvegarde intégrale, simulation et publication contrôlée.


### Publication vérifiée — 330

Mis en ligne et relu le 2026-11-13 à 20 h 06 (Paris). 1 cours, 1 fiche(s), 10 exercices ; 25 figures distinctes à 25 emplacements. **144 contrôles de relecture en production réussis** : titres, textes, énoncé affiché, dimensions, textes alternatifs et empreintes des images du stockage conformes aux fichiers validés.

Sauvegarde intégrale avant écriture : `330_integrale_avant_publication_20261113-200521.json` dans `sauvegardes/`. Sauvegarde automatique de l'import : voir `etat.json`. Retrait de 5 variantes, avec sauvegarde dans `format_v1/sauvegardes/`. Cascade simulée : {'curriculum.Exercice': 5}. Journaux : `330_simulation.log`, `330_publication.log`, `330_retrait.log`, `330_relecture_publication.log` et JSON de preuve.

## Refonte au niveau 6e du 16 novembre 2026 (coordinateur, « tout refaire » + « des schémas partout »)

- Avant : cours ≈ 4 900 car., corrigés ≈ 1 300 car. en moyenne, 0 « À retenir », 30 questions, fiche avec une seule figure.
- Figures : 25 conservées (vérifiées) + **13 nouvelles** : cours (flèches « × 3 » des deux côtés, âge et taille non proportionnels, « ÷ 2 » des deux côtés) et un schéma vert dans le corrigé de chaque question 4 (vélos et roues, prix d'un kilogramme, recette pour 8, 1,2 kg de cerises, 15 min de train, 9 entrées avec inscription, 48 L en 12 min, 18 pains, carrés de côté 3 et 6, guirlande de 4 m) ; fiche 269 : deux figures.
- Cours (≈ 14 050 car.), conforme à COUVERTURE.md (lien multiplicatif direct, sans règle de trois ni produit en croix) ; schéma dans chaque partie.
- Exercices : mêmes 10 Id ; 10 questions ajoutées (40) ; « À retenir », erreurs fréquentes et points méthode partout (corrigé moyen ≈ 3 010 car.).
- Contrôles : verif_330 479/0 (108 calculs) ; controle_pedagogie conforme ; verifier_notion --navigateur OK ; controle_apercu aucun problème.
- MISE EN LIGNE le 16/11 à 21 h 19 (sauvegarde avant_import_20261116-211925.json).

## Reprise des schémas — 17/11 21 h 00
99 calculs refaits justes ; 30 figures relues ; cases des 10 tableaux à flèches élargies (« 100 éléments » touchait le bord) ; 2 doublons retirés, 2 erreurs fréquentes ajoutées ; 8 replacées ; 479 contrôles OK

## 01/12 — Transition texte → images (CM1 19/21), en ligne à 22 h 38

- Corrigés des 10 exercices réécrits en entier (transition_330.py, ETAPES) : une méthode, une étape, un résultat et une erreur fréquente à chacune des 40 questions ; un « À retenir » par exercice.
- 18 figures nouvelles : 5 dans le cours (tableau de proportionnalité, passage par un seul objet, addition de deux achats, triple, vitesse constante), 13 dans les corrigés (boîtes, âge et taille, groupes de 2 kg, multiplier plutôt qu'ajouter, recette, lait de Léa, deux achats de 300 g, arrêt du train, part fixe de la piscine, entrées seules, réservoir, pains, ruban de 8 m).
- Cours réécrit (14 090 → 3 702 car., 12 figures) ; fiche : quatre images.
- Mesures : 0,82 image/question, 215 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_330.py = verif_330_origine.py (502, 60 calculs extraits) + verif_transition_330.py (262) ; MathJax 60 formules, 0 erreur ; aucun exercice retiré.
