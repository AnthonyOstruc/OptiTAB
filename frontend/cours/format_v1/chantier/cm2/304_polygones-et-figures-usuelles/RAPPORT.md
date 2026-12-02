# CM2 — 304 Polygones et figures usuelles

## Refonte du 10 novembre 2026

Rédaction directe par Codex, sans sous-agent. Source copiée dans `sauvegardes/304_source_initiale/` avant conversion unique ; verrou en cours enregistré. Aucun accès à la base ou commande Django pendant la rédaction ; aucun git. Source conservée octet pour octet.

Cours 305 et fiche 243 intégralement réécrits : vocabulaire explicité, polygones, relations de droites et instruments, familles de triangles et de quadrilatères, codes, définition/propriété, cercle/disque par distances et éléments du cercle. L'ancien chapitre, centré sur les polygones, ne couvrait pas explicitement les cercles et les disques : cette capacité officielle a été ajoutée ici, avec deux exercices distincts et deux schémas de cours. Les conventions sont expliquées avec les mots ; aucune mémorisation isolée des notations n'est demandée.

Dix exercices, trente questions : reconnaissance de contours, droites obliques, triangles codés, quadrilatères et inclusions, deux trapèzes, appartenances cercle/disque, éléments du cercle, contre-exemple logique, construction d'un isocèle et synthèse rectangle/diagonales/cercle. Identifiants gardés : 4116,4123,4117,4118,4119,4120,4129,4132,4135,4136. Onze variantes retirées avec motifs ; aucune création. Méthode/étapes/résultat pour chaque question, erreur fréquente et solution courte pour chaque exercice.

28 figures à 28 emplacements : quatre anciennes images de cours et deux anciennes images d'exercices remplacées ; vingt-deux positions ajoutées. Aucune ancienne image conservée. Les figures d'énoncé ne révèlent pas de construction finale ; les corrigés sont complétés en vert. Le triangle au compas garde ses arcs et une vue supplémentaire montre pourquoi l'intersection du bas donne aussi les longueurs demandées. Compilation initiale 24/27 : trois textes trop proches de traits détectés automatiquement, déplacés sans tolérance ; finition ciblée 5/5 incluant l'image supplémentaire. Quatre planches finales de relecture inspectées intégralement, géométrie et lisibilité contrôlées.

`verif_304.py` : 329 contrôles réussis. Comptage et simplicité des polygones, concavité, directions et intersections des droites, angles droits et côtés égaux des triangles/quadrilatères, propriétés des trapèzes, appartenances cercle/disque, rayons/diamètre/corde/arc, exactitude des deux intersections des cercles et synthèse vérifiés indépendamment. Calculs rationnels et symboliques ; petites tolérances numériques uniquement pour les rotations et coordonnées trigonométriques des dessins. Trente questions et intégrité des sources contrôlées.

Contrôle `verifier_notion.py --navigateur` réussi ; 64 vues téléphone/ordinateur sans débordement, formule en erreur ou image manquante. 53 captures finales conservées. Relecture visuelle intégrale des quatre parties du cours, de la fiche et des dix énoncés/corrigés sur téléphone. Une consigne sur les angles égaux des triangles a été précisée pour demander leur position sur le dessin, sans renvoyer prématurément au corrigé. Seconde passe après cette correction : contrôles navigateur et 64 vues à nouveau sans anomalie ; énoncé modifié relu. Fiche courte, espaces suffisants, figures de 273 à 704 pixels, pas de chevauchement repéré. Les 329 contrôles indépendants passent encore. Chapitre prêt ; publication après sauvegarde et simulation puis relecture de production.


### Publication vérifiée — 304

Mis en ligne et relu le 2026-11-10 à 15 h 21 (Paris). 1 cours, 1 fiche(s), 10 exercices ; 28 figures distinctes à 28 emplacements. **153 contrôles de relecture en production réussis** : titres, textes, énoncé affiché, dimensions, textes alternatifs et empreintes des images du stockage conformes aux fichiers validés.

