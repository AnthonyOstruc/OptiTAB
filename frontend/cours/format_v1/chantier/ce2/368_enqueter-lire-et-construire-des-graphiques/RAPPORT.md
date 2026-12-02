# 368 — Enquêter, lire et construire des graphiques

## Création au format v1 et refonte niveau 6e — 19/11

Chapitre jusque-là en ligne sans dossier de chantier (seulement source_en_ligne). Source sauvegardée dans sauvegardes/368_source_initiale avant tout travail.

Réécriture complète : cours 369 (enquête, effectifs, tableau d’effectifs, diagramme en barres à lire et à construire, choix d’une échelle régulière, tableau à double entrée, totaux), fiche 307, exercices 4923 à 4931 conservés (mêmes identifiants, mêmes titres, même ordre) et réécrits en quatre questions chacun. Les exercices 4927 et 4928 reprenaient le même tableau : 4927 utilise désormais un tableau de trois jours.

38 figures natives (figures/figures.py) : cartes-réponses, comptages par ronds, tableaux dessinés avec case croisée ou ligne des totaux, diagrammes en barres à échelle régulière (hauteurs proportionnelles calculées).

Vérification indépendante verif_368.py : effectifs recalculés depuis les listes de réponses, totaux des tableaux, hauteurs de toutes les barres, chaque égalité du texte recalculée.

## Refonte niveau 6e et schémas partout — 19/11 08 h 37
Création au format v1 et réécriture complète : cours 14 096 car. (9 figures), fiche 4 figures, 9 exercices de 4 questions (Id conservés ; 4927 avec un nouveau tableau de trois jours), 38 figures natives, corrigé moyen 3 037 car. ; verif_368 : 337 contrôles (59 calculs, 69 barres).

## Transition texte → images (02/12)
- 28 figures nouvelles : 11 dans le cours (étapes d'une enquête, question claire, un rond par réponse, tableau des effectifs, tableau à double entrée, ligne des totaux, diagramme de l'animal préféré, échelle de 5, choisir l'échelle, lire entre deux graduations, comparer deux barres), 3 dans les énoncés qui n'en avaient pas (4928 et 4927 : tableau avec ligne Total à compléter ; 4931 : les 15 cartes-réponses) et 14 dans les corrigés.
- Diagrammes, tableaux et comptages ajoutés tracés par les fonctions du chapitre et enregistrés sous leur nom : verif_368_origine les recontrôle (hauteurs des barres, effectifs).
- Images du cours et de la fiche qui reprenaient un exercice avec sa réponse retirées : cours_cartes, cours_tri et fiche_tri (4923), cours_construire (4925), cours_tableau, cours_totaux et fiche_tableau (4928), cours_barres, cours_lire et fiche_barres (4926), cours_echelle10 et fiche_echelle (4930). Données du cours nouvelles (animaux, repas, sorties).
- Cours 3 272 caractères, 12 images ; fiche 695 caractères, 5 images ; 0,92 image par question ; 212 caractères par question ; 100 % des énoncés illustrés.
- Contrôles : verif_368_origine 375 justes, verif_transition_368 272 justes ; TOUT EST JUSTE.
- Publié le 02/12 à 09:01 (formules testées dans MathJax).
