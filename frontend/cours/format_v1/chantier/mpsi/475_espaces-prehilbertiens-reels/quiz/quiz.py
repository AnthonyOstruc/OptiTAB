# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Espaces préhilbertiens réels » (MPSI, notion 475).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (courbe φ(x, x) = 1, parallélogramme et diagonales, intégrales sur [0 ; 3], vérifications
de Cauchy-Schwarz ; vecteurs orthogonaux à deux vecteurs, matrice de Gram, coordonnées en base orthonormée,
Gram-Schmidt dans le plan de v₁ et v₂, triangle 3-4-5 ; distance à un plan et projeté sur une droite en coupe,
projeté sur un plan, distance minimale ; épreuve : produit scalaire pondéré de R³).
Vérifications : verif_quiz.py (calculs exacts avec sympy : produits scalaires, projetés, distances, Gram-Schmidt,
inégalités testées et réfutées par contre-exemple).
Parties = sections I à V du cours (cours_476.txt) ; quiz _P[0:2], _P[2:4], _P[4:5].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Consigne du 04/12 : les choix sont mélangés à l'affichage, aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_475", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 475,
    "titre": "Espaces préhilbertiens réels",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : produit scalaire et norme
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Reconnaître un produit scalaire",
        "partie": _P[0],
        "enonce": r"Pour $x = (x_1, x_2)$ et $y = (y_1, y_2)$ dans $\mathbb{R}^2$, laquelle de ces expressions définit un produit scalaire sur $\mathbb{R}^2$ ?",
        "choix": [
            r"$x_1y_1 - x_1y_2 - x_2y_1 + 4x_2y_2$",
            r"$x_1y_1 - x_2y_2$",
            r"$x_1y_2 + x_2y_1$",
            r"$x_1y_1 + 3x_1y_2 + x_2y_2$",
        ],
        "bonne": 0,
        "explication": r"""1. **Les propriétés à vérifier** : ces quatre expressions sont bilinéaires ; il reste la symétrie et le caractère défini positif de $\varphi(x, x)$.
2. **Les candidates écartées** : $x_1y_1 + 3x_1y_2 + x_2y_2$ n'est pas symétrique ($\varphi(e_1, e_2) = 3$, mais $\varphi(e_2, e_1) = 0$) ; $x_1y_1 - x_2y_2$ vaut $-1$ pour $x = y = (0, 1)$ ; $x_1y_2 + x_2y_1$ vaut $2x_1x_2 = -2$ pour $x = y = (1, -1)$.
3. **La bonne** : elle est symétrique et $\varphi(x, x) = x_1^2 - 2x_1x_2 + 4x_2^2 = (x_1 - x_2)^2 + 3x_2^2$, positif, nul seulement si $x_2 = 0$ et $x_1 = x_2$, c'est-à-dire $x = 0$ (figure).

::: resultat
$x_1y_1 - x_1y_2 - x_2y_1 + 4x_2y_2$ définit un produit scalaire sur $\mathbb{R}^2$.
:::

::: attention Erreur fréquente
Conclure à la positivité en testant quelques vecteurs : il faut une écriture de $\varphi(x, x)$ valable pour tout $x$, comme une somme de carrés.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Développer une norme",
        "partie": _P[1],
        "enonce": r"Dans un espace préhilbertien réel, si $\|x\| = 3$, $\|y\| = 4$ et $\langle x, y \rangle = 2$, alors $\|x + y\|^2 = 29$.",
        "reponse": True,
        "explication": r"""1. **Développer** : par bilinéarité et symétrie, $\|x + y\|^2 = \|x\|^2 + 2\langle x, y \rangle + \|y\|^2$.
2. **Remplacer** : $9 + 2 \times 2 + 16 = 29$ (figure).
3. **Interpréter** : $\cos\theta = \dfrac{\langle x, y \rangle}{\|x\|\,\|y\|} = \dfrac{1}{6}$ ; l'angle est un peu inférieur à un angle droit, et la diagonale $\sqrt{29} \approx 5{,}4$ dépasse un peu $\sqrt{9 + 16} = 5$.

