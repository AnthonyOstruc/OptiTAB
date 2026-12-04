# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Notion de liste » (mathématiques Première, notion 164).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py (chaque programme des énoncés est EXÉCUTÉ).
Parties = sections I à VII du cours (cours_152.txt).
Données différentes du cours (notes [12, 15, 9, 14, 10], [4, 7, 1, 7, 9], 2u + 1, 0,5u + 2, x² − 2x, dé à 6 faces,
x² en 1, [2] × 3, lettres d'un texte), des exercices (T = [14, 17, …], [3] + 2k, [4, 7, 1, 9], [1, 2] + 5, [3, 8, 5],
multiples de 5, 3n − 1, 3v − 2, 2u − 3, pluies, notes pondérées, lettres, Syracuse, capitaux) et de la fiche :
[8, 3, 8, 5], S = [21, 34, …], V = [6, 2, 9, 4, 7], remove/pop sur [6, 3, 9, 3, 1], w_n = 3n + 1 dès le rang 1 ;
3k pour k de 1 à 4, v/2 + 10 depuis 100, filtre x > 8, indice du minimum, [5, 9, 2, 9, 4] ; L = L.append(3),
−x² + 3x + 2 au pas 0,5, roue à 5 secteurs, sécantes de x³ en 1, L[-1]·k + 1 ; épreuve : rebonds d'une balle
(h₀ = 200 cm, 80 % à chaque rebond).
"""

_CHAPITRE = {
    "notion": 164,
    "titre": "Notion de liste",
    "parties": [
        "Qu’est-ce qu’une liste ?",
        "Éléments et indices",
        "Générer une liste",
        "Parcourir une liste",
        "Les listes en mathématiques",
        "Erreurs fréquentes",
        "Lire un programme qui manipule une liste",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : éléments et indices
    {
        "id": "a1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Longueur d'une liste",
        "partie": _P[0],
        "enonce": r"La liste `[8, 3, 8, 5]` contient $3$ éléments, car la valeur $8$ n'y est comptée qu'une fois.",
        "reponse": False,
        "explication": r"""1. **Définition** : une liste est une suite finie et **ordonnée** de valeurs ; une même valeur peut y figurer plusieurs fois, à des places différentes.
2. **Comptage** : les éléments sont $8$ (indice $0$), $3$ (indice $1$), $8$ (indice $2$) et $5$ (indice $3$) (figure).
3. **Longueur** : `len([8, 3, 8, 5])` renvoie donc $4$.

::: resultat
Faux : la liste contient $4$ éléments ; les deux $8$ comptent chacun.
:::

::: attention Erreur fréquente
Confondre une liste avec un ensemble de valeurs : dans une liste, chaque place compte, même si la valeur se répète. `len` compte les places, pas les valeurs différentes.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "saisie",
        "niveau": "Découverte",
        "theme": "Lire un élément",
        "partie": _P[1],
        "enonce": r"""Les scores d'un joueur sont rangés dans une liste :

```python
S = [21, 34, 18, 27, 40, 25]
```

Que vaut `S[2] + S[-2]` ?""",
        "nature": "nombre",
        "reponses": ["58"],
        "placeholder": "un nombre",
        "acceptees": ["58"],
        "refusees": ["74", "43"],
        "explication": r"""1. **Indices positifs** : le premier élément a l'indice $0$, donc `S[2]` est le **troisième** élément : $18$.
2. **Indices négatifs** : `S[-1]` est le dernier élément et `S[-2]` l'avant-dernier : $40$ (figure).
3. **Somme** : $18 + 40 = 58$.

::: resultat
`S[2] + S[-2]` vaut $58$.
:::

::: attention Erreur fréquente
Compter les indices à partir de $1$ : on prendrait pour `S[2]` le deuxième élément, $34$, et l'on trouverait $34 + 40 = 74$.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Indices positifs et négatifs",
        "partie": _P[1],
        "enonce": r"On considère la liste `V = [6, 2, 9, 4, 7]`. Associer chaque écriture à ce qu'elle donne.",
        "gauche": [r"`V[1]`", r"`V[-1]`", r"`V[len(V) - 2]`", r"`V[5]`"],
        "droite": [r"$2$", r"$7$", r"$4$", r"une erreur `IndexError`"],
        "explication": r"""1. **Indices** : $5$ éléments, donc des indices de $0$ à $4$, ou de $-5$ à $-1$ (figure).
