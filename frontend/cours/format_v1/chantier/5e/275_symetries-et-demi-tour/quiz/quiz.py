# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Symétries et demi-tour » (5e, notion 275).

Format : format_v1/QUIZ.md ; en 5e, 2 quiz de 5 questions qui couvrent ensemble tout le cours, puis l'épreuve de
synthèse (exercice.py) — consigne du 2026-12-05.
Figures : figures/figures.py (pliage sur quadrillage, chemin du demi-tour, grande roue, symétrique au compas,
quatre transformations d'un point, angle et périmètre conservés, losange, centre d'un demi-tour, motif à centre
sans axe, logo de Malik).
Vérifications : verif_quiz.py (images recalculées par les transformations, chemins sur quadrillage, distances,
milieux, perpendiculaires, angles, aires et périmètres ; axes et centres testés sur les motifs ; égalités des
corrigés recalculées ; données absentes des sources).
Parties = sections I à V du cours (cours_270.txt) ; quiz _P[0:2] et _P[2:5].
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_275", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 275,
    "titre": "Symétries et demi-tour",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : symétrie axiale et demi-tour
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le pliage de Zoé",
        "partie": _P[0],
        "enonce": r"Zoé plie sa feuille quadrillée le long de la droite $(d)$, puis elle perce les deux épaisseurs au point $U$, situé à $3$ carreaux au-dessus de $(d)$ (figure). Le second trou est le symétrique $U'$ de $U$ par rapport à $(d)$. Où se trouve-t-il ?",
        "figure": "a1_enonce",
        "choix": [r"Sur la même colonne que $U$, $3$ carreaux sous $(d)$", r"Sur la même colonne que $U$, $6$ carreaux sous $(d)$",
                  r"Sur la même colonne que $U$, $3$ carreaux sous $U$", r"Sur la même ligne que $U$, $3$ carreaux à droite de $U$"],
        "bonne": 0,
        "explication": r"""1. **Perpendiculaire à l’axe** : $(UU')$ est perpendiculaire à $(d)$ ; comme $(d)$ est horizontale, $U'$ est sur la même colonne que $U$ (figure).
2. **Compter jusqu’à l’axe** : $U$ est à $3$ carreaux de $(d)$.
3. **Reporter** : on obtient $U'$ à $3$ carreaux de l’autre côté, donc $3$ carreaux sous $(d)$ ; l’axe $(d)$ est la médiatrice de $[UU']$.

::: resultat
Sur la même colonne que $U$, $3$ carreaux sous $(d)$.
:::

::: attention Erreur fréquente
Compter les $3$ carreaux à partir de $U$ au lieu de partir de l’axe : on s’arrête sur $(d)$. Le symétrique est de l’autre côté de l’axe, à la même distance.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le chemin d’Ilan",
        "partie": _P[1],
        "enonce": r"Pour placer $E'$, symétrique de $E$ par rapport à $O$, Ilan compte le chemin de $E$ à $O$ : $4$ carreaux vers la droite, puis $2$ vers le haut (figure). Il affirme : « À partir de $O$, je fais $4$ carreaux vers la gauche, puis $2$ vers le bas, et j’arrive en $E'$. »",
        "figure": "a2_enonce",
        "reponse": False,
        "explication": r"""1. **La règle** : pour un demi-tour, on refait **le même chemin, dans le même sens**, à partir de $O$ (figure).
2. **Le chemin d’Ilan** : $4$ carreaux vers la gauche et $2$ vers le bas, c’est le chemin à l’envers : il ramène au point $E$.
3. **Le bon chemin** : à partir de $O$, $4$ carreaux vers la droite, puis $2$ vers le haut ; on obtient $E'$, et $O$ est le milieu de $[EE']$.

::: resultat
Faux : à partir de $O$, il faut refaire $4$ carreaux vers la droite, puis $2$ vers le haut.
:::

