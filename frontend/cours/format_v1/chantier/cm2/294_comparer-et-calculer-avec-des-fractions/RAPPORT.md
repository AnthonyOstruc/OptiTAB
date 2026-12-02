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

## 01/12 — Transition texte → images (CM2 4/21), en ligne à 17 h 31

- Corrigés des 10 exercices réécrits en entier (transition_294.py, ETAPES) : une méthode, une étape, un résultat et une erreur fréquente à chacune des 40 questions ; un « À retenir » par exercice.
- 19 figures nouvelles : 6 dans le cours (10/15 = 2/3, repère un demi, même dénominateur, 2/10 + 3/10, 9/10 − 2/5, quarts d'heure de lecture), 1 dans l'énoncé 3910 (les tables qui donnent le partage commun), 12 dans les corrigés (6/4 double de 3/4, écart 2/8, 7/6 et 7/12 autour de 1, dix-huitièmes, sommes et restes en huitièmes et douzièmes, ruban, gourde, livre d'Ana, promenade en vingt-quatrièmes).
- Toutes les quantités dessinées recalculées en fractions exactes (TRX) ; les erreurs fréquentes n'écrivent plus d'égalité fausse.
- verif_294_origine : le compte des figures d'origine ne porte plus que sur les figures « 294_ » (les nouvelles sont contrôlées à part).
- Cours réécrit (14 649 → 4 136 car., 12 figures) ; fiche : quatre images (1 199 car.).
- Mesures : 0,78 image/question, 194 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_294.py = verif_294_origine.py (549) + verif_transition_294.py (267) ; MathJax 360 formules, 0 erreur ; aucun exercice retiré.
