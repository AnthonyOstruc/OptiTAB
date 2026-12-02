# -*- coding: utf-8 -*-
"""Quiz 4 « Épreuve de synthèse » du chapitre « Dérivation et convexité » (notion 87) : une courbe de Lorenz.

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Modèle L(x) = x e^(x - 1) sur [0 ; 1] (autre fonction que L(x) = x² du cours). Vérifications : verif_quiz.py.
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la courbe de Lorenz",
    "intro": "Une épreuve type bac en 8 questions : dérivée d'un produit avec une composée, dérivée seconde, convexité, position par rapport à une droite et à une tangente.",
    "duree": 25,
    "parties": [
        "Dérivée d'une fonction composée",
        "Dérivée seconde et convexité",
        "Point d'inflexion",
        "Convexité et inégalités",
    ],
    "contexte": r"""Dans un pays, on classe la population de la plus pauvre à la plus riche. La **courbe de Lorenz** associe à la proportion $x$ de la population la plus pauvre ($0 \le x \le 1$) la proportion $L(x)$ des richesses totales qu'elle possède. On modélise :

$$L(x) = x\,e^{x - 1}, \qquad x \in [0\,;1].$$

La droite d'équation $y = x$ est la **droite d'égalité** : sur elle, chaque part de la population possède la même part des richesses.""",
    "contexte_figure": "ex_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "saisie",
            "niveau": "Découverte",
            "theme": "Valeur",
            "partie": "Dérivée d'une fonction composée",
            "enonce": r"Calculer $L(1)$.",
            "nature": "nombre",
            "reponses": ["1"],
            "placeholder": "un nombre",
            "acceptees": ["1", "1,0", "e^0"],
            "refusees": ["e", "0", "1/e", "2"],
            "explication": r"""$L(1) = 1 \times e^{1 - 1} = 1 \times e^{0} = 1$.

::: resultat
$L(1) = 1$ : la population entière possède $100\,\%$ des richesses, comme il se doit.
:::

::: attention Erreur fréquente
Calculer $e^{1}$ au lieu de $e^{1 - 1}$ : l'exposant est $x - 1$.
:::""",
        },
        {
            "id": "x2",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Dérivée",
            "partie": "Dérivée d'une fonction composée",
            "enonce": r"Pour tout $x \in [0\,;1]$, $L'(x)$ est égal à :",
            "choix": [r"$(x + 1)\,e^{x - 1}$", r"$e^{x - 1}$", r"$x\,e^{x - 1}$", r"$(x - 1)\,e^{x - 1}$"],
            "bonne": 0,
            "explication": r"""Produit $uv$ avec $u(x) = x$ et $v(x) = e^{x - 1}$ : $u'(x) = 1$ et, par composée, $v'(x) = 1 \times e^{x - 1}$.

$$L'(x) = 1 \times e^{x - 1} + x\,e^{x - 1}$$

::: resultat
$L'(x) = (x + 1)\,e^{x - 1}$
:::

::: attention Erreur fréquente
Dériver seulement l'exponentielle ($x\,e^{x - 1}$) : $L$ est un **produit**, on applique $(uv)' = u'v + uv'$.
:::""",
        },
        {
            "id": "x3",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "Variations",
            "partie": "Dérivée seconde et convexité",
            "enonce": r"La fonction $L$ est croissante sur $[0\,;1]$.",
            "reponse": True,
            "explication": r"""Pour $x \in [0\,;1]$ : $x + 1 \gt 0$ et $e^{x - 1} \gt 0$, donc $L'(x) \gt 0$.

::: resultat
Vrai : $L$ est strictement croissante sur $[0\,;1]$ (plus on prend de monde, plus la part des richesses augmente).
:::""",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Dérivée seconde",
            "partie": "Dérivée seconde et convexité",
            "enonce": r"Calculer la valeur exacte de $L''(0)$.",
            "nature": "nombre",
            "reponses": ["2/e"],
            "placeholder": "valeur exacte",
            "acceptees": ["2/e", "2e^(-1)", "2*exp(-1)", "2e^-1"],
            "refusees": ["1/e", "2", "e", "2e", "0"],
            "explication": r"""On dérive $L'(x) = (x + 1)e^{x - 1}$ comme un produit :

$$L''(x) = 1 \times e^{x - 1} + (x + 1)e^{x - 1} = (x + 2)\,e^{x - 1}$$

En $0$ : $L''(0) = 2\,e^{-1}$.

::: resultat
$L''(0) = \dfrac{2}{e}$
:::

