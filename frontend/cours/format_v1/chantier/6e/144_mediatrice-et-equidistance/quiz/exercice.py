# -*- coding: utf-8 -*-
r"""Épreuve de synthèse du chapitre « Médiatrice et équidistance » (6e, notion 144).
De la 6e au CE1 : 2 quiz de cours puis cette épreuve (numéro 4). Une aire de jeux à égale distance de deux écoles,
sur un chemin : définition, construction au compas, milieu, intersection médiatrice-chemin, distances égales,
triangle isocèle, périmètre, condition impossible (cercle trop petit).
Les huit questions couvrent les cinq parties du cours. Données différentes du cours, des exercices et de la fiche.
Tout est recalculé par verif_quiz.py.
"""
PARTIES = [
    "La médiatrice d'un segment",
    "Construire la médiatrice",
    "La propriété caractéristique",
    "Médiatrice et triangle isocèle",
    "Problèmes d'équidistance",
]
_I, _II, _III, _IV, _V = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : une aire de jeux entre deux écoles",
    "intro": "Une épreuve en 8 questions sur un plan : médiatrice, construction au compas, distances égales, triangle isocèle et point à placer.",
    "duree": 15,
    "parties": PARTIES,
    "contexte": r"""Sur le plan d'un quartier, deux écoles $D$ et $E$ sont à $7{,}2\ \text{cm}$ l'une de l'autre. Un chemin rectiligne $(p)$ traverse le quartier. Une aire de jeux $J$ doit être aménagée sur ce chemin, à égale distance des deux écoles.""",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "La définition",
            "partie": _I,
            "enonce": r"Qu'est-ce que la médiatrice du segment $[DE]$ ?",
            "choix": [r"La droite perpendiculaire à $[DE]$ qui passe par son milieu", r"La droite qui passe par $D$ et par $E$",
                      r"La droite perpendiculaire à $[DE]$ qui passe par $D$", r"Le cercle de diamètre $[DE]$"],
            "bonne": 0,
            "explication": r"""1. **La définition** : la médiatrice d'un segment est une droite ; elle est perpendiculaire au segment et passe par son milieu (figure).
2. **Les deux conditions** : perpendiculaire **et** par le milieu ; il faut les deux à la fois.
3. **Les autres réponses** : $(DE)$ porte le segment ; la perpendiculaire en $D$ ne passe pas par le milieu ; un cercle n'est pas une droite.

::: resultat
La médiatrice de $[DE]$ est la droite perpendiculaire à $[DE]$ qui passe par son milieu.
:::

::: attention Erreur fréquente
Oublier l'une des deux conditions : une perpendiculaire qui ne passe pas par le milieu n'est pas la médiatrice.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "L'écartement du compas",
            "partie": _II,
            "enonce": r"Pour tracer au compas la médiatrice de $[DE]$, un écartement de $4{,}3\ \text{cm}$ convient.",
            "reponse": True,
            "explication": r"""1. **La règle** : l'écartement doit être plus grand que la moitié du segment, sinon les arcs ne se coupent pas (figure).
2. **La moitié** : $7{,}2 \div 2 = 3{,}6$ ; il faut plus de $3{,}6\ \text{cm}$.
3. **Comparer** : $4{,}3 > 3{,}6$ ; les arcs de centres $D$ et $E$ se coupent en deux points, de part et d'autre de $[DE]$.

::: resultat
Vrai : $4{,}3\ \text{cm}$ est plus grand que $3{,}6\ \text{cm}$, l'écartement convient.
:::

::: attention Erreur fréquente
Comparer l'écartement à la longueur entière $7{,}2\ \text{cm}$ : c'est à la moitié qu'il faut le comparer.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Le milieu",
            "partie": _II,
            "enonce": r"On construit la médiatrice de $[DE]$ à la règle et à l'équerre. À quelle distance de $D$ faut-il placer le milieu $I$ de $[DE]$ ?",
            "nature": "nombre",
            "reponses": ["3,6"],
            "acceptees": ["3,6"],
            "refusees": ["3,1", "7,2", "14,4"],
            "placeholder": "distance",
            "unite": "cm",
            "explication": r"""1. **La méthode** : le milieu partage le segment en deux longueurs égales ; on divise la longueur par $2$ (figure).
2. **Calculer** : $7{,}2 \div 2 = 3{,}6$.
3. **Contrôler** : $7{,}2 - 3{,}6 = 3{,}6$ ; on trouve bien la même longueur de l'autre côté.

::: resultat
Le milieu $I$ est à $3{,}6\ \text{cm}$ de $D$.
:::

::: attention Erreur fréquente
Diviser chaque chiffre par $2$ : « $7 \div 2 = 3$ et $2 \div 2 = 1$ » donne $3{,}1$, ce qui est faux ; on divise le nombre $7{,}2$ en entier.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Placer l'aire de jeux",
            "partie": _V,
            "enonce": r"Où faut-il placer l'aire de jeux $J$ ?",
            "choix": [r"Au point où la médiatrice de $[DE]$ coupe le chemin $(p)$", r"Au milieu de $[DE]$",
                      r"N'importe où sur le chemin $(p)$", r"Au point du chemin $(p)$ le plus proche de $D$"],
            "bonne": 0,
            "explication": r"""1. **Traduire « à égale distance de $D$ et de $E$ »** : le point est sur la médiatrice de $[DE]$ (figure).
