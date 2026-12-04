# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Compléments de calcul algébrique et de trigonométrie » (MPSI, notion 459).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (changement d'indice, tableau d'une somme double, couples d'indices d'une somme
triangulaire, droites d'un système 2 × 2, pivot d'un système 3 × 3, tableau de signes, partie entière et valeur
absolue sur la droite réelle, cercle trigonométrique, formules de trigonométrie, solutions d'équations sur le cercle).
Vérifications : verif_quiz.py (sympy pour les sommes, systèmes et équations ; balayages fins pour les inégalités et
les ensembles de solutions). Parties = sections I à IV du cours (cours_460.txt) ; 4 parties → quiz _P[0:1], _P[1:3], _P[3:4].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py) : ∑ 1/(k + 2), 13^n + 2^n et 11,
(2x + 1)^5, ∑ (4k − 1), ∑ 3^k, ∑ C(n, k) 2^k, ∑ ln(k/(k − 1)), sommes doubles sur 1 ≤ i ≤ j ≤ n, x + 2y = 7 et 3x − y = 7,
2x − 3y = 4 et −4x + 6y = 1, système 3 × 3 de solution (1, −1, 2), (x + 1)/(x − 2) ≤ 2, ⌊x + 3⌋, ⌊−3,2⌋, |x − 4| ≤ 1,
cos(23π/6), cos(π − x), sin a = 1/3, cos x = −√3/2, tan x = 1, cos 2x = −1 ; épreuve : cos x − sin x.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_459", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 459,
    "titre": "Compléments de calcul algébrique et de trigonométrie",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : sommes et produits
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Changement d'indice",
        "partie": _P[0],
        "enonce": r"Dans la somme $\displaystyle\sum_{k=0}^{n} \frac{1}{k + 2}$, on pose $j = k + 2$. Quelle écriture obtient-on ?",
        "choix": [
            r"$\displaystyle\sum_{j=2}^{n+2} \frac{1}{j}$",
            r"$\displaystyle\sum_{j=0}^{n} \frac{1}{j}$",
            r"$\displaystyle\sum_{j=2}^{n} \frac{1}{j}$",
            r"$\displaystyle\sum_{j=-2}^{n-2} \frac{1}{j}$",
        ],
        "bonne": 0,
        "explication": r"""1. **Le terme général** : avec $j = k + 2$, le terme $\frac{1}{k + 2}$ devient $\frac{1}{j}$.
2. **Les bornes** : pour $k = 0$, $j = 2$ ; pour $k = n$, $j = n + 2$. Chaque borne est décalée de $2$, comme l'indice (figure).
3. **Contrôle** : il y a $n + 1$ termes de part et d'autre ($k$ va de $0$ à $n$, $j$ de $2$ à $n + 2$), et pour $n = 0$ les deux sommes valent $\frac{1}{2}$.

::: resultat
$\displaystyle\sum_{k=0}^{n} \frac{1}{k + 2} = \sum_{j=2}^{n+2} \frac{1}{j}$.
:::

::: attention Erreur fréquente
Changer le terme général sans changer les bornes : $\sum_{j=0}^{n} \frac{1}{j}$ contient même un terme $\frac{1}{0}$ qui n'a pas de sens. Un changement d'indice décale **à la fois** le terme et les bornes.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Factorisation de aⁿ − bⁿ",
        "partie": _P[0],
        "enonce": r"Pour tout entier $n \ge 1$, $11$ divise $13^n + 2^n$.",
        "reponse": False,
        "explication": r"""1. **Tester un rang** : pour $n = 1$, $13 + 2 = 15$, qui n'est pas divisible par $11$ ; l'affirmation est donc fausse (figure).