2. **`V[1]` et `V[-1]`** : le deuxième élément, $2$, et le dernier, $7$.
3. **`V[len(V) - 2]`** : `len(V)` vaut $5$, c'est donc `V[3]`, soit $4$ (l'avant-dernier élément, comme `V[-2]`).
4. **`V[5]`** : l'indice $5$ n'existe pas ; le programme s'arrête sur l'erreur `IndexError`.

::: resultat
`V[1]` → $2$ ; `V[-1]` → $7$ ; `V[len(V) - 2]` → $4$ ; `V[5]` → erreur `IndexError`.
:::

::: attention Erreur fréquente
Prendre `V[5]` pour le dernier élément parce que la liste a $5$ éléments : le dernier indice est `len(V) - 1`, c'est-à-dire $4$.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Supprimer un élément",
        "partie": _P[1],
        "enonce": r"""Qu'affiche le programme suivant ?

```python
L = [6, 3, 9, 3, 1]
L.remove(3)
x = L.pop(1)
L[0] = x
print(L)
```""",
        "choix": [r"`[9, 3, 1]`", r"`[3, 9, 1]`", r"`[9, 1]`", r"`[9, 9, 3, 1]`"],
        "bonne": 0,
        "explication": r"""1. **`L.remove(3)`** : supprime la **première** valeur égale à $3$ ; `L` devient `[6, 9, 3, 1]` et les éléments suivants reculent d'un rang (figure).
2. **`x = L.pop(1)`** : supprime l'élément d'**indice** $1$, c'est-à-dire $9$, et le renvoie : `x` vaut $9$ et `L` devient `[6, 3, 1]`.
3. **`L[0] = x`** : remplace le premier élément par $9$ ; `L` vaut `[9, 3, 1]`.

::: resultat
Le programme affiche `[9, 3, 1]`.
:::

::: attention Erreur fréquente
Lire `L.remove(3)` comme « supprimer l'élément d'indice $3$ » : `remove` prend une **valeur**, alors que `pop` et `del` prennent un **indice**. Cette confusion conduit à `[3, 9, 1]`.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Indices et rangs d'une suite",
        "partie": _P[1],
        "enonce": r"""La liste `w` contient, dans l'ordre, les huit premiers termes $w_1$, $w_2$, …, $w_8$ de la suite définie pour $n \geqslant 1$ par $w_n = 3n + 1$ :

```python
w = [4, 7, 10, 13, 16, 19, 22, 25]
```

Cocher les affirmations justes.""",
        "choix": [
            r"`w[0]` est le terme $w_1$",
            r"`w[5]` vaut $19$ : c'est le terme $w_6$",
            r"Pour tout $n$, le terme $w_n$ est `w[n]`",
            r"Le terme $w_8$ s'obtient par `w[-1]`",
            r"`w[8]` vaut $w_8 = 25$",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Décalage** : la suite commence au rang $1$, donc `w[0]` est $w_1$, `w[1]` est $w_2$… et, plus généralement, `w[n - 1]` est $w_n$ (figure). L'affirmation « $w_n$ est `w[n]` » est fausse.
2. **`w[5]`** : c'est $w_6 = 3 \times 6 + 1 = 19$ : juste.
3. **Dernier terme** : `w[-1]` est le dernier élément, $w_8 = 25$ : juste.
4. **`w[8]`** : $8$ éléments, donc des indices de $0$ à $7$ ; `w[8]` provoque une erreur `IndexError`.

::: resultat
Affirmations justes : `w[0]` est $w_1$ ; `w[5]` vaut $19$, c'est $w_6$ ; $w_8$ s'obtient par `w[-1]`.
:::

::: attention Erreur fréquente
Oublier le décalage quand la suite commence au rang $1$ : l'indice est égal au rang seulement si la liste commence par $u_0$.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : générer et parcourir
    {
        "id": "b1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Liste en compréhension",
        "partie": _P[2],
        "enonce": r"La liste `[3 * k for k in range(1, 5)]` vaut `[3, 6, 9, 12]`.",
        "reponse": True,
        "explication": r"""1. **Valeurs de `k`** : `range(1, 5)` donne $1$, $2$, $3$, $4$ ; la borne $5$ est exclue.
