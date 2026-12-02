# -*- coding: utf-8 -*-
"""Quiz 4 « Épreuve de synthèse » du chapitre « Chaînes de Markov » (maths expertes, notion 567).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Victoire (V) / défaite (D) : P = [[0,7 ; 0,3], [0,4 ; 0,6]] ; p(n+1) = 0,3 p(n) + 0,4 ; limite 4/7 ; p0 = 1.
Vérifications : verif_quiz.py.
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : les parties d'un joueur d'échecs",
    "intro": "Une épreuve type bac en 8 questions : matrice de transition, probabilité d'un chemin, suite arithmético-géométrique, distribution invariante et seuil.",
    "duree": 25,
    "parties": [
        "Matrice de transition et graphe",
        "Distribution après n étapes",
        "Distribution invariante",
    ],
    "contexte": r"""Un joueur d'échecs enchaîne les parties. S'il a gagné une partie, il gagne la suivante avec la probabilité $0{,}7$ ; s'il a perdu, il gagne la suivante avec la probabilité $0{,}4$. Il n'y a pas de partie nulle.

Il gagne la partie numéro $0$. On note $p_n$ la probabilité qu'il gagne la partie numéro $n$ : $p_0 = 1$. On étudie la chaîne de Markov à deux états $V$ (victoire) et $D$ (défaite), dans cet ordre.""",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Matrice de transition",
            "partie": "Matrice de transition et graphe",
            "enonce": r"La matrice de transition $P$ (ordre $V$, $D$) est :",
            "choix": [r"$\begin{pmatrix} 0{,}7 & 0{,}3 \\ 0{,}4 & 0{,}6 \end{pmatrix}$", r"$\begin{pmatrix} 0{,}7 & 0{,}4 \\ 0{,}3 & 0{,}6 \end{pmatrix}$",
                      r"$\begin{pmatrix} 0{,}7 & 0{,}3 \\ 0{,}6 & 0{,}4 \end{pmatrix}$", r"$\begin{pmatrix} 0{,}3 & 0{,}7 \\ 0{,}4 & 0{,}6 \end{pmatrix}$"],
            "bonne": 0,
            "explication": r"""Depuis $V$ : $0{,}7$ vers $V$, donc $0{,}3$ vers $D$. Depuis $D$ : $0{,}4$ vers $V$, donc $0{,}6$ vers $D$.

::: resultat
$P = \begin{pmatrix} 0{,}7 & 0{,}3 \\ 0{,}4 & 0{,}6 \end{pmatrix}$.
:::

::: attention Erreur fréquente
Placer $0{,}4$ en première ligne : c'est une probabilité de transition **depuis** $D$, donc sur la ligne de $D$.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "saisie",
            "niveau": "Découverte",
            "theme": "Probabilité d'un chemin",
            "partie": "Distribution après n étapes",
            "enonce": r"Quelle est la probabilité qu'il gagne la partie $1$ et perde la partie $2$ ?",
            "nature": "nombre",
            "reponses": ["0.21"],
            "placeholder": "un nombre",
            "acceptees": ["0,21", "0.21", "0,7*0,3"],
            "refusees": ["0,3", "0,7", "1", "0,28"],
            "explication": r"""Chemin $V \to V \to D$ (la partie $0$ est gagnée) : on multiplie les probabilités de transition.

$$0{,}7 \times 0{,}3 = 0{,}21$$

::: resultat
La probabilité est $0{,}21$.
:::

::: attention Erreur fréquente
Oublier la première transition $V \to V$ et répondre $0{,}3$.
:::""",
        },
        {
            "id": "x3",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "Deux parties plus tard",
            "partie": "Distribution après n étapes",
            "enonce": r"$p_2 = 0{,}61$.",
            "reponse": True,
            "explication": r"""$p_1 = 0{,}7$, puis $p_2 = 0{,}7 \times 0{,}7 + 0{,}3 \times 0{,}4 = 0{,}49 + 0{,}12$ (probabilités totales : il a gagné ou perdu la partie $1$).

::: resultat
Vrai : $p_2 = 0{,}61$, c'est aussi le coefficient $(P^2)_{VV}$.
:::""",
        },
        {
            "id": "x4",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Relation de récurrence",
            "partie": "Distribution invariante",
            "enonce": r"Remettre dans l'ordre l'étude de la suite $(p_n)$.",
            "etapes": [
                r"Probabilités totales : $p_{n+1} = 0{,}7\,p_n + 0{,}4\,(1 - p_n)$",
                r"Donc $p_{n+1} = 0{,}3\,p_n + 0{,}4$",
                r"$\ell = 0{,}3\,\ell + 0{,}4$ donne $\ell = \frac{4}{7}$",
                r"$p_{n+1} - \frac{4}{7} = 0{,}3\left(p_n - \frac{4}{7}\right)$ : suite géométrique de raison $0{,}3$",
            ],
            "explication": r"""Relation de récurrence, point fixe $\ell$, puis suite auxiliaire géométrique $(p_n - \ell)$.

