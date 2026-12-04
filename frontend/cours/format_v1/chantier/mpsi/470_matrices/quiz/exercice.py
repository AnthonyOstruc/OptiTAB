# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Matrices » (MPSI, 470).
Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
Dans ℝ³ muni de la base canonique : l'endomorphisme u de matrice A (A² = A, projecteur de rang 2), la base
B' = (f1, f2, f3) adaptée (f1, f2 dans l'image, f3 dans le noyau). Image d'un vecteur, noyau, coordonnées dans B',
matrices dans B', matrice semblable, rang et matrices équivalentes, trace d'une somme de puissances, système AX = Y.
Données différentes du cours et des exercices. Tous les calculs sont refaits par verif_quiz.py.
"""
PARTIES = [
    "Matrice d’une application linéaire",
    "Noyau, image et rang d’une matrice",
    "Changements de bases",
    "Matrices équivalentes et rang",
    "Matrices semblables et trace",
]
_I, _II, _III, _IV, _V = PARTIES

_A = r"\begin{pmatrix} -2 & 3 & 3 \\ -1 & 2 & 1 \\ -1 & 1 & 2 \end{pmatrix}"
_N = r"\begin{pmatrix} 1 & 1 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 0 \end{pmatrix}"

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : un projecteur de l'espace lu dans deux bases",
    "intro": "Une épreuve en 8 questions : image d'un vecteur, noyau, coordonnées dans une nouvelle base, matrices dans cette base, matrice semblable, rang et matrices équivalentes, trace, système linéaire.",
    "duree": 25,
    "parties": [_I, _II, _III, _IV, _V],
    "contexte": r"""Dans $\mathbb{R}^3$, muni de sa base canonique $\mathcal{B}$, on considère l'endomorphisme $u$ de matrice
$$A = """ + _A + r"""$$
et les vecteurs $f_1 = (2, 1, 1)$, $f_2 = (0, 1, -1)$ et $f_3 = (3, 1, 1)$. La famille $\mathcal{B}' = (f_1, f_2, f_3)$ est une base de $\mathbb{R}^3$ ; on note $P$ la matrice dont les colonnes sont les coordonnées de $f_1$, $f_2$, $f_3$ dans $\mathcal{B}$.
L'épreuve calcule des images, le noyau de $A$, des coordonnées dans $\mathcal{B}'$, puis la matrice de $u$ dans $\mathcal{B}'$, et en tire le rang, la trace et les solutions d'un système.""",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Image d'un vecteur",
            "partie": _I,
            "enonce": r"Que vaut $u(1, 2, 3)$ ?",
            "choix": [r"$(13, 6, 7)$", r"$(-7, 10, 11)$", r"$(1, 2, 3)$", r"$(-2, 4, 6)$"],
            "bonne": 0,
            "explication": r"""1. **Règle** : les coordonnées de $u(x)$ dans $\mathcal{B}$ sont $Y = AX$, où $X$ est la colonne des coordonnées de $x$.
2. **Calcul ligne par ligne** : $-2 \times 1 + 3 \times 2 + 3 \times 3 = 13$ ; $-1 \times 1 + 2 \times 2 + 1 \times 3 = 6$ ; $-1 \times 1 + 1 \times 2 + 2 \times 3 = 7$ (figure).
3. **Lecture en colonnes** : $AX = 1\,C_1 + 2\,C_2 + 3\,C_3$, combinaison des colonnes de $A$, qui sont les images $u(e_1)$, $u(e_2)$, $u(e_3)$.

::: resultat
$u(1, 2, 3) = (13, 6, 7)$.
:::

