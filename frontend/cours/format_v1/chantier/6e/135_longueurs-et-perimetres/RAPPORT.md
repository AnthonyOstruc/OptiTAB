# Notion 135 (6e) : Longueurs et périmètres

## Refonte 10 exercices 2026-11-09

**État : prêt** (refonte-6e-135, 2026-11-09). Référence : `source_en_ligne/` (ré-export du 04/11). 10 exercices gardés (Id inchangés, tous réécrits de zéro, nouveaux titres), 11 retirés (`exercices_retires.txt`), aucun `nouveau-N`, aucune ligne `Id:` modifiée. Sauvegarde des fichiers d'avant la refonte : `sauvegardes/avant_refonte_20261109/`.

Programme vérifié sur le texte officiel (cycle 3, arrêté du 10 avril 2025, BO n° 16 du 17 avril 2025, rentrée 2026 ; copies locales dans `livre/archives/programmes-officiels/sixieme-2026/`) : préfixes kilo- à milli- et lien avec la numération, relations entre unités successives (1 dm = 10 cm, 1 cm = 0,1 dm), conversions vers le mètre et depuis le mètre **sans tableau** (« 3,5 m = 350 cm, car 1 m = 100 cm »), unité adaptée, longueurs de référence, estimation, comparaison, mesure à la règle graduée, périmètre = longueur du contour, périmètre d'un polygone, compas comme outil de report de longueurs, problèmes de longueurs. Aucune mention du brevet. Couverture détaillée : `COUVERTURE.md`.

