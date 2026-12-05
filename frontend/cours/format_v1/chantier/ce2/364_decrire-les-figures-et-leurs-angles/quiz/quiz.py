# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Décrire les figures et leurs angles » (CE2, notion 364).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (polygones tournés, côtés numérotés ; angles comparés par superposition ; équerre posée
sur un angle ; quadrilatères et triangle codés : petits carrés pour les angles droits, traits pour les côtés de même
longueur ; diagonales ; cercle, rayon et diamètre ; disques rangés dans une boîte).
Vérifications : verif_quiz.py (géométrie recalculée par les coordonnées : nombre de côtés, ouverture de chaque angle,
angles droits codés vraiment droits, côtés codés vraiment égaux, nature de chaque figure ; diagonales = sommets non
voisins ; disques tangents entre eux et aux bords de la boîte).
Parties = sections I à VI du cours (cours_*.txt) ; quiz _P[0:3] et _P[3:6].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Côtés et sommets",
    "Les angles",
    "Les quadrilatères",
    "Le triangle rectangle",
    "Les diagonales",
    "Cercle et disque",
]

_CHAPITRE = {
    "notion": 364,
    "titre": "Décrire les figures et leurs angles",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : polygones, angles et quadrilatères
    {
        "id": "s1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Compter les côtés",
        "partie": _P[0],
        "enonce": r"Comment s'appelle ce polygone ?",
        "figure": "s1_enonce",
        "choix": ["Un hexagone", "Un quadrilatère", "Un pentagone", "Un octogone"],
        "bonne": 0,
        "explication": r"""1. **Suivre le contour** : on part d'un sommet et l'on compte chaque côté jusqu'au retour au départ (figure).
2. **Compter** : on trouve $6$ côtés et $6$ sommets.
3. **Nommer** : un polygone à six côtés est un hexagone.

::: resultat
Un hexagone.
:::

::: attention Erreur fréquente
Voir un rectangle auquel il manque un coin et répondre quadrilatère : le creux ajoute deux côtés.
:::""",
        "figure_corrige": "s1_corrige",
    },
    {
        "id": "s2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Longueur des traits",
        "partie": _P[1],
        "enonce": r"L'angle K est plus ouvert que l'angle L, car ses côtés sont plus longs.",
        "figure": "s2_enonce",
        "reponse": False,
        "explication": r"""1. **Ce qui compte** : l'ouverture entre les deux côtés, pas la longueur des traits (figure).
2. **Comparer** : on pose l'angle L sur l'angle K, même sommet et un côté commun : l'angle L dépasse.
3. **Conclure** : l'angle L est le plus ouvert, même avec des côtés plus courts.

::: resultat
Faux : l'angle L est plus ouvert que l'angle K.
:::

::: attention Erreur fréquente
Juger un angle à la longueur de ses côtés : allonger les côtés ne change pas l'angle.
:::""",
        "figure_corrige": "s2_corrige",
    },
    {
        "id": "s3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Lire les codes",
        "partie": _P[2],
        "enonce": r"Associer chaque figure codée à son nom.",
        "figure": "s3_enonce",
        "gauche": ["La figure K", "La figure L", "La figure M", "La figure N"],
        "droite": ["un carré", "un rectangle", "un losange", "un triangle rectangle"],
        "explication": r"""1. **Lire les codes** : un petit carré marque un angle droit ; des traits pareils marquent des côtés de même longueur (figure).
2. **Les quadrilatères** : K a quatre angles droits et quatre côtés égaux ; L a quatre angles droits, mais seulement ses côtés opposés égaux ; M a quatre côtés égaux sans angle droit.
3. **Le triangle** : N a trois côtés et un angle droit.

::: resultat
K : un carré ; L : un rectangle ; M : un losange ; N : un triangle rectangle.
:::

::: attention Erreur fréquente
Nommer K losange parce qu'il est penché : sa position ne change pas son nom, et ses quatre angles droits en font un carré.
:::""",
        "figure_corrige": "s3_corrige",
    },
    {
        "id": "s4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "L'équerre sur un angle",
        "partie": _P[1],
        "enonce": r"On a posé une équerre sur l'angle G. L'angle G est un angle aigu.",
        "figure": "s4_enonce",
        "reponse": False,
        "explication": r"""1. **Poser l'équerre** : son coin est sur le sommet G et un bord suit un côté de l'angle (figure).
2. **Regarder l'autre côté** : il passe en dehors de l'équerre : l'angle est plus ouvert que le coin droit.
3. **Conclure** : plus ouvert qu'un angle droit, c'est un angle obtus.

::: resultat
Faux : l'angle G est obtus.
:::

::: attention Erreur fréquente
Confondre aigu et obtus : aigu veut dire plus fermé que l'angle droit, obtus plus ouvert.
:::""",
        "figure_corrige": "s4_corrige",
    },
    {
        "id": "s5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Un quadrilatère codé",
        "partie": _P[2],
        "enonce": r"Cocher les affirmations justes sur la figure UVWX.",
        "figure": "s5_enonce",
        "choix": ["C'est un quadrilatère.", "C'est un rectangle.", "Ses côtés opposés ont la même longueur.", "C'est un losange.",
                  "C'est un carré."],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Les angles** : les quatre petits carrés codent quatre angles droits (figure).
2. **Les côtés** : un trait sur les deux grands côtés, deux traits sur les deux petits : les côtés opposés ont la même longueur, pas les quatre côtés.
3. **Nommer** : quatre côtés et quatre angles droits, c'est un rectangle ; sans quatre côtés égaux, ce n'est ni un losange ni un carré.

::: resultat
Justes : c'est un quadrilatère, c'est un rectangle, et ses côtés opposés ont la même longueur.
:::

::: attention Erreur fréquente
Dire carré parce qu'il a quatre angles droits : un carré doit aussi avoir quatre côtés de même longueur.
:::""",
        "figure_corrige": "s5_corrige",
    },
    # ================================================================ quiz 2 : triangle rectangle, diagonales et cercle
    {
        "id": "t1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Où est l'angle droit ?",
        "partie": _P[3],
        "enonce": r"Le triangle IJK est rectangle en J.",
        "figure": "t1_enonce",
        "reponse": True,
        "explication": r"""1. **Le code** : le petit carré est placé au sommet J (figure).
2. **Ce qu'il dit** : l'angle formé par les côtés $[JI]$ et $[JK]$ est droit.
3. **Conclure** : un triangle qui a un angle droit est rectangle ; celui-ci l'est en J.

::: resultat
Vrai : le triangle IJK est rectangle en J.
:::

::: attention Erreur fréquente
Dire rectangle en I en lisant la première lettre du nom : on regarde le sommet où se trouve le petit carré.
:::""",
        "figure_corrige": "t1_corrige",
    },
    {
        "id": "t2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Côté ou diagonale",
        "partie": _P[4],
        "enonce": r"Quel segment est une diagonale du quadrilatère MNPQ ?",
        "figure": "t2_enonce",
        "choix": [r"$[MP]$", r"$[MN]$", r"$[NP]$", r"$[QM]$"],
        "bonne": 0,
        "explication": r"""1. **Les voisins** : en suivant le contour M, N, P, Q, les sommets voisins de M sont N et Q (figure).
2. **Le sommet opposé** : P n'est pas voisin de M : $[MP]$ relie deux sommets opposés.
3. **Conclure** : $[MN]$, $[NP]$ et $[QM]$ relient des sommets voisins : ce sont des côtés.

::: resultat
$[MP]$.
:::

::: attention Erreur fréquente
Prendre un côté pour une diagonale : une diagonale traverse la figure d'un sommet à son sommet opposé.
:::""",
        "figure_corrige": "t2_corrige",
    },
    {
        "id": "t3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Construire un triangle rectangle",
        "partie": _P[3],
        "enonce": r"On veut construire un triangle XYZ rectangle en X. Ranger les étapes dans l'ordre.",
        "etapes": [r"Tracer d'abord le segment $[XY]$ à la règle.",
                   r"Placer le coin de l'équerre au point $X$, un bord le long du segment.",
                   r"Tracer $[XZ]$ le long de l'autre bord de l'équerre.",
                   r"Joindre $Y$ et $Z$, puis coder l'angle droit en $X$ par un petit carré."],
        "explication": r"""1. **Le premier côté** : on trace d'abord $[XY]$ à la règle (figure).
2. **L'angle droit** : le coin de l'équerre en $X$, un bord sur $[XY]$ ; on trace $[XZ]$ le long de l'autre bord.
3. **Terminer** : on joint $Y$ et $Z$ et l'on code l'angle droit en $X$.

::: resultat
Tracer $[XY]$, placer l'équerre en $X$, tracer $[XZ]$, joindre $Y$ et $Z$ et coder l'angle droit.
:::

::: attention Erreur fréquente
Placer le coin de l'équerre en $Y$ : l'angle droit serait alors en $Y$, et non en $X$.
:::""",
        "figure_corrige": "t3_corrige",
    },
    {
        "id": "t4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Rayon et diamètre",
        "partie": _P[5],
        "enonce": r"Le cercle de centre R a un rayon de $6$ cm : son diamètre mesure $12$ cm.",
        "figure": "t4_enonce",
        "reponse": True,
        "explication": r"""1. **Le diamètre** : il relie deux points du cercle en passant par le centre R (figure).
2. **Deux rayons** : il est formé de deux rayons bout à bout : $6 + 6 = 12$.
3. **Conclure** : le diamètre mesure $12$ cm.

::: resultat
Vrai : le diamètre mesure $12$ cm.
:::

::: attention Erreur fréquente
Confondre le rayon et le diamètre, et croire que le diamètre mesure aussi $6$ cm.
:::""",
        "figure_corrige": "t4_corrige",
    },
    {
        "id": "t5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Des disques dans une boîte",
        "partie": _P[5],
        "enonce": r"Trois disques identiques sont rangés côte à côte dans une boîte de $24$ cm de long : ils se touchent et touchent les bords. Quel est le rayon d'un disque ?",
        "figure": "t5_enonce",
        "nature": "nombre",
        "reponses": ["4"],
        "acceptees": ["4"],
        "refusees": ["8", "12"],
        "unite": "cm",
        "placeholder": "nombre",
        "explication": r"""1. **Les diamètres** : la longueur de la boîte est faite de trois diamètres bout à bout (figure).
2. **Un diamètre** : $3 \times 8 = 24$, donc un diamètre mesure $8$ cm.
3. **Le rayon** : un diamètre vaut deux rayons et $4 + 4 = 8$, donc le rayon mesure $4$ cm.

::: resultat
$4$ cm.
:::

::: attention Erreur fréquente
Répondre $8$ cm, la longueur d'un diamètre, ou $12$ cm, la moitié de la boîte.
:::""",
        "figure_corrige": "t5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Polygones, angles et quadrilatères",
        "intro": "Compter les côtés d'un polygone, comparer des angles et reconnaître les quadrilatères codés.",
        "duree": 8,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("s1", "s2", "s3", "s4", "s5")],
    },
    {
        "titre": "Triangle rectangle, diagonales et cercle",
        "intro": "Reconnaître et construire un triangle rectangle, trouver les diagonales, utiliser rayon et diamètre.",
        "duree": 8,
        "parties": _P[3:6],
        "questions": [_Q[i] for i in ("t1", "t2", "t3", "t4", "t5")],
    },
]}
