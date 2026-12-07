# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Découvrir les nombres relatifs » (5e, notion 263).

Format : format_v1/QUIZ.md ; en 5e, 2 quiz de 5 questions qui couvrent ensemble tout le cours, puis l'épreuve de
synthèse (exercice.py) — consigne du 2026-12-05.
Figures : figures/figures.py (thermomètre, droites graduées lues et complétées, tableau des opposés, repères du plan,
rangement sur une droite graduée).
Vérifications : verif_quiz.py (abscisses relues dans les figures, valeur d'un intervalle, distances à zéro, opposés,
coordonnées, comparaisons et rangements recalculés en fractions exactes ; données absentes des sources).
Parties = sections I à V du cours (cours_258.txt) ; quiz _P[0:2] et _P[2:5].
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_263", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 263,
    "titre": "Découvrir les nombres relatifs",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : sous zéro, droite graduée
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La température du congélateur",
        "partie": _P[0],
        "enonce": r"Un congélateur conserve les aliments à $18$ degrés sous zéro. Quel nombre relatif donne cette température ?",
        "choix": [r"$-18$ °C", r"$18$ °C", r"$-1{,}8$ °C", r"$-81$ °C"],
        "bonne": 0,
        "explication": r"""1. **La référence** : le zéro du thermomètre, $0$ °C (figure).
2. **Le signe** : « sous zéro » se traduit par le signe $-$.
3. **Le nombre** : $18$ degrés sous zéro s’écrit $-18$ °C.

::: resultat
$-18$ °C
:::

::: attention Erreur fréquente
Écrire $18$ °C sans signe : c’est une température positive, $18$ degrés **au-dessus** de zéro.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le cas de zéro",
        "partie": _P[0],
        "enonce": r"Le nombre $0$ est à la fois positif et négatif.",
        "reponse": True,
        "explication": r"""1. **Positif** : un nombre positif est au-dessus de zéro ou égal à zéro ; $0$ en fait partie (figure).
2. **Négatif** : un nombre négatif est en dessous de zéro ou égal à zéro ; $0$ en fait aussi partie.
3. **La conclusion** : $0$ est à la fois positif et négatif, et il s’écrit sans signe : l’affirmation est vraie.

::: resultat
Vrai : $0$ est positif et négatif.
:::

::: attention Erreur fréquente
Confondre « négatif » et « strictement négatif » : $0$ est négatif, mais il n’est pas **strictement** négatif.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Lire une abscisse",
        "partie": _P[1],
        "enonce": r"Quelle est l’abscisse du point $K$ placé sur la droite graduée (figure) ?",
        "figure": "a3_enonce",
        "nature": "nombre",
        "reponses": ["-1,25"],
        "placeholder": "abscisse de K",
        "acceptees": ["-1,25", "-1.25"],
        "refusees": ["1,25", "-5", "-1,2"],
        "explication": r"""1. **Un intervalle** : entre $0$ et $1$, il y a $4$ intervalles : un intervalle vaut $1 \div 4 = 0{,}25$ (figure).
2. **Compter les intervalles** : $K$ est à $5$ intervalles de l’origine, soit $5 \times 0{,}25 = 1{,}25$.
3. **Le signe** : $K$ est à gauche de l’origine : son abscisse est $-1{,}25$.

::: resultat
$K(-1{,}25)$
:::

::: attention Erreur fréquente
Oublier le signe $-$ ($1{,}25$) ou donner le nombre d’intervalles ($-5$) au lieu de leur longueur.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Placer un point",
        "partie": _P[1],
        "enonce": r"Sur une droite graduée, l’unité est partagée en $10$ intervalles. Remettre dans l’ordre les étapes pour placer le point $T$ d’abscisse $-1{,}7$.",
        "etapes": [
            r"Valeur d’un intervalle : $1 \div 10 = 0{,}1.$",
            r"Nombre d’intervalles : $1{,}7 \div 0{,}1 = 17.$",
            r"Signe moins : compter $17$ intervalles à gauche de l’origine $O.$",
            r"Marquer le point et écrire son abscisse : $T(-1{,}7).$",
        ],
        "explication": r"""1. **L’intervalle** : l’unité partagée en $10$ donne des intervalles de $0{,}1$ (figure).
