# CM2 — 303 Les angles

## Refonte du 10 novembre 2026

Rédaction et vérification directes par Codex, sans sous-agent. Export initial copié avant l'unique conversion dans `sauvegardes/303_source_initiale/`, puis verrou `en_cours`. Aucune écriture en base ni commande Django pendant la rédaction, aucun git. Sources préservées octet pour octet.

Cours 304 et fiche 242 entièrement réécrits comme un manuel : exemple concret d'ouverture de porte, définition et notation expliquée, comparaison à l'équerre et au gabarit, reproduction au calque, somme/multiples par reports, moitié par pliage, 90° puis 45° et 135° par construction. La longueur des traits et l'orientation sont explicitement distinguées de l'ouverture. Aucun rapporteur, aucune mesure arbitraire demandée, aucun angle construit atteignant ou dépassant le plat.

Dix exercices distincts, trente questions. Identifiants : 4095,4096,4098,4104,4105,4106,4107,4108,4112,4114 ; onze variantes retirées avec motifs, aucune création. Chaque question possède méthode/étapes/résultat ; chaque exercice possède erreur fréquente et solution courte. Trois découvertes, trois entraînements, trois problèmes et une synthèse. Les diagnostics de mauvais placement évitent un simple entraînement mécanique par nombres changés.

25 figures originales à 25 emplacements : quatre images de cours et deux images d'exercices remplacées, dix-neuf nouvelles positions. Une ancienne image se trouve dans la variante 4100 retirée. Figures d'énoncé sans construction finale, corrigés verts ; sommets et directions alignés, arcs et points repères lisibles. Les étapes calque/point/tracé et feuille pliée/dépliée sont réellement dessinées. Compilation 25/25 puis finition ciblée 3/3, sans avertissement ni tolérance. Trois planches inspectées intégralement ; aucun chevauchement observé. Les trois angles de comparaison ont été disposés sur deux rangées pour agrandir les légendes sur téléphone. Largeurs finales : 332 à 688 px ; les trois PNG modifiés ont été relus.

`verif_303.py` : 298 contrôles réussis. Égalités de degrés et de reports recalculées, placement de chaque point nommé, catégories d'angles, invariance par rotation/prolongement/retournement, reports sans trou ni recouvrement, sommes, point repère de reproduction et vérification symbolique du pliage par réflexion. Les ouvertures données dans le contenu et les calculs de pliage sont exacts. Les coordonnées trigonométriques des dessins sont arrondies au cent-millième de centimètre ; leur ouverture est contrôlée avec une tolérance inférieure à 0,001°, bien inférieure au pixel.

Contrôle navigateur final : zéro problème. 64 vues testées (téléphone 390 px et ordinateur 1280 px), 52 captures finales. Cours entier, fiche courte et les dix énoncés/corrigés mobiles relus en première passe. Après agrandissement des trois dessins de comparaison, seconde passe complète sans défaut automatique ; les trois parties du cours et les deux vues d'exercice modifiées ont été relues. Aucun chevauchement, coupure ni calcul mal rendu. Nombres et unités liés. Journaux : `303_verification.log`, `303_captures.log`.

**État : prêt**, aucun point bloquant. Publication après sauvegarde, simulation et vérification en production par le fil principal.


### Publication vérifiée — 303

Mis en ligne et relu le 2026-11-10 à 14 h 48 (Paris). 1 cours, 1 fiche(s), 10 exercices ; 25 figures distinctes à 25 emplacements. **144 contrôles de relecture en production réussis** : titres, textes, énoncé affiché, dimensions, textes alternatifs et empreintes des images du stockage conformes aux fichiers validés.

Sauvegarde intégrale avant écriture : `303_integrale_avant_publication_20261110-144623.json` dans `sauvegardes/`. Sauvegarde automatique de l'import : voir `etat.json`. Retrait de 11 variantes, avec sauvegarde dans `format_v1/sauvegardes/`. Cascade simulée : {'curriculum.Exercice': 11, 'curriculum.ExerciceImage': 1}. Journaux : `303_simulation.log`, `303_publication.log`, `303_retrait.log`, `303_relecture_publication.log` et JSON de preuve.

## Refonte au niveau 6e du 16 novembre 2026 (coordinateur, choix du propriétaire « tout refaire »)

- Avant : cours 5 100 car., corrigés 1 340 car. en moyenne, 0 « À retenir », 30 questions, fiche sans figure.
- Figures conservées (25, de bonne qualité : calque, pliage, gabarits) ; fiche 242 : 2 figures.
- Cours 304 (≈ 14 000 car. : nommer, équerre, calque, gabarit, sommes et multiples, pliage, 45°/90°/135°, horloge, outils du CM2 ; pas de rapporteur ni de mesure quelconque en degrés, conformément à COUVERTURE.md).
- Exercices : mêmes 10 Id ; 10 questions ajoutées (40) ; « À retenir », erreurs fréquentes et points méthode partout.
- Contrôles : verif_303 307/0 ; controle_pedagogie conforme ; verifier_notion --navigateur OK ; controle_apercu aucun problème.
- MISE EN LIGNE le 16/11 à 15 h 09 (sauvegarde avant_import_20261116-150952.json).

## Reprise des schémas — 16/11 22 h 56
- 10 schémas ajoutés dans les corrigés de la question 4 (4095, 4096, 4098, 4104, 4105, 4106, 4107, 4108, 4112, 4114) : angles d'un triangle, droit et aigu, côtés de longueurs différentes, éventail de reports, équerre, somme dans les deux ordres, pliages, triple, côtés prolongés, deux moitiés de 45°.
- Contrôles : verif_303 329/0 ; controle_pedagogie conforme ; verifier_notion OK ; controle_apercu OK.
- MISE EN LIGNE le 16/11 à 22 h 56 (sauvegarde avant_import_20261116-225604.json).

## Reprise des schémas — 17/11 21 h 52
affirmation douteuse retirée (4096 « 90° seule mesure à connaître avec 45° ») ; explication inexacte du recouvrement corrigée (4106) ; solution collée sur une ligne remise une réponse par ligne (4096) ; 6 erreurs générales remplacées par de vraies erreurs de leur question ; 15 remarques en double retirées ; schémas tous contrôlés (angles mesurés), aucun à changer

## 01/12 — Transition texte → images (CM2 13/21), en ligne à 18 h 48

- Corrigés des 10 exercices réécrits en entier (transition_303.py, ETAPES) : une méthode, une étape, un résultat et une erreur fréquente à chacune des 40 questions ; un « À retenir » par exercice.
- 17 figures nouvelles : 7 dans le cours (sommet et côtés, porte qui s'ouvre, équerre posée sur les trois types, horloges, calque, éventail, triangles), 10 dans les corrigés (nom à trois lettres, rangement des ouvertures, calque tourné, gabarits différents, reproduction à côtés courts, somme obtuse, moitié aiguë, sommets différents, gabarit retourné, 135° comparé au droit).
- Ouvertures recalculées à partir des points dessinés (TRX) ; aucune mesure non donnée à l'élève n'apparaît dans les énoncés.
- Cours réécrit (14 609 → 4 569 car., 12 figures) ; fiche : quatre images.
- Mesures : 0,75 image/question, 260 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_303.py = verif_303_origine.py (357) + verif_transition_303.py (257) ; aucun exercice retiré.