::: resultat
$p_n = \frac{4}{7} + \left(1 - \frac{4}{7}\right) \times 0{,}3^n = \frac{4}{7} + \frac{3}{7} \times 0{,}3^n$.
:::

::: attention Erreur fréquente
Écrire $p_{n+1} = 0{,}7\,p_n + 0{,}4$ en oubliant le facteur $(1 - p_n)$.
:::""",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Limite",
            "partie": "Distribution invariante",
            "enonce": r"Donner la limite de $p_n$ (valeur exacte).",
            "nature": "nombre",
            "reponses": ["4/7"],
            "placeholder": "valeur exacte",
            "acceptees": ["4/7", "0,4/0,7"],
            "refusees": ["0,7", "0,4", "3/7", "0,57"],
            "explication": r"""$0{,}3^n$ tend vers $0$ car $0 < 0{,}3 < 1$, donc $p_n$ tend vers $\ell = \frac{4}{7}$.

On retrouve la formule $\frac{b}{a + b}$ avec $a = 0{,}3$ et $b = 0{,}4$.

::: resultat
$\lim p_n = \dfrac{4}{7} \approx 0{,}571$.
:::

::: attention Erreur fréquente
Donner une valeur approchée comme $0{,}57$ alors que la valeur exacte est demandée.
:::""",
        },
        {
            "id": "x6",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Distribution invariante",
            "partie": "Distribution invariante",
            "enonce": r"La distribution invariante de la chaîne est :",
            "choix": [r"$\begin{pmatrix} \frac{4}{7} & \frac{3}{7} \end{pmatrix}$", r"$\begin{pmatrix} \frac{3}{7} & \frac{4}{7} \end{pmatrix}$",
                      r"$\begin{pmatrix} 0{,}7 & 0{,}3 \end{pmatrix}$", r"$\begin{pmatrix} 0{,}5 & 0{,}5 \end{pmatrix}$"],
            "bonne": 0,
            "explication": r"""Avec $\pi = \begin{pmatrix} p & q \end{pmatrix}$ : $0{,}7p + 0{,}4q = p$ donne $0{,}4q = 0{,}3p$, et $p + q = 1$ donne $p = \frac{4}{7}$, $q = \frac{3}{7}$.

::: resultat
$\pi = \begin{pmatrix} \frac{4}{7} & \frac{3}{7} \end{pmatrix}$ : c'est la limite de $\pi_n$.
:::

::: attention Erreur fréquente
Prendre la première ligne de $P$ : elle décrit seulement la partie qui suit une victoire.
:::""",
        },
        {
            "id": "x7",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Bilan",
            "partie": "Distribution invariante",
            "enonce": r"Cocher les affirmations **vraies**.",
            "choix": [
                r"$p_n = \dfrac{4}{7} + \dfrac{3}{7} \times 0{,}3^n$ pour tout $n$.",
                r"$p_n \geqslant \dfrac{4}{7}$ pour tout $n$.",
                r"La suite $(p_n)$ est croissante.",
                r"Sur un très grand nombre de parties, il en gagne environ $57\,\%$.",
                r"À long terme, la proportion de victoires dépend du résultat de la partie $0$.",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""- $p_0 - \frac{4}{7} = \frac{3}{7}$ et la raison vaut $0{,}3$.
- $\frac{3}{7} \times 0{,}3^n > 0$.
- Faux : $0{,}3^n$ décroît, donc $(p_n)$ **décroît** vers $\frac{4}{7}$.
- $\frac{4}{7} \approx 0{,}571$.
- Faux : la limite ne dépend pas de $p_0$.

::: resultat
Vraies : la formule, $p_n \geqslant \frac{4}{7}$, et les $57\,\%$ de victoires à long terme.
:::""",
        },
        {
            "id": "x8",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Seuil",
            "partie": "Distribution invariante",
            "enonce": r"Déterminer le plus petit entier $n$ tel que $p_n - \dfrac{4}{7} < 0{,}001$.",
            "nature": "nombre",
            "reponses": ["6"],
            "placeholder": "un entier",
            "acceptees": ["6"],
            "refusees": ["5", "7", "3", "1000"],
            "explication": r"""$\frac{3}{7} \times 0{,}3^n < 0{,}001 \iff 0{,}3^n < \frac{0{,}007}{3}$, soit $n > \dfrac{\ln(0{,}007/3)}{\ln(0{,}3)} \approx 5{,}03$ (le sens change car $\ln(0{,}3) < 0$).

Contrôle : $\frac{3}{7} \times 0{,}3^5 \approx 0{,}00104$ et $\frac{3}{7} \times 0{,}3^6 \approx 0{,}00031$.

::: resultat
$n = 6$.
:::

::: attention Erreur fréquente
Arrondir $5{,}03$ à $5$ : il faut l'entier strictement supérieur.
:::""",
        },
    ],
}
