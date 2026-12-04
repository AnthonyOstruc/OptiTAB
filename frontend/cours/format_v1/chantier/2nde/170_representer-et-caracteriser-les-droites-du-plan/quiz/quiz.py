# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Représenter et caractériser les droites du plan » (mathématiques Seconde, notion 170).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (droites tracées dans un repère quadrillé à partir de leurs équations, vecteurs
directeurs, escaliers Δx / Δy, points d'intersection, tableaux de contrôle). Vérifications : verif_quiz.py.
Parties = sections I à VII du cours (cours_226.txt) ; 7 parties → quiz _P[0:2], _P[2:4], _P[4:7].
Données différentes du cours, des exercices et de la fiche (relevé de tous les couples de coordonnées) :
A(−4 ; 5) B(0 ; −1), 3x + 5y − 7 = 0 et M(9 ; −4), A(−4 ; −1) et u(3 ; 5), 9x − 6y + 3 = 0, A(−1 ; 5) B(3 ; −3),
y = 3/2 x − 2 lue, A(−2 ; 7) B(6 ; −5), 2x − 5y + 1 = 0 et P(5 ; −3), A(−5 ; −4) B(1 ; 0) C(7 ; 4),
y = 2x + 3 et y = −x + 12, x = −2 et y = 4x + 3, roses et tulipes ; épreuve : une piste cyclable.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_170", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 170,
    "titre": "Représenter et caractériser les droites du plan",
    "parties": [
        "Vecteur directeur d'une droite",
        "Équation cartésienne",
        "Équation réduite et pente",
        "Droites parallèles, points alignés",
        "Intersection de deux droites sécantes",
        "Pour aller plus loin : systèmes de deux équations linéaires",
        "Méthodes et erreurs fréquentes",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : vecteur directeur, équation cartésienne
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Un vecteur directeur à partir de deux points",
        "partie": _P[0],
        "enonce": r"Dans un repère, $A(-4\,;5)$ et $B(0\,;-1)$ (figure). Lequel de ces vecteurs est un vecteur directeur de la droite $(AB)$ ?",
        "figure": "a1_enonce",
        "choix": [r"$(2\,;-3)$", r"$(-3\,;2)$", r"$(-6\,;-4)$", r"$(-4\,;5)$"],
        "bonne": 0,
        "explication": r"""1. **Un vecteur directeur** : $\overrightarrow{AB}\,(x_B - x_A\,;\,y_B - y_A) = (0 - (-4)\,;\,-1 - 5) = (4\,;-6)$.
2. **Coordonnées plus simples** : $(4\,;-6) = 2 \times (2\,;-3)$ ; tout vecteur non nul colinéaire à $\overrightarrow{AB}$ dirige aussi $(AB)$.
3. **Contrôle par le déterminant** : $\det\big((4\,;-6), (2\,;-3)\big) = 4 \times (-3) - (-6) \times 2 = 0$ ; pour $(-3\,;2)$ on trouve $4 \times 2 - (-6) \times (-3) = -10 \neq 0$ (figure).

::: resultat
$(2\,;-3)$ est un vecteur directeur de $(AB)$.
:::

::: attention Erreur fréquente
Prendre les coordonnées du point $A$, $(-4\,;5)$, ou échanger les coordonnées du vecteur : seul un vecteur colinéaire à $\overrightarrow{AB}$ convient.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Un point sur une droite",
        "partie": _P[1],
        "enonce": r"Le point $M(9\,;-4)$ appartient à la droite $d$ d'équation $3x + 5y - 7 = 0$.",
        "reponse": True,
        "explication": r"""1. **Propriété** : un point appartient à une droite si et seulement si ses coordonnées vérifient une équation de cette droite.
2. **Remplacement** : $3 \times 9 + 5 \times (-4) - 7 = 27 - 20 - 7 = 0$.
3. **Conclusion** : l'égalité est vraie, donc $M \in d$ (figure).

::: resultat
Vrai : $M(9\,;-4)$ est sur $d$.
:::

::: attention Erreur fréquente
Échanger $x$ et $y$ : avec $3 \times (-4) + 5 \times 9 - 7 = 26$, on conclurait à tort que $M$ n'est pas sur $d$.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Une équation cartésienne avec le déterminant",
        "partie": _P[1],
        "enonce": r"La droite $d$ passe par $A(-4\,;-1)$ et a pour vecteur directeur $\vec{u}\,(3\,;4)$. Elle a une équation de la forme $4x - 3y + c = 0$. Quelle est la valeur de $c$ ?",
        "nature": "nombre",
        "reponses": ["13"],
        "acceptees": ["13"],
        "refusees": ["-13", "19", "-19", "16"],
        "tolerance": 0,
        "unite": "",
        "placeholder": "valeur de c",
        "explication": r"""1. **Point courant** : pour $M(x\,;y)$, $\overrightarrow{AM}\,(x + 4\,;\,y + 1)$.
2. **Colinéarité** : $M \in d \iff \det(\overrightarrow{AM}, \vec{u}) = 0 \iff 4(x + 4) - 3(y + 1) = 0 \iff 4x - 3y + 13 = 0$.
3. **Contrôle avec $A$** : $4 \times (-4) - 3 \times (-1) + 13 = -16 + 3 + 13 = 0$ (figure).

::: resultat
$c = 13$ : $d : 4x - 3y + 13 = 0$.
:::

::: attention Erreur fréquente
Se tromper de signe en développant : $-3(y + 1) = -3y - 3$, d'où $c = 16 - 3 = 13$ (et non $16 + 3 = 19$).
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Équation et vecteur directeur",
        "partie": _P[1],
        "enonce": r"Associer chaque droite à un de ses vecteurs directeurs.",
        "gauche": [r"$4x - y + 2 = 0$", r"$x + 4y - 6 = 0$", r"$2x + 5 = 0$", r"$y - 7 = 0$"],
        "droite": [r"$(1\,;4)$", r"$(-4\,;1)$", r"$(0\,;-1)$", r"$(1\,;0)$"],
        "explication": r"""1. **Règle** : la droite d'équation $ax + by + c = 0$ a pour vecteur directeur $(-b\,;a)$, ou tout vecteur non nul colinéaire.
2. **Calculs** : $4x - y + 2 = 0$ donne $(1\,;4)$ ; $x + 4y - 6 = 0$ donne $(-4\,;1)$ ; $2x + 5 = 0$ ($b = 0$) donne $(0\,;2)$, colinéaire à $(0\,;-1)$ ; $y - 7 = 0$ ($a = 0$) donne $(-1\,;0)$, colinéaire à $(1\,;0)$.
3. **Lecture** : $2x + 5 = 0$ est la droite $x = -2{,}5$, parallèle à l'axe des ordonnées ; $y - 7 = 0$ est la droite $y = 7$, parallèle à l'axe des abscisses (figure).

::: resultat
$4x - y + 2 = 0 \to (1\,;4)$ ; $x + 4y - 6 = 0 \to (-4\,;1)$ ; $2x + 5 = 0 \to (0\,;-1)$ ; $y - 7 = 0 \to (1\,;0)$.
:::

::: attention Erreur fréquente
Prendre $(a\,;b)$ comme vecteur directeur : pour $4x - y + 2 = 0$, le vecteur $(4\,;-1)$ n'est pas colinéaire à $(1\,;4)$.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Une équation, plusieurs informations",
        "partie": _P[1],
        "enonce": r"On considère la droite $d$ d'équation $9x - 6y + 3 = 0$. Cocher les affirmations vraies.",
        "choix": [
            r"$3x - 2y + 1 = 0$ est aussi une équation de $d$",
            r"Le vecteur $(9\,;-6)$ est un vecteur directeur de $d$",
            r"Le vecteur $(-2\,;-3)$ est un vecteur directeur de $d$",
            r"Le point $(5\,;8)$ appartient à $d$",
            r"Le point $(-1\,;0)$ appartient à $d$",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Équation équivalente** : en divisant par $3$, $9x - 6y + 3 = 0 \iff 3x - 2y + 1 = 0$ : vrai.
2. **Vecteur directeur** : $(-b\,;a) = (6\,;9) = 3 \times (2\,;3)$, colinéaire à $(-2\,;-3)$ : vrai. En revanche $\det\big((6\,;9), (9\,;-6)\big) = -36 - 81 \neq 0$ : $(9\,;-6)$ ne dirige pas $d$, faux.
3. **Appartenance** : $3 \times 5 - 2 \times 8 + 1 = 0$, donc $(5\,;8) \in d$ : vrai ; $3 \times (-1) - 0 + 1 = -2 \neq 0$, donc $(-1\,;0) \notin d$ : faux (figure).

::: resultat
Vraies : $3x - 2y + 1 = 0$ ; vecteur $(-2\,;-3)$ ; point $(5\,;8)$.
:::

::: attention Erreur fréquente
Lire le vecteur directeur dans $(a\,;b)$ : c'est $(-b\,;a)$, ici $(6\,;9)$.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : pente, parallèles, alignement
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Calculer une pente",
        "partie": _P[2],
        "enonce": r"Quelle est la pente de la droite passant par $A(-1\,;5)$ et $B(3\,;-3)$ ?",
        "choix": [r"$-2$", r"$-\dfrac{1}{2}$", r"$2$", r"$\dfrac{1}{2}$"],
        "bonne": 0,
        "explication": r"""1. **Formule** : $m = \dfrac{y_B - y_A}{x_B - x_A}$, avec les ordonnées en haut et le même point en premier.
2. **Calcul** : $m = \dfrac{-3 - 5}{3 - (-1)} = \dfrac{-8}{4} = -2$.
3. **Lecture** : quand on avance de $4$, on descend de $8$ : la droite descend, la pente est négative (figure).

::: resultat
$m = -2$.
:::

::: attention Erreur fréquente
Mettre les abscisses au numérateur ($\dfrac{4}{-8} = -\dfrac{1}{2}$) ou mélanger l'ordre des points, ce qui change le signe.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Lire une équation réduite",
        "partie": _P[2],
        "enonce": r"La droite tracée (figure) a pour équation réduite $y = \dfrac{2}{3}x - 2$.",
        "figure": "b2_enonce",
        "reponse": False,
        "explication": r"""1. **Ordonnée à l'origine** : la droite coupe l'axe des ordonnées au point $(0\,;-2)$, donc $p = -2$.
2. **Pente** : depuis $(0\,;-2)$, on avance de $2$ et on monte de $3$ pour retrouver la droite : $m = \dfrac{\Delta y}{\Delta x} = \dfrac{3}{2}$.
3. **Équation** : $y = \dfrac{3}{2}x - 2$, et non $\dfrac{2}{3}x - 2$ (figure).

::: resultat
Faux : l'équation réduite est $y = \dfrac{3}{2}x - 2$.
:::

::: attention Erreur fréquente
Calculer $\dfrac{\Delta x}{\Delta y}$ : la pente est le déplacement vertical divisé par le déplacement horizontal.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "L'ordonnée à l'origine",
        "partie": _P[2],
        "enonce": r"Quelle est l'ordonnée à l'origine $p$ de la droite passant par $A(-2\,;7)$ et $B(6\,;-5)$ ?",
        "nature": "nombre",
        "reponses": ["4"],
        "acceptees": ["4"],
        "refusees": ["10", "7", "-1,5", "-4"],
        "tolerance": 0,
        "unite": "",
        "placeholder": "valeur de p",
        "explication": r"""1. **Pente** : $m = \dfrac{-5 - 7}{6 - (-2)} = \dfrac{-12}{8} = -\dfrac{3}{2}$.
2. **Un point** : $A$ est sur la droite $y = -\dfrac{3}{2}x + p$, donc $7 = -\dfrac{3}{2} \times (-2) + p = 3 + p$, d'où $p = 4$.
3. **Contrôle avec $B$** : $-\dfrac{3}{2} \times 6 + 4 = -9 + 4 = -5$ (figure).

::: resultat
$p = 4$ : la droite a pour équation $y = -\dfrac{3}{2}x + 4$.
:::

::: attention Erreur fréquente
Se tromper de signe : $-\dfrac{3}{2} \times (-2) = +3$, donc $p = 7 - 3 = 4$ (et non $7 + 3 = 10$).
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "La parallèle passant par un point",
        "partie": _P[3],
        "enonce": r"On cherche l'équation réduite de la droite $d'$ parallèle à $d : 2x - 5y + 1 = 0$ et passant par $P(5\,;-3)$. Remettre les étapes dans l'ordre.",
        "etapes": [
            r"On isole $y$ dans l'équation de $d$ : $y = \dfrac{2}{5}x + \dfrac{1}{5}$",
            r"$d'$ est parallèle à $d$, donc elle a la même pente $\dfrac{2}{5}$",
            r"$P \in d'$ : $-3 = \dfrac{2}{5} \times 5 + p$",
            r"On en déduit $p = -5$",
            r"$d' : y = \dfrac{2}{5}x - 5$",
        ],
        "explication": r"""1. **Pente de $d$** : $2x - 5y + 1 = 0 \iff 5y = 2x + 1 \iff y = \dfrac{2}{5}x + \dfrac{1}{5}$.
2. **Parallèle** : deux droites parallèles (non verticales) ont la même pente, donc $d' : y = \dfrac{2}{5}x + p$.
3. **Avec $P$** : $-3 = \dfrac{2}{5} \times 5 + p = 2 + p$, d'où $p = -5$ et $d' : y = \dfrac{2}{5}x - 5$ (figure).

::: resultat
$d' : y = \dfrac{2}{5}x - 5$.
:::

::: attention Erreur fréquente
Garder aussi l'ordonnée à l'origine $\dfrac{1}{5}$ de $d$ : on obtiendrait $d$ elle-même, qui ne passe pas par $P$.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Alignement et parallélisme",
        "partie": _P[3],
        "enonce": r"On donne $A(-5\,;-4)$, $B(1\,;0)$, $C(7\,;4)$ et la droite $\Delta : 2x - 3y + 6 = 0$. Cocher les affirmations vraies.",
        "choix": [
            r"$A$, $B$ et $C$ sont alignés",
            r"La droite $(AB)$ a pour pente $\dfrac{3}{2}$",
            r"$\Delta$ est parallèle à $(AB)$",
            r"$\Delta$ et $(AB)$ sont confondues",
            r"$(AB)$ est parallèle à la droite d'équation $y = -\dfrac{3}{2}x$",
        ],
        "bonnes": [0, 2],
        "explication": r"""1. **Alignement** : $\overrightarrow{AB}\,(6\,;4)$ et $\overrightarrow{AC}\,(12\,;8)$, $\det = 6 \times 8 - 4 \times 12 = 0$ : vrai.
2. **Pente** : $m = \dfrac{4}{6} = \dfrac{2}{3}$, et non $\dfrac{3}{2}$ : faux. La droite $y = -\dfrac{3}{2}x$ a une autre pente : pas parallèle, faux.
3. **$\Delta$** : un vecteur directeur est $(3\,;2)$, colinéaire à $\overrightarrow{AB} = 2 \times (3\,;2)$ : parallèles, vrai. Mais $2 \times 1 - 3 \times 0 + 6 = 8 \neq 0$ : $B \notin \Delta$, les droites ne sont pas confondues, faux (figure).

::: resultat
Vraies : $A$, $B$, $C$ alignés ; $\Delta$ parallèle à $(AB)$.
:::

::: attention Erreur fréquente
Conclure « confondues » dès que les droites sont parallèles : il faut en plus un point commun.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : intersection, systèmes, réflexes
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le point d'intersection",
        "partie": _P[4],
        "enonce": r"Les droites $d : y = 2x + 3$ et $d' : y = -x + 12$ sont sécantes. Quel est leur point d'intersection ?",
        "choix": [r"$(3\,;9)$", r"$(9\,;3)$", r"$(9\,;21)$", r"$(-3\,;-3)$"],
        "bonne": 0,
        "explication": r"""1. **Même ordonnée** : un point commun vérifie $2x + 3 = -x + 12$.
2. **Équation** : $3x = 9$, donc $x = 3$, puis $y = 2 \times 3 + 3 = 9$.
3. **Contrôle dans $d'$** : $-3 + 12 = 9$ (figure).

::: resultat
Les droites se coupent en $(3\,;9)$.
:::

::: attention Erreur fréquente
Écrire les coordonnées dans le désordre, $(9\,;3)$ : l'abscisse vient en premier. Autre piège : $2x - x = 12 - 3$ (signe oublié), qui donne $x = 9$.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Avec une droite verticale",
        "partie": _P[4],
        "enonce": r"La droite d'équation $x = -2$ coupe la droite d'équation $y = 4x + 3$ au point $(-2\,;-5)$.",
        "reponse": True,
        "explication": r"""1. **Abscisse imposée** : tous les points de la droite $x = -2$ ont pour abscisse $-2$.
2. **Ordonnée** : sur $y = 4x + 3$, le point d'abscisse $-2$ a pour ordonnée $4 \times (-2) + 3 = -5$.
3. **Conclusion** : le point commun est $(-2\,;-5)$ (figure).

::: resultat
Vrai : les droites se coupent en $(-2\,;-5)$.
:::

::: attention Erreur fréquente
Chercher une « pente » pour $x = -2$ et vouloir résoudre $mx + p = m'x + p'$ : il suffit de remplacer $x$ par $-2$.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Un système pour trouver deux prix",
        "partie": _P[5],
        "enonce": r"Chez un fleuriste, $3$ roses et $2$ tulipes coûtent $13$ €, et $1$ rose et $4$ tulipes coûtent $11$ €. Quel est le prix d'une rose, en € ?",
        "nature": "nombre",
        "reponses": ["3"],
        "acceptees": ["3", "3,00"],
        "refusees": ["2", "13", "11", "4"],
        "tolerance": 0,
        "unite": "€",
        "placeholder": "prix d'une rose",
        "explication": r"""1. **Mise en équations** : avec $r$ le prix d'une rose et $t$ celui d'une tulipe, $\begin{cases} 3r + 2t = 13 \\ r + 4t = 11 \end{cases}$ ; $ab' - a'b = 3 \times 4 - 1 \times 2 = 10 \neq 0$ : une unique solution.
2. **Substitution** : $r = 11 - 4t$, donc $3(11 - 4t) + 2t = 13$, soit $33 - 10t = 13$, $t = 2$, puis $r = 11 - 8 = 3$.
3. **Contrôle dans les deux équations** : $3 \times 3 + 2 \times 2 = 13$ et $3 + 4 \times 2 = 11$ (figure : les deux droites se coupent en $(3\,;2)$).

::: resultat
Une rose coûte $3$ € (et une tulipe $2$ €).
:::

::: attention Erreur fréquente
Répondre avec la première inconnue trouvée, ici $t = 2$, le prix d'une tulipe : on relit ce que demande la question.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Position de deux droites",
        "partie": _P[6],
        "enonce": r"Associer chaque couple de droites à leur position relative.",
        "gauche": [
            r"$y = -3x + 2$ et $y = -3x - 4$",
            r"$3x - y + 2 = 0$ et $-6x + 2y - 4 = 0$",
            r"$y = 2x + 6$ et $y = -x + 6$",
            r"$x = -1$ et $y = 7$",
        ],
        "droite": [
            "parallèles et distinctes",
            "confondues",
            r"sécantes en $(0\,;6)$",
            r"sécantes en $(-1\,;7)$",
        ],
        "explication": r"""1. **Même pente $-3$**, ordonnées à l'origine différentes ($2$ et $-4$) : parallèles et distinctes.
2. **Équations proportionnelles** : $-6x + 2y - 4 = 0$ est la première équation multipliée par $-2$ : les droites sont confondues.
3. **Pentes $2$ et $-1$ différentes** : sécantes ; $2x + 6 = -x + 6$ donne $x = 0$, puis $y = 6$.
4. **Une verticale et une horizontale** : elles se coupent au point d'abscisse $-1$ et d'ordonnée $7$ (figure).

::: resultat
Parallèles distinctes ; confondues ; sécantes en $(0\,;6)$ ; sécantes en $(-1\,;7)$.
:::

::: attention Erreur fréquente
Comparer seulement les termes constants : $3x - y + 2 = 0$ et $-6x + 2y - 4 = 0$ semblent différentes, mais l'une est un multiple de l'autre.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Les réflexes du chapitre",
        "partie": _P[6],
        "enonce": r"Cocher les affirmations vraies.",
        "choix": [
            r"La droite $5x + 2y - 1 = 0$ a pour vecteur directeur $(5\,;2)$",
            r"La droite $x = -4$ n'a pas de pente",
            r"Les droites $y = 4x - 1$ et $y = 4x + 7$ sont parallèles",
            r"Le système $\begin{cases} x + 2y = 3 \\ 2x + 4y = 5 \end{cases}$ a une unique solution",
            r"La droite $y = -2x + 6$ coupe l'axe des abscisses au point d'abscisse $6$",
        ],
        "bonnes": [1, 2],
        "explication": r"""1. **Vecteur directeur** : $(-b\,;a) = (-2\,;5)$, et $(5\,;2)$ ne lui est pas colinéaire : faux.
2. **Droite verticale** : $x = -4$ est parallèle à l'axe des ordonnées, elle n'a pas de pente : vrai.
3. **Même pente $4$** : parallèles (et distinctes) : vrai.
4. **Système** : $ab' - a'b = 1 \times 4 - 2 \times 2 = 0$ ; les droites sont parallèles et distinctes ($2x + 4y = 6 \neq 5$) : aucune solution, faux.
5. **Axe des abscisses** : $y = 0$ donne $-2x + 6 = 0$, soit $x = 3$ ; le nombre $6$ est l'ordonnée à l'origine : faux (figure).

::: resultat
Vraies : $x = -4$ n'a pas de pente ; $y = 4x - 1$ et $y = 4x + 7$ sont parallèles.
:::

::: attention Erreur fréquente
Lire $p$ sur l'axe des abscisses : $p$ est l'ordonnée du point de la droite d'abscisse $0$.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Vecteur directeur et équation cartésienne",
        "intro": "Vecteur directeur, appartenance d'un point, équation par le déterminant, vecteur (−b ; a), une équation et ses informations.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Pente, parallèles et alignement",
        "intro": "Calculer une pente, lire une équation réduite, l'ordonnée à l'origine, la parallèle passant par un point, alignement et parallélisme.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Intersection, systèmes et réflexes",
        "intro": "Point d'intersection, droite verticale, un système de deux équations, positions relatives, les réflexes du chapitre.",
        "duree": 8,
        "parties": _P[4:7],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
