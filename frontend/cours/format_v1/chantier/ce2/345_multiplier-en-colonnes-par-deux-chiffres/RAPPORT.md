# 345 — Multiplier en colonnes par deux chiffres

## Refonte du 14 novembre 2026

Agent principal seul, après publication vérifiée du chapitre 344. Source initiale sauvegardée et conversion exécutée une seule fois. Cours 346, fiche 284, neuf identifiants 4716 à 4724 conservés ; 27 questions. Les fichiers finaux relus font foi après les retouches, pas le rédacteur initial.

Progression : groupes séparés en dizaines et unités, première multiplication avec retenues, nouvelle multiplication avec ses propres retenues, addition des deux lignes, dizaines entières et contrôle. Chaque question a méthode, étapes, résultat, puis chaque exercice une erreur fréquente et une solution courte. Les retenues des additions difficiles sont explicitement expliquées ; elles ne sont pas confondues avec celles des multiplications. Dans les problèmes, le schéma initial ne donne pas l’opération à choisir.

27 figures natives : bandes de groupes, opérations vierges et complétées, étapes isolées de multiplication et cartons réellement dessinés. Compilation complète **27/27 sans échec**, trois planches regardées. La deuxième planche de contact tronquait visuellement une vignette large dans la composition : contrôle direct des PNG concernés, puis des captures téléphone, montrant les figures complètes et espacées ; aucun défaut de l’image publiée. Aucune modification de l’outil partagé.

`verif_345.py` : **1 405 contrôles réussis**, dont **129 égalités extraites**. Les deux produits et leur somme sont vérifiés indépendamment, puis les chiffres sont relus dans le TikZ à leurs positions de rangs. Retenues des étapes isolées contrôlées par le produit du bloc inférieur, sans réutilisation entre multiplications. Vérification des seize bandes du cours, des vingt-quatre bandes de sièges et des dix-huit cartons effectivement dessinés, conservation des quantités et espacement. Contrôle des inconnues, couleurs, correspondances, identifiants et empreintes de sauvegarde de la source.

Format et navigateur : **58 vues ordinateur/téléphone sans problème**. Relecture visuelle du cours entier (trois captures), fiche entière, neuf énoncés et neuf corrigés détaillés sur téléphone, solutions 1 et 9 également. Cases et chiffres lisibles, aucune réponse cherchée dans les énoncés. Clarification d’une phrase du cours : deux fois 125 donne 250, vingt fois donne dix fois plus ; vérification numérique relancée, format validé, deux vues ciblées et captures de cours relues. Allègement d’une phrase de l’énoncé 4723, contrôle ciblé de ses six vues sans problème et capture relue. Les parties des longues captures sont des découpes de relecture avec recouvrement, pas des coupures du document.

Chapitre prêt pour sauvegarde intégrale et simulation avant publication. Les fichiers finaux font foi, ne pas relancer le rédacteur initial.


### Publication vérifiée — 345

Mis en ligne et relu le 2026-11-14 à 18 h 47 (Paris). 1 cours, 1 fiche(s), 9 exercices ; 27 figures distinctes à 27 emplacements. **144 contrôles de relecture en production réussis** : titres, textes, énoncé affiché, dimensions, textes alternatifs et empreintes des images du stockage conformes aux fichiers validés.

Sauvegarde intégrale avant écriture : `345_integrale_avant_publication_20261114-184542.json` dans `sauvegardes/`. Sauvegarde automatique de l'import : voir `etat.json`. Retrait de 0 variantes, avec sauvegarde dans `format_v1/sauvegardes/`. Cascade simulée : {}. Journaux : `345_simulation.log`, `345_publication.log`, `345_retrait.log`, `345_relecture_publication.log` et JSON de preuve.

## Refonte niveau 6e et schémas partout — 18/11 11 h 57
Cours 3 807 → 14 000+ car. (prérequis, sens des deux lignes, retenues à recommencer, zéro de la ligne des dizaines, encadrement, parties VI problèmes et VII réflexes) ; 8 schémas de cours (3 ajoutés). Fiche : 3 schémas (2 ajoutés). Exercices : Q4 posée partout, 6 schémas ajoutés dans d'autres questions (bandes de groupes, encadrements, barres besoin/réserve, 217 × 3) ; 4724 : calcul juste présenté comme « incorrect » réécrit ; nombres ≥ 1 000 des bandes écrits avec espace (verif adapté) ; corrigé moyen 1 129 → 3 000+. 20 schémas ajoutés (47). verif_345 : 1 570 contrôles ; pédagogie conforme.

## 02/12 — Transition texte → images (CE2 13/36), en ligne à 00 h 07

- Corrigés des 9 exercices réécrits en entier (transition_345.py, ETAPES) : une méthode, une étape, un résultat et une erreur fréquente à chacune des 36 questions ; un « À retenir » par exercice.
- 10 figures nouvelles : 4 dans le cours (36 × 14 et 213 × 12 posés, multiplier par 30, encadrement de 36 × 14), 6 dans les corrigés (les deux lignes, ligne des dizaines, deux produits de 308, colonne du zéro, ligne de zéros, valeur du 1 de 12).
- Cours réécrit (→ 3 143 car., 12 figures) ; fiche raccourcie à 1 212 car., cinq images.
- Mesures : 0,92 image/question, 170 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_345.py = verif_345_origine.py (1 500, 140 égalités extraites) + verif_transition_345.py (236) ; aucun exercice retiré.
