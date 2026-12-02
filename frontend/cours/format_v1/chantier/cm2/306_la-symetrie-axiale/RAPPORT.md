# 306 — La symétrie axiale

## Refonte du 10 novembre 2026

Rédaction directe par Codex, sans sous-agent. Source sauvegardée dans `sauvegardes/306_source_initiale/` avant conversion unique ; file et état en cours enregistrés. Aucun git ; aucune écriture en production pendant la rédaction.

Cours 307 et fiche 245 réécrits : pliage concret, signification de A prime, règle du point image, points sur l'axe, constructions verticales et horizontales, diagonales dans les deux sens avec échanges explicites de directions, construction de figures, propriétés conservées, retour au départ et axes des figures usuelles. Les figures à construire sont initialement d'un seul côté de l'axe ; les points fixes isolés sont expliqués. Aucun formalisme de collège ajouté.

Dix exercices différents, trente questions, progression découverte/entraînement/problème/synthèse. Identifiants gardés : 4158, 4159, 4160, 4161, 4172, 4162, 4177, 4175, 4174, 4178. Onze variantes retirées avec motifs, aucune création. Chaque question possède méthode, étapes et résultat ; chaque exercice une erreur fréquente et une solution courte.

26 figures originales, six de cours et dix paires énoncé/corrigé : huit anciennes positions remplacées et dix-huit ajoutées. Énoncés sans construction de la réponse ; corrigés complétés en vert. Droites de pliage orange, figures de départ bleues, quadrillages légers. Contrôle de compilation et relecture des figures en cours ; deux lettres du schéma diagonal repositionnées pour rester à l'écart du segment de contrôle.

`verif_306.py` : 508 contrôles réussis, quatre calculs extraits des textes. Chaque image de point comparée à une réflexion exacte indépendante Sympy ; égales distances, milieu sur l'axe, perpendicularité et retour au départ contrôlés. Toutes les distances entre sommets, les angles et les aires des figures conservés. Axes du carré/rectangle/triangle et exemples de droites du cercle vérifiés ; diagonales du rectangle non carré rejetées. Chaque case réfléchie vérifiée par ses quatre sommets ; logos de huit et douze cases sans chevauchement, invariance finale pour chacun des deux axes. Source intacte et structure importable vérifiées.

Compilation initiale 24/26 : deux schémas diagonaux signalés pour des lettres trop proches du segment de contrôle. Lettres A et M déplacées sans tolérance ; reprise ciblée 3/3 réussie. Trois planches complètes relues, puis amélioration des axes usuels : figures resserrées sans réduire les caractères, titres sur deux lignes et davantage d'espace vertical. Reprise 3/3 réussie ; deux images finales inspectées, cours et corrigé identiques octet pour octet. Planches finales régénérées. Largeurs finales 338 à 618 pixels.

`verifier_notion.py --navigateur` réussi. Première passe de 64 vues sans anomalie ; 51 captures conservées. Trois parties du cours, fiche et dix énoncés/corrigés relus sur téléphone. Seconde passe après agrandissement relatif des légendes : 64 vues sans débordement, formule en erreur ou image manquante ; partie du cours et énoncé/corrigé de l'exercice 4162 relus. Fiche courte, quadrillages visibles, lettres dégagées des traits, espaces suffisants. Les 508 contrôles exacts passent encore. Chapitre prêt pour sauvegarde, simulation et publication puis contrôle de production.


### Publication vérifiée — 306

Mis en ligne et relu le 2026-11-10 à 15 h 59 (Paris). 1 cours, 1 fiche(s), 10 exercices ; 26 figures distinctes à 26 emplacements. **147 contrôles de relecture en production réussis** : titres, textes, énoncé affiché, dimensions, textes alternatifs et empreintes des images du stockage conformes aux fichiers validés.

Sauvegarde intégrale avant écriture : `306_integrale_avant_publication_20261110-155722.json` dans `sauvegardes/`. Sauvegarde automatique de l'import : voir `etat.json`. Retrait de 11 variantes, avec sauvegarde dans `format_v1/sauvegardes/`. Cascade simulée : {'curriculum.Exercice': 11}. Journaux : `306_simulation.log`, `306_publication.log`, `306_retrait.log`, `306_relecture_publication.log` et JSON de preuve.

## Refonte au niveau 6e du 16 novembre 2026 (coordinateur, choix du propriétaire « tout refaire »)

- Avant : cours 4 700 car., corrigés 1 330 car. en moyenne, 0 « À retenir », 30 questions, fiche sans figure.
- Figures : 26 conservées + 1 nouvelle (compter les intervalles jusqu'à l'axe et reporter, flèches 3/3 et 2/2) ; fiche 245 : cette figure et celle des axes usuels.
- Cours 307 (≈ 14 000 car. : tache d'encre, vocabulaire, point loin de l'axe, contrôle par pliage et au calque, axe horizontal, diagonale descendante, vérification d'une image sur diagonale, symétrique d'un carré, aire conservée, miroir, recherche des axes, losange et isocèle, lettres, figures sans axe, partie VI « La symétrie autour de nous »), conforme à COUVERTURE.md (axe ne coupant pas la figure, ni symétrie centrale ni médiatrice).
- Exercices : mêmes 10 Id ; 10 questions ajoutées (40) ; « À retenir », erreurs fréquentes et points méthode partout (corrigé moyen 3 092 car.).
- Contrôles : verif_306 529/0 ; controle_pedagogie conforme ; verifier_notion --navigateur OK ; controle_apercu aucun problème.
- MISE EN LIGNE le 16/11 à 15 h 34 (sauvegarde avant_import_20261116-153356.json).

## Reprise des schémas — 16/11 23 h 09
- 11 schémas ajoutés : 1 dans le cours (partie VI, compléter une maison à moitié) et 10 dans les corrigés de la question 4 (4158, 4159, 4160, 4161, 4172, 4162, 4177, 4175, 4174, 4178).
- Contrôles : verif_306 552/0 ; controle_pedagogie conforme ; verifier_notion OK ; controle_apercu OK.
- MISE EN LIGNE le 16/11 à 23 h 09 (sauvegarde avant_import_20261116-230931.json).

## Reprise des schémas — 17/11 22 h 02
rien de faux ; 10 erreurs générales en double retirées ou replacées sous leur question (4158, 4175, 4174) ; 4 vraies erreurs ajoutées ; schémas tous recomptés case par case, aucun à changer

## 01/12 — Transition texte → images (CM2 16/21), en ligne à 19 h 15

- Corrigés des 10 exercices réécrits en entier (transition_306.py, ETAPES) : une méthode, une étape, un résultat et une erreur fréquente à chacune des 40 questions ; un « À retenir » par exercice.
- 14 figures nouvelles : 4 dans le cours (pliage, longueurs et angles conservés, axes des lettres, retourner ou glisser), 10 dans les corrigés (point sur l'axe, distances du drapeau, déplacements sur la diagonale descendante, calque retourné, diagonale du rectangle, P et R, retrouver A et B, aller-retour, logo numéroté, deux pliages).
- Toutes les images calculées par reflect() et recontrôlées (TRX).
- Cours réécrit (14 184 → 4 500 car., 12 figures) ; fiche : quatre images.
- Mesures : 0,75 image/question, 246 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_306.py = verif_306_origine.py (574) + verif_transition_306.py (253) ; aucun exercice retiré.
- Signalé par le contrôle des figures (figures d'origine, non modifiées) : 306_cours_horizontal et 306_drapeau_horizontal_corrige, « lisibilité à reprendre ».
