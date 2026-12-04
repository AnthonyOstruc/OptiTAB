# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Matrices » (MPSI, notion 470).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (images de la base canonique en colonnes, produit non commutatif, pivot d'une matrice
3 × 5, noyaux de quatre matrices, rang et taille ; matrice de passage, coordonnées dans une nouvelle base, base
propre d'un endomorphisme, projection oblique du plan, chemin de la formule A' = P⁻¹AP ; diagonale d'un projecteur,
rangs de deux matrices, matrice d'un endomorphisme de ℝ₂[X], échelonnement, invariants de similitude ;
épreuve : produit A·X, relation entre colonnes, coordonnées dans B', images de B', trace et rang, matrice extraite,
puissances et trace, image de A et seconds membres).
Vérifications : verif_quiz.py (produits, inverses, rangs, noyaux, traces et systèmes recalculés par sympy).
Parties = sections I à V du cours (cours_471.txt) ; quiz _P[0:2], _P[2:3], _P[3:5].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Consigne du 04/12 : les choix sont mélangés à l'affichage, aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_470", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 470,
    "titre": "Matrices",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : matrice d'une application linéaire, noyau, rang
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Matrice dans les bases canoniques",
        "partie": _P[0],
        "enonce": r"On définit $u : \mathbb{R}^2 \to \mathbb{R}^3$ par $u(x, y) = (x + 2y,\ 3x,\ -y)$. Quelle est la matrice de $u$ dans les bases canoniques ?",
        "choix": [
            r"$\begin{pmatrix} 1 & 2 \\ 3 & 0 \\ 0 & -1 \end{pmatrix}$",
            r"$\begin{pmatrix} 1 & 3 & 0 \\ 2 & 0 & -1 \end{pmatrix}$",
            r"$\begin{pmatrix} 2 & 1 \\ 0 & 3 \\ -1 & 0 \end{pmatrix}$",
            r"$\begin{pmatrix} 1 & 2 \\ 3 & 0 \\ -1 & 0 \end{pmatrix}$",
        ],
        "bonne": 0,
        "explication": r"""1. **Définition** : la colonne $j$ de la matrice contient les coordonnées de $u(e_j)$ dans la base d'arrivée.
2. **Les images** : $u(1, 0) = (1, 3, 0)$ et $u(0, 1) = (2, 0, -1)$ ; ce sont les deux colonnes, dans cet ordre (figure).
3. **La taille** : $u$ va de $\mathbb{R}^2$ dans $\mathbb{R}^3$, donc sa matrice a $3$ lignes (dimension d'arrivée) et $2$ colonnes (dimension de départ) ; une matrice $2 \times 3$ ne convient pas.

::: resultat
La matrice de $u$ est $\begin{pmatrix} 1 & 2 \\ 3 & 0 \\ 0 & -1 \end{pmatrix}$.
:::

::: attention Erreur fréquente
Écrire les images $u(e_j)$ en lignes : on obtient la transposée, de taille $2 \times 3$, qui ne peut pas multiplier une colonne de $\mathbb{R}^2$.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Matrice d'une composée",
        "partie": _P[0],
        "enonce": r"Soient $u$ et $v$ deux endomorphismes de $E$, $\mathcal{B}$ une base de $E$, $M = \operatorname{Mat}_{\mathcal{B}}(u)$ et $N = \operatorname{Mat}_{\mathcal{B}}(v)$. Alors $\operatorname{Mat}_{\mathcal{B}}(u \circ v) = NM$.",
        "reponse": False,
        "explication": r"""1. **La formule** : $\operatorname{Mat}_{\mathcal{B}}(u \circ v) = \operatorname{Mat}_{\mathcal{B}}(u)\operatorname{Mat}_{\mathcal{B}}(v) = MN$ : les matrices sont écrites dans le même ordre que les applications.
