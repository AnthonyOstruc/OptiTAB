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