::: resultat
Vrai : $\|x + y\|^2 = 29$.
:::

::: attention Erreur fréquente
Oublier le double produit : $\|x + y\|^2 = \|x\|^2 + \|y\|^2$ n'est vrai que si $x \perp y$ ; ou n'ajouter $\langle x, y \rangle$ qu'une fois.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Identité de polarisation",
        "partie": _P[1],
        "enonce": r"Dans un espace préhilbertien réel, deux vecteurs $x$ et $y$ vérifient $\|x + y\| = 7$ et $\|x - y\| = 5$. Calculer $\langle x, y \rangle$.",
        "nature": "nombre",
        "reponses": ["6"],
        "acceptees": ["6"],
        "refusees": ["24", "12", "2"],
        "tolerance": 0,
        "placeholder": "valeur",
        "explication": r"""1. **Développer les deux carrés** : $\|x + y\|^2 = \|x\|^2 + 2\langle x, y \rangle + \|y\|^2$ et $\|x - y\|^2 = \|x\|^2 - 2\langle x, y \rangle + \|y\|^2$.
2. **Soustraire (polarisation)** : $\|x + y\|^2 - \|x - y\|^2 = 4\langle x, y \rangle$ (figure).
3. **Calcul** : $\langle x, y \rangle = \dfrac{49 - 25}{4} = 6$.

::: resultat
$\langle x, y \rangle = 6$.
:::

::: attention Erreur fréquente
Oublier le facteur $4$ ($24$) ou ne diviser que par $2$ ($12$) : la différence des deux carrés contient quatre fois $\langle x, y \rangle$.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Un produit scalaire intégral",
        "partie": _P[0],
        "enonce": r"On munit $\mathbb{R}[X]$ du produit scalaire $\langle P, Q \rangle = \displaystyle\int_0^3 P(t)\,Q(t)\,\mathrm{d}t$. Associer chaque quantité à sa valeur.",
        "gauche": [r"$\|1\|^2$", r"$\langle 1, X \rangle$", r"$\|X\|^2$", r"$\langle X, X^2 \rangle$"],
        "droite": [r"$3$", r"$\dfrac{9}{2}$", r"$9$", r"$\dfrac{81}{4}$"],
        "explication": r"""1. **Définition** : chaque quantité est l'intégrale sur $[0\,;3]$ d'un produit de deux polynômes ; $\|1\|^2 = \int_0^3 1\,\mathrm{d}t = 3$.
2. **Primitives** : $\langle 1, X \rangle = \int_0^3 t\,\mathrm{d}t = \dfrac{9}{2}$ et $\|X\|^2 = \int_0^3 t^2\,\mathrm{d}t = \dfrac{27}{3} = 9$ (figure).
3. **Degré trois** : $\langle X, X^2 \rangle = \int_0^3 t^3\,\mathrm{d}t = \dfrac{81}{4}$.

::: resultat
$\|1\|^2 = 3$ ; $\langle 1, X \rangle = \dfrac{9}{2}$ ; $\|X\|^2 = 9$ ; $\langle X, X^2 \rangle = \dfrac{81}{4}$.
:::

