# 307 — Solides et patrons

## Refonte du 10 novembre 2026

Travail direct de Codex, sans sous-agent. Source sauvegardée dans `sauvegardes/307_source_initiale/` avant conversion unique ; file et état en cours enregistrés. Aucun git, aucune écriture en production pendant la rédaction.

Cours 308 et fiche 246 refaits : sept solides, polyèdres et surfaces courbes, vocabulaire, éléments cachés, inventaires, patrons du cube et du pavé, faces opposées, dénombrement des cubes, vues de face/dessus/gauche/droite et reconstruction. Aucun calcul de volume ajouté ; déplacements réservés à 311. Dix tâches distinctes, trente questions, méthode/étapes/résultat pour chacune, erreur fréquente et solution courte pour chaque exercice. Identifiants retenus : 4179, 4182, 4180, 4190, 4183, 4184, 4198, 4199, 4195, 4196. Onze variantes retirées avec motifs ; aucune création.

27 figures à 27 positions : sept de cours, dix paires énoncé/corrigé ; dix anciennes positions remplacées, dix-sept ajoutées. Une ancienne image d'un exercice retiré disparaîtra avec cet exercice, après sauvegarde. Les énoncés montrent les données seules ; le patron à réparer garde la face F vide, les quatre vues de synthèse ne donnent pas l'assemblage final. Les corrigés sont complétés en vert. Perspectives construites à partir de coordonnées 3D, traits cachés en pointillés, patrons métriques avec dimensions et vues orientées avant/arrière.

`verif_307.py` : 460 contrôles réussis, cinq calculs extraits des textes. Vérification indépendante des faces, arêtes et sommets ; coplanarité des faces, angles droits des rectangles, incidences de chaque arête, arêtes réellement cachées selon une direction de regard cohérente avec la projection. Pliage exact des patrons en 3D : six normales distinctes, huit sommets et douze arêtes physiques, deux faces par arête sans trou, dimensions du cube/pavé et paires opposées. Deux mauvais patrons rejetés. Chaque vue de l'assemblage calculée depuis les cubes ; recherche exhaustive des seize distributions possibles de hauteurs confirme une seule reconstruction. Source intacte et structure importable contrôlées.

Compilation initiale 22/27 : lettre C trop proche d'une arête dans trois dessins d'inventaire ; fonds des faces 5 et 6 trop foncés dans deux patrons corrigés. Lettre déplacée et fonds éclaircis sans tolérance au contrôle des chevauchements. Légendes du rangement et des portraits réparties sur deux lignes pour la lecture mobile. Reprise ciblée 7/7 réussie. Trois planches relues intégralement. Patron de pavé agrandi, dimensions en caractères plus grands, fonds blancs dans les corrigés pour le contraste : reprise 5/5 réussie, trois formes finales inspectées et planches régénérées. Largeurs finales 391 à 629 pixels.

Contrôle `verifier_notion.py --navigateur` réussi ; 64 vues téléphone/ordinateur sans anomalie. 53 captures conservées. Relecture des quatre parties du cours, de la fiche et des dix énoncés/corrigés sur téléphone. Le tableau descriptif du cours nécessitait un défilement horizontal : remplacé par deux colonnes intégralement visibles. Titre de l'exercice 4180 raccourci ; carré de départ du pliage désigné sans ambiguïté ; deux formulations grammaticales améliorées. Seconde passe navigateur/captures : 64 vues sans débordement, formule en erreur ni image manquante. Toutes les vues modifiées relues (cours parties 2 à 4, énoncé/corrigé 4180, corrigés 4190 et 4195). Fiche courte, espaces suffisants et légendes lisibles. Les 460 contrôles exacts passent toujours. Chapitre prêt ; publication après sauvegarde et simulation, puis relecture en production.


### Publication vérifiée — 307

Mis en ligne et relu le 2026-11-10 à 19 h 19 (Paris). 1 cours, 1 fiche(s), 10 exercices ; 27 figures distinctes à 27 emplacements. **150 contrôles de relecture en production réussis** : titres, textes, énoncé affiché, dimensions, textes alternatifs et empreintes des images du stockage conformes aux fichiers validés.

