# CM2 — 291 Les grands nombres entiers

## Refonte du 9 novembre 2026

État avant publication : **prêt**. Intervention limitée au premier chapitre de CM2, conformément au GO. Aucun travail dans `chantier/6e` ou `chantier/mpsi` ; aucun commit ou push.

- Cours 292 et fiche 230 entièrement réécrits : situation concrète, classes et rangs, zéros de position, lecture et écriture en lettres, valeur d'un chiffre et nombre de groupes, décompositions, échanges, comparaison, ordres, encadrements, intercalations possibles et impossibles, entiers voisins, lecture et placement sur une demi-droite. Fiche courte. Champ limité à neuf chiffres ; sources et couverture dans `COUVERTURE.md`.
- **10 exercices distincts**, 34 questions : trois découvertes, trois entraînements, trois problèmes, une synthèse. Identifiants conservés : 3843, 3844, 3845, 3846, 3854, 3848, 3856, 3861, 3857, 3860. Aucun ajout. Méthode, étapes explicites, résultat encadré et avertissement pédagogique dans chaque corrigé. Onze variantes retirées, avec raisons dans `exercices_retires.txt` ; leurs compétences sont reprises dans les exercices gardés.
- **22 figures originales**, utilisées à **24 emplacements** : tableaux de numération vierges et complétés, relations entre unités, échanges de milliers, graduations à trois échelles, cartons, compteur, cartes chiffres, bilan du musée. Énoncés sans réponse ; réponses complétées en vert. Aucune ancienne image conservée : deux remplacées, deux liées aux exercices retirés supprimées avec ceux-ci. Compilation style livre : 22/22, aucune tolérance, aucun chevauchement signalé. Les trois planches ont été regardées.
- `verif_291.py` : **202 contrôles exacts réussis**, incluant les calculs, classes et rangs, regroupements, permutations des six cartes, nombres et coordonnées des figures, égalités des cours et corrigés, identifiants et correction de chaque question.
- `verifier_notion.py --navigateur` : **OK, zéro problème**. Contrôle de **64 vues** (cours, fiche, 10 exercices × 3 onglets, téléphone et ordinateur). Captures : `captures_finales/`, journal `291_captures_finales.log`. Cours entier, fiche, énoncés et corrigés regardés en deux passes groupées. Après la première : chaînes de rangement séparées pour éviter le défilement horizontal ; solution de décomposition répartie sur plusieurs lignes ; formulation sur les zéros initiaux précisée.
- Prévol production : sauvegarde intégrale des **28 objets** de contenu relue, source initiale et images d'origine conservées ; simulations de l'import, des titres et du retrait de 11 exercices validées. Retrait prévu : 11 exercices et leurs 2 images, **aucun suivi d'élève emporté** dans la simulation. Aucune création d'exercice.

## Publication et arrêt

**MIS EN LIGNE le 9 novembre 2026 à 11 h 28 (Paris)**, puis relecture validée : **138 contrôles**. Un cours, une fiche, exactement dix exercices et 24 images aux emplacements attendus. Les textes et les titres correspondent aux fichiers finaux ; le champ effectivement affiché des énoncés est synchronisé. Les empreintes des 24 images relues depuis le stockage de production correspondent aux PNG validés.

Sauvegardes :
- `sauvegardes/291_integrale_avant_publication_20261109-112648.json` : 28 objets de contenu, titres inclus, avant toute écriture.
- `sauvegardes/avant_import_20261109-112816.json` : sauvegarde de l'import avec restauration prévue par l'outil.
- `../../../sauvegardes/retirer_exercices_291_20261109-112854.json` (dossier `format_v1/sauvegardes/`) : 11 exercices et 2 images retirés ; aucun suivi d'élève supprimé.
- `sauvegardes/291_source_initiale/` : état initial des textes et métadonnées ; `images_en_ligne/` : quatre images initiales.

