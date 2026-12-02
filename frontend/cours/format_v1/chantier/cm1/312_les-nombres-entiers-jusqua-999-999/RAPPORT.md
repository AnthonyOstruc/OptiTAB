# 312 — Les nombres entiers jusqu’à 999 999

## Périmètre et préparation — 10 novembre 2026

Reprise directe par Codex, un seul agent. Consignes AGENTS, primaire, GUIDE, FORMAT et consigne de chapitre de 5e appliquées. Programme CM1 en vigueur et livre OptiTAB CM1 relus ; voir `COUVERTURE.md`. Aucun travail dans les chantiers 6e et MPSI, aucun commit ni push.

Ancien lot archivé au niveau CM1 après simulation. Export en lecture seule du contexte 51 : état initial de production conservé dans `source_en_ligne/`, copie complète dans `sauvegardes/312_source_initiale/`. Conversion unique ; cours 313 et fiche 251 intégralement réécrits.

Dix exercices conservés et réécrits : 4287, 4288, 4290, 4296, 4292, 4294, 4295, 4300, 4298, 4301. Cinq variantes à retirer avec sauvegarde : 4289, 4291, 4293, 4297, 4299 ; raisons dans `exercices_retires.txt`. Aucun nouvel identifiant nécessaire.

## Pédagogie et figures

Lecture et écriture, rôle des zéros, échanges d’une collection partiellement organisée, chiffre et nombre de paquets, décompositions additives et multiplicatives, comparaison et rangement de cinq nombres, encadrements et intercalation, six pas de graduation. La recherche par cartes et la recherche de tous les entiers possibles imposent de justifier. Les corrigés expliquent les échanges, les rangs décisifs et la vérification par recomposition.

Trente figures natives, trente emplacements : six cours et vingt-quatre exercices. Deux anciennes images remplacées, vingt-huit créations prévues. Énoncés sans les réponses, corrigés complétés en vert. Compilation à deux tâches dans l’outil partagé avec respect des verrous. Quatre planches et toutes les vues téléphone relues : textes détachés des traits, espacements, aucun chevauchement ni figure coupée. Les limites des captures successives du cours ne sont pas des coupures de la page.

## Validation avant publication

`verif_312.py` : 575 contrôles exacts réussis, dont 68 calculs extraits des textes. Recomposition de chaque quantité, valeurs et chiffres de position, encadrements, tous les nombres entre bornes, recherche exhaustive des 600 nombres possibles avec six cartes, cartons et inventaires. Vérification des coordonnées TikZ, graduations, points, rangs, quantités et absence de réponses vertes dans les énoncés ; correspondances et sources initiales intactes.

`verifier_notion.py --navigateur` et `312_capturer.mjs` : contrôles des 64 vues cours/fiche/exercices à 390 et 1280 px. Zéro débordement, zéro formule cassée, zéro image absente, zéro bloc en erreur. Première passe visuelle complète ; seconde passe limitée au cours et à l’exercice 4292 après explicitation des sommes de produits. Captures dans `captures_finales/` ; journaux `312_calculs.log`, `312_verification.log`, `312_captures.log`.

Publication autorisée par le propriétaire, après sauvegarde intégrale et simulation limitée à cette notion. La preuve de relecture de production sera ajoutée après contrôle des contenus et des empreintes des trente images stockées.


### Publication vérifiée — 312

Mis en ligne et relu le 2026-11-10 à 21 h 02 (Paris). 1 cours, 1 fiche(s), 10 exercices ; 30 figures distinctes à 30 emplacements. **159 contrôles de relecture en production réussis** : titres, textes, énoncé affiché, dimensions, textes alternatifs et empreintes des images du stockage conformes aux fichiers validés.

