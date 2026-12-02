# -*- coding: utf-8 -*-
"""Quiz du chapitre « Limites des fonctions » (Terminale, notion 82).

Format : format_v1/QUIZ.md. Figures : figures/figures.py. Vérifications : verif_quiz.py.
Construction : python outils/construire_quiz.py <dossier_notion>

Parties = sections I à VIII du cours (cours_95.txt) ; autres fonctions que les exemples du cours.
"""

_CHAPITRE = {
    "notion": 82,
    "titre": "Limites des fonctions",
    "parties": [
        "Limite d'une fonction en l'infini",
        "Limite infinie en un réel",
        "Fonctions de référence",
        "Opérations sur les limites",
        "Fonction composée",
        "Comparaison et encadrement",
        "Croissances comparées",
        "Méthodes du bac",
    ],
}

_LISTE = [
        {
            "id": "q01",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Lecture graphique",
            "partie": "Limite d'une fonction en l'infini",
            "enonce": r"Voici la courbe d'une fonction $f$. Que vaut $\lim\limits_{x \to +\infty} f(x)$ ?",
            "figure": "q01_enonce",
            "choix": [r"$1$", r"$+\infty$", r"$0$", r"$3$"],
            "bonne": 0,
            "explication": r"""Quand $x$ devient très grand, on regarde de quelle **hauteur** la courbe se rapproche.

La branche de droite se rapproche de la droite horizontale d'équation $y = 1$, sans la traverser.

::: resultat
$\lim\limits_{x \to +\infty} f(x) = 1$ : la droite $y = 1$ est asymptote horizontale en $+\infty$.
:::

::: attention Erreur fréquente
Répondre $3$ : c'est l'abscisse de l'asymptote **verticale** ($x = 3$), où la courbe part vers l'infini.
:::""",
            "figure_corrige": "q01_corrige",
        },
        {
            "id": "q02",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Asymptote verticale",
            "partie": "Limite infinie en un réel",
            "enonce": r"Si $\lim\limits_{x \to 3^{+}} f(x) = +\infty$, alors la droite d'équation $y = 3$ est asymptote à la courbe de $f$.",
            "reponse": False,
            "explication": r"""Une limite **infinie en un réel** $a$ donne une asymptote **verticale**, d'équation $x = a$ : la courbe longe la droite verticale qui passe par $a$.

::: resultat
Faux : c'est la droite d'équation $x = 3$ qui est asymptote (verticale).
:::

::: attention Erreur fréquente
Confondre les deux types : $\lim\limits_{x \to \pm\infty} f(x) = \ell$ donne $y = \ell$ (horizontale), $\lim\limits_{x \to a} f(x) = \pm\infty$ donne $x = a$ (verticale).
:::""",
        },
        {
            "id": "q03",
            "type": "saisie",
            "niveau": "Découverte",
            "theme": "Quotient de polynômes",
            "partie": "Opérations sur les limites",
            "enonce": r"Donner $\lim\limits_{x \to +\infty} \dfrac{4x^{2} - x}{2x^{2} + 5}$.",
            "nature": "nombre",
            "reponses": ["2"],
            "placeholder": "un nombre",
            "acceptees": ["2", "4/2", "2,0"],
            "refusees": ["4", "1/2", "0", "-1/5"],
            "explication": r"""Forme $\dfrac{\infty}{\infty}$ : un quotient de polynômes a, en $\pm\infty$, la limite du quotient de ses **termes de plus haut degré**.

$$
\begin{aligned}
\frac{4x^{2} - x}{2x^{2} + 5} &= \frac{x^{2}\left(4 - \frac{1}{x}\right)}{x^{2}\left(2 + \frac{5}{x^{2}}\right)} \\
&= \frac{4 - \frac{1}{x}}{2 + \frac{5}{x^{2}}}
\end{aligned}
$$

::: resultat
La limite vaut $\dfrac{4}{2} = 2$.
:::

::: attention Erreur fréquente
Répondre $4$ en ne regardant que le numérateur : on compare les termes dominants **du haut et du bas**.
:::""",
        },
        {
            "id": "q04",
            "type": "multi",
            "niveau": "Découverte",
            "theme": "Limites de référence",
            "partie": "Fonctions de référence",
            "enonce": r"Cocher les limites **exactes**.",
            "choix": [
                r"$\lim\limits_{x \to +\infty} \dfrac{1}{x} = 0$",
                r"$\lim\limits_{x \to 0^{+}} \dfrac{1}{x} = +\infty$",
                r"$\lim\limits_{x \to 0^{-}} \dfrac{1}{x} = +\infty$",
                r"$\lim\limits_{x \to -\infty} x^{3} = +\infty$",
                r"$\lim\limits_{x \to +\infty} \sqrt{x} = +\infty$",
            ],
            "bonnes": [0, 1, 4],
            "explication": r"""- Vrai : $\dfrac{1}{x} \to 0$ en $+\infty$.
- Vrai : à droite de $0$, $x$ est un petit nombre **positif**, donc $\dfrac{1}{x} \to +\infty$.
- Faux : à gauche de $0$, $x$ est **négatif**, donc $\dfrac{1}{x} \to -\infty$.
- Faux : $x^{3}$ a le signe de $x$ ; en $-\infty$, $x^{3} \to -\infty$.
- Vrai : $\sqrt{x} \to +\infty$ en $+\infty$.

::: resultat
Limites exactes : $\lim\limits_{x \to +\infty} \frac{1}{x} = 0$, $\lim\limits_{x \to 0^{+}} \frac{1}{x} = +\infty$ et $\lim\limits_{x \to +\infty} \sqrt{x} = +\infty$.
:::""",
        },

        {
            "id": "q05",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Signe du dénominateur",
            "partie": "Limite infinie en un réel",
            "enonce": r"Que vaut $\lim\limits_{x \to 2^{-}} \dfrac{x + 1}{x - 2}$ ?",
            "choix": [r"$-\infty$", r"$+\infty$", r"$0$", r"On ne peut pas conclure : le dénominateur tend vers $0$."],
            "bonne": 0,
            "explication": r"""Le numérateur tend vers $3$ et le dénominateur vers $0$ : on étudie le **signe** du dénominateur.

Si $x \lt 2$, alors $x - 2 \lt 0$ : $x - 2$ tend vers $0$ en restant **négatif**. Un nombre proche de $3$ divisé par un petit nombre négatif donne un grand nombre négatif.

::: resultat
$\lim\limits_{x \to 2^{-}} \dfrac{x + 1}{x - 2} = -\infty$ : la droite $x = 2$ est asymptote verticale.
:::

::: attention Erreur fréquente
Écrire « $\frac{3}{0}$ » ou s'arrêter : quand le dénominateur tend vers $0$, c'est son **signe** qui décide entre $+\infty$ et $-\infty$.
:::""",
            "figure_corrige": "q05_corrige",
        },
        {
            "id": "q06",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Forme 0/0",
            "partie": "Opérations sur les limites",
            "enonce": r"Donner $\lim\limits_{x \to 3} \dfrac{x^{2} - 9}{x - 3}$.",
            "nature": "nombre",
            "reponses": ["6"],
            "placeholder": "un nombre",
            "acceptees": ["6", "6,0", "3+3"],
            "refusees": ["0", "3", "9", "-6"],
            "explication": r"""Forme $\dfrac{0}{0}$ en $3$ : on **factorise par $(x - 3)$**, puis on simplifie.

$$
\begin{aligned}
\frac{x^{2} - 9}{x - 3} &= \frac{(x - 3)(x + 3)}{x - 3} \\
&= x + 3 \quad \text{pour } x \neq 3
\end{aligned}
$$

::: resultat
$\lim\limits_{x \to 3} \dfrac{x^{2} - 9}{x - 3} = 3 + 3 = 6$
:::

::: attention Erreur fréquente
Écrire « $\frac{0}{0} = 0$ » : c'est une forme indéterminée, il faut transformer l'expression avant de conclure.
:::""",
        },
        {
            "id": "q07",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Composition",
            "partie": "Fonction composée",
            "enonce": r"Que vaut $\lim\limits_{x \to -\infty} e^{\frac{1}{x}}$ ?",
            "choix": [r"$1$", r"$0$", r"$e$", r"$+\infty$"],
            "bonne": 0,
            "explication": r"""On pose $X = \dfrac{1}{x}$. Quand $x \to -\infty$, $X \to 0$.

Puis $\lim\limits_{X \to 0} e^{X} = e^{0} = 1$.

::: resultat
Par composition, $\lim\limits_{x \to -\infty} e^{\frac{1}{x}} = 1$.
:::

::: attention Erreur fréquente
Répondre $0$ en pensant à $\lim\limits_{X \to -\infty} e^{X}$ : ici l'exposant $\frac{1}{x}$ tend vers $0$, pas vers $-\infty$.
:::""",
        },
        {
            "id": "q08",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Théorème de comparaison",
            "partie": "Comparaison et encadrement",
            "enonce": r"Remettre dans l'ordre la démonstration de $\lim\limits_{x \to +\infty} \left(x^{2} + \sin x\right) = +\infty$.",
            "etapes": [
                r"Pour tout réel $x$, $\sin x \ge -1$.",
                r"Donc, pour tout réel $x$, $x^{2} + \sin x \ge x^{2} - 1$.",
                r"Or $\lim\limits_{x \to +\infty} \left(x^{2} - 1\right) = +\infty$.",
                r"Par comparaison, $\lim\limits_{x \to +\infty} \left(x^{2} + \sin x\right) = +\infty$.",
            ],
            "explication": r"""On **minore** la fonction par une fonction qui tend vers $+\infty$, puis on applique le théorème de comparaison.

$\sin x$ n'a pas de limite, mais il est coincé entre $-1$ et $1$ : on remplace $\sin x$ par sa plus petite valeur pour obtenir une minoration.

::: resultat
Encadrement de $\sin x$ → minoration de la fonction → limite du minorant → conclusion par comparaison.
:::""",
        },
        {
            "id": "q10",
            "type": "multi",
            "niveau": "Découverte",
            "theme": "Croissances comparées",
            "partie": "Croissances comparées",
            "enonce": r"Cocher les limites **exactes**.",
            "choix": [
                r"$\lim\limits_{x \to +\infty} \dfrac{e^{x}}{x^{5}} = +\infty$",
                r"$\lim\limits_{x \to +\infty} x^{3}e^{-x} = 0$",
                r"$\lim\limits_{x \to -\infty} x^{2}e^{x} = +\infty$",
                r"$\lim\limits_{x \to +\infty} \dfrac{x}{e^{x}} = 1$",
                r"$\lim\limits_{x \to +\infty} \dfrac{e^{x}}{x} = 0$",
            ],
            "bonnes": [0, 1],
            "explication": r"""En $\pm\infty$, dans un **produit** ou un **quotient**, l'exponentielle l'emporte sur toute puissance de $x$.

- Vrai : $\dfrac{e^{x}}{x^{5}} \to +\infty$.
- Vrai : $x^{3}e^{-x} = \dfrac{x^{3}}{e^{x}} \to 0$.
- Faux : $\lim\limits_{x \to -\infty} x^{n}e^{x} = 0$, ici avec $n = 2$.
- Faux : $\dfrac{x}{e^{x}} \to 0$.
- Faux : $\dfrac{e^{x}}{x} \to +\infty$.

::: resultat
Deux limites exactes : $\lim\limits_{x \to +\infty} \dfrac{e^{x}}{x^{5}} = +\infty$ et $\lim\limits_{x \to +\infty} x^{3}e^{-x} = 0$.
:::""",
        },

        {
            "id": "q11",
            "type": "associer",
            "niveau": "Approfondissement",
            "theme": "Asymptotes",
            "partie": "Méthodes du bac",
            "enonce": r"Associer chaque fonction à sa courbe (les asymptotes ne sont pas tracées).",
            "gauche": [
                r"$x \mapsto \dfrac{1}{x - 1}$",
                r"$x \mapsto 2 + \dfrac{1}{x}$",
                r"$x \mapsto 1 + e^{-x}$",
                r"$x \mapsto \dfrac{2x}{x + 1}$",
            ],
            "droite_figures": ["q11_a", "q11_b", "q11_c", "q11_d"],
            "explication": r"""On cherche les **asymptotes** de chaque fonction :

- $\dfrac{1}{x - 1}$ : verticale $x = 1$, horizontale $y = 0$.
- $2 + \dfrac{1}{x}$ : verticale $x = 0$, horizontale $y = 2$.
- $1 + e^{-x}$ : aucune asymptote verticale (définie sur $\mathbb{R}$), horizontale $y = 1$ en $+\infty$ ; elle part vers $+\infty$ en $-\infty$.
- $\dfrac{2x}{x + 1}$ : verticale $x = -1$, horizontale $y = 2$.

::: resultat
On repère où la courbe « s'envole » (asymptote verticale) et la hauteur qu'elle approche aux extrémités (asymptote horizontale).
:::""",
        },
        {
            "id": "q12",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Mettre l'exponentielle en facteur",
            "partie": "Croissances comparées",
            "enonce": r"Donner $\lim\limits_{x \to +\infty} \dfrac{e^{x} - x}{e^{x} + 2}$.",
            "nature": "nombre",
            "reponses": ["1"],
            "placeholder": "un nombre",
            "acceptees": ["1", "1,0", "2/2"],
            "refusees": ["0", "-1/2", "2", "-1"],
            "explication": r"""Forme $\dfrac{\infty}{\infty}$ : on met le terme dominant **$e^{x}$ en facteur** en haut et en bas.

$$
\begin{aligned}
\frac{e^{x} - x}{e^{x} + 2} &= \frac{e^{x}\left(1 - x\,e^{-x}\right)}{e^{x}\left(1 + 2e^{-x}\right)} \\
&= \frac{1 - x\,e^{-x}}{1 + 2e^{-x}}
\end{aligned}
$$

Par croissances comparées, $x\,e^{-x} \to 0$, et $e^{-x} \to 0$.

::: resultat
La limite vaut $\dfrac{1 - 0}{1 + 0} = 1$.
:::

::: attention Erreur fréquente
Factoriser par $x$ : en présence d'une exponentielle, c'est **$e^{x}$** le terme dominant.
:::""",
            "figure_corrige": "q12_corrige",
        },
        {
            "id": "q13",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Quantité conjuguée",
            "partie": "Opérations sur les limites",
            "enonce": r"Que vaut $\lim\limits_{x \to +\infty} \left(\sqrt{x^{2} + x} - x\right)$ ?",
            "choix": [r"$\dfrac{1}{2}$", r"$0$", r"$+\infty$", r"$1$"],
            "bonne": 0,
            "explication": r"""Forme $\infty - \infty$ avec une racine : on multiplie et on divise par la **quantité conjuguée**.

$$
\begin{aligned}
\sqrt{x^{2} + x} - x &= \frac{\left(x^{2} + x\right) - x^{2}}{\sqrt{x^{2} + x} + x} \\
&= \frac{x}{x\left(\sqrt{1 + \frac{1}{x}} + 1\right)} \\
&= \frac{1}{\sqrt{1 + \frac{1}{x}} + 1}
\end{aligned}
$$

(pour $x \gt 0$, $\sqrt{x^{2}} = x$). Le dénominateur tend vers $1 + 1 = 2$.

::: resultat
$\lim\limits_{x \to +\infty} \left(\sqrt{x^{2} + x} - x\right) = \dfrac{1}{2}$
:::

::: attention Erreur fréquente
Penser que $\sqrt{x^{2} + x}$ et $x$ « s'annulent » : leur différence se rapproche de $\frac{1}{2}$, pas de $0$.
:::""",
        },
        {
            "id": "q14",
            "type": "vf",
            "niveau": "Approfondissement",
            "theme": "Asymptote horizontale",
            "partie": "Limite d'une fonction en l'infini",
            "enonce": r"Si $\lim\limits_{x \to +\infty} f(x) = 2$, alors la courbe de $f$ ne coupe jamais la droite d'équation $y = 2$.",
            "reponse": False,
            "explication": r"""Une asymptote horizontale dit seulement que la courbe **se rapproche** de la droite quand $x$ devient grand : elle peut la traverser, même une infinité de fois.

Contre-exemple : $f(x) = 2 + \dfrac{\sin x}{x}$. Par les gendarmes, $f(x) \to 2$ ; pourtant $f(x) = 2$ chaque fois que $\sin x = 0$, c'est-à-dire en $\pi$, $2\pi$, $3\pi$…

::: resultat
Faux : un contre-exemple suffit, $2 + \dfrac{\sin x}{x}$ coupe la droite $y = 2$ une infinité de fois.
:::""",
            "figure_corrige": "q14_corrige",
        },
        {
            "id": "q15",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Composition avec l'exponentielle",
            "partie": "Fonction composée",
            "enonce": r"Donner la valeur exacte de $\lim\limits_{x \to +\infty} e^{\frac{1 - 2x}{x + 3}}$.",
            "nature": "nombre",
            "reponses": ["exp(-2)"],
            "placeholder": "valeur exacte",
            "acceptees": ["e^(-2)", "e^-2", "exp(-2)", "1/e^2", "1/exp(2)"],
            "refusees": ["e^2", "-2", "0", "e^(1/3)", "1"],
            "explication": r"""On calcule d'abord la limite de l'exposant (quotient de polynômes), puis on compose.

$\dfrac{1 - 2x}{x + 3}$ a la limite du quotient des termes dominants : $\dfrac{-2x}{x} = -2$.

Puis $\lim\limits_{X \to -2} e^{X} = e^{-2}$.

::: resultat
$\lim\limits_{x \to +\infty} e^{\frac{1 - 2x}{x + 3}} = e^{-2} = \dfrac{1}{e^{2}}$
:::

::: attention Erreur fréquente
Donner $-2$ : c'est la limite de l'exposant, pas celle de l'exponentielle.
:::""",
        },
        {
            "id": "q16",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Asymptotes d'une fonction homographique",
            "partie": "Méthodes du bac",
            "enonce": r"Soit $f(x) = \dfrac{3x - 1}{x + 2}$ sur $\mathbb{R} \setminus \{-2\}$. Quelles sont les asymptotes de sa courbe ?",
            "choix": [
                r"$x = -2$ et $y = 3$",
                r"$x = 2$ et $y = 3$",
                r"$x = -2$ et $y = -\dfrac{1}{2}$",
                r"$x = 3$ et $y = -2$",
            ],
            "bonne": 0,
            "explication": r"""- **En $\pm\infty$** : quotient des termes dominants $\dfrac{3x}{x} = 3$, donc $y = 3$ est asymptote horizontale.
- **En $-2$** : le dénominateur s'annule et le numérateur tend vers $3 \times (-2) - 1 = -7 \neq 0$, donc $f$ tend vers l'infini : $x = -2$ est asymptote verticale.

::: resultat
Asymptotes : $x = -2$ (verticale) et $y = 3$ (horizontale).
:::

::: attention Erreur fréquente
Prendre $x = 2$ : la valeur interdite est celle qui **annule** $x + 2$, soit $-2$.
:::""",
            "figure_corrige": "q16_corrige",
        },
]

