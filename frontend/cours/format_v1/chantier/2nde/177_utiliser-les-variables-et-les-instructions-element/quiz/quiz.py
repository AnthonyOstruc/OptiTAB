# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Utiliser les variables et les instructions élémentaires » (mathématiques Seconde, notion 177).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (tableaux expression / valeur / type, cases mémoire et tableaux de suivi, division
euclidienne, tests d'un if / elif, droite des valeurs d'un range, cases d'une liste avec indices, tableaux de
verdicts). Vérifications : verif_quiz.py (chaque programme est exécuté). Parties = sections I à IX du cours
(cours_221.txt) ; 9 parties → quiz _P[0:3], _P[3:6], _P[6:9].
Données et programmes différents du cours, des exercices et de la fiche (relevé dans verif_quiz.py) : 9 / 3,
a = 9 ; b = a * 3 ; a = 10, la rotation x, y, z, 23 et 4, la moyenne pondérée (2a + 3b) / 5, la température 31,
range(3, 12, 4), p = p * 2 + k, la population de 800 qui double jusqu'à 10 000, n = 30 moins 7, x = 14, la liste
[8, 3, 11, 6], la liste [14, 9, 20, 5, 17, 12], les quatre messages d'erreur ; épreuve : les relevés de pluie.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_177", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 177,
    "titre": "Utiliser les variables et les instructions élémentaires",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : types, affectation, formules
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le type d'une valeur",
        "partie": _P[0],
        "enonce": r"Quel est le type de la valeur de l'expression Python `9 / 3` ?",
        "choix": [r"`float`", r"`int`", r"`str`", r"`bool`"],
        "bonne": 0,
        "explication": r"""1. **Le calcul** : `9 / 3` est une division avec l'opérateur `/`.
2. **La règle** : en Python, `/` donne toujours un nombre flottant, même quand la division tombe juste : `9 / 3` vaut `3.0` (figure).
3. **Le type** : `3.0` est un `float` ; c'est le quotient entier `9 // 3` qui donne l'entier `3`, de type `int`.

::: resultat
`9 / 3` vaut `3.0`, de type `float`.
:::

::: attention Erreur fréquente
Répondre `int` parce que $9 \div 3 = 3$ tombe juste : le type dépend de l'opérateur, pas du résultat mathématique.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Une affectation ne se met pas à jour",
        "partie": _P[1],
        "enonce": r"""On exécute les instructions suivantes.

```python
a = 9
b = a * 3
a = 10
```

À la fin, `b` vaut `30`.""",
        "reponse": False,
        "explication": r"""1. **Ligne 2** : Python calcule `a * 3` avec la valeur **actuelle** de `a`, soit $9 \times 3 = 27$, et range $27$ dans `b`.
2. **Ligne 3** : `a` reçoit $10$ ; l'ancienne valeur $9$ est perdue, mais `b` n'est pas recalculé (figure).
3. **État final** : `a` vaut $10$ et `b` vaut $27$ ; $30 = 10 \times 3$ serait le résultat d'un recalcul, qui n'a pas lieu.

::: resultat
Faux : à la fin, `b` vaut `27`.
:::

