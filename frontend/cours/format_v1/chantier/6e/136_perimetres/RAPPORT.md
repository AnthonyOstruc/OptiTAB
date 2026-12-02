# Notion 136 (6e) : Périmètres

## Refonte 10 exercices 2026-11-09

**État : prêt** (refonte_10_exercices_6e_136, 2026-11-09). Référence : `source_en_ligne/` (ré-export du 04/11 : cours 144, fiche 225, 8 exercices). 10 exercices : les 8 Id en ligne gardés (lignes `Id:` inchangées, tous réécrits de zéro, nouveaux titres) + `nouveau-9` et `nouveau-10`. Aucun exercice retiré (pas de `exercices_retires.txt`). Sauvegarde des fichiers finaux et des figures d'avant la refonte : `sauvegardes/avant_refonte_20261109/`.

### Découpage avec la notion 135 « Longueurs et périmètres » (refaite en parallèle par un autre agent)
- **135** : les longueurs (mesurer, unités et conversions, comparer), le périmètre comme longueur du contour, le périmètre des polygones par addition.
- **136 (ici)** : formules du périmètre du carré et du rectangle (et leur justification), longueur du cercle (π × D, valeurs approchées, demi-cercle, quart de cercle), périmètre de figures composées, problèmes concrets (clôture, bordure, piste, roue).
- Conséquence : les anciens 3760 (pentagone par addition) et 3762 (triangle en unités mélangées), qui relevaient de la 135, ont été refaits de zéro sur le périmètre de la 136. Le cours renvoie à la 135 dans les prérequis.

