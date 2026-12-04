# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Droites, distances et cercles » (6e, notion 140).

Format : format_v1/QUIZ.md ; de la 6e au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours (consignes
des 03 et 04/12), puis l'épreuve de synthèse (exercice.py).
Figures : figures/figures.py (demi-droite, droites qui se coupent hors de la feuille, droites codées avec leurs
angles droits, notations, cercles et arcs à l'échelle, milieu codé, programme de construction numéroté, distance
d'un point à une droite).
Vérifications : verif_quiz.py (positions des droites recalculées à partir des coordonnées dessinées, codages relus,
propriétés appliquées une à une, longueurs mesurées sur les figures à l'échelle, intersections de cercles
recalculées, programme de construction exécuté pas à pas, appariements uniques).
Parties = sections I à V du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:5].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_140", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 140,
    "titre": "Droites, distances et cercles",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : notations, perpendiculaires et parallèles
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Nommer une demi-droite",
        "partie": _P[0],
        "enonce": r"Comment note-t-on le tracé de la figure ?",
        "figure": "a1_enonce",
        "choix": [r"$[WT)$", r"$[TW)$", r"$(WT)$", r"$[WT]$"],
        "bonne": 0,
        "explication": r"""1. **Repérer l'origine** : le tracé s'arrête au point $W$ et continue sans fin après $T$ : c'est une demi-droite d'origine $W$ (figure).
2. **La notation** : on écrit l'origine en premier, du côté du crochet : $[WT)$ est la demi-droite d'origine $W$ passant par $T$.
3. **Éliminer** : $(WT)$ est illimitée des deux côtés, $[WT]$ s'arrête en $T$, et $[TW)$ aurait pour origine $T$.

::: resultat
Le tracé est la demi-droite $[WT)$.
:::

::: attention Erreur fréquente
Lire les lettres de gauche à droite sur le dessin et écrire $[TW)$ : le crochet est toujours du côté de l'origine, ici $W$.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Parallèles ou sécantes ?",
        "partie": _P[1],
        "enonce": r"Sur la figure, les droites $(d)$ et $(d')$ ne se coupent pas. On peut donc affirmer qu'elles sont parallèles.",
        "figure": "a2_enonce",
        "reponse": False,
        "explication": r"""1. **La définition** : deux droites parallèles ne se coupent jamais, même prolongées ; or une droite est illimitée, le dessin n'en montre qu'un morceau (figure).
2. **Prolonger** : l'écart entre $(d)$ et $(d')$ diminue vers la droite de la figure ; en prolongeant les deux traits, ils se coupent en un point $I$.
3. **Conclure** : les deux droites ont un point commun, elles sont donc sécantes.

