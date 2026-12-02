# -*- coding: utf-8 -*-
"""Quiz 4 « Épreuve de synthèse » du chapitre « Limites des fonctions » (notion 82) : étude des limites d'une fonction rationnelle.

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Vérifications : verif_quiz.py.
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : limites et asymptotes d'une fonction",
    "intro": "Une épreuve type bac en 8 questions : ensemble de définition, limites aux bornes, asymptotes et composition.",
    "duree": 25,
    "parties": ["Limite infinie en un réel", "Opérations sur les limites", "Fonction composée", "Méthodes du bac"],
    "contexte": r"""On considère la fonction $f$ définie par

$$f(x) = \frac{2x^{2} - 1}{x^{2} - 4}.$$

On note $\mathcal{C}_f$ sa courbe représentative. On étudie les limites de $f$ aux bornes de son ensemble de définition et les asymptotes de $\mathcal{C}_f$.""",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Ensemble de définition",
            "partie": "Méthodes du bac",
            "enonce": r"Quel est l'ensemble de définition de $f$ ?",
            "choix": [r"$\mathbb{R} \setminus \{-2\,;2\}$", r"$\mathbb{R} \setminus \{4\}$", r"$\mathbb{R} \setminus \{2\}$", r"$\mathbb{R}$"],
            "bonne": 0,
            "explication": r"""$f(x)$ existe quand le dénominateur ne s'annule pas : $x^{2} - 4 = 0 \iff x^{2} = 4 \iff x = -2$ ou $x = 2$.

::: resultat
$f$ est définie sur $\mathbb{R} \setminus \{-2\,;2\}$.
:::

::: attention Erreur fréquente
Oublier la valeur négative : $x^{2} = 4$ a **deux** solutions.
:::""",
        },
        {
            "id": "x2",
            "type": "saisie",
            "niveau": "Découverte",
            "theme": "Limite en l'infini",
            "partie": "Opérations sur les limites",
            "enonce": r"Donner $\lim\limits_{x \to +\infty} f(x)$.",
            "nature": "nombre",
            "reponses": ["2"],
            "placeholder": "un nombre",
            "acceptees": ["2", "2,0", "4/2"],
            "refusees": ["1/4", "-1/4", "0", "1"],
            "explication": r"""Quotient de polynômes : limite du quotient des termes de plus haut degré, $\dfrac{2x^{2}}{x^{2}} = 2$.

::: resultat
$\lim\limits_{x \to +\infty} f(x) = 2$ ; de même en $-\infty$. La droite $y = 2$ est asymptote horizontale.
:::""",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Limite en 2 à droite",
            "partie": "Limite infinie en un réel",
            "enonce": r"Que vaut $\lim\limits_{x \to 2^{+}} f(x)$ ?",
            "choix": [r"$+\infty$", r"$-\infty$", r"$\dfrac{7}{4}$", r"$0$"],
            "bonne": 0,
            "explication": r"""Le numérateur tend vers $2 \times 4 - 1 = 7$. Pour $x \gt 2$, $x^{2} - 4 \gt 0$ : le dénominateur tend vers $0$ en restant **positif**.

::: resultat
$\lim\limits_{x \to 2^{+}} f(x) = +\infty$
:::""",
        },
        {
            "id": "x4",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "Limite en 2 à gauche",
            "partie": "Limite infinie en un réel",
            "enonce": r"$\lim\limits_{x \to 2^{-}} f(x) = +\infty$.",
            "reponse": False,
            "explication": r"""Pour $x$ un peu inférieur à $2$ (et supérieur à $-2$), $x^{2} \lt 4$ : le dénominateur tend vers $0$ en restant **négatif**, et le numérateur vers $7 \gt 0$.

::: resultat
Faux : $\lim\limits_{x \to 2^{-}} f(x) = -\infty$.
:::