2. **Un contre-exemple** : $M = \begin{pmatrix} 0 & 3 \\ 0 & 0 \end{pmatrix}$ et $N = \begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}$ donnent $MN = 0$, alors que $NM = \begin{pmatrix} 0 & 3 \\ 0 & 0 \end{pmatrix}$ (figure).
3. **Conclure** : le produit matriciel n'est pas commutatif ; $NM$ est la matrice de $v \circ u$, en général différente de celle de $u \circ v$.

::: resultat
Faux : $\operatorname{Mat}_{\mathcal{B}}(u \circ v) = MN$.
:::

::: attention Erreur fréquente
Écrire d'abord la matrice de $v$ parce que $v$ agit en premier : elle se place à droite, contre la colonne $X$ sur laquelle elle agit d'abord.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Dimension du noyau",
        "partie": _P[1],
        "enonce": r"Quelle est la dimension du noyau de la matrice $A = \begin{pmatrix} 1 & 2 & -1 & 3 & 0 \\ 2 & 4 & 0 & 2 & 2 \\ 1 & 2 & 1 & -1 & 2 \end{pmatrix} \in \mathcal{M}_{3,5}(\mathbb{R})$ ?",
        "nature": "nombre",
        "reponses": ["3"],
        "acceptees": ["3"],
        "refusees": ["2", "1", "0"],
        "tolerance": 0,
        "placeholder": "dimension",
        "explication": r"""1. **Théorème du rang** : $\operatorname{Ker} A$ est un sous-espace de $\mathcal{M}_{5,1}(\mathbb{R})$, et $\dim \operatorname{Ker} A = 5 - \operatorname{rg} A$ ($5$ = nombre de colonnes).
2. **Le pivot** : $L_2 \leftarrow L_2 - 2L_1$ et $L_3 \leftarrow L_3 - L_1$ donnent deux fois la ligne $(0, 0, 2, -4, 2)$ ; puis $L_3 \leftarrow L_3 - L_2$ l'annule (figure) : il reste deux pivots, $\operatorname{rg} A = 2$.
3. **Conclure** : $\dim \operatorname{Ker} A = 5 - 2 = 3$.

::: resultat
$\dim \operatorname{Ker} A = 3$.
:::

::: attention Erreur fréquente
Retrancher le rang au nombre de lignes : $3 - 2 = 1$ est la dimension qui manque à l'image dans $\mathcal{M}_{3,1}(\mathbb{R})$, pas celle du noyau.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Noyau d'une matrice",
        "partie": _P[1],
        "enonce": r"Associer chaque matrice à son noyau.",
        "gauche": [
            r"$\begin{pmatrix} 1 & 0 & -1 \\ 0 & 1 & -1 \end{pmatrix}$",
            r"$\begin{pmatrix} 1 & 1 & 1 \\ 1 & 0 & -2 \end{pmatrix}$",
            r"$\begin{pmatrix} 2 & 1 & 0 \\ 0 & 1 & 0 \\ 1 & 0 & 1 \end{pmatrix}$",
            r"$\begin{pmatrix} 1 & -2 & 3 \\ -2 & 4 & -6 \end{pmatrix}$",
        ],
        "droite": [
            r"$\operatorname{Vect}\big((1, 1, 1)\big)$",
            r"$\operatorname{Vect}\big((2, -3, 1)\big)$",
            r"$\{0\}$",
            r"le plan $x - 2y + 3z = 0$",
        ],
        "explication": r"""1. **Méthode** : on résout $AX = 0$ ; la dimension du noyau vaut $3 - \operatorname{rg} A$.
2. **Les deux matrices de rang $2$ à deux lignes** : $x - z = 0$ et $y - z = 0$ donnent $(z, z, z)$, d'où $\operatorname{Vect}\big((1, 1, 1)\big)$ ; $x + y + z = 0$ et $x - 2z = 0$ donnent $x = 2z$, $y = -3z$, d'où $\operatorname{Vect}\big((2, -3, 1)\big)$ (figure).
3. **Les deux autres** : pour la matrice carrée, $y = 0$, puis $2x + y = 0$ donne $x = 0$ et $x + z = 0$ donne $z = 0$ : le noyau est nul ; pour $\begin{pmatrix} 1 & -2 & 3 \\ -2 & 4 & -6 \end{pmatrix}$, on a $L_2 = -2L_1$, le rang vaut $1$ et le noyau est le plan $x - 2y + 3z = 0$.

