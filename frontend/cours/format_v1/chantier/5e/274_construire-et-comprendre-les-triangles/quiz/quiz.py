# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Construire et comprendre les triangles » (5e, notion 274).

Format : format_v1/QUIZ.md ; en 5e, 2 quiz de 5 questions qui couvrent ensemble tout le cours, puis l'épreuve de
synthèse (exercice.py) — consigne du 2026-12-05.
Figures : figures/figures.py (comparaison des longueurs, triangles construits par leurs angles, angle compris,
triangles particuliers, médiatrice, médiane et hauteur, aire, cercle circonscrit, terrain de la kermesse).
Vérifications : verif_quiz.py (inégalité triangulaire, angles, longueurs, milieux, perpendiculaires, centre du
cercle circonscrit et aires recalculés sur les coordonnées des figures ; égalités des corrigés recalculées ;
données absentes des sources).
Parties = sections I à VI du cours (cours_269.txt) ; quiz _P[0:3] et _P[3:6].
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_274", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 274,
    "titre": "Construire et comprendre les triangles",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : existence, angles, constructions
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Les baguettes de Nina",
        "partie": _P[0],
        "enonce": r"Nina a des baguettes de différentes longueurs. Avec quelles trois baguettes peut-elle former un triangle ?",
        "choix": [r"$8$ cm, $5$ cm et $6$ cm", r"$10$ cm, $3$ cm et $6$ cm", r"$9$ cm, $4$ cm et $5$ cm", r"$3$ cm, $4$ cm et $9$ cm"],
        "bonne": 0,
        "explication": r"""1. **La plus grande longueur** : dans chaque trio, on la compare à la somme des deux autres (figure).
2. **Calculer** : $5 + 6 = 11 > 8$ ; $3 + 6 = 9 < 10$ ; $4 + 5 = 9$, c’est une égalité ; $3 + 4 = 7 < 9$.
3. **Conclure** : seul le trio $8$ cm, $5$ cm et $6$ cm donne un vrai triangle ; avec $9$ cm, $4$ cm et $5$ cm, le triangle est aplati.

::: resultat
$8$ cm, $5$ cm et $6$ cm, car $5 + 6 = 11 > 8$.
:::

::: attention Erreur fréquente
Tester la plus petite longueur : avec $3$ cm, $4$ cm et $9$ cm, on a bien $3 < 4 + 9$, mais $9 > 3 + 4$ : les deux baguettes courtes ne se rejoignent pas.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le triangle RST",
        "partie": _P[1],
        "enonce": r"Dans le triangle $RST$, $\widehat{R} = 64^\circ$ et $\widehat{S} = 49^\circ$ (figure). Yanis affirme que $\widehat{T} = 67^\circ$.",
        "figure": "a2_enonce",
        "reponse": True,
        "explication": r"""1. **La somme des angles** : dans tout triangle, $\widehat{R} + \widehat{S} + \widehat{T} = 180^\circ$ (figure).
2. **Ajouter les angles connus** : $64^\circ + 49^\circ = 113^\circ$.
3. **Soustraire** : $\widehat{T} = 180^\circ - 113^\circ = 67^\circ$ ; on obtient bien la mesure annoncée par Yanis.

::: resultat
Vrai : $\widehat{T} = 180^\circ - (64^\circ + 49^\circ) = 67^\circ$.
:::