::: attention Erreur fréquente
Prendre $e^{0} = 1$ : en $x = 0$, l'exposant vaut $0 - 1 = -1$.
:::""",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Convexité",
            "partie": "Point d'inflexion",
            "enonce": r"Sur $[0\,;1]$, la fonction $L$ est :",
            "choix": [
                r"convexe, sans point d'inflexion",
                r"concave",
                r"convexe puis concave, avec un point d'inflexion",
                r"ni convexe ni concave",
            ],
            "bonne": 0,
            "explication": r"""$L''(x) = (x + 2)e^{x - 1}$ : sur $[0\,;1]$, $x + 2 \gt 0$ et $e^{x - 1} \gt 0$, donc $L''(x) \gt 0$.

$L''$ ne s'annule pas sur $[0\,;1]$ : pas de changement de signe, donc pas de point d'inflexion.

::: resultat
$L$ est convexe sur $[0\,;1]$, sans point d'inflexion.
:::""",
        },
        {
            "id": "x6",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Position par rapport à la droite d'égalité",
            "partie": "Convexité et inégalités",
            "enonce": r"On a $L(0) = 0$ et $L(1) = 1$. Sur $[0\,;1]$, la courbe de $L$ est :",
            "choix": [
                r"en dessous de la droite d'égalité $y = x$",
                r"au-dessus de la droite d'égalité $y = x$",
                r"confondue avec la droite $y = x$",
                r"au-dessus de $y = x$ sur $[0\,;0{,}5]$, puis en dessous",
            ],
            "bonne": 0,
            "explication": r"""La droite $y = x$ passe par $(0\,;0)$ et $(1\,;1)$, qui sont sur la courbe : c'est une **sécante** de la courbe de $L$.

$L$ est convexe : sa courbe est **en dessous de ses sécantes** entre les deux points.

::: resultat
Pour tout $x \in [0\,;1]$, $L(x) \le x$ : la répartition n'est pas égalitaire, les plus pauvres possèdent moins que leur part.
:::

::: attention Erreur fréquente
Confondre sécantes et tangentes : une fonction convexe est **au-dessus** de ses tangentes, mais **en dessous** de ses sécantes.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "ordre",
            "niveau": "Approfondissement",
            "theme": "Inégalité par la tangente",
            "partie": "Convexité et inégalités",
            "enonce": r"Remettre dans l'ordre la démonstration : pour tout $x \in [0\,;1]$, $L(x) \ge 2x - 1$.",
            "etapes": [
                r"$L(1) = 1$ et $L'(1) = 2\,e^{0} = 2$.",
                r"La tangente en $1$ a pour équation $y = 2(x - 1) + 1$, soit $y = 2x - 1$.",
                r"$L$ est convexe sur $[0\,;1]$ : sa courbe est au-dessus de cette tangente.",
                r"Donc $L(x) \ge 2x - 1$ pour tout $x \in [0\,;1]$.",
            ],
            "explication": r"""Méthode : écrire la **tangente** en un point bien choisi, puis utiliser la **convexité** (courbe au-dessus de ses tangentes).

::: resultat
Pour tout $x \in [0\,;1]$, $2x - 1 \le L(x) \le x$ : la courbe de Lorenz est coincée entre la tangente en $1$ et la droite d'égalité.
:::

::: attention Erreur fréquente
Oublier de justifier par la convexité : connaître l'équation de la tangente ne dit pas de quel côté est la courbe.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Interprétation",
            "partie": "Convexité et inégalités",
            "enonce": r"Cocher les affirmations **vraies**.",
            "choix": [
                r"$L(0{,}5) \approx 0{,}30$ : la moitié la plus pauvre possède environ $30\,\%$ des richesses.",
                r"Pour tout $x \in [0\,;1]$, $L(x) \le x$.",
                r"La courbe de $L$ a un point d'inflexion sur $[0\,;1]$.",
                r"La courbe de $L$ est en dessous de sa tangente au point d'abscisse $1$.",
            ],
            "bonnes": [0, 1],
            "explication": r"""- $L(0{,}5) = 0{,}5\,e^{-0{,}5} \approx 0{,}5 \times 0{,}607 \approx 0{,}30$.
- $L(x) \le x$ : la courbe est sous sa sécante $y = x$ (question précédente).
- $L'' \gt 0$ sur $[0\,;1]$ : aucun point d'inflexion.
- Convexe : la courbe est **au-dessus** de ses tangentes, pas en dessous.

::: resultat
Vraies : $L(0{,}5) \approx 0{,}30$ et $L(x) \le x$ sur $[0\,;1]$.
:::

::: attention Erreur fréquente
Lire $L(0{,}5) \approx 0{,}30$ comme « $30\,\%$ de la population » : c'est la part des **richesses** de la moitié la plus pauvre.
:::""",
        },
    ],
}
