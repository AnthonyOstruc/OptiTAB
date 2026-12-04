# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Algorithmes du programme de Première » (mathématiques Première, notion 163).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py (chaque programme des énoncés est EXÉCUTÉ).
Parties = sections I à VII du cours (cours_151.txt ; la section VIII « Bilan » ne fait que récapituler).
Données différentes du cours (0,5u + 2, 2^k, factorielle 10, 1,5u, x² − 4x + 1, x², √2 par Newton, Euler 0,25,
hexagone, deux dés à 6 faces, urne 3R 2V, jeu de dé à 4 €, quart de disque), des exercices (2u − 3, cube, flash,
impairs, Fibonacci, ville à 3 %, −x² + 6x − 4, parabole y ⩽ x², 0,8u + 3, Euler 0,5, x³ − 2x − 5) et de la
fiche : range(3, 9), choix des boucles, 3u + 2, somme 1 + 4 + … + 31, 0,6u + 4 (limite 10) ; 2x² − 3x − 4,
x² − 7 (√7), x² + 3x en 2, √5 par Newton, Euler au pas 0,2 ; randint(0, 9), carré puis octogone, dés à 4 faces,
quatre zones de Monte-Carlo, bus/vélo ; épreuve : temps de doublement e^t = 2 (Euler 0,1, seuil, balayage, Newton).
"""

_CHAPITRE = {
    "notion": 163,
    "titre": "Algorithmes du programme de Première",
    "parties": [
        "Les outils",
        "Suites numériques",
        "Fonctions : tableau de valeurs et balayage",
        "Dérivation : coefficients directeurs des sécantes",
        "Fonction exponentielle",
        r"Trigonométrie : approximation de $\pi$",
        "Probabilités : simuler une expérience aléatoire",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : outils et suites
    {
        "id": "a1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Bornes de range",
        "partie": _P[0],
        "enonce": r"Dans la boucle `for k in range(3, 9):`, la variable `k` prend la valeur $9$ au dernier tour.",
        "reponse": False,
        "explication": r"""1. **Règle** : `range(a, b)` donne les entiers de $a$ à $b - 1$ : la borne $b$ est exclue.
2. **Valeurs de `k`** : $3$, $4$, $5$, $6$, $7$, $8$, soit $9 - 3 = 6$ tours (figure).

::: resultat
Faux : au dernier tour, `k` vaut $8$.
:::

