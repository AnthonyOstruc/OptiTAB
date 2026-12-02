# -*- coding: utf-8 -*-
"""Quiz 4 « Épreuve de synthèse » du chapitre « Calcul intégral » (notion 89) : une suite d'intégrales.

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
I_n = ∫_0^1 x^n e^(-x) dx (autre suite que l'exemple du cours). Vérifications : verif_quiz.py.
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : une suite d'intégrales",
    "intro": "Une épreuve type bac en 8 questions : calcul, positivité, intégration par parties, monotonie, encadrement et limite.",
    "duree": 25,
    "parties": [
        "Intégrale, aire et primitive",
        "Propriétés et encadrements",
        "Intégration par parties",
    ],
    "contexte": r"""Pour tout entier naturel $n$, on pose

$$I_n = \int_0^1 x^{n}\,e^{-x}\,\mathrm{d}x.$$

On calcule les premiers termes, on établit une relation entre $I_{n+1}$ et $I_n$, puis on étudie le sens de variation et la limite de la suite $(I_n)$.""",
    "questions": [
        {
            "id": "x1",
            "type": "saisie",
            "niveau": "Découverte",
            "theme": "Premier terme",
            "partie": "Intégrale, aire et primitive",
            "enonce": r"Calculer la valeur exacte de $I_0 = \displaystyle\int_0^1 e^{-x}\,\mathrm{d}x$.",
            "nature": "nombre",
            "reponses": ["1-1/e"],
            "placeholder": "valeur exacte",
            "acceptees": ["1-1/e", "1-e^(-1)", "1-exp(-1)", "(e-1)/e"],
            "refusees": ["1/e", "e-1", "1", "1/e-1"],
            "explication": r"""Une primitive de $e^{-x}$ est $-e^{-x}$ (forme $e^{ax}$ avec $a = -1$).

$$I_0 = \big[-e^{-x}\big]_0^1 = -e^{-1} - \left(-e^{0}\right)$$

::: resultat
$I_0 = 1 - \dfrac{1}{e} \approx 0{,}632$
:::

::: attention Erreur fréquente
Prendre $e^{-x}$ comme primitive de $e^{-x}$ : on obtient $\frac{1}{e} - 1 \lt 0$, impossible pour l'intégrale d'une fonction positive.
:::""",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Positivité",
            "partie": "Propriétés et encadrements",
            "enonce": r"Pour tout entier naturel $n$, $I_n \ge 0$.",
            "reponse": True,
            "explication": r"""Pour $x \in [0\,;1]$, $x^{n} \ge 0$ et $e^{-x} \gt 0$ : la fonction intégrée est positive, et les bornes $0 \le 1$ sont dans l'ordre croissant.

::: resultat
Vrai : par positivité de l'intégrale, $I_n \ge 0$.
:::""",
        },
        {
            "id": "x3",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Relation de récurrence",
            "partie": "Intégration par parties",
            "enonce": r"Remettre dans l'ordre la démonstration de $I_{n+1} = (n + 1)\,I_n - \dfrac{1}{e}$.",
            "etapes": [
                r"On pose $u(x) = x^{n+1}$ et $v'(x) = e^{-x}$, donc $u'(x) = (n + 1)x^{n}$ et $v(x) = -e^{-x}$.",
                r"$I_{n+1} = \big[-x^{n+1}e^{-x}\big]_0^1 + (n + 1)\displaystyle\int_0^1 x^{n}e^{-x}\,\mathrm{d}x$",
                r"$\big[-x^{n+1}e^{-x}\big]_0^1 = -e^{-1} - 0 = -\dfrac{1}{e}$",
                r"Donc $I_{n+1} = (n + 1)\,I_n - \dfrac{1}{e}$.",
            ],
            "explication": r"""Intégration par parties : on dérive la puissance $x^{n+1}$ (son degré baisse) et on primitive $e^{-x}$. Le « $-$ » de la formule et celui de $v(x) = -e^{-x}$ donnent un « $+$ ».

::: resultat
$I_{n+1} = (n + 1)\,I_n - \dfrac{1}{e}$ pour tout entier naturel $n$.
:::

::: attention Erreur fréquente
Oublier l'un des deux signes « $-$ » : on obtiendrait $-(n + 1)I_n$, ce qui rendrait $I_{n+1}$ négatif.
:::""",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Calcul de I₁",
            "partie": "Intégration par parties",
            "enonce": r"En déduire la valeur exacte de $I_1$.",
            "nature": "nombre",
            "reponses": ["1-2/e"],
            "placeholder": "valeur exacte",
            "acceptees": ["1-2/e", "1-2e^(-1)", "(e-2)/e", "1-2*exp(-1)"],
            "refusees": ["1-1/e", "1/e", "2/e", "1-3/e"],
            "explication": r"""Avec $n = 0$ : $I_1 = 1 \times I_0 - \dfrac{1}{e} = 1 - \dfrac{1}{e} - \dfrac{1}{e}$.

