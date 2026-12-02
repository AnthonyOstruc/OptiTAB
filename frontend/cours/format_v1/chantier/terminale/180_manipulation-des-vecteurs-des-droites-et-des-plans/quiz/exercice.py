# -*- coding: utf-8 -*-
"""Quiz 4 « Épreuve de synthèse » du chapitre « Manipulation des vecteurs, des droites et des plans » (notion 180).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Cube d'arête 1, repère (A ; AB, AD, AE) ; I milieu de [EF], J milieu de [FG] ; plan (ACJ), section trapèze ACJI.
Vérifications : verif_quiz.py.
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : une section du cube",
    "intro": "Une épreuve type bac en 8 questions : coordonnées, vecteurs colinéaires, points coplanaires, droite parallèle à un plan et section d'un cube.",
    "duree": 25,
    "parties": [
        "Bases et repères",
        "Droites, plans et vecteurs coplanaires",
        "Positions relatives et théorème du toit",
        "Sections et méthodes du bac",
    ],
    "contexte": r"""$ABCDEFGH$ est un cube d'arête $1$. On se place dans le repère $\left(A\,;\overrightarrow{AB}, \overrightarrow{AD}, \overrightarrow{AE}\right)$.

$I$ est le milieu de $[EF]$ et $J$ le milieu de $[FG]$ (figure). On étudie le plan $(ACJ)$ et sa section avec le cube.""",
    "contexte_figure": "ex_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Coordonnées d'un milieu",
            "partie": "Bases et repères",
            "enonce": r"Les coordonnées de $J$ sont :",
            "choix": [r"$(1\,;0{,}5\,;1)$", r"$(0{,}5\,;1\,;1)$", r"$(1\,;1\,;0{,}5)$", r"$(0{,}5\,;0\,;1)$"],
            "bonne": 0,
            "explication": r"""$F(1\,;0\,;1)$ et $G(1\,;1\,;1)$ : $J$, milieu de $[FG]$, a pour coordonnées les moyennes $\left(\frac{1 + 1}{2}\,;\frac{0 + 1}{2}\,;\frac{1 + 1}{2}\right)$.

::: resultat
$J(1\,;0{,}5\,;1)$ (et de même $I(0{,}5\,;0\,;1)$).
:::

::: attention Erreur fréquente
Se tromper de coordonnées pour $F$ ou $G$ : on part de $A$, on avance de $\overrightarrow{AB}$ (abscisse), $\overrightarrow{AD}$ (ordonnée), $\overrightarrow{AE}$ (cote).
:::""",
        },
        {
            "id": "x2",
            "type": "saisie",
            "niveau": "Découverte",
            "theme": "Vecteurs colinéaires",
            "partie": "Bases et repères",
            "enonce": r"Donner le réel $k$ tel que $\overrightarrow{IJ} = k\,\overrightarrow{AC}$.",
            "nature": "nombre",
            "reponses": ["1/2"],
            "placeholder": "un nombre",
            "acceptees": ["1/2", "0,5", "0.5"],
            "refusees": ["2", "1", "-1/2", "0,25"],
            "explication": r"""$\overrightarrow{IJ}\,(1 - 0{,}5\,;0{,}5 - 0\,;1 - 1) = (0{,}5\,;0{,}5\,;0)$ et $\overrightarrow{AC}\,(1\,;1\,;0)$.

::: resultat
$\overrightarrow{IJ} = \dfrac{1}{2}\,\overrightarrow{AC}$ : $k = 0{,}5$.
:::

::: attention Erreur fréquente
Répondre $2$ : c'est $\overrightarrow{AC} = 2\,\overrightarrow{IJ}$, l'égalité dans l'autre sens.
:::""",
        },
        {
            "id": "x3",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "Droites parallèles",
            "partie": "Positions relatives et théorème du toit",
            "enonce": r"Les droites $(IJ)$ et $(AC)$ sont parallèles.",
            "reponse": True,
            "explication": r"""$\overrightarrow{IJ} = \dfrac{1}{2}\,\overrightarrow{AC}$ : les vecteurs directeurs sont colinéaires.

