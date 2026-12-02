# 314 — Multiplier des entiers

## Refonte du 11 novembre 2026

GO confirmé pour tous les chapitres du CM1, dans l’ordre, sans attendre une confirmation après chacun. Travail direct par Codex uniquement. Aucune intervention dans les chantiers 6e ou MPSI ; aucun git. Consignes AGENTS/primaire/GUIDE/FORMAT et consigne de chapitre appliquées.

Sources de production conservées dans `source_en_ligne/`, copie intégrale dans `sauvegardes/314_source_initiale/`. Conversion unique, puis réécriture intégrale des cours 315, fiche 253 et exercices. Les encadrés initialement non fermés sont remplacés par la rédaction finale. Programme officiel et livre/corrigé CM1 relus ; voir `COUVERTURE.md`.

Exercices gardés : 4318, 4319, 4321, 4320, 4322, 4323, 4326, 4329, 4327, 4331. Retraits motivés : 4317, 4324, 4325, 4328, 4330. Capacités intégrées aux exercices gardés ; aucune création d’identifiant. Une image de cours existante sera remplacée, vingt-neuf images créées.

## Contenu et contrôles

Cours : groupes égaux, tables, changement des valeurs de position, doubles, ×5 par moitié de ×10, décomposition, technique posée à un puis plusieurs chiffres, zéro dans le multiplicateur, comparaison multiplicative, dénombrement et multiples. Exemples distincts des exercices. Les corrections précisent les retenues, les valeurs des lignes et les choix d’opérations.

`verif_314.py` : 506 contrôles exacts réussis et 120 calculs extraits des textes. Produits recalculés indépendamment, doubles, compensations, comparaisons et critères ; énumération exhaustive des couples et triplets. Valeurs réelles des TikZ analysées : alignement, retenues, produits partiels et sommes, flèches de changement de rang, nombre de groupes, taille et totaux des groupes de comparaison, couples numérotés et chaînes de doubles. Contrôle des sources intactes, des rubriques et correspondances.

Compilation de trente figures natives à deux tâches, avec les verrous partagés. Quatre planches et toutes les vues téléphone du cours (quatre parties), de la fiche, des dix énoncés et des dix corrigés relues en une passe ; solutions extrêmes également vérifiées. Aucun texte sur un trait, aucun chevauchement ni schéma coupé. Les délimitations des captures successives du cours ne sont pas des coupures de la page.

`verifier_notion.py --navigateur` et `314_capturer.mjs` : zéro problème ; 64 vues contrôlées sur téléphone et ordinateur, aucun débordement, formule cassée, image absente ni bloc en erreur. Journaux `314_calculs.log`, `314_verification.log`, `314_captures.log` et captures conservés. Publication autorisée sur cette seule notion après sauvegarde intégrale et simulation ; preuve de production à ajouter après relecture des textes et des images stockées.


### Publication vérifiée — 314

Mis en ligne et relu le 2026-11-11 à 11 h 01 (Paris). 1 cours, 1 fiche(s), 10 exercices ; 30 figures distinctes à 30 emplacements. **159 contrôles de relecture en production réussis** : titres, textes, énoncé affiché, dimensions, textes alternatifs et empreintes des images du stockage conformes aux fichiers validés.

Sauvegarde intégrale avant écriture : `314_integrale_avant_publication_20261111-110000.json` dans `sauvegardes/`. Sauvegarde automatique de l'import : voir `etat.json`. Retrait de 5 variantes, avec sauvegarde dans `format_v1/sauvegardes/`. Cascade simulée : {'curriculum.Exercice': 5}. Journaux : `314_simulation.log`, `314_publication.log`, `314_retrait.log`, `314_relecture_publication.log` et JSON de preuve.


### Audit final CM1 — 13 novembre 2026

Listes des 36 doubles à mémoriser, quatre premiers multiples de 25 et six décompositions multiplicatives de 60 ajoutés. Exercices et fiche inchangés. Calculs, figures et captures de cours sur téléphone/ordinateur relus. Mise à jour limitée à six cours et neuf images de cours, sans suppression ; sauvegarde intégrale et copie des anciens fichiers dans `_coordination_20261110/`. 159 contrôles en production réussis après mise à jour. Vérificateur complémentaire commun : `cm1_audit_verifier.py`. Les fichiers finaux font foi ; ne pas relancer les anciens scripts de rédaction, qui correspondent à la première version du chapitre.

## Refonte au niveau 6e du 16 novembre 2026 (coordinateur, « tout refaire » + « des schémas partout »)

- Avant : cours 6 930 car., corrigés 1 130 car. en moyenne, 0 « À retenir », 30 questions, fiche sans figure.
- Figures : 30 conservées (toutes recalculées) + **13 nouvelles** : cours (disposition 4 × 6 = 6 × 4, rectangle partagé 12 × 35 = 10 × 35 + 2 × 35, multiples de 5 sur une ligne) et un schéma vert dans le corrigé de chaque question 4 (8 groupes de 15, 45 × 100 au tableau, doubles de 35, 293 × 7 posée, 315 × 104 posée, rectangle 15 × 24, Léo cinq fois Noé, tableau 6 × 3, 12 boîtes de 50, tri des multiples) ; fiche 253 : multiplication posée et rectangle partagé.
- Cours 315 (≈ 14 000 car.), conforme à COUVERTURE.md (ni décimaux ni divisions).
- Exercices : mêmes 10 Id ; 10 questions ajoutées (40) ; « À retenir », erreurs fréquentes et points méthode partout (corrigé moyen ≥ 3 000 car., 23 figures dans les corrigés).
- Contrôles : verif_314 733/0 (298 calculs) ; controle_pedagogie conforme ; verifier_notion --navigateur OK ; controle_apercu aucun problème.
- MISE EN LIGNE le 16/11 à 16 h 47 (sauvegarde avant_import_20261116-164712.json).

## Reprise des schémas — 17/11 20 h 16
Calculs : 299 refaits, 0 faux. 43 schémas relus : justes. 9 erreurs fréquentes replacées sous leur question ; 1 formulation clarifiée (4321, double de 35).

## 01/12 — Transition texte → images (CM1 3/21), en ligne à 20 h 20

- Corrigés des 10 exercices réécrits en entier (transition_314.py, ETAPES) : une méthode, une étape, un résultat et une erreur fréquente à chacune des 40 questions ; un « À retenir » par exercice ; 148 calculs extraits et vérifiés par le contrôle.
- 14 figures nouvelles : 2 dans le cours (ordre des facteurs, estimation de 548 × 6), 12 dans les corrigés (tables, valeurs de position, par 5, recomposition, estimation et erreur de Lina, distributivité, parenthèses, fois autant / de plus, couples et formules, multiples de 2, 5 et 10).
- figures.py : écriture de correspondance.json réservée au lancement direct.
- Cours réécrit (14 092 → 3 700 car., 13 figures) ; fiche : quatre images.
- Mesures : 0,82 image/question, 180 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_314.py = verif_314_origine.py (637) + verif_transition_314.py (261) ; MathJax 381 formules, 0 erreur ; aucun exercice retiré.
