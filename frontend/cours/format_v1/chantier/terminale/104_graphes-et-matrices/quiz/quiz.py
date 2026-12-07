# -*- coding: utf-8 -*-
"""Quiz du chapitre « Graphes et matrices » (maths expertes, notion 104).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py (calcul matriciel exact sympy, chemins énumérés).
Parties = sections du cours (cours_112.txt) ; autres données que le cours et les exercices.
"""

_CHAPITRE = {
    "notion": 104,
    "titre": "Graphes et matrices",
    "parties": [
        "Matrices et opérations",
        "Inverse et systèmes linéaires",
        "Puissances et suites de matrices",
        "Transformations du plan",
        "Graphes",
        "Matrice d'adjacence et chemins",
    ],
}
_P = _CHAPITRE["parties"]


def _m(*lignes):
    """Matrice LaTeX : _m((1, 2), (3, 4)) -> \\begin{pmatrix} 1 & 2 \\\\ 3 & 4 \\end{pmatrix}."""
    return r"\begin{pmatrix} " + r" \\ ".join(" & ".join(str(c) for c in l) for l in lignes) + r" \end{pmatrix}"


_LISTE = [
    # ================================================================ quiz 1 : opérations, inverse, systèmes
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Taille d'un produit",
        "partie": "Matrices et opérations",
        "enonce": r"$A$ est une matrice de taille $3 \times 2$ et $B$ une matrice de taille $2 \times 4$. Le produit $AB$ :",
        "choix": [r"existe et est de taille $3 \times 4$", r"existe et est de taille $2 \times 2$",
                  r"existe et est de taille $4 \times 3$", r"n'existe pas"],
        "bonne": 0,
        "explication": r"""$AB$ existe car le nombre de **colonnes** de $A$ ($2$) est égal au nombre de **lignes** de $B$ ($2$). Il a autant de lignes que $A$ et autant de colonnes que $B$.

::: resultat
$AB$ est de taille $3 \times 4$.
:::

::: attention Erreur fréquente
Garder les tailles « intérieures » ($2 \times 2$) : ce sont celles qui doivent être égales, elles disparaissent du résultat.
:::""",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Commutativité",
        "partie": "Matrices et opérations",
        "enonce": r"Pour toutes matrices carrées $A$ et $B$ d'ordre $2$, $AB = BA$.",
        "reponse": False,
        "explication": r"""Le produit de matrices n'est pas commutatif. Par exemple, avec $A = """ + _m((0, 1), (0, 0)) + r"""$ et $B = """ + _m((0, 0), (1, 0)) + r"""$ : $AB = """ + _m((1, 0), (0, 0)) + r"""$ mais $BA = """ + _m((0, 0), (0, 1)) + r"""$.

::: resultat
Faux : en général, $AB \neq BA$.
:::""",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Un coefficient du produit",
        "partie": "Matrices et opérations",
        "enonce": r"$A = " + _m((2, -1), (3, 4)) + r"$ et $B = " + _m((1, 5), (2, -3)) + r"$. Donner le coefficient $(AB)_{21}$ (ligne $2$, colonne $1$).",
        "nature": "nombre",
        "reponses": ["11"],
        "placeholder": "un nombre",
        "acceptees": ["11", "3*1+4*2"],
        "refusees": ["3", "0", "8", "13"],
        "explication": r"""On multiplie la **ligne $2$ de $A$** par la **colonne $1$ de $B$**, terme à terme, puis on additionne :

$$(AB)_{21} = 3 \times 1 + 4 \times 2 = 11$$

::: resultat
$(AB)_{21} = 11$.
:::

::: attention Erreur fréquente
Prendre la colonne $2$ de $A$ et la ligne $1$ de $B$ : on obtient $(BA)$, un autre nombre.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Déterminants",
        "partie": "Inverse et systèmes linéaires",
        "enonce": r"Associer chaque matrice à son déterminant $ad - bc$.",
        "gauche": [r"$" + _m((3, 1), (5, 2)) + r"$", r"$" + _m((4, 6), (2, 3)) + r"$",
                   r"$" + _m((1, -2), (3, 4)) + r"$", r"$" + _m((2, 5), (1, -1)) + r"$"],
        "droite": [r"$1$", r"$0$", r"$10$", r"$-7$"],
        "explication": r"""$\det\begin{pmatrix} a & b \\ c & d \end{pmatrix} = ad - bc$ :

- $3 \times 2 - 1 \times 5 = 1$ ;
- $4 \times 3 - 6 \times 2 = 0$ : cette matrice n'est pas inversible ;
- $1 \times 4 - (-2) \times 3 = 10$ ;
- $2 \times (-1) - 5 \times 1 = -7$.

::: resultat
$1$ ; $0$ ; $10$ ; $-7$.
:::

::: attention Erreur fréquente
Calculer $ab - cd$ ou $ad + bc$ : c'est le produit de la diagonale **moins** celui de l'autre diagonale.
:::""",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Inverse et système",
        "partie": "Inverse et systèmes linéaires",
        "enonce": r"On pose $A = " + _m((3, 1), (5, 2)) + r"$. Cocher les affirmations **vraies**.",
        "choix": [
            r"$A$ est inversible et $A^{-1} = " + _m((2, -1), (-5, 3)) + r"$.",
            r"$" + _m((4, 6), (2, 3)) + r"$ est inversible.",
            r"Le système $\begin{cases} 3x + y = 4 \\ 5x + 2y = 7 \end{cases}$ a pour unique solution $x = 1$, $y = 1$.",
            r"Si $A$ et $B$ sont inversibles, $(AB)^{-1} = A^{-1}B^{-1}$.",
            r"Si $A$ est inversible, $AX = Y \iff X = A^{-1}Y$.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""- $\det(A) = 1$ : $A^{-1} = \dfrac{1}{1}\begin{pmatrix} 2 & -1 \\ -5 & 3 \end{pmatrix}$.
- Faux : son déterminant est nul.
- Le système s'écrit $AX = Y$ avec $Y = \begin{pmatrix} 4 \\ 7 \end{pmatrix}$, et $A^{-1}Y = \begin{pmatrix} 8 - 7 \\ -20 + 21 \end{pmatrix} = \begin{pmatrix} 1 \\ 1 \end{pmatrix}$.
- Faux : $(AB)^{-1} = B^{-1}A^{-1}$, l'ordre s'inverse.
- On multiplie à gauche par $A^{-1}$.

::: resultat
Vraies : l'inverse de $A$, la solution $(1\,;1)$, et $X = A^{-1}Y$.
:::""",
    },

    # ================================================================ quiz 2 : puissances, suites, transformations
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Puissance d'une diagonale",
        "partie": "Puissances et suites de matrices",
        "enonce": r"Avec $D = " + _m((2, 0), (0, -1)) + r"$, la matrice $D^5$ est :",
        "choix": [r"$" + _m((32, 0), (0, -1)) + r"$", r"$" + _m((10, 0), (0, -5)) + r"$",
                  r"$" + _m((32, 0), (0, 1)) + r"$", r"$" + _m((2, 0), (0, -1)) + r"$"],
        "bonne": 0,
        "explication": r"""Pour une matrice **diagonale**, on élève chaque coefficient diagonal à la puissance : $2^5 = 32$ et $(-1)^5 = -1$.

::: resultat
$D^5 = \begin{pmatrix} 32 & 0 \\ 0 & -1 \end{pmatrix}$.
:::

::: attention Erreur fréquente
Multiplier par $5$ au lieu d'élever à la puissance $5$, ou oublier que $(-1)^5 = -1$.
:::""",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Symétrie",
        "partie": "Transformations du plan",
        "enonce": r"La matrice $" + _m((-1, 0), (0, 1)) + r"$ est celle de la symétrie d'axe $(Oy)$.",
        "reponse": True,
        "explication": r"""$\begin{pmatrix} -1 & 0 \\ 0 & 1 \end{pmatrix}\begin{pmatrix} x \\ y \end{pmatrix} = \begin{pmatrix} -x \\ y \end{pmatrix}$ : l'abscisse change de signe, l'ordonnée est conservée.

::: resultat
Vrai : c'est la symétrie d'axe $(Oy)$.
:::""",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Puissances par récurrence",
        "partie": "Puissances et suites de matrices",
        "enonce": r"$A = " + _m((1, 2), (0, 1)) + r"$. On admet que $A^n = " + _m((1, "a_n"), (0, 1)) + r"$ pour tout $n$. Donner le coefficient $a_{10}$ de $A^{10}$.",
        "nature": "nombre",
        "reponses": ["20"],
        "placeholder": "un nombre",
        "acceptees": ["20", "2*10"],
        "refusees": ["1024", "2", "10", "12"],
        "explication": r"""$A^2 = \begin{pmatrix} 1 & 4 \\ 0 & 1 \end{pmatrix}$, $A^3 = \begin{pmatrix} 1 & 6 \\ 0 & 1 \end{pmatrix}$ : on conjecture $a_n = 2n$, puis on le démontre par récurrence avec $A^{n+1} = A^nA$ :

$$\begin{pmatrix} 1 & 2n \\ 0 & 1 \end{pmatrix}\begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix} = \begin{pmatrix} 1 & 2n + 2 \\ 0 & 1 \end{pmatrix}$$

::: resultat
$a_{10} = 20$.
:::

::: attention Erreur fréquente
Élever chaque coefficient à la puissance $10$ ($2^{10} = 1\,024$) : c'est faux pour une matrice non diagonale.
:::""",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Suite U(n+1) = AU(n) + C",
        "partie": "Puissances et suites de matrices",
        "enonce": r"$A = " + _m(("0{,}5", 0), (0, "0{,}2")) + r"$, $C = " + _m((2,), (4,)) + r"$ et $U_{n+1} = AU_n + C$. Remettre la méthode dans l'ordre.",
        "etapes": [
            r"On cherche une matrice colonne $L$ telle que $L = AL + C$.",
            r"$(I_2 - A)L = C$ donne $0{,}5\,\ell_1 = 2$ et $0{,}8\,\ell_2 = 4$, soit $L = \begin{pmatrix} 4 \\ 5 \end{pmatrix}$.",
            r"$V_n = U_n - L$ vérifie $V_{n+1} = AV_n$, donc $V_n = A^nV_0$.",
            r"$U_n = A^n(U_0 - L) + L$.",
        ],
        "explication": r"""Point fixe $L$, suite auxiliaire $V_n = U_n - L$ (géométrique matricielle), puis retour à $U_n$.

::: resultat
$U_n = A^n(U_0 - L) + L$ avec $L = \begin{pmatrix} 4 \\ 5 \end{pmatrix}$ ; comme $0{,}5^n$ et $0{,}2^n$ tendent vers $0$, $U_n$ tend vers $L$.
:::

::: attention Erreur fréquente
Résoudre $L = AL$ au lieu de $L = AL + C$, ou oublier le $+\,L$ à la fin.
:::""",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Rotations",
        "partie": "Transformations du plan",
        "enonce": r"$R = " + _m((0, -1), (1, 0)) + r"$ est la matrice de la rotation de centre $O$ et d'angle $\dfrac{\pi}{2}$. Cocher les affirmations **vraies**.",
        "choix": [
            r"L'image de $M(3\,;-1)$ est $M'(1\,;3)$.",
            r"La matrice de l'homothétie de centre $O$ et de rapport $2$ est $" + _m((2, 0), (0, 1)) + r"$.",
            r"Appliquer la matrice $A$, puis la matrice $B$, revient à appliquer $AB$.",
            r"$R^2 = -I_2$ : c'est la symétrie de centre $O$.",
            r"$R^4 = I_2$.",
        ],
        "bonnes": [0, 3, 4],
        "explication": r"""- $R\begin{pmatrix} 3 \\ -1 \end{pmatrix} = \begin{pmatrix} 0 \times 3 - 1 \times (-1) \\ 1 \times 3 + 0 \end{pmatrix} = \begin{pmatrix} 1 \\ 3 \end{pmatrix}$.
- Faux : l'homothétie de rapport $2$ a pour matrice $2I_2 = \begin{pmatrix} 2 & 0 \\ 0 & 2 \end{pmatrix}$.
- Faux : $X'' = B(AX) = (BA)X$.
- Deux quarts de tour font un demi-tour : $R^2 = \begin{pmatrix} -1 & 0 \\ 0 & -1 \end{pmatrix}$.
- Quatre quarts de tour : $R^4 = (R^2)^2 = I_2$.

::: resultat
Vraies : l'image $M'(1\,;3)$, $R^2 = -I_2$ et $R^4 = I_2$.
:::""",
        "figure_corrige": "b5_corrige",
    },

    # ================================================================ quiz 3 : graphes et chemins
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Graphe complet",
        "partie": "Graphes",
        "enonce": r"Le graphe complet à $6$ sommets possède :",
        "choix": [r"$15$ arêtes", r"$30$ arêtes", r"$36$ arêtes", r"$6$ arêtes"],
        "bonne": 0,
        "explication": r"""Chaque sommet est de degré $5$ ; la somme des degrés, $6 \times 5 = 30$, est le double du nombre d'arêtes.

::: resultat
$\dfrac{6 \times 5}{2} = 15$ arêtes.
:::

::: attention Erreur fréquente
Répondre $30$ : chaque arête est comptée deux fois dans la somme des degrés.
:::""",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Somme des degrés",
        "partie": "Graphes",
        "enonce": r"Il existe un graphe à $4$ sommets dont les degrés sont $3$, $3$, $2$ et $1$.",
        "reponse": False,
        "explication": r"""La somme des degrés est toujours paire (double du nombre d'arêtes), or $3 + 3 + 2 + 1 = 9$ est impair.

::: resultat
Faux : un tel graphe n'existe pas.
:::""",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Compter des chemins",
        "partie": "Matrice d'adjacence et chemins",
        "enonce": r"Dans le graphe orienté $K$ ci-dessous, combien de chemins de longueur $2$ vont de $E$ à $H$ ?",
        "figure": "c3_enonce",
        "nature": "nombre",
        "reponses": ["2"],
        "placeholder": "un entier",
        "acceptees": ["2"],
        "refusees": ["1", "3", "0", "4"],
        "explication": r"""Un chemin de longueur $2$ de $E$ à $H$ passe par un sommet intermédiaire $k$ avec des arcs $E \to k$ et $k \to H$. De $E$ partent les arcs vers $F$ et $G$, et les deux mènent à $H$.

::: resultat
$2$ chemins : $E \to F \to H$ et $E \to G \to H$ (c'est le coefficient ligne $E$, colonne $H$ de $M^2$).
:::

::: attention Erreur fréquente
Compter les arcs dans le mauvais sens : $H \to E$ ne permet pas d'aller de $E$ à $H$.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Lignes de M²",
        "partie": "Matrice d'adjacence et chemins",
        "enonce": r"$M = " + _m((0, 1, 1, 0), (0, 0, 1, 1), (0, 0, 0, 1), (1, 0, 0, 0)) + r"$ est la matrice d'adjacence du graphe $K$ (ordre $E$, $F$, $G$, $H$). Associer chaque ligne de $M^2$ à sa valeur.",
        "gauche": [r"ligne $E$ de $M^2$", r"ligne $F$ de $M^2$", r"ligne $G$ de $M^2$", r"ligne $H$ de $M^2$"],
        "droite": [r"$\begin{pmatrix} 0 & 0 & 1 & 2 \end{pmatrix}$", r"$\begin{pmatrix} 1 & 0 & 0 & 1 \end{pmatrix}$",
                   r"$\begin{pmatrix} 1 & 0 & 0 & 0 \end{pmatrix}$", r"$\begin{pmatrix} 0 & 1 & 1 & 0 \end{pmatrix}$"],
        "explication": r"""La ligne $i$ de $M^2$ est la somme des lignes de $M$ des sommets atteints depuis $i$ :

