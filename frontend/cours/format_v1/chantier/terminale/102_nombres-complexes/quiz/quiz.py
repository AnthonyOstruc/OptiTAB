# -*- coding: utf-8 -*-
"""Quiz du chapitre « Nombres complexes : point de vue algébrique » (maths expertes, notion 102).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py (calcul exact sympy avec I).
Les saisies demandent des RÉELS (partie réelle, partie imaginaire, coefficient) : la saisie du site ne lit pas i.
Parties = sections du cours (cours_108.txt) ; autres données que le cours et les exercices.
"""

_CHAPITRE = {
    "notion": 102,
    "titre": "Nombres complexes : point de vue algébrique",
    "parties": [
        "Forme algébrique et calculs",
        "Conjugué et quotient",
        "Équations du premier degré",
        "Second degré à coefficients réels",
        "Factorisation et équations polynomiales",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : forme algébrique, conjugué
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Produit",
        "partie": "Forme algébrique et calculs",
        "enonce": r"La forme algébrique de $(3 - 2\mathrm{i})(1 + 4\mathrm{i})$ est :",
        "choix": [r"$11 + 10\mathrm{i}$", r"$-5 + 10\mathrm{i}$", r"$3 - 8\mathrm{i}$", r"$11 - 10\mathrm{i}$"],
        "bonne": 0,
        "explication": r"""On développe, puis on remplace $\mathrm{i}^2$ par $-1$ :

$$
\begin{aligned}
(3 - 2\mathrm{i})(1 + 4\mathrm{i}) &= 3 + 12\mathrm{i} - 2\mathrm{i} - 8\mathrm{i}^2 \\
&= 3 + 10\mathrm{i} + 8
\end{aligned}
$$

::: resultat
$(3 - 2\mathrm{i})(1 + 4\mathrm{i}) = 11 + 10\mathrm{i}$.
:::

::: attention Erreur fréquente
Écrire $-8\mathrm{i}^2 = -8$ (on obtient $-5 + 10\mathrm{i}$) : comme $\mathrm{i}^2 = -1$, $-8\mathrm{i}^2 = +8$.
:::""",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Partie imaginaire",
        "partie": "Forme algébrique et calculs",
        "enonce": r"La partie imaginaire de $4 - 7\mathrm{i}$ est $-7\mathrm{i}$.",
        "reponse": False,
        "explication": r"""Pour $z = x + \mathrm{i}y$ avec $x$ et $y$ réels, $\mathrm{Im}(z) = y$ est un **réel**.

::: resultat
Faux : $\mathrm{Im}(4 - 7\mathrm{i}) = -7$.
:::""",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Binôme de Newton",
        "partie": "Forme algébrique et calculs",
        "enonce": r"Donner la partie imaginaire de $(2 + \mathrm{i})^3$.",
        "nature": "nombre",
        "reponses": ["11"],
        "placeholder": "un nombre réel",
        "acceptees": ["11", "12-1"],
        "refusees": ["2", "13", "-11", "1"],
        "explication": r"""Binôme de Newton avec les coefficients $1$, $3$, $3$, $1$ :

$$
\begin{aligned}
(2 + \mathrm{i})^3 &= 8 + 3 \times 4\mathrm{i} + 3 \times 2\mathrm{i}^2 + \mathrm{i}^3 \\
&= 8 + 12\mathrm{i} - 6 - \mathrm{i} \\
&= 2 + 11\mathrm{i}
\end{aligned}
$$

::: resultat
$\mathrm{Im}\big((2 + \mathrm{i})^3\big) = 11$.
:::

::: attention Erreur fréquente
Oublier que $\mathrm{i}^3 = -\mathrm{i}$ (on trouverait $13$).
:::""",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Conjugué, opposé, inverse",
        "partie": "Conjugué et quotient",
        "enonce": r"On pose $z = 3 + 2\mathrm{i}$. Associer chaque nombre à sa forme algébrique.",
        "gauche": [r"$\overline{z}$", r"$-z$", r"$z\,\overline{z}$", r"$\dfrac{1}{\mathrm{i}}$"],
        "droite": [r"$3 - 2\mathrm{i}$", r"$-3 - 2\mathrm{i}$", r"$13$", r"$-\mathrm{i}$"],
        "explication": r"""- Le conjugué change seulement le signe de la partie imaginaire ; l'opposé change les deux signes.
- $z\,\overline{z} = 3^2 + 2^2 = 13$, un réel positif.
- $\dfrac{1}{\mathrm{i}} = \dfrac{-\mathrm{i}}{\mathrm{i} \times (-\mathrm{i})} = \dfrac{-\mathrm{i}}{1} = -\mathrm{i}$.

::: resultat
$3 - 2\mathrm{i}$ ; $-3 - 2\mathrm{i}$ ; $13$ ; $-\mathrm{i}$. Dans le plan, $\overline{z}$ est le symétrique de $z$ par rapport à l'axe réel, $-z$ son symétrique par rapport à $O$.
:::

::: attention Erreur fréquente
Confondre le conjugué $3 - 2\mathrm{i}$ et l'opposé $-3 - 2\mathrm{i}$.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Propriétés du conjugué",
        "partie": "Conjugué et quotient",
        "enonce": r"Cocher les affirmations **vraies**.",
        "choix": [
            r"Pour tout complexe $z$, $z\,\overline{z}$ est un réel positif.",
            r"Si $z + \overline{z} = 0$, alors $z$ est réel.",
            r"$\dfrac{5}{1 + 2\mathrm{i}} = 1 - 2\mathrm{i}$.",
            r"Pour tout complexe $z$, $\overline{z^3} = \overline{z}^{\,3}$.",
            r"Pour tout complexe $z$, $\overline{z} = -z$.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""- $z\,\overline{z} = x^2 + y^2 \ge 0$.
- Faux : $z + \overline{z} = 2\,\mathrm{Re}(z) = 0$ signifie que $z$ est **imaginaire pur** (par exemple $z = \mathrm{i}$).
- On multiplie par le conjugué du dénominateur : $\dfrac{5(1 - 2\mathrm{i})}{1^2 + 2^2} = 1 - 2\mathrm{i}$.
- Le conjugué d'une puissance est la puissance du conjugué.
- Faux : $\overline{z} = -z$ seulement si $z$ est imaginaire pur ($\overline{1} = 1 \neq -1$).

::: resultat
Vraies : $z\,\overline{z} \ge 0$, le quotient $1 - 2\mathrm{i}$, et $\overline{z^3} = \overline{z}^{\,3}$.
:::""",
    },

    # ================================================================ quiz 2 : équations
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Équation az = b",
        "partie": "Équations du premier degré",
        "enonce": r"La solution de l'équation $(1 + \mathrm{i})z = 2$ est :",
        "choix": [r"$1 - \mathrm{i}$", r"$1 + \mathrm{i}$", r"$2 - 2\mathrm{i}$", r"$-1 + \mathrm{i}$"],
        "bonne": 0,
        "explication": r"""$$z = \frac{2}{1 + \mathrm{i}} = \frac{2(1 - \mathrm{i})}{(1 + \mathrm{i})(1 - \mathrm{i})} = \frac{2(1 - \mathrm{i})}{2}$$

::: resultat
$z = 1 - \mathrm{i}$ (vérification : $(1 + \mathrm{i})(1 - \mathrm{i}) = 1 + 1 = 2$).
:::

::: attention Erreur fréquente
Oublier de multiplier aussi le numérateur par le conjugué $1 - \mathrm{i}$.
:::""",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "z² = −4",
        "partie": "Second degré à coefficients réels",
        "enonce": r"L'équation $z^2 + 4 = 0$ a pour solutions $2\mathrm{i}$ et $-2\mathrm{i}$ dans $\mathbb{C}$.",
        "reponse": True,
        "explication": r"""$(2\mathrm{i})^2 = 4\mathrm{i}^2 = -4$ et $(-2\mathrm{i})^2 = -4$ ; une équation de degré $2$ a au plus $2$ solutions.

::: resultat
Vrai : $z^2 + 4 = (z - 2\mathrm{i})(z + 2\mathrm{i})$.
:::""",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Équation avec le conjugué",
        "partie": "Équations du premier degré",
        "enonce": r"On résout $2z - \overline{z} = 3 + 6\mathrm{i}$ en posant $z = x + \mathrm{i}y$ ($x$ et $y$ réels). Donner $y$.",
        "nature": "nombre",
        "reponses": ["2"],
        "placeholder": "un nombre réel",
        "acceptees": ["2", "6/3"],
        "refusees": ["6", "3", "-2", "1"],
        "explication": r"""$\overline{z} = x - \mathrm{i}y$, donc :

$$2(x + \mathrm{i}y) - (x - \mathrm{i}y) = x + 3\mathrm{i}y$$

On identifie avec $3 + 6\mathrm{i}$ : $x = 3$ et $3y = 6$.

::: resultat
$y = 2$ : la solution est $z = 3 + 2\mathrm{i}$.
:::

::: attention Erreur fréquente
Traiter $2z - \overline{z}$ comme $z$ : quand $\overline{z}$ figure dans l'équation, on passe par $x$ et $y$.
:::""",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Discriminant négatif",
        "partie": "Second degré à coefficients réels",
        "enonce": r"Remettre dans l'ordre la résolution de $z^2 - 6z + 13 = 0$ dans $\mathbb{C}$.",
        "etapes": [
            r"$\Delta = (-6)^2 - 4 \times 1 \times 13 = -16$.",
            r"$\Delta < 0$ : $-\Delta = 16$ et $\sqrt{-\Delta} = 4$.",
            r"$z = \dfrac{6 \pm 4\mathrm{i}}{2}$.",
            r"Les solutions sont $3 - 2\mathrm{i}$ et $3 + 2\mathrm{i}$.",
        ],
        "explication": r"""Si $\Delta < 0$, les solutions sont $\dfrac{-b \pm \mathrm{i}\sqrt{-\Delta}}{2a}$ : elles sont conjuguées.

::: resultat
$z^2 - 6z + 13 = 0 \iff z = 3 - 2\mathrm{i}$ ou $z = 3 + 2\mathrm{i}$.
:::

::: attention Erreur fréquente
Écrire $\sqrt{-16}$ : la racine carrée n'existe que pour les réels positifs.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Second degré dans C",
        "partie": "Second degré à coefficients réels",
        "enonce": r"Cocher les affirmations **vraies**.",
        "choix": [
            r"Si $a$, $b$, $c$ sont réels et $\Delta < 0$, les deux solutions de $az^2 + bz + c = 0$ sont conjuguées.",
            r"Les solutions de $z^2 + 2z + 5 = 0$ sont $-1 + 2\mathrm{i}$ et $-1 - 2\mathrm{i}$.",
            r"Le produit des solutions de $z^2 - 4z + 8 = 0$ vaut $8$.",
            r"On peut écrire $\sqrt{-16} = 4\mathrm{i}$.",
            r"Une équation du second degré à coefficients réels peut avoir une solution réelle et une solution non réelle.",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""- Les solutions sont $\dfrac{-b \pm \mathrm{i}\sqrt{-\Delta}}{2a}$.
- $\Delta = 4 - 20 = -16$ : $z = \dfrac{-2 \pm 4\mathrm{i}}{2} = -1 \pm 2\mathrm{i}$.
- $z_1 z_2 = \dfrac{c}{a} = 8$ (en effet $(2 + 2\mathrm{i})(2 - 2\mathrm{i}) = 8$).
- Faux : $\sqrt{\ }$ n'est définie que sur $[0\,;+\infty[$.
- Faux : les solutions non réelles vont par paires de conjugués.

::: resultat
Vraies : les solutions conjuguées, $-1 \pm 2\mathrm{i}$, et le produit $8$.
:::""",
    },

    # ================================================================ quiz 3 : polynômes
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Factoriser zⁿ − aⁿ",
        "partie": "Factorisation et équations polynomiales",
        "enonce": r"$z^3 - 27 = (z - 3) \times Q(z)$, avec $Q(z) =$",
        "choix": [r"$z^2 + 3z + 9$", r"$z^2 - 3z + 9$", r"$z^2 + 9$", r"$z^2 + 3z - 9$"],
        "bonne": 0,
        "explication": r"""$z^3 - a^3 = (z - a)(z^2 + az + a^2)$ avec $a = 3$.

Vérification : $(z - 3)(z^2 + 3z + 9) = z^3 + 3z^2 + 9z - 3z^2 - 9z - 27 = z^3 - 27$.

::: resultat
$Q(z) = z^2 + 3z + 9$.
:::

::: attention Erreur fréquente
Confondre avec $z^3 + 27 = (z + 3)(z^2 - 3z + 9)$.
:::""",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Nombre de racines",
        "partie": "Factorisation et équations polynomiales",
        "enonce": r"Un polynôme de degré $3$ admet au plus $3$ racines distinctes dans $\mathbb{C}$.",
        "reponse": True,
        "explication": r"""Un polynôme non nul de degré $n$ admet au plus $n$ racines distinctes : chaque racine $a$ permet de factoriser par $z - a$ et fait baisser le degré de $1$.

::: resultat
Vrai.
:::""",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Identification des coefficients",
        "partie": "Factorisation et équations polynomiales",
        "enonce": r"$P(z) = z^3 - 5z^2 + 11z - 15$ vérifie $P(3) = 0$, donc $P(z) = (z - 3)(z^2 + \beta z + \gamma)$. Donner $\gamma$.",
        "nature": "nombre",
        "reponses": ["5"],
        "placeholder": "un nombre réel",
        "acceptees": ["5", "15/3"],
        "refusees": ["-5", "15", "-2", "11"],
        "explication": r"""On développe : $(z - 3)(z^2 + \beta z + \gamma) = z^3 + (\beta - 3)z^2 + (\gamma - 3\beta)z - 3\gamma$.

Par identification : $\beta - 3 = -5$, donc $\beta = -2$ ; $-3\gamma = -15$, donc $\gamma = 5$ (et $\gamma - 3\beta = 5 + 6 = 11$ : la vérification marche).

::: resultat
$\gamma = 5$ : $P(z) = (z - 3)(z^2 - 2z + 5)$, de racines $3$ et $1 \pm 2\mathrm{i}$.
:::

::: attention Erreur fréquente
Oublier la vérification du coefficient restant ($11$) : elle détecte les erreurs d'identification.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Ensembles de solutions",
        "partie": "Factorisation et équations polynomiales",
        "enonce": r"Associer chaque équation à l'ensemble de ses solutions dans $\mathbb{C}$.",
        "gauche": [r"$z^3 = -1$", r"$z^4 = 1$", r"$z^4 + 5z^2 + 4 = 0$", r"$z^4 + 4z^2 = 0$"],
        "droite": [
            r"$\left\{-1\,;\tfrac{1}{2} + \tfrac{\sqrt{3}}{2}\mathrm{i}\,;\tfrac{1}{2} - \tfrac{\sqrt{3}}{2}\mathrm{i}\right\}$",
            r"$\{1\,;-1\,;\mathrm{i}\,;-\mathrm{i}\}$",
            r"$\{\mathrm{i}\,;-\mathrm{i}\,;2\mathrm{i}\,;-2\mathrm{i}\}$",
            r"$\{0\,;2\mathrm{i}\,;-2\mathrm{i}\}$",
        ],
        "explication": r"""- $z^3 + 1 = (z + 1)(z^2 - z + 1)$ ; le trinôme a pour discriminant $-3$ : $z = \frac{1 \pm \mathrm{i}\sqrt{3}}{2}$.
