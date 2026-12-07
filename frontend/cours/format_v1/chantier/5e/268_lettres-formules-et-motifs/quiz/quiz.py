# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Lettres, formules et motifs » (5e, notion 268).

Format : format_v1/QUIZ.md ; en 5e, 2 quiz de 5 questions qui couvrent ensemble tout le cours, puis l'épreuve de
synthèse (exercice.py) — consigne du 2026-12-05.
Figures : figures/figures.py (bandes « double de la somme », chaînes de réécriture, maisons en allumettes, tableau de
prix, chaîne de calcul, balance, programme de calcul, feuilles de tableur).
Vérifications : verif_quiz.py (expressions comparées avec sympy, valeurs recalculées, formules du tableur évaluées ;
égalités des corrigés et des figures recalculées ; valeurs des figures relues ; données absentes des sources).
Parties = sections I à VI du cours (cours_263.txt) ; quiz _P[0:3] et _P[3:6].
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_268", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 268,
    "titre": "Lettres, formules et motifs",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : écrire avec des lettres, produire une formule
    {
        "id": "a1",
        "type": "associer",
        "niveau": "Découverte",
        "theme": "Traduire des phrases",
        "partie": _P[0],
        "enonce": r"Associer chaque phrase à l’expression qui la traduit.",
        "gauche": [r"La somme de $b$ et de $6$", r"Le sextuple de $b$", r"Le double de la somme de $b$ et de $6$",
                   r"Le double de $b$, augmenté de $6$"],
        "droite": [r"$b + 6$", r"$6 \times b$", r"$2 \times (b + 6)$", r"$2 \times b + 6$"],
        "explication": r"""1. **Repérer l’opération** : « somme » veut dire addition, « sextuple » veut dire multiplier par $6$ (figure).
2. **« Le double de la somme »** : on double toute la somme $b + 6$, donc avec des parenthèses : $2 \times (b + 6)$.
3. **« Le double de $b$, augmenté de $6$ »** : on double seulement $b$, puis on ajoute $6$ : $2 \times b + 6$. Pour $b = 10$ : $2 \times (10 + 6) = 32$, mais $2 \times 10 + 6 = 26$.

::: resultat
Somme : $b + 6$ ; sextuple : $6 \times b$ ; double de la somme : $2 \times (b + 6)$ ; double de $b$, augmenté de $6$ : $2 \times b + 6$.
:::

::: attention Erreur fréquente
Oublier les parenthèses dans « le double de la somme » : sans elles, seul $b$ est doublé.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Supprimer les signes ×",
        "partie": _P[1],
        "enonce": r"$m \times 9 \times m$ s’écrit $9m^2$.",
        "reponse": True,
        "explication": r"""1. **Le nombre devant** : on peut changer l’ordre des facteurs : $m \times 9 \times m = 9 \times m \times m$ (figure).
2. **Le carré** : $m \times m = m^2$, donc $9 \times m \times m = 9 \times m^2$.
3. **Sans le $\times$** : entre un nombre et une lettre, on le supprime : $9m^2$ ; l’affirmation est vraie.

::: resultat
Vrai : $m \times 9 \times m = 9m^2$.
:::

::: attention Erreur fréquente
Confondre $m \times m$ avec $2m$ (on écrirait $18m$) : $m \times m$, c’est $m^2$.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Écrire plus simplement",
        "partie": _P[1],
        "enonce": r"Quelle écriture est égale à $2 \times x \times 7 \times x$ ?",
        "choix": [r"$14x^2$", r"$27x^2$", r"$9x^2$", r"$14x$"],
        "bonne": 0,
        "explication": r"""1. **Regrouper** : les nombres ensemble, les lettres ensemble : $2 \times 7 \times x \times x$ (figure).
2. **Calculer** : $2 \times 7 = 14$ et $x \times x = x^2$, d’où $14 \times x^2$.
3. **Simplifier** : on supprime le $\times$ entre $14$ et $x^2$ : $14x^2$. Contrôle pour $x = 1$ : $2 \times 1 \times 7 \times 1 = 14$ et $14 \times 1^2 = 14$.

::: resultat
$14x^2$
:::

::: attention Erreur fréquente
Écrire $27x^2$ en collant $2$ et $7$ : entre deux nombres, le signe $\times$ reste, et $2 \times 7 = 14$.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Les maisons en allumettes",
        "partie": _P[2],
        "enonce": r"Avec des allumettes, Lou construit une rangée de maisons qui se touchent : un carré surmonté d’un toit (figure). À l’étape $n$, il y a $n$ maisons. Combien faut-il d’allumettes à l’étape $15$ ?",
        "figure": "a4_enonce",
        "nature": "nombre",
        "reponses": ["76"],
        "placeholder": "nombre d’allumettes",
        "acceptees": ["76"],
        "refusees": ["90", "75", "80"],
        "explication": r"""1. **Compter** : $6$, $11$ et $16$ allumettes aux étapes $1$, $2$ et $3$ : chaque maison ajoute $5$ allumettes (figure).
2. **Découper** : un premier mur, puis $5$ allumettes par maison (plancher, plafond, mur de droite, deux pans de toit) : $N = 1 + 5 \times n$, soit $N = 5n + 1$. Vérification à l’étape $3$ : $5 \times 3 + 1 = 16$.
3. **Étape $15$** : $5 \times 15 + 1 = 75 + 1 = 76$ allumettes.

::: resultat
$76$ allumettes.
:::

::: attention Erreur fréquente
Compter $6$ allumettes par maison ($6 \times 15 = 90$) : deux maisons voisines partagent un mur.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le club de tennis",
        "partie": _P[2],
        "enonce": r"Un club de tennis demande une adhésion de $25$ € par an, puis $6$ € par séance. On note $n$ le nombre de séances. Cocher toutes les affirmations justes.",
        "choix": [
            r"Le prix, en euros, est $25 + 6n$.",
            r"Pour $14$ séances, on paie $109$ €.",
            r"Le prix, en euros, est $31n$.",
            r"Pour $28$ séances, on paie deux fois plus que pour $14$ séances.",
            r"Avec $85$ €, on paie l’adhésion et $10$ séances.",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **La formule** : une partie fixe, $25$ €, et $6$ € pour chacune des $n$ séances : $25 + 6 \times n = 25 + 6n$ (figure).
2. **Les calculs** : $25 + 6 \times 14 = 25 + 84 = 109$ € ; $25 + 6 \times 10 = 85$ € ; $25 + 6 \times 28 = 193$ €.
3. **Les pièges** : $193$ n’est pas $2 \times 109 = 218$, car l’adhésion n’est payée qu’une fois ; et $31n$ ferait payer l’adhésion à chaque séance.

::: resultat
Vraies : le prix $25 + 6n$ ; $109$ € pour $14$ séances ; $85$ € pour l’adhésion et $10$ séances.
:::

::: attention Erreur fréquente
Additionner $25$ et $6$ pour écrire $31n$ : l’adhésion est payée une seule fois, pas à chaque séance.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : calculer, programmes, tableur
    {
        "id": "b1",
        "type": "saisie",
        "niveau": "Découverte",
        "theme": "Remplacer la lettre",
        "partie": _P[3],
        "enonce": r"Calculer $3y^2 - 4y + 2$ pour $y = 5$.",
        "nature": "nombre",
        "reponses": ["57"],
        "placeholder": "un nombre",
        "acceptees": ["57"],
        "refusees": ["207", "12", "53"],
        "explication": r"""1. **Remplacer et rétablir les $\times$** : $3 \times 5^2 - 4 \times 5 + 2$ (figure).
2. **Les priorités** : la puissance, $5^2 = 25$ ; puis les produits, $3 \times 25 = 75$ et $4 \times 5 = 20$.
3. **De gauche à droite** : $75 - 20 + 2 = 55 + 2 = 57$.

::: resultat
$57$
:::

::: attention Erreur fréquente
Calculer $(3 \times 5)^2 = 225$ : dans $3y^2$, seul $y$ est au carré.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Tester une égalité",
        "partie": _P[3],
        "enonce": r"L’égalité $5x - 4 = 3x + 6$ est vraie pour $x = 4$.",
        "reponse": False,
        "explication": r"""1. **Le membre de gauche** : $5 \times 4 - 4 = 20 - 4 = 16$ (figure).
2. **Le membre de droite** : $3 \times 4 + 6 = 12 + 6 = 18$.
3. **Comparer** : $16 \neq 18$ : l’égalité est fausse pour $x = 4$ ; elle est vraie pour $x = 5$, car $5 \times 5 - 4 = 21$ et $3 \times 5 + 6 = 21$.

::: resultat
Faux : pour $x = 4$, les deux membres valent $16$ et $18$.
:::

::: attention Erreur fréquente
Ne calculer qu’un seul membre : on remplace la lettre par la même valeur des deux côtés, puis on compare.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Traduire un programme",
        "partie": _P[4],
        "enonce": r"Voici un programme de calcul (figure). On choisit le nombre $x$. Quelle expression donne le résultat ?",
        "figure": "b3_enonce",
        "choix": [r"$7(x - 3) + 2$", r"$x - 3 \times 7 + 2$", r"$7x - 3 + 2$", r"$7(x - 3 + 2)$"],
        "bonne": 0,
        "explication": r"""1. **Étape par étape** : on part de $x$, puis on soustrait $3$ : $x - 3$ (figure).
2. **Multiplier une différence** : on multiplie toute la différence $x - 3$ par $7$, donc avec des parenthèses : $7(x - 3)$ ; puis on ajoute $2$ : $7(x - 3) + 2$.
3. **Le contrôle avec $5$** : $5 - 3 = 2$, $2 \times 7 = 14$, $14 + 2 = 16$ ; et $7 \times (5 - 3) + 2 = 16$.

::: resultat
$7(x - 3) + 2$
:::

::: attention Erreur fréquente
Écrire $x - 3 \times 7 + 2$ : avec les priorités, seul $3$ serait multiplié par $7$ ; il faut des parenthèses autour de $x - 3$.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Lire une formule de tableur",
        "partie": _P[5],
        "enonce": r"Dans la cellule B2, Hugo a tapé la formule `=A2*A2-2*A2`, et la cellule A2 contient $7$ (figure). Quel nombre s’affiche dans B2 ?",
        "figure": "b4_enonce",
        "nature": "nombre",
        "reponses": ["35"],
        "placeholder": "un nombre",
        "acceptees": ["35"],
        "refusees": ["0", "329", "47"],
        "explication": r"""1. **Traduire** : A2 contient $x = 7$ et `*` est le signe $\times$ : la formule calcule $x \times x - 2 \times x$ (figure).
2. **Les produits d’abord** : $7 \times 7 = 49$ et $2 \times 7 = 14$.
3. **La soustraction** : $49 - 14 = 35$.

::: resultat
$35$
:::

::: attention Erreur fréquente
Lire `A2*A2` comme le double de A2 ($7 + 7 = 14$, et on trouverait $0$) : `A2*A2` est le carré de A2, $7 \times 7 = 49$.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Recopier une formule",
        "partie": _P[5],
        "enonce": r"Dans cette feuille, la colonne A contient des nombres $x$ et la cellule B2 contient la formule `=4*A2-1` (figure). Cocher toutes les affirmations justes.",
        "figure": "b5_enonce",
        "choix": [
            r"La formule de B2 calcule $4x - 1$ quand A2 contient le nombre $x$.",
            r"Recopiée vers le bas, elle devient `=4*A3-1` dans B3.",
            r"La cellule B4 affiche $19$.",
            r"On pourrait taper `=4A2-1` à la place.",
            r"La formule de B2 calcule $4(x - 1)$.",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Traduire** : `*` est le signe $\times$ et A2 joue le rôle de $x$ : `=4*A2-1` calcule $4 \times x - 1 = 4x - 1$, et non $4(x - 1)$ (figure).
2. **Recopier** : à la ligne suivante, A2 devient A3 : `=4*A3-1` ; la cellule A4 contient $5$, donc B4 affiche $4 \times 5 - 1 = 19$.
3. **Le signe `*`** : dans un tableur, il n’est jamais sous-entendu : `=4A2-1` provoque une erreur.

::: resultat
Vraies : la formule calcule $4x - 1$ ; `=4*A3-1` dans B3 ; $19$ dans B4.
:::

::: attention Erreur fréquente
Croire que le tableur multiplie tout seul, comme dans $4x$ : il faut toujours écrire `*`.
:::""",
        "figure_corrige": "b5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Écrire avec des lettres, produire une formule",
        "intro": "Traduire une phrase, supprimer les signes ×, trouver la formule d’un motif ou d’un prix.",
        "duree": 6,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Calculer, programmes et tableur",
        "intro": "Remplacer une lettre, tester une égalité, traduire un programme de calcul, lire et recopier une formule de tableur.",
        "duree": 6,
        "parties": _P[3:6],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    EXERCICE,
]}
