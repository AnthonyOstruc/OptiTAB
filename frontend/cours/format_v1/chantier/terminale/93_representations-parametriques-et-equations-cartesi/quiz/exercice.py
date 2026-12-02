# -*- coding: utf-8 -*-
"""Quiz 4 « Épreuve de synthèse » du chapitre « Représentations paramétriques et équations cartésiennes » (notion 93).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Cube d'arête 1, plan (ACF) : x - y - z = 0, droite (HB), K(2/3 ; 1/3 ; 1/3) (autre exemple que (AG) et (BDE) du cours).
Vérifications : verif_quiz.py. Figure du contexte : sans K (pas de réponse).
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : une droite et un plan dans le cube",
    "intro": "Une épreuve type bac en 8 questions : représentation paramétrique, équation de plan, intersection, orthogonalité, distance et position d'une droite.",
    "duree": 25,
    "parties": [
        "Représentation paramétrique d'une droite",
        "Droite et plan",
        "Projeté orthogonal",
        "Méthodes du bac",
    ],
    "contexte": r"""$ABCDEFGH$ est un cube d'arête $1$. On se place dans le repère orthonormé $\left(A\,;\overrightarrow{AB}, \overrightarrow{AD}, \overrightarrow{AE}\right)$ :

$$A(0\,;0\,;0),\ B(1\,;0\,;0),\ C(1\,;1\,;0),$$

$$F(1\,;0\,;1),\ H(0\,;1\,;1).$$

On étudie la droite $(HB)$ et le plan $(ACF)$.""",
    "contexte_figure": "ex_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Représentation de (HB)",
            "partie": "Représentation paramétrique d'une droite",
            "enonce": r"Une représentation paramétrique de la droite $(HB)$ est ($t \in \mathbb{R}$) :",
            "choix": [
                r"$x = t$, $y = 1 - t$, $z = 1 - t$",
                r"$x = t$, $y = 1 + t$, $z = 1 + t$",
                r"$x = 1 - t$, $y = t$, $z = 1 - t$",
                r"$x = t$, $y = t$, $z = t$",
            ],
            "bonne": 0,
            "explication": r"""$(HB)$ passe par $H(0\,;1\,;1)$ et est dirigée par $\overrightarrow{HB}\,(1\,;-1\,;-1)$.

Contrôle : $t = 0$ donne $H$, $t = 1$ donne $B(1\,;0\,;0)$.

::: resultat
$(HB) : x = t$, $y = 1 - t$, $z = 1 - t$, $t \in \mathbb{R}$.
:::

::: attention Erreur fréquente
Prendre $\overrightarrow{BH}$ avec le point $H$ sans changer les signes, ou décrire la droite $(AG)$ ($x = y = z = t$).
:::""",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Équation de (ACF)",
            "partie": "Droite et plan",
            "enonce": r"Le plan $(ACF)$ a pour équation $x - y - z = 0$.",
            "reponse": True,
            "explication": r"""$\overrightarrow{AC}\,(1\,;1\,;0)$ et $\overrightarrow{AF}\,(1\,;0\,;1)$ ne sont pas colinéaires : $A$, $C$, $F$ définissent un plan.

$A$ : $0 - 0 - 0 = 0$ ; $C$ : $1 - 1 - 0 = 0$ ; $F$ : $1 - 0 - 1 = 0$. Les trois points vérifient l'équation.

::: resultat
Vrai : $(ACF) : x - y - z = 0$, de vecteur normal $\vec{n}\,(1\,;-1\,;-1)$.
:::""",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Paramètre du point d'intersection",
            "partie": "Droite et plan",
            "enonce": r"La droite $(HB)$ coupe le plan $(ACF)$ en un point $K$. Donner le paramètre $t$ de $K$ dans la représentation $x = t$, $y = 1 - t$, $z = 1 - t$.",
            "nature": "nombre",
            "reponses": ["2/3"],
            "placeholder": "valeur exacte",
            "acceptees": ["2/3", "4/6"],
            "refusees": ["1/3", "3/2", "2", "0"],
            "explication": r"""On reporte dans l'équation du plan :

$$
\begin{aligned}
t - (1 - t) - (1 - t) &= 0 \\
3t - 2 &= 0
\end{aligned}
$$

::: resultat
$t = \dfrac{2}{3}$
:::""",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Coordonnées de K",
            "partie": "Droite et plan",
            "enonce": r"Les coordonnées du point $K$ sont :",
            "choix": [
                r"$\left(\dfrac{2}{3}\,;\dfrac{1}{3}\,;\dfrac{1}{3}\right)$",
                r"$\left(\dfrac{1}{3}\,;\dfrac{1}{3}\,;\dfrac{1}{3}\right)$",
                r"$\left(\dfrac{1}{3}\,;\dfrac{2}{3}\,;\dfrac{2}{3}\right)$",
                r"$\left(\dfrac{2}{3}\,;\dfrac{2}{3}\,;\dfrac{1}{3}\right)$",
            ],
            "bonne": 0,
            "explication": r"""Avec $t = \frac{2}{3}$ : $x = \frac{2}{3}$, $y = 1 - \frac{2}{3} = \frac{1}{3}$, $z = \frac{1}{3}$.

