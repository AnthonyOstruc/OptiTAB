# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Angles et bissectrices » (6e, notion 141).

Format : format_v1/QUIZ.md ; de la 6e au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours (consignes
des 03 et 04/12), puis l'épreuve de synthèse (exercice.py).
Figures : figures/figures.py (angles dessinés à leur vraie mesure, sommet et côtés nommés, calques superposés,
rapporteur gradué degré par degré avec ses deux graduations, natures des angles, bissectrice, droites sécantes,
parts de pizza).
Vérifications : verif_quiz.py (chaque angle dessiné est mesuré sur les coordonnées et comparé à la mesure annoncée,
lectures au rapporteur recalculées sur les deux graduations, natures, sommes, angles opposés et supplémentaires,
bissectrices, programme de construction exécuté dans tous les ordres, appariements uniques).
Parties = sections I à VI du cours (cours_*.txt) ; quiz _P[0:3] et _P[3:6].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_141", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 141,
    "titre": "Angles et bissectrices",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : nommer, comparer, mesurer
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Nommer un angle",
        "partie": _P[0],
        "enonce": r"Comment peut-on nommer l'angle marqué sur la figure ?",
        "figure": "a1_enonce",
        "choix": [r"$\widehat{NIP}$", r"$\widehat{INP}$", r"$\widehat{NPI}$", r"$\widehat{IPN}$"],
        "bonne": 0,
        "explication": r"""1. **Le sommet** : les deux côtés de l'angle partent du point $I$ ; c'est le sommet (figure).
2. **Les côtés** : ce sont les demi-droites $[IN)$ et $[IP)$ ; on prend un point sur chaque côté, $N$ et $P$.
3. **Écrire** : la lettre du sommet se place au milieu : $\widehat{NIP}$ (ou $\widehat{PIN}$).

::: resultat
L'angle se nomme $\widehat{NIP}$.
:::

::: attention Erreur fréquente
Écrire les lettres dans l'ordre de lecture, comme $\widehat{INP}$ : cette écriture désigne un angle de sommet $N$, pas $I$.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Comparer par superposition",
        "partie": _P[1],
        "enonce": r"Sur la figure, les côtés de $\widehat{H}$ sont bien plus longs que ceux de $\widehat{J}$. Un calque de $\widehat{J}$ se superpose exactement à $\widehat{H}$ (sommet sur sommet, côtés sur côtés). Donc $\widehat{H}$ et $\widehat{J}$ ont la même mesure.",
        "figure": "a2_enonce",
        "reponse": True,
        "explication": r"""1. **Comparer par superposition** : on pose le calque de $\widehat{J}$ sur $\widehat{H}$, sommet sur sommet et un côté sur un côté (figure).
2. **Observer l'autre côté** : il tombe exactement sur l'autre côté de $\widehat{H}$ ; les deux angles ont la même ouverture.
3. **Conclure** : deux angles qui se superposent sont égaux ; la longueur des traits ne compte pas.

::: resultat
Vrai : $\widehat{H}$ et $\widehat{J}$ ont la même mesure.
:::

::: attention Erreur fréquente
Croire que l'angle aux côtés les plus longs est le plus grand : seule compte l'ouverture entre les côtés.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Lire un rapporteur",
        "partie": _P[2],
        "enonce": r"Le rapporteur est posé sur l'angle $\widehat{aEb}$ (figure). Quelle est la mesure de cet angle ?",
        "figure": "a3_enonce",
        "nature": "nombre",
        "reponses": ["170"],
        "acceptees": ["170"],
        "refusees": ["10", "190", "350"],
        "placeholder": "mesure",
        "unite": "°",
        "explication": r"""1. **Estimer** : l'ouverture dépasse largement l'angle droit ; l'angle est obtus, presque plat : sa mesure est entre $90^\circ$ et $180^\circ$ (figure).
2. **Choisir la graduation** : le côté $[Ea)$ est sur le $0$ de la graduation **intérieure** (à gauche) ; on suit cette graduation.
3. **Lire** : en suivant la graduation intérieure depuis $0$, le côté $[Eb)$ arrive sur $170$ ; c'est cohérent avec l'estimation (obtus, presque plat).

::: resultat
$\widehat{aEb} = 170^\circ$.
:::

::: attention Erreur fréquente
Lire $10^\circ$ sur la graduation extérieure : elle ne part pas de $0$ sur le côté $[Ea)$ ; d'ailleurs $10^\circ$ serait un angle aigu.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Nature d'un angle",
        "partie": _P[2],
        "enonce": r"Associer chaque mesure d'angle à la nature de l'angle.",
        "gauche": [r"$88^\circ$", r"$94^\circ$", r"$180^\circ$", r"$90^\circ$"],
        "droite": [r"aigu", r"obtus", r"plat", r"droit"],
        "explication": r"""1. **Les repères** : aigu entre $0^\circ$ et $90^\circ$ ; droit $= 90^\circ$ ; obtus entre $90^\circ$ et $180^\circ$ ; plat $= 180^\circ$ (figure).
