# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Polynômes et fractions rationnelles » (MPSI, 467).
Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
Le polynôme P = X⁴ − 2X³ + 2X² − 2X + 1 = (X − 1)²(X² + 1) : racine évidente (Horner), racine double par
P'(1) = 0, degré de P(X²) − P², factorisation dans ℝ[X] et ℂ[X], PGCD avec quatre polynômes, somme des
1/(2 − z) par P'/P, fraction (X² − 1)/P et partie entière de X⁵/P, reste de la division par X(X − 1)(X − 2)
par interpolation de Lagrange.
Données différentes du cours et des exercices. Tous les calculs sont refaits par verif_quiz.py.
"""
PARTIES = [
    "L’anneau $\\mathbb{K}[X]$",
    "Divisibilité et division euclidienne",
    "Fonctions polynomiales et racines",
    "Dérivation",
    "Arithmétique dans $\\mathbb{K}[X]$",
    "Polynômes irréductibles de $\\mathbb{C}[X]$ et de $\\mathbb{R}[X]$",
    "Interpolation de Lagrange",
    "Fractions rationnelles",
    "Décomposition en éléments simples",
]
_I, _II, _III, _IV, _V, _VI, _VII, _VIII, _IX = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : étude complète d'un polynôme de degré 4",
    "intro": "Une épreuve en 8 questions : racines et multiplicités, degré d'un composé, factorisation dans ℝ[X] et ℂ[X], PGCD, dérivée logarithmique, fractions rationnelles et interpolation de Lagrange.",
    "duree": 25,
    "parties": [_I, _III, _IV, _V, _VI, _VII, _VIII, _IX],
    "contexte": r"""On considère le polynôme $P = X^4 - 2X^3 + 2X^2 - 2X + 1$ de $\mathbb{R}[X]$.
L'épreuve étudie ses racines et leurs multiplicités, sa factorisation, ses PGCD avec d'autres polynômes, puis des fractions rationnelles construites à partir de $P$.""",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Une racine évidente",
            "partie": _III,
            "enonce": r"Lequel de ces nombres est racine de $P$ ?",
            "choix": [r"$1$", r"$-1$", r"$2$", r"$0$"],
            "bonne": 0,
            "explication": r"""1. **Méthode de Horner en $1$** : avec les coefficients $1$, $-2$, $2$, $-2$, $1$, on obtient successivement $1$, $-1$, $1$, $-1$ et enfin $0$ (figure).
2. **Les autres valeurs** : $P(-1) = 1 + 2 + 2 + 2 + 1 = 8$, $P(2) = 16 - 16 + 8 - 4 + 1 = 5$ et $P(0) = 1$.
3. **Conséquence** : $P(1) = 0$, donc $X - 1$ divise $P$ ; le tableau de Horner donne aussi le quotient, $X^3 - X^2 + X - 1$.

::: resultat
$1$ est racine de $P$.
:::

::: attention Erreur fréquente
Calculer $P(-1)$ sans changer le signe des termes de degré impair : on retrouverait la somme des coefficients, $0$, et l'on croirait à tort que $-1$ est racine.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Une racine multiple",
            "partie": _IV,
            "enonce": r"$P'(1) = 0$ ; la racine $1$ de $P$ est donc une racine multiple.",
            "reponse": True,
            "explication": r"""1. **Le polynôme dérivé** : $P' = 4X^3 - 6X^2 + 4X - 2$, donc $P'(1) = 4 - 6 + 4 - 2 = 0$.
2. **Le critère** : $a$ est racine multiple de $P$ si et seulement si $P(a) = P'(a) = 0$ ; ici $P(1) = 0$ et $P'(1) = 0$.
3. **Graphiquement** : la courbe de $P$ touche l'axe des abscisses en $1$ sans le traverser (figure) ; comme $P''(1) = 12 - 12 + 4 = 4 \ne 0$, la racine est exactement double.

::: resultat
Vrai : $P(1) = P'(1) = 0$, donc $1$ est racine multiple de $P$ (double, car $P''(1) = 4$).
:::

::: attention Erreur fréquente
Conclure avec $P'(1) = 0$ seul : il faut aussi $P(1) = 0$, car un point où $P'$ s'annule n'est pas forcément une racine de $P$.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Degré d'un composé",
            "partie": _I,
            "enonce": r"Quel est le degré du polynôme $P(X^2) - P^2$ ?",
            "nature": "nombre",
            "reponses": ["7"],
            "acceptees": ["7"],
            "refusees": ["8", "16", "6", "4"],
            "tolerance": 0,
            "placeholder": "degré",
            "explication": r"""1. **Les termes de plus haut degré** : $P(X^2) = X^8 - 2X^6 + \dots$, composé de degré $4 \times 2 = 8$, et $P^2 = X^8 - 4X^7 + \dots$, produit de degré $4 + 4 = 8$ (figure).