::: attention Erreur fréquente
Refaire le chemin en sens inverse : on revient au point de départ $E$ au lieu d’aller de l’autre côté de $O$.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La grande roue",
        "partie": _P[1],
        "enonce": r"Une grande roue tourne autour de son axe $O$. Une nacelle part du point $J$, à $12{,}5$ m de $O$, et fait un demi-tour : elle arrive en $J'$, symétrique de $J$ par rapport à $O$ (figure). Quelle distance sépare $J$ et $J'$, en m ?",
        "figure": "a3_enonce",
        "reponses": ["25"],
        "nature": "nombre",
        "unite": "m",
        "acceptees": ["25"],
        "refusees": ["12,5", "6,25", "50"],
        "explication": r"""1. **Le demi-tour** : $J'$ est le symétrique de $J$ par rapport à $O$, donc $O$ est le milieu de $[JJ']$ (figure).
2. **Les deux moitiés** : $OJ' = OJ = 12{,}5$ m, de part et d’autre de $O$.
3. **Additionner** : $JJ' = 2 \times 12{,}5 = 25$ ; on obtient $JJ' = 25$ m, le diamètre de la roue.

::: resultat
$JJ' = 25$ m.
:::

::: attention Erreur fréquente
S’arrêter à mi-chemin : $12{,}5$ m n’est que la distance $OJ$ ; $J$ et $J'$ sont de part et d’autre de $O$, donc $JJ' = 2 \times OJ$.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "multi",
        "niveau": "Entraînement",
        "theme": "Le symétrique au compas",
        "partie": _P[0],
        "enonce": r"Lina a construit au compas le point $G'$, symétrique de $G$ par rapport à $(d)$ : elle a tracé deux arcs passant par $G$, de centres $M$ et $N$ pris sur $(d)$, qui se recoupent en $G'$ (figure). Cocher toutes les affirmations justes.",
        "figure": "a4_enonce",
        "choix": [
            r"$(d)$ est la médiatrice du segment $[GG']$.",
            r"La droite $(GG')$ est perpendiculaire à $(d)$.",
            r"$G'$ est du même côté de $(d)$ que $G$.",
            r"$MG' = MG$ et $NG' = NG$.",
            r"$G'$ est le milieu du segment $[MN]$.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Les arcs** : l’arc de centre $M$ passe par $G$ et par $G'$, donc $MG' = MG$ ; de même, $NG' = NG$ (figure).
2. **La médiatrice** : $M$ et $N$ sont chacun à la même distance de $G$ et de $G'$ ; ils sont donc sur la médiatrice de $[GG']$, qui est la droite $(MN)$, c’est-à-dire $(d)$. Elle est perpendiculaire à $(GG')$.
3. **La position de $G'$** : $G'$ est de l’autre côté de $(d)$, à la même distance que $G$ ; il n’est pas sur $(d)$, donc pas au milieu de $[MN]$.

::: resultat
Vraies : $(d)$ est la médiatrice de $[GG']$ ; $(GG')$ est perpendiculaire à $(d)$ ; $MG' = MG$ et $NG' = NG$.
:::

::: attention Erreur fréquente
Prendre les centres des arcs hors de l’axe : les arcs se recoupent alors en un point qui n’est pas le symétrique ; les deux centres doivent être sur $(d)$.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "associer",
        "niveau": "Approfondissement",
        "theme": "Quatre images du point M",
        "partie": _P[1],
        "enonce": r"Sur le quadrillage, les droites $(d)$, $(h)$ et $(\Delta)$ passent par le point $O$ ; $(\Delta)$ suit les diagonales des carreaux (figure). Associer chaque image du point $M$ à sa position.",
        "figure": "a5_enonce",
        "gauche": [r"Le symétrique de $M$ par rapport à $(d)$", r"Le symétrique de $M$ par rapport à $(h)$",
                   r"L’image de $M$ par le demi-tour de centre $O$", r"Le symétrique de $M$ par rapport à $(\Delta)$"],
        "droite": [r"$6$ carreaux à droite de $M$", r"$4$ carreaux sous $M$", r"$6$ carreaux à droite et $4$ sous $M$",
                   r"$5$ carreaux à droite et $5$ sous $M$"],
        "explication": r"""1. **Les axes $(d)$ et $(h)$** : $M$ est à $3$ carreaux à gauche de $(d)$, donc son symétrique est $3 + 3 = 6$ carreaux à droite de $M$ ; $M$ est à $2$ carreaux au-dessus de $(h)$, donc son symétrique est $2 + 2 = 4$ carreaux sous $M$ (figure).
