# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Calcul matriciel et systèmes linéaires » (MPSI, notion 466).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (tailles d'un produit, décomposition sur les E_{i,j}, ligne contre colonne, table
des produits de matrices élémentaires, AX comme combinaison des colonnes ; tailles de (AB)ᵀ, UV et VU, puissances
de A jusqu'à A⁶, carrés et transposées, N, N², N³ ; transvection à gauche, droites parallèles, inverse d'ordre 2,
système échelonné, inverses des transvections).
Vérifications : verif_quiz.py (calcul exact par sympy sur les matrices, résolutions de systèmes, recherches
exhaustives de contre-exemples).
Parties = sections I à VII du cours (cours_467.txt) ; quiz _P[0:2], _P[2:4], _P[4:7].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Consigne du 04/12 : les choix sont mélangés à l'affichage, aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_466", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 466,
    "titre": "Calcul matriciel et systèmes linéaires",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : matrices, produit matriciel
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Taille d'un produit",
        "partie": _P[1],
        "enonce": r"Soient $A \in \mathcal{M}_{2,3}(\mathbb{R})$ et $B \in \mathcal{M}_{3,4}(\mathbb{R})$. Quelle affirmation est vraie ?",
        "choix": [
            r"$AB$ est définie et appartient à $\mathcal{M}_{2,4}(\mathbb{R})$ ; $BA$ n'est pas définie.",
            r"$AB$ est définie et appartient à $\mathcal{M}_{3,3}(\mathbb{R})$.",
            r"$AB$ et $BA$ sont définies toutes les deux.",
            r"$AB$ n'est pas définie, mais $BA$ l'est.",
        ],
        "bonne": 0,
        "explication": r"""1. **La condition** : le produit $AB$ est défini quand le nombre de colonnes de $A$ est égal au nombre de lignes de $B$ ; ici $3 = 3$ (figure).
2. **La taille** : $AB$ a autant de lignes que $A$ et autant de colonnes que $B$ : $AB \in \mathcal{M}_{2,4}(\mathbb{R})$.
3. **L'autre ordre** : $BA$ demanderait que $B$ ait autant de colonnes ($4$) que $A$ a de lignes ($2$) ; comme $4 \ne 2$, $BA$ n'est pas définie.

::: resultat
$AB \in \mathcal{M}_{2,4}(\mathbb{R})$ ; $BA$ n'est pas définie.
:::

::: attention Erreur fréquente
Garder les dimensions intérieures : dans un produit de tailles $(2 \times 3)(3 \times 4)$, les deux $3$ intérieurs doivent être égaux et **disparaissent** ; il reste $2 \times 4$.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Décomposition sur les matrices élémentaires",
        "partie": _P[0],
        "enonce": r"Dans $\mathcal{M}_2(\mathbb{R})$, $\begin{pmatrix} 2 & -1 \\ 0 & 3 \end{pmatrix} = 2E_{1,1} - E_{1,2} + 3E_{2,2}$.",
        "reponse": True,
        "explication": r"""1. **Le principe** : toute matrice s'écrit $\sum a_{i,j}E_{i,j}$ : chaque coefficient multiplie la matrice élémentaire de sa position (figure).
2. **Lecture** : $a_{1,1} = 2$, $a_{1,2} = -1$, $a_{2,1} = 0$ et $a_{2,2} = 3$.
3. **Assemblage** : $2E_{1,1} - E_{1,2} + 0E_{2,1} + 3E_{2,2}$ ; le terme nul disparaît.

::: resultat
Vrai : $\begin{pmatrix} 2 & -1 \\ 0 & 3 \end{pmatrix} = 2E_{1,1} - E_{1,2} + 3E_{2,2}$.
:::

