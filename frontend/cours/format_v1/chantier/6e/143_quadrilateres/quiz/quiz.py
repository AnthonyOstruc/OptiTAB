# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Quadrilatères » (6e, notion 143).

Format : format_v1/QUIZ.md ; de la 6e au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours (consignes
des 03 et 04/12), puis l'épreuve de synthèse (exercice.py).
Figures : figures/figures.py (quadrilatères construits à partir des données, codages, angles droits, quadrillage,
arcs de compas, axes de symétrie et pliage calculés).
Vérifications : verif_quiz.py (contours et diagonales relus sur les noms, natures déduites des seuls codages, côtés et
angles remesurés sur les coordonnées, symétriques recalculés, étapes exécutées dans tous les ordres, appariements
uniques, arcs de compas qui se coupent ou non).
Parties = sections I à V du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:5].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_143", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 143,
    "titre": "Quadrilatères",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : vocabulaire et quadrilatères particuliers
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Nommer un quadrilatère",
        "partie": _P[0],
        "enonce": r"Quel nom désigne aussi le quadrilatère $MNPQ$ de la figure ?",
        "figure": "a1_enonce",
        "choix": [r"$QPNM$", r"$MPNQ$", r"$NQPM$", r"$MNQP$"],
        "bonne": 0,
        "explication": r"""1. **La règle** : on écrit les sommets dans l'ordre du contour, dans un sens ou dans l'autre, en partant de n'importe quel sommet (figure).
2. **Lire $QPNM$** : de $Q$ à $P$, de $P$ à $N$, de $N$ à $M$, puis retour de $M$ à $Q$ ; ce sont les quatre côtés, parcourus dans l'autre sens.
3. **Les autres noms** : $MPNQ$ commence par $[MP]$, $NQPM$ par $[NQ]$, et $MNQP$ passe par $[NQ]$ ; ces segments sont des diagonales, le tracé se croiserait.

::: resultat
$QPNM$ désigne aussi le quadrilatère $MNPQ$.
:::

::: attention Erreur fréquente
Ne regarder que les quatre lettres : $MNQP$ contient les bonnes lettres, mais il fait passer le contour par la diagonale $[NQ]$.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Côtés opposés",
        "partie": _P[0],
        "enonce": r"Dans le quadrilatère $TUVW$, les côtés $[TU]$ et $[VW]$ sont opposés.",
        "reponse": True,
        "explication": r"""1. **Les côtés** : dans $TUVW$, on suit le contour ; les côtés sont $[TU]$, $[UV]$, $[VW]$ et $[WT]$ (figure).
2. **La définition** : deux côtés sont opposés quand ils n'ont aucun sommet commun ; ils sont consécutifs quand ils en partagent un.
3. **Appliquer** : $[TU]$ a pour extrémités $T$ et $U$, $[VW]$ a pour extrémités $V$ et $W$ ; aucune lettre commune.

::: resultat
Vrai : $[TU]$ et $[VW]$ sont deux côtés opposés.
:::

::: attention Erreur fréquente
Confondre côtés opposés et diagonales : $[TV]$ et $[UW]$ joignent des sommets opposés, ce ne sont pas des côtés.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le tour d'un losange",
        "partie": _P[1],
        "enonce": r"$JKLM$ est un losange et $JK = 4{,}7\ \text{cm}$. Quel est son périmètre ?",
        "nature": "nombre",
        "reponses": ["18,8"],
        "acceptees": ["18,8"],
        "refusees": ["9,4", "14,1", "4,7", "22,09"],
        "placeholder": "périmètre",
        "unite": "cm",
        "explication": r"""1. **La définition** : un losange a ses quatre côtés de la même longueur (figure).
2. **Les quatre côtés** : $JK = KL = LM = MJ = 4{,}7\ \text{cm}$.
3. **Le périmètre** : $4 \times 4{,}7 = 18{,}8$.

::: resultat
Le périmètre du losange $JKLM$ est $18{,}8\ \text{cm}$.
:::

::: attention Erreur fréquente
Calculer $4{,}7 \times 4{,}7$ : on multiplie la longueur d'un côté par le nombre de côtés, $4$, pas par elle-même.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Définitions et codages",
        "partie": _P[1],
        "enonce": r"Associer chaque quadrilatère, décrit par son codage, à sa nature.",
        "gauche": [
            r"Quatre angles droits codés, aucun côté codé",
            r"Quatre côtés codés égaux, aucun angle droit codé",
            r"Quatre angles droits et quatre côtés égaux codés",
            r"Deux côtés opposés parallèles, les deux autres non",
        ],
        "droite": [r"rectangle", r"losange", r"carré", r"trapèze"],
        "explication": r"""1. **Les définitions** : rectangle, quatre angles droits ; losange, quatre côtés égaux ; carré, les deux à la fois ; trapèze, deux côtés opposés parallèles (figure).