::: attention Erreur fréquente
Lire `b = a * 3` comme une formule toujours vraie : c'est un calcul fait **une fois**, au moment où la ligne s'exécute.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Un tableau de suivi",
        "partie": _P[1],
        "enonce": r"""Quelle est la valeur de `y` après les instructions suivantes ?

```python
x = 2
y = 5
z = x
x = y + z
y = x - y
```""",
        "nature": "nombre",
        "reponses": ["2"],
        "acceptees": ["2"],
        "refusees": ["5", "7", "-3", "3"],
        "tolerance": 0,
        "placeholder": "valeur de y",
        "explication": r"""1. **Les trois premières lignes** : `x` vaut $2$, `y` vaut $5$, `z` reçoit une copie de `x`, soit $2$.
2. **Ligne 4** : `x = y + z` donne $5 + 2 = 7$ ; **ligne 5** : `y = x - y` utilise les valeurs actuelles, $7 - 5 = 2$ (figure).
3. **État final** : `x` vaut $7$, `y` vaut $2$ et `z` vaut $2$.

::: resultat
À la fin, `y` vaut `2`.
:::

::: attention Erreur fréquente
Reprendre l'ancienne valeur de `x` ($2$) à la ligne 5 : chaque ligne utilise les valeurs **du moment**, après les lignes précédentes.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Les opérateurs de Python",
        "partie": _P[2],
        "enonce": r"On a exécuté `a = 23` et `b = 4`. Associer chaque expression à sa valeur.",
        "gauche": [r"`a // b`", r"`a % b`", r"`a / b`", r"`b ** 2 + a`"],
        "droite": [r"`5`", r"`3`", r"`5.75`", r"`39`"],
        "explication": r"""1. **Division euclidienne** : $23 = 4 \times 5 + 3$ ; le quotient entier `a // b` vaut $5$ et le reste `a % b` vaut $3$ (figure).
2. **Division décimale** : `a / b` vaut $23 \div 4 = 5{,}75$, écrit `5.75` en Python.
3. **Priorités** : dans `b ** 2 + a`, la puissance passe d'abord : $4^2 + 23 = 16 + 23 = 39$.

::: resultat
`a // b` : `5` ; `a % b` : `3` ; `a / b` : `5.75` ; `b ** 2 + a` : `39`.
:::

