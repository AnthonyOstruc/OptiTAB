# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Angles et droites parallèles » (5e, notion 273).

Format : format_v1/QUIZ.md ; en 5e, 2 quiz de 5 questions qui couvrent ensemble tout le cours, puis l'épreuve de
synthèse (exercice.py) — consigne du 2026-12-05.
Figures : figures/figures.py (angle à nommer, rapporteurs, angles adjacents, droites sécantes, angles
alternes-internes et correspondants, plan du quartier).
Vérifications : verif_quiz.py (chaque angle dessiné recalculé sur les coordonnées des figures, égalités des
corrigés recalculées, positions des angles testées, données absentes des sources).
Parties = sections I à V du cours (cours_268.txt) ; quiz _P[0:2] et _P[2:5].
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_273", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 273,
    "titre": "Angles et droites parallèles",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : nommer, mesurer, calculer des angles
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "L’angle de sommet L",
        "partie": _P[0],
        "enonce": r"Sur la figure, un angle est marqué par un arc. Comment se nomme cet angle ?",
        "figure": "a1_enonce",
        "choix": [r"$\widehat{KLM}$", r"$\widehat{LKM}$", r"$\widehat{KML}$", r"$\widehat{LMK}$"],
        "bonne": 0,
        "explication": r"""1. **Repérer le sommet** : l’arc est tracé en $L$, d’où partent les deux demi-droites $[LK)$ et $[LM)$ (figure).
2. **Placer le sommet au milieu** : on écrit un point de chaque côté, $K$ et $M$, et le sommet $L$ au milieu, sous le chapeau.
3. **Conclure** : on obtient $\widehat{KLM}$, que l’on peut aussi écrire $\widehat{MLK}$.

::: resultat
L’angle se nomme $\widehat{KLM}$ (ou $\widehat{MLK}$).
:::

::: attention Erreur fréquente
Écrire le sommet en premier : $\widehat{LKM}$ désigne un angle de sommet $K$, car la lettre du milieu est toujours le sommet.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le rapporteur de Malo",
        "partie": _P[0],
        "enonce": r"Malo mesure l’angle $\widehat{xOy}$ avec son rapporteur (figure). Il lit $131^\circ$ et affirme : « l’angle $\widehat{xOy}$ mesure $131^\circ$ ».",
        "figure": "a2_enonce",
        "reponse": False,
        "explication": r"""1. **Repérer le zéro utilisé** : la demi-droite $[Ox)$ passe par le $0$ de la graduation intérieure (figure).
2. **Lire sur la même graduation** : en suivant la graduation intérieure depuis ce $0$, la demi-droite $[Oy)$ passe à $49^\circ$.
3. **Contrôler à l’œil** : l’angle est plus petit qu’un angle droit, il est aigu ; il ne peut pas mesurer $131^\circ$.

::: resultat
Faux : l’angle $\widehat{xOy}$ mesure $49^\circ$ ; $131^\circ$ se lit sur l’autre graduation.
:::