2. **Les cas sûrs** : seulement des angles droits, c'est un rectangle ; seulement des côtés égaux, c'est un losange ; deux côtés parallèles, un trapèze.
3. **Une seule façon d'associer** : le quadrilatère qui a les deux codages est aussi un rectangle et un losange, mais ces mots sont déjà pris ; sa nature la plus précise est « carré ».

::: resultat
Quatre angles droits : rectangle ; quatre côtés égaux : losange ; les deux : carré ; deux côtés opposés parallèles : trapèze.
:::

::: attention Erreur fréquente
Dire « carré » dès que quatre côtés sont égaux : sans angle droit codé, on peut seulement affirmer « losange ».
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Reconnaître un rectangle",
        "partie": _P[1],
        "enonce": r"D'après leurs codages, quels quadrilatères de la figure sont des rectangles ?",
        "figure": "a5_enonce",
        "choix": [r"La figure 1", r"La figure 2", r"La figure 3", r"La figure 4", r"La figure 5"],
        "bonnes": [0, 1],
        "explication": r"""1. **La définition** : un rectangle a quatre angles droits ; on ne lit que les codages, jamais l'allure du dessin (figure).
2. **Les rectangles** : la figure 2 a ses quatre angles droits codés ; la figure 1 aussi, et ses quatre côtés égaux en font un carré, qui est un rectangle même tourné.
3. **Les autres** : la figure 3 n'a aucun codage, on ne peut rien affirmer ; la figure 4 n'a que des côtés égaux, c'est un losange ; la figure 5 n'a que deux angles droits, c'est un trapèze rectangle.

::: resultat
Justes : la figure 1 (un carré) et la figure 2.
:::

::: attention Erreur fréquente
Choisir la figure 3 parce qu'elle « a l'air » d'un rectangle : sans angle droit codé, rien ne le prouve (ici, ses angles mesurent $87^\circ$ et $93^\circ$).
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : propriétés, constructions et programmes
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Un côté opposé",
        "partie": _P[2],
        "enonce": r"Le rectangle $DEFG$ a pour côtés $DE = 5{,}8\ \text{cm}$ et $EF = 3{,}3\ \text{cm}$. Combien mesure $FG$ ?",
        "choix": [r"$5{,}8\ \text{cm}$", r"$3{,}3\ \text{cm}$", r"$9{,}1\ \text{cm}$", r"$2{,}5\ \text{cm}$"],
        "bonne": 0,
        "explication": r"""1. **La propriété** : dans un rectangle, les côtés opposés ont la même longueur (figure).
2. **Repérer** : dans $DEFG$, le côté $[FG]$ n'a aucun sommet commun avec $[DE]$ ; il lui est opposé.
3. **Conclure** : $FG = DE = 5{,}8\ \text{cm}$.

::: resultat
$FG = 5{,}8\ \text{cm}$.
:::

::: attention Erreur fréquente
Répondre $3{,}3\ \text{cm}$ : $[FG]$ suit $[EF]$ dans le nom, il lui est consécutif, pas opposé.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Une diagonale et un pliage",
        "partie": _P[2],
        "enonce": r"La droite $(BD)$, qui porte une diagonale du rectangle $BCDE$ de la figure, est un axe de symétrie de ce rectangle.",
        "figure": "b2_enonce",
        "reponse": False,
        "explication": r"""1. **Tester un axe** : on plie le long de la droite ; c'est un axe si les deux parties se superposent exactement (figure).
2. **Plier le long de $(BD)$** : le coin $C$ vient en $C'$, hors du rectangle ; il ne retombe pas sur $E$, car $BC$ et $CD$ n'ont pas la même longueur.
3. **Les vrais axes** : un rectangle qui n'est pas un carré a deux axes, les droites qui passent par les milieux de deux côtés opposés.

::: resultat
Faux : la diagonale d'un rectangle (non carré) n'est pas un axe de symétrie.
:::

::: attention Erreur fréquente
Penser que les diagonales sont des axes comme pour le carré : en pliant, un coin du rectangle dépasse.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Un carré penché sur quadrillage",
        "partie": _P[3],
        "enonce": r"Sur le quadrillage, on construit le carré $LMNP$ : pour aller de $L$ à $M$, on avance de $4$ carreaux vers la droite et on monte de $1$ carreau. Pour aller de $M$ à $N$, de combien de carreaux faut-il monter ?",
        "figure": "b3_enonce",
        "nature": "nombre",
        "reponses": ["4"],
        "acceptees": ["4"],
        "refusees": ["1", "3", "5"],
        "placeholder": "carreaux",
        "unite": "carreaux",
        "explication": r"""1. **La méthode** : dans un carré, chaque côté s'obtient en tournant le précédent d'un quart de tour ; sur le quadrillage, les nombres de carreaux s'échangent (figure).
