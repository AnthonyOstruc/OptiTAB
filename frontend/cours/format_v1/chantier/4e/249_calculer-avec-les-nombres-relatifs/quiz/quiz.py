# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Calculer avec les nombres relatifs » (4e, notion 249).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py.
Parties = les cinq sections du cours ; quiz _P[0:2] (addition, soustraction, produits), _P[2:3] (quotients),
_P[3:5] (priorités, problèmes).
Données différentes du cours, des exercices et de la fiche : (−13) + 8 ; (−5) × (−9) ; −7 − (−12) + (−3) = 2 ;
(−3) × (−8), (−4) × 6, 0,4 × (−15), (−0,25) × (−40) ; (−5) × 7 × (−20) × (−1) × 3 = −2 100 ; (−56) : 8 ;
(−48)/(−6) ; 26 : (−4) = −6,5 ; −36/−4, 36/−4, 0/−4, −4/0 ; (−12,5) × (−8) = 100 ; 8 − 3 × (−5) = 23 ;
−42 : 7 × (−3) = 18 ; −2 × [7 − 3 × (−4 + 1)] = −32 ; congélateur 4 + 8 × (−2,75) = −18 ; ascenseur 2, −5, +9, −7.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_249", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 249,
    "titre": "Calculer avec les nombres relatifs",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : additionner, soustraire, multiplier
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Additionner deux relatifs",
        "partie": _P[0],
        "enonce": r"Calculer $(-13) + 8$.",
        "choix": [
            r"$-5$",
            r"$5$",
            r"$-21$",
            r"$21$",
        ],
        "bonne": 0,
        "explication": r"""1. **Repérer les signes** : $-13$ et $8$ sont de signes contraires ; on soustrait les distances à zéro : $13 - 8 = 5$ (figure).
2. **Choisir le signe** : $-13$ est plus loin de zéro que $8$, le résultat prend son signe « $-$ ».
3. **Contrôler sur la droite graduée** : partir de $-13$ et avancer de $8$ mène à $-5$.

::: resultat
$(-13) + 8 = -5$.
:::

::: attention Erreur fréquente
Additionner les distances à zéro ($13 + 8 = 21$) : on ne le fait que pour deux nombres de même signe.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le signe d'un produit",
        "partie": _P[1],
        "enonce": r"Le produit $(-5) \times (-9)$ est négatif.",
        "reponse": False,
        "explication": r"""1. **Les signes** : $-5$ et $-9$ sont tous les deux négatifs : ils ont le même signe (figure).
2. **La règle des signes** : deux nombres de même signe ont un produit positif.
3. **La valeur** : $5 \times 9 = 45$, donc $(-5) \times (-9) = 45$ ; l'affirmation est fausse.

::: resultat
Faux : $(-5) \times (-9) = 45$, un nombre positif.
:::

::: attention Erreur fréquente
Penser que « des moins donnent un moins » : pour un produit, deux signes « $-$ » donnent un résultat positif ; c'est la somme $(-5) + (-9) = -14$ qui est négative.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Soustraire un nombre négatif",
        "partie": _P[0],
        "enonce": r"Calculer $B = -7 - (-12) + (-3)$.",
        "nature": "nombre",
        "reponses": ["2"],
        "acceptees": ["2", "+2", "2,0"],
        "refusees": ["-22", "8", "-2"],
        "unite": "",
        "placeholder": "B = …",
        "explication": r"""1. **Soustraire, c'est ajouter l'opposé** : $-(-12)$ devient $+12$, donc $B = -7 + 12 + (-3)$ (figure).
2. **De gauche à droite** : $-7 + 12 = 5$ (signes contraires, $12 - 7 = 5$, signe de $12$).
3. **Terminer** : $5 + (-3) = 2$.

::: resultat
$B = 2$.
:::

::: attention Erreur fréquente
Garder la soustraction de $12$ : $-7 - 12 - 3 = -22$ ; l'opposé de $-12$ est $12$, on l'ajoute.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Quatre produits",
        "partie": _P[1],
        "enonce": r"Associer chaque produit à sa valeur.",
        "gauche": [
            r"$(-3) \times (-8)$",
            r"$(-4) \times 6$",
            r"$0{,}4 \times (-15)$",
            r"$(-0{,}25) \times (-40)$",
        ],
        "droite": [r"$24$", r"$-24$", r"$-6$", r"$10$"],
        "explication": r"""1. **Les distances à zéro** : $3 \times 8 = 24$, $4 \times 6 = 24$, $0{,}4 \times 15 = 6$ et $0{,}25 \times 40 = 10$ (figure).