- $z^4 - 1 = (z^2 - 1)(z^2 + 1)$.
- Bicarrée : avec $Z = z^2$, $Z^2 + 5Z + 4 = 0$ donne $Z = -1$ ou $Z = -4$, donc $z = \pm \mathrm{i}$ ou $z = \pm 2\mathrm{i}$.
- $z^4 + 4z^2 = z^2(z^2 + 4)$ : $0$ (racine double) et $\pm 2\mathrm{i}$.

::: resultat
Trois racines pour $z^3 = -1$, quatre pour $z^4 = 1$ et pour la bicarrée, trois racines distinctes pour $z^4 + 4z^2 = 0$.
:::

::: attention Erreur fréquente
Ne garder que les solutions réelles (par exemple seulement $-1$ pour $z^3 = -1$).
:::""",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Racines d'un polynôme",
        "partie": "Factorisation et équations polynomiales",
        "enonce": r"Cocher les affirmations **vraies**.",
        "choix": [
            r"Si $P$ est à coefficients réels et $P(2 + \mathrm{i}) = 0$, alors $P(2 - \mathrm{i}) = 0$.",
            r"$\mathrm{i}$ est une racine de $z^3 + z^2 + z + 1$.",
            r"Un polynôme de degré $3$ à coefficients réels a au moins une racine réelle.",
            r"Si $P(a) = 0$, alors $P(z) = (z + a)Q(z)$.",
            r"L'équation $z^4 = -4$ n'a pas de solution dans $\mathbb{C}$.",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""- Coefficients réels : $P(\overline{z}) = \overline{P(z)}$, donc $P(2 - \mathrm{i}) = \overline{0} = 0$.
- $\mathrm{i}^3 + \mathrm{i}^2 + \mathrm{i} + 1 = -\mathrm{i} - 1 + \mathrm{i} + 1 = 0$.
- Sur $\mathbb{R}$, $x \mapsto P(x)$ est continue et tend vers $+\infty$ d'un côté et $-\infty$ de l'autre (terme $ax^3$) : par le théorème des valeurs intermédiaires, elle s'annule sur $\mathbb{R}$.
- Faux : on factorise par $z - a$, pas par $z + a$.
- Faux : $z^4 + 4 = (z^2 - 2z + 2)(z^2 + 2z + 2)$ donne $\pm 1 \pm \mathrm{i}$.

::: resultat
Vraies : la racine conjuguée, la racine $\mathrm{i}$, et la racine réelle d'un polynôme de degré $3$.
:::""",
    },
]

# Quiz 4 « Épreuve de synthèse » (consigne du 2026-12-02) : fichier exercice.py, dans le même dossier
import importlib.util as _ilu
from pathlib import Path as _Path
_spec = _ilu.spec_from_file_location("exercice102", _Path(__file__).with_name("exercice.py"))
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Forme algébrique et conjugué",
        "intro": "Produits, binôme de Newton, conjugué, opposé, inverse et quotient.",
        "duree": 7,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Équations du premier et du second degré",
        "intro": "az = b, équations avec le conjugué, discriminant négatif.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Polynômes et factorisation",
        "intro": "Factoriser par z − a, identifier les coefficients, résoudre des équations de degré 3 et 4.",
        "duree": 8,
        "parties": [_P[4]],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