2. **La compensation** : les termes en $X^8$ s'annulent ; $P(X^2)$ n'a pas de terme en $X^7$, celui de $P^2$ vaut $2 \times 1 \times (-2) = -4$.
3. **Conclusion** : $P(X^2) - P^2 = 4X^7 + \dots$, de degré $7$.

::: resultat
$\deg\left(P(X^2) - P^2\right) = 7$.
:::

::: attention Erreur fréquente
Répondre $8$ sans voir que les termes dominants se compensent, ou confondre $P(X^2)$, le composé, avec $P^2$, le produit.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Factorisation dans ℝ[X] et dans ℂ[X]",
            "partie": _VI,
            "enonce": r"Remettre dans l'ordre les étapes de la factorisation de $P$.",
            "etapes": [
                r"$P(1) = P'(1) = 0$ et $P''(1) = 4 \ne 0$ : $1$ est racine double.",
                r"Division par $(X - 1)^2$ : $P = (X - 1)^2(X^2 + 1)$.",
                r"$X^2 + 1$, de discriminant $-4$, est irréductible dans $\mathbb{R}[X]$.",
                r"Dans $\mathbb{C}[X]$ : $P = (X - 1)^2(X - \mathrm{i})(X + \mathrm{i})$.",
            ],
            "explication": r"""1. **La racine double** : on a vu $P(1) = P'(1) = 0$, et $P''(1) = 4 \ne 0$.
2. **Le quotient** : $(X - 1)^2 = X^2 - 2X + 1$ et $P = (X^2 - 2X + 1)(X^2 + 1)$ ; le trinôme $X^2 + 1$ a un discriminant négatif, c'est donc la décomposition dans $\mathbb{R}[X]$ (figure).
3. **Dans $\mathbb{C}[X]$** : $X^2 + 1 = (X - \mathrm{i})(X + \mathrm{i})$ ; les racines de $P$ sont $1$ (double), $\mathrm{i}$ et $-\mathrm{i}$ (simples).

::: resultat
$P = (X - 1)^2(X^2 + 1)$ dans $\mathbb{R}[X]$, et $P = (X - 1)^2(X - \mathrm{i})(X + \mathrm{i})$ dans $\mathbb{C}[X]$.
:::

::: attention Erreur fréquente
Garder le facteur $X^2 + 1$ dans la décomposition de $\mathbb{C}[X]$ : il y est réductible, car seuls les polynômes de degré $1$ sont irréductibles dans $\mathbb{C}[X]$.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "associer",
            "niveau": "Entraînement",
            "theme": "PGCD avec P",
            "partie": _V,
            "enonce": r"Associer chaque polynôme $Q$ au PGCD $P \wedge Q$.",
            "gauche": [r"$P'$", r"$X^3 + X$", r"$X + 1$", r"$(X - 1)^3$"],
            "droite": [r"$X - 1$", r"$X^2 + 1$", r"$1$", r"$(X - 1)^2$"],
            "explication": r"""1. **La méthode** : avec $P = (X - 1)^2(X^2 + 1)$, le PGCD est le produit des facteurs irréductibles communs, chacun à la plus petite de ses deux puissances (figure).
2. **Trois calculs directs** : $X^3 + X = X(X^2 + 1)$ donne $X^2 + 1$ ; $X + 1$ ne divise pas $P$, car $P(-1) = 8$, d'où le PGCD $1$ ; $(X - 1)^3$ partage avec $P$ le facteur $(X - 1)^2$.
3. **Le cas de $P'$** : $P' = 2(X - 1)(2X^2 - X + 1)$, et $2X^2 - X + 1$ ne s'annule ni en $\mathrm{i}$ ni en $-\mathrm{i}$ : $P \wedge P' = X - 1$. La racine double de $P$ est simple pour $P'$.

::: resultat
$P' \to X - 1$ ; $X^3 + X \to X^2 + 1$ ; $X + 1 \to 1$ ; $(X - 1)^3 \to (X - 1)^2$.
:::

