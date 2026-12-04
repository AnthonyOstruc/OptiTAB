# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Algorithmes du programme de Première » (notion 163).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Culture de bactéries : f' = f, f(0) = 1, donc f(t) = e^t ; temps de doublement α solution de e^t = 2.
Euler : y ← y + h·y ; 3 pas de 0,1 → 1,331 ; doublement(0.1) → 8 tours (1,1^8 ≈ 2,14) ; le modèle surestime
(0,8 > α) ; balayage(0, 0.01) → (0,69 ; 0,7) en 69 tours (693 au pas 0,001) ; Newton sur g(t) = e^t − 2 :
newton(1, 1) = 2/e ≈ 0,7358, puis 0,694042 et 0,693148 (α à 10⁻⁶ près en 3 tours). Vérifications : verif_quiz.py.
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le temps de doublement d'une culture",
    "intro": "Une épreuve en 8 questions : méthode d'Euler, algorithme de seuil, balayage, méthode de Newton et comparaison des algorithmes.",
    "duree": 30,
    "parties": [
        "Les outils",
        "Suites numériques",
        "Fonctions : tableau de valeurs et balayage",
        "Dérivation : coefficients directeurs des sécantes",
        "Fonction exponentielle",
    ],
    "contexte": r"""Dans un laboratoire, la masse d'une culture de bactéries, en grammes, est modélisée par une fonction $f$ du temps $t$, en heures : $f$ est dérivable, $f' = f$ et $f(0) = 1$. Ainsi, $f$ est la fonction exponentielle : $f(t) = e^t$ (figure).

On cherche le **temps de doublement** $\alpha$, solution de l'équation $e^t = 2$, à l'aide de plusieurs algorithmes. En Python, `exp(t)` (module `math`) calcule $e^t$.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Principe de la méthode d'Euler",
            "partie": "Fonction exponentielle",
            "enonce": r"Pour $h$ proche de $0$, $f(t + h) \approx f(t) + h\,f'(t)$. Dans un programme qui applique la méthode d'Euler à $f$ (pas `h`, abscisse `t`, ordonnée `y`), quelle instruction calcule la nouvelle ordonnée ?",
            "choix": [r"`y = y + h * y`", r"`y = y + h`", r"`y = h * y`", r"`y = y + h * t`"],
            "bonne": 0,
            "explication": r"""1. **Approximation affine** : $f(t + h) \approx f(t) + h\,f'(t)$.
2. **Équation $f' = f$** : au point d'ordonnée $y$, la pente vaut $f'(t) = f(t) = y$, donc $f(t + h) \approx y + h \times y$ (figure).
3. **Instruction** : `y = y + h * y`, accompagnée de `t = t + h`.

::: resultat
`y = y + h * y`.
:::

::: attention Erreur fréquente
Écrire `y = y + h` : cela revient à prendre une pente égale à $1$ partout. Ici, la pente est $f'(t) = f(t) = y$.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "saisie",
            "niveau": "Découverte",
            "theme": "Trois pas d'Euler",
            "partie": "Fonction exponentielle",
            "enonce": r"On part de $t = 0$ et $y = 1$, puis on fait $3$ pas de la méthode d'Euler avec $h = 0{,}1$. Quelle valeur de $y$ obtient-on ?",
            "nature": "nombre",
            "reponses": ["1,331"],
            "placeholder": "un nombre",
            "acceptees": ["1,331", "1.331", "1,1^3"],
            "refusees": ["1,3", "1,21", "1,35", "1,4641"],
            "explication": r"""1. **Un pas** : `y = y + 0.1 * y` multiplie `y` par $1{,}1$.
2. **Trois pas** : $1 \to 1{,}1 \to 1{,}21 \to 1{,}331$ (figure), soit $y = 1{,}1^3$.
3. **Comparaison** : la vraie valeur $f(0{,}3) = e^{0{,}3} \approx 1{,}350$ est un peu au-dessus.

::: resultat
$y = 1{,}1^3 = 1{,}331$.
:::

::: attention Erreur fréquente
Ajouter $0{,}1$ à chaque pas (on trouverait $1{,}3$) : on ajoute $0{,}1 \times y$, une quantité qui grandit avec $y$.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Algorithme de seuil",
            "partie": "Suites numériques",
            "enonce": r"""La fonction suivante prolonge la méthode d'Euler jusqu'à ce que la masse dépasse $2$ g.

```python
def doublement(h):
    t = 0
    y = 1
    k = 0
    while y <= 2:
        t = t + h
        y = y + h * y
        k = k + 1
    return k
```

