# Notion 137 (6e) : Comparer et mesurer des aires

## Refonte 10 exercices 2026-11-09

**État : prêt** (refonte-6e-137, 2026-11-09). Référence : `source_en_ligne/` (ré-export du 04/11). 10 exercices gardés (Id inchangés, tous réécrits de zéro), 11 retirés (`exercices_retires.txt`), aucun `nouveau-N`, aucune ligne `Id:` modifiée. Sauvegarde des fichiers d'avant la refonte : `sauvegardes/avant_refonte_20261109/`.

Programme vérifié sur le texte officiel (cycle 3, arrêté du 10 avril 2025, BO n° 16 du 17 avril 2025, et document d'accompagnement 2025, copies locales dans `livre/archives/programmes-officiels/sixieme-2026/`) : comparer sans mesurer (superposition, découpage et recollement) ; 1 cm², 1 dm², 1 m² (et 1 mm², 1 km²) ; aire sur quadrillage ; 1 m² = 100 dm², 1 dm² = 100 cm², 1 cm² = 0,01 dm², 1 dm² = 0,01 m² ; formules du carré et du rectangle. **Conversions seulement entre unités voisines** (m² ↔ dm², dm² ↔ cm²) : le texte officiel précise que « les autres conversions d'aire ne figurent pas au programme » et déconseille le tableau de conversion ; l'ancien « 1 m² = 10 000 cm² » est retiré. **Aire du triangle et du disque : programme de 5e**, absentes. Aucune mention du brevet. Couverture détaillée : `COUVERTURE.md`.

### Cours et fiche
- **Cours 145 réécrit façon manuel** (titre inchangé) : objectifs, prérequis ; I. comparer sans mesurer (définition, superposition, découpage et recollement, figure) ; II. mesurer avec une unité (quadrillage, demi-carreaux, la mesure dépend de l'unité, carreaux et dominos) ; III. unités d'aire (définitions, ordres de grandeur du mm² au km², 1 dm² = 10 × 10 cm² = 100 cm², 1 m² = 100 dm², centièmes, méthode de conversion sans tableau, erreur du facteur 10) ; IV. carré et rectangle (du pavage à la formule « aire = longueur × largeur », A = L × ℓ, A = c × c, substitution, unités différentes, retrouver une dimension) ; V. figure formée de rectangles (découper / compléter) ; VI. aire et périmètre (même aire / périmètres différents et inversement) ; « À retenir ».
- **Fiche 209 refaite** : 4 parties, tableau de conversions, formules encadrées, 2 figures, 4 erreurs classiques.
- Exemples du cours et de la fiche tous différents de ceux des exercices (contrôlé par `verif_137.py`).

### Exercices gardés (10)
| Id | Titre | Capacités |
|---|---|---|
| 3398 | Découverte - Comparer des aires sans les mesurer | découpage-recollement (rectangle → figure plus longue, carré → triangle), superposition d'un calque, contre-exemple « plus long = plus grand » |
| 3399 | Découverte - Mesurer une aire sur un quadrillage | carreaux entiers et demi-carreaux (escalier, maison, trapèze, rectangle), rangement, même aire et formes différentes |
| 3402 | Découverte - Mesurer une aire avec différentes unités | carreau, domino, grand carré, demi-carreau : 12 u = 6 v = 3 w = 24 t ; plus l'unité est grande, plus le nombre est petit |
| 3401 | Entraînement - Unités d'aire et conversions | choisir mm², cm², dm², m², km² ; 1 m² = 100 dm² sur quadrillage ; 6 conversions ; erreur du facteur 10 ; ranger des aires |
| 3404 | Entraînement - Calculer l'aire d'un carré ou d'un rectangle | formules, substitution, décimaux, unités différentes (erreur d'Emma, dm² puis m²), retrouver une largeur et un côté |
| 3406 | Entraînement - Aire d'une figure formée de rectangles | terrasse en L (longueurs manquantes, découper, compléter), cadre photo (soustraire) |
| 3411 | Entraînement - Ne pas confondre aire et périmètre | 4 figures sur quadrillage : même aire / périmètres différents, même périmètre / aires différentes, contre-exemple |
| 3417 | Problème - Carreler une pièce | 14 m² = 1 400 dm², carreau 25 dm², 56 carreaux, vérification par rangées, boîtes entières, prix |
| 3403 | Problème - Repeindre un mur | mur moins porte (90 cm × 2,10 m) et fenêtre, deux couches, nombre de pots, prix |
| 3400 | Synthèse - Le jardin de l'école | plan quadrillé : rectangle, massif par comptage de demi-carreaux, pelouse par différence, sachets, conversion en dm² (salades), même aire et bordure différente |

Progression : 3 Découverte, 4 Entraînement, 2 Problème, 1 Synthèse. Chaque corrigé : méthode, étapes détaillées, résultat encadré, erreur fréquente ; `Solution:` courte. Pas de doublon avec 135 / 136 (périmètres) : le lien aire / périmètre n'est travaillé que sur quadrillage (3411) et dans le jardin (3400), sans reprendre « tous les rectangles de périmètre 20 cm » de 136.

### Exercices retirés (11)
3405, 3407, 3408, 3409, 3410, 3412, 3413, 3414, 3415, 3416, 3418 : copies de « Recouvrir une affiche » (15 exercices en ligne posaient les six mêmes questions sur une affiche pavée de carrés de 1 dm, seules les dimensions changeaient). Les Id 3398, 3400, 3402 et 3403, qui étaient aussi des copies, sont gardés et réécrits sur d'autres capacités. Détail dans `exercices_retires.txt`.

### Figures (28 neuves, 31 emplacements, style livre, `figures/figures.py`)
- Les 5 images en ligne (cours ×3, 3399, 3406 : figures simples sans pavage en vert) sont toutes remplacées ; 0 image conservée ; les anciens PNG sont dans la sauvegarde.
- Cours (7) : superposition et découpage-recollement, pavage d'un parallélogramme (demi-carreaux), deux unités, 1 dm² = 100 cm², rectangle 5 × 3 pavé, figure en L (découper / compléter), aire et périmètre. Fiche : 2 figures du cours.
- Exercices : énoncé sans la réponse, corrigé en vert pour les 10 exercices (morceaux déplacés, calque, demi-carreaux, pavages par dominos et grands carrés, rangée de 10 dm², quadrillage des rectangles, découpages du L et du cadre, contours, pavage 8 × 7 de la pièce, surface à peindre, massif du jardin).
- Quadrillages tracés avec `step=1` dans un repère où 1 unité = 1 carreau : parfaitement alignés sur les figures. Figures cotées dessinées à l'échelle. Largeurs 433 à 897 px. `figures_livre.py` : 0 chevauchement texte / trait, aucune tolérance (seuls avertissements : cotes à fond blanc, normaux).

### Contrôles
- `verif_137.py` : **614 contrôles, 0 échec** (`137_verification.log`) : 156 égalités et inégalités des textes recalculées en rationnels exacts (sympy, test de mutation inclus), 47 conversions d'unités recalculées (les 2 erreurs citées, « 1 dm² = 10 cm² » et celle de Yanis, contrôlées fausses) ; toutes les réponses recalculées ; chaque pavage de figure recompté (carreaux et demi-carreaux DANS la figure, aire totale = aire par la formule du lacet), dominos et grands carrés qui pavent exactement S, aires et périmètres des figures sur quadrillage, calque de C inclus dans D, découpages-recollements de même aire, plans et murs conformes à l'énoncé, textes des figures = réponses, énoncés sans réponse ; structure (10 + 11 = 21 Id, corrigés complets, progression), absence de « brevet », de disque, de triangle, de conversion m² → cm² et de tableau de conversion.
- `verifier_notion.py --navigateur` : **OK, 0 problème** (`137_validation.log`). `controle_apercu.mjs` : aucun problème (`137_captures.log`, captures dans `captures_refonte/`).
- Captures téléphone regardées en deux passes groupées (cours, fiche, exercices 3402, 3401, 3400). Corrigé après la 1re passe : les égalités avec unités (« 2 m = 20 dm », « 1 m² = 100 dm² ») sont écrites en une seule formule (plus de « = » rejeté en début de ligne sur téléphone) ; formules de la fiche passées en liste (l'encadré se coupait). Avant : figure du L du cours agrandie (7 cm × 5 cm) pour que « 9 cm² » ne touche pas les bords ; chiffres des figures dans la police des formules.

### Pour l'orchestrateur
- Après `publier_lot.ps1 6e 137`, lancer `retirer_exercices.py` (11 Id).
- Les fichiers de l'ancienne coordination (captures_mobile_2026-10-30, revision_20261030.json, preuves_finales_20261031.json…) concernent l'ancienne version : laissés en place, non utilisés.

---

## Historique : 31 octobre 2026
Notion 137 prête le 31 octobre (autre session) : cours et fiche courts, 21 exercices dont 15 copies de « Recouvrir une affiche », 4 figures simples. Rapport complet dans `sauvegardes/avant_refonte_20261109/RAPPORT.md`.

## Reprise des schémas — 17/11 9 h 50
Reprise des schémas question par question : 1 schéma ajouté dans les étapes (3400 Q7, deux potagers de 15 m² aux bordures de 16 m et 19 m). Le cours et les autres questions visuelles avaient déjà leurs schémas. Contrôles : notion OK, aperçu OK, verif 616/616 ; pédagogie toujours sous les seuils (cours 8 804 car., corrigé moyen 2 232 car.), comme avant : à revoir. Mis en ligne (sauvegarde avant_import_20261117-094915.json).

## Reprise des schémas — 17/11 22 h 43
112 calculs refaits, aucun faux ; 6 erreurs fréquentes rangées sous leur question, 7 ajoutées ; 9 schémas vérifiés, aucun à refaire ; verif mis à jour

## 01/12 — Transition texte → images (6e 9/26), en ligne à 12 h 32

- Corrigés des 10 exercices réécrits en entier (transition_137.py, ETAPES) : méthode, étape, résultat et erreur fréquente à chacune des 50 questions ; 157 relations et 40 conversions d'aires recalculées par le verif d'origine.
- 24 figures nouvelles dans les corrigés et le cours (comparaison A/B, rangement des aires, unités u/v/w/t, dominos, choix d'unité, conversions × 100, 1 dm² = 100 cm², rangement en m², tapis, largeur, côté du carré, longueurs manquantes du L, aires et périmètres, carreau de 25 dm², boîtes, porte et fenêtre, pots, sachets, salades ; repères d'aires, chaîne de conversion, étagère, largeur).
- Toutes les figures recompilées avec la nouvelle règle de lisibilité (quadrillages plus visibles) ; étiquettes du jardin (ex3400) regroupées sur fond blanc.
- Cours réécrit (8 804 → 4 849 car. lus, 11 figures) ; fiche 1 534 car., 3 images.
- Mesures : 0,64 image/question, 243 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_137.py = verif_137_origine.py (660) + verif_transition_137.py (258) ; aucun exercice retiré.
