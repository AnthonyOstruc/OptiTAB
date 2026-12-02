# -*- coding: utf-8 -*-
"""Quiz 4 « Épreuve de synthèse » du chapitre « Nombres complexes et géométrie » (notion 564).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
r : rotation de centre Ω(1 + 2i), d'angle −π/2 : z' = −iz − 1 + 3i ; A(3 + 2i), B = r(A) = 1, C = r(B) = −1 + 2i,
D = r(C) = 1 + 4i : carré ABCD de centre Ω, de côté 2√2. Vérifications : verif_quiz.py.
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : un carré construit par une rotation",
    "intro": "Une épreuve type bac en 8 questions : écriture complexe d'une rotation, images de points, distances, quotient et nature d'un quadrilatère.",
    "duree": 25,
    "parties": [
        "Affixes, distances et milieux",
        "Cercles, médiatrices et ensembles de points",
        "Angles et configurations",
        "Transformations du plan",
    ],
    "contexte": r"""Dans le plan complexe, on considère les points $\Omega(1 + 2\mathrm{i})$ et $A(3 + 2\mathrm{i})$, et la rotation $r$ de centre $\Omega$ et d'angle $-\dfrac{\pi}{2}$.

On note $B = r(A)$, $C = r(B)$ et $D = r(C)$, d'affixes $b$, $c$, $d$.""",
    "contexte_figure": "ex_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Écriture complexe",
            "partie": "Transformations du plan",
            "enonce": r"L'écriture complexe de $r$ est :",
            "choix": [r"$z' = -\mathrm{i}z - 1 + 3\mathrm{i}$", r"$z' = -\mathrm{i}z + 1 + 2\mathrm{i}$",
                      r"$z' = \mathrm{i}z + 3 + \mathrm{i}$", r"$z' = -\mathrm{i}z - 1 - 3\mathrm{i}$"],
            "bonne": 0,
            "explication": r"""$z' - \omega = \mathrm{e}^{-\mathrm{i}\frac{\pi}{2}}(z - \omega)$ avec $\mathrm{e}^{-\mathrm{i}\frac{\pi}{2}} = -\mathrm{i}$ :

$$
\begin{aligned}
z' &= -\mathrm{i}\big(z - (1 + 2\mathrm{i})\big) + 1 + 2\mathrm{i} \\
&= -\mathrm{i}z + \mathrm{i} - 2 + 1 + 2\mathrm{i}
\end{aligned}
$$

::: resultat
$z' = -\mathrm{i}z - 1 + 3\mathrm{i}$.
:::

::: attention Erreur fréquente
Écrire $z' = -\mathrm{i}z + \omega$ (centre traité comme une translation), ou prendre $\mathrm{e}^{\mathrm{i}\frac{\pi}{2}} = \mathrm{i}$ (mauvais sens).
:::""",
        },
        {
            "id": "x2",
            "type": "saisie",
            "niveau": "Découverte",
            "theme": "Image de A",
            "partie": "Transformations du plan",
            "enonce": r"Donner la partie réelle de $b$, affixe de $B = r(A)$.",
            "nature": "nombre",
            "reponses": ["1"],
            "placeholder": "un réel",
            "acceptees": ["1"],
            "refusees": ["3", "-1", "0", "2"],
            "explication": r"""$b = -\mathrm{i}(3 + 2\mathrm{i}) - 1 + 3\mathrm{i} = -3\mathrm{i} + 2 - 1 + 3\mathrm{i} = 1$.

(Géométriquement : $A$ est à $2$ unités à droite de $\Omega$ ; un quart de tour dans le sens indirect l'amène $2$ unités en dessous, au point $(1\,;0)$.)

::: resultat
$b = 1$ : partie réelle $1$ (et partie imaginaire $0$).
:::

::: attention Erreur fréquente
Oublier que $-\mathrm{i} \times 2\mathrm{i} = -2\mathrm{i}^2 = 2$.
:::""",
        },
        {
            "id": "x3",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "Deux quarts de tour",
            "partie": "Transformations du plan",
            "enonce": r"$C$ est le symétrique de $A$ par rapport à $\Omega$.",
            "reponse": True,
            "explication": r"""Deux quarts de tour de centre $\Omega$ font un demi-tour : $c - \omega = (-\mathrm{i})^2(a - \omega) = -(a - \omega)$.

Ainsi $c = 2\omega - a = 2 + 4\mathrm{i} - 3 - 2\mathrm{i} = -1 + 2\mathrm{i}$, et $\Omega$ est le milieu de $[AC]$.

::: resultat
Vrai : $C(-1 + 2\mathrm{i})$.
:::""",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Une distance",
            "partie": "Affixes, distances et milieux",
            "enonce": r"Calculer la distance $AB$ (valeur exacte).",
            "nature": "nombre",
            "reponses": ["2√2"],
            "placeholder": "valeur exacte",
            "acceptees": ["2√2", "√8", "2sqrt(2)"],
            "refusees": ["2", "4", "√2", "8"],
            "explication": r"""$AB = |b - a| = |1 - 3 - 2\mathrm{i}| = |-2 - 2\mathrm{i}| = \sqrt{4 + 4}$.

::: resultat
$AB = 2\sqrt{2}$.
:::

::: attention Erreur fréquente
Calculer $\Omega A = 2$ : c'est le rayon du cercle de centre $\Omega$, pas le côté $AB$.
:::""",
        },
        {
            "id": "x5",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Nature de ABCD",
            "partie": "Angles et configurations",
            "enonce": r"On a trouvé $d = 1 + 4\mathrm{i}$. Remettre dans l'ordre la démonstration : $ABCD$ est un carré.",
            "etapes": [
                r"$b - a = -2 - 2\mathrm{i}$ et $d - a = -2 + 2\mathrm{i}$",
                r"$\dfrac{d - a}{b - a} = \dfrac{-2 + 2\mathrm{i}}{-2 - 2\mathrm{i}}$",
                r"On multiplie par le conjugué $-2 + 2\mathrm{i}$ : $\dfrac{d - a}{b - a} = \dfrac{-8\mathrm{i}}{8} = -\mathrm{i}$",
                r"Module $1$ et argument $-\frac{\pi}{2}$ : $ABD$ est rectangle isocèle en $A$",
                r"De plus $a + c = b + d = 2 + 4\mathrm{i}$ : $ABCD$ est un parallélogramme, donc un carré",
            ],
            "explication": r"""Un parallélogramme qui a un angle droit et deux côtés consécutifs égaux est un carré.

::: resultat
$ABCD$ est un carré de centre $\Omega$ et de côté $2\sqrt{2}$.
:::

::: attention Erreur fréquente
S'arrêter au triangle rectangle isocèle : il faut aussi justifier que $ABCD$ est un parallélogramme.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Centre du carré",
            "partie": "Affixes, distances et milieux",
            "enonce": r"Le centre du carré $ABCD$ (milieu commun des diagonales) a pour affixe :",
            "choix": [r"$1 + 2\mathrm{i}$", r"$2 + 4\mathrm{i}$", r"$1 + \mathrm{i}$", r"$3\mathrm{i}$"],
            "bonne": 0,
            "explication": r"""$\dfrac{a + c}{2} = \dfrac{(3 + 2\mathrm{i}) + (-1 + 2\mathrm{i})}{2} = \dfrac{2 + 4\mathrm{i}}{2}$.

::: resultat
$1 + 2\mathrm{i}$ : c'est $\Omega$, le centre de la rotation.
:::

::: attention Erreur fréquente
Oublier de diviser par $2$ ($2 + 4\mathrm{i}$ est la somme $a + c$).
:::""",
        },
        {
            "id": "x7",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Propriétés de la rotation",
            "partie": "Cercles, médiatrices et ensembles de points",
            "enonce": r"Cocher les affirmations **vraies**.",
            "choix": [
                r"$\Omega A = \Omega B = \Omega C = \Omega D = 2$.",
                r"Les points $A$, $B$, $C$, $D$ sont sur le cercle d'équation $|z - 1 - 2\mathrm{i}| = 2$.",
                r"$r \circ r$ est la symétrie de centre $\Omega$.",
                r"$r(\Omega) = O$.",
                r"$A$, $B$ et $\Omega$ sont alignés.",
            ],
            "bonnes": [0, 1, 2],
            "explication": r"""- Une rotation de centre $\Omega$ conserve la distance à $\Omega$ : $\Omega A = |2| = 2$.
- C'est la traduction de $\Omega M = 2$.
- Deux quarts de tour : rotation d'angle $-\pi$, la symétrie de centre $\Omega$.
- Faux : le centre est invariant, $r(\Omega) = \Omega$.
- Faux : l'angle $\left(\overrightarrow{\Omega A}, \overrightarrow{\Omega B}\right)$ est droit.

::: resultat
Vraies : les distances égales à $2$, le cercle de centre $\Omega$, et $r \circ r$.
:::""",
        },
        {
            "id": "x8",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Aire du carré",
            "partie": "Affixes, distances et milieux",
            "enonce": r"Donner l'aire du carré $ABCD$.",
            "nature": "nombre",
            "reponses": ["8"],
            "placeholder": "un réel",
            "acceptees": ["8", "(2√2)^2"],
            "refusees": ["4", "16", "2√2", "2"],
            "explication": r"""Aire $= AB^2 = (2\sqrt{2})^2 = 8$.

Autre méthode : les diagonales mesurent $AC = 4$, et l'aire d'un carré vaut $\frac{AC^2}{2} = \frac{16}{2}$.

::: resultat
L'aire vaut $8$.
:::

::: attention Erreur fréquente
Prendre le rayon $\Omega A = 2$ comme côté (aire $4$).
:::""",
        },
    ],
}