::: attention Erreur fréquente
Multiplier par la transposée, c'est-à-dire combiner les lignes au lieu des colonnes : on trouve alors $(-7, 10, 11)$.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Noyau d'une matrice",
            "partie": _II,
            "enonce": r"Le noyau de $A$ est la droite $\operatorname{Ker} A = \operatorname{Vect}\big((3, 1, 1)\big)$.",
            "reponse": True,
            "explication": r"""1. **Un vecteur du noyau** : $A\,(3, 1, 1)^\top = (-6 + 3 + 3,\ -3 + 2 + 1,\ -3 + 1 + 2)^\top = 0$, donc $(3, 1, 1) \in \operatorname{Ker} A$.
2. **Le rang** : les colonnes $C_1 = (-2, -1, -1)$ et $C_2 = (3, 2, 1)$ ne sont pas colinéaires, et $C_3 = -3C_1 - C_2$ (figure) : $\operatorname{rg} A = 2$.
3. **Théorème du rang** : $\dim \operatorname{Ker} A = 3 - 2 = 1$ ; le noyau est la droite engendrée par le vecteur non nul $(3, 1, 1)$.

::: resultat
Vrai : $\operatorname{Ker} A = \operatorname{Vect}\big((3, 1, 1)\big)$.
:::

::: attention Erreur fréquente
S'arrêter à $A\,(3, 1, 1)^\top = 0$ : cela montre seulement que la droite est contenue dans le noyau ; c'est le rang qui donne l'égalité.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Coordonnées dans une nouvelle base",
            "partie": _III,
            "enonce": r"Le vecteur $x = (8, 2, 4)$ a pour coordonnées $(\alpha, \beta, \gamma)$ dans la base $\mathcal{B}'$. Que vaut $\gamma$ ?",
            "nature": "nombre",
            "reponses": ["2"],
            "acceptees": ["2"],
            "refusees": ["-1", "1", "4"],
            "tolerance": 0,
            "placeholder": "valeur de γ",
            "explication": r"""1. **Formule** : avec $P = P_{\mathcal{B} \to \mathcal{B}'}$, les anciennes coordonnées $X$ et les nouvelles $X'$ vérifient $X = PX'$ : $2\alpha + 3\gamma = 8$, $\alpha + \beta + \gamma = 2$, $\alpha - \beta + \gamma = 4$.
2. **Résoudre** : en ajoutant les deux dernières équations, $2\alpha + 2\gamma = 6$, soit $\alpha + \gamma = 3$ ; avec $2\alpha + 3\gamma = 8$, on obtient $\gamma = 2$, puis $\alpha = 1$ et $\beta = 2 - 1 - 2 = -1$.
3. **Vérifier** : $f_1 - f_2 + 2f_3 = (2 - 0 + 6,\ 1 - 1 + 2,\ 1 + 1 + 2) = (8, 2, 4)$ (figure).

::: resultat
$\gamma = 2$ : $x = f_1 - f_2 + 2f_3$, donc $X' = (1, -1, 2)^\top$.
:::

::: attention Erreur fréquente
Calculer $PX$ au lieu de résoudre $PX' = X$ : $P$ transforme les **nouvelles** coordonnées en **anciennes**, c'est $P^{-1}$ qui fait l'inverse.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "associer",
            "niveau": "Entraînement",
            "theme": "Matrices dans une base adaptée",
            "partie": _I,
            "enonce": r"Associer chaque endomorphisme à sa matrice dans la base $\mathcal{B}'$.",
            "gauche": [r"$u$", r"$\mathrm{id} - u$", r"$2u - \mathrm{id}$", r"$u - \mathrm{id}$"],
            "droite": [
                r"$\operatorname{diag}(1, 1, 0)$",
                r"$\operatorname{diag}(0, 0, 1)$",
                r"$\operatorname{diag}(1, 1, -1)$",
                r"$\operatorname{diag}(0, 0, -1)$",
            ],
            "explication": r"""1. **Images des vecteurs de $\mathcal{B}'$** : $A\,(2, 1, 1)^\top = (2, 1, 1)^\top$, $A\,(0, 1, -1)^\top = (0, 1, -1)^\top$ et $A\,(3, 1, 1)^\top = 0$ : $u(f_1) = f_1$, $u(f_2) = f_2$ et $u(f_3) = 0$ (figure).
2. **Matrice de $u$** : la colonne $j$ de $\operatorname{Mat}_{\mathcal{B}'}(u)$ contient les coordonnées de $u(f_j)$ dans $\mathcal{B}'$, d'où $\operatorname{Mat}_{\mathcal{B}'}(u) = \operatorname{diag}(1, 1, 0)$.
3. **Les autres endomorphismes** : $v \mapsto \operatorname{Mat}_{\mathcal{B}'}(v)$ est linéaire et $\operatorname{Mat}_{\mathcal{B}'}(\mathrm{id}) = I_3$ ; donc $\mathrm{id} - u$ a pour matrice $\operatorname{diag}(0, 0, 1)$, $2u - \mathrm{id}$ a pour matrice $\operatorname{diag}(1, 1, -1)$ et $u - \mathrm{id}$ a pour matrice $\operatorname{diag}(0, 0, -1)$.

::: resultat
$u \to \operatorname{diag}(1, 1, 0)$ ; $\mathrm{id} - u \to \operatorname{diag}(0, 0, 1)$ ; $2u - \mathrm{id} \to \operatorname{diag}(1, 1, -1)$ ; $u - \mathrm{id} \to \operatorname{diag}(0, 0, -1)$.
:::

::: attention Erreur fréquente
Écrire en colonne $j$ les coordonnées de $u(f_j)$ dans la base canonique : dans $\mathcal{B}'$, $u(f_1) = f_1$ a pour coordonnées $(1, 0, 0)$, et non $(2, 1, 1)$.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Matrices semblables",
            "partie": _V,
            "enonce": r"À laquelle de ces matrices la matrice $A$ est-elle semblable ?",
            "choix": [
                r"$\operatorname{diag}(1, 1, 0)$",
                r"$\operatorname{diag}(1, 0, 0)$",
                r"$I_3$",
                r"$N = " + _N + r"$",
            ],
            "bonne": 0,
            "explication": r"""1. **Changement de base** : $\mathcal{B}'$ est une base, donc $P$ est inversible et $P^{-1}AP = \operatorname{Mat}_{\mathcal{B}'}(u) = \operatorname{diag}(1, 1, 0)$ : $A$ est semblable à cette matrice.
