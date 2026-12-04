# -*- coding: utf-8 -*-
"""Quiz du chapitre « Géométrie repérée dans le plan » (mathématiques Première, notion 159).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (repères quadrillés au pas de 1, droites découpées au cadre par calcul, projetés,
cercles et points d'intersection calculés). Vérifications : verif_quiz.py. Parties = sections du cours (cours_159.txt).
Données différentes du cours, des exercices et de la fiche : 2x − 5y + 1 = 0, A(−4;1) et n(4;−1), 3x + 7y − 10 = 0,
x − 6y + 2 = 0, 3x − 2y + 6 = 0 ; (x + 2)² + (y − 1)² = 49, M(−2;3) sur 2x − y − 3 = 0, M(5;4) et x + y − 3 = 0,
x² + y² − 4x + 10y − 7 = 0, (x + 1)² + (y − 3)² = 20 et A(1;7) ; médiatrice de A(−3;1), B(1;5), diamètre
A(−1;−2), B(7;4), x − 2y + 10 = 0 et (x + 1)² + (y − 2)² = 5, A(0;−1), B(2;3), C(6;1), x² + y² = 10 et y = x − 2 ;
épreuve : antenne-relais Ω(2;3) de portée 5 km et route passant par V(9;2) de vecteur normal n(1;2).
"""