2. **Expression** : pour chaque valeur de `k`, on calcule `3 * k` : $3$, $6$, $9$, $12$ (figure).

::: resultat
Vrai : la liste vaut `[3, 6, 9, 12]`.
:::

::: attention Erreur fréquente
Ajouter une valeur pour `k = 5` (`[3, 6, 9, 12, 15]`) ou commencer à `k = 0` (`[0, 3, 6, 9]`) : `range(1, 5)` commence à $1$ et s'arrête à $4$.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Ajouts successifs",
        "partie": _P[2],
        "enonce": r"""Qu'affiche le programme suivant ?

```python
v = [100]
for k in range(4):
    v.append(v[-1] / 2 + 10)
print(v[-1])
```""",
        "nature": "nombre",
        "reponses": ["25"],
        "placeholder": "un nombre",
        "acceptees": ["25", "25.0", "25,0"],
        "refusees": ["30", "22,5", "40"],
        "explication": r"""1. **Départ** : `v = [100]`, la liste contient un seul élément.
2. **Quatre tours** : à chaque tour, on ajoute à la fin `v[-1] / 2 + 10`, calculé à partir du **dernier** élément : $100 \to 60 \to 40 \to 30 \to 25$ (figure).
3. **Longueur** : $1 + 4 = 5$ éléments ; `v[-1]` est le dernier, $25$.

::: resultat
Le programme affiche `25.0`, c'est-à-dire $25$ (la division `/` donne un nombre décimal).
:::

::: attention Erreur fréquente
S'arrêter à $30$ en croyant que la liste finale contient $4$ éléments : partir de `[100]` et faire $4$ ajouts donne $5$ éléments.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Compréhension avec un filtre",
        "partie": _P[2],
        "enonce": r"""On considère la liste `N = [7, 12, 5, 20, 9, 16]`. Que vaut la liste suivante ?

```python
[x - 5 for x in N if x > 8]
```""",
        "choix": [r"`[7, 15, 4, 11]`", r"`[12, 20, 9, 16]`", r"`[2, 7, 0, 15, 4, 11]`", r"`[15, 11]`"],
        "bonne": 0,
        "explication": r"""1. **Filtre** : on ne garde que les éléments `x` de `N` qui vérifient `x > 8` : $12$, $20$, $9$, $16$ ; $7$ et $5$ sont écartés (figure).
2. **Expression** : on calcule `x - 5` pour chacun, dans l'ordre : $7$, $15$, $4$, $11$.

::: resultat
La liste vaut `[7, 15, 4, 11]`.
:::

