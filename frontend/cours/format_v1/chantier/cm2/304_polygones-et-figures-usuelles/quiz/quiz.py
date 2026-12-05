# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Polygones et figures usuelles » (CM2, notion 304).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (pentagone à creux, deux perpendiculaires à une même droite, instruments, triangle
isocèle à l'échelle, triangle codé, trapèze rectangle codé, cercle et disque, triangle équilatéral au compas,
diamètre et point extérieur, trois jetons dans une boîte).
Vérifications : verif_quiz.py (côtés comptés sur la figure, angles droits et longueurs recalculés par les
coordonnées, codes relus, distances au centre comparées au rayon, étapes de construction, calculs refaits).
Parties = sections I à VI du cours (cours_*.txt) ; quiz _P[0:3] et _P[3:6].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Les polygones",
    "Les codes et les droites",
    "Les triangles",
    "Les quadrilatères",
    "Le cercle et le disque",
    "Construire",
]

_CHAPITRE = {
    "notion": 304,
    "titre": "Polygones et figures usuelles",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : polygones, codes et triangles
    {
        "id": "g1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Compter les côtés",
        "partie": _P[0],
        "enonce": r"Voici une figure fermée, tracée uniquement avec des segments. Quel est son nom ?",
        "figure": "g1_enonce",
        "choix": [r"Un pentagone", r"Un quadrilatère", r"Un hexagone", r"Aucun : à cause du creux, ce n'est pas un polygone"],
        "bonne": 0,
        "explication": r"""1. **Suivre le contour** : en partant d'un sommet, on compte les segments un par un jusqu'à revenir au départ : $5$ côtés (figure).
2. **Le creux compte** : les deux segments qui forment le creux sont deux côtés ; le contour est fermé et fait de segments, c'est bien un polygone.
3. **Nommer** : $5$ côtés et $5$ sommets : c'est un pentagone, même tourné.

::: resultat
Cette figure est un pentagone : $5$ côtés et $5$ sommets.
:::

::: attention Erreur fréquente
Compter les deux côtés du creux comme un seul (on trouverait un quadrilatère) ou croire qu'une figure avec un creux n'est pas un polygone.
:::""",
        "figure_corrige": "g1_corrige",
    },
    {
        "id": "g2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Deux perpendiculaires à une même droite",
        "partie": _P[1],
        "enonce": r"Les droites $u$ et $w$ sont toutes les deux perpendiculaires à la droite $v$. Alors les droites $u$ et $w$ sont parallèles.",
        "reponse": True,
        "explication": r"""1. **Lire les données** : $u \perp v$ et $w \perp v$ : chacune coupe $v$ en formant un angle droit (figure).
2. **Comparer les directions** : deux droites perpendiculaires à la même droite ont la même direction, comme les barreaux d'une échelle sur un montant.
3. **Conclure** : $u$ et $w$ ne se rencontrent pas : $u // w$.

::: resultat
Vrai : $u // w$.
:::

::: attention Erreur fréquente
Croire que $u$ et $w$ sont perpendiculaires entre elles : chacune est perpendiculaire à $v$, pas l'une à l'autre.
:::""",
        "figure_corrige": "g2_corrige",
    },
    {
        "id": "g3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Choisir l'instrument",
        "partie": _P[1],
        "enonce": r"Associer chaque contrôle à l'instrument qui convient.",
        "gauche": [r"Vérifier qu'un angle est droit", r"Vérifier que deux droites sont parallèles",
                   r"Comparer deux longueurs sans les mesurer", r"Connaître la longueur d'un côté en centimètres"],
        "droite": [r"L'équerre", r"La règle et l'équerre que l'on fait glisser", r"Le compas", r"La règle graduée"],
        "explication": r"""1. **Angle droit** : on pose le coin de l'équerre sur le sommet et un bord le long d'un côté ; l'autre côté doit suivre l'autre bord (figure).
2. **Parallèles** : un bord de l'équerre sur une droite, la règle fixée contre l'autre bord ; on fait glisser l'équerre jusqu'à la seconde droite, qui doit tomber pile sur le même bord.
3. **Longueurs** : le compas reporte une longueur sans la mesurer ; la règle graduée donne sa mesure en centimètres.

::: resultat
Angle droit : l'équerre. Parallèles : la règle et l'équerre que l'on fait glisser. Comparer sans mesurer : le compas. Longueur en centimètres : la règle graduée.
:::

::: attention Erreur fréquente
Juger à l'œil qu'un angle est droit ou que deux droites sont parallèles : l'allure ne prouve rien, on contrôle avec l'instrument.
:::""",
        "figure_corrige": "g3_corrige",
    },
    {
        "id": "g4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Le sommet principal",
        "partie": _P[2],
        "enonce": r"Le triangle $UVW$ a $UV = 8\ \text{cm}$, $VW = 8\ \text{cm}$ et $UW = 11\ \text{cm}$. Il est isocèle en $W$.",
        "reponse": False,
        "explication": r"""1. **Repérer les côtés égaux** : $[UV]$ et $[VW]$ mesurent tous les deux $8\ \text{cm}$ (figure).
2. **Leur sommet commun** : ces deux côtés se rejoignent en $V$ : le triangle est isocèle en $V$.
3. **Conclure** : $W$ est une extrémité de la base $[UW]$, de $11\ \text{cm}$ ; le triangle n'est pas isocèle en $W$.

::: resultat
Faux : $UVW$ est isocèle en $V$, le sommet commun aux deux côtés égaux.
:::

::: attention Erreur fréquente
Prendre le dernier sommet cité : le sommet principal est celui où se rejoignent les deux côtés égaux.
:::""",
        "figure_corrige": "g4_corrige",
    },
    {
        "id": "g5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Un triangle codé",
        "partie": _P[2],
        "enonce": r"Le triangle $GHI$ est codé sur la figure. Cocher les affirmations justes.",
        "figure": "g5_enonce",
        "choix": [r"$GHI$ est un triangle rectangle.",
                  r"$GHI$ est un triangle isocèle.",
                  r"$GHI$ est un triangle équilatéral.",
                  r"Les angles en $G$ et en $I$ sont égaux.",
                  r"Les droites $(GH)$ et $(HI)$ sont parallèles."],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Lire les codes** : le petit carré en $H$ code un angle droit ; les mêmes traits sur $[HG]$ et $[HI]$ codent deux longueurs égales (figure).
2. **Les noms** : un angle droit, donc rectangle en $H$ ; deux côtés égaux, donc isocèle en $H$ ; pas équilatéral, car ses trois angles seraient égaux, donc tous droits, et un triangle n'a jamais deux angles droits.
3. **Les conséquences** : isocèle en $H$, donc les angles de la base, en $G$ et en $I$, sont égaux ; $(GH)$ et $(HI)$ se coupent en formant un angle droit : elles sont perpendiculaires, pas parallèles.

::: resultat
Justes : rectangle ; isocèle ; angles en $G$ et en $I$ égaux.
:::

::: attention Erreur fréquente
Croire qu'un triangle n'a qu'un seul nom : celui-ci est à la fois rectangle et isocèle.
:::""",
        "figure_corrige": "g5_corrige",
    },
    # ================================================================ quiz 2 : quadrilatères, cercle et constructions
    {
        "id": "h1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Nommer un quadrilatère codé",
        "partie": _P[3],
        "enonce": r"Quel est le nom le plus précis du quadrilatère codé $KLMN$ ?",
        "figure": "h1_enonce",
        "choix": [r"Un trapèze rectangle", r"Un rectangle", r"Un losange", r"Un carré"],
        "bonne": 0,
        "explication": r"""1. **Lire les codes** : les flèches codent deux côtés opposés parallèles, $[KL]$ et $[NM]$ ; les petits carrés codent deux angles droits, en $K$ et en $N$ (figure).
2. **Tester les définitions** : deux côtés opposés parallèles, c'est un trapèze ; avec en plus deux angles droits, c'est un trapèze rectangle.
3. **Écarter les autres** : il n'a que deux angles droits, pas quatre : ni rectangle, ni carré ; ses quatre côtés ne sont pas codés égaux : pas un losange.

::: resultat
$KLMN$ est un trapèze rectangle.
:::

::: attention Erreur fréquente
Voir deux angles droits et conclure « rectangle » : un rectangle en a quatre.
:::""",
        "figure_corrige": "h1_corrige",
    },
    {
        "id": "h2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Sur le cercle et dans le disque",
        "partie": _P[4],
        "enonce": r"Le cercle de centre $E$ a pour rayon $5\ \text{cm}$. Le point $F$ est à $5\ \text{cm}$ de $E$ : il appartient au cercle et aussi au disque de même centre et de même rayon.",
        "reponse": True,
        "explication": r"""1. **Comparer au rayon** : $EF = 5\ \text{cm}$, exactement le rayon : $F$ est sur le cercle (figure).
2. **Le disque** : il est formé du cercle et de tous les points intérieurs ; un point du cercle est donc aussi dans le disque.
3. **Conclure** : $F$ appartient au cercle et au disque.

::: resultat
Vrai : $F$ est sur le cercle, donc aussi dans le disque.
:::

::: attention Erreur fréquente
Croire qu'un point du cercle n'est pas dans le disque : le disque comprend son contour.
:::""",
        "figure_corrige": "h2_corrige",
    },
    {
        "id": "h3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Un triangle équilatéral au compas",
        "partie": _P[5],
        "enonce": r"Remettre dans l'ordre les étapes de construction d'un triangle équilatéral $XYZ$ de côté $7\ \text{cm}$.",
        "etapes": [r"Tracer le segment $[XY]$ de $7\ \text{cm}.$",
                   r"Écarter le compas de la longueur $XY.$",
                   r"Tracer un arc de centre $X$, puis un arc de centre $Y$, sans changer l'écartement.",
                   r"Nommer $Z$ un point où les deux arcs se coupent.",
                   r"Tracer $[XZ]$ et $[YZ]$, puis contrôler les trois côtés au compas."],
        "explication": r"""1. **La base** : on trace $[XY]$ de $7\ \text{cm}$, le premier côté ; l'écartement du compas se prend ensuite sur ce segment (figure).
2. **Les deux arcs** : avec le même écartement, un arc centré en $X$ et un arc centré en $Y$ ; leur point commun $Z$ est à $7\ \text{cm}$ de $X$ et à $7\ \text{cm}$ de $Y$.
3. **Terminer** : on trace $[XZ]$ et $[YZ]$ ; les trois côtés mesurent $7\ \text{cm}$ : $XYZ$ est équilatéral.

::: resultat
Segment $[XY]$, écartement $XY$, deux arcs, point $Z$, côtés $[XZ]$ et $[YZ]$.
:::

::: attention Erreur fréquente
Changer l'écartement entre les deux arcs : $Z$ ne serait plus à la même distance de $X$ et de $Y$.
:::""",
        "figure_corrige": "h3_corrige",
    },
    {
        "id": "h4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Diamètre et disque",
        "partie": _P[4],
        "enonce": r"Un cercle a pour diamètre $18\ \text{cm}$. Un point situé à $11\ \text{cm}$ de son centre appartient au disque de même centre et de même rayon.",
        "reponse": False,
        "explication": r"""1. **Le rayon** : un diamètre vaut deux rayons : $18 \div 2 = 9\ \text{cm}$ (figure).
2. **Comparer** : le point est à $11\ \text{cm}$ du centre, et $11 > 9$.
3. **Conclure** : il est plus loin du centre que le cercle : il est à l'extérieur du disque.

::: resultat
Faux : le rayon mesure $9\ \text{cm}$ et $11 > 9$ : le point est à l'extérieur du disque.
:::

::: attention Erreur fréquente
Comparer la distance au diamètre, $11 < 18$, au lieu de la comparer au rayon.
:::""",
        "figure_corrige": "h4_corrige",
    },
    {
        "id": "h5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Trois jetons dans une boîte",
        "partie": _P[4],
        "enonce": r"Trois jetons ronds de rayon $3{,}5\ \text{cm}$ sont posés en ligne dans une boîte : chacun touche le suivant, et ceux des bouts touchent les bords de la boîte (figure). Quelle est la longueur de la boîte, en centimètres ?",
        "figure": "h5_enonce",
        "nature": "nombre",
        "reponses": ["21"],
        "acceptees": ["21"],
        "refusees": ["10,5", "7"],
        "placeholder": "longueur en cm",
        "explication": r"""1. **Le diamètre d'un jeton** : deux rayons : $3{,}5 + 3{,}5 = 7\ \text{cm}$ (figure).
2. **Trois jetons en ligne** : ils se touchent sans se chevaucher : $7 + 7 + 7 = 21\ \text{cm}$.
3. **Contrôler** : la longueur de la boîte vaut six rayons : $6 \times 3{,}5 = 21\ \text{cm}$.

::: resultat
La boîte mesure $21\ \text{cm}$ de long.
:::

::: attention Erreur fréquente
Additionner les trois rayons (on trouverait $10{,}5\ \text{cm}$) : chaque jeton occupe un diamètre, soit deux rayons.
:::""",
        "figure_corrige": "h5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Polygones, codes et triangles",
        "intro": "Compter les côtés d'un polygone, lire les codes et contrôler avec les instruments, puis nommer un triangle sans se fier à l'allure.",
        "duree": 7,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("g1", "g2", "g3", "g4", "g5")],
    },
    {
        "titre": "Quadrilatères, cercle et constructions",
        "intro": "Nommer un quadrilatère codé, situer un point par rapport à un cercle et à un disque, puis construire au compas.",
        "duree": 7,
        "parties": _P[3:6],
        "questions": [_Q[i] for i in ("h1", "h2", "h3", "h4", "h5")],
    },
]}
