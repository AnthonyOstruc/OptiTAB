# 308 — Lire l'heure et calculer des durées

## Refonte du 10 novembre 2026

Rédaction directe par Codex, sans sous-agent. Source copiée dans `sauvegardes/308_source_initiale/` avant conversion unique ; file et état en cours mis à jour. Aucun git ; aucune écriture en production pendant la rédaction.

Cours 309 et fiche 247 réécrits : instant et durée, trois aiguilles et affichage numérique, contexte matin/soir, unités jour/heure/minute/seconde, conversions et regroupements, comparaison, durée écoulée par étapes, fin/début, minuit et sommes de durées. Pas d'algorithme posé en base soixante. Dix exercices distincts, trente questions avec méthode/étapes/résultat, erreur fréquente et solution courte. Identifiants conservés : 4201, 4200, 4206, 4208, 4207, 4209, 4219, 4217, 4214, 4218. Onze variantes retirées avec motifs, aucune création.

27 figures à 27 positions : sept de cours et dix paires énoncé/corrigé. Quatre anciennes positions remplacées, vingt-trois nouvelles ; une image d'un exercice retiré disparaîtra avec cet exercice après sauvegarde. Énoncés sans résultat écrit : cadran vide pour le placement, trois facteurs à compléter, instants inconnus dans les frises. Alt des horloges d'énoncé décrivant les positions des aiguilles plutôt que l'heure-réponse. Corrigés complétés en vert. Bandes de durées proportionnelles ; frises orientées par étapes, explicitement non à l'échelle.

`verif_308.py` : 436 contrôles réussis, 31 calculs extraits des textes. Positions des aiguilles relues depuis les coordonnées TikZ et comparées à des fractions exactes de tour ; trois heures de référence, sens, rayons et 60 graduations contrôlés. Calculs indépendants par datetime/timedelta pour chaque saut, départ, marge, changement de jour, retard, somme, reste, fin d'activité et sortie. Relations d'unités, décimal/fraction d'heure, classement avec égalité et rapports des bandes vérifiés ; intégrité de la source et rubriques importables contrôlées.

Première compilation 25/27 : trotteuse sur le chiffre 6 signalée dans deux cadrans. Relecture manuelle détectant aussi le passage sur le 3 dans le cadran du matin. Rayons de la grande aiguille et de la trotteuse réduits en conservant leurs directions et des longueurs distinctes, sans tolérance aux chevauchements. Titre de la frise à deux instants recentré. Reprise ciblée de cinq images : 5/5. Relecture des trois planches de toutes les figures ; flèche de recherche du début retournée vers la gauche, quatre frises reprises avec succès et mention non à l'échelle clarifiée. Aucune tolérance aux collisions ajoutée.

Première passe téléphone complète : trois parties du cours, fiche et les dix énoncés/corrigés regardés. Horloges lisibles et chiffres dégagés ; frises en lignes numérotées avec reprise de l'instant de liaison, sans chevauchement. Espaces des groupes de milliers rendus insécables après cette passe. Deuxième contrôle navigateur et captures finales après cette seule finition ; 64 vues contrôlées sur téléphone et ordinateur, aucun débordement, formule en erreur, image manquante ni dollar brut. Les calculs exacts restent à 436 contrôles réussis. Contrôle final des seules cartes affectées par les espaces avant publication.


### Publication vérifiée — 308

Mis en ligne et relu le 2026-11-10 à 19 h 42 (Paris). 1 cours, 1 fiche(s), 10 exercices ; 27 figures distinctes à 27 emplacements. **150 contrôles de relecture en production réussis** : titres, textes, énoncé affiché, dimensions, textes alternatifs et empreintes des images du stockage conformes aux fichiers validés.

Sauvegarde intégrale avant écriture : `308_integrale_avant_publication_20261110-194030.json` dans `sauvegardes/`. Sauvegarde automatique de l'import : voir `etat.json`. Retrait de 11 variantes, avec sauvegarde dans `format_v1/sauvegardes/`. Cascade simulée : {'curriculum.Exercice': 11, 'curriculum.ExerciceImage': 1}. Journaux : `308_simulation.log`, `308_publication.log`, `308_retrait.log`, `308_relecture_publication.log` et JSON de preuve.

