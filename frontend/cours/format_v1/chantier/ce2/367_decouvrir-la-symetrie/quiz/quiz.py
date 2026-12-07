# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Découvrir la symétrie » (CE2, notion 367).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (figures et plis à tester ; lettre H ; figures à 0, 1, 2 ou 3 axes ; losange et ses
quatre traits ; quadrillages avec un axe vertical ou horizontal, points et symétriques, carreaux comptés).
Vérifications : verif_quiz.py (chaque pli testé par le calcul : la figure repliée retombe-t-elle sur elle-même ? ;
nombre d'axes recherché dans toutes les directions ; symétriques recalculés nœud par nœud ; erreurs des élèves
retrouvées).
Parties = sections I à III du cours (cours_*.txt) ; quiz _P[0:1] et _P[1:3].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "L’axe de symétrie",
    "Compléter une figure sur quadrillage",
    "Vérifier et corriger",
]

_CHAPITRE = {
    "notion": 367,
    "titre": "Découvrir la symétrie",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : l'axe de symétrie
    {
        "id": "y1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Reconnaître un axe",
        "partie": _P[0],
        "enonce": r"Sur quelle figure le trait en pointillés est-il un axe de symétrie ?",
        "figure": "y1_enonce",
        "choix": ["La figure K", "La figure L", "La figure M", "La figure N"],
        "bonne": 0,
        "explication": r"""1. **Plier en pensée** : on replie chaque figure le long du trait en pointillés (figure).
2. **K** : la flèche repliée retombe exactement sur l'autre moitié : le trait est un axe.
3. **L, M et N** : la partie repliée dépasse (en orange) : le trait n'est pas un axe.

::: resultat
La figure K.
:::

::: attention Erreur fréquente
Choisir un trait parce qu'il coupe la figure au milieu : il faut que les deux moitiés se recouvrent.
:::""",
        "figure_corrige": "y1_corrige",
    },
    {
        "id": "y2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Les axes d'une lettre",
        "partie": _P[0],
        "enonce": r"La lettre H dessinée ici a deux axes de symétrie.",
        "figure": "y2_enonce",
        "reponse": True,
        "explication": r"""1. **Le pli vertical** : la jambe de gauche recouvre celle de droite (figure).
2. **Le pli horizontal** : la barre est au milieu de la hauteur : le haut recouvre le bas.
3. **Les autres plis** : aucun autre ne fait recouvrir les deux moitiés : il y a deux axes.

::: resultat
Vrai : un axe vertical et un axe horizontal.
:::

::: attention Erreur fréquente
S'arrêter au premier axe trouvé : on teste chaque pli, un par un.
:::""",
        "figure_corrige": "y2_corrige",
    },
    {
        "id": "y3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Compter les axes",
        "partie": _P[0],
        "enonce": r"Associer chaque figure au nombre de ses axes de symétrie.",
        "figure": "y3_enonce",
        "gauche": ["La figure K", "La figure L", "La figure M", "La figure N"],
        "droite": ["trois axes", "deux axes", "un axe", "aucun axe"],
        "explication": r"""1. **K, le triangle aux trois côtés égaux** : un pli par chaque sommet marche : trois axes (figure).
2. **L, l'hexagone allongé** : le pli vertical et le pli horizontal marchent : deux axes ; **M, le cerf-volant** : seul le pli vertical marche.
3. **N, le parallélogramme** : aucun pli ne fait recouvrir les deux moitiés : aucun axe.

::: resultat
K : trois axes ; L : deux axes ; M : un axe ; N : aucun axe.
:::

::: attention Erreur fréquente
Croire que toute figure a au moins un axe : le parallélogramme n'en a aucun.
:::""",
        "figure_corrige": "y3_corrige",
    },
    {
        "id": "y4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Deux parties pareilles",
        "partie": _P[0],
        "enonce": r"Le trait en pointillés partage le parallélogramme en deux parties de même forme : c'est donc un axe de symétrie.",
        "figure": "y4_enonce",
        "reponse": False,
        "explication": r"""1. **Les deux parties** : elles ont bien la même forme, mais l'une est retournée par rapport à l'autre (figure).
2. **Plier** : la partie repliée (en orange) ne retombe pas sur l'autre : des coins dépassent.
3. **Conclure** : le trait n'est pas un axe ; ce parallélogramme n'a aucun axe de symétrie.

::: resultat
Faux : en pliant, les deux parties ne se recouvrent pas.
:::

::: attention Erreur fréquente
Confondre « deux parties de même forme » et « deux moitiés qui se recouvrent en pliant ».
:::""",
        "figure_corrige": "y4_corrige",
    },
    {
        "id": "y5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Les axes du losange",
        "partie": _P[0],
        "enonce": r"Quatre traits numérotés passent par le centre de ce losange. Cocher les traits qui sont des axes de symétrie.",
        "figure": "y5_enonce",
        "choix": ["Le trait 1", "Le trait 2", "Le trait 3", "Le trait 4", "Aucun des quatre traits"],
        "bonnes": [1, 2],
        "explication": r"""1. **Les diagonales** : les traits 2 et 3 relient deux sommets opposés ; pliés, les deux moitiés se recouvrent (figure).
2. **Les autres traits** : les traits 1 et 4 passent par le milieu de deux côtés ; pliés, les coins ne se recouvrent pas.
3. **Conclure** : le losange a deux axes, ses diagonales.

::: resultat
Justes : le trait 2 et le trait 3.
:::

::: attention Erreur fréquente
Penser que les plis par le milieu des côtés marchent comme pour un rectangle : pour le losange, ce sont les diagonales.
:::""",
        "figure_corrige": "y5_corrige",
    },
    # ================================================================ quiz 2 : compléter, vérifier et corriger
    {
        "id": "z1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Un point et son symétrique",
        "partie": _P[1],
        "enonce": r"Le point G’ est le symétrique du point G par rapport à l'axe.",
        "figure": "z1_enonce",
        "reponse": True,
        "explication": r"""1. **Le côté** : G est à gauche de l'axe, G’ à droite (figure).
2. **La ligne** : G et G’ sont sur la même ligne du quadrillage.
3. **La distance** : $4$ carreaux de chaque côté de l'axe : G’ est bien le symétrique de G.

::: resultat
Vrai : même ligne, même distance, de part et d'autre de l'axe.
:::

::: attention Erreur fréquente
Compter les traits au lieu des carreaux : on compte les carreaux entre le point et l'axe.
:::""",
        "figure_corrige": "z1_corrige",
    },
    {
        "id": "z2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Avec un axe horizontal",
        "partie": _P[1],
        "enonce": r"L'axe est horizontal. Où faut-il placer le symétrique du point J ?",
        "figure": "z2_enonce",
        "choix": [r"$3$ carreaux sous l'axe, dans la même colonne", r"$3$ carreaux sous l'axe, une colonne plus à droite",
                  r"$4$ carreaux sous l'axe, dans la même colonne", r"$2$ carreaux sous l'axe, dans la même colonne"],
        "bonne": 0,
        "explication": r"""1. **La colonne** : avec un axe horizontal, le symétrique reste dans la même colonne (figure).
2. **La distance** : J est à $3$ carreaux au-dessus de l'axe.
3. **Reporter** : on compte $3$ carreaux sous l'axe et l'on place J’.

::: resultat
$3$ carreaux sous l'axe, dans la même colonne.
:::

::: attention Erreur fréquente
Compter les traits, ce qui donne un carreau de trop, ou changer de colonne en reportant.
:::""",
        "figure_corrige": "z2_corrige",
    },
    {
        "id": "z3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Compléter un triangle",
        "partie": _P[1],
        "enonce": r"On complète le triangle GHI par symétrie par rapport à l'axe vertical. Ranger les étapes dans l'ordre.",
        "figure": "z3_enonce",
        "etapes": ["Compter les carreaux entre le point G et l'axe.",
                   "Compter autant de carreaux de l'autre côté de l'axe, sur la même ligne, et placer G’.",
                   "Placer de la même façon H’ et I’.",
                   "Relier G’, H’ et I’ dans le même ordre que G, H et I."],
        "explication": r"""1. **Un premier sommet** : on compte les carreaux entre G et l'axe, puis autant de l'autre côté, sur la même ligne (figure).
2. **Les autres sommets** : on place H’ et I’ de la même façon.
3. **Relier** : on relie G’, H’ et I’ dans le même ordre que sur la figure de départ.

::: resultat
Compter, reporter G’, placer H’ et I’, puis relier dans le même ordre.
:::

::: attention Erreur fréquente
Relier les points avant de les avoir tous placés, ou dans un autre ordre : on dessine alors une autre figure.
:::""",
        "figure_corrige": "z3_corrige",
    },
    {
        "id": "z4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Contrôler un symétrique",
        "partie": _P[2],
        "enonce": r"Malik a placé le symétrique du point N par rapport à l'axe : c'est le point marqué d'une croix. Son point est juste.",
        "figure": "z4_enonce",
        "reponse": False,
        "explication": r"""1. **Le côté et la ligne** : la croix est de l'autre côté de l'axe, sur la même ligne : c'est bon (figure).
2. **La distance** : N est à $2$ carreaux de l'axe, mais la croix est à $3$ carreaux.
3. **Conclure** : Malik a compté un carreau de trop ; le bon point est un carreau plus près de l'axe.

::: resultat
Faux : le point de Malik est un carreau trop loin de l'axe.
:::

::: attention Erreur fréquente
Ne contrôler que le côté et la ligne : on vérifie aussi la distance, en carreaux.
:::""",
        "figure_corrige": "z4_corrige",
    },
    {
        "id": "z5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Corriger un point",
        "partie": _P[2],
        "enonce": r"Le point T est à $5$ carreaux à gauche de l'axe. Zoé a placé son symétrique sur la même ligne, à $3$ carreaux à droite de l'axe. De combien de carreaux doit-elle déplacer son point vers la droite ?",
        "figure": "z5_enonce",
        "nature": "nombre",
        "reponses": ["2"],
        "acceptees": ["2"],
        "refusees": ["5", "8"],
        "unite": "carreaux",
        "placeholder": "nombre",
        "explication": r"""1. **La bonne place** : le symétrique de T est à $5$ carreaux à droite de l'axe, sur la même ligne (figure).
2. **Le point de Zoé** : il est à $3$ carreaux de l'axe seulement.
3. **Le déplacement** : il manque $5 - 3 = 2$ carreaux : elle le déplace de $2$ carreaux vers la droite.

::: resultat
$2$ carreaux.
:::

::: attention Erreur fréquente
Répondre $5$, la distance de T à l'axe, au lieu de l'écart entre le point de Zoé et la bonne place.
:::""",
        "figure_corrige": "z5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "L’axe de symétrie",
        "intro": "Reconnaître un axe en pliant, compter les axes d'une figure, déjouer les faux axes.",
        "duree": 8,
        "parties": _P[0:1],
        "questions": [_Q[i] for i in ("y1", "y2", "y3", "y4", "y5")],
    },
    {
        "titre": "Compléter et corriger sur quadrillage",
        "intro": "Placer le symétrique d'un point, compléter une figure, contrôler et corriger un point mal placé.",
        "duree": 8,
        "parties": _P[1:3],
        "questions": [_Q[i] for i in ("z1", "z2", "z3", "z4", "z5")],
    },
]}
