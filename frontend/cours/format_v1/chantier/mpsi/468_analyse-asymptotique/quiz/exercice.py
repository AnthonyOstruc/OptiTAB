# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Analyse asymptotique » (MPSI, 468).
Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
La fonction f(x) = x + ln(1 + x²), bijection croissante de ℝ sur ℝ : équivalent de f(x) − x en +∞, suite
n·f(1/n) − 1, dérivée f⁽⁴⁾(0) lue sur le développement en 0, point d'inflexion à tangente horizontale en −1,
tangentes et position, réciproque g par identification, puis la suite (xₙ) définie par f(xₙ) = n :
xₙ = n − 2 ln n + 4 ln n / n + o(ln n / n).
Données différentes du cours et des exercices. Tous les calculs sont refaits par verif_quiz.py.
"""
PARTIES = [
    "Relations de comparaison : cas des fonctions",
    "Développements limités",
    "Étude locale d’une fonction",
    "Relations de comparaison : cas des suites",
    "Développements asymptotiques",
]
_I, _II, _III, _IV, _V = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : une fonction, sa réciproque et une suite implicite",
    "intro": "Une épreuve en 8 questions : équivalent en +∞, équivalent d'une suite, dérivée lue sur un développement, point d'inflexion, tangentes, réciproque par identification et développement asymptotique d'une suite définie par une équation.",
    "duree": 25,
    "parties": [_I, _II, _III, _IV, _V],
    "contexte": r"""On considère la fonction $f$ définie sur $\mathbb{R}$ par $f(x) = x + \ln\left(1 + x^2\right)$. Sa dérivée $f'(x) = \dfrac{(1 + x)^2}{1 + x^2}$ est positive et ne s'annule qu'en $-1$ : $f$ est une bijection strictement croissante de $\mathbb{R}$ sur $\mathbb{R}$.
L'épreuve étudie $f$ en $+\infty$, en $0$ et en $-1$, sa réciproque $g$ au voisinage de $0$, puis la suite $(x_n)$ définie, pour tout entier $n \ge 1$, par $f(x_n) = n$.""",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Équivalent d'un logarithme en +∞",
            "partie": _I,
            "enonce": r"Quel est un équivalent simple de $f(x) - x = \ln\left(1 + x^2\right)$ quand $x \to +\infty$ ?",
            "choix": [r"$2\ln x$", r"$\ln x$", r"$x^2$", r"$2x$"],
            "bonne": 0,
            "explication": r"""1. **Factoriser le terme prépondérant** : pour $x \gt 0$, $1 + x^2 = x^2\left(1 + \dfrac{1}{x^2}\right)$, donc $\ln\left(1 + x^2\right) = 2\ln x + \ln\left(1 + \dfrac{1}{x^2}\right)$.
2. **Comparer les deux termes** : $\ln\left(1 + \dfrac{1}{x^2}\right) \longrightarrow 0$, alors que $2\ln x \longrightarrow +\infty$ ; les deux courbes se rejoignent (figure).
3. **Conclure** : $\dfrac{\ln\left(1 + x^2\right)}{2\ln x} = 1 + \dfrac{\ln\left(1 + 1/x^2\right)}{2\ln x} \longrightarrow 1$.

::: resultat
$\ln\left(1 + x^2\right) \underset{x \to +\infty}{\sim} 2\ln x$.
:::

::: attention Erreur fréquente
Utiliser $\ln(1 + u) \sim u$ avec $u = x^2$ : cet équivalent n'est valable que si $u \to 0$ ; ici $u \to +\infty$, et l'on trouverait à tort $x^2$.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Équivalent d'une suite par substitution",
            "partie": _IV,
            "enonce": r"La suite de terme général $n\,f\left(\dfrac{1}{n}\right) - 1$ est équivalente à $\dfrac{1}{n}$.",
            "reponse": True,
            "explication": r"""1. **Simplifier** : $n\,f\left(\dfrac{1}{n}\right) = n\left(\dfrac{1}{n} + \ln\left(1 + \dfrac{1}{n^2}\right)\right) = 1 + n\ln\left(1 + \dfrac{1}{n^2}\right)$.