Contrôle dans l'équation : $\frac{2}{3} - \frac{1}{3} - \frac{1}{3} = 0$.

::: resultat
$K\left(\dfrac{2}{3}\,;\dfrac{1}{3}\,;\dfrac{1}{3}\right)$
:::

::: attention Erreur fréquente
Échanger $t$ et $1 - t$ (on obtient $\left(\frac{1}{3}\,;\frac{2}{3}\,;\frac{2}{3}\right)$, qui n'est pas dans le plan).
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "Orthogonalité",
            "partie": "Projeté orthogonal",
            "enonce": r"La droite $(HB)$ est orthogonale au plan $(ACF)$.",
            "reponse": True,
            "explication": r"""$\overrightarrow{HB}\,(1\,;-1\,;-1)$ est colinéaire (égal) au vecteur normal $\vec{n}\,(1\,;-1\,;-1)$ de $(ACF)$.

::: resultat
Vrai : $(HB) \perp (ACF)$, donc $K$ est le projeté orthogonal de $H$ (et de $B$) sur le plan $(ACF)$.
:::""",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Distance de H au plan",
            "partie": "Projeté orthogonal",
            "enonce": r"En déduire la distance du point $H$ au plan $(ACF)$ (valeur exacte).",
            "nature": "nombre",
            "reponses": ["2sqrt(3)/3"],
            "placeholder": "valeur exacte",
            "acceptees": ["2sqrt(3)/3", "2/sqrt(3)", "2√3/3", "sqrt(4/3)"],
            "refusees": ["2/3", "sqrt(3)", "sqrt(3)/3", "2"],
            "explication": r"""$K$ est le projeté orthogonal de $H$ : $\overrightarrow{HK} = \frac{2}{3}\overrightarrow{HB}$, donc

$$HK = \frac{2}{3} \times \|\overrightarrow{HB}\| = \frac{2}{3}\sqrt{3}$$

::: resultat
La distance de $H$ à $(ACF)$ vaut $\dfrac{2\sqrt{3}}{3} \approx 1{,}15$.
:::

::: attention Erreur fréquente
Répondre $t = \frac{2}{3}$ : il faut multiplier par la longueur $HB = \sqrt{3}$ de la diagonale.
:::""",
        },
        {
            "id": "x7",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Position de (DG)",
            "partie": "Droite et plan",
            "enonce": r"Avec $D(0\,;1\,;0)$ et $G(1\,;1\,;1)$, la droite $(DG)$ est :",
            "choix": [
                r"strictement parallèle au plan $(ACF)$",
                r"incluse dans le plan $(ACF)$",
                r"sécante au plan $(ACF)$",
                r"orthogonale au plan $(ACF)$",
            ],
            "bonne": 0,
            "explication": r"""$\overrightarrow{DG}\,(1\,;0\,;1)$ et $\vec{n}\,(1\,;-1\,;-1)$ : $\overrightarrow{DG} \cdot \vec{n} = 1 + 0 - 1 = 0$, donc $(DG)$ est parallèle au plan.

$D$ donne $0 - 1 - 0 = -1 \neq 0$ : $D$ n'est pas dans le plan.

::: resultat
$(DG)$ est strictement parallèle à $(ACF)$ (elle est d'ailleurs parallèle à $(AF)$).
:::

::: attention Erreur fréquente
Conclure « incluse » dès que $\vec{u} \cdot \vec{n} = 0$ : il faut encore tester un point de la droite.
:::""",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Synthèse",
            "partie": "Méthodes du bac",
            "enonce": r"Cocher les affirmations **vraies**.",
            "choix": [
                r"$K$ est le centre de gravité du triangle $ACF$.",
                r"Le triangle $ACF$ est équilatéral.",
                r"La distance de $B$ au plan $(ACF)$ vaut $\dfrac{\sqrt{3}}{3}$.",
                r"Le plan $(ACF)$ coupe l'arête $[EH]$.",
            ],
            "bonnes": [0, 1, 2],
            "explication": r"""- Centre de gravité : $\left(\frac{0 + 1 + 1}{3}\,;\frac{0 + 1 + 0}{3}\,;\frac{0 + 0 + 1}{3}\right) = K$.
- $AC = CF = AF = \sqrt{2}$ : diagonales de faces du cube.
- $B$ se projette aussi en $K$ : $BK = \frac{1}{3}\sqrt{3} = \frac{\sqrt{3}}{3}$.
- $[EH]$ : points $(0\,;t\,;1)$, d'où $0 - t - 1 = 0$, soit $t = -1 \notin [0\,;1]$.

::: resultat
Vraies : $K$ centre de gravité, $ACF$ équilatéral, distance de $B$ au plan $\frac{\sqrt{3}}{3}$.
:::

::: attention Erreur fréquente
Conclure qu'une arête est coupée dès qu'on trouve un paramètre : il faut $0 \le t \le 1$.
:::""",
        },
    ],
}
