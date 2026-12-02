# -*- coding: utf-8 -*-
"""Quiz du chapitre « Nombres complexes : module, argument et forme exponentielle » (maths expertes, notion 563).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py (calcul exact sympy avec I et pi).
Saisies : des réels (module, argument avec la touche π, partie réelle) : la saisie du site ne lit pas i.
Parties = sections du cours (cours_565.txt) ; autres données que le cours et les exercices.
"""

_CHAPITRE = {
    "notion": 563,
    "titre": "Nombres complexes : module, argument et forme exponentielle",
    "parties": [
        "Module",
        "Argument et forme trigonométrique",
        "Forme exponentielle et calculs",
        "Formules de Moivre et d'Euler",
        "Racines n-ièmes de l'unité",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : module, argument
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Calculer un module",
        "partie": "Module",
        "enonce": r"Le module de $5 - 12\mathrm{i}$ est :",
        "choix": [r"$13$", r"$17$", r"$7$", r"$\sqrt{119}$"],
        "bonne": 0,
        "explication": r"""$|5 - 12\mathrm{i}| = \sqrt{5^2 + (-12)^2} = \sqrt{25 + 144} = \sqrt{169}$.

::: resultat
$|5 - 12\mathrm{i}| = 13$.
:::

::: attention Erreur fréquente
Additionner les parties sans les élever au carré ($5 + 12 = 17$), ou soustraire les carrés ($\sqrt{144 - 25}$).
:::""",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Module d'une puissance",
        "partie": "Module",
        "enonce": r"$\left|(2 - \mathrm{i})^4\right| = 25$.",
        "reponse": True,
        "explication": r"""$|z^n| = |z|^n$ et $|2 - \mathrm{i}| = \sqrt{4 + 1} = \sqrt{5}$, donc $\left|(2 - \mathrm{i})^4\right| = (\sqrt{5})^4 = 25$.

::: resultat
Vrai, sans développer la puissance.
:::""",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Argument principal",
        "partie": "Argument et forme trigonométrique",
        "enonce": r"Donner l'argument principal (dans $]-\pi\,;\pi]$) de $z = -\sqrt{3} - \mathrm{i}$.",
        "nature": "nombre",
        "reponses": ["-5π/6"],
        "placeholder": "par exemple π/4",
        "acceptees": ["-5π/6", "-5pi/6", "-(5π)/6"],
        "refusees": ["7π/6", "5π/6", "-π/6", "π/6"],
        "explication": r"""$r = \sqrt{3 + 1} = 2$, puis $\cos\theta = -\dfrac{\sqrt{3}}{2}$ et $\sin\theta = -\dfrac{1}{2}$ : le point est dans le quart en bas à gauche.

::: resultat
$\arg(z) = -\dfrac{5\pi}{6}$ ($\dfrac{7\pi}{6}$ est aussi un argument, mais il n'est pas dans $]-\pi\,;\pi]$).
:::

::: attention Erreur fréquente
Utiliser seulement $\frac{y}{x} = \frac{1}{\sqrt{3}}$ et répondre $\frac{\pi}{6}$ : il faut le cosinus **et** le sinus.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Forme trigonométrique",
        "partie": "Argument et forme trigonométrique",
        "enonce": r"Associer chaque forme trigonométrique à la forme algébrique du même nombre.",
        "gauche": [
            r"$4\left(\cos\frac{\pi}{2} + \mathrm{i}\sin\frac{\pi}{2}\right)$",
            r"$3\left(\cos\pi + \mathrm{i}\sin\pi\right)$",
            r"$2\left(\cos\left(-\frac{\pi}{3}\right) + \mathrm{i}\sin\left(-\frac{\pi}{3}\right)\right)$",
            r"$\sqrt{2}\left(\cos\frac{3\pi}{4} + \mathrm{i}\sin\frac{3\pi}{4}\right)$",
        ],
        "droite": [r"$4\mathrm{i}$", r"$-3$", r"$1 - \mathrm{i}\sqrt{3}$", r"$-1 + \mathrm{i}$"],
        "explication": r"""On remplace $\cos$ et $\sin$ par leurs valeurs remarquables :

- $\cos\frac{\pi}{2} = 0$, $\sin\frac{\pi}{2} = 1$ : $4\mathrm{i}$ ;
- $\cos\pi = -1$, $\sin\pi = 0$ : $-3$ ;
- $\cos\left(-\frac{\pi}{3}\right) = \frac{1}{2}$, $\sin\left(-\frac{\pi}{3}\right) = -\frac{\sqrt{3}}{2}$ : $1 - \mathrm{i}\sqrt{3}$ ;
- $\cos\frac{3\pi}{4} = -\frac{\sqrt{2}}{2}$, $\sin\frac{3\pi}{4} = \frac{\sqrt{2}}{2}$ : $-1 + \mathrm{i}$.

::: resultat
$4\mathrm{i}$ ; $-3$ ; $1 - \mathrm{i}\sqrt{3}$ ; $-1 + \mathrm{i}$.
:::

::: attention Erreur fréquente
Oublier de multiplier par le module devant la parenthèse.
:::""",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Module et argument",
        "partie": "Argument et forme trigonométrique",
        "enonce": r"Cocher les affirmations **vraies**.",
        "choix": [
            r"$\dfrac{5}{13} + \dfrac{12}{13}\mathrm{i}$ appartient à $\mathbb{U}$ (module $1$).",
            r"Pour tout $z \neq 0$, $\arg(\overline{z}) = -\arg(z)\ [2\pi]$.",
            r"$-3\left(\cos\frac{\pi}{4} + \mathrm{i}\sin\frac{\pi}{4}\right)$ est une forme trigonométrique de module $3$.",
            r"Un argument de $-2$ est $\pi$.",
            r"Si $|z| = |z'|$, alors $z = z'$.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""- $\left(\frac{5}{13}\right)^2 + \left(\frac{12}{13}\right)^2 = \frac{25 + 144}{169} = 1$.
- Le conjugué est le symétrique par rapport à l'axe réel.
- Faux : le module d'une forme trigonométrique est **strictement positif** ; ce nombre vaut $3\left(\cos\frac{5\pi}{4} + \mathrm{i}\sin\frac{5\pi}{4}\right)$.
- $-2$ est un réel strictement négatif.
- Faux : $1$ et $-1$ ont le même module.

::: resultat
Vraies : le nombre de $\mathbb{U}$, l'argument du conjugué, et l'argument $\pi$ de $-2$.
:::""",
    },

    # ================================================================ quiz 2 : forme exponentielle, Moivre, Euler
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Produit d'exponentielles",
        "partie": "Forme exponentielle et calculs",
        "enonce": r"$\mathrm{e}^{\mathrm{i}\pi} \times \mathrm{e}^{\mathrm{i}\frac{\pi}{2}}$ est égal à :",
        "choix": [r"$-\mathrm{i}$", r"$\mathrm{i}$", r"$-1$", r"$1$"],
        "bonne": 0,
        "explication": r"""Les arguments s'ajoutent : $\mathrm{e}^{\mathrm{i}\pi}\,\mathrm{e}^{\mathrm{i}\frac{\pi}{2}} = \mathrm{e}^{\mathrm{i}\frac{3\pi}{2}} = \cos\frac{3\pi}{2} + \mathrm{i}\sin\frac{3\pi}{2}$.

::: resultat
$-\mathrm{i}$ (autrement dit, $-1 \times \mathrm{i} = -\mathrm{i}$).
:::

::: attention Erreur fréquente
Multiplier les arguments au lieu de les additionner.
:::""",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Formule d'Euler",
        "partie": "Formules de Moivre et d'Euler",
        "enonce": r"Pour tout réel $\theta$, $\sin\theta = \dfrac{\mathrm{e}^{\mathrm{i}\theta} - \mathrm{e}^{-\mathrm{i}\theta}}{2}$.",
        "reponse": False,
        "explication": r"""$\mathrm{e}^{\mathrm{i}\theta} - \mathrm{e}^{-\mathrm{i}\theta} = 2\mathrm{i}\sin\theta$ : il faut diviser par $2\mathrm{i}$.

::: resultat
Faux : $\sin\theta = \dfrac{\mathrm{e}^{\mathrm{i}\theta} - \mathrm{e}^{-\mathrm{i}\theta}}{2\mathrm{i}}$.
:::""",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Puissance",
        "partie": "Forme exponentielle et calculs",
        "enonce": r"Calculer $(\sqrt{3} + \mathrm{i})^6$ (le résultat est un réel).",
        "nature": "nombre",
        "reponses": ["-64"],
        "placeholder": "un nombre réel",
        "acceptees": ["-64", "-2^6"],
        "refusees": ["64", "-8", "729", "2"],
        "explication": r"""$\sqrt{3} + \mathrm{i} = 2\,\mathrm{e}^{\mathrm{i}\frac{\pi}{6}}$ (module $2$, $\cos\theta = \frac{\sqrt{3}}{2}$, $\sin\theta = \frac{1}{2}$). Donc :

$$(\sqrt{3} + \mathrm{i})^6 = 2^6\,\mathrm{e}^{\mathrm{i}\frac{6\pi}{6}} = 64\,\mathrm{e}^{\mathrm{i}\pi}$$

::: resultat
$(\sqrt{3} + \mathrm{i})^6 = -64$.
:::

::: attention Erreur fréquente
Oublier d'élever le module à la puissance $6$, ou oublier que $\mathrm{e}^{\mathrm{i}\pi} = -1$.
:::""",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Linéariser sin²",
        "partie": "Formules de Moivre et d'Euler",
        "enonce": r"Remettre dans l'ordre la linéarisation de $\sin^2\theta$.",
        "etapes": [
            r"$\sin\theta = \dfrac{\mathrm{e}^{\mathrm{i}\theta} - \mathrm{e}^{-\mathrm{i}\theta}}{2\mathrm{i}}$",
            r"$\sin^2\theta = \dfrac{\mathrm{e}^{2\mathrm{i}\theta} - 2 + \mathrm{e}^{-2\mathrm{i}\theta}}{-4}$, car $(2\mathrm{i})^2 = -4$",
            r"$\mathrm{e}^{2\mathrm{i}\theta} + \mathrm{e}^{-2\mathrm{i}\theta} = 2\cos(2\theta)$",
            r"$\sin^2\theta = \dfrac{1 - \cos(2\theta)}{2}$",
        ],
        "explication": r"""Formule d'Euler, développement (identité remarquable), puis regroupement des termes conjugués.

::: resultat
$\sin^2\theta = \dfrac{1 - \cos(2\theta)}{2}$ (on retrouve $\cos(2\theta) = 1 - 2\sin^2\theta$).
:::

::: attention Erreur fréquente
Écrire $(2\mathrm{i})^2 = 4$ : comme $\mathrm{i}^2 = -1$, $(2\mathrm{i})^2 = -4$.
:::""",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Quotient exponentiel",
        "partie": "Forme exponentielle et calculs",
        "enonce": r"On pose $z = \dfrac{1 + \mathrm{i}}{\sqrt{3} + \mathrm{i}}$. Cocher les affirmations **vraies**.",
        "choix": [
            r"$|z| = \dfrac{\sqrt{2}}{2}$.",
            r"$\arg(z) = \dfrac{\pi}{12}\ [2\pi]$.",
            r"$\arg(z) = \dfrac{5\pi}{12}\ [2\pi]$.",
            r"$z^{12}$ est un réel strictement négatif.",
            r"$z^{12} = \dfrac{1}{64}$.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""$z = \dfrac{\sqrt{2}\,\mathrm{e}^{\mathrm{i}\frac{\pi}{4}}}{2\,\mathrm{e}^{\mathrm{i}\frac{\pi}{6}}} = \dfrac{\sqrt{2}}{2}\,\mathrm{e}^{\mathrm{i}\left(\frac{\pi}{4} - \frac{\pi}{6}\right)} = \dfrac{\sqrt{2}}{2}\,\mathrm{e}^{\mathrm{i}\frac{\pi}{12}}$.

- Faux : pour un quotient, on **soustrait** les arguments ($\frac{5\pi}{12}$ est leur somme).
- $z^{12} = \left(\frac{\sqrt{2}}{2}\right)^{12}\mathrm{e}^{\mathrm{i}\pi} = \frac{1}{64} \times (-1) = -\frac{1}{64}$.

::: resultat
Vraies : $|z| = \frac{\sqrt{2}}{2}$, $\arg(z) = \frac{\pi}{12}$, et $z^{12} = -\frac{1}{64} < 0$.
:::""",
    },

    # ================================================================ quiz 3 : racines de l'unité
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Nombre de racines",
        "partie": "Racines n-ièmes de l'unité",
        "enonce": r"Dans $\mathbb{C}$, l'équation $z^6 = 1$ a :",
        "choix": [r"$6$ solutions", r"$2$ solutions", r"$1$ solution", r"$3$ solutions"],
        "bonne": 0,
        "explication": r"""Les racines sixièmes de l'unité sont les $\mathrm{e}^{\mathrm{i}\frac{2k\pi}{6}} = \mathrm{e}^{\mathrm{i}\frac{k\pi}{3}}$, pour $k \in \{0\,;1\,;\ldots\,;5\}$ : six nombres distincts.

::: resultat
$6$ solutions (dont seulement $2$ réelles : $1$ et $-1$).
:::

::: attention Erreur fréquente
Ne garder que les solutions réelles.
:::""",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Racine cinquième",
        "partie": "Racines n-ièmes de l'unité",
        "enonce": r"$\mathrm{e}^{\mathrm{i}\frac{2\pi}{5}}$ est une racine cinquième de l'unité.",
        "reponse": True,
        "explication": r"""$\left(\mathrm{e}^{\mathrm{i}\frac{2\pi}{5}}\right)^5 = \mathrm{e}^{2\mathrm{i}\pi} = 1$ (formule de Moivre).

::: resultat
Vrai.
:::""",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Côté d'un polygone régulier",
        "partie": "Racines n-ièmes de l'unité",
        "enonce": r"Les racines quatrièmes de l'unité sont les sommets d'un carré. Donner la longueur d'un côté (valeur exacte).",
        "nature": "nombre",
        "reponses": ["√2"],
        "placeholder": "valeur exacte",
        "acceptees": ["√2", "sqrt(2)", "2sin(π/4)"],
        "refusees": ["1", "2", "4", "√3"],
        "explication": r"""$\mathbb{U}_4 = \{1\,;\mathrm{i}\,;-1\,;-\mathrm{i}\}$. Un côté relie $1$ et $\mathrm{i}$ :

$$|\mathrm{i} - 1| = \sqrt{(-1)^2 + 1^2} = \sqrt{2}$$

(et la formule générale donne $2\sin\frac{\pi}{4} = \sqrt{2}$).

::: resultat
Le côté vaut $\sqrt{2}$.
:::

::: attention Erreur fréquente
Confondre le côté avec le rayon ($1$) ou la diagonale ($2$).
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Le nombre j",
        "partie": "Racines n-ièmes de l'unité",
        "enonce": r"On pose $j = \mathrm{e}^{\mathrm{i}\frac{2\pi}{3}}$. Associer chaque expression à sa valeur.",
        "gauche": [r"$1 + j + j^2$", r"$j^3$", r"$\overline{j}$", r"$|j - 1|$"],
        "droite": [r"$0$", r"$1$", r"$j^2$", r"$\sqrt{3}$"],
        "explication": r"""- Somme des racines cubiques de l'unité : $0$.
- $j^3 = \mathrm{e}^{2\mathrm{i}\pi} = 1$.
- $\overline{j} = \mathrm{e}^{-\mathrm{i}\frac{2\pi}{3}} = \mathrm{e}^{\mathrm{i}\frac{4\pi}{3}} = j^2$.
- $j - 1 = -\frac{3}{2} + \frac{\sqrt{3}}{2}\mathrm{i}$, de module $\sqrt{\frac{9}{4} + \frac{3}{4}} = \sqrt{3}$ : le côté du triangle équilatéral $1$, $j$, $j^2$.

::: resultat
$0$ ; $1$ ; $j^2$ ; $\sqrt{3}$.
:::

::: attention Erreur fréquente
Écrire $\overline{j} = -j$ : le conjugué change le signe de l'**argument**, pas du nombre.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Racines de l'unité",
        "partie": "Racines n-ièmes de l'unité",
        "enonce": r"Cocher les affirmations **vraies**.",
        "choix": [
            r"La somme des racines septièmes de l'unité est nulle.",
            r"Les solutions de $z^4 = 16$ sont $2$, $2\mathrm{i}$, $-2$ et $-2\mathrm{i}$.",
            r"$\mathrm{e}^{\mathrm{i}\frac{\pi}{4}}$ est une racine quatrième de l'unité.",
            r"Pour $n \geqslant 3$, les images des racines $n$-ièmes de l'unité sont les sommets d'un polygone régulier inscrit dans le cercle trigonométrique.",
            r"L'équation $z^5 = 1$ a une seule solution dans $\mathbb{C}$.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""- Avec $\omega = \mathrm{e}^{\mathrm{i}\frac{2\pi}{7}} \neq 1$ : $1 + \omega + \cdots + \omega^6 = \frac{1 - \omega^7}{1 - \omega} = 0$.
- $z^4 = 16 \iff \left(\frac{z}{2}\right)^4 = 1 \iff \frac{z}{2} \in \{1\,;\mathrm{i}\,;-1\,;-\mathrm{i}\}$.
- Faux : $\left(\mathrm{e}^{\mathrm{i}\frac{\pi}{4}}\right)^4 = \mathrm{e}^{\mathrm{i}\pi} = -1$ ; c'est une racine **huitième** de l'unité.
- Deux sommets consécutifs sont séparés par l'angle $\frac{2\pi}{n}$.
- Faux : il y en a $5$.

::: resultat
Vraies : la somme nulle, les solutions de $z^4 = 16$, et le polygone régulier.
:::""",
    },
]

# Quiz 4 « Épreuve de synthèse » (consigne du 2026-12-02) : fichier exercice.py, dans le même dossier
import importlib.util as _ilu
from pathlib import Path as _Path
_spec = _ilu.spec_from_file_location("exercice563", _Path(__file__).with_name("exercice.py"))
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Module et argument",
        "intro": "Calculer un module, un argument, passer de la forme trigonométrique à la forme algébrique.",
        "duree": 7,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Forme exponentielle, Moivre et Euler",
        "intro": "Produits, puissances et quotients sous forme exponentielle, linéarisation.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Racines de l'unité",
        "intro": "Racines n-ièmes de l'unité, polygones réguliers et le nombre j.",
        "duree": 7,
        "parties": [_P[4]],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