Preuves : `291_publication.log`, `291_retrait.log`, `291_relecture_publication.log`, `291_relecture_publication.json`. Le script standard de publication a été utilisé avec `cm2 291` ; sa synchronisation générale est restée en simulation et n'a signalé aucun exercice à synchroniser. Aucune écriture dans une autre notion.

**ARRÊT : la notion 292 attend la validation du propriétaire.** Aucun autre chapitre lancé.

## Refonte au niveau 6e du 16 novembre 2026 (coordinateur, choix du propriétaire « tout refaire »)

- Avant : cours 7 100 car., corrigés 1 600 car. en moyenne, aucun « À retenir », 6 exercices à 3 questions, droites graduées sans valeurs intermédiaires, échanges et cartons en boîtes de texte.
- Cours 292 (≈ 14 200 car., 6 figures : tableau, dix centaines de mille, compteur 999 999 → 1 000 000, comparaison alignée, encadrement, demi-droite) ; fiche 230 (2 figures).
- Exercices : mêmes 10 Id ; question 4 ajoutée à 3843, 3845, 3846, 3848, 3856, 3857 ; 3860 Q placé à 42 600 000 (au lieu d'une graduation déjà écrite) ; un « À retenir » et des encadrés point / erreur fréquente par exercice.
- 27 figures refaites (droites avec toutes les graduations au corrigé, tableau avant/après, cartons dessinés, compteur à cases, rangement aligné, encadrement) ; nouvelles figures de corrigé pour 3846 et 3854.
- Contrôles : verif_291 242/0 ; controle_pedagogie conforme ; verifier_notion --navigateur OK ; controle_apercu aucun problème.
- MISE EN LIGNE le 16/11 à 12 h 31 (sauvegarde avant_import_20261116-123115.json) ; export : 10 exercices.

## Reprise des schémas — 16/11 21 h 50
- 11 schémas ajoutés : 2 dans le cours (recomposer 5 070 030, échange de mille milliers → 3 004 015) et 9 dans les corrigés de la question 4 (3843, 3844, 3845, 3846, 3854, 3848, 3856, 3861, 3857).
- verif_291 : la référence des anciens Id pointe désormais sur sauvegardes/291_source_initiale (le meta en ligne a été rafraîchi après le retrait).
- Contrôles : verif_291 242/0 ; controle_pedagogie conforme ; verifier_notion --navigateur OK ; controle_apercu OK.
- MISE EN LIGNE le 16/11 à 21 h 50 (sauvegarde avant_import_20261116-215039.json).

## Reprise des schémas — 17/11 21 h 10
111 calculs refaits justes ; 30 figures relues ; inégalité fausse de l'énoncé (Lina) écrite en mots ; 3 points remontés avant « À retenir » ; 9 « à vérifier » replacés sous leur question ; 242 contrôles OK

## 01/12 — Transition texte → images (CM2 1/21), en ligne à 17 h 05

- Corrigés des 10 exercices réécrits en entier (transition_291.py, ETAPES) : méthode, étape, résultat et erreur fréquente à chacune des 40 questions ; un « À vérifier » et un « À retenir » par exercice.
- 14 figures nouvelles : 4 dans le cours (403 | 020 | 007 en lettres, cacher les trois derniers chiffres, valeurs des 5 de 555 555 555, 9 000 052 juste / 9 052 faux), 2 dans les énoncés (tableau de numération des nombres A à E à la place du tableau écrit, nombre N à encadrer), 8 dans les corrigés (classes en lettres, milliers entiers, classes de 12 345 006, 7 chiffres contre 8, encadrement au million, 650 brochures, 500 visites, rangement C A B D E).
- Tous les nombres dessinés recalculés (TRX) ; pas de zéro en tête dans la classe de gauche.
- Cours réécrit (14 793 → 4 854 car., 12 figures) ; fiche : quatre images (1 507 car.).
- Mesures : 0,72 image/question, 255 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_291.py = verif_291_origine.py (215) + verif_transition_291.py (243) ; MathJax 424 formules, 0 erreur ; aucun exercice retiré.
