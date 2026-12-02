# 324 — Aires et angles : comparer

## Refonte du 13 novembre 2026

Agent principal seul. Source initiale sauvegardée dans `sauvegardes/324_source_initiale/` avant conversion unique. Les anciens encadrés non fermés sont remplacés par la réécriture intégrale du cours 325 et de la fiche 263.

Dix exercices réécrits. Les cinq variantes retirées sont motivées. Aires : superposition et découpage sans mesure, pavages, centimètre carré, moitiés, encadrement courbe, lien avec le contour et agrandissement par pavage. Angles : lexique et quatre notations, comparaison avec rotation et gabarit, équerre, classement et invariance par prolongement. La synthèse impose deux conditions sur une pièce.

Vingt-sept figures natives en cours de compilation. La découpe de l'énoncé 4467 est repérée par des pointillés. Les étiquettes des points ont été écartées des prolongements ; l'espacement entre les titres des carrés a été augmenté.

`verif_324.py` : 268 contrôles réussis, dont 15 calculs extraits des textes. Les aires des polygones réellement dessinés, moitiés exactes, découpes, conservation des morceaux, ouvertures réellement dessinées, angles du panneau et positions des 12 carreaux intérieurs du disque sont contrôlés indépendamment. Trente-deux carreaux constituent le recouvrement. Aucun calcul d'aire de disque ou de mesure angulaire n'est enseigné aux élèves.

Les 27 figures sont produites. La première compilation avait signalé l'étiquette A sur le prolongement ; les étiquettes ont été décalées et les six figures concernées par les dernières corrections ont été recompilées : 6/6 contrôles réussis. Les deux figures de synthèse ont aussi été recompilées avec davantage d'espace entre la réponse du premier panneau et le titre du second : 2/2. Trois planches et figures retouchées regardées ; contrôles du navigateur sans problème.

Les 64 vues téléphone/ordinateur n'ont aucun débordement, aucune formule en erreur et aucune image manquante. Les quatre parties de capture du cours, la fiche, les dix énoncés et les dix corrigés détaillés ont été relus sur téléphone ; solutions courtes du premier et du dernier exercice revues. Aucun chevauchement repéré. Les coupures entre captures du cours sont des découpes d'image, pas des coupures d'affichage.

Prêt pour sauvegarde complète, simulation puis publication limitée à la notion 324 et à ses cinq retraits explicites.


### Publication vérifiée — 324

Mis en ligne et relu le 2026-11-13 à 15 h 23 (Paris). 1 cours, 1 fiche(s), 10 exercices ; 27 figures distinctes à 27 emplacements. **150 contrôles de relecture en production réussis** : titres, textes, énoncé affiché, dimensions, textes alternatifs et empreintes des images du stockage conformes aux fichiers validés.

Sauvegarde intégrale avant écriture : `324_integrale_avant_publication_20261113-152003.json` dans `sauvegardes/`. Sauvegarde automatique de l'import : voir `etat.json`. Retrait de 5 variantes, avec sauvegarde dans `format_v1/sauvegardes/`. Cascade simulée : {'curriculum.Exercice': 5, 'curriculum.ExerciceImage': 1}. Journaux : `324_simulation.log`, `324_publication.log`, `324_retrait.log`, `324_relecture_publication.log` et JSON de preuve.

## Refonte au niveau 6e du 16 novembre 2026 (coordinateur, « tout refaire » + « des schémas partout »)

- Avant : cours ≈ 6 300 car., corrigés ≈ 1 200 car. en moyenne, 0 « À retenir », 30 questions, fiche avec une seule figure.
- Figures : 27 conservées (vérifiées) + **13 nouvelles** : cours (compter par rangées, même contour et aires différentes, prolonger les côtés d'un angle) et un schéma vert dans le corrigé de chaque question 4 (carré coupé en bande, pavage 4 + 4 + 2, angle MON, quatre demi-carreaux, disque 5 × 5 encadré entre 5 et 21, angle droit w, rectangle EFGH, carré 3 × 3 et bande de 9, côté triplé, pièce U) ; fiche 263 : deux figures.
- Cours 325 (≈ 14 100 car.), conforme à COUVERTURE.md (pas de formule d'aire, pas de degrés ni de rapporteur) ; schéma dans chaque partie.
- Exercices : mêmes 10 Id ; 10 questions ajoutées (40) ; « À retenir », erreurs fréquentes et points méthode partout (corrigé moyen ≈ 3 110 car.).
- Contrôles : verif_324 357/0 (53 calculs) ; controle_pedagogie conforme ; verifier_notion --navigateur OK ; controle_apercu aucun problème.
- MISE EN LIGNE le 16/11 à 20 h 17 (sauvegarde avant_import_20261116-201652.json).

## Reprise des schémas — 17/11 20 h 46
48 calculs refaits justes ; 30 figures relues (disque : 12 et 32 carreaux recomptés) ; angle droit de P marqué d'un carré dans le corrigé (4481) ; 4 points « Lire le schéma » en double corrigés ; 2 erreurs fréquentes en double retirées, 1 scindée (4481) ; 357 contrôles OK

## 01/12 — Transition texte → images (CM1 13/21), en ligne à 21 h 45

- Corrigés des 10 exercices réécrits en entier (transition_324.py, ETAPES) : une méthode, une étape, un résultat et une erreur fréquente à chacune des 40 questions ; un « À retenir » par exercice ; 34 calculs extraits et vérifiés ; aucune mesure en degrés.
- 16 figures nouvelles : 3 dans le cours (carreau coupé en deux moitiés, coin de l'équerre sur un angle obtus, côté doublé et aire × 4), 13 dans les corrigés (recoller sans trou ni chevauchement, aire et longueur, demi-carreaux, sommet et côtés, côté prolongé, pointe complétée, encadrement du disque, superposition de deux angles, angles x / z / y et angles B / C contre l'équerre, petit carré, tableau côté et aire, pièce Q).
- Relecture : trois figures reprises (étiquette sur un trait, étiquette d'angle posée sur un côté, largeur).
- Cours réécrit (14 112 → 3 612 car., 12 figures) ; fiche : quatre images.
- Mesures : 0,82 image/question, 206 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_324.py = verif_324_origine.py (403) + verif_transition_324.py (258) ; MathJax 166 formules, 0 erreur ; aucun exercice retiré.
