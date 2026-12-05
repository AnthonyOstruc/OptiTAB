# -*- coding: utf-8 -*-
r"""Épreuve de synthèse du chapitre « Quadrilatères » (6e, notion 143).
De la 6e au CE1 : 2 quiz de cours puis cette épreuve (numéro 4). Un massif de fleurs rectangulaire et le parterre
formé par les milieux de ses côtés : diagonale, côtés opposés, périmètre, axes de symétrie, programme de construction,
nature du parterre (losange), angles opposés d'un losange, construction au compas impossible.
Les huit questions couvrent les cinq parties du cours. Données différentes du cours, des exercices et de la fiche.
Tout est recalculé par verif_quiz.py.
"""
PARTIES = [
    "Le quadrilatère et son vocabulaire",
    "Les quadrilatères particuliers",
    "Propriétés des quadrilatères particuliers",
    "Construire",
    "Programme de construction",
]
_I, _II, _III, _IV, _V = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le massif et son parterre",
    "intro": "Une épreuve en 8 questions autour d'un massif de fleurs rectangulaire : vocabulaire, propriétés du rectangle, axes, programme de construction et losange.",
    "duree": 15,
    "parties": PARTIES,
    "contexte": r"""Dans un jardin partagé, un massif de fleurs a la forme d'un rectangle $KLMN$ avec $KL = 6{,}4\ \text{m}$ et $LM = 4{,}4\ \text{m}$. On plante un piquet au milieu de chaque côté : $W$ au milieu de $[KL]$, $X$ de $[LM]$, $Y$ de $[MN]$ et $Z$ de $[NK]$. Une corde tendue entre les piquets délimite le parterre $WXYZ$.""",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Une diagonale",
            "partie": _I,
            "enonce": r"Lequel de ces segments est une diagonale du massif $KLMN$ ?",
            "choix": [r"$[LN]$", r"$[LM]$", r"$[KN]$", r"$[MN]$"],
            "bonne": 0,
            "explication": r"""1. **La définition** : une diagonale joint deux sommets opposés, c'est-à-dire non consécutifs dans le nom $KLMN$ (figure).
2. **Les sommets opposés** : $K$ et $M$, puis $L$ et $N$ ; les diagonales sont $[KM]$ et $[LN]$.
3. **Les autres segments** : $[LM]$, $[KN]$ et $[MN]$ joignent deux sommets consécutifs ; ce sont des côtés, ils font partie du contour.

::: resultat
$[LN]$ est une diagonale du massif $KLMN$.
:::

::: attention Erreur fréquente
Prendre $[KN]$ pour une diagonale parce que $K$ et $N$ sont loin dans l'alphabet : dans $KLMN$, le contour se referme de $N$ à $K$, c'est un côté.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Les côtés opposés",
            "partie": _III,
            "enonce": r"On a $MN = 6{,}4\ \text{m}$ et $NK = 4{,}4\ \text{m}$.",
            "reponse": True,
            "explication": r"""1. **La propriété** : dans un rectangle, les côtés opposés ont la même longueur (figure).
2. **Repérer les côtés opposés** : $[MN]$ est opposé à $[KL]$, et $[NK]$ est opposé à $[LM]$.
3. **Conclure** : $MN = KL = 6{,}4\ \text{m}$ et $NK = LM = 4{,}4\ \text{m}$.

::: resultat
Vrai : $MN = 6{,}4\ \text{m}$ et $NK = 4{,}4\ \text{m}$.
:::

