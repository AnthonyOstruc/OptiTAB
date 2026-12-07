# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Construire avec règle, équerre et compas » (CE2, notion 365).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (équerre posée sur un point d'un segment ; segment et droite ; segments à l'échelle avec
leur milieu codé ; cercles, rayon, diamètre, points dedans ou dehors ; quadrillages : déplacements comptés, modèle
et copie ; rectangle construit et cercle de centre un sommet).
Vérifications : verif_quiz.py (coordonnées : coin de l'équerre au point, bords perpendiculaires ; milieux à égale
distance ; distances au centre comparées au rayon ; déplacements recomptés carreau par carreau ; sommet mal placé
de la copie retrouvé ; rectangle aux angles droits et cercle passant par le sommet).
Parties = sections I à V du cours (cours_*.txt) ; quiz _P[0:3] et _P[3:5].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Les instruments",
    "Segment, droite et milieu",
    "Le cercle au compas",
    "Construire des figures",
    "Reproduire sur quadrillage",
]

_CHAPITRE = {
    "notion": 365,
    "titre": "Construire avec règle, équerre et compas",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : instruments, milieu et cercle
    {
        "id": "u1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le bon instrument",
        "partie": _P[0],
        "enonce": r"On veut construire un angle droit en un point d'un segment. Que fait-on ?",
        "choix": ["On pose le coin de l'équerre sur le point, un bord le long du segment.",
                  "On plante la pointe sèche du compas sur le point.",
                  "On trace à main levée un trait bien droit.",
                  "On pose le zéro de la règle sur le point."],
        "bonne": 0,
        "explication": r"""1. **Le bon instrument** : l'équerre construit et vérifie les angles droits (figure).
2. **La position** : son coin sur le point, un bord le long du segment déjà tracé.
3. **Tracer** : on trace le long de l'autre bord : l'angle obtenu est droit.

::: resultat
On pose le coin de l'équerre sur le point, un bord le long du segment.
:::

::: attention Erreur fréquente
Prendre la règle ou le compas : la règle trace des traits droits et mesure, le compas trace des cercles ; ni l'un ni l'autre ne donne un angle droit.
:::""",
        "figure_corrige": "u1_corrige",
    },
    {
        "id": "u2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Segment ou droite",
        "partie": _P[1],
        "enonce": r"On peut mesurer le segment $[EF]$, mais pas la droite $(d)$.",
        "figure": "u2_enonce",
        "reponse": True,
        "explication": r"""1. **Le segment** : $[EF]$ s'arrête à ses deux extrémités, E et F : on peut le mesurer (figure).
2. **La droite** : $(d)$ continue des deux côtés, sans fin : on ne peut pas la mesurer.
3. **Conclure** : l'affirmation est juste.

::: resultat
Vrai : on mesure le segment $[EF]$, pas la droite $(d)$.
:::

::: attention Erreur fréquente
Croire que la droite s'arrête au bout du trait dessiné : on ne voit qu'un morceau d'une droite.
:::""",
        "figure_corrige": "u2_corrige",
    },
    {
        "id": "u3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Placer le milieu",
        "partie": _P[1],
        "enonce": r"Pour placer le milieu de chaque segment, à quelle distance d'une extrémité faut-il le mettre ?",
        "gauche": [r"$[GH]$ de $12$ cm", r"$[JK]$ de $16$ cm", r"$[LN]$ de $14$ cm", r"$[RS]$ de $18$ cm"],
        "droite": [r"$6$ cm", r"$8$ cm", r"$7$ cm", r"$9$ cm"],
        "explication": r"""1. **Le milieu** : il est sur le segment, à la même distance des deux extrémités (figure).
2. **Partager en deux** : $6 + 6 = 12$ ; $8 + 8 = 16$ ; $7 + 7 = 14$ ; $9 + 9 = 18$.
3. **Placer** : on pose le zéro de la règle sur une extrémité et l'on marque le milieu à cette moitié.

::: resultat
$[GH]$ : $6$ cm ; $[JK]$ : $8$ cm ; $[LN]$ : $7$ cm ; $[RS]$ : $9$ cm.
:::

::: attention Erreur fréquente
Placer le milieu à vue d'œil, ou à la longueur entière : on contrôle que les deux moitiés sont égales.
:::""",
        "figure_corrige": "u3_corrige",
    },
    {
        "id": "u4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "L'ouverture du compas",
        "partie": _P[2],
        "enonce": r"Pour tracer un cercle de diamètre $14$ cm, on écarte le compas de $14$ cm.",
        "reponse": False,
        "explication": r"""1. **L'ouverture** : l'écart entre la pointe sèche et la mine est le rayon du cercle (figure).
2. **Le rayon** : un diamètre vaut deux rayons et $7 + 7 = 14$ : le rayon mesure $7$ cm.
3. **Conclure** : on écarte le compas de $7$ cm, pas de $14$ cm.

::: resultat
Faux : on écarte le compas de $7$ cm.
:::

::: attention Erreur fréquente
Écarter le compas du diamètre : le cercle obtenu serait deux fois trop grand.
:::""",
        "figure_corrige": "u4_corrige",
    },
    {
        "id": "u5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Dans le cercle ou dehors",
        "partie": _P[2],
        "enonce": r"Le cercle de centre T a un rayon de $6$ cm. Le point W est sur le cercle, le point Y est à $4$ cm de T et le point Z à $9$ cm de T. Cocher les affirmations justes.",
        "choix": [r"Le segment $[TW]$ mesure $6$ cm.", "Le point Y est à l'intérieur du cercle.", "Le point Z est à l'extérieur du cercle.",
                  r"Un diamètre de ce cercle mesure $6$ cm.", r"Pour tracer ce cercle, on écarte le compas de $12$ cm."],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Sur le cercle** : tous ses points sont à $6$ cm du centre, donc $[TW]$ mesure $6$ cm (figure).
2. **Dedans ou dehors** : $4 < 6$, Y est à l'intérieur ; $9 > 6$, Z est à l'extérieur.
3. **Le diamètre** : il vaut deux rayons, $6 + 6 = 12$ cm ; l'ouverture du compas est le rayon, $6$ cm.

::: resultat
Justes : $[TW]$ mesure $6$ cm, Y est à l'intérieur du cercle et Z à l'extérieur.
:::

::: attention Erreur fréquente
Échanger rayon et diamètre : le diamètre mesure $12$ cm, et c'est le rayon, $6$ cm, qui règle le compas.
:::""",
        "figure_corrige": "u5_corrige",
    },
    # ================================================================ quiz 2 : construire et reproduire
    {
        "id": "v1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "L'équerre bien placée",
        "partie": _P[3],
        "enonce": r"L'équerre est bien placée pour construire un angle droit en K, sur le segment $[KL]$.",
        "figure": "v1_enonce",
        "reponse": True,
        "explication": r"""1. **Le coin** : le coin droit de l'équerre est sur le point K (figure).
2. **Le bord** : un bord de l'équerre suit le segment $[KL]$.
3. **Conclure** : en traçant le long de l'autre bord, on obtient un angle droit en K.

::: resultat
Vrai : l'équerre est bien placée.
:::

::: attention Erreur fréquente
Poser le coin de l'équerre ailleurs que sur le point : l'angle droit ne serait pas en K.
:::""",
        "figure_corrige": "v1_corrige",
    },
    {
        "id": "v2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Compter les carreaux",
        "partie": _P[4],
        "enonce": r"Sur le quadrillage, quels déplacements mènent du point S au point T ?",
        "figure": "v2_enonce",
        "choix": [r"$3$ carreaux vers la droite, puis $2$ vers le haut", r"$2$ carreaux vers la droite, puis $3$ vers le haut",
                  r"$3$ carreaux vers la droite, puis $2$ vers le bas", r"$5$ carreaux vers la droite"],
        "bonne": 0,
        "explication": r"""1. **Vers la droite** : de S, on compte les carreaux jusqu'à la colonne de T : $3$ (figure).
2. **Vers le haut** : on compte ensuite les carreaux jusqu'à la ligne de T : $2$.
3. **Conclure** : $3$ carreaux vers la droite, puis $2$ vers le haut.

::: resultat
$3$ carreaux vers la droite, puis $2$ vers le haut.
:::

::: attention Erreur fréquente
Échanger les deux nombres, ou compter les carreaux le long du trait penché : on compte d'abord en ligne, puis en colonne.
:::""",
        "figure_corrige": "v2_corrige",
    },
    {
        "id": "v3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Construire un rectangle",
        "partie": _P[3],
        "enonce": r"On construit le rectangle UVWX de $9$ cm sur $4$ cm. Ranger les étapes dans l'ordre.",
        "etapes": [r"Tracer le segment $[UV]$ de $9$ cm à la règle.",
                   r"Construire un angle droit en $U$ et un autre en $V$ avec l'équerre.",
                   r"Reporter $4$ cm sur chaque trait, du même côté : $X$ et $W$ sont placés.",
                   r"Relier $W$ et $X$, puis contrôler les longueurs et les angles."],
        "explication": r"""1. **La longueur** : on trace d'abord $[UV]$ de $9$ cm (figure).
2. **Les angles droits** : on construit un angle droit à chaque extrémité, puis l'on reporte la largeur, $4$ cm, du même côté.
3. **Fermer et contrôler** : on relie $W$ et $X$, on vérifie les quatre angles et les longueurs, puis on code.

::: resultat
Tracer $[UV]$, construire les angles droits en $U$ et en $V$, reporter $4$ cm, relier et contrôler.
:::

::: attention Erreur fréquente
Reporter la largeur d'un côté en $U$ et de l'autre côté en $V$ : la figure ne se ferme plus en rectangle.
:::""",
        "figure_corrige": "v3_corrige",
    },
    {
        "id": "v4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Contrôler une copie",
        "partie": _P[4],
        "enonce": r"Lina a reproduit le modèle de gauche. Sa copie, à droite, est juste.",
        "figure": "v4_enonce",
        "reponse": False,
        "explication": r"""1. **Le modèle** : du premier sommet, $4$ carreaux à droite et $1$ vers le haut ; puis $1$ à gauche et $3$ vers le haut ; puis $2$ à gauche et $1$ vers le bas (figure).
2. **La copie** : après $1$ carreau à gauche, Lina n'est montée que de $2$ carreaux au lieu de $3$.
3. **Conclure** : un sommet est mal placé, la copie n'est pas juste.

::: resultat
Faux : le troisième sommet de la copie est un carreau trop bas.
:::

::: attention Erreur fréquente
Juger la copie à l'œil : on recompte les carreaux d'un sommet au suivant.
:::""",
        "figure_corrige": "v4_corrige",
    },
    {
        "id": "v5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Un cercle sur un rectangle",
        "partie": _P[3],
        "enonce": r"On a construit le rectangle UVWX de $9$ cm sur $4$ cm, avec $[UV]$ de $9$ cm. On trace le cercle de centre U qui passe par X. Quelle est la longueur d'un diamètre de ce cercle ?",
        "figure": "v5_enonce",
        "nature": "nombre",
        "reponses": ["8"],
        "acceptees": ["8"],
        "refusees": ["4", "18"],
        "unite": "cm",
        "placeholder": "nombre",
        "explication": r"""1. **Le rayon** : le cercle a pour centre U et passe par X : son rayon est la longueur UX (figure).
2. **La largeur** : $[UX]$ est un petit côté du rectangle : il mesure $4$ cm.
3. **Le diamètre** : il vaut deux rayons : $4 + 4 = 8$ cm.

::: resultat
$8$ cm.
:::

::: attention Erreur fréquente
Répondre $4$ cm, le rayon, ou prendre la longueur du rectangle pour le rayon.
:::""",
        "figure_corrige": "v5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Instruments, milieu et cercle",
        "intro": "Choisir le bon instrument, distinguer segment et droite, placer un milieu et tracer un cercle.",
        "duree": 8,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("u1", "u2", "u3", "u4", "u5")],
    },
    {
        "titre": "Construire et reproduire",
        "intro": "Construire un angle droit, un rectangle, et reproduire une figure en comptant les carreaux.",
        "duree": 8,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("v1", "v2", "v3", "v4", "v5")],
    },
]}
