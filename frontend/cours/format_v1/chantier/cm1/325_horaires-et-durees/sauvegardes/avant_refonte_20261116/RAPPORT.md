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