::: attention Erreur fréquente
Confondre `//` (quotient entier) et `%` (reste), ou lire `**` comme une multiplication : `4 ** 2` vaut $16$, pas $8$.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Traduire une formule",
        "partie": _P[2],
        "enonce": r"Les notes `a` et `b` ont les coefficients $2$ et $3$ : la moyenne est $M = \dfrac{2a + 3b}{5}$. Cocher les instructions qui calculent correctement $M$.",
        "choix": [
            r"`M = (2 * a + 3 * b) / 5`",
            r"`M = 2 * a + 3 * b / 5`",
            r"`M = (a * 2 + b * 3) / 5`",
            r"`M = (2a + 3b) / 5`",
            r"`M = 0.4 * a + 0.6 * b`",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Les parenthèses** : sans elles, seul `3 * b` est divisé par $5$ : `2 * a + 3 * b / 5` calcule $2a + \dfrac{3b}{5}$ (faux) ; avec elles, `(2 * a + 3 * b) / 5` est juste, et l'ordre des facteurs ne change rien (`a * 2`, vrai).
2. **Le signe `*`** : il ne s'omet jamais ; `2a` provoque une `SyntaxError` (faux).
3. **Une écriture équivalente** : $\dfrac{2a + 3b}{5} = 0{,}4a + 0{,}6b$, donc `0.4 * a + 0.6 * b` convient (vrai) ; par exemple avec $a = 12$ et $b = 15$, on trouve $13{,}8$ (figure).

::: resultat
Correctes : `(2 * a + 3 * b) / 5`, `(a * 2 + b * 3) / 5` et `0.4 * a + 0.6 * b`.
:::

::: attention Erreur fréquente
Oublier les parenthèses autour du numérateur : Python applique les priorités, la division passe avant l'addition.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : if, for, while
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Un test à trois cas",
        "partie": _P[3],
        "enonce": r"""Qu'affiche le programme suivant ?

```python
t = 31
if t >= 35:
    print("canicule")
elif t >= 25:
    print("chaud")
else:
    print("doux")
```""",
        "choix": [r"`chaud`", r"`canicule`", r"`doux`", r"`chaud` puis `doux`"],
        "bonne": 0,
        "explication": r"""1. **Premier test** : `31 >= 35` est faux, le bloc `print("canicule")` est sauté.
2. **Deuxième test** : `31 >= 25` est vrai : Python exécute `print("chaud")` (figure).
3. **La suite** : un test vrai met fin à l'instruction conditionnelle ; le `else` est ignoré.

::: resultat
Le programme affiche `chaud`.
:::

::: attention Erreur fréquente
Exécuter aussi le `else` : dans un `if` / `elif` / `else`, un seul bloc s'exécute, celui du premier test vrai.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Les valeurs d'un range",
        "partie": _P[4],
        "enonce": r"Dans `for i in range(3, 12, 4):`, la variable `i` prend successivement les valeurs $3$, $7$ et $11$.",
        "reponse": True,
        "explication": r"""1. **Les trois nombres** : `range(3, 12, 4)` part de $3$, avance de $4$ en $4$ et s'arrête **avant** $12$.
2. **Les valeurs** : $3$, puis $3 + 4 = 7$, puis $7 + 4 = 11$ ; la suivante, $15$, dépasse la borne (figure).
3. **Conclusion** : la boucle fait $3$ tours, avec `i` égal à $3$, $7$ puis $11$.

::: resultat
Vrai : `i` vaut $3$, $7$, puis $11$.
:::

::: attention Erreur fréquente
Lire le troisième nombre comme le nombre de valeurs : c'est le **pas**, l'écart entre deux valeurs successives.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Une boucle for avec un calcul",
        "partie": _P[4],
        "enonce": r"""Qu'affiche le programme suivant ?

```python
p = 1
for k in range(1, 5):
    p = p * 2 + k
print(p)
```""",
        "nature": "nombre",
        "reponses": ["42"],
        "acceptees": ["42"],
        "refusees": ["19", "89", "26", "16"],
        "tolerance": 0,
        "placeholder": "valeur affichée",
        "explication": r"""1. **Les tours** : `range(1, 5)` donne `k` égal à $1$, $2$, $3$, $4$ : quatre tours.
2. **Le tableau de suivi** : `p` vaut $1$, puis $1 \times 2 + 1 = 3$, $3 \times 2 + 2 = 8$, $8 \times 2 + 3 = 19$, $19 \times 2 + 4 = 42$ (figure).
3. **L'affichage** : `print(p)` n'est pas indenté, il s'exécute une fois, après la boucle : $42$.

::: resultat
Le programme affiche `42`.
:::

::: attention Erreur fréquente
Faire un tour de trop avec `k = 5` (on trouve $89$) ou un tour de moins (on trouve $19$) : `range(1, 5)` s'arrête à $4$.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Écrire une recherche de seuil",
        "partie": _P[5],
        "enonce": r"Une population de $800$ bactéries double chaque heure. Remettre dans l'ordre les étapes d'un programme qui affiche au bout de combien d'heures elle dépasse $10\,000$ bactéries.",
        "etapes": [
            r"Initialiser : `n = 0` et `u = 800`",
            r"Tester : `while u <= 10000:`",
            r"Dans la boucle : `u = 2 * u` puis `n = n + 1`",
            r"Après la boucle : `print(n)`",
            r"Résultat : $4$, car $6\,400 \le 10\,000 \lt 12\,800$",
        ],
        "explication": r"""1. **Avant la boucle** : le compteur d'heures `n` part de $0$ et la population `u` de $800$.
2. **La boucle `while`** : on ne connaît pas le nombre d'heures à l'avance ; on recommence **tant que** `u <= 10000`, en doublant `u` et en comptant le tour.
3. **Le résultat** : `u` vaut $1\,600$, $3\,200$, $6\,400$, puis $12\,800$ au quatrième tour ; le test devient faux et le programme affiche $4$ (figure).

::: resultat
Ordre : initialiser ; `while u <= 10000:` ; doubler et compter ; `print(n)` ; le programme affiche $4$.
:::

::: attention Erreur fréquente
Écrire la condition d'arrêt au lieu de la condition pour continuer (`while u > 10000:`) : la boucle ne ferait alors aucun tour.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Analyser une boucle while",
        "partie": _P[5],
        "enonce": r"""On considère le programme suivant.

```python
n = 30
c = 0
while n > 0:
    n = n - 7
    c = c + 1
print(c)
```

Cocher les affirmations vraies.""",
        "choix": [
            r"Le programme affiche $5$",
            r"À la sortie de la boucle, `n` vaut $2$",
            r"Avec `n = 0` à la première ligne, la boucle ne fait aucun tour",
            r"Si l'on supprime la ligne `n = n - 7`, le programme ne s'arrête jamais",
            r"Le programme calcule le reste de la division de $30$ par $7$",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Le suivi** : `n` vaut $30$, $23$, $16$, $9$, $2$, puis $-5$ ; le test `-5 > 0` est faux après $5$ tours : le programme affiche $5$ (vrai) et `n` vaut $-5$, pas $2$ (faux, figure).
2. **Le test d'entrée** : il est fait **avant** chaque tour ; avec `n = 0`, `0 > 0` est faux d'emblée : aucun tour (vrai).
3. **Condition d'arrêt** : sans `n = n - 7`, `n` reste à $30$ et la condition reste vraie : boucle infinie (vrai) ; le programme compte des soustractions, il ne renvoie pas le reste, qui vaut $2$ (faux).

::: resultat
Vraies : il affiche $5$ ; avec `n = 0`, aucun tour ; sans `n = n - 7`, il ne s'arrête pas.
:::

::: attention Erreur fréquente
Penser que la boucle s'arrête « juste avant » de passer sous $0$ : elle s'arrête au premier test faux, donc après le tour qui amène `n` à $-5$.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : conditions composées, listes, méthodes
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Une condition avec and",
        "partie": _P[6],
        "enonce": r"On a exécuté `x = 14`. Que vaut l'expression `x > 5 and x % 5 == 0` ?",
        "choix": [r"`False`", r"`True`", r"`4`", r"Une erreur"],
        "bonne": 0,
        "explication": r"""1. **Première condition** : `14 > 5` vaut `True`.
2. **Seconde condition** : `14 % 5` est le reste de la division de $14$ par $5$, soit $4$ ; `4 == 0` vaut `False` (figure).
3. **Le connecteur `and`** : il faut que les **deux** conditions soient vraies ; ici, l'une est fausse.

::: resultat
L'expression vaut `False`.
:::

::: attention Erreur fréquente
S'arrêter à la première condition vraie : c'est le comportement de `or`, pas de `and`.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Lire un élément de liste",
        "partie": _P[7],
        "enonce": r"On a exécuté `L = [8, 3, 11, 6]`. Alors `L[2]` vaut `3`.",
        "reponse": False,
        "explication": r"""1. **Les indices** : ils commencent à $0$ : `L[0]` vaut $8$, `L[1]` vaut $3$, `L[2]` vaut $11$, `L[3]` vaut $6$ (figure).
2. **L'indice $2$** : c'est le **troisième** élément, $11$.
3. **Conclusion** : `3` est `L[1]`, le deuxième élément.

::: resultat
Faux : `L[2]` vaut `11`.
:::

::: attention Erreur fréquente
Numéroter les éléments à partir de $1$ : en Python, le premier élément a l'indice $0$.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Filtrer et compter",
        "partie": _P[7],
        "enonce": r"""Qu'affiche le programme suivant ?

```python
L = [14, 9, 20, 5, 17, 12]
nb = 0
for v in L:
    if v > 10 and v % 2 == 0:
        nb = nb + 1
print(nb)
```""",
        "nature": "nombre",
        "reponses": ["3"],
        "acceptees": ["3"],
        "refusees": ["4", "2", "6", "5"],
        "tolerance": 0,
        "placeholder": "valeur affichée",
        "explication": r"""1. **Le filtre** : on compte les valeurs à la fois supérieures à $10$ **et** paires (reste $0$ dans la division par $2$).
2. **Le parcours** : $14$ oui ; $9$ non ; $20$ oui ; $5$ non ; $17$ non (impair) ; $12$ oui (figure).
3. **Le compteur** : `nb` augmente de $1$ trois fois ; le programme affiche $3$.

::: resultat
Le programme affiche `3`.
:::

::: attention Erreur fréquente
Oublier la seconde condition et compter aussi $17$ (on trouve $4$) : avec `and`, les deux conditions doivent être vraies.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Lire un message d'erreur",
        "partie": _P[8],
        "enonce": r"Associer chaque instruction (ou suite d'instructions) au message d'erreur qu'elle provoque.",
        "gauche": [
            r"`if n = 4:`",
            r"`total = prix + 2`, alors que `prix` n'a reçu aucune valeur",
            r"`L = [4, 7, 1]` puis `print(L[3])`",
            r'`r = "20" - 5`',
        ],
        "droite": [r"`SyntaxError`", r"`NameError`", r"`IndexError`", r"`TypeError`"],
        "explication": r"""1. **Faute d'écriture** : un test compare avec `==` ; `if n = 4:` est une `SyntaxError`. **Variable inconnue** : utiliser `prix` avant de lui donner une valeur provoque une `NameError`.
2. **Indice hors de la liste** : `L` a $3$ éléments, d'indices $0$, $1$, $2$ ; `L[3]` provoque une `IndexError` (figure).
3. **Types incompatibles** : `"20"` est une chaîne ; on ne peut pas lui soustraire un nombre : `TypeError`.

::: resultat
`if n = 4:` : `SyntaxError` ; `prix` sans valeur : `NameError` ; `L[3]` : `IndexError` ; `"20" - 5` : `TypeError`.
:::

::: attention Erreur fréquente
Croire que `"20"` est un nombre parce qu'il s'écrit avec des chiffres : entre guillemets, c'est un texte (`str`).
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Les réflexes du chapitre",
        "partie": _P[8],
        "enonce": r"Cocher les affirmations vraies.",
        "choix": [
            r"`not (x > 3 and x < 8)` équivaut à `x <= 3 or x >= 8`",
            r"`x == 2 or 5` teste si `x` vaut $2$ ou $5$",
            r"Si `L = [6, 1, 9]`, alors `len(L)` vaut $3$ et le dernier indice est $2$",
            r"`range(0, 10, 2)` contient $10$",
            r"`a = b` donne à `a` la valeur de `b`, alors que `a == b` teste si elles sont égales",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Négation** : le contraire de « $3 \lt x$ **et** $x \lt 8$ » est « $x \le 3$ **ou** $x \ge 8$ » : vrai ; `x == 2 or 5` vaut toujours « vrai » à cause du `5` seul, il faut écrire `x == 2 or x == 5` : faux (figure).
2. **Listes et `range`** : $3$ éléments, d'indices $0$, $1$, $2$ : vrai ; `range(0, 10, 2)` donne $0$, $2$, $4$, $6$, $8$, sans $10$ : faux.
3. **`=` et `==`** : le premier affecte, le second compare : vrai.

::: resultat
Vraies : la négation avec `or` ; `len(L)` vaut $3$ et le dernier indice $2$ ; `=` affecte, `==` compare.
:::

::: attention Erreur fréquente
Garder `and` en prenant le contraire d'une condition : la négation transforme le ET en OU et inverse chaque comparaison.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Variables, affectations et formules",
        "intro": "Reconnaître un type, suivre des affectations, utiliser les opérateurs et traduire une formule avec les bonnes parenthèses.",
        "duree": 8,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Instructions conditionnelles et boucles",
        "intro": "Simuler un if / elif / else, lire un range, suivre une boucle for, écrire et analyser une boucle while.",
        "duree": 8,
        "parties": _P[3:6],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Conditions composées, listes et erreurs",
        "intro": "Évaluer and, or, not, lire et filtrer une liste, reconnaître les messages d'erreur et les réflexes du chapitre.",
        "duree": 8,
        "parties": _P[6:9],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