2. **Le demi-tour de centre $O$** : de $M$ à $O$, $3$ carreaux vers la droite et $2$ vers le bas ; on refait ce chemin à partir de $O$ et on obtient un point $6$ carreaux à droite et $4$ sous $M$.
3. **L’axe en diagonale $(\Delta)$** : on avance perpendiculairement à $(\Delta)$, donc en diagonale : $2{,}5$ carreaux vers la droite et $2{,}5$ vers le bas jusqu’à l’axe, puis autant de l’autre côté : $5$ à droite et $5$ sous $M$.

::: resultat
$(d)$ : $6$ à droite ; $(h)$ : $4$ dessous ; demi-tour : $6$ à droite et $4$ dessous ; $(\Delta)$ : $5$ à droite et $5$ dessous.
:::

::: attention Erreur fréquente
Avec l’axe en diagonale $(\Delta)$, compter horizontalement : on resterait sur la ligne de $M$. Il faut avancer perpendiculairement à l’axe, donc en diagonale.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : propriétés, axes et centres, comparaison
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Un angle après un demi-tour",
        "partie": _P[2],
        "enonce": r"Le triangle $G'H'I'$ est l’image du triangle $GHI$ par le demi-tour de centre $O$, et $\widehat{GHI} = 38^\circ$ (figure). Combien mesure l’angle $\widehat{G'H'I'}$ ?",
        "figure": "b1_enonce",
        "choix": [r"$38^\circ$", r"$142^\circ$", r"$218^\circ$", r"$76^\circ$"],
        "bonne": 0,
        "explication": r"""1. **La propriété** : le demi-tour conserve les angles (figure).
2. **L’angle image** : $\widehat{G'H'I'}$ est l’image de $\widehat{GHI}$ ; la figure a seulement tourné d’un demi-tour.
3. **Conclure** : on obtient $\widehat{G'H'I'} = \widehat{GHI} = 38^\circ$.

::: resultat
$\widehat{G'H'I'} = 38^\circ$.
:::

::: attention Erreur fréquente
Croire que le demi-tour change l’angle : $180^\circ - 38^\circ = 142^\circ$ ou $180^\circ + 38^\circ = 218^\circ$ sont faux ; la figure tourne, mais ses angles ne changent pas.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le losange de Sacha",
        "partie": _P[3],
        "enonce": r"Sacha affirme : « Le losange $KLMN$ (figure) a deux axes de symétrie, ses diagonales $(KM)$ et $(LN)$, et un centre de symétrie, le point commun de ses diagonales. »",
        "figure": "b2_enonce",
        "reponse": True,
        "explication": r"""1. **Les axes** : en pliant le long de $(KM)$, $L$ vient sur $N$ et les deux moitiés se superposent ; de même en pliant le long de $(LN)$, $K$ vient sur $M$ (figure).
2. **Le centre** : les diagonales d’un losange se coupent en leur milieu $O$ ; le demi-tour de centre $O$ échange $K$ et $M$, $L$ et $N$.
3. **Conclure** : on obtient bien deux axes et un centre, comme le dit Sacha.

::: resultat
Vrai : deux axes, $(KM)$ et $(LN)$, et un centre, $O$.
:::

