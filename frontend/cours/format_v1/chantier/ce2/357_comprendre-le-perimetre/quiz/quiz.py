# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Comprendre le périmètre » (CE2, notion 357).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (figures tracées à l'échelle, contour en vert épais, longueurs écrites le long des côtés ;
maison carré + toit avec le côté intérieur en pointillés ; rectangles, carrés et triangles comparés).
Vérifications : verif_quiz.py (chaque figure relue côté par côté, contour recalculé ; échanges d'unités refaits ;
pièges recalculés : deux côtés voisins seulement, côté intérieur compté, unités mélangées, demi-tour, périmètre
pris pour le côté du carré).
Parties = sections I à V du cours (cours_*.txt) ; quiz _P[0:3] et _P[3:5].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Le contour d’une figure",
    "Rectangles et carrés",
    "Le triangle",
    "Une unité commune",
    "Même périmètre, formes différentes",
]

_CHAPITRE = {
    "notion": 357,
    "titre": "Comprendre le périmètre",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : le contour, rectangles, carrés, triangles
    {
        "id": "e1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Ce qu'est le périmètre",
        "partie": _P[0],
        "enonce": r"Qu'est-ce que le périmètre d'une figure ?",
        "choix": ["La longueur de tout son contour", "La place occupée par son intérieur",
                  "La longueur de son plus grand côté", "Le nombre de ses côtés"],
        "bonne": 0,
        "explication": r"""1. **Le contour** : c'est le bord de la figure, le chemin qui en fait le tour (figure).
2. **Faire le tour** : on part d'un sommet, on suit chaque côté une seule fois et l'on revient au départ.
3. **Une longueur** : le périmètre se mesure en mm, en cm ou en m, comme une ficelle posée sur le bord.

::: resultat
Le périmètre est la longueur de tout le contour.
:::

::: attention Erreur fréquente
Penser à l'intérieur de la figure : le périmètre ne compte que le bord.
:::""",
        "figure_corrige": "e1_corrige",
    },
    {
        "id": "e2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Faire tout le tour d'un rectangle",
        "partie": _P[1],
        "enonce": r"Un rectangle mesure $11$ cm sur $4$ cm. Inès dit que son périmètre est de $15$ cm.",
        "reponse": False,
        "explication": r"""1. **Quatre côtés** : les côtés opposés sont égaux : $11$ cm, $4$ cm, $11$ cm et $4$ cm (figure).
2. **Additionner les quatre** : $11 + 4 + 11 + 4 = 30$.
3. **Comprendre l'erreur** : $11 + 4 = 15$ ne compte que deux côtés voisins, la moitié du tour.

::: resultat
Faux : le périmètre est de $30$ cm.
:::

::: attention Erreur fréquente
Additionner seulement les deux longueurs écrites : il faut compter les quatre côtés.
:::""",
        "figure_corrige": "e2_corrige",
    },
    {
        "id": "e3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Périmètres de rectangles et d'un carré",
        "partie": _P[1],
        "enonce": r"Associer chaque figure à son périmètre.",
        "figure": "e3_enonce",
        "gauche": ["Figure K", "Figure L", "Figure M", "Figure N"],
        "droite": [r"$22$ cm", r"$8$ cm", r"$18$ cm", r"$14$ cm"],
        "explication": r"""1. **Les côtés cachés** : dans un rectangle, les côtés opposés sont égaux ; dans un carré, les quatre côtés sont égaux (figure).
2. **Rectangles** : K : $9 + 2 + 9 + 2 = 22$ ; M : $5 + 4 + 5 + 4 = 18$ ; N : $6 + 1 + 6 + 1 = 14$.
3. **Carré** : L : $2 + 2 + 2 + 2 = 8$.

::: resultat
K : $22$ cm ; L : $8$ cm ; M : $18$ cm ; N : $14$ cm.
:::

::: attention Erreur fréquente
Pour le carré, n'ajouter que le côté écrit : il y a quatre côtés égaux à compter.
:::""",
        "figure_corrige": "e3_corrige",
    },
    {
        "id": "e4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Le tour d'un triangle",
        "partie": _P[2],
        "enonce": r"Un triangle a des côtés de $10$ cm, $6$ cm et $7$ cm. Son périmètre est de $23$ cm.",
        "reponse": True,
        "explication": r"""1. **Trois côtés** : un triangle a trois côtés, tous différents ici (figure).
2. **Additionner** : $10 + 6 + 7 = 23$.
3. **Écrire l'unité** : le tour mesure $23$ cm.

::: resultat
Vrai : le périmètre est de $23$ cm.
:::

::: attention Erreur fréquente
Compter quatre côtés comme pour un rectangle : un triangle n'en a que trois.
:::""",
        "figure_corrige": "e4_corrige",
    },
    {
        "id": "e5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le contour d'une maison",
        "partie": _P[0],
        "enonce": r"Cette maison est faite d'un carré de $4$ cm de côté et d'un toit en triangle de côtés $4$ cm, $3$ cm et $3$ cm, posé sur le carré. Cocher les affirmations justes.",
        "figure": "e5_enonce",
        "choix": [r"Le côté commun au carré et au toit ne fait pas partie du contour.",
                  r"Le contour de la maison a $5$ côtés.",
                  r"Le périmètre de la maison est de $18$ cm.",
                  r"Le périmètre de la maison est de $26$ cm.",
                  r"Le périmètre de la maison est de $22$ cm."],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Le contour** : le côté commun est à l'intérieur de la maison ; il ne fait pas partie du bord (figure).
2. **Les côtés du bord** : trois côtés du carré et deux côtés du toit, soit $5$ côtés.
3. **Additionner** : $4 + 4 + 4 + 3 + 3 = 18$.

::: resultat
Justes : le côté commun n'est pas dans le contour ; le contour a $5$ côtés ; le périmètre est de $18$ cm.
:::

::: attention Erreur fréquente
Ajouter les deux périmètres ($26$ cm) ou compter une fois le côté intérieur ($22$ cm).
:::""",
        "figure_corrige": "e5_corrige",
    },
    # ================================================================ quiz 2 : unité commune, même périmètre
    {
        "id": "f1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Mélanger les unités",
        "partie": _P[3],
        "enonce": r"Un rectangle a deux côtés de $9$ cm et deux côtés de $12$ mm. Son périmètre est de $42$ cm.",
        "reponse": False,
        "explication": r"""1. **Une unité commune** : $9$ cm font $90$ mm (figure).
2. **Additionner en millimètres** : $90 + 12 + 90 + 12 = 204$, soit $204$ mm.
3. **Comprendre l'erreur** : $9 + 12 + 9 + 12 = 42$ mélange des centimètres et des millimètres.

::: resultat
Faux : le périmètre est de $204$ mm.
:::

::: attention Erreur fréquente
Additionner des nombres écrits dans deux unités différentes sans les échanger d'abord.
:::""",
        "figure_corrige": "f1_corrige",
    },
    {
        "id": "f2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Un triangle en millimètres",
        "partie": _P[3],
        "enonce": r"Un triangle a des côtés de $4$ cm, $35$ mm et $25$ mm. Quel est son périmètre ?",
        "choix": [r"$100$ mm", r"$64$ mm", r"$64$ cm", r"$10$ mm"],
        "bonne": 0,
        "explication": r"""1. **Une unité commune** : $4$ cm font $40$ mm (figure).
2. **Additionner** : $40 + 35 + 25 = 100$.
3. **Écrire l'unité** : le périmètre est de $100$ mm, soit $10$ cm.

::: resultat
$100$ mm.
:::

::: attention Erreur fréquente
Additionner $4 + 35 + 25 = 64$ sans échanger les centimètres.
:::""",
        "figure_corrige": "f2_corrige",
    },
    {
        "id": "f3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Une affiche en centimètres",
        "partie": _P[3],
        "enonce": r"Une affiche rectangulaire mesure $1$ m sur $30$ cm. On cherche son périmètre en centimètres. Remettre les étapes dans l'ordre.",
        "etapes": [r"Choisir une unité commune : le centimètre.",
                   r"Échanger : $1$ m font $100$ cm.",
                   r"Additionner les quatre côtés : $100 + 30 + 100 + 30 = 260.$",
                   r"Écrire l'unité : le périmètre est de $260$ cm."],
        "explication": r"""1. **Une unité commune** : la réponse est attendue en centimètres (figure).
2. **Échanger, puis additionner** : $1$ m font $100$ cm ; $100 + 30 + 100 + 30 = 260$.
3. **Écrire l'unité** : un périmètre est une longueur, on écrit « cm ».

::: resultat
Unité commune, échange, addition, unité : le périmètre est de $260$ cm.
:::

::: attention Erreur fréquente
Additionner $1 + 30 + 1 + 30$ : le mètre n'a pas été échangé.
:::""",
        "figure_corrige": "f3_corrige",
    },
    {
        "id": "f4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Même périmètre, formes différentes",
        "partie": _P[4],
        "enonce": r"Un rectangle de $16$ cm sur $4$ cm et un carré de $10$ cm de côté ont le même périmètre.",
        "reponse": True,
        "explication": r"""1. **Le rectangle** : $16 + 4 + 16 + 4 = 40$ (figure).
2. **Le carré** : $10 + 10 + 10 + 10 = 40$.
3. **Comparer** : les deux contours mesurent $40$ cm, mais les figures n'ont pas la même forme.

::: resultat
Vrai : les deux périmètres sont de $40$ cm.
:::

::: attention Erreur fréquente
Croire que des figures différentes ont forcément des périmètres différents.
:::""",
        "figure_corrige": "f4_corrige",
    },
    {
        "id": "f5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Retrouver le côté d'un carré",
        "partie": _P[4],
        "enonce": r"Un carré a le même périmètre qu'un rectangle de $12$ cm sur $10$ cm. Quelle est la longueur du côté du carré, en centimètres ?",
        "figure": "f5_enonce",
        "nature": "nombre",
        "reponses": ["11"],
        "acceptees": ["11"],
        "refusees": ["44", "22"],
        "placeholder": "nombre",
        "unite": "cm",
        "explication": r"""1. **Le périmètre du rectangle** : $12 + 10 + 12 + 10 = 44$ (figure).
2. **Partager entre quatre côtés égaux** : il faut un nombre qui, ajouté quatre fois, donne $44$.
3. **Trouver et vérifier** : $11 + 11 + 11 + 11 = 44$.

::: resultat
Le côté du carré mesure $11$ cm.
:::

::: attention Erreur fréquente
Répondre $44$ (le périmètre, pas le côté) ou $22$ (un demi-tour).
:::""",
        "figure_corrige": "f5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Le tour des figures",
        "intro": "Comprendre le contour, puis faire le tour des rectangles, des carrés et des triangles.",
        "duree": 8,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("e1", "e2", "e3", "e4", "e5")],
    },
    {
        "titre": "Unités et formes",
        "intro": "Calculer dans une unité commune et comparer des périmètres de formes différentes.",
        "duree": 8,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("f1", "f2", "f3", "f4", "f5")],
    },
]}