::: attention Erreur fréquente
Croire que la borne de droite est atteinte : `range(3, 9)` s'arrête à $8$ ; pour aller jusqu'à $9$, il faut écrire `range(3, 10)`.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "associer",
        "niveau": "Découverte",
        "theme": "Choisir sa boucle",
        "partie": _P[0],
        "enonce": r"Associer chaque calcul à la structure de programme qui convient.",
        "gauche": [
            r"Calculer $u_{20}$ pour une suite définie par récurrence",
            r"Trouver le premier rang $n$ tel que $u_n > 1000$ (suite croissante)",
            r"Estimer la fréquence de « pile » sur $500$ lancers simulés",
            r"Calculer le produit $1 \times 2 \times \dots \times 15$",
        ],
        "droite": [
            r"boucle `for` de $20$ tours",
            r"boucle `while u <= 1000:` et un compteur de rangs",
            r"boucle `for` de $500$ tours et un compteur `c`",
            r"`p = 1`, puis `p = p * k`",
        ],
        "explication": r"""1. **Nombre de tours connu** : pour $u_{20}$, on applique $20$ fois la relation de récurrence, d'où une boucle `for` de $20$ tours.
2. **Nombre de tours inconnu** : pour un seuil, on répète **tant que** le seuil n'est pas dépassé : `while u <= 1000:`, en comptant les rangs.
3. **Simulation** : $500$ expériences demandent une boucle `for` de $500$ tours ; un compteur `c` compte les « pile », puis on calcule `c / 500`.
4. **Produit** : un produit s'initialise à $1$ **avant** la boucle, puis on multiplie par `k` à chaque tour.

::: resultat
$u_{20}$ → `for` de $20$ tours ; seuil → `while u <= 1000:` ; fréquence → `for` de $500$ tours et un compteur ; produit → `p = 1` puis `p = p * k`.
:::

::: attention Erreur fréquente
Initialiser un produit à $0$ : le résultat vaudrait toujours $0$. Un produit commence à $1$, une somme et un compteur à $0$.
:::""",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Terme d'une suite",
        "partie": _P[1],
        "enonce": r"""On considère la fonction suivante.

```python
def terme(n):
    u = 1
    for k in range(n):
        u = 3 * u + 2
    return u
```

Que renvoie l'appel `terme(4)` ?""",
        "nature": "nombre",
        "reponses": ["161"],
        "placeholder": "un nombre",
        "acceptees": ["161"],
        "refusees": ["53", "485", "17"],
        "explication": r"""1. **Départ** : avant la boucle, `u` vaut $u_0 = 1$.
2. **Quatre tours** : `range(4)` fait $4$ tours ; à chaque tour, `u` est remplacé par $3u + 2$ : $1 \to 5 \to 17 \to 53 \to 161$ (figure).
3. **Lien avec la suite** : `terme(n)` renvoie $u_n$ pour la suite définie par $u_0 = 1$ et $u_{n+1} = 3u_n + 2$.

::: resultat
`terme(4)` renvoie $161$, c'est-à-dire $u_4$.
:::

::: attention Erreur fréquente
S'arrêter à $53$ en faisant un tour de moins : avec `range(4)`, la boucle fait bien $4$ tours, et l'on obtient $u_4$.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Somme de termes",
        "partie": _P[1],
        "enonce": r"""On veut calculer $S = 1 + 4 + 7 + \dots + 31$, somme des termes $u_0 = 1$ à $u_{10} = 31$ de la suite définie par $u_{k+1} = u_k + 3$.

```python
s = 0
u = 1
for k in …:
    s = s + u
    u = u + 3
```

Par quoi faut-il remplacer les points de suspension ?""",
        "choix": [r"`range(11)`", r"`range(10)`", r"`range(1, 11)`", r"`range(31)`"],
        "bonne": 0,
        "explication": r"""1. **Nombre de termes** : de $u_0$ à $u_{10}$, il y a $10 + 1 = 11$ termes (figure).
2. **Un terme par tour** : chaque tour ajoute le terme courant à `s`, puis passe au terme suivant : il faut $11$ tours, donc `range(11)`.
3. **Contrôle** : la boucle donne $S = 176$ ; en effet, pour une suite arithmétique, $S = 11 \times \dfrac{1 + 31}{2} = 176$.

::: resultat
`range(11)` : $11$ tours, et $S = 176$.
:::

