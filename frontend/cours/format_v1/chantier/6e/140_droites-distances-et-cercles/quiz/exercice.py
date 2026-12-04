# -*- coding: utf-8 -*-
r"""Épreuve de synthèse du chapitre « Droites, distances et cercles » (6e, notion 140).
De la 6e au CE1 : 2 quiz de cours puis cette épreuve (numéro 4). Autour du réaménagement d'un jardin public :
notation d'une allée, instruction incomplète, distance d'un banc à une allée, propriété des parallèles, éléments
du cercle du bassin, zone arrosée par un jet d'eau, milieu entre la fontaine et la statue, emplacement impossible.
Les huit questions couvrent les cinq parties du cours. Données différentes du cours, des exercices et de la fiche.
Tout est recalculé par verif_quiz.py.
"""
PARTIES = [
    "Points, droites, demi-droites et segments",
    "Droites perpendiculaires et parallèles",
    "Distances",
    "Cercle et disque",
    "Programme de construction",
]
_I, _II, _III, _IV, _V = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le jardin réaménagé",
    "intro": "Une épreuve en 8 questions autour du réaménagement d'un jardin public : notations, parallèles et perpendiculaires, distances, cercle et disque, programme de construction.",
    "duree": 15,
    "parties": PARTIES,
    "contexte": r"""Le jardin public de la ville est réaménagé : les jardiniers tracent les allées, installent des bancs et construisent un bassin circulaire.""",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Nommer une allée",
            "partie": _I,
            "enonce": r"L'allée principale part du portail $A$ et s'arrête au kiosque $K$. Quelle écriture désigne cette allée ?",
            "choix": [r"$[AK]$", r"$(AK)$", r"$[AK)$", r"$AK$"],
            "bonne": 0,
            "explication": r"""1. **Les extrémités** : l'allée commence en $A$ et s'arrête en $K$ ; elle est limitée des deux côtés (figure).
2. **La notation** : un tracé limité par deux points est un segment, noté avec deux crochets : $[AK]$.
3. **Éliminer** : $(AK)$ est une droite, sans fin des deux côtés ; $[AK)$ continuerait après $K$ ; $AK$ est un nombre, la longueur de l'allée.

::: resultat
L'allée est le segment $[AK]$.
:::

::: attention Erreur fréquente
Écrire $AK$ pour désigner l'allée : sans crochets, c'est sa longueur (un nombre), pas le tracé.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Une instruction complète ?",
            "partie": _V,
            "enonce": r"Pour tracer le bord du bassin, une jardinière lit l'instruction : « Tracer le cercle de centre $O$. » Cette instruction suffit pour tracer le cercle.",
            "reponse": False,
            "explication": r"""1. **Ce qu'il faut pour un cercle** : un centre et un rayon (ou un point du cercle) ; le compas a besoin d'un écartement (figure).
2. **Lire l'instruction** : elle donne le centre $O$, mais aucun rayon ni aucun point du cercle.
3. **Conclure** : il existe une infinité de cercles de centre $O$ ; l'instruction ne permet pas de choisir lequel tracer.

::: resultat
Faux : il manque le rayon ; une instruction complète donne le centre et le rayon du cercle.
:::

