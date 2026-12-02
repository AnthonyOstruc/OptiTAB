# Notion 139 (6e) : Horaires et durées

## Refonte 10 exercices 2026-11-09

**État : prêt** (refonte_6e_139, 2026-11-09). Référence : `source_en_ligne/` (ré-export du 04/11 : cours 147, fiche 210, 21 exercices). 10 exercices gardés (Id inchangés, tous réécrits de zéro, nouveaux titres), 11 retirés (`exercices_retires.txt`), aucun `nouveau-N`, aucune ligne `Id:` modifiée. Sauvegarde des fichiers d'avant la refonte : `sauvegardes/avant_refonte_20261109/` (l'`etat.json` qui s'y trouve a été copié après son passage à « en_cours » ; l'état précédent était « importe » du 01/11).

### Programme vérifié
Texte officiel archivé (`livre/archives/programmes-officiels/sixieme-2026/` : arrêté du 10 avril 2025, BO n° 16 du 17 avril 2025, rentrée 2026, et « Exemples de réussite 6e »). Automatismes : lire l'heure (aiguilles, digital, secondes), placer les aiguilles, unités jour/h/min/s et relations, année bissextile, siècle, millénaire, demi/quart/trois quarts d'heure. Objectifs : calculs sur horaires et durées, problèmes, conversions ; écritures sexagésimale et décimale (0,1 h = 6 min…) ; perspective historique sur les calendriers (reprise en « Pour aller plus loin »). Couverture détaillée : `COUVERTURE_PROGRAMME.md` (réécrite).

### Cours et fiche
- **Cours 147 réécrit de zéro façon manuel** (titre inchangé) : objectifs, prérequis ; I. horaire et durée, lire l'heure (horloge 4 h 38 min 15 s dessinée, lecture détaillée, 24 h et digital), placer les aiguilles, erreur « 9 h 45 » ; II. unités (propriété, chaîne des unités en colonne, fractions d'heure, calendrier julien/grégorien) ; III. convertir (multiplier, division euclidienne : 410 min, 5 000 s, 100 h ; écriture décimale avec bande d'une heure en dixièmes, tableau 0,1/0,25/0,5/0,75 h, piège 1,30 h = 1 h 18 min) ; IV. durée entre deux horaires (frise), fin et début (spectacle, car), passage de minuit (frise), addition et soustraction posées, lecture d'une fiche horaire de bus ; « À retenir ».
- **Fiche 210 refaite** (titre « Résumé : Horaires et durées » inchangé) : définitions, lecture de l'horloge, chaîne des unités, tableau des relations, conversions, tableau décimal, frise, méthodes, 5 erreurs classiques.
- Exemples du cours et de la fiche tous différents des données des exercices (contrôlé par `verif_139.py`).

### Exercices gardés (10)
| Id | Titre | Contenu |
|---|---|---|
| 3421 | Découverte - Lire l'heure sur une horloge à aiguilles | 3 horloges dessinées (h, min, s), 24 h et affichage digital, erreur de Tom (10 h 55 lu 11 h 55), placer les aiguilles pour 16 h 45 |
| 3419 | Découverte - Horaire ou durée ? Les unités de temps | programme de sortie (tableau) : horaires / durées, relations entre unités, fractions d'heure, siècle et millénaire, unité adaptée, année bissextile 2028 |
| 3423 | Découverte - Calculer une durée entre deux horaires | cours de musique, piscine (frise), erreur d'Hugo (1,85 → « 1 h 85 min »), course au cross à la seconde près |
| 3428 | Entraînement - Calculer un horaire de fin ou de début | film de 135 min, départ d'un train (à rebours), bateau de nuit (passage de minuit), gâteau à enfourner |
| 3429 | Entraînement - Additionner et soustraire des durées | randonnée en 3 étapes (3 h 85 min à corriger, total, avance), relais de natation (secondes, record, emprunt) |
| 3432 | Entraînement - Convertir des durées | vers min et s, division euclidienne (250 et 1 000 min), 10 000 s en h min s, 500 h en semaines jours heures, 40 mois ou 3 ans |
| 3426 | Entraînement - Écriture décimale d'une durée | 0,5/0,25/0,75/0,1 h, décimal → h min, h min → décimal, piège 1,3 h, ranger trois durées |
| 3433 | Problème - Lire une fiche horaire de train | fiche TER Tours–Orléans (vrai tableau), lecture, durées et train direct, choisir un train, correspondance manquée et retard maximal |
| 3436 | Problème - L'emploi du temps de Sami | emploi du temps du lundi (vrai tableau) : cours de 55 min, pauses, temps de cours, temps au collège, « 26 heures de cours ? » |
| 3439 | Synthèse - Une sortie au musée en bus | fiche horaire de bus (prochain bus, ami dans 12 min, trajet), visite de 1,75 h, absence en h min puis 3,4 h |

Progression : 3 Découverte, 4 Entraînement, 2 Problème, 1 Synthèse. Chaque corrigé : une partie par question avec méthode, étapes détaillées, résultat encadré ; erreur fréquente et « À retenir » dans chaque exercice ; `Solution:` courte. Tous les tableaux de données sont de vrais tableaux (fiches horaires avec espaces insécables, pour que « 6 h 52 » ne se coupe pas).

### Exercices retirés (11)
3420, 3422, 3424, 3425, 3427, 3430, 3431, 3434, 3435, 3437, 3438 : exercices de deux questions d'une ligne, doublons entre eux ou repris en plus complet dans les 10 gardés (minutes et secondes, heure suivante, fractions d'heure, horloge à secondes, 2,75 h, minuit, chronos, enregistrement, fermeture, répétition, temps exprimés autrement). Détail et raison de chacun dans `exercices_retires.txt`.