::: attention Erreur fréquente
Choisir `range(10)` ou `range(1, 11)` : ces deux boucles ne font que $10$ tours et oublient le dernier terme $31$ (on trouverait $145$).
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Seuil et boucle infinie",
        "partie": _P[1],
        "enonce": r"""La suite $(u_n)$ est définie par $u_0 = 0$ et $u_{n+1} = 0{,}6\,u_n + 4$ ; elle est croissante. On considère la fonction suivante.

```python
def seuil(A):
    n = 0
    u = 0
    while u <= A:
        u = 0.6 * u + 4
        n = n + 1
    return n
```

Cocher les affirmations justes.""",
        "choix": [
            r"`seuil(9)` renvoie $5$",
            r"`seuil(12)` ne se termine jamais",
            r"`seuil(10)` renvoie un rang",
            r"Avec `while u > A:`, l'appel `seuil(9)` renverrait aussi $5$",
            r"`seuil(9)` renvoie environ $9{,}22$",
        ],
        "bonnes": [0, 1],
        "explication": r"""1. **Expression de $u_n$** : posons $v_n = u_n - 10$. Alors $v_{n+1} = 0{,}6\,u_n + 4 - 10 = 0{,}6\,(u_n - 10) = 0{,}6\,v_n$ et $v_0 = -10$ : $(v_n)$ est géométrique, donc $u_n = 10 - 10 \times 0{,}6^n$.
2. **Seuil $9$** : $u_4 = 8{,}704 \leqslant 9$ et $u_5 = 9{,}2224 > 9$ : la boucle fait $5$ tours et `seuil(9)` renvoie le **rang** $5$, pas le terme $9{,}22$ (figure).
3. **Seuils $10$ et $12$** : $u_n < 10$ pour tout $n$, donc la condition `u <= A` reste toujours vraie pour $A = 10$ comme pour $A = 12$ : la boucle est infinie.
4. **Condition contraire** : avec `while u > A:`, la condition est fausse dès le départ ($u_0 = 0 \leqslant 9$) : la fonction renverrait $0$.

::: resultat
Justes : `seuil(9)` renvoie $5$ ; `seuil(12)` ne se termine jamais.
:::

::: attention Erreur fréquente
Lancer un algorithme de seuil sans vérifier que la suite dépasse le seuil : ici $u_n$ reste sous $10$, et la boucle ne s'arrête jamais dès que $A \geqslant 10$.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : fonctions, dérivation, exponentielle
    {
        "id": "b1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Lire un tableau de valeurs",
        "partie": _P[2],
        "enonce": r"""Le programme ci-dessous affiche un tableau de valeurs de la fonction $f(x) = 2x^2 - 3x - 4$.

```python
def f(x):
    return 2*x**2 - 3*x - 4

for x in range(-2, 4):
    print(x, f(x))
```

L'affichage est reproduit dans ce tableau :

| $x$ | $-2$ | $-1$ | $0$ | $1$ | $2$ | $3$ |
|---|---|---|---|---|---|---|
| $f(x)$ | $10$ | $1$ | $-4$ | $-5$ | $-2$ | $5$ |

Affirmation : l'équation $f(x) = 0$ a une solution comprise entre $2$ et $3$.""",
        "reponse": True,
        "explication": r"""1. **Changement de signe** : $f(2) = -2 < 0$ et $f(3) = 5 > 0$ : la courbe passe sous l'axe des abscisses puis au-dessus entre $2$ et $3$ (figure).
2. **Variations** : $f$ est un polynôme du second degré avec $a = 2 > 0$ et un sommet d'abscisse $\dfrac{3}{4}$ : $f$ est croissante sur $\left[\dfrac{3}{4}\,;+\infty\right[$, donc la solution entre $2$ et $3$ est unique.
3. **Autre solution** : $f(-1) = 1 > 0$ et $f(0) = -4 < 0$ : une seconde solution se trouve entre $-1$ et $0$.

::: resultat
Vrai : $f$ change de signe entre $2$ et $3$.
:::

::: attention Erreur fréquente
Chercher dans le tableau une valeur où $f(x) = 0$ : il n'y en a aucune, car les solutions ne sont pas entières. On repère un **changement de signe** entre deux valeurs consécutives.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Balayage",
        "partie": _P[2],
        "enonce": r"""La fonction $f(x) = x^2 - 7$ est croissante sur $[2\,;3]$, avec $f(2) < 0$ et $f(3) > 0$.

```python
def f(x):
    return x**2 - 7

def balayage(a, pas):
    x = a
    while f(x + pas) < 0:
        x = x + pas
    b = x + pas
    return round(x, 6), round(b, 6)
```

