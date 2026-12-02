# -*- coding: utf-8 -*-
"""Quiz du chapitre « Nombres complexes et géométrie » (maths expertes, notion 564).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py (calcul exact sympy ; ensembles testés par balayage).
Saisies : des réels (rayon, mesure d'angle avec la touche π, partie réelle) : la saisie du site ne lit pas i.
Parties = sections du cours (cours_566.txt) ; autres données que le cours et les exercices.
"""

_CHAPITRE = {
    "notion": 564,
    "titre": "Nombres complexes et géométrie",
    "parties": [
        "Affixes, distances et milieux",
        "Cercles, médiatrices et ensembles de points",
        "Angles et configurations",
        "Transformations du plan",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : affixes, ensembles de points
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Milieu",
        "partie": "Affixes, distances et milieux",
        "enonce": r"$A$ et $B$ ont pour affixes $2 - \mathrm{i}$ et $-4 + 3\mathrm{i}$. Le milieu de $[AB]$ a pour affixe :",
        "choix": [r"$-1 + \mathrm{i}$", r"$-6 + 4\mathrm{i}$", r"$-2 + 2\mathrm{i}$", r"$3 - 2\mathrm{i}$"],
        "bonne": 0,
        "explication": r"""$z_I = \dfrac{z_A + z_B}{2} = \dfrac{(2 - \mathrm{i}) + (-4 + 3\mathrm{i})}{2} = \dfrac{-2 + 2\mathrm{i}}{2}$.

::: resultat
Le milieu a pour affixe $-1 + \mathrm{i}$.
:::

::: attention Erreur fréquente
Oublier de diviser par $2$ ($-2 + 2\mathrm{i}$), ou calculer la différence $z_B - z_A = -6 + 4\mathrm{i}$, affixe du vecteur $\overrightarrow{AB}$.
:::""",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Distance",
        "partie": "Affixes, distances et milieux",
        "enonce": r"Avec $A(1 + \mathrm{i})$ et $B(4 + 5\mathrm{i})$, on a $AB = 5$.",
        "reponse": True,
        "explication": r"""$AB = |z_B - z_A| = |3 + 4\mathrm{i}| = \sqrt{9 + 16} = 5$.

::: resultat
Vrai.
:::

::: attention Erreur fréquente
Calculer $|z_B| - |z_A|$ : on prend le module de la **différence**.
:::""",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Reconnaître un cercle",
        "partie": "Cercles, médiatrices et ensembles de points",
        "enonce": r"L'ensemble des points $M(z)$ tels que $|2z + 4 - 6\mathrm{i}| = 10$ est un cercle. Donner son rayon.",
        "nature": "nombre",
        "reponses": ["5"],
        "placeholder": "un réel",
        "acceptees": ["5", "10/2"],
        "refusees": ["10", "20", "2", "√10"],
        "explication": r"""On met $2$ en facteur pour faire apparaître $|z - \omega|$ :

$$|2z + 4 - 6\mathrm{i}| = 2\,|z - (-2 + 3\mathrm{i})| = 10 \iff |z - (-2 + 3\mathrm{i})| = 5$$

::: resultat
Cercle de centre $\Omega(-2 + 3\mathrm{i})$ et de rayon $5$.
:::

::: attention Erreur fréquente
Répondre $10$ sans mettre $2$ en facteur, ou lire le centre avec le mauvais signe.
:::""",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Ensembles de points",
        "partie": "Cercles, médiatrices et ensembles de points",
        "enonce": r"Associer chaque condition sur $z$ à l'ensemble des points $M(z)$ correspondant.",
        "gauche": [r"$|z - 2\mathrm{i}| = 3$", r"$|z + 1| = |z - 3|$", r"$\arg(z - 1) = \dfrac{\pi}{2}\ [2\pi]$", r"$|z - 1 + \mathrm{i}| \leqslant 2$"],
        "droite": [
            r"le cercle de centre $(0\,;2)$ et de rayon $3$",
            r"la droite d'équation $x = 1$",
            r"la demi-droite verticale d'origine $(1\,;0)$, vers le haut, privée de ce point",
            r"le disque de centre $(1\,;-1)$ et de rayon $2$",
        ],
        "explication": r"""- $|z - \omega| = r$ : cercle de centre $\Omega$.
- $|z - (-1)| = |z - 3|$ : médiatrice de $[AB]$ avec $A(-1)$ et $B(3)$, la droite $x = 1$.
- $\arg(z - 1) = \frac{\pi}{2}$ : demi-droite d'origine $(1\,;0)$, dirigée par $\mathrm{e}^{\mathrm{i}\frac{\pi}{2}} = \mathrm{i}$, sans son origine.
- $|z - (1 - \mathrm{i})| \leqslant 2$ : disque de centre $(1\,;-1)$.

::: resultat
Cercle ; médiatrice $x = 1$ ; demi-droite ; disque.
:::

::: attention Erreur fréquente
Lire $|z - 1 + \mathrm{i}|$ comme un centre $(1\,;1)$ : $z - 1 + \mathrm{i} = z - (1 - \mathrm{i})$.
:::""",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Parallélogramme et ensembles",
        "partie": "Affixes, distances et milieux",
        "enonce": r"Cocher les affirmations **vraies**.",
        "choix": [
            r"$ABCD$ est un parallélogramme si et seulement si $d = a + c - b$.",
            r"Avec $A(1)$, $B(3 + \mathrm{i})$ et $C(2 + 4\mathrm{i})$, le point $D(3\mathrm{i})$ complète le parallélogramme $ABCD$.",
            r"$|z + 2 - \mathrm{i}| = 1$ est l'équation du cercle de centre $(2\,;-1)$.",
            r"L'ensemble des points tels que $\arg(z) = \dfrac{\pi}{4}\ [2\pi]$ contient $O$.",
            r"L'ensemble des points tels que $|z - \mathrm{i}| = |z + \mathrm{i}|$ est l'axe réel.",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""- $\overrightarrow{AB} = \overrightarrow{DC} \iff b - a = c - d \iff d = a + c - b$.
- $d = 1 + (2 + 4\mathrm{i}) - (3 + \mathrm{i}) = 3\mathrm{i}$.
- Faux : $|z - (-2 + \mathrm{i})| = 1$, le centre est $(-2\,;1)$.
- Faux : $0$ n'a pas d'argument, $O$ est exclu.
- Médiatrice du segment d'extrémités $\mathrm{i}$ et $-\mathrm{i}$ : l'axe réel.

::: resultat
Vraies : la caractérisation du parallélogramme, le point $D(3\mathrm{i})$, et la médiatrice (axe réel).
:::""",
        "figure_corrige": "a5_corrige",
    },

    # ================================================================ quiz 2 : angles et configurations
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Quotient imaginaire pur",
        "partie": "Angles et configurations",
        "enonce": r"$A$, $B$, $C$ sont distincts. Si $\dfrac{c - a}{b - a}$ est un imaginaire pur non nul, alors :",
        "choix": [r"$(AB) \perp (AC)$", r"$A$, $B$, $C$ sont alignés", r"$ABC$ est isocèle en $A$", r"$ABC$ est équilatéral"],
        "bonne": 0,
        "explication": r"""$\arg\left(\dfrac{c - a}{b - a}\right) = \left(\overrightarrow{AB}, \overrightarrow{AC}\right)$, et un imaginaire pur non nul a pour argument $\pm\frac{\pi}{2}$.

::: resultat
L'angle $\left(\overrightarrow{AB}, \overrightarrow{AC}\right)$ est droit : $(AB) \perp (AC)$.
:::

::: attention Erreur fréquente
Confondre avec « réel » (alignement) ou « module $1$ » (isocèle).
:::""",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Triangle équilatéral",
        "partie": "Angles et configurations",
        "enonce": r"Si $\dfrac{c - a}{b - a} = \mathrm{e}^{\mathrm{i}\frac{\pi}{3}}$, alors le triangle $ABC$ est équilatéral.",
        "reponse": True,
        "explication": r"""Module $1$ : $AC = AB$ ; argument $\frac{\pi}{3}$ : l'angle en $A$ mesure $60°$. Un triangle isocèle avec un angle de $60°$ au sommet est équilatéral.

::: resultat
Vrai.
:::""",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Mesurer un angle",
        "partie": "Angles et configurations",
        "enonce": r"$A(1 + \mathrm{i})$, $B(3 + \mathrm{i})$ et $C(-1 + 3\mathrm{i})$. Donner la mesure principale de l'angle orienté $\left(\overrightarrow{AB}, \overrightarrow{AC}\right)$.",
        "nature": "nombre",
        "reponses": ["3π/4"],
        "placeholder": "par exemple π/3",
        "acceptees": ["3π/4", "3pi/4"],
        "refusees": ["π/4", "-3π/4", "π/2", "-π/4"],
        "explication": r"""$b - a = 2$ et $c - a = -2 + 2\mathrm{i}$, donc

$$\frac{c - a}{b - a} = -1 + \mathrm{i} = \sqrt{2}\,\mathrm{e}^{\mathrm{i}\frac{3\pi}{4}}$$

($\cos\theta = -\frac{\sqrt{2}}{2}$ et $\sin\theta = \frac{\sqrt{2}}{2}$).

::: resultat
$\left(\overrightarrow{AB}, \overrightarrow{AC}\right) = \dfrac{3\pi}{4}\ [2\pi]$ (et $AC = \sqrt{2}\,AB$).
:::

::: attention Erreur fréquente
Inverser le quotient ($\frac{b - a}{c - a}$ donne $-\frac{3\pi}{4}$) : le vecteur du dénominateur est le **premier** de l'angle.
:::""",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Nature d'un triangle",
        "partie": "Angles et configurations",
        "enonce": r"$A(1)$, $B(4 + \mathrm{i})$ et $C(3\mathrm{i})$. Remettre dans l'ordre l'étude du triangle $ABC$.",
        "etapes": [
            r"$b - a = 3 + \mathrm{i}$ et $c - a = -1 + 3\mathrm{i}$",
            r"$\dfrac{c - a}{b - a} = \dfrac{(-1 + 3\mathrm{i})(3 - \mathrm{i})}{3^2 + 1^2}$",
            r"$\dfrac{c - a}{b - a} = \dfrac{10\mathrm{i}}{10} = \mathrm{i}$",
            r"Module $1$ et argument $\frac{\pi}{2}$ : $ABC$ est rectangle isocèle en $A$",
        ],
        "explication": r"""Affixes des vecteurs, quotient mis sous forme algébrique avec le conjugué du dénominateur, puis interprétation du module et de l'argument.

::: resultat
$\dfrac{c - a}{b - a} = \mathrm{i}$ : $AC = AB$ et $\left(\overrightarrow{AB}, \overrightarrow{AC}\right) = \frac{\pi}{2}$.
:::

::: attention Erreur fréquente
Conclure « rectangle » sans le module : c'est le module $1$ qui donne « isocèle ».
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le quotient (c − a)/(b − a)",
        "partie": "Angles et configurations",
        "enonce": r"$A$, $B$, $C$ sont distincts et $q = \dfrac{c - a}{b - a}$. Cocher les affirmations **vraies**.",
        "choix": [
            r"$A$, $B$, $C$ sont alignés si et seulement si $q$ est réel.",
            r"$\arg(q) = \left(\overrightarrow{AC}, \overrightarrow{AB}\right)\ [2\pi]$.",
            r"$|q| = \dfrac{AC}{AB}$.",
            r"Avec $A(0)$, $B(1)$, $C(2)$, $q = 2$ : les points sont alignés.",
            r"Si $|q| = 1$, alors $ABC$ est équilatéral.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""- Argument $0$ ou $\pi$ : vecteurs colinéaires.
- Faux : $\arg(q) = \left(\overrightarrow{AB}, \overrightarrow{AC}\right)$.
- $|q| = \frac{|c - a|}{|b - a|}$.
- $q = \frac{2}{1}$ est réel.
- Faux : $|q| = 1$ donne seulement $AB = AC$ (isocèle en $A$).

::: resultat
Vraies : l'alignement, le module $\frac{AC}{AB}$, et l'exemple $q = 2$.
:::""",
    },

    # ================================================================ quiz 3 : transformations
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Translation",
        "partie": "Transformations du plan",
        "enonce": r"La transformation d'écriture complexe $z' = z + 3 - \mathrm{i}$ est :",
        "choix": [r"la translation de vecteur d'affixe $3 - \mathrm{i}$", r"la translation de vecteur d'affixe $-3 + \mathrm{i}$",
                  r"une rotation", r"une homothétie de rapport $3$"],
        "bonne": 0,
        "explication": r"""$z' = z + b$ : on ajoute la même affixe $b$ à tous les points.

::: resultat
Translation de vecteur d'affixe $3 - \mathrm{i}$.
:::

::: attention Erreur fréquente
Changer le signe : le vecteur a pour affixe $z' - z = 3 - \mathrm{i}$.
:::""",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Homothétie",
        "partie": "Transformations du plan",
        "enonce": r"L'homothétie de centre $O$ et de rapport $-2$ a pour écriture complexe $z' = -2z$.",
        "reponse": True,
        "explication": r"""$z' - \omega = k(z - \omega)$ avec $\omega = 0$ et $k = -2$.

::: resultat
Vrai.
:::""",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Centre d'une homothétie",
        "partie": "Transformations du plan",
        "enonce": r"La transformation $z' = 3z - 4 + 2\mathrm{i}$ est une homothétie. Donner la partie réelle de l'affixe de son centre.",
        "nature": "nombre",
        "reponses": ["2"],
        "placeholder": "un réel",
        "acceptees": ["2", "4/2"],
        "refusees": ["-4", "4", "-2", "3"],
        "explication": r"""Le centre est le point **invariant** : $\omega = 3\omega - 4 + 2\mathrm{i} \iff 2\omega = 4 - 2\mathrm{i} \iff \omega = 2 - \mathrm{i}$.

::: resultat
Centre $\Omega(2 - \mathrm{i})$ : partie réelle $2$. On a bien $z' - \omega = 3(z - \omega)$, homothétie de rapport $3$.
:::

::: attention Erreur fréquente
Prendre le point d'affixe $b = -4 + 2\mathrm{i}$ pour centre : c'est l'image de $O$, pas le point invariant.
:::""",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Écritures complexes",
        "partie": "Transformations du plan",
        "enonce": r"Associer chaque transformation à son écriture complexe.",
        "gauche": [
            r"rotation de centre $O$ et d'angle $\frac{\pi}{2}$",
            r"rotation de centre $\Omega(1)$ et d'angle $\pi$",
            r"homothétie de centre $\Omega(\mathrm{i})$ et de rapport $3$",
            r"translation de vecteur d'affixe $2 - \mathrm{i}$",
        ],
        "droite": [r"$z' = \mathrm{i}z$", r"$z' = -z + 2$", r"$z' = 3z - 2\mathrm{i}$", r"$z' = z + 2 - \mathrm{i}$"],
        "explication": r"""- $z' = \mathrm{e}^{\mathrm{i}\frac{\pi}{2}}z = \mathrm{i}z$ ;
- $z' - 1 = \mathrm{e}^{\mathrm{i}\pi}(z - 1) = -(z - 1)$, donc $z' = -z + 2$ ;
- $z' - \mathrm{i} = 3(z - \mathrm{i})$, donc $z' = 3z - 2\mathrm{i}$ ;
- $z' = z + 2 - \mathrm{i}$.

::: resultat
$\mathrm{i}z$ ; $-z + 2$ ; $3z - 2\mathrm{i}$ ; $z + 2 - \mathrm{i}$.
:::

::: attention Erreur fréquente
Écrire $z' = \mathrm{e}^{\mathrm{i}\theta}z + \omega$ pour une rotation de centre $\Omega \neq O$ : c'est $z' - \omega = \mathrm{e}^{\mathrm{i}\theta}(z - \omega)$.
:::""",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Reconnaître une rotation",
        "partie": "Transformations du plan",
        "enonce": r"On considère la transformation $f$ d'écriture complexe $z' = -\mathrm{i}z + 2 + 2\mathrm{i}$. Cocher les affirmations **vraies**.",
        "choix": [
            r"$f$ est la rotation de centre $\Omega(2)$ et d'angle $-\dfrac{\pi}{2}$.",
            r"L'image de $O$ par $f$ est le point d'affixe $2 + 2\mathrm{i}$.",
            r"L'image d'un cercle de rayon $3$ par $f$ est un cercle de rayon $3$.",
            r"Le centre de $f$ est le point d'affixe $2 + 2\mathrm{i}$.",
            r"$f$ est une homothétie de rapport $-\mathrm{i}$.",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""- Point invariant : $\omega(1 + \mathrm{i}) = 2 + 2\mathrm{i}$, donc $\omega = 2$ ; $|-\mathrm{i}| = 1$ et $\arg(-\mathrm{i}) = -\frac{\pi}{2}$.
- $z = 0$ donne $z' = 2 + 2\mathrm{i}$.
- Une rotation conserve les distances.
- Faux : $2 + 2\mathrm{i}$ est l'image de $O$ ; le centre est le point invariant $2$.
- Faux : le rapport d'une homothétie est un **réel**.

::: resultat
Vraies : la rotation de centre $\Omega(2)$ d'angle $-\frac{\pi}{2}$, l'image de $O$, et la conservation du rayon.
:::""",
    },
]

# Quiz 4 « Épreuve de synthèse » (consigne du 2026-12-02) : fichier exercice.py, dans le même dossier
import importlib.util as _ilu
from pathlib import Path as _Path
_spec = _ilu.spec_from_file_location("exercice564", _Path(__file__).with_name("exercice.py"))
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Affixes et ensembles de points",
        "intro": "Milieux, distances, parallélogrammes, cercles, médiatrices et demi-droites.",
        "duree": 7,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Angles et configurations",
        "intro": "Le quotient (c − a)/(b − a) : alignement, orthogonalité, triangles isocèles et équilatéraux.",
        "duree": 8,
        "parties": [_P[2]],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Transformations du plan",
        "intro": "Translations, homothéties, rotations : écritures complexes et éléments caractéristiques.",
        "duree": 8,
        "parties": [_P[3]],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