Sauvegarde intégrale avant écriture : `312_integrale_avant_publication_20261110-210007.json` dans `sauvegardes/`. Sauvegarde automatique de l'import : voir `etat.json`. Retrait de 5 variantes, avec sauvegarde dans `format_v1/sauvegardes/`. Cascade simulée : {'curriculum.Exercice': 5}. Journaux : `312_simulation.log`, `312_publication.log`, `312_retrait.log`, `312_relecture_publication.log` et JSON de preuve.

## Refonte au niveau 6e du 16 novembre 2026 (coordinateur, choix du propriétaire « tout refaire »)

- Avant : cours 6 000 car., corrigés 1 360 car. en moyenne, 0 « À retenir », 30 questions, fiche sans figure.
- Figures : 30 conservées (comptes vérifiés : collection 5 587, paquets, cartes, axes) + 1 nouvelle (centaine, dizaine, unité et échanges par dix jusqu'à la centaine de mille) ; fiche 251 : tableau des classes et matériel.
- Cours 313 (≈ 14 000 car. : lecture classe par classe, nombre dicté, espace entre classes, écriture en lettres, « mille » de classe, échanges, boîtes et cartons, construire avec moins de milliers, compter de mille en mille, nombre suivant, nombre de dizaines, valeur d'un chiffre, somme de produits, recomposer, écritures égales, ranger, symboles, intercaler, arrondir, encadrer de trois façons, lire et placer un point), conforme à COUVERTURE.md (pas de multiples/diviseurs, pas de nombres à sept chiffres sauf mention de 1 000 000 comme suivant de 999 999).
- Exercices : mêmes 10 Id ; 10 questions ajoutées (40) ; « À retenir », erreurs fréquentes et points méthode partout (corrigé moyen 3 014 car.).
- Contrôles : verif_312 626/0 (104 calculs) ; controle_pedagogie conforme ; verifier_notion --navigateur OK ; controle_apercu aucun problème.
- MISE EN LIGNE le 16/11 à 16 h 20 (sauvegarde avant_import_20261116-162053.json).

## Reprise des schémas — 16/11 23 h 34
- 10 schémas ajoutés dans les corrigés de la question 4 (4287, 4288, 4290, 4296, 4292, 4294, 4295, 4300, 4298, 4301) : tableaux de rangs, droites graduées, cartes, barres.
- Contrôles : verif_312 677/0 ; controle_pedagogie conforme ; verifier_notion OK ; controle_apercu OK.
- MISE EN LIGNE le 16/11 à 23 h 34 (sauvegarde avant_import_20261116-233353.json).

## Reprise des schémas — 17/11 20 h 11
Calculs : 101 refaits, 0 faux. Lecture intégrale des 10 exercices et des 31 schémas : justes. 8 « erreurs fréquentes » générales replacées sous la bonne question (elles étaient restées sous la question 4 après la refonte) ; 2 formulations clarifiées (4287, 4301).

## 01/12 — Transition texte → images (CM1 1/21), en ligne à 20 h 07

- Barème CM1 : cours 3 500 à 5 500 car. et 12 figures, 0,80 image/question, 265 car./question au plus, fiche 1 500 car. au plus avec 4 images.
- Corrigés des 10 exercices réécrits en entier (transition_312.py, ETAPES) : une méthode, une étape, un résultat et une erreur fréquente à chacune des 40 questions ; un « À retenir » par exercice ; 89 formules vérifiées par le contrôle.
- 17 figures nouvelles : 5 dans le cours (zéros, chiffre ou nombre de centaines, lecture par classes, nombre suivant, ranger sur une droite), 12 dans les corrigés (rangs vides, zéros oubliés, regroupement, cartes de valeur, comparaisons alignées, droites graduées).
- figures.py : écriture de correspondance.json réservée au lancement direct.
- Cours réécrit (14 023 → 3 781 car., 12 figures) ; fiche : quatre images.
- Mesures : 0,85 image/question, 203 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_312.py = verif_312_origine.py (759) + verif_transition_312.py (264) ; aucun exercice retiré.
