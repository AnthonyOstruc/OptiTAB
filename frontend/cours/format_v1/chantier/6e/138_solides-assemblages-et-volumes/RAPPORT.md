# Notion 138 (6e) : Solides, assemblages et volumes

## Refonte 10 exercices 2026-11-09

**État : prêt** (refonte_10_exercices_6e_138, 2026-11-09). Référence : `source_en_ligne/` (ré-export du 04/11 : cours 146, fiche 216, 21 exercices). 10 exercices gardés (Id inchangés, tous réécrits de zéro, nouveaux titres), 11 retirés (`exercices_retires.txt`), aucun `nouveau-N`, aucune ligne `Id:` modifiée. Sauvegarde des fichiers d'avant la refonte (textes, figures.py, correspondance, 5 anciennes images) : `sauvegardes/avant_refonte_20261109/`.

### Programme vérifié
Texte officiel archivé (`livre/archives/programmes-officiels/sixieme-2026/` : arrêté du 10 avril 2025, BO n° 16 du 17 avril 2025, « Exemples de réussite 6e »). En 6e : identifier pyramides, boules, cubes, cylindres, pavés, cônes, prismes droits (automatisme) ; décrire faces / arêtes / sommets (acquis du CM entretenu) ; « Voir dans l'espace des assemblages de cubes » : vues de dessus, de face, de gauche, de droite, dans les deux sens (de l'objet aux vues, des vues à l'objet), dénombrements ; volumes : « Connaître l'unité cm³, comparer des volumes, déterminer un volume » d'assemblages de cubes de 1 cm. Couverture détaillée : `COUVERTURE.md`.
- La formule du pavé n'est pas citée dans le programme 2025 de 6e : elle est présentée comme le résumé du comptage par couches (dimensions entières), comme dans les manuels.
- 1 L = 1 dm³ = 1 000 cm³ relève de la 5e : placé en « Pour aller plus loin » dans le cours ; l'exercice de synthèse donne la relation dans l'énoncé (« un cube de 10 cm d'arête a une contenance de 1 L »). Les unités L, dL, cL, mL (CM) sont rappelées.
- Les patrons sont laissés à la notion 146 « Solides, patrons ». **Pour l'orchestrateur** : la reconnaissance des solides (nommer, faces, arêtes, sommets) est désormais traitée ici ; la refonte de la 146 peut se concentrer sur les patrons pour éviter le doublon.
- Aucune mention du brevet ; types Découverte / Entraînement / Problème / Synthèse.

### Cours et fiche
- **Cours 146 réécrit façon manuel** (titre inchangé) : objectifs, prérequis ; I. faces / arêtes / sommets, les 7 solides (figure), nature des faces, méthode de comptage, exemple (pyramide à base triangulaire), prisme ou pyramide, perspective cavalière (figure légendée : face en vraie grandeur, fuyante, sommet, arête, arête cachée) ; II. assemblages : les quatre vues (figure avec flèches de regard + figure des vues), méthode pour dessiner une vue, exemple, compter par piles (vue de dessus codée) et par étages, « une vue ne suffit pas » ; III. cm³ (figure), comparer (même volume, formes différentes), pavé par couches et V = L × ℓ × h, cube de 4 cm (64 cm³), longueur / aire / volume ; IV. contenances, « Pour aller plus loin » 1 L = 1 000 cm³ (figure du dm³), boîte de 1 L ; « À retenir ». 9 figures.
- **Fiche 216 refaite** : solides (figure + tableau), assemblages (figure : un assemblage et ses quatre vues), volumes (figure du pavé), 5 erreurs classiques.
- Exemples du cours et de la fiche différents des exercices (contrôlé par `verif_138.py`).

### Exercices gardés (10)
| Id | Titre | Contenu |
|---|---|---|
| 3545 | Découverte - Reconnaître et décrire des solides | 7 solides numérotés à nommer, surface courbe ou faces planes, tableau faces / arêtes / sommets (cube, pavé, prisme, pyramide), nature des faces, 3 arêtes cachées du pavé |
| 3546 | Découverte - Compter les cubes d'un assemblage | 6 piles, vue de dessus codée à compléter, 12 cubes (par piles et par étages), 12 cm³, compléter en pavé 3 × 2 × 3 (6 cubes) |
| 3547 | Découverte - Comparer des volumes avec le centimètre cube | tour de 6, cube 2 × 2 × 2 (un cube caché), plaque 4 × 2 : volumes, rangement, « le plus haut n'est pas le plus grand », même volume / formes différentes, arête 2 cm ≠ 2 cm³ |
| 3550 | Entraînement - Dessiner les vues d'un assemblage | assemblage avec un emplacement vide : vues de dessus, de face, de droite et de gauche, 9 cubes, la vue de face (6 carrés) ne suffit pas |
| 3562 | Entraînement - Retrouver un assemblage à partir de ses vues | 3 vues données, 3 assemblages proposés (A : vue de dessus différente, C : vue de droite différente, B convient), 9 cm³, avec deux vues seulement de 9 à 12 cubes |
| 3552 | Entraînement - Calculer le volume d'un pavé droit et d'un cube | pavé 5 × 3 × 4 rempli de cubes (rangée, couche, couches), produit 5 × 3 × 4, cube de 3 cm (27 cm³), boîtes 108 et 120 cm³ (la plus haute n'est pas la plus grande) |
| 3559 | Problème - Ranger des cubes dans une boîte | boîte transparente 8 × 6 × 4, cubes de bois de 2 cm : 24 cubes, 8 cm³ chacun, 192 cm³, vérification en cubes de 1 cm, « 8 fois plus et non 2 fois », cubes de 3 cm impossibles |
| 3560 | Problème - Construire un escalier de cubes | escalier 4, 3, 2, 1 sur 2 rangées : 20 cubes (rangées, étages), 20 cm³, compléter en pavé (12), escalier de 6 marches : 42 > 40 |
| 3561 | Problème - Un cube percé de trois tunnels | cube 3 × 3 × 3, tunnels avant-arrière (3), gauche-droite (2 de plus), haut-bas (2 de plus), 20 cm³, vérification étage par étage 8 + 4 + 8 |
| 3565 | Synthèse - L'aquarium de la classe | pavé sans couvercle : 6 faces, 12 arêtes, 8 sommets, 5 plaques ; vue de dessus 50 × 30 ; 60 cubes de 10 cm, 60 L ; eau sur 30 cm : 45 L ; 9 seaux de 5 L |

Progression : 3 Découverte, 3 Entraînement, 3 Problème, 1 Synthèse. Chaque corrigé : méthode, étapes détaillées, résultat encadré, erreur fréquente ou « À retenir » ; `Solution:` courte.

### Exercices retirés (11)
3548, 3549, 3551, 3553, 3554, 3555, 3556, 3557, 3558, 3563, 3564 : les 21 exercices en ligne étaient des calculs de deux questions sur le même thème (compter des cubes en couches ou en piles), presque sans figure, aux corrigés très courts ; les solides usuels et les vues de gauche / droite n'étaient pas travaillés. Chaque capacité est reprise par un exercice gardé (détail et raison par Id dans `exercices_retires.txt`).

### Figures (34 neuves pour 36 emplacements, style des livres, `figures/figures.py`)
- Outils de la 5e 277 : perspective cavalière (40°, 0,6) avec **arêtes cachées calculées** (normales des faces), pyramide, cône (génératrices tangentes calculées), boule, prisme couché ; assemblages de cubes dessinés par ordre du peintre (fond → avant, bas → haut), faces collées non tracées ; vues calculées à partir des hauteurs des piles.
- Boîte (3559) et aquarium (3565) **transparents : arêtes visibles tracées devant** les cubes et l'eau, arêtes cachées en pointillés derrière.
- Énoncés : données en orange, aucune réponse (contrôlé : pas de vert). Corrigés : éléments comptés ou cherchés en vert (noms des solides, arêtes cachées, vues, vue de dessus codée, couche comptée, cubes ajoutés, cube caché, étages du cube percé, eau quadrillée en litres).
- Les 6 anciennes images en ligne (cours 3, 3550 × 2, 3562 × 1) sont remplacées ; 0 image en ligne conservée.
- `figures_livre.py` : 0 chevauchement texte / trait, aucune tolérance. Après la 1re passe téléphone, les figures larges ont été resserrées (≤ 650 px, texte à la taille du site).

### Contrôles
- `verif_138.py` : **417 contrôles, 0 échec** (`138_verification.log`) : 122 relations des textes recalculées en rationnels exacts (sympy, test d'erreur volontaire inclus) ; données des figures relues et recalculées indépendamment (hauteurs, vues de dessus / face / gauche / droite, étages, cube caché de B, recherche exhaustive : 9 à 12 cubes avec deux vues et une seule solution avec trois, cube percé 20 = 8 + 4 + 8, faces / arêtes / sommets des solides dessinés et leurs 3 arêtes cachées) ; réponses des solutions ; structure (10 + 11 = 21 Id, questions énoncé = corrigé = solution, rubriques, images appelées = déclarées, figures d'énoncé sans vert, exemples du cours ≠ exercices, pas de « brevet »).
- `verifier_notion.py --navigateur` : **OK, 0 problème** (`138_validation.log`). `controle_apercu.mjs` : « Aucun problème détecté », téléphone et ordinateur (`138_captures.log`, captures dans `captures_refonte/`).
- Captures téléphone regardées en deux passes groupées : cours entier, fiche, exercices 3545, 3546, 3562, 3559, 3565. Corrigé après la 1re passe : figures larges resserrées (texte trop petit), en-têtes du tableau de 3545 raccourcis, unités collées aux nombres (espaces insécables, plus de « L » seul en début de ligne).

### Pour l'orchestrateur
- Après `publier_lot.ps1 6e 138`, lancer `retirer_exercices.py` (11 Id).
- Notion 146 : voir la remarque sur le découpage (reconnaissance des solides ici, patrons là-bas).
- Incident corrigé pendant le travail : un remplacement automatique (espaces insécables) avait effacé les unités ; elles ont été rétablies à l'identique à partir de l'aperçu généré juste avant, contrôle ligne à ligne = 0 différence, puis `verif_138.py` relancé.
- Les fichiers de l'ancienne session (scripts `donnees_*.py`, `refonte_lot.py`, `captures/`, journaux, `PREUVES_FINALES.json`…) concernent l'ancienne version : laissés en place, non utilisés.

---

## Historique : 31 octobre 2026 (autre session)
Prêt le 31/10, importé le 01/11 : 21 exercices de deux questions (comptage de cubes), 5 figures. Rapport complet dans `sauvegardes/avant_refonte_20261109/RAPPORT.md`.

## Reprise des schémas — 17/11 9 h 53
Reprise des schémas question par question : 1 schéma ajouté dans les étapes (3559 Q5, un cube de bois de 2 cm découpé en 8 petits cubes, vue éclatée). Le cours et les autres questions visuelles avaient déjà leurs schémas. Contrôles : notion OK, aperçu OK, verif 417/417 ; pédagogie toujours sous les seuils (cours 9 749 car., corrigé moyen 2 600 car.), comme avant : à revoir. Mis en ligne (sauvegarde avant_import_20261117-095259.json).

## Reprise des schémas — 17/11 22 h 46
115 calculs refaits, aucun faux ; 1 erreur fréquente ajoutée (3562) ; « 1 cube de bois = 8 cm³ » réécrit en mots ; figure 3545 : étiquettes « cylindre » et « prisme droit » écartées ; verif mis à jour

## 01/12 — Transition texte → images (6e 10/26), en ligne à 12 h 52

- Corrigés des 10 exercices réécrits en entier (transition_138.py, ETAPES) : méthode, étape, résultat et erreur fréquente à chacune des 50 questions ; 108 relations relues par le verif d'origine ; aucune figure d'énoncé modifiée.
- 20 figures nouvelles : 18 dans les corrigés (sommets du pavé, arêtes cachées, étages des assemblages, volumes comparés, cube de 2 cm, vues de dessus codées, vue de face qui cache des cubes, deux boîtes à la même échelle, cubes de bois, 8 = 3 + 3 + 2, étages de l'escalier, escalier de 6 marches, tunnels du cube percé, étages du cube percé, vue de dessus et eau de l'aquarium, seaux), 2 dans le cours (face, arête, sommet ; étages).
- Toutes les figures recompilées avec la règle de lisibilité (traits trop pâles renforcés).
- Cours réécrit (9 749 → 5 156 car. lus, 11 figures) ; fiche inchangée (1 947 car., 3 images).
- Mesures : 0,64 image/question, 238 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_138.py = verif_138_origine.py (405) + verif_transition_138.py (261) ; aucun exercice retiré.