::: resultat
Vrai : $(IJ) \parallel (AC)$ (et elles sont distinctes, $I$ n'étant pas sur la face du dessous).
:::""",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Points coplanaires",
            "partie": "Droites, plans et vecteurs coplanaires",
            "enonce": r"Les points $A$, $C$, $J$ et $I$ sont :",
            "choix": [r"coplanaires", r"non coplanaires", r"alignés", r"on ne peut pas savoir"],
            "bonne": 0,
            "explication": r"""Deux droites parallèles distinctes définissent un plan : $(IJ)$ et $(AC)$ sont dans un même plan, qui contient donc $A$, $C$, $I$ et $J$.

::: resultat
$A$, $C$, $J$, $I$ sont coplanaires : $I$ appartient au plan $(ACJ)$.
:::

::: attention Erreur fréquente
Répondre « non coplanaires » parce que les points sont sur des faces différentes : seule la position des droites compte.
:::""",
        },
        {
            "id": "x5",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Décomposition dans le plan",
            "partie": "Droites, plans et vecteurs coplanaires",
            "enonce": r"Autre méthode : remettre dans l'ordre le calcul qui exprime $\overrightarrow{AI}$ en fonction de $\overrightarrow{AC}$ et $\overrightarrow{AJ}$.",
            "etapes": [
                r"$\overrightarrow{AI}\,(0{,}5\,;0\,;1)$, $\overrightarrow{AC}\,(1\,;1\,;0)$, $\overrightarrow{AJ}\,(1\,;0{,}5\,;1)$ ; on cherche $\overrightarrow{AI} = a\,\overrightarrow{AC} + b\,\overrightarrow{AJ}$.",
                r"Cotes : $0 \times a + 1 \times b = 1$, donc $b = 1$.",
                r"Abscisses : $a + b = 0{,}5$, donc $a = -0{,}5$.",
                r"Ordonnées : $a + 0{,}5\,b = -0{,}5 + 0{,}5 = 0$ : l'équation est vérifiée.",
                r"Donc $\overrightarrow{AI} = -0{,}5\,\overrightarrow{AC} + \overrightarrow{AJ}$ : $I \in (ACJ)$.",
            ],
            "explication": r"""Méthode : on commence par l'équation la plus simple (la cote donne $b$ directement), on en déduit $a$, puis on **vérifie** la dernière équation.

::: resultat
$\overrightarrow{AI} = -0{,}5\,\overrightarrow{AC} + \overrightarrow{AJ}$.
:::

::: attention Erreur fréquente
Oublier de vérifier l'équation restante : c'est elle qui prouve que $I$ est bien dans le plan.
:::""",
        },
        {
            "id": "x6",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Droite et plan",
            "partie": "Positions relatives et théorème du toit",
            "enonce": r"La droite $(EG)$ est :",
            "choix": [
                r"strictement parallèle au plan $(ACJ)$",
                r"incluse dans le plan $(ACJ)$",
                r"sécante au plan $(ACJ)$ en $I$",
                r"sécante au plan $(ACJ)$ en $J$",
            ],
            "bonne": 0,
            "explication": r"""- $\overrightarrow{EG} = \overrightarrow{AC}$ : $(EG)$ est parallèle à $(AC)$, droite du plan $(ACJ)$, donc parallèle au plan.
- Le plan $(ACJ)$ coupe la face du dessus suivant $[IJ]$ ; $E$ n'est pas sur $(IJ)$, donc $E \notin (ACJ)$.

::: resultat
$(EG)$ est strictement parallèle au plan $(ACJ)$.
:::

::: attention Erreur fréquente
Répondre « incluse » sans vérifier qu'un point de la droite est dans le plan : parallèle ne veut pas dire contenue.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Section du cube",
            "partie": "Sections et méthodes du bac",
            "enonce": r"La section du cube par le plan $(ACJ)$ est :",
            "choix": [r"le trapèze $ACJI$", r"le triangle $ACJ$", r"le parallélogramme $ACJI$", r"un pentagone"],
            "bonne": 0,
            "explication": r"""Le plan coupe quatre faces : $[AC]$ sur la face du dessous, $[CJ]$ sur la face de droite, $[JI]$ sur la face du dessus, $[IA]$ sur la face avant. Les faces du dessus et du dessous sont parallèles, donc $(IJ) \parallel (AC)$, avec $IJ = \frac{1}{2}\,AC$.

::: resultat
La section est le trapèze $ACJI$ ($[AC]$, sur la face cachée du dessous, est en pointillés).
:::

::: attention Erreur fréquente
Répondre « parallélogramme » : $IJ$ ne vaut que la moitié de $AC$, les côtés $[AI]$ et $[CJ]$ ne sont pas parallèles.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Synthèse",
            "partie": "Sections et méthodes du bac",
            "enonce": r"Cocher les affirmations **vraies**.",
            "choix": [
                r"$\overrightarrow{IJ} = \dfrac{1}{2}\,\overrightarrow{AC}$.",
                r"Le plan $(ACJ)$ contient le point $E$.",
                r"Le plan $(ACJ)$ coupe la face $BCGF$ suivant le segment $[CJ]$.",
                r"Les droites $(AI)$ et $(CJ)$ sont sécantes, en un point de la droite $(BF)$.",
                r"La droite $(EG)$ est sécante au plan $(ACJ)$.",
            ],
            "bonnes": [0, 2, 3],
            "explication": r"""- Vu en question 2.
- Faux : le plan coupe la face du dessus suivant $[IJ]$ et $E$ n'est pas sur $(IJ)$.
- $C$ et $J$ sont dans le plan et sur la face $BCGF$.
- $(AI)$ et $(CJ)$ sont deux côtés non parallèles du trapèze : elles se coupent. $(AI)$ est dans le plan $(ABF)$, $(CJ)$ dans le plan $(BCG)$ ; ces deux plans se coupent suivant $(BF)$, donc le point commun est sur $(BF)$ (c'est le point $(1\,;0\,;2)$).
- Faux : elle est strictement parallèle au plan (question 6).

::: resultat
Vraies : $\overrightarrow{IJ} = \frac{1}{2}\,\overrightarrow{AC}$, le segment $[CJ]$, et $(AI)$, $(CJ)$ sécantes sur $(BF)$.
:::

::: attention Erreur fréquente
Croire que deux côtés d'une section se coupent forcément à l'intérieur du cube : ici le point commun est au-dessus de $F$.
:::""",
        },
    ],
}
