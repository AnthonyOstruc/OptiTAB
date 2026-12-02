# 333 — Lire et écrire jusqu’à 10 000

## Refonte du 13 novembre 2026

Agent principal seul. Ancien lot du 2 novembre conservé à part ; source actuelle exportée en lecture seule puis copiée dans `sauvegardes/333_source_initiale/` avant conversion unique. Cours 334 et fiche 272 réécrits ; anciens encadrés objectifs non fermés remplacés et titre de fiche aligné sur la notion.

Neuf exercices différents conservant les neuf identifiants existants, vingt-sept questions. Méthode, raisonnement, résultat, erreur fréquente et solution courte dans chaque bloc. La lecture, l'écriture, l'orthographe, la construction avec du matériel, la modification des rangs, le compteur, l'inventaire et la synthèse ont des objectifs distincts. Le champ jusqu'à 10 000 est effectivement traité, sans prolonger les suites au-delà. Les exemples chiffrés du cours sont distincts des tâches des exercices.

Vingt-quatre figures natives compilées : matériel multibase, bouliers et compteurs ; les trois anciennes images seront remplacées, vingt et une ajoutées. La collection à construire et les réponses de compteur restent vierges dans les énoncés. Les réponses des corrections sont vertes.

## Validation avant publication

`verif_333.py` : 938 contrôles réussis, dont 11 calculs extraits, les quantités réellement dessinées et les 27 questions. Vérification de format avec navigateur : OK. Contrôle des 58 vues téléphone et ordinateur : aucun problème détecté. Relecture visuelle des trois planches, du boulier 5 726 après resserrement, des trois parties du cours, de la fiche, des neuf énoncés et corrigés détaillés et des solutions du premier et du dernier exercice : aucun chevauchement ni débordement observé. Découpe locale des longues captures pour conserver une lecture à taille réelle. Les sources de rédaction initiale sont historiques ; les textes et figures finaux font foi.


### Publication vérifiée — 333

Mis en ligne et relu le 2026-11-13 à 23 h 59 (Paris). 1 cours, 1 fiche(s), 9 exercices ; 24 figures distinctes à 24 emplacements. **135 contrôles de relecture en production réussis** : titres, textes, énoncé affiché, dimensions, textes alternatifs et empreintes des images du stockage conformes aux fichiers validés.

Sauvegarde intégrale avant écriture : `333_integrale_avant_publication_20261113-235821.json` dans `sauvegardes/`. Sauvegarde automatique de l'import : voir `etat.json`. Retrait de 0 variantes, avec sauvegarde dans `format_v1/sauvegardes/`. Cascade simulée : {}. Journaux : `333_simulation.log`, `333_publication.log`, `333_retrait.log`, `333_relecture_publication.log` et JSON de preuve.

## Reprise des schémas — 17/11 18 h 57
Cours 4 627 → 14 068 car. (nouvelle partie VI « Les grands nombres dans la vie de tous les jours ») ; 9 questions 4 ajoutées (36 questions) ; corrigé moyen 1 194 → 3 030 car. ; 9 « À retenir » ; 13 schémas ajoutés (3 cours, 1 fiche, 9 questions 4) ; verif_333 1 020/0 ; controle_pedagogie conforme

## 01/12 — Transition texte → images (CE2 1/36), en ligne à 22 h 56

- Corrigés des 9 exercices réécrits en entier (transition_333.py, ETAPES) : une méthode, une étape, un résultat et une erreur fréquente à chacune des 36 questions ; un « À retenir » par exercice.
- 19 figures nouvelles : 4 dans le cours (tableau de numération, échange de dix centaines, nombres de 70 à 99, sauts de cent), 15 dans les corrigés (tableaux de numération, nombres lus en deux morceaux, valeur des chiffres, zéros des rangs vides, trois échanges de 3 999 à 4 000, cartes, collection de 8 409).
- Cours réécrit (14 068 → 3 537 car., 12 figures) ; fiche : cinq images (1 115 car.).
- Mesures : 0,92 image/question, 190 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_333.py = verif_333_origine.py (1 086, 24 calculs extraits, écritures en lettres) + verif_transition_333.py (249) ; MathJax 41 formules, 0 erreur ; aucun exercice retiré.
