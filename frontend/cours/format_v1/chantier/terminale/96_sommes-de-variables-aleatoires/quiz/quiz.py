# -*- coding: utf-8 -*-
"""Quiz du chapitre « Sommes de variables aléatoires » (Terminale, notion 96) : 3 quiz de 5 questions + épreuve de synthèse.

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py. Construction : python outils/construire_quiz.py <dossier>
Parties = sections du cours (cours_102.txt) : I, II + III, IV, V + VIII, VI + VII + IX. Autres valeurs que le cours.
"""

_CHAPITRE = {
    "notion": 96,
    "titre": "Sommes de variables aléatoires",
    "parties": [
        "Somme de deux variables aléatoires",
        "Espérance et variance d'une somme",
        "Loi binomiale",
        "Échantillons",
        "Méthodes du bac",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : somme, espérance, variance
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Loi de la somme de deux dés",
        "partie": "Somme de deux variables aléatoires",
        "enonce": r"On lance deux dés équilibrés et on note $S$ la somme des deux résultats. $P(S = 4)$ est égal à :",
        "choix": [r"$\dfrac{1}{12}$", r"$\dfrac{1}{36}$", r"$\dfrac{4}{36}$", r"$\dfrac{1}{6}$"],
        "bonne": 0,
        "explication": r"""Les $36$ couples (dé 1 ; dé 2) sont équiprobables. Ceux de somme $4$ : $(1\,;3)$, $(2\,;2)$, $(3\,;1)$.

$$P(S = 4) = \frac{3}{36} = \frac{1}{12}$$

::: resultat
$P(S = 4) = \dfrac{1}{12}$
:::

::: attention Erreur fréquente
Oublier que $(1\,;3)$ et $(3\,;1)$ sont deux issues différentes (les dés se distinguent).
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "saisie",
        "niveau": "Découverte",
        "theme": "Linéarité de l'espérance",
        "partie": "Espérance et variance d'une somme",
        "enonce": r"$E(X) = 2$ et $E(Y) = -3$. Calculer $E(2X + Y + 1)$.",
        "nature": "nombre",
        "reponses": ["2"],
        "placeholder": "un nombre",
        "acceptees": ["2", "4-3+1"],
        "refusees": ["0", "-1", "3", "1"],
        "explication": r"""Linéarité (vraie sans condition) : $E(2X + Y + 1) = 2E(X) + E(Y) + 1$.

$$2 \times 2 + (-3) + 1 = 2$$

::: resultat
$E(2X + Y + 1) = 2$
:::

::: attention Erreur fréquente
Oublier la constante $+1$ : elle s'ajoute à l'espérance (elle ne disparaît que dans la variance).
:::""",
    },
    {
        "id": "a3",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Variance de aX + b",
        "partie": "Espérance et variance d'une somme",
        "enonce": r"Pour toute variable aléatoire $X$, $V(3X - 2) = 3V(X) - 2$.",
        "reponse": False,
        "explication": r"""$V(aX + b) = a^{2}V(X)$ : le coefficient sort **au carré** et la constante disparaît (décaler toutes les valeurs ne change pas leur dispersion).

::: resultat
Faux : $V(3X - 2) = 9V(X)$.
:::

::: attention Erreur fréquente
Traiter la variance comme l'espérance : $E(3X - 2) = 3E(X) - 2$, mais $V(3X - 2) = 9V(X)$.
:::""",
    },
    {
        "id": "a4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Variance d'une différence",
        "partie": "Espérance et variance d'une somme",
        "enonce": r"$X$ et $Y$ sont indépendantes, $V(X) = 3$ et $V(Y) = 2$. Calculer $V(X - 2Y)$.",
        "nature": "nombre",
        "reponses": ["11"],
        "placeholder": "un nombre",
        "acceptees": ["11", "3+8"],
        "refusees": ["-1", "7", "1", "5"],
        "explication": r"""Par indépendance, les variances s'ajoutent, avec les coefficients **au carré** :

$$V(X - 2Y) = V(X) + (-2)^{2}V(Y) = 3 + 4 \times 2$$

::: resultat
$V(X - 2Y) = 11$
:::

::: attention Erreur fréquente
Soustraire les variances ($3 - 4 = -1$) : une variance n'est jamais négative, et $(-2)^{2} = 4$.
:::""",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Règles et pièges",
        "partie": "Espérance et variance d'une somme",
        "enonce": r"Cocher les affirmations **vraies** ($X$ et $Y$ variables aléatoires).",
        "choix": [
            r"$E(X + Y) = E(X) + E(Y)$, même si $X$ et $Y$ ne sont pas indépendantes.",
            r"Si $X$ et $Y$ sont indépendantes, $\sigma(X + Y) = \sigma(X) + \sigma(Y)$.",
            r"Si $X$ et $Y$ sont indépendantes, $V(X - Y) = V(X) + V(Y)$.",
            r"Si $Y = -X$, alors $V(X + Y) = 2V(X)$.",
            r"$V(-X) = V(X)$.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""- La linéarité de l'espérance est **toujours** vraie.
- Ce sont les **variances** qui s'ajoutent : $\sigma(X + Y) = \sqrt{V(X) + V(Y)}$.
- $V(X - Y) = V(X) + (-1)^{2}V(Y)$ par indépendance.
- Si $Y = -X$, $X + Y = 0$ : variance nulle (et $X$, $Y$ ne sont pas indépendantes).
- $V(-X) = (-1)^{2}V(X) = V(X)$.

::: resultat
Vraies : la linéarité de l'espérance, $V(X - Y) = V(X) + V(Y)$ (indépendance), et $V(-X) = V(X)$.
:::

::: attention Erreur fréquente
Additionner les écarts types : on additionne les variances, puis on prend la racine.
:::""",
    },

    # ================================================================ quiz 2 : loi binomiale, échantillons
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Espérance de la loi binomiale",
        "partie": "Loi binomiale",
        "enonce": r"$X$ suit la loi binomiale $\mathcal{B}(50\,;0{,}2)$. $E(X)$ est égal à :",
        "choix": [r"$10$", r"$0{,}2$", r"$50$", r"$8$"],
        "bonne": 0,
        "explication": r"""$E(X) = np = 50 \times 0{,}2$.

::: resultat
$E(X) = 10$ : en moyenne, $10$ succès sur $50$ épreuves.
:::

::: attention Erreur fréquente
Répondre $8$ : c'est la variance $np(1 - p)$, pas l'espérance.
:::""",
    },
    {
        "id": "b2",
        "type": "saisie",
        "niveau": "Découverte",
        "theme": "Variance de la loi binomiale",
        "partie": "Loi binomiale",
        "enonce": r"$X$ suit la loi binomiale $\mathcal{B}(50\,;0{,}2)$. Calculer $V(X)$.",
        "nature": "nombre",
        "reponses": ["8"],
        "placeholder": "un nombre",
        "acceptees": ["8", "50*0,2*0,8"],
        "refusees": ["10", "2", "0,16", "40"],
        "explication": r"""$V(X) = np(1 - p) = 50 \times 0{,}2 \times 0{,}8$.

::: resultat
$V(X) = 8$, donc $\sigma(X) = \sqrt{8} = 2\sqrt{2} \approx 2{,}83$.
:::

::: attention Erreur fréquente
Oublier le facteur $1 - p$ (on retrouve $np = 10$, l'espérance).
:::""",
    },
    {
        "id": "b3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Démonstration",
        "partie": "Loi binomiale",
        "enonce": r"Remettre dans l'ordre la démonstration de $E(X) = np$ et $V(X) = np(1 - p)$ pour $X \sim \mathcal{B}(n\,;p)$.",
        "etapes": [
            r"On écrit $X = X_1 + X_2 + \cdots + X_n$, où $X_i$ vaut $1$ si la $i$-ème épreuve est un succès et $0$ sinon.",
            r"Chaque $X_i$ suit la loi de Bernoulli de paramètre $p$ : $E(X_i) = p$ et $V(X_i) = p(1 - p)$.",
            r"Par linéarité, $E(X) = np$ ; les épreuves étant indépendantes, les variances s'ajoutent : $V(X) = np(1 - p)$.",
            r"Donc $\sigma(X) = \sqrt{np(1 - p)}$.",
        ],
        "explication": r"""Méthode : **décomposer** la variable en somme de variables de Bernoulli, calculer pour une épreuve, puis additionner (espérances toujours, variances grâce à l'indépendance).

::: resultat
Décomposition → une épreuve → somme → écart type.
:::

::: attention Erreur fréquente
Additionner les variances sans invoquer l'**indépendance** des épreuves : c'est elle qui le permet.
:::""",
    },
    {
        "id": "b4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Écart type d'une moyenne",
        "partie": "Échantillons",
        "enonce": r"$X$ a pour écart type $\sigma(X) = 6$. Quel est l'écart type de la moyenne $M_{36}$ d'un échantillon de taille $36$ de la loi de $X$ ?",
        "nature": "nombre",
        "reponses": ["1"],
        "placeholder": "un nombre",
        "acceptees": ["1", "6/6", "6/sqrt(36)"],
        "refusees": ["6", "1/6", "36", "216"],
        "explication": r"""$\sigma(M_n) = \dfrac{\sigma(X)}{\sqrt{n}} = \dfrac{6}{\sqrt{36}} = \dfrac{6}{6}$.

::: resultat
$\sigma(M_{36}) = 1$
:::

::: attention Erreur fréquente
Diviser par $n = 36$ au lieu de $\sqrt{n} = 6$ : c'est la **variance** qui est divisée par $n$.
:::""",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Somme et moyenne d'un échantillon",
        "partie": "Échantillons",
        "enonce": r"$(X_1, \ldots, X_n)$ est un échantillon de la loi de $X$, $S_n$ sa somme et $M_n$ sa moyenne. Cocher les affirmations **vraies**.",
        "choix": [
            r"$E(M_n) = E(X)$.",
            r"$V(M_n) = \dfrac{V(X)}{n}$.",
            r"Multiplier $n$ par $4$ divise $\sigma(M_n)$ par $4$.",
            r"Si $\sigma(X) = 10$, il faut $n \ge 400$ pour que $\sigma(M_n) \le 0{,}5$.",
            r"$\sigma(S_n) = n\,\sigma(X)$.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""- $E(M_n) = \frac{1}{n} \times nE(X) = E(X)$.
- $V(M_n) = \frac{1}{n^{2}} \times nV(X) = \frac{V(X)}{n}$.
- $\sigma(M_n) = \frac{\sigma(X)}{\sqrt{n}}$ : $n$ multiplié par $4$ divise l'écart type par $\sqrt{4} = 2$.
- $\frac{10}{\sqrt{n}} \le 0{,}5 \iff \sqrt{n} \ge 20 \iff n \ge 400$.
- $\sigma(S_n) = \sqrt{n}\,\sigma(X)$, pas $n\,\sigma(X)$.

::: resultat
Vraies : $E(M_n) = E(X)$, $V(M_n) = \frac{V(X)}{n}$ et $n \ge 400$.
:::

::: attention Erreur fréquente
Oublier la racine carrée : c'est par $\sqrt{n}$ que l'écart type est divisé.
:::""",
    },

    # ================================================================ quiz 3 : méthodes du bac
    {
        "id": "c1",
        "type": "saisie",
        "niveau": "Découverte",
        "theme": "Espérance d'un gain",
        "partie": "Méthodes du bac",
        "enonce": r"Un jeu fait gagner $4$ euros avec la probabilité $\dfrac{1}{5}$ et perdre $1$ euro sinon. Calculer l'espérance du gain $G$.",
        "nature": "nombre",
        "reponses": ["0"],
        "placeholder": "un nombre",
        "acceptees": ["0", "0,0", "4/5-4/5"],
        "refusees": ["0,8", "3", "1,6", "-0,8"],
        "explication": r"""$$E(G) = 4 \times \frac{1}{5} + (-1) \times \frac{4}{5} = \frac{4}{5} - \frac{4}{5}$$

::: resultat
$E(G) = 0$ : le jeu est équitable.
:::

::: attention Erreur fréquente
Oublier la perte : $-1$ euro avec la probabilité $\frac{4}{5}$ compte dans l'espérance.
:::""",
    },
    {
        "id": "c2",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Écart type d'un gain",
        "partie": "Méthodes du bac",
        "enonce": r"Pour le même jeu ($4$ euros avec la probabilité $\frac{1}{5}$, $-1$ euro sinon), l'écart type $\sigma(G)$ vaut :",
        "choix": [r"$2$", r"$4$", r"$0$", r"$\dfrac{16}{5}$"],
        "bonne": 0,
        "explication": r"""$E(G) = 0$, donc

$$V(G) = \frac{1}{5}(4 - 0)^{2} + \frac{4}{5}(-1 - 0)^{2} = \frac{16}{5} + \frac{4}{5} = 4$$

::: resultat
$V(G) = 4$ et $\sigma(G) = 2$ euros.
:::

::: attention Erreur fréquente
Donner la variance ($4$) au lieu de l'écart type : on prend la racine carrée.
:::""",
    },
    {
        "id": "c3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Loi binomiale : les quatre valeurs",
        "partie": "Méthodes du bac",
        "enonce": r"$X$ suit la loi binomiale $\mathcal{B}(100\,;0{,}5)$ et $F = \dfrac{X}{100}$. Associer chaque quantité à sa valeur.",
        "gauche": [r"$E(X)$", r"$V(X)$", r"$\sigma(X)$", r"$E(F)$"],
        "droite": [r"$50$", r"$25$", r"$5$", r"$0{,}5$"],
        "explication": r"""- $E(X) = np = 100 \times 0{,}5 = 50$ ;
- $V(X) = np(1 - p) = 100 \times 0{,}5 \times 0{,}5 = 25$ ;
- $\sigma(X) = \sqrt{25} = 5$ ;
- $E(F) = \dfrac{E(X)}{100} = 0{,}5 = p$.

::: resultat
$50$ ; $25$ ; $5$ ; $0{,}5$.
:::

::: attention Erreur fréquente
Confondre $V(X)$ et $\sigma(X)$ : l'écart type est la racine de la variance.
:::""",
    },
    {
        "id": "c4",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Décomposer en Bernoulli",
        "partie": "Méthodes du bac",
        "enonce": r"On lance $12$ fois un dé équilibré ; $N$ est le nombre de $6$ obtenus. Calculer $V(N)$ (valeur exacte).",
        "nature": "nombre",
        "reponses": ["5/3"],
        "placeholder": "une fraction",
        "acceptees": ["5/3", "60/36", "12*(1/6)*(5/6)"],
        "refusees": ["2", "10/3", "1/6", "5/36"],
        "explication": r"""$N = X_1 + \cdots + X_{12}$, où $X_i = 1$ si le $i$-ème lancer donne $6$ : chaque $X_i$ suit la loi de Bernoulli de paramètre $\frac{1}{6}$, et les lancers sont indépendants.

$$V(N) = 12 \times \frac{1}{6} \times \frac{5}{6} = \frac{60}{36}$$

::: resultat
$V(N) = \dfrac{5}{3}$ (et $E(N) = 2$).
:::

::: attention Erreur fréquente
Répondre $2$, l'espérance : la variance contient en plus le facteur $\frac{5}{6}$.
:::""",
    },
    {
        "id": "c5",
        "type": "vf",
        "niveau": "Approfondissement",
        "theme": "Gain affine",
        "partie": "Méthodes du bac",
        "enonce": r"Si $V(N) = 2$ et $G = 3N - 10$, alors $\sigma(G) = 3\sqrt{2}$.",
        "reponse": True,
        "explication": r"""$\sigma(aX + b) = |a|\,\sigma(X)$ : la constante $-10$ décale la moyenne sans changer la dispersion.

$$\sigma(G) = 3 \times \sqrt{2}$$

::: resultat
Vrai : $\sigma(G) = 3\sqrt{2} \approx 4{,}24$.
:::

::: attention Erreur fréquente
Écrire $\sigma(G) = 3\sqrt{2} - 10$ : la constante n'agit pas sur l'écart type.
:::""",
    },
]

# Quiz 4 « Épreuve de synthèse » (consigne du 2026-12-02) : fichier exercice.py, dans le même dossier
import importlib.util as _ilu
from pathlib import Path as _Path
_spec = _ilu.spec_from_file_location("exercice96", _Path(__file__).with_name("exercice.py"))
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Espérance et variance d'une somme",
        "intro": "Loi de la somme de deux dés, linéarité de l'espérance, variance d'une somme et pièges.",
        "duree": 6,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Loi binomiale et échantillons",
        "intro": "Espérance et variance de la loi binomiale, moyenne d'un échantillon et sa concentration.",
        "duree": 7,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Méthodes du bac",
        "intro": "Gain d'un jeu, décomposition en variables de Bernoulli et transformation affine.",
        "duree": 7,
        "parties": _P[4:5],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