::: attention Erreur fréquente
Calculer $\langle 1, X \rangle$ comme $\int_0^3 1 \times \int_0^3 t$ : l'intégrale d'un produit n'est pas le produit des intégrales.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Cauchy-Schwarz et inégalité triangulaire",
        "partie": _P[1],
        "enonce": r"Soit $E$ un espace préhilbertien réel. Cocher les affirmations vraies.",
        "choix": [
            r"Pour tous réels $a$, $b$, $c$ : $(a + 4b + 8c)^2 \le 81\left(a^2 + b^2 + c^2\right)$.",
            r"Pour toute fonction $f$ continue sur $[0\,;1]$ : $\left(\displaystyle\int_0^1 t\,f(t)\,\mathrm{d}t\right)^2 \le \dfrac{1}{3}\displaystyle\int_0^1 f(t)^2\,\mathrm{d}t$.",
            r"Si $\|x + y\| = \|x\| + \|y\|$, alors $x = y$.",
            r"Si $|\langle x, y \rangle| = \|x\|\,\|y\|$, alors $x$ et $y$ sont colinéaires.",
            r"Pour tous $x$, $y$ de $E$ : $\|x + y\|^2 = \|x\|^2 + \|y\|^2$.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Cauchy-Schwarz dans deux espaces** : $a + 4b + 8c = \langle (a, b, c), (1, 4, 8) \rangle$ avec $\|(1, 4, 8)\|^2 = 1 + 16 + 64 = 81$ ; $\int_0^1 t\,f(t)\,\mathrm{d}t = \langle f, t \mapsto t \rangle$ avec $\int_0^1 t^2\,\mathrm{d}t = \dfrac{1}{3}$ (figure).
2. **Cas d'égalité** : $|\langle x, y \rangle| = \|x\|\,\|y\|$ si et seulement si $x$ et $y$ sont colinéaires ; $\|x + y\| = \|x\| + \|y\|$ si et seulement si l'un est un multiple positif de l'autre, par exemple $x = 2y$, sans que $x = y$.
3. **Pythagore** : $\|x + y\|^2 = \|x\|^2 + \|y\|^2$ équivaut à $\langle x, y \rangle = 0$ ; pour $x = y \ne 0$, on trouve $4\|x\|^2 \ne 2\|x\|^2$.

::: resultat
Justes : les deux inégalités de Cauchy-Schwarz et la colinéarité dans le cas d'égalité.
:::

::: attention Erreur fréquente
Confondre les deux cas d'égalité : Cauchy-Schwarz demande la colinéarité, l'inégalité triangulaire la colinéarité **de même sens**, et aucune des deux n'impose $x = y$.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : orthogonalité et bases orthonormées
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Vecteur orthogonal à deux vecteurs",
        "partie": _P[2],
        "enonce": r"Dans $\mathbb{R}^3$ muni du produit scalaire canonique, quel vecteur est orthogonal à la fois à $(2, -1, 3)$ et à $(0, 1, 1)$ ?",
        "choix": [r"$(2, 1, -1)$", r"$(1, 2, 0)$", r"$(1, 1, -1)$", r"$(1, 0, 1)$"],
        "bonne": 0,
        "explication": r"""1. **Deux conditions** : $w = (a, b, c)$ doit vérifier $2a - b + 3c = 0$ et $b + c = 0$.
2. **Tester** : $(2, 1, -1)$ donne $4 - 1 - 3 = 0$ et $1 - 1 = 0$ (figure) ; $(1, 2, 0)$ n'est orthogonal qu'à $(2, -1, 3)$, $(1, 1, -1)$ qu'à $(0, 1, 1)$, et $(1, 0, 1)$ à aucun des deux.
3. **Toutes les solutions** : $c = -b$, puis $2a = b - 3c = 4b$ : les solutions forment la droite $\operatorname{Vect}\big((2, 1, -1)\big)$, orthogonale au plan engendré par les deux vecteurs.

::: resultat
$(2, 1, -1)$ est orthogonal aux deux vecteurs.
:::

::: attention Erreur fréquente
Ne tester qu'un des deux produits scalaires : $(1, 2, 0)$ est orthogonal à $(2, -1, 3)$, mais pas à $(0, 1, 1)$.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Famille orthonormée",
        "partie": _P[2],
        "enonce": r"Dans $\mathbb{R}^3$ muni du produit scalaire canonique, la famille $\big((2, 2, 1), (2, -1, -2), (1, -2, 2)\big)$ est une base orthonormée.",
        "reponse": False,
        "explication": r"""1. **Orthogonalité** : $4 - 2 - 2 = 0$, $2 - 4 + 2 = 0$ et $2 + 2 - 4 = 0$ : les trois produits scalaires deux à deux sont nuls (figure).
2. **Normes** : chacun des trois vecteurs a pour norme $\sqrt{4 + 4 + 1} = 3$, et non $1$.
3. **Conclure** : la famille est une base orthogonale, pas orthonormée ; en divisant chaque vecteur par $3$, on obtient une base orthonormée.

::: resultat
Faux : la famille est orthogonale, mais ses vecteurs sont de norme $3$.
:::

::: attention Erreur fréquente
Ne vérifier que les produits scalaires deux à deux : « orthonormée » exige aussi des vecteurs de norme $1$.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Calculer en base orthonormée",
        "partie": _P[3],
        "enonce": r"Dans une base orthonormée $(e_1, e_2, e_3)$ d'un espace euclidien, $x = 2e_1 - e_2 + 2e_3$ et $y = e_1 + 4e_2 - e_3$. Calculer $\langle x, y \rangle$.",
        "nature": "nombre",
        "reponses": ["-4"],
        "acceptees": ["-4"],
        "refusees": ["4", "0", "9"],
        "tolerance": 0,
        "placeholder": "valeur",
        "explication": r"""1. **Base orthonormée** : $\langle e_i, e_j \rangle$ vaut $1$ si $i = j$ et $0$ sinon.
2. **Développer** : par bilinéarité, tous les termes croisés disparaissent et $\langle x, y \rangle = 2 \times 1 + (-1) \times 4 + 2 \times (-1)$ (figure).
3. **Calcul** : $2 - 4 - 2 = -4$.

::: resultat
$\langle x, y \rangle = -4$.
:::

::: attention Erreur fréquente
Utiliser cette formule dans une base qui n'est pas orthonormée : les termes croisés $\langle e_i, e_j \rangle$ ne disparaissent que si la base est orthonormée.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Procédé de Gram-Schmidt",
        "partie": _P[2],
        "enonce": r"Dans $\mathbb{R}^3$ muni du produit scalaire canonique, remettre dans l'ordre les étapes du procédé de Gram-Schmidt appliqué à $v_1 = (1, 0, 1)$ et $v_2 = (1, 2, 0)$.",
        "etapes": [
            r"Normaliser $v_1$ : $e_1 = \dfrac{1}{\sqrt{2}}(1, 0, 1).$",
            r"Calculer le produit scalaire $\langle v_2, e_1 \rangle = \dfrac{1}{\sqrt{2}}.$",
            r"Retirer la composante sur $e_1$ : $w_2 = v_2 - \dfrac{1}{\sqrt{2}}\,e_1 = \left(\dfrac{1}{2}, 2, -\dfrac{1}{2}\right).$",
            r"Normaliser $w_2$ : $e_2 = \dfrac{1}{3\sqrt{2}}(1, 4, -1).$",
        ],
        "explication": r"""1. **Le premier vecteur** : $e_1$ est $v_1$ divisé par sa norme $\sqrt{2}$.
2. **Le second** : on retire à $v_2$ sa composante $\langle v_2, e_1 \rangle e_1 = \dfrac{1}{2}(1, 0, 1)$ ; le reste $w_2 = \left(\dfrac{1}{2}, 2, -\dfrac{1}{2}\right)$ est orthogonal à $e_1$ (figure).
3. **Normaliser** : $\|w_2\|^2 = \dfrac{1}{4} + 4 + \dfrac{1}{4} = \dfrac{9}{2}$, donc $e_2 = \dfrac{w_2}{\|w_2\|} = \dfrac{1}{3\sqrt{2}}(1, 4, -1)$.

::: resultat
Normaliser $v_1$, calculer $\langle v_2, e_1 \rangle$, retirer la composante, normaliser : $e_1 = \dfrac{1}{\sqrt{2}}(1, 0, 1)$ et $e_2 = \dfrac{1}{3\sqrt{2}}(1, 4, -1)$.
:::

::: attention Erreur fréquente
Normaliser $v_2$ avant de retirer sa composante sur $e_1$ : après la soustraction, le vecteur obtenu ne serait plus de norme $1$.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Bases orthonormées",
        "partie": _P[3],
        "enonce": r"Soit $E$ un espace euclidien de dimension $n$. Cocher les affirmations vraies.",
        "choix": [
            r"Dans une base orthonormée, $\langle x, y \rangle = \displaystyle\sum_{i=1}^{n} x_i y_i$, où les $x_i$ et les $y_i$ sont les coordonnées de $x$ et de $y$.",
            r"Dans toute base de $E$, $\langle x, y \rangle = \displaystyle\sum_{i=1}^{n} x_i y_i$.",
            r"Si $(e_1, e_2)$ est une base orthonormée d'un plan et si $x = 3e_1 - 4e_2$, alors $\|x\| = 5$.",
            r"Une famille orthonormée de $n$ vecteurs de $E$ est une base de $E$.",
            r"Toute famille orthogonale de vecteurs de $E$ est libre.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Coordonnées en base orthonormée** : par bilinéarité, $\langle x, y \rangle = \sum_{i,j} x_i y_j \langle e_i, e_j \rangle$, qui se réduit à $\sum x_i y_i$ quand $\langle e_i, e_j \rangle$ vaut $1$ si $i = j$ et $0$ sinon ; pour $x = 3e_1 - 4e_2$, $\|x\|^2 = 9 + 16 = 25$ (figure).
2. **Familles orthonormées** : une famille orthogonale de vecteurs **non nuls** est libre ; $n$ vecteurs orthonormés forment une famille libre de $n$ vecteurs en dimension $n$, donc une base.
3. **Les fausses** : dans la base $\big((1, 0), (2, 1)\big)$ de $\mathbb{R}^2$ canonique, le vecteur $(2, 1)$ a pour coordonnées $(0, 1)$, et la formule donnerait $\|(2, 1)\|^2 = 1$ au lieu de $5$ ; la famille $\big((1, 0), (0, 0)\big)$ est orthogonale mais liée.

::: resultat
Justes : la formule $\sum x_i y_i$ en base orthonormée, $\|3e_1 - 4e_2\| = 5$, et $n$ vecteurs orthonormés forment une base.
:::

::: attention Erreur fréquente
Oublier « non nuls » : le vecteur nul est orthogonal à tout vecteur, et une famille qui le contient est orthogonale sans être libre.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : projection orthogonale et distance
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Distance à un plan",
        "partie": _P[4],
        "enonce": r"Dans $\mathbb{R}^3$ muni du produit scalaire canonique, quelle est la distance du vecteur $a = (4, 1, -1)$ au plan $P$ d'équation $x + 2y - 2z = 0$ ?",
        "choix": [r"$\dfrac{8}{3}$", r"$\dfrac{8}{9}$", r"$8$", r"$\dfrac{4}{3}$"],
        "bonne": 0,
        "explication": r"""1. **Vecteur normal** : les coefficients de l'équation donnent $n = (1, 2, -2)$, normal à $P$, de norme $\sqrt{1 + 4 + 4} = 3$.
2. **La formule** : $d(a, P) = \dfrac{|\langle a, n \rangle|}{\|n\|}$, avec $\langle a, n \rangle = 4 + 2 + 2 = 8$ (figure).
3. **Conclure** : $d(a, P) = \dfrac{8}{3}$.

::: resultat
$d(a, P) = \dfrac{8}{3}$.
:::

::: attention Erreur fréquente
Diviser par $\|n\|^2 = 9$ au lieu de $\|n\| = 3$ ($\dfrac{8}{9}$ est le coefficient du projeté sur $n$), ou se tromper de signe sur $-2 \times (-1)$ ($\dfrac{4}{3}$).
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Projeté sur une droite",
        "partie": _P[4],
        "enonce": r"Dans $\mathbb{R}^3$ muni du produit scalaire canonique, le projeté orthogonal de $a = (3, 0, 3)$ sur la droite $D = \operatorname{Vect}(u)$, avec $u = (2, 1, 2)$, est $4u = (8, 4, 8)$.",
        "reponse": False,
        "explication": r"""1. **La formule** : $p_D(a) = \dfrac{\langle a, u \rangle}{\|u\|^2}\,u$.
2. **Les nombres** : $\langle a, u \rangle = 6 + 0 + 6 = 12$ et $\|u\|^2 = 9$, donc $p_D(a) = \dfrac{4}{3}\,u = \left(\dfrac{8}{3}, \dfrac{4}{3}, \dfrac{8}{3}\right)$ (figure).
3. **Contrôle** : $a - p_D(a) = \left(\dfrac{1}{3}, -\dfrac{4}{3}, \dfrac{1}{3}\right)$ est orthogonal à $u$ ($\dfrac{2}{3} - \dfrac{4}{3} + \dfrac{2}{3} = 0$) ; avec $4u$, $a - 4u = (-5, -4, -5)$ ne l'est pas.

::: resultat
Faux : le projeté orthogonal est $\dfrac{4}{3}\,u$.
:::

::: attention Erreur fréquente
Diviser $\langle a, u \rangle$ par $\|u\| = 3$ au lieu de $\|u\|^2 = 9$ : $\dfrac{\langle a, u \rangle}{\|u\|} = 4$ est la **longueur** du projeté, pas son coefficient sur $u$.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Distance à un plan engendré",
        "partie": _P[4],
        "enonce": r"Dans $\mathbb{R}^3$ muni du produit scalaire canonique, on note $F = \operatorname{Vect}\big((1, 0, -1), (0, 1, 0)\big)$ et $a = (5, -2, 1)$. Calculer $d(a, F)^2$.",
        "nature": "nombre",
        "reponses": ["18"],
        "acceptees": ["18"],
        "refusees": ["30", "12", "3"],
        "tolerance": 0,
        "placeholder": "valeur",
        "explication": r"""1. **Une base orthogonale de $F$** : $f_1 = (1, 0, -1)$ et $f_2 = (0, 1, 0)$ sont orthogonaux, avec $\|f_1\|^2 = 2$ et $\|f_2\|^2 = 1$.
2. **Le projeté** : $p_F(a) = \dfrac{\langle a, f_1 \rangle}{\|f_1\|^2}\,f_1 + \dfrac{\langle a, f_2 \rangle}{\|f_2\|^2}\,f_2 = 2(1, 0, -1) - 2(0, 1, 0) = (2, -2, -2)$ (figure).
3. **La distance** : $a - p_F(a) = (3, 0, 3)$, donc $d(a, F)^2 = 9 + 0 + 9 = 18$ ; Pythagore le confirme : $\|a\|^2 = 30 = 12 + 18$.

::: resultat
$d(a, F)^2 = 18$, soit $d(a, F) = 3\sqrt{2}$.
:::

::: attention Erreur fréquente
Donner $\|p_F(a)\|^2 = 12$ : la distance se lit sur la composante orthogonale $a - p_F(a)$, pas sur le projeté.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Projeté sur un plan",
        "partie": _P[4],
        "enonce": r"Dans $\mathbb{R}^3$ muni du produit scalaire canonique, remettre dans l'ordre les étapes du calcul du projeté orthogonal de $a = (2, 3, 1)$ sur le plan $P$ d'équation $x + y - z = 0$.",
        "etapes": [
            r"Lire un vecteur normal au plan : $n = (1, 1, -1).$",
            r"Calculer $\langle a, n \rangle = 4$ et $\|n\|^2 = 3.$",
            r"Retirer la composante normale : $p_P(a) = a - \dfrac{4}{3}\,n = \left(\dfrac{2}{3}, \dfrac{5}{3}, \dfrac{7}{3}\right).$",
            r"Contrôler l'appartenance au plan : $\dfrac{2}{3} + \dfrac{5}{3} - \dfrac{7}{3} = 0.$",
        ],
        "explication": r"""1. **Le vecteur normal** : $P = \{n\}^\perp$, et le projeté de $a$ sur $P$ est $a$ privé de son projeté sur la droite $\operatorname{Vect}(n)$.
2. **La composante normale** : $\dfrac{\langle a, n \rangle}{\|n\|^2}\,n = \dfrac{4}{3}(1, 1, -1)$, d'où $p_P(a) = \left(\dfrac{2}{3}, \dfrac{5}{3}, \dfrac{7}{3}\right)$ (figure).
3. **Le contrôle** : le résultat vérifie l'équation du plan, et $a - p_P(a) = \dfrac{4}{3}\,n$ est bien normal à $P$.

::: resultat
Vecteur normal, produit scalaire et norme, soustraction, contrôle : $p_P(a) = \left(\dfrac{2}{3}, \dfrac{5}{3}, \dfrac{7}{3}\right)$.
:::

::: attention Erreur fréquente
Donner le projeté sur la droite $\operatorname{Vect}(n)$, $\dfrac{4}{3}\,n$, au lieu du projeté sur le plan : cette composante doit être **retirée** de $a$.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Propriétés de la projection orthogonale",
        "partie": _P[4],
        "enonce": r"Soient $F$ un sous-espace de dimension finie d'un espace préhilbertien réel $E$ et $p$ la projection orthogonale sur $F$. Cocher les affirmations vraies.",
        "choix": [
            r"$p \circ p = p$",
            r"Pour tout $x$ de $E$, $\|p(x)\| = \|x\|$.",
            r"Le noyau de $p$ est $F^\perp$.",
            r"Si $F \subset G$, avec $G$ de dimension finie, alors $p_F \circ p_G = p_G$.",
            r"Pour tout $x$ de $E$ et tout $y$ de $F$, $\|x - p(x)\| \le \|x - y\|$.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Projecteur** : $p(x) \in F$ et $p$ fixe les vecteurs de $F$, donc $p \circ p = p$ ; $p(x) = 0$ équivaut à $x \in F^\perp$, d'où $\operatorname{Ker} p = F^\perp$.
2. **Distance minimale** : pour $y \in F$, $x - y = \big(x - p(x)\big) + \big(p(x) - y\big)$, avec $x - p(x) \in F^\perp$ et $p(x) - y \in F$ ; par Pythagore, $\|x - y\|^2 = \|x - p(x)\|^2 + \|p(x) - y\|^2 \ge \|x - p(x)\|^2$ (figure).
3. **Les fausses** : $\|p(x)\| \le \|x\|$, avec égalité seulement si $x \in F$ ; si $F \subset G$, alors $p_F \circ p_G = p_F$ (projeter d'abord sur le plus grand sous-espace ne change rien), et non $p_G$.

::: resultat
Justes : $p \circ p = p$, $\operatorname{Ker} p = F^\perp$ et la propriété de distance minimale.
:::

::: attention Erreur fréquente
Croire qu'une projection orthogonale conserve la norme : elle la diminue, car $\|p(x)\|^2 = \|x\|^2 - \|x - p(x)\|^2$.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Produit scalaire et norme",
        "intro": "Reconnaître un produit scalaire, produit scalaire intégral, développement d'une norme, identité de polarisation, inégalité de Cauchy-Schwarz et cas d'égalité.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Orthogonalité et bases orthonormées",
        "intro": "Vecteurs orthogonaux, familles orthonormées, procédé de Gram-Schmidt, calculs dans une base orthonormée.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Projection orthogonale et distance",
        "intro": "Distance à un plan, projeté sur une droite, sur un plan et sur un sous-espace engendré, propriétés de la projection orthogonale.",
        "duree": 8,
        "parties": _P[4:5],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
