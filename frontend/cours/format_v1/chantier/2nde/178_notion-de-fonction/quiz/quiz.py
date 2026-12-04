# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Notion de fonction » (mathématiques Seconde, notion 178).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (machine d'appel, écran et valeur renvoyée, tests d'une fonction, appels imbriqués,
variables locales, valeurs d'un randint, cases d'un tirage, grille de 50 lancers, programme indenté, tableaux de
valeurs, balayage, accumulateurs, tableaux de verdicts). Vérifications : verif_quiz.py (chaque programme est
exécuté). Parties = sections I à VIII du cours (cours_220.txt) ; 8 parties → quiz _P[0:3], _P[3:5], _P[5:8].
Données et programmes différents du cours, des exercices et de la fiche (relevé dans verif_quiz.py) : p(x) = 5x − 3,
double_moins, tarif_colis, carre_plus et compose, moy(8, 14), randint(2, 5), jeton() avec randint(1, 8),
freq_grand(50) et 18 succès, freq_double (doubles de deux dés), v(x) = x² − 3x, fact(4), x³ − 20 et approche(10),
stats(4) (valeurs 1, 3, 5, 7), freq_un ; épreuve : la location de vélos.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_178", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 178,
    "titre": "Notion de fonction",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : définir, appeler, composer
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Calculer une image",
        "partie": _P[0],
        "enonce": r"""On a défini la fonction suivante. Que renvoie l'appel `p(4)` ?

```python
def p(x):
    return 5 * x - 3
```""",
        "choix": [r"`17`", r"`5`", r"`20`", r"`None`"],
        "bonne": 0,
        "explication": r"""1. **L'appel** : `p(4)` remplace l'argument `x` par $4$ dans le bloc de la fonction (figure).
2. **Le calcul** : la multiplication passe avant la soustraction : $5 \times 4 - 3 = 20 - 3 = 17$.
3. **Le renvoi** : `return` renvoie ce nombre ; `p(4)` vaut $17$, l'image de $4$ par la fonction $x \mapsto 5x - 3$.

::: resultat
`p(4)` renvoie `17`.
:::

::: attention Erreur fréquente
Calculer $5 \times (4 - 3) = 5$ en oubliant les priorités, ou s'arrêter à $5 \times 4 = 20$.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Afficher ou renvoyer",
        "partie": _P[0],
        "enonce": r"""On exécute les instructions suivantes.

```python
def double_moins(x):
    print(2 * x - 1)

r = double_moins(6)
```

Après ces instructions, la variable `r` vaut `11`.""",
        "reponse": False,
        "explication": r"""1. **L'appel** : `double_moins(6)` calcule $2 \times 6 - 1 = 11$ et l'**affiche** à l'écran avec `print` (figure).
2. **Le renvoi** : la fonction ne contient aucun `return` ; elle renvoie la valeur spéciale `None`.
3. **L'affectation** : `r` reçoit ce qui est renvoyé, donc `None` : le nombre $11$ a été affiché, pas renvoyé.

::: resultat
Faux : `11` s'affiche, mais `r` vaut `None`.
:::

::: attention Erreur fréquente
Confondre afficher et renvoyer : pour récupérer la valeur, il faut écrire `return 2 * x - 1`.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Une fonction avec des tests",
        "partie": _P[1],
        "enonce": r"""Un transporteur calcule le prix d'envoi, en euros, d'un colis de masse `m` (en kg) avec la fonction suivante. Que renvoie l'appel `tarif_colis(6)` ?

```python
def tarif_colis(m):
    if m <= 2:
        return 5
    elif m <= 10:
        return 5 + 1.5 * (m - 2)
    else:
        return 20
```""",
        "nature": "nombre",
        "reponses": ["11"],
        "acceptees": ["11"],
        "refusees": ["14", "9", "5", "20"],
        "tolerance": 0,
        "placeholder": "valeur renvoyée",
        "explication": r"""1. **Premier test** : `6 <= 2` est faux ; le premier `return` n'est pas exécuté.
2. **Deuxième test** : `6 <= 10` est vrai : la fonction renvoie $5 + 1{,}5 \times (6 - 2) = 5 + 6 = 11$ (figure).
3. **La fin** : ce `return` arrête la fonction, le `else` n'est pas lu. Python écrit `11.0`, un flottant, à cause de `1.5`.

::: resultat
`tarif_colis(6)` renvoie `11.0`, soit $11$ €.
:::

::: attention Erreur fréquente
Appliquer $1{,}5$ € à toute la masse ($5 + 1{,}5 \times 6 = 14$) : seuls les kilogrammes au-delà de $2$ sont comptés, d'où `m - 2`.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Une fonction qui en appelle une autre",
        "partie": _P[2],
        "enonce": r"""On a défini les deux fonctions suivantes. Associer chaque appel à la valeur qu'il renvoie.

