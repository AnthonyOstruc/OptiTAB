# 342 — Multiplier en décomposant

## Refonte du 14 novembre 2026

Agent principal seul, après publication vérifiée de 341. Source exportée sauvegardée avant conversion unique. Cours 343, fiche 281, neuf exercices 4689–4697 conservés ; aucun ajout ni retrait. 27 questions, avec méthodes, étapes détaillées, résultats et erreurs fréquentes. Progression depuis 36 jetons réellement dessinés, puis rectangles en deux parties, vers les deux ordres des facteurs et le choix de méthode.

Les capacités officielles portent sur un facteur de 11 à 99 et un petit facteur inférieur à 10 ; le cas 99 × 9 est traité. Tous les morceaux sont multipliés, les produits sont additionnés, les résultats intermédiaires peuvent être gardés sur l’ardoise. La décomposition en différence de l’ancien exercice du nombre voisin est remplacée par deux sommes correctes dont on compare l’utilité. Pas de formalisme littéral ni de technique de classe supérieure. Le problème des crayons utilise un nombre différent de l’entraînement ; les exemples du cours et de la fiche sont distincts des calculs principaux des exercices.

24 figures natives : 36 jetons coupés après dix colonnes, rectangles proportionnels avec rangées visibles, produits à compléter en dehors des traits, somme finale, partie manquante de 53 à retrouver, problèmes de crayons et de places. Dans l’exercice 4691, les deux produits intermédiaires sont fournis comme données pour travailler leur réunion : ils restent bleus dans l’énoncé, et le total n’est pas donné. Dans 4692, la petite partie est inconnue même dans le texte alternatif, puis complétée en vert.

Compilation : **24/24 figures produites sans échec**, trois planches complètes regardées. `verif_342.py` : **1 603 contrôles réussis**, dont **130 égalités extraites**, y compris les expressions à parenthèses. Contrôle des deux parties et de leurs produits, des largeurs, de la conservation des quantités, des rangées, des 36 jetons concrets et de leur espacement, des nombres effectivement dessinés, des données ou inconnues des énoncés, des identifiants et des empreintes de sauvegarde.

Finition téléphone : nombres des rectangles agrandis (titres et morceaux 16 pt, facteur 18 pt, produits 20 pt, somme 18 pt), puis nouvelle compilation complète **24/24**, trois planches relues et aperçu régénéré. Avertissements de largeur voisins de 900 px acceptés après vérification de leur réduction sur téléphone. Contrôle navigateur : **58 vues ordinateur/téléphone, aucun problème**. Toutes les captures téléphone du cours, de la fiche et des neuf énoncés/corrigés détaillés ont été regardées, ainsi que les solutions 1 et 9 ; aucun chevauchement ou découpage d’image constaté. Les parties 1–3 du cours et 1–2 du corrigé 3 sont seulement des découpes des longues captures, pas des coupures du document. Ajout de paragraphes entre les quatre calculs de l’exercice 4690, vérification numérique et format relancés, contrôle ciblé ordinateur/téléphone réussi et capture finale relue. Chapitre prêt pour sauvegarde intégrale et simulation de publication.


### Publication vérifiée — 342

Mis en ligne et relu le 2026-11-14 à 18 h 09 (Paris). 1 cours, 1 fiche(s), 9 exercices ; 24 figures distinctes à 24 emplacements. **135 contrôles de relecture en production réussis** : titres, textes, énoncé affiché, dimensions, textes alternatifs et empreintes des images du stockage conformes aux fichiers validés.

Sauvegarde intégrale avant écriture : `342_integrale_avant_publication_20261114-180833.json` dans `sauvegardes/`. Sauvegarde automatique de l'import : voir `etat.json`. Retrait de 0 variantes, avec sauvegarde dans `format_v1/sauvegardes/`. Cascade simulée : {}. Journaux : `342_simulation.log`, `342_publication.log`, `342_retrait.log`, `342_relecture_publication.log` et JSON de preuve.

## Refonte niveau 6e et schémas partout — 18/11 11 h 27
Cours 3 798 → 14 000+ car. : prérequis, exemples par partie, nouvelles parties VI (problèmes) et VII (bons réflexes) ; 8 schémas de cours (4 ajoutés). Fiche : 3 schémas (2 ajoutés : oubli des unités 21 × 4, encadrement 24 × 6). Exercices : Q4 avec schéma dans les 9, 7 schémas ajoutés dans d'autres questions (coupure 40 + 49, 20 + 12, besoin de places, erreur de Noé…), point + erreur fréquente par question, « À retenir » ; corrigé moyen 1 080 → 3 000+. 22 schémas ajoutés (46). verif_342 : 1 812 contrôles ; pédagogie conforme ; aperçu OK.

## 01/12 — Transition texte → images (CE2 10/36), en ligne à 23 h 52

- Corrigés des 9 exercices réécrits en entier (transition_342.py, ETAPES) : une méthode, une étape, un résultat et une erreur fréquente à chacune des 36 questions ; un « À retenir » par exercice.
- 11 figures nouvelles : 4 dans le cours (35 × 4, 3 × 62, oubli d'une partie, encadrement de 37 × 4), 7 dans les corrigés (deux parties du rectangle, dizaines et unités, une colonne de moins, produits intermédiaires, méthodes courtes, zéro et un).
- Cours réécrit (→ 3 126 car., 12 figures) ; fiche : cinq images (1 093 car.).
- Mesures : 0,92 image/question, 177 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_342.py = verif_342_origine.py (1 768, 145 égalités extraites) + verif_transition_342.py (236) ; une erreur fréquente écrite comme égalité fausse a été reformulée en mots ; aucun exercice retiré.