- $E \to F, G$ : ligne $F$ + ligne $G$ $= (0\ 0\ 1\ 2)$ ;
- $F \to G, H$ : ligne $G$ + ligne $H$ $= (1\ 0\ 0\ 1)$ ;
- $G \to H$ : ligne $H$ $= (1\ 0\ 0\ 0)$ ;
- $H \to E$ : ligne $E$ $= (0\ 1\ 1\ 0)$.

::: resultat
$(0\ 0\ 1\ 2)$ ; $(1\ 0\ 0\ 1)$ ; $(1\ 0\ 0\ 0)$ ; $(0\ 1\ 1\ 0)$.
:::

::: attention Erreur fréquente
Additionner des **colonnes** de $M$ : ligne $=$ départ, colonne $=$ arrivée.
:::""",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Graphes et matrices",
        "partie": "Graphes",
        "enonce": r"Cocher les affirmations **vraies** ($K$ et $M$ sont ceux des questions précédentes).",
        "choix": [
            r"La matrice d'adjacence d'un graphe non orienté est symétrique.",
            r"Il existe exactement $2$ chemins de longueur $3$ de $E$ vers $E$ dans $K$.",
            r"Le coefficient de $M^2$ ligne $G$, colonne $E$ vaut $0$.",
            r"Un graphe non orienté à $7$ arêtes a une somme des degrés égale à $7$.",
            r"Dans $K$, on peut aller de tout sommet à tout autre par un chemin.",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""- Une arête entre $i$ et $j$ donne $m_{ij} = m_{ji} = 1$.
- $E \to F \to H \to E$ et $E \to G \to H \to E$ : $(M^3)_{EE} = 2$.
- Faux : $G \to H \to E$ est un chemin de longueur $2$, le coefficient vaut $1$.
- Faux : la somme des degrés vaut $2 \times 7 = 14$.
- $E \to F \to G \to H \to E$ passe par tous les sommets et revient : $K$ est fortement connexe.

::: resultat
Vraies : la symétrie, les $2$ chemins de longueur $3$, et la forte connexité.
:::""",
    },
]

# Quiz 4 « Épreuve de synthèse » (consigne du 2026-12-02) : fichier exercice.py, dans le même dossier
import importlib.util as _ilu
from pathlib import Path as _Path
_spec = _ilu.spec_from_file_location("exercice104", _Path(__file__).with_name("exercice.py"))
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Produit, inverse et systèmes",
        "intro": "Tailles compatibles, coefficients d'un produit, déterminant, inverse et systèmes linéaires.",
        "duree": 7,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Puissances, suites et transformations",
        "intro": "Puissances de matrices, suites de matrices colonnes, symétries et rotations.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Graphes et chemins",
        "intro": "Degrés, graphe complet, matrice d'adjacence et nombre de chemins.",
        "duree": 8,
        "parties": _P[4:6],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
