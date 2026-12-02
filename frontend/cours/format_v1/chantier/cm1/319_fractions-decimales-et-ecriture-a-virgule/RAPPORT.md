# 319 — Fractions décimales et écriture à virgule

## Refonte du 11 novembre 2026

Travail direct par Codex, sans sous-agent. Autorisation de terminer le CM1 un chapitre après l'autre. Aucun git ni accès aux chantiers interdits. Source initiale conservée intégralement dans `sauvegardes/319_source_initiale/`. Conversion unique, deux encadrés non fermés remplacés par une réécriture complète du cours 320, de la fiche 258 et des exercices.

Identifiants gardés : 4392, 4394, 4395, 4398, 4397, 4401, 4400, 4402, 4403, 4393, dans cet ordre. Retraits : 4396, 4399, 4404, 4405, 4406 ; aucune ancienne image attachée à ces cinq exercices. Aucune création d'identifiant. Programme, livre et corrigé relus ; capacité par capacité dans `COUVERTURE.md`. Les comparaisons de fractions décimales et de nombres à virgule seront couvertes dans 320.

Situations variées : bandes, grilles unité, bouliers par rang, somme en euros, deux compteurs et zoom de graduation. Une fraction supérieure à 1 conserve son unité même sur plusieurs grilles. Les petites cases et les colonnes sont distinguées. Le chiffre des dixièmes et le nombre de dixièmes complets sont distingués. Les suites passent un entier dans les deux sens, par des échanges expliqués. La valeur des pas est différente entre la demi-droite et son zoom.

Vingt-six figures nouvelles : cinq de cours, une de fiche et dix couples énoncé/corrigé. Tableaux de rangs en texte natif. Réponses et compléments verts dans les corrigés ; données à dénombrer en bleu dans les énoncés.

## Contrôles avant publication

`verif_319.py` : 875 contrôles exacts, dont 85 calculs extraits du texte. Fractions et décimaux calculés en rationnels, suites exécutées dans les deux sens. Centièmes réellement colorés dans chaque grille comptés, tailles des carreaux et non-superposition contrôlées ; billes au bon rang, abscisses sur les deux échelles et nombres des compteurs vérifiés sur le TikZ effectif. Correspondances, rubriques et source intacte contrôlées.

Vingt-six figures compilées, trois planches intégralement relues. Le schéma de monnaie a été amélioré : trois pièces et quarante-cinq centièmes d'euro représentés, à la place d'une légende de sommes. Dans 4397, la figure des huit centièmes a été rapprochée de la bonne question et une longue chaîne de calcul a été séparée en trois égalités pour éviter une ponctuation isolée sur téléphone. Titre de fiche clarifié.

`verifier_notion.py --navigateur` : zéro problème ; 64 vues téléphone et ordinateur sans erreur. Après les deux dernières retouches de texte : syntaxe revalidée, aperçu régénéré, contrôle ciblé de la fiche (deux vues) et de 4397 (six vues), zéro problème. Relecture visuelle du cours entier en trois captures, de la fiche, des dix énoncés et des dix corrigés, avec relecture des captures modifiées : espaces suffisants, aucune collision, légendes et fractions lisibles. Dossier prêt ; sauvegarde complète et simulation obligatoires avant publication limitée à cette notion.


### Publication vérifiée — 319

Mis en ligne et relu le 2026-11-11 à 12 h 23 (Paris). 1 cours, 1 fiche(s), 10 exercices ; 26 figures distinctes à 26 emplacements. **147 contrôles de relecture en production réussis** : titres, textes, énoncé affiché, dimensions, textes alternatifs et empreintes des images du stockage conformes aux fichiers validés.

Sauvegarde intégrale avant écriture : `319_integrale_avant_publication_20261111-122058.json` dans `sauvegardes/`. Sauvegarde automatique de l'import : voir `etat.json`. Retrait de 5 variantes, avec sauvegarde dans `format_v1/sauvegardes/`. Cascade simulée : {'curriculum.Exercice': 5}. Journaux : `319_simulation.log`, `319_publication.log`, `319_retrait.log`, `319_relecture_publication.log` et JSON de preuve.


