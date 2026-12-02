# 305 — Programmes de construction

## Refonte du 10 novembre 2026

Travail direct de Codex, sans sous-agent. Source sauvegardée dans `sauvegardes/305_source_initiale/` avant conversion unique ; état en cours et file mis à jour. Aucun git, aucune écriture en production pendant la rédaction.

Cours 306 et fiche 244 intégralement réécrits : situation de transmission, rôle des instruments, perpendiculaires et parallèles, milieu et report, cercle, constructions usuelles, supports quadrillé/pointé/uni, outils d'un logiciel de géométrie et programme précis. Trente questions réparties en dix exercices différents, corrigés méthode/étapes/résultat, erreur fréquente et solution courte pour chaque exercice. Les constructions déjà vues en 304 sont réinvesties dans des changements de support, des contraintes et des programmes à écrire. Identifiants conservés : 4137, 4138, 4142, 4140, 4154, 4139, 4156, 4153, 4143, 4151. Onze variantes retirées avec motifs, aucune création.

26 figures originales à 26 positions : six de cours et dix paires énoncé/corrigé. Quatre images de cours et deux images d'exercices remplacées ; vingt positions nouvelles. Les énoncés montrent le départ ou le modèle demandé lorsque la tâche est de reproduire/rédiger ; ils ne montrent pas une réponse ajoutée. Corrigés complétés en vert, arcs de construction conservés. Première compilation 19/26 : nom d'une couleur du quadrillage non défini et textes trop proches de traits dans les étapes et les cercles. Couleur du style commun rétablie et textes déplacés sans tolérance. Recompilation et inspection visuelle en cours.

`verif_305.py` : contrôle indépendant des valeurs et relations. Milieu/report ; perpendiculaires, parallèle et pied exact ; ordre des cartes ; rectangles et carré incliné ; deux cercles égaux de centres différents ; tracé croisé d'un programme ambigu ; intersections exactes d'un triangle de côtés 6,4,5 ; toit équilatéral et intersection intérieure à rejeter ; badge, centre et distances aux côtés. Calculs rationnels et symboliques ; tolérance limitée à la conversion des coordonnées irrationnelles du dessin. Une équation initialement mal transcrite dans le vérificateur de la parallèle a été corrigée après retour aux deux extrémités effectivement dessinées : la figure passe exactement par P. Intégrité des sources sauvegardées contrôlée.

Finition : 26/26 figures compilées sans anomalie ; trois planches relues intégralement. Aucune tolérance aux chevauchements ajoutée. Largeurs 276 à 647 pixels. `verifier_notion.py --navigateur` réussi ; 64 vues téléphone/ordinateur sans anomalie. 53 captures conservées, quatre parties du cours, fiche et dix énoncés/corrigés relus sur téléphone. Une phrase a été ajoutée au cours pour introduire explicitement C dans le schéma du report. Seconde passe navigateur/captures sans problème ; trois parties du cours décalées par cet ajout relues. Fiche sur moins de deux écrans ; espaces et légendes lisibles, aucun texte sur un trait repéré. Vérificateur final : 250 contrôles réussis, huit égalités extraites. Chapitre prêt ; publication après sauvegarde, simulation et contrôle de production.

Prévol : première lecture d'import refusée sans écriture, car le marqueur v1 était sur la même ligne que « Énoncé: ». Séparateur corrigé conformément à l'importeur, sans changement du contenu affiché ; dix contrôles de rubriques importables ajoutés. Bilan final : 260 contrôles réussis, huit égalités extraites. Sauvegarde intégrale puis simulation validée : dix exercices, onze retraits (aucune autre cascade), vingt images ajoutées et six remplacées. Nouveau contrôle navigateur après correction du séparateur.


### Publication vérifiée — 305

Mis en ligne et relu le 2026-11-10 à 15 h 40 (Paris). 1 cours, 1 fiche(s), 10 exercices ; 26 figures distinctes à 26 emplacements. **147 contrôles de relecture en production réussis** : titres, textes, énoncé affiché, dimensions, textes alternatifs et empreintes des images du stockage conformes aux fichiers validés.

Sauvegarde intégrale avant écriture : `305_integrale_avant_publication_20261110-153810.json` dans `sauvegardes/`. Sauvegarde automatique de l'import : voir `etat.json`. Retrait de 11 variantes, avec sauvegarde dans `format_v1/sauvegardes/`. Cascade simulée : {'curriculum.Exercice': 11}. Journaux : `305_simulation.log`, `305_publication.log`, `305_retrait.log`, `305_relecture_publication.log` et JSON de preuve.

## Refonte au niveau 6e du 16 novembre 2026 (coordinateur, choix du propriétaire « tout refaire »)

- Avant : cours 6 300 car., corrigés 1 380 car. en moyenne, 0 « À retenir », 30 questions, fiche sans figure.
- Figures : 26 conservées + 2 nouvelles (perpendiculaire à l'équerre en deux étapes ; parallèle avec règle fixe et équerre glissée) ; fiche 244 : ces 2 figures.
- Cours 306 (≈ 14 000 car. : mots d'un programme, croquis, deux méthodes de parallèle, contrôle d'une parallèle, report au compas, rayon/diamètre, rectangle, carré, isocèle, arcs qui ne se coupent pas, intervalles, logiciel, écrire un programme à partir d'un modèle, programme corrigé), conforme à COUVERTURE.md.
- Exercices : mêmes 10 Id ; 10 questions ajoutées (40) ; « À retenir », erreurs fréquentes et points méthode partout (corrigé moyen 3 070 car.).
- Contrôles : verif_305 280/0 ; controle_pedagogie conforme ; verifier_notion --navigateur OK ; controle_apercu aucun problème.
- MISE EN LIGNE le 16/11 à 15 h 26 (sauvegarde avant_import_20261116-152607.json).

## Reprise des schémas — 16/11 23 h 05
- 11 schémas ajoutés : 1 dans le cours (partie I, lire un programme : segment, milieu, cercle) et 10 dans les corrigés de la question 4 (4137, 4138, 4142, 4140, 4154, 4139, 4156, 4153, 4143, 4151).
- Contrôles : verif_305 303/0 ; controle_pedagogie conforme ; verifier_notion OK ; controle_apercu OK.
- MISE EN LIGNE le 16/11 à 23 h 05 (sauvegarde avant_import_20261116-230542.json).

## Reprise des schémas — 17/11 21 h 59
rien de faux ; 10 erreurs générales restées sous la question 4 replacées sous leur question et réécrites en vraies erreurs ; 3 remarques en double retirées ; figure 4153 : le mot « écart » touchait l'arc, placé sous le segment

## 01/12 — Transition texte → images (CM2 15/21), en ligne à 19 h 06

- Corrigés des 10 exercices réécrits en entier (transition_305.py, ETAPES) : une méthode, une étape, un résultat et une erreur fréquente à chacune des 40 questions ; un « À retenir » par exercice.
- 14 figures nouvelles : 4 dans le cours (instruments, segment/droite/demi-droite, même côté ou de part et d'autre, triangle équilatéral au compas), 10 dans les corrigés (milieu à la règle, cartes dans l'ordre, rectangle sur papier uni, contrôle et déplacements du carré pointé, cercle passant par A, diamètre, rayon ou diamètre, arc des points à 4 cm, programme du badge).
- Longueurs et positions recalculées à partir des points dessinés (TRX).
- Cours réécrit (14 071 → 4 434 car., 13 figures) ; fiche : quatre images.
- Mesures : 0,75 image/question, 246 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_305.py = verif_305_origine.py (325) + verif_transition_305.py (254) ; aucun exercice retiré.
