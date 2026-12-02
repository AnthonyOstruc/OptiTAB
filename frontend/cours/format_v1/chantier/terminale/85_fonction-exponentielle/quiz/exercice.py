# -*- coding: utf-8 -*-
"""Quiz 4 « Épreuve de synthèse » du chapitre « Fonction exponentielle » (notion 85) : étude de f(x) = (2 - x) e^x.

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Le logarithme n'est pas encore vu dans ce chapitre : aucune réponse n'utilise ln. Vérifications : verif_quiz.py.
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : étude de f(x) = (2 − x)eˣ",
    "intro": "Une épreuve type bac en 8 questions : dérivée, variations, extremum, limites et tangente.",
    "duree": 25,
    "parties": ["Rappels de Première", "Limites", "Étude complète d'une fonction"],
    "contexte": r"""On considère la fonction $f$ définie sur $\mathbb{R}$ par

$$f(x) = (2 - x)\,e^{x}.$$

On note $\mathcal{C}_f$ sa courbe représentative. On étudie $f$ : dérivée, variations, limites, signe et tangente.""",
    "questions": [
        {
            "id": "x1",
            "type": "saisie",
            "niveau": "Découverte",
            "theme": "Image",
            "partie": "Rappels de Première",
            "enonce": r"Calculer $f(0)$.",
            "nature": "nombre",
            "reponses": ["2"],
            "placeholder": "un nombre",
            "acceptees": ["2", "2,0", "2*e^0"],
            "refusees": ["0", "1", "2e", "e"],
            "explication": r"""$f(0) = (2 - 0)\,e^{0} = 2 \times 1$.

::: resultat
$f(0) = 2$ : $\mathcal{C}_f$ coupe l'axe des ordonnées au point $(0\,;2)$.
:::""",
        },
        {
            "id": "x2",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Dérivée",
            "partie": "Étude complète d'une fonction",
            "enonce": r"Pour tout réel $x$, $f'(x)$ est égal à :",
            "choix": [r"$(1 - x)\,e^{x}$", r"$-e^{x}$", r"$(2 - x)\,e^{x}$", r"$(3 - x)\,e^{x}$"],
            "bonne": 0,
            "explication": r"""Produit $uv$ avec $u(x) = 2 - x$ et $v(x) = e^{x}$ : $u'(x) = -1$ et $v'(x) = e^{x}$.

$$f'(x) = -e^{x} + (2 - x)\,e^{x} = (1 - x)\,e^{x}$$

::: resultat
$f'(x) = (1 - x)\,e^{x}$
:::

::: attention Erreur fréquente
Dériver chaque facteur séparément : $(uv)' \neq u'v'$, on obtiendrait $-e^{x}$.
:::""",
        },
        {
            "id": "x3",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "Variations",
            "partie": "Étude complète d'une fonction",
            "enonce": r"$f$ est croissante sur $]-\infty\,;1]$ et décroissante sur $[1\,;+\infty[$.",
            "reponse": True,
            "explication": r"""$e^{x} \gt 0$, donc $f'(x)$ a le signe de $1 - x$ : positif pour $x \lt 1$, négatif pour $x \gt 1$.

::: resultat
Vrai : $f$ croît sur $]-\infty\,;1]$ et décroît sur $[1\,;+\infty[$.
:::""",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Maximum",
            "partie": "Étude complète d'une fonction",
            "enonce": r"Donner la valeur **exacte** du maximum de $f$ sur $\mathbb{R}$.",
            "nature": "nombre",
            "reponses": ["exp(1)"],
            "placeholder": "valeur exacte",
            "acceptees": ["e", "exp(1)", "e^1", "(2-1)e^1"],
            "refusees": ["1", "2,72", "2", "2e"],
            "explication": r"""Le maximum est atteint en $x = 1$, où $f'$ s'annule en changeant de signe.

$$f(1) = (2 - 1)\,e^{1} = e$$

::: resultat
Le maximum de $f$ vaut $e \approx 2{,}72$, atteint en $x = 1$.
:::

::: attention Erreur fréquente
Donner l'abscisse $1$ au lieu de la valeur $f(1) = e$.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Limite en -∞",
            "partie": "Limites",
            "enonce": r"Que vaut $\lim\limits_{x \to -\infty} f(x)$ ?",
            "choix": [r"$0$", r"$-\infty$", r"$+\infty$", r"$2$"],
            "bonne": 0,
            "explication": r"""On développe : $f(x) = 2e^{x} - x\,e^{x}$.

- $\lim\limits_{x \to -\infty} e^{x} = 0$ ;
- $\lim\limits_{x \to -\infty} x\,e^{x} = 0$ (croissances comparées).

::: resultat
$\lim\limits_{x \to -\infty} f(x) = 0$ : l'axe des abscisses est asymptote en $-\infty$.
:::

::: attention Erreur fréquente
Écrire « $(+\infty) \times 0 = 0$ » sans justifier : c'est une forme indéterminée, levée par les croissances comparées.
:::""",
        },
        {
            "id": "x6",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Limite en +∞",
            "partie": "Limites",
            "enonce": r"Que vaut $\lim\limits_{x \to +\infty} f(x)$ ?",
            "choix": [r"$-\infty$", r"$+\infty$", r"$0$", r"$2$"],
            "bonne": 0,
            "explication": r"""$\lim\limits_{x \to +\infty} (2 - x) = -\infty$ et $\lim\limits_{x \to +\infty} e^{x} = +\infty$ : par produit (règle des signes), le résultat est $-\infty$.

::: resultat
$\lim\limits_{x \to +\infty} f(x) = -\infty$
:::""",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Équation",
            "partie": "Rappels de Première",
            "enonce": r"Résoudre $f(x) = 0$ dans $\mathbb{R}$. Donner la solution.",
            "nature": "nombre",
            "reponses": ["2"],
            "placeholder": "un nombre",
            "acceptees": ["2", "2,0"],
            "refusees": ["0", "1", "-2", "e"],
            "explication": r"""Produit nul : $(2 - x)\,e^{x} = 0 \iff 2 - x = 0$ ou $e^{x} = 0$. Or $e^{x} \gt 0$ ne s'annule jamais.

::: resultat
$S = \{2\}$ : $\mathcal{C}_f$ coupe l'axe des abscisses en $x = 2$.
:::""",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Synthèse",
            "partie": "Étude complète d'une fonction",
            "enonce": r"Cocher les affirmations **vraies**.",
            "choix": [
                r"$f(x) \gt 0$ pour tout $x \lt 2$.",
                r"La tangente à $\mathcal{C}_f$ en $0$ a pour équation $y = x + 2$.",
                r"$f$ admet un minimum en $x = 1$.",
                r"$\mathcal{C}_f$ est toujours au-dessus de l'axe des abscisses.",
            ],
            "bonnes": [0, 1],
            "explication": r"""- $e^{x} \gt 0$, donc $f(x)$ a le signe de $2 - x$ : positif pour $x \lt 2$, négatif pour $x \gt 2$.
- Tangente en $0$ : $f(0) = 2$ et $f'(0) = (1 - 0)\,e^{0} = 1$, donc $y = 1 \times x + 2$.
- En $x = 1$, c'est un **maximum**.
- Pour $x \gt 2$, $f(x) \lt 0$ : la courbe passe sous l'axe.

::: resultat
Vraies : $f(x) \gt 0$ sur $]-\infty\,;2[$ et la tangente en $0$ est $y = x + 2$.
:::""",
        },
    ],
}
