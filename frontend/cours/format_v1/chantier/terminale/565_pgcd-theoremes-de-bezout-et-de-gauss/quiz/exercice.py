# -*- coding: utf-8 -*-
"""Quiz 4 « Épreuve de synthèse » du chapitre « PGCD, théorèmes de Bézout et de Gauss » (notion 565).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
N ≡ 2 (mod 5) et N ≡ 3 (mod 7) : N = 17 + 35m ; entre 100 et 150 : N = 122. Vérifications : verif_quiz.py.
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : les jetons du collectionneur",
    "intro": "Une épreuve type bac en 8 questions : traduction par des congruences, inverse modulo 7, résolution d'un système et dénombrement des solutions.",
    "duree": 25,
    "parties": [
        "Théorèmes de Bézout et de Gauss",
        "Congruences linéaires et inverses",
        "Équations diophantiennes",
    ],
    "contexte": r"""Un collectionneur possède $N$ jetons. S'il les range par paquets de $5$, il en reste $2$ ; s'il les range par paquets de $7$, il en reste $3$.

On cherche toutes les valeurs possibles de $N$, entier naturel.""",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Traduire l'énoncé",
            "partie": "Congruences linéaires et inverses",
            "enonce": r"Les conditions de l'énoncé s'écrivent :",
            "choix": [r"$N \equiv 2 \pmod{5}$ et $N \equiv 3 \pmod{7}$", r"$N \equiv 5 \pmod{2}$ et $N \equiv 7 \pmod{3}$",
                      r"$N \equiv 3 \pmod{5}$ et $N \equiv 2 \pmod{7}$", r"$5N \equiv 2$ et $7N \equiv 3$"],
            "bonne": 0,
            "explication": r"""« Par paquets de $5$, il en reste $2$ » : le reste de la division euclidienne de $N$ par $5$ est $2$.

::: resultat
$N \equiv 2 \pmod{5}$ et $N \equiv 3 \pmod{7}$.
:::

::: attention Erreur fréquente
Échanger le module et le reste : le module est la taille du paquet.
:::""",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Une solution",
            "partie": "Congruences linéaires et inverses",
            "enonce": r"$N = 17$ convient.",
            "reponse": True,
            "explication": r"""$17 = 5 \times 3 + 2$ et $17 = 7 \times 2 + 3$.

::: resultat
Vrai : $17$ est une solution.
:::""",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Inverse de 5 modulo 7",
            "partie": "Théorèmes de Bézout et de Gauss",
            "enonce": r"Donner l'entier $u$, avec $0 \leqslant u \leqslant 6$, tel que $5u \equiv 1 \pmod{7}$.",
            "nature": "nombre",
            "reponses": ["3"],
            "placeholder": "un entier",
            "acceptees": ["3"],
            "refusees": ["5", "2", "1", "6"],
            "explication": r"""$\mathrm{PGCD}(5, 7) = 1$ : un inverse existe. Bézout : $5 \times 3 + 7 \times (-2) = 1$, donc $5 \times 3 \equiv 1 \pmod{7}$.

::: resultat
$u = 3$ ($5 \times 3 = 15 = 2 \times 7 + 1$).
:::

::: attention Erreur fréquente
Chercher $u$ tel que $5 + u \equiv 0$ : l'inverse concerne le **produit**.
:::""",
        },
        {
            "id": "x4",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Résoudre le système",
            "partie": "Congruences linéaires et inverses",
            "enonce": r"Remettre dans l'ordre la résolution du système.",
            "etapes": [
                r"$N \equiv 2 \pmod{5}$ : on écrit $N = 5k + 2$, avec $k$ entier",
                r"$N \equiv 3 \pmod{7}$ donne $5k + 2 \equiv 3$, soit $5k \equiv 1 \pmod{7}$",
                r"En multipliant par $3$, inverse de $5$ modulo $7$ : $k \equiv 3 \pmod{7}$",
                r"$k = 3 + 7m$, donc $N = 5(3 + 7m) + 2$",
                r"$N = 17 + 35m$, avec $m$ entier",
            ],
            "explication": r"""On exprime $N$ à l'aide de la première condition, puis on reporte dans la seconde : on obtient une congruence linéaire en $k$, résolue avec un inverse.

