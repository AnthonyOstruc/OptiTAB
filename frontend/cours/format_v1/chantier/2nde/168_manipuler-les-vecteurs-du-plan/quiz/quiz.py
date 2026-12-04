# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Manipuler les vecteurs du plan » (mathématiques Seconde, notion 168).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (quadrillages à l'échelle, parallélogrammes, constructions bout à bout, repères,
tableaux de contrôle). Vérifications : verif_quiz.py (coordonnées exactes, Fraction). Parties = sections I à VI du
cours (cours_224.txt) ; 6 parties → quiz _P[0:2], _P[2:4], _P[4:6].
Données différentes du cours, des exercices et de la fiche : vecteurs à reconnaître sur un quadrillage,
parallélogramme RSTU, triangle ABC et milieu de [BC], triangle EFG, parallélogramme KLMN de centre O,
AM = −3/4 AB, v = −1/2 u, w(8 ; −3) = 3u − 2v, P(−3 ; 5) et Q(2 ; −7), u(6 ; −1) et v(−2 ; 3), u(5 ; −2) et
v(3 ; 4), R(−2 ; −1), S(1 ; 1), T(8 ; 6), u(m ; 6) et v(2 ; 3), quatre couples de vecteurs, réflexes ; épreuve :
le trajet d'un drone de livraison.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_168", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 168,
    "titre": "Manipuler les vecteurs du plan",
    "parties": [
        "Vecteurs, représentants et translations",
        "Somme de vecteurs",
        "Produit par un réel et colinéarité",
        "Coordonnées dans une base orthonormée",
        "Déterminant et colinéarité",
        "Méthodes et erreurs fréquentes",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : égalité de vecteurs et somme
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Reconnaître un vecteur égal",
        "partie": _P[0],
        "enonce": r"Sur le quadrillage, quel vecteur est égal à $\vec{u}$ ?",
        "figure": "a1_enonce",
        "choix": [r"$\vec{a}$", r"$\vec{b}$", r"$\vec{c}$", r"$\vec{d}$"],
        "bonne": 0,
        "explication": r"""1. **Lire $\vec{u}$** : de son origine à son extrémité, on avance de $3$ carreaux vers la droite et de $2$ vers le haut : $\vec{u}\,(3\,;2)$.
2. **Lire les autres** : $\vec{a}\,(3\,;2)$, $\vec{b}\,(-3\,;-2)$, $\vec{c}\,(6\,;4)$ et $\vec{d}\,(2\,;3)$ (figure).
3. **Comparer** : seul $\vec{a}$ a même direction, même sens et même norme que $\vec{u}$. $\vec{b}$ est l'opposé de $\vec{u}$, $\vec{c} = 2\vec{u}$ est deux fois plus long, $\vec{d}$ a la même norme $\sqrt{13}$ mais une autre direction.

::: resultat
$\vec{a} = \vec{u}$ : c'est un autre représentant du même vecteur.
:::

::: attention Erreur fréquente
Croire que deux vecteurs égaux doivent avoir la même origine : un vecteur se dessine à partir de n'importe quel point. Ou choisir $\vec{b}$, parallèle et de même longueur, mais de sens contraire.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Diagonales de même milieu",
        "partie": _P[0],
        "enonce": r"Si les segments $[RT]$ et $[SU]$ ont le même milieu, alors $\overrightarrow{RS} = \overrightarrow{UT}$.",
        "reponse": True,
        "explication": r"""1. **Diagonales** : $[RT]$ et $[SU]$ ont le même milieu, donc $RSTU$ est un parallélogramme (éventuellement aplati).
2. **Côtés opposés** : dans $RSTU$, les côtés $[RS]$ et $[UT]$ sont parallèles, de même longueur, et parcourus dans le même sens, de $R$ vers $S$ et de $U$ vers $T$ (figure).
3. **Lien avec le cours** : $\overrightarrow{AB} = \overrightarrow{CD}$ si et seulement si $[AD]$ et $[BC]$ ont le même milieu ; ici $A = R$, $B = S$, $C = U$ et $D = T$.

::: resultat
Vrai : $\overrightarrow{RS} = \overrightarrow{UT}$.
:::

::: attention Erreur fréquente
Écrire $\overrightarrow{RS} = \overrightarrow{TU}$ : ce vecteur va dans l'autre sens. Dans le parallélogramme $RSTU$, on lit $\overrightarrow{RS} = \overrightarrow{UT}$ et $\overrightarrow{ST} = \overrightarrow{RU}$.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Somme et milieu",
        "partie": _P[1],
        "enonce": r"Dans un triangle $ABC$, le point $I$ est le milieu de $[BC]$. On a $\overrightarrow{AB} + \overrightarrow{AC} = k\,\overrightarrow{AI}$. Quelle est la valeur du réel $k$ ?",
        "nature": "nombre",
        "reponses": ["2"],
        "acceptees": ["2", "2,0"],
        "refusees": ["1", "0,5", "4", "0"],
        "tolerance": 0,
        "unite": "",
        "placeholder": "valeur de k",
        "explication": r"""1. **Chasles en passant par $I$** : $\overrightarrow{AB} = \overrightarrow{AI} + \overrightarrow{IB}$ et $\overrightarrow{AC} = \overrightarrow{AI} + \overrightarrow{IC}$.
2. **Additionner** : $\overrightarrow{AB} + \overrightarrow{AC} = 2\overrightarrow{AI} + \overrightarrow{IB} + \overrightarrow{IC}$.
3. **Milieu** : $I$ est le milieu de $[BC]$, donc $\overrightarrow{IB} + \overrightarrow{IC} = \vec{0}$ et $\overrightarrow{AB} + \overrightarrow{AC} = 2\overrightarrow{AI}$.
4. **Lecture sur la figure** : par la règle du parallélogramme, $\overrightarrow{AB} + \overrightarrow{AC} = \overrightarrow{AD}$, où $ABDC$ est un parallélogramme ; ses diagonales se coupent en leur milieu $I$, donc $AD = 2AI$ (figure).

::: resultat
$k = 2$.
:::

::: attention Erreur fréquente
Répondre $k = 1$ en pensant que la somme « arrive » en $I$ : la diagonale du parallélogramme va jusqu'à $D$, deux fois plus loin que $I$.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Simplifier avec la relation de Chasles",
        "partie": _P[1],
        "enonce": r"$E$, $F$ et $G$ sont trois points du plan. Associer chaque expression au vecteur qui lui est égal.",
        "gauche": [
            r"$\overrightarrow{EF} + \overrightarrow{FG}$",
            r"$\overrightarrow{EF} - \overrightarrow{EG}$",
            r"$\overrightarrow{GE} + \overrightarrow{EF} + \overrightarrow{FG}$",
            r"$\overrightarrow{FE} - \overrightarrow{GE}$",
        ],
        "droite": [r"$\overrightarrow{EG}$", r"$\overrightarrow{GF}$", r"$\vec{0}$", r"$\overrightarrow{FG}$"],
        "explication": r"""1. **Bout à bout** : $\overrightarrow{EF} + \overrightarrow{FG} = \overrightarrow{EG}$ (relation de Chasles).
2. **Différence** : $\overrightarrow{EF} - \overrightarrow{EG} = \overrightarrow{EF} + \overrightarrow{GE} = \overrightarrow{GE} + \overrightarrow{EF} = \overrightarrow{GF}$.
3. **Tour complet** : $\overrightarrow{GE} + \overrightarrow{EF} + \overrightarrow{FG} = \overrightarrow{GF} + \overrightarrow{FG} = \overrightarrow{GG} = \vec{0}$ : on revient au point de départ (figure).
4. **Différence** : $\overrightarrow{FE} - \overrightarrow{GE} = \overrightarrow{FE} + \overrightarrow{EG} = \overrightarrow{FG}$.

::: resultat
$\overrightarrow{EG}$ ; $\overrightarrow{GF}$ ; $\vec{0}$ ; $\overrightarrow{FG}$.
:::

::: attention Erreur fréquente
Enchaîner des lettres qui ne se suivent pas : la relation de Chasles ne s'applique que si l'extrémité du premier vecteur est l'origine du second. On transforme d'abord $-\overrightarrow{EG}$ en $\overrightarrow{GE}$, puis on change l'ordre de la somme.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Égalités dans un parallélogramme",
        "partie": _P[1],
        "enonce": r"$KLMN$ est un parallélogramme de centre $O$ (figure). Cocher les égalités vraies.",
        "figure": "a5_enonce",
        "choix": [
            r"$\overrightarrow{KL} = \overrightarrow{NM}$",
            r"$\overrightarrow{KL} + \overrightarrow{KN} = \overrightarrow{KM}$",
            r"$\overrightarrow{OK} + \overrightarrow{OM} = \vec{0}$",
            r"$\overrightarrow{KL} = \overrightarrow{MN}$",
            r"$\overrightarrow{LK} + \overrightarrow{LM} = \overrightarrow{KM}$",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Côtés opposés** : dans le parallélogramme $KLMN$, $\overrightarrow{KL} = \overrightarrow{NM}$ : vrai. $\overrightarrow{MN}$ est l'opposé de $\overrightarrow{KL}$ : faux.
2. **Règle du parallélogramme** : à partir de $K$, $\overrightarrow{KL} + \overrightarrow{KN}$ est la diagonale $\overrightarrow{KM}$ : vrai.
3. **Centre** : $O$ est le milieu de la diagonale $[KM]$, donc $\overrightarrow{OK} + \overrightarrow{OM} = \vec{0}$ : vrai.
4. **À partir de $L$** : $\overrightarrow{LK} + \overrightarrow{LM}$ est la diagonale issue de $L$, c'est-à-dire $\overrightarrow{LN}$, et non $\overrightarrow{KM}$ : faux (figure).

::: resultat
Vraies : $\overrightarrow{KL} = \overrightarrow{NM}$ ; $\overrightarrow{KL} + \overrightarrow{KN} = \overrightarrow{KM}$ ; $\overrightarrow{OK} + \overrightarrow{OM} = \vec{0}$.
:::

::: attention Erreur fréquente
Lire un côté dans le mauvais sens : $\overrightarrow{KL}$ et $\overrightarrow{MN}$ sont portés par des côtés opposés et ont la même longueur, mais ils sont de sens contraires.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : produit par un réel et coordonnées
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Placer un point avec un coefficient négatif",
        "partie": _P[2],
        "enonce": r"On a $\overrightarrow{AM} = -\dfrac{3}{4}\overrightarrow{AB}$. Où se trouve le point $M$ ?",
        "choix": [
            r"Sur la droite $(AB)$, du côté opposé à $B$ par rapport à $A$, avec $AM = \dfrac{3}{4}AB$",
            r"Sur le segment $[AB]$, avec $AM = \dfrac{3}{4}AB$",
            r"Sur la droite $(AB)$, au-delà de $B$",
            r"En dehors de la droite $(AB)$",
        ],
        "bonne": 0,
        "explication": r"""1. **Colinéarité** : $\overrightarrow{AM}$ est un multiple de $\overrightarrow{AB}$, donc $A$, $B$ et $M$ sont alignés : $M$ est sur la droite $(AB)$.
2. **Sens** : le coefficient $-\dfrac{3}{4}$ est négatif, donc $\overrightarrow{AM}$ est de sens contraire à $\overrightarrow{AB}$ : $M$ est de l'autre côté de $A$ par rapport à $B$.
3. **Longueur** : $AM = \left|-\dfrac{3}{4}\right| \times AB = \dfrac{3}{4}AB$ (figure).

::: resultat
$M$ est sur la droite $(AB)$, du côté opposé à $B$, à $\dfrac{3}{4}AB$ de $A$.
:::

::: attention Erreur fréquente
Ignorer le signe : $-\dfrac{3}{4}$ et $\dfrac{3}{4}$ donnent la même longueur $AM$, mais pas le même sens. Avec $\dfrac{3}{4}$, le point $M$ serait sur le segment $[AB]$.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Sens et norme d'un multiple",
        "partie": _P[2],
        "enonce": r"Si $\vec{v} = -\dfrac{1}{2}\vec{u}$, avec $\vec{u} \neq \vec{0}$, alors $\vec{u}$ et $\vec{v}$ sont colinéaires, de sens contraires, et $\|\vec{v}\| = \dfrac{1}{2}\|\vec{u}\|$.",
        "reponse": True,
        "explication": r"""1. **Colinéaires** : $\vec{v} = k\vec{u}$ avec $k = -\dfrac{1}{2}$ : par définition, $\vec{u}$ et $\vec{v}$ sont colinéaires.
2. **Sens** : $k \lt 0$, donc $\vec{v}$ est de sens contraire à $\vec{u}$.
3. **Norme** : $\|\vec{v}\| = |k| \times \|\vec{u}\| = \dfrac{1}{2}\|\vec{u}\|$ (figure).

::: resultat
Vrai : les trois propriétés sont justes.
:::

::: attention Erreur fréquente
Écrire $\|\vec{v}\| = -\dfrac{1}{2}\|\vec{u}\|$ : une norme est une longueur, toujours positive. On multiplie par $|k|$, pas par $k$.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Décomposer un vecteur",
        "partie": _P[2],
        "enonce": r"Dans une base orthonormée, $\vec{u}\,(2\,;1)$, $\vec{v}\,(-1\,;3)$ et $\vec{w}\,(8\,;-3)$. On écrit $\vec{w} = a\vec{u} + b\vec{v}$, avec $a$ et $b$ réels. Quelle est la valeur de $a$ ?",
        "nature": "nombre",
        "reponses": ["3"],
        "acceptees": ["3"],
        "refusees": ["-2", "8", "4", "-3"],
        "tolerance": 0,
        "unite": "",
        "placeholder": "valeur de a",
        "explication": r"""1. **Traduire** : $a\vec{u} + b\vec{v}$ a pour coordonnées $(2a - b\,;\,a + 3b)$, donc $2a - b = 8$ et $a + 3b = -3$.
2. **Substituer** : la première égalité donne $b = 2a - 8$ ; alors $a + 3(2a - 8) = -3$, soit $7a - 24 = -3$, donc $a = 3$, puis $b = 2 \times 3 - 8 = -2$.
3. **Contrôle** : $3\vec{u} - 2\vec{v}$ a pour coordonnées $(6 + 2\,;\,3 - 6) = (8\,;-3)$ ; sur la figure, $3\vec{u}$ puis $-2\vec{v}$ bout à bout mènent à l'extrémité de $\vec{w}$.

::: resultat
$a = 3$ (et $b = -2$) : $\vec{w} = 3\vec{u} - 2\vec{v}$.
:::

::: attention Erreur fréquente
Mal gérer le signe : avec $b = -2$, le terme $-b$ vaut $+2$. Autre piège : donner $b = -2$ à la place de $a$.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Calculer une distance",
        "partie": _P[3],
        "enonce": r"Dans un repère orthonormé, $P(-3\,;5)$ et $Q(2\,;-7)$. Remettre dans l'ordre les étapes du calcul de la distance $PQ$.",
        "etapes": [
            r"Calculer $\overrightarrow{PQ}\,(2 - (-3)\,;\,-7 - 5)$, soit $(5\,;-12)$",
            r"Élever au carré : $5^{2} = 25$ et $(-12)^{2} = 144$",
            r"Additionner : $25 + 144 = 169$",
            r"Prendre la racine carrée : $PQ = \sqrt{169} = 13$",
            r"Contrôler : le milieu $(-0{,}5\,;-1)$ de $[PQ]$ est à $6{,}5$ de $P$",
        ],
        "explication": r"""1. **Arrivée moins départ** : $\overrightarrow{PQ}\,(x_Q - x_P\,;\,y_Q - y_P) = (5\,;-12)$.
2. **Formule de la distance** (repère orthonormé) : $PQ = \sqrt{5^{2} + (-12)^{2}} = \sqrt{25 + 144} = \sqrt{169} = 13$.
3. **Contrôle** : le milieu de $[PQ]$ est $\left(\dfrac{-3 + 2}{2}\,;\,\dfrac{5 + (-7)}{2}\right) = (-0{,}5\,;-1)$ ; sa distance à $P$ vaut $\sqrt{2{,}5^{2} + 6^{2}} = \sqrt{42{,}25} = 6{,}5$, la moitié de $13$ (figure).

::: resultat
$PQ = 13$.
:::

::: attention Erreur fréquente
Écrire $-12^{2} = -144$ : c'est $(-12)^{2} = 144$, un carré est positif. Ou additionner les coordonnées avant d'élever au carré : $\sqrt{(5 - 12)^{2}} = 7$ est faux.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Calculer avec des coordonnées",
        "partie": _P[3],
        "enonce": r"Dans une base orthonormée, $\vec{u}\,(6\,;-1)$ et $\vec{v}\,(-2\,;3)$. Cocher les affirmations vraies.",
        "choix": [
            r"$\vec{u} + \vec{v}$ a pour coordonnées $(4\,;2)$",
            r"$2\vec{u} - \vec{v}$ a pour coordonnées $(14\,;-5)$",
            r"$\|\vec{u}\| = \sqrt{37}$",
            r"$\|\vec{u} + \vec{v}\| = \|\vec{u}\| + \|\vec{v}\|$",
            r"$-\vec{v}$ a pour coordonnées $(-2\,;-3)$",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Somme** : $\vec{u} + \vec{v}\,(6 + (-2)\,;\,-1 + 3) = (4\,;2)$ : vrai.
2. **Combinaison** : $2\vec{u}\,(12\,;-2)$, donc $2\vec{u} - \vec{v}\,(12 - (-2)\,;\,-2 - 3) = (14\,;-5)$ : vrai.
3. **Norme** : $\|\vec{u}\| = \sqrt{6^{2} + (-1)^{2}} = \sqrt{37}$ : vrai.
4. **Pas d'addition des longueurs** : $\|\vec{u} + \vec{v}\| = \sqrt{20} \approx 4{,}47$, alors que $\|\vec{u}\| + \|\vec{v}\| = \sqrt{37} + \sqrt{13} \approx 9{,}69$ : faux (figure).
5. **Opposé** : on change le signe des deux coordonnées : $-\vec{v}\,(2\,;-3)$ : faux.

::: resultat
Vraies : $\vec{u} + \vec{v}\,(4\,;2)$ ; $2\vec{u} - \vec{v}\,(14\,;-5)$ ; $\|\vec{u}\| = \sqrt{37}$.
:::

::: attention Erreur fréquente
Additionner les normes : on additionne les coordonnées, puis on calcule la norme du résultat. En général, $\|\vec{u} + \vec{v}\| \neq \|\vec{u}\| + \|\vec{v}\|$.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : déterminant et réflexes
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Calculer un déterminant",
        "partie": _P[4],
        "enonce": r"Dans une base orthonormée, $\vec{u}\,(5\,;-2)$ et $\vec{v}\,(3\,;4)$. Que vaut $\det(\vec{u}, \vec{v})$ ?",
        "choix": [r"$26$", r"$14$", r"$-26$", r"$7$"],
        "bonne": 0,
        "explication": r"""1. **Formule** : $\det(\vec{u}, \vec{v}) = xy' - x'y$, avec $x = 5$, $y = -2$, $x' = 3$ et $y' = 4$.
2. **Produits en croix** : $xy' = 5 \times 4 = 20$ et $x'y = 3 \times (-2) = -6$ (figure).
3. **Différence** : $20 - (-6) = 20 + 6 = 26$.

::: resultat
$\det(\vec{u}, \vec{v}) = 26$ ; il n'est pas nul, donc $\vec{u}$ et $\vec{v}$ ne sont pas colinéaires.
:::

::: attention Erreur fréquente
Perdre le signe de $-6$ ($20 - 6 = 14$) ou inverser l'ordre ($x'y - xy' = -26$). Le nombre $7 = 5 \times 3 + (-2) \times 4$ multiplie les coordonnées « terme à terme » : ce n'est pas le déterminant.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Des points presque alignés",
        "partie": _P[4],
        "enonce": r"Dans un repère orthonormé, les points $R(-2\,;-1)$, $S(1\,;1)$ et $T(8\,;6)$ sont alignés.",
        "reponse": False,
        "explication": r"""1. **Vecteurs** : $\overrightarrow{RS}\,(1 - (-2)\,;\,1 - (-1)) = (3\,;2)$ et $\overrightarrow{RT}\,(10\,;7)$.
2. **Déterminant** : $\det(\overrightarrow{RS}, \overrightarrow{RT}) = 3 \times 7 - 10 \times 2 = 21 - 20 = 1$.
3. **Conclusion** : $1 \neq 0$, donc ces vecteurs ne sont pas colinéaires : $R$, $S$ et $T$ ne sont pas alignés. À l'abscisse $8$, la droite $(RS)$ passe à l'ordonnée $\dfrac{17}{3} \approx 5{,}67$, juste sous $T$ (figure).

::: resultat
Faux : les trois points ne sont pas alignés (déterminant égal à $1$).
:::

::: attention Erreur fréquente
Conclure « à l'œil » sur un dessin : un écart d'un tiers de carreau se voit à peine. Seul le calcul du déterminant permet de trancher.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Trouver un paramètre de colinéarité",
        "partie": _P[4],
        "enonce": r"Dans une base orthonormée, $\vec{u}\,(m\,;6)$ et $\vec{v}\,(2\,;3)$. Pour quelle valeur du réel $m$ ces vecteurs sont-ils colinéaires ?",
        "nature": "nombre",
        "reponses": ["4"],
        "acceptees": ["4"],
        "refusees": ["9", "-4", "12", "1"],
        "tolerance": 0,
        "unite": "",
        "placeholder": "valeur de m",
        "explication": r"""1. **Critère** : $\vec{u}$ et $\vec{v}$ sont colinéaires si et seulement si $\det(\vec{u}, \vec{v}) = 0$.
2. **Calcul** : $\det(\vec{u}, \vec{v}) = m \times 3 - 2 \times 6 = 3m - 12$.
3. **Équation** : $3m - 12 = 0$ donne $m = 4$ ; contrôle : $\vec{u}\,(4\,;6) = 2\vec{v}$ (figure).

::: resultat
$m = 4$.
:::

::: attention Erreur fréquente
Mal croiser les produits : $m \times 2 - 6 \times 3 = 0$ donne $m = 9$, mais $\vec{u}\,(9\,;6)$ n'est pas colinéaire à $\vec{v}\,(2\,;3)$. On multiplie l'abscisse de l'un par l'ordonnée de l'autre.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Colinéaires, et dans quel sens ?",
        "partie": _P[4],
        "enonce": r"Dans une base orthonormée, associer chaque couple de vecteurs à sa description.",
        "gauche": [
            r"$\vec{u}\,(4\,;-6)$ et $\vec{v}\,(-2\,;3)$",
            r"$\vec{u}\,(1\,;2)$ et $\vec{v}\,(3\,;6)$",
            r"$\vec{u}\,(2\,;1)$ et $\vec{v}\,(-1\,;2)$",
            r"$\vec{u} = \vec{0}$ et $\vec{v}\,(5\,;-2)$",
        ],
        "droite": [
            "colinéaires, de sens contraires",
            "colinéaires, de même sens",
            "non colinéaires",
            "colinéaires, car l'un des deux est nul",
        ],
        "explication": r"""1. **$(4\,;-6)$ et $(-2\,;3)$** : déterminant $4 \times 3 - (-2) \times (-6) = 12 - 12 = 0$, et $\vec{v} = -\dfrac{1}{2}\vec{u}$ : coefficient négatif, sens contraires.
2. **$(1\,;2)$ et $(3\,;6)$** : $1 \times 6 - 3 \times 2 = 0$, et $\vec{v} = 3\vec{u}$ : coefficient positif, même sens.
3. **$(2\,;1)$ et $(-1\,;2)$** : $2 \times 2 - (-1) \times 1 = 5 \neq 0$ : non colinéaires, les directions sont différentes (figure).
4. **$\vec{0}$ et $(5\,;-2)$** : $\vec{0} = 0 \times \vec{v}$ : le vecteur nul est colinéaire à tout vecteur.

::: resultat
Sens contraires ; même sens ; non colinéaires ; colinéaires car l'un est nul.
:::

::: attention Erreur fréquente
S'arrêter au déterminant pour le sens : $\det = 0$ dit seulement « colinéaires ». C'est le signe du coefficient $k$ tel que $\vec{v} = k\vec{u}$ qui dit si le sens est le même ou contraire.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Les réflexes du chapitre",
        "partie": _P[5],
        "enonce": r"$A$, $B$, $C$ et $D$ sont des points d'un repère orthonormé. Cocher les affirmations vraies.",
        "choix": [
            r"Si $\overrightarrow{AB}$ et $\overrightarrow{AC}$ sont colinéaires, alors $A$, $B$ et $C$ sont alignés",
            r"Si $\det(\overrightarrow{AB}, \overrightarrow{CD}) = 0$, alors $(AB)$ et $(CD)$ sont parallèles et distinctes",
            r"$\overrightarrow{AB}$ a pour coordonnées $(x_A - x_B\,;\,y_A - y_B)$",
            r"Deux vecteurs de même norme sont égaux",
            r"Si $\overrightarrow{AB} = \overrightarrow{DC}$, alors $ABCD$ est un parallélogramme",
        ],
        "bonnes": [0, 4],
        "explication": r"""1. **Alignement** : c'est la propriété du cours : vrai.
2. **Parallèles ou confondues** : un déterminant nul donne des droites parallèles, éventuellement confondues ; pour savoir, on teste si $C$ est sur $(AB)$ : faux.
3. **Arrivée moins départ** : $\overrightarrow{AB}\,(x_B - x_A\,;\,y_B - y_A)$ ; la formule proposée donne $\overrightarrow{BA}$ : faux.
4. **La norme ne suffit pas** : $(3\,;4)$ et $(5\,;0)$ ont la même norme $5$, mais pas la même direction : faux.
5. **Ordre des lettres** : $\overrightarrow{AB} = \overrightarrow{DC}$ : en suivant $A \to B \to C \to D$, les côtés $[AB]$ et $[DC]$ sont opposés, parallèles, de même longueur et de même sens : $ABCD$ est un parallélogramme : vrai (figure).

::: resultat
Vraies : la colinéarité de $\overrightarrow{AB}$ et $\overrightarrow{AC}$ donne l'alignement ; $\overrightarrow{AB} = \overrightarrow{DC}$ donne le parallélogramme $ABCD$.
:::

::: attention Erreur fréquente
Oublier le cas « confondues » : deux droites dont le déterminant est nul peuvent être une seule et même droite.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Égalité de vecteurs et somme",
        "intro": "Reconnaître un vecteur égal, un parallélogramme, la somme et le milieu, la relation de Chasles, un parallélogramme et son centre.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Produit par un réel et coordonnées",
        "intro": "Placer un point, sens et norme d'un multiple, décomposer un vecteur, calculer une distance, calculer avec des coordonnées.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Déterminant et réflexes",
        "intro": "Calculer un déterminant, tester un alignement, trouver un paramètre, colinéaires et sens, les réflexes du chapitre.",
        "duree": 8,
        "parties": _P[4:6],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