::: resultat
$\begin{pmatrix} 1 & 0 & -1 \\ 0 & 1 & -1 \end{pmatrix} \to \operatorname{Vect}\big((1, 1, 1)\big)$ ; $\begin{pmatrix} 1 & 1 & 1 \\ 1 & 0 & -2 \end{pmatrix} \to \operatorname{Vect}\big((2, -3, 1)\big)$ ; $\begin{pmatrix} 2 & 1 & 0 \\ 0 & 1 & 0 \\ 1 & 0 & 1 \end{pmatrix} \to \{0\}$ ; $\begin{pmatrix} 1 & -2 & 3 \\ -2 & 4 & -6 \end{pmatrix} \to$ le plan $x - 2y + 3z = 0$.
:::

::: attention Erreur fréquente
Croire qu'une matrice $2 \times 3$ de rang $2$ a un noyau nul : son noyau est de dimension $3 - 2 = 1$, ce n'est jamais $\{0\}$.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Rang et inversibilité",
        "partie": _P[1],
        "enonce": r"Cocher les affirmations vraies.",
        "choix": [
            r"Pour $A \in \mathcal{M}_{3,2}(\mathbb{R})$, l'application $X \mapsto AX$ de $\mathcal{M}_{2,1}(\mathbb{R})$ dans $\mathcal{M}_{3,1}(\mathbb{R})$ peut être surjective.",
            r"$A \in \mathcal{M}_n(\mathbb{K})$ est inversible si et seulement si $AX = 0$ n'a que la solution $X = 0$.",
            r"Le rang d'une matrice est le nombre maximal de colonnes linéairement indépendantes qu'on peut y choisir.",
            r"Si $A \in \mathcal{M}_{2,3}(\mathbb{R})$ et $B \in \mathcal{M}_{3,2}(\mathbb{R})$ vérifient $AB = I_2$, alors $BA = I_3$.",
            r"Si $u : E \to F$ est un isomorphisme de matrice $A$ dans les bases $\mathcal{B}$ et $\mathcal{C}$, alors $\operatorname{Mat}_{\mathcal{C},\mathcal{B}}\big(u^{-1}\big) = A^{-1}$.",
        ],
        "bonnes": [1, 2, 4],
        "explication": r"""1. **Le rang limite tout** : le rang d'une matrice ne dépasse ni son nombre de lignes ni son nombre de colonnes. Pour $A \in \mathcal{M}_{3,2}(\mathbb{R})$, $\operatorname{rg} A \le 2 \lt 3$ : l'image n'est jamais $\mathcal{M}_{3,1}(\mathbb{R})$. De même, $\operatorname{rg}(BA) \le 2$, donc $BA \ne I_3$ ; par exemple $A = \begin{pmatrix} 1 & 0 & 1 \\ 0 & 1 & 1 \end{pmatrix}$ et $B = \begin{pmatrix} 1 & 0 \\ 0 & 1 \\ 0 & 0 \end{pmatrix}$ donnent $AB = I_2$, mais $BA \ne I_3$ (figure).
2. **Matrices carrées** : le rang est la dimension de l'espace engendré par les colonnes, c'est-à-dire le nombre maximal de colonnes libres ; et $A \in \mathcal{M}_n(\mathbb{K})$ est inversible si et seulement si $\operatorname{Ker} A = \{0\}$, par le théorème du rang.
3. **Isomorphisme** : $u^{-1} \circ u = \mathrm{id}_E$, lu dans les bases $\mathcal{B}$, $\mathcal{C}$, $\mathcal{B}$, donne $\operatorname{Mat}_{\mathcal{C},\mathcal{B}}\big(u^{-1}\big)\,A = I_p$ : cette matrice est $A^{-1}$.

::: resultat
Justes : $A \in \mathcal{M}_n(\mathbb{K})$ est inversible si et seulement si $AX = 0$ n'a que la solution nulle ; le rang est le nombre maximal de colonnes linéairement indépendantes ; $\operatorname{Mat}_{\mathcal{C},\mathcal{B}}\big(u^{-1}\big) = A^{-1}$.
:::

::: attention Erreur fréquente
Étendre aux matrices rectangulaires la règle « $AB = I$ entraîne $BA = I$ » : elle n'est vraie que pour des matrices carrées.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : changements de bases
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Matrice de passage",
        "partie": _P[2],
        "enonce": r"Dans $\mathbb{R}^2$, muni de sa base canonique $\mathcal{B}$, on considère la base $\mathcal{B}' = \big((3, 1), (5, 2)\big)$. Quelle est la matrice de passage $P_{\mathcal{B} \to \mathcal{B}'}$ ?",
        "choix": [
            r"$\begin{pmatrix} 3 & 5 \\ 1 & 2 \end{pmatrix}$",
            r"$\begin{pmatrix} 3 & 1 \\ 5 & 2 \end{pmatrix}$",
            r"$\begin{pmatrix} 2 & -5 \\ -1 & 3 \end{pmatrix}$",
            r"$\begin{pmatrix} 5 & 3 \\ 2 & 1 \end{pmatrix}$",
        ],
        "bonne": 0,
        "explication": r"""1. **Définition** : les colonnes de $P_{\mathcal{B} \to \mathcal{B}'}$ sont les coordonnées des **nouveaux** vecteurs dans l'**ancienne** base.
2. **Les colonnes** : $(3, 1)$ forme la première colonne et $(5, 2)$ la seconde (figure).
3. **Les autres matrices** : vecteurs écrits en lignes, on obtient la transposée ; $\begin{pmatrix} 2 & -5 \\ -1 & 3 \end{pmatrix}$ est l'inverse $P_{\mathcal{B}' \to \mathcal{B}}$ ; échanger les colonnes revient à changer l'ordre des vecteurs de $\mathcal{B}'$.