::: attention Erreur fréquente
Recopier la limite à droite : à gauche et à droite de $2$, le dénominateur n'a pas le même signe.
:::""",
        },
        {
            "id": "x5",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Rédiger une limite infinie",
            "partie": "Limite infinie en un réel",
            "enonce": r"Remettre dans l'ordre la justification de $\lim\limits_{x \to 2^{+}} f(x) = +\infty$.",
            "etapes": [
                r"Quand $x \to 2$, $2x^{2} - 1 \to 7$ et $x^{2} - 4 \to 0$.",
                r"Pour $x \gt 2$, $x^{2} - 4 \gt 0$ : le dénominateur tend vers $0$ en restant positif.",
                r"Un nombre proche de $7$ divisé par un petit nombre positif est très grand.",
                r"Donc $\lim\limits_{x \to 2^{+}} f(x) = +\infty$ : la droite $x = 2$ est asymptote verticale.",
            ],
            "explication": r"""Rédaction type d'une limite infinie en un réel : limites du numérateur et du dénominateur, **signe** du dénominateur, puis conclusion et asymptote.

::: resultat
Limites séparées → signe du dénominateur → quotient → conclusion.
:::""",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Asymptotes",
            "partie": "Méthodes du bac",
            "enonce": r"Cocher les droites **asymptotes** à $\mathcal{C}_f$.",
            "choix": [r"$x = 2$", r"$x = -2$", r"$y = 2$", r"$y = \dfrac{1}{4}$", r"$x = 4$"],
            "bonnes": [0, 1, 2],
            "explication": r"""- $x = 2$ et $x = -2$ : $f$ tend vers l'infini en ces valeurs interdites (le numérateur vaut $7 \neq 0$ en $\pm 2$).
- $y = 2$ : limite de $f$ en $\pm\infty$.
- $y = \frac{1}{4}$ : c'est seulement $f(0) = \dfrac{-1}{-4}$, pas une asymptote.
- $x = 4$ : $4$ n'annule pas le dénominateur (c'est $x^{2} = 4$ qui compte).

::: resultat
Asymptotes : $x = -2$, $x = 2$ et $y = 2$.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Vitesse d'approche",
            "partie": "Opérations sur les limites",
            "enonce": r"Montrer que $f(x) - 2 = \dfrac{7}{x^{2} - 4}$, puis donner $\lim\limits_{x \to +\infty} x^{2}\,\big(f(x) - 2\big)$.",
            "nature": "nombre",
            "reponses": ["7"],
            "placeholder": "un nombre",
            "acceptees": ["7", "7,0", "14/2"],
            "refusees": ["0", "2", "-7", "1"],
            "explication": r"""$$
\begin{aligned}
f(x) - 2 &= \frac{2x^{2} - 1 - 2\left(x^{2} - 4\right)}{x^{2} - 4} \\
&= \frac{7}{x^{2} - 4}
\end{aligned}
$$

Donc $x^{2}\big(f(x) - 2\big) = \dfrac{7x^{2}}{x^{2} - 4}$, quotient de polynômes de limite $\dfrac{7x^{2}}{x^{2}} = 7$.

::: resultat
$\lim\limits_{x \to +\infty} x^{2}\big(f(x) - 2\big) = 7$ : de plus $f(x) - 2 \gt 0$ pour $x \gt 2$, donc $\mathcal{C}_f$ est au-dessus de son asymptote $y = 2$.
:::

::: attention Erreur fréquente
Conclure « $\infty \times 0 = 0$ » : c'est une forme indéterminée, il faut simplifier avant.
:::""",
        },
        {
            "id": "x8",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Composition",
            "partie": "Fonction composée",
            "enonce": r"Donner la valeur exacte de $\lim\limits_{x \to +\infty} e^{f(x)}$.",
            "nature": "nombre",
            "reponses": ["exp(2)"],
            "placeholder": "valeur exacte",
            "acceptees": ["e^2", "exp(2)", "e^(2)", "e*e"],
            "refusees": ["2", "+infini", "e", "e^(1/4)", "1"],
            "explication": r"""On pose $X = f(x)$ : quand $x \to +\infty$, $X \to 2$, et $\lim\limits_{X \to 2} e^{X} = e^{2}$.

::: resultat
$\lim\limits_{x \to +\infty} e^{f(x)} = e^{2}$
:::""",
        },
    ],
}
