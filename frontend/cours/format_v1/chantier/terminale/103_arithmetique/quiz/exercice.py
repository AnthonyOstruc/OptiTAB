# -*- coding: utf-8 -*-
"""Quiz 4 « Épreuve de synthèse » du chapitre « Divisibilité et congruences » (maths expertes, notion 103).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
A_n = 3^(2n+1) + 2^(n+2) : divisible par 7 (congruences puis récurrence), parité, reste modulo 3, unités.
Vérifications : verif_quiz.py.
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : une suite d'entiers divisibles par 7",
    "intro": "Une épreuve type bac en 8 questions : calculs de termes, congruences, démonstration de divisibilité, reste modulo 3, chiffre des unités et récurrence.",
    "duree": 25,
    "parties": [
        "Divisibilité dans Z",
        "Congruences et puissances",
        "Disjonction des cas et critères",
        "Récurrence et chiffre des unités",
    ],
    "contexte": r"""Pour tout entier naturel $n$, on pose :

$$A_n = 3^{2n+1} + 2^{n+2}$$

On veut montrer que tous les entiers $A_n$ sont divisibles par $7$, puis étudier d'autres propriétés de ces entiers.""",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Premiers termes",
            "partie": "Divisibilité dans Z",
            "enonce": r"L'entier $A_1$ vaut :",
            "choix": [r"$35$", r"$17$", r"$31$", r"$13$"],
            "bonne": 0,
            "explication": r"""$A_1 = 3^{3} + 2^{3} = 27 + 8$ (et $A_0 = 3 + 4 = 7$).

::: resultat
$A_1 = 35 = 7 \times 5$.
:::

::: attention Erreur fréquente
Calculer $3^{2 \times 1} + 2^{1}$ en oubliant les « $+1$ » et « $+2$ » des exposants.
:::""",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Une congruence utile",
            "partie": "Congruences et puissances",
            "enonce": r"$9 \equiv 2 \pmod{7}$.",
            "reponse": True,
            "explication": r"""$9 - 2 = 7$ est un multiple de $7$.

::: resultat
Vrai : par compatibilité avec les puissances, $9^n \equiv 2^n \pmod{7}$.
:::""",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Reste d'une puissance",
            "partie": "Congruences et puissances",
            "enonce": r"Donner le reste de la division euclidienne de $3^{7}$ par $7$.",
            "nature": "nombre",
            "reponses": ["3"],
            "placeholder": "un entier",
            "acceptees": ["3"],
            "refusees": ["1", "2", "6", "0"],
            "explication": r"""$3^7 = 3 \times \left(3^2\right)^3 = 3 \times 9^3 \equiv 3 \times 2^3 = 24 \pmod{7}$, et $24 = 7 \times 3 + 3$.

(Vérification : $3^7 = 2\,187 = 7 \times 312 + 3$.)

::: resultat
Le reste est $3$.
:::

::: attention Erreur fréquente
Calculer $3^7$ « à la main » et se tromper : les congruences évitent les grands nombres.
:::""",
        },
        {
            "id": "x4",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Démonstration par congruences",
            "partie": "Congruences et puissances",
            "enonce": r"Remettre dans l'ordre la démonstration : pour tout $n$, $7$ divise $A_n$.",
            "etapes": [
                r"$9 \equiv 2 \pmod{7}$, donc $9^n \equiv 2^n \pmod{7}$",
                r"$3^{2n+1} = 3 \times 9^n \equiv 3 \times 2^n \pmod{7}$",
                r"Comme $2^{n+2} = 4 \times 2^n$, on obtient $A_n \equiv 3 \times 2^n + 4 \times 2^n \pmod{7}$",
                r"$A_n \equiv 7 \times 2^n \equiv 0 \pmod{7}$ : $7$ divise $A_n$.",
            ],
            "explication": r"""Méthode : remplacer chaque base par un entier congru plus simple ($9$ par $2$), puis factoriser.

::: resultat
Pour tout entier naturel $n$, $A_n \equiv 0 \pmod{7}$.
:::

::: attention Erreur fréquente
Écrire $3^{2n+1} \equiv 3^{n} \pmod{7}$ : c'est $9 = 3^2$ que l'on remplace par $2$.
:::""",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Reste modulo 3",
            "partie": "Disjonction des cas et critères",
            "enonce": r"Pour $n$ **pair**, quel est le reste de la division euclidienne de $A_n$ par $3$ ?",
            "nature": "nombre",
            "reponses": ["1"],
            "placeholder": "un entier",
            "acceptees": ["1"],
            "refusees": ["0", "2", "-1", "4"],
            "explication": r"""Modulo $3$ : $3^{2n+1} \equiv 0$ et $2 \equiv -1$, donc $A_n \equiv (-1)^{n+2} = (-1)^n \pmod{3}$.

Pour $n$ pair, $(-1)^n = 1$ (pour $n$ impair, $A_n \equiv -1 \equiv 2$).

::: resultat
Pour $n$ pair, $A_n \equiv 1 \pmod{3}$ (par exemple $A_0 = 7 = 3 \times 2 + 1$).
:::

::: attention Erreur fréquente
Répondre $0$ en pensant que la présence de $3^{2n+1}$ suffit : le terme $2^{n+2}$ n'est pas divisible par $3$.
:::""",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Propriétés des A_n",
            "partie": "Divisibilité dans Z",
            "enonce": r"Cocher les affirmations **vraies**.",
            "choix": [
                r"$A_n$ est divisible par $7$ pour tout entier naturel $n$.",
                r"$A_n$ est impair pour tout entier naturel $n$.",
                r"$A_n$ est divisible par $14$ pour tout entier naturel $n$.",
                r"$A_n$ est divisible par $5$ pour tout entier naturel $n$.",
                r"$A_2 = 259 = 7 \times 37$.",
            ],
            "bonnes": [0, 1, 4],
            "explication": r"""- Démontré à la question 4.
- $3^{2n+1}$ est impair et $2^{n+2}$ est pair : la somme est impaire.
- Faux : un nombre impair n'est pas divisible par $2$, donc pas par $14$.
- Faux : $A_0 = 7$.
- $A_2 = 3^5 + 2^4 = 243 + 16 = 259$.

::: resultat
Vraies : divisible par $7$, impair, et $A_2 = 259$.
:::

::: attention Erreur fréquente
Conclure « divisible par $5$ » à partir du seul exemple $A_1 = 35$ : un exemple ne prouve pas une propriété générale.
:::""",
        },
        {
            "id": "x7",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Chiffre des unités",
            "partie": "Récurrence et chiffre des unités",
            "enonce": r"Le chiffre des unités de $A_4 = 3^9 + 2^6$ est :",
            "choix": [r"$7$", r"$3$", r"$9$", r"$1$"],
            "bonne": 0,
            "explication": r"""Modulo $10$ : $3^4 = 81 \equiv 1$, donc $3^9 = \left(3^4\right)^2 \times 3 \equiv 3$ ; et $2^6 = 64 \equiv 4$.

$$A_4 \equiv 3 + 4 = 7 \pmod{10}$$

::: resultat
$A_4 = 19\,747$ se termine par $7$.
:::

::: attention Erreur fréquente
Additionner les chiffres des unités de $3^9$ et de $2^6$ sans réduire chaque puissance modulo $10$.
:::""",
        },
        {
            "id": "x8",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Autre méthode : récurrence",
            "partie": "Récurrence et chiffre des unités",
            "enonce": r"Pour une démonstration par récurrence, on écrit $A_{n+1} = 9A_n + k \times 2^{n+2}$. Donner l'entier $k$.",
            "nature": "nombre",
            "reponses": ["-7"],
            "placeholder": "un entier",
            "acceptees": ["-7", "2-9"],
            "refusees": ["7", "2", "-9", "9"],
            "explication": r"""$A_{n+1} = 3^{2n+3} + 2^{n+3} = 9 \times 3^{2n+1} + 2 \times 2^{n+2}$. Or $3^{2n+1} = A_n - 2^{n+2}$ :

$$
\begin{aligned}
A_{n+1} &= 9\left(A_n - 2^{n+2}\right) + 2 \times 2^{n+2} \\
&= 9A_n - 7 \times 2^{n+2}
\end{aligned}
$$

::: resultat
$k = -7$ : si $7$ divise $A_n$, alors $A_{n+1}$ est une combinaison de deux multiples de $7$ (hérédité).
:::

::: attention Erreur fréquente
Écrire $3^{2n+3} = 3 \times 3^{2n+1}$ : en passant de $n$ à $n + 1$, l'exposant augmente de $2$, d'où le facteur $9$.
:::""",
        },
    ],
}