::: attention Erreur fréquente
Lire sur la graduation qui ne part pas de $0$ sur $[Ox)$ : on obtient $180^\circ - 49^\circ = 131^\circ$. Avant de lire, on regarde si l’angle est aigu ou obtus.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le complément d’un angle",
        "partie": _P[1],
        "enonce": r"Sur la figure, l’angle $\widehat{ROT}$ est droit et $\widehat{ROS} = 37^\circ$. Quelle est la mesure de l’angle $\widehat{SOT}$, en degrés ?",
        "figure": "a3_enonce",
        "reponses": ["53"],
        "nature": "nombre",
        "unite": "°",
        "acceptees": ["53"],
        "refusees": ["143", "37", "127"],
        "explication": r"""1. **Repérer les angles adjacents** : $\widehat{ROS}$ et $\widehat{SOT}$ ont le même sommet $O$ et le côté commun $[OS)$ ; ensemble, ils forment l’angle droit $\widehat{ROT}$ (figure).
2. **Écrire l’égalité** : $\widehat{ROS} + \widehat{SOT} = 90^\circ$, donc $\widehat{SOT} = 90^\circ - 37^\circ$.
3. **Calculer** : on obtient $\widehat{SOT} = 53^\circ$ ; contrôle : $37^\circ + 53^\circ = 90^\circ$.

::: resultat
$\widehat{SOT} = 53^\circ$.
:::

::: attention Erreur fréquente
Soustraire à $180^\circ$ au lieu de $90^\circ$ : on obtient $143^\circ$, plus que l’angle droit qui contient $\widehat{SOT}$. Deux angles qui forment ensemble un angle droit sont complémentaires.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "multi",
        "niveau": "Entraînement",
        "theme": "Complémentaires ou supplémentaires ?",
        "partie": _P[1],
        "enonce": r"Cocher toutes les affirmations justes.",
        "choix": [
            r"Deux angles de $119^\circ$ et $51^\circ$ sont supplémentaires.",
            r"Deux angles de $46^\circ$ et $44^\circ$ sont complémentaires.",
            r"Le supplément d’un angle de $63^\circ$ mesure $117^\circ$.",
            r"Deux angles adjacents sont toujours complémentaires.",
            r"Le complément d’un angle de $29^\circ$ mesure $61^\circ$.",
        ],
        "bonnes": [1, 2, 4],
        "explication": r"""1. **Les deux définitions** : deux angles sont complémentaires si leur somme vaut $90^\circ$, supplémentaires si elle vaut $180^\circ$ (figure).
2. **Calculer chaque somme** : $46^\circ + 44^\circ = 90^\circ$ ; $63^\circ + 117^\circ = 180^\circ$ ; $90^\circ - 29^\circ = 61^\circ$ ; mais $119^\circ + 51^\circ = 170^\circ$, pas $180^\circ$.
3. **Le mot « adjacents »** : il parle de la position (même sommet, un côté commun), pas de la somme ; deux angles adjacents peuvent mesurer $30^\circ$ et $20^\circ$.

::: resultat
Vraies : $46^\circ$ et $44^\circ$ sont complémentaires ; le supplément de $63^\circ$ est $117^\circ$ ; le complément de $29^\circ$ est $61^\circ$.
:::

::: attention Erreur fréquente
Confondre complément et supplément : le complément de $29^\circ$ est $90^\circ - 29^\circ = 61^\circ$, son supplément est $180^\circ - 29^\circ = 151^\circ$.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "associer",
        "niveau": "Approfondissement",
        "theme": "Quatre angles autour du point O",
        "partie": _P[1],
        "enonce": r"Sur la figure, les points $E$, $O$ et $H$ sont alignés, l’angle $\widehat{FOG}$ est droit et $\widehat{EOF} = 54^\circ$. Associer chaque angle à sa mesure.",
        "figure": "a5_enonce",
        "gauche": [r"$\widehat{GOH}$", r"$\widehat{EOG}$", r"$\widehat{FOH}$", r"Le complément de $\widehat{GOH}$"],
        "droite": [r"$36^\circ$", r"$144^\circ$", r"$126^\circ$", r"$54^\circ$"],
        "explication": r"""1. **L’angle plat** : $E$, $O$ et $H$ sont alignés, donc $\widehat{EOF} + \widehat{FOG} + \widehat{GOH} = 180^\circ$ (figure).
2. **Calculer $\widehat{GOH}$** : $180^\circ - 54^\circ - 90^\circ = 36^\circ$.
3. **Additionner des angles adjacents** : $\widehat{EOG} = 54^\circ + 90^\circ = 144^\circ$ et $\widehat{FOH} = 90^\circ + 36^\circ = 126^\circ$ ; enfin, le complément de $\widehat{GOH}$ vaut $90^\circ - 36^\circ = 54^\circ$.

::: resultat
$\widehat{GOH} = 36^\circ$ ; $\widehat{EOG} = 144^\circ$ ; $\widehat{FOH} = 126^\circ$ ; le complément de $\widehat{GOH}$ mesure $54^\circ$.
:::

::: attention Erreur fréquente
Oublier l’angle droit dans l’angle plat : $180^\circ - 54^\circ = 126^\circ$ donne $\widehat{FOH}$, pas $\widehat{GOH}$.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : opposés par le sommet, sécante, parallèles
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Deux droites qui se coupent",
        "partie": _P[2],
        "enonce": r"Les droites $(IJ)$ et $(KL)$ se coupent en $O$, et $\widehat{IOK} = 47^\circ$ (figure). Combien mesure l’angle $\widehat{JOL}$ ?",
        "figure": "b1_enonce",
        "choix": [r"$47^\circ$", r"$133^\circ$", r"$43^\circ$", r"$94^\circ$"],
        "bonne": 0,
        "explication": r"""1. **Repérer la position** : $\widehat{IOK}$ et $\widehat{JOL}$ ont le même sommet $O$, et leurs côtés se prolongent : $[OJ)$ prolonge $[OI)$, $[OL)$ prolonge $[OK)$ (figure).