::: resultat
Les solutions sont les entiers $N = 17 + 35m$ ($m$ entier naturel ici).
:::

::: attention Erreur fréquente
« Diviser » $5k \equiv 1$ par $5$ : on multiplie par l'inverse $3$.
:::""",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Une contrainte",
            "partie": "Équations diophantiennes",
            "enonce": r"Le collectionneur possède entre $100$ et $150$ jetons. Combien en a-t-il ?",
            "nature": "nombre",
            "reponses": ["122"],
            "placeholder": "un entier",
            "acceptees": ["122"],
            "refusees": ["157", "87", "117", "127"],
            "explication": r"""$100 \leqslant 17 + 35m \leqslant 150 \iff 83 \leqslant 35m \leqslant 133$, donc $m = 3$ (car $35 \times 2 = 70$ et $35 \times 4 = 140$).

::: resultat
$N = 17 + 105 = 122$. Vérification : $122 = 5 \times 24 + 2$ et $122 = 7 \times 17 + 3$.
:::

::: attention Erreur fréquente
Répondre $157$, la solution suivante, qui dépasse $150$.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Ensemble des solutions",
            "partie": "Congruences linéaires et inverses",
            "enonce": r"L'ensemble des entiers $N$ qui vérifient les deux conditions est l'ensemble des entiers tels que :",
            "choix": [r"$N \equiv 17 \pmod{35}$", r"$N \equiv 17 \pmod{12}$", r"$N \equiv 2 \pmod{35}$", r"$N = 17$"],
            "bonne": 0,
            "explication": r"""Si $N$ et $N'$ conviennent, $5$ et $7$ divisent $N - N'$ ; ils sont premiers entre eux, donc $35$ divise $N - N'$ (corollaire de Gauss). Avec la solution $17$ : $N \equiv 17 \pmod{35}$.

::: resultat
$N \equiv 17 \pmod{35}$.
:::

::: attention Erreur fréquente
Additionner les modules ($5 + 7 = 12$) : on les **multiplie**, car ils sont premiers entre eux.
:::""",
        },
        {
            "id": "x7",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Bilan",
            "partie": "Théorèmes de Bézout et de Gauss",
            "enonce": r"Cocher les affirmations **vraies**.",
            "choix": [
                r"$\mathrm{PGCD}(5, 7) = 1$ garantit l'existence d'un inverse de $5$ modulo $7$.",
                r"Deux solutions diffèrent toujours d'un multiple de $35$.",
                r"Le système $N \equiv 1 \pmod{4}$ et $N \equiv 2 \pmod{6}$ a des solutions.",
                r"$122$ vérifie les deux conditions.",
                r"$37$ vérifie les deux conditions.",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""- Bézout : $5u + 7v = 1$ donne $5u \equiv 1 \pmod{7}$.
- Corollaire de Gauss (question précédente).
- Faux : $N \equiv 1 \pmod{4}$ impose $N$ impair, $N \equiv 2 \pmod{6}$ impose $N$ pair.
- $122 = 17 + 3 \times 35$.
- Faux : $37 = 7 \times 5 + 2$, le reste modulo $7$ est $2$.

::: resultat
Vraies : l'inverse, les solutions espacées de $35$, et $122$.
:::""",
        },
        {
            "id": "x8",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Dénombrer",
            "partie": "Équations diophantiennes",
            "enonce": r"Combien d'entiers $N$ compris entre $1$ et $1\,000$ vérifient les deux conditions ?",
            "nature": "nombre",
            "reponses": ["29"],
            "placeholder": "un entier",
            "acceptees": ["29"],
            "refusees": ["28", "30", "35", "1000"],
            "explication": r"""$1 \leqslant 17 + 35m \leqslant 1\,000 \iff 0 \leqslant m \leqslant \dfrac{983}{35} \approx 28{,}1$.

::: resultat
$m \in \{0, 1, \ldots, 28\}$ : $29$ entiers (le plus grand est $997$).
:::

::: attention Erreur fréquente
Oublier $m = 0$ (on trouverait $28$).
:::""",
        },
    ],
}
