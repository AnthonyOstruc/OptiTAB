# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Symétrie axiale » (6e, notion 145).

Format : format_v1/QUIZ.md ; de la 6e au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours (consignes
des 03 et 04/12), puis l'épreuve de synthèse (exercice.py).
Figures : figures/figures.py (symétriques calculés par projection orthogonale, axes obliques, quadrillage avec axe en
diagonale, codages, conservation des longueurs et des angles, axes de symétrie des figures usuelles testés).
Vérifications : verif_quiz.py (symétriques recalculés, médiatrices remesurées, distances à l'axe, angles et longueurs
conservés, alignement conservé, axes de symétrie cherchés parmi toutes les droites candidates, étapes exécutées dans
tous les ordres, appariements uniques).
Parties = sections I à IV du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:4].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_145", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 145,
    "titre": "Symétrie axiale",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : figures symétriques, symétrique d'un point
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La définition",
        "partie": _P[0],
        "enonce": r"Deux figures sont symétriques par rapport à une droite $(d)$ lorsque…",
        "choix": [r"en pliant le long de $(d)$, elles se superposent exactement",
                  r"elles ont la même forme et les mêmes dimensions, où qu'elles soient",
                  r"elles sont de part et d'autre de $(d)$",
                  r"on passe de l'une à l'autre en la faisant glisser le long de $(d)$"],
        "bonne": 0,
        "explication": r"""1. **La définition** : deux figures sont symétriques par rapport à $(d)$ si, en pliant le long de $(d)$, elles se superposent exactement (figure).
2. **Ce qui ne suffit pas** : avoir la même forme et les mêmes dimensions, ou être de part et d'autre de $(d)$, ne garantit pas que le pliage les superpose.
3. **Le retournement** : une figure qui glisse garde son sens ; la symétrie, elle, retourne la figure, comme un miroir.

::: resultat
Deux figures sont symétriques par rapport à $(d)$ lorsqu'elles se superposent exactement en pliant le long de $(d)$.
:::

::: attention Erreur fréquente
Croire que deux figures identiques sont toujours symétriques : il faut aussi qu'elles soient placées en miroir de part et d'autre de $(d)$.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Même distance à l'axe",
        "partie": _P[1],
        "enonce": r"Sur la figure, les points $U$ et $V$ sont tous les deux à $2{,}3\ \text{cm}$ de la droite $(d)$, de part et d'autre. Les points $U$ et $V$ sont symétriques par rapport à $(d)$.",
        "figure": "a2_enonce",
        "reponse": False,
        "explication": r"""1. **Les deux conditions** : $U$ et $V$ sont symétriques si $(d)$ est la médiatrice de $[UV]$ : $[UV]$ perpendiculaire à $(d)$ **et** son milieu sur $(d)$ (figure).
2. **La distance** : $U$ et $V$ sont bien à la même distance de $(d)$, de part et d'autre.
3. **La perpendiculaire** : $U$ et $V$ ne sont pas à la même hauteur ; $[UV]$ n'est pas perpendiculaire à $(d)$. Le symétrique de $U$ est le point $U'$ placé à $2{,}3\ \text{cm}$ de $(d)$, sur la perpendiculaire à $(d)$ passant par $U$.

::: resultat
Faux : $U$ et $V$ sont à la même distance de $(d)$, mais $[UV]$ n'est pas perpendiculaire à $(d)$.
:::

::: attention Erreur fréquente
Se contenter de la même distance à l'axe : il faut aussi que le segment soit perpendiculaire à l'axe.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Du point à l'axe",
        "partie": _P[1],
        "enonce": r"Le point $N'$ est le symétrique de $N$ par rapport à $(d)$ ; la perpendiculaire à $(d)$ passant par $N$ coupe $(d)$ en $J$, et $NN' = 7{,}4\ \text{cm}$ (figure). Combien mesure $JN'$ ?",
        "figure": "a3_enonce",
        "nature": "nombre",
        "reponses": ["3,7"],
        "acceptees": ["3,7"],
        "refusees": ["7,4", "14,8"],
        "placeholder": "longueur",
        "unite": "cm",
        "explication": r"""1. **La définition** : $(d)$ est la médiatrice de $[NN']$ ; elle coupe $[NN']$ en son milieu, qui est le point $J$ (figure).
2. **Le milieu** : $J$ partage $[NN']$ en deux longueurs égales, $JN = JN'$.
3. **Calculer** : $JN' = 7{,}4 \div 2 = 3{,}7$.

::: resultat
$JN' = 3{,}7\ \text{cm}$ : $N$ et $N'$ sont tous les deux à $3{,}7\ \text{cm}$ de $(d)$.
:::

::: attention Erreur fréquente
Répondre $7{,}4\ \text{cm}$ : c'est la distance entre les deux points ; chacun n'est qu'à la moitié de cette distance de l'axe.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Construire à l'équerre et au compas",
        "partie": _P[1],
        "enonce": r"Remettre dans l'ordre les étapes de la construction du symétrique $T'$ d'un point $T$ par rapport à une droite $(d)$, sur papier uni.",
        "etapes": [
            r"Tracer à l'équerre la perpendiculaire à $(d)$ passant par $T.$",
            r"Placer le point $Z$ où cette perpendiculaire coupe $(d).$",
            r"Prendre au compas l'écartement $ZT.$",
            r"Reporter cet écartement depuis $Z$, sur la perpendiculaire, de l'autre côté de $(d)$ : c'est le point $T'.$",
            r"Coder l'angle droit et les longueurs égales $ZT$ et $ZT'.$",
        ],
        "explication": r"""1. **La perpendiculaire d'abord** : $T'$ est sur la perpendiculaire à $(d)$ passant par $T$ ; on la trace à l'équerre, puis on place $Z$ sur $(d)$ (figure).