2. **Appliquer la propriété** : deux angles opposés par le sommet ont la même mesure.
3. **Conclure** : on obtient $\widehat{JOL} = \widehat{IOK} = 47^\circ$.

::: resultat
$\widehat{JOL} = 47^\circ$.
:::

::: attention Erreur fréquente
Calculer $180^\circ - 47^\circ = 133^\circ$ : c’est la mesure des angles voisins, comme $\widehat{IOL}$ (double arc), pas celle de l’angle opposé.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Les angles 1 et 2",
        "partie": _P[3],
        "enonce": r"Sur la figure, la sécante $(s)$ coupe les droites $(d)$ et $(e)$, qui ne sont pas parallèles. Léo affirme : « les angles $1$ et $2$ sont alternes-internes ».",
        "figure": "b2_enonce",
        "reponse": True,
        "explication": r"""1. **Entre les deux droites** : l’angle $1$, en $A$, est sous $(d)$ ; l’angle $2$, en $B$, est au-dessus de $(e)$ ; tous deux sont dans la bande entre $(d)$ et $(e)$ (figure).
2. **De part et d’autre de la sécante** : l’angle $1$ est à gauche de $(s)$, l’angle $2$ est à droite.
3. **Conclure** : entre les deux droites et de part et d’autre de $(s)$, ce sont des angles alternes-internes ; le nom dépend seulement de leur position.

::: resultat
Vrai : les angles $1$ et $2$ sont alternes-internes.
:::

::: attention Erreur fréquente
Croire que des angles alternes-internes n’existent qu’avec des droites parallèles : la position suffit pour les nommer ; c’est leur égalité qui demande des droites parallèles.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "L’angle manquant en B",
        "partie": _P[4],
        "enonce": r"Sur la figure, les droites $(d)$ et $(e)$ sont parallèles ; la sécante $(s)$ les coupe en $A$ et en $B$. L’angle marqué en $A$ mesure $59^\circ$. Quelle est la mesure, en degrés, de l’angle marqué d’un point d’interrogation ?",
        "figure": "b3_enonce",
        "reponses": ["121"],
        "nature": "nombre",
        "unite": "°",
        "acceptees": ["121"],
        "refusees": ["59", "31", "149"],
        "explication": r"""1. **Trouver l’angle correspondant** : en $B$, l’angle au-dessus de $(e)$ et à droite de $(s)$ occupe la même position que l’angle de $59^\circ$ en $A$ ; ce sont des angles correspondants (figure).
2. **Utiliser le parallélisme** : $(d) \parallel (e)$, donc ces angles correspondants ont la même mesure, $59^\circ$.
3. **L’angle plat** : l’angle cherché et cet angle de $59^\circ$ forment un angle plat sur $(e)$ ; on obtient $180^\circ - 59^\circ = 121^\circ$.

::: resultat
L’angle cherché mesure $121^\circ$.
:::