::: resultat
Faux : prolongées, $(d)$ et $(d')$ se coupent ; elles sont sécantes, pas parallèles.
:::

::: attention Erreur fréquente
Dire « parallèles » parce que les droites ne se coupent pas sur la feuille : il faut un codage ou une propriété pour l'affirmer.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Appliquer les propriétés",
        "partie": _P[1],
        "enonce": r"On sait que $(a) \perp (d)$, $(b) \perp (d)$, $(c) \mathbin{//} (a)$ et $(e) \perp (a)$. Parmi les droites $(a)$, $(c)$ et $(e)$, combien sont parallèles à $(b)$ ?",
        "nature": "nombre",
        "reponses": ["2"],
        "acceptees": ["2"],
        "refusees": ["1", "3", "0"],
        "placeholder": "nombre de droites",
        "explication": r"""1. **$(a)$ et $(b)$** : elles sont toutes deux perpendiculaires à $(d)$ ; or deux droites perpendiculaires à une même droite sont parallèles, donc $(a) \mathbin{//} (b)$ (figure).
2. **La droite $(c)$** : $(c) \mathbin{//} (a)$ et $(a) \mathbin{//} (b)$ ; or deux droites parallèles à une même droite sont parallèles, donc $(c) \mathbin{//} (b)$.
3. **La droite $(e)$** : $(e) \perp (a)$ et $(a) \mathbin{//} (b)$ ; or une perpendiculaire à l'une de deux parallèles est perpendiculaire à l'autre, donc $(e) \perp (b)$ : elle n'est pas parallèle à $(b)$.

::: resultat
$2$ droites sont parallèles à $(b)$ : $(a)$ et $(c)$.
:::

::: attention Erreur fréquente
Compter aussi $(e)$ : elle est perpendiculaire à $(a)$, donc aussi à $(b)$ ; perpendiculaire ne veut pas dire parallèle.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Les notations",
        "partie": _P[0],
        "enonce": r"Associer chaque écriture à ce qu'elle désigne.",
        "gauche": [r"$(HJ)$", r"$[HJ]$", r"$[JH)$", r"$HJ$"],
        "droite": [r"la droite passant par $H$ et $J$", r"le segment d'extrémités $H$ et $J$",
                   r"la demi-droite d'origine $J$ passant par $H$", r"la longueur du segment $[HJ]$"],
        "explication": r"""1. **Les parenthèses** : $(HJ)$ est la droite passant par $H$ et $J$, illimitée des deux côtés (figure).
2. **Les crochets** : $[HJ]$ est le segment, limité en $H$ et en $J$ ; dans $[JH)$, le crochet est du côté de $J$ : c'est la demi-droite d'origine $J$ passant par $H$.
3. **Sans signe** : $HJ$ est un nombre, la longueur du segment $[HJ]$.

::: resultat
$(HJ)$ : la droite ; $[HJ]$ : le segment ; $[JH)$ : la demi-droite d'origine $J$ ; $HJ$ : la longueur du segment.
:::

::: attention Erreur fréquente
Confondre $[HJ]$ et $HJ$ : le segment est un objet que l'on trace, $HJ$ est le nombre qui donne sa longueur.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Justifier avec les codages",
        "partie": _P[1],
        "enonce": r"Sur la figure, les angles droits sont codés. Cocher les affirmations que l'on peut justifier.",
        "figure": "a5_enonce",
        "choix": [
            r"$(d) \mathbin{//} (d')$",
            r"$(f) \perp (d)$",
            r"$(f) \mathbin{//} (\Delta)$",
            r"$(e) \mathbin{//} (d')$",
            r"$(d) \perp (d')$",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **$(d)$ et $(d')$** : les codages donnent $(d) \perp (\Delta)$ et $(d') \perp (\Delta)$ ; deux droites perpendiculaires à une même droite sont parallèles, donc $(d) \mathbin{//} (d')$ (figure).
2. **La droite $(f)$** : $(f) \perp (d')$ et $(d) \mathbin{//} (d')$, donc $(f) \perp (d)$ ; de plus $(f)$ et $(\Delta)$ sont perpendiculaires à $(d')$, donc $(f) \mathbin{//} (\Delta)$.
3. **La droite $(e)$** : aucun angle droit n'est codé sur $(e)$, rien ne permet d'affirmer qu'elle est parallèle à $(d')$ ; enfin $(d)$, parallèle à $(d')$, ne lui est pas perpendiculaire.

::: resultat
Justes : $(d) \mathbin{//} (d')$ ; $(f) \perp (d)$ ; $(f) \mathbin{//} (\Delta)$.
:::

::: attention Erreur fréquente
Affirmer $(e) \mathbin{//} (d')$ parce que les traits semblent ne jamais se rencontrer : seuls les codages et les propriétés permettent de conclure.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : distances, cercles et programmes
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Rayon et diamètre",
        "partie": _P[3],
        "enonce": r"Un cercle a pour rayon $3{,}8\ \text{cm}$. Quelle est la longueur de ses diamètres ?",
        "choix": [r"$7{,}6\ \text{cm}$", r"$1{,}9\ \text{cm}$", r"$3{,}8\ \text{cm}$", r"$11{,}4\ \text{cm}$"],
        "bonne": 0,
        "explication": r"""1. **Le diamètre** : c'est une corde qui passe par le centre ; il est formé de deux rayons bout à bout (figure).
2. **La formule** : $d = 2 \times r = 2 \times 3{,}8$.
3. **Calculer** : $2 \times 3{,}8 = 7{,}6$ ; contrôle : $3{,}8 + 3{,}8 = 7{,}6$.

::: resultat
Les diamètres du cercle mesurent $7{,}6\ \text{cm}$.
:::

::: attention Erreur fréquente
Diviser par $2$ et répondre $1{,}9\ \text{cm}$ : c'est le rayon qui est la moitié du diamètre, pas l'inverse.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Un point sur un segment ?",
        "partie": _P[2],
        "enonce": r"On a $IJ = 8{,}3\ \text{cm}$, $IL = 3{,}6\ \text{cm}$ et $LJ = 4{,}7\ \text{cm}$. Le point $L$ appartient au segment $[IJ]$.",
        "reponse": True,
        "explication": r"""1. **La règle** : pour tout point $L$, $IL + LJ \geqslant IJ$, avec égalité seulement si $L$ est sur le segment $[IJ]$ (figure).
2. **Calculer** : $IL + LJ = 3{,}6 + 4{,}7 = 8{,}3$.
3. **Comparer** : $8{,}3 = IJ$ ; il y a égalité, le chemin qui passe par $L$ n'est pas plus long que le segment.

::: resultat
Vrai : $IL + LJ = IJ$, donc $L \in [IJ]$.
:::

::: attention Erreur fréquente
Comparer seulement $IL$ et $LJ$ : c'est la somme $IL + LJ$ qu'il faut comparer à $IJ$.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le milieu d'un segment",
        "partie": _P[2],
        "enonce": r"Le segment $[UV]$ mesure $11{,}8\ \text{cm}$ et $M$ est son milieu. Quelle est la longueur $UM$ ?",
        "nature": "nombre",
        "reponses": ["5,9"],
        "acceptees": ["5,9", "5.9", "5,90"],
        "refusees": ["11,8", "23,6", "6,9", "5,4"],
        "placeholder": "longueur",
        "unite": "cm",
        "explication": r"""1. **Le milieu** : $M$ est sur $[UV]$ et à égale distance de $U$ et de $V$ : $UM = MV$ (figure).
2. **Partager en deux** : $UM = UV \div 2 = 11{,}8 \div 2$.
3. **Calculer** : $11{,}8 \div 2 = 5{,}9$ ; contrôle : $5{,}9 + 5{,}9 = 11{,}8$.

::: resultat
$UM = 5{,}9\ \text{cm}$.
:::

::: attention Erreur fréquente
Multiplier par $2$ ($23{,}6\ \text{cm}$) : le milieu partage le segment en deux moitiés, donc $UM$ est plus court que $UV$.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Programme de construction",
        "partie": _P[4],
        "enonce": r"Voici les instructions d'un programme de construction, dans le désordre. Les ranger dans l'ordre où l'on peut les exécuter.",
        "etapes": [
            r"Tracer un segment $[KL]$ de $5{,}4\ \text{cm}.$",
            r"Tracer la perpendiculaire $(d)$ à $(KL)$ passant par $L.$",
            r"Placer sur $(d)$ un point $N$ tel que $LN = 3{,}2\ \text{cm}.$",
            r"Placer le milieu $I$ du segment $[KN].$",
            r"Tracer le cercle de centre $I$ passant par $K.$",
        ],
        "explication": r"""1. **Ce dont chaque instruction a besoin** : $(d)$ se trace à partir de $(KL)$ ; $N$ se place sur $(d)$ ; $I$ est le milieu de $[KN]$, il faut donc $N$ ; le cercle a pour centre $I$ (figure).
2. **Commencer** par la seule instruction qui n'utilise aucun point déjà construit : le segment $[KL]$.
3. **Enchaîner** : $(d)$, puis $N$, puis $I$, puis le cercle ; chaque instruction utilise ce que la précédente a construit.

::: resultat
Le segment $[KL]$, puis la perpendiculaire $(d)$, puis le point $N$, puis le milieu $I$, puis le cercle de centre $I$.
:::

::: attention Erreur fréquente
Placer le milieu $I$ avant le point $N$ : le segment $[KN]$ n'existe pas encore ; on n'utilise que des points déjà construits.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Deux conditions de distance",
        "partie": _P[3],
        "enonce": r"Le segment $[GH]$ mesure $6{,}4\ \text{cm}$ (figure). On cherche les points situés à $4{,}2\ \text{cm}$ de $G$ et à $2{,}9\ \text{cm}$ de $H$. Cocher les affirmations justes.",
        "figure": "b5_enonce",
        "choix": [
            r"Ces points sont sur le cercle de centre $G$ et de rayon $4{,}2\ \text{cm}$",
            r"Ces points sont sur le cercle de centre $H$ et de rayon $2{,}9\ \text{cm}$",
            r"En traçant les deux arcs, on obtient deux points",
            r"Ces points sont sur le segment $[GH]$",
            r"Le milieu de $[GH]$ est l'un de ces points",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Une condition, un cercle** : les points à $4{,}2\ \text{cm}$ de $G$ forment le cercle de centre $G$ et de rayon $4{,}2\ \text{cm}$ ; ceux à $2{,}9\ \text{cm}$ de $H$, le cercle de centre $H$ et de rayon $2{,}9\ \text{cm}$ (figure).
2. **Tracer les arcs** : au compas, les deux arcs se coupent en deux points $Y$ et $Z$, de part et d'autre de $[GH]$.
3. **Éliminer** : $4{,}2 + 2{,}9 = 7{,}1$ et $7{,}1 > 6{,}4$, donc ces points ne sont pas sur $[GH]$ ; le milieu de $[GH]$ est à $3{,}2\ \text{cm}$ de $G$, pas à $4{,}2\ \text{cm}$.

::: resultat
Justes : les points sont sur le cercle de centre $G$ et de rayon $4{,}2\ \text{cm}$, et sur celui de centre $H$ et de rayon $2{,}9\ \text{cm}$ ; les deux arcs donnent deux points.
:::

::: attention Erreur fréquente
Chercher les points sur le segment $[GH]$ : « à $4{,}2\ \text{cm}$ de $G$ » désigne tout un cercle, pas un seul point.
:::""",
        "figure_corrige": "b5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Notations, perpendiculaires et parallèles",
        "intro": "Nommer droites, segments et demi-droites, reconnaître des droites parallèles ou sécantes et justifier avec les trois propriétés.",
        "duree": 6,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Distances, cercles et programmes",
        "intro": "Utiliser la distance entre deux points et le milieu, le rayon et le diamètre d'un cercle, deux conditions de distance et un programme de construction.",
        "duree": 6,
        "parties": _P[2:5],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    EXERCICE,
]}
