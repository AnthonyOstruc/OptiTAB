# 326 — Droites, cercles et constructions

## Refonte du 13 novembre 2026

Agent principal seul. Source initiale conservée dans `sauvegardes/326_source_initiale/` avant conversion unique. L'ancien encadré objectifs non fermé est remplacé par la réécriture du cours 327. La fiche 265 est réécrite avec le titre exact de la notion.

Dix exercices, trente questions, cinq retraits motivés. Les notations et codes précèdent le milieu, le vocabulaire du cercle, les vérifications et constructions de droites, puis les problèmes de disque, d'intersections et de justification. La synthèse réalise un rectangle, un milieu et un cercle. Une activité guidée avec l'outil Milieu d'un logiciel de géométrie dynamique complète le travail sur papier.

La géométrie du logiciel n'est pas annoncée comme exécutée dans une application : le vérificateur simule exactement le déplacement de l'extrémité et vérifie que le milieu conserve ses deux propriétés. Les constructions de figures usuelles sur quadrillage, papier pointé et papier uni doivent être couvertes dans 327, en reprenant la capacité de l'ancien 4509.

Vingt-huit figures natives compilées et relues sur quatre planches. Une lettre proche du bord du disque a été déplacée ; les codes du programme de construction ont été espacés. Les 308 contrôles exacts réussissent. La vérification du format et du navigateur ne signale aucun problème ; les 64 vues téléphone et ordinateur ne présentent ni débordement, ni formule en erreur, ni image manquante. Relecture visuelle des quatre parties du cours, de la fiche, des dix énoncés, des dix corrigés détaillés et des deux solutions de contrôle sur téléphone terminée. Chapitre prêt pour sauvegarde complète, simulation puis publication contrôlée.


### Publication vérifiée — 326

Mis en ligne et relu le 2026-11-13 à 16 h 01 (Paris). 1 cours, 1 fiche(s), 10 exercices ; 28 figures distinctes à 28 emplacements. **153 contrôles de relecture en production réussis** : titres, textes, énoncé affiché, dimensions, textes alternatifs et empreintes des images du stockage conformes aux fichiers validés.

Sauvegarde intégrale avant écriture : `326_integrale_avant_publication_20261113-160004.json` dans `sauvegardes/`. Sauvegarde automatique de l'import : voir `etat.json`. Retrait de 5 variantes, avec sauvegarde dans `format_v1/sauvegardes/`. Cascade simulée : {'curriculum.Exercice': 5, 'curriculum.ExerciceImage': 1}. Journaux : `326_simulation.log`, `326_publication.log`, `326_retrait.log`, `326_relecture_publication.log` et JSON de preuve.

## Refonte au niveau 6e du 16 novembre 2026 (coordinateur, « tout refaire » + « des schémas partout »)

- Avant : cours ≈ 6 900 car., corrigés ≈ 1 300 car. en moyenne, 0 « À retenir », 30 questions, fiche avec une seule figure.
- Figures : 28 conservées (vérifiées ; codes du programme allégés : traits simples sur AB et DC retirés, ils se mêlaient aux traits des moitiés) + **13 nouvelles** : cours (lire les codes, équerre qui glisse contre une règle, cercle et disque) et un schéma vert dans le corrigé de chaque question 4 ((GH), [KL], [MN) ; milieu de [CD] ; diamètre 6 cm ; paire parallèle ; deux perpendiculaires à (d) ; parallèles par P et Q ; S et T face au disque ; cercles éloignés ; (m) et (p) ; carré EFGH et cercle de centre I) ; fiche 265 : deux figures.
- Cours 327 (≈ 14 150 car.), conforme à COUVERTURE.md (pas de médiatrice, pas de formule de cercle) ; schéma dans chaque partie.
- Exercices : mêmes 10 Id ; 10 questions ajoutées (40) ; « À retenir », erreurs fréquentes et points méthode partout (corrigé moyen ≈ 3 050 car.).
- Contrôles : verif_326 372/0 ; controle_pedagogie conforme ; verifier_notion --navigateur OK ; controle_apercu aucun problème.
- MISE EN LIGNE le 16/11 à 20 h 37 (sauvegarde avant_import_20261116-203734.json).

## Reprise des schémas — 17/11 20 h 51
15 calculs et toutes les constructions vérifiés (distances mesurées sur les figures) ; T replacé à 3,5 cm (4506) ; points A et B renommés comme dans la question (4502) ; 2 erreurs fréquentes en double retirées ; 7 replacées ; 372 contrôles OK

## 01/12 — Transition texte → images (CM1 15/21), en ligne à 22 h 00

- Corrigés des 10 exercices réécrits en entier (transition_326.py, ETAPES) : une méthode, une étape, un résultat et une erreur fréquente à chacune des 40 questions ; un « À retenir » par exercice ; 21 calculs extraits et vérifiés.
- 15 figures nouvelles : 2 dans le cours (sécantes, perpendiculaires, parallèles ; distance au centre d'un cercle), 13 dans les corrigés (instruments, P à égale distance mais hors de [AB], milieu dans un logiciel, rayon 3,8 cm, ouverture du compas, paires sécantes, contrôle à l'équerre, placement de l'équerre, cercle de rayon 3 cm, point E sur un seul cercle, dessin tourné, rectangle codé, bon et mauvais rayon).
- Relecture : quatre figures reprises (étiquettes posées sur des cercles, libellés des instruments qui se touchaient).
- Cours réécrit (14 154 → 3 663 car., 12 figures) ; fiche : quatre images.
- Mesures : 0,82 image/question, 228 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_326.py = verif_326_origine.py (434) + verif_transition_326.py (256) ; aucun exercice retiré.
