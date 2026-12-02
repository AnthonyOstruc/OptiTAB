# -*- coding: utf-8 -*-
"""Quiz du chapitre « Notion de liste » (Terminale, notion 99).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py (chaque programme des énoncés est EXÉCUTÉ).
Parties = sections du cours (cours_105.txt) ; autres données que le cours et les exercices.
"""

_CHAPITRE = {
    "notion": 99,
    "titre": "Notion de liste",
    "parties": [
        "Créer et lire une liste",
        "Générer une liste",
        "Ajouter, supprimer, parcourir",
        "Listes et suites",
        "Listes et probabilités",
        "Listes et dénombrement",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : indices et génération
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Indices",
        "partie": "Créer et lire une liste",
        "enonce": r"On exécute `L = [4, 7, 1, 9]`. Que vaut `L[2]` ?",
        "choix": [r"`1`", r"`7`", r"`9`", r"une erreur"],
        "bonne": 0,
        "explication": r"""Les indices commencent à $0$ : `L[0]` vaut `4`, `L[1]` vaut `7`, `L[2]` vaut `1`.

::: resultat
`L[2]` vaut `1` : c'est le **troisième** élément.
:::

::: attention Erreur fréquente
Répondre `7` en comptant à partir de $1$ : l'élément d'indice $2$ est le troisième.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Indice hors de la liste",
        "partie": "Créer et lire une liste",
        "enonce": r"Avec `L = [4, 7, 1, 9]`, l'instruction `print(L[4])` affiche `9`.",
        "reponse": False,
        "explication": r"""La liste a $4$ éléments : ses indices vont de $0$ à $3$. `L[4]` provoque l'erreur `IndexError` (indice hors de la liste).

::: resultat
Faux : le dernier élément est `L[3]`, ou `L[-1]`.
:::

::: attention Erreur fréquente
Écrire `L[len(L)]` pour le dernier élément : c'est `L[len(L) - 1]`.
:::""",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Ajouts successifs",
        "partie": "Générer une liste",
        "enonce": r"""On exécute le programme suivant.

```python
u = [1]
for k in range(4):
    u.append(3 * u[-1] - 1)
```

Que vaut `u[-1]` à la fin ?""",
        "nature": "nombre",
        "reponses": ["41"],
        "placeholder": "un nombre",
        "acceptees": ["41", "3*14-1"],
        "refusees": ["14", "122", "5", "4"],
        "explication": r"""Chaque tour ajoute $3 \times$ (dernier terme) $- 1$ :

$$1 \to 2 \to 5 \to 14 \to 41$$

La boucle fait $4$ tours : `u` vaut `[1, 2, 5, 14, 41]`.

::: resultat
`u[-1]` vaut $41$.
:::

::: attention Erreur fréquente
S'arrêter à $14$ (un tour de moins) : `range(4)` donne $4$ tours, donc $4$ ajouts.
:::""",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Listes en compréhension",
        "partie": "Générer une liste",
        "enonce": r"Associer chaque liste en compréhension à sa valeur.",
        "gauche": [
            r"`[n**2 for n in range(5)]`",
            r"`[2*n + 1 for n in range(5)]`",
            r"`[n for n in range(1, 11) if n % 3 == 0]`",
            r"`[n for n in range(10) if n % 2 == 0 and n % 3 == 0]`",
        ],
        "droite": [r"`[0, 1, 4, 9, 16]`", r"`[1, 3, 5, 7, 9]`", r"`[3, 6, 9]`", r"`[0, 6]`"],
        "explication": r"""- `range(5)` donne $0$, $1$, $2$, $3$, $4$ : carrés $0$, $1$, $4$, $9$, $16$ ; impairs $1$, $3$, $5$, $7$, $9$.
- `range(1, 11)` va de $1$ à $10$ : les multiples de $3$ sont $3$, $6$, $9$.
- `and` : multiples de $2$ **et** de $3$, donc de $6$, entre $0$ et $9$ : $0$ et $6$.

::: resultat
Carrés → `[0, 1, 4, 9, 16]` ; impairs → `[1, 3, 5, 7, 9]` ; multiples de $3$ → `[3, 6, 9]` ; multiples de $6$ → `[0, 6]`.
:::

::: attention Erreur fréquente
Oublier que `range(1, 11)` s'arrête à $10$, ou que `range(10)` commence à $0$ (et $0$ est un multiple de $6$).
:::""",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Bilan sur les listes",
        "partie": "Générer une liste",
        "enonce": r"Cocher les affirmations **vraies** (`E = range(1, 21)`).",
        "choix": [
            r"`[x for x in E if x % 2 == 0 or x % 5 == 0]` contient $12$ éléments.",
            r"`u = u.append(3)` ajoute $3$ à la fin de la liste `u`.",
            r"`L[-1]` est le dernier élément de `L`.",
            r"`len([k for k in range(3, 10)])` vaut $7$.",
            r"`range(5)` contient le nombre $5$.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""- `or` donne la réunion : $10$ multiples de $2$, $4$ multiples de $5$, dont $2$ communs (les multiples de $10$) : $10 + 4 - 2 = 12$.
- Faux : `append` modifie la liste et ne renvoie rien ; `u = u.append(3)` remplace la liste par `None`.
- Vrai : l'indice $-1$ désigne le dernier élément.
- Vrai : de $3$ à $9$, il y a $7$ entiers.
- Faux : `range(5)` va de $0$ à $4$.

::: resultat
Vraies : la réunion à $12$ éléments, `L[-1]`, et la longueur $7$.
:::""",
    },

    # ================================================================ quiz 2 : modifier, parcourir, suites
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Supprimer une valeur",
        "partie": "Ajouter, supprimer, parcourir",
        "enonce": r"""On exécute le programme suivant.

```python
L = [5, 2, 8, 2]
L.remove(2)
print(L)
```

Qu'affiche-t-il ?""",
        "choix": [r"`[5, 8, 2]`", r"`[5, 2, 2]`", r"`[5, 8]`", r"`[5, 2, 8]`"],
        "bonne": 0,
        "explication": r"""`remove(2)` supprime la **première** valeur égale à $2$, celle d'indice $1$ ; le second $2$ reste.

::: resultat
Le programme affiche `[5, 8, 2]`.
:::

::: attention Erreur fréquente
Confondre avec `L.pop(2)`, qui retire l'élément d'**indice** $2$ (la valeur $8$) et donne `[5, 2, 2]`.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Valeur ou indice",
        "partie": "Ajouter, supprimer, parcourir",
        "enonce": r"Avec `L = [3, 6, 9]`, l'instruction `L.pop(1)` retire la valeur $1$ de la liste.",
        "reponse": False,
        "explication": r"""`pop(1)` retire l'élément d'**indice** $1$, c'est-à-dire la valeur $6$ : `L` devient `[3, 9]`. (La valeur $1$ n'est même pas dans la liste.)