### Figures (18 neuves, 20 emplacements, style livre, `figures/figures.py`)
- En ligne : 5 images (horloge 15 h 25 ×2, frise de minuit ×3) ; toutes remplacées ou plus appelées. 0 image conservée.
- Cours (5) : horloge avec légende des aiguilles, chaîne des unités en colonne (× en vert, ÷ en orange), bande d'une heure en dixièmes (0,1 h = 6 min), frise 9 h 47 → 11 h 15, frise de minuit. Fiche (2) : unités, frise.
- Exercices : 3421 trois horloges (énoncé) / lectures en vert + horloge D aux aiguilles vertes ; 3423 frise avec « ? » (énoncé) / étapes vertes ; 3428 frise à rebours (train) et frise de minuit (bateau) ; 3426 bande avec 0,4 h = 24 min en vert ; 3433 frise du trajet et frise de la correspondance (retard en orange, 6 min en vert) ; 3436 frise de la journée ; 3439 frises de la visite et de l'absence.
- Horloges : aiguilles placées exactement (petite aiguille 0,5° par minute et 1/120° par seconde, etc.), relues par `verif_139.py`. Frises : étiquettes calculées à partir des données (horaires, durées, totaux), mêmes données relues par le script.
- `figures_livre.py` : 0 chevauchement texte / trait, aucune tolérance ; largeurs ≤ 900 px ; figures resserrées après la 1re passe téléphone (voir ci-dessous).
- 3 anciennes images de la version précédente (`figures/images/horloge_1525.png`, `minuit.png`, `minuit_corrige.png`) laissées en place, non utilisées.