::: attention Erreur fréquente
Soustraire un seul angle : $180^\circ - 64^\circ = 116^\circ$ ; il faut retirer la somme des deux angles connus.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le triangle isocèle KLM",
        "partie": _P[1],
        "enonce": r"Le triangle $KLM$ est isocèle en $K$ et $\widehat{K} = 48^\circ$ (figure). Quelle est la mesure de l’angle $\widehat{L}$, en degrés ?",
        "figure": "a3_enonce",
        "reponses": ["66"],
        "nature": "nombre",
        "unite": "°",
        "acceptees": ["66"],
        "refusees": ["132", "48", "24"],
        "explication": r"""1. **Repérer les angles égaux** : isocèle en $K$, donc $KL = KM$ et les angles à la base $\widehat{L}$ et $\widehat{M}$ sont égaux (figure).
2. **La somme des angles** : $\widehat{L} + \widehat{M} = 180^\circ - 48^\circ = 132^\circ$.
3. **Partager en deux** : $\widehat{L} = 132^\circ \div 2 = 66^\circ$ ; contrôle : $48^\circ + 66^\circ + 66^\circ = 180^\circ$.

::: resultat
$\widehat{L} = 66^\circ$.
:::

::: attention Erreur fréquente
Croire que l’angle en $K$ est égal à un autre angle : dans un triangle isocèle en $K$, les angles égaux sont en $L$ et en $M$, jamais au sommet principal.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "multi",
        "niveau": "Entraînement",
        "theme": "Préparer une construction",
        "partie": _P[2],
        "enonce": r"Cocher toutes les affirmations justes.",
        "choix": [
            r"Avec $UV = 6$ cm, $UW = 4$ cm et $\widehat{VUW} = 43^\circ$, l’angle donné est compris entre les deux côtés connus.",
            r"Avec $UV = 6$ cm, $VW = 4$ cm et $\widehat{VUW} = 43^\circ$, l’angle donné est compris entre les deux côtés connus.",
            r"On peut construire un triangle avec un côté de $7$ cm et deux angles adjacents de $95^\circ$ et $88^\circ$.",
            r"Pour construire un triangle dont on connaît les trois longueurs, on trace un côté, puis deux arcs de cercle.",
            r"Avec $XY = 5$ cm, $\widehat{X} = 61^\circ$ et $\widehat{Z} = 77^\circ$, on calcule d’abord $\widehat{Y} = 42^\circ$.",
        ],
        "bonnes": [0, 3, 4],
        "explication": r"""1. **Angle compris** : $\widehat{VUW}$ a pour sommet $U$, le point commun à $[UV]$ et à $[UW]$ : il est compris entre ces deux côtés ; avec $[UV]$ et $[VW]$, le point commun est $V$, et l’angle en $U$ n’est pas compris (figure).
2. **La somme des angles** : $95^\circ + 88^\circ = 183^\circ > 180^\circ$ : impossible ; pour $XYZ$, $\widehat{Y} = 180^\circ - (61^\circ + 77^\circ) = 42^\circ$, l’angle qui manque au bout du côté $[XY]$.
3. **Trois longueurs** : on trace un côté, puis deux arcs de cercle centrés en ses extrémités ; ils se coupent au troisième sommet.

::: resultat
Vraies : l’angle $\widehat{VUW}$ est compris entre $[UV]$ et $[UW]$ ; trois longueurs : un côté puis deux arcs ; on calcule d’abord $\widehat{Y} = 42^\circ$.
:::