2. **La distance à zéro** : $1{,}7 = 17 \times 0{,}1$ : il faut $17$ intervalles.
3. **Le sens** : $-1{,}7$ est négatif : on compte vers la gauche depuis l’origine, puis on marque $T(-1{,}7)$.

::: resultat
$T$ est à $17$ intervalles à gauche de l’origine.
:::

::: attention Erreur fréquente
Compter les traits au lieu des intervalles, ou partir vers la droite : un nombre négatif se place à gauche de l’origine.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Trois points sur une droite",
        "partie": _P[1],
        "enonce": r"On a placé trois points $A$, $B$ et $C$ sur une droite graduée (figure). Cocher toutes les affirmations justes.",
        "figure": "a5_enonce",
        "choix": [
            r"Un intervalle vaut $0{,}2$.",
            r"$A$ a pour abscisse $-1{,}4$.",
            r"$B$ a pour abscisse $3$.",
            r"$C$ a pour abscisse $0{,}2$.",
            r"$C$ est plus proche de l’origine que $B$.",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **Un intervalle** : $5$ intervalles entre $0$ et $1$, donc $1 \div 5 = 0{,}2$ (figure).
2. **Les abscisses** : $A$ est à $7$ intervalles à gauche, $A(-1{,}4)$ ; $B$ à $3$ intervalles à droite, $B(0{,}6)$ et non $3$ ; $C$ à $1$ intervalle à gauche, $C(-0{,}2)$, pas $0{,}2$.
3. **Les distances à l’origine** : $0{,}2$ pour $C$ et $0{,}6$ pour $B$ : $C$ est plus proche de l’origine.

::: resultat
Vraies : un intervalle vaut $0{,}2$ ; $A(-1{,}4)$ ; $C$ est plus proche de l’origine que $B$.
:::

::: attention Erreur fréquente
Donner le nombre d’intervalles ($3$) comme abscisse : il faut le multiplier par la valeur d’un intervalle.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : distance à zéro et opposé, repère, comparer
    {
        "id": "b1",
        "type": "associer",
        "niveau": "Découverte",
        "theme": "Des nombres opposés",
        "partie": _P[2],
        "enonce": r"Associer chaque nombre à son opposé.",
        "gauche": [r"$-3{,}8$", r"$8{,}3$", r"$-0{,}4$", r"$0$"],
        "droite": [r"$3{,}8$", r"$-8{,}3$", r"$0{,}4$", r"$0$"],
        "explication": r"""1. **La définition** : deux nombres opposés ont la même distance à zéro et des signes contraires (figure).
2. **Changer le signe** : l’opposé de $-3{,}8$ est $3{,}8$, celui de $8{,}3$ est $-8{,}3$, celui de $-0{,}4$ est $0{,}4$.
3. **Le cas de zéro** : $0$ est son propre opposé.

::: resultat
$-3{,}8$ et $3{,}8$ ; $8{,}3$ et $-8{,}3$ ; $-0{,}4$ et $0{,}4$ ; $0$ et $0$.
:::

::: attention Erreur fréquente
Échanger les chiffres ($3{,}8$ et $8{,}3$) : l’opposé garde la même distance à zéro, seul le signe change.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Comparer deux négatifs",
        "partie": _P[4],
        "enonce": r"$-11 > -6$",
        "reponse": False,
        "explication": r"""1. **Deux négatifs** : le plus petit est le plus éloigné de zéro (figure).
2. **Les distances à zéro** : $11$ et $6$ ; $-11$ est plus loin de zéro, donc plus à gauche.
3. **La comparaison** : $-11 < -6$ : l’affirmation est fausse.

::: resultat
Faux : $-11 < -6$.
:::

::: attention Erreur fréquente
Comparer comme des positifs « car $11 > 6$ » : pour les négatifs, l’ordre est inversé.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Lire une ordonnée",
        "partie": _P[3],
        "enonce": r"Dans le repère (figure), quelle est l’ordonnée du point $K$ ?",
        "figure": "b3_enonce",
        "nature": "nombre",
        "reponses": ["-4"],
        "placeholder": "ordonnée de K",
        "acceptees": ["-4"],
        "refusees": ["4", "1", "-1"],
        "explication": r"""1. **L’ordonnée** : depuis $K$, on va horizontalement jusqu’à l’axe vertical (figure).
2. **La lecture** : on arrive à $4$ graduations sous l’origine : l’ordonnée est $-4$.
3. **Les coordonnées complètes** : l’abscisse est $1$, donc $K(1\,;\,-4)$ ; l’ordonnée est le second nombre.

::: resultat
L’ordonnée de $K$ est $-4$ : $K(1\,;\,-4)$.
:::

::: attention Erreur fréquente
Donner l’abscisse ($1$) à la place de l’ordonnée : l’ordonnée se lit sur l’axe **vertical**.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Le signe des coordonnées",
        "partie": _P[3],
        "enonce": r"Quel point est à gauche de l’axe des ordonnées et au-dessus de l’axe des abscisses ?",
        "choix": [r"$E(-5\,;\,1)$", r"$F(5\,;\,-1)$", r"$G(-5\,;\,-1)$", r"$H(1\,;\,5)$"],
        "bonne": 0,
        "explication": r"""1. **À gauche de l’axe des ordonnées** : l’abscisse est négative : $E$ ou $G$ (figure).
2. **Au-dessus de l’axe des abscisses** : l’ordonnée est positive : $E$ ou $H$.
3. **Les deux conditions** : seul $E(-5\,;\,1)$ a une abscisse négative et une ordonnée positive.

::: resultat
$E(-5\,;\,1)$
:::

::: attention Erreur fréquente
Confondre les deux axes : « à gauche » concerne l’**abscisse**, « au-dessus » concerne l’**ordonnée**.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Ranger des nombres relatifs",
        "partie": _P[4],
        "enonce": r"On considère les nombres $-2{,}5$ ; $1$ ; $-2{,}05$ ; $-3$ ; $0{,}5$. Cocher toutes les affirmations justes.",
        "choix": [
            r"$-2{,}05 < -2{,}5$",
            r"Le plus petit de ces nombres est $-3$.",
            r"Dans l’ordre croissant : $-3 < -2{,}5 < -2{,}05 < 0{,}5 < 1$.",
            r"$-2{,}5$ est plus proche de zéro que $-2{,}05$.",
            r"$-3$ est le plus éloigné de zéro.",
        ],
        "bonnes": [1, 2, 4],
        "explication": r"""1. **Les distances à zéro** : $2{,}5$ ; $1$ ; $2{,}05$ ; $3$ ; $0{,}5$ : la plus grande est $3$ (figure).
2. **Deux négatifs décimaux** : $2{,}50 > 2{,}05$, donc $-2{,}5$ est plus loin de zéro et $-2{,}5 < -2{,}05$.
3. **Le rangement** : $-3 < -2{,}5 < -2{,}05 < 0{,}5 < 1$ ; le plus petit est $-3$.

::: resultat
Vraies : le plus petit est $-3$ ; l’ordre croissant proposé ; $-3$ est le plus éloigné de zéro.
:::

::: attention Erreur fréquente
Croire $-2{,}05 < -2{,}5$ parce que $05$ « ressemble à $5$ » : on compare $2{,}50$ et $2{,}05$ en complétant les décimales.
:::""",
        "figure_corrige": "b5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Nombres relatifs et droite graduée",
        "intro": "Traduire une situation par un nombre relatif, lire et placer des points sur une droite graduée.",
        "duree": 6,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Opposés, repère et comparaison",
        "intro": "Distance à zéro et opposé, coordonnées dans un repère, comparer et ranger des nombres relatifs.",
        "duree": 6,
        "parties": _P[2:5],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    EXERCICE,
]}