2. **Comparer à $90^\circ$** : $88 < 90$, l'angle est aigu ; $94 > 90$ (et $94 < 180$), il est obtus.
3. **Les mesures exactes** : $90^\circ$ est un angle droit, $180^\circ$ un angle plat.

::: resultat
$88^\circ$ : aigu ; $94^\circ$ : obtus ; $180^\circ$ : plat ; $90^\circ$ : droit.
:::

::: attention Erreur fréquente
Dire « droit » pour $88^\circ$ ou $94^\circ$ parce qu'ils en sont proches : un angle droit mesure exactement $90^\circ$.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Comparer et estimer",
        "partie": _P[1],
        "enonce": r"Voici deux angles $\widehat{P}$ et $\widehat{Q}$ (figure). Cocher les affirmations justes.",
        "figure": "a5_enonce",
        "choix": [
            r"$\widehat{Q}$ est un angle obtus",
            r"$\widehat{P}$ est plus petit que la moitié d'un angle droit",
            r"Posé sur $\widehat{Q}$ (sommet sur sommet, un côté sur un côté), le calque de $\widehat{P}$ reste à l'intérieur de $\widehat{Q}$",
            r"$\widehat{P}$ est plus grand que $\widehat{Q}$, car ses côtés sont plus longs",
            r"$\widehat{Q}$ est plus petit qu'un angle droit",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Comparer à l'angle droit** : l'ouverture de $\widehat{Q}$ dépasse celle du coin d'une feuille, il est obtus ; celle de $\widehat{P}$ ne remplit même pas la moitié d'un angle droit (figure).
2. **Superposer** : le calque de $\widehat{P}$, posé sur $\widehat{Q}$, reste à l'intérieur : $\widehat{P}$ est plus petit que $\widehat{Q}$.
3. **Les côtés** : ceux de $\widehat{P}$ sont plus longs, mais la longueur des traits ne change pas l'ouverture.

::: resultat
Justes : $\widehat{Q}$ est obtus ; $\widehat{P}$ est plus petit que la moitié d'un angle droit ; le calque de $\widehat{P}$ reste à l'intérieur de $\widehat{Q}$.
:::

::: attention Erreur fréquente
Juger un angle à la longueur de ses côtés : on compare les ouvertures, par superposition ou avec le coin d'une feuille.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : construire, angles associés, bissectrice
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La bissectrice",
        "partie": _P[5],
        "enonce": r"La demi-droite $[Kc)$ est la bissectrice de l'angle $\widehat{aKb}$, qui mesure $156^\circ$. Combien mesure l'angle $\widehat{aKc}$ ?",
        "choix": [r"$78^\circ$", r"$312^\circ$", r"$156^\circ$", r"$102^\circ$"],
        "bonne": 0,
        "explication": r"""1. **La définition** : la bissectrice partage l'angle en deux angles adjacents de même mesure (figure).
2. **Prendre la moitié** : $\widehat{aKc} = 156^\circ \div 2$.
3. **Calculer** : $156 \div 2 = 78$ ; contrôle : $78^\circ + 78^\circ = 156^\circ$.

::: resultat
$\widehat{aKc} = 78^\circ$.
:::

::: attention Erreur fréquente
Doubler la mesure ($312^\circ$) : la bissectrice coupe l'angle en deux, chaque moitié est plus petite que l'angle entier.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Angles opposés par le sommet",
        "partie": _P[4],
        "enonce": r"Deux droites sécantes en $O$ forment un angle de $62^\circ$. L'angle opposé par le sommet à cet angle mesure $118^\circ$.",
        "reponse": False,
        "explication": r"""1. **Les angles opposés par le sommet** : leurs côtés sont dans le prolongement l'un de l'autre (figure).
2. **La propriété** : deux angles opposés par le sommet ont la même mesure ; l'angle opposé mesure donc $62^\circ$.
3. **D'où vient $118^\circ$** : $180^\circ - 62^\circ = 118^\circ$ est la mesure des deux autres angles, adjacents et supplémentaires à celui de $62^\circ$.

::: resultat
Faux : l'angle opposé par le sommet mesure $62^\circ$ ; $118^\circ$ est la mesure d'un angle adjacent.
:::

::: attention Erreur fréquente
Confondre « opposé par le sommet » et « supplémentaire » : l'angle opposé a la même mesure, l'angle voisin complète à $180^\circ$.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Angles supplémentaires",
        "partie": _P[4],
        "enonce": r"Les points $M$, $I$ et $N$ sont alignés dans cet ordre, et $\widehat{MIP} = 57^\circ$ (figure). Combien mesure l'angle $\widehat{PIN}$ ?",
        "figure": "b3_enonce",
        "nature": "nombre",
        "reponses": ["123"],
        "acceptees": ["123"],
        "refusees": ["57", "33", "303", "133"],
        "placeholder": "mesure",
        "unite": "°",
        "explication": r"""1. **Un angle plat** : $M$, $I$ et $N$ sont alignés, $I$ au milieu, donc $\widehat{MIN}$ est un angle plat de $180^\circ$ (figure).
2. **Deux angles adjacents** : $[IP)$ partage cet angle plat en $\widehat{MIP}$ et $\widehat{PIN}$, qui sont supplémentaires.
3. **Calculer** : $\widehat{PIN} = 180^\circ - 57^\circ = 123^\circ$ ; contrôle : $57 + 123 = 180$.

::: resultat
$\widehat{PIN} = 123^\circ$.
:::

::: attention Erreur fréquente
Soustraire à $90^\circ$ ($33^\circ$) : les deux angles forment un angle plat ($180^\circ$), pas un angle droit.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Construire un angle",
        "partie": _P[3],
        "enonce": r"On veut construire l'angle $\widehat{rDs}$ de mesure $149^\circ$. Ranger les étapes dans l'ordre.",
        "etapes": [
            r"Tracer la demi-droite $[Dr).$",
            r"Poser le rapporteur : centre sur $D$, zéro sur $[Dr).$",
            r"Sur la graduation qui part de ce zéro, marquer une croix à $149^\circ.$",
            r"Par la croix, tracer la demi-droite $[Ds).$",
            r"Contrôler que l'angle est obtus : $149^\circ > 90^\circ.$",
        ],
        "explication": r"""1. **Un premier côté** : on ne peut poser le rapporteur que sur un côté déjà tracé ; on commence par $[Dr)$ (figure).
2. **Le rapporteur puis la croix** : centre sur le sommet $D$ et zéro sur $[Dr)$, puis croix à $149$ sur la graduation qui part de ce zéro.
3. **Finir** : on trace $[Ds)$ par la croix, puis on contrôle : $149^\circ$ est entre $90^\circ$ et $180^\circ$, l'angle doit paraître obtus.

::: resultat
$[Dr)$, puis le rapporteur, puis la croix à $149^\circ$, puis $[Ds)$, puis le contrôle.
:::

::: attention Erreur fréquente
Marquer la croix sur l'autre graduation : on obtiendrait un angle de $31^\circ$, aigu, et le contrôle montrerait l'erreur.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Droites sécantes",
        "partie": _P[4],
        "enonce": r"Les droites $(PR)$ et $(QT)$ se coupent en $O$, et $\widehat{POQ} = 52^\circ$ (figure). Cocher les affirmations justes.",
        "figure": "b5_enonce",
        "choix": [
            r"$\widehat{ROT} = 52^\circ$",
            r"$\widehat{QOR} = 128^\circ$",
            r"$\widehat{POQ}$ et $\widehat{QOR}$ sont adjacents et supplémentaires",
            r"$\widehat{POQ}$ et $\widehat{QOR}$ sont opposés par le sommet",
            r"$\widehat{TOP} = 52^\circ$",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Opposés par le sommet** : $\widehat{POQ}$ et $\widehat{ROT}$ ont leurs côtés dans le prolongement l'un de l'autre, donc $\widehat{ROT} = 52^\circ$ (figure).
2. **Supplémentaires** : $\widehat{POQ}$ et $\widehat{QOR}$ ont le côté $[OQ)$ en commun et forment l'angle plat $\widehat{POR}$ : $\widehat{QOR} = 180^\circ - 52^\circ = 128^\circ$.
3. **L'angle $\widehat{TOP}$** : il est opposé par le sommet à $\widehat{QOR}$, il mesure $128^\circ$, pas $52^\circ$.

::: resultat
Justes : $\widehat{ROT} = 52^\circ$ ; $\widehat{QOR} = 128^\circ$ ; $\widehat{POQ}$ et $\widehat{QOR}$ sont adjacents et supplémentaires.
:::

::: attention Erreur fréquente
Croire que deux angles voisins sont opposés par le sommet : des angles opposés n'ont aucun côté commun.
:::""",
        "figure_corrige": "b5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Nommer, comparer et mesurer",
        "intro": "Nommer un angle par son sommet, comparer des ouvertures par superposition, lire un rapporteur et reconnaître la nature d'un angle.",
        "duree": 6,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Construire, angles associés et bissectrice",
        "intro": "Construire un angle au rapporteur, utiliser les angles supplémentaires et opposés par le sommet, et la bissectrice d'un angle.",
        "duree": 6,
        "parties": _P[3:6],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    EXERCICE,
]}