2. **Traduire « sur le chemin »** : le point est sur la droite $(p)$.
3. **Les deux à la fois** : $J$ est le point d'intersection de la médiatrice de $[DE]$ et de $(p)$.

::: resultat
$J$ est au point où la médiatrice de $[DE]$ coupe le chemin $(p)$.
:::

::: attention Erreur fréquente
Choisir le milieu de $[DE]$ : il est bien à égale distance des écoles, mais il n'est pas sur le chemin.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Une distance égale",
            "partie": _III,
            "enonce": r"Sur le plan, on mesure $JD = 6{,}1\ \text{cm}$. Combien mesure $JE$ ?",
            "nature": "nombre",
            "reponses": ["6,1"],
            "acceptees": ["6,1"],
            "refusees": ["3,6", "1,1", "13,3"],
            "placeholder": "longueur",
            "unite": "cm",
            "explication": r"""1. **On sait que** : $J$ est sur la médiatrice de $[DE]$ (figure).
2. **Or** : un point de la médiatrice d'un segment est à égale distance de ses extrémités.
3. **Donc** : $JE = JD = 6{,}1\ \text{cm}$.

::: resultat
$JE = 6{,}1\ \text{cm}$.
:::

::: attention Erreur fréquente
Chercher un calcul avec $7{,}2$ : la distance $JE$ ne dépend pas de $DE$, elle est égale à $JD$.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "vf",
            "niveau": "Approfondissement",
            "theme": "La nature du triangle",
            "partie": _IV,
            "enonce": r"Le triangle $DJE$ est équilatéral.",
            "reponse": False,
            "explication": r"""1. **Les longueurs** : $JD = JE = 6{,}1\ \text{cm}$ et $DE = 7{,}2\ \text{cm}$ (figure).
2. **La propriété** : un point de la médiatrice de $[DE]$ forme avec $D$ et $E$ un triangle isocèle ; $DJE$ est isocèle en $J$, de base $[DE]$.
3. **Équilatéral ?** : il faudrait trois côtés égaux ; or $6{,}1 \neq 7{,}2$.

::: resultat
Faux : $DJE$ est isocèle en $J$, mais pas équilatéral.
:::

::: attention Erreur fréquente
Conclure « équilatéral » dès que deux côtés sont égaux : il faut que le troisième côté soit lui aussi égal.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Le tour du triangle",
            "partie": _IV,
            "enonce": r"Quel est, sur le plan, le périmètre du triangle $DJE$ ?",
            "nature": "nombre",
            "reponses": ["19,4"],
            "acceptees": ["19,4"],
            "refusees": ["13,3", "12,2", "18,3", "20,5"],
            "placeholder": "périmètre",
            "unite": "cm",
            "explication": r"""1. **Les trois côtés** : $DJE$ est isocèle en $J$, donc $JD = JE = 6{,}1\ \text{cm}$ ; et $DE = 7{,}2\ \text{cm}$ (figure).
2. **Le périmètre** : la somme des trois côtés.
3. **Calculer** : $6{,}1 + 6{,}1 + 7{,}2 = 19{,}4$.

::: resultat
Le périmètre du triangle $DJE$ est $19{,}4\ \text{cm}$.
:::

::: attention Erreur fréquente
N'additionner que $6{,}1 + 7{,}2 = 13{,}3$ : on oublie le côté $[JE]$, égal à $[JD]$.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Une seconde aire de jeux",
            "partie": _V,
            "enonce": r"On cherche une seconde aire de jeux $K$, à égale distance de $D$ et de $E$, et à $3{,}3\ \text{cm}$ de $D$ sur le plan. Cocher les affirmations justes.",
            "choix": [r"Les points à égale distance de $D$ et de $E$ sont sur la médiatrice de $[DE]$",
                      r"Les points à $3{,}3\ \text{cm}$ de $D$ sont sur le cercle de centre $D$ et de rayon $3{,}3\ \text{cm}$",
                      r"Aucun point ne convient", r"Le milieu de $[DE]$ convient", r"Deux points conviennent"],
            "bonnes": [0, 1, 2],
            "explication": r"""1. **Traduire les deux conditions** : « à égale distance de $D$ et de $E$ » : sur la médiatrice de $[DE]$ ; « à $3{,}3\ \text{cm}$ de $D$ » : sur le cercle de centre $D$ et de rayon $3{,}3\ \text{cm}$ (figure).
2. **Comparer** : le point de la médiatrice le plus proche de $D$ est le milieu, à $3{,}6\ \text{cm}$ de $D$ ; or $3{,}3 < 3{,}6$.
3. **Conclure** : le cercle ne touche pas la médiatrice ; aucun point ne convient, ni le milieu, ni deux points.

::: resultat
Justes : les points à égale distance de $D$ et de $E$ sont sur la médiatrice de $[DE]$ ; les points à $3{,}3\ \text{cm}$ de $D$ sont sur le cercle de centre $D$ et de rayon $3{,}3\ \text{cm}$ ; aucun point ne convient.
:::

::: attention Erreur fréquente
Répondre « deux points » par habitude : le cercle doit avoir un rayon plus grand que la moitié de $[DE]$ pour couper la médiatrice.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
