# -*- coding: utf-8 -*-
"""Quiz du chapitre « Équations différentielles » (Terminale, notion 90) : 3 quiz de 5 questions + épreuve de synthèse.

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py. Construction : python outils/construire_quiz.py <dossier>

Parties = sections du cours (cours_92.txt) : I, II, III + VIII, IV, V + VI, VII. Autres équations que le cours.
"""

_CHAPITRE = {
    "notion": 90,
    "titre": "Équations différentielles",
    "parties": [
        "Équations différentielles",
        r"L'équation $y' = ay$",
        r"L'équation $y' = ay + b$",
        r"L'équation $y' = ay + f$",
        "Modéliser et changer de fonction",
        "Méthode d'Euler",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : solutions, y' = ay
    {
        "id": "a1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Vérifier une solution",
        "partie": "Équations différentielles",
        "enonce": r"La fonction $f$ définie sur $\mathbb{R}$ par $f(x) = 5e^{-3x}$ est solution de l'équation $y' = -3y$.",
        "reponse": True,
        "explication": r"""On calcule séparément les deux membres :

$$
\begin{aligned}
f'(x) &= 5 \times (-3)e^{-3x} = -15e^{-3x} \\
-3f(x) &= -3 \times 5e^{-3x} = -15e^{-3x}
\end{aligned}
$$

::: resultat
Vrai : $f'(x) = -3f(x)$ pour tout réel $x$.
:::

::: attention Erreur fréquente
Oublier le facteur $-3$ en dérivant $e^{-3x}$ : $\left(e^{ax}\right)' = a\,e^{ax}$.
:::""",
    },
    {
        "id": "a2",
        "type": "associer",
        "niveau": "Découverte",
        "theme": "Reconnaître les solutions",
        "partie": r"L'équation $y' = ay$",
        "enonce": r"Associer chaque équation différentielle à l'ensemble de ses solutions ($C$ est un réel quelconque).",
        "gauche": [r"$y' = -4y$", r"$y' = 4y$", r"$y' = 4$", r"$y' = 4y - 8$"],
        "droite": [r"$x \mapsto Ce^{-4x}$", r"$x \mapsto Ce^{4x}$", r"$x \mapsto 4x + C$", r"$x \mapsto Ce^{4x} + 2$"],
        "explication": r"""- $y' = ay$ : solutions $Ce^{ax}$, avec $a$ **et son signe** dans l'exponentielle.
- $y' = 4$ : solutions = primitives de $4$, soit $4x + C$.
- $y' = 4y - 8$ : solution constante $-\dfrac{b}{a} = -\dfrac{-8}{4} = 2$, donc $Ce^{4x} + 2$.

::: resultat
$y' = -4y \to Ce^{-4x}$ ; $y' = 4y \to Ce^{4x}$ ; $y' = 4 \to 4x + C$ ; $y' = 4y - 8 \to Ce^{4x} + 2$.
:::

::: attention Erreur fréquente
Confondre $y' = 4$ (la dérivée vaut $4$) et $y' = 4y$ (la dérivée vaut $4$ fois la fonction).
:::""",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Condition initiale",
        "partie": r"L'équation $y' = ay$",
        "enonce": r"$y$ est la solution de $y' = 0{,}5\,y$ telle que $y(0) = 4$. Calculer la valeur exacte de $y(2)$.",
        "nature": "nombre",
        "reponses": ["4e"],
        "placeholder": "valeur exacte",
        "acceptees": ["4e", "4*e", "4exp(1)", "4e^1"],
        "refusees": ["4", "2e", "4e^2", "e^2", "5"],
        "explication": r"""Les solutions sont $y(x) = Ce^{0{,}5x}$, et $y(0) = C = 4$ : $y(x) = 4e^{0{,}5x}$.

$$y(2) = 4e^{0{,}5 \times 2} = 4e^{1}$$

::: resultat
$y(2) = 4e \approx 10{,}87$
:::

::: attention Erreur fréquente
Écrire $y(2) = 4e^{2}$ en oubliant le coefficient $0{,}5$ dans l'exposant.
:::""",
    },
    {
        "id": "a4",
        "type": "multi",
        "niveau": "Entraînement",
        "theme": "Vérifier des solutions",
        "partie": "Équations différentielles",
        "enonce": r"Cocher les fonctions qui sont solutions sur $\mathbb{R}$ de l'équation $y' = y + x$.",
        "choix": [
            r"$x \mapsto -x - 1$",
            r"$x \mapsto e^{x} - x - 1$",
            r"$x \mapsto e^{x}$",
            r"$x \mapsto -x$",
            r"$x \mapsto 2e^{x} - x - 1$",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""Pour chaque fonction, on compare $f'(x)$ et $f(x) + x$.

- $-x - 1$ : $f' = -1$ et $f + x = -1$. Solution.
- $e^{x} - x - 1$ : $f' = e^{x} - 1$ et $f + x = e^{x} - 1$. Solution.
- $e^{x}$ : $f' = e^{x}$ mais $f + x = e^{x} + x$. Non.
- $-x$ : $f' = -1$ mais $f + x = 0$. Non.
- $2e^{x} - x - 1$ : $f' = 2e^{x} - 1 = f + x$. Solution.

::: resultat
Solutions : $-x - 1$, $e^{x} - x - 1$ et $2e^{x} - x - 1$ (de la forme $Ce^{x} - x - 1$).
:::

::: attention Erreur fréquente
Ne vérifier qu'en un point : l'égalité doit être vraie **pour tout** $x$.
:::""",
    },
    {
        "id": "a5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Condition ailleurs qu'en 0",
        "partie": r"L'équation $y' = ay$",
        "enonce": r"$y$ est la solution de $y' = y$ telle que $y(2) = 5$. Calculer la valeur exacte de $y(0)$.",
        "nature": "nombre",
        "reponses": ["5e^(-2)"],
        "placeholder": "valeur exacte",
        "acceptees": ["5e^(-2)", "5/e^2", "5*exp(-2)", "5e^-2"],
        "refusees": ["5", "5e^2", "5/e", "e^(-2)", "0"],
        "explication": r"""$y(x) = Ce^{x}$. La condition donne $Ce^{2} = 5$, donc $C = \dfrac{5}{e^{2}} = 5e^{-2}$.

Or $y(0) = Ce^{0} = C$.

::: resultat
$y(0) = 5e^{-2} \approx 0{,}68$, et $y(x) = 5e^{x - 2}$.
:::

::: attention Erreur fréquente
Écrire directement $C = 5$ : la condition porte sur $y(2)$, pas sur $y(0)$.
:::""",
    },

    # ================================================================ quiz 2 : y' = ay + b, y' = ay + f
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Solution constante",
        "partie": r"L'équation $y' = ay + b$",
        "enonce": r"La solution constante de l'équation $y' = 3y - 12$ est :",
        "choix": [r"$4$", r"$-4$", r"$12$", r"$\dfrac{1}{4}$"],
        "bonne": 0,
        "explication": r"""Une constante $k$ a une dérivée nulle : elle est solution si $0 = 3k - 12$, soit $k = 4$ (c'est $-\dfrac{b}{a} = -\dfrac{-12}{3}$).

::: resultat
La solution constante est $x \mapsto 4$.
:::

::: attention Erreur fréquente
Calculer $\dfrac{b}{a} = -4$ en oubliant le signe « $-$ » : en cas de doute, on résout $ay + b = 0$.
:::""",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Lire une équation",
        "partie": r"L'équation $y' = ay + b$",
        "enonce": r"Les équations $2y' + 6y = 4$ et $y' = -3y + 2$ ont les mêmes solutions.",
        "reponse": True,
        "explication": r"""On isole $y'$ dans la première : $2y' = -6y + 4$, puis on divise par $2$ : $y' = -3y + 2$.

::: resultat
Vrai : c'est la même équation, avec $a = -3$ et $b = 2$ (solution constante $\frac{2}{3}$).
:::

::: attention Erreur fréquente
Lire $a = 6$ et $b = 4$ directement : on isole **toujours** $y'$ avant de lire $a$ et $b$.
:::""",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Résoudre avec condition initiale",
        "partie": r"L'équation $y' = ay + b$",
        "enonce": r"$y$ est la solution de $y' = -2y + 6$ telle que $y(0) = 1$. Calculer $y(\ln 2)$.",
        "nature": "nombre",
        "reponses": ["5/2"],
        "placeholder": "valeur exacte",
        "acceptees": ["5/2", "2,5", "2.5", "3-1/2"],
        "refusees": ["3", "1", "2", "7/2", "-1"],
        "explication": r"""1. Solution constante : $-\dfrac{6}{-2} = 3$ ; solutions $y(x) = Ce^{-2x} + 3$.
2. $y(0) = C + 3 = 1$, donc $C = -2$ : $y(x) = 3 - 2e^{-2x}$.
3. $e^{-2\ln 2} = e^{\ln\frac{1}{4}} = \dfrac{1}{4}$, donc $y(\ln 2) = 3 - \dfrac{2}{4}$.

::: resultat
$y(\ln 2) = \dfrac{5}{2}$
:::

::: attention Erreur fréquente
Utiliser la condition initiale sur $Ce^{-2x}$ seul (on trouverait $C = 1$) : on l'applique à la solution **complète** $Ce^{-2x} + 3$.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Solution particulière affine",
        "partie": r"L'équation $y' = ay + f$",
        "enonce": r"Remettre dans l'ordre la résolution de $y' = -y + 2x$ sur $\mathbb{R}$.",
        "etapes": [
            r"On cherche une solution $y_p(x) = \alpha x + \beta$ ; alors $y_p'(x) = \alpha$.",
            r"$y_p$ est solution si $\alpha = -(\alpha x + \beta) + 2x$ pour tout $x$, soit $(2 - \alpha)x - (\alpha + \beta) = 0$.",
            r"D'où $\alpha = 2$ et $\beta = -2$ : $y_p(x) = 2x - 2$.",
            r"Les solutions sont les fonctions $x \mapsto 2x - 2 + Ce^{-x}$, $C \in \mathbb{R}$.",
        ],
        "explication": r"""Méthode : une **solution particulière** (ici affine, par identification des coefficients), plus les solutions de $y' = -y$, qui sont les $Ce^{-x}$.

Contrôle : $y_p' = 2$ et $-y_p + 2x = -2x + 2 + 2x = 2$.

::: resultat
Solutions : $x \mapsto 2x - 2 + Ce^{-x}$, $C \in \mathbb{R}$.
:::

::: attention Erreur fréquente
Oublier le terme $Ce^{-x}$ : $y_p$ n'est **qu'une** solution parmi une infinité.
:::""",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Vrai ou faux du bac",
        "partie": r"L'équation $y' = ay + b$",
        "enonce": r"Cocher les affirmations **vraies**.",
        "choix": [
            r"Si $f$ et $g$ sont solutions de $y' = -y$, alors $f + g$ aussi.",
            r"Si $f$ et $g$ sont solutions de $y' = -y + 3$, alors $f + g$ aussi.",
            r"Toute solution de $y' = -0{,}5y + 1$ tend vers $2$ en $+\infty$.",
            r"Toute solution de $y' = 2y - 4$ tend vers $2$ en $+\infty$.",
            r"Les fonctions $x \mapsto Ce^{3x} - 1$ sont les solutions de $y' = 3y + 3$.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""- $(f + g)' = -f - g = -(f + g)$ : vrai.
- La constante $3$ est solution de $y' = -y + 3$, mais $3 + 3 = 6$ ne l'est pas ($0 \neq -6 + 3$) : faux.
- $a = -0{,}5 \lt 0$ : $Ce^{-0{,}5x} \to 0$, toutes les solutions tendent vers $2$.
- $a = 2 \gt 0$ : seule la constante $2$ a cette limite ; les autres tendent vers $\pm\infty$.
- Solution constante $-1 = -\dfrac{b}{a}$ avec $a = 3$, donc $b = 3$ : vrai.

::: resultat
Vraies : la somme pour $y' = -y$, la limite $2$ pour $y' = -0{,}5y + 1$, et $Ce^{3x} - 1$ pour $y' = 3y + 3$.
:::

::: attention Erreur fréquente
Annoncer une limite sans regarder le **signe de $a$** : l'état d'équilibre n'attire les solutions que si $a \lt 0$.
:::""",
    },

    # ================================================================ quiz 3 : modéliser, changer de fonction, Euler
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Traduire un énoncé",
        "partie": "Modéliser et changer de fonction",
        "enonce": r"Une population $N(t)$ a une vitesse de variation proportionnelle à son effectif, avec le coefficient $0{,}03$. Quelle équation traduit cette phrase ?",
        "choix": [r"$N' = 0{,}03\,N$", r"$N' = 0{,}03$", r"$N = 0{,}03\,N'$", r"$N' = N + 0{,}03$"],
        "bonne": 0,
        "explication": r"""« Vitesse de variation » = dérivée $N'$ ; « proportionnelle à son effectif » = $N'$ est égal à une constante fois $N$.

::: resultat
$N' = 0{,}03\,N$, dont les solutions sont $N(t) = N_0\,e^{0{,}03t}$.
:::

::: attention Erreur fréquente
Écrire $N' = 0{,}03$ : la population augmenterait alors de la même quantité à chaque instant, sans dépendre de sa taille.
:::""",
    },
    {
        "id": "c2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Refroidissement",
        "partie": "Modéliser et changer de fonction",
        "enonce": r"Une boisson à $85$ °C refroidit dans une pièce à $25$ °C : sa température vérifie $T' = -0{,}2\,(T - 25)$ et $T(0) = 85$ ($t$ en minutes). Donner la valeur exacte de $T(5)$.",
        "nature": "nombre",
        "reponses": ["25+60/e"],
        "placeholder": "valeur exacte",
        "acceptees": ["25+60/e", "25+60e^(-1)", "25+60*exp(-1)", "25+60e^-1"],
        "refusees": ["85", "25", "60/e", "25+60e", "85/e"],
        "explication": r"""$T' = -0{,}2T + 5$ : solution constante $25$ (la température de la pièce), donc $T(t) = Ce^{-0{,}2t} + 25$.

$T(0) = C + 25 = 85$, donc $C = 60$ : $T(t) = 25 + 60e^{-0{,}2t}$.

$$T(5) = 25 + 60e^{-1}$$

::: resultat
$T(5) = 25 + \dfrac{60}{e} \approx 47{,}1$ °C.
:::

::: attention Erreur fréquente
Prendre $C = 85$ : la condition s'applique à $Ce^{-0{,}2t} + 25$, d'où $C = 85 - 25$.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Un pas d'Euler",
        "partie": "Méthode d'Euler",
        "enonce": r"Pour $y' = -y + 1$ avec $y(0) = 0$, la méthode d'Euler de pas $h = 0{,}5$ donne $y_1 = 0{,}5$.",
        "reponse": True,
        "explication": r"""$y_{n+1} = y_n + h\,(ay_n + b)$ avec $a = -1$, $b = 1$ :

$$y_1 = 0 + 0{,}5 \times (-0 + 1) = 0{,}5$$

::: resultat
Vrai : $y_1 = 0{,}5$, valeur approchée de $y(0{,}5) = 1 - e^{-0{,}5} \approx 0{,}39$.
:::

::: attention Erreur fréquente
Oublier de multiplier par le pas $h$ : on avancerait de $1$ au lieu de $0{,}5$.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Deux pas d'Euler",
        "partie": "Méthode d'Euler",
        "enonce": r"Pour $y' = 2y$ avec $y(0) = 1$, on applique la méthode d'Euler de pas $h = 0{,}1$. Calculer $y_2$.",
        "nature": "nombre",
        "reponses": ["1.44"],
        "placeholder": "un nombre",
        "acceptees": ["1,44", "1.44", "1.2^2", "1,2^2"],
        "refusees": ["1.4", "1.2", "e^0.4", "1.21", "2"],
        "explication": r"""$y_{n+1} = y_n + 0{,}1 \times 2y_n = 1{,}2\,y_n$.

$y_1 = 1{,}2$ et $y_2 = 1{,}2 \times 1{,}2$.

::: resultat
$y_2 = 1{,}44$, valeur approchée de $y(0{,}2) = e^{0{,}4} \approx 1{,}49$.
:::

::: attention Erreur fréquente
Ajouter $0{,}2$ à chaque pas ($y_2 = 1{,}4$) : l'accroissement $h \times 2y_n$ dépend de $y_n$, il grandit à chaque pas.
:::""",
    },
    {
        "id": "c5",
        "type": "qcm",
        "niveau": "Approfondissement",
        "theme": "Changement de fonction",
        "partie": "Modéliser et changer de fonction",
        "enonce": r"$y$ est strictement positive et vérifie $y' = y\,(2 - y)$. On pose $z = \dfrac{1}{y}$. Alors $z$ vérifie :",
        "choix": [r"$z' = -2z + 1$", r"$z' = 2z - 1$", r"$z' = -z + 2$", r"$z' = \dfrac{1}{y(2 - y)}$"],
        "bonne": 0,
        "explication": r"""La dérivée de $\dfrac{1}{y}$ est $-\dfrac{y'}{y^{2}}$ :

$$
\begin{aligned}
z' &= -\frac{y(2 - y)}{y^{2}} = -\frac{2 - y}{y} \\
&= -\frac{2}{y} + 1 = -2z + 1
\end{aligned}
$$

::: resultat
$z' = -2z + 1$ : une équation $y' = ay + b$, de solutions $Ce^{-2x} + \frac{1}{2}$ ; on revient ensuite à $y = \frac{1}{z}$.
:::

::: attention Erreur fréquente
Écrire $z' = \dfrac{1}{y'}$ : la dérivée d'un inverse n'est pas l'inverse de la dérivée.
:::""",
    },
]

# Quiz 4 « Épreuve de synthèse » (consigne du 2026-12-02) : fichier exercice.py, dans le même dossier
import importlib.util as _ilu
from pathlib import Path as _Path
_spec = _ilu.spec_from_file_location("exercice90", _Path(__file__).with_name("exercice.py"))
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Solutions et équation y' = ay",
        "intro": "Vérifier qu'une fonction est solution, résoudre y' = ay, utiliser une condition initiale.",
        "duree": 6,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Équations y' = ay + b et y' = ay + f",
        "intro": "Solution constante, condition initiale, solution particulière et vrai-faux du bac.",
        "duree": 7,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Modéliser, changer de fonction, Euler",
        "intro": "Traduire un énoncé, refroidissement, changement de fonction z = 1/y et méthode d'Euler.",
        "duree": 7,
        "parties": _P[4:6],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