2. **Les signes** : $(-3) \times (-8)$ et $(-0{,}25) \times (-40)$ ont deux facteurs de même signe, produit positif ; les deux autres ont des facteurs de signes contraires, produit négatif.
3. **Associer** : on combine la valeur et le signe de chaque produit.

::: resultat
$(-3) \times (-8) = 24$ ; $(-4) \times 6 = -24$ ; $0{,}4 \times (-15) = -6$ ; $(-0{,}25) \times (-40) = 10$.
:::

::: attention Erreur fréquente
Calculer seulement les distances à zéro et oublier le signe : $24$ et $-24$ ont la même distance à zéro mais ne sont pas égaux.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Un produit de cinq facteurs",
        "partie": _P[1],
        "enonce": r"On considère $P = (-5) \times 7 \times (-20) \times (-1) \times 3$. Cocher les affirmations vraies.",
        "choix": [
            r"$P$ a trois facteurs négatifs, donc $P$ est négatif.",
            r"$P$ est positif, car il contient deux facteurs positifs.",
            r"On peut regrouper $(-5) \times (-20) = 100$ pour calculer plus vite.",
            r"$P = 2\,100$.",
            r"Si on remplace $7$ par $0$, le produit devient nul.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Le signe** : les facteurs négatifs sont $-5$, $-20$ et $-1$ ; il y en a $3$, un nombre impair, donc $P$ est négatif (figure).
2. **Regrouper** : $(-5) \times (-20) = 100$ et $7 \times 3 = 21$ ; les distances à zéro donnent $100 \times 21 \times 1 = 2\,100$, donc $P = -2\,100$.
3. **Le facteur nul** : un produit qui contient le facteur $0$ est nul ; avec $0$ à la place de $7$, on obtiendrait $0$.

::: resultat
Vraies : $P$ a trois facteurs négatifs, donc il est négatif ; on peut regrouper $(-5) \times (-20) = 100$ ; avec $0$ à la place de $7$, le produit devient nul.
:::

::: attention Erreur fréquente
Compter les facteurs positifs pour trouver le signe : seul compte le nombre de facteurs négatifs, pair ou impair.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : diviser
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Un quotient simple",
        "partie": _P[2],
        "enonce": r"Calculer $(-56) : 8$.",
        "choix": [
            r"$-7$",
            r"$7$",
            r"$-48$",
            r"$-64$",
        ],
        "bonne": 0,
        "explication": r"""1. **Le signe** : $-56$ et $8$ sont de signes contraires ; le quotient est négatif (figure).
2. **La valeur** : $56 : 8 = 7$, donc $(-56) : 8 = -7$.
3. **Contrôler par le produit** : $(-7) \times 8 = -56$ ; on retrouve le nombre de départ.

::: resultat
$(-56) : 8 = -7$.
:::

::: attention Erreur fréquente
Confondre avec une addition ou une soustraction : $-56 + 8 = -48$ et $-56 - 8 = -64$ ne sont pas des quotients.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Deux signes moins dans une fraction",
        "partie": _P[2],
        "enonce": r"$\dfrac{-48}{-6} = \dfrac{48}{6}$, c'est-à-dire $8$.",
        "reponse": True,
        "explication": r"""1. **La règle** : $\dfrac{-a}{-b} = \dfrac{a}{b}$ ; un quotient de deux nombres de même signe est positif (figure).
2. **Calculer** : $\dfrac{-48}{-6} = \dfrac{48}{6} = 8$.
3. **Contrôler par le produit** : $8 \times (-6) = -48$ ; l'affirmation est vraie.

::: resultat
Vrai : $\dfrac{-48}{-6} = \dfrac{48}{6} = 8$.
:::

::: attention Erreur fréquente
Répondre $-8$ en gardant un signe moins : deux signes « $-$ » dans un quotient se compensent, comme dans un produit.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Un quotient décimal",
        "partie": _P[2],
        "enonce": r"Calculer $26 : (-4)$. Donner le résultat sous forme décimale.",
        "nature": "nombre",
        "reponses": ["-6,5"],
        "acceptees": ["-6,5", "-13/2", "-26/4"],
        "refusees": ["6,5", "22", "-104"],
        "unite": "",
        "placeholder": "26 : (−4) = …",
        "explication": r"""1. **Le signe** : $26$ est positif et $-4$ négatif ; signes contraires, le quotient est négatif (figure).
2. **La valeur** : $26 : 4 = 6{,}5$, car $4 \times 6 = 24$ et il reste $2$, soit $0{,}5$ fois $4$.
3. **Contrôler par le produit** : $(-6{,}5) \times (-4) = 26$.

::: resultat
$26 : (-4) = -6{,}5$.
:::

::: attention Erreur fréquente
Oublier le signe et répondre $6{,}5$ : il suffit d'un seul nombre négatif pour que le quotient soit négatif.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Écritures fractionnaires et zéro",
        "partie": _P[2],
        "enonce": r"Associer chaque écriture fractionnaire à sa valeur.",
        "gauche": [
            r"$\dfrac{-36}{-4}$",
            r"$\dfrac{36}{-4}$",
            r"$\dfrac{0}{-4}$",
            r"$\dfrac{-4}{0}$",
        ],
        "droite": [r"$9$", r"$-9$", r"$0$", r"n'existe pas"],
        "explication": r"""1. **Même signe ou signes contraires** : $\dfrac{-36}{-4} = \dfrac{36}{4} = 9$ et $\dfrac{36}{-4} = -\dfrac{36}{4} = -9$ (figure).
2. **Zéro au numérateur** : $\dfrac{0}{-4} = 0$, car $0 \times (-4) = 0$.
3. **Zéro au dénominateur** : aucun nombre multiplié par $0$ ne donne $-4$ ; $\dfrac{-4}{0}$ n'existe pas.

::: resultat
$\dfrac{-36}{-4} = 9$ ; $\dfrac{36}{-4} = -9$ ; $\dfrac{0}{-4} = 0$ ; $\dfrac{-4}{0}$ n'existe pas.
:::

::: attention Erreur fréquente
Confondre $\dfrac{0}{-4}$ et $\dfrac{-4}{0}$ : on peut diviser $0$ par un nombre non nul, mais on ne divise jamais par $0$.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Un produit, quatre quotients",
        "partie": _P[2],
        "enonce": r"On sait que $(-12{,}5) \times (-8) = 100$. Sans poser de division, cocher les égalités vraies.",
        "choix": [
            r"$100 : (-8) = -12{,}5$",
            r"$100 : (-12{,}5) = 8$",
            r"$(-100) : (-8) = 12{,}5$",
            r"$(-100) : 8 = 12{,}5$",
            r"$\dfrac{100}{-12{,}5} = \dfrac{-100}{12{,}5}$",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Lire le produit à l'envers** : puisque $(-12{,}5) \times (-8) = 100$, on a $100 : (-8) = -12{,}5$ et $100 : (-12{,}5) = -8$, et non $8$ (figure).
2. **Avec $-100$** : $12{,}5 \times (-8) = -100$, donc $(-100) : (-8) = 12{,}5$ ; mais $(-100) : 8 = -12{,}5$, signes contraires.
3. **Les écritures fractionnaires** : $\dfrac{100}{-12{,}5} = -8$ et $\dfrac{-100}{12{,}5} = -8$ ; elles sont égales, car $\dfrac{a}{-b} = \dfrac{-a}{b}$.

::: resultat
Vraies : $100 : (-8) = -12{,}5$ ; $(-100) : (-8) = 12{,}5$ ; $\dfrac{100}{-12{,}5} = \dfrac{-100}{12{,}5}$.
:::

::: attention Erreur fréquente
Recopier les nombres du produit sans refaire le signe : on contrôle chaque quotient par la règle des signes ou en remultipliant.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : priorités et problèmes
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La multiplication d'abord",
        "partie": _P[3],
        "enonce": r"Calculer $8 - 3 \times (-5)$.",
        "choix": [
            r"$23$",
            r"$-25$",
            r"$-7$",
            r"$-23$",
        ],
        "bonne": 0,
        "explication": r"""1. **La priorité** : la multiplication passe avant la soustraction ; on calcule $3 \times (-5) = -15$ (figure).
2. **Recopier le reste** : $8 - 3 \times (-5) = 8 - (-15)$.
3. **Soustraire, c'est ajouter l'opposé** : $8 - (-15) = 8 + 15 = 23$.

::: resultat
$8 - 3 \times (-5) = 23$.
:::

::: attention Erreur fréquente
Calculer $8 - 3 = 5$ d'abord, puis $5 \times (-5) = -25$ : sans parenthèses, la multiplication est prioritaire.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "De gauche à droite",
        "partie": _P[3],
        "enonce": r"$-42 : 7 \times (-3) = 2$.",
        "reponse": False,
        "explication": r"""1. **Même priorité** : division et multiplication se calculent de gauche à droite ; on commence par $-42 : 7 = -6$ (figure).
2. **Puis la multiplication** : $-6 \times (-3) = 18$, car deux facteurs de même signe ont un produit positif.
3. **Conclure** : le résultat est $18$, pas $2$ ; l'affirmation est fausse.

::: resultat
Faux : $-42 : 7 \times (-3) = 18$.
:::

::: attention Erreur fréquente
Calculer d'abord $7 \times (-3) = -21$, puis $-42 : (-21) = 2$ : c'est ajouter une parenthèse qui n'existe pas.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Parenthèses dans des crochets",
        "partie": _P[3],
        "enonce": r"Ranger dans l'ordre les étapes du calcul de $D = -2 \times \left[7 - 3 \times (-4 + 1)\right]$.",
        "etapes": [
            r"$D = -2 \times \left[7 - 3 \times (-3)\right]$",
            r"$D = -2 \times \left[7 + 9\right]$",
            r"$D = -2 \times 16$",
            r"$D = -32$",
        ],
        "explication": r"""1. **La parenthèse la plus intérieure** : $-4 + 1 = -3$, d'où $D = -2 \times \left[7 - 3 \times (-3)\right]$ (figure).
2. **Dans le crochet, la multiplication d'abord** : $3 \times (-3) = -9$, puis $7 - (-9) = 7 + 9 = 16$.
3. **Le dernier produit** : $D = -2 \times 16 = -32$.

::: resultat
$D = -2 \times \left[7 - 3 \times (-3)\right] = -2 \times \left[7 + 9\right] = -2 \times 16 = -32$.
:::

::: attention Erreur fréquente
Calculer $7 - 3 = 4$ dans le crochet : la multiplication $3 \times (-3)$ passe avant la soustraction.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La température d'un congélateur",
        "partie": _P[4],
        "enonce": r"À sa mise en marche, la température d'un congélateur est de $4$ °C. Elle varie ensuite de $-2{,}75$ °C par heure pendant $8$ heures. Quelle température atteint-il ?",
        "nature": "nombre",
        "reponses": ["-18"],
        "acceptees": ["-18", "-18,0"],
        "refusees": ["26", "-22", "18"],
        "unite": "°C",
        "placeholder": "température finale",
        "explication": r"""1. **La variation totale** : $8 \times (-2{,}75) = -22$ °C ; signes contraires, produit négatif (figure).
2. **Valeur finale $=$ valeur initiale $+$ variation** : $4 + (-22)$.
3. **Calculer** : signes contraires, $22 - 4 = 18$, signe de $-22$ : la température finale est $-18$ °C.

::: resultat
Le congélateur atteint $-18$ °C.
:::

::: attention Erreur fréquente
Répondre $-22$ °C : c'est la variation, il faut encore l'ajouter à la température de départ $4$ °C.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Les trajets d'un ascenseur",
        "partie": _P[4],
        "enonce": r"Dans un immeuble, le rez-de-chaussée est l'étage $0$ et les sous-sols sont numérotés $-1$, $-2$, $-3$… Un ascenseur part de l'étage $2$ et fait trois trajets : il descend de $5$ étages, monte de $9$ étages, puis descend de $7$ étages. Cocher les affirmations vraies.",
        "choix": [
            r"Après le premier trajet, l'ascenseur est à l'étage $-3$.",
            r"Après les trois trajets, il est à l'étage $1$.",
            r"La variation totale est de $-3$ étages.",
            r"Entre l'étage le plus haut atteint et le plus bas, l'écart est de $3$ étages.",
            r"Après les trois trajets, il est un étage sous le rez-de-chaussée.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Trajet par trajet** : $2 + (-5) = -3$, puis $-3 + 9 = 6$, puis $6 + (-7) = -1$ (figure).
2. **La variation totale** : $(-5) + 9 + (-7) = -3$, et l'on vérifie $2 + (-3) = -1$ : un étage sous le rez-de-chaussée, et non l'étage $1$.
3. **L'écart** : l'étage le plus haut atteint est $6$, le plus bas $-3$ ; l'écart vaut $6 - (-3) = 9$ étages, et non $3$.

::: resultat
Vraies : après le premier trajet, l'ascenseur est à l'étage $-3$ ; la variation totale est de $-3$ étages ; il finit un étage sous le rez-de-chaussée.
:::

::: attention Erreur fréquente
Calculer l'écart par $6 + (-3) = 3$ : un écart est la plus grande valeur moins la plus petite, $6 - (-3) = 9$.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Additionner, soustraire et multiplier",
        "intro": "Additionner et soustraire des relatifs, trouver le signe d'un produit et calculer un produit de plusieurs facteurs.",
        "duree": 7,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Diviser des nombres relatifs",
        "intro": "Calculer un quotient, utiliser les écritures fractionnaires, reconnaître la division par zéro et contrôler par un produit.",
        "duree": 7,
        "parties": _P[2:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Priorités et problèmes",
        "intro": "Respecter les priorités, calculer de gauche à droite, enchaîner parenthèses et crochets, puis résoudre des problèmes de température et d'étages.",
        "duree": 8,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