::: resultat
Faux : `pop` travaille sur un indice, `remove` sur une valeur.
:::""",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Parcours par les indices",
        "partie": "Ajouter, supprimer, parcourir",
        "enonce": r"""Qu'affiche le programme suivant ?

```python
L = [4, 1, 7, 3, 5]
s = 0
for i in range(len(L)):
    if L[i] > 3:
        s = s + i
print(s)
```""",
        "nature": "nombre",
        "reponses": ["6"],
        "placeholder": "un nombre",
        "acceptees": ["6", "0+2+4"],
        "refusees": ["16", "3", "20", "10"],
        "explication": r"""On parcourt les **indices** $0$ à $4$ ; on ajoute l'indice `i` quand la valeur `L[i]` dépasse $3$ :

- `L[0] = 4`, `L[2] = 7` et `L[4] = 5` dépassent $3$ ;
- `L[1] = 1` et `L[3] = 3` ne dépassent pas $3$.

$$s = 0 + 2 + 4$$

::: resultat
Le programme affiche $6$.
:::

::: attention Erreur fréquente
Ajouter les valeurs ($4 + 7 + 5 = 16$) au lieu des indices : on ajoute `i`, pas `L[i]`.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Tableau d'exécution",
        "partie": "Listes et suites",
        "enonce": r"""On exécute le programme suivant. Remettre dans l'ordre les états de la liste.

```python
u = [2]
while u[-1] < 50:
    u.append(u[-1]**2 - 1)
print(len(u) - 1)
```""",
        "etapes": [
            r"Au départ, `u = [2]` ; $2 < 50$ : on entre dans la boucle.",
            r"`u = [2, 3]` ; $3 < 50$ : on continue.",
            r"`u = [2, 3, 8]` ; $8 < 50$ : on continue.",
            r"`u = [2, 3, 8, 63]` ; $63 < 50$ est faux : la boucle s'arrête.",
            r"Le programme affiche `3`.",
        ],
        "explication": r"""Méthode du bac : un **tableau d'exécution**, une ligne par tour, avec la liste à la fin du tour. On ajoute $2^2 - 1 = 3$, puis $3^2 - 1 = 8$, puis $8^2 - 1 = 63$.

::: resultat
La boucle s'arrête dès que le dernier terme atteint $50$ ; `len(u) - 1` vaut $3$, le rang de $63$.
:::

::: attention Erreur fréquente
Afficher `len(u)`, soit $4$ : le rang du dernier terme est `len(u) - 1`, car le premier terme a le rang $0$.
:::""",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Seuil",
        "partie": "Listes et suites",
        "enonce": r"""La suite $(u_n)$ est définie par $u_0 = 1$ et $u_{n+1} = 3u_n + 2$. On exécute :

```python
u = [1]
while u[-1] <= 100:
    u.append(3 * u[-1] + 2)
print(len(u) - 1)
```

Cocher les affirmations **vraies**.""",
        "choix": [
            r"À la sortie de la boucle, `u[-1]` est le premier terme strictement supérieur à $100$.",
            r"Le programme affiche `4`.",
            r"À la fin, la liste `u` contient $4$ éléments.",
            r"`u[-2]` est inférieur ou égal à $100$.",
            r"Remplacer `<=` par `<` change l'affichage.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""Les termes sont $1$, $5$, $17$, $53$, $161$ : `u = [1, 5, 17, 53, 161]`.

- La boucle continue tant que le dernier terme est $\le 100$ : elle s'arrête au premier terme $> 100$, $u_4 = 161$.
- `len(u) - 1` vaut $5 - 1 = 4$.
- Faux : la liste a $5$ éléments, $u_0$ à $u_4$.
- Vrai : $u_3 = 53 \le 100$.
- Faux : aucun terme n'est égal à $100$, les deux tests donnent la même sortie.

::: resultat
Vraies : `u[-1]` premier terme $> 100$, l'affichage `4`, et `u[-2]` $\le 100$.
:::

::: attention Erreur fréquente
Confondre le nombre d'éléments ($5$) et le rang du dernier terme ($4$).
:::""",
        "figure_corrige": "b5_corrige",
    },

    # ================================================================ quiz 3 : simulation et dénombrement
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Fréquence",
        "partie": "Listes et probabilités",
        "enonce": r"La liste `R` contient les résultats de $1\,000$ lancers simulés d'un dé. Quelle instruction donne la **fréquence** du $6$ ?",
        "choix": [r"`R.count(6) / 1000`", r"`R.count(6)`", r"`R[6] / 1000`", r"`len(R) / 6`"],
        "bonne": 0,
        "explication": r"""`R.count(6)` est l'**effectif** du $6$ ; la fréquence est l'effectif divisé par le nombre de lancers.

::: resultat
`R.count(6) / 1000` (ou `R.count(6) / len(R)`).
:::

::: attention Erreur fréquente
Écrire `R[6]` : c'est le résultat du $7^{\text{e}}$ lancer, pas un nombre de $6$.
:::""",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Couples",
        "partie": "Listes et dénombrement",
        "enonce": r"`E` est une liste de $4$ éléments distincts et `C = [[x, y] for x in E for y in E]`. Alors `len(C)` vaut $16$.",
        "reponse": True,
        "explication": r"""Deux `for` imbriqués : pour chacune des $4$ valeurs de `x`, `y` prend les $4$ valeurs. On obtient tous les couples, au nombre de $4^2$.

::: resultat
Vrai : $4 \times 4 = 16$ couples.
:::""",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Parties à deux éléments",
        "partie": "Listes et dénombrement",
        "enonce": r"""On exécute le programme suivant (le tableau aide à compter).

```python
E = [1, 2, 3, 4, 5, 6]
P = [[x, y] for x in E for y in E if x < y]
```

Combien d'éléments contient `P` ?""",
        "figure": "c3_enonce",
        "nature": "nombre",
        "reponses": ["15"],
        "placeholder": "un nombre",
        "acceptees": ["15", "6*5/2", "30/2"],
        "refusees": ["30", "36", "21", "6"],
        "explication": r"""La condition `x < y` garde les couples au-dessus de la diagonale : chaque partie $\{x, y\}$ n'est écrite qu'une fois.

$$5 + 4 + 3 + 2 + 1 = 15 = \binom{6}{2}$$

::: resultat
`P` contient $15$ éléments.
:::

::: attention Erreur fréquente
Répondre $30$ : c'est le nombre de couples **distincts** (`x != y`), où $[1, 2]$ et $[2, 1]$ sont comptés tous les deux.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Lire une simulation",
        "partie": "Listes et probabilités",
        "enonce": r"La liste `R` contient des valeurs simulées d'une variable aléatoire $X$. Associer chaque instruction à ce qu'elle donne.",
        "gauche": [r"`len(R)`", r"`R.count(2)`", r"`R.count(2) / len(R)`", r"`sum(R) / len(R)`"],
        "droite": [
            r"le nombre de simulations",
            r"l'effectif de la valeur $2$",
            r"la fréquence de la valeur $2$",
            r"la moyenne des valeurs simulées",
        ],
        "explication": r"""- `len` compte les éléments : le nombre de simulations.
- `count(2)` compte les éléments égaux à $2$ : un effectif.
- Effectif divisé par le nombre de simulations : une fréquence.
- Somme divisée par le nombre de valeurs : la moyenne, proche de $E(X)$ pour un grand échantillon.

::: resultat
Nombre de simulations ; effectif ; fréquence ; moyenne.
:::

::: attention Erreur fréquente
Confondre effectif (`count`) et fréquence (`count` divisé par `len`).
:::""",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Simulation et dénombrement",
        "partie": "Listes et probabilités",
        "enonce": r"""Le programme suivant simule $10\,000$ fois une variable $X$ qui suit la loi $\mathcal{B}(4\,;0{,}5)$.

```python
from random import random, seed

seed(2026)
R = []
for i in range(10000):
    x = 0
    for k in range(4):
        if random() < 0.5:
            x = x + 1
    R.append(x)
```

Cocher les affirmations **vraies**.""",
        "choix": [
            r"`R.count(2) / 10000` est proche de $P(X = 2) = 0{,}375$.",
            r"Relancer le programme donne une autre liste `R`, à cause du hasard.",
            r"Pour une liste `E` de $n$ éléments distincts, `[[x, y] for x in E for y in E if x != y]` contient $n(n - 1)$ couples.",
            r"La moyenne `sum(R) / 10000` est exactement égale à l'espérance $E(X) = 2$.",
            r"`len([x for x in R if x >= 3]) / 10000` est la fréquence de l'événement $X \ge 3$.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""- $P(X = 2) = \binom{4}{2} \times 0{,}5^4 = \frac{6}{16} = 0{,}375$ : la fréquence observée en est proche (loi des grands nombres).
- Faux : `seed(2026)` fixe la graine, le programme redonne **la même** liste.
- Vrai : $n$ choix pour `x`, puis $n - 1$ pour `y`.
- Faux : la moyenne observée est **proche** de $2$, pas exactement égale.
- Vrai : on garde les simulations où $X \ge 3$ et on divise leur nombre par $10\,000$.

::: resultat
Vraies : la fréquence proche de $0{,}375$, les $n(n - 1)$ couples distincts, et la fréquence de $X \ge 3$.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

# Quiz 4 « Épreuve de synthèse » (consigne du 2026-12-02) : fichier exercice.py, dans le même dossier
import importlib.util as _ilu
from pathlib import Path as _Path
_spec = _ilu.spec_from_file_location("exercice99", _Path(__file__).with_name("exercice.py"))
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Indices et listes en compréhension",
        "intro": "Lire un élément, générer une liste par ajouts ou en compréhension.",
        "duree": 6,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Modifier, parcourir, chercher un seuil",
        "intro": "remove et pop, parcours par les indices, tableau d'exécution et seuil.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Simulation et dénombrement",
        "intro": "Effectifs et fréquences, couples et parties à deux éléments.",
        "duree": 7,
        "parties": _P[4:6],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