::: attention Erreur fréquente
Associer $[MN]$ à $[LM]$ parce qu'ils ont la lettre $M$ en commun : deux côtés qui ont un sommet commun sont consécutifs, pas opposés.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La bordure du massif",
            "partie": _III,
            "enonce": r"On pose une bordure tout autour du massif $KLMN$. Quelle longueur de bordure faut-il ?",
            "nature": "nombre",
            "reponses": ["21,6"],
            "acceptees": ["21,6"],
            "refusees": ["10,8", "28,16", "17,6", "25,6"],
            "placeholder": "longueur",
            "unite": "m",
            "explication": r"""1. **La méthode** : la bordure fait le tour du massif ; sa longueur est le périmètre du rectangle, la somme de ses quatre côtés (figure).
2. **Les quatre côtés** : les côtés opposés sont égaux, donc $KL = MN = 6{,}4\ \text{m}$ et $LM = NK = 4{,}4\ \text{m}$.
3. **Additionner** : $6{,}4 + 4{,}4 + 6{,}4 + 4{,}4 = 21{,}6$.

::: resultat
Il faut $21{,}6\ \text{m}$ de bordure.
:::

::: attention Erreur fréquente
N'additionner que deux côtés, $6{,}4 + 4{,}4 = 10{,}8$ : on oublie les deux côtés opposés.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Les axes du massif",
            "partie": _III,
            "enonce": r"Quels sont les axes de symétrie du massif $KLMN$ ?",
            "choix": [r"Les droites $(WY)$ et $(XZ)$", r"Les diagonales $(KM)$ et $(LN)$",
                      r"Les quatre droites $(WY)$, $(XZ)$, $(KM)$ et $(LN)$", r"Le massif n'a aucun axe de symétrie"],
            "bonne": 0,
            "explication": r"""1. **La propriété** : un rectangle qui n'est pas un carré a deux axes de symétrie, les droites qui passent par les milieux de deux côtés opposés (figure).
2. **Les milieux** : $W$ et $Y$ sont les milieux des côtés opposés $[KL]$ et $[MN]$ ; $X$ et $Z$ ceux de $[LM]$ et $[NK]$ ; les axes sont $(WY)$ et $(XZ)$.
3. **Les diagonales** : en pliant le long de $(KM)$, le coin $L$ ne retombe pas sur $N$ ; ce ne sont pas des axes, puisque $KL$ et $LM$ sont différents.

::: resultat
Les axes de symétrie du massif sont les droites $(WY)$ et $(XZ)$.
:::

::: attention Erreur fréquente
Prendre les diagonales d'un rectangle pour des axes : ce n'est vrai que pour le carré.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Le programme du plan",
            "partie": _V,
            "enonce": r"On écrit le programme de construction du plan du massif à l'échelle $1\ \text{cm}$ pour $1\ \text{m}$. La première instruction est « Tracer le segment $[KL]$ de $6{,}4\ \text{cm}$. » Quelle instruction vient ensuite ?",
            "choix": [r"Tracer les perpendiculaires à $(KL)$ en $K$ et en $L$.", r"Tracer le segment $[LM]$ de $4{,}4\ \text{cm}$.",
                      r"Tracer la diagonale $[KM]$.", r"Placer $N$ à $4{,}4\ \text{cm}$ de $K$."],
            "bonne": 0,
            "explication": r"""1. **La méthode du cours** : pour un rectangle, on trace un côté, puis les perpendiculaires à ce côté en ses deux extrémités (figure).
2. **Pourquoi les perpendiculaires** : $M$ et $N$ sont sur ces perpendiculaires, à $4{,}4\ \text{cm}$ de $L$ et de $K$, du même côté de $(KL)$ ; elles garantissent les angles droits.
3. **Les autres instructions** : « $[LM]$ de $4{,}4\ \text{cm}$ » ou « $N$ à $4{,}4\ \text{cm}$ de $K$ » ne disent pas dans quelle direction tracer ; la diagonale $[KM]$ ne peut pas se tracer avant de connaître $M$.

::: resultat
Ensuite : tracer les perpendiculaires à $(KL)$ en $K$ et en $L$.
:::

::: attention Erreur fréquente
Écrire une instruction sans direction, comme « $[LM]$ de $4{,}4\ \text{cm}$ » : le segment peut partir dans n'importe quel sens, l'angle droit n'est pas assuré.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Le parterre",
            "partie": _II,
            "enonce": r"Cocher les affirmations justes sur le parterre $WXYZ$.",
            "choix": [r"$WX = XY = YZ = ZW$", r"$WXYZ$ est un losange", r"$[WY]$ et $[XZ]$ sont les diagonales de $WXYZ$",
                      r"$WXYZ$ est un carré", r"$WX = 3{,}2\ \text{m}$"],
            "bonnes": [0, 1, 2],
            "explication": r"""1. **Les quatre triangles des coins** : $KWZ$, $LWX$, $MYX$ et $NYZ$ ont un angle droit entre deux côtés de $3{,}2\ \text{m}$ et $2{,}2\ \text{m}$ (les moitiés de $6{,}4$ et de $4{,}4$) ; on les construit avec les mêmes données, ils sont identiques (figure).
