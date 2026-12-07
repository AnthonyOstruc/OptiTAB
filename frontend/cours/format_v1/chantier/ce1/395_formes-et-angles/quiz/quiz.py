# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Formes et angles » (CE1, notion 395).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12). Format album du CE1 : énoncés courts, une image par question.
Figures : figures/figures.py (angles tracés à partir de leurs directions, équerre posée au sommet, petit carré de
l'angle droit, petits traits des longueurs égales ; maison, triangles, polygone, carrés droits et penchés).
Vérifications : verif_quiz.py (chaque ouverture recalculée sur les coordonnées du dessin et classée aigu, droit ou
obtus avec une marge visible ; codages placés seulement sur de vrais angles droits et de vraies longueurs égales ;
côtés, sommets et carrés recomptés ; erreurs des élèves retrouvées : longueur des côtés prise pour l'ouverture,
figure penchée renommée, côtés égaux sans angle droit, départ non marqué).
Parties = sections 1 à 5 du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:5].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Qu’est-ce qu’un angle ?",
    "Aigu, droit, obtus",
    "Carré et rectangle",
    "Triangles et polygones",
    "Tourner ne change pas le nom",
]

_CHAPITRE = {
    "notion": 395,
    "titre": "Formes et angles",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : l'angle, aigu, droit, obtus
    {
        "id": "k1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le sommet",
        "partie": _P[0],
        "enonce": r"Sur ce dessin, quel point est le sommet de l'angle ?",
        "figure": "k1_enonce",
        "choix": [r"le point $M$", r"le point $L$", r"le point $N$", r"le point $P$"],
        "bonne": 0,
        "explication": r"""1. **Les deux côtés** : ce sont les deux traits qui partent du même point (figure).
2. **Le sommet** : c'est le point où les deux côtés se rencontrent, ici $M$.
3. **Les autres points** : $L$ et $N$ sont au bout des côtés ; $P$ est dans l'ouverture.

::: resultat
Le sommet de l'angle est le point $M$.
:::

::: attention Erreur fréquente
Choisir un point au bout d'un côté : le sommet est le point d'où partent les deux côtés.
:::""",
        "figure_corrige": "k1_corrige",
    },
    {
        "id": "k2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le codage",
        "partie": _P[0],
        "enonce": r"Le petit carré dit que cet angle est droit.",
        "figure": "k2_enonce",
        "reponse": True,
        "explication": r"""1. **Le petit carré** : c'est le codage de l'angle droit (figure).
2. **Il a été vérifié** : le coin de l'équerre colle aux deux côtés.
3. **Conclure** : l'angle a l'ouverture du coin de l'équerre, il est droit.

::: resultat
Vrai : le petit carré code un angle droit.
:::

::: attention Erreur fréquente
Croire qu'un angle penché ne peut pas être droit : seule l'ouverture compte, pas la position.
:::""",
        "figure_corrige": "k2_corrige",
    },
    {
        "id": "k3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Aigu, droit, obtus",
        "partie": _P[1],
        "enonce": r"Associer chaque angle à son nom.",
        "figure": "k3_enonce",
        "gauche": [r"Angle $E$", r"Angle $F$", r"Angle $G$"],
        "droite": [r"obtus", r"aigu", r"droit"],
        "explication": r"""1. **Poser l'équerre** sur chaque angle, son coin au sommet (figure).
2. **Comparer l'ouverture** : $E$ est plus ouvert que l'équerre ; $F$ est moins ouvert ; $G$ colle à l'équerre.
3. **Nommer** : plus ouvert, obtus ; moins ouvert, aigu ; comme l'équerre, droit.

::: resultat
$E$ : obtus ; $F$ : aigu ; $G$ : droit.
:::

::: attention Erreur fréquente
Croire que $F$ est le plus ouvert parce que ses côtés sont longs : seule l'ouverture compte.
:::""",
        "figure_corrige": "k3_corrige",
    },
    {
        "id": "k4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Les traits ne comptent pas",
        "partie": _P[1],
        "enonce": r"L'angle $A$ est plus grand que l'angle $B$, car ses côtés sont plus longs.",
        "figure": "k4_enonce",
        "reponse": False,
        "explication": r"""1. **Regarder l'ouverture** : c'est l'écart entre les deux côtés, pas leur longueur (figure).
2. **Reporter l'ouverture de $A$** sur l'angle $B$ : elle tient à l'intérieur.
3. **Comparer** : $B$ est plus ouvert que $A$.

::: resultat
Faux : l'angle $B$ est plus grand que l'angle $A$.
:::

::: attention Erreur fréquente
Juger un angle à la longueur de ses côtés : allonger les côtés ne change pas l'angle.
:::""",
        "figure_corrige": "k4_corrige",
    },
    {
        "id": "k5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Les angles d'une maison",
        "partie": _P[1],
        "enonce": r"Voici une maison dessinée avec $5$ sommets. Cocher les phrases justes.",
        "figure": "k5_enonce",
        "choix": [r"Les angles $A$ et $B$ sont droits.", r"L'angle $D$, en haut du toit, est aigu.", r"Les angles $C$ et $E$ sont obtus.",
                  r"L'angle $D$ est droit.", r"Cette maison a $4$ angles droits."],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **En bas** : l'équerre colle en $A$ et en $B$, ce sont deux angles droits (figure).
2. **En haut du toit** : $D$ est moins ouvert que l'équerre, il est aigu.
3. **Sous le toit** : $C$ et $E$ sont plus ouverts que l'équerre, ils sont obtus.

::: resultat
Justes : Les angles $A$ et $B$ sont droits ; L'angle $D$, en haut du toit, est aigu ; Les angles $C$ et $E$ sont obtus.
:::

::: attention Erreur fréquente
Compter $4$ angles droits comme dans un rectangle : le toit change les angles $C$ et $E$.
:::""",
        "figure_corrige": "k5_corrige",
    },
    # ================================================================ quiz 2 : carré et rectangle, triangles et polygones, figures tournées
    {
        "id": "l1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Carré et rectangle",
        "partie": _P[2],
        "enonce": r"Ce carré a $4$ angles droits : c'est aussi un rectangle.",
        "figure": "l1_enonce",
        "reponse": True,
        "explication": r"""1. **Le rectangle** : il a $4$ angles droits et ses côtés opposés égaux (figure).
2. **Le carré** : il a $4$ angles droits et $4$ côtés égaux, donc ses côtés opposés sont égaux.
3. **Conclure** : le carré a tout ce qu'il faut pour être un rectangle.

::: resultat
Vrai : un carré est un rectangle particulier.
:::

::: attention Erreur fréquente
Croire qu'un rectangle doit avoir deux côtés plus longs : le carré est un rectangle aux $4$ côtés égaux.
:::""",
        "figure_corrige": "l1_corrige",
    },
    {
        "id": "l2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le triangle rectangle",
        "partie": _P[3],
        "enonce": r"Quel triangle est un triangle rectangle ?",
        "figure": "l2_enonce",
        "choix": [r"le triangle $G$", r"le triangle $E$", r"le triangle $F$", r"le triangle $H$"],
        "bonne": 0,
        "explication": r"""1. **Un triangle rectangle** : c'est un triangle qui a un angle droit (figure).
2. **Poser l'équerre** à chaque sommet : elle colle seulement dans le triangle $G$.
3. **Les autres** : $E$ et $H$ n'ont que des angles aigus ; $F$ a un angle obtus.

::: resultat
Le triangle $G$ est un triangle rectangle.
:::

::: attention Erreur fréquente
Écarter $G$ parce qu'il est penché : tourné, il garde son angle droit.
:::""",
        "figure_corrige": "l2_corrige",
    },
    {
        "id": "l3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Compter les côtés",
        "partie": _P[3],
        "enonce": r"Ranger les étapes pour compter les côtés de ce polygone.",
        "figure": "l3_enonce",
        "etapes": [r"Marquer un sommet de départ sur le polygone.",
                   r"Suivre le contour en comptant les côtés un par un.",
                   r"S'arrêter en revenant au sommet de départ.",
                   r"Conclure : $6$ côtés, donc aussi $6$ sommets."],
        "explication": r"""1. **Un départ** : on marque un sommet pour savoir où l'on a commencé (figure).
2. **Le tour** : on suit le contour et on compte $1$, $2$, $3$, $4$, $5$, $6$.
3. **L'arrivée** : on s'arrête au départ ; il y a autant de sommets que de côtés.

::: resultat
Marquer le départ, suivre le contour en comptant, s'arrêter au départ, conclure : $6$ côtés.
:::

::: attention Erreur fréquente
Oublier de marquer le départ : on recompte un côté et on trouve $7$.
:::""",
        "figure_corrige": "l3_corrige",
    },
    {
        "id": "l4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Une figure tournée",
        "partie": _P[4],
        "enonce": r"On a tourné ce carré : la figure penchée n'est plus un carré.",
        "figure": "l4_enonce",
        "reponse": False,
        "explication": r"""1. **Les côtés** : tourner ne change pas leur longueur ; il reste $4$ côtés égaux (figure).
2. **Les angles** : ils restent droits ; l'équerre colle toujours.
3. **Le nom** : mêmes côtés, mêmes angles, donc même nom.

::: resultat
Faux : la figure penchée est toujours un carré.
:::

::: attention Erreur fréquente
Changer le nom d'un carré posé sur la pointe : il a toujours $4$ côtés égaux et $4$ angles droits.
:::""",
        "figure_corrige": "l4_corrige",
    },
    {
        "id": "l5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Reconnaître les carrés",
        "partie": _P[4],
        "enonce": r"Les petits carrés codent les angles droits et les petits traits les côtés égaux. Combien de ces figures sont des carrés ?",
        "figure": "l5_enonce",
        "nature": "nombre",
        "reponses": ["2"],
        "acceptees": ["2"],
        "refusees": ["1", "3", "4"],
        "unite": "",
        "placeholder": "nombre",
        "explication": r"""1. **Un carré** : $4$ côtés égaux et $4$ angles droits, qu'il soit droit ou penché (figure).
2. **Vérifier chaque figure** : $A$ et $D$ ont les deux ; $B$ et $E$ ont des côtés de deux longueurs ; $C$ n'a aucun angle droit.
3. **Compter** : $A$ et $D$, cela fait $2$ carrés.

::: resultat
$2$ figures sont des carrés : $A$ et $D$.
:::

::: attention Erreur fréquente
Compter $C$ : ses $4$ côtés sont égaux, mais sans angle droit ce n'est pas un carré.
:::""",
        "figure_corrige": "l5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "L'angle : aigu, droit ou obtus",
        "intro": "Un sommet, deux côtés, une ouverture ; l'équerre dit si l'angle est aigu, droit ou obtus.",
        "duree": 6,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("k1", "k2", "k3", "k4", "k5")],
    },
    {
        "titre": "Carrés, rectangles, triangles et polygones",
        "intro": "Côtés égaux et angles droits, triangle rectangle, compter les côtés, une figure tournée garde son nom.",
        "duree": 6,
        "parties": _P[2:5],
        "questions": [_Q[i] for i in ("l1", "l2", "l3", "l4", "l5")],
    },
]}