Sauvegarde intégrale avant écriture : `304_integrale_avant_publication_20261110-151919.json` dans `sauvegardes/`. Sauvegarde automatique de l'import : voir `etat.json`. Retrait de 11 variantes, avec sauvegarde dans `format_v1/sauvegardes/`. Cascade simulée : {'curriculum.Exercice': 11}. Journaux : `304_simulation.log`, `304_publication.log`, `304_retrait.log`, `304_relecture_publication.log` et JSON de preuve.

## Refonte au niveau 6e du 16 novembre 2026 (coordinateur, choix du propriétaire « tout refaire »)

- Avant : cours ≈ 5 000 car., corrigés courts, 0 « À retenir », 30 questions, fiche sans figure.
- Figures : 28 (isocèle au compas refait avec les rayons en pointillés et la consigne « arcs de rayon 5 cm ») ; fiche 243 : 2 figures (triangles, quadrilatères).
- Cours 305 (≈ 14 000 car. : segment/demi-droite/milieu, parallèle à la règle et à l'équerre, triangles et justification, équilatéral au compas, carré, losange, diagonales, cercle de diamètre donné, contre-exemple), conforme à COUVERTURE.md (ni rapporteur, ni périmètre/aire du disque).
- Exercices : mêmes 10 Id ; 10 questions ajoutées (40) ; « À retenir », erreurs fréquentes et points méthode partout (corrigé moyen 3 092 car.).
- Contrôles : verif_304 332/0 ; controle_pedagogie conforme ; verifier_notion --navigateur OK ; controle_apercu aucun problème.
- MISE EN LIGNE le 16/11 à 15 h 18 (sauvegarde avant_import_20261116-151838.json).

## Reprise des schémas — 16/11 23 h 01
- 11 schémas ajoutés : 1 dans le cours (partie VI, construction d'un rectangle de 6 cm sur 4 cm) et 10 dans les corrigés de la question 4 (4116, 4123, 4117, 4118, 4119, 4120, 4129, 4132, 4135, 4136).
- Contrôles : verif_304 356/0 ; controle_pedagogie conforme ; verifier_notion OK ; controle_apercu OK.
- MISE EN LIGNE le 16/11 à 23 h 01 (sauvegarde avant_import_20261116-230148.json).

## Reprise des schémas — 17/11 21 h 57
phrase confuse sur le contrôle des parallèles réécrite (4123) ; inégalité triangulaire (programme de 5e) remplacée par une explication avec les arcs (4135) ; solution collée sur une ligne remise une réponse par ligne (4129) ; 7 erreurs replacées sous leur question ou remplacées par de vraies erreurs ; 14 remarques en double retirées ; octogone : légende écartée des numéros (4116) ; deux cercles : lettres A et B écartées des côtés (4135)

## 01/12 — Transition texte → images (CM2 14/21), en ligne à 18 h 57

- Corrigés des 10 exercices réécrits en entier (transition_304.py, ETAPES) : une méthode, une étape, un résultat et une erreur fréquente à chacune des 40 questions ; un « À retenir » par exercice.
- 13 figures nouvelles : 4 dans le cours (codes, familles de quadrilatères, cercle au compas, perpendiculaire à l'équerre), 9 dans les corrigés (pentagone tourné, équerre au point commun, équilatéral isocèle, carré rectangle et losange, trapèze non rectangle, demi-droite graduée, corde et arc, angles du contre-exemple, compas ouvert à 5 cm).
- Longueurs, angles et positions recalculés à partir des points dessinés (TRX).
- Cours réécrit (14 038 → 4 381 car., 12 figures) ; fiche : quatre images.
- Mesures : 0,75 image/question, 254 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_304.py = verif_304_origine.py (380) + verif_transition_304.py (251) ; aucun exercice retiré.
