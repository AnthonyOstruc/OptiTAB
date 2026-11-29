# CM2 — 294 Comparer et calculer avec des fractions

## Refonte du 9 novembre 2026

État : **prêt pour publication par l'orchestrateur**. Intervention limitée à ce dossier. Aucune écriture en base, aucun Django ni `manage.py`, aucune commande git, aucune modification d'outil partagé ou de `src`. Source initiale conservée intacte et sauvegardée dans `sauvegardes/294_source_initiale/`. Conversion initiale exécutée une seule fois avant verrou `en_cours`.

- Cours 295 et fiche 233 entièrement réécrits : égalités expliquées par changement de partage d'une même unité, regroupement des parts, comparaison à même dénominateur et même numérateur positif, repère 1, choix d'un partage commun jusqu'à 60, somme/différence à même dénominateur ou lorsqu'un dénominateur est multiple de l'autre dans les tables. Fiche courte, avec schéma. Sources officielles et mapping dans `COUVERTURE.md`.
- **10 exercices distincts, 25 questions** : 3 Découverte, 3 Entraînement, 3 Problème, 1 Synthèse. Identifiants conservés : 3909, 3906, 3907, 3910, 3912, 3919, 3921, 3922, 3924, 3926. Onze variantes retirées et documentées dans `exercices_retires.txt`, aucun nouvel identifiant. Chaque question possède méthode, étapes explicites et résultat encadré ; erreur fréquente dans chaque exercice ; solution courte. Chaque changement de dénominateur est verbalisé.
- Situations variées : compléter une égalité avec dénominateur manquant, comparer des parts, corriger une erreur sur les dénominateurs, calculer une somme au-delà de deux unités, prévoir deux coupes de ruban, choisir une bouteille pour une gourde puis calculer manque/excédent, classer des lecteurs puis vérifier leur admissibilité à un seuil, calculer distances parcourue/restante puis comparer deux classes.
- **22 figures originales**, utilisées à **23 emplacements** : quatre schémas du cours, un repris sur fiche, neuf paires énoncé/corrigé. Bandes proportionnées de même unité, repères 0/1/2/3 lorsque nécessaires ; supports vierges lorsqu'un coloriage révélerait la réponse. Les deux supports préremplis ne représentent que des données (trois quarts donnés et ruban initial). Corrigés en vert. Une ancienne figure remplacée, aucune conservée. Compilation 22/22 réussie, aucune tolérance de chevauchement ; trois planches finales regardées. L'orchestrateur a également regardé les 22 figures et validé leurs valeurs, proportions et lisibilité.
- `verif_294.py` : **431 contrôles exacts réussis**. Recalcul indépendant de toutes les réponses, exemples, égalités numériques des textes, comparaisons et conversions ; vérification des contraintes du CM2, des cellules coloriées de chaque figure, des unités, des fenêtres et de l'absence de réponse dans les énoncés. Vérification des 25 questions, identifiants conservés/retirés et intégrité octet par octet des sources.
- `verifier_notion.py --navigateur` : **OK, zéro problème** (`294_validation.log`). Contrôle de 64 vues (cours, fiche, dix exercices × trois onglets ; téléphone et ordinateur).
- Captures finales dans `captures_finales/`, journal `294_captures.log`, capteur local `294_capturer.mjs`. Première passe : cours entier en trois tranches, fiche, énoncés/corrigés 3909, 3919, 3922, puis corrigé 3910 et problème de lectures/synthèse. Les formules et les figures sont lisibles, sans défilement visible. Le bandeau collant de l'aperçu masquait certains titres de questions dans les captures ; il a été désactivé uniquement dans le capteur local. Seconde passe finale groupée réalisée avec les débuts de cartes dégagés et relue.

Retouches issues de la relecture : titre du problème de gourde précisé ; paragraphe présentant un calcul hors périmètre retiré du cours ; règle de même numérateur limitée à un nombre positif de parts ; ajout d'un support vierge et d'une représentation de 19/8 au-delà de deux unités. Aucun point bloquant. Publication et retrait des onze variantes laissés à l'orchestrateur.


### Publication vérifiée — 294

Mis en ligne et relu le 2026-11-09 à 18 h 27 (Paris). 1 cours, 1 fiche(s), 10 exercices ; 22 figures distinctes à 23 emplacements. **138 contrôles de relecture en production réussis** : titres, textes, énoncé affiché, dimensions, textes alternatifs et empreintes des images du stockage conformes aux fichiers validés.

Sauvegarde intégrale avant écriture : `294_integrale_avant_publication_20261109-182546.json` dans `sauvegardes/`. Sauvegarde automatique de l'import : voir `etat.json`. Retrait de 11 variantes, avec sauvegarde dans `format_v1/sauvegardes/`. Cascade simulée : {'curriculum.Exercice': 11}. Journaux : `294_simulation.log`, `294_publication.log`, `294_retrait.log`, `294_relecture_publication.log` et JSON de preuve.

## Refonte au niveau 6e du 16 novembre 2026 (coordinateur, choix du propriétaire « tout refaire »)

- Avant : cours 5 150 car., corrigés ≈ 1 200 car. en moyenne, 0 « À retenir », 25 questions (exercices à 2 ou 3 questions).
- Cours 295 (≈ 14 000 car., 5 figures dont la demi-droite « repère 1 » ; partie V « Des problèmes avec des fractions », méthodes simplifier, repère ½, choisir sa comparaison) ; fiche 233 (2 figures).
- Exercices : mêmes 10 Id ; 15 questions ajoutées (40) ; « À retenir », erreurs fréquentes et points méthode partout ; erreurs volontaires écrites en mots (plus d'égalités fausses dans les formules).
- Figures : traits repères pointillés sur les bandes de comparaison, seuil 2/3 dessiné (club de lecture), demi-droite en vingtièmes pour 3910.
- Correction : deux « \f » transformés en caractère de contrôle détectés par verif et réparés avant publication.
- Contrôles : verif_294 611/0 ; controle_pedagogie conforme ; verifier_notion --navigateur OK ; controle_apercu aucun problème.
- MISE EN LIGNE le 16/11 à 13 h 09 (sauvegarde avant_import_20261116-130918.json).

## Reprise des schémas — 16/11 22 h 07
- 10 schémas ajoutés : 1 dans le cours (partie V, la bouteille : 6/8 − 1/8 = 5/8) et 9 dans les corrigés de la question 4 (3909, 3906, 3907, 3912, 3919, 3921, 3922, 3924, 3926), en bandes de même unité.
- verif_294 : 34 figures, données et calculs des 10 nouvelles figures vérifiés.
- Contrôles : verif_294 653/0 ; controle_pedagogie conforme ; verifier_notion OK ; controle_apercu OK.
- MISE EN LIGNE le 16/11 à 22 h 07 (sauvegarde avant_import_20261116-220721.json).

## Reprise des schémas — 17/11 21 h 16
90 calculs refaits justes ; 32 figures relues ; formulation fautive corrigée (3919) ; « erreur » qui décrivait une méthode remplacée par une vraie erreur ; 2 doublons retirés ; 7 replacées ; 653 contrôles OK