2. **Le compas** : on prend l'écartement $ZT$ et on le reporte depuis $Z$, de l'autre côté de $(d)$ ; ainsi $ZT' = ZT$.
3. **Le codage** : une fois $T'$ placé, on code l'angle droit et les deux longueurs égales.

::: resultat
Perpendiculaire par $T$, point $Z$, écartement $ZT$, report de l'autre côté ($T'$), codage.
:::

::: attention Erreur fréquente
Reporter l'écartement du même côté que $T$ : on retombe sur $T$, il faut passer de l'autre côté de $(d)$.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Un axe en diagonale",
        "partie": _P[1],
        "enonce": r"Sur le quadrillage, l'axe $(d)$ suit une diagonale des carreaux et passe par $O$. Le point $P$ est $5$ carreaux à droite et $1$ carreau au-dessus de $O$ (figure). Cocher les affirmations justes sur son symétrique $P'$.",
        "figure": "a5_enonce",
        "choix": [r"$P'$ est $1$ carreau à droite et $5$ carreaux au-dessus de $O$",
                  r"$P'$ est $5$ carreaux à gauche et $1$ carreau au-dessus de $O$",
                  r"Le segment $[PP']$ suit l'autre diagonale des carreaux",
                  r"Le milieu de $[PP']$ est sur $(d)$",
                  r"$P$ et $P'$ sont sur une même ligne horizontale du quadrillage"],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **La méthode** : avec un axe en diagonale, on va de $P$ jusqu'à l'axe en suivant l'autre diagonale des carreaux, perpendiculaire à $(d)$, puis on continue du même nombre de diagonales (figure).
2. **Compter** : de $P$, $2$ diagonales vers le haut et la gauche mènent sur $(d)$, au point $3$ à droite et $3$ au-dessus de $O$ ; $2$ diagonales de plus donnent $P'$, $1$ à droite et $5$ au-dessus de $O$ : les deux nombres sont échangés.
3. **Contrôler** : $[PP']$ suit l'autre diagonale, donc il est perpendiculaire à $(d)$, et son milieu est sur $(d)$ ; $P$ et $P'$ ne sont pas sur une même ligne horizontale.

::: resultat
Justes : $P'$ est $1$ carreau à droite et $5$ au-dessus de $O$ ; $[PP']$ suit l'autre diagonale des carreaux ; le milieu de $[PP']$ est sur $(d)$.
:::

::: attention Erreur fréquente
Se déplacer horizontalement, comme avec un axe vertical : avec un axe en diagonale, on ne compte ni horizontalement ni verticalement.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : propriétés, axes de symétrie d'une figure
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Un angle conservé",
        "partie": _P[2],
        "enonce": r"Le triangle $J'K'L'$ est le symétrique du triangle $JKL$ par rapport à $(d)$, et $\widehat{JKL} = 47^\circ$ (figure). Combien mesure l'angle $\widehat{J'K'L'}$ ?",
        "figure": "b1_enonce",
        "choix": [r"$47^\circ$", r"$133^\circ$", r"$43^\circ$", r"$94^\circ$"],
        "bonne": 0,
        "explication": r"""1. **La propriété** : la symétrie conserve les angles (figure).
2. **Les sommets correspondants** : $J'$, $K'$ et $L'$ sont les symétriques de $J$, $K$ et $L$ ; l'angle $\widehat{J'K'L'}$ est le symétrique de $\widehat{JKL}$.
3. **Conclure** : $\widehat{J'K'L'} = \widehat{JKL} = 47^\circ$ ; l'angle est seulement retourné.

::: resultat
$\widehat{J'K'L'} = 47^\circ$.
:::

::: attention Erreur fréquente
Penser que le retournement change la mesure ($180 - 47 = 133$) : la figure est retournée, mais ses angles gardent leur mesure.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Des points alignés",
        "partie": _P[2],
        "enonce": r"Les points $X$, $Y$ et $Z$ de la figure sont alignés. Leurs symétriques $X'$, $Y'$ et $Z'$ par rapport à $(d)$ sont alignés eux aussi.",
        "figure": "b2_enonce",
        "reponse": True,
        "explication": r"""1. **La propriété** : la symétrie conserve l'alignement (figure).