### Découpage avec la notion 136 « Périmètres »
- **135 (ici)** : les longueurs — mesurer, unités et conversions sans tableau, comparer et estimer, le périmètre comme longueur du contour, le périmètre des polygones par addition, le report de longueurs au compas, problèmes (côté manquant, plan d'un terrain, circuit, parcours).
- **136** (autre agent) : formules du périmètre du carré et du rectangle, longueur du cercle (π), figures composées.
- Conséquences : les 6 exercices « bassin rond » / « rayon ou diamètre » (cercle) sont retirés ici ; le cours ne contient plus la partie « disque » ni la figure composée rectangle + demi-disque ; une remarque renvoie au chapitre « Périmètres » pour les formules. Le carré n'apparaît qu'en somme de quatre côtés (3380, q. 4), sans formule. `verif_135.py` contrôle l'absence de π.

### Cours et fiche
- **Cours 137 réécrit de zéro façon manuel** (titre inchangé = intitulé) : objectifs, prérequis ; I. unités (tableau unité / préfixe / valeur en mètres, unités voisines, schéma « × 10 », longueurs de référence, choisir l'unité) ; II. convertir sans tableau (méthode par la relation, vers une unité plus petite / plus grande, unités moins courantes, deux erreurs à éviter) ; III. mesurer à la règle (segment [MN] sur la règle), comparer, comparer sans mesurer, estimer ; IV. périmètre d'un polygone (définition, propriété, quadrilatère KLMN avec une longueur en mm, diagonale qui ne compte pas, côtés codés égaux) ; V. report au compas (méthode, périmètre de RST sur une demi-droite) ; VI. problèmes (étapes, côté manquant, clôture avec entrée) ; « À retenir ».
- **Fiche 208 refaite** : tableau des unités, conversions sans tableau, mesure et comparaison, formule « P = somme des côtés », 2 figures, 5 erreurs classiques.
- L'ancien cours mélangeait les deux notions (formules du rectangle et du disque, π, figure composée, achat par lots) : contenu transféré de fait à la notion 136.
- Exemples du cours et de la fiche différents de ceux des exercices (contrôlé par `verif_135.py`).

### Exercices gardés (10)
| Id | Titre | Capacités |
|---|---|---|
| 3377 | Découverte - Mesurer des segments à la règle graduée | lire une longueur (départ au 0 / ailleurs), mm et cm, erreur de Lina, périmètre du triangle formé |
| 3378 | Découverte - Les unités de longueur | préfixes en mètres, unités voisines, unité adaptée, phrases invraisemblables, estimer une porte |
| 3380 | Découverte - Le périmètre, longueur du contour | trajet d'une fourmi sur un pentagone, diagonale qui ne compte pas (erreur de Tom), carré de même périmètre, unité cm et non cm² |
| 3381 | Entraînement - Convertir des longueurs | vers le mètre (km, hm, dam, dm, cm, mm), depuis le mètre, unités voisines, longueurs composées (2 m 35 cm, 1 km 50 m), erreurs de Léa et Hugo |
| 3384 | Entraînement - Comparer et ranger des longueurs | saut en longueur en m, cm, mm, dm, « 3 m 8 cm », ranger, podium, écart, record |
| 3385 | Entraînement - Calculer le périmètre de polygones | triangle isocèle codé, hexagone (même périmètre), quadrilatère en unités mélangées, côté manquant d'un pentagone, triangle aux côtés égaux |
| 3387 | Entraînement - Reporter des longueurs au compas | régler le compas, lire les points reportés sur une demi-droite graduée, longueurs des côtés, périmètre, comparer au compas |
| 3390 | Problème - Clôturer un terrain d'après son plan | plan pentagonal (dm, dam), périmètre, portail, prix au mètre (98,5 × 3,80), mètres entiers |
| 3391 | Problème - Le circuit de randonnée | étapes en km et m, ranger, boucle de 10 km, raccourci, nombre de pas de 50 cm |
| 3396 | Synthèse - Le parcours de cross du collège | hm, dam, km, dm → m, ranger, côté manquant, nombre de tours pour 2 km, milieu d'un côté |

Progression : 3 Découverte, 4 Entraînement, 2 Problème, 1 Synthèse. Chaque corrigé : une partie par question avec méthode, étapes détaillées, résultat encadré ; erreur fréquente ou « À retenir » dans chaque exercice ; `Solution:` courte.

### Exercices retirés (11)
3379, 3382, 3383, 3386, 3389, 3393 (longueur du cercle, π : notion 136) ; 3388, 3392, 3394, 3395, 3397 (copies de « Clôturer un potager », mêmes six questions avec d'autres dimensions). Détail dans `exercices_retires.txt`.

### Figures (22 neuves, 26 emplacements, style livre, `figures/figures.py`)
- En ligne : 4 images (rectangle, cercle, demi-disque ×2) ; toutes remplacées ou plus appelées (le cercle et la figure composée relèvent de la 136). 0 image conservée.
- Cours (4) : unités en colonne avec « × 10 » et valeurs en mètres, segment [MN] sur une règle, quadrilatère KLMN (diagonale en pointillés), report au compas du triangle RST sur une demi-droite graduée. Fiche (2) : unités, KLMN.
- Exercices : 3377 trois segments sur règles (énoncé) / longueurs en vert ; 3378 unités (vert) ; 3380 pentagone et diagonale / contour vert, diagonale orange ; 3384 barres des sauts rangés et podium ; 3385 triangle codé + hexagone, quadrilatère EFGH (énoncés) / contours verts, conversions ; 3387 quadrilatère et demi-droite avec arcs de compas / accolades vertes et périmètre ; 3390 plan du terrain avec portail / grillage vert ; 3391 plan du circuit et raccourci / étapes en mètres ; 3396 plan du parcours / côtés en mètres, FA, ravitaillement.
- Polygones et plans construits **en vraie grandeur** (intersections de cercles) avec les longueurs de l'énoncé, puis réduits ; règles graduées et demi-droites placées par calcul ; quadrilatère de 3387 à la même échelle que la demi-droite (report fidèle).
- `figures_livre.py` : 0 chevauchement texte / trait, aucune tolérance ; largeurs ≤ 900 px.
- 3 anciennes images de la version précédente (`figures/images/cercle_dix.png`, `demi_disque.png`, `rectangle.png`) laissées en place, non utilisées (fichiers d'un autre passage).

### Contrôles
- `verif_135.py` : **577 contrôles**, 0 échec (`135_verification.log`) : 234 égalités et inégalités des textes recalculées en rationnels exacts (sympy) **avec leurs unités** (chaque longueur ramenée en mm : toutes les conversions écrites sont vérifiées, chaînes « aligned » comprises), 4 erreurs citées vérifiées fausses, tests de mutation (une conversion fausse, une somme fausse et une chaîne alignée fausse sont détectées) ; réponses de chaque exercice et exemples du cours recalculés ; chaque côté des 8 polygones et plans recalculé depuis les coordonnées, convexité, circuit sans croisement, points reportés au compas, portail, ravitaillement au milieu ; figures d'énoncé sans la réponse ; structure (progression, 10 + 11 = 21 Id, une partie de corrigé et une réponse courte par question, aucune mention du brevet, pas de π, pas de tableau de conversion).
- `verifier_notion.py --navigateur` : **OK, 0 problème** (`135_validation.log`). `controle_apercu.mjs` : voir `135_captures.log` (captures dans `captures_refonte/`).
- Captures téléphone regardées en deux passes groupées (planches `135_planche_*.png`). Corrigé après la 1re passe : tableau des unités du cours ramené à 3 colonnes (il était coupé), tableau de la fiche passé en colonnes, formule de la fiche raccourcie (coupée), schéma des unités refait en colonne (texte trop petit en ligne), demi-droites du report au compas resserrées ; après la 2e passe : six calculs en ligne trop longs découpés en chaînes alignées (3380, 3385, 3390 ×2, 3391, 3396), énoncé de 3377 ajusté au dessin (règle posée le long de chaque segment).

### Pour l'orchestrateur
- Après `publier_lot.ps1 6e 135`, lancer `retirer_exercices.py` (11 Id).
- Les fichiers de l'ancienne coordination (captures_mobile_2026-10-30, revision_20261030.json, preuves_finales_20261031.json…) concernent l'ancienne version : laissés en place, non utilisés.

---

## Historique : 31 octobre 2026
Version précédente (autre session) : 21 exercices (deux énoncés recopiés « Clôturer un potager » et « Faire le tour d'un bassin rond »), cours mêlant longueurs, formules et disque, 3 figures. Rapport complet dans `sauvegardes/avant_refonte_20261109/RAPPORT.md`.

## Reprise des schémas — 17/11 8 h 42
- 3 schémas ajoutés : 2 dans le cours (partie II, chaîne des unités km → mm ; partie VI, enclos au côté manquant) et 1 dans le corrigé de 3381 Q3.
- Contrôles : verif_135 580/0 ; verifier_notion OK ; controle_apercu OK.
- MISE EN LIGNE le 17/11 à 8 h 42 (sauvegarde avant_import_20261117-084230.json).

## 17/11 10 h 31 — Relecture question par question

11 questions des corrigés ont déjà leur schéma, qui sert aussi aux questions suivantes (règles avec CD = 7,5 − 1, terrain avec portail, circuit avec raccourci, cross avec ravitaillement). Aucun ajout ; rien republié.

## Reprise des schémas — 17/11 22 h 38
rien de faux (27 calculs refaits, règles et plans vérifiés) ; 7 erreurs fréquentes placées sous leur question, 2 ajoutées (3378, 3396) ; plan de randonnée (3391) : étiquette « raccourci » qui touchait le pointillé et « F (ferme) » collé au point, décollés ; contrôle périmé mis à jour

## 01/12 — Transition texte → images (6e 7/26), en ligne à 11 h 31

- Corrigés des 10 exercices réécrits en entier (transition_135.py, ETAPES) : méthode, étape, résultat et erreur fréquente à chacune des 50 questions ; 238 relations recalculées AVEC leurs unités par le verif d'origine (aucune égalité fausse hors erreurs citées de Léa, d'Hugo et de la fiche).
- 30 figures nouvelles : 3 dans les énoncés (100 % illustrés : unités et préfixes, phrases de Léa et d'Hugo, piste de saut), 22 dans les corrigés (règle de Lina, triangle à l'échelle, choix et correction d'unités, porte, diagonale de Tom, carré, 2 m 35 cm, conversions, sauts, 3,08 m, record, côté manquant, triangle aux côtés égaux, compas, arc de comparaison, portail, mètres entiers, étapes et côtés rangés, pas, tours de cross), 5 dans le cours (repères, sens de conversion, 3 m 6 cm, comparer, triangle aux côtés égaux).
- Cours réécrit (8 840 → 5 648 car. lus, 11 figures) ; fiche 1 671 car., 3 images.
- Mesures : 0,66 image/question, 270 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_135.py = verif_135_origine.py (615) + verif_transition_135.py (264) ; aucun exercice retiré.
