# 320 — Comparer, encadrer et arrondir les décimaux

## Refonte du 11 novembre 2026

Travail direct de Codex, sans sous-agent, selon le GO de terminer tout le CM1 un chapitre à la fois. Aucun git ni accès aux chantiers interdits. Source initiale sauvegardée intégralement dans `sauvegardes/320_source_initiale/`. Conversion unique ; deux encadrés non fermés remplacés dans une réécriture complète du cours 321, de la fiche 259 et des exercices.

Identifiants gardés : 4407, 4408, 4409, 4410, 4412, 4414, 4413, 4420, 4417, 4421. Retraits : 4411, 4415, 4416, 4418, 4419 ; aucune image initiale dans ces cinq exercices. Aucun identifiant créé. Sources officielles et chapitre/corrigé du livre relus ; voir `COUVERTURE.md`.

Couverture des fractions décimales et des écritures à virgule, comme prévu à la fin de 319. Comparaisons aux mêmes rangs, rangements croissant et décroissant, partie entière et encadrement, valeur exacte et arrondi distingués. Cas zéro, entier exact, partie entière de trois chiffres et passage de 9,8 à 10 présents. Le milieu s'arrondit vers l'entier supérieur. Intercalation limitée aux centièmes : aucun millième du livre repris. Deux nombres différents peuvent partager le même arrondi, avec application aux prix et aux sauts.

Vingt-sept figures nouvelles, six de cours, une de fiche, dix couples énoncé/corrigé. Les grilles montrent les parties après les unités entières, explicitement annoncées. Les trois grilles d'un rangement gardent la même taille. Les trois sauts sont représentés à une même échelle ; les exemples d'arrondi utilisent des flèches vertes vers les bons entiers.

## Contrôles avant publication

`verif_320.py` : 1 050 contrôles exacts, dont 118 calculs et comparaisons extraits du contenu. Comparaisons rationnelles, rangements, encadrements, cas des bornes, arrondis calculés par proximité et règle du milieu, intercalations contrôlées des deux côtés. Sur le TikZ effectif : nombres, tailles et positions des cases, absence de doublons, abscisses des points et extrémités des flèches de correction vérifiés. Sources initiales et correspondances contrôlées.

Vingt-sept figures compilées, trois planches intégralement relues. Une compilation du rangement a rencontré un cache de polices LuaLaTeX temporairement non accessible ; relance ciblée à une tâche réussie, sans changement d'outil partagé. Les fractions des six figures concernées ont ensuite été agrandies avec des fractions de taille d'affichage : compilation 6/6 et contrôles exacts inchangés.

`verifier_notion.py --navigateur` : zéro problème dans la version finale. Soixante-quatre vues téléphone et ordinateur sans débordement, formule en erreur, image manquante ni bloc en erreur. Cours entier (trois captures), fiche et dix couples énoncé/corrigé relus sur téléphone ; les parties du cours et les deux exercices aux fractions agrandies ont été relus après ajustement. Aucune collision, données et réponses séparées, graduations lisibles, espaces suffisants. Dossier prêt ; publication limitée à cette notion, après sauvegarde intégrale et simulation.


### Publication vérifiée — 320

Mis en ligne et relu le 2026-11-11 à 14 h 29 (Paris). 1 cours, 1 fiche(s), 10 exercices ; 27 figures distinctes à 27 emplacements. **150 contrôles de relecture en production réussis** : titres, textes, énoncé affiché, dimensions, textes alternatifs et empreintes des images du stockage conformes aux fichiers validés.

Sauvegarde intégrale avant écriture : `320_integrale_avant_publication_20261111-142812.json` dans `sauvegardes/`. Sauvegarde automatique de l'import : voir `etat.json`. Retrait de 5 variantes, avec sauvegarde dans `format_v1/sauvegardes/`. Cascade simulée : {'curriculum.Exercice': 5}. Journaux : `320_simulation.log`, `320_publication.log`, `320_retrait.log`, `320_relecture_publication.log` et JSON de preuve.


### Audit final CM1 — 13 novembre 2026

