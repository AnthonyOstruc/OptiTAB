# CM2 — 292 Multiples et diviseurs

## Refonte du 9 novembre 2026

État : **prêt pour publication par l’orchestrateur**. Aucune écriture en base, aucun `manage.py`, aucune commande git, aucune modification d’un outil partagé ni d’une autre notion. Source en ligne conservée intacte et copiée dans `sauvegardes/292_source_initiale/` avant rédaction. Conversion initiale exécutée une seule fois, puis verrou `en_cours`.

- Cours 293 et fiche 231 entièrement réécrits. Situation de partage, vocabulaire multiple/diviseur, reste nul, critères par 2/5/10, produits par paires, listes complètes jusqu’à 30, diviseurs communs et multiples communs. Cours et exercices respectent les bornes officielles du CM2 applicables à la rentrée 2026 ; sources et correspondance des compétences dans `COUVERTURE.md`. Aucun critère par 3/4/9, aucune exigence sur les nombres premiers, aucun PGCD/PPCM formalisé. Fiche de moins de deux écrans de téléphone.
- **10 exercices distincts, 24 questions** : 3 Découverte, 3 Entraînement, 3 Problème et 1 Synthèse. Identifiants conservés : 3864, 3865, 3866, 3871, 3873, 3874, 3879, 3881, 3882, 3884. Aucun nouvel identifiant. Onze exercices retirés avec motifs dans `exercices_retires.txt`. Chaque question possède méthode, calculs intermédiaires, résultat encadré ; avertissement pédagogique dans chaque exercice ; solutions courtes.
- **14 figures originales** : quatre dans le cours et cinq paires énoncé/corrigé. Jetons et sachets, rectangles de carrés, listes avec diviseurs communs entourés, collections d’autocollants, baguettes proportionnées. Réponses vertes dans les corrigés. Une ancienne figure du cours remplacée ; aucune ancienne image conservée. Compilation style livre réussie, aucune tolérance de chevauchement. Les deux planches finales et les deux PNG corrigés ont été regardés ; l’orchestrateur a également relu les 14 figures.
- Corrections issues de la relecture : deux balises de gras refermées ; le support de l’énoncé 3864 ne montre désormais qu’un sachet modèle pour ne pas donner le nombre de groupes recherché ; le support de l’énoncé 3881 montre les 18 ronds et 24 carrés eux-mêmes plutôt qu’un résumé textuel.
- `verif_292.py` : **214 contrôles exacts réussis**. Toutes les réponses, exemples numériques, listes de diviseurs, multiples, quantités et constructions des figures sont recalculés. Contrôle supplémentaire des égalités numériques présentes dans cours/fiche/corrigés, des identifiants, des 24 questions et des marqueurs de structure.
- `verifier_notion.py --navigateur` : **OK, zéro problème** après compilation complète (`292_validation.log`). Le premier passage, lancé avant la fin de compilation, avait seulement relevé les PNG encore absents ; il a été remplacé par le contrôle final complet.
- Capture locale `292_capturer.mjs` adaptée du pilote 291 ; lancée depuis la racine, `here` pointe vers `outils`. **64 vues vérifiées**, téléphone et ordinateur : cours, fiche, 10 exercices × 3 onglets ; aucun débordement, formule erronée, image absente ou texte brut. Journal `292_captures.log`, captures dans `captures_finales/`. Relecture visuelle groupée : cours entier en trois parties, fiche, énoncés et corrigés 3864/3866/3882, puis listes communes 3874, sachets 3881 et synthèse 3884. Aucune formule coupée ou défilante visible ; figures et listes lisibles.

Pas de point bloquant. Publication et retrait des onze variantes laissés à l’orchestrateur.


### Publication vérifiée — 292

Mis en ligne et relu le 2026-11-09 à 11 h 55 (Paris). 1 cours, 1 fiche(s), 10 exercices ; 14 figures distinctes à 14 emplacements. **111 contrôles de relecture en production réussis** : titres, textes, énoncé affiché, dimensions, textes alternatifs et empreintes des images du stockage conformes aux fichiers validés.

