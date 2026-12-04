# -*- coding: utf-8 -*-
r"""Épreuve de synthèse du chapitre « Triangles et cercle circonscrit » (6e, notion 142).
De la 6e au CE1 : 2 quiz de cours puis cette épreuve (numéro 4). Trois refuges de montagne reliés par des sentiers :
nature du triangle, angles à la base, méthode de construction, triangle rectangle, emplacement d'une antenne à la même
distance des trois refuges (cercle circonscrit), triangle équilatéral accolé, distance impossible.
Les huit questions couvrent les quatre parties du cours. Données différentes du cours, des exercices et de la fiche.
Tout est recalculé par verif_quiz.py.
"""
PARTIES = [
    "Vocabulaire et triangles particuliers",
    "Construire un triangle",
    "Les angles d'un triangle",
    "Médiatrices et cercle circonscrit",
]
_I, _II, _III, _IV = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : trois refuges et une antenne",
    "intro": "Une épreuve en 8 questions autour de trois refuges de montagne : nature d'un triangle, angles, construction, longueurs possibles et cercle circonscrit.",
    "duree": 15,
    "parties": PARTIES,
    "contexte": r"""Dans un parc de montagne, trois refuges $A$, $B$ et $C$ sont reliés par des sentiers en ligne droite. On sait que $AB = AC = 7{,}3\ \text{km}$ et que l'angle entre les sentiers, au refuge $A$, mesure $\widehat{BAC} = 54^\circ$.""",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "La nature du triangle",
            "partie": _I,
            "enonce": r"Quelle est la nature du triangle $ABC$ ?",
            "choix": [r"Isocèle en $A$", r"Équilatéral", r"Rectangle en $A$", r"Isocèle en $B$"],
            "bonne": 0,
            "explication": r"""1. **Les données** : $AB = AC = 7{,}3\ \text{km}$ ; le triangle a deux côtés égaux (figure).
2. **Le sommet principal** : les deux côtés égaux partent de $A$ ; le triangle est isocèle en $A$, de base $[BC]$.
3. **Éliminer** : $\widehat{BAC} = 54^\circ$ n'est ni $60^\circ$ ni $90^\circ$ ; le triangle n'est ni équilatéral (trois angles de $60^\circ$) ni rectangle en $A$.

::: resultat
Le triangle $ABC$ est isocèle en $A$.
:::

::: attention Erreur fréquente
Dire « isocèle en $B$ » : le sommet principal est le point d'où partent les deux côtés égaux, ici $A$.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Les angles à la base",
            "partie": _III,
            "enonce": r"Les angles $\widehat{ABC}$ et $\widehat{ACB}$ mesurent chacun $63^\circ$.",
            "reponse": True,
            "explication": r"""1. **Isocèle en $A$** : les angles à la base $\widehat{ABC}$ et $\widehat{ACB}$ sont égaux (figure).
2. **Calculer** : $180^\circ - 54^\circ = 126^\circ$ pour les deux, puis $126^\circ \div 2 = 63^\circ$ chacun.
3. **Contrôler** : $54 + 63 + 63 = 180$.

::: resultat
Vrai : $\widehat{ABC}$ et $\widehat{ACB}$ mesurent chacun $63^\circ$.
:::

::: attention Erreur fréquente
Partager $180^\circ$ en trois ($60^\circ$) : cela ne vaut que pour un triangle équilatéral.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Reproduire le triangle",
            "partie": _II,
            "enonce": r"Pour reproduire le triangle $ABC$ sur une carte ($1\ \text{cm}$ pour $1\ \text{km}$), on utilise seulement $AB$, $AC$ et $\widehat{BAC}$. Quelle méthode de construction est-ce ?",
            "choix": [
                r"Deux longueurs et l'angle compris",
                r"Trois longueurs",
                r"Une longueur et les deux angles adjacents",
                r"Aucune : ces données ne suffisent pas",
            ],
            "bonne": 0,
            "explication": r"""1. **Les données** : deux longueurs, $AB$ et $AC$, et un angle, $\widehat{BAC}$ (figure).
2. **L'angle compris** : $\widehat{BAC}$ a pour sommet $A$ et pour côtés $[AB]$ et $[AC]$ : il est compris entre les deux longueurs.
3. **La construction** : tracer $[AB]$ de $7{,}3\ \text{cm}$, l'angle de $54^\circ$ en $A$, placer $C$ à $7{,}3\ \text{cm}$ de $A$, puis tracer $[BC]$.

::: resultat
Deux longueurs et l'angle compris.
:::

::: attention Erreur fréquente
Choisir « trois longueurs » : $BC$ n'est pas donné ; on le mesure une fois le triangle construit.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Un triangle rectangle",
            "partie": _III,
            "enonce": r"Un quatrième refuge $D$ est placé de sorte que le triangle $ABD$ est rectangle en $D$, avec $\widehat{DAB} = 37^\circ$. Combien mesure l'angle $\widehat{ABD}$ ?",
            "nature": "nombre",
            "reponses": ["53"],
            "acceptees": ["53"],
            "refusees": ["143", "37", "63"],
            "placeholder": "mesure",
            "unite": "°",
            "explication": r"""1. **Triangle rectangle** : l'angle droit est en $D$ ; les deux angles aigus $\widehat{DAB}$ et $\widehat{ABD}$ ont pour somme $90^\circ$ (figure).
