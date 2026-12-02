# 331 — Organiser et lire des données

## Refonte du 13 novembre 2026

Agent principal seul ; source initiale conservée dans `sauvegardes/331_source_initiale/` avant conversion unique. L'ancien encadré objectifs non fermé est remplacé avec le cours 332 entièrement réécrit. Fiche 270 courte ; dix exercices différents, trente questions, cinq retraits motivés.

Le regroupement enlève les clones numériques de fruits, menus et plantes. Il apporte les points à construire, deux courbes avec légende et symboles, le croisement texte/graphique et une enquête à réaliser par l'élève. Le premier recueil fourni reste un modèle à compter ; les résultats personnels de l'enquête ne sont jamais inventés. La synthèse associe collecte, état des livres et cartons dans une même situation. Les tableaux de données restent du texte natif lisible sur téléphone.

Vingt-trois figures natives compilées : sept anciennes remplacées, seize ajoutées ; l'image d'une variante retirée sera sauvegardée avant suppression. Axes gradués et unités explicites, échelles 1, 2 et 5 ; repères vierges pour les constructions et compléments verts dans les corrigés. Les carrés des deux courbes restent ouverts pour laisser voir les ronds aux points d'égalité. Trois planches relues, puis les trois parties du cours, la fiche, les dix énoncés et corrigés et deux solutions sur téléphone. Les longues captures ont été découpées localement pour la relecture. La consigne de 4580 a été précisée : construire le tableau à partir de la courbe.

473 contrôles exacts réussis, dont 37 calculs extraits des textes et vérification des coordonnées de chaque barre et point. Format et navigateur : aucun problème ; 64 vues téléphone/ordinateur sans débordement, formule en erreur ou image manquante. Six vues ciblées supplémentaires pour 4580 après clarification. Chapitre prêt pour sauvegarde intégrale, simulation et publication contrôlée.


### Publication vérifiée — 331

Mis en ligne et relu le 2026-11-13 à 20 h 17 (Paris). 1 cours, 1 fiche(s), 10 exercices ; 23 figures distinctes à 23 emplacements. **138 contrôles de relecture en production réussis** : titres, textes, énoncé affiché, dimensions, textes alternatifs et empreintes des images du stockage conformes aux fichiers validés.

Sauvegarde intégrale avant écriture : `331_integrale_avant_publication_20261113-201632.json` dans `sauvegardes/`. Sauvegarde automatique de l'import : voir `etat.json`. Retrait de 5 variantes, avec sauvegarde dans `format_v1/sauvegardes/`. Cascade simulée : {'curriculum.Exercice': 5, 'curriculum.ExerciceImage': 1}. Journaux : `331_simulation.log`, `331_publication.log`, `331_retrait.log`, `331_relecture_publication.log` et JSON de preuve.

## Refonte au niveau 6e du 16 novembre 2026 (coordinateur, « tout refaire » + « des schémas partout »)

- Avant : cours ≈ 5 300 car., corrigés ≈ 1 400 car. en moyenne, 0 « À retenir », 30 questions, fiche avec une seule figure, partie II du cours sans schéma, exercice 4573 sans aucun schéma.
- Figures : 23 conservées (vérifiées) + **13 nouvelles** : cours (tableau à double entrée avec la case lue, barre graduée de 2 en 2, points de mesure isolés) et un schéma vert dans le corrigé de chaque question 4 (autre enquête, tableau avec menu C — premier schéma de 4573 —, prêts du vendredi, banane à 7, chiot à 10 semaines, tickets du jeudi, plante à la semaine 6, printemps des deux villes, CM1A à payer, collecte du vendredi) ; fiche 270 : deux figures.
- verif_331 étendu : les hauteurs des nouvelles barres sont contrôlées comme les anciennes.
- Cours (≈ 14 050 car.), conforme à COUVERTURE.md ; schéma dans chaque partie.
- Exercices : mêmes 10 Id ; 10 questions ajoutées (40) ; « À retenir », erreurs fréquentes et points méthode partout (corrigé moyen ≈ 3 050 car.).
- Contrôles : verif_331 709/0 (98 calculs) ; controle_pedagogie conforme ; verifier_notion --navigateur OK ; controle_apercu aucun problème.
- MISE EN LIGNE le 16/11 à 21 h 31 (sauvegarde avant_import_20261116-213126.json).

## Reprise des schémas — 17/11 21 h 04
98 calculs refaits justes ; 29 graphiques relus (chaque barre et chaque point vérifiés sur l'échelle) ; points agrandis sur les graphiques à points et courbes ; 2 doublons et 1 conseil hors sujet retirés ; 8 erreurs fréquentes replacées ; 709 contrôles OK

## 01/12 — Transition texte → images (CM1 20/21), en ligne à 22 h 45

- Corrigés des 10 exercices réécrits en entier (transition_331.py, ETAPES) : une méthode, une étape, un résultat et une erreur fréquente à chacune des 40 questions ; un « À retenir » par exercice.
- Énoncé de 4573 illustré (tableau des menus, sans réponse) : 100 % d'énoncés illustrés.
- 20 figures nouvelles : 5 dans le cours (tableau des effectifs, bâtons de comptage, totaux des lignes et colonnes, plus grand effectif et moitié, placer un point), 1 dans un énoncé, 14 dans les corrigés (effectifs, feuille d'enquête, case et colonne, totaux dans les deux sens, menu A en tête, échelle de deux en deux, moitié des fruits, semaine 5 non mesurée, barre fausse, écarts de la plante, températures, saisons, car de 60 places, cartons de dix).
- Cours réécrit (14 098 → 3 627 car., 12 figures) ; fiche : quatre images.
- Mesures : 0,82 image/question, 210 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_331.py = verif_331_origine.py (749, 59 calculs extraits) + verif_transition_331.py (263) ; MathJax 59 formules, 0 erreur ; aucun exercice retiré.
