# -*- coding: utf-8 -*-
"""Quiz du chapitre « Divisibilité, division euclidienne et congruences » (maths expertes, notion 103).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py (calcul entier exact, balayages exhaustifs).
Parties = sections du cours (cours_109.txt) ; autres données que le cours et les exercices.
"""

_CHAPITRE = {
    "notion": 103,
    "titre": "Divisibilité, division euclidienne et congruences",
    "parties": [
        "Divisibilité dans Z",
        "Division euclidienne",
        "Congruences et puissances",
        "Disjonction des cas et critères",
        "Récurrence et chiffre des unités",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : divisibilité, division euclidienne
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Reste positif",
        "partie": "Division euclidienne",
        "enonce": r"La division euclidienne de $-23$ par $5$ donne :",
        "choix": [r"$q = -5$ et $r = 2$", r"$q = -4$ et $r = -3$", r"$q = -4$ et $r = 3$", r"$q = 4$ et $r = 3$"],
        "bonne": 0,
        "explication": r"""On cherche $-23 = 5q + r$ avec $0 \leqslant r < 5$. Le multiple de $5$ juste en dessous de $-23$ est $-25 = 5 \times (-5)$ :

$$-23 = 5 \times (-5) + 2$$

::: resultat
$q = -5$ et $r = 2$.
:::

::: attention Erreur fréquente
Écrire $-23 = 5 \times (-4) - 3$ : le reste doit être **positif ou nul**.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Diviseurs",
        "partie": "Divisibilité dans Z",
        "enonce": r"L'entier $36$ a exactement $9$ diviseurs positifs.",
        "reponse": True,
        "explication": r"""On teste de $1$ à $\sqrt{36} = 6$ : paires $1 \times 36$, $2 \times 18$, $3 \times 12$, $4 \times 9$ et $6 \times 6$ (une seule fois).

::: resultat
Vrai : $1$, $2$, $3$, $4$, $6$, $9$, $12$, $18$, $36$.
:::

::: attention Erreur fréquente
Compter $6$ deux fois dans la paire $6 \times 6$.
:::""",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Éliminer n",
        "partie": "Divisibilité dans Z",
        "enonce": r"Combien d'entiers naturels $n$ vérifient : $n - 1$ divise $n + 11$ ?",
        "nature": "nombre",
        "reponses": ["7"],
        "placeholder": "un entier",
        "acceptees": ["7"],
        "refusees": ["6", "12", "5", "8"],
        "explication": r"""$n - 1$ divise $n - 1$, donc $n - 1 \mid n + 11 \iff n - 1 \mid (n + 11) - (n - 1) = 12$.

Comme $n \geqslant 0$, $n - 1 \geqslant -1$ ; les diviseurs de $12$ possibles sont $-1$, $1$, $2$, $3$, $4$, $6$, $12$, d'où $n \in \{0, 2, 3, 4, 5, 7, 13\}$.

::: resultat
$7$ entiers naturels.
:::

::: attention Erreur fréquente
Oublier le diviseur négatif $-1$ (c'est-à-dire $n = 0$) : on trouverait $6$.
:::""",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Divisions par 7",
        "partie": "Division euclidienne",
        "enonce": r"Associer chaque entier $a$ au quotient et au reste de sa division euclidienne par $7$.",
        "gauche": [r"$a = 100$", r"$a = -100$", r"$a = 49$", r"$a = 6$"],
        "droite": [r"$q = 14$, $r = 2$", r"$q = -15$, $r = 5$", r"$q = 7$, $r = 0$", r"$q = 0$, $r = 6$"],
        "explication": r"""- $100 = 7 \times 14 + 2$ ;
- $-100 = 7 \times (-15) + 5$ (le multiple juste en dessous de $-100$ est $-105$) ;
- $49 = 7 \times 7 + 0$ : $7$ divise $49$ ;
- $6 = 7 \times 0 + 6$.

::: resultat
$(14\,;2)$ ; $(-15\,;5)$ ; $(7\,;0)$ ; $(0\,;6)$.
:::

::: attention Erreur fréquente
Pour $-100$, prendre $q = -14$ et $r = -2$ : un reste n'est jamais négatif.
:::""",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Règles de divisibilité",
        "partie": "Divisibilité dans Z",
        "enonce": r"Cocher les affirmations **vraies** ($a$, $b$, $c$, $n$ sont des entiers).",
        "choix": [
            r"Si $a \mid b$ et $a \mid c$, alors $a \mid 3b - 2c$.",
            r"Si $a \mid bc$, alors $a \mid b$ ou $a \mid c$.",
            r"Le reste de la division euclidienne d'un entier par $6$ peut valoir $6$.",
            r"Tout entier impair s'écrit $4k + 1$ ou $4k + 3$, avec $k$ entier.",
            r"Si $4 \mid n$ et $6 \mid n$, alors $24 \mid n$.",
        ],
        "bonnes": [0, 3],
        "explication": r"""- $a$ divise toute combinaison $bu + cv$.
- Faux : $6 \mid 4 \times 3$, mais $6 \nmid 4$ et $6 \nmid 3$.
- Faux : le reste vérifie $0 \leqslant r < 6$.
- Les restes modulo $4$ sont $0$, $1$, $2$, $3$ ; les impairs ont le reste $1$ ou $3$.
- Faux : $12$ est divisible par $4$ et par $6$, pas par $24$.

::: resultat
Vraies : la combinaison $3b - 2c$, et l'écriture des impairs.
:::""",
    },

    # ================================================================ quiz 2 : congruences
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Congruence et reste",
        "partie": "Congruences et puissances",
        "enonce": r"Le reste de $23$ modulo $6$, c'est-à-dire l'entier $r$ tel que $23 \equiv r \pmod{6}$ et $0 \leqslant r < 6$, est :",
        "choix": [r"$5$", r"$3$", r"$4$", r"$2$"],
        "bonne": 0,
        "explication": r"""$23 = 6 \times 3 + 5$, donc $23 - 5 = 18$ est un multiple de $6$.

::: resultat
$23 \equiv 5 \pmod{6}$ (on a aussi $23 \equiv -1 \pmod{6}$, mais $-1$ n'est pas un reste).
:::

::: attention Erreur fréquente
Donner le quotient $3$ au lieu du reste.
:::""",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "On ne divise pas",
        "partie": "Congruences et puissances",
        "enonce": r"Si $3a \equiv 3b \pmod{9}$, alors $a \equiv b \pmod{9}$.",
        "reponse": False,
        "explication": r"""Contre-exemple : $3 \times 0 = 0$ et $3 \times 3 = 9 \equiv 0 \pmod{9}$, donc $3 \times 0 \equiv 3 \times 3 \pmod{9}$, mais $0 \not\equiv 3 \pmod{9}$.

::: resultat
Faux : on ne simplifie pas une congruence par un facteur.
:::""",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Reste d'une grande puissance",
        "partie": "Congruences et puissances",
        "enonce": r"Quel est le reste de la division euclidienne de $2^{2027}$ par $9$ ?",
        "nature": "nombre",
        "reponses": ["5"],
        "placeholder": "un entier",
        "acceptees": ["5"],
        "refusees": ["2", "8", "1", "7"],
        "explication": r"""Restes de $2^k$ modulo $9$ : $2$, $4$, $8$, $7$, $5$, puis $2^6 = 64 = 9 \times 7 + 1 \equiv 1$. Les restes se répètent avec la période $6$.

$$
\begin{aligned}
2027 &= 6 \times 337 + 5 \\
2^{2027} &= \left(2^6\right)^{337} \times 2^5 \equiv 1 \times 32 \equiv 5 \pmod{9}
\end{aligned}
$$

::: resultat
Le reste est $5$.
:::

::: attention Erreur fréquente
Réduire l'exposant modulo $9$ ($2027 \equiv 2$, donc « $2^2 = 4$ ») : l'exposant se réduit modulo la **période** $6$.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Résoudre une congruence",
        "partie": "Disjonction des cas et critères",
        "enonce": r"Remettre dans l'ordre la résolution de $3x \equiv 4 \pmod{5}$.",
        "etapes": [
            r"$x$ est congru modulo $5$ à l'un des restes $0$, $1$, $2$, $3$, $4$.",
            r"Pour ces restes, $3x$ est congru à $0$, $3$, $1$, $4$, $2$ modulo $5$.",
            r"Seul le reste $3$ donne $3x \equiv 4 \pmod{5}$.",
            r"Les solutions sont les entiers $x = 3 + 5k$, $k \in \mathbb{Z}$.",
        ],
        "explication": r"""Méthode : quand le module est petit, on teste **tous** les restes possibles.

::: resultat
$3x \equiv 4 \pmod{5} \iff x \equiv 3 \pmod{5}$ (vérification : $3 \times 3 = 9 = 5 + 4$).
:::

::: attention Erreur fréquente
« Diviser par $3$ » : on ne divise pas une congruence, on teste les restes.
:::""",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Cas et critères",
        "partie": "Disjonction des cas et critères",
        "enonce": r"Cocher les affirmations **vraies** ($n$ est un entier).",
        "choix": [
            r"Un carré est congru à $0$ ou à $1$ modulo $3$.",
            r"$n^2 + n$ est toujours pair.",
            r"$7\,315$ est divisible par $9$.",
            r"$8\,096$ est divisible par $11$.",
            r"Il existe un entier $n$ tel que $n^2 + 1$ soit divisible par $3$.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""- Restes de $n$ : $0$, $1$, $2$ ; restes de $n^2$ : $0$, $1$, $4 \equiv 1$.
- $n^2 + n = n(n + 1)$ est le produit de deux entiers consécutifs, dont l'un est pair.
- Faux : $7 + 3 + 1 + 5 = 16$ n'est pas divisible par $9$.
- Somme alternée à partir des unités : $6 - 9 + 0 - 8 = -11$, divisible par $11$ ($8\,096 = 11 \times 736$).
- Faux : $n^2 + 1 \equiv 1$ ou $2 \pmod{3}$, jamais $0$.

::: resultat
Vraies : les carrés modulo $3$, la parité de $n^2 + n$, et $8\,096$ divisible par $11$.
:::""",
    },

    # ================================================================ quiz 3 : récurrence, chiffre des unités
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Chiffre des unités",
        "partie": "Récurrence et chiffre des unités",
        "enonce": r"Le chiffre des unités de $7^{2026}$ est :",
        "choix": [r"$9$", r"$7$", r"$3$", r"$1$"],
        "bonne": 0,
        "explication": r"""Modulo $10$ : $7^1 \equiv 7$, $7^2 = 49 \equiv 9$, $7^3 \equiv 3$, $7^4 \equiv 1$. Période $4$, et $2026 = 4 \times 506 + 2$ :

$$7^{2026} = \left(7^4\right)^{506} \times 7^2 \equiv 9 \pmod{10}$$

::: resultat
$7^{2026}$ se termine par $9$.
:::

::: attention Erreur fréquente
Diviser l'exposant par $10$ au lieu de la période $4$.
:::""",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Pas de solution entière",
        "partie": "Disjonction des cas et critères",
        "enonce": r"L'équation $x^2 = 3y + 2$ n'a aucune solution en entiers $x$ et $y$.",
        "reponse": True,
        "explication": r"""Modulo $3$, un carré est congru à $0$ ou à $1$, alors que $3y + 2 \equiv 2 \pmod{3}$ : les deux membres ne peuvent pas être égaux.

::: resultat
Vrai.
:::""",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Carrés modulo 7",
        "partie": "Disjonction des cas et critères",
        "enonce": r"Combien de restes différents peut avoir le carré d'un entier dans la division par $7$ ?",
        "nature": "nombre",
        "reponses": ["4"],
        "placeholder": "un entier",
        "acceptees": ["4"],
        "refusees": ["7", "3", "6", "2"],
        "explication": r"""On fait la table des $7$ restes possibles de $x$ : les carrés $0$, $1$, $4$, $9$, $16$, $25$, $36$ ont pour restes $0$, $1$, $4$, $2$, $2$, $4$, $1$.

::: resultat
$4$ restes : $0$, $1$, $2$, $4$ ($3$, $5$ et $6$ ne sont jamais atteints).
:::

::: attention Erreur fréquente
Ne tester que quelques valeurs : la table doit couvrir **tous** les restes de $0$ à $6$.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Divisibilité par récurrence",
        "partie": "Récurrence et chiffre des unités",
        "enonce": r"Remettre dans l'ordre la démonstration par récurrence : pour tout entier naturel $n$, $7$ divise $8^n - 1$.",
        "etapes": [
            r"Initialisation : $8^0 - 1 = 0$, qui est divisible par $7$.",
            r"Hérédité : on suppose que $7$ divise $8^n - 1$ pour un entier $n$.",
            r"Alors $8^{n+1} - 1 = 8\left(8^n - 1\right) + 7$.",
            r"C'est une somme de deux multiples de $7$ : $7$ divise $8^{n+1} - 1$, et la propriété est vraie pour tout $n$.",
        ],
        "explication": r"""Méthode : faire apparaître $u_n$ dans $u_{n+1}$, sous la forme (multiple de $d$) $+\, k \times u_n$.

Avec les congruences, c'est immédiat : $8 \equiv 1 \pmod{7}$, donc $8^n \equiv 1$.

::: resultat
$7$ divise $8^n - 1$ pour tout entier naturel $n$.
:::

::: attention Erreur fréquente
Écrire $8^{n+1} - 1 = 8(8^n - 1)$ : on oublie le $+\,7$ ($8 \times 8^n - 8 + 7$).
:::""",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Puissances et Python",
        "partie": "Récurrence et chiffre des unités",
        "enonce": r"Cocher les affirmations **vraies**.",
        "choix": [
            r"En Python, `pow(7, 2026, 10)` renvoie `9`.",
            r"$8^n - 1$ est divisible par $7$ car $8 \equiv 1 \pmod{7}$.",
            r"Le chiffre des unités de $3^{100}$ est $3$.",
            r"Pour calculer $2^{2027}$ modulo $9$, on peut remplacer l'exposant $2027$ par son reste modulo $9$.",
            r"Pour tout entier naturel $n$, $10^n \equiv 1 \pmod{9}$.",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""- `pow(a, k, n)` donne le reste de $a^k$ modulo $n$ : $9$ (question 1).
- $8^n \equiv 1^n = 1$, donc $8^n - 1 \equiv 0 \pmod{7}$.
- Faux : modulo $10$, $3$, $9$, $7$, $1$ (période $4$) et $100 = 4 \times 25$ : le chiffre des unités est $1$.
- Faux : on réduit l'exposant modulo la période ($6$ ici), pas modulo $9$.
- $10 \equiv 1 \pmod{9}$ : c'est la base du critère de divisibilité par $9$.

::: resultat
Vraies : `pow(7, 2026, 10)`, la divisibilité de $8^n - 1$, et $10^n \equiv 1 \pmod{9}$.
:::""",
    },
]

# Quiz 4 « Épreuve de synthèse » (consigne du 2026-12-02) : fichier exercice.py, dans le même dossier
import importlib.util as _ilu
from pathlib import Path as _Path
_spec = _ilu.spec_from_file_location("exercice103", _Path(__file__).with_name("exercice.py"))
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Divisibilité et division euclidienne",
        "intro": "Diviseurs, combinaisons, quotient et reste (y compris pour un entier négatif).",
        "duree": 7,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Congruences",
        "intro": "Restes, grandes puissances, résolution d'une congruence et critères de divisibilité.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Récurrence et chiffre des unités",
        "intro": "Chiffre des unités, équations sans solution entière, récurrence et Python.",
        "duree": 8,
        "parties": [_P[3], _P[4]],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