```python
def carre_plus(x):
    return x * x + 1

def compose(x):
    y = carre_plus(x)
    return 2 * y
```""",
        "gauche": [r"`carre_plus(3)`", r"`compose(3)`", r"`carre_plus(compose(1))`", r"`compose(0)`"],
        "droite": [r"`10`", r"`20`", r"`17`", r"`2`"],
        "explication": r"""1. **La première fonction** : `carre_plus(3)` renvoie $3 \times 3 + 1 = 10$.
2. **L'appel imbriqué** : `compose(3)` appelle `carre_plus(3)`, range $10$ dans `y`, puis renvoie $2 \times 10 = 20$ ; de même, `compose(0)` renvoie $2 \times 1 = 2$ (figure).
3. **De l'intérieur vers l'extérieur** : dans `carre_plus(compose(1))`, on calcule d'abord `compose(1)` $= 2 \times 2 = 4$, puis `carre_plus(4)` $= 16 + 1 = 17$.

::: resultat
`carre_plus(3)` : `10` ; `compose(3)` : `20` ; `carre_plus(compose(1))` : `17` ; `compose(0)` : `2`.
:::

::: attention Erreur fréquente
Calculer `carre_plus(compose(1))` dans le mauvais ordre : on évalue toujours d'abord l'appel le plus intérieur.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Variables locales",
        "partie": _P[2],
        "enonce": r"""On exécute le programme suivant.

```python
def moy(a, b):
    m = (a + b) / 2
    return m

m = 5
r = moy(8, 14)
```

Cocher les affirmations vraies.""",
        "choix": [
            r"`r` vaut `11.0`",
            r"`moy(8, 14) + 1` vaut `12.0`",
            r"Après l'appel, `m` vaut `11.0`",
            r"`moy(14, 8)` renvoie la même valeur que `moy(8, 14)`",
            r"Après l'appel, `print(a)` affiche `8`",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Le renvoi** : `moy(8, 14)` calcule $(8 + 14) \div 2 = 11$ et renvoie `11.0`, que l'on peut ranger dans `r` ou réutiliser dans un calcul : `moy(8, 14) + 1` vaut `12.0` (vrai, vrai).
2. **Les variables locales** : le `m` de la fonction et les arguments `a` et `b` n'existent que pendant l'appel ; le `m` du programme garde la valeur $5$, et `print(a)` provoque une `NameError` (faux, faux ; figure).
3. **L'ordre des arguments** : ici $(14 + 8) \div 2 = (8 + 14) \div 2$ ; la moyenne ne dépend pas de l'ordre (vrai).

::: resultat
Vraies : `r` vaut `11.0` ; `moy(8, 14) + 1` vaut `12.0` ; `moy(14, 8)` renvoie la même valeur.
:::

::: attention Erreur fréquente
Croire que le `m` de la fonction remplace celui du programme : la variable locale et celle du programme portent le même nom mais sont indépendantes.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : hasard et fréquence
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Les valeurs de randint",
        "partie": _P[3],
        "enonce": r"Après la ligne `from random import randint`, quelles valeurs l'appel `randint(2, 5)` peut-il renvoyer ?",
        "choix": [
            r"$2$, $3$, $4$ ou $5$",
            r"$2$, $3$ ou $4$",
            r"$3$ ou $4$",
            r"N'importe quel nombre décimal entre $2$ et $5$",
        ],
        "bonne": 0,
        "explication": r"""1. **La règle** : `randint(a, b)` renvoie un **entier** au hasard entre `a` et `b`, **bornes incluses**.
2. **Les valeurs** : de $2$ à $5$, soit $2$, $3$, $4$, $5$ : quatre valeurs, chacune avec la probabilité $\dfrac{1}{4}$ (figure).
3. **Les pièges** : `randint` ne renvoie jamais de décimal (c'est `random()` qui renvoie un décimal de ${[0\,;1[}$), et la borne $5$ est possible, contrairement à `range(2, 5)`.

::: resultat
`randint(2, 5)` renvoie $2$, $3$, $4$ ou $5$.
:::

::: attention Erreur fréquente
Exclure la borne $5$ comme dans un `range` : avec `randint`, les deux bornes sont incluses.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Simuler un tirage",
        "partie": _P[3],
        "enonce": r"""On a défini la fonction suivante (après `from random import randint`).

```python
def jeton():
    if randint(1, 8) <= 3:
        return "gagné"
    return "perdu"
```

L'appel `jeton()` renvoie `"gagné"` avec la probabilité $\dfrac{3}{8}$.""",
        "reponse": True,
        "explication": r"""1. **Les tirages possibles** : `randint(1, 8)` renvoie un entier de $1$ à $8$, les huit valeurs étant équiprobables.
2. **Les cas favorables** : le test `<= 3` est vrai pour $1$, $2$ et $3$, soit $3$ valeurs sur $8$ (figure).
3. **La probabilité** : la fonction renvoie `"gagné"` avec la probabilité $\dfrac{3}{8} = 0{,}375$, et `"perdu"` avec la probabilité $\dfrac{5}{8}$.

::: resultat
Vrai : `jeton()` renvoie `"gagné"` avec la probabilité $\dfrac{3}{8}$.
:::

::: attention Erreur fréquente
Croire que la borne $8$ est exclue et compter $3$ cas sur $7$ : `randint(1, 8)` donne huit valeurs, et le test en retient trois.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Calculer une fréquence",
        "partie": _P[4],
        "enonce": r"""On a défini la fonction suivante.

```python
def freq_grand(n):
    k = 0
    for i in range(n):
        if randint(1, 6) >= 5:
            k = k + 1
    return k / n
```

Lors d'un appel `freq_grand(50)`, le dé simulé a donné $18$ fois un résultat supérieur ou égal à $5$. Quelle valeur cet appel renvoie-t-il ?""",
        "nature": "nombre",
        "reponses": ["0,36"],
        "acceptees": ["0,36", "18/50", "9/25"],
        "refusees": ["18", "36", "0,18", "0,33"],
        "tolerance": 0,
        "placeholder": "valeur renvoyée",
        "explication": r"""1. **Le compteur** : `k` part de $0$ et augmente de $1$ à chaque lancer qui donne $5$ ou $6$ : à la fin, `k` vaut $18$ (figure).
2. **Le nombre de tours** : `range(50)` fait $50$ tours, donc `n` vaut $50$.
3. **La fréquence** : la fonction renvoie `k / n`, soit $\dfrac{18}{50} = 0{,}36$.

::: resultat
L'appel renvoie `0.36`.
:::

::: attention Erreur fréquente
Répondre $18$, le nombre de succès, ou $0{,}33$, la probabilité $\dfrac{2}{6}$ : la fonction renvoie la **fréquence observée** `k / n`.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Écrire une fonction de fréquence",
        "partie": _P[4],
        "enonce": r"On veut compléter la ligne `def freq_double(n):` pour obtenir une fonction qui renvoie la fréquence des doubles (deux dés qui donnent le même nombre) sur `n` lancers simulés. Remettre les instructions dans l'ordre.",
        "etapes": [
            r"`k = 0` (indenté une fois)",
            r"`for i in range(n):` (indenté une fois)",
            r"`d1 = randint(1, 6)` puis `d2 = randint(1, 6)` (indentés deux fois)",
            r"`if d1 == d2:` (indenté deux fois) puis `k = k + 1` (indenté trois fois)",
            r"`return k / n` (indenté une fois, après la boucle)",
        ],
        "explication": r"""1. **Initialiser avant la boucle** : le compteur `k = 0` vient juste après la ligne `def`, avant le `for`.
2. **Répéter et tester** : `for i in range(n):` répète `n` fois le lancer des deux dés ; dans la boucle, on tire `d1` et `d2`, puis le test `if d1 == d2:` déclenche `k = k + 1` (figure).
3. **Renvoyer après la boucle** : `return k / n`, aligné sur le `for`, n'est exécuté qu'une fois les `n` lancers faits. Pour `n` grand, la fréquence est proche de $\dfrac{6}{36} = \dfrac{1}{6}$.

::: resultat
Ordre : `k = 0` ; `for i in range(n):` ; tirer `d1` et `d2` ; `if d1 == d2:` puis `k = k + 1` ; `return k / n`.
:::

::: attention Erreur fréquente
Indenter `return k / n` sous le `for` : la fonction s'arrête alors au premier tour et renvoie $0$ ou $\dfrac{1}{n}$.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Analyser une simulation",
        "partie": _P[4],
        "enonce": r"""On reprend la fonction de la question précédente.

```python
def freq_double(n):
    k = 0
    for i in range(n):
        d1 = randint(1, 6)
        d2 = randint(1, 6)
        if d1 == d2:
            k = k + 1
    return k / n
```

Cocher les affirmations vraies.""",
        "choix": [
            r"Deux appels `freq_double(1000)` renvoient en général deux valeurs différentes",
            r"`freq_double(6000)` renvoie toujours exactement $\dfrac{1}{6}$",
            r"Pour `n` grand, la valeur renvoyée est en général proche de $\dfrac{1}{6} \approx 0{,}167$",
            r"Si l'on déplace `k = 0` au début du corps de la boucle, la fonction ne peut plus renvoyer que $0$ ou $\dfrac{1}{n}$",
            r"La fonction peut renvoyer une valeur strictement supérieure à $1$",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Fluctuation** : chaque appel simule de nouveaux lancers ; deux appels donnent en général deux fréquences différentes (vrai), et même pour $6\,000$ lancers la fréquence n'est pas exactement $\dfrac{1}{6}$ (faux).
2. **Probabilité** : sur les $36$ couples équiprobables $(d_1\,;d_2)$, $6$ sont des doubles : $p = \dfrac{6}{36} = \dfrac{1}{6}$ ; pour `n` grand, la fréquence en est en général proche (vrai ; figure).
3. **Le compteur** : remis à $0$ à chaque tour, `k` vaut $0$ ou $1$ à la fin, d'où $0$ ou $\dfrac{1}{n}$ (vrai) ; comme `k` ne dépasse jamais `n`, `k / n` $\le 1$ (faux).

::: resultat
Vraies : deux appels diffèrent en général ; la fréquence est proche de $\dfrac{1}{6}$ pour `n` grand ; avec `k = 0` dans la boucle, on n'obtient que $0$ ou $\dfrac{1}{n}$.
:::

::: attention Erreur fréquente
Attendre d'une simulation la probabilité exacte : la fréquence s'en approche quand `n` grandit, sans lui être égale.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : valeurs, balayage, accumulateurs, erreurs
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Un tableau de valeurs",
        "partie": _P[5],
        "enonce": r"""Quelle est la dernière ligne affichée par le programme suivant ?

```python
def v(x):
    return x * x - 3 * x

for x in range(0, 4):
    print(x, v(x))
```""",
        "choix": [r"`3 0`", r"`4 4`", r"`2 -2`", r"`0 0`"],
        "bonne": 0,
        "explication": r"""1. **Les valeurs de `x`** : `range(0, 4)` donne $0$, $1$, $2$, $3$ ; la borne $4$ est exclue.
2. **Les images** : $v(0) = 0$, $v(1) = 1 - 3 = -2$, $v(2) = 4 - 6 = -2$, $v(3) = 9 - 9 = 0$ (figure).
3. **L'affichage** : chaque tour affiche `x` puis `v(x)` ; le dernier tour, avec `x = 3`, affiche `3 0`.

::: resultat
La dernière ligne affichée est `3 0`.
:::

::: attention Erreur fréquente
Faire un tour de trop avec `x = 4` (ligne `4 4`) : `range(0, 4)` s'arrête à $3$.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Un return mal placé",
        "partie": _P[7],
        "enonce": r"""On a défini la fonction suivante.

```python
def fact(n):
    p = 1
    for i in range(1, n + 1):
        p = p * i
        return p
```

L'appel `fact(4)` renvoie $24$.""",
        "reponse": False,
        "explication": r"""1. **Le premier tour** : `i` vaut $1$ et `p` devient $1 \times 1 = 1$.
2. **Le `return` dans la boucle** : il est indenté sous le `for`, donc exécuté dès le premier tour ; la fonction s'arrête et renvoie $1$ (figure).
3. **La correction** : placé après la boucle (aligné sur le `for`), le `return` renverrait $1 \times 2 \times 3 \times 4 = 24$.

::: resultat
Faux : `fact(4)` renvoie `1`.
:::

::: attention Erreur fréquente
Lire le programme « comme il devrait être » : c'est l'indentation qui décide de ce qui est dans la boucle, et un `return` arrête tout.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Encadrer par balayage",
        "partie": _P[5],
        "enonce": r"""Que renvoie l'appel `approche(10)` ?

```python
def q(x):
    return x ** 3 - 20

def approche(n):
    k = 0
    while q((k + 1) / n) < 0:
        k = k + 1
    return k / n
```""",
        "nature": "nombre",
        "reponses": ["2,7"],
        "acceptees": ["2,7"],
        "refusees": ["2,8", "27", "3", "2,71"],
        "tolerance": 0,
        "placeholder": "valeur renvoyée",
        "explication": r"""1. **Le principe** : `k` augmente tant que $q$ est négative au point suivant $\dfrac{k + 1}{10}$ ; on avance par pas de $0{,}1$ (figure).
2. **Les signes** : $2{,}7^3 = 19{,}683$, donc $q(2{,}7) \lt 0$ ; $2{,}8^3 = 21{,}952$, donc $q(2{,}8) \gt 0$ : la boucle s'arrête quand `k` vaut $27$.
3. **Le résultat** : la fonction renvoie $\dfrac{27}{10} = 2{,}7$ ; la solution de $x^3 = 20$ vérifie $2{,}7 \le x \lt 2{,}8$.

::: resultat
`approche(10)` renvoie `2.7`.
:::

::: attention Erreur fréquente
Répondre $2{,}8$, la première valeur où $q$ est positive : la fonction renvoie la dernière valeur où $q$ est encore négative.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Accumuler sans liste",
        "partie": _P[6],
        "enonce": r"""On appelle `stats(4)`. Associer chaque variable à sa valeur à la fin de l'appel.

```python
def stats(n):
    s = 0
    s2 = 0
    for i in range(n):
        x = 2 * i + 1
        s = s + x
        s2 = s2 + x * x
    m = s / n
    v = s2 / n - m * m
    return m, v
```""",
        "gauche": [r"`s`", r"`s2`", r"`m`", r"`v`"],
        "droite": [r"`16`", r"`84`", r"`4.0`", r"`5.0`"],
        "explication": r"""1. **Les valeurs de `x`** : pour `i` allant de $0$ à $3$, `x = 2 * i + 1` vaut $1$, $3$, $5$, $7$.
2. **Les accumulateurs** : `s` $= 1 + 3 + 5 + 7 = 16$ et `s2` $= 1 + 9 + 25 + 49 = 84$ (figure).
3. **Les formules** : $m = \dfrac{16}{4} = 4$ et $V = \dfrac{84}{4} - 4^2 = 21 - 16 = 5$ ; l'écart type vaut $\sqrt{5} \approx 2{,}24$.

::: resultat
`s` : `16` ; `s2` : `84` ; `m` : `4.0` ; `v` : `5.0`.
:::

::: attention Erreur fréquente
Prendre pour `s2` le carré de la somme ($16^2 = 256$) : on additionne les **carrés** des valeurs, $1^2 + 3^2 + 5^2 + 7^2$.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Repérer les erreurs",
        "partie": _P[7],
        "enonce": r"""Un élève veut obtenir la fréquence des $1$ sur `n` lancers de dé simulés.

```python
from random import randint

def freq_un(n):
    for i in range(n):
        k = 0
        if randint(1, 6) == 1:
            k = k + 1
    print(k / n)
```

Cocher les affirmations vraies.""",
        "choix": [
            r"Le compteur `k` repart à $0$ à chaque tour",
            r"`x = freq_un(100)` range dans `x` la fréquence des $1$",
            r"Il manque la ligne d'import de `randint`",
            r"L'appel `freq_un(100)` affiche `0.0` ou `0.01`",
            r"Pour corriger, on place `k = 0` avant la boucle et on remplace `print(k / n)` par `return k / n`",
        ],
        "bonnes": [0, 3, 4],
        "explication": r"""1. **Le compteur dans la boucle** : `k = 0` est exécuté à chaque tour ; à la fin, `k` vaut $0$ ou $1$ selon le dernier lancer, et l'appel affiche `0.0` ou `0.01` (vrai, vrai ; figure).
2. **`print` au lieu de `return`** : la fréquence est affichée, pas renvoyée ; `x = freq_un(100)` donne à `x` la valeur `None` (faux). L'import est bien présent en première ligne (faux).
3. **La correction** : `k = 0` avant le `for` et `return k / n` après la boucle donnent la fréquence attendue (vrai).

::: resultat
Vraies : `k` repart à $0$ à chaque tour ; l'appel affiche `0.0` ou `0.01` ; la correction proposée.
:::

::: attention Erreur fréquente
Valider une fonction sans l'avoir testée : un seul appel montre ici un résultat impossible pour une fréquence des $1$ sur $100$ lancers.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Définir, appeler et composer des fonctions",
        "intro": "Calculer un appel, distinguer return et print, lire des tests dans une fonction, enchaîner des appels et repérer les variables locales.",
        "duree": 8,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Hasard et fréquence",
        "intro": "Connaître les valeurs de randint, simuler un tirage, calculer et écrire une fréquence, analyser une simulation.",
        "duree": 8,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Tableaux de valeurs, balayage et erreurs",
        "intro": "Lire un tableau de valeurs, encadrer une solution par balayage, suivre des accumulateurs et repérer les erreurs fréquentes.",
        "duree": 8,
        "parties": _P[5:8],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
