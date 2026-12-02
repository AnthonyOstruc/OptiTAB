# -*- coding: utf-8 -*-
"""Quiz du chapitre « Les structures conditionnelles et la logique en Python » (notion 101).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py (chaque programme des énoncés est EXÉCUTÉ).
Parties = sections du cours (cours_103.txt) ; autres données que le cours et les exercices.
"""

_CHAPITRE = {
    "notion": 101,
    "titre": "Les structures conditionnelles et la logique en Python",
    "parties": [
        "Booléens et comparaisons",
        "Opérateurs logiques",
        "La structure if … else",
        "Plusieurs cas : elif et conditions imbriquées",
        "Fonctions et conditions",
        "Tester un programme",
    ],
}
_P = _CHAPITRE["parties"]

_FRAIS = r"""```python
def frais(p):
    if p > 1:
        return 8
    elif p > 5:
        return 15
    else:
        return 5
```"""

_LISTE = [
    # ================================================================ quiz 1 : booléens et opérateurs logiques
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Comparaisons",
        "partie": "Booléens et comparaisons",
        "enonce": r"""Qu'affiche le programme suivant ?

```python
x = 12
print(x % 5 == 2, x >= 12)
```""",
        "choix": [r"`True True`", r"`True False`", r"`False True`", r"`2 True`"],
        "bonne": 0,
        "explication": r"""- $12 = 2 \times 5 + 2$ : le reste `x % 5` vaut $2$, donc `x % 5 == 2` vaut `True`.
- `12 >= 12` vaut `True` : « supérieur **ou égal** ».

::: resultat
Le programme affiche `True True`.
:::

::: attention Erreur fréquente
Lire `>=` comme « strictement supérieur » : $12 \geqslant 12$ est vrai.
:::""",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Nombres décimaux",
        "partie": "Booléens et comparaisons",
        "enonce": r"L'instruction `print(0.1 * 3 == 0.3)` affiche `True`.",
        "reponse": False,
        "explication": r"""Les décimaux sont stockés en binaire de façon approchée : `0.1 * 3` vaut `0.30000000000000004`, qui n'est pas égal à `0.3`.

::: resultat
Faux : le programme affiche `False`. On compare deux décimaux à une tolérance près : `abs(a - b) < 1e-9`.
:::""",
    },
    {
        "id": "a3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Traduire une condition",
        "partie": "Opérateurs logiques",
        "enonce": r"Associer chaque condition Python à l'ensemble des réels $x$ qui la vérifient.",
        "gauche": [r"`not (x > 3)`", r"`x >= 2 and x < 5`", r"`x < 2 or x >= 5`", r"`not (x < 2 or x > 5)`"],
        "droite": [r"$x \leqslant 3$", r"$2 \leqslant x < 5$", r"$x \notin [2\,;5[$", r"$2 \leqslant x \leqslant 5$"],
        "explication": r"""- `not (x > 3)` : le contraire de $x > 3$ est $x \leqslant 3$.
- `and` : les deux conditions à la fois, $x \in [2\,;5[$.
- `or` : l'une ou l'autre, c'est le complémentaire de $[2\,;5[$.
- De Morgan : `not (x < 2 or x > 5)` équivaut à `x >= 2 and x <= 5`.

::: resultat
$x \leqslant 3$ ; $2 \leqslant x < 5$ ; $x \notin [2\,;5[$ ; $2 \leqslant x \leqslant 5$.
:::

::: attention Erreur fréquente
Écrire que le contraire de $x > 3$ est $x < 3$ : on oublie le cas $x = 3$.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Compter avec and et not",
        "partie": "Opérateurs logiques",
        "enonce": r"""Qu'affiche le programme suivant ?

```python
c = 0
for n in range(1, 49):
    if n % 4 == 0 and not n % 6 == 0:
        c = c + 1
print(c)
```""",
        "nature": "nombre",
        "reponses": ["8"],
        "placeholder": "un nombre",
        "acceptees": ["8", "12-4"],
        "refusees": ["12", "4", "16", "20"],
        "explication": r"""On compte les entiers de $1$ à $48$ multiples de $4$ **mais pas** de $6$.

- Multiples de $4$ : $4$, $8$, …, $48$, soit $12$ nombres.
- Parmi eux, multiples de $6$ (donc de $12$) : $12$, $24$, $36$, $48$, soit $4$ nombres.

$$12 - 4 = 8$$

::: resultat
Le programme affiche $8$.
:::

::: attention Erreur fréquente
Oublier que `range(1, 49)` s'arrête à $48$, ou compter les multiples de $24$ au lieu de ceux de $12$.
:::""",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Négations et pièges",
        "partie": "Opérateurs logiques",
        "enonce": r"Cocher les affirmations **vraies**.",
        "choix": [
            r"`not (a > 0 and b > 0)` équivaut à `a <= 0 or b <= 0`.",
            r"`not (a > 0 or b > 0)` équivaut à `a <= 0 or b <= 0`.",
            r"Avec `x = 3`, le bloc de `if x == 1 or 2:` est exécuté.",
            r"Avec `x = 0`, la condition `x != 0 and 10 / x > 1` provoque une division par zéro.",
            r"La négation de `10 <= t <= 20` est `t < 10 or t > 20`.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""- Loi de De Morgan : `not (A and B)` équivaut à `not A or not B`.
- Faux : `not (A or B)` équivaut à `not A and not B`, avec **and**.
- Vrai : `x == 1 or 2` se lit `(x == 1) or 2`, et `2` seul compte comme vrai. Il faut écrire `x == 1 or x == 2`.
- Faux : `x != 0` est faux, Python n'évalue pas la suite (évaluation paresseuse).
- Vrai : on sort de l'intervalle par la gauche **ou** par la droite.

::: resultat
Vraies : la première loi de De Morgan, le piège du `or`, et la négation de l'encadrement.
:::""",
    },

    # ================================================================ quiz 2 : if, elif, imbrications
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "if … else",
        "partie": "La structure if … else",
        "enonce": r"""Qu'affiche le programme suivant ?

```python
note = 9.5
if note >= 10:
    print("Admis")
else:
    print("Rattrapage")
print("Fin")
```""",
        "choix": [r"`Rattrapage` puis `Fin`", r"`Admis` puis `Fin`", r"`Rattrapage` seulement", r"`Fin` seulement"],
        "bonne": 0,
        "explication": r"""`9.5 >= 10` est faux : seul le bloc `else` est exécuté. La ligne `print("Fin")` n'est pas indentée : elle est exécutée dans tous les cas.

::: resultat
Le programme affiche `Rattrapage`, puis `Fin`.
:::

::: attention Erreur fréquente
Croire que `print("Fin")` appartient au bloc `else` : c'est l'indentation qui délimite les blocs.
:::""",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "if sans else",
        "partie": "La structure if … else",
        "enonce": r"Dans un `if` sans `else`, si la condition est fausse, le programme s'arrête.",
        "reponse": False,
        "explication": r"""Le bloc `else` est facultatif : si la condition est fausse, le bloc du `if` est simplement sauté et le programme continue avec les instructions suivantes.

::: resultat
Faux : le programme continue.
:::""",
    },
    {
        "id": "b3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Ordre des tests",
        "partie": "Plusieurs cas : elif et conditions imbriquées",
        "enonce": r"On classe un vent selon sa vitesse `v` (en km/h). Remettre les tests dans l'ordre pour que le programme donne toujours la bonne catégorie.",
        "etapes": [
            r"`if v >= 118:` ouragan",
            r"`elif v >= 89:` tempête",
            r"`elif v >= 62:` coup de vent",
            r"`elif v >= 39:` vent fort",
            r"`else:` vent modéré",
        ],
        "explication": r"""Les tests sont examinés **dans l'ordre** et le premier vrai l'emporte. Avec des seuils « supérieur ou égal », on teste du plus grand seuil au plus petit ; le `else` traite tout le reste.

::: resultat
$118$, puis $89$, puis $62$, puis $39$, puis `else`.
:::

::: attention Erreur fréquente
Commencer par `v >= 39` : un vent de $130$ km/h serait classé « vent fort », car ce premier test serait déjà vrai.
:::""",
    },
    {
        "id": "b4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Conditions imbriquées",
        "partie": "Plusieurs cas : elif et conditions imbriquées",
        "enonce": r"""Qu'affiche le programme suivant ?

```python
x = 7
y = -2
if x > 0:
    if y > 0:
        q = 1
    else:
        q = 4
else:
    if y > 0:
        q = 2
    else:
        q = 3
print(q)
```""",
        "nature": "nombre",
        "reponses": ["4"],
        "placeholder": "un nombre",
        "acceptees": ["4"],
        "refusees": ["1", "2", "3", "-2"],
        "explication": r"""`7 > 0` est vrai : on entre dans le premier bloc. Le test imbriqué `-2 > 0` est faux : on exécute son `else`, `q = 4`.

::: resultat
Le programme affiche $4$ (le point $(7\,;-2)$ est dans le quatrième quadrant).
:::

::: attention Erreur fréquente
Associer le `else` imbriqué au mauvais `if` : c'est l'indentation qui indique à quel `if` il se rattache.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Un ordre de tests erroné",
        "partie": "Plusieurs cas : elif et conditions imbriquées",
        "enonce": r"""Une boutique veut : $5$ € jusqu'à $1$ kg, $8$ € au-delà de $1$ kg et $15$ € au-delà de $5$ kg. Elle écrit :

""" + _FRAIS + r"""

Cocher les affirmations **vraies**.""",
        "choix": [
            r"`frais(1)` renvoie `8`.",
            r"`frais(3)` renvoie `8`.",
            r"`frais(10)` renvoie `15`.",
            r"L'instruction `return 15` n'est jamais exécutée.",
            r"En testant `p > 5` avant `p > 1`, `frais(10)` renverrait `15`.",
        ],
        "bonnes": [1, 3, 4],
        "explication": r"""- Faux : `1 > 1` est faux, `1 > 5` aussi : `frais(1)` renvoie `5`.
- Vrai : `3 > 1`.
- Faux : `10 > 1` est vrai dès le premier test, `frais(10)` renvoie `8`.
- Vrai : si `p > 5`, alors `p > 1`, et le premier test l'emporte toujours.
- Vrai : avec le seuil le plus grand en premier, le programme est correct.

::: resultat
Vraies : `frais(3)` vaut `8`, `return 15` est inatteignable, et il faut tester `p > 5` d'abord.
:::

::: attention Erreur fréquente
Écrire les tests dans l'ordre de l'énoncé sans vérifier qu'un test plus large ne « capture » pas les suivants.
:::""",
    },

    # ================================================================ quiz 3 : fonctions et tests
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Fonction booléenne",
        "partie": "Fonctions et conditions",
        "enonce": r"""On considère la fonction :

```python
def est_multiple(a, b):
    return a % b == 0
```

Que renvoie `est_multiple(21, 7)` ?""",
        "choix": [r"`True`", r"`False`", r"`0`", r"`3`"],
        "bonne": 0,
        "explication": r"""$21 = 3 \times 7$ : le reste `21 % 7` vaut $0$, donc `21 % 7 == 0` vaut `True`. La fonction renvoie directement ce booléen.

::: resultat
`est_multiple(21, 7)` renvoie `True`.
:::

::: attention Erreur fréquente
Répondre `0` (le reste) ou `3` (le quotient) : la fonction renvoie le résultat de la **comparaison**.
:::""",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Valeurs frontières",
        "partie": "Tester un programme",
        "enonce": r"Pour tester un programme qui contient `if age >= 18:`, il suffit de l'essayer avec `age = 30`.",
        "reponse": False,
        "explication": r"""Il faut une valeur dans **chaque cas** (par exemple $30$ et $10$) et surtout les **valeurs frontières** $17$ et $18$ : c'est là que se cachent les confusions entre `>` et `>=`.

::: resultat
Faux : on teste chaque cas et chaque frontière.
:::""",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "return termine la fonction",
        "partie": "Fonctions et conditions",
        "enonce": r"""On considère la fonction :

```python
def f(n):
    if n % 2 == 0:
        return n // 2
    return 3 * n + 1
```

Que vaut `f(f(f(7)))` ?""",
        "nature": "nombre",
        "reponses": ["34"],
        "placeholder": "un nombre",
        "acceptees": ["34", "3*11+1"],
        "refusees": ["22", "11", "17", "64"],
        "explication": r"""Si `n` est pair, le premier `return` termine la fonction ; sinon on arrive au second `return`.

- `f(7)` : $7$ est impair, on renvoie $3 \times 7 + 1 = 22$ ;
- `f(22)` : $22$ est pair, on renvoie $22 // 2 = 11$ ;
- `f(11)` : $11$ est impair, on renvoie $34$.

::: resultat
`f(f(f(7)))` vaut $34$.
:::

::: attention Erreur fréquente
Croire que les deux `return` s'exécutent : `return` **termine** la fonction.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Tester les frontières",
        "partie": "Tester un programme",
        "enonce": r"""Un musée applique la fonction suivante.

```python
def prix(age):
    if age < 6:
        return 0
    elif age < 14:
        return 7
    elif age < 60:
        return 11
    else:
        return 8
```

Associer chaque appel à ce qu'il renvoie.""",
        "gauche": [r"`prix(5)`", r"`prix(6)`", r"`prix(14)`", r"`prix(60)`"],
        "droite": [r"`0`", r"`7`", r"`11`", r"`8`"],
        "explication": r"""Les tests sont « strictement inférieur » : à chaque frontière, on passe dans le tarif suivant.

- $5 < 6$ : gratuit ;
- $6 < 6$ est faux, $6 < 14$ est vrai : $7$ € ;
- $14 < 14$ est faux, $14 < 60$ est vrai : $11$ € ;
- $60 < 60$ est faux : `else`, $8$ €.

::: resultat
`0` ; `7` ; `11` ; `8`.
:::

::: attention Erreur fréquente
Penser que $6$ ans est encore gratuit : `6 < 6` est faux.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Nature d'un triangle",
        "partie": "Fonctions et conditions",
        "enonce": r"""On considère la fonction :

```python
def nature(a, b, c):
    if a == b and b == c:
        return "équilatéral"
    elif a == b or b == c or a == c:
        return "isocèle"
    else:
        return "quelconque"
```

Cocher les affirmations **vraies**.""",
        "choix": [
            r"`nature(3, 3, 3)` renvoie `'équilatéral'`.",
            r"`nature(3, 4, 3)` renvoie `'isocèle'`.",
            r"Si l'on échangeait les deux tests, un triangle équilatéral serait déclaré isocèle.",
            r"`nature(0.1 + 0.2, 0.3, 1)` renvoie `'isocèle'`.",
            r"Pour tester la fonction, un seul appel suffit.",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""- Vrai : les trois côtés sont égaux.
- Vrai : `a == c`.
- Vrai : pour $(3, 3, 3)$, le test « isocèle » serait vrai en premier et l'emporterait.
- Faux : `0.1 + 0.2 == 0.3` vaut `False` ; la fonction renvoie `'quelconque'`. Il faudrait comparer à une tolérance près.
- Faux : il faut au moins un appel par cas (trois cas), et des cas comme $(3, 4, 4)$ ou $(4, 3, 4)$ pour chaque égalité.

::: resultat
Vraies : l'équilatéral, l'isocèle, et l'importance de l'ordre des tests.
:::

::: attention Erreur fréquente
Comparer des longueurs décimales avec `==`.
:::""",
    },
]

# Quiz 4 « Épreuve de synthèse » (consigne du 2026-12-02) : fichier exercice.py, dans le même dossier
import importlib.util as _ilu
from pathlib import Path as _Path
_spec = _ilu.spec_from_file_location("exercice101", _Path(__file__).with_name("exercice.py"))
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Booléens et opérateurs logiques",
        "intro": "Comparaisons, décimaux, and, or, not et lois de De Morgan.",
        "duree": 7,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "if, elif et conditions imbriquées",
        "intro": "Un seul bloc exécuté, l'ordre des tests, les conditions imbriquées.",
        "duree": 7,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Fonctions et tests",
        "intro": "return et booléens, valeurs frontières, tester tous les cas.",
        "duree": 7,
        "parties": _P[4:6],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