::: resultat
$I_1 = 1 - \dfrac{2}{e} \approx 0{,}264$
:::""",
        },
        {
            "id": "x5",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "Sens de variation",
            "partie": "Propriétés et encadrements",
            "enonce": r"La suite $(I_n)$ est décroissante.",
            "reponse": True,
            "explication": r"""Pour $x \in [0\,;1]$, $x^{n+1} = x \times x^{n} \le x^{n}$, donc $x^{n+1}e^{-x} \le x^{n}e^{-x}$.

Par croissance de l'intégrale (bornes $0 \le 1$) : $I_{n+1} \le I_n$.

::: resultat
Vrai : $(I_n)$ est décroissante.
:::

::: attention Erreur fréquente
Croire que $x^{n+1} \ge x^{n}$ : c'est vrai pour $x \ge 1$, mais faux sur $[0\,;1]$.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Encadrement",
            "partie": "Propriétés et encadrements",
            "enonce": r"Pour $x \in [0\,;1]$, on a $\dfrac{1}{e} \le e^{-x} \le 1$. On en déduit que, pour tout entier naturel $n$ :",
            "choix": [
                r"$\dfrac{1}{e(n + 1)} \le I_n \le \dfrac{1}{n + 1}$",
                r"$\dfrac{1}{n + 1} \le I_n \le \dfrac{e}{n + 1}$",
                r"$I_n = \dfrac{1}{n + 1}$",
                r"$\dfrac{1}{e} \le I_n \le 1$",
            ],
            "bonne": 0,
            "explication": r"""On multiplie par $x^{n} \ge 0$ : $\dfrac{x^{n}}{e} \le x^{n}e^{-x} \le x^{n}$, puis on intègre sur $[0\,;1]$, avec $\displaystyle\int_0^1 x^{n}\,\mathrm{d}x = \frac{1}{n + 1}$.

::: resultat
$\dfrac{1}{e(n + 1)} \le I_n \le \dfrac{1}{n + 1}$ pour tout entier naturel $n$.
:::

::: attention Erreur fréquente
Intégrer l'encadrement de $e^{-x}$ sans le multiplier par $x^{n}$ : on obtient $\frac{1}{e} \le \ldots \le 1$, qui ne concerne pas $I_n$ (dès $n = 1$, $I_1 \approx 0{,}26 \lt \frac{1}{e}$).
:::""",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Limite",
            "partie": "Propriétés et encadrements",
            "enonce": r"Déterminer $\lim\limits_{n \to +\infty} I_n$.",
            "nature": "nombre",
            "reponses": ["0"],
            "placeholder": "un nombre",
            "acceptees": ["0", "0,0"],
            "refusees": ["1", "1/e", "+infini", "1-1/e"],
            "explication": r"""$\dfrac{1}{e(n + 1)}$ et $\dfrac{1}{n + 1}$ tendent vers $0$ : par le théorème des gendarmes, $I_n$ aussi.

::: resultat
$\lim\limits_{n \to +\infty} I_n = 0$
:::

::: attention Erreur fréquente
Conclure seulement « décroissante et minorée par $0$ » : cela prouve la convergence, mais pas que la limite vaut $0$ ; il faut l'encadrement.
:::""",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Synthèse",
            "partie": "Intégration par parties",
            "enonce": r"Cocher les affirmations **vraies**.",
            "choix": [
                r"$I_2 = 2 - \dfrac{5}{e}$.",
                r"$I_n \gt 0$ pour tout entier naturel $n$.",
                r"$\lim\limits_{n \to +\infty} (n + 1)\,I_n = \dfrac{1}{e}$.",
                r"La suite $(I_n)$ est croissante.",
                r"$I_1 = \dfrac{1}{2}$.",
            ],
            "bonnes": [0, 1, 2],
            "explication": r"""- $I_2 = 2I_1 - \dfrac{1}{e} = 2 - \dfrac{4}{e} - \dfrac{1}{e} = 2 - \dfrac{5}{e}$.
- $I_n \ge \dfrac{1}{e(n + 1)} \gt 0$.
- La relation donne $(n + 1)I_n = I_{n+1} + \dfrac{1}{e}$ ; comme $I_{n+1} \to 0$, la limite vaut $\dfrac{1}{e}$.
- $(I_n)$ est décroissante, et $I_1 = 1 - \frac{2}{e} \approx 0{,}26$.

::: resultat
Vraies : $I_2 = 2 - \frac{5}{e}$, $I_n \gt 0$ et $(n + 1)I_n \to \frac{1}{e}$.
:::

::: attention Erreur fréquente
Penser que $(n + 1)I_n$ tend vers $0$ parce que $I_n \to 0$ : c'est une forme « $\infty \times 0$ », la relation de récurrence permet de conclure.
:::""",
        },
    ],
}