## Refonte au niveau 6e du 16 novembre 2026 (coordinateur, choix du propriétaire « tout refaire »)

- Avant : cours 4 950 car., corrigés 1 170 car. en moyenne, 0 « À retenir », 30 questions, fiche sans figure.
- Figures : 27 conservées (toutes recalculées : aiguilles et frises exactes) + 1 nouvelle (frise d'une journée de 0 h à 24 h : nuit, matin, après-midi, soir ; midi, minuit ; 8 h du matin et 20 h) ; fiche 247 : horloge et frise par étapes.
- Cours 309 (≈ 14 000 car. : instant/durée, placer les aiguilles, lecture sur 24 h, affichage numérique, conversions jours/heures/minutes/secondes, regroupements par 60, quart/demie/trois quarts d'heure, semaine/année/siècle, comparer, frise, temps écoulé avec secondes, ne pas soustraire comme des décimaux, fin/début, minuit, plus de 24 h, additionner plusieurs durées, méthode générale), conforme à COUVERTURE.md (aucune technique posée en base soixante).
- Exercices : mêmes 10 Id ; 10 questions ajoutées (40) ; « À retenir », erreurs fréquentes et points méthode partout (corrigé moyen 3 123 car.).
- Contrôles : verif_308 510/0 (93 calculs extraits) ; controle_pedagogie conforme ; verifier_notion --navigateur OK ; controle_apercu aucun problème.
- MISE EN LIGNE le 16/11 à 15 h 48 (sauvegarde avant_import_20261116-154832.json).

## Reprise des schémas — 16/11 23 h 18
- 11 schémas ajoutés : 1 dans le cours (partie III, trois durées en barres de secondes) et 10 dans les corrigés de la question 4 (4201, 4200, 4206, 4208, 4207, 4209, 4219, 4217, 4214, 4218) : frises, chaîne des unités, horloge, barres de durées.
- Contrôles : verif_308 533/0 ; controle_pedagogie conforme ; verifier_notion OK ; controle_apercu OK.
- MISE EN LIGNE le 16/11 à 23 h 18 (sauvegarde avant_import_20261116-231816.json).

## Reprise des schémas — 17/11 22 h 08
4 erreurs écrites comme de fausses égalités réécrites en mots (4200 « 2 jours 3 heures = 23 h », « 1 h 25 min = 125 min » ; 4206 « 2,5 h = 2 h 50 min » ; 4209 « 60−36 = 24 min ») ; « une heure et demie ≈ 90 min » corrigé en « = 90 min » (4200) ; « l'arrivée recule » ambigu corrigé (4217) ; 9 erreurs générales en double retirées ; 14 redites retirées, 16 vraies vérifications ou erreurs ajoutées ; aiguilles des horloges contrôlées à l'angle près, aucun schéma à changer

## 01/12 — Transition texte → images (CM2 18/21), en ligne à 19 h 37

- Corrigés des 10 exercices réécrits en entier (transition_308.py, ETAPES) : une méthode, une étape, un résultat et une erreur fréquente à chacune des 40 questions ; un « À retenir » par exercice ; 66 égalités vérifiées par le contrôle.
- 14 figures nouvelles : 4 dans le cours (tours d'aiguilles, affichage numérique, regrouper 90 min, quart/demie/trois quarts), 10 dans les corrigés (matin et soir, jours en heures, heures en secondes, zoom sur la grande aiguille, écart B − D, tableau h/min/s, reculer depuis la fin, frise de minuit, regrouper 75 s, frise de fin d'atelier).
- Heures et durées recalculées en secondes (TRX).
- Cours réécrit (14 106 → 4 137 car., 13 figures) ; fiche : quatre images.
- Mesures : 0,75 image/question, 191 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_308.py = verif_308_origine.py (533) + verif_transition_308.py (255) ; aucun exercice retiré.
