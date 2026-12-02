# 323 — Masses et contenances

## Refonte du 13 novembre 2026

Agent principal seul. Source initiale conservée dans `sauvegardes/323_source_initiale/` avant la conversion unique. Les deux anciens encadrés non fermés sont remplacés dans la réécriture complète du cours 324 et de la fiche 262.

Dix exercices réécrits, cinq variantes fusionnées et motivées. Progression : grandeur et unité, équilibre de balance, transvasements, conversions de masses, conversions de contenances, récipient gradué, charge maximale, pesées avec récipient, partage en bouteilles complètes et synthèse d'arrosage. Toutes les questions possèdent méthode, étapes, résultat et solution courte ; une erreur fréquente termine chaque corrigé.

Vingt-sept figures natives compilées et relues sur les trois planches finales. Les étiquettes de la balance avaient été détectées sur un trait lors de la première compilation ; elles ont été placées dans leurs propres blocs, avec nombre et unité sur deux lignes. Les bras de la balance ont la même longueur. Les figures corrigées ont été recompilées et revues individuellement : 5/5 puis 7/7 contrôles de figures réussis, sans chevauchement. Les graduations, parts égales, bouteilles et proportions de la citerne ont été contrôlées.

`verif_323.py` : 370 contrôles réussis, dont 50 calculs extraits des textes. Conversions exactes, quantités conservées, charge limite, masses réellement dessinées, niveaux et graduations, nombre de bouteilles et proportions de la bande vérifiés. Source initiale intacte. Les écritures restent aux centièmes ; les fractions de dénominateur 1 000 ne sont pas introduites.

Contrôle navigateur : aucun problème. Les 64 vues téléphone/ordinateur passent sans débordement, formule en erreur ou image manquante. Les trois parties du cours, la fiche, les dix énoncés et les dix corrigés détaillés ont été regardés sur téléphone, ainsi que les solutions courtes des premier et dernier exercices. Après relecture, les espaces des milliers de la fiche ont été rendues insécables et la formulation « C peut contenir » a été précisée pour distinguer contenance et liquide présent. Fiche et exercice concernés recapturés et revus, sans problème.

Prêt pour sauvegarde complète, simulation puis publication limitée à la notion 323 et ses cinq retraits explicites.


### Publication vérifiée — 323

Mis en ligne et relu le 2026-11-13 à 15 h 06 (Paris). 1 cours, 1 fiche(s), 10 exercices ; 27 figures distinctes à 27 emplacements. **150 contrôles de relecture en production réussis** : titres, textes, énoncé affiché, dimensions, textes alternatifs et empreintes des images du stockage conformes aux fichiers validés.

Sauvegarde intégrale avant écriture : `323_integrale_avant_publication_20261113-150402.json` dans `sauvegardes/`. Sauvegarde automatique de l'import : voir `etat.json`. Retrait de 5 variantes, avec sauvegarde dans `format_v1/sauvegardes/`. Cascade simulée : {'curriculum.Exercice': 5}. Journaux : `323_simulation.log`, `323_publication.log`, `323_retrait.log`, `323_relecture_publication.log` et JSON de preuve.

## Refonte au niveau 6e du 16 novembre 2026 (coordinateur, « tout refaire » + « des schémas partout »)

- Avant : cours ≈ 6 500 car., corrigés ≈ 1 200 car. en moyenne, 0 « À retenir », 30 questions, fiche avec une seule figure.
- Figures : 27 conservées (vérifiées) + **13 nouvelles** : cours (bol plein = bol + contenu, balance qui penche, litre en quatre quarts ; « unites_enonce » réutilisée en partie I) et un schéma vert dans le corrigé de chaque question 4 (trois contenances estimées, balance 200 + 100 + 50 g, A versé dans D de 300 mL, bande 1,25 kg, étiquettes E/F/G, niveau 150 mL, charge 346 kg, soupe 1 150 g, 7 verres de 20 cL, citerne 80 L) ; fiche 262 : deux figures.
- Cours 324 (≈ 14 300 car.), conforme à COUVERTURE.md (centièmes au plus, pas de tableau de conversion mécanique) ; schéma dans chaque partie.
- Exercices : mêmes 10 Id ; 10 questions ajoutées (40) ; « À retenir », erreurs fréquentes et points méthode partout (corrigé moyen ≈ 3 080 car.).
- Contrôles : verif_323 491/0 (118 calculs) ; controle_pedagogie conforme ; verifier_notion --navigateur OK ; controle_apercu aucun problème.
- MISE EN LIGNE le 16/11 à 20 h 07 (sauvegarde avant_import_20261116-200742.json).

## Reprise des schémas — 17/11 20 h 42
115 calculs refaits justes ; 30 figures relues ; reste de 10 cL redessiné à la bonne hauteur (4465) ; phrase passe-partout retirée de 5 corrigés ; 3 formulations fausses ou confuses corrigées (4457, 4465, 4466) ; 10 erreurs fréquentes replacées ; 492 contrôles OK

## 01/12 — Transition texte → images (CM1 12/21), en ligne à 21 h 37

- Corrigés des 10 exercices réécrits en entier (transition_323.py, ETAPES) : une méthode, une étape, un résultat et une erreur fréquente à chacune des 40 questions ; un « À retenir » par exercice ; 84 calculs extraits et vérifiés par le contrôle.
- 15 figures nouvelles : 2 dans le cours (tableaux de conversion de 2,4 kg et de 1,5 L), 13 dans les corrigés (unités de masse, estimations, 720 g en kg, balance avec 50 g de chaque côté, contenance de A, grammes et centigrammes, masses rangées en kg, carafe de 100 cL, lecture à 250 mL, quatre caisses et un colis, bol et préparation, sixième bouteille, reste de la citerne).
- Relecture : deux figures reprises (étiquettes qui se chevauchaient sur la bouteille, masses trop serrées sur la balance).
- Cours réécrit (14 030 → 3 623 car., 12 figures) ; fiche : quatre images.
- Mesures : 0,82 image/question, 197 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_323.py = verif_323_origine.py (519) + verif_transition_323.py (259) ; MathJax 374 formules, 0 erreur ; aucun exercice retiré.