Exemples du cours renouvelés : 4,6/4,56, 83 dixièmes/803 centièmes, rangement 5,19/5,23/5,7, intercalation 6,25/6,29, arrondis 8,2 et 8,76. Cinq figures de cours régénérées. Exercices et fiche inchangés. Calculs, figures et captures de cours sur téléphone/ordinateur relus. Mise à jour limitée à six cours et neuf images de cours, sans suppression ; sauvegarde intégrale et copie des anciens fichiers dans `_coordination_20261110/`. 150 contrôles en production réussis après mise à jour. Vérificateur complémentaire commun : `cm1_audit_verifier.py`. Les fichiers finaux font foi ; ne pas relancer les anciens scripts de rédaction, qui correspondent à la première version du chapitre.

## Refonte au niveau 6e du 16 novembre 2026 (coordinateur, « tout refaire » + « des schémas partout »)

- Avant : cours 5 028 car., corrigés 1 214 car. en moyenne, 0 « À retenir », 30 questions, fiche avec une seule figure.
- Figures : 27 conservées (vérifiées) + **12 nouvelles** : cours (3,50 et 3,45 alignés rang par rang, arrondi de 9,8 à 10 avec changement de dizaine) et un schéma vert dans le corrigé de chaque question 4 (grilles 2,7/2,65, grilles 34/10 et 345/100, trois grilles 1,05/1,45/1,5, S à 8,7, D à 5,65, arrondi de 9,6, T à 3,75, prix 4,4/4,04, quatre sauts avec Zoé à 3,25, E 12,45 et F 12,7) ; fiche 259 : deux figures.
- Cours 321 (≈ 14 200 car.), conforme à COUVERTURE.md (pas d'arrondi au dixième ni au centième, deux chiffres après la virgule au plus) ; un schéma dans chaque partie.
- Exercices : mêmes 10 Id ; 10 questions ajoutées (40) ; « À retenir », erreurs fréquentes et points méthode partout (corrigé moyen 3 036 car.).
- Contrôles : verif_320 1 211/0 (231 calculs) ; controle_pedagogie conforme ; verifier_notion --navigateur OK ; controle_apercu aucun problème.
- MISE EN LIGNE le 16/11 à 19 h 28 (sauvegarde avant_import_20261116-192823.json).

## Reprise des schémas — 17/11 20 h 33
43 calculs refaits justes ; 30 figures relues ; figure des sauts corrigée (points L, M, I au lieu de P) ; texte faux corrigé en 4409 (ordre des grilles) ; erreur fréquente confuse réécrite en 4417 ; 10 erreurs fréquentes replacées ; 1212 contrôles OK

## 01/12 — Transition texte → images (CM1 9/21), en ligne à 21 h 15

- Corrigés des 10 exercices réécrits en entier (transition_320.py, ETAPES) : une méthode, une étape, un résultat et une erreur fréquente à chacune des 40 questions ; un « À retenir » par exercice ; 186 comparaisons et calculs extraits et vérifiés par le contrôle.
- 17 figures nouvelles : 4 dans le cours (parties entières d'abord, rangement de nombres plus petits que 1, arrondi pile au milieu, partie entière ou arrondi), 13 dans les corrigés (zoom 3,45 / 3,5, tableau des rangs, 8,20 = 8,2, deux chiffres après la virgule, rangement sur la demi-droite, parties entières et encadrements, 607 centièmes et 67 dixièmes, point le plus proche de 6, arrondis 12,5 / 9,8 et 4,05 / 4,5, deux centièmes consécutifs, arrondis des sauts, grilles de 12,34 et 12,5).
- Relecture : quatre figures reprises (étiquette du milieu sous le pointillé, lettres L et M qui se touchaient, axes trop proches) ; trois erreurs fréquentes reformulées (aucune inégalité fausse, aucun millième).
- Publication : le premier import s'est arrêté sans rien écrire ; relancé seul, il est passé (21 h 15).
- Cours réécrit (14 204 → 3 603 car., 12 figures) ; fiche : quatre images.
- Mesures : 0,82 image/question, 216 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_320.py = verif_320_origine.py (1 234) + verif_transition_320.py (259) ; MathJax 449 formules, 0 erreur ; aucun exercice retiré.