### Programme vérifié
Texte officiel archivé (`livre/archives/programmes-officiels/sixieme-2026/programme.txt` et `accompagnement.txt` = arrêté du 10 avril 2025, BO n° 16 du 17 avril 2025, en vigueur en 6e ; « Exemples de réussite 6e »). En 6e sur le cercle : savoir que le périmètre du disque est proportionnel au diamètre (rapport constant π, admis après des mesures ; π n'est ni décimal ni une fraction ; 3,14 est son arrondi au centième) ; connaître et utiliser P = π × D et P = 2 × π × R (« périmètre du cercle » toléré) ; périmètres de figures dont le contour contient des cercles ou portions de cercles ; problèmes (dont la piste homologuée entre 400 m et 402,3 m, reprise en Synthèse). Les formules s'installent en verbalisant (« quatre fois la longueur du côté ») avant l'écriture littérale. Pas d'écriture « 6π » comme valeur exacte (on écrit π × 6 et des valeurs approchées), pas de division par un décimal hors calculatrice (5e), aucune mention du brevet.

### Cours et fiche
- **Cours 144 réécrit façon manuel** (titre « Périmètres » inchangé) : objectifs, prérequis ; I. carré (P = 4 × c), rectangle (P = L + ℓ + L + ℓ = 2 × L + 2 × ℓ = 2 × (L + ℓ), demi-périmètre), erreurs (L × ℓ = aire, parenthèses, unités), retrouver une dimension ; II. rayon, diamètre, périmètre ; π par des mesures (tableau couvercle / tambour), proportionnalité, remarque sur π, formule encadrée, méthode en 4 points, exemples, erreurs (π × R, « = » au lieu de « ≈ ») ; III. demi-cercle et quart de cercle, demi-disque (arc + diamètre), figures composées (fenêtre), problèmes en quatre temps (bordure d'un bassin) ; tableau « À retenir ».
- **Fiche 225 refaite** (le fichier final s'appelait à tort `fiche_nouvelle.txt` : déplacé dans la sauvegarde avec `meta_apercu.json`) : 4 parties, 2 figures, tableau des arcs, 6 erreurs classiques.
- Exemples du cours et de la fiche tous différents des données des exercices (contrôlé par `verif_136.py`).

### Exercices (10)
| Id | Titre | Contenu |
|---|---|---|
| 3761 | Découverte - Les formules du carré et du rectangle | carré 7 cm, rectangle 9 × 4 : somme des côtés → 4 × c et 2 × (L + ℓ), erreur de Léo (9 × 4 = aire), comparaison |
| 3762 | Découverte - Mesurer des objets ronds pour découvrir π | tableau de mesures (pièce, boîte, assiette), P ÷ D ≈ 3,14, erreurs de mesure, plat de diamètre double (proportionnalité), « un peu plus de 3 diamètres » |
| 3765 | Découverte - Calculer la longueur d'un cercle | rayon ↔ diamètre, P avec 3,14 et avec la touche π (arrondi au dixième), erreur de Mia (π × R), cercle de rayon double |
| 3763 | Entraînement - Retrouver une dimension à partir du périmètre | côté d'un carré, largeur d'un rectangle, cadre (conversion 1 m = 100 cm), carré de même périmètre qu'un rectangle, vérifications |
| nouveau-9 | Entraînement - Demi-cercles et quarts de cercle | demi-cercle et demi-disque (D = 10 cm), erreur de Tom (diamètre oublié), quart de cercle et quart de disque (R = 4 cm) |
| 3764 | Entraînement - Périmètres de figures composées | carré + demi-disque, « stade » (deux demi-cercles = un cercle), rectangle creusé d'un demi-disque ; le creux allonge le contour |
| 3766 | Problème - Clôturer un enclos | rectangle + demi-disque, entrée de 4 m, rouleaux de 25 m (premier nombre suffisant), reste, prix, robustesse avec la touche π |
| 3767 | Problème - Tous les rectangles de périmètre 20 cm | demi-périmètre, recherche exhaustive justifiée, le carré, aires différentes pour un même périmètre |
| nouveau-10 | Problème - Les tours de roue d'un vélo | un tour = π × D, 100 tours en m, trajet de 1,5 km, roue de diamètre moitié → deux fois plus de tours |
| 3760 | Synthèse - Une piste d'athlétisme homologuée | tour = 2 × 85 + π × D, projet A (399,22 m, refusé) et B (401,1 m, homologué), pelouse rectangulaire (2D < πD), bordure de 402 éléments |

Progression : 3 Découverte, 3 Entraînement, 3 Problème, 1 Synthèse. Chaque corrigé : méthode, étapes détaillées, résultat encadré, erreur fréquente ou « À retenir » ; `Solution:` courte. Couverture détaillée : `COUVERTURE.md`.

### Figures (25 neuves, style livre, `figures/figures.py`)
- Code couleur : bleu marine = figure et données ; vert = contour mesuré et longueurs trouvées ; gris pointillé = traits intérieurs (non comptés).
- Cours (5) : carré et rectangle (côtés c, L, ℓ), cercle (O, rayon R, diamètre D coté), cercle « déroulé » (3 diamètres et un peu plus), demi-disque et quart de disque, fenêtre (rectangle + demi-disque). Fiche (2, reprises du cours).
- Exercices (18) : énoncé (données) / corrigé (contour en vert) pour 3761, 3765, 3763, nouveau-9, 3766, nouveau-10, 3760 ; 3764 : un énoncé à trois figures + trois corrigés ; 3762 : assiette déroulée ; 3767 : les cinq rectangles quadrillés.
- Les 3 anciennes images en ligne (pentagone, cercle sans cotes, encoche) sont remplacées ; 0 image en ligne conservée.
- `figures_livre.py` : 0 chevauchement texte / trait, aucune tolérance. Après la 1re passe téléphone : panneaux empilés (3761, 3763, nouveau-9, arcs du cours), échelles réduites, légendes sur deux lignes ; largeurs finales 371 à 740 px.

### Contrôles
- `verif_136.py` : **494 contrôles, 0 échec** (`136_verification.log`) : 154 relations relues automatiquement dans tous les textes (= en rationnels exacts sympy, ≈ à 0,1 %, inégalités, troncatures « 3,1538… ») — lecteur testé sur des erreurs volontaires ; toutes les valeurs des énoncés, corrigés et figures recalculées (dont arrondis à la calculatrice, nombres de rouleaux / dalles / éléments aussi avec π exact) ; figures d'énoncé sans réponse ni vert ; structure (10 exercices, types, rubriques, solutions), exemples du cours ≠ exercices, absence de « brevet ».
- `verifier_notion.py --navigateur` : **OK, 0 problème** (`136_validation.log`). `controle_apercu.mjs` : 64 vues sur 64 sans problème (`136_captures.log`, captures dans `captures_refonte/`).
- Captures téléphone regardées en deux passes groupées (cours entier, fiche, exercices 3761, 3762, 3764, puis cours, fiche et 3761 après corrections). Corrigé après la 1re passe : tableau des mesures (4 colonnes, coupé) transposé, tableau « À retenir » simplifié, figures trop larges resserrées.

### Pour l'orchestrateur
- `publier_lot.ps1 6e 136` crée `nouveau-9` et `nouveau-10` (figures déclarées sous ces clés). Clés volontairement différentes de `nouveau-1` à `nouveau-8` : la sauvegarde d'import du 01/11 relie déjà ces clés à 3760–3767, et `relier_nouveaux.py` en aurait fait des doublons. Aucun `retirer_exercices.py` nécessaire (aucun Id retiré).
- Les anciens fichiers de l'autre session (captures_mobile_2026-10-30, revision_20261030.json, preuves_finales_20261031.json…) concernent l'ancienne version : laissés en place, non utilisés.

---

## Historique : 31 octobre 2026 (autre session)
Prêt le 31/10 (8 exercices, 3 figures : pentagone, cercle, encoche ; fiche sous le nom `fiche_nouvelle.txt`). Rapport complet dans `sauvegardes/avant_refonte_20261109/RAPPORT.md`.

## Reprise des schémas — 17/11 9 h 46
Reprise des schémas question par question : 2 schémas ajoutés dans les étapes des corrigés (3763 Q4 rectangle 11 × 5 et carré de 8 cm de même périmètre ; 3760 Q4 pelouse comparée à la piste). Le cours avait déjà ses schémas. verif mis à jour (les ex-« nouveau-9/10 » sont en ligne : 5572, 5573). Contrôles : notion OK, aperçu OK, verif 496/496 ; pédagogie toujours sous les seuils (cours 9 003 car., corrigé moyen 2 114 car.), comme avant : à revoir. Mis en ligne (sauvegarde avant_import_20261117-094549.json).

## Reprise des schémas — 17/11 22 h 39
rien de faux (54 calculs refaits ; π, demi-cercles, piste homologuée recalculés) ; 1 erreur fréquente placée sous sa question (3760), 1 ajoutée (3762) ; schémas tous contrôlés à l'échelle, aucun à changer

## 01/12 — Transition texte → images (6e 8/26), en ligne à 11 h 41

- Corrigés des 10 exercices réécrits en entier (transition_136.py, ETAPES) : méthode, étape, résultat et erreur fréquente à chacune des 44 questions ; 157 relations relues par le verif d'origine (« = » exact, « ≈ » à 0,1 % près avec π, troncatures « … » contrôlées).
- 24 figures nouvelles : 2 dans les énoncés (100 % illustrés : mesurer D et P ; rectangle de périmètre 20 cm), 16 dans les corrigés (aire et périmètre, comparaison, quotients P ÷ D, diamètre doublé, rayon et diamètre, erreur de Mia, demi-périmètres, figure creusée, rouleaux, demi-disque de Tom, trajet de Sarah, roue du tricycle, homologation de la piste), 6 dans le cours (demi-périmètre, retrouver une dimension, proportionnalité au diamètre, valeur de π, π × R = moitié du tour, dalles du bassin).
- Cours réécrit (9 003 → 5 243 car. lus, 11 figures) ; fiche 1 825 car., 3 images.
- Mesures : 0,68 image/question, 257 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_136.py = verif_136_origine.py (543) + verif_transition_136.py (245) ; aucun exercice retiré.

## Republication du 02/12
- figures_transition.py : « \fill » corrompu en caractère de contrôle (saut de page) par un heredoc, réparé ; figures recompilées.
- verif_136 : 543 contrôles réussis, 245 contrôles de la transition ; TOUT EST JUSTE ; 548 formules testées dans MathJax.
- Republié le 02/12 à 09:05.