::: attention Erreur fréquente
Utiliser un angle qui n’est pas compris : avec $UV$ et $VW$ connus, il faut l’angle en $V$, le sommet commun aux deux côtés.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "associer",
        "niveau": "Approfondissement",
        "theme": "Quatre triangles particuliers",
        "partie": _P[1],
        "enonce": r"Associer chaque angle à sa mesure.",
        "gauche": [r"Un angle d’un triangle équilatéral", r"Un angle aigu d’un triangle rectangle isocèle",
                   r"L’angle $\widehat{Q}$ du triangle $PQS$ isocèle en $P$, avec $\widehat{P} = 116^\circ$",
                   r"L’angle $\widehat{I}$ du triangle $GHI$, avec $\widehat{G} = 27^\circ$ et $\widehat{H} = 91^\circ$"],
        "droite": [r"$60^\circ$", r"$45^\circ$", r"$32^\circ$", r"$62^\circ$"],
        "explication": r"""1. **Triangles particuliers** : un triangle équilatéral a trois angles égaux, $180^\circ \div 3 = 60^\circ$ ; dans un triangle rectangle isocèle, les deux angles aigus se partagent $90^\circ$ : $90^\circ \div 2 = 45^\circ$ (figure).
2. **Isocèle en $P$** : $\widehat{Q} = \widehat{S} = (180^\circ - 116^\circ) \div 2 = 64^\circ \div 2 = 32^\circ$.
3. **Le triangle $GHI$** : $\widehat{I} = 180^\circ - (27^\circ + 91^\circ) = 180^\circ - 118^\circ = 62^\circ$.

::: resultat
Équilatéral : $60^\circ$ ; rectangle isocèle : $45^\circ$ ; $\widehat{Q} = 32^\circ$ ; $\widehat{I} = 62^\circ$.
:::

::: attention Erreur fréquente
Partager $180^\circ$ en deux dans le triangle rectangle isocèle : l’angle droit prend déjà $90^\circ$, il reste $90^\circ$ pour les deux angles aigus.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : médiatrices, hauteurs, aires, médianes
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Un point de la médiatrice",
        "partie": _P[3],
        "enonce": r"La droite $(d)$ est la médiatrice du segment $[GH]$, et le point $O$ est sur $(d)$, avec $OG = 4{,}6$ cm (figure). Combien mesure $OH$ ?",
        "figure": "b1_enonce",
        "choix": [r"$4{,}6$ cm", r"$9{,}2$ cm", r"$2{,}3$ cm", r"On ne peut pas le savoir sans mesurer"],
        "bonne": 0,
        "explication": r"""1. **La propriété** : tout point de la médiatrice d’un segment est à égale distance des extrémités de ce segment (figure).
2. **L’appliquer** : $O$ est sur la médiatrice de $[GH]$, donc $OH = OG$.
3. **Conclure** : on obtient $OH = 4{,}6$ cm, sans mesurer.

::: resultat
$OH = 4{,}6$ cm.
:::

::: attention Erreur fréquente
Croire qu’il faut mesurer ou utiliser la longueur $GH$ : la propriété de la médiatrice donne directement $OH = OG$.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le segment [KP]",
        "partie": _P[4],
        "enonce": r"Dans le triangle $KLM$, le point $P$ est le milieu de $[LM]$ (figure). Inès affirme que $[KP]$ est la hauteur issue de $K$.",
        "figure": "b2_enonce",
        "reponse": False,
        "explication": r"""1. **Lire le codage** : $LP = PM$, donc $P$ est le milieu de $[LM]$ ; $[KP]$ va du sommet $K$ au milieu du côté opposé (figure).
2. **Les définitions** : la hauteur issue de $K$ est perpendiculaire à $(LM)$ ; la médiane issue de $K$ passe par le milieu de $[LM]$.
3. **Conclure** : $[KP]$ n’est pas perpendiculaire à $(LM)$ : c’est la médiane issue de $K$ ; la hauteur est $[KH]$.

::: resultat
Faux : $[KP]$ est la médiane issue de $K$, pas la hauteur.
:::

::: attention Erreur fréquente
Confondre médiane et hauteur : elles partent du même sommet, mais la médiane va au milieu du côté opposé et la hauteur lui est perpendiculaire.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "L’aire du triangle EFG",
        "partie": _P[4],
        "enonce": r"Dans le triangle $EFG$, $FG = 8$ cm, $EG = 5$ cm, et $H$ est le pied de la hauteur issue de $E$, avec $EH = 4$ cm (figure). Quelle est l’aire du triangle $EFG$, en cm$^2$ ?",
        "figure": "b3_enonce",
        "reponses": ["16"],
        "nature": "nombre",
        "unite": "cm²",
        "acceptees": ["16"],
        "refusees": ["32", "20", "40"],
        "explication": r"""1. **Choisir la base et sa hauteur** : la base $[FG]$ va avec la hauteur $[EH]$, perpendiculaire à $(FG)$ (figure).
2. **Appliquer la formule** : $\mathcal{A} = \dfrac{FG \times EH}{2} = \dfrac{8 \times 4}{2} = \dfrac{32}{2}$.
3. **Calculer** : on obtient $\mathcal{A} = 16$ cm$^2$ ; la longueur $EG = 5$ cm ne sert pas.

