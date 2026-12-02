# Notion 141 (6e) : Angles et bissectrices

## Refonte 10 exercices 2026-11-09

**État : prêt** (refonte-6e-141, 2026-11-09). Référence : `source_en_ligne/` (ré-export du 04/11 : cours 149, fiche 213, 21 exercices). 10 exercices gardés (Id inchangés, tous réécrits de zéro, nouveaux titres), 11 retirés (`exercices_retires.txt`), aucun `nouveau-N`, aucune ligne `Id:` modifiée. Sauvegarde des fichiers d'avant la refonte (textes, figures.py, correspondance, 18 anciennes images) : `sauvegardes/avant_refonte_20261109/`.

### Programme vérifié
Texte officiel archivé (`livre/archives/programmes-officiels/sixieme-2026/` : arrêté du 10 avril 2025, BO n° 16 du 17 avril 2025, « Exemples de réussite 6e »). En 6e : lexique et notations ($\widehat{ABC}$, $\widehat{A}$, $\widehat{xOy}$) ; angles nul, aigu, droit, obtus, plat, plein ; quart de tour / demi-tour / tour complet ; comparer par superposition (calque, gabarit) ; degré, partage de l'angle plat en 2, 3, 4, 6 par pliage, angles de l'équerre ; mesurer, comparer et construire au rapporteur ; angles adjacents, supplémentaires, opposés par le sommet (propriété admise) ; quatre angles égaux = angles droits ; bissectrice d'un angle saillant : définition, axe de symétrie (admis), construction **par pliage puis au rapporteur**. Couverture détaillée : `COUVERTURE.md`.
- **Angles complémentaires** : ne figurent plus dans la liste de 6e (programme 2025) ; retirés du cours (l'ancien cours les définissait) — ils sont en 5e (273).
- **Bissectrice au compas** : non citée par le programme de 6e ; présentée dans le cours en « Pour aller plus loin » (figure avec traits de construction), aucun exercice.
- Aucune mention du brevet ; types Découverte / Entraînement / Problème / Synthèse.

### Cours et fiche
- **Cours 149 réécrit façon manuel** (titre inchangé) : objectifs, prérequis ; I. angle, sommet, côtés, notations, l'ouverture seule compte ; II. comparer (superposition, gabarit, codage des angles égaux) ; III. le degré, tableau nul / droit / plat / plein et tours, natures, angles de l'équerre, estimer, mesurer au rapporteur, exemple et piège des deux graduations (152° / 28°) ; IV. construire un angle de 70° ; V. adjacents, supplémentaires, opposés par le sommet, quatre angles égaux ; VI. bissectrice : définition, axe de symétrie, pliage, rapporteur (106° → 53°), exemple, « Pour aller plus loin » au compas ; erreurs fréquentes, « À retenir ». 10 figures.
- **Fiche 213 refaite** : 4 parties, tableau des natures, méthode du rapporteur, propriétés, bissectrice, 4 erreurs classiques, 4 figures.
- Mesures des exemples du cours différentes de celles des exercices (contrôlé par `verif_141.py`).

### Exercices gardés (10)
| Id | Titre | Contenu |
|---|---|---|
| 3482 | Découverte - Nommer et reconnaître des angles | sommet et côtés de $\widehat{AOB}$, pourquoi pas $\widehat{O}$, nature de 5 angles par comparaison aux angles droits, quart de tour / demi-tour / tour complet |
| 3483 | Découverte - Comparer des angles sans les mesurer | « côtés plus longs = plus grand » faux, calque (égalité, inégalité), coin de feuille (aigu / obtus), rangement |
| 3485 | Découverte - Lire une mesure sur le rapporteur | estimer, choisir la graduation, lire 30° (extérieure) et 110° (intérieure), erreur de Malo (70°) |
| 3488 | Entraînement - Estimer puis mesurer des angles | 4 angles d'orientations variées : nature, associer 32°, 72°, 132°, 166° par estimation, vérifier au rapporteur (72°, 132° ; piège 48°), ranger |
| 3489 | Entraînement - Construire un angle de mesure donnée | 50° (graduation extérieure), $\widehat{ABC}$ = 130° (graduation intérieure), erreur de Chloé (50°) |
| 3491 | Entraînement - Construire la bissectrice d'un angle | définition, 134° → 67°, construction au rapporteur, pliage et axe de symétrie, demi-droite de Tom (60° ≠ 74°) |
| 3494 | Problème - Angles adjacents et angle plat | adjacents ou non, $\widehat{AOC}$ = 105°, $\widehat{COE}$ = 75°, $\widehat{BOE}$ = 138° de deux façons, angle plat plié en 6 (30°) |
| 3497 | Problème - Deux droites sécantes et leurs angles | opposés par le sommet (48°), supplémentaires (132°), angle plein, bissectrices de deux angles opposés alignées (24 + 132 + 24 = 180), quatre angles égaux → droits |
| 3500 | Problème - Les angles d'une horloge | fractions de tour (360°, 180°, 90°, 30°), 3 h / 6 h / midi, 4 h (120°), la direction du « 2 » est la bissectrice, 150° à 5 h et 7 h |
| 3502 | Synthèse - Suivre un programme de construction | construire 64° et deux bissectrices, supplémentaire 116°, moitiés 58° et 32°, estimer puis calculer l'angle droit $\widehat{uOt}$, opposé par le sommet 64° |

Progression : 3 Découverte, 3 Entraînement, 3 Problème, 1 Synthèse. Chaque corrigé : méthode, étapes détaillées, résultat encadré par question, erreur fréquente (et « À retenir » quand utile) ; `Solution:` courte.

### Exercices retirés (11)
3484, 3486, 3487, 3490, 3492, 3493, 3495, 3496, 3498, 3499, 3501 : les 21 exercices en ligne formaient 7 séries de 3 copies (même texte, seule la mesure changeait), aux corrigés de deux lignes ; la série « Décomposer un angle droit » portait sur les angles complémentaires (programme de 5e). Chaque capacité est reprise par un exercice gardé (détail par Id dans `exercices_retires.txt`).

### Figures (42 neuves, 46 emplacements, style des livres, `figures/figures.py`)
- Outils repris de la 5e 273 : **rapporteur dessiné degré par degré** (deux graduations, nombres de 20 en 20) ; **arcs colorés** (donnée en orange, réponse en vert, erreur d'élève en rouge) ; ajout du **codage des angles égaux** (petits traits sur les arcs), des croix de construction, de l'horloge.
- Rapporteur : énoncé = l'angle seul sur le rapporteur ; corrigé = **lecture en vert** (flèche partant du bon zéro le long de la graduation utilisée, point de lecture, mesure). Les côtés lus sont placés à 6° au moins des nombres pour qu'aucun nombre ne soit écrit sur un trait.
- Bissectrices construites avec leurs traits de construction : croix au rapporteur (cours, 3491, 3502), arcs de compas (cours, « Pour aller plus loin »), plis (3494), demi-moitiés codées égales.
- Les 18 anciennes images (planches à 3 copies) sont remplacées ; 0 image en ligne conservée ; les 10 images en ligne non appelées seront supprimées à l'import.
- `figures_livre.py` : 0 chevauchement texte / trait, aucune tolérance. Après la 1re passe téléphone, les figures larges ont été resserrées (natures en 2 colonnes, 3483 et 3488 sur deux rangées, ≤ 840 px).

### Contrôles
- `verif_141.py` : **901 contrôles, 0 échec** (`141_verification.log`) : 86 arcs recalculés avec sympy à partir des points réellement dessinés ; 280 nombres de graduations à leur place (extérieure t, intérieure 180 − t) ; 9 lectures vertes (bon zéro, mesure, piège = 180° − mesure) ; 17 alignements, 15 groupes d'angles codés égaux, bissectrice au compas (OA = OB, AM = BM), horloges (angle = 30° × écart), angle droit de 3502 ; toutes les réponses recalculées depuis les directions des figures ; 58 égalités / inégalités écrites et 70 mesures nommées comparées à la figure ; structure (10 + 11 = 21 Id, progression, corrigés complets, images, énoncés sans vert, pas de « brevet », pas d'angles complémentaires). Test de mutation : 3 erreurs volontaires toutes détectées.
- `verifier_notion.py --navigateur` : **OK, 0 problème** (`141_validation.log`). `controle_apercu.mjs` : « Aucun problème détecté », téléphone et ordinateur (`141_captures.log`, captures dans `captures_refonte/`).
- Captures téléphone regardées en deux passes groupées : cours entier, fiche, exercices 3482, 3483, 3488, 3497, 3502 (puis reprise après corrections).

### Pour l'orchestrateur
- Après `publier_lot.ps1 6e 141`, lancer `retirer_exercices.py` (11 Id).
- Les fichiers de l'ancienne session (`VALIDATION_FINALE.json`, `navigateur.json`, `apercu_local.mjs`, `captures/`…) concernent l'ancienne version : laissés en place, non utilisés.

---

## Historique : 1er novembre 2026 (autre session)
Prêt le 31/10, importé le 01/11 : 21 exercices de trois questions (7 séries de copies), 18 figures. Rapport complet dans `sauvegardes/avant_refonte_20261109/RAPPORT.md`.

## 17/11 9 h 58 — Reprise des schémas (question par question)

Cours : 10 schémas. Corrigés : rapporteur, constructions, bissectrices, angles adjacents et opposés, horloge (4 h, 5 h, 7 h), programme de construction avec l’angle yOz’ : chaque question qui gagne à être vue a déjà son schéma. Aucun ajout nécessaire ; rien republié.

## Reprise des schémas — 17/11 22 h 56
60 calculs refaits, aucun faux ; FIGURE FAUSSE corrigée (3489 : côtés [BC) et [BC') inversés dans l'erreur de Chloé) ; « O » dégagé du pointillé (3502) ; « les points x, O, y alignés » réécrit (x et y sont des demi-droites) ; « d'une heure à la suivante » précisé (3500) ; 3 erreurs fréquentes rangées ; verif mis à jour

## 01/12 — Transition texte → images (6e 13/26), en ligne à 13 h 48

- Corrigés des 10 exercices réécrits en entier (transition_141.py, ETAPES) : méthode, étape, résultat et erreur fréquente à chacune des 46 questions ; arcs, rapporteurs et mesures nommées recalculés par le verif d'origine (110 arcs, 80 mesures nommées).
- 13 figures nouvelles : 1 dans le cours (repères 45°, 90°, 135°, 180° pour estimer), 12 dans les corrigés (sommet et côtés, quart de tour / demi-tour / tour complet, calque de A sur B, rangement A = C < B < D, angle obtus qui ne peut pas mesurer 70°, rangement des quatre angles, bissectrice par pliage, BOE de deux façons, quatre angles droits, rotations de la grande aiguille, horloges à 3 h, 6 h et midi, angles opposés par le sommet).
- Toutes les figures recompilées avec la règle de lisibilité.
- Cours réécrit (9 880 → 4 590 car. lus, 11 figures) ; fiche raccourcie (2 532 → 1 404 car., 4 images).
- Mesures : 0,70 image/question, 260 car./question, 90 % d'énoncés illustrés (la synthèse est un programme de construction : figure à faire).
- Contrôles : verif_141.py = verif_141_origine.py (972) + verif_transition_141.py (256) ; aucun exercice retiré.