### Contrôles
- `verif_139.py` : **452 contrôles**, 0 échec (`139_verification.log`) : 136 relations des textes recalculées en rationnels exacts (sympy), y compris les chaînes en heures-minutes-secondes (« 13 h 65 min − 2 h 20 min = 11 h 45 » converti en secondes) ; tests de mutation (4 égalités fausses détectées) ; chaque réponse recalculée en arithmétique d'horaires (modulo 24 h) et retrouvée dans le corrigé et la solution ; fiches horaires et emploi du temps relus dans le texte (horaires croissants, créneaux contigus, cours de 55 min, bus toutes les 15 min) ; frises (étapes contiguës, somme = total, total présent dans le texte), horloges (angles ↔ lecture), énoncés sans la réponse ; structure (10 + 11 = 21 Id, progression, difficultés, une partie de corrigé et une réponse courte par question, aucune mention du brevet, capacités du programme couvertes).
- `verifier_notion.py --navigateur` : **OK, 0 problème** (`139_validation.log`). `controle_apercu.mjs` : aucun problème (`139_captures.log`, captures dans `captures_refonte/`), plus les énoncés des 10 exercices (`139_captures_enonces.mjs`).
- Captures téléphone regardées en deux passes groupées (planches `139_planche_*.png`). Corrigé après la 1re passe : figures trop larges sur téléphone (légende de l'horloge passée dessous, unités en colonne, horloges sur deux rangées, frises et bande resserrées), tableau décimal en colonnes (cours et fiche), une vérification coupée (3432) et deux formules réduites (3429, cours) découpées ; après la 2e passe : cases horaires des fiches avec espaces insécables, fiche de bus transposée en colonnes, colonne inutile TER 4 retirée (elle débordait sur téléphone).

### Pour l'orchestrateur
- Après `publier_lot.ps1 6e 139`, lancer `retirer_exercices.py` (11 Id).
- Les fichiers de l'ancienne coordination (captures/, apercu_local.mjs, controle_final.py, verifier_visible.py, PREUVES_FINALES.json, verification_maths.json…) concernent l'ancienne version : laissés en place, non utilisés.

---

## Historique : 31 octobre 2026 (autre session)
Version précédente : 21 exercices de deux questions chacun, 3 figures (horloge 15 h 25, frises de minuit). Rapport complet dans `sauvegardes/avant_refonte_20261109/RAPPORT.md`.

## Reprise des schémas — 17/11 8 h 46
- 3 schémas ajoutés dans des corrigés qui n'en avaient pas : 3419 Q1 (frise horaires / durées), 3429 Q2 (frise des trois étapes, 6 h 20 min), 3432 Q3 (paquets de 60 min).
- Contrôles : verif_139 452/0 ; verifier_notion OK ; controle_apercu OK.
- MISE EN LIGNE le 17/11 à 8 h 46 (sauvegarde avant_import_20261117-084556.json).

## Reprise des schémas — 17/11 10 h 28
Relecture question par question : 1 schéma ajouté (3426 Q4, une heure en 10 parts de 6 min : 0,3 h = 18 min, donc 1,3 h = 1 h 18 min et non 1 h 30). verif mis à jour (les 11 exercices retirés ne sont plus en ligne). Contrôles : notion OK, aperçu OK, verif 452/452. Mis en ligne (sauvegarde avant_import_20261117-102832.json).

## Reprise des schémas — 17/11 22 h 48
63 calculs refaits, aucun faux ; 1 erreur fréquente rangée sous sa question (3432) ; 13 schémas vérifiés (horloges, frises), aucun à refaire ; outil de mise en forme des solutions corrigé (ne coupe plus « 7. b) »)

## 01/12 — Transition texte → images (6e 11/26), en ligne à 13 h 15

- Corrigés des 10 exercices réécrits en entier (transition_139.py, ETAPES) : méthode, étape, résultat et erreur fréquente à chacune des 45 questions ; 134 relations relues par le verif d'origine.
- 30 figures nouvelles : 8 dans les énoncés (horloge et calendrier 2028, frise du film, temps des nageurs, unités de durée, écran « 1,3 h », ligne TER, horloges d'arrivée et de sortie, ligne de bus), 16 dans les corrigés (affichage 16:05:30, chaîne des unités, février 2028, frises des durées, barres des conversions, droite graduée en minutes…), 6 dans le cours (horaire et durée, reculer, addition posée, paquets de 60 min, de 24 h, de secondes).
- Toutes les figures recompilées avec la règle de lisibilité (traits trop pâles renforcés).
- Cours réécrit (9 235 → 5 004 car. lus, 11 figures) ; fiche : une troisième image (2 004 car.).
- Mesures : 0,69 image/question, 285 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_139.py = verif_139_origine.py (450) + verif_transition_139.py (251) ; verif_139_origine lit les espaces insécables comme des espaces ; aucun exercice retiré.
