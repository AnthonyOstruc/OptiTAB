# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Droites, cercles et constructions » (CM1, notion 326).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (demi-droite, milieu codé, segment, droite, demi-droite et longueur, point à égale
distance hors du segment, droites parallèles et perpendiculaires codées, cercle et compas, équerre posée, parallèle
avec une auxiliaire, cercle et disque, programme de construction).
Vérifications : verif_quiz.py (notations relues sur les figures, milieu et longueurs recalculés, relations entre
droites recalculées d'après leurs directions, angles droits contrôlés, distances au centre recalculées).
Parties = sections I à VI du cours (cours_*.txt) ; quiz _P[0:3] et _P[3:6].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Des mots précis",
    "Milieu et codes",
    "Deux droites",
    "Construire avec l'équerre",
    "Cercle, disque et distances",
    "Suivre un programme",
]

_CHAPITRE = {
    "notion": 326,
    "titre": "Droites, cercles et constructions",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : nommer, coder, comparer des droites
    {
        "id": "d1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Nommer une demi-droite",
        "partie": _P[0],
        "enonce": r"Comment nomme-t-on l'objet tracé ?",
        "figure": "d1_enonce",
        "choix": [r"[RV)", r"[RV]", r"(RV)", r"[VR)"],
        "bonne": 0,
        "explication": r"""1. **Regarder les bouts** : le tracé commence au point $R$ et continue sans fin après $V$ (figure).
2. **Choisir les signes** : un crochet [ du côté où le tracé s'arrête, une parenthèse ) du côté où il continue.
3. **L'ordre des lettres** : on écrit d'abord l'origine $R$, puis le point $V$ par lequel passe le tracé.

::: resultat
L'objet tracé est la demi-droite [RV).
:::

::: attention Erreur fréquente
Écrire [VR) : cette demi-droite partirait de $V$ ; l'origine s'écrit toujours en premier.
:::""",
        "figure_corrige": "d1_corrige",
    },
    {
        "id": "d2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le milieu d'un segment",
        "partie": _P[1],
        "enonce": r"Le point $M$ est sur [JK] et $JM = MK = 3{,}6$ cm. Alors $M$ est le milieu de [JK] et $JK$ mesure $7{,}2$ cm.",
        "reponse": True,
        "explication": r"""1. **Les deux conditions** : $M$ est sur le segment [JK] et à la même distance de $J$ et de $K$ (figure).
2. **Conclure** : $M$ est donc le milieu de [JK].
3. **La longueur** : $3{,}6 + 3{,}6 = 7{,}2$ : $JK$ mesure $7{,}2$ cm.

::: resultat
Vrai : $M$ est le milieu de [JK] et $JK = 7{,}2$ cm.
:::

::: attention Erreur fréquente
Répondre $3{,}6$ cm pour $JK$ : $3{,}6$ cm n'est que la moitié du segment.
:::""",
        "figure_corrige": "d2_corrige",
    },
    {
        "id": "d3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Quatre écritures",
        "partie": _P[0],
        "enonce": r"Associer chaque écriture à ce qu'elle désigne.",
        "gauche": [r"[UW]", r"(UW)", r"[UW)", r"$UW$"],
        "droite": [r"le segment d'extrémités $U$ et $W$", r"la droite passant par $U$ et $W$",
                   r"la demi-droite d'origine $U$ passant par $W$", r"la longueur du segment [UW]"],
        "explication": r"""1. **Les crochets** : [UW] s'arrête en $U$ et en $W$ : c'est un segment (figure).
2. **Les parenthèses** : (UW) continue des deux côtés : c'est une droite ; [UW) part de $U$ et continue après $W$ : c'est une demi-droite.
3. **Sans signe** : $UW$ est un nombre, la longueur du segment [UW].

::: resultat
[UW] : le segment d'extrémités $U$ et $W$ ; (UW) : la droite passant par $U$ et $W$ ; [UW) : la demi-droite d'origine $U$ passant par $W$ ; $UW$ : la longueur du segment [UW].
:::

::: attention Erreur fréquente
Confondre (UW) et [UW) : la droite n'a ni début ni fin, la demi-droite commence en $U$.
:::""",
        "figure_corrige": "d3_corrige",
    },
    {
        "id": "d4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Égale distance ou milieu ?",
        "partie": _P[1],
        "enonce": r"Sur la figure, $NL = NQ = 2{,}7$ cm. Donc $N$ est le milieu de [LQ].",
        "figure": "d4_enonce",
        "reponse": False,
        "explication": r"""1. **Lire les codes** : les traits identiques disent que $NL = NQ$ : $N$ est à égale distance de $L$ et de $Q$ (figure).
2. **La deuxième condition** : un milieu doit aussi être sur le segment ; or $N$ est au-dessus de [LQ].
3. **Le vrai milieu** : c'est le point $I$ de [LQ] tel que $LI = IQ$.

::: resultat
Faux : $N$ est à égale distance de $L$ et de $Q$, mais il n'est pas sur [LQ] ; ce n'est pas le milieu.
:::

::: attention Erreur fréquente
Ne vérifier que les longueurs égales : le milieu doit aussi appartenir au segment.
:::""",
        "figure_corrige": "d4_corrige",
    },
    {
        "id": "d5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Sécantes, perpendiculaires, parallèles",
        "partie": _P[2],
        "enonce": r"Les petits carrés codent des angles droits. Cocher les affirmations justes.",
        "figure": "d5_enonce",
        "choix": [r"(a) et (b) sont parallèles.",
                  r"(a) et (c) sont perpendiculaires.",
                  r"(s) et (a) sont sécantes.",
                  r"(s) et (a) sont perpendiculaires.",
                  r"(b) et (c) sont parallèles."],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Les codes** : (a) et (b) forment chacune un angle droit avec (c) : elles sont perpendiculaires à (c) (figure).
2. **La propriété** : deux droites perpendiculaires à une même droite sont parallèles : (a) et (b) sont parallèles.
3. **La droite (s)** : elle coupe (a), donc elles sont sécantes, mais sans angle droit : elles ne sont pas perpendiculaires ; (b) coupe (c), elles ne sont pas parallèles.

::: resultat
Justes : (a) et (b) sont parallèles ; (a) et (c) sont perpendiculaires ; (s) et (a) sont sécantes.
:::

::: attention Erreur fréquente
Croire que deux droites qui se coupent sont forcément perpendiculaires : il faut un angle droit.
:::""",
        "figure_corrige": "d5_corrige",
    },
    # ================================================================ quiz 2 : construire
    {
        "id": "e1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Rayon et diamètre",
        "partie": _P[4],
        "enonce": r"Pour tracer un cercle de diamètre $11$ cm, on ouvre le compas de $5{,}5$ cm.",
        "reponse": True,
        "explication": r"""1. **L'ouverture du compas** : c'est le rayon, du centre jusqu'au cercle (figure).
2. **Diamètre et rayon** : le diamètre vaut deux rayons.
3. **Calculer** : $11 \div 2 = 5{,}5$ : on ouvre le compas de $5{,}5$ cm.

::: resultat
Vrai : le rayon mesure $5{,}5$ cm, c'est l'ouverture du compas.
:::

::: attention Erreur fréquente
Ouvrir le compas de $11$ cm : on obtiendrait un cercle deux fois trop grand.
:::""",
        "figure_corrige": "e1_corrige",
    },
    {
        "id": "e2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Tracer une perpendiculaire",
        "partie": _P[3],
        "enonce": r"On veut tracer la perpendiculaire à la droite (r) passant par le point $K$. Comment placer l'équerre ?",
        "choix": [r"Un côté de l'angle droit le long de (r), l'autre côté passant par $K$.",
                  r"Le grand côté de l'équerre le long de (r), puis on trace par $K$.",
                  r"Un côté de l'angle droit passant par $K$, l'autre posé n'importe où.",
                  r"Le coin de l'équerre sur $K$, sans toucher la droite (r)."],
        "bonne": 0,
        "explication": r"""1. **Le coin de l'équerre** : c'est lui qui donne l'angle droit (figure).
2. **Deux contraintes** : un côté de l'angle droit sur (r), pour l'angle droit avec (r) ; l'autre côté passant par $K$, pour passer par le point.
3. **Tracer et coder** : on trace le long de l'autre côté, puis on code l'angle droit.

::: resultat
Un côté de l'angle droit le long de (r), l'autre côté passant par $K$.
:::

::: attention Erreur fréquente
Poser le grand côté de l'équerre sur la droite : ce côté ne fait pas un angle droit avec les deux autres.
:::""",
        "figure_corrige": "e2_corrige",
    },
    {
        "id": "e3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Une parallèle avec une auxiliaire",
        "partie": _P[3],
        "enonce": r"Remettre dans l'ordre les étapes pour tracer la parallèle à la droite (t) passant par le point $J$.",
        "etapes": [r"Poser l'équerre sur (t), l'autre côté de l'angle droit passant par $J.$",
                   r"Tracer cette perpendiculaire à (t) : c'est la droite auxiliaire.",
                   r"Poser l'équerre sur l'auxiliaire, le coin de l'angle droit en $J.$",
                   r"Tracer la perpendiculaire à l'auxiliaire passant par $J.$",
                   r"Conclure : elle est parallèle à (t), car toutes deux sont perpendiculaires à l'auxiliaire."],
        "explication": r"""1. **Une auxiliaire** : on trace d'abord une perpendiculaire à (t) passant par $J$ (figure).
2. **Une seconde perpendiculaire** : par $J$, on trace la perpendiculaire à cette auxiliaire.
3. **Justifier** : les deux droites sont perpendiculaires à la même auxiliaire, donc parallèles.

::: resultat
Équerre sur (t) et par $J$ ; tracer l'auxiliaire ; équerre sur l'auxiliaire en $J$ ; tracer la perpendiculaire à l'auxiliaire ; conclure.
:::

::: attention Erreur fréquente
Tracer la seconde droite à l'œil : sans le second angle droit, rien ne garantit qu'elle est parallèle à (t).
:::""",
        "figure_corrige": "e3_corrige",
    },
    {
        "id": "e4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Cercle ou disque ?",
        "partie": _P[4],
        "enonce": r"Un cercle a pour centre $O$ et pour rayon $3$ cm. Le point $Z$ est à $2{,}2$ cm de $O$ : il est sur le cercle.",
        "reponse": False,
        "explication": r"""1. **Le cercle** : ce sont les points situés exactement à $3$ cm de $O$, le bord seulement (figure).
2. **Comparer** : $2{,}2 < 3$ : $Z$ est plus près de $O$ que le bord.
3. **Conclure** : $Z$ est à l'intérieur, dans le disque, mais pas sur le cercle.

::: resultat
Faux : $Z$ est dans le disque, pas sur le cercle.
:::

::: attention Erreur fréquente
Confondre le cercle et le disque : le cercle n'est que le bord, le disque comprend aussi l'intérieur.
:::""",
        "figure_corrige": "e4_corrige",
    },
    {
        "id": "e5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Suivre un programme",
        "partie": _P[5],
        "enonce": r"Tracer un rectangle $WXYZ$ avec $WX = 9$ cm et $XY = 5$ cm. Placer le milieu $M$ de [WX]. Tracer le cercle de centre $W$ passant par $M$. Quel est le diamètre de ce cercle, en cm ?",
        "nature": "nombre",
        "reponses": ["9"],
        "acceptees": ["9"],
        "refusees": ["4,5", "5", "18"],
        "placeholder": "nombre",
        "explication": r"""1. **Le milieu** : $M$ partage [WX] en deux : $WM = 9 \div 2 = 4{,}5$ (figure).
2. **Le rayon** : le cercle de centre $W$ passe par $M$ : son rayon est $WM$, soit $4{,}5$ cm.
3. **Le diamètre** : deux rayons : $2 \times 4{,}5 = 9$.

::: resultat
Le diamètre du cercle mesure $9$ cm.
:::

::: attention Erreur fréquente
Répondre $4{,}5$ cm : c'est le rayon ; le diamètre en vaut deux.
:::""",
        "figure_corrige": "e5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Nommer, coder, comparer des droites",
        "intro": "Nommer segments, droites et demi-droites, reconnaître un milieu, distinguer droites sécantes, perpendiculaires et parallèles.",
        "duree": 8,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("d1", "d2", "d3", "d4", "d5")],
    },
    {
        "titre": "Construire avec l'équerre et le compas",
        "intro": "Tracer une perpendiculaire et une parallèle, utiliser rayon et diamètre, distinguer cercle et disque, suivre un programme.",
        "duree": 8,
        "parties": _P[3:6],
        "questions": [_Q[i] for i in ("e1", "e2", "e3", "e4", "e5")],
    },
]}
