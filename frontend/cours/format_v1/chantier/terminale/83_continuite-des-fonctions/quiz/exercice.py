# -*- coding: utf-8 -*-
"""Quiz 4 « Épreuve de synthèse » du chapitre « Continuité des fonctions » (notion 83).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Importé par quiz.py (EXERCICE). Vérifications : verif_quiz.py.
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : une équation du troisième degré",
    "intro": "Une épreuve type bac en 8 questions : étude de fonction, théorème des valeurs intermédiaires, encadrement et dichotomie.",
    "duree": 25,
    "parties": ["Théorème des valeurs intermédiaires", "Méthode par dichotomie", "Méthodes du bac"],
    "contexte": r"""On considère la fonction $g$ définie sur $[0\,;+\infty[$ par

$$g(x) = x^{3} + 3x - 5.$$

On étudie l'équation $g(x) = 0$ : existence et unicité d'une solution $\alpha$, encadrement, puis approximation par dichotomie.""",
    "contexte_figure": "ex_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Dérivée",
            "partie": "Méthodes du bac",
            "enonce": r"Pour tout $x \ge 0$, $g'(x)$ est égal à :",
            "choix": [r"$3x^{2} + 3$", r"$3x^{2}$", r"$3x^{2} + 3x$", r"$x^{2} + 3$"],
            "bonne": 0,
            "explication": r"""On dérive terme à terme : $(x^{3})' = 3x^{2}$, $(3x)' = 3$ et la constante $-5$ a pour dérivée $0$.

::: resultat
$g'(x) = 3x^{2} + 3$
:::""",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Sens de variation",
            "partie": "Méthodes du bac",
            "enonce": r"La fonction $g$ est strictement croissante sur $[0\,;+\infty[$.",
            "reponse": True,
            "explication": r"""$g'(x) = 3x^{2} + 3$ est une somme d'un carré (positif) multiplié par $3$ et de $3$ : $g'(x) \ge 3 \gt 0$.

::: resultat
Vrai : $g' \gt 0$, donc $g$ est strictement croissante sur $[0\,;+\infty[$.
:::""",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Valeurs",
            "partie": "Théorème des valeurs intermédiaires",
            "enonce": r"Calculer $g(1)$.",
            "nature": "nombre",
            "reponses": ["-1"],
            "placeholder": "un nombre",
            "acceptees": ["-1", "1+3-5"],
            "refusees": ["1", "-5", "9", "0"],
            "explication": r"""On remplace $x$ par $1$ : $g(1) = 1^{3} + 3 \times 1 - 5 = 1 + 3 - 5$.

::: resultat
$g(1) = -1$ (et de même $g(2) = 8 + 6 - 5 = 9$).
:::""",
        },
        {
            "id": "x4",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Rédaction du corollaire",
            "partie": "Théorème des valeurs intermédiaires",
            "enonce": r"Remettre dans l'ordre la démonstration : l'équation $g(x) = 0$ a une unique solution $\alpha$ dans $[1\,;2]$.",
            "etapes": [
                r"$g$ est dérivable, donc continue, sur $[1\,;2]$.",
                r"$g$ est strictement croissante sur $[1\,;2]$, car $g'(x) \gt 0$.",
                r"$g(1) = -1 \lt 0$ et $g(2) = 9 \gt 0$ : $0$ est compris entre $g(1)$ et $g(2)$.",
                r"D'après le corollaire du TVI, $g(x) = 0$ a une unique solution $\alpha$ dans $[1\,;2]$.",
            ],
            "explication": r"""Rédaction type : continuité, stricte monotonie, valeurs aux bornes, conclusion avec le corollaire du théorème des valeurs intermédiaires.

::: resultat
Continue → strictement croissante → $0$ entre $g(1)$ et $g(2)$ → unique solution $\alpha$.
:::""",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Encadrement",
            "partie": "Méthodes du bac",
            "enonce": r"On calcule $g(1{,}1) \approx -0{,}369$ et $g(1{,}2) \approx 0{,}328$. Dans quel intervalle se trouve $\alpha$ ?",
            "choix": [r"$]1\,;1{,}1[$", r"$]1{,}1\,;1{,}2[$", r"$]1{,}2\,;1{,}3[$", r"$]1{,}5\,;2[$"],
            "bonne": 1,
            "explication": r"""$g$ est strictement croissante et $g(1{,}1) \lt 0 \lt g(1{,}2)$ : la solution de $g(x) = 0$ est entre $1{,}1$ et $1{,}2$.

::: resultat
$1{,}1 \lt \alpha \lt 1{,}2$ : encadrement de $\alpha$ à $10^{-1}$ près.
:::

::: attention Erreur fréquente
Choisir l'intervalle où les valeurs de $g$ sont proches de $0$ sans contrôler le **changement de signe**.
:::""",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Signe de g",
            "partie": "Méthodes du bac",
            "enonce": r"Cocher les affirmations **vraies**.",
            "choix": [
                r"$g(x) \lt 0$ pour tout $x \in [0\,;\alpha[$.",
                r"$g(x) \gt 0$ pour tout $x \in \,]\alpha\,;+\infty[$.",
                r"$g(x) \ge 0$ pour tout $x \ge 0$.",
                r"$g(1{,}5) \lt 0$.",
            ],
            "bonnes": [0, 1],
            "explication": r"""$g$ est strictement croissante et s'annule en $\alpha$ : elle est négative avant $\alpha$, positive après.

- $g(0) = -5 \lt 0$ : $g$ n'est pas positive partout.
- $1{,}5 \gt \alpha$, donc $g(1{,}5) \gt 0$ : en effet $g(1{,}5) = 3{,}375 + 4{,}5 - 5 = 2{,}875$.

::: resultat
$g(x) \lt 0$ sur $[0\,;\alpha[$ et $g(x) \gt 0$ sur $]\alpha\,;+\infty[$.
:::""",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Dichotomie",
            "partie": "Méthode par dichotomie",
            "enonce": r"On applique la dichotomie à $g$ en partant de $[1\,;2]$. Combien d'étapes faut-il au minimum pour un intervalle d'amplitude **inférieure à $0{,}001$** ?",
            "nature": "nombre",
            "reponses": ["10"],
            "placeholder": "un entier",
            "acceptees": ["10"],
            "refusees": ["9", "1000", "11", "3"],
            "explication": r"""Après $n$ étapes, l'amplitude vaut $\dfrac{2 - 1}{2^{n}} = \dfrac{1}{2^{n}}$. On veut $2^{n} \gt 1\,000$.

$2^{9} = 512$ et $2^{10} = 1\,024$.

::: resultat
Il faut $10$ étapes : on obtient alors $\alpha \approx 1{,}154$ à $10^{-3}$ près.
:::""",
        },
        {
            "id": "x8",
            "type": "vf",
            "niveau": "Approfondissement",
            "theme": "Équation équivalente",
            "partie": "Méthodes du bac",
            "enonce": r"$\alpha$ est aussi solution de l'équation $x = \dfrac{5 - x^{3}}{3}$.",
            "reponse": True,
            "explication": r"""On transforme l'équation $g(x) = 0$ :

$$
\begin{aligned}
x^{3} + 3x - 5 = 0 &\iff 3x = 5 - x^{3} \\
&\iff x = \frac{5 - x^{3}}{3}
\end{aligned}
$$

Les deux équations ont les mêmes solutions : $\alpha$ est un **point fixe** de $x \mapsto \dfrac{5 - x^{3}}{3}$.

::: resultat
Vrai : $g(\alpha) = 0 \iff \alpha = \dfrac{5 - \alpha^{3}}{3}$.
:::""",
        },
    ],
}
