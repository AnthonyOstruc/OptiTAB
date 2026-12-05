# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Médiatrice et équidistance » (6e, notion 144).

Format : format_v1/QUIZ.md ; de la 6e au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours (consignes
des 03 et 04/12), puis l'épreuve de synthèse (exercice.py).
Figures : figures/figures.py (segments à l'échelle, médiatrices et codages calculés, arcs de compas, cercles,
triangle isocèle, demi-plans de part et d'autre d'une médiatrice).
Vérifications : verif_quiz.py (codages relus sur les coordonnées, milieux et angles droits remesurés, arcs qui se
coupent ou non selon l'écartement, distances recalculées, étapes exécutées dans tous les ordres, appariements uniques).
Parties = sections I à V du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:5].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_144", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 144,
    "titre": "Médiatrice et équidistance",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : la médiatrice et sa construction
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Reconnaître la médiatrice",
        "partie": _P[0],
        "enonce": r"Les trois droites de la figure coupent le segment $[XY]$. Laquelle est la médiatrice de $[XY]$ ?",
        "figure": "a1_enonce",
        "choix": [r"$(d_1)$", r"$(d_2)$", r"$(d_3)$", r"Aucune des trois"],
        "bonne": 2,
        "explication": r"""1. **La définition** : la médiatrice de $[XY]$ est perpendiculaire à $[XY]$ **et** passe par son milieu ; il faut lire les deux codages (figure).
2. **Lire les codages** : $(d_1)$ a un angle droit codé, mais elle coupe $[XY]$ loin du milieu ; $(d_2)$ passe par le milieu, codé par les petits traits, mais elle n'est pas perpendiculaire à $[XY]$.
3. **Conclure** : seule $(d_3)$ porte les deux codages, l'angle droit et le milieu.

::: resultat
La médiatrice de $[XY]$ est la droite $(d_3)$.
:::

::: attention Erreur fréquente
Choisir $(d_1)$ parce qu'elle est perpendiculaire : un angle droit sans le milieu ne suffit pas.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Perpendiculaire ou médiatrice ?",
        "partie": _P[0],
        "enonce": r"Sur la figure, la droite $(d)$ est perpendiculaire à $[LM]$ et la coupe en $K$, avec $LK = 2{,}6\ \text{cm}$ et $KM = 3{,}1\ \text{cm}$. La droite $(d)$ est la médiatrice de $[LM]$.",
        "figure": "a2_enonce",
        "reponse": False,
        "explication": r"""1. **Ce qu'il faut** : une droite perpendiculaire à $[LM]$ **qui passe par son milieu** (figure).
2. **Le point $K$** : $LK = 2{,}6\ \text{cm}$ et $KM = 3{,}1\ \text{cm}$ ; ces longueurs ne sont pas égales, donc $K$ n'est pas le milieu de $[LM]$.
3. **Le vrai milieu** : $LM = 2{,}6 + 3{,}1 = 5{,}7$ ; le milieu est à $5{,}7 \div 2 = 2{,}85\ \text{cm}$ de $L$, et la médiatrice passe par ce point, pas par $K$.

::: resultat
Faux : $(d)$ est perpendiculaire à $[LM]$, mais elle ne passe pas par son milieu.
:::

::: attention Erreur fréquente
Se contenter de l'angle droit : une perpendiculaire à $[LM]$ n'est la médiatrice que si elle passe par le milieu.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Retrouver la longueur du segment",
        "partie": _P[0],
        "enonce": r"Sur la figure, la droite $(d)$ est la médiatrice de $[FG]$ ; elle coupe $[FG]$ en $I$, et $IG = 4{,}7\ \text{cm}$. Combien mesure $FG$ ?",
        "figure": "a3_enonce",
        "nature": "nombre",
        "reponses": ["9,4"],
        "acceptees": ["9,4"],
        "refusees": ["4,7", "2,35", "8,14"],
        "placeholder": "longueur",
        "unite": "cm",
        "explication": r"""1. **La médiatrice passe par le milieu** : $I$ est donc le milieu de $[FG]$, et $FI = IG = 4{,}7\ \text{cm}$ (figure).
2. **Calculer** : $FG = FI + IG = 4{,}7 + 4{,}7 = 9{,}4$.
3. **Contrôler** : $9{,}4 \div 2 = 4{,}7$ ; on retrouve bien $IG$.

::: resultat
$FG = 9{,}4\ \text{cm}$.
:::

::: attention Erreur fréquente
Répondre $4{,}7\ \text{cm}$ : c'est la longueur d'une moitié du segment, pas celle du segment entier.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "La construction au compas",
        "partie": _P[1],
        "enonce": r"Remettre dans l'ordre les étapes de la construction au compas de la médiatrice du segment $[ST]$.",
        "etapes": [
            r"Régler le compas sur un écartement plus grand que la moitié de $ST.$",
            r"Tracer deux arcs de centre $S$, de part et d'autre de $[ST].$",
            r"Sans changer l'écartement, tracer deux arcs de centre $T$ qui coupent les premiers arcs en $H$ et en $K.$",
            r"Tracer la droite $(HK).$",
            r"Coder l'angle droit et le milieu de $[ST].$",
        ],
        "explication": r"""1. **Le réglage d'abord** : on choisit un écartement plus grand que la moitié de $ST$, sinon les arcs ne se couperaient pas (figure).