::: attention Erreur fréquente
Appliquer le filtre au résultat `x - 5` au lieu de l'élément `x` : le test `x > 8` porte sur l'élément de `N`, avant le calcul. Sinon, on obtiendrait `[15, 11]`.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Indice du plus petit élément",
        "partie": _P[3],
        "enonce": r"Remettre dans l'ordre les lignes du programme qui affiche l'indice du plus petit élément d'une liste `L` non vide, puis cet élément.",
        "etapes": [
            r"`imin = 0`",
            r"`for i in range(len(L)):`",
            r"`if L[i] < L[imin]:`",
            r"`imin = i`",
            r"`print(imin, L[imin])`",
        ],
        "explication": r"""1. **Initialisation** : avant la boucle, on suppose que le plus petit élément est le premier : `imin = 0`.
2. **Parcours par les indices** : la position compte, d'où `for i in range(len(L)):`.
3. **Comparaison** : si `L[i] < L[imin]`, on a trouvé plus petit, donc `imin = i`.
4. **Affichage** : après la boucle (sans retrait), `print(imin, L[imin])`.

```python
imin = 0
for i in range(len(L)):
    if L[i] < L[imin]:
        imin = i
print(imin, L[imin])
```

Avec `L = [7, 4, 9, 2, 5]`, `imin` vaut successivement $0$, $1$, $1$, $3$, $3$ : le programme affiche `3 2` (figure).

::: resultat
Ordre : `imin = 0` ; `for i in range(len(L)):` ; `if L[i] < L[imin]:` ; `imin = i` ; `print(imin, L[imin])`.
:::

::: attention Erreur fréquente
Placer `imin = 0` dans la boucle : `imin` serait remis à $0$ à chaque tour. De même, un `print` placé dans la boucle afficherait un résultat à chaque tour au lieu du résultat final.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Deux parcours",
        "partie": _P[3],
        "enonce": r"On considère la liste `L = [5, 9, 2, 9, 4]`. Cocher les affirmations justes.",
        "choix": [
            r"Avec `for x in L:`, la variable `x` prend successivement les valeurs $5$, $9$, $2$, $9$, $4$",
            r"Avec `for i in range(len(L)):`, la variable `i` prend les valeurs de $0$ à $5$",
            r"Le programme du plus grand élément (test `L[i] > L[imax]`) trouve l'indice $1$",
            r"`sum(L) / len(L)` vaut $5{,}8$",
            r"Pour compter les éléments égaux à $9$, un parcours par les indices est obligatoire",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Parcours par les éléments** : `x` prend les valeurs de `L`, dans l'ordre : juste.
2. **Parcours par les indices** : `len(L)` vaut $5$ et `range(5)` donne $0$ à $4$ : faux.
3. **Plus grand élément** : le maximum $9$ est aux indices $1$ et $3$ ; avec le test strict `>`, `imax` passe à $1$, puis ne change plus au second $9$ : juste (figure).
4. **Moyenne** : $\dfrac{5 + 9 + 2 + 9 + 4}{5} = \dfrac{29}{5} = 5{,}8$ : juste.
5. **Compter** : seules les valeurs comptent, `for x in L:` suffit : faux.

::: resultat
Affirmations justes : `x` prend les valeurs $5$, $9$, $2$, $9$, $4$ ; l'indice trouvé pour le plus grand élément est $1$ ; la moyenne vaut $5{,}8$.
:::

::: attention Erreur fréquente
Croire que `range(len(L))` va jusqu'à `len(L)` : la borne est exclue, le dernier indice est `len(L) - 1`.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : mathématiques, erreurs, lecture
    {
        "id": "c1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "append ne renvoie rien",
        "partie": _P[5],
        "enonce": r"""Après les instructions suivantes, la variable `L` contient la liste `[1, 2, 3]`.

```python
L = [1, 2]
L = L.append(3)
```""",
        "reponse": False,
        "explication": r"""1. **Effet de `append`** : `L.append(3)` ajoute bien $3$ à la fin de la liste, qui devient `[1, 2, 3]`.
2. **Valeur renvoyée** : `append` modifie la liste mais ne **renvoie rien** : l'expression `L.append(3)` vaut `None` (figure).
3. **Affectation** : `L = …` range ce `None` dans `L` ; la liste est perdue.

::: resultat
Faux : `L` vaut `None`. Il fallait écrire `L.append(3)` seul sur sa ligne.
:::