2. **Invariants** : $\operatorname{tr} A = -2 + 2 + 2 = 2$ et $\operatorname{rg} A = 2$ ; $\operatorname{diag}(1, 0, 0)$ est de trace $1$ et $I_3$ de rang $3$ : elles ne sont pas semblables à $A$ (figure).
3. **Un piège** : $N$ a aussi pour trace $2$ et pour rang $2$, mais $N^2 = \begin{pmatrix} 1 & 2 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 0 \end{pmatrix} \ne N$, alors que $A^2 = A$ ; si $N = Q^{-1}AQ$, on aurait $N^2 = Q^{-1}A^2Q = N$.

::: resultat
$A$ est semblable à $\operatorname{diag}(1, 1, 0)$.
:::

::: attention Erreur fréquente
Conclure dès que la trace et le rang coïncident : ces invariants sont nécessaires, pas suffisants ; $N$ les partage avec $A$ sans lui être semblable.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Rang et matrices équivalentes",
            "partie": _IV,
            "enonce": r"Cocher les affirmations vraies.",
            "choix": [
                r"$A$ est équivalente à $J_2 = \operatorname{diag}(1, 1, 0)$.",
                r"$\operatorname{rg}\big(A^\top\big) = 2$.",
                r"$A$ est équivalente à $I_3$.",
                r"La matrice $\begin{pmatrix} -2 & 3 \\ -1 & 2 \end{pmatrix}$, extraite de $A$, est inversible.",
                r"Toute matrice de rang $2$ de $\mathcal{M}_3(\mathbb{R})$ est semblable à $A$.",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""1. **Forme normale** : deux matrices de même taille sont équivalentes si et seulement si elles ont le même rang ; $\operatorname{rg} A = 2$, donc $A$ est équivalente à $J_2$, et non à $I_3$, qui est de rang $3$.
2. **Transposée et matrice extraite** : $\operatorname{rg}\big(A^\top\big) = \operatorname{rg} A = 2$ ; la matrice extraite des lignes $1$, $2$ et des colonnes $1$, $2$ vérifie $ad - bc = (-2) \times 2 - 3 \times (-1) = -1 \ne 0$ : elle est inversible (figure).
3. **Équivalentes ou semblables** : $\operatorname{diag}(1, 2, 0)$ est de rang $2$, mais de trace $3 \ne \operatorname{tr} A$ : elle n'est pas semblable à $A$.

::: resultat
Justes : $A$ est équivalente à $J_2$ ; $\operatorname{rg}\big(A^\top\big) = 2$ ; la matrice extraite $\begin{pmatrix} -2 & 3 \\ -1 & 2 \end{pmatrix}$ est inversible.
:::

::: attention Erreur fréquente
Confondre équivalence et similitude : le rang suffit pour l'équivalence ($B = QAP$), pas pour la similitude ($B = P^{-1}AP$, une seule matrice de passage).
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Trace d'un projecteur",
            "partie": _V,
            "enonce": r"Que vaut $\operatorname{tr}\big(A + A^2 + A^3 + \cdots + A^{10}\big)$ ?",
            "nature": "nombre",
            "reponses": ["20"],
            "acceptees": ["20"],
            "refusees": ["2", "10", "2046"],
            "tolerance": 0,
            "placeholder": "valeur de la trace",
            "explication": r"""1. **Puissances** : $\operatorname{Mat}_{\mathcal{B}'}(u) = \operatorname{diag}(1, 1, 0)$ vérifie $D^2 = D$, donc $u \circ u = u$ et $A^2 = A$ ; par récurrence, $A^k = A$ pour tout $k \ge 1$.
2. **Somme** : $A + A^2 + \cdots + A^{10} = 10A$, et la trace est linéaire : $\operatorname{tr}(10A) = 10\operatorname{tr} A$.
3. **Trace d'un projecteur** : $\operatorname{tr} A = -2 + 2 + 2 = 2 = \operatorname{rg} A$ (figure), d'où $10 \times 2 = 20$.

::: resultat
$\operatorname{tr}\big(A + A^2 + \cdots + A^{10}\big) = 20$.
:::

::: attention Erreur fréquente
Calculer $\operatorname{tr}\big(A^k\big) = (\operatorname{tr} A)^k$ : la trace n'est pas multiplicative ; ici $A^k = A$, donc $\operatorname{tr}\big(A^k\big) = 2$ pour tout $k \ge 1$.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Systèmes linéaires",
            "partie": _II,
            "enonce": r"Pour $Y = (y_1, y_2, y_3)^\top$, on étudie le système $AX = Y$, d'inconnue $X \in \mathcal{M}_{3,1}(\mathbb{R})$. Cocher les affirmations vraies.",
            "choix": [
                r"Pour $Y = (4, 1, 2)^\top$, le système a une unique solution.",
                r"Pour $Y = (3, 2, 1)^\top$, le système a une infinité de solutions.",
                r"Pour $Y = (3, 2, 1)^\top$, les solutions forment un plan affine.",
                r"Le système est compatible si et seulement si $y_1 - y_2 - y_3 = 0$.",
                r"$X = (3, 2, 1)^\top$ est solution de $AX = (3, 2, 1)^\top$.",
            ],
            "bonnes": [1, 3, 4],
            "explication": r"""1. **Compatibilité** : le système est compatible si et seulement si $Y \in \operatorname{Im} A$ ; les colonnes de $A$ vérifient $x - y - z = 0$, et $\operatorname{rg} A = 2$ : $\operatorname{Im} A$ est le plan $y_1 - y_2 - y_3 = 0$ (figure).
2. **Les deux seconds membres** : $4 - 1 - 2 = 1 \ne 0$, donc $AX = (4, 1, 2)^\top$ n'a aucune solution ; $3 - 2 - 1 = 0$, et comme $A^2 = A$, tout $Y \in \operatorname{Im} A$ vérifie $AY = Y$ : $X = (3, 2, 1)^\top$ est solution.
3. **Structure** : les solutions sont $(3, 2, 1)^\top + \operatorname{Ker} A$, une droite affine dirigée par $(3, 1, 1)$ : une infinité de solutions, qui ne forment pas un plan.

::: resultat
Justes : pour $Y = (3, 2, 1)^\top$, une infinité de solutions ; compatible si et seulement si $y_1 - y_2 - y_3 = 0$ ; $X = (3, 2, 1)^\top$ est solution.
:::

::: attention Erreur fréquente
Penser que l'ensemble des solutions a la dimension de l'image : sa direction est $\operatorname{Ker} A$, de dimension $3 - \operatorname{rg} A = 1$.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
