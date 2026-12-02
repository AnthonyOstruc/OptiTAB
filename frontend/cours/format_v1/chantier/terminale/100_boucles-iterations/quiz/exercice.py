# -*- coding: utf-8 -*-
"""Quiz 4 « Épreuve de synthèse » du chapitre « Algorithmes du programme de Terminale » (notion 100).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
g(x) = e^(−x) − x sur [0 ; 1] : existence de α, dichotomie, Newton, puis rectangles pour ∫ e^(−x).
Vérifications : verif_quiz.py (le programme du contexte est exécuté).
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : une équation et une aire",
    "intro": "Une épreuve type bac en 8 questions : théorème des valeurs intermédiaires, dichotomie, méthode de Newton et méthode des rectangles.",
    "duree": 25,
    "parties": [
        "Dichotomie et méthode de Newton",
        "Méthode des rectangles",
    ],
    "contexte": r"""On considère la fonction $g$ définie sur $[0\,;1]$ par $g(x) = e^{-x} - x$, et le programme :

```python
from math import exp

def g(x):
    return exp(-x) - x

def dichotomie(a, b, e):
    while b - a > e:
        m = (a + b) / 2
        if g(a) * g(m) <= 0:
            b = m
        else:
            a = m
    return a, b
```

Dans la dernière partie, on approche $I = \displaystyle\int_0^1 e^{-x}\,\mathrm{d}x$ par la méthode des rectangles.""",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Dérivée",
            "partie": "Dichotomie et méthode de Newton",
            "enonce": r"La dérivée de $g$ sur $[0\,;1]$ est :",
            "choix": [r"$g'(x) = -e^{-x} - 1$", r"$g'(x) = e^{-x} - 1$", r"$g'(x) = -e^{-x}$", r"$g'(x) = -e^{-x} - x$"],
            "bonne": 0,
            "explication": r"""La dérivée de $e^{-x}$ est $-e^{-x}$ (dérivée de $e^{u}$ : $u'\,e^{u}$, avec $u' = -1$), et celle de $x$ est $1$.

::: resultat
$g'(x) = -e^{-x} - 1 < 0$ : $g$ est strictement décroissante sur $[0\,;1]$.
:::

::: attention Erreur fréquente
Oublier le facteur $-1$ : la dérivée de $e^{-x}$ n'est pas $e^{-x}$.
:::""",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Valeurs intermédiaires",
            "partie": "Dichotomie et méthode de Newton",
            "enonce": r"L'équation $g(x) = 0$ admet une unique solution $\alpha$ dans $[0\,;1]$.",
            "reponse": True,
            "explication": r"""$g$ est continue et strictement décroissante sur $[0\,;1]$, avec $g(0) = 1 > 0$ et $g(1) = e^{-1} - 1 \approx -0{,}63 < 0$. D'après le corollaire du théorème des valeurs intermédiaires, $g(x) = 0$ a une unique solution.

::: resultat
Vrai : il existe un unique $\alpha \in [0\,;1]$ tel que $g(\alpha) = 0$.
:::

::: attention Erreur fréquente
Oublier la stricte monotonie : sans elle, on prouve l'existence, pas l'unicité.
:::""",
        },
        {
            "id": "x3",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Tableau d'exécution",
            "partie": "Dichotomie et méthode de Newton",
            "enonce": r"On appelle `dichotomie(0, 1, 0.1)`. Remettre dans l'ordre les intervalles obtenus à la fin de chaque tour.",
            "etapes": [
                r"$m = 0{,}5$ et $g(0{,}5) > 0$ : intervalle $[0{,}5\,;1]$.",
                r"$m = 0{,}75$ et $g(0{,}75) < 0$ : intervalle $[0{,}5\,;0{,}75]$.",
                r"$m = 0{,}625$ et $g(0{,}625) < 0$ : intervalle $[0{,}5\,;0{,}625]$.",
                r"$m = 0{,}5625$ et $g(0{,}5625) > 0$ : intervalle $[0{,}5625\,;0{,}625]$, d'amplitude $0{,}0625 \le 0{,}1$ : arrêt.",
            ],
            "explication": r"""À chaque tour, on garde la moitié où $g$ change de signe : comme $g(a) > 0$, on remplace $b$ par $m$ quand $g(m) \le 0$, sinon $a$ par $m$.

::: resultat
La fonction renvoie `(0.5625, 0.625)` : $0{,}5625 \le \alpha \le 0{,}625$.
:::

