# 344 — Multiplier en colonnes par un chiffre

## Refonte du 14 novembre 2026

Agent principal seul. Source initiale sauvegardée avant conversion unique. Cours 345, fiche 283, neuf identifiants 4707 à 4715 conservés, 27 questions. Les fichiers finaux relus font foi ; ne pas relancer le script de rédaction initiale après les retouches.

Progression : trois groupes égaux ; alignement sous les unités ; échange concret des unités ; retenues en dizaines puis centaines ; milliers et zéros ; vérifications et problèmes ; synthèse sur la retenue oubliée. Chaque question dispose d’une méthode, d’un raisonnement, d’un résultat, puis chaque exercice d’une erreur fréquente et d’une solution courte. Les deux problèmes utilisent des groupes égaux et une seule action finale. L’exercice 4711 demande les rangs à zéro sans donner d’avance leur nombre dans l’énoncé suivant le calcul.

25 figures natives, comprenant les opérations vierges puis complétées en vert et deux échanges réellement dessinés. Compilation complète **25/25 sans échec**, trois planches regardées. Finition des deux problèmes : leurs schémas initiaux montrent uniquement six paquets de 248 ou sept classes de 125, sans révéler l’opération que l’élève doit choisir ; opérations posées uniquement dans les corrigés. Recompilation ciblée **2/2** et nouvelles captures des deux exercices.

`verif_344.py` : **1 926 contrôles réussis**, dont **102 égalités extraites**. Produits contrôlés indépendamment par sommes des produits de rangs ; retenues vérifiées par le produit du bloc inférieur, puis lues dans le TikZ réellement produit. Chiffres à la bonne abscisse, couleurs, rangs et facteur sous U, cases vierges, premières unités seules dans l’étape partielle. Dix-huit et trente-deux unités réellement dessinées ; barres de dix comportant neuf séparations ; unités restantes 8 et 2 ; conservation des quantités et distances sans chevauchement. Contrôles des groupes des problèmes, identifiants et sauvegarde de source intacte.

Format et navigateur : **58 vues ordinateur/téléphone, aucun problème**, puis **12 vues ciblées** des deux problèmes après leur finition, sans problème. Relecture visuelle du cours entier (trois parties), de la fiche, des neuf énoncés et neuf corrigés détaillés sur téléphone, ainsi que des solutions 1 et 9. Les longues captures sont découpées avec recouvrement pour la relecture ; les documents eux-mêmes restent continus. Aucun chevauchement ni chiffre coupé constaté. Chapitre prêt pour sauvegarde intégrale, simulation et publication.


### Publication vérifiée — 344

Mis en ligne et relu le 2026-11-14 à 18 h 35 (Paris). 1 cours, 1 fiche(s), 9 exercices ; 25 figures distinctes à 25 emplacements. **138 contrôles de relecture en production réussis** : titres, textes, énoncé affiché, dimensions, textes alternatifs et empreintes des images du stockage conformes aux fichiers validés.

Sauvegarde intégrale avant écriture : `344_integrale_avant_publication_20261114-183252.json` dans `sauvegardes/`. Sauvegarde automatique de l'import : voir `etat.json`. Retrait de 0 variantes, avec sauvegarde dans `format_v1/sauvegardes/`. Cascade simulée : {}. Journaux : `344_simulation.log`, `344_publication.log`, `344_retrait.log`, `344_relecture_publication.log` et JSON de preuve.

## Refonte niveau 6e et schémas partout — 18/11 11 h 45
Cours 3 652 → 14 000+ car. (prérequis, sens de la retenue, phrases à dire, zéro intérieur 209 × 4, vérifications, parties V problèmes, VI réflexes, VII deux ordres et monnaie) ; 8 schémas de cours (4 ajoutés). Fiche : 3 schémas (2 ajoutés). Exercices : Q4 avec multiplication posée partout, 4 schémas ajoutés dans d'autres questions (vérification par les rangs, encadrement, réserve) ; point + erreur fréquente par question ; « À retenir » ; corrigé moyen 1 133 → 3 033. 19 schémas ajoutés (44). verif_344 : 2 115 contrôles ; pédagogie conforme.

## 02/12 — Transition texte → images (CE2 12/36), en ligne à 00 h 01

- Corrigés des 9 exercices réécrits en entier (transition_344.py, ETAPES) : une méthode, une étape, un résultat et une erreur fréquente à chacune des 36 questions ; un « À retenir » par exercice.
- 13 figures nouvelles : 4 dans le cours (214 × 4, 312 × 3 par les rangs, encadrement de 325 × 4, 406 × 3), 9 dans les corrigés (facteur sous les unités, retenues, milliers, zéro de 507, lecture de Noé, doubler 3 500, 876 × 8, 40 × 5, étiquettes isolées). Une figure qui doublait une image existante a été remplacée.
- Cours réécrit (→ 3 156 car., 12 figures) ; fiche raccourcie à 1 149 car., cinq images.
- Mesures : 0,92 image/question, 179 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_344.py = verif_344_origine.py (2 109, 155 égalités extraites) + verif_transition_344.py (240) ; aucun exercice retiré.