::: attention Erreur fréquente
Écrire `L = L.append(x)` par analogie avec `s = s + x` : un accumulateur numérique se réaffecte, alors qu'une liste se modifie par `append`, sans affectation.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Tableau de valeurs",
        "partie": _P[4],
        "enonce": r"""On tabule la fonction $g(x) = -x^2 + 3x + 2$ avec deux listes.

```python
def g(x):
    return -x**2 + 3*x + 2

X = [-1 + 0.5*k for k in range(7)]
Y = [g(x) for x in X]
```

Que vaut `Y[3]` ?""",
        "nature": "nombre",
        "reponses": ["3,25"],
        "placeholder": "un nombre",
        "acceptees": ["3,25", "3.25"],
        "refusees": ["2", "4", "4,25", "0,5"],
        "explication": r"""1. **Liste des abscisses** : `X[k]` vaut $-1 + 0{,}5k$, donc `X = [-1, -0.5, 0, 0.5, 1, 1.5, 2]` : les abscisses de $-1$ à $2$ avec un pas de $0{,}5$.
2. **Correspondance** : `Y[i]` est l'image de `X[i]` ; or `X[3]` vaut $-1 + 0{,}5 \times 3 = 0{,}5$ (figure).
3. **Calcul** : $g(0{,}5) = -0{,}25 + 1{,}5 + 2 = 3{,}25$.

::: resultat
`Y[3]` vaut $3{,}25$ : c'est l'image de $0{,}5$.
:::

::: attention Erreur fréquente
Confondre l'indice et l'abscisse : `Y[3]` n'est pas $g(3)$ (qui vaut $2$), c'est l'image de l'abscisse rangée à l'indice $3$, c'est-à-dire $0{,}5$.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Effectifs d'une simulation",
        "partie": _P[4],
        "enonce": r"""Une roue est partagée en $5$ secteurs identiques, numérotés de $1$ à $5$ (figure). On simule $300$ lancers :

```python
from random import randint
R = []
for k in range(300):
    R.append(randint(1, 5))
E = [0, 0, 0, 0, 0]
for x in R:
    E[x - 1] = E[x - 1] + 1
```

À une exécution, on obtient `E = [58, 63, 61, 52, 66]`. Que représente `E[2] / len(R)` ?""",
        "figure": "c3_enonce",
        "choix": [
            r"la fréquence du secteur $3$, environ $0{,}203$",
            r"la fréquence du secteur $2$, soit $0{,}21$",
            r"l'effectif du secteur $3$, soit $61$",
            r"la fréquence du troisième lancer",
        ],
        "bonne": 0,
        "explication": r"""1. **Liste `R`** : elle contient les $300$ résultats, donc `len(R)` vaut $300$.
2. **Liste `E`** : le secteur `x` est compté à l'indice `x - 1` ; `E[2]` est donc l'effectif du secteur $3$ : $61$ (figure).
3. **Fréquence** : effectif divisé par le nombre de lancers : $\dfrac{61}{300} \approx 0{,}203$, proche de $\dfrac{1}{5} = 0{,}2$.

::: resultat
`E[2] / len(R)` est la fréquence du secteur $3$ : environ $0{,}203$.
:::

