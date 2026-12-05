# -*- coding: utf-8 -*-
r"""Épreuve de synthèse du chapitre « Symétrie axiale » (6e, notion 145).
De la 6e au CE1 : 2 quiz de cours puis cette épreuve (numéro 4). Le plan d'un jardin symétrique par rapport à son
allée centrale : figure retournée, symétrique d'un point, distance au symétrique, aire et cercle conservés, axes d'un
losange, périmètre du massif complété, axe unique d'un cerf-volant.
Les huit questions couvrent les quatre parties du cours. Données différentes du cours, des exercices et de la fiche.
Tout est recalculé par verif_quiz.py.
"""
PARTIES = [
    "Figures symétriques",
    "Le symétrique d'un point",
    "Propriétés de la symétrie",
    "Axes de symétrie d'une figure",
]
_I, _II, _III, _IV = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le jardin symétrique",
    "intro": "Une épreuve en 8 questions sur le plan d'un jardin : symétrique d'un point, longueurs, aires et cercles conservés, axes de symétrie.",
    "duree": 15,
    "parties": PARTIES,
    "contexte": r"""Sur le plan d'un jardin, l'allée centrale est la droite $(d)$ : c'est un axe de symétrie du jardin. On a dessiné la partie gauche ; on construit la partie droite par symétrie par rapport à $(d)$. À gauche, il y a une fontaine $F$ à $2{,}8\ \text{cm}$ de $(d)$, une pelouse rectangulaire de $4{,}5\ \text{cm}$ sur $2{,}2\ \text{cm}$, un bassin circulaire de centre $O$ et de rayon $1{,}3\ \text{cm}$, et un massif triangulaire $GHK$ dont le côté $[GH]$ est sur l'allée, avec $GK = 5{,}1\ \text{cm}$ et $HK = 4{,}7\ \text{cm}$.""",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "La partie droite",
            "partie": _I,
            "enonce": r"Comment la partie droite du jardin est-elle dessinée par rapport à la partie gauche ?",
            "choix": [r"Avec la même forme et les mêmes dimensions, mais retournée, comme dans un miroir",
                      r"À l'identique et dans le même sens, comme si on avait fait glisser la partie gauche",
                      r"Plus petite, car elle est de l'autre côté de l'allée",
                      r"Avec la même forme, mais des dimensions doublées"],
            "bonne": 0,
            "explication": r"""1. **La définition** : deux figures symétriques par rapport à $(d)$ se superposent exactement quand on plie le long de $(d)$ (figure).
2. **Mêmes dimensions** : en pliant, rien ne s'agrandit ni ne rétrécit ; les longueurs restent les mêmes.
3. **Retournée** : le pliage fait passer la gauche à droite, comme un miroir ; une simple glissade ne retournerait pas la figure.

::: resultat
La partie droite a la même forme et les mêmes dimensions que la partie gauche, mais elle est retournée.
:::

::: attention Erreur fréquente
Confondre symétrie et glissement : pour superposer les deux parties, il faut les retourner, pas seulement les déplacer.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Où est la fontaine symétrique ?",
            "partie": _II,
            "enonce": r"Le symétrique $F'$ de la fontaine est sur la perpendiculaire à $(d)$ passant par $F$, de l'autre côté de l'allée.",
            "reponse": True,
            "explication": r"""1. **La définition** : $F'$ est le symétrique de $F$ si $(d)$ est la médiatrice de $[FF']$ (figure).
2. **Perpendiculaire** : la médiatrice est perpendiculaire au segment, donc $[FF']$ est perpendiculaire à $(d)$ : $F'$ est sur la perpendiculaire à $(d)$ passant par $F$.
3. **De l'autre côté** : le milieu de $[FF']$ est sur $(d)$, donc $F'$ est de l'autre côté de l'allée, à la même distance $2{,}8\ \text{cm}$.

::: resultat
Vrai : $F'$ est sur la perpendiculaire à $(d)$ passant par $F$, de l'autre côté, à $2{,}8\ \text{cm}$ de $(d)$.
:::

::: attention Erreur fréquente
Placer $F'$ à $2{,}8\ \text{cm}$ de $(d)$ n'importe où de l'autre côté : sans la perpendiculaire, ce n'est pas le symétrique.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "D'une fontaine à l'autre",
            "partie": _II,
            "enonce": r"Sur le plan, quelle distance sépare la fontaine $F$ de son symétrique $F'$ ?",
            "nature": "nombre",
            "reponses": ["5,6"],
            "acceptees": ["5,6"],
            "refusees": ["2,8", "1,4"],
            "placeholder": "distance",
            "unite": "cm",
            "explication": r"""1. **La méthode** : $F$ et $F'$ sont à la même distance de $(d)$, de part et d'autre, sur une même perpendiculaire (figure).
2. **Les deux morceaux** : de $F$ à l'allée, $2{,}8\ \text{cm}$ ; de l'allée à $F'$, encore $2{,}8\ \text{cm}$.
3. **Calculer** : $FF' = 2{,}8 + 2{,}8 = 5{,}6$.

::: resultat
$FF' = 5{,}6\ \text{cm}$ sur le plan.
:::

::: attention Erreur fréquente
Répondre $2{,}8\ \text{cm}$ : c'est la distance de $F$ à l'allée, pas la distance de $F$ à $F'$.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La pelouse symétrique",
            "partie": _III,
            "enonce": r"Quelle est, sur le plan, l'aire de la pelouse symétrique, à droite de l'allée ?",
            "nature": "nombre",
            "reponses": ["9,9"],
            "acceptees": ["9,9"],
            "refusees": ["13,4", "19,8", "6,7"],
            "placeholder": "aire",
            "unite": "cm²",
            "explication": r"""1. **La propriété** : la symétrie conserve les longueurs et les aires ; la pelouse symétrique est un rectangle de $4{,}5\ \text{cm}$ sur $2{,}2\ \text{cm}$ (figure).