::: attention Erreur fréquente
Prendre pour axes les droites qui joignent les milieux des côtés opposés : ce sont les axes du rectangle, pas ceux du losange.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le périmètre du rectangle image",
        "partie": _P[2],
        "enonce": r"Le rectangle $EFGH$ mesure $5{,}4$ cm sur $2{,}6$ cm. Le rectangle $E'F'G'H'$ est son image par le demi-tour de centre $O$ (figure). Quel est le périmètre de $E'F'G'H'$, en cm ?",
        "figure": "b3_enonce",
        "reponses": ["16"],
        "nature": "nombre",
        "unite": "cm",
        "acceptees": ["16"],
        "refusees": ["14,04", "8", "32"],
        "explication": r"""1. **La propriété** : le demi-tour conserve les longueurs : $E'F' = EF = 5{,}4$ cm et $E'H' = EH = 2{,}6$ cm (figure).
2. **La formule** : le périmètre d’un rectangle est le double de la somme de sa longueur et de sa largeur : $2 \times (5{,}4 + 2{,}6) = 2 \times 8$.
3. **Calculer** : on obtient $16$ cm, le même périmètre que $EFGH$.

::: resultat
Le périmètre de $E'F'G'H'$ est $16$ cm.
:::

::: attention Erreur fréquente
Calculer l’aire, $5{,}4 \times 2{,}6 = 14{,}04$ cm$^2$, ou oublier de doubler : $5{,}4 + 2{,}6 = 8$ cm n’est que la moitié du tour.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Retrouver le centre",
        "partie": _P[4],
        "enonce": r"Le triangle orange $P'Q'R'$ semble être l’image du triangle bleu $PQR$ par un demi-tour (figure). Remettre dans l’ordre les étapes pour le vérifier et trouver le centre.",
        "figure": "b4_enonce",
        "etapes": [
            r"Relier deux points à leurs images : tracer les segments $[PP']$ et $[QQ'].$",
            r"Construire le milieu $I$ de $[PP']$ et le milieu $J$ de $[QQ'].$",
            r"Constater que les deux milieux sont confondus : $I = J.$",
            r"Conclure : $P'Q'R'$ est l’image de $PQR$ par le demi-tour de centre $I.$",
        ],
        "explication": r"""1. **Les segments** : par un demi-tour, chaque point et son image sont de part et d’autre du centre ; on trace donc $[PP']$ et $[QQ']$ (figure).
2. **Les milieux** : le centre d’un demi-tour est le milieu de chaque segment qui joint un point à son image ; on construit $I$ et $J$.
3. **Conclure** : on obtient $I = J$, et $[RR']$ a aussi ce milieu : c’est le demi-tour de centre $I$.

::: resultat
Les segments, leurs milieux, les milieux confondus, puis le demi-tour de centre $I$.
:::

::: attention Erreur fréquente
Chercher un axe de pliage : $P'Q'R'$ n’est pas retourné, il a tourné ; c’est un demi-tour, et son centre est le milieu commun des segments.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Un motif à centre",
        "partie": _P[3],
        "enonce": r"Le motif (figure) est formé d’un rectangle et de deux triangles ; les droites $(d)$ et $(h)$ passent par le centre $O$ du rectangle. Cocher toutes les affirmations justes.",
        "figure": "b5_enonce",
        "choix": [
            r"$O$ est un centre de symétrie du motif.",
            r"$(d)$ est un axe de symétrie du motif.",
            r"$(h)$ est un axe de symétrie du motif.",
            r"Le rectangle seul a deux axes de symétrie, $(d)$ et $(h)$.",
            r"Si on efface le triangle du bas, $O$ reste un centre de symétrie du motif.",
        ],
        "bonnes": [0, 3],
        "explication": r"""1. **Le centre** : par le demi-tour de centre $O$, le rectangle retombe sur lui-même et le triangle du haut vient exactement sur celui du bas (figure) : $O$ est un centre de symétrie du motif.
2. **Les axes** : en pliant le long de $(d)$, le triangle du haut tombe en haut à droite (en orange), où il n’y a rien ; avec $(h)$, il tomberait en bas à gauche : ni $(d)$ ni $(h)$ n’est un axe du motif, alors que ce sont les deux axes du rectangle seul.
3. **Sans le triangle du bas** : l’image du triangle du haut ne serait plus dans le motif ; $O$ ne serait plus un centre de symétrie.

::: resultat
Vraies : $O$ est un centre de symétrie du motif ; le rectangle seul a deux axes, $(d)$ et $(h)$.
:::

::: attention Erreur fréquente
Croire qu’une figure qui a un centre de symétrie a forcément un axe : ce motif, comme le parallélogramme, a un centre sans axe.
:::""",
        "figure_corrige": "b5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Symétrie axiale et demi-tour",
        "intro": "Placer le symétrique d’un point par rapport à une droite ou par rapport à un point, sur quadrillage et au compas.",
        "duree": 6,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Propriétés, axes, centres et comparaison",
        "intro": "Utiliser ce que conserve le demi-tour, reconnaître axes et centres de symétrie et distinguer les deux symétries.",
        "duree": 6,
        "parties": _P[2:5],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    EXERCICE,
]}