2. **Tourner le déplacement** : de $L$ à $M$ : $4$ vers la droite et $1$ vers le haut ; de $M$ à $N$ : $4$ vers le haut et $1$ vers la gauche.
3. **Contrôler** : on continue de $N$ à $P$ ($4$ vers la gauche, $1$ vers le bas) puis de $P$ à $L$ ($4$ vers le bas, $1$ vers la droite) ; on revient bien en $L$.

::: resultat
De $M$ à $N$, on monte de $4$ carreaux (et on recule d'un carreau vers la gauche).
:::

::: attention Erreur fréquente
Répéter le même déplacement ($1$ carreau vers le haut) : cela prolonge le côté $[LM]$ au lieu de tourner d'un angle droit.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Un programme de construction",
        "partie": _P[4],
        "enonce": r"Remettre dans l'ordre le programme de construction du rectangle $QRST$ de $6{,}7\ \text{cm}$ sur $3{,}4\ \text{cm}$.",
        "etapes": [
            r"Tracer le segment $[QR]$ de $6{,}7\ \text{cm}.$",
            r"Tracer les perpendiculaires à $(QR)$ en $Q$ et en $R.$",
            r"Placer $T$ sur la perpendiculaire en $Q$, à $3{,}4\ \text{cm}$ de $Q.$",
            r"Placer $S$ sur la perpendiculaire en $R$, du même côté de $(QR)$ que $T$, à $3{,}4\ \text{cm}$ de $R.$",
            r"Tracer le segment $[TS].$",
        ],
        "explication": r"""1. **Le premier côté** : tout part du segment $[QR]$ ; sans lui, pas de perpendiculaires (figure).
2. **Les angles droits** : les perpendiculaires en $Q$ et en $R$ portent les deux autres sommets ; on place $T$, puis $S$ du même côté que $T$.
3. **Fermer** : le segment $[TS]$ se trace en dernier, quand $T$ et $S$ sont placés.

::: resultat
$[QR]$, les perpendiculaires en $Q$ et $R$, le point $T$, le point $S$ du même côté que $T$, puis $[TS]$.
:::

::: attention Erreur fréquente
Placer $S$ de l'autre côté de $(QR)$ : on obtient un quadrilatère croisé, pas un rectangle.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Un losange au compas",
        "partie": _P[3],
        "enonce": r"On a tracé $[GK]$ de $7{,}2\ \text{cm}$, puis des arcs de centres $G$ et $K$, de rayon $4{,}6\ \text{cm}$, qui se coupent en $H$ et en $L$ (figure). Cocher les affirmations justes.",
        "figure": "b5_enonce",
        "choix": [
            r"$GH = HK = KL = LG = 4{,}6\ \text{cm}$",
            r"$GHKL$ est un losange",
            r"$[GK]$ et $[HL]$ sont les diagonales de $GHKL$",
            r"$GHKL$ est un carré",
            r"Avec des arcs de rayon $3{,}5\ \text{cm}$, on obtiendrait aussi un losange",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Les rayons** : $H$ et $L$ sont sur les arcs de centre $G$ et sur ceux de centre $K$, de rayon $4{,}6\ \text{cm}$ ; donc $GH = HK = KL = LG = 4{,}6\ \text{cm}$ (figure).
2. **La nature** : quatre côtés égaux, $GHKL$ est un losange ; $[GK]$ et $[HL]$ joignent ses sommets opposés, ce sont ses diagonales. L'angle en $H$ mesure environ $103^\circ$ : pas d'angle droit, ce n'est pas un carré.
3. **Le rayon de $3{,}5\ \text{cm}$** : $3{,}5 + 3{,}5 = 7$, plus petit que $7{,}2$ ; les arcs ne se rencontrent pas, il n'y a ni $H$ ni $L$.

::: resultat
Justes : $GH = HK = KL = LG = 4{,}6\ \text{cm}$ ; $GHKL$ est un losange ; $[GK]$ et $[HL]$ sont ses diagonales.
:::

::: attention Erreur fréquente
Choisir un rayon trop petit : il faut que deux rayons ensemble dépassent la diagonale, sinon les arcs ne se coupent pas.
:::""",
        "figure_corrige": "b5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Vocabulaire et quadrilatères particuliers",
        "intro": "Nommer un quadrilatère, repérer côtés et sommets opposés, reconnaître rectangle, losange, carré et trapèze grâce aux codages.",
        "duree": 6,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Propriétés, constructions et programmes",
        "intro": "Utiliser les côtés opposés et les axes de symétrie, construire sur quadrillage et au compas, ordonner un programme de construction.",
        "duree": 6,
        "parties": _P[2:5],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    EXERCICE,
]}