2. **Substituer** : $\ln(1 + u) \sim u$ en $0$ et $\dfrac{1}{n^2} \longrightarrow 0$, donc $\ln\left(1 + \dfrac{1}{n^2}\right) \sim \dfrac{1}{n^2}$.
3. **Multiplier par $n$** (produit d'équivalents) : $n\,f\left(\dfrac{1}{n}\right) - 1 \sim n \times \dfrac{1}{n^2} = \dfrac{1}{n}$ ; le quotient des deux suites vaut déjà environ $0{,}995$ pour $n = 10$ (figure).

::: resultat
Vrai : $n\,f\left(\dfrac{1}{n}\right) - 1 \sim \dfrac{1}{n}$.
:::

::: attention Erreur fréquente
Remplacer $f\left(\dfrac{1}{n}\right)$ par son équivalent $\dfrac{1}{n}$ avant de retrancher $1$ : on écrirait « $n\,f\left(\dfrac{1}{n}\right) - 1 \sim 0$ », ce qui n'a pas de sens ; on ne soustrait pas des équivalents.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Dérivée lue sur un développement limité",
            "partie": _II,
            "enonce": r"La fonction $f$ est de classe $\mathcal{C}^\infty$ sur $\mathbb{R}$. Quelle est la valeur de $f^{(4)}(0)$ ?",
            "nature": "nombre",
            "reponses": ["-12"],
            "acceptees": ["-12"],
            "refusees": ["12", "-1/2", "-24", "0"],
            "tolerance": 0,
            "placeholder": "valeur",
            "explication": r"""1. **Le développement en $0$** : $\ln(1 + u) = u - \dfrac{u^2}{2} + o\left(u^2\right)$ avec $u = x^2$ donne $\ln\left(1 + x^2\right) = x^2 - \dfrac{x^4}{2} + o\left(x^4\right)$, donc $f(x) = x + x^2 - \dfrac{x^4}{2} + o\left(x^4\right)$.
2. **Taylor-Young** : par unicité du développement, le coefficient de $x^4$ vaut $\dfrac{f^{(4)}(0)}{4!}$, donc $\dfrac{f^{(4)}(0)}{24} = -\dfrac{1}{2}$ (figure).
3. **Le calcul** : $f^{(4)}(0) = 24 \times \left(-\dfrac{1}{2}\right) = -12$.

::: resultat
$f^{(4)}(0) = -12$.
:::

::: attention Erreur fréquente
Donner le coefficient $-\dfrac{1}{2}$ lui-même : le coefficient de $x^k$ vaut $\dfrac{f^{(k)}(0)}{k!}$, il faut encore multiplier par $k!$.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Le point critique −1",
            "partie": _III,
            "enonce": r"Remettre dans l'ordre les étapes de l'étude locale de $f$ au point d'abscisse $-1$.",
            "etapes": [
                r"Poser $x = -1 + h$ : $1 + x^2 = 2\left(1 - h + \dfrac{h^2}{2}\right).$",
                r"Développer : $\ln\left(1 - h + \dfrac{h^2}{2}\right) = -h + \dfrac{h^3}{6} + o\left(h^3\right).$",
                r"Ajouter $x = -1 + h$ : $f(-1 + h) = \ln 2 - 1 + \dfrac{h^3}{6} + o\left(h^3\right).$",
                r"Conclure : tangente horizontale, que la courbe traverse (point d'inflexion).",
            ],
            "explication": r"""1. **Se ramener en $0$** : avec $x = -1 + h$, $f(-1 + h) = -1 + h + \ln 2 + \ln(1 + u)$, où $u = -h + \dfrac{h^2}{2} \longrightarrow 0$.
2. **Composer** : $u = O(h)$, donc l'ordre $3$ suffit : $\ln(1 + u) = u - \dfrac{u^2}{2} + \dfrac{u^3}{3} + o\left(h^3\right)$, avec $u^2 = h^2 - h^3 + o\left(h^3\right)$ et $u^3 = -h^3 + o\left(h^3\right)$ ; les termes en $h^2$ se compensent et il reste $-h + \dfrac{h^3}{6}$.
3. **Lire** : $f(-1 + h) = \ln 2 - 1 + \dfrac{h^3}{6} + o\left(h^3\right)$ ; il n'y a pas de terme en $h$ (tangente horizontale $y = \ln 2 - 1$), et l'écart, équivalent à $\dfrac{h^3}{6}$, change de signe en $0$ : la courbe traverse sa tangente (figure).

::: resultat
Poser $x = -1 + h$, développer le logarithme, ajouter $x$, conclure : le point d'abscisse $-1$ est un point d'inflexion à tangente horizontale.
:::

::: attention Erreur fréquente
Conclure à un extremum parce que $f'(-1) = 0$ : le premier terme non nul après la constante est de degré $3$, impair, donc ce n'est pas un extremum.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "multi",
            "niveau": "Entraînement",
            "theme": "Tangentes et position de la courbe",
            "partie": _III,
            "enonce": r"Cocher les affirmations vraies.",
            "choix": [
                r"La tangente à la courbe de $f$ au point d'abscisse $0$ est la droite $y = x$, et la courbe est au-dessus de cette tangente près de $0$.",
                r"$f$ admet un extremum local en $-1$.",
                r"$f'(-1) = f''(-1) = 0$.",
                r"$f''(0) = 1$.",
                r"La courbe de $f$ admet en $+\infty$ une asymptote d'équation $y = x + b$, avec $b$ réel.",
            ],
            "bonnes": [0, 2],
            "explication": r"""1. **En $0$** : $f(x) = x + x^2 + o\left(x^2\right)$ ; la tangente est $y = x$ et l'écart $f(x) - x \sim x^2$ est positif : la courbe est au-dessus (figure). Par Taylor-Young, $\dfrac{f''(0)}{2} = 1$, donc $f''(0) = 2$, et non $1$.
2. **En $-1$** : $f(-1 + h) = \ln 2 - 1 + \dfrac{h^3}{6} + o\left(h^3\right)$ n'a ni terme en $h$ ni terme en $h^2$, donc $f'(-1) = 0$ et $\dfrac{f''(-1)}{2} = 0$ ; l'écart à la tangente change de signe : pas d'extremum.
3. **En $+\infty$** : $f(x) - x = \ln\left(1 + x^2\right) \longrightarrow +\infty$ ; aucune droite $y = x + b$ n'est asymptote, bien que $f(x) \sim x$.

::: resultat
Justes : la tangente $y = x$ en $0$, avec la courbe au-dessus ; $f'(-1) = f''(-1) = 0$.
:::

::: attention Erreur fréquente
Confondre $f''(0)$ avec le coefficient de $x^2$ : ce coefficient vaut $\dfrac{f''(0)}{2}$.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Réciproque par identification",
            "partie": _V,
            "enonce": r"La réciproque $g$ de $f$ est de classe $\mathcal{C}^\infty$ au voisinage de $0$, avec $g(0) = 0$, et $g(y) = y - y^2 + c\,y^3 + o\left(y^3\right)$. Que vaut $c$ ?",
            "nature": "nombre",
            "reponses": ["2"],
            "acceptees": ["2"],
            "refusees": ["-2", "0", "1", "3"],
            "tolerance": 0,
            "placeholder": "valeur de c",
            "explication": r"""1. **Existence** : $f'(0) = 1 \ne 0$, donc $g$ est de classe $\mathcal{C}^\infty$ près de $0$ ; Taylor-Young donne $g(y) = ay + by^2 + cy^3 + o\left(y^3\right)$.
2. **Identification** : $f\big(g(y)\big) = y$ et $f(x) = x + x^2 + o\left(x^3\right)$ ; comme $g(y)^2 = a^2y^2 + 2ab\,y^3 + o\left(y^3\right)$, on obtient $ay + \left(b + a^2\right)y^2 + (c + 2ab)\,y^3 + o\left(y^3\right) = y$ (figure).
3. **Résolution** : par unicité, $a = 1$, $b + a^2 = 0$ donc $b = -1$, et $c + 2ab = 0$ donc $c = 2$.

::: resultat
$c = 2$ : $g(y) = y - y^2 + 2y^3 + o\left(y^3\right)$.
:::

::: attention Erreur fréquente
Oublier le double produit $2ab\,y^3$ dans $g(y)^2$ : on trouverait $c = 0$.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Développement asymptotique d'une suite",
            "partie": _V,
            "enonce": r"Pour $n \ge 1$, $x_n$ est l'unique réel tel que $f(x_n) = n$. Cocher les affirmations vraies.",
            "choix": [
                r"$x_n \le n$ pour tout $n \ge 1$.",
                r"$x_n \sim n$.",
                r"$x_n - n \longrightarrow 0$.",
                r"$x_n = n - 2\ln n + o(1)$.",
                r"$x_n = n - \ln n + o(\ln n)$.",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""1. **Encadrer** : $x_n = n - \ln\left(1 + x_n^2\right) \le n$ ; de plus $x_n \gt 0$, car $f(x_n) = n \gt 0 = f(0)$, donc $\ln\left(1 + x_n^2\right) \le \ln\left(1 + n^2\right)$ et $n - \ln\left(1 + n^2\right) \le x_n \le n$. Comme $\ln\left(1 + n^2\right) = o(n)$, $x_n \sim n$.
2. **Réinjecter** : $\ln\left(1 + x_n^2\right) = 2\ln x_n + \ln\left(1 + \dfrac{1}{x_n^2}\right)$ et $\ln x_n = \ln n + \ln\dfrac{x_n}{n} = \ln n + o(1)$, car $\dfrac{x_n}{n} \longrightarrow 1$ ; donc $x_n = n - 2\ln n + o(1)$.
3. **Lire** : $x_n - n \sim -2\ln n \longrightarrow -\infty$ (figure) ; l'écriture $n - \ln n + o(\ln n)$ donnerait $x_n - n \sim -\ln n$, ce qui est faux.

::: resultat
Justes : $x_n \le n$ ; $x_n \sim n$ ; $x_n = n - 2\ln n + o(1)$.
:::

::: attention Erreur fréquente
Déduire $x_n - n \longrightarrow 0$ de $x_n \sim n$ : l'équivalence ne contrôle que le quotient ; ici, la différence tend vers $-\infty$.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Le terme suivant du développement",
            "partie": _V,
            "enonce": r"On écrit $x_n = n - 2\ln n + t_n$, avec $t_n \longrightarrow 0$. Quel est un équivalent de $t_n$ ?",
            "choix": [r"$\dfrac{4\ln n}{n}$", r"$-\dfrac{4\ln n}{n}$", r"$\dfrac{2\ln n}{n}$", r"$\dfrac{4}{n}$"],
            "bonne": 0,
            "explication": r"""1. **L'équation vérifiée par $t_n$** : $x_n = n - \ln\left(1 + x_n^2\right)$ donne $t_n = 2\ln n - 2\ln x_n - \ln\left(1 + \dfrac{1}{x_n^2}\right) = -2\ln\dfrac{x_n}{n} - \ln\left(1 + \dfrac{1}{x_n^2}\right)$.
2. **Réinjecter** : $\dfrac{x_n}{n} = 1 - \dfrac{2\ln n}{n} + \dfrac{t_n}{n}$ tend vers $1$, donc $\ln\dfrac{x_n}{n} \sim -\dfrac{2\ln n}{n}$ ; et $\ln\left(1 + \dfrac{1}{x_n^2}\right) \sim \dfrac{1}{n^2}$, négligeable devant $\dfrac{\ln n}{n}$.
3. **Conclure** : $t_n = \dfrac{4\ln n}{n} + o\left(\dfrac{\ln n}{n}\right)$ ; numériquement, le quotient de $t_n$ par $\dfrac{4\ln n}{n}$ vaut environ $1{,}005$ pour $n = 1\,000$ (figure).

::: resultat
$t_n \sim \dfrac{4\ln n}{n}$ : $x_n = n - 2\ln n + \dfrac{4\ln n}{n} + o\left(\dfrac{\ln n}{n}\right)$.
:::

::: attention Erreur fréquente
Perdre le signe du facteur $-2$ devant $\ln\dfrac{x_n}{n}$ : $t_n$ est positif, car $x_n$ dépasse légèrement $n - 2\ln n$.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
