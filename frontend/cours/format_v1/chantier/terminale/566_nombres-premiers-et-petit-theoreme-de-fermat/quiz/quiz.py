# -*- coding: utf-8 -*-
"""Quiz du chapitre « Nombres premiers et petit théorème de Fermat » (maths expertes, notion 566).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py (arithmétique entière exacte, pow modulaire, balayages).
Parties = sections du cours (cours_568.txt) ; autres données que le cours et les exercices.
"""

_CHAPITRE = {
    "notion": 566,
    "titre": "Nombres premiers et petit théorème de Fermat",
    "parties": [
        "Nombres premiers",
        "Décomposition en facteurs premiers",
        "Petit théorème de Fermat",
        "Chiffrement RSA",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : nombres premiers, décomposition
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Reconnaître un premier",
        "partie": "Nombres premiers",
        "enonce": r"Lequel de ces entiers est un nombre premier ?",
        "choix": [r"$97$", r"$91$", r"$87$", r"$1$"],
        "bonne": 0,
        "explication": r"""$\sqrt{97} \approx 9{,}8$ : aucun des premiers $2$, $3$, $5$, $7$ ne divise $97$. En revanche $91 = 7 \times 13$, $87 = 3 \times 29$, et $1$ n'est pas premier (un seul diviseur positif).

::: resultat
$97$ est premier.
:::

::: attention Erreur fréquente
Croire que $91$ est premier parce qu'il n'est divisible ni par $2$, ni par $3$, ni par $5$ : il faut tester **tous** les premiers jusqu'à $\sqrt{91}$, dont $7$.
:::""",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Jusqu'où tester",
        "partie": "Nombres premiers",
        "enonce": r"Pour savoir si $323$ est premier, il suffit de tester les nombres premiers inférieurs ou égaux à $17$.",
        "reponse": True,
        "explication": r"""$\sqrt{323} \approx 17{,}97$ : un entier composé a un diviseur premier inférieur ou égal à sa racine carrée. Ici, $17$ divise $323 = 17 \times 19$.

::: resultat
Vrai : $323$ n'est pas premier.
:::""",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Nombre de diviseurs",
        "partie": "Décomposition en facteurs premiers",
        "enonce": r"Combien l'entier $252$ a-t-il de diviseurs positifs ?",
        "nature": "nombre",
        "reponses": ["18"],
        "placeholder": "un entier",
        "acceptees": ["18", "3*3*2"],
        "refusees": ["5", "12", "6", "36"],
        "explication": r"""On décompose par divisions successives : $252 = 2^2 \times 3^2 \times 7$. Un diviseur s'écrit $2^a \times 3^b \times 7^c$ avec $0 \leqslant a \leqslant 2$, $0 \leqslant b \leqslant 2$, $0 \leqslant c \leqslant 1$.

$$(2 + 1)(2 + 1)(1 + 1) = 18$$

::: resultat
$252$ a $18$ diviseurs positifs.
:::

::: attention Erreur fréquente
Additionner les exposants ($2 + 2 + 1 = 5$) : on **multiplie** les $(\alpha_i + 1)$.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Décompositions",
        "partie": "Décomposition en facteurs premiers",
        "enonce": r"Associer chaque entier à sa décomposition en facteurs premiers.",
        "gauche": [r"$180$", r"$196$", r"$231$", r"$250$"],
        "droite": [r"$2^2 \times 3^2 \times 5$", r"$2^2 \times 7^2$", r"$3 \times 7 \times 11$", r"$2 \times 5^3$"],
        "explication": r"""On divise successivement par les plus petits premiers possibles :

- $180 = 2 \times 90 = 2^2 \times 45 = 2^2 \times 3^2 \times 5$ ;
- $196 = 4 \times 49 = 2^2 \times 7^2$ ;
- $231 = 3 \times 77 = 3 \times 7 \times 11$ ;
- $250 = 2 \times 125 = 2 \times 5^3$.

::: resultat
$2^2 \times 3^2 \times 5$ ; $2^2 \times 7^2$ ; $3 \times 7 \times 11$ ; $2 \times 5^3$.
:::

::: attention Erreur fréquente
S'arrêter à un facteur non premier, comme $180 = 4 \times 45$.
:::""",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Premiers et décomposition",
        "partie": "Décomposition en facteurs premiers",
        "enonce": r"Cocher les affirmations **vraies** ($n$ est un entier).",
        "choix": [
            r"Si $7$ divise $3n$, alors $7$ divise $n$.",
            r"Pour $n \geqslant 3$, $n^2 - 1$ n'est jamais premier.",
            r"$\mathrm{PGCD}(252, 180) = 2^2 \times 3^2 \times 5 \times 7$.",
            r"$441 = 3^2 \times 7^2$ est le carré d'un entier.",
            r"Il existe un plus grand nombre premier.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""- $7$ est premier et ne divise pas $3$ (théorème de Gauss).
- $n^2 - 1 = (n - 1)(n + 1)$, avec $n - 1 \geqslant 2$ et $n + 1 \geqslant 2$.
- Faux : le PGCD prend les facteurs **communs** avec les plus petits exposants : $2^2 \times 3^2 = 36$.
- Tous les exposants sont pairs : $441 = 21^2$.
- Faux : il existe une infinité de nombres premiers.

::: resultat
Vraies : Gauss avec $7$, $n^2 - 1$ composé, et $441 = 21^2$.
:::""",
    },

    # ================================================================ quiz 2 : petit théorème de Fermat
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Appliquer Fermat",
        "partie": "Petit théorème de Fermat",
        "enonce": r"D'après le petit théorème de Fermat, $3^{10}$ est congru modulo $11$ à :",
        "choix": [r"$1$", r"$3$", r"$10$", r"$0$"],
        "bonne": 0,
        "explication": r"""$11$ est premier et ne divise pas $3$ : $3^{11 - 1} \equiv 1 \pmod{11}$.

::: resultat
$3^{10} \equiv 1 \pmod{11}$.
:::

::: attention Erreur fréquente
Confondre avec $a^p \equiv a$ : c'est $3^{11} \equiv 3$, pas $3^{10}$.
:::""",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Hypothèse de Fermat",
        "partie": "Petit théorème de Fermat",
        "enonce": r"Pour tout entier $a$, $a^{12} \equiv 1 \pmod{13}$.",
        "reponse": False,
        "explication": r"""Il faut que $13$ ne divise pas $a$. Pour $a = 13$ : $13^{12} \equiv 0 \pmod{13}$.

::: resultat
Faux. En revanche, $a^{13} \equiv a \pmod{13}$ est vrai pour **tout** entier $a$.
:::""",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Grande puissance",
        "partie": "Petit théorème de Fermat",
        "enonce": r"Quel est le reste de la division euclidienne de $3^{2026}$ par $11$ ?",
        "nature": "nombre",
        "reponses": ["3"],
        "placeholder": "un entier",
        "acceptees": ["3"],
        "refusees": ["9", "1", "5", "4"],
        "explication": r"""$11$ est premier et ne divise pas $3$ : $3^{10} \equiv 1 \pmod{11}$. Comme $2026 = 10 \times 202 + 6$ :

$$3^{2026} = \left(3^{10}\right)^{202} \times 3^6 \equiv 3^6 = 729 \pmod{11}$$

et $729 = 11 \times 66 + 3$.

::: resultat
Le reste est $3$ (on pouvait aussi utiliser la période $5$ : $3^5 = 243 \equiv 1$).
:::

::: attention Erreur fréquente
Réduire l'exposant modulo $11$ au lieu de modulo $10 = p - 1$.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Méthode avec Fermat",
        "partie": "Petit théorème de Fermat",
        "enonce": r"Remettre dans l'ordre le calcul du reste de $3^{100}$ dans la division par $17$.",
        "etapes": [
            r"$17$ est premier et ne divise pas $3$",
            r"Donc $3^{16} \equiv 1 \pmod{17}$ (Fermat)",
            r"$100 = 16 \times 6 + 4$",
            r"$3^{100} = \left(3^{16}\right)^6 \times 3^4$",
            r"$3^{100} \equiv 3^4 = 81 \equiv 13 \pmod{17}$",
        ],
        "explication": r"""Vérifier les hypothèses, appliquer Fermat, diviser l'exposant par $p - 1$, conclure.

::: resultat
Le reste de $3^{100}$ modulo $17$ est $13$ ($81 = 4 \times 17 + 13$).
:::

::: attention Erreur fréquente
Diviser l'exposant par $17$ au lieu de $16$.
:::""",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Test de Fermat",
        "partie": "Petit théorème de Fermat",
        "enonce": r"Cocher les affirmations **vraies**.",
        "choix": [
            r"$2^{340} \equiv 1 \pmod{341}$ prouve que $341$ est premier.",
            r"En Python, `pow(2, 14, 15)` renvoie `4`, ce qui prouve que $15$ n'est pas premier.",
            r"Pour tout entier $n$, $n^7 - n$ est divisible par $7$.",
            r"Si $p$ est premier, $a^p \equiv a \pmod{p}$ pour tout entier $a$.",
            r"La période des restes de $2^k$ modulo $7$ est $6$.",
        ],
        "bonnes": [1, 2, 3],
        "explication": r"""- Faux : la réciproque de Fermat est fausse ; $341 = 11 \times 31$.
- Si $15$ était premier, on aurait $2^{14} \equiv 1 \pmod{15}$ ; or on obtient $4$ (contraposée de Fermat).
- Fermat avec $p = 7$ : $n^7 \equiv n \pmod{7}$.
- C'est la seconde forme du théorème.
- Faux : $2^3 = 8 \equiv 1 \pmod{7}$, la période est $3$, un diviseur de $6$.

::: resultat
Vraies : le test sur $15$, $7 \mid n^7 - n$, et $a^p \equiv a$.
:::""",
    },

    # ================================================================ quiz 3 : RSA
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Les clés",
        "partie": "Chiffrement RSA",
        "enonce": r"Dans le chiffrement RSA, la clé **publique**, connue de tous, est :",
        "choix": [r"le couple $(n\,;e)$", r"le couple $(p\,;q)$", r"l'entier $d$", r"le couple $(n\,;d)$"],
        "bonne": 0,
        "explication": r"""$n = pq$ et $e$ sont publiés : tout le monde peut chiffrer. $p$, $q$ et $d$ restent secrets : seul le destinataire peut déchiffrer.

::: resultat
La clé publique est $(n\,;e)$.
:::

::: attention Erreur fréquente
Publier $d$ : c'est la clé **secrète** de déchiffrement.
:::""",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Fabriquer n",
        "partie": "Chiffrement RSA",
        "enonce": r"Avec $p = 5$ et $q = 11$, on a $n = 55$ et $(p - 1)(q - 1) = 40$.",
        "reponse": True,
        "explication": r"""$n = 5 \times 11 = 55$ et $(5 - 1)(11 - 1) = 4 \times 10 = 40$.

::: resultat
Vrai.
:::""",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Clé secrète",
        "partie": "Chiffrement RSA",
        "enonce": r"Avec $n = 55$ et $e = 3$, la clé secrète $d$ est l'inverse de $3$ modulo $40$, avec $0 < d < 40$. Donner $d$.",
        "nature": "nombre",
        "reponses": ["27"],
        "placeholder": "un entier",
        "acceptees": ["27"],
        "refusees": ["13", "3", "37", "7"],
        "explication": r"""On cherche $d$ tel que $3d \equiv 1 \pmod{40}$. Bézout : $40 = 3 \times 13 + 1$, donc $1 = 40 - 3 \times 13$, soit $3 \times (-13) \equiv 1 \pmod{40}$, et $-13 \equiv 27$.

::: resultat
$d = 27$ ($3 \times 27 = 81 = 2 \times 40 + 1$).
:::

::: attention Erreur fréquente
Donner $-13$ ou $13$ : on veut un inverse positif, ici $-13 + 40 = 27$.
:::""",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Calculs avec pow",
        "partie": "Chiffrement RSA",
        "enonce": r"En Python, `pow(a, k, n)` renvoie le reste de $a^k$ modulo $n$. Associer chaque appel à sa valeur.",
        "gauche": [r"`pow(2, 3, 55)`", r"`pow(8, 27, 55)`", r"`pow(3, 4, 5)`", r"`pow(7, 3, 55)`"],
        "droite": [r"`8`", r"`2`", r"`1`", r"`13`"],
        "explication": r"""- $2^3 = 8$ : chiffrement du message $m = 2$.
- Déchiffrement de $c = 8$ avec $d = 27$ : on retrouve $m = 2$.
- Fermat : $5$ est premier et ne divise pas $3$, donc $3^4 \equiv 1 \pmod{5}$.
- $7^3 = 343 = 6 \times 55 + 13$.

::: resultat
`8` ; `2` ; `1` ; `13`.
:::

::: attention Erreur fréquente
Penser que le déchiffrement donne un autre nombre : c'est tout l'intérêt de RSA, $c^d \equiv m \pmod{n}$.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Pourquoi RSA marche",
        "partie": "Chiffrement RSA",
        "enonce": r"Cocher les affirmations **vraies**.",
        "choix": [
            r"$e$ doit être premier avec $(p - 1)(q - 1)$ pour que $d$ existe.",
            r"Connaissant $n = pq$, il est facile de retrouver $p$ et $q$ quand ils ont des centaines de chiffres.",
            r"Le déchiffrement redonne $m$ car $m^{ed} \equiv m \pmod{n}$.",
            r"Avec $n = 55$ et $e = 3$, le message $m = 2$ est chiffré en $c = 8$.",
            r"Avec $n = 55$, on peut choisir $e = 4$.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""- $d$ est un inverse de $e$ modulo $(p - 1)(q - 1)$ : il existe si et seulement si leur PGCD vaut $1$.
- Faux : factoriser un très grand $n$ est hors de portée ; c'est ce qui rend RSA sûr.
- Petit théorème de Fermat modulo $p$ et modulo $q$, puis corollaire de Gauss.
- $2^3 = 8 < 55$.
- Faux : $\mathrm{PGCD}(4, 40) = 4 \neq 1$.

::: resultat
Vraies : la condition sur $e$, $m^{ed} \equiv m$, et le chiffrement $c = 8$.
:::""",
    },
]

# Quiz 4 « Épreuve de synthèse » (consigne du 2026-12-02) : fichier exercice.py, dans le même dossier
import importlib.util as _ilu
from pathlib import Path as _Path
_spec = _ilu.spec_from_file_location("exercice566", _Path(__file__).with_name("exercice.py"))
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Nombres premiers et décomposition",
        "intro": "Reconnaître un premier, décomposer, compter les diviseurs.",
        "duree": 7,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Petit théorème de Fermat",
        "intro": "Restes de grandes puissances, hypothèses du théorème et test de Fermat.",
        "duree": 8,
        "parties": [_P[2]],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Le chiffrement RSA",
        "intro": "Clés publique et secrète, chiffrer et déchiffrer, pourquoi le système marche.",
        "duree": 8,
        "parties": [_P[3]],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
