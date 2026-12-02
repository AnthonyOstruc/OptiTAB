# 325 — Horaires et durées

## Refonte du 13 novembre 2026

Agent principal seul. Source initiale sauvegardée dans `sauvegardes/325_source_initiale/` avant conversion unique. L'ancien encadré objectifs non fermé est remplacé par la réécriture intégrale du cours 326. Fiche 264 réécrite.

Dix exercices et trente questions, cinq variantes retirées explicitement. Lecture et placement des aiguilles, conversions jours/heures/minutes et fractions usuelles d'heure, comparaison, durée entre deux cadrans, voyage en deux étapes, départ avec marge, cinéma et bus, planning régulier et passage à minuit. Méthodes, étapes, résultats, erreurs fréquentes et solutions courtes pour chaque exercice.

Vingt-sept figures natives en cours de compilation : aiguilles avec progression réelle de l'heure, deux cadrans à lire, bandes et frises proportionnelles ; paliers non proportionnels annoncés sans échelle. Les énoncés masquent les horaires à calculer et n'ont pas de réponses vertes.

`verif_325.py` : 425 contrôles réussis, dont 39 calculs extraits des textes. Conversions, durées, départs, arrivées, marges, prochains horaires, changement de jour, positions et longueurs réelles des aiguilles, 60 graduations, 12 nombres, partitions des bandes et proportions des frises sont vérifiés. Une parenthèse en trop dans le vérificateur a été corrigée avant son exécution complète.

27/27 figures compilées et trois planches relues. Les aiguilles affichent la progression exacte des heures avec les minutes. La frise du cours avait deux horaires trop proches : le second a été placé sur une ligne plus basse avec un repère pointillé, sans modifier sa position chronologique. Cette figure recompilée passe 1/1 contrôle. Le cours a été recapturé et regardé.

Espaces insécables ajoutées dans les expressions d'heures et de minutes pour éviter les coupures entre nombre et unité. Après ces dernières finitions, vérification navigateur complète et 64 vues téléphone/ordinateur : aucun débordement, aucune formule en erreur ou image manquante. Les trois parties du cours, la fiche, les dix énoncés et les dix corrigés détaillés ont été regardés sur téléphone. La frise modifiée et les textes concernés ont été revus ; solutions courtes des premier et dernier exercices relues.

Prêt pour sauvegarde complète, simulation puis publication limitée à la notion 325 et ses cinq retraits explicites.


### Publication vérifiée — 325

Mis en ligne et relu le 2026-11-13 à 15 h 40 (Paris). 1 cours, 1 fiche(s), 10 exercices ; 27 figures distinctes à 27 emplacements. **150 contrôles de relecture en production réussis** : titres, textes, énoncé affiché, dimensions, textes alternatifs et empreintes des images du stockage conformes aux fichiers validés.

Sauvegarde intégrale avant écriture : `325_integrale_avant_publication_20261113-153723.json` dans `sauvegardes/`. Sauvegarde automatique de l'import : voir `etat.json`. Retrait de 5 variantes, avec sauvegarde dans `format_v1/sauvegardes/`. Cascade simulée : {'curriculum.Exercice': 5, 'curriculum.ExerciceImage': 1}. Journaux : `325_simulation.log`, `325_publication.log`, `325_retrait.log`, `325_relecture_publication.log` et JSON de preuve.

## Refonte au niveau 6e du 16 novembre 2026 (coordinateur, « tout refaire » + « des schémas partout »)

- Avant : cours ≈ 5 600 car., corrigés ≈ 1 100 car. en moyenne, 0 « À retenir », 30 questions, fiche avec une seule figure.
- Figures : 27 conservées (vérifiées) + **13 nouvelles** : cours (quarts d'heure sur le cadran, affichages 06:35 et 18:35, paliers pour reculer jusqu'à un départ) et un schéma vert dans le corrigé de chaque question 4 (horloge 3 h 50, aiguilles de 8 h 15, 250 min = 4 h 10 min, durées D et E, paliers 10 h 48 → 12 h 15, arrivée 18 h 15, départ 13 h 35, film et bus de 22 h 30, départs toutes les 15 min, passage de minuit 22 h 50 → 00 h 25) ; fiche 264 : deux figures.
- Cours 326 (≈ 14 100 car.), conforme à COUVERTURE.md (pas de secondes, pas de calcul posé en base soixante) ; schéma dans chaque partie.
- Exercices : mêmes 10 Id ; 10 questions ajoutées (40) ; « À retenir », erreurs fréquentes et points méthode partout (corrigé moyen ≈ 3 070 car.).
- Contrôles : verif_325 523/0 (86 calculs) ; controle_pedagogie conforme ; verifier_notion --navigateur OK ; controle_apercu aucun problème.
- MISE EN LIGNE le 16/11 à 20 h 27 (sauvegarde avant_import_20261116-202709.json).

## Reprise des schémas — 17/11 20 h 48
86 calculs refaits justes ; 30 figures relues (toutes les horloges vérifiées à l'angle près) ; fausse égalité « 21 h 80 » réécrite en mots (4495) ; légende 4487 corrigée ; 3 erreurs fréquentes en double retirées ; textes de lecture de frise alignés sur les figures ; 523 contrôles OK

## 01/12 — Transition texte → images (CM1 14/21), en ligne à 21 h 52

- Corrigés des 10 exercices réécrits en entier (transition_325.py, ETAPES) : une méthode, une étape, un résultat et une erreur fréquente à chacune des 40 questions ; un « À retenir » par exercice ; 63 calculs extraits et vérifiés par le contrôle.
- 16 figures nouvelles : 3 dans le cours (journée de 24 h, avancer d'une durée par paliers, comparer 70 et 75 min), 13 dans les corrigés (lecture de 9 h 25, affichages digitaux et durée, aiguille de Noé, 52 heures, comparaisons de durées, deux activités, départ et arrivée, 170 contre 165 min, paliers vers la première gare, départ à 8 h 35, marche jusqu'au bus, attente de 8 min, 75 minutes = 1 h 15 min).
- Relecture : une étiquette trop serrée déplacée sous la bande.
- Cours réécrit (14 026 → 3 579 car., 12 figures) ; fiche : quatre images.
- Mesures : 0,82 image/question, 195 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_325.py = verif_325_origine.py (565) + verif_transition_325.py (258) ; aucun exercice retiré.