2. **Le parterre** : leurs grands côtés sont donc égaux, $WX = XY = YZ = ZW$ ; quatre côtés égaux, c'est un losange. Ses sommets opposés sont $W$ et $Y$, $X$ et $Z$ : ses diagonales sont $[WY]$ et $[XZ]$.
3. **Les pièges** : l'angle en $W$ mesure environ $111^\circ$, ce n'est pas un angle droit, donc ce n'est pas un carré ; $3{,}2\ \text{m}$ est la longueur $KW$, et $WX$ est plus longue.

::: resultat
Justes : $WX = XY = YZ = ZW$ ; $WXYZ$ est un losange ; $[WY]$ et $[XZ]$ sont ses diagonales.
:::

::: attention Erreur fréquente
Conclure « carré » parce que le parterre est construit dans un rectangle : sans angle droit, un quadrilatère à quatre côtés égaux est seulement un losange.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Les angles du parterre",
            "partie": _III,
            "enonce": r"Sur le plan, on mesure $\widehat{ZWX} = 111^\circ$. Combien mesure l'angle $\widehat{XYZ}$ ?",
            "nature": "nombre",
            "reponses": ["111"],
            "acceptees": ["111"],
            "refusees": ["69", "249", "90", "55,5"],
            "placeholder": "mesure",
            "unite": "°",
            "explication": r"""1. **La nature** : le parterre $WXYZ$ est un losange (quatre côtés égaux) (figure).
2. **La propriété** : dans un losange, les angles opposés ont la même mesure ; les sommets $W$ et $Y$ sont opposés.
3. **Conclure** : $\widehat{XYZ}$, l'angle en $Y$, est opposé à $\widehat{ZWX}$, l'angle en $W$ ; il mesure aussi $111^\circ$.

::: resultat
$\widehat{XYZ} = 111^\circ$.
:::

::: attention Erreur fréquente
Calculer $180^\circ - 111^\circ = 69^\circ$ : c'est la mesure des angles en $X$ et en $Z$, sommets voisins de $W$, pas celle de l'angle opposé.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "vf",
            "niveau": "Approfondissement",
            "theme": "Le parterre au compas",
            "partie": _IV,
            "enonce": r"Sur le plan, pour tracer le losange $WXYZ$ au compas, on peut tracer la diagonale $[XZ]$ de $6{,}4\ \text{cm}$, puis des arcs de centres $X$ et $Z$ de rayon $3{,}2\ \text{cm}$.",
            "reponse": False,
            "explication": r"""1. **La méthode** : on trace la diagonale, puis des arcs de centres ses extrémités, de rayon égal au côté du losange ; ils se coupent de part et d'autre en deux sommets (figure).
2. **Le rayon proposé** : $3{,}2 + 3{,}2 = 6{,}4$, exactement la longueur $XZ$ ; les deux arcs se touchent seulement au milieu de $[XZ]$, sur le segment.
3. **Le bon rayon** : il faut le côté $WX$, plus long que $3{,}2\ \text{cm}$ ; avec lui, les arcs se coupent en $W$ et en $Y$.

::: resultat
Faux : avec un rayon de $3{,}2\ \text{cm}$, les arcs ne donnent ni $W$ ni $Y$ ; il faut prendre le côté $WX$.
:::

::: attention Erreur fréquente
Prendre pour rayon la moitié de la diagonale : les arcs se touchent sur la diagonale, le losange est aplati.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