Sauvegarde intégrale avant écriture : `307_integrale_avant_publication_20261110-191642.json` dans `sauvegardes/`. Sauvegarde automatique de l'import : voir `etat.json`. Retrait de 11 variantes, avec sauvegarde dans `format_v1/sauvegardes/`. Cascade simulée : {'curriculum.Exercice': 11, 'curriculum.ExerciceImage': 1}. Journaux : `307_simulation.log`, `307_publication.log`, `307_retrait.log`, `307_relecture_publication.log` et JSON de preuve.

## Refonte au niveau 6e du 16 novembre 2026 (coordinateur, choix du propriétaire « tout refaire »)

- Avant : cours 5 700 car., corrigés 1 480 car. en moyenne, 0 « À retenir », 30 questions, fiche sans figure.
- Figures : 27 conservées + 1 nouvelle (cube : une face, une arête, un sommet nommés) ; fiche 246 : patron de cube et quatre vues.
- Cours 308 (≈ 14 000 car. : objets courants, rouler/glisser, cube = pavé particulier, reconnaître un solide, compter les arêtes par groupes, inventaire prisme/pyramide, pyramide triangulaire, crayon hexagonal, faces opposées d'un patron, quatre carrés autour d'un coin, onze patrons, languettes, bords qui se rejoignent, tour de la bande, plan coté, bloc plein, vues insuffisantes, construire depuis les vues), conforme à COUVERTURE.md (ni volume ni cm³).
- Exercices : mêmes 10 Id ; 10 questions ajoutées (40) ; « À retenir », erreurs fréquentes et points méthode partout (corrigé moyen 3 124 car.).
- Contrôles : verif_307 495/0 ; controle_pedagogie conforme ; verifier_notion --navigateur OK ; controle_apercu aucun problème.
- MISE EN LIGNE le 16/11 à 15 h 40 (sauvegarde avant_import_20261116-154028.json).

## Reprise des schémas — 16/11 23 h 14
- 10 schémas ajoutés dans les corrigés de la question 4 (4179, 4182, 4180, 4190, 4183, 4184, 4198, 4199, 4195, 4196) : objets familiers, arêtes du cube, pyramide triangulaire, septième carré, carreaux du patron, bande de faces, ouverture à couvrir, un étage, portrait du cube, cube ajouté.
- Contrôles : verif_307 516/0 ; controle_pedagogie conforme ; verifier_notion OK ; controle_apercu OK.
- MISE EN LIGNE le 16/11 à 23 h 14 (sauvegarde avant_import_20261116-231429.json).

## Reprise des schémas — 17/11 22 h 04
erreur hors sujet remplacée (4179 : parlait d'un pavé absent de la question) ; affirmation trompeuse corrigée (4190 : « une croix n'est pas toujours un patron ») ; 9 erreurs générales replacées sous leur question ou réécrites ; 1 redite retirée ; schémas tous contrôlés (vues et piles recomptées), aucun à changer

## 01/12 — Transition texte → images (CM2 17/21), en ligne à 19 h 22

- Corrigés des 10 exercices réécrits en entier (transition_307.py, ETAPES) : une méthode, une étape, un résultat et une erreur fréquente à chacune des 40 questions ; un « À retenir » par exercice.
- 14 figures nouvelles : 4 dans le cours (faces opposées sur le patron et le cube, trois patrons du cube, deux étages, plan des hauteurs), 10 dans les corrigés (solides à surface courbe, arêtes visibles et cachées, sommets numérotés, bande et rectangle qui ne se plient pas, languettes, bords qui se rejoignent, pièces X/Y/Z, cube vu dans trois vues, dessus et face).
- Patrons contrôlés par un pliage simulé (roulement du cube) ; inventaires et assemblages recomptés (TRX).
- Cours réécrit (14 112 → 4 276 car., 12 figures) ; fiche : quatre images.
- Mesures : 0,75 image/question, 242 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_307.py = verif_307_origine.py (538) + verif_transition_307.py (252) ; aucun exercice retiré.