::: attention Erreur fréquente
S'arrêter quand $g(m)$ est « petit » : le test d'arrêt porte sur l'amplitude $b - a$.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Nombre de tours",
            "partie": "Dichotomie et méthode de Newton",
            "enonce": r"Combien de tours de boucle fait l'appel `dichotomie(0, 1, 0.001)` ?",
            "nature": "nombre",
            "reponses": ["10"],
            "placeholder": "un nombre",
            "acceptees": ["10"],
            "refusees": ["9", "11", "1000", "3"],
            "explication": r"""Après $n$ tours, l'amplitude vaut $\dfrac{1}{2^n}$. On cherche le plus petit $n$ tel que $\dfrac{1}{2^n} \le 0{,}001$, c'est-à-dire $2^n \ge 1\,000$ :

$$2^9 = 512 < 1\,000 \le 2^{10} = 1\,024$$

::: resultat
La boucle fait $10$ tours.
:::

::: attention Erreur fréquente
Répondre $3$ (trois décimales) : la dichotomie gagne environ une décimale tous les $3$ ou $4$ tours.
:::""",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Méthode de Newton",
            "partie": "Dichotomie et méthode de Newton",
            "enonce": r"On applique la méthode de Newton à $g$ en partant de $x_0 = 0$ : $x_{n+1} = x_n - \dfrac{g(x_n)}{g'(x_n)}$. Le terme $x_1$ vaut :",
            "choix": [r"$0{,}5$", r"$-0{,}5$", r"$1$", r"$2$"],
            "bonne": 0,
            "explication": r"""$g(0) = 1$ et $g'(0) = -e^{0} - 1 = -2$ :

$$x_1 = 0 - \frac{1}{-2} = 0{,}5$$

C'est l'abscisse où la tangente en $0$, d'équation $y = 1 - 2x$, coupe l'axe des abscisses.

::: resultat
$x_1 = 0{,}5$ (puis $x_2 \approx 0{,}566$, déjà très proche de $\alpha \approx 0{,}567$).
:::

::: attention Erreur fréquente
Se tromper de signe : $-\dfrac{1}{-2} = +0{,}5$.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Rectangles à gauche",
            "partie": "Méthode des rectangles",
            "enonce": r"On approche $I$ avec $4$ rectangles à gauche (figure). Donner la valeur obtenue, arrondie au millième.",
            "figure": "x6_enonce",
            "nature": "nombre",
            "reponses": ["0.714"],
            "placeholder": "un nombre",
            "tolerance": 0.0006,
            "acceptees": ["0,714", "0.714"],
            "refusees": ["0,632", "0,556", "2,858", "0,25"],
            "explication": r"""$h = \dfrac{1}{4} = 0{,}25$ ; les hauteurs sont $e^{0}$, $e^{-0{,}25}$, $e^{-0{,}5}$, $e^{-0{,}75}$ :

$$
\begin{aligned}
S &= 0{,}25 \times \left(1 + e^{-0{,}25} + e^{-0{,}5} + e^{-0{,}75}\right) \\
&\approx 0{,}25 \times 2{,}858
\end{aligned}
$$

::: resultat
$S \approx 0{,}714$.
:::

::: attention Erreur fréquente
Oublier de multiplier par la largeur $h$ (on obtiendrait $2{,}858$).
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Encadrement de l'intégrale",
            "partie": "Méthode des rectangles",
            "enonce": r"On note $S_n$ et $s_n$ les valeurs obtenues avec $n$ rectangles à gauche et à droite. Cocher les affirmations **vraies**.",
            "choix": [
                r"$S_n \ge I$ pour tout $n$.",
                r"$s_n \ge I$ pour tout $n$.",
                r"$S_n - s_n = \dfrac{1 - e^{-1}}{n}$.",
                r"$I = 1 - e^{-1}$.",
                r"$S_n - s_n$ ne dépend pas de $n$.",
            ],
            "bonnes": [0, 2, 3],
            "explication": r"""- $x \mapsto e^{-x}$ est décroissante : les rectangles à gauche sont **au-dessus** de la courbe, ceux de droite en dessous ($s_n \le I \le S_n$).
- Les termes communs se simplifient : $S_n - s_n = h\,\big(f(0) - f(1)\big) = \frac{1}{n}\,(1 - e^{-1})$.
- $I = \big[-e^{-x}\big]_0^1 = -e^{-1} + 1$.
- Faux : l'écart est divisé par $2$ quand $n$ double.

::: resultat
Vraies : $S_n \ge I$, $S_n - s_n = \frac{1 - e^{-1}}{n}$ et $I = 1 - e^{-1} \approx 0{,}632$.
:::""",
        },
        {
            "id": "x8",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Précision voulue",
            "partie": "Méthode des rectangles",
            "enonce": r"Quel est le plus petit entier $n$ tel que $S_n - s_n \le 0{,}01$ ?",
            "nature": "nombre",
            "reponses": ["64"],
            "placeholder": "un nombre",
            "acceptees": ["64"],
            "refusees": ["63", "100", "632", "65"],
            "explication": r"""$$\frac{1 - e^{-1}}{n} \le 0{,}01 \iff n \ge 100\,(1 - e^{-1}) \approx 63{,}2$$

::: resultat
$n = 64$ : avec $64$ rectangles, $s_{64} \le I \le S_{64}$ est un encadrement d'amplitude au plus $0{,}01$.
:::

::: attention Erreur fréquente
Arrondir $63{,}2$ à $63$ : il faut l'entier **supérieur**, sinon l'écart dépasse $0{,}01$.
:::""",
        },
    ],
}
