# -*- coding: utf-8 -*-
"""Quiz du chapitre « PGCD, théorèmes de Bézout et de Gauss » (maths expertes, notion 565).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py (arithmétique entière exacte, balayages exhaustifs).
Parties = sections du cours (cours_567.txt) ; autres données que le cours et les exercices.
"""

_CHAPITRE = {
    "notion": 565,
    "titre": "PGCD, théorèmes de Bézout et de Gauss",
    "parties": [
        "PGCD et algorithme d'Euclide",
        "Théorèmes de Bézout et de Gauss",
        "Congruences linéaires et inverses",
        "Équations diophantiennes",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : PGCD, Bézout
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Calculer un PGCD",
        "partie": "PGCD et algorithme d'Euclide",
        "enonce": r"$\mathrm{PGCD}(84, 60)$ est égal à :",
        "choix": [r"$12$", r"$6$", r"$24$", r"$4$"],
        "bonne": 0,
        "explication": r"""Algorithme d'Euclide : $84 = 60 \times 1 + 24$, $60 = 24 \times 2 + 12$, $24 = 12 \times 2 + 0$.

::: resultat
Le dernier reste non nul est $12$ : $\mathrm{PGCD}(84, 60) = 12$.
:::

::: attention Erreur fréquente
Donner un diviseur commun qui n'est pas le plus grand ($6$, $4$) : le PGCD est le **dernier reste non nul**.
:::""",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Premiers entre eux",
        "partie": "Théorèmes de Bézout et de Gauss",
        "enonce": r"$21$ et $40$ sont premiers entre eux.",
        "reponse": True,
        "explication": r"""$21 = 3 \times 7$ et $40 = 2^3 \times 5$ n'ont aucun facteur premier commun : $\mathrm{PGCD}(21, 40) = 1$. (Bézout : $21 \times 21 - 40 \times 11 = 441 - 440 = 1$.)

::: resultat
Vrai, bien qu'aucun des deux ne soit un nombre premier.
:::""",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Algorithme d'Euclide",
        "partie": "PGCD et algorithme d'Euclide",
        "enonce": r"Avec l'algorithme d'Euclide, calculer $\mathrm{PGCD}(437, 323)$.",
        "nature": "nombre",
        "reponses": ["19"],
        "placeholder": "un entier",
        "acceptees": ["19"],
        "refusees": ["0", "1", "95", "114"],
        "explication": r"""On effectue les divisions euclidiennes successives :

$$
\begin{aligned}
437 &= 323 \times 1 + 114 \\
323 &= 114 \times 2 + 95 \\
114 &= 95 \times 1 + 19 \\
95 &= 19 \times 5 + 0
\end{aligned}
$$

::: resultat
$\mathrm{PGCD}(437, 323) = 19$ ($437 = 19 \times 23$ et $323 = 19 \times 17$).
:::

::: attention Erreur fréquente
Prendre le dernier reste, qui est nul : c'est le dernier reste **non nul**.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Couple de Bézout",
        "partie": "Théorèmes de Bézout et de Gauss",
        "enonce": r"Remettre dans l'ordre la recherche d'un couple $(u, v)$ tel que $17u + 5v = 1$.",
        "etapes": [
            r"$17 = 5 \times 3 + 2$ et $5 = 2 \times 2 + 1$",
            r"$1 = 5 - 2 \times 2$",
            r"$1 = 5 - 2 \times (17 - 5 \times 3)$",
            r"$1 = 17 \times (-2) + 5 \times 7$ : $(u, v) = (-2, 7)$",
        ],
        "explication": r"""Algorithme d'Euclide étendu : on écrit les divisions, on isole le dernier reste non nul, puis on remplace chaque reste par son expression en remontant.

::: resultat
$17 \times (-2) + 5 \times 7 = -34 + 35 = 1$.
:::

::: attention Erreur fréquente
Oublier les parenthèses en remplaçant $2$ par $17 - 5 \times 3$ : le signe moins porte sur toute l'expression.
:::""",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Bézout et Gauss",
        "partie": "Théorèmes de Bézout et de Gauss",
        "enonce": r"Cocher les affirmations **vraies** ($n$ et $c$ sont des entiers).",
        "choix": [
            r"L'équation $12x + 18y = 1$ n'a pas de solution entière.",
            r"$n$ et $2n + 1$ sont premiers entre eux.",
            r"Si $5$ divise $3c$, alors $5$ divise $c$.",
            r"Si $6$ divise $4c$, alors $6$ divise $c$.",
            r"Si $\mathrm{PGCD}(a, b) = 1$, alors $a$ ou $b$ est un nombre premier.",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""- $12x + 18y$ est toujours multiple de $6$, il ne peut pas valoir $1$.
- $(2n + 1) - 2 \times n = 1$ : Bézout.
- Gauss : $5 \mid 3c$ et $\mathrm{PGCD}(5, 3) = 1$.
- Faux : $c = 3$ donne $6 \mid 12$ mais $6 \nmid 3$ ($\mathrm{PGCD}(6, 4) = 2$).
- Faux : $8$ et $15$ sont premiers entre eux.

::: resultat
Vraies : l'équation sans solution, $n$ et $2n + 1$ premiers entre eux, et le théorème de Gauss avec $5$ et $3$.
:::""",
    },

    # ================================================================ quiz 2 : inverses et congruences linéaires
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Inverse modulo 9",
        "partie": "Congruences linéaires et inverses",
        "enonce": r"Un inverse de $4$ modulo $9$ est :",
        "choix": [r"$7$", r"$2$", r"$5$", r"$4$"],
        "bonne": 0,
        "explication": r"""On cherche $u$ tel que $4u \equiv 1 \pmod{9}$ : $4 \times 7 = 28 = 3 \times 9 + 1$.

::: resultat
$7$ est un inverse de $4$ modulo $9$.
:::

::: attention Erreur fréquente
Confondre avec l'opposé ($4 + 5 = 9$, donc $5 \equiv -4$) : l'inverse se teste avec un **produit** égal à $1$ modulo $9$.
:::""",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Existence d'un inverse",
        "partie": "Congruences linéaires et inverses",
        "enonce": r"$6$ a un inverse modulo $15$.",
        "reponse": False,
        "explication": r"""$a$ a un inverse modulo $n$ si et seulement si $\mathrm{PGCD}(a, n) = 1$. Or $\mathrm{PGCD}(6, 15) = 3$ : $6u - 1$ ne peut jamais être multiple de $15$.

::: resultat
Faux.
:::""",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Résoudre ax ≡ b",
        "partie": "Congruences linéaires et inverses",
        "enonce": r"Résoudre $7x \equiv 3 \pmod{10}$ : donner le reste $r$ de $x$ modulo $10$ ($0 \leqslant r \leqslant 9$).",
        "nature": "nombre",
        "reponses": ["9"],
        "placeholder": "un entier",
        "acceptees": ["9"],
        "refusees": ["3", "1", "7", "21"],
        "explication": r"""$\mathrm{PGCD}(7, 10) = 1$ ; $7 \times 3 = 21 \equiv 1 \pmod{10}$ : $3$ est un inverse de $7$. On multiplie par $3$ :

$$7x \equiv 3 \iff 21x \equiv 9 \iff x \equiv 9 \pmod{10}$$

::: resultat
$x \equiv 9 \pmod{10}$ (vérification : $7 \times 9 = 63 \equiv 3$).
:::

::: attention Erreur fréquente
« Diviser par $7$ » : on multiplie par un **inverse** de $7$ modulo $10$.
:::""",
    },
    {
        "id": "b4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Congruences linéaires",
        "partie": "Congruences linéaires et inverses",
        "enonce": r"Associer chaque congruence à l'ensemble de ses solutions.",
        "gauche": [r"$2x \equiv 1 \pmod{5}$", r"$4x \equiv 6 \pmod{10}$", r"$6x \equiv 3 \pmod{9}$", r"$4x \equiv 2 \pmod{8}$"],
        "droite": [r"$x \equiv 3 \pmod{5}$", r"$x \equiv 4 \pmod{5}$", r"$x \equiv 2 \pmod{3}$", r"aucune solution"],
        "explication": r"""- $3$ est un inverse de $2$ modulo $5$ : $x \equiv 3$.
- $\mathrm{PGCD}(4, 10) = 2$ divise $6$ : $2x \equiv 3 \pmod{5}$, puis $x \equiv 3 \times 3 = 9 \equiv 4$.
- $\mathrm{PGCD}(6, 9) = 3$ divise $3$ : $2x \equiv 1 \pmod{3}$, donc $x \equiv 2$.
- $\mathrm{PGCD}(4, 8) = 4$ ne divise pas $2$ : aucune solution.

::: resultat
$x \equiv 3 \pmod{5}$ ; $x \equiv 4 \pmod{5}$ ; $x \equiv 2 \pmod{3}$ ; aucune solution.
:::

::: attention Erreur fréquente
Diviser $a$ et $b$ par le PGCD sans diviser aussi le **module**.
:::""",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Bézout, Gauss et Python",
        "partie": "Théorèmes de Bézout et de Gauss",
        "enonce": r"""On rappelle la fonction :

```python
def pgcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a
```

Cocher les affirmations **vraies**.""",
        "choix": [
            r"Si $au + bv = 1$ avec $u$, $v$ entiers, alors $\mathrm{PGCD}(a, b) = 1$.",
            r"Si $au + bv = 3$ avec $u$, $v$ entiers, alors $\mathrm{PGCD}(a, b) = 3$.",
            r"Si $4$ et $9$ divisent $n$, alors $36$ divise $n$.",
            r"`pgcd(437, 323)` renvoie `19`.",
            r"$a$ a un inverse modulo $n$ si et seulement si $a$ est un nombre premier.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""- Tout diviseur commun divise $au + bv = 1$.
- Faux : le PGCD **divise** $3$ ; par exemple $1 \times 3 + 2 \times 0 = 3$ alors que $\mathrm{PGCD}(1, 2) = 1$.
- Corollaire de Gauss : $\mathrm{PGCD}(4, 9) = 1$.
- La boucle reproduit l'algorithme d'Euclide.
- Faux : il faut $\mathrm{PGCD}(a, n) = 1$ ; par exemple $4$ a un inverse modulo $9$.

::: resultat
Vraies : la réciproque de Bézout, le corollaire avec $4$ et $9$, et `pgcd(437, 323)`.
:::""",
    },

    # ================================================================ quiz 3 : équations diophantiennes
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Existence de solutions",
        "partie": "Équations diophantiennes",
        "enonce": r"L'équation $6x + 9y = 5$, d'inconnues entières $x$ et $y$, a :",
        "choix": [r"aucune solution", r"exactement une solution", r"exactement deux solutions", r"une infinité de solutions"],
        "bonne": 0,
        "explication": r"""$\mathrm{PGCD}(6, 9) = 3$ divise toujours $6x + 9y$, mais $3$ ne divise pas $5$.

::: resultat
Aucune solution entière.
:::

::: attention Erreur fréquente
Chercher une solution « à la main » sans tester d'abord si le PGCD divise le second membre.
:::""",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Solution particulière",
        "partie": "Équations diophantiennes",
        "enonce": r"$(2\,;1)$ est une solution de $4x - 5y = 3$.",
        "reponse": True,
        "explication": r"""$4 \times 2 - 5 \times 1 = 8 - 5 = 3$.

::: resultat
Vrai : c'est une solution particulière.
:::""",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Compter des solutions",
        "partie": "Équations diophantiennes",
        "enonce": r"Les solutions entières de $4x - 5y = 3$ sont $x = 2 + 5k$, $y = 1 + 4k$ ($k \in \mathbb{Z}$). Combien de solutions vérifient $0 \leqslant x \leqslant 30$ et $y \geqslant 0$ ?",
        "nature": "nombre",
        "reponses": ["6"],
        "placeholder": "un entier",
        "acceptees": ["6"],
        "refusees": ["5", "7", "30", "31"],
        "explication": r"""$x \geqslant 0$ et $y \geqslant 0$ donnent $k \geqslant 0$ ; $x \leqslant 30$ donne $5k \leqslant 28$, soit $k \leqslant 5$.

::: resultat
$k \in \{0, 1, 2, 3, 4, 5\}$ : $6$ solutions, de $(2\,;1)$ à $(27\,;21)$.
:::

::: attention Erreur fréquente
Oublier $k = 0$ ou compter $k = 6$ ($x = 32 > 30$).
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Résoudre ax + by = c",
        "partie": "Équations diophantiennes",
        "enonce": r"Remettre dans l'ordre la résolution de $7x + 3y = 2$ dans $\mathbb{Z}^2$.",
        "etapes": [
            r"$\mathrm{PGCD}(7, 3) = 1$ et $7 \times (-1) + 3 \times 3 = 2$ : $(-1\,;3)$ est une solution particulière",
            r"Par différence, $7(x + 1) = -3(y - 3)$",
            r"$3$ divise $7(x + 1)$ et $\mathrm{PGCD}(3, 7) = 1$, donc $3$ divise $x + 1$ (Gauss)",
            r"$x = -1 + 3k$, puis $y = 3 - 7k$ ; réciproquement, ces couples conviennent",
        ],
        "explication": r"""Solution particulière, soustraction, théorème de Gauss, puis réciproque.

::: resultat
Les solutions sont les couples $(-1 + 3k\,;3 - 7k)$, $k \in \mathbb{Z}$.
:::

::: attention Erreur fréquente
Inverser les pas : $x$ avance de $3$ (le coefficient de $y$) et $y$ de $-7$.
:::""",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Un problème concret",
        "partie": "Équations diophantiennes",
        "enonce": r"On veut payer $50$ € avec des billets de $5$ € et de $20$ € : $5x + 20y = 50$, avec $x$, $y$ entiers naturels. Cocher les affirmations **vraies**.",
        "choix": [
            r"L'équation se ramène à $x + 4y = 10$.",
            r"Il y a exactement $3$ façons de payer.",
            r"On peut payer exactement $52$ € avec ces billets.",
            r"Si $(x_0, y_0)$ est solution de $x + 4y = 10$, alors $(x_0 - 4, y_0 + 1)$ aussi.",
            r"L'équation $x + 4y = 10$ n'a qu'un nombre fini de solutions dans $\mathbb{Z}^2$.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""- On divise par $\mathrm{PGCD}(5, 20) = 5$.
- $y \in \{0, 1, 2\}$ et $x = 10 - 4y \in \{10, 6, 2\}$.
- Faux : $5x + 20y$ est un multiple de $5$.
- $(x_0 - 4) + 4(y_0 + 1) = x_0 + 4y_0 = 10$.
- Faux : dans $\mathbb{Z}^2$, $(10 - 4k\,;k)$ donne une infinité de solutions ; ce sont les conditions $x, y \geqslant 0$ qui en limitent le nombre.

::: resultat
Vraies : $x + 4y = 10$, les $3$ façons de payer, et le passage d'une solution à une autre.
:::""",
    },
]

# Quiz 4 « Épreuve de synthèse » (consigne du 2026-12-02) : fichier exercice.py, dans le même dossier
import importlib.util as _ilu
from pathlib import Path as _Path
_spec = _ilu.spec_from_file_location("exercice565", _Path(__file__).with_name("exercice.py"))
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "PGCD et Bézout",
        "intro": "Algorithme d'Euclide, entiers premiers entre eux, couple de Bézout et théorème de Gauss.",
        "duree": 7,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Inverses et congruences linéaires",
        "intro": "Inverse modulo n, résolution de ax ≡ b (mod n), Bézout et Gauss en action.",
        "duree": 8,
        "parties": [_P[2], _P[1]],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Équations diophantiennes",
        "intro": "Existence de solutions, solution particulière, solutions générales et problèmes concrets.",
        "duree": 8,
        "parties": [_P[3]],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