2. **Ce que dit la formule** : $a^n - b^n = (a - b)\displaystyle\sum_{k=0}^{n-1} a^k b^{n-1-k}$ ; avec $a = 13$ et $b = 2$, $13^n - 2^n$ est un multiple de $13 - 2 = 11$, pour tout $n \ge 1$.
3. **Le bon énoncé** : c'est la **différence** $13^n - 2^n$ qui est divisible par $11$ ($13 - 2 = 11$, $169 - 4 = 165 = 11 \times 15$, …), pas la somme.

::: resultat
Faux : pour $n = 1$, $13^1 + 2^1 = 15$ n'est pas divisible par $11$.
:::

::: attention Erreur fréquente
Appliquer la factorisation de $a^n - b^n$ à une somme $a^n + b^n$ : le facteur $a - b$ n'apparaît que dans la différence.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Formule du binôme",
        "partie": _P[0],
        "enonce": r"Quel est le coefficient de $x^3$ dans le développement de $(2x + 1)^5$ ?",
        "nature": "nombre",
        "reponses": ["80"],
        "acceptees": ["80"],
        "refusees": ["10", "8", "40", "20"],
        "tolerance": 0,
        "placeholder": "coefficient",
        "explication": r"""1. **La formule du binôme** : $(2x + 1)^5 = \displaystyle\sum_{k=0}^{5} \binom{5}{k} (2x)^k \, 1^{5-k}$.
2. **Le bon terme** : $x^3$ provient de $k = 3$ : $\binom{5}{3} (2x)^3 = 10 \times 8x^3$ (figure).
3. **Le coefficient** : $10 \times 8 = 80$. Contrôle : la somme de tous les coefficients vaut $(2 + 1)^5 = 243$.

::: resultat
Le coefficient de $x^3$ est $80$.
:::

::: attention Erreur fréquente
Oublier d'élever le $2$ au cube : on trouve $\binom{5}{3} \times 2 = 20$, ou seulement $\binom{5}{3} = 10$. C'est $(2x)^3 = 8x^3$.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Sommes usuelles",
        "partie": _P[0],
        "enonce": r"Pour un entier $n \ge 2$, associer chaque somme à sa valeur.",
        "gauche": [
            r"$\displaystyle\sum_{k=1}^{n} (4k - 1)$",
            r"$\displaystyle\sum_{k=1}^{n} 3^k$",
            r"$\displaystyle\sum_{k=0}^{n} \binom{n}{k} 2^k$",
            r"$\displaystyle\sum_{k=2}^{n} \ln\frac{k}{k - 1}$",
        ],
        "droite": [
            r"$n(2n + 1)$",
            r"$\dfrac{3^{n+1} - 3}{2}$",
            r"$3^n$",
            r"$\ln n$",
        ],
        "explication": r"""1. **Linéarité et somme géométrique** : $\sum (4k - 1) = 4 \times \frac{n(n + 1)}{2} - n = n(2n + 1)$ ; $\sum_{k=1}^{n} 3^k = 3 \times \frac{3^n - 1}{3 - 1} = \frac{3^{n+1} - 3}{2}$.
2. **Le binôme** : $\sum_{k=0}^{n} \binom{n}{k} 2^k \, 1^{n-k} = (2 + 1)^n = 3^n$.
3. **Le télescopage** : $\ln\frac{k}{k - 1} = \ln k - \ln(k - 1)$ ; les termes intermédiaires s'annulent deux à deux et il reste $\ln n - \ln 1 = \ln n$ (figure).

::: resultat
$n(2n + 1)$ ; $\dfrac{3^{n+1} - 3}{2}$ ; $3^n$ ; $\ln n$.
:::

