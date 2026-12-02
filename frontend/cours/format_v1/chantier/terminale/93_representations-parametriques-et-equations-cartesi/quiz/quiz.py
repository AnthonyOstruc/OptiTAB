# -*- coding: utf-8 -*-
"""Quiz du chapitre « Représentations paramétriques et équations cartésiennes » (Terminale, notion 93) : 3 quiz + épreuve.

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (schémas 3D contrôlés). Vérifications : verif_quiz.py.
Parties = sections du cours (cours_168.txt) : I, II + III, IV, V, VI, VII. Autres données que le cours.
"""

_CHAPITRE = {
    "notion": 93,
    "titre": "Représentations paramétriques et équations cartésiennes",
    "parties": [
        "Représentation paramétrique d'une droite",
        "Droite et plan",
        "Positions de deux droites",
        "Deux plans",
        "Projeté orthogonal",
        "Méthodes du bac",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : droites, droite et plan
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Écrire une représentation",
        "partie": "Représentation paramétrique d'une droite",
        "enonce": r"Une représentation paramétrique de la droite $d$ passant par $A(2\,;-1\,;0)$ et dirigée par $\vec{u}\,(1\,;3\,;-2)$ est ($t \in \mathbb{R}$) :",
        "choix": [
            r"$x = 2 + t$, $y = -1 + 3t$, $z = -2t$",
            r"$x = 1 + 2t$, $y = 3 - t$, $z = -2$",
            r"$x = 2 + t$, $y = -1 + 3t$, $z = t$",
            r"$x = 2t$, $y = -t$, $z = 0$",
        ],
        "bonne": 0,
        "explication": r"""$x = x_A + a\,t$, $y = y_A + b\,t$, $z = z_A + c\,t$ : les termes constants sont les coordonnées de $A$, les coefficients de $t$ celles de $\vec{u}$.

::: resultat
$d : x = 2 + t$, $y = -1 + 3t$, $z = -2t$, $t \in \mathbb{R}$.
:::

::: attention Erreur fréquente
Échanger le point et le vecteur : les coordonnées du **point** sont les constantes, celles du **vecteur** multiplient $t$.
:::""",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Tester un point",
        "partie": "Représentation paramétrique d'une droite",
        "enonce": r"Le point $B(4\,;5\,;-4)$ appartient à la droite $d : x = 2 + t$, $y = -1 + 3t$, $z = -2t$.",
        "reponse": True,
        "explication": r"""On cherche un **même** $t$ pour les trois coordonnées.

- $x$ : $4 = 2 + t$ donne $t = 2$ ;
- $y$ : $-1 + 3 \times 2 = 5$ ✓ ;
- $z$ : $-2 \times 2 = -4$ ✓.

::: resultat
Vrai : $B \in d$, avec le paramètre $t = 2$.
:::

::: attention Erreur fréquente
Ne tester qu'une équation : il faut que la valeur de $t$ trouvée convienne aux **trois**.
:::""",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Intersection droite-plan",
        "partie": "Droite et plan",
        "enonce": r"La droite $d : x = 2 + t$, $y = -1 + 3t$, $z = -2t$ coupe le plan $\mathcal{P} : x + y + z = 7$ en un point $I$. Donner l'abscisse $x$ de $I$.",
        "nature": "nombre",
        "reponses": ["5"],
        "placeholder": "un nombre",
        "acceptees": ["5", "5,0", "2+3"],
        "refusees": ["3", "7", "8", "2"],
        "explication": r"""On remplace $x$, $y$, $z$ dans l'équation du plan :

$$
\begin{aligned}
(2 + t) + (-1 + 3t) + (-2t) &= 7 \\
2t + 1 &= 7 \\
t &= 3
\end{aligned}
$$

On reporte $t = 3$ : $x = 5$, $y = 8$, $z = -6$.

::: resultat
$I(5\,;8\,;-6)$ : son abscisse vaut $5$.
:::

::: attention Erreur fréquente
Répondre $3$ : c'est le **paramètre** de $I$, pas son abscisse ; on reporte $t$ dans la représentation.
:::""",
    },
    {
        "id": "a4",
        "type": "multi",
        "niveau": "Entraînement",
        "theme": "Droite parallèle à un plan",
        "partie": "Droite et plan",
        "enonce": r"$d$ est dirigée par $\vec{u}\,(1\,;3\,;-2)$. Cocher les plans **parallèles** à $d$ (strictement parallèles ou contenant $d$).",
        "choix": [
            r"$x + y + 2z = 5$",
            r"$3x - y = 0$",
            r"$x + 3y - 2z = 1$",
            r"$z = 4$",
            r"$2x - 2y - 2z + 1 = 0$",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""$d$ est parallèle au plan si $\vec{u} \cdot \vec{n} = 0$ ($\vec{n}$ normal au plan).

- $(1\,;1\,;2)$ : $1 + 3 - 4 = 0$ ✓.
- $(3\,;-1\,;0)$ : $3 - 3 + 0 = 0$ ✓.
- $(1\,;3\,;-2)$ : $1 + 9 + 4 = 14 \neq 0$ ; ici $\vec{u} = \vec{n}$, la droite est même **orthogonale** au plan.
- $(0\,;0\,;1)$ : $-2 \neq 0$, sécants.
- $(2\,;-2\,;-2)$ : $2 - 6 + 4 = 0$ ✓.

::: resultat
Parallèles à $d$ : $x + y + 2z = 5$, $3x - y = 0$ et $2x - 2y - 2z + 1 = 0$.
:::

::: attention Erreur fréquente
Confondre : $\vec{u}$ **colinéaire** à $\vec{n}$ donne une droite orthogonale au plan, pas parallèle.
:::""",
    },
    {
        "id": "a5",
        "type": "ordre",
        "niveau": "Approfondissement",
        "theme": "Méthode de l'intersection",
        "partie": "Droite et plan",
        "enonce": r"Remettre dans l'ordre la recherche de l'intersection de $d : x = 1 + t$, $y = 2t$, $z = 3 - t$ et du plan $\mathcal{P} : x + y + z = 10$.",
        "etapes": [
            r"$\vec{u}\,(1\,;2\,;-1)$ et $\vec{n}\,(1\,;1\,;1)$ : $\vec{u} \cdot \vec{n} = 2 \neq 0$, donc $d$ et $\mathcal{P}$ sont sécants.",
            r"On remplace : $(1 + t) + 2t + (3 - t) = 10$.",
            r"$2t + 4 = 10$, donc $t = 3$.",
            r"Le point d'intersection est $I(4\,;6\,;0)$.",
        ],
        "explication": r"""Méthode : on vérifie d'abord que la droite et le plan sont sécants, puis on reporte la représentation paramétrique dans l'équation du plan, on trouve $t$, et on revient aux coordonnées.

::: resultat
$d \cap \mathcal{P} = \{I(4\,;6\,;0)\}$
:::

::: attention Erreur fréquente
S'arrêter à $t = 3$ : la question demande un **point**, on reporte $t$ dans les trois coordonnées.
:::""",
    },

    # ================================================================ quiz 2 : deux droites, deux plans
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Droites non coplanaires",
        "partie": "Positions de deux droites",
        "enonce": r"Dans le cube $ABCDEFGH$ (figure), les droites $(AB)$ et $(CG)$ sont :",
        "figure": "b1_enonce",
        "choix": [r"non coplanaires", r"parallèles", r"sécantes", r"confondues"],
        "bonne": 0,
        "explication": r"""- Pas parallèles : $(AB)$ est horizontale (direction $\overrightarrow{AB}$), $(CG)$ est verticale (direction $\overrightarrow{AE}$).
- Pas sécantes : $(AB)$ est dans la face du bas à l'avant, $(CG)$ est l'arête verticale arrière droite ; elles n'ont aucun point commun.

::: resultat
$(AB)$ et $(CG)$ sont non coplanaires : aucun plan ne les contient toutes les deux.
:::

::: attention Erreur fréquente
Croire que deux droites sans point commun sont forcément parallèles : c'est vrai dans le plan, **pas** dans l'espace.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Plans parallèles",
        "partie": "Deux plans",
        "enonce": r"Les plans $x + 2y - z = 1$ et $-2x - 4y + 2z = 5$ sont parallèles.",
        "reponse": True,
        "explication": r"""Vecteurs normaux : $\vec{n}_1\,(1\,;2\,;-1)$ et $\vec{n}_2\,(-2\,;-4\,;2) = -2\,\vec{n}_1$ : ils sont colinéaires.

Les plans sont même **strictement** parallèles : en multipliant la première équation par $-2$, on obtient $-2x - 4y + 2z = -2$, et $-2 \neq 5$.

::: resultat
Vrai : les plans sont parallèles (et distincts).
:::""",
    },
    {
        "id": "b3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Deux droites sécantes",
        "partie": "Positions de deux droites",
        "enonce": r"$d_1 : x = 1 + t$, $y = t$, $z = 2 + t$ et $d_2 : x = s$, $y = 3 - s$, $z = 1 + s$. Remettre dans l'ordre l'étude de leur position.",
        "etapes": [
            r"$\vec{u}_1\,(1\,;1\,;1)$ et $\vec{u}_2\,(1\,;-1\,;1)$ ne sont pas colinéaires.",
            r"On cherche $t$ et $s$ tels que $1 + t = s$, $t = 3 - s$ et $2 + t = 1 + s$.",
            r"Les deux premières équations donnent $t = 1$ et $s = 2$.",
            r"La troisième est vérifiée ($3 = 3$) : $d_1$ et $d_2$ sont sécantes en $(2\,;1\,;3)$.",
        ],
        "explication": r"""Méthode : vecteurs directeurs non colinéaires, puis système avec **deux paramètres différents** ; on résout avec deux équations et on teste la troisième.

::: resultat
$d_1$ et $d_2$ sont sécantes au point $(2\,;1\,;3)$.
:::

::: attention Erreur fréquente
Utiliser le même paramètre pour les deux droites : un point commun n'a pas, en général, le même paramètre sur chacune.
:::""",
    },
    {
        "id": "b4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Droite d'intersection",
        "partie": "Deux plans",
        "enonce": r"Les plans $x + y + z = 4$ et $x - y = 0$ se coupent selon une droite. Pour les points de cette droite, exprimer $z$ en fonction de $x$.",
        "nature": "expression",
        "variable": "x",
        "reponses": ["4-2x"],
        "placeholder": "une expression en x",
        "acceptees": ["4-2x", "-2x+4", "4-2*x", "2(2-x)"],
        "refusees": ["4-x", "2x-4", "4+2x", "4", "-2x"],
        "explication": r"""$x - y = 0$ donne $y = x$. Puis $x + y + z = 4$ donne $x + x + z = 4$.

::: resultat
$z = 4 - 2x$ : en posant $x = t$, la droite d'intersection est $x = t$, $y = t$, $z = 4 - 2t$ ($t \in \mathbb{R}$).
:::

::: attention Erreur fréquente
Oublier que $y$ vaut aussi $x$ (on trouverait $z = 4 - x$).
:::""",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Vrai ou faux",
        "partie": "Positions de deux droites",
        "enonce": r"Cocher les affirmations **vraies** (dans l'espace).",
        "choix": [
            r"Deux droites non coplanaires n'ont aucun point commun.",
            r"Deux droites sans point commun sont parallèles.",
            r"Deux plans non parallèles se coupent selon une droite.",
            r"$x + y = 1$ est l'équation d'une droite.",
        ],
        "bonnes": [0, 2],
        "explication": r"""- Vrai : si elles avaient un point commun, elles seraient dans un même plan.
- Faux : elles peuvent être non coplanaires (exemple du cube).
- Vrai : vecteurs normaux non colinéaires, plans sécants selon une droite.
- Faux : dans l'espace, une équation $ax + by + cz + d = 0$ définit un **plan** (ici de vecteur normal $(1\,;1\,;0)$).

::: resultat
Vraies : « non coplanaires $\Rightarrow$ aucun point commun » et « plans non parallèles $\Rightarrow$ sécants selon une droite ».
:::

::: attention Erreur fréquente
Transposer la géométrie plane : dans l'espace, une seule équation décrit un plan, et deux droites peuvent ne pas se couper sans être parallèles.
:::""",
    },

    # ================================================================ quiz 3 : projeté orthogonal, méthodes du bac
    {
        "id": "c1",
        "type": "associer",
        "niveau": "Découverte",
        "theme": "Segment, demi-droite, droite",
        "partie": "Méthodes du bac",
        "enonce": r"$M$ est défini par $\overrightarrow{PM} = t\,\overrightarrow{PQ}$. Associer chaque ensemble de valeurs de $t$ à ce que décrit $M$.",
        "gauche": [r"$t \in \mathbb{R}$", r"$t \in [0\,;1]$", r"$t \in [0\,;+\infty[$", r"$t = \dfrac{1}{2}$"],
        "droite": [r"la droite $(PQ)$", r"le segment $[PQ]$", r"la demi-droite $[PQ)$", r"le milieu de $[PQ]$"],
        "explication": r"""- $t = 0$ donne $P$ et $t = 1$ donne $Q$ : entre les deux, on parcourt le segment.
- $t \ge 0$ : on part de $P$ dans la direction de $Q$, sans limite : demi-droite $[PQ)$.
- $t$ quelconque : toute la droite ; $t = \frac{1}{2}$ : le milieu.

::: resultat
$\mathbb{R} \to (PQ)$ ; $[0\,;1] \to [PQ]$ ; $[0\,;+\infty[ \to [PQ)$ ; $\frac{1}{2} \to$ milieu.
:::

::: attention Erreur fréquente
Penser qu'un point d'intersection avec la **droite** $(PQ)$ est forcément sur l'arête $[PQ]$ : il faut vérifier $0 \le t \le 1$.
:::""",
    },
    {
        "id": "c2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Distance à un plan",
        "partie": "Projeté orthogonal",
        "enonce": r"Calculer la distance de l'origine $O$ au plan $\mathcal{P} : 2x - y + 2z - 18 = 0$ (repère orthonormé).",
        "nature": "nombre",
        "reponses": ["6"],
        "placeholder": "un nombre",
        "acceptees": ["6", "6,0", "18/3"],
        "refusees": ["18", "2", "3", "9"],
        "explication": r"""La droite passant par $O$ dirigée par $\vec{n}\,(2\,;-1\,;2)$ : $x = 2k$, $y = -k$, $z = 2k$. Dans l'équation de $\mathcal{P}$ : $4k + k + 4k - 18 = 0$, soit $k = 2$.

Donc $H(4\,;-2\,;4)$ et $OH = \sqrt{16 + 4 + 16} = \sqrt{36}$.

::: resultat
La distance de $O$ à $\mathcal{P}$ vaut $OH = 6$.
:::

::: attention Erreur fréquente
Répondre $18$ (la constante) ou $k = 2$ : la distance est la longueur $OH$.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Reconnaître une même droite",
        "partie": "Méthodes du bac",
        "enonce": r"$d : x = 2 - t$, $y = 1 + 2t$, $z = 3t$ ($t \in \mathbb{R}$). Une autre représentation paramétrique de $d$ est ($s \in \mathbb{R}$) :",
        "choix": [
            r"$x = 1 + s$, $y = 3 - 2s$, $z = 3 - 3s$",
            r"$x = 2 + s$, $y = 1 + 2s$, $z = 3s$",
            r"$x = 2 - 2s$, $y = 1 + 4s$, $z = 1 + 6s$",
            r"$x = 2 - s$, $y = 1 + 2s$, $z = 3 + 3s$",
        ],
        "bonne": 0,
        "explication": r"""Il faut un vecteur colinéaire à $(-1\,;2\,;3)$ **et** un point de $d$.

- Première : $(1\,;-2\,;-3) = -(-1\,;2\,;3)$ ✓, et $(1\,;3\,;3)$ est le point de $d$ de paramètre $t = 1$ ✓.
- Deuxième : $(1\,;2\,;3)$ n'est pas colinéaire à $(-1\,;2\,;3)$.
- Troisième et quatrième : vecteur correct, mais les points $(2\,;1\,;1)$ et $(2\,;1\,;3)$ ne sont pas sur $d$ (avec $x = 2$, il faut $t = 0$, donc $z = 0$).

::: resultat
$x = 1 + s$, $y = 3 - 2s$, $z = 3 - 3s$ décrit la même droite.
:::

::: attention Erreur fréquente
Ne vérifier que le vecteur directeur : deux droites parallèles distinctes ont aussi des vecteurs colinéaires.
:::""",
    },
    {
        "id": "c4",
        "type": "qcm",
        "niveau": "Approfondissement",
        "theme": "Plan et arête",
        "partie": "Méthodes du bac",
        "enonce": r"Cube $ABCDEFGH$ d'arête $1$, repère $\left(A\,;\overrightarrow{AB}, \overrightarrow{AD}, \overrightarrow{AE}\right)$. Le plan $\mathcal{P} : 2x + z - 2 = 0$ coupe l'arête $[EF]$ :",
        "choix": [r"en son milieu", r"en $E$", r"en $F$", r"il ne la coupe pas"],
        "bonne": 0,
        "explication": r"""Les points de $[EF]$ sont $M(t\,;0\,;1)$ avec $t \in [0\,;1]$. Dans l'équation : $2t + 1 - 2 = 0$, soit $t = \dfrac{1}{2} \in [0\,;1]$.

De même, $\mathcal{P}$ passe par $B$, par $C$ et par le milieu de $[HG]$ : la section du cube est un rectangle.

::: resultat
$\mathcal{P}$ coupe $[EF]$ en son milieu $I\left(\frac{1}{2}\,;0\,;1\right)$.
:::

::: attention Erreur fréquente
Oublier de vérifier que $t \in [0\,;1]$ : sinon le point est sur la droite $(EF)$, mais hors de l'arête.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Projeté sur une droite",
        "partie": "Projeté orthogonal",
        "enonce": r"$d : x = t$, $y = 2t$, $z = 2t$, dirigée par $\vec{u}\,(1\,;2\,;2)$, et $M(0\,;9\,;0)$. $H$ est le projeté orthogonal de $M$ sur $d$. Cocher les affirmations **vraies**.",
        "choix": [
            r"$H(2\,;4\,;4)$",
            r"$\overrightarrow{MH} \cdot \vec{u} = 0$",
            r"$MH = 3\sqrt{5}$",
            r"$\overrightarrow{MH}$ est colinéaire à $\vec{u}$",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""$H(t\,;2t\,;2t)$ et $\overrightarrow{MH}\,(t\,;2t - 9\,;2t)$ : $\overrightarrow{MH} \cdot \vec{u} = t + 4t - 18 + 4t = 9t - 18 = 0$, donc $t = 2$.

$H(2\,;4\,;4)$, $\overrightarrow{MH}\,(2\,;-5\,;4)$ et $MH = \sqrt{4 + 25 + 16} = \sqrt{45} = 3\sqrt{5}$.

$\overrightarrow{MH}$ est **orthogonal** à $\vec{u}$, pas colinéaire.

::: resultat
Vraies : $H(2\,;4\,;4)$, $\overrightarrow{MH} \cdot \vec{u} = 0$ et $MH = 3\sqrt{5}$.
:::

::: attention Erreur fréquente
Confondre avec le projeté sur un **plan**, où $\overrightarrow{MH}$ est colinéaire au vecteur normal.
:::""",
    },
]

# Quiz 4 « Épreuve de synthèse » (consigne du 2026-12-02) : fichier exercice.py, dans le même dossier
import importlib.util as _ilu
from pathlib import Path as _Path
_spec = _ilu.spec_from_file_location("exercice93", _Path(__file__).with_name("exercice.py"))
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Droites et intersection avec un plan",
        "intro": "Écrire et lire une représentation paramétrique, tester un point, couper une droite et un plan.",
        "duree": 6,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Deux droites, deux plans",
        "intro": "Droites parallèles, sécantes ou non coplanaires ; plans parallèles ou sécants selon une droite.",
        "duree": 7,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Projetés et méthodes du bac",
        "intro": "Segment ou demi-droite, distance à un plan, même droite, plan qui coupe une arête, projeté sur une droite.",
        "duree": 7,
        "parties": _P[4:6],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