L'appel `balayage(2, 0.01)` renvoie un encadrement $(a\,;b)$ de la solution de $f(x) = 0$. Que vaut $a$ ?""",
        "nature": "nombre",
        "reponses": ["2,64"],
        "placeholder": "un nombre",
        "acceptees": ["2,64", "2.64"],
        "refusees": ["2,65", "2,6", "2,7", "2,6458"],
        "explication": r"""1. **Principe** : à partir de $2$, on avance de $0{,}01$ en $0{,}01$ **tant que** $f(x + 0{,}01) < 0$.
2. **Arrêt** : $f(2{,}64) = 6{,}9696 - 7 = -0{,}0304 < 0$ et $f(2{,}65) = 7{,}0225 - 7 = 0{,}0225 > 0$ : la boucle s'arrête quand `x` vaut $2{,}64$ (figure : même principe au pas de $0{,}1$).
3. **Résultat renvoyé** : `(2.64, 2.65)` ; en effet, la solution est $\sqrt{7} \approx 2{,}6458$.

::: resultat
$a = 2{,}64$, et $2{,}64 < \sqrt{7} < 2{,}65$.
:::

::: attention Erreur fréquente
Répondre $2{,}65$ : c'est la borne supérieure. La boucle s'arrête dès que le **point suivant** donne $f \geqslant 0$ ; `x` reste sur la dernière valeur où $f < 0$.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Coefficient directeur d'une sécante",
        "partie": _P[3],
        "enonce": r"""Pour $f(x) = x^2 + 3x$, on exécute le programme suivant.

```python
def f(x):
    return x**2 + 3*x

h = 0.01
t = (f(2 + h) - f(2)) / h
print(round(t, 6))
```

Quelle valeur s'affiche ?""",
        "choix": [r"$7{,}01$", r"$7$", r"$0{,}0701$", r"$6{,}99$"],
        "bonne": 0,
        "explication": r"""1. **Taux de variation** : `t` est le coefficient directeur de la sécante qui passe par les points de la courbe d'abscisses $2$ et $2 + h$ (figure).
2. **Calcul** : $\dfrac{(2 + h)^2 + 3(2 + h) - 10}{h} = \dfrac{7h + h^2}{h} = 7 + h$.
3. **Valeur** : avec $h = 0{,}01$, on obtient $7{,}01$, proche du nombre dérivé $f'(2) = 2 \times 2 + 3 = 7$.

::: resultat
Le programme affiche $7{,}01$.
:::

::: attention Erreur fréquente
Répondre $7$ : c'est $f'(2)$, la **limite** du taux quand $h$ tend vers $0$ ; avec $h = 0{,}01$, le taux vaut $7 + h$. Autre piège : oublier de diviser par $h$ (on trouverait $0{,}0701$).
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Méthode de Newton",
        "partie": _P[3],
        "enonce": r"Pour approcher $\sqrt{5}$, solution positive de $x^2 - 5 = 0$, on applique la méthode de Newton à $f(x) = x^2 - 5$ en partant de $x_0 = 3$. Remettre dans l'ordre les étapes de la méthode.",
        "etapes": [
            r"Placer le point $M_0$ de la courbe de $f$ d'abscisse $x_0 = 3$ : $M_0(3\,;4)$",
            r"Tracer la tangente à la courbe en $M_0$, de coefficient directeur $f'(3) = 6$",
            r"Prendre pour $x_1$ l'abscisse du point où cette tangente coupe l'axe des abscisses : $x_1 = \dfrac{7}{3}$",
            r"Recommencer à partir de $x_1$ ; en Python, `x = x - f(x) / fp(x)` à chaque tour",
        ],
        "explication": r"""1. **Point de départ** : $f(3) = 9 - 5 = 4$, d'où $M_0(3\,;4)$ (étape 1 de la figure).
2. **Tangente** : $f'(x) = 2x$, donc la tangente en $M_0$ a pour coefficient directeur $6$ et pour équation $y = 6(x - 3) + 4 = 6x - 14$ (étape 2).
3. **Nouvelle valeur** : $6x - 14 = 0$ donne $x_1 = \dfrac{7}{3} \approx 2{,}333$, c'est-à-dire $x_0 - \dfrac{f(x_0)}{f'(x_0)} = 3 - \dfrac{4}{6}$ (étape 3).
4. **Itération** : on recommence depuis $M_1$, point de la courbe d'abscisse $x_1$ (étape 4) : $x_2 \approx 2{,}2381$, déjà proche de $\sqrt{5} \approx 2{,}2361$.