::: resultat
$P_{\mathcal{B} \to \mathcal{B}'} = \begin{pmatrix} 3 & 5 \\ 1 & 2 \end{pmatrix}$.
:::

::: attention Erreur fréquente
Écrire les nouveaux vecteurs en lignes : une matrice de passage se lit toujours par colonnes.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Nouvelles coordonnées",
        "partie": _P[2],
        "enonce": r"Dans $\mathbb{R}^2$, le vecteur $x = (4, 1)$ a pour coordonnées $(17, 6)$ dans la base $\mathcal{B}' = \big((3, 1), (5, 2)\big)$.",
        "reponse": False,
        "explication": r"""1. **Formule** : avec $P = \begin{pmatrix} 3 & 5 \\ 1 & 2 \end{pmatrix}$, on a $X = PX'$, donc $X' = P^{-1}X$ ; $ad - bc = 6 - 5 = 1$, d'où $P^{-1} = \begin{pmatrix} 2 & -5 \\ -1 & 3 \end{pmatrix}$.
2. **Calcul** : $X' = (8 - 5,\ -4 + 3)^\top = (3, -1)^\top$ ; contrôle : $3\,(3, 1) - (5, 2) = (4, 1)$ (figure).
3. **D'où vient $(17, 6)$** : c'est $PX = (12 + 5,\ 4 + 2)^\top$, le calcul fait dans le mauvais sens ; d'ailleurs $17\,(3, 1) + 6\,(5, 2) = (81, 29) \ne (4, 1)$.

::: resultat
Faux : les coordonnées de $x$ dans $\mathcal{B}'$ sont $(3, -1)$.
:::

::: attention Erreur fréquente
Multiplier par $P$ pour obtenir les nouvelles coordonnées : $P$ fait passer des **nouvelles** aux **anciennes** coordonnées.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Matrice dans une nouvelle base",
        "partie": _P[2],
        "enonce": r"L'endomorphisme $u$ de $\mathbb{R}^2$ a pour matrice $A = \begin{pmatrix} 17 & -45 \\ 6 & -16 \end{pmatrix}$ dans la base canonique. Dans la base $\mathcal{B}' = \big((3, 1), (5, 2)\big)$, sa matrice $A' = P^{-1}AP$ est diagonale. Que vaut son coefficient $a'_{1,1}$ ?",
        "nature": "nombre",
        "reponses": ["2"],
        "acceptees": ["2"],
        "refusees": ["-1", "17", "1"],
        "tolerance": 0,
        "placeholder": "valeur de a'₁,₁",
        "explication": r"""1. **Lecture par colonnes** : la colonne $1$ de $A'$ contient les coordonnées de $u(3, 1)$ dans $\mathcal{B}'$.
2. **Calcul** : $A\,(3, 1)^\top = (51 - 45,\ 18 - 16)^\top = (6, 2)^\top = 2\,(3, 1)^\top$, donc $a'_{1,1} = 2$ ; de même $A\,(5, 2)^\top = (-5, -2)^\top$, d'où $a'_{2,2} = -1$ (figure).
3. **Contrôle** : $A' = \operatorname{diag}(2, -1)$ a pour trace $1$, comme $A$ : $17 - 16 = 1$.

::: resultat
$a'_{1,1} = 2$, et $A' = \operatorname{diag}(2, -1)$.
:::

::: attention Erreur fréquente
Se lancer dans le produit $P^{-1}AP$ en entier : il suffit de calculer $u(3, 1)$ et de l'écrire dans $\mathcal{B}'$, ce qui évite les erreurs de calcul.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Matrice d'une projection",
        "partie": _P[2],
        "enonce": r"On note $u$ la projection de $\mathbb{R}^2$ sur $\operatorname{Vect}\big((3, 2)\big)$ parallèlement à $\operatorname{Vect}\big((4, 3)\big)$. Remettre dans l'ordre les étapes qui donnent sa matrice $A$ dans la base canonique.",
        "etapes": [
            r"Choisir la base adaptée $\mathcal{B}' = \big((3, 2), (4, 3)\big)$, où $\operatorname{Mat}_{\mathcal{B}'}(u) = \operatorname{diag}(1, 0).$",
            r"Former $P = \begin{pmatrix} 3 & 4 \\ 2 & 3 \end{pmatrix}$ et $P^{-1} = \begin{pmatrix} 3 & -4 \\ -2 & 3 \end{pmatrix}.$",
            r"Calculer $A = P\operatorname{diag}(1, 0)\,P^{-1} = \begin{pmatrix} 9 & -12 \\ 6 & -8 \end{pmatrix}.$",
            r"Vérifier : $A\,(3, 2)^\top = (3, 2)^\top$ et $A\,(4, 3)^\top = 0.$",
        ],
        "explication": r"""1. **Base adaptée** : $u(3, 2) = (3, 2)$ et $u(4, 3) = 0$, donc la matrice de $u$ dans $\mathcal{B}' = \big((3, 2), (4, 3)\big)$ est $\operatorname{diag}(1, 0)$.
2. **Formule** : $A' = P^{-1}AP$ donne $A = PA'P^{-1}$ ; ici $ad - bc = 9 - 8 = 1$, d'où $P^{-1} = \begin{pmatrix} 3 & -4 \\ -2 & 3 \end{pmatrix}$.
3. **Calcul et contrôle** : $P\operatorname{diag}(1, 0) = \begin{pmatrix} 3 & 0 \\ 2 & 0 \end{pmatrix}$, puis $A = \begin{pmatrix} 9 & -12 \\ 6 & -8 \end{pmatrix}$ ; on vérifie $A\,(3, 2)^\top = (27 - 24,\ 18 - 16)^\top = (3, 2)^\top$ et $A\,(4, 3)^\top = 0$ (figure).

::: resultat
Base adaptée, matrices $P$ et $P^{-1}$, calcul de $A$, vérification : $A = \begin{pmatrix} 9 & -12 \\ 6 & -8 \end{pmatrix}$.
:::

::: attention Erreur fréquente
Écrire $A = P^{-1}\operatorname{diag}(1, 0)\,P$ : on obtient $\begin{pmatrix} 9 & 12 \\ -6 & -8 \end{pmatrix}$, qui n'annule pas $(4, 3)$ ; la vérification finale détecte l'erreur.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Formules de changement de base",
        "partie": _P[2],
        "enonce": r"Soient $\mathcal{B}$ et $\mathcal{B}'$ deux bases de $E$, de dimension $n$, $P = P_{\mathcal{B} \to \mathcal{B}'}$, $u \in \mathcal{L}(E)$, $A = \operatorname{Mat}_{\mathcal{B}}(u)$ et $A' = \operatorname{Mat}_{\mathcal{B}'}(u)$. Cocher les affirmations vraies.",
        "choix": [
            r"$P_{\mathcal{B}' \to \mathcal{B}} = P^{-1}$.",
            r"$A' = PAP^{-1}$.",
            r"$\operatorname{rg} A' = \operatorname{rg} A$.",
            r"Toute matrice inversible de $\mathcal{M}_n(\mathbb{K})$ est la matrice de passage de $\mathcal{B}$ à une base de $E$.",
            r"$P = \operatorname{Mat}_{\mathcal{B},\mathcal{B}'}(\mathrm{id}_E)$.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Matrice de l'identité** : $P = \operatorname{Mat}_{\mathcal{B}',\mathcal{B}}(\mathrm{id}_E)$, de la **nouvelle** base vers l'**ancienne**, et non $\operatorname{Mat}_{\mathcal{B},\mathcal{B}'}(\mathrm{id}_E)$, qui est son inverse $P_{\mathcal{B}' \to \mathcal{B}}$.
2. **Formule** : on remonte aux anciennes coordonnées avec $P$, on applique $A$, on redescend avec $P^{-1}$ : $A' = P^{-1}AP$ (figure) ; multiplier par des matrices inversibles ne change pas le rang, donc $\operatorname{rg} A' = \operatorname{rg} A$.
3. **Matrices inversibles** : les colonnes d'une matrice inversible forment une base de $\mathcal{M}_{n,1}(\mathbb{K})$ ; les vecteurs de $E$ qui ont ces coordonnées dans $\mathcal{B}$ forment une base $\mathcal{B}''$, et cette matrice est $P_{\mathcal{B} \to \mathcal{B}''}$.

::: resultat
Justes : $P_{\mathcal{B}' \to \mathcal{B}} = P^{-1}$ ; $\operatorname{rg} A' = \operatorname{rg} A$ ; toute matrice inversible est une matrice de passage depuis $\mathcal{B}$.
:::

::: attention Erreur fréquente
Écrire $A' = PAP^{-1}$ : on retrouve le bon ordre en suivant les coordonnées d'un vecteur de droite à gauche, en partant de $X'$.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : matrices équivalentes, semblables, trace
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Trace d'un projecteur",
        "partie": _P[4],
        "enonce": r"Soit $p$ un projecteur de $\mathbb{R}^5$ dont l'image est de dimension $3$. Que vaut $\operatorname{tr} p$ ?",
        "choix": [r"$3$", r"$2$", r"$5$", r"$1$"],
        "bonne": 0,
        "explication": r"""1. **Base adaptée** : $\mathbb{R}^5 = \operatorname{Im} p \oplus \operatorname{Ker} p$ ; dans une base formée d'une base de l'image puis d'une base du noyau, la matrice de $p$ est $\operatorname{diag}(1, 1, 1, 0, 0)$ (figure).
2. **Trace** : la trace d'un endomorphisme ne dépend pas de la base choisie : $\operatorname{tr} p = 1 + 1 + 1 + 0 + 0 = 3$.
3. **Règle générale** : la trace d'un projecteur est égale à son rang.

::: resultat
$\operatorname{tr} p = 3$.
:::

::: attention Erreur fréquente
Répondre $\dim \operatorname{Ker} p = 2$ ou $\dim \mathbb{R}^5 = 5$ : seuls les vecteurs de l'image donnent des $1$ sur la diagonale.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Matrices équivalentes",
        "partie": _P[3],
        "enonce": r"Les matrices $A = \begin{pmatrix} 1 & 2 & 3 \\ 2 & 4 & 6 \end{pmatrix}$ et $B = \begin{pmatrix} 0 & 0 & 0 \\ 0 & 0 & 5 \end{pmatrix}$ de $\mathcal{M}_{2,3}(\mathbb{R})$ sont équivalentes.",
        "reponse": True,
        "explication": r"""1. **Critère** : deux matrices de même taille sont équivalentes si et seulement si elles ont le même rang.
2. **Les rangs** : dans $A$, on a $L_2 = 2L_1$ et $A \ne 0$ : $\operatorname{rg} A = 1$ ; $B$ a une seule colonne non nulle : $\operatorname{rg} B = 1$ (figure).
3. **Conclure** : $A$ et $B$ sont toutes deux équivalentes à $J_1$, donc équivalentes entre elles.

::: resultat
Vrai : $A$ et $B$ sont de rang $1$, donc équivalentes.
:::

::: attention Erreur fréquente
Comparer les coefficients des deux matrices : l'équivalence ne retient que la taille et le rang.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Trace d'un endomorphisme",
        "partie": _P[4],
        "enonce": r"On note $u$ l'endomorphisme de $\mathbb{R}_2[X]$ défini par $u(P) = (X + 1)P'$. Que vaut $\operatorname{tr} u$ ?",
        "nature": "nombre",
        "reponses": ["3"],
        "acceptees": ["3"],
        "refusees": ["0", "2", "4"],
        "tolerance": 0,
        "placeholder": "valeur de la trace",
        "explication": r"""1. **Images de la base $(1, X, X^2)$** : $u(1) = 0$, $u(X) = 1 + X$ et $u(X^2) = 2X(X + 1) = 2X + 2X^2$.
2. **Matrice** : $\begin{pmatrix} 0 & 1 & 0 \\ 0 & 1 & 2 \\ 0 & 0 & 2 \end{pmatrix}$, de coefficients diagonaux $0$, $1$ et $2$ (figure).
3. **Trace** : $\operatorname{tr} u = 0 + 1 + 2 = 3$, quelle que soit la base utilisée.

::: resultat
$\operatorname{tr} u = 3$.
:::

::: attention Erreur fréquente
Répondre $0$ comme pour la dérivation $P \mapsto P'$ : le facteur $X$ de $(X + 1)P'$ envoie $X^k$ sur $kX^k + \cdots$ et remplit la diagonale.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Rang par opérations élémentaires",
        "partie": _P[3],
        "enonce": r"Pour $a \in \mathbb{R}$, on pose $M_a = \begin{pmatrix} 1 & 2 & 1 \\ 2 & 5 & 3 \\ 1 & 3 & a \end{pmatrix}$. Remettre dans l'ordre les étapes du calcul de son rang.",
        "etapes": [
            r"Faire $L_2 \leftarrow L_2 - 2L_1$ et $L_3 \leftarrow L_3 - L_1$ : lignes $(0, 1, 1)$ et $(0, 1, a - 1).$",
            r"Faire $L_3 \leftarrow L_3 - L_2$ : on obtient la ligne $(0, 0, a - 2).$",
            r"Lire les pivots de la matrice échelonnée : $1$, $1$ et $a - 2.$",
            r"Conclure : $\operatorname{rg} M_a = 3$ si $a \ne 2$, et $\operatorname{rg} M_2 = 2.$",
        ],
        "explication": r"""1. **Opérations élémentaires** : chacune revient à multiplier à gauche par une matrice inversible ; la matrice obtenue est équivalente à $M_a$ et a le même rang.
2. **Échelonner** : $L_2 - 2L_1 = (0, 1, 1)$ et $L_3 - L_1 = (0, 1, a - 1)$, puis $L_3 - L_2 = (0, 0, a - 2)$ (figure).
3. **Lire** : si $a \ne 2$, trois pivots non nuls, $\operatorname{rg} M_a = 3$ ; si $a = 2$, la ligne $(0, 0, 0)$ disparaît, et $\operatorname{rg} M_2 = 2$.

::: resultat
Opérations sur $L_2$ et $L_3$, puis sur $L_3$, lecture des pivots, conclusion : $\operatorname{rg} M_a = 3$ si $a \ne 2$, $\operatorname{rg} M_2 = 2$.
:::

::: attention Erreur fréquente
Diviser par $a - 2$ sans distinguer le cas $a = 2$ : c'est précisément la valeur où le rang chute.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Matrices semblables",
        "partie": _P[4],
        "enonce": r"Soient $A, B \in \mathcal{M}_n(\mathbb{R})$. Cocher les affirmations vraies.",
        "choix": [
            r"Deux matrices de même trace et de même rang sont semblables.",
            r"Deux matrices semblables ont la même trace et le même rang.",
            r"$\operatorname{tr}(AB) = \operatorname{tr} A \times \operatorname{tr} B$.",
            r"$\operatorname{tr}(AB) = \operatorname{tr}(BA)$.",
            r"Une matrice semblable à $\lambda I_n$ est égale à $\lambda I_n$.",
        ],
        "bonnes": [1, 3, 4],
        "explication": r"""1. **Invariants** : si $B = P^{-1}AP$, le rang ne change pas (facteurs inversibles) et $\operatorname{tr} B = \operatorname{tr}\big((AP)P^{-1}\big) = \operatorname{tr} A$, grâce à $\operatorname{tr}(MN) = \operatorname{tr}(NM)$.
2. **La réciproque est fausse** : $P^{-1}(\lambda I_n)P = \lambda I_n$, donc seule $\lambda I_n$ est semblable à $\lambda I_n$ ; ainsi $T = \begin{pmatrix} 3 & 1 \\ 0 & 3 \end{pmatrix}$ a la trace $6$ et le rang $2$ de $3I_2$, sans lui être semblable (figure).
3. **Produit** : pour $A = B = I_2$, $\operatorname{tr}(AB) = 2$, alors que $\operatorname{tr} A \times \operatorname{tr} B = 4$.

::: resultat
Justes : deux matrices semblables ont la même trace et le même rang ; $\operatorname{tr}(AB) = \operatorname{tr}(BA)$ ; une matrice semblable à $\lambda I_n$ est égale à $\lambda I_n$.
:::

::: attention Erreur fréquente
Utiliser la trace et le rang pour prouver que deux matrices sont semblables : ces invariants servent seulement à prouver qu'elles ne le sont pas.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Matrice d'une application linéaire, noyau et rang",
        "intro": "Matrice dans des bases, matrice d'une composée, noyau, rang, inversibilité et isomorphismes.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Changements de bases",
        "intro": "Matrices de passage, nouvelles coordonnées d'un vecteur, nouvelle matrice d'un endomorphisme, base adaptée à une projection.",
        "duree": 8,
        "parties": _P[2:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Matrices équivalentes, semblables et trace",
        "intro": "Rang et matrices équivalentes, opérations élémentaires, matrices semblables, trace d'un endomorphisme et d'un projecteur.",
        "duree": 8,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
