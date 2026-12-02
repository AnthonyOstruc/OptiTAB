# -*- coding: utf-8 -*-
"""Quiz du chapitre « Algorithmes du programme de Terminale » (notion 100).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py (chaque programme des énoncés est EXÉCUTÉ).
Parties = sections du cours (cours_104.txt) ; autres données que le cours et les exercices.
"""

_CHAPITRE = {
    "notion": 100,
    "titre": "Algorithmes du programme de Terminale",
    "parties": [
        "Suites : terme, somme et seuil",
        "Dichotomie et méthode de Newton",
        "Méthode des rectangles",
        "Seuils avec exp et ln",
        "Simuler en probabilités",
        "Dénombrement : triangle de Pascal",
    ],
}
_P = _CHAPITRE["parties"]

_PROG_SUITE = r"""```python
def terme(n):
    u = 2
    for k in range(n):
        u = 0.5 * u + 3
    return u

def seuil(A):
    n = 0
    u = 2
    while u <= A:
        u = 0.5 * u + 3
        n = n + 1
    return n
```"""

_LISTE = [
    # ================================================================ quiz 1 : suites et seuils
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Terme de rang n",
        "partie": "Suites : terme, somme et seuil",
        "enonce": r"""La suite $(u_n)$ est définie par $u_0 = 2$ et $u_{n+1} = 0{,}5\,u_n + 3$. On considère les fonctions :

""" + _PROG_SUITE + r"""

Que renvoie `terme(2)` ?""",
        "choix": [r"`5.0`", r"`4.0`", r"`5.5`", r"`2`"],
        "bonne": 0,
        "explication": r"""La boucle fait $2$ tours : $u_1 = 0{,}5 \times 2 + 3 = 4$, puis $u_2 = 0{,}5 \times 4 + 3 = 5$.

::: resultat
`terme(2)` renvoie `5.0`, c'est-à-dire $u_2 = 5$.
:::

::: attention Erreur fréquente
Faire un tour de trop ($5{,}5 = u_3$) ou de moins ($4 = u_1$) : `range(n)` donne exactement $n$ tours, de $u_0$ à $u_n$.
:::""",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Somme de termes",
        "partie": "Suites : terme, somme et seuil",
        "enonce": r"Pour calculer la somme $u_0 + u_1 + \dots + u_n$ avec une boucle `for`, il faut exactement $n$ tours de boucle.",
        "reponse": False,
        "explication": r"""La somme $u_0 + \dots + u_n$ compte $n + 1$ termes : il faut `range(n + 1)`, soit $n + 1$ tours (un ajout par terme).

::: resultat
Faux : $n + 1$ tours.
:::

::: attention Erreur fréquente
Oublier le terme $u_0$ : de $0$ à $n$, il y a $n + 1$ entiers.
:::""",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Algorithme de seuil",
        "partie": "Suites : terme, somme et seuil",
        "enonce": r"""Avec les mêmes fonctions :

""" + _PROG_SUITE + r"""

Que renvoie `seuil(5.9)` ?""",
        "nature": "nombre",
        "reponses": ["6"],
        "placeholder": "un nombre",
        "acceptees": ["6"],
        "refusees": ["5", "7", "5,9375", "5,875"],
        "explication": r"""Tableau d'exécution : les termes sont $2$ ; $4$ ; $5$ ; $5{,}5$ ; $5{,}75$ ; $5{,}875$ ; $5{,}937\,5$. Le test `u <= 5.9` devient faux pour la première fois quand $u = u_6 \approx 5{,}94$.

Par le calcul : $u_n = 6 - 4 \times 0{,}5^n$, et $u_n > 5{,}9 \iff 0{,}5^n < 0{,}025 \iff n > \dfrac{\ln(40)}{\ln(2)} \approx 5{,}32$.

::: resultat
`seuil(5.9)` renvoie $6$.
:::

::: attention Erreur fréquente
Répondre $5$ : $u_5 = 5{,}875 \le 5{,}9$, la boucle continue encore un tour.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Seuils par le logarithme",
        "partie": "Seuils avec exp et ln",
        "enonce": r"Associer chaque inéquation au plus petit entier qui la vérifie.",
        "gauche": [r"$1{,}05^n > 2$", r"$0{,}9^n < 0{,}5$", r"$e^{0{,}3t} > 10$", r"$e^{-0{,}5t} < 0{,}01$"],
        "droite": [r"$n = 15$", r"$n = 7$", r"$t = 8$", r"$t = 10$"],
        "explication": r"""On applique $\ln$, fonction croissante, puis on divise (le sens change si l'on divise par un nombre négatif) :

- $n > \dfrac{\ln(2)}{\ln(1{,}05)} \approx 14{,}2$ ;
- $n > \dfrac{\ln(0{,}5)}{\ln(0{,}9)} \approx 6{,}58$ (division par $\ln(0{,}9) < 0$) ;
- $t > \dfrac{\ln(10)}{0{,}3} \approx 7{,}68$ ;
- $t > \dfrac{\ln(100)}{0{,}5} \approx 9{,}21$ (division par $-0{,}5$).

::: resultat
$15$ ; $7$ ; $8$ ; $10$ : le premier entier **strictement supérieur** à la valeur trouvée.
:::

::: attention Erreur fréquente
Garder le sens de l'inégalité en divisant par $\ln(0{,}9)$ ou par $-0{,}5$, qui sont négatifs.
:::""",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Seuil avec l'exponentielle",
        "partie": "Seuils avec exp et ln",
        "enonce": r"""On considère le programme :

```python
from math import exp

t = 0
while 50 * exp(-0.2*t) >= 5:
    t = t + 1
print(t)
```

Cocher les affirmations **vraies**.""",
        "choix": [
            r"Il affiche le plus petit entier $t$ tel que $50\,e^{-0{,}2t} < 5$.",
            r"Il affiche `12`.",
            r"Pour résoudre l'inéquation par le calcul, on divise par $-0{,}2$ sans changer le sens.",
            r"En remplaçant `exp(-0.2*t)` par `exp(0.2*t)`, la boucle ne s'arrêterait jamais.",
            r"Il affiche la valeur exacte de $5\ln(10)$.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""- La boucle tourne **tant que** $50\,e^{-0{,}2t} \ge 5$ : elle s'arrête au premier $t$ où la condition contraire est vraie.
- $50\,e^{-0{,}2t} < 5 \iff e^{-0{,}2t} < 0{,}1 \iff t > 5\ln(10) \approx 11{,}51$ : le programme affiche $12$.
- Faux : diviser par $-0{,}2 < 0$ **change** le sens.
- Vrai : $50\,e^{0{,}2t} \ge 50 \ge 5$ pour tout $t \ge 0$.
- Faux : il affiche un entier, une valeur approchée par excès.

::: resultat
Vraies : le plus petit entier qui convient, l'affichage `12`, et la boucle infinie avec `exp(0.2*t)`.
:::""",
    },

    # ================================================================ quiz 2 : dichotomie, Newton, rectangles
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Dichotomie",
        "partie": "Dichotomie et méthode de Newton",
        "enonce": r"Dans la méthode de dichotomie sur $[a\,;b]$, avec $m = \dfrac{a + b}{2}$, on remplace $b$ par $m$ lorsque :",
        "choix": [r"$f(a) \times f(m) \le 0$", r"$f(m) > 0$", r"$f(a) \times f(m) > 0$", r"$m > b$"],
        "bonne": 0,
        "explication": r"""Si $f(a)$ et $f(m)$ sont de signes contraires, $f$ change de signe sur $[a\,;m]$ : la solution est dans cette moitié, on garde $[a\,;m]$.

::: resultat
On remplace $b$ par $m$ quand $f(a) \times f(m) \le 0$.
:::

::: attention Erreur fréquente
Tester seulement le signe de $f(m)$ : cela ne marche que si l'on connaît le sens de variation de $f$.
:::""",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Amplitude",
        "partie": "Dichotomie et méthode de Newton",
        "enonce": r"Après $n$ tours de dichotomie à partir de l'intervalle $[0\,;1]$, l'intervalle obtenu a pour amplitude $\dfrac{1}{2^n}$.",
        "reponse": True,
        "explication": r"""Chaque tour garde une moitié de l'intervalle : l'amplitude est divisée par $2$ à chaque tour.

::: resultat
Vrai : $1 \to \frac{1}{2} \to \frac{1}{4} \to \dots \to \frac{1}{2^n}$.
:::""",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Méthode de Newton",
        "partie": "Dichotomie et méthode de Newton",
        "enonce": r"On applique la méthode de Newton à $f(x) = x^2 - 3$, en partant de $x_0 = 3$ : $x_{n+1} = x_n - \dfrac{f(x_n)}{f'(x_n)}$. Calculer $x_2$.",
        "nature": "nombre",
        "reponses": ["7/4"],
        "placeholder": "un nombre",
        "acceptees": ["1,75", "7/4", "2-1/4"],
        "refusees": ["2", "1,732", "1,5", "2,25"],
        "explication": r"""$f'(x) = 2x$.

- $x_1 = 3 - \dfrac{9 - 3}{6} = 3 - 1 = 2$ ;
- $x_2 = 2 - \dfrac{4 - 3}{4} = 2 - 0{,}25$.

::: resultat
$x_2 = 1{,}75$, déjà proche de $\sqrt{3} \approx 1{,}732$.
:::

::: attention Erreur fréquente
Oublier de diviser par $f'(x_n)$ : $x_1 = 3 - 6$ n'a pas de sens ici.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Rectangles à gauche",
        "partie": "Méthode des rectangles",
        "enonce": r"On approche $\displaystyle\int_0^2 (x^2 + 1)\,\mathrm{d}x$ par $4$ rectangles à gauche. Remettre le calcul dans l'ordre.",
        "etapes": [
            r"Largeur : $h = \dfrac{2 - 0}{4} = 0{,}5$.",
            r"Abscisses à gauche : $0$ ; $0{,}5$ ; $1$ ; $1{,}5$.",
            r"Hauteurs : $1$ ; $1{,}25$ ; $2$ ; $3{,}25$, de somme $7{,}5$.",
            r"Valeur approchée : $S = 0{,}5 \times 7{,}5 = 3{,}75$.",
        ],
        "explication": r"""Méthode : largeur $h = \dfrac{b - a}{n}$, puis les $n$ abscisses de gauche $a$, $a + h$, …, $a + (n - 1)h$, puis $S = h \times$ (somme des hauteurs).

::: resultat
$S = 3{,}75$ ; la valeur exacte est $\frac{14}{3} \approx 4{,}67$ : $f$ est croissante, les rectangles à gauche sont **sous** la courbe.
:::

::: attention Erreur fréquente
Prendre l'abscisse $2$ pour un rectangle à gauche : les abscisses de gauche s'arrêtent à $b - h = 1{,}5$.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Programme des rectangles",
        "partie": "Méthode des rectangles",
        "enonce": r"""On considère le programme :

```python
def f(x):
    return x**2

def gauche(a, b, n):
    h = (b - a) / n
    S = 0
    for k in range(n):
        S = S + h * f(a + k*h)
    return S
```

Cocher les affirmations **vraies**.""",
        "choix": [
            r"`gauche(1, 3, 4)` renvoie `6.75`.",
            r"$f$ étant croissante sur $[1\,;3]$, `gauche(1, 3, n)` est une valeur approchée par défaut de $\displaystyle\int_1^3 x^2\,\mathrm{d}x$.",
            r"Pour les rectangles à droite, on remplace `range(n)` par `range(1, n + 1)`.",
            r"`gauche(1, 3, 4)` est supérieur à $\displaystyle\int_1^3 x^2\,\mathrm{d}x = \frac{26}{3}$.",
            r"Doubler $n$ double l'écart entre rectangles à droite et à gauche.",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""- $h = 0{,}5$ ; hauteurs $f(1) = 1$, $f(1{,}5) = 2{,}25$, $f(2) = 4$, $f(2{,}5) = 6{,}25$ ; $S = 0{,}5 \times 13{,}5 = 6{,}75$.
- $f$ croissante : chaque rectangle à gauche est sous la courbe.
- À droite, les hauteurs sont $f(x_1)$, …, $f(x_n)$.
- Faux : $6{,}75 < \frac{26}{3} \approx 8{,}67$.
- Faux : l'écart vaut $h\,\big(f(3) - f(1)\big) = \frac{16}{n}$ ; doubler $n$ le **divise** par $2$.

::: resultat
Vraies : la valeur $6{,}75$, l'approximation par défaut, et `range(1, n + 1)` à droite.
:::""",
    },

    # ================================================================ quiz 3 : probabilités et dénombrement
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Épreuve de Bernoulli",
        "partie": "Simuler en probabilités",
        "enonce": r"`random()` renvoie un nombre au hasard dans $[0\,;1[$. Le test `random() < 0.2` est vrai avec la probabilité :",
        "choix": [r"$0{,}2$", r"$0{,}8$", r"$0{,}5$", r"on ne peut pas savoir"],
        "bonne": 0,
        "explication": r"""Le nombre tiré est uniforme sur $[0\,;1[$ : il tombe dans $[0\,;0{,}2[$, de longueur $0{,}2$, avec la probabilité $0{,}2$.

::: resultat
$0{,}2$ : ce test simule un succès de probabilité $0{,}2$.
:::

::: attention Erreur fréquente
Répondre $0{,}8$ : c'est la probabilité du test contraire, `random() >= 0.2`.
:::""",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Triangle de Pascal",
        "partie": "Dénombrement : triangle de Pascal",
        "enonce": r"Dans le triangle de Pascal, la ligne qui suit `[1, 4, 6, 4, 1]` est `[1, 5, 10, 10, 5, 1]`.",
        "reponse": True,
        "explication": r"""Chaque nombre intérieur est la somme des deux voisins du dessus : $1 + 4 = 5$, $4 + 6 = 10$, $6 + 4 = 10$, $4 + 1 = 5$, et la ligne commence et finit par $1$.

::: resultat
Vrai : ce sont les coefficients $\binom{5}{k}$.
:::""",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Seuil pour une loi binomiale",
        "partie": "Simuler en probabilités",
        "enonce": r"""On considère le programme :

```python
from math import comb

def p_binom(n, p, k):
    return comb(n, k) * p**k * (1 - p)**(n - k)

def seuil_binom(n, p, a):
    k = 0
    s = p_binom(n, p, 0)
    while s < a:
        k = k + 1
        s = s + p_binom(n, p, k)
    return k
```

Que renvoie `seuil_binom(8, 0.5, 0.9)` ?""",
        "nature": "nombre",
        "reponses": ["6"],
        "placeholder": "un nombre",
        "acceptees": ["6"],
        "refusees": ["5", "7", "4", "8"],
        "explication": r"""Pour $X \sim \mathcal{B}(8\,;0{,}5)$, on ajoute les $P(X = k) = \frac{\binom{8}{k}}{256}$ tant que la somme est inférieure à $0{,}9$ :

- $P(X \le 5) = \frac{219}{256} \approx 0{,}855 < 0{,}9$ ;
- $P(X \le 6) = \frac{247}{256} \approx 0{,}965 \ge 0{,}9$.

::: resultat
`seuil_binom(8, 0.5, 0.9)` renvoie $6$ : c'est le plus petit $k$ tel que $P(X \le k) \ge 0{,}9$.
:::

::: attention Erreur fréquente
Répondre $5$ en s'arrêtant au dernier $k$ **sous** le seuil : la boucle fait encore un tour.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Ligne suivante",
        "partie": "Dénombrement : triangle de Pascal",
        "enonce": r"""La fonction suivante calcule la ligne suivante du triangle de Pascal :

```python
def suivante(L):
    M = [1]
    for k in range(len(L) - 1):
        M.append(L[k] + L[k + 1])
    M.append(1)
    return M
```

Associer chaque appel à ce qu'il renvoie.""",
        "gauche": [r"`suivante([1])`", r"`suivante([1, 1])`", r"`suivante([1, 3, 3, 1])`", r"`suivante([1, 5, 10, 10, 5, 1])`"],
        "droite": [r"`[1, 1]`", r"`[1, 2, 1]`", r"`[1, 4, 6, 4, 1]`", r"`[1, 6, 15, 20, 15, 6, 1]`"],
        "explication": r"""La boucle ajoute les sommes de deux voisins ; avec `[1]`, `range(0)` ne fait aucun tour : on obtient `[1, 1]`.

$$1 + 5 = 6, \quad 5 + 10 = 15, \quad 10 + 10 = 20$$

::: resultat
`[1, 1]` ; `[1, 2, 1]` ; `[1, 4, 6, 4, 1]` ; `[1, 6, 15, 20, 15, 6, 1]` : une ligne de longueur $n + 1$ en donne une de longueur $n + 2$.
:::

::: attention Erreur fréquente
Oublier le `1` final ajouté après la boucle.
:::""",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Échantillon et fréquence",
        "partie": "Simuler en probabilités",
        "enonce": r"""On considère le programme :

```python
from random import random, seed

seed(2026)
n = 1000
s = 0
for i in range(n):
    if random() < 0.3:
        s = s + 1
print(s / n)
```

Cocher les affirmations **vraies**.""",
        "choix": [
            r"`s / n` est la fréquence des succès dans un échantillon de taille $1\,000$.",
            r"Le programme affiche exactement `0.3`.",
            r"Avec $n = 100\,000$, la fréquence serait en général plus proche de $0{,}3$.",
            r"Sans `seed(2026)`, deux exécutions donnent en général deux affichages différents.",
            r"`s` suit la loi binomiale $\mathcal{B}(1\,000\,;0{,}7)$.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""- `s` compte les succès, `s / n` est leur fréquence.
- Faux : la fréquence observée **fluctue** autour de $0{,}3$ (ici, le programme affiche `0.286`).
- Vrai : c'est la loi des grands nombres.
- Vrai : la graine fixe la suite des nombres pseudo-aléatoires.
- Faux : chaque tour est un succès avec la probabilité $0{,}3$ : $s$ suit $\mathcal{B}(1\,000\,;0{,}3)$.

::: resultat
Vraies : la fréquence, la loi des grands nombres, et le rôle de la graine.
:::""",
    },
]

# Quiz 4 « Épreuve de synthèse » (consigne du 2026-12-02) : fichier exercice.py, dans le même dossier
import importlib.util as _ilu
from pathlib import Path as _Path
_spec = _ilu.spec_from_file_location("exercice100", _Path(__file__).with_name("exercice.py"))
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Suites et seuils",
        "intro": "Terme, somme, algorithme de seuil, seuils avec l'exponentielle et le logarithme.",
        "duree": 8,
        "parties": [_P[0], _P[3]],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Dichotomie, Newton, rectangles",
        "intro": "Résoudre f(x) = 0 et approcher une intégrale.",
        "duree": 8,
        "parties": [_P[1], _P[2]],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Simulation et triangle de Pascal",
        "intro": "Bernoulli, seuil binomial, échantillons et lignes du triangle de Pascal.",
        "duree": 8,
        "parties": [_P[4], _P[5]],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