_CHAPITRE = {
    "notion": 159,
    "titre": "Géométrie repérée dans le plan",
    "parties": [
        "Vecteur normal et équation de droite",
        "Projeté orthogonal d’un point sur une droite",
        "Équation d’un cercle",
        "Méthodes et configurations",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : vecteur normal et équation de droite
    {
        "id": "a1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Normal ou directeur ?",
        "partie": _P[0],
        "enonce": r"Le vecteur $\vec{u}\,(2\,;-5)$ est un vecteur directeur de la droite $d : 2x - 5y + 1 = 0$.",
        "reponse": False,
        "explication": r"""1. **Lecture de l'équation** : pour une droite d'équation $ax + by + c = 0$, le vecteur $(a\,;b)$ est **normal** à la droite et le vecteur $(-b\,;a)$ la **dirige**.
2. **Ici** : $a = 2$ et $b = -5$, donc $(2\,;-5)$ est un vecteur normal à $d$ et $(5\,;2)$ est un vecteur directeur.
3. **Contrôle** : $(2\,;-5) \cdot (5\,;2) = 10 - 10 = 0$ : les deux vecteurs sont bien orthogonaux, l'un ne peut pas diriger la droite si l'autre la dirige (figure).

::: resultat
Faux : $\vec{u}\,(2\,;-5)$ est un vecteur **normal** à $d$ ; un vecteur directeur est $(5\,;2)$.
:::

::: attention Erreur fréquente
Confondre vecteur normal et vecteur directeur : les coefficients $(a\,;b)$ de $x$ et de $y$ donnent un vecteur **perpendiculaire** à la droite.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Équation avec un point et un vecteur normal",
        "partie": _P[0],
        "enonce": r"La droite $d$ passe par $A(-4\,;1)$ et admet $\vec{n}\,(4\,;-1)$ pour vecteur normal. Son équation s'écrit $4x - y + c = 0$. Quelle est la valeur de $c$ ?",
        "nature": "nombre",
        "reponses": ["17"],
        "placeholder": "un nombre",
        "acceptees": ["17", "17,0", "34/2"],
        "refusees": ["-17", "15", "-15", "1", "-4"],
        "explication": r"""1. **Méthode** : $M(x\,;y) \in d \iff \overrightarrow{AM} \cdot \vec{n} = 0$, avec $\overrightarrow{AM}\,(x + 4\,;y - 1)$.
2. **Équation** : $4(x + 4) - (y - 1) = 0$, soit $4x + 16 - y + 1 = 0$, c'est-à-dire $4x - y + 17 = 0$.
3. **Contrôle** : $A$ vérifie l'équation : $4 \times (-4) - 1 + 17 = -16 - 1 + 17 = 0$ (figure).

::: resultat
$c = 17$ : $d : 4x - y + 17 = 0$.
:::

::: attention Erreur fréquente
Se tromper de signe en développant $-(y - 1)$ : on obtient $-y + 1$, et non $-y - 1$ (ce qui donnerait $c = 15$).
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Droites perpendiculaires",
        "partie": _P[0],
        "enonce": r"Laquelle de ces droites est perpendiculaire à la droite $d : 3x + 7y - 10 = 0$ ?",
        "choix": [r"$7x - 3y - 4 = 0$", r"$3x + 7y + 4 = 0$", r"$7x + 3y - 10 = 0$", r"$-3x + 7y - 4 = 0$"],
        "bonne": 0,
        "explication": r"""1. **Critère** : deux droites sont perpendiculaires si et seulement si leurs vecteurs normaux sont orthogonaux.
2. **Vecteur normal de $d$** : $\vec{n}\,(3\,;7)$.
3. **Test des propositions** : $(3\,;7) \cdot (7\,;-3) = 21 - 21 = 0$ ; $(3\,;7) \cdot (3\,;7) = 58$ ; $(3\,;7) \cdot (7\,;3) = 42$ ; $(3\,;7) \cdot (-3\,;7) = 40$.
4. **Conclusion** : seule $7x - 3y - 4 = 0$ convient ; les deux droites se coupent à angle droit en $(1\,;1)$ (figure).

::: resultat
$7x - 3y - 4 = 0$ est perpendiculaire à $d$.
:::

::: attention Erreur fréquente
Choisir $3x + 7y + 4 = 0$ : elle a le **même** vecteur normal que $d$, elle lui est donc parallèle. Échanger $a$ et $b$ ne suffit pas non plus ($7x + 3y$) : il faut aussi changer un signe.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Lire un vecteur directeur",
        "partie": _P[0],
        "enonce": r"Associer chaque droite à l'un de ses vecteurs directeurs.",
        "gauche": [r"$3x + y - 2 = 0$", r"$x - 6y + 2 = 0$", r"$y = 2x + 3$", r"$x = 5$"],
        "droite": [r"$(-1\,;3)$", r"$(6\,;1)$", r"$(1\,;2)$", r"$(0\,;1)$"],
        "explication": r"""1. **Règle** : pour $ax + by + c = 0$, le vecteur $(-b\,;a)$ dirige la droite.
2. **$3x + y - 2 = 0$** : $a = 3$, $b = 1$, d'où $(-1\,;3)$.
3. **$x - 6y + 2 = 0$** : $a = 1$, $b = -6$, d'où $(6\,;1)$.
4. **$y = 2x + 3$** : elle s'écrit $2x - y + 3 = 0$, d'où $(1\,;2)$ ; on retrouve « $1$ en abscisse, le coefficient directeur $2$ en ordonnée ».
5. **$x = 5$** : $a = 1$, $b = 0$, d'où $(0\,;1)$ : la droite est verticale.

::: resultat
$(-1\,;3)$ ; $(6\,;1)$ ; $(1\,;2)$ ; $(0\,;1)$, dans l'ordre des droites.
:::

::: attention Erreur fréquente
Prendre $(a\,;b)$, qui est un vecteur **normal**, ou oublier le signe moins de $(-b\,;a)$ : pour $3x + y - 2 = 0$, $(1\,;3)$ ne dirige pas la droite.
:::""",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Tout lire sur une équation",
        "partie": _P[0],
        "enonce": r"On considère la droite $d : 3x - 2y + 6 = 0$ et le point $A(-2\,;0)$. Cocher les affirmations justes.",
        "choix": [
            r"$\vec{n}\,(-6\,;4)$ est un vecteur normal à $d$",
            r"$\vec{u}\,(2\,;3)$ est un vecteur directeur de $d$",
            r"$A$ appartient à $d$",
            r"$d$ est parallèle à la droite $2x + 3y = 0$",
            r"$d$ coupe l'axe des ordonnées au point $(0\,;-3)$",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Vecteur normal** : $(3\,;-2)$ est normal à $d$, ainsi que tout vecteur colinéaire non nul, comme $(-6\,;4) = -2\,(3\,;-2)$.
2. **Vecteur directeur** : $(-b\,;a) = (2\,;3)$ dirige $d$.
3. **Point $A$** : $3 \times (-2) - 2 \times 0 + 6 = 0$, donc $A \in d$.
4. **Parallèle ?** La droite $2x + 3y = 0$ a pour vecteur normal $(2\,;3)$, et $(3\,;-2) \cdot (2\,;3) = 6 - 6 = 0$ : elle est **perpendiculaire** à $d$, pas parallèle.
5. **Axe des ordonnées** : pour $x = 0$, $-2y + 6 = 0$, donc $y = 3$ : le point est $(0\,;3)$, pas $(0\,;-3)$ (figure).

::: resultat
Justes : $\vec{n}\,(-6\,;4)$ normal, $\vec{u}\,(2\,;3)$ directeur, $A \in d$.
:::

::: attention Erreur fréquente
Croire qu'un vecteur normal est unique : tout multiple non nul de $(3\,;-2)$ convient. Et pour l'ordonnée à l'origine, ne pas oublier de diviser par $-2$ avec son signe.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : projeté orthogonal et équation d'un cercle
    {
        "id": "b1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Centre et rayon",
        "partie": _P[2],
        "enonce": r"L'équation $(x + 2)^2 + (y - 1)^2 = 49$ est celle du cercle de centre $(2\,;-1)$ et de rayon $7$.",
        "reponse": False,
        "explication": r"""1. **Forme de référence** : le cercle de centre $\Omega(a\,;b)$ et de rayon $r$ a pour équation $(x - a)^2 + (y - b)^2 = r^2$.
2. **Centre** : $(x + 2)^2 = \big(x - (-2)\big)^2$, donc $a = -2$ ; $(y - 1)^2$ donne $b = 1$. Le centre est $\Omega(-2\,;1)$.
3. **Rayon** : $r^2 = 49$, donc $r = 7$ (le rayon de l'affirmation est juste, le centre est faux) (figure).

::: resultat
Faux : c'est le cercle de centre $\Omega(-2\,;1)$ et de rayon $7$.
:::

::: attention Erreur fréquente
Lire le centre avec les signes de l'équation : $(x + 2)^2$ correspond à l'abscisse $-2$, pas $2$.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Coordonnées du projeté",
        "partie": _P[1],
        "enonce": r"Sur la figure, $M(-2\,;3)$ et la droite $d : 2x - y - 3 = 0$. Quel est le projeté orthogonal $H$ de $M$ sur $d$ ?",
        "figure": "b2_enonce",
        "choix": [r"$H(2\,;1)$", r"$H(1\,;-1)$", r"$H(0\,;-3)$", r"$H(-2\,;-7)$"],
        "bonne": 0,
        "explication": r"""1. **Perpendiculaire $\Delta$ à $d$ passant par $M$** : un vecteur directeur de $d$, $\vec{u}\,(1\,;2)$, est normal à $\Delta$, d'où $1(x + 2) + 2(y - 3) = 0$, soit $\Delta : x + 2y - 4 = 0$.
2. **Intersection** : de $d$, on tire $y = 2x - 3$ ; dans $\Delta$ : $x + 2(2x - 3) - 4 = 0$, soit $5x = 10$, donc $x = 2$ et $y = 1$.
3. **Contrôle** : $H(2\,;1)$ est sur $d$ ($4 - 1 - 3 = 0$) et $\overrightarrow{MH}\,(4\,;-2) \cdot \vec{u}\,(1\,;2) = 4 - 4 = 0$ (figure).

::: resultat
$H(2\,;1)$.
:::

::: attention Erreur fréquente
Les trois autres points sont aussi sur $d$, mais $\overrightarrow{MH}$ n'y est pas perpendiculaire. En particulier, $(-2\,;-7)$ est le point de $d$ « à la verticale » de $M$ : ce n'est pas un projeté orthogonal.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Distance d'un point à une droite",
        "partie": _P[1],
        "enonce": r"Remettre dans l'ordre les étapes du calcul de la distance du point $M(5\,;4)$ à la droite $d : x + y - 3 = 0$.",
        "etapes": [
            r"Lire un vecteur directeur de $d$ : $\vec{u}\,(-1\,;1)$",
            r"Écrire la perpendiculaire $\Delta$ à $d$ passant par $M$ : $-x + y + 1 = 0$",
            r"Résoudre le système formé par $d$ et $\Delta$ : $H(2\,;1)$",
            r"Calculer $MH = \sqrt{3^2 + 3^2} = 3\sqrt{2}$",
        ],
        "explication": r"""1. **Vecteur directeur** : pour $x + y - 3 = 0$, $(-b\,;a) = (-1\,;1)$ dirige $d$ ; il est donc normal à la perpendiculaire $\Delta$.
2. **Équation de $\Delta$** (passant par $M$) : $-(x - 5) + (y - 4) = 0$, soit $-x + y + 1 = 0$.
3. **Projeté** : en ajoutant $x + y = 3$ et $-x + y = -1$, on obtient $2y = 2$, d'où $y = 1$ et $x = 2$ : $H(2\,;1)$.
4. **Distance** : $\overrightarrow{MH}\,(-3\,;-3)$, donc $MH = \sqrt{9 + 9} = 3\sqrt{2} \approx 4{,}24$ (figure).

::: resultat
Vecteur directeur, perpendiculaire, projeté, distance : la distance de $M$ à $d$ vaut $3\sqrt{2}$.
:::

::: attention Erreur fréquente
Calculer la distance de $M$ à un point quelconque de $d$, par exemple $P(3\,;0)$ : $MP = \sqrt{20} \approx 4{,}47$. La distance à la droite est la **plus courte**, celle qui passe par le projeté orthogonal $H$.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Compléter les carrés",
        "partie": _P[2],
        "enonce": r"Le cercle $\mathcal{C}$ a pour équation $x^2 + y^2 - 4x + 10y - 7 = 0$. Quel est son rayon ?",
        "nature": "nombre",
        "reponses": ["6"],
        "placeholder": "un nombre",
        "acceptees": ["6", "√36", "6,0"],
        "refusees": ["36", "7", "√7", "√22", "5"],
        "explication": r"""1. **Compléter les carrés** : $x^2 - 4x = (x - 2)^2 - 4$ et $y^2 + 10y = (y + 5)^2 - 25$.
2. **Réécrire** : $(x - 2)^2 - 4 + (y + 5)^2 - 25 - 7 = 0$, soit $(x - 2)^2 + (y + 5)^2 = 36$.
3. **Lire** : centre $\Omega(2\,;-5)$ et $r^2 = 36$, donc $r = 6$ (figure).

::: resultat
Le rayon de $\mathcal{C}$ vaut $6$ (centre $\Omega(2\,;-5)$).
:::

::: attention Erreur fréquente
Répondre $36$ (c'est $r^2$), ou oublier les constantes $-4$ et $-25$ apportées par les carrés : on trouverait alors $r^2 = 7$.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Tangente à un cercle",
        "partie": _P[2],
        "enonce": r"Le cercle $\mathcal{C}$ a pour équation $(x + 1)^2 + (y - 3)^2 = 20$ ; on note $\Omega$ son centre et $A(1\,;7)$. Cocher les affirmations justes.",
        "choix": [
            r"$A$ appartient à $\mathcal{C}$",
            r"$\overrightarrow{\Omega A}\,(2\,;4)$ est un vecteur normal à la tangente en $A$",
            r"La tangente à $\mathcal{C}$ en $A$ a pour équation $x + 2y - 15 = 0$",
            r"La tangente à $\mathcal{C}$ en $A$ a pour équation $2x - y + 5 = 0$",
            r"Le rayon de $\mathcal{C}$ est $20$",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Appartenance** : $(1 + 1)^2 + (7 - 3)^2 = 4 + 16 = 20$, donc $A \in \mathcal{C}$.
2. **Vecteur normal** : la tangente en $A$ est perpendiculaire au rayon $[\Omega A]$, avec $\Omega(-1\,;3)$ et $\overrightarrow{\Omega A}\,(2\,;4)$.
3. **Équation** : $2(x - 1) + 4(y - 7) = 0$, soit $2x + 4y - 30 = 0$, ou encore $x + 2y - 15 = 0$.
4. **Le piège** : $2x - y + 5 = 0$ passe par $\Omega$ et par $A$ : c'est la droite $(\Omega A)$ elle-même, pas la tangente.
5. **Rayon** : $r^2 = 20$, donc $r = \sqrt{20} = 2\sqrt{5}$, et non $20$ (figure).

::: resultat
Justes : $A \in \mathcal{C}$, $\overrightarrow{\Omega A}$ normal à la tangente, tangente $x + 2y - 15 = 0$.
:::

::: attention Erreur fréquente
Prendre $\overrightarrow{\Omega A}$ comme vecteur **directeur** de la tangente : on obtient la droite $(\Omega A)$, perpendiculaire à la tangente.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : méthodes et configurations
    {
        "id": "c1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Équation d'une médiatrice",
        "partie": _P[3],
        "enonce": r"La médiatrice du segment $[AB]$, avec $A(-3\,;1)$ et $B(1\,;5)$, a pour équation $x + y - 2 = 0$.",
        "reponse": True,
        "explication": r"""1. **Méthode** : la médiatrice de $[AB]$ passe par le milieu $I$ de $[AB]$ et admet $\overrightarrow{AB}$ pour vecteur normal.
2. **Milieu et vecteur** : $I\left(\dfrac{-3 + 1}{2}\,;\dfrac{1 + 5}{2}\right) = (-1\,;3)$ et $\overrightarrow{AB}\,(4\,;4)$.
3. **Équation** : $4(x + 1) + 4(y - 3) = 0$, soit $4x + 4y - 8 = 0$, ou encore $x + y - 2 = 0$ (figure).
4. **Contrôle** : $I$ vérifie l'équation ($-1 + 3 - 2 = 0$).

::: resultat
Vrai : la médiatrice de $[AB]$ a pour équation $x + y - 2 = 0$.
:::

::: attention Erreur fréquente
Prendre $\overrightarrow{AB}$ comme vecteur **directeur** : on obtiendrait la droite $(AB)$ elle-même, $x - y + 4 = 0$, et non sa médiatrice.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Cercle de diamètre donné",
        "partie": _P[3],
        "enonce": r"Le cercle de diamètre $[AB]$, avec $A(-1\,;-2)$ et $B(7\,;4)$, a pour équation $(x - 3)^2 + (y - 1)^2 = k$. Quelle est la valeur de $k$ ?",
        "nature": "nombre",
        "reponses": ["25"],
        "placeholder": "un nombre",
        "acceptees": ["25", "5²", "25,0"],
        "refusees": ["5", "100", "10", "50"],
        "explication": r"""1. **Centre** : le milieu de $[AB]$ est $I\left(\dfrac{-1 + 7}{2}\,;\dfrac{-2 + 4}{2}\right) = (3\,;1)$, ce qui correspond bien à $(x - 3)^2 + (y - 1)^2$.
2. **Rayon** : $AB = \sqrt{8^2 + 6^2} = \sqrt{100} = 10$, donc $r = \dfrac{AB}{2} = 5$.
3. **Valeur de $k$** : le membre de droite est $r^2$, donc $k = 25$ (figure).
4. **Contrôle** : $A$ est sur le cercle : $(-1 - 3)^2 + (-2 - 1)^2 = 16 + 9 = 25$.

::: resultat
$k = 25$ : $(x - 3)^2 + (y - 1)^2 = 25$.
:::

::: attention Erreur fréquente
Écrire $k = 5$ (le rayon, pas son carré) ou $k = 100$ (le carré du diamètre) : le membre de droite est le carré du **rayon**.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Position d'une droite et d'un cercle",
        "partie": _P[3],
        "enonce": r"Quelle est la position de la droite $d : x - 2y + 10 = 0$ par rapport au cercle $\mathcal{C} : (x + 1)^2 + (y - 2)^2 = 5$ ?",
        "choix": [
            r"$d$ est tangente à $\mathcal{C}$ en $H(-2\,;4)$",
            r"$d$ coupe $\mathcal{C}$ en deux points",
            r"$d$ ne rencontre pas $\mathcal{C}$",
            r"$d$ passe par le centre de $\mathcal{C}$",
        ],
        "bonne": 0,
        "explication": r"""1. **Méthode** : on compare au rayon $r = \sqrt{5}$ la distance $\Omega H$ du centre $\Omega(-1\,;2)$ à $d$, où $H$ est le projeté de $\Omega$ sur $d$.
2. **Projeté** : $\vec{u}\,(2\,;1)$ dirige $d$ ; la perpendiculaire passant par $\Omega$ est $2(x + 1) + (y - 2) = 0$, soit $y = -2x$. Dans $d$ : $x + 4x + 10 = 0$, donc $x = -2$ et $y = 4$ : $H(-2\,;4)$.
3. **Distance** : $\Omega H = \sqrt{(-1)^2 + 2^2} = \sqrt{5} = r$.
4. **Conclusion** : $d$ est tangente à $\mathcal{C}$ en $H$ (figure).

::: resultat
$d$ est tangente à $\mathcal{C}$ en $H(-2\,;4)$.
:::

::: attention Erreur fréquente
Comparer $\Omega H$ à $r^2 = 5$ au lieu de $r = \sqrt{5}$ : on conclurait à tort que la droite coupe le cercle.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Triangle rectangle et cercle circonscrit",
        "partie": _P[3],
        "enonce": r"On donne $A(0\,;-1)$, $B(2\,;3)$ et $C(6\,;1)$. Cocher les affirmations justes.",
        "choix": [
            r"Le triangle $ABC$ est rectangle en $B$",
            r"Le triangle $ABC$ est rectangle en $A$",
            r"Le centre du cercle circonscrit à $ABC$ est $I(3\,;0)$",
            r"Le rayon du cercle circonscrit à $ABC$ est $\sqrt{10}$",
            r"Le cercle circonscrit a pour équation $(x - 3)^2 + y^2 = 40$",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Angle droit** : $\overrightarrow{BA}\,(-2\,;-4) \cdot \overrightarrow{BC}\,(4\,;-2) = -8 + 8 = 0$ : rectangle en $B$. En revanche, $\overrightarrow{AB}\,(2\,;4) \cdot \overrightarrow{AC}\,(6\,;2) = 12 + 8 = 20 \neq 0$.
2. **Cercle circonscrit** : dans un triangle rectangle, il a pour diamètre l'hypoténuse $[AC]$ ; son centre est le milieu $I(3\,;0)$ de $[AC]$.
3. **Rayon** : $AC = \sqrt{6^2 + 2^2} = \sqrt{40}$, donc $r = \dfrac{\sqrt{40}}{2} = \sqrt{10}$.
4. **Équation** : $(x - 3)^2 + y^2 = 10$, et non $40$ (figure).

::: resultat
Justes : rectangle en $B$, centre $I(3\,;0)$, rayon $\sqrt{10}$.
:::

::: attention Erreur fréquente
Mettre $AC^2 = 40$ dans l'équation : le membre de droite est le carré du **rayon**, $\left(\dfrac{AC}{2}\right)^2 = 10$.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Intersection d'une droite et d'un cercle",
        "partie": _P[3],
        "enonce": r"Le cercle d'équation $x^2 + y^2 = 10$ et la droite d'équation $y = x - 2$ se coupent en deux points $E$ et $F$. Calculer la longueur $EF$ (valeur exacte, ou arrondie au centième).",
        "nature": "nombre",
        "reponses": ["4√2"],
        "placeholder": "par exemple 3√5",
        "tolerance": 0.005,
        "acceptees": ["4√2", "√32", "5,66"],
        "refusees": ["32", "8", "2√2", "4", "√10"],
        "explication": r"""1. **Substitution** : on remplace $y$ par $x - 2$ : $x^2 + (x - 2)^2 = 10$, soit $2x^2 - 4x - 6 = 0$, puis $x^2 - 2x - 3 = 0$.
2. **Racines** : $\Delta = 4 + 12 = 16$, donc $x = \dfrac{2 - 4}{2} = -1$ ou $x = \dfrac{2 + 4}{2} = 3$.
3. **Points** : $E(-1\,;-3)$ et $F(3\,;1)$ (on calcule $y = x - 2$).
4. **Longueur** : $EF = \sqrt{4^2 + 4^2} = \sqrt{32} = 4\sqrt{2} \approx 5{,}66$ (figure).

::: resultat
$EF = 4\sqrt{2} \approx 5{,}66$.
:::

::: attention Erreur fréquente
S'arrêter à $EF^2 = 32$, ou oublier de calculer les ordonnées des points avant la longueur.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

import importlib.util as _ilu  # noqa: E402
from pathlib import Path as _Path  # noqa: E402

_spec = _ilu.spec_from_file_location("exercice_159", _Path(__file__).resolve().parent / "exercice.py")
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Vecteur normal et équation de droite",
        "intro": "Vecteur normal et vecteur directeur, équation avec un point et un vecteur normal, droites perpendiculaires, tout lire sur une équation.",
        "duree": 8,
        "parties": _P[0:1],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Projeté orthogonal et équation d'un cercle",
        "intro": "Centre et rayon, coordonnées d'un projeté, distance d'un point à une droite, compléter les carrés, tangente à un cercle.",
        "duree": 8,
        "parties": _P[1:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Méthodes et configurations",
        "intro": "Médiatrice, cercle de diamètre donné, position d'une droite et d'un cercle, cercle circonscrit, intersection droite-cercle.",
        "duree": 8,
        "parties": _P[3:4],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