::: resultat
$\mathcal{A} = 16$ cm$^2$.
:::

::: attention Erreur fréquente
Prendre $EG$ comme hauteur : $\dfrac{8 \times 5}{2} = 20$ est faux, car $[EG]$ n’est pas perpendiculaire à $(FG)$ ; et sans diviser par $2$, on trouve $32$ au lieu de $16$.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Le cercle qui passe par R, S et T",
        "partie": _P[3],
        "enonce": r"On veut tracer le cercle qui passe par les trois sommets du triangle $RST$ (figure). Remettre dans l’ordre les étapes de la construction.",
        "figure": "b4_enonce",
        "etapes": [
            r"Construire le milieu $I$ de $[RS]$ et le milieu $J$ de $[ST].$",
            r"Tracer la perpendiculaire à $[RS]$ passant par $I$ et la perpendiculaire à $[ST]$ passant par $J.$",
            r"Placer le point $O$, intersection de ces deux médiatrices : $OR = OS = OT.$",
            r"Tracer le cercle de centre $O$ et de rayon $OR.$",
        ],
        "explication": r"""1. **Les milieux d’abord** : une médiatrice passe par le milieu d’un côté ; on construit donc $I$ et $J$ (figure).
2. **Les médiatrices** : on trace les perpendiculaires en $I$ et en $J$ ; leur point commun $O$ est à égale distance de $R$, de $S$ et de $T$.
3. **Le cercle** : on obtient le cercle de centre $O$ et de rayon $OR$, qui passe aussi par $S$ et par $T$.

::: resultat
Les milieux $I$ et $J$, les deux médiatrices, le centre $O$, puis le cercle de centre $O$ et de rayon $OR$.
:::

::: attention Erreur fréquente
Prendre pour centre le point commun aux médianes ou aux hauteurs : seul le point commun aux médiatrices est à la même distance des trois sommets.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "La médiane [GM]",
        "partie": _P[5],
        "enonce": r"Le triangle $GHK$ a une aire de $26$ cm$^2$, et $M$ est le milieu de $[HK]$ (figure). Cocher toutes les affirmations justes.",
        "figure": "b5_enonce",
        "choix": [
            r"$[GM]$ est la médiane issue de $G$.",
            r"$[GM]$ est perpendiculaire à $(HK)$.",
            r"Les triangles $GHM$ et $GMK$ ont la même aire.",
            r"L’aire du triangle $GHM$ est $13$ cm$^2$.",
            r"Les trois médianes du triangle se coupent au centre de son cercle circonscrit.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **La médiane** : $[GM]$ joint le sommet $G$ au milieu $M$ du côté opposé : c’est la médiane issue de $G$ ; elle n’est pas perpendiculaire à $(HK)$ (figure).
2. **Même base, même hauteur** : $GHM$ et $GMK$ ont des bases égales, $HM = MK$, et la même hauteur $[GN]$ ; ils ont donc la même aire : $26 \div 2 = 13$ cm$^2$.
3. **Le point de concours** : les trois médianes se coupent au centre de gravité ; le centre du cercle circonscrit est le point commun aux médiatrices.

::: resultat
Vraies : $[GM]$ est la médiane issue de $G$ ; $GHM$ et $GMK$ ont la même aire ; l’aire de $GHM$ est $13$ cm$^2$.
:::

::: attention Erreur fréquente
Confondre médiane et médiatrice : la médiane part d’un sommet ; la médiatrice est perpendiculaire à un côté en son milieu et ne passe pas forcément par un sommet.
:::""",
        "figure_corrige": "b5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Existence, angles et constructions",
        "intro": "Vérifier que trois longueurs donnent un triangle, calculer ses angles et préparer une construction.",
        "duree": 6,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Médiatrices, hauteurs, aires et médianes",
        "intro": "Utiliser la médiatrice et le cercle circonscrit, calculer une aire avec la bonne hauteur et partager un triangle par une médiane.",
        "duree": 6,
        "parties": _P[3:6],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    EXERCICE,
]}