::: attention Erreur fréquente
Confondre $E_{1,2}$ (ligne $1$, colonne $2$) et $E_{2,1}$ (ligne $2$, colonne $1$) : le premier indice désigne toujours la **ligne**.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Un coefficient d'un produit",
        "partie": _P[1],
        "enonce": r"Soient $A = \begin{pmatrix} 2 & 0 & -1 \\ 1 & 3 & 2 \end{pmatrix}$ et $B = \begin{pmatrix} 1 & 4 \\ -2 & 5 \\ 3 & 1 \end{pmatrix}$. Que vaut le coefficient d'indice $(2, 2)$ de $AB$ ?",
        "nature": "nombre",
        "reponses": ["21"],
        "acceptees": ["21"],
        "refusees": ["7", "-1", "1", "19"],
        "tolerance": 0,
        "placeholder": "coefficient",
        "explication": r"""1. **La formule** : $[AB]_{2,2} = \sum_{k=1}^{3} a_{2,k}\,b_{k,2}$ : on parcourt la ligne $2$ de $A$ et la colonne $2$ de $B$ (figure).
2. **Le calcul** : $1 \times 4 + 3 \times 5 + 2 \times 1 = 4 + 15 + 2 = 21$.
3. **Contrôle** : $AB = \begin{pmatrix} -1 & 7 \\ 1 & 21 \end{pmatrix}$, de taille $2 \times 2$, comme attendu pour un produit $(2 \times 3)(3 \times 2)$.

::: resultat
Le coefficient d'indice $(2, 2)$ de $AB$ vaut $21$.
:::

::: attention Erreur fréquente
Multiplier ligne contre ligne, ou colonne contre colonne : on associe la **ligne** $i$ de $A$ à la **colonne** $j$ de $B$, terme à terme.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Produits de matrices élémentaires",
        "partie": _P[1],
        "enonce": r"Dans $\mathcal{M}_3(\mathbb{R})$, associer chaque produit à sa valeur.",
        "gauche": [r"$E_{2,3}E_{3,1}$", r"$E_{3,2}E_{1,2}$", r"$E_{1,3}E_{3,1}$", r"$E_{3,1}E_{1,2}$"],
        "droite": [r"$E_{2,1}$", r"$0$", r"$E_{1,1}$", r"$E_{3,2}$"],
        "explication": r"""1. **La règle** : $E_{i,j}E_{k,l} = \delta_{j,k}E_{i,l}$ : on compare les indices intérieurs $j$ et $k$ (figure).
2. **Indices intérieurs égaux** : $E_{2,3}E_{3,1} = E_{2,1}$, $E_{1,3}E_{3,1} = E_{1,1}$ et $E_{3,1}E_{1,2} = E_{3,2}$ : on garde les indices extérieurs.
3. **Indices intérieurs différents** : dans $E_{3,2}E_{1,2}$, on a $2 \ne 1$, donc le produit est nul.

::: resultat
$E_{2,3}E_{3,1} \to E_{2,1}$ ; $E_{3,2}E_{1,2} \to 0$ ; $E_{1,3}E_{3,1} \to E_{1,1}$ ; $E_{3,1}E_{1,2} \to E_{3,2}$.
:::