Sauvegarde intégrale avant écriture : `292_integrale_avant_publication_20261109-115350.json` dans `sauvegardes/`. Sauvegarde automatique de l'import : voir `etat.json`. Retrait de 11 variantes, avec sauvegarde dans `format_v1/sauvegardes/`. Cascade simulée : {'curriculum.Exercice': 11}. Journaux : `292_simulation.log`, `292_publication.log`, `292_retrait.log`, `292_relecture_publication.log` et JSON de preuve.

## Refonte au niveau 6e du 16 novembre 2026 (coordinateur, choix du propriétaire « tout refaire »)

- Avant : cours 5 000 car., corrigés 1 080 car. en moyenne, 0 « À retenir », 9 exercices à 2 ou 3 questions, schémas pauvres (boîtes de texte « Chercher les paires de facteurs », un seul sachet « 6 places »).
- Cours 293 (≈ 14 100 car., 7 figures : sachets sans reste, reste de 3, bonds de 6, grille 1–40 multiples de 5 et 10, rectangles de 12, diagramme des diviseurs communs, bonds de 3 et 4) ; fiche 231 (2 figures).
- Exercices : mêmes 10 Id ; 16 questions ajoutées (40 au total) ; un « À retenir » et des encadrés point / erreur fréquente par exercice ; chaînes d'égalités coupées pour le téléphone.
- 20 figures (diagrammes « ensembles » pour 16/24, 20/30, 18/24 ; bonds de 6/8 et 9/12 avec communs entourés ; rectangles de 18 et 20 ; sachets ronds + carrés).
- Contrôles : verif_292 378/0 ; controle_pedagogie conforme ; verifier_notion --navigateur OK ; controle_apercu aucun problème.
- MISE EN LIGNE le 16/11 à 12 h 46 (sauvegarde avant_import_20261116-124637.json) ; 10 exercices.

## Reprise des schémas — 16/11 21 h 58
- 9 schémas ajoutés dans les corrigés de la question 4 (3864, 3865, 3871, 3873, 3874, 3879, 3881, 3882, 3884) : rectangles de 24, chiffres des unités, bonds de 6 et de 9, rectangles 21/27/23/29, sacs de billes, paquets de 5, sachets avec reste, chemin de 48 cm, billet 3 450. Le cours avait déjà un schéma par partie.
- verif_292 : la référence des anciens Id lit la source initiale.
- Contrôles : verif_292 378/0 ; controle_pedagogie conforme ; verifier_notion OK ; controle_apercu OK.
- MISE EN LIGNE le 16/11 à 21 h 58 (sauvegarde avant_import_20261116-215828.json).

## Reprise des schémas — 17/11 21 h 12
230 calculs refaits justes ; 25 figures relues ; 1 point répété et 2 erreurs fréquentes en double retirés, 1 ajoutée ; 8 replacées ; 378 contrôles OK

## 01/12 — Transition texte → images (CM2 2/21), en ligne à 17 h 16

- Corrigés des 10 exercices réécrits en entier (transition_292.py, ETAPES) : une méthode, une étape, un résultat et une erreur fréquente à chacune des 40 questions ; un « À retenir » par exercice.
- 23 figures nouvelles : 5 dans le cours (bonds de 7 jusqu'à 84 et reste de 86, tableau des critères pour 2 350, 1 275, 408, paires de diviseurs de 36, 8 trousses de 2 bleus et 3 rouges, bus et tramway), 5 dans les énoncés (tableau à compléter, objets à ranger, liste de Noé, trois commandes, rubans, lampes et billet), 13 dans les corrigés (reste de 25, critères, rectangles de 19, 96 = 8 × 12, 93 = 7 × 13 + 2, arcs des paires de 24 et 40, critères des commandes, chiffres des unités de 1 37…, trois sachets, baguettes de 6 et 9, diviseurs communs de 12 et 20, quatre lots de rubans).
- Toutes les listes, restes et « oui / non » dessinés recalculés (TRX) et recontrôlés avec sympy.
- Cours réécrit (14 534 → 4 363 car., 12 figures) ; fiche : quatre images (1 265 car.).
- Mesures : 0,75 image/question, 220 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_292.py = verif_292_origine.py (269) + verif_transition_292.py (249) ; MathJax 808 formules, 0 erreur ; aucun exercice retiré.