Que renvoie l'appel `doublement(0.1)` ?""",
            "nature": "nombre",
            "reponses": ["8"],
            "placeholder": "un nombre",
            "acceptees": ["8"],
            "refusees": ["7", "9", "0,8"],
            "explication": r"""1. **Suite des ordonnées** : à chaque tour, $y$ est multiplié par $1{,}1$ ; après $k$ tours, $y_k = 1{,}1^k$ (suite géométrique de raison $1{,}1$).
2. **Algorithme de seuil** : on répète tant que $y \leqslant 2$ ; $y_7 = 1{,}1^7 \approx 1{,}949 \leqslant 2$ et $y_8 = 1{,}1^8 \approx 2{,}144 > 2$ (figure).
3. **Valeur renvoyée** : la boucle fait $8$ tours, donc `doublement(0.1)` renvoie $8$ : dans ce modèle, la masse double à $t = 8 \times 0{,}1 = 0{,}8$ h.

::: resultat
`doublement(0.1)` renvoie $8$.
:::

::: attention Erreur fréquente
Répondre $7$, dernier rang où $y \leqslant 2$ : la boucle fait encore un tour, et `k` vaut $8$ à la sortie.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "Euler : valeurs par défaut",
            "partie": "Fonction exponentielle",
            "enonce": r"Le modèle d'Euler au pas $0{,}1$ donne un temps de doublement de $0{,}8$ h, **plus court** que le vrai temps de doublement $\alpha$.",
            "reponse": False,
            "explication": r"""1. **Position** : la courbe de l'exponentielle est au-dessus de ses tangentes ; la ligne d'Euler, faite de petits morceaux de tangentes, reste en dessous (figure).
2. **Conséquence** : les valeurs d'Euler étant trop petites, elles atteignent $2$ **plus tard** que $e^t$.
3. **Contrôle** : $e^{0{,}7} \approx 2{,}014 > 2$, donc $\alpha < 0{,}7 < 0{,}8$ : le modèle d'Euler **surestime** le temps de doublement.

::: resultat
Faux : $0{,}8$ h est plus long que $\alpha \approx 0{,}69$ h.
:::

::: attention Erreur fréquente
Croire que la méthode d'Euler donne ici des valeurs trop grandes : pour l'exponentielle, elle donne des valeurs **par défaut**, donc un seuil atteint trop tard.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Balayage",
            "partie": "Fonctions : tableau de valeurs et balayage",
            "enonce": r"""On encadre $\alpha$ par balayage.

```python
from math import exp

def balayage(a, pas):
    t = a
    while exp(t + pas) < 2:
        t = t + pas
    b = t + pas
    return round(t, 6), round(b, 6)
```

Que renvoie l'appel `balayage(0, 0.01)` ?""",
            "choix": [r"`(0.69, 0.7)`", r"`(0.7, 0.71)`", r"`(0.6, 0.7)`", r"`(0.68, 0.69)`"],
            "bonne": 0,
            "explication": r"""1. **Principe** : la fonction exponentielle est croissante ; on avance de $0{,}01$ tant que $e^{t + 0{,}01} < 2$.
2. **Arrêt** : $e^{0{,}69} \approx 1{,}994 < 2$ et $e^{0{,}70} \approx 2{,}014 > 2$ : la boucle s'arrête avec `t` égal à $0{,}69$ (figure).
3. **Encadrement** : $0{,}69 < \alpha < 0{,}70$, d'amplitude $0{,}01$.

::: resultat
`balayage(0, 0.01)` renvoie `(0.69, 0.7)`.
:::

::: attention Erreur fréquente
Répondre `(0.6, 0.7)`, résultat au pas de $0{,}1$, ou `(0.7, 0.71)` en croyant que `t` dépasse $\alpha$ avant l'arrêt : la boucle teste le point **suivant** et s'arrête juste avant.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Un tour de Newton",
            "partie": "Dérivation : coefficients directeurs des sécantes",
            "enonce": r"""On applique la méthode de Newton à $g(t) = e^t - 2$, dont la dérivée est $g'(t) = e^t$.

```python
from math import exp

def newton(t, n):
    for k in range(n):
        t = t - (exp(t) - 2) / exp(t)
    return t
```

