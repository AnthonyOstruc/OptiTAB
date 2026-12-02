# -*- coding: utf-8 -*-
"""Quiz 4 « Épreuve de synthèse » du chapitre « Nombres premiers et petit théorème de Fermat » (notion 566).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
2730 = 2 × 3 × 5 × 7 × 13 divise n^13 − n pour tout entier n (Fermat pour p tel que p − 1 divise 12, puis Gauss).
Vérifications : verif_quiz.py.
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : 2730 divise n¹³ − n",
    "intro": "Une épreuve type bac en 8 questions : décomposition, petit théorème de Fermat, corollaire du théorème de Gauss et chiffre des unités.",
    "duree": 25,
    "parties": [
        "Nombres premiers",
        "Décomposition en facteurs premiers",
        "Petit théorème de Fermat",
    ],
    "contexte": r"""On veut démontrer que, pour tout entier $n$, l'entier

$$n^{13} - n$$

est divisible par $2730$.""",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Décomposer 2730",
            "partie": "Décomposition en facteurs premiers",
            "enonce": r"La décomposition de $2730$ en facteurs premiers est :",
            "choix": [r"$2 \times 3 \times 5 \times 7 \times 13$", r"$2 \times 3^2 \times 5 \times 7 \times 13$",
                      r"$2 \times 5 \times 7 \times 39$", r"$2 \times 3 \times 5 \times 91$"],
            "bonne": 0,
            "explication": r"""$2730 = 2 \times 1365 = 2 \times 3 \times 455 = 2 \times 3 \times 5 \times 91 = 2 \times 3 \times 5 \times 7 \times 13$.

::: resultat
$2730 = 2 \times 3 \times 5 \times 7 \times 13$ : cinq nombres premiers distincts.
:::

::: attention Erreur fréquente
S'arrêter à $91$ ou à $39$, qui ne sont pas premiers ($91 = 7 \times 13$, $39 = 3 \times 13$).
:::""",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Le cas p = 13",
            "partie": "Petit théorème de Fermat",
            "enonce": r"Pour tout entier $n$, $13$ divise $n^{13} - n$.",
            "reponse": True,
            "explication": r"""$13$ est premier : le petit théorème de Fermat donne $n^{13} \equiv n \pmod{13}$ pour **tout** entier $n$.

::: resultat
Vrai.
:::""",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Un exemple",
            "partie": "Décomposition en facteurs premiers",
            "enonce": r"Donner le quotient de $2^{13} - 2$ par $2730$.",
            "nature": "nombre",
            "reponses": ["3"],
            "placeholder": "un entier",
            "acceptees": ["3", "8190/2730"],
            "refusees": ["2", "4", "8190", "6"],
            "explication": r"""$2^{13} = 8\,192$, donc $2^{13} - 2 = 8\,190 = 3 \times 2\,730$.

::: resultat
Le quotient est $3$ : sur cet exemple, $2730$ divise bien $n^{13} - n$.
:::

::: attention Erreur fréquente
Se tromper sur $2^{13}$ : $2^{10} = 1\,024$, donc $2^{13} = 1\,024 \times 8 = 8\,192$.
:::""",
        },
        {
            "id": "x4",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Le cas p = 7",
            "partie": "Petit théorème de Fermat",
            "enonce": r"Remettre dans l'ordre la démonstration : $7$ divise $n^{13} - n$ pour tout entier $n$.",
            "etapes": [
                r"$7$ est premier : $n^7 \equiv n \pmod{7}$ pour tout entier $n$ (Fermat)",
                r"On écrit $n^{13} = n^7 \times n^6$",
                r"Donc $n^{13} \equiv n \times n^6 = n^7 \pmod{7}$",
                r"Comme $n^7 \equiv n$, on obtient $n^{13} \equiv n \pmod{7}$",
            ],
            "explication": r"""On utilise deux fois $n^7 \equiv n \pmod{7}$, sans avoir à distinguer le cas où $7$ divise $n$.

::: resultat
$7$ divise $n^{13} - n$ pour tout entier $n$.
:::