2. **Pourquoi** : la droite qui passe par $X$, $Y$ et $Z$ a pour symétrique une droite ; elle passe par $X'$, $Y'$ et $Z'$.
3. **Conclure** : $X'$, $Y'$ et $Z'$ sont alignés, et $Y'$ est entre $X'$ et $Z'$, comme $Y$ entre $X$ et $Z$.

::: resultat
Vrai : la symétrie conserve l'alignement, donc $X'$, $Y'$ et $Z'$ sont alignés.
:::

::: attention Erreur fréquente
Croire que le retournement « casse » la droite : une droite a pour symétrique une droite, seulement penchée dans l'autre sens.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le périmètre du symétrique",
        "partie": _P[2],
        "enonce": r"Le triangle $U'V'W'$ est le symétrique du triangle $UVW$ par rapport à $(d)$, avec $UV = 4{,}3\ \text{cm}$, $VW = 5{,}8\ \text{cm}$ et $UW = 3{,}6\ \text{cm}$ (figure). Quel est le périmètre du triangle $U'V'W'$ ?",
        "figure": "b3_enonce",
        "nature": "nombre",
        "reponses": ["13,7"],
        "acceptees": ["13,7"],
        "refusees": ["27,4", "10,1"],
        "placeholder": "périmètre",
        "unite": "cm",
        "explication": r"""1. **La propriété** : la symétrie conserve les longueurs, donc $U'V' = 4{,}3\ \text{cm}$, $V'W' = 5{,}8\ \text{cm}$ et $U'W' = 3{,}6\ \text{cm}$ (figure).
2. **Le périmètre** : la somme des trois côtés.
3. **Calculer** : $4{,}3 + 5{,}8 + 3{,}6 = 13{,}7$ ; c'est aussi le périmètre de $UVW$.

::: resultat
Le périmètre du triangle $U'V'W'$ est $13{,}7\ \text{cm}$.
:::

::: attention Erreur fréquente
Doubler le périmètre ($27{,}4\ \text{cm}$) en additionnant les deux triangles : on ne demande que celui de $U'V'W'$.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Compter les axes",
        "partie": _P[3],
        "enonce": r"Associer chaque figure à son nombre d'axes de symétrie.",
        "gauche": [
            r"Un carré",
            r"Un losange qui n'est pas un carré",
            r"Un triangle équilatéral",
            r"Un parallélogramme penché, ni rectangle ni losange",
        ],
        "droite": [r"$4$ axes", r"$2$ axes", r"$3$ axes", r"aucun axe"],
        "explication": r"""1. **Le carré** : ses deux diagonales et les deux droites qui joignent les milieux des côtés opposés, soit $4$ axes (figure).
2. **Le losange et le triangle équilatéral** : le losange n'a que ses deux diagonales, $2$ axes ; le triangle équilatéral a un axe par sommet, $3$ axes.
3. **Le parallélogramme penché** : aucun pliage ne superpose ses deux moitiés, il n'a aucun axe.

::: resultat
Carré : $4$ axes ; losange : $2$ axes ; triangle équilatéral : $3$ axes ; parallélogramme penché : aucun axe.
:::

::: attention Erreur fréquente
Prendre les diagonales du parallélogramme pour des axes : en pliant le long d'une diagonale, les deux moitiés ne se superposent pas.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Les axes d'un rectangle",
        "partie": _P[3],
        "enonce": r"$GHJK$ est un rectangle qui n'est pas un carré (figure). Cocher les droites qui sont des axes de symétrie de ce rectangle.",
        "figure": "b5_enonce",
        "choix": [r"$(d_1)$", r"$(d_2)$", r"$(d_3)$", r"$(d_4)$"],
        "bonnes": [0, 2],
        "explication": r"""1. **Tester un axe** : on plie le long de la droite ; c'est un axe si les deux moitiés se superposent exactement (figure).
2. **Les médianes** : $(d_1)$ et $(d_3)$ joignent les milieux des côtés opposés ; en pliant, chaque sommet vient sur un autre sommet : ce sont des axes.
3. **Les diagonales** : en pliant le long de $(d_2)$ ou de $(d_4)$, le rectangle retourné dépasse (en orange sur le schéma) : les diagonales ne sont pas des axes, car le rectangle n'est pas un carré.

::: resultat
Justes : $(d_1)$ ; $(d_3)$.
:::

::: attention Erreur fréquente
Cocher les diagonales parce qu'elles coupent le rectangle en deux triangles égaux : deux moitiés égales ne suffisent pas, il faut qu'elles se superposent par pliage.
:::""",
        "figure_corrige": "b5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Figures symétriques et symétrique d'un point",
        "intro": "Reconnaître deux figures symétriques, construire le symétrique d'un point sur papier uni et sur quadrillage, même avec un axe en diagonale.",
        "duree": 6,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Propriétés et axes de symétrie",
        "intro": "Utiliser la conservation des angles, de l'alignement et des longueurs, puis trouver les axes de symétrie des figures usuelles.",
        "duree": 6,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    EXERCICE,
]}