::: attention Erreur fréquente
Oublier une longueur dans un programme : chaque instruction doit donner toutes les longueurs utiles et le nom de chaque point.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Distance d'un point à une droite",
            "partie": _III,
            "enonce": r"Le banc $B$ est relié à l'allée rectiligne $(d)$ par trois chemins droits, qui arrivent aux points $H$, $R$ et $T$ de l'allée (figure). Quelle est la distance du banc $B$ à l'allée $(d)$ ?",
            "figure": "x3_enonce",
            "choix": [r"$2{,}6\ \text{m}$", r"$3{,}3\ \text{m}$", r"$4{,}6\ \text{m}$", r"$3{,}5\ \text{m}$"],
            "bonne": 0,
            "explication": r"""1. **La définition** : la distance d'un point à une droite se mesure sur la perpendiculaire à la droite passant par ce point (figure).
2. **Repérer l'angle droit** : le chemin $[BH]$ est perpendiculaire à $(d)$, l'angle droit est codé en $H$ ; la distance cherchée est $BH$.
3. **Contrôler** : c'est bien le chemin le plus court, car $2{,}6 < 3{,}3 < 4{,}6$.

::: resultat
La distance du banc $B$ à l'allée $(d)$ est $2{,}6\ \text{m}$.
:::

::: attention Erreur fréquente
Prendre la moyenne des trois chemins ($3{,}5\ \text{m}$) ou un chemin oblique : la distance est la longueur du chemin perpendiculaire, le plus court.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Choisir la bonne propriété",
            "partie": _II,
            "enonce": r"Les allées $(a)$ et $(b)$ sont parallèles et l'allée $(c)$ est perpendiculaire à $(a)$. Quelle propriété permet d'affirmer que $(c)$ est perpendiculaire à $(b)$ ?",
            "choix": [
                r"Si deux droites sont parallèles, toute perpendiculaire à l'une est perpendiculaire à l'autre",
                r"Deux droites perpendiculaires à une même droite sont parallèles",
                r"Deux droites parallèles à une même droite sont parallèles",
                r"Deux droites qui ne se coupent pas sur le plan du jardin sont parallèles",
            ],
            "bonne": 0,
            "explication": r"""1. **Les données** : $(a) \mathbin{//} (b)$ et $(c) \perp (a)$ (figure).
2. **Ce que l'on veut** : un angle droit, $(c) \perp (b)$ ; la propriété doit partir de deux parallèles et d'une perpendiculaire à l'une d'elles.
3. **Rédiger** : on sait que $(a) \mathbin{//} (b)$ et $(c) \perp (a)$. Or, si deux droites sont parallèles, toute perpendiculaire à l'une est perpendiculaire à l'autre. Donc $(c) \perp (b)$.

::: resultat
C'est la propriété : si deux droites sont parallèles, toute perpendiculaire à l'une est perpendiculaire à l'autre.
:::

::: attention Erreur fréquente
Choisir la propriété des deux perpendiculaires à une même droite : elle conclut à un parallélisme, alors qu'ici on veut un angle droit.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "associer",
            "niveau": "Entraînement",
            "theme": "Le cercle du bassin",
            "partie": _IV,
            "enonce": r"Le bord du bassin est un cercle de centre $O$ (figure). Associer chaque élément à son nom.",
            "figure": "x5_enonce",
            "gauche": [r"$[OC]$", r"$[DE]$", r"$[CG]$", r"le point $M$"],
            "droite": [r"un rayon", r"un diamètre", r"une corde qui n'est pas un diamètre",
                       r"un point du disque qui n'est pas sur le cercle"],
            "explication": r"""1. **Depuis le centre** : $[OC]$ va du centre $O$ à un point du cercle, c'est un rayon (figure).
2. **Entre deux points du cercle** : $[DE]$ et $[CG]$ sont des cordes ; $[DE]$ passe par le centre $O$, c'est un diamètre ; $[CG]$ ne passe pas par $O$.
3. **À l'intérieur** : $M$ est plus près de $O$ que les points du cercle ($OM < OC$), il est dans le disque mais pas sur le cercle.

::: resultat
$[OC]$ : un rayon ; $[DE]$ : un diamètre ; $[CG]$ : une corde qui n'est pas un diamètre ; $M$ : un point du disque qui n'est pas sur le cercle.
:::

::: attention Erreur fréquente
Confondre cercle et disque : le cercle est la ligne (le bord du bassin), le disque est toute la surface, bord compris.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "La zone arrosée",
            "partie": _IV,
            "enonce": r"Un jet d'eau tournant, placé au point $J$, arrose tous les points situés à $7\ \text{m}$ ou moins de $J$. Les massifs de fleurs $P$, $Q$ et $V$ sont respectivement à $6{,}2\ \text{m}$, $7\ \text{m}$ et $7{,}5\ \text{m}$ de $J$. Cocher les affirmations justes.",
            "choix": [
                r"Le massif $P$ est arrosé",
                r"Le massif $Q$ est arrosé",
                r"$Q$ est sur le cercle de centre $J$ et de rayon $7\ \text{m}$",
                r"Le massif $V$ est arrosé",
                r"$P$ est sur le cercle de centre $J$ et de rayon $7\ \text{m}$",
            ],
            "bonnes": [0, 1, 2],
            "explication": r"""1. **La zone arrosée** : ce sont les points $M$ tels que $JM \leqslant 7$, c'est-à-dire le disque de centre $J$ et de rayon $7\ \text{m}$ (figure).
2. **Comparer chaque distance à $7$** : $6{,}2 < 7$, $P$ est à l'intérieur ; $JQ = 7$, $Q$ est sur le cercle, donc dans le disque ; $7{,}5 > 7$, $V$ est dehors.
3. **Le cercle** : seuls les points situés à exactement $7\ \text{m}$ de $J$ sont sur le cercle : $Q$ l'est, $P$ ne l'est pas.

::: resultat
Justes : le massif $P$ est arrosé ; le massif $Q$ est arrosé ; $Q$ est sur le cercle de centre $J$ et de rayon $7\ \text{m}$.
:::

::: attention Erreur fréquente
Exclure $Q$ parce qu'il est « sur le bord » : le disque contient le cercle, $JQ \leqslant 7$ suffit.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Le lampadaire au milieu",
            "partie": _III,
            "enonce": r"La fontaine $F$, le kiosque $K$ et la statue $S$ sont alignés dans cet ordre, avec $FK = 15\ \text{m}$ et $KS = 10{,}6\ \text{m}$ (figure). On installe un lampadaire au milieu $I$ du segment $[FS]$. Quelle est la distance $KI$ ?",
            "figure": "x7_enonce",
            "nature": "nombre",
            "reponses": ["2,2"],
            "acceptees": ["2,2", "2.2", "2,20"],
            "refusees": ["12,8", "25,6", "7,5", "5,3"],
            "placeholder": "distance",
            "unite": "m",
            "explication": r"""1. **La longueur totale** : $K$ est entre $F$ et $S$, donc $FS = FK + KS$, soit $15 + 10{,}6 = 25{,}6$ (figure).
2. **Le milieu** : $FI = FS \div 2$, soit $25{,}6 \div 2 = 12{,}8$ ; comme $12{,}8 < 15$, $I$ est entre $F$ et $K$.
3. **La distance cherchée** : $KI = FK - FI = 15 - 12{,}8 = 2{,}2$.

::: resultat
$KI = 2{,}2\ \text{m}$.
:::

::: attention Erreur fréquente
Répondre $12{,}8\ \text{m}$ : c'est la distance $FI$ ; il faut encore situer $I$ par rapport à $K$, puis soustraire.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "vf",
            "niveau": "Approfondissement",
            "theme": "Un emplacement impossible",
            "partie": _IV,
            "enonce": r"On veut planter un arbre à $5{,}5\ \text{m}$ du kiosque $K$ et à $8{,}5\ \text{m}$ de la fontaine $F$, sachant que $FK = 15\ \text{m}$. Aucun point du jardin ne convient.",
            "reponse": True,
            "explication": r"""1. **Traduire** : l'arbre doit être sur le cercle de centre $K$ et de rayon $5{,}5\ \text{m}$, et sur le cercle de centre $F$ et de rayon $8{,}5\ \text{m}$ (figure).
2. **Additionner les rayons** : $5{,}5 + 8{,}5 = 14$ ; or $FK = 15$ et $14 < 15$.
3. **Conclure** : même sur le segment $[KF]$, les deux arcs restent séparés de $1\ \text{m}$ ; les deux cercles ne se rencontrent pas.

::: resultat
Vrai : les deux cercles n'ont aucun point commun, aucun emplacement ne convient.
:::

::: attention Erreur fréquente
Croire qu'il y a toujours deux points : si la somme des deux rayons est plus petite que la distance entre les centres, les cercles ne se rencontrent pas.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