::: attention Erreur fréquente
Utiliser $n^6 \equiv 1$ sans préciser que $7$ ne divise pas $n$.
:::""",
        },
        {
            "id": "x5",
            "type": "multi",
            "niveau": "Entraînement",
            "theme": "Les autres facteurs",
            "partie": "Petit théorème de Fermat",
            "enonce": r"Cocher les affirmations **vraies**.",
            "choix": [
                r"Si $5$ ne divise pas $n$, alors $n^{13} = n \times \left(n^4\right)^3 \equiv n \pmod{5}$.",
                r"Le même raisonnement montre que $11$ divise $n^{13} - n$ pour tout $n$.",
                r"$2$, $3$, $5$, $7$ et $13$ sont premiers entre eux deux à deux.",
                r"Comme $2$, $3$, $5$, $7$ et $13$ divisent $n^{13} - n$, leur produit $2730$ le divise aussi.",
                r"$n^{13} - n$ est divisible par $11$ pour tout entier $n$.",
            ],
            "bonnes": [0, 2, 3],
            "explication": r"""- Fermat : $n^4 \equiv 1 \pmod{5}$ ; et si $5 \mid n$, les deux membres sont nuls modulo $5$.
- Faux : il faudrait que $11 - 1 = 10$ divise $12$, ce qui n'est pas le cas.
- Ce sont des nombres premiers distincts.
- Corollaire du théorème de Gauss, appliqué de proche en proche.
- Faux : pour $n = 2$, $8\,190 = 11 \times 744 + 6$.

::: resultat
Vraies : le cas $p = 5$, les premiers deux à deux premiers entre eux, et la conclusion $2730 \mid n^{13} - n$.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Chiffre des unités",
            "partie": "Petit théorème de Fermat",
            "enonce": r"Quel est le chiffre des unités de $7^{13}$ ?",
            "nature": "nombre",
            "reponses": ["7"],
            "placeholder": "un chiffre",
            "acceptees": ["7"],
            "refusees": ["3", "9", "1", "0"],
            "explication": r"""$2$ et $5$ divisent $n^{13} - n$ (ce sont des facteurs de $2730$), donc $10$ aussi : $n^{13} \equiv n \pmod{10}$.

::: resultat
$7^{13}$ se termine par $7$, comme $7$.
:::

::: attention Erreur fréquente
Calculer les puissances de $7$ une à une et se tromper de période : la période des unités de $7^k$ est $4$, et $13 = 4 \times 3 + 1$ confirme le $7$.
:::""",
        },
        {
            "id": "x7",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Interpréter",
            "partie": "Nombres premiers",
            "enonce": r"Pour tout entier naturel $n$, les entiers $n^{13}$ et $n$ ont le même chiffre des unités, car :",
            "choix": [r"$10$ divise $n^{13} - n$", r"$13$ divise $n^{13} - n$", r"$n^{13}$ est un multiple de $n$", r"$10$ est premier"],
            "bonne": 0,
            "explication": r"""Deux entiers naturels ont le même chiffre des unités si et seulement si leur différence est divisible par $10$. Ici $10 = 2 \times 5$ divise $2730$, donc $n^{13} - n$.

::: resultat
$10$ divise $n^{13} - n$.
:::

::: attention Erreur fréquente
Invoquer $13 \mid n^{13} - n$ : c'est vrai, mais cela ne dit rien du chiffre des unités.
:::""",
        },
        {
            "id": "x8",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Diviseurs de 2730",
            "partie": "Décomposition en facteurs premiers",
            "enonce": r"Combien l'entier $2730$ a-t-il de diviseurs positifs ?",
            "nature": "nombre",
            "reponses": ["32"],
            "placeholder": "un entier",
            "acceptees": ["32", "2^5"],
            "refusees": ["5", "10", "16", "25"],
            "explication": r"""$2730 = 2^1 \times 3^1 \times 5^1 \times 7^1 \times 13^1$ : chaque exposant vaut $1$.

$$(1 + 1)^5 = 32$$

::: resultat
$2730$ a $32$ diviseurs positifs, et chacun divise $n^{13} - n$ pour tout $n$.
:::

::: attention Erreur fréquente
Compter seulement les $5$ facteurs premiers : les diviseurs sont tous les produits de certains d'entre eux.
:::""",
        },
    ],
}