::: resultat
Ordre : point $M_0$ → tangente en $M_0$ → intersection de la tangente avec l'axe des abscisses → on recommence à partir de $x_1$.
:::

::: attention Erreur fréquente
Couper la **courbe** avec l'axe des abscisses au lieu de la tangente : c'est justement la solution cherchée, inconnue. On la remplace par l'intersection de la tangente avec l'axe, facile à calculer.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Méthode d'Euler",
        "partie": _P[4],
        "enonce": r"""On applique la méthode d'Euler à la fonction exponentielle ($f' = f$ et $f(0) = 1$) avec le pas $h = 0{,}2$.

```python
h = 0.2
x = 0
y = 1
for k in range(5):
    x = x + h
    y = y + h * y
```

Cocher les affirmations justes.""",
        "choix": [
            r"À la fin, `x` vaut $1$ et `y` est une valeur approchée de $e$",
            r"À la fin, `y` vaut $1{,}2^5 \approx 2{,}488$",
            r"La valeur obtenue est supérieure à $e$",
            r"Avec `h = 0.1` et `range(10)`, on obtient une valeur plus proche de $e$",
            r"La ligne `y = y + h * y` peut être remplacée par `y = y + h`",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Un tour** : d'après l'approximation affine, $f(x + h) \approx f(x) + h\,f'(x) = f(x) + h\,f(x)$ car $f' = f$ ; la ligne `y = y + h * y` multiplie donc `y` par $1 + h = 1{,}2$.
2. **Cinq tours** : `x` passe de $0$ à $5 \times 0{,}2 = 1$ et `y` vaut $1{,}2^5 = 2{,}48832$, valeur approchée de $\exp(1) = e$ (figure).
3. **Valeur par défaut** : la courbe de l'exponentielle est au-dessus de ses tangentes, donc $2{,}488 < e \approx 2{,}718$.
4. **Pas plus petit** : avec $h = 0{,}1$ et $10$ tours, `y` vaut $1{,}1^{10} \approx 2{,}594$, plus proche de $e$.

::: resultat
Justes : `x` vaut $1$ et `y` approche $e$ ; `y` vaut $1{,}2^5 \approx 2{,}488$ ; le pas $0{,}1$ donne une meilleure valeur.
:::

::: attention Erreur fréquente
Écrire `y = y + h` : cela revient à prendre une pente égale à $1$ partout (une droite). Pour $f' = f$, la pente au point d'ordonnée $y$ vaut $y$, d'où la montée $h \times y$.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : approximation de π et simulations
    {
        "id": "c1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Bornes de randint",
        "partie": _P[6],
        "enonce": r"L'instruction `randint(0, 9)` du module `random` peut renvoyer $10$ valeurs différentes.",
        "reponse": True,
        "explication": r"""1. **Règle** : `randint(a, b)` renvoie un entier au hasard entre $a$ et $b$, **les deux bornes incluses**.
2. **Valeurs possibles** : $0$, $1$, …, $9$, soit $10$ valeurs (figure).

::: resultat
Vrai : $10$ valeurs, de $0$ à $9$.
:::

::: attention Erreur fréquente
Raisonner comme avec `range(0, 9)`, qui s'arrête à $8$ : contrairement à `range`, la fonction `randint` inclut sa borne de droite.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Méthode d'Archimède",
        "partie": _P[5],
        "enonce": r"On adapte la méthode d'Archimède en partant du **carré** inscrit dans un cercle de rayon $1$, de côté $c_4 = \sqrt{2}$ (figure). La formule $c_{2n} = \sqrt{2 - \sqrt{4 - c_n^2}}$ donne le côté $c_8$ de l'octogone régulier inscrit. Calculer son demi-périmètre $p_8 = \dfrac{8\,c_8}{2}$, arrondi au centième.",
        "figure": "c2_enonce",
        "nature": "nombre",
        "reponses": ["3,06"],
        "placeholder": "un nombre",
        "tolerance": 0.005,
        "acceptees": ["3,06", "3.06", "3,061"],
        "refusees": ["2,83", "3,14", "0,77", "6,12"],
        "explication": r"""1. **Côté de l'octogone** : $c_8 = \sqrt{2 - \sqrt{4 - 2}} = \sqrt{2 - \sqrt{2}} \approx 0{,}7654$ (figure).
2. **Demi-périmètre** : $p_8 = \dfrac{8 \times c_8}{2} = 4\,c_8 \approx 3{,}06$.
3. **Comparaison** : $p_4 = \dfrac{4\sqrt{2}}{2} \approx 2{,}83 < p_8 \approx 3{,}06 < \pi$ ; en continuant avec `c = sqrt(2 - sqrt(4 - c**2))` et `n = 2 * n`, on obtient $p_{16} \approx 3{,}12$.

::: resultat
$p_8 \approx 3{,}06$ : une valeur approchée de $\pi$ par défaut.
:::

::: attention Erreur fréquente
Répondre $2{,}83$, demi-périmètre du **carré**, ou oublier la racine extérieure en calculant $2 - \sqrt{2} \approx 0{,}59$ au lieu de $\sqrt{2 - \sqrt{2}}$.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Fréquence d'un événement",
        "partie": _P[6],
        "enonce": r"""On lance deux dés équilibrés à $4$ faces, numérotées de $1$ à $4$.

```python
from random import randint

def frequence(N):
    c = 0
    for i in range(N):
        d1 = randint(1, 4)
        d2 = randint(1, 4)
        if d1 == d2:
            c = c + 1
    return c / N
```

Autour de quelle valeur se trouve le plus souvent `frequence(100000)` ?""",
        "choix": [r"$0{,}25$", r"$0{,}0625$", r"$0{,}5$", r"$0{,}75$"],
        "bonne": 0,
        "explication": r"""1. **Issues** : le couple $(d_1\,;d_2)$ a $4 \times 4 = 16$ issues équiprobables (figure).
2. **Événement** : $d_1 = d_2$ est réalisé par $(1\,;1)$, $(2\,;2)$, $(3\,;3)$ et $(4\,;4)$, soit $4$ issues : $P = \dfrac{4}{16} = 0{,}25$.
3. **Fréquence** : pour $N = 100\,000$, la fréquence `c / N` est proche de la probabilité $0{,}25$.

::: resultat
`frequence(100000)` est proche de $0{,}25$.
:::

::: attention Erreur fréquente
Répondre $\dfrac{1}{16} = 0{,}0625$, probabilité d'**un seul** double, par exemple $(4\,;4)$ : l'événement $d_1 = d_2$ regroupe les $4$ doubles.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Méthode de Monte-Carlo",
        "partie": _P[6],
        "enonce": r"On tire au hasard un grand nombre de points $M(x\,;y)$ dans le carré de côté $1$ (`x = random()` et `y = random()`) et l'on calcule la fréquence des points qui vérifient une condition. Associer chaque condition à la valeur dont cette fréquence est proche.",
        "gauche": [r"`x + y <= 1`", r"`y <= x / 2`", r"`x <= 0.4`", r"`x**2 + y**2 <= 0.25`"],
        "droite": [r"environ $0{,}5$", r"environ $0{,}25$", r"environ $0{,}4$", r"environ $0{,}2$"],
        "explication": r"""1. **Principe** : la fréquence des points qui vérifient la condition est proche de l'**aire** de la zone correspondante du carré (figure).
2. **Triangles** : `x + y <= 1` désigne les points sous la droite $y = 1 - x$, triangle d'aire $\dfrac{1 \times 1}{2} = 0{,}5$ ; `y <= x / 2` donne le triangle de sommets $(0\,;0)$, $(1\,;0)$ et $(1\,;0{,}5)$, d'aire $\dfrac{1 \times 0{,}5}{2} = 0{,}25$.
3. **Bande** : `x <= 0.4` donne un rectangle de côtés $0{,}4$ et $1$, d'aire $0{,}4$.
4. **Quart de disque** : $x^2 + y^2 \leqslant 0{,}25$ signifie $OM \leqslant 0{,}5$ : quart de disque de rayon $0{,}5$, d'aire $\dfrac{\pi \times 0{,}5^2}{4} = \dfrac{\pi}{16} \approx 0{,}196$.

::: resultat
`x + y <= 1` → $0{,}5$ ; `y <= x / 2` → $0{,}25$ ; `x <= 0.4` → $0{,}4$ ; `x**2 + y**2 <= 0.25` → $0{,}2$.
:::

::: attention Erreur fréquente
Prendre $0{,}25$ pour le rayon dans `x**2 + y**2 <= 0.25` : le rayon vaut $\sqrt{0{,}25} = 0{,}5$, d'où une aire d'environ $0{,}2$.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Deux épreuves successives",
        "partie": _P[6],
        "enonce": r"""Un élève va au lycée en bus avec la probabilité $0{,}7$, sinon à vélo. En bus, il est en retard avec la probabilité $0{,}2$ ; à vélo, avec la probabilité $0{,}5$. La fonction ci-dessous simule un trajet et renvoie `True` si l'élève est en retard.

```python
from random import random

def retard():
    if random() < 0.7:
        return random() < 0.2
    else:
        return random() < 0.5
```

Cocher les affirmations justes.""",
        "choix": [
            r"Le test `random() < 0.7` simule l'événement « il prend le bus », de probabilité $0{,}7$",
            r"La probabilité que `retard()` renvoie `True` vaut $0{,}29$",
            r"Cette probabilité vaut $0{,}2 + 0{,}5 = 0{,}7$",
            r"Sur $10\,000$ appels, la fréquence des retards vaut exactement $0{,}29$",
            r"Le second test dépend du résultat du premier, comme les branches d'un arbre",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **Première épreuve** : `random() < 0.7` est vrai avec la probabilité $0{,}7$ : c'est le bus ($B$) ; sinon, le vélo ($V$).
2. **Seconde épreuve** : selon le premier résultat, le test de retard utilise $0{,}2$ ou $0{,}5$ : c'est un arbre pondéré (figure).
3. **Probabilités totales** : $P(R) = 0{,}7 \times 0{,}2 + 0{,}3 \times 0{,}5 = 0{,}14 + 0{,}15 = 0{,}29$.
4. **Simulation** : la fréquence observée change à chaque exécution ; pour un grand nombre d'appels, elle est seulement **proche** de $0{,}29$.

::: resultat
Justes : le test du bus, $P(R) = 0{,}29$, et la dépendance entre les deux épreuves.
:::

::: attention Erreur fréquente
Additionner les probabilités conditionnelles $0{,}2 + 0{,}5$ : chaque branche doit être pondérée par la probabilité du moyen de transport.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

import importlib.util as _ilu  # noqa: E402
from pathlib import Path as _Path  # noqa: E402

_spec = _ilu.spec_from_file_location("exercice_163", _Path(__file__).resolve().parent / "exercice.py")
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Les outils et les suites",
        "intro": "Bornes de range, choisir sa boucle, terme d'une suite, somme de termes, algorithme de seuil et boucle infinie.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Fonctions, dérivation et exponentielle",
        "intro": "Tableau de valeurs, balayage, coefficient directeur d'une sécante, méthode de Newton, méthode d'Euler.",
        "duree": 8,
        "parties": _P[2:5],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": r"Approximation de $\pi$ et simulations",
        "intro": "Bornes de randint, méthode d'Archimède, fréquence d'un événement, méthode de Monte-Carlo, deux épreuves successives.",
        "duree": 8,
        "parties": _P[5:7],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