### Audit final CM1 — 13 novembre 2026

Exemples du cours renouvelés : 146 centièmes, boulier 5,28, distinction 0,6/0,06, point 2,6 et suites passant 24 et 6. Quatre figures de cours régénérées. Exercices et fiche inchangés. Calculs, figures et captures de cours sur téléphone/ordinateur relus. Mise à jour limitée à six cours et neuf images de cours, sans suppression ; sauvegarde intégrale et copie des anciens fichiers dans `_coordination_20261110/`. 147 contrôles en production réussis après mise à jour. Vérificateur complémentaire commun : `cm1_audit_verifier.py`. Les fichiers finaux font foi ; ne pas relancer les anciens scripts de rédaction, qui correspondent à la première version du chapitre.

## Refonte au niveau 6e du 16 novembre 2026 (coordinateur, « tout refaire » + « des schémas partout »)

- Avant : cours 4 850 car., corrigés 1 270 car. en moyenne, 0 « À retenir », 30 questions, fiche avec une seule figure.
- Figures : 26 conservées (vérifiées) + **12 nouvelles** : cours (un dixième agrandi en dix centièmes, dix pièces de 10 centimes) et un schéma vert dans le corrigé de chaque question 4 (23 dixièmes, 6 dixièmes = 60 centièmes, boulier 2,53, boulier 47,05, 25 centièmes, 0,7 = 0,70, 2,08 euros, 1,25 sur deux grilles, compteur 9,8 → 10,1, F et G entre 2 et 3) ; fiche 258 : deux figures.
- Cours 320 (≈ 14 000 car.), conforme à COUVERTURE.md (dixièmes et centièmes seulement ; comparaisons et arrondis réservés au 320).
- Exercices : mêmes 10 Id ; 10 questions ajoutées (40) ; « À retenir », erreurs fréquentes et points méthode partout (corrigé moyen 3 114 car.).
- Contrôles : verif_319 991/0 (150 calculs) ; controle_pedagogie conforme ; verifier_notion --navigateur OK ; controle_apercu aucun problème.
- MISE EN LIGNE le 16/11 à 19 h 18 (sauvegarde avant_import_20261116-191831.json).

## Reprise des schémas — 17/11 20 h 30
57 calculs refaits justes, 13 figures relues (toutes justes), 10 erreurs fréquentes replacées sous leur question, 8 répétitions retirées ; 984 contrôles OK

## 01/12 — Transition texte → images (CM1 8/21), en ligne à 21 h 04

- Corrigés des 10 exercices réécrits en entier (transition_319.py, ETAPES) : une méthode, une étape, un résultat et une erreur fréquente à chacune des 40 questions ; un « À retenir » par exercice ; 123 calculs (fractions et nombres à virgule) extraits et vérifiés par le contrôle.
- 18 figures nouvelles : 5 dans le cours (bande de sept dixièmes, tableau des rangs de 23,47, unité = 10 dixièmes = 100 centièmes, compteur qui passe à 1, 2,75 euros), 13 dans les corrigés (dixièmes et centièmes, 210 centièmes, tableaux des rangs de 6,09 / 14,3 / 58,36 / 2,30, 583 dixièmes, douze dixièmes, trois écritures de 4,17, parties après la virgule de Sara et Milo, centimes de Léo, 143 centièmes, compteur qui recule, lecture de A et B).
- Relecture : trois figures reprises (boîte trop étroite, pointillé de la virgule qui touchait la légende, légende trop proche).
- Cours réécrit (14 008 → 3 757 car., 12 figures) ; fiche : quatre images.
- Mesures : 0,82 image/question, 208 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_319.py = verif_319_origine.py (1 035) + verif_transition_319.py (260) ; MathJax 435 formules, 0 erreur ; aucun exercice retiré.