2. **L'aire d'un rectangle** : longueur $\times$ largeur.
3. **Calculer** : $4{,}5 \times 2{,}2 = 9{,}9$.

::: resultat
La pelouse symétrique a une aire de $9{,}9\ \text{cm}^2$ sur le plan, comme la pelouse de gauche.
:::

::: attention Erreur fréquente
Calculer le périmètre, $2 \times (4{,}5 + 2{,}2) = 13{,}4$, au lieu de l'aire : on demande la surface, en $\text{cm}^2$.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Le bassin symétrique",
            "partie": _III,
            "enonce": r"Quel est le symétrique du bassin par rapport à $(d)$ ?",
            "choix": [r"Le cercle de centre $O'$, symétrique de $O$, et de rayon $1{,}3\ \text{cm}$",
                      r"Le cercle de centre $O$ et de rayon $1{,}3\ \text{cm}$",
                      r"Le cercle de centre $O'$, symétrique de $O$, et de rayon $2{,}6\ \text{cm}$",
                      r"Un demi-cercle de centre $O'$"],
            "bonne": 0,
            "explication": r"""1. **La propriété** : le symétrique d'un cercle est un cercle de même rayon (figure).
2. **Le centre** : le centre du cercle symétrique est le symétrique $O'$ du centre $O$.
3. **Le rayon** : les longueurs sont conservées, le rayon reste $1{,}3\ \text{cm}$.

::: resultat
Le bassin symétrique est le cercle de centre $O'$ et de rayon $1{,}3\ \text{cm}$.
:::

::: attention Erreur fréquente
Garder le centre $O$ : le cercle de centre $O$ est le bassin de départ, à gauche de l'allée ; le centre aussi passe de l'autre côté.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "vf",
            "niveau": "Approfondissement",
            "theme": "Les axes d'un parterre",
            "partie": _IV,
            "enonce": r"Au bout de l'allée, un parterre a la forme d'un losange qui n'est pas un carré, et l'une de ses diagonales est sur $(d)$. Ce parterre a quatre axes de symétrie.",
            "reponse": False,
            "explication": r"""1. **Les axes d'un losange** : un losange a pour axes de symétrie ses deux diagonales (figure).
2. **Les autres droites** : la droite qui joint les milieux de deux côtés opposés n'est un axe que si le losange est un carré, avec ses quatre angles droits.
3. **Conclure** : ce losange n'est pas un carré ; il a exactement deux axes, $(d)$ et l'autre diagonale.

::: resultat
Faux : le parterre a deux axes de symétrie, ses diagonales, et non quatre.
:::

::: attention Erreur fréquente
Donner au losange les quatre axes du carré : il faut quatre angles droits pour que les deux autres droites soient des axes.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Le massif complet",
            "partie": _III,
            "enonce": r"Le massif $GHK$ et son symétrique $GHK'$ forment ensemble un massif à quatre côtés, $GKHK'$. Quel est son périmètre sur le plan ?",
            "nature": "nombre",
            "reponses": ["19,6"],
            "acceptees": ["19,6"],
            "refusees": ["9,8", "14,9"],
            "placeholder": "périmètre",
            "unite": "cm",
            "explication": r"""1. **Les côtés du massif complet** : $[GK]$, $[KH]$, $[HK']$ et $[K'G]$ ; le côté $[GH]$ est à l'intérieur, sur l'allée (figure).
2. **Les longueurs conservées** : $GK' = GK = 5{,}1\ \text{cm}$ et $HK' = HK = 4{,}7\ \text{cm}$, car $G$ et $H$ sont leurs propres symétriques.
3. **Calculer** : $5{,}1 + 4{,}7 + 4{,}7 + 5{,}1 = 19{,}6$.

::: resultat
Le massif complet $GKHK'$ a un périmètre de $19{,}6\ \text{cm}$ sur le plan.
:::

::: attention Erreur fréquente
N'additionner que les côtés du massif de gauche, $5{,}1 + 4{,}7 = 9{,}8$ : le massif complet a quatre côtés.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Les axes du massif complet",
            "partie": _IV,
            "enonce": r"Cocher les affirmations justes sur le massif complet $GKHK'$.",
            "choix": [r"La droite $(d)$ est un axe de symétrie de ce massif",
                      r"La droite $(KK')$ est un axe de symétrie de ce massif",
                      r"Ce massif a exactement un axe de symétrie",
                      r"Ce massif est un losange",
                      r"$GK' = 5{,}1\ \text{cm}$ et $HK' = 4{,}7\ \text{cm}$"],
            "bonnes": [0, 2, 4],
            "explication": r"""1. **L'allée** : le massif complet est formé de $GHK$ et de son symétrique par rapport à $(d)$ ; $(d)$ est donc un axe, et $GK' = 5{,}1\ \text{cm}$, $HK' = 4{,}7\ \text{cm}$ (figure).
2. **La droite $(KK')$** : en pliant le long de $(KK')$, le point $G$ devrait venir sur $H$ ; il faudrait $KG = KH$, or $5{,}1 \neq 4{,}7$ : ce n'est pas un axe.
3. **Conclure** : les quatre côtés ne sont pas égaux, ce n'est pas un losange ; le massif a un seul axe, $(d)$.

::: resultat
Justes : $(d)$ est un axe de symétrie du massif ; il a exactement un axe ; $GK' = 5{,}1\ \text{cm}$ et $HK' = 4{,}7\ \text{cm}$.
:::

::: attention Erreur fréquente
Prendre l'autre diagonale $(KK')$ pour un axe, comme dans un losange : ici, deux côtés voisins n'ont pas la même longueur.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