2. **Les arcs** : des arcs de centre $S$ des deux côtés de $[ST]$, puis, avec le même écartement, des arcs de centre $T$ qui coupent les premiers en $H$ et en $K$.
3. **La droite, puis le codage** : la droite $(HK)$ est la médiatrice ; une fois tracée, on code l'angle droit et le milieu, là où elle coupe $[ST]$.

::: resultat
Régler le compas, arcs de centre $S$, arcs de centre $T$ sans changer l'écartement, droite $(HK)$, codage.
:::

::: attention Erreur fréquente
Changer d'écartement entre les arcs de centre $S$ et ceux de centre $T$ : les points obtenus ne sont plus sur la médiatrice.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Choisir l'écartement",
        "partie": _P[1],
        "enonce": r"On veut construire au compas la médiatrice du segment $[NP]$ de $6{,}6\ \text{cm}$ (figure). Cocher les écartements qui conviennent.",
        "figure": "a5_enonce",
        "choix": [r"$2{,}9\ \text{cm}$", r"$3{,}3\ \text{cm}$", r"$3{,}9\ \text{cm}$", r"$5{,}1\ \text{cm}$", r"$7{,}3\ \text{cm}$"],
        "bonnes": [2, 3, 4],
        "explication": r"""1. **La règle** : l'écartement doit être plus grand que la moitié du segment ; alors les arcs de centres $N$ et $P$ se coupent en deux points (figure).
2. **La moitié** : $6{,}6 \div 2 = 3{,}3$ ; il faut strictement plus de $3{,}3\ \text{cm}$.
3. **Trier** : $3{,}9$, $5{,}1$ et $7{,}3$ sont plus grands que $3{,}3$ ; avec $2{,}9\ \text{cm}$, les arcs ne se rencontrent pas ; avec $3{,}3\ \text{cm}$ exactement, ils se touchent en un seul point, le milieu, et un point ne suffit pas pour tracer une droite.

::: resultat
Justes : $3{,}9\ \text{cm}$ ; $5{,}1\ \text{cm}$ ; $7{,}3\ \text{cm}$.
:::

::: attention Erreur fréquente
Écarter $7{,}3\ \text{cm}$ parce qu'il dépasse la longueur du segment : un grand écartement convient aussi, les arcs se coupent simplement plus loin.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : équidistance, triangle isocèle, problèmes
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Un point de la médiatrice",
        "partie": _P[2],
        "enonce": r"Lequel de ces points est sur la médiatrice du segment $[EG]$ ?",
        "choix": [r"Le point $R$, avec $RE = 4{,}1\ \text{cm}$ et $RG = 4{,}1\ \text{cm}$",
                  r"Le point $T$, avec $TE = 3{,}9\ \text{cm}$ et $TG = 4{,}1\ \text{cm}$",
                  r"Le point $W$, avec $WE = 2{,}3\ \text{cm}$ et $WG = 3{,}2\ \text{cm}$",
                  r"Aucun de ces points"],
        "bonne": 0,
        "explication": r"""1. **La propriété** : un point est sur la médiatrice de $[EG]$ si et seulement s'il est à égale distance de $E$ et de $G$ (figure).
2. **Comparer les deux distances** : pour $R$, $4{,}1 = 4{,}1$ ; pour $T$, $3{,}9 \neq 4{,}1$ ; pour $W$, $2{,}3 \neq 3{,}2$.
3. **Conclure** : seul $R$ est à égale distance de $E$ et de $G$.

::: resultat
Le point $R$ est sur la médiatrice de $[EG]$.
:::

::: attention Erreur fréquente
Choisir $W$ parce que $2{,}3$ et $3{,}2$ s'écrivent avec les mêmes chiffres : ce ne sont pas les mêmes longueurs.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le sommet principal",
        "partie": _P[3],
        "enonce": r"Le triangle $JLN$ de la figure est isocèle en $J$. Le point $J$ est sur la médiatrice de $[LN]$.",
        "figure": "b2_enonce",
        "reponse": True,
        "explication": r"""1. **Le codage** : les petits traits montrent que $JL = JN$ ; le triangle est isocèle en $J$, de base $[LN]$ (figure).
2. **La propriété** : un point à égale distance de $L$ et de $N$ est sur la médiatrice de $[LN]$.
3. **Conclure** : $J$ est sur la médiatrice de $[LN]$ ; cette droite passe par $J$ et par le milieu de la base.

::: resultat
Vrai : le sommet principal $J$ est sur la médiatrice de la base $[LN]$.
:::

::: attention Erreur fréquente
Chercher $J$ sur la médiatrice de $[JL]$ ou de $[JN]$ : il s'agit de la médiatrice de la base $[LN]$, le côté opposé au sommet principal.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Les côtés égaux d'un triangle isocèle",
        "partie": _P[3],
        "enonce": r"Le point $Y$ est sur la médiatrice de $[HW]$, et $HW = 4{,}8\ \text{cm}$ (figure). Le périmètre du triangle $YHW$ est $17{,}6\ \text{cm}$. Combien mesure $YH$ ?",
        "figure": "b3_enonce",
        "nature": "nombre",
        "reponses": ["6,4"],
        "acceptees": ["6,4"],
        "refusees": ["8,8", "12,8", "4,8"],
        "placeholder": "longueur",
        "unite": "cm",
        "explication": r"""1. **Les côtés égaux** : $Y$ est sur la médiatrice de $[HW]$, donc $YH = YW$ ; le triangle $YHW$ est isocèle en $Y$ (figure).