Donner la valeur de `newton(1, 1)`, arrondie au centième.""",
            "nature": "nombre",
            "reponses": ["0,74"],
            "placeholder": "un nombre",
            "tolerance": 0.005,
            "acceptees": ["0,74", "0.74", "2/e", "0,736"],
            "refusees": ["0,72", "1", "0,69", "0,26"],
            "explication": r"""1. **Un tour** : `t` devient $1 - \dfrac{g(1)}{g'(1)} = 1 - \dfrac{e - 2}{e}$.
2. **Simplification** : $1 - \dfrac{e - 2}{e} = \dfrac{e - (e - 2)}{e} = \dfrac{2}{e} \approx 0{,}7358$.
3. **Interprétation** : c'est l'abscisse du point où la tangente à la courbe de $g$ au point d'abscisse $1$ coupe l'axe des abscisses (figure).

::: resultat
`newton(1, 1)` vaut $\dfrac{2}{e} \approx 0{,}74$.
:::

::: attention Erreur fréquente
Diviser par $e - 2$ au lieu de $e$ : la dérivée de $e^t - 2$ est $e^t$, car la constante disparaît en dérivant.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "associer",
            "niveau": "Approfondissement",
            "theme": "Comparer les algorithmes",
            "partie": "Les outils",
            "enonce": r"Associer chaque appel au nombre de tours de boucle qu'il effectue.",
            "gauche": [
                r"`doublement(0.1)` (Euler, jusqu'à dépasser $2$)",
                r"`balayage(0, 0.01)`",
                r"`balayage(0, 0.001)`, qui renvoie `(0.693, 0.694)`",
                r"`newton(1, 3)`, qui donne $\alpha$ à $10^{-6}$ près",
            ],
            "droite": [r"$8$ tours", r"$69$ tours", r"$693$ tours", r"$3$ tours"],
            "explication": r"""1. **Euler** : `doublement(0.1)` fait $8$ tours (question 3).
2. **Balayage au pas de $0{,}01$** : `t` passe de $0$ à $0{,}69$ par sauts de $0{,}01$, soit $\dfrac{0{,}69}{0{,}01} = 69$ tours.
3. **Balayage au pas de $0{,}001$** : de $0$ à $0{,}693$, soit $693$ tours pour une seule décimale de plus.
4. **Newton** : `range(3)` fait $3$ tours, et `newton(1, 3)` vaut déjà $0{,}693\,148$.

| Appel | Tours | Résultat |
|---|---|---|
| `doublement(0.1)` | $8$ | $0{,}8$ h (modèle approché) |
| `balayage(0, 0.01)` | $69$ | $0{,}69 < \alpha < 0{,}70$ |
| `balayage(0, 0.001)` | $693$ | $0{,}693 < \alpha < 0{,}694$ |
| `newton(1, 3)` | $3$ | $\alpha$ à $10^{-6}$ près |

::: resultat
Euler → $8$ tours ; pas de $0{,}01$ → $69$ tours ; pas de $0{,}001$ → $693$ tours ; Newton → $3$ tours.
:::

::: attention Erreur fréquente
Croire qu'un balayage plus fin coûte à peine plus : chaque décimale supplémentaire multiplie le nombre de tours par $10$, alors que la méthode de Newton est beaucoup plus rapide dans les cas favorables.
:::""",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Méthode de Newton : bilan",
            "partie": "Dérivation : coefficients directeurs des sécantes",
            "enonce": r"On poursuit la méthode de Newton à partir de $t_0 = 1$ ; les valeurs suivantes sont $t_1 \approx 0{,}735\,759$, $t_2 \approx 0{,}694\,042$ et $t_3 \approx 0{,}693\,148$. Cocher les affirmations justes.",
            "choix": [
                r"À chaque tour, `t` est remplacé par l'abscisse du point où la tangente à la courbe de $g$ coupe l'axe des abscisses",
                r"Les valeurs $t_1$, $t_2$ et $t_3$ sont toutes supérieures à $\alpha$",
                r"La ligne `t = t - (exp(t) - 2) / exp(t)` utilise $g'(t) = e^t - 2$",
                r"`newton(1, 3)` demande plus de tours que `balayage(0, 0.01)`",
                r"`newton(1, 2)` donne déjà $\alpha$ à $10^{-6}$ près",
            ],
            "bonnes": [0, 1],
            "explication": r"""1. **Principe** : `t - g(t) / g'(t)` est l'abscisse du point où la tangente au point d'abscisse `t` coupe l'axe des abscisses, avec $g'(t) = e^t$ (la constante $-2$ disparaît en dérivant).
2. **Position par rapport à $\alpha$** : la courbe de $g$ est au-dessus de ses tangentes, comme celle de l'exponentielle. La tangente s'annule en $t_{n+1}$, donc $g(t_{n+1}) \geqslant 0$, c'est-à-dire $t_{n+1} \geqslant \alpha$ car $g$ est croissante : les valeurs restent supérieures à $\alpha$ (figure de la question 6).
3. **Efficacité** : $3$ tours de Newton contre $69$ tours de balayage (question 7).
4. **Précision** : $t_2 \approx 0{,}694\,042$ diffère encore de $\alpha$ d'environ $0{,}0009$ ; c'est $t_3$ qui donne $\alpha$ à $10^{-6}$ près.

::: resultat
Justes : le principe de la tangente ; les valeurs restent supérieures à $\alpha$.
:::

::: attention Erreur fréquente
Croire que $2$ tours suffisent pour $6$ décimales : $t_2$ ne donne que $\alpha \approx 0{,}69$. Il faut le $3^\text{e}$ tour pour obtenir $0{,}693\,148$.
:::""",
        },
    ],
}
