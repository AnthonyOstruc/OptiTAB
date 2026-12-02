# -*- coding: utf-8 -*-
"""Quiz 4 « Épreuve de synthèse » du chapitre « Graphes et matrices » (maths expertes, notion 104).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
u(n+2) = 3u(n+1) − 2u(n), u0 = 1, u1 = 3 ; U(n) = (u(n+1) ; u(n)) ; A = [[3, −2], [1, 0]] ;
P = [[2, 1], [1, 1]], D = P⁻¹AP = diag(2, 1) ; u(n) = 2^(n+1) − 1. Vérifications : verif_quiz.py.
"""


def _m(*lignes):
    return r"\begin{pmatrix} " + r" \\ ".join(" & ".join(str(c) for c in l) for l in lignes) + r" \end{pmatrix}"


EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : une suite étudiée avec des matrices",
    "intro": "Une épreuve type bac en 8 questions : écriture matricielle d'une suite, inverse, matrice diagonale, puissances par récurrence et terme général.",
    "duree": 25,
    "parties": [
        "Matrices et opérations",
        "Inverse et systèmes linéaires",
        "Puissances et suites de matrices",
    ],
    "contexte": r"""La suite $(u_n)$ est définie par $u_0 = 1$, $u_1 = 3$ et, pour tout entier naturel $n$ :

$$u_{n+2} = 3u_{n+1} - 2u_n$$

On pose $U_n = \begin{pmatrix} u_{n+1} \\ u_n \end{pmatrix}$ et $P = """ + _m((2, 1), (1, 1)) + r"""$.""",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Écriture matricielle",
            "partie": "Puissances et suites de matrices",
            "enonce": r"La matrice $A$ telle que $U_{n+1} = AU_n$ pour tout $n$ est :",
            "choix": [r"$" + _m((3, -2), (1, 0)) + r"$", r"$" + _m((3, 1), (-2, 0)) + r"$",
                      r"$" + _m((0, 1), (-2, 3)) + r"$", r"$" + _m((3, 2), (1, 0)) + r"$"],
            "bonne": 0,
            "explication": r"""$U_{n+1} = \begin{pmatrix} u_{n+2} \\ u_{n+1} \end{pmatrix} = \begin{pmatrix} 3u_{n+1} - 2u_n \\ u_{n+1} \end{pmatrix} = \begin{pmatrix} 3 & -2 \\ 1 & 0 \end{pmatrix}\begin{pmatrix} u_{n+1} \\ u_n \end{pmatrix}$

::: resultat
$A = \begin{pmatrix} 3 & -2 \\ 1 & 0 \end{pmatrix}$.
:::

::: attention Erreur fréquente
Écrire la transposée : la **première ligne** donne la **première coordonnée** $u_{n+2}$.
:::""",
        },
        {
            "id": "x2",
            "type": "saisie",
            "niveau": "Découverte",
            "theme": "Un terme",
            "partie": "Puissances et suites de matrices",
            "enonce": r"Donner $u_2$.",
            "nature": "nombre",
            "reponses": ["7"],
            "placeholder": "un nombre",
            "acceptees": ["7", "3*3-2*1"],
            "refusees": ["9", "5", "3", "15"],
            "explication": r"""$u_2 = 3u_1 - 2u_0 = 3 \times 3 - 2 \times 1$.

::: resultat
$u_2 = 7$.
:::

::: attention Erreur fréquente
Échanger les rôles : $3u_0 - 2u_1 = -3$.
:::""",
        },
        {
            "id": "x3",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "Inverse de P",
            "partie": "Inverse et systèmes linéaires",
            "enonce": r"$P$ est inversible et $P^{-1} = " + _m((1, -1), (-1, 2)) + r"$.",
            "reponse": True,
            "explication": r"""$\det(P) = 2 \times 1 - 1 \times 1 = 1 \neq 0$, et $P^{-1} = \dfrac{1}{1}\begin{pmatrix} 1 & -1 \\ -1 & 2 \end{pmatrix}$.

Contrôle : $\begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}\begin{pmatrix} 1 & -1 \\ -1 & 2 \end{pmatrix} = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}$.

::: resultat
Vrai.
:::""",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Matrice diagonale",
            "partie": "Matrices et opérations",
            "enonce": r"La matrice $D = P^{-1}AP$ est diagonale. Donner son coefficient $d_{11}$ (ligne $1$, colonne $1$).",
            "nature": "nombre",
            "reponses": ["2"],
            "placeholder": "un nombre",
            "acceptees": ["2"],
            "refusees": ["1", "3", "4", "0"],
            "explication": r"""$AP = \begin{pmatrix} 3 & -2 \\ 1 & 0 \end{pmatrix}\begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix} = \begin{pmatrix} 4 & 1 \\ 2 & 1 \end{pmatrix}$, puis

$$P^{-1}(AP) = \begin{pmatrix} 1 & -1 \\ -1 & 2 \end{pmatrix}\begin{pmatrix} 4 & 1 \\ 2 & 1 \end{pmatrix} = \begin{pmatrix} 2 & 0 \\ 0 & 1 \end{pmatrix}$$

::: resultat
$D = \begin{pmatrix} 2 & 0 \\ 0 & 1 \end{pmatrix}$ : $d_{11} = 2$.
:::

::: attention Erreur fréquente
Calculer $P^{-1}PA$ ou $APP^{-1}$ (qui valent $A$) : l'ordre des facteurs compte.
:::""",
        },
        {
            "id": "x5",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Puissances de A",
            "partie": "Puissances et suites de matrices",
            "enonce": r"Remettre dans l'ordre le calcul de $U_n$.",
            "etapes": [
                r"De $D = P^{-1}AP$, on tire $A = PDP^{-1}$",
                r"$A^2 = PDP^{-1} \times PDP^{-1}$ et $P^{-1}P = I_2$, donc $A^2 = PD^2P^{-1}$",
                r"Par récurrence, $A^n = PD^nP^{-1}$ avec $D^n = \begin{pmatrix} 2^n & 0 \\ 0 & 1 \end{pmatrix}$",
                r"Donc $U_n = A^nU_0 = PD^nP^{-1}U_0$",
            ],
            "explication": r"""On multiplie $D = P^{-1}AP$ à gauche par $P$ et à droite par $P^{-1}$. Les produits $P^{-1}P$ se simplifient : les puissances de $A$ se ramènent à celles de $D$, faciles car $D$ est diagonale.

::: resultat
$U_n = PD^nP^{-1}U_0$.
:::

::: attention Erreur fréquente
Écrire $A^n = P^nD^nP^{-n}$ : seuls les $P^{-1}P$ intérieurs se simplifient.
:::""",
        },
        {
            "id": "x6",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Calcul de P⁻¹U₀",
            "partie": "Inverse et systèmes linéaires",
            "enonce": r"La matrice colonne $P^{-1}U_0$ est :",
            "choix": [r"$" + _m((2,), (-1,)) + r"$", r"$" + _m((4,), (-1,)) + r"$",
                      r"$" + _m((2,), (1,)) + r"$", r"$" + _m((-2,), (1,)) + r"$"],
            "bonne": 0,
            "explication": r"""$U_0 = \begin{pmatrix} u_1 \\ u_0 \end{pmatrix} = \begin{pmatrix} 3 \\ 1 \end{pmatrix}$, donc

$$P^{-1}U_0 = \begin{pmatrix} 1 \times 3 - 1 \times 1 \\ -1 \times 3 + 2 \times 1 \end{pmatrix} = \begin{pmatrix} 2 \\ -1 \end{pmatrix}$$

::: resultat
$P^{-1}U_0 = \begin{pmatrix} 2 \\ -1 \end{pmatrix}$.
:::

::: attention Erreur fréquente
Prendre $U_0 = \begin{pmatrix} 1 \\ 3 \end{pmatrix}$ : par définition, la première coordonnée de $U_0$ est $u_1$.
:::""",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Terme général",
            "partie": "Puissances et suites de matrices",
            "enonce": r"On obtient $u_n = a \times 2^n + b$ pour tout $n$. Donner $a$.",
            "nature": "nombre",
            "reponses": ["2"],
            "placeholder": "un nombre",
            "acceptees": ["2"],
            "refusees": ["-1", "1", "4", "3"],
            "explication": r"""$D^nP^{-1}U_0 = \begin{pmatrix} 2^n \times 2 \\ 1 \times (-1) \end{pmatrix} = \begin{pmatrix} 2^{n+1} \\ -1 \end{pmatrix}$, puis

$$U_n = P\begin{pmatrix} 2^{n+1} \\ -1 \end{pmatrix} = \begin{pmatrix} 2^{n+2} - 1 \\ 2^{n+1} - 1 \end{pmatrix}$$

La seconde coordonnée de $U_n$ est $u_n = 2^{n+1} - 1 = 2 \times 2^n - 1$.

::: resultat
$a = 2$ (et $b = -1$) : $u_n = 2^{n+1} - 1$. Contrôle : $u_0 = 1$, $u_1 = 3$, $u_2 = 7$.
:::

::: attention Erreur fréquente
Lire $u_n$ sur la première coordonnée de $U_n$, qui est $u_{n+1}$.
:::""",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Bilan",
            "partie": "Puissances et suites de matrices",
            "enonce": r"Cocher les affirmations **vraies**.",
            "choix": [
                r"$u_{10} = 2\,047$.",
                r"La suite $(u_n)$ tend vers $+\infty$.",
                r"$A^n$ s'obtient en élevant chaque coefficient de $A$ à la puissance $n$.",
                r"$u_n$ est pair pour tout $n \geqslant 1$.",
                r"$U_n = A^nU_0$ pour tout entier naturel $n$.",
            ],
            "bonnes": [0, 1, 4],
            "explication": r"""- $u_{10} = 2^{11} - 1 = 2\,048 - 1$.
- $2^{n+1}$ tend vers $+\infty$.
- Faux : seulement pour une matrice diagonale (ici, c'est vrai pour $D$, pas pour $A$).
- Faux : $2^{n+1} - 1$ est impair.
- Récurrence immédiate à partir de $U_{n+1} = AU_n$.

::: resultat
Vraies : $u_{10} = 2\,047$, la limite $+\infty$, et $U_n = A^nU_0$.
:::""",
        },
    ],
}