::: attention Erreur fréquente
Prendre la plus grande puissance commune : avec $(X - 1)^3$, le PGCD est $(X - 1)^2$, et non $(X - 1)^3$, qui ne divise pas $P$.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Dérivée logarithmique",
            "partie": _IX,
            "enonce": r"On note $z_1$, $z_2$, $z_3$, $z_4$ les racines complexes de $P$, comptées avec multiplicité. Que vaut $\sum_{k=1}^{4} \dfrac{1}{2 - z_k}$ ?",
            "nature": "nombre",
            "reponses": ["14/5"],
            "acceptees": ["14/5", "2,8", "2.8"],
            "refusees": ["5/14", "-14/5", "9/5", "14"],
            "placeholder": "valeur exacte",
            "explication": r"""1. **La dérivée logarithmique** : $\dfrac{P'}{P} = \dfrac{2}{X - 1} + \dfrac{1}{X - \mathrm{i}} + \dfrac{1}{X + \mathrm{i}} = \sum_{k=1}^{4} \dfrac{1}{X - z_k}$, la racine double comptant deux fois (figure).
2. **En $2$** : la somme cherchée vaut $\dfrac{P'(2)}{P(2)}$, avec $P'(2) = 32 - 24 + 8 - 2 = 14$ et $P(2) = 5$.
3. **Contrôle direct** : $2 \times \dfrac{1}{2 - 1} + \dfrac{1}{2 - \mathrm{i}} + \dfrac{1}{2 + \mathrm{i}} = 2 + \dfrac{4}{5} = \dfrac{14}{5}$.

::: resultat
$\sum_{k=1}^{4} \dfrac{1}{2 - z_k} = \dfrac{14}{5}$.
:::

::: attention Erreur fréquente
Compter la racine double une seule fois : on trouverait $1 + \dfrac{4}{5} = \dfrac{9}{5}$.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Une fraction de dénominateur P",
            "partie": _VIII,
            "enonce": r"On pose $F = \dfrac{X^2 - 1}{P}$. Cocher les affirmations vraies.",
            "choix": [
                r"La forme irréductible de $F$ est $\dfrac{X + 1}{(X - 1)(X^2 + 1)}$.",
                r"$1$ est un pôle double de $F$.",
                r"$-1$ est un zéro de $F$.",
                r"$\deg F = -2$.",
                r"La partie entière de $\dfrac{X^5}{P}$ est $X - 2$.",
            ],
            "bonnes": [0, 2, 3],
            "explication": r"""1. **Simplifier** : $X^2 - 1 = (X - 1)(X + 1)$ et $P = (X - 1)^2(X^2 + 1)$ ; après simplification par $X - 1$, $F = \dfrac{X + 1}{(X - 1)(X^2 + 1)}$, forme irréductible, car $-1$ n'annule pas le dénominateur (figure).
2. **Zéro, pôle, degré** : le zéro est $-1$ ; le seul pôle réel, $1$, est **simple** après simplification ; $\deg F = 2 - 4 = -2$.
3. **Partie entière** : $X^5 = (X + 2)P + 2X^3 - 2X^2 + 3X - 2$, avec un reste de degré $3 \lt 4$ ; la partie entière de $\dfrac{X^5}{P}$ est donc $X + 2$.

::: resultat
Justes : la forme irréductible $\dfrac{X + 1}{(X - 1)(X^2 + 1)}$ ; le zéro $-1$ ; $\deg F = -2$.
:::

::: attention Erreur fréquente
Lire la multiplicité du pôle $1$ sur $P$, avant simplification : $F$ n'a en $1$ qu'un pôle simple.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Reste et interpolation de Lagrange",
            "partie": _VII,
            "enonce": r"Quel est le reste de la division euclidienne de $P$ par $X(X - 1)(X - 2)$ ?",
            "choix": [r"$3X^2 - 4X + 1$", r"$X^2 - 2X + 1$", r"$5X^2 - 6X + 1$", r"$2X^2 - 3X + 1$"],
            "bonne": 0,
            "explication": r"""1. **Le reste interpole $P$** : $P = X(X - 1)(X - 2)S + R$ avec $\deg R \le 2$ ; en $0$, $1$ et $2$, le premier terme s'annule, donc $R(0) = P(0) = 1$, $R(1) = P(1) = 0$ et $R(2) = P(2) = 5$.
2. **Lagrange** : $R$ est l'unique polynôme de $\mathbb{R}_2[X]$ qui prend ces valeurs : $R = 1 \times \dfrac{(X - 1)(X - 2)}{2} + 5 \times \dfrac{X(X - 1)}{2} = 3X^2 - 4X + 1$ (figure).
3. **Contrôle** : $P - R = X(X - 1)(X - 2)(X + 1)$, qui s'annule bien en $0$, $1$ et $2$.

::: resultat
Le reste est $3X^2 - 4X + 1$.
:::

::: attention Erreur fréquente
Vérifier seulement deux des trois conditions : plusieurs trinômes valent $1$ en $0$ et $0$ en $1$ ; seul $3X^2 - 4X + 1$ vaut aussi $5$ en $2$.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