::: attention Erreur fréquente
Répondre $59^\circ$ en prenant l’angle cherché pour le correspondant : il est sous $(e)$, pas au-dessus ; il est obtus, il ne peut pas mesurer $59^\circ$.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Prouver que deux droites sont parallèles",
        "partie": _P[4],
        "enonce": r"Sur la figure, la sécante $(s)$ coupe $(d)$ en $U$ et $(e)$ en $V$ ; les deux angles marqués mesurent $74^\circ$. Remettre dans l’ordre les étapes de la démonstration.",
        "figure": "b4_enonce",
        "etapes": [
            r"Repérer la position des angles : entre $(d)$ et $(e)$, de part et d’autre de $(s)$, de sommets $U$ et $V.$",
            r"On sait que ces deux angles alternes-internes mesurent tous les deux $74^\circ.$",
            r"Or, si deux droites coupées par une sécante forment deux angles alternes-internes de même mesure, alors elles sont parallèles : ici, $74^\circ = 74^\circ.$",
            r"Donc les droites $(d)$ et $(e)$ sont parallèles : $(d) \parallel (e).$",
        ],
        "explication": r"""1. **Situer les angles** : ils sont entre $(d)$ et $(e)$ et de part et d’autre de $(s)$ ; ce sont des angles alternes-internes (figure).
2. **Données, propriété, conclusion** : on écrit d’abord ce que l’on sait, puis la propriété « si deux angles alternes-internes ont la même mesure, alors les droites sont parallèles », enfin la conclusion.
3. **Conclure** : on obtient $(d) \parallel (e)$.

::: resultat
Repérer les angles alternes-internes, écrire leurs mesures, citer la propriété, conclure : $(d) \parallel (e)$.
:::

::: attention Erreur fréquente
Citer la propriété à l’envers : « si deux droites sont parallèles, alors les angles alternes-internes ont la même mesure » sert à calculer un angle, pas à prouver que des droites sont parallèles.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Les quatre angles en B",
        "partie": _P[4],
        "enonce": r"Sur la figure, $(d) \parallel (e)$ ; la sécante $(s)$ coupe $(d)$ en $A$ et $(e)$ en $B$, et l’angle marqué en $A$ mesure $69^\circ$. Les quatre angles de sommet $B$ sont numérotés de $1$ à $4$. Cocher toutes les affirmations justes.",
        "figure": "b5_enonce",
        "choix": [
            r"L’angle $1$ et l’angle marqué en $A$ sont correspondants, donc l’angle $1$ mesure $69^\circ$.",
            r"Les angles $1$ et $2$ sont supplémentaires.",
            r"L’angle $2$ mesure $69^\circ$.",
            r"L’angle $3$ mesure $69^\circ$.",
            r"L’angle $4$ et l’angle marqué en $A$ sont alternes-internes.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Correspondants** : l’angle $1$ est au-dessus de $(e)$ et à droite de $(s)$, comme l’angle de $69^\circ$ par rapport à $(d)$ en $A$ ; avec $(d) \parallel (e)$, il mesure $69^\circ$ (figure).
2. **Opposés et supplémentaires** : l’angle $3$ est opposé par le sommet à l’angle $1$, il mesure $69^\circ$ ; les angles $1$ et $2$ forment un angle plat, donc l’angle $2$ mesure $180^\circ - 69^\circ = 111^\circ$, comme l’angle $4$.
3. **Alternes-internes ?** : l’angle $4$ est sous $(e)$, hors de la bande entre les deux droites, et du même côté de $(s)$ que l’angle en $A$ ; ces angles ne sont pas alternes-internes.

::: resultat
Vraies : l’angle $1$ et l’angle en $A$ sont correspondants ; les angles $1$ et $2$ sont supplémentaires ; l’angle $3$ mesure $69^\circ$.
:::

::: attention Erreur fréquente
Donner $69^\circ$ aux quatre angles : autour du point $B$, il n’y a que deux mesures, $69^\circ$ et $111^\circ$, dont la somme vaut $180^\circ$.
:::""",
        "figure_corrige": "b5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Mesurer et calculer des angles",
        "intro": "Nommer un angle, le mesurer au rapporteur, puis calculer avec les angles complémentaires et supplémentaires.",
        "duree": 6,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Sécantes et droites parallèles",
        "intro": "Angles opposés par le sommet, angles alternes-internes et correspondants : calculer un angle et prouver que deux droites sont parallèles.",
        "duree": 6,
        "parties": _P[2:5],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    EXERCICE,
]}