# Quiz 4 « Exercice complet » (consigne du 2026-12-02) : fichier exercice.py, dans le même dossier
import importlib.util as _ilu
from pathlib import Path as _Path
_spec = _ilu.spec_from_file_location("exercice82", _Path(__file__).with_name("exercice.py"))
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": 'Limites, asymptotes et fonctions de référence',
        "intro": 'Lire une limite sur un graphique, reconnaître une asymptote, connaître les limites de référence.',
        "duree": 6,
        "parties": ["Limite d'une fonction en l'infini", 'Limite infinie en un réel', 'Fonctions de référence'],
        "questions": [_Q[i] for i in ('q01', 'q02', 'q04', 'q05', 'q14')],
    },
    {
        "titre": 'Opérations et formes indéterminées',
        "intro": 'Calculer une limite : quotients, forme 0/0, quantité conjuguée et composition.',
        "duree": 6,
        "parties": ['Opérations sur les limites', 'Fonction composée'],
        "questions": [_Q[i] for i in ('q03', 'q06', 'q07', 'q13', 'q15')],
    },
    {
        "titre": 'Comparaison, croissances comparées et méthodes du bac',
        "intro": "Théorèmes de comparaison, croissances comparées, asymptotes d'une fonction.",
        "duree": 6,
        "parties": ['Comparaison et encadrement', 'Croissances comparées', 'Méthodes du bac'],
        "questions": [_Q[i] for i in ('q10', 'q08', 'q16', 'q12', 'q11')],
    },
    EXERCICE,
]}