2. **Ce qui reste pour les deux côtés égaux** : $17{,}6 - 4{,}8 = 12{,}8$.
3. **Partager en deux** : $12{,}8 \div 2 = 6{,}4$ ; contrôle : $6{,}4 + 6{,}4 + 4{,}8 = 17{,}6$.

::: resultat
$YH = 6{,}4\ \text{cm}$.
:::

::: attention Erreur fréquente
Diviser directement le périmètre par $2$ ($17{,}6 \div 2 = 8{,}8$) : il faut d'abord enlever la base $[HW]$.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Traduire une condition",
        "partie": _P[4],
        "enonce": r"Associer chaque condition sur un point $M$ à l'endroit où se trouve ce point.",
        "gauche": [
            r"$M$ est à égale distance de $C$ et de $F$",
            r"$M$ est à $2{,}9\ \text{cm}$ de $C$",
            r"$M$ est sur la berge rectiligne $(c)$",
            r"$M$ est sur $[CF]$, à égale distance de $C$ et de $F$",
        ],
        "droite": [r"sur la médiatrice de $[CF]$", r"sur le cercle de centre $C$ et de rayon $2{,}9\ \text{cm}$",
                   r"sur la droite $(c)$", r"au milieu de $[CF]$"],
        "explication": r"""1. **Traduire chaque condition** : « à égale distance de $C$ et de $F$ » : sur la médiatrice de $[CF]$ ; « à $2{,}9\ \text{cm}$ de $C$ » : sur le cercle de centre $C$ et de rayon $2{,}9\ \text{cm}$ (figure).
2. **La berge** : « sur la berge rectiligne $(c)$ » : le point est sur la droite $(c)$.
3. **Deux conditions à la fois** : sur $[CF]$ et sur la médiatrice de $[CF]$, c'est leur point commun : le milieu de $[CF]$.

::: resultat
Égale distance de $C$ et de $F$ : la médiatrice de $[CF]$ ; à $2{,}9\ \text{cm}$ de $C$ : le cercle ; sur la berge : la droite $(c)$ ; sur $[CF]$ et à égale distance : le milieu de $[CF]$.
:::

::: attention Erreur fréquente
Associer « à égale distance de $C$ et de $F$ » au milieu de $[CF]$ : le milieu convient, mais tous les points de la médiatrice conviennent aussi.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "De quel côté de la médiatrice ?",
        "partie": _P[4],
        "enonce": r"La droite $(d)$ est la médiatrice du segment $[VZ]$ (figure). Cocher les points plus proches de $V$ que de $Z$.",
        "figure": "b5_enonce",
        "choix": [r"$K$", r"$L$", r"$N$", r"$P$", r"$S$"],
        "bonnes": [0, 1],
        "explication": r"""1. **La médiatrice partage le plan** : du côté de $V$, on est plus près de $V$ ; du côté de $Z$, plus près de $Z$ ; sur $(d)$, on est à égale distance des deux (figure).
2. **Du côté de $V$** : $K$ et $L$ ; même loin de $V$, le point $L$ reste plus près de $V$ que de $Z$.
3. **Les autres** : $N$ est sur $(d)$, à égale distance de $V$ et de $Z$ ; $P$ et $S$ sont du côté de $Z$.

::: resultat
Justes : $K$ ; $L$.
:::

::: attention Erreur fréquente
Cocher $N$ : un point de la médiatrice n'est pas plus près de $V$, il est à la même distance de $V$ et de $Z$.
:::""",
        "figure_corrige": "b5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "La médiatrice et sa construction",
        "intro": "Reconnaître une médiatrice grâce aux codages, utiliser le milieu, construire la médiatrice au compas et choisir un bon écartement.",
        "duree": 6,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Équidistance, triangle isocèle et problèmes",
        "intro": "Reconnaître un point à égale distance de deux points, utiliser le triangle isocèle, traduire les conditions d'un problème et situer un point par rapport à une médiatrice.",
        "duree": 6,
        "parties": _P[2:5],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    EXERCICE,
]}
