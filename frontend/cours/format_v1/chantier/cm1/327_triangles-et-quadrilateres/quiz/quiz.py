# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Triangles et quadrilatères » (CM1, notion 327).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (diagonales d'un quadrilatère, pentagone nommé dans l'ordre du contour, quatre triangles
codés, figure à bord courbe, triangle isocèle au compas, carré posé sur une pointe, losange et angles opposés,
construction d'un rectangle, losange presque carré contrôlé à l'équerre, assemblage et contour).
Vérifications : verif_quiz.py (diagonales recalculées, nom du pentagone relu sur le contour, nature des triangles relue
sur les codes et contrôlée sur les mesures réelles, construction au compas recalculée, angles et côtés des quadrilatères
recalculés, contour de l'assemblage recalculé à l'échelle).
Parties = sections I à IV du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:4].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Décrire le contour",
    "Les triangles usuels",
    "Rectangle, losange et carré",
    "Reproduire et construire",
]

_CHAPITRE = {
    "notion": 327,
    "titre": "Triangles et quadrilatères",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : polygones et triangles
    {
        "id": "f1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Les diagonales",
        "partie": _P[0],
        "enonce": r"Le quadrilatère $PRST$ est nommé dans l'ordre du contour. Quelles sont ses diagonales ?",
        "figure": "f1_enonce",
        "choix": [r"[PS] et [RT]", r"[PR] et [ST]", r"[PT] et [RS]", r"[PR] et [RS]"],
        "bonne": 0,
        "explication": r"""1. **Le contour** : on lit $P$, $R$, $S$, $T$ puis on revient en $P$ ; les côtés sont [PR], [RS], [ST] et [TP] (figure).
2. **Les sommets opposés** : $P$ et $S$ ne se suivent pas dans le nom, $R$ et $T$ non plus.
3. **Les diagonales** : une diagonale joint deux sommets opposés : ce sont [PS] et [RT].

::: resultat
Les diagonales de $PRST$ sont [PS] et [RT].
:::

::: attention Erreur fréquente
Prendre deux côtés, comme [PR] et [ST], pour des diagonales : une diagonale traverse la figure, elle n'est pas sur le contour.
:::""",
        "figure_corrige": "f1_corrige",
    },
    {
        "id": "f2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Nommer un polygone",
        "partie": _P[0],
        "enonce": r"On peut nommer ce pentagone $GUEVA$.",
        "figure": "f2_enonce",
        "reponse": True,
        "explication": r"""1. **Suivre le contour** : en partant de $G$, on rencontre $U$, puis $E$, $V$, $A$, et on revient en $G$ (figure).
2. **Les lettres voisines** : deux lettres qui se suivent dans $GUEVA$ sont les extrémités d'un côté : [GU], [UE], [EV], [VA], puis [AG].
3. **Le départ** : on peut commencer par n'importe quel sommet, pourvu qu'on suive le contour sans sauter de sommet.

::: resultat
Vrai : $GUEVA$ suit le contour du pentagone en partant de $G$.
:::

::: attention Erreur fréquente
Croire qu'un nom doit commencer par une lettre précise : ce qui compte, c'est l'ordre du contour.
:::""",
        "figure_corrige": "f2_corrige",
    },
    {
        "id": "f3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Lire les codes d'un triangle",
        "partie": _P[1],
        "enonce": r"Les codes de chaque triangle se lisent dans ce triangle seulement. Associer chaque triangle à son nom le plus précis.",
        "figure": "f3_enonce",
        "gauche": [r"le triangle $1$", r"le triangle $2$", r"le triangle $3$", r"le triangle $4$"],
        "droite": [r"isocèle, sans angle droit", r"rectangle et isocèle", r"équilatéral", r"rectangle, sans côtés égaux"],
        "explication": r"""1. **Lire les codes** : un petit carré code un angle droit ; des traits identiques codent des côtés égaux (figure).
2. **Les triangles $1$ et $3$** : le $1$ a deux côtés codés égaux et aucun angle droit, il est isocèle ; le $3$ a ses trois côtés codés égaux, il est équilatéral.
3. **Les triangles $2$ et $4$** : tous deux ont un angle droit ; le $2$ a en plus deux côtés codés égaux, il est rectangle et isocèle ; le $4$ n'a aucun côté codé égal, il est seulement rectangle.

::: resultat
Triangle $1$ : isocèle, sans angle droit ; triangle $2$ : rectangle et isocèle ; triangle $3$ : équilatéral ; triangle $4$ : rectangle, sans côtés égaux.
:::

::: attention Erreur fréquente
Se fier à la position du triangle : posé sur une pointe ou tourné, il garde ses codes, donc sa nature.
:::""",
        "figure_corrige": "f3_corrige",
    },
    {
        "id": "f4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Qu'est-ce qu'un polygone ?",
        "partie": _P[0],
        "enonce": r"Cette figure fermée a quatre bords : c'est un quadrilatère.",
        "figure": "f4_enonce",
        "reponse": False,
        "explication": r"""1. **La définition** : un polygone est une figure fermée faite uniquement de segments ; un quadrilatère est un polygone à $4$ côtés (figure).
2. **Regarder chaque bord** : trois bords sont des segments, mais celui du haut est courbe : ce n'est pas un segment.
3. **Conclure** : la figure n'est pas un polygone, donc ce n'est pas un quadrilatère.

::: resultat
Faux : un bord est courbe ; la figure n'est pas un polygone, donc pas un quadrilatère.
:::

::: attention Erreur fréquente
Compter les bords sans regarder s'ils sont droits : un quadrilatère n'a que des côtés droits.
:::""",
        "figure_corrige": "f4_corrige",
    },
    {
        "id": "f5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Construire un triangle isocèle",
        "partie": _P[1],
        "enonce": r"On construit le triangle $BUS$, isocèle en $U$, avec $UB = US = 4{,}5$ cm et $BS = 5{,}5$ cm. Cocher les affirmations justes.",
        "choix": [r"On peut commencer par tracer la base [BS] de $5{,}5$ cm.",
                  r"On trace ensuite deux arcs de rayon $5{,}5$ cm, de centres $B$ et $S$.",
                  r"Les angles en $B$ et en $S$ sont égaux.",
                  r"Les angles en $U$ et en $B$ sont égaux.",
                  r"Le périmètre du triangle $BUS$ est $14{,}5$ cm."],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Construire** : on trace la base [BS] de $5{,}5$ cm, puis deux arcs de rayon $4{,}5$ cm, et non $5{,}5$ cm, de centres $B$ et $S$ ; $U$ est leur point commun (figure).
2. **Les angles** : le sommet principal est $U$ ; les angles égaux sont les angles à la base, en $B$ et en $S$, pas celui en $U$.
3. **Le périmètre** : $4{,}5 + 4{,}5 + 5{,}5 = 14{,}5$ : il mesure $14{,}5$ cm.

::: resultat
Justes : on peut commencer par la base [BS] de $5{,}5$ cm ; les angles en $B$ et en $S$ sont égaux ; le périmètre est $14{,}5$ cm.
:::

::: attention Erreur fréquente
Ouvrir le compas de la longueur de la base : l'ouverture doit être celle des deux côtés égaux, $4{,}5$ cm.
:::""",
        "figure_corrige": "f5_corrige",
    },
    # ================================================================ quiz 2 : quadrilatères et constructions
    {
        "id": "g1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Un carré tourné",
        "partie": _P[2],
        "enonce": r"Ce quadrilatère codé, posé sur une pointe, est un carré.",
        "figure": "g1_enonce",
        "reponse": True,
        "explication": r"""1. **Lire les codes** : quatre côtés codés égaux et quatre angles droits codés (figure).
2. **La définition** : un carré a quatre angles droits et quatre côtés égaux.
3. **La position** : tourner la feuille ne change ni les longueurs ni les angles ; la figure reste un carré.

::: resultat
Vrai : c'est un carré, même posé sur une pointe.
:::

::: attention Erreur fréquente
Appeler « losange » un carré posé sur une pointe : le nom dépend des codes, pas de la position sur la feuille.
:::""",
        "figure_corrige": "g1_corrige",
    },
    {
        "id": "g2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Les angles d'un losange",
        "partie": _P[2],
        "enonce": r"$LUNE$ est un losange nommé dans l'ordre du contour. Que peut-on affirmer à coup sûr ?",
        "figure": "g2_enonce",
        "choix": [r"Les angles en $L$ et en $N$ sont égaux.",
                  r"Les angles en $L$ et en $U$ sont égaux.",
                  r"Ses quatre angles sont droits.",
                  r"Les côtés [LU] et [NE] sont perpendiculaires."],
        "bonne": 0,
        "explication": r"""1. **Les sommets opposés** : dans $LUNE$, $L$ est opposé à $N$ et $U$ est opposé à $E$ (figure).
2. **La propriété** : dans un losange, les angles opposés sont égaux : les angles en $L$ et en $N$ ont la même ouverture.
3. **Les autres affirmations** : deux angles voisins, comme en $L$ et en $U$, ne sont pas égaux en général ; un losange n'a pas forcément d'angle droit ; ses côtés opposés [LU] et [NE] sont parallèles, pas perpendiculaires.

::: resultat
On peut affirmer que les angles en $L$ et en $N$ sont égaux.
:::

::: attention Erreur fréquente
Comparer deux angles voisins : dans un losange, ce sont les angles opposés qui sont égaux.
:::""",
        "figure_corrige": "g2_corrige",
    },
    {
        "id": "g3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Construire un rectangle",
        "partie": _P[3],
        "enonce": r"Remettre dans l'ordre les étapes pour construire, sur papier uni, le rectangle $MIEL$ de $9$ cm sur $2{,}5$ cm.",
        "etapes": [r"Tracer le côté [MI] de $9$ cm avec la règle graduée.",
                   r"Avec l'équerre, tracer les perpendiculaires à [MI] en $M$ et en $I.$",
                   r"Sur ces perpendiculaires, du même côté, placer $E$ à $2{,}5$ cm de $I$ et $L$ à $2{,}5$ cm de $M.$",
                   r"Tracer le côté [EL] avec la règle.",
                   r"Contrôler l'angle droit en $E$ avec l'équerre, puis coder la figure."],
        "explication": r"""1. **Un premier côté** : on trace [MI] de $9$ cm à la règle graduée (figure).
2. **Les angles droits** : l'équerre donne les perpendiculaires en $M$ et en $I$ ; on y reporte $2{,}5$ cm pour placer $E$ et $L$, du même côté de [MI].
3. **Fermer et contrôler** : on trace [EL], on vérifie le quatrième angle à l'équerre, puis on code les angles droits et les longueurs.

::: resultat
[MI] de $9$ cm ; perpendiculaires en $M$ et en $I$ ; $E$ et $L$ à $2{,}5$ cm ; tracer [EL] ; contrôler et coder.
:::

::: attention Erreur fréquente
Placer $E$ et $L$ de part et d'autre de [MI] : le contour se croise et ce n'est plus un rectangle.
:::""",
        "figure_corrige": "g3_corrige",
    },
    {
        "id": "g4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Losange ou carré ?",
        "partie": _P[2],
        "enonce": r"Les quatre côtés de ce quadrilatère sont codés égaux. C'est donc un carré.",
        "figure": "g4_enonce",
        "reponse": False,
        "explication": r"""1. **Lire les codes** : quatre côtés égaux sont codés, mais aucun angle droit (figure).
2. **Ce que disent les codes** : quatre côtés égaux font un losange ; pour un carré, il faut en plus quatre angles droits.
3. **Contrôler à l'équerre** : posée dans un coin, l'équerre ne suit pas le côté ; l'angle n'est pas droit.

::: resultat
Faux : c'est un losange ; sans angle droit, ce n'est pas un carré.
:::

::: attention Erreur fréquente
Conclure « carré » d'après l'allure ou les seuls côtés égaux : il faut aussi vérifier les angles droits.
:::""",
        "figure_corrige": "g4_corrige",
    },
    {
        "id": "g5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Le contour d'un assemblage",
        "partie": _P[3],
        "enonce": r"On assemble un rectangle de $5$ cm sur $3{,}5$ cm et un triangle équilatéral construit à l'extérieur, sur un côté de $5$ cm. Quel est le périmètre du contour de l'assemblage, en cm ?",
        "figure": "g5_enonce",
        "nature": "nombre",
        "reponses": ["22"],
        "acceptees": ["22"],
        "refusees": ["17", "27", "32"],
        "placeholder": "nombre",
        "explication": r"""1. **Le contour** : on fait le tour de l'assemblage ; le côté commun au rectangle et au triangle est à l'intérieur, il ne compte pas (figure).
2. **Les côtés du contour** : il reste trois côtés du rectangle, $3{,}5$ cm, $5$ cm et $3{,}5$ cm, et deux côtés du triangle équilatéral, de $5$ cm chacun.
3. **Additionner** : $3{,}5 + 5 + 3{,}5 + 5 + 5 = 22$.

::: resultat
Le contour de l'assemblage mesure $22$ cm.
:::

::: attention Erreur fréquente
Ajouter le périmètre du rectangle, $17$ cm, et celui du triangle, $15$ cm : le côté commun serait compté deux fois alors qu'il n'est pas sur le contour.
:::""",
        "figure_corrige": "g5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Polygones et triangles",
        "intro": "Nommer un polygone dans l'ordre du contour, trouver ses diagonales, reconnaître et construire les triangles usuels.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("f1", "f2", "f3", "f4", "f5")],
    },
    {
        "titre": "Quadrilatères et constructions",
        "intro": "Reconnaître rectangle, losange et carré, utiliser leurs propriétés, construire et calculer le contour d'un assemblage.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("g1", "g2", "g3", "g4", "g5")],
    },
]}