::: attention Erreur fréquente
Lire `E[2]` comme l'effectif du secteur $2$ : avec `E[x - 1]`, l'indice est décalé d'un rang ; le secteur $2$ est compté à l'indice $1$.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Approfondissement",
        "theme": "Coefficients directeurs des sécantes",
        "partie": _P[4],
        "enonce": r"""Soit $f(x) = x^3$, $A$ le point de sa courbe d'abscisse $1$ et $M$ celui d'abscisse $1 + h$. On calcule :

```python
def taux(h):
    return ((1 + h)**3 - 1) / h

H = [1, 0.5, 0.1, 0.01]
P = [taux(h) for h in H]
```

Associer chaque valeur de `h` au coefficient directeur de la sécante $(AM)$.""",
        "gauche": [r"`h = 1`", r"`h = 0.5`", r"`h = 0.1`", r"`h = 0.01`"],
        "droite": [r"$7$", r"$4{,}75$", r"environ $3{,}31$", r"environ $3{,}03$"],
        "explication": r"""1. **Développement** : $(1 + h)^3 = 1 + 3h + 3h^2 + h^3$, donc, pour $h \neq 0$, $\dfrac{(1 + h)^3 - 1}{h} = 3 + 3h + h^2$.
2. **Valeurs** : $h = 1$ donne $7$ ; $h = 0{,}5$ donne $3 + 1{,}5 + 0{,}25 = 4{,}75$ ; $h = 0{,}1$ donne $3{,}31$ ; $h = 0{,}01$ donne $3{,}0301$.
3. **Interprétation** : quand $h$ se rapproche de $0$, les coefficients directeurs se rapprochent de $3$ : la sécante $(AM)$ se rapproche de la tangente en $A$, et $f'(1) = 3$ (figure).

::: resultat
`h = 1` → $7$ ; `h = 0.5` → $4{,}75$ ; `h = 0.1` → environ $3{,}31$ ; `h = 0.01` → environ $3{,}03$.
:::

::: attention Erreur fréquente
Calculer $\dfrac{f(1 + h)}{h}$ en oubliant de retrancher $f(1)$ : le coefficient directeur de $(AM)$ est le taux de variation $\dfrac{f(1 + h) - f(1)}{h}$.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Tableau de suivi",
        "partie": _P[6],
        "enonce": r"""On exécute le programme suivant.

```python
L = [1]
for k in range(1, 5):
    L.append(L[-1] * k + 1)
```

Cocher les affirmations justes.""",
        "choix": [
            r"La boucle fait $4$ tours",
            r"À la fin, `len(L)` vaut $4$",
            r"À la fin, `L[3]` vaut $16$",
            r"Au premier tour, `k` vaut $0$",
            r"À la fin, `L[-1]` vaut $65$",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Tours** : `range(1, 5)` donne `k` égal à $1$, $2$, $3$, $4$ : $4$ tours, et au premier tour `k` vaut $1$, pas $0$.
2. **Tableau de suivi** (figure) : pour `k = 1`, on ajoute $1 \times 1 + 1 = 2$ ; pour `k = 2`, $2 \times 2 + 1 = 5$ ; pour `k = 3`, $5 \times 3 + 1 = 16$ ; pour `k = 4`, $16 \times 4 + 1 = 65$.
3. **Liste finale** : `L = [1, 2, 5, 16, 65]`, soit $1 + 4 = 5$ éléments ; `L[3]` vaut $16$ et `L[-1]` vaut $65$.

::: resultat
Affirmations justes : la boucle fait $4$ tours ; `L[3]` vaut $16$ ; `L[-1]` vaut $65$.
:::

::: attention Erreur fréquente
Oublier l'élément de départ : $4$ ajouts à une liste de longueur $1$ donnent une liste de longueur $1 + 4 = 5$.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

import importlib.util as _ilu  # noqa: E402
from pathlib import Path as _Path  # noqa: E402

_spec = _ilu.spec_from_file_location("exercice_164", _Path(__file__).resolve().parent / "exercice.py")
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Éléments et indices",
        "intro": "Longueur d'une liste, indices positifs et négatifs, erreur IndexError, suppression d'éléments, indices et rangs d'une suite.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Générer et parcourir une liste",
        "intro": "Liste en compréhension, ajouts successifs avec append, filtre, indice du plus petit élément, parcours par les éléments ou par les indices.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Les listes en mathématiques",
        "intro": "Le piège de append, tableau de valeurs, effectifs d'une simulation, coefficients directeurs de sécantes, tableau de suivi.",
        "duree": 8,
        "parties": _P[4:7],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