2. **Calculer** : $\widehat{ABD} = 90^\circ - 37^\circ = 53^\circ$.
3. **Contrôler** : $90 + 37 + 53 = 180$.

::: resultat
$\widehat{ABD} = 53^\circ$.
:::

::: attention Erreur fréquente
Calculer $180^\circ - 37^\circ = 143^\circ$ : on oublie l'angle droit en $D$, qui compte dans les $180^\circ$.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Placer l'antenne",
            "partie": _IV,
            "enonce": r"On veut installer une antenne $O$ à la même distance des trois refuges. Où faut-il la placer ?",
            "choix": [
                r"Au point de concours des médiatrices de $[AB]$ et de $[AC]$",
                r"Au milieu de $[BC]$",
                r"Au point de concours des bissectrices de $\widehat{ABC}$ et de $\widehat{ACB}$",
                r"Au milieu de $[AB]$",
            ],
            "bonne": 0,
            "explication": r"""1. **Même distance de deux refuges** : les points à la même distance de $A$ et de $B$ sont sur la médiatrice de $[AB]$ (figure).
2. **Des trois refuges** : sur la médiatrice de $[AB]$ et sur celle de $[AC]$, on a $OA = OB$ et $OA = OC$.
3. **Conclure** : l'antenne est au point de concours des médiatrices, le centre du cercle circonscrit au triangle $ABC$.

::: resultat
Au point de concours des médiatrices de $[AB]$ et de $[AC]$.
:::

::: attention Erreur fréquente
Prendre le milieu d'un côté : il est à la même distance des deux extrémités de ce côté, mais pas du troisième refuge.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Le centre du cercle",
            "partie": _IV,
            "enonce": r"L'antenne $O$ est installée au point de concours des médiatrices (figure). Cocher les affirmations justes.",
            "figure": "x6_enonce",
            "choix": [
                r"Le cercle de centre $O$ passant par $A$ passe aussi par $B$ et par $C$",
                r"$O$ est à l'intérieur du triangle, car ses trois angles sont aigus",
                r"$OB = OC$",
                r"$O$ est le milieu de $[BC]$",
                r"$OA = AB$",
            ],
            "bonnes": [0, 1, 2],
            "explication": r"""1. **Le centre** : $O$ est sur les médiatrices, donc $OA = OB = OC$ ; le cercle de centre $O$ passant par $A$ passe par $B$ et par $C$ (figure).
2. **Sa position** : les angles mesurent $54^\circ$, $63^\circ$ et $63^\circ$, tous aigus ; le centre est à l'intérieur du triangle.
3. **Les pièges** : $O$ serait le milieu de $[BC]$ seulement si le triangle était rectangle en $A$ ; $OA$ est un rayon, nettement plus court que le côté $AB$.

::: resultat
Justes : le cercle de centre $O$ passant par $A$ passe par $B$ et par $C$ ; $O$ est à l'intérieur du triangle ; $OB = OC$.
:::

::: attention Erreur fréquente
Confondre le centre du cercle circonscrit et le milieu d'un côté : ils ne coïncident que dans un triangle rectangle (milieu de l'hypoténuse).
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Un triangle équilatéral accolé",
            "partie": _III,
            "enonce": r"Un sentier de crête forme le triangle équilatéral $ABE$, placé de l'autre côté de $[AB]$ par rapport à $C$. Combien mesure l'angle $\widehat{CAE}$ ?",
            "nature": "nombre",
            "reponses": ["114"],
            "acceptees": ["114"],
            "refusees": ["6", "60", "54", "174"],
            "placeholder": "mesure",
            "unite": "°",
            "explication": r"""1. **Équilatéral** : les trois angles de $ABE$ mesurent $180^\circ \div 3 = 60^\circ$, donc $\widehat{BAE} = 60^\circ$ (figure).
2. **Côte à côte** : $C$ et $E$ sont de part et d'autre de $[AB]$ ; les angles $\widehat{CAB}$ et $\widehat{BAE}$ sont adjacents.
3. **Additionner** : $\widehat{CAE} = 54^\circ + 60^\circ = 114^\circ$.

::: resultat
$\widehat{CAE} = 114^\circ$.
:::

::: attention Erreur fréquente
Soustraire ($60^\circ - 54^\circ = 6^\circ$) : ce serait le cas si $E$ était du même côté que $C$ ; ici, les deux angles sont côte à côte.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "vf",
            "niveau": "Approfondissement",
            "theme": "Une distance impossible",
            "partie": _II,
            "enonce": r"Sur une vieille carte, on lit qu'un sentier direct de $15{,}2\ \text{km}$ relie $B$ à $C$. Cette distance est forcément fausse.",
            "reponse": True,
            "explication": r"""1. **La règle** : dans un triangle, la plus grande longueur est plus petite que la somme des deux autres (figure).
2. **Comparer** : $AB + AC = 7{,}3 + 7{,}3 = 14{,}6$ et $15{,}2 > 14{,}6$.
3. **Conclure** : avec $BC = 15{,}2\ \text{km}$, les sentiers partis de $B$ et de $C$ ne pourraient pas se rejoindre en $A$ ; la distance est impossible.

::: resultat
Vrai : $15{,}2 > 7{,}3 + 7{,}3 = 14{,}6$, aucun triangle ne convient.
:::

::: attention Erreur fréquente
Comparer $15{,}2$ à un seul côté ($7{,}3$) : il faut comparer à la somme des deux autres longueurs.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