::: attention Erreur fréquente
Commencer la somme géométrique à $3^0$ : $\sum_{k=0}^{n} 3^k = \frac{3^{n+1} - 1}{2}$ compte le terme $1$ en trop. Toujours lire la première borne.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Sommes doubles",
        "partie": _P[0],
        "enonce": r"Soit $n \ge 1$ un entier. Les sommes portent sur des entiers $i$ et $j$ ; la figure montre les couples $(i, j)$ de $\{1, \dots, n\}^2$ pour $n = 4$. Cocher les égalités vraies pour tout $n \ge 1$.",
        "figure": "a5_enonce",
        "choix": [
            r"$\displaystyle\sum_{1 \le i \le j \le n} 1 = \frac{n(n + 1)}{2}$",
            r"$\displaystyle\sum_{i=1}^{n}\sum_{j=1}^{n} (i + j) = n^2(n + 1)$",
            r"$\displaystyle\sum_{1 \le i \lt j \le n} 1 = \frac{n(n + 1)}{2}$",
            r"$\displaystyle\sum_{i=1}^{n}\sum_{j=1}^{n} 2^i = n\left(2^{n+1} - 2\right)$",
            r"$\displaystyle\sum_{0 \le i \le j \le n} 1 = \frac{n(n + 1)}{2}$",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Compter des couples** : pour $1 \le i \le j \le n$, à $j$ fixé, $i$ prend $j$ valeurs, d'où $\sum_{j=1}^{n} j = \frac{n(n + 1)}{2}$ (vrai) ; avec $i \lt j$, on retire les $n$ couples de la diagonale : $\frac{n(n - 1)}{2}$ (faux) ; avec $0 \le i \le j \le n$, on a $n + 1$ valeurs de chaque indice : $\frac{(n + 1)(n + 2)}{2}$ (faux).
2. **Une somme rectangulaire** : $\sum_i \sum_j (i + j) = n \sum_i i + n \sum_j j = 2n \times \frac{n(n + 1)}{2} = n^2(n + 1)$ (vrai).
3. **Un terme qui ne dépend pas de $j$** : $\sum_i \sum_j 2^i = n \sum_{i=1}^{n} 2^i = n\left(2^{n+1} - 2\right)$ (vrai). Pour $n = 4$, on compte $10$ couples avec $i \le j$ et $6$ avec $i \lt j$ (figure).

::: resultat
Justes : $\displaystyle\sum_{1 \le i \le j \le n} 1 = \frac{n(n + 1)}{2}$ ; $\displaystyle\sum_{i=1}^{n}\sum_{j=1}^{n} (i + j) = n^2(n + 1)$ ; $\displaystyle\sum_{i=1}^{n}\sum_{j=1}^{n} 2^i = n\left(2^{n+1} - 2\right)$.
:::

::: attention Erreur fréquente
Confondre $i \le j$ et $i \lt j$ : les $n$ couples de la diagonale $(i, i)$ font toute la différence entre $\frac{n(n + 1)}{2}$ et $\frac{n(n - 1)}{2}$.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : systèmes et inégalités
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Système 2 × 2",
        "partie": _P[1],
        "enonce": r"Quelle est la solution $(x, y)$ du système $\begin{cases} x + 2y = 7 \\ 3x - y = 7 \end{cases}$ ?",
        "choix": [r"$(3, 2)$", r"$(2, 3)$", r"$(1, 3)$", r"$(2, -1)$"],
        "bonne": 0,
        "explication": r"""1. **Le pivot** : $L_2 \leftarrow L_2 - 3L_1$ élimine $x$ : $-y - 6y = 7 - 21$, soit $-7y = -14$ et $y = 2$.
2. **Remonter** : $L_1$ donne $x = 7 - 2y = 3$.
3. **Contrôle** : $3 + 4 = 7$ et $9 - 2 = 7$. Les deux droites se coupent au point $(3, 2)$ (figure).

::: resultat
$(x, y) = (3, 2)$.
:::

::: attention Erreur fréquente
Choisir $(1, 3)$ ou $(2, -1)$ après n'avoir vérifié qu'une équation : une solution doit vérifier **toutes** les équations du système.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Système incompatible",
        "partie": _P[1],
        "enonce": r"Le système $\begin{cases} 2x - 3y = 4 \\ -4x + 6y = 1 \end{cases}$ a une infinité de solutions.",
        "reponse": False,
        "explication": r"""1. **Le pivot** : $L_2 \leftarrow L_2 + 2L_1$ donne $0x + 0y = 1 + 8$, soit $0 = 9$ : c'est impossible.
2. **Conclusion** : le système n'a **aucune** solution ; il est incompatible.
3. **Lecture graphique** : les deux droites ont la même pente $\frac{2}{3}$ mais des ordonnées à l'origine différentes ($-\frac{4}{3}$ et $\frac{1}{6}$) : elles sont parallèles et distinctes (figure).

::: resultat
Faux : le système n'a aucune solution (droites parallèles distinctes).
:::

::: attention Erreur fréquente
Conclure « infinité de solutions » dès que les coefficients de $x$ et $y$ sont proportionnels : il faut aussi que les seconds membres le soient. Ici, $1 \ne -2 \times 4$.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Pivot de Gauss sur un système 3 × 3",
        "partie": _P[1],
        "enonce": r"Le système $\begin{cases} x + y + z = 2 \\ 2x - y + z = 5 \\ x + 2y - z = -3 \end{cases}$ a une unique solution $(x, y, z)$. Que vaut $z$ ?",
        "nature": "nombre",
        "reponses": ["2"],
        "acceptees": ["2"],
        "refusees": ["1", "-1", "0", "-2"],
        "tolerance": 0,
        "placeholder": "z = …",
        "explication": r"""1. **Éliminer $x$** avec le pivot $L_1$ : $L_2 \leftarrow L_2 - 2L_1$ donne $-3y - z = 1$ ; $L_3 \leftarrow L_3 - L_1$ donne $y - 2z = -5$.
2. **Éliminer $y$** : $L_3 \leftarrow 3L_3 + L_2$ donne $-7z = -14$, donc $z = 2$ ; le système est triangulaire (figure).
3. **Remonter** : $y = -5 + 2z = -1$, puis $x = 2 - y - z = 1$. Contrôle : $1 - 1 + 2 = 2$, $2 + 1 + 2 = 5$, $1 - 2 - 2 = -3$.

::: resultat
$z = 2$ ; la solution est $(x, y, z) = (1, -1, 2)$.
:::

::: attention Erreur fréquente
Oublier le second membre en combinant les lignes : $L_2 - 2L_1$ donne $-3y - z = 5 - 4 = 1$, et non $-3y - z = 5$. Une opération sur les lignes porte sur **les deux membres**.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Inéquation rationnelle",
        "partie": _P[2],
        "enonce": r"On résout l'inéquation $\dfrac{x + 1}{x - 2} \le 2$. Remettre les étapes dans l'ordre.",
        "etapes": [
            r"Fixer le domaine : $x \ne 2$",
            r"Tout passer dans un membre : $\dfrac{x + 1}{x - 2} - 2 \le 0$",
            r"Réduire au même dénominateur : $\dfrac{5 - x}{x - 2} \le 0$",
            r"Dresser le tableau de signes avec les valeurs $2$ et $5$",
            r"Conclure : $S = \left]-\infty\,;2\right[ \cup \left[5\,;+\infty\right[$",
        ],
        "explication": r"""1. **Domaine et comparaison à $0$** : on exclut $x = 2$, puis on compare à $0$ plutôt que de multiplier par $x - 2$, dont le signe est inconnu.
2. **Réduire** : $\frac{x + 1}{x - 2} - 2 = \frac{x + 1 - 2(x - 2)}{x - 2} = \frac{5 - x}{x - 2}$.
3. **Le tableau de signes** : le quotient est négatif ou nul sur $\left]-\infty\,;2\right[$ et sur $\left[5\,;+\infty\right[$ ; la valeur $5$ est incluse (quotient nul), la valeur $2$ exclue (figure).

::: resultat
$S = \left]-\infty\,;2\right[ \cup \left[5\,;+\infty\right[$.
:::

::: attention Erreur fréquente
Multiplier les deux membres par $x - 2$ sans connaître son signe : on obtient $x \ge 5$ et l'on perd tout l'intervalle $\left]-\infty\,;2\right[$, où $x - 2 \lt 0$ renverse l'inégalité.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Partie entière, valeur absolue, bornes",
        "partie": _P[2],
        "enonce": r"Cocher les affirmations vraies (les lettres $x$ et $y$ désignent des réels quelconques).",
        "choix": [
            r"$\lfloor x + 3 \rfloor = \lfloor x \rfloor + 3$",
            r"$\lfloor -3{,}2 \rfloor = -3$",
            r"$|x - 4| \le 1 \iff x \in [3\,;5]$",
            r"L'intervalle $\left]0\,;1\right]$ admet un plus petit élément",
            r"$|x - y| \ge |x| - |y|$",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Partie entière** : $\lfloor x \rfloor \le x \lt \lfloor x \rfloor + 1$ donne $\lfloor x \rfloor + 3 \le x + 3 \lt \lfloor x \rfloor + 4$, avec $\lfloor x \rfloor + 3$ entier, donc $\lfloor x + 3 \rfloor = \lfloor x \rfloor + 3$ (vrai). En revanche, $-4 \le -3{,}2 \lt -3$, donc $\lfloor -3{,}2 \rfloor = -4$ (faux ; figure).
2. **Distance** : $|x - 4| \le 1$ signifie que $x$ est à distance au plus $1$ de $4$, soit $3 \le x \le 5$ (vrai). Et $|x| = |(x - y) + y| \le |x - y| + |y|$ donne $|x - y| \ge |x| - |y|$ (vrai).
3. **Borne inférieure** : $\inf\,\left]0\,;1\right] = 0$ n'appartient pas à l'intervalle ; pour tout $a$ de $\left]0\,;1\right]$, $\frac{a}{2}$ est plus petit et encore dedans : pas de plus petit élément (faux).

::: resultat
Justes : $\lfloor x + 3 \rfloor = \lfloor x \rfloor + 3$ ; $|x - 4| \le 1 \iff x \in [3\,;5]$ ; $|x - y| \ge |x| - |y|$.
:::

::: attention Erreur fréquente
Tronquer au lieu de prendre la partie entière : pour un réel négatif non entier, $\lfloor x \rfloor$ est l'entier **en dessous**, donc $\lfloor -3{,}2 \rfloor = -4$ et non $-3$.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : trigonométrie
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Valeur remarquable",
        "partie": _P[3],
        "enonce": r"Que vaut $\cos\dfrac{23\pi}{6}$ ?",
        "choix": [r"$\dfrac{\sqrt{3}}{2}$", r"$-\dfrac{\sqrt{3}}{2}$", r"$\dfrac{1}{2}$", r"$-\dfrac{1}{2}$"],
        "bonne": 0,
        "explication": r"""1. **Retirer des tours** : $\frac{23\pi}{6} = \frac{24\pi}{6} - \frac{\pi}{6} = 4\pi - \frac{\pi}{6}$, et $4\pi$ représente deux tours complets.
2. **Le point du cercle** : $M\left(\frac{23\pi}{6}\right) = M\left(-\frac{\pi}{6}\right)$, symétrique de $M\left(\frac{\pi}{6}\right)$ par rapport à l'axe des abscisses (figure).
3. **La parité** : $\cos\left(-\frac{\pi}{6}\right) = \cos\frac{\pi}{6} = \frac{\sqrt{3}}{2}$.

::: resultat
$\cos\dfrac{23\pi}{6} = \dfrac{\sqrt{3}}{2}$.
:::

::: attention Erreur fréquente
Écrire $\frac{23\pi}{6} = 3\pi + \frac{5\pi}{6}$ puis retirer $3\pi$ comme un nombre entier de tours : un tour vaut $2\pi$, donc on ne retire que des multiples de $2\pi$.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Angles associés",
        "partie": _P[3],
        "enonce": r"Pour tout réel $x$, $\cos(\pi - x) = \cos x$.",
        "reponse": False,
        "explication": r"""1. **La symétrie** : $M(\pi - x)$ est le symétrique de $M(x)$ par rapport à l'axe des ordonnées (figure).
2. **Les coordonnées** : cette symétrie change l'abscisse en son opposée et garde l'ordonnée : $\cos(\pi - x) = -\cos x$ et $\sin(\pi - x) = \sin x$.
3. **Un contre-exemple** : pour $x = 0$, $\cos \pi = -1$ alors que $\cos 0 = 1$.

::: resultat
Faux : $\cos(\pi - x) = -\cos x$ (c'est le sinus qui est conservé).
:::

::: attention Erreur fréquente
Confondre avec $\cos(-x) = \cos x$ : la symétrie par rapport à l'axe des abscisses conserve le cosinus, celle par rapport à l'axe des ordonnées le change en son opposé.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Formule de duplication",
        "partie": _P[3],
        "enonce": r"Soit $a$ un réel tel que $\sin a = \dfrac{1}{3}$. Calculer la valeur exacte de $\cos(2a)$.",
        "nature": "nombre",
        "reponses": ["7/9"],
        "acceptees": ["7/9", "14/18", "0,778"],
        "refusees": ["1/3", "8/9", "2/9", "2/3"],
        "tolerance": 0.001,
        "placeholder": "fraction, par ex. 5/8",
        "explication": r"""1. **Choisir la bonne formule** : $\cos(2a)$ s'écrit $\cos^2 a - \sin^2 a$, $2\cos^2 a - 1$ ou $1 - 2\sin^2 a$ ; seule la dernière n'utilise que $\sin a$, qui est connu (figure).
2. **Calculer** : $\cos(2a) = 1 - 2 \times \frac{1}{9} = 1 - \frac{2}{9} = \frac{7}{9}$.
3. **Contrôle** : le résultat ne dépend pas du signe de $\cos a$, que l'énoncé ne donne pas ; et $\frac{7}{9}$ est bien dans $[-1\,;1]$.

::: resultat
$\cos(2a) = \dfrac{7}{9}$.
:::

::: attention Erreur fréquente
Écrire $\cos(2a) = 1 - \sin^2 a = \frac{8}{9}$ : c'est $\cos^2 a$, pas $\cos(2a)$. Le facteur $2$ porte sur $\sin^2 a$.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Équations trigonométriques",
        "partie": _P[3],
        "enonce": r"Associer chaque équation à l'ensemble de ses solutions dans $\left[0\,;2\pi\right[$.",
        "gauche": [r"$\cos x = -\dfrac{\sqrt{3}}{2}$", r"$\sin x = -\dfrac{\sqrt{2}}{2}$", r"$\tan x = 1$", r"$\cos(2x) = -1$"],
        "droite": [
            r"$\left\{\dfrac{5\pi}{6}, \dfrac{7\pi}{6}\right\}$",
            r"$\left\{\dfrac{5\pi}{4}, \dfrac{7\pi}{4}\right\}$",
            r"$\left\{\dfrac{\pi}{4}, \dfrac{5\pi}{4}\right\}$",
            r"$\left\{\dfrac{\pi}{2}, \dfrac{3\pi}{2}\right\}$",
        ],
        "explication": r"""1. **Cosinus et sinus** : $\cos x = \cos\frac{5\pi}{6} \iff x \equiv \pm\frac{5\pi}{6}\ [2\pi]$, soit $\frac{5\pi}{6}$ et $2\pi - \frac{5\pi}{6} = \frac{7\pi}{6}$ ; $\sin x = \sin\left(-\frac{\pi}{4}\right) \iff x \equiv -\frac{\pi}{4}$ ou $x \equiv \pi + \frac{\pi}{4}\ [2\pi]$, soit $\frac{7\pi}{4}$ et $\frac{5\pi}{4}$ (figure).
2. **Tangente** : $\tan x = \tan\frac{\pi}{4} \iff x \equiv \frac{\pi}{4}\ [\pi]$ : la période est $\pi$, d'où $\frac{\pi}{4}$ et $\frac{5\pi}{4}$.
3. **Un angle double** : $\cos(2x) = -1 \iff 2x \equiv \pi\ [2\pi] \iff x \equiv \frac{\pi}{2}\ [\pi]$, d'où $\frac{\pi}{2}$ et $\frac{3\pi}{2}$.

::: resultat
$\left\{\frac{5\pi}{6}, \frac{7\pi}{6}\right\}$ ; $\left\{\frac{5\pi}{4}, \frac{7\pi}{4}\right\}$ ; $\left\{\frac{\pi}{4}, \frac{5\pi}{4}\right\}$ ; $\left\{\frac{\pi}{2}, \frac{3\pi}{2}\right\}$.
:::

::: attention Erreur fréquente
Diviser par $2$ sans diviser la période : $2x \equiv \pi\ [2\pi]$ donne $x \equiv \frac{\pi}{2}\ [\pi]$, et l'on perd $\frac{3\pi}{2}$ en gardant $[2\pi]$.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Formules de trigonométrie",
        "partie": _P[3],
        "enonce": r"Cocher les formules vraies pour tous les réels $a$, $b$ et $x$ où elles ont un sens.",
        "choix": [
            r"$\cos(2x) = 1 - 2\sin^2 x$",
            r"$\sin(a + b) = \sin a + \sin b$",
            r"$2\sin a\cos b = \sin(a + b) + \sin(a - b)$",
            r"$\tan(x + \pi) = \tan x$",
            r"$\cos\left(x - \dfrac{\pi}{2}\right) = -\sin x$",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Addition et duplication** : $\cos(2x) = \cos^2 x - \sin^2 x = 1 - 2\sin^2 x$ (vrai) ; $\sin(a + b) = \sin a\cos b + \cos a\sin b$, et $a = b = \frac{\pi}{2}$ donne $0 \ne 2$ (faux).
2. **Produit en somme** : en ajoutant $\sin(a + b) = \sin a\cos b + \cos a\sin b$ et $\sin(a - b) = \sin a\cos b - \cos a\sin b$, on obtient $2\sin a\cos b$ (vrai).
3. **Angles associés** : $\tan$ est $\pi$-périodique (vrai) ; $\cos\left(x - \frac{\pi}{2}\right) = \cos x\cos\frac{\pi}{2} + \sin x\sin\frac{\pi}{2} = \sin x$, et non $-\sin x$ (faux ; figure).

::: resultat
Justes : $\cos(2x) = 1 - 2\sin^2 x$ ; $2\sin a\cos b = \sin(a + b) + \sin(a - b)$ ; $\tan(x + \pi) = \tan x$.
:::

::: attention Erreur fréquente
Croire que $\sin$ est « linéaire » : $\sin(a + b)$ n'est presque jamais égal à $\sin a + \sin b$ ; toujours passer par la formule d'addition.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Sommes et produits",
        "intro": "Changement d'indice, factorisation de aⁿ − bⁿ, formule du binôme, sommes usuelles et télescopiques, sommes doubles.",
        "duree": 8,
        "parties": _P[0:1],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Systèmes linéaires et inégalités",
        "intro": "Méthode du pivot sur des systèmes 2 × 2 et 3 × 3, système incompatible, inéquation rationnelle, partie entière et valeur absolue.",
        "duree": 8,
        "parties": _P[1:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Trigonométrie",
        "intro": "Valeurs remarquables, angles associés, formules de duplication et d'addition, équations trigonométriques.",
        "duree": 8,
        "parties": _P[3:4],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