::: attention Erreur fréquente
Garder les indices **intérieurs** au lieu des extérieurs, ou croire qu'un produit de matrices non nulles est non nul : $E_{3,2}E_{1,2} = 0$, alors qu'aucun des deux facteurs n'est nul.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Lire un produit matriciel",
        "partie": _P[1],
        "enonce": r"Dans cette question, $A \in \mathcal{M}_{n,p}(\mathbb{R})$, $B$ est une matrice et $X \in \mathcal{M}_{p,1}(\mathbb{R})$ est une colonne. Cocher les affirmations vraies.",
        "choix": [
            r"$AX$ est la combinaison linéaire des colonnes de $A$ dont les coefficients sont les composantes de $X$.",
            r"Si $AB = 0$, alors $A = 0$ ou $B = 0$.",
            r"Lorsque $AB$ est définie, sa colonne $j$ est le produit de $A$ par la colonne $j$ de $B$.",
            r"Si $A \in \mathcal{M}_{2,3}(\mathbb{R})$ et si $X$ a pour composantes $0$, $1$, $0$, alors $AX$ est la colonne $2$ de $A$.",
            r"Si $A$ et $B$ appartiennent toutes les deux à $\mathcal{M}_{2,3}(\mathbb{R})$, le produit $AB$ est défini.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Lecture par colonnes** : $AX = x_1C_1 + \dots + x_pC_p$, où $C_1$, …, $C_p$ sont les colonnes de $A$ (vrai, figure) ; avec $X$ de composantes $0$, $1$, $0$, il ne reste que $C_2$ (vrai) ; de même, la colonne $j$ de $AB$ est $A$ fois la colonne $j$ de $B$ (vrai).
2. **Tailles** : pour $A$ et $B$ dans $\mathcal{M}_{2,3}(\mathbb{R})$, $A$ a $3$ colonnes et $B$ a $2$ lignes : $AB$ n'est pas défini (faux).
3. **Produit nul** : $E_{1,2} \ne 0$, mais $E_{1,2}E_{1,2} = \delta_{2,1}E_{1,2} = 0$ : un produit de matrices peut être nul sans qu'aucun facteur le soit (faux).

::: resultat
Justes : $AX$ est une combinaison des colonnes de $A$ ; la colonne $j$ de $AB$ est $A$ fois la colonne $j$ de $B$ ; $AX$ est la colonne $2$ de $A$ quand $X$ a pour composantes $0$, $1$, $0$.
:::

::: attention Erreur fréquente
Transposer aux matrices la règle des nombres « un produit nul a un facteur nul » : elle est fausse dans $\mathcal{M}_n(\mathbb{K})$ dès que $n \ge 2$.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : transposée, anneau des matrices
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Transposée d'un produit",
        "partie": _P[2],
        "enonce": r"Soient $A \in \mathcal{M}_{2,3}(\mathbb{R})$ et $B \in \mathcal{M}_{3,2}(\mathbb{R})$. À quoi est égale $(AB)^\top$ ?",
        "choix": [r"$B^\top A^\top$", r"$A^\top B^\top$", r"$AB$", r"$BA$"],
        "bonne": 0,
        "explication": r"""1. **La règle** : la transposée d'un produit renverse l'ordre des facteurs : $(AB)^\top = B^\top A^\top$.
2. **Contrôle par les tailles** : $(AB)^\top$ est de taille $2 \times 2$ ; $B^\top A^\top$ est un produit $(2 \times 3)(3 \times 2)$, de taille $2 \times 2$ ; mais $A^\top B^\top$ est un produit $(3 \times 2)(2 \times 3)$, de taille $3 \times 3$ (figure).
3. **Les autres** : $AB$ n'est égale à sa transposée que si elle est symétrique, et $BA$ est de taille $3 \times 3$.

::: resultat
$(AB)^\top = B^\top A^\top$.
:::

::: attention Erreur fréquente
Écrire $(AB)^\top = A^\top B^\top$ « par analogie » : l'ordre s'inverse, comme pour l'inverse d'un produit, $(AB)^{-1} = B^{-1}A^{-1}$.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Deux matrices qui commutent ?",
        "partie": _P[3],
        "enonce": r"Les matrices $\begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix}$ et $\begin{pmatrix} 1 & 0 \\ 3 & 1 \end{pmatrix}$ commutent.",
        "reponse": False,
        "explication": r"""1. **Calculer les deux produits** : en notant $U$ la première et $V$ la seconde, $UV = \begin{pmatrix} 7 & 2 \\ 3 & 1 \end{pmatrix}$ et $VU = \begin{pmatrix} 1 & 2 \\ 3 & 7 \end{pmatrix}$ (figure).
2. **Comparer** : les coefficients d'indice $(1, 1)$ diffèrent ($7 \ne 1$) : $UV \ne VU$.
3. **Interprétation** : $\mathcal{M}_2(\mathbb{R})$ est un anneau non commutatif ; deux matrices ne commutent que dans des cas particuliers, par exemple si l'une d'elles est scalaire.

::: resultat
Faux : $UV \ne VU$.
:::

::: attention Erreur fréquente
Conclure sur quelques coefficients égaux : ici, les coefficients d'indice $(1, 2)$ et $(2, 1)$ coïncident, mais l'égalité de deux matrices demande celle de **tous** leurs coefficients.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Une puissance qui revient à l'identité",
        "partie": _P[3],
        "enonce": r"Soit $A = \begin{pmatrix} 1 & -1 \\ 1 & 0 \end{pmatrix}$. Quel est le plus petit entier $n \ge 1$ tel que $A^n = I_2$ ?",
        "nature": "nombre",
        "reponses": ["6"],
        "acceptees": ["6"],
        "refusees": ["3", "2", "4", "12"],
        "tolerance": 0,
        "placeholder": "n",
        "explication": r"""1. **Calculer les premières puissances** : $A^2 = \begin{pmatrix} 0 & -1 \\ 1 & -1 \end{pmatrix}$, puis $A^3 = A^2A = \begin{pmatrix} -1 & 0 \\ 0 & -1 \end{pmatrix} = -I_2$ (figure).
2. **En déduire** : $A^6 = \left(A^3\right)^2 = (-I_2)^2 = I_2$.
3. **Minimalité** : $A \ne I_2$, $A^2 \ne I_2$, $A^3 = -I_2$, $A^4 = -A$ et $A^5 = -A^2$ : aucune puissance d'exposant $1$ à $5$ ne vaut $I_2$.

::: resultat
$n = 6$.
:::

::: attention Erreur fréquente
Lire $A^3 = -I_2$ comme $I_2$, ou élever chaque coefficient à la puissance : $A^n$ n'est pas la matrice des $a_{i,j}^n$.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Carrés et transposées",
        "partie": _P[3],
        "enonce": r"Associer chaque matrice $A$ de $\mathcal{M}_2(\mathbb{R})$ à la propriété qu'elle vérifie.",
        "gauche": [
            r"$\begin{pmatrix} 0 & 4 \\ -4 & 0 \end{pmatrix}$",
            r"$\begin{pmatrix} 3 & -9 \\ 1 & -3 \end{pmatrix}$",
            r"$\begin{pmatrix} 0 & 2 \\ \frac{1}{2} & 0 \end{pmatrix}$",
            r"$\begin{pmatrix} 1 & 2 \\ 0 & 0 \end{pmatrix}$",
        ],
        "droite": [r"$A^\top = -A$", r"$A^2 = 0$", r"$A^2 = I_2$", r"$A^2 = A$"],
        "explication": r"""1. **Transposée** : la transposée de $\begin{pmatrix} 0 & 4 \\ -4 & 0 \end{pmatrix}$ est $\begin{pmatrix} 0 & -4 \\ 4 & 0 \end{pmatrix}$, son opposée : la matrice est antisymétrique (figure).
2. **Carrés** : $\begin{pmatrix} 3 & -9 \\ 1 & -3 \end{pmatrix}^2 = 0$ (nilpotente) ; $\begin{pmatrix} 0 & 2 \\ \frac{1}{2} & 0 \end{pmatrix}^2 = I_2$ ; $\begin{pmatrix} 1 & 2 \\ 0 & 0 \end{pmatrix}^2 = \begin{pmatrix} 1 & 2 \\ 0 & 0 \end{pmatrix}$.
3. **Unicité** : chaque matrice ne vérifie qu'une des quatre propriétés ; par exemple, le carré de la matrice antisymétrique vaut $-16I_2$, qui n'est ni $0$, ni $I_2$, ni la matrice elle-même.

::: resultat
Antisymétrique $\to A^\top = -A$ ; $\begin{pmatrix} 3 & -9 \\ 1 & -3 \end{pmatrix} \to A^2 = 0$ ; $\begin{pmatrix} 0 & 2 \\ \frac{1}{2} & 0 \end{pmatrix} \to A^2 = I_2$ ; $\begin{pmatrix} 1 & 2 \\ 0 & 0 \end{pmatrix} \to A^2 = A$.
:::

::: attention Erreur fréquente
Calculer $A^2$ en élevant chaque coefficient au carré : le carré de $\begin{pmatrix} 3 & -9 \\ 1 & -3 \end{pmatrix}$ n'est pas $\begin{pmatrix} 9 & 81 \\ 1 & 9 \end{pmatrix}$, c'est la matrice nulle.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Calculer dans l'anneau des matrices",
        "partie": _P[3],
        "enonce": r"Cocher les affirmations vraies.",
        "choix": [
            r"Si $A \in \mathcal{M}_n(\mathbb{R})$ est antisymétrique, alors $A^2$ est symétrique.",
            r"Toute matrice triangulaire supérieure stricte $N \in \mathcal{M}_3(\mathbb{R})$ vérifie $N^3 = 0$.",
            r"Si $A \in \mathcal{M}_2(\mathbb{R})$ vérifie $A^2 = 0$, alors $A = 0$.",
            r"Deux matrices triangulaires supérieures de $\mathcal{M}_2(\mathbb{R})$ commutent toujours.",
            r"Si $A \in \mathrm{GL}_n(\mathbb{R})$, alors $A^\top \in \mathrm{GL}_n(\mathbb{R})$ et $\left(A^\top\right)^{-1} = \left(A^{-1}\right)^\top$.",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **Transposées** : $\left(A^2\right)^\top = \left(A^\top\right)^2 = (-A)^2 = A^2$ (vrai) ; $A^\top\left(A^{-1}\right)^\top = \left(A^{-1}A\right)^\top = I_n$, et de même dans l'autre ordre (vrai).
2. **Triangulaires strictes** : à chaque multiplication par $N$, la bande des coefficients éventuellement non nuls recule d'un cran vers le coin supérieur droit : $N^2$ n'a plus que le coefficient $(1, 3)$, et $N^3 = 0$ (vrai, figure).
3. **Contre-exemples** : $E_{1,2}^2 = 0$ avec $E_{1,2} \ne 0$ (faux) ; avec $U = \begin{pmatrix} 1 & 1 \\ 0 & 2 \end{pmatrix}$ et $V = \begin{pmatrix} 2 & 0 \\ 0 & 1 \end{pmatrix}$, $UV = \begin{pmatrix} 2 & 1 \\ 0 & 2 \end{pmatrix}$ et $VU = \begin{pmatrix} 2 & 2 \\ 0 & 2 \end{pmatrix}$ (faux).

::: resultat
Justes : $A$ antisymétrique entraîne $A^2$ symétrique ; $N^3 = 0$ pour $N$ triangulaire supérieure stricte d'ordre $3$ ; $\left(A^\top\right)^{-1} = \left(A^{-1}\right)^\top$.
:::

::: attention Erreur fréquente
Croire que des matrices « de même forme » (triangulaires, symétriques…) commutent : la stabilité par produit et la commutativité sont deux propriétés différentes.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : opérations, systèmes, inverse
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Multiplier à gauche par une transvection",
        "partie": _P[4],
        "enonce": r"Soit $A \in \mathcal{M}_3(\mathbb{R})$, de lignes $L_1$, $L_2$, $L_3$ et de colonnes $C_1$, $C_2$, $C_3$. Le produit $T_{3,1}(4)\,A$ est la matrice obtenue à partir de $A$ par l'opération :",
        "choix": [
            r"$L_3 \leftarrow L_3 + 4L_1$",
            r"$L_1 \leftarrow L_1 + 4L_3$",
            r"$C_3 \leftarrow C_3 + 4C_1$",
            r"$C_1 \leftarrow C_1 + 4C_3$",
        ],
        "bonne": 0,
        "explication": r"""1. **À gauche, les lignes** : multiplier $A$ à gauche par une matrice d'opération agit sur ses lignes ; les opérations sur les colonnes correspondent à une multiplication à droite.
2. **Lire la transvection** : $T_{3,1}(4) = I_3 + 4E_{3,1}$, et $E_{3,1}A$ a pour seule ligne non nulle sa ligne $3$, égale à $L_1$ ; donc $T_{3,1}(4)\,A$ a pour lignes $L_1$, $L_2$ et $L_3 + 4L_1$ (figure).
3. **Contrôle** : $A\,T_{3,1}(4)$ effectuerait $C_1 \leftarrow C_1 + 4C_3$ : à droite, les indices se lisent dans l'autre sens.

::: resultat
$T_{3,1}(4)\,A$ s'obtient par $L_3 \leftarrow L_3 + 4L_1$.
:::

::: attention Erreur fréquente
Inverser les indices : dans $T_{i,j}(\lambda)\,A$, c'est la ligne $i$ qui est modifiée, en lui ajoutant $\lambda$ fois la ligne $j$.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Un système incompatible",
        "partie": _P[5],
        "enonce": r"Le système $\begin{cases} 3x - y = 2 \\ -6x + 2y = 1 \end{cases}$, d'inconnues réelles $x$ et $y$, est incompatible.",
        "reponse": True,
        "explication": r"""1. **Une opération sur les lignes** : $L_2 \leftarrow L_2 + 2L_1$ donne un système équivalent, dont la seconde équation est $0x + 0y = 1 + 4 = 5$.
2. **Conclusion** : l'équation $0 = 5$ n'a aucune solution, donc le système non plus : il est incompatible.
3. **Lecture graphique** : les deux équations décrivent les droites $y = 3x - 2$ et $y = 3x + \frac{1}{2}$, parallèles et distinctes, sans point commun (figure).

::: resultat
Vrai : le système est incompatible ($0 = 5$).
:::

::: attention Erreur fréquente
Conclure « une infinité de solutions » dès que les premiers membres sont proportionnels : il faut comparer aussi les seconds membres ; ici, $1 \ne -2 \times 2$.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Inverse d'une matrice d'ordre 2",
        "partie": _P[6],
        "enonce": r"Soit $A = \begin{pmatrix} 3 & 5 \\ 1 & 2 \end{pmatrix}$. Que vaut le coefficient d'indice $(1, 2)$ de $A^{-1}$ ?",
        "nature": "nombre",
        "reponses": ["-5"],
        "acceptees": ["-5"],
        "refusees": ["5", "2", "3", "-1"],
        "tolerance": 0,
        "placeholder": "coefficient",
        "explication": r"""1. **Le critère** : $ad - bc = 3 \times 2 - 5 \times 1 = 1 \ne 0$ : $A$ est inversible.
2. **La formule** : $A^{-1} = \frac{1}{ad - bc}\begin{pmatrix} d & -b \\ -c & a \end{pmatrix} = \begin{pmatrix} 2 & -5 \\ -1 & 3 \end{pmatrix}$ (figure).
3. **Vérification** : $AA^{-1} = \begin{pmatrix} 6 - 5 & -15 + 15 \\ 2 - 2 & -5 + 6 \end{pmatrix} = I_2$.

::: resultat
Le coefficient d'indice $(1, 2)$ de $A^{-1}$ vaut $-5$.
:::

::: attention Erreur fréquente
Oublier de changer le signe de $b$ et de $c$, ou d'échanger $a$ et $d$ : on trouverait $5$ ; le contrôle $AA^{-1} = I_2$ détecte aussitôt l'erreur.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Résoudre par l'algorithme du pivot",
        "partie": _P[5],
        "enonce": r"Remettre dans l'ordre les étapes de la résolution du système suivant : $\begin{cases} x + y + z = 6 \\ x + 2y + 3z = 14 \\ x + 3y + 6z = 25 \end{cases}$",
        "etapes": [
            r"$L_2 \leftarrow L_2 - L_1$ et $L_3 \leftarrow L_3 - L_1$ : on obtient $y + 2z = 8$ et $2y + 5z = 19.$",
            r"$L_3 \leftarrow L_3 - 2L_2$ : on obtient $z = 3$ ; le système est échelonné.",
            r"Remontée : $y = 8 - 2z = 2.$",
            r"Enfin $x = 6 - y - z = 1$ : la seule solution est $(1, 2, 3).$",
        ],
        "explication": r"""1. **Éliminer $x$** : on garde $L_1$ comme ligne du pivot et on la retranche aux deux autres lignes (figure).
2. **Éliminer $y$** : dans les deux dernières équations, $L_3 \leftarrow L_3 - 2L_2$ laisse $z = 19 - 16 = 3$ ; le système est échelonné, de pivots $1$, $1$, $1$.
3. **Remonter** : $y = 8 - 2 \times 3 = 2$, puis $x = 6 - 2 - 3 = 1$ ; vérification : $1 + 4 + 9 = 14$ et $1 + 6 + 18 = 25$.

::: resultat
Le système a une seule solution : $(x, y, z) = (1, 2, 3)$.
:::

::: attention Erreur fréquente
Remplacer une ligne par une combinaison qui ne la contient plus, comme $L_3 \leftarrow L_2 - L_1$ : on perd une équation et le système obtenu n'est plus équivalent ; on écrit toujours $L_i \leftarrow L_i + \lambda L_j$, avec $j \ne i$.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Systèmes, opérations et inversibilité",
        "partie": _P[6],
        "enonce": r"Cocher les affirmations vraies.",
        "choix": [
            r"Si $A \in \mathcal{M}_n(\mathbb{R})$ et si le système $AX = 0$ a une solution $X \ne 0$, alors $A$ n'est pas inversible.",
            r"Si le système $AX = B$ a une solution $X_0$, ses solutions sont les $X_0 + Y$, où $Y$ parcourt les solutions de $AX = 0$.",
            r"Si $A$ et $B$ appartiennent à $\mathcal{M}_n(\mathbb{R})$ et vérifient $AB = I_n$, alors $BA = I_n$.",
            r"Pour $\lambda \ne 0$, la transvection $T_{1,2}(\lambda)$ a pour inverse $T_{1,2}\left(\frac{1}{\lambda}\right)$.",
            r"Une matrice triangulaire supérieure dont un coefficient diagonal est nul peut être inversible.",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Inversibilité et systèmes** : si $A$ était inversible, $AX = 0$ donnerait $X = A^{-1}0 = 0$ (vrai) ; pour des matrices carrées, un inverse d'un seul côté suffit : $AB = I_n$ entraîne $BA = I_n$ (vrai).
2. **Structure des solutions** : $AX = B \iff A(X - X_0) = 0$ : les solutions sont les $X_0 + Y$, avec $AY = 0$ (vrai).
3. **Les deux pièges** : $T_{1,2}(\lambda)\,T_{1,2}(\mu) = I_n + (\lambda + \mu)E_{1,2}$, donc l'inverse de $T_{1,2}(\lambda)$ est $T_{1,2}(-\lambda)$ (faux) ; une matrice triangulaire est inversible si et seulement si ses coefficients diagonaux sont tous non nuls (faux, figure).

::: resultat
Justes : $AX = 0$ avec $X \ne 0$ empêche l'inversibilité ; les solutions de $AX = B$ sont les $X_0 + Y$ avec $AY = 0$ ; $AB = I_n$ entraîne $BA = I_n$.
:::

::: attention Erreur fréquente
Confondre l'inverse d'une transvection et celui d'une dilatation : $D_i(\lambda)^{-1} = D_i\left(\frac{1}{\lambda}\right)$, mais $T_{i,j}(\lambda)^{-1} = T_{i,j}(-\lambda)$ : on retranche ce que l'on avait ajouté.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Matrices et produit matriciel",
        "intro": "Matrices élémentaires, taille et coefficients d'un produit, produits de matrices élémentaires, lecture d'un produit par colonnes.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a2", "a1", "a3", "a4", "a5")],
    },
    {
        "titre": "Transposée et anneau des matrices carrées",
        "intro": "Transposée d'un produit, non-commutativité, puissances, matrices nilpotentes, symétriques et antisymétriques, groupe linéaire.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Opérations élémentaires, systèmes et inverse",
        "intro": "Matrices d'opérations élémentaires, compatibilité et résolution d'un système, algorithme du pivot, inverse d'une matrice.",
        "duree": 9,
        "parties": _P[4:7],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
