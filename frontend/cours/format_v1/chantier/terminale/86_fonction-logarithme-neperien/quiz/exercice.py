# -*- coding: utf-8 -*-
"""Quiz 4 « Épreuve de synthèse » du chapitre « Fonction logarithme népérien » (notion 86) : étude de f(x) = x ln x − x.

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Vérifications : verif_quiz.py.
"""

EXERCICE = {
    "exercice": True,
    "titre": r"Épreuve de synthèse : étude de f(x) = x ln x − x",
    "intro": "Une épreuve type bac en 8 questions : calcul exact, dérivée, variations, limites aux bornes, équation et tangente.",
    "duree": 25,
    "parties": [
        "Propriétés algébriques",
        r"Étude de la fonction $\ln$",
        "Limites et croissances comparées",
        "Équations, inéquations et seuils",
        r"Étude d'une fonction avec $\ln$",
    ],
    "contexte": r"""On considère la fonction $f$ définie sur $]0\,;+\infty[$ par

$$f(x) = x\ln x - x.$$

On note $\mathcal{C}_f$ sa courbe représentative. On étudie $f$ : valeurs, dérivée, variations, limites aux bornes, équation $f(x) = 0$ et tangente.""",
    "questions": [
        {
            "id": "x1",
            "type": "saisie",
            "niveau": "Découverte",
            "theme": "Calcul exact",
            "partie": "Propriétés algébriques",
            "enonce": r"Calculer la valeur exacte de $f\left(e^{2}\right)$.",
            "nature": "nombre",
            "reponses": ["e^2"],
            "placeholder": "valeur exacte",
            "acceptees": ["e^2", "exp(2)", "e*e", "e²"],
            "refusees": ["2e^2", "0", "e", "2", "3e^2"],
            "explication": r"""$\ln\left(e^{2}\right) = 2$, donc

$$f\left(e^{2}\right) = e^{2} \times 2 - e^{2} = 2e^{2} - e^{2}$$

::: resultat
$f\left(e^{2}\right) = e^{2}$
:::

::: attention Erreur fréquente
Oublier de retrancher $e^{2}$ (on obtient $2e^{2}$) : $f(x)$ contient deux termes.
:::""",
        },
        {
            "id": "x2",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Dérivée",
            "partie": r"Étude de la fonction $\ln$",
            "enonce": r"Pour tout $x \gt 0$, $f'(x)$ est égal à :",
            "choix": [r"$\ln x$", r"$\ln x + 1$", r"$\dfrac{1}{x} - 1$", r"$x\ln x$"],
            "bonne": 0,
            "explication": r"""Produit $uv$ avec $u(x) = x$ et $v(x) = \ln x$ : $(x\ln x)' = 1 \times \ln x + x \times \dfrac{1}{x} = \ln x + 1$.

Puis on dérive $-x$ : $-1$.

$$f'(x) = \ln x + 1 - 1$$

::: resultat
$f'(x) = \ln x$
:::

::: attention Erreur fréquente
S'arrêter à $\ln x + 1$ en oubliant la dérivée du terme $-x$.
:::""",
        },
        {
            "id": "x3",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "Variations",
            "partie": r"Étude de la fonction $\ln$",
            "enonce": r"$f$ est décroissante sur $]0\,;1]$ et croissante sur $[1\,;+\infty[$.",
            "reponse": True,
            "explication": r"""$f'(x) = \ln x$ : négatif sur $]0\,;1]$, positif sur $[1\,;+\infty[$ (signe de $\ln x$).

::: resultat
Vrai : $f$ décroît sur $]0\,;1]$ puis croît sur $[1\,;+\infty[$.
:::""",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Minimum",
            "partie": r"Étude d'une fonction avec $\ln$",
            "enonce": r"Quelle est la valeur du minimum de $f$ sur $]0\,;+\infty[$ ?",
            "nature": "nombre",
            "reponses": ["-1"],
            "placeholder": "un nombre",
            "acceptees": ["-1", "-1,0", "1*0-1"],
            "refusees": ["1", "0", "-e", "e"],
            "explication": r"""D'après les variations, le minimum est atteint en $x = 1$ :

$$f(1) = 1 \times \ln 1 - 1 = 0 - 1$$

::: resultat
Le minimum de $f$ vaut $-1$, atteint en $x = 1$.
:::

::: attention Erreur fréquente
Répondre $1$ : c'est l'abscisse du minimum, pas sa valeur.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Limite en 0",
            "partie": "Limites et croissances comparées",
            "enonce": r"Que vaut $\lim\limits_{x \to 0^{+}} f(x)$ ?",
            "choix": [r"$0$", r"$-\infty$", r"$-1$", r"$+\infty$"],
            "bonne": 0,
            "explication": r"""Par croissance comparée, $\lim\limits_{x \to 0^{+}} x\ln x = 0$ ; et $\lim\limits_{x \to 0^{+}} x = 0$.

::: resultat
$\lim\limits_{x \to 0^{+}} f(x) = 0 - 0 = 0$ : la courbe part du point $(0\,;0)$, sans l'atteindre.
:::

::: attention Erreur fréquente
Répondre $-\infty$ parce que $\ln x \to -\infty$ : le facteur $x$ « l'emporte », $x\ln x \to 0$.
:::""",
        },
        {
            "id": "x6",
            "type": "ordre",
            "niveau": "Approfondissement",
            "theme": "Limite en +∞",
            "partie": "Limites et croissances comparées",
            "enonce": r"Remettre dans l'ordre le calcul de $\lim\limits_{x \to +\infty} f(x)$.",
            "etapes": [
                r"On a une forme indéterminée « $\infty - \infty$ » : on factorise par $x$.",
                r"$f(x) = x\,(\ln x - 1)$.",
                r"$\lim\limits_{x \to +\infty} x = +\infty$ et $\lim\limits_{x \to +\infty} (\ln x - 1) = +\infty$.",
                r"Par produit, $\lim\limits_{x \to +\infty} f(x) = +\infty$.",
            ],
            "explication": r"""Méthode : reconnaître la forme indéterminée, **factoriser** pour obtenir un produit, chercher la limite de chaque facteur, puis conclure.

::: resultat
$\lim\limits_{x \to +\infty} f(x) = +\infty$
:::

::: attention Erreur fréquente
Conclure directement « $+\infty - \infty = 0$ » : $\infty - \infty$ est une forme indéterminée.
:::""",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Équation",
            "partie": "Équations, inéquations et seuils",
            "enonce": r"Résoudre $f(x) = 0$ sur $]0\,;+\infty[$. Donner la solution exacte.",
            "nature": "nombre",
            "reponses": ["e"],
            "placeholder": "valeur exacte",
            "acceptees": ["e", "exp(1)", "e^1"],
            "refusees": ["0", "1", "-1", "e^2", "1/e"],
            "explication": r"""On factorise : $f(x) = x(\ln x - 1)$. Comme $x \gt 0$ :

$$
\begin{aligned}
f(x) = 0 &\iff \ln x - 1 = 0 \\
&\iff \ln x = 1 \iff x = e
\end{aligned}
$$

::: resultat
$S = \{e\}$ : $\mathcal{C}_f$ coupe l'axe des abscisses au point d'abscisse $e \approx 2{,}72$.
:::

::: attention Erreur fréquente
Garder $x = 0$ (produit nul) : $0$ n'appartient pas à l'ensemble de définition $]0\,;+\infty[$.
:::""",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Synthèse",
            "partie": r"Étude d'une fonction avec $\ln$",
            "enonce": r"Cocher les affirmations **vraies**.",
            "choix": [
                r"$f(x) \lt 0$ pour tout $x \in \,]0\,;e[$.",
                r"La tangente à $\mathcal{C}_f$ au point d'abscisse $e$ a pour équation $y = x - e$.",
                r"$f$ admet un maximum en $x = 1$.",
                r"L'équation $f(x) = -2$ a deux solutions.",
                r"L'équation $f(x) = -0{,}5$ a exactement deux solutions.",
            ],
            "bonnes": [0, 1, 4],
            "explication": r"""- $f(x) = x(\ln x - 1)$ avec $x \gt 0$ et $\ln x - 1 \lt 0$ sur $]0\,;e[$ : $f(x) \lt 0$.
- Tangente en $e$ : $f(e) = 0$ et $f'(e) = \ln e = 1$, donc $y = 1 \times (x - e) + 0$.
- En $x = 1$, c'est un **minimum**.
- Le minimum vaut $-1 \gt -2$ : $f(x) = -2$ n'a aucune solution.
- $-0{,}5$ est entre le minimum $-1$ et la limite $0$ en $0^{+}$ : une solution sur $]0\,;1[$ (où $f$ décroît de $0$ à $-1$), une sur $]1\,;e[$ (où $f$ croît de $-1$ à $0$).

::: resultat
Vraies : $f \lt 0$ sur $]0\,;e[$, la tangente en $e$ est $y = x - e$, et $f(x) = -0{,}5$ a deux solutions.
:::

::: attention Erreur fréquente
Compter les solutions sans regarder le minimum : une droite $y = k$ située sous le minimum ne coupe pas la courbe.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
