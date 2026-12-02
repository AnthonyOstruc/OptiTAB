# -*- coding: utf-8 -*-
"""Quiz du chapitre « Fonctions sinus et cosinus » (Terminale, notion 84) : 3 quiz de 5 questions + épreuve de synthèse.

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py. Construction : python outils/construire_quiz.py <dossier>

Parties = sections du cours (cours_91.txt) : I, II, III, IV + VIII, V + IX, VI, VII, X. Autres valeurs que les exemples du cours.
"""

_CHAPITRE = {
    "notion": 84,
    "titre": "Fonctions sinus et cosinus",
    "parties": [
        "Cercle trigonométrique",
        "Périodicité et parité",
        "Dérivées et variations",
        "Équations et inéquations",
        "Étude d'une fonction",
        r"Fonctions $\sin(ax + b)$ et $\cos(ax + b)$",
        "Démontrer une inégalité",
        "Angles associés, primitives et suites",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : cercle, parité, dérivées
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Valeurs remarquables",
        "partie": "Cercle trigonométrique",
        "enonce": r"Quelles sont les coordonnées du point $M\left(\frac{\pi}{6}\right)$ du cercle trigonométrique ?",
        "figure": "a1_enonce",
        "choix": [
            r"$\left(\dfrac{\sqrt{3}}{2}\,;\dfrac{1}{2}\right)$",
            r"$\left(\dfrac{1}{2}\,;\dfrac{\sqrt{3}}{2}\right)$",
            r"$\left(\dfrac{\sqrt{2}}{2}\,;\dfrac{\sqrt{2}}{2}\right)$",
            r"$\left(\dfrac{1}{2}\,;\dfrac{1}{2}\right)$",
        ],
        "bonne": 0,
        "explication": r"""Les coordonnées de $M(x)$ sont $(\cos x\,;\sin x)$ : abscisse = cosinus, ordonnée = sinus.

D'après le tableau des valeurs remarquables, $\cos\dfrac{\pi}{6} = \dfrac{\sqrt{3}}{2}$ et $\sin\dfrac{\pi}{6} = \dfrac{1}{2}$.

::: resultat
$M\left(\frac{\pi}{6}\right)$ a pour coordonnées $\left(\dfrac{\sqrt{3}}{2}\,;\dfrac{1}{2}\right)$.
:::

::: attention Erreur fréquente
Inverser avec $\frac{\pi}{3}$ : pour un petit angle comme $\frac{\pi}{6}$, le point est proche de l'axe des abscisses, donc son ordonnée ($\frac{1}{2}$) est la plus petite.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Parité",
        "partie": "Périodicité et parité",
        "enonce": r"La fonction sinus est paire : sa courbe est symétrique par rapport à l'axe des ordonnées.",
        "reponse": False,
        "explication": r"""Pour tout réel $x$, $\sin(-x) = -\sin x$ : la fonction sinus est **impaire**. Par exemple, $\sin\left(-\frac{\pi}{2}\right) = -1$ alors que $\sin\frac{\pi}{2} = 1$.

Sa courbe est symétrique par rapport à l'**origine** du repère.

::: resultat
Faux : sinus est impaire (symétrie par rapport à l'origine) ; c'est cosinus qui est paire.
:::

::: attention Erreur fréquente
Confondre les deux fonctions : $\cos(-x) = \cos x$ (paire), mais $\sin(-x) = -\sin x$ (impaire).
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Relation cos² + sin² = 1",
        "partie": "Cercle trigonométrique",
        "enonce": r"On sait que $\cos x = \dfrac{3}{5}$ et que $x \in \left[-\dfrac{\pi}{2}\,;0\right]$. Calculer $\sin x$.",
        "nature": "nombre",
        "reponses": ["-4/5"],
        "placeholder": "valeur exacte",
        "acceptees": ["-4/5", "-0,8", "-0.8", "-sqrt(16/25)"],
        "refusees": ["4/5", "2/5", "-2/5", "16/25", "-16/25"],
        "explication": r"""On utilise $\cos^{2} x + \sin^{2} x = 1$ :

$$
\begin{aligned}
\sin^{2} x &= 1 - \left(\frac{3}{5}\right)^{2} \\
&= 1 - \frac{9}{25} = \frac{16}{25}
\end{aligned}
$$

Donc $\sin x = \dfrac{4}{5}$ ou $\sin x = -\dfrac{4}{5}$. Pour $x \in \left[-\frac{\pi}{2}\,;0\right]$, le point $M(x)$ est dans le quart de cercle situé **sous** l'axe des abscisses : $\sin x \le 0$.

::: resultat
$\sin x = -\dfrac{4}{5}$
:::

::: attention Erreur fréquente
Oublier le signe : $\sin^{2} x = \frac{16}{25}$ donne **deux** valeurs possibles, c'est l'intervalle qui permet de choisir.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Dérivées",
        "partie": "Dérivées et variations",
        "enonce": r"Associer chaque fonction à sa dérivée.",
        "gauche": [r"$\sin(3x)$", r"$\cos(2x + 1)$", r"$x\sin x$", r"$\sin^{2} x$"],
        "droite": [r"$3\cos(3x)$", r"$-2\sin(2x + 1)$", r"$\sin x + x\cos x$", r"$2\sin x\cos x$"],
        "explication": r"""On applique $\big(\sin(ax + b)\big)' = a\cos(ax + b)$ et $\big(\cos(ax + b)\big)' = -a\sin(ax + b)$, puis les formules $(uv)' = u'v + uv'$ et $(u^{2})' = 2uu'$.

- $\big(\sin(3x)\big)' = 3\cos(3x)$ ;
- $\big(\cos(2x + 1)\big)' = -2\sin(2x + 1)$ ;
- $(x\sin x)' = 1 \times \sin x + x \times \cos x$ ;
- $\left(\sin^{2} x\right)' = 2\sin x \times \cos x$.

::: resultat
$\sin(3x) \to 3\cos(3x)$ ; $\cos(2x + 1) \to -2\sin(2x + 1)$ ; $x\sin x \to \sin x + x\cos x$ ; $\sin^{2} x \to 2\sin x\cos x$.
:::

::: attention Erreur fréquente
Oublier le facteur $a$ ou le signe « $-$ » : $\cos' = -\sin$, et la dérivée de $\cos(2x + 1)$ contient le facteur $-2$.
:::""",
    },
    {
        "id": "a5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Limite remarquable",
        "partie": "Dérivées et variations",
        "enonce": r"Déterminer $\lim\limits_{x \to 0} \dfrac{\sin(3x)}{x}$.",
        "nature": "nombre",
        "reponses": ["3"],
        "placeholder": "un nombre",
        "acceptees": ["3", "3,0", "3*1"],
        "refusees": ["1", "0", "1/3", "-3"],
        "explication": r"""On fait apparaître la limite remarquable $\lim\limits_{X \to 0} \dfrac{\sin X}{X} = 1$ (nombre dérivé de $\sin$ en $0$) :

$$\frac{\sin(3x)}{x} = 3 \times \frac{\sin(3x)}{3x}$$

Quand $x \to 0$, $X = 3x \to 0$, donc $\dfrac{\sin(3x)}{3x} \to 1$.

::: resultat
$\lim\limits_{x \to 0} \dfrac{\sin(3x)}{x} = 3$
:::

::: attention Erreur fréquente
Répondre $1$ : la limite remarquable demande le **même** nombre au numérateur (dans le sinus) et au dénominateur.
:::""",
        "figure_corrige": "a5_corrige",
    },

    # ================================================================ quiz 2 : équations, inéquations, périodes
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Équation cos x = a",
        "partie": "Équations et inéquations",
        "enonce": r"Sur $[-\pi\,;\pi]$, l'équation $\cos x = \dfrac{1}{2}$ a pour ensemble de solutions :",
        "choix": [
            r"$\left\{-\dfrac{\pi}{3}\,;\dfrac{\pi}{3}\right\}$",
            r"$\left\{\dfrac{\pi}{3}\,;\dfrac{2\pi}{3}\right\}$",
            r"$\left\{\dfrac{\pi}{6}\,;\dfrac{5\pi}{6}\right\}$",
            r"$\left\{\dfrac{\pi}{3}\right\}$",
        ],
        "bonne": 0,
        "explication": r"""$\cos\dfrac{\pi}{3} = \dfrac{1}{2}$, et $\cos x = \cos a \iff x = a + 2k\pi$ ou $x = -a + 2k\pi$.

Sur le cercle, la droite verticale d'équation $x = \frac{1}{2}$ coupe le cercle en **deux** points : $M\left(\frac{\pi}{3}\right)$ et $M\left(-\frac{\pi}{3}\right)$, tous deux associés à des réels de $[-\pi\,;\pi]$.

::: resultat
$S = \left\{-\dfrac{\pi}{3}\,;\dfrac{\pi}{3}\right\}$
:::

::: attention Erreur fréquente
N'en garder qu'une : sur un intervalle de longueur $2\pi$, $\cos x = a$ avec $-1 \lt a \lt 1$ a **deux** solutions.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "saisie",
        "niveau": "Découverte",
        "theme": "Période",
        "partie": r"Fonctions $\sin(ax + b)$ et $\cos(ax + b)$",
        "enonce": r"Quelle est la période de la fonction $x \mapsto \cos(4x + 1)$ ?",
        "nature": "nombre",
        "reponses": ["pi/2"],
        "placeholder": "valeur exacte (π s'écrit pi)",
        "acceptees": ["pi/2", "π/2", "2pi/4", "2π/4"],
        "refusees": ["2pi", "pi/4", "4", "8pi", "pi"],
        "explication": r"""Les fonctions $x \mapsto \cos(ax + b)$ ont pour période $T = \dfrac{2\pi}{|a|}$. Ici $a = 4$ (le $+1$ ne change pas la période).

$$T = \frac{2\pi}{4} = \frac{\pi}{2}$$

::: resultat
La période est $\dfrac{\pi}{2}$.
:::

::: attention Erreur fréquente
Multiplier au lieu de diviser ($8\pi$) : plus $a$ est grand, plus la courbe oscille vite, donc plus la période est **courte**.
:::""",
    },
    {
        "id": "b3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Inéquation sin x ≥ a",
        "partie": "Équations et inéquations",
        "enonce": r"Sur $[0\,;2\pi]$, l'ensemble des solutions de $\sin x \ge \dfrac{\sqrt{3}}{2}$ est :",
        "figure": "b3_enonce",
        "choix": [
            r"$\left[\dfrac{\pi}{3}\,;\dfrac{2\pi}{3}\right]$",
            r"$\left]\dfrac{\pi}{3}\,;\dfrac{2\pi}{3}\right[$",
            r"$\left[\dfrac{\pi}{6}\,;\dfrac{5\pi}{6}\right]$",
            r"$\left[0\,;\dfrac{\pi}{3}\right] \cup \left[\dfrac{2\pi}{3}\,;2\pi\right]$",
        ],
        "bonne": 0,
        "explication": r"""On trace la droite horizontale d'équation $y = \frac{\sqrt{3}}{2}$ : elle coupe le cercle en $M\left(\frac{\pi}{3}\right)$ et $M\left(\frac{2\pi}{3}\right)$, car $\sin\frac{\pi}{3} = \sin\frac{2\pi}{3} = \frac{\sqrt{3}}{2}$.

Les points d'ordonnée **supérieure ou égale** à $\frac{\sqrt{3}}{2}$ forment l'arc situé au-dessus de cette droite, bornes comprises (inégalité large).

::: resultat
$S = \left[\dfrac{\pi}{3}\,;\dfrac{2\pi}{3}\right]$
:::

::: attention Erreur fréquente
Prendre $\frac{\pi}{6}$ : c'est $\cos\frac{\pi}{6}$ qui vaut $\frac{\sqrt{3}}{2}$, pas $\sin\frac{\pi}{6}$ ($= \frac{1}{2}$).
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Équation du second degré en sin x",
        "partie": "Équations et inéquations",
        "enonce": r"Remettre dans l'ordre la résolution de $2\sin^{2} x - 3\sin x + 1 = 0$ sur $[0\,;2\pi[$.",
        "etapes": [
            r"On pose $X = \sin x$, avec $-1 \le X \le 1$ : $2X^{2} - 3X + 1 = 0$.",
            r"$\Delta = (-3)^{2} - 4 \times 2 \times 1 = 1$, d'où $X = 1$ ou $X = \frac{1}{2}$.",
            r"Les deux valeurs sont dans $[-1\,;1]$ : on les garde toutes les deux.",
            r"$\sin x = 1$ donne $x = \frac{\pi}{2}$ ; $\sin x = \frac{1}{2}$ donne $x = \frac{\pi}{6}$ ou $x = \frac{5\pi}{6}$.",
            r"$S = \left\{\frac{\pi}{6}\,;\frac{\pi}{2}\,;\frac{5\pi}{6}\right\}$",
        ],
        "explication": r"""Méthode : **changement d'inconnue** $X = \sin x$, résolution de l'équation du second degré, tri des solutions (seules celles de $[-1\,;1]$ conviennent), puis **retour à $x$** sur l'intervalle demandé.

$X = \dfrac{3 - 1}{4} = \dfrac{1}{2}$ ou $X = \dfrac{3 + 1}{4} = 1$.

::: resultat
$S = \left\{\dfrac{\pi}{6}\,;\dfrac{\pi}{2}\,;\dfrac{5\pi}{6}\right\}$
:::

::: attention Erreur fréquente
S'arrêter aux valeurs de $X$ : on cherche $x$, il faut encore résoudre $\sin x = 1$ et $\sin x = \frac{1}{2}$.
:::""",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Période et parité",
        "partie": r"Fonctions $\sin(ax + b)$ et $\cos(ax + b)$",
        "enonce": r"Cocher les affirmations **vraies**.",
        "choix": [
            r"$x \mapsto \sin\left(\dfrac{x}{3}\right)$ a pour période $6\pi$.",
            r"$x \mapsto \cos(2x)$ est paire.",
            r"$x \mapsto \cos(3x)$ a pour période $\dfrac{\pi}{3}$.",
            r"$x \mapsto \sin\left(x^{2}\right)$ est périodique.",
            r"$x \mapsto \cos(\pi x)$ a pour période $2$.",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""On utilise $T = \dfrac{2\pi}{|a|}$ pour $\sin(ax + b)$ et $\cos(ax + b)$.

- $\sin\left(\frac{x}{3}\right)$ : $T = \dfrac{2\pi}{\frac{1}{3}} = 6\pi$.
- $\cos(-2x) = \cos(2x)$ : paire.
- $\cos(3x)$ : $T = \dfrac{2\pi}{3}$ ; avec $\frac{\pi}{3}$, $\cos\left(3x + \pi\right) = -\cos(3x)$, ce n'est pas une période.
- $\sin\left(x^{2}\right)$ n'est pas de la forme $\sin(ax + b)$ : ses oscillations se resserrent, elle n'est pas périodique.
- $\cos(\pi x)$ : $T = \dfrac{2\pi}{\pi} = 2$.

::: resultat
Vraies : $\sin\left(\frac{x}{3}\right)$ a pour période $6\pi$, $\cos(2x)$ est paire, $\cos(\pi x)$ a pour période $2$.
:::

::: attention Erreur fréquente
Croire que toute fonction avec un sinus est périodique : la formule $T = \frac{2\pi}{|a|}$ ne vaut que pour $\sin(ax + b)$ et $\cos(ax + b)$.
:::""",
        "figure_corrige": "b5_corrige",
    },

    # ================================================================ quiz 3 : étude, inégalité, compléments
    {
        "id": "c1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Angles associés",
        "partie": "Angles associés, primitives et suites",
        "enonce": r"Pour tout réel $x$, $\cos(\pi - x) = \cos x$.",
        "reponse": False,
        "explication": r"""Les points $M(x)$ et $M(\pi - x)$ sont symétriques par rapport à l'**axe des ordonnées** : même ordonnée, abscisses opposées.

Donc $\cos(\pi - x) = -\cos x$ et $\sin(\pi - x) = \sin x$. Contrôle avec $x = 0$ : $\cos\pi = -1$ alors que $\cos 0 = 1$.

::: resultat
Faux : $\cos(\pi - x) = -\cos x$.
:::

::: attention Erreur fréquente
Confondre avec $\sin(\pi - x) = \sin x$ : c'est le **sinus** qui est conservé, pas le cosinus.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Variations",
        "partie": "Étude d'une fonction",
        "enonce": r"Sur $[0\,;\pi]$, la fonction $f : x \mapsto \cos(2x)$ est croissante sur :",
        "choix": [
            r"$\left[\dfrac{\pi}{2}\,;\pi\right]$",
            r"$\left[0\,;\dfrac{\pi}{2}\right]$",
            r"$\left[\dfrac{\pi}{4}\,;\dfrac{3\pi}{4}\right]$",
            r"$[0\,;\pi]$",
        ],
        "bonne": 0,
        "explication": r"""On dérive : $f'(x) = -2\sin(2x)$. Pour $x \in [0\,;\pi]$, on a $2x \in [0\,;2\pi]$.

- $x \in \left[0\,;\frac{\pi}{2}\right]$ : $2x \in [0\,;\pi]$, $\sin(2x) \ge 0$, donc $f'(x) \le 0$ ;
- $x \in \left[\frac{\pi}{2}\,;\pi\right]$ : $2x \in [\pi\,;2\pi]$, $\sin(2x) \le 0$, donc $f'(x) \ge 0$.

::: resultat
$f$ est décroissante sur $\left[0\,;\frac{\pi}{2}\right]$ et croissante sur $\left[\dfrac{\pi}{2}\,;\pi\right]$, avec un minimum $f\left(\frac{\pi}{2}\right) = -1$.
:::

::: attention Erreur fréquente
Étudier le signe de $\sin x$ au lieu de $\sin(2x)$ : quand $x$ parcourt $[0\,;\pi]$, l'angle $2x$ fait un tour complet.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Limite par encadrement",
        "partie": "Étude d'une fonction",
        "enonce": r"Déterminer $\lim\limits_{x \to +\infty} \dfrac{2x + \cos x}{x}$.",
        "nature": "nombre",
        "reponses": ["2"],
        "placeholder": "un nombre",
        "acceptees": ["2", "2,0", "2+0"],
        "refusees": ["1", "0", "3", "+infini"],
        "explication": r"""On sépare : $\dfrac{2x + \cos x}{x} = 2 + \dfrac{\cos x}{x}$ pour $x \gt 0$.

$\cos x$ n'a pas de limite, mais $-1 \le \cos x \le 1$, donc

$$-\frac{1}{x} \le \frac{\cos x}{x} \le \frac{1}{x}$$

Les deux bornes tendent vers $0$ : par le théorème des gendarmes, $\dfrac{\cos x}{x} \to 0$.

::: resultat
$\lim\limits_{x \to +\infty} \dfrac{2x + \cos x}{x} = 2$
:::

::: attention Erreur fréquente
Conclure « pas de limite » parce que $\cos x$ n'en a pas : on **encadre** $\cos x$ entre $-1$ et $1$.
:::""",
    },
    {
        "id": "c4",
        "type": "ordre",
        "niveau": "Approfondissement",
        "theme": "Inégalité par une fonction différence",
        "partie": "Démontrer une inégalité",
        "enonce": r"Remettre dans l'ordre la démonstration : pour tout $x \ge 0$, $\cos x \ge 1 - x$.",
        "etapes": [
            r"On pose $d(x) = \cos x - 1 + x$ pour $x \ge 0$.",
            r"$d'(x) = -\sin x + 1$.",
            r"Comme $\sin x \le 1$, $d'(x) \ge 0$ : $d$ est croissante sur $[0\,;+\infty[$.",
            r"Or $d(0) = 0$, donc $d(x) \ge 0$ pour tout $x \ge 0$, c'est-à-dire $\cos x \ge 1 - x$.",
        ],
        "explication": r"""Méthode de la **fonction différence** : on étudie $d(x) = \cos x - (1 - x)$, on dérive, on obtient les variations de $d$, puis on conclut avec une valeur connue, $d(0) = \cos 0 - 1 + 0 = 0$.

::: resultat
Fonction différence → dérivée → $d$ croissante → $d(x) \ge d(0) = 0$.
:::

::: attention Erreur fréquente
Conclure « $d$ croissante » sans la valeur $d(0) = 0$ : une fonction croissante peut être négative.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Primitives, intégrales et suites",
        "partie": "Angles associés, primitives et suites",
        "enonce": r"Cocher les affirmations **vraies**.",
        "choix": [
            r"$\displaystyle\int_{0}^{\frac{\pi}{2}} \cos x\,\mathrm{d}x = 1$.",
            r"Une primitive de $x \mapsto \sin(2x)$ est $x \mapsto -\dfrac{1}{2}\cos(2x)$.",
            r"La suite $\left(\cos\dfrac{1}{n}\right)_{n \ge 1}$ converge vers $1$.",
            r"La suite $\left(\sin\dfrac{n\pi}{2}\right)$ converge vers $0$.",
            r"$\displaystyle\int_{0}^{2\pi} \cos x\,\mathrm{d}x = 2$.",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""- $\displaystyle\int_{0}^{\frac{\pi}{2}} \cos x\,\mathrm{d}x = \big[\sin x\big]_{0}^{\frac{\pi}{2}} = 1 - 0 = 1$.
- $\left(-\frac{1}{2}\cos(2x)\right)' = -\frac{1}{2} \times \big(-2\sin(2x)\big) = \sin(2x)$.
- $\frac{1}{n} \to 0$ et $\cos$ est continue en $0$, donc $\cos\frac{1}{n} \to \cos 0 = 1$.
- $\sin\frac{n\pi}{2}$ prend indéfiniment les valeurs $0$, $1$, $0$, $-1$ : pas de limite.
- $\displaystyle\int_{0}^{2\pi} \cos x\,\mathrm{d}x = \sin(2\pi) - \sin 0 = 0$ : sur une période, les parties positive et négative se compensent.

::: resultat
Vraies : l'intégrale vaut $1$, la primitive est juste, et $\cos\frac{1}{n} \to 1$.
:::

::: attention Erreur fréquente
Confondre intégrale et aire : $\displaystyle\int_{0}^{2\pi} \cos x\,\mathrm{d}x = 0$, alors que l'aire entre la courbe et l'axe vaut $4$.
:::""",
    },
]

# Quiz 4 « Épreuve de synthèse » (consigne du 2026-12-02) : fichier exercice.py, dans le même dossier
import importlib.util as _ilu
from pathlib import Path as _Path
_spec = _ilu.spec_from_file_location("exercice84", _Path(__file__).with_name("exercice.py"))
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Cercle, parité et dérivées",
        "intro": "Lire le cercle trigonométrique, utiliser la parité, dériver sinus et cosinus.",
        "duree": 6,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Équations, inéquations et périodes",
        "intro": "Résoudre sur le cercle, poser X = sin x, trouver la période de sin(ax + b).",
        "duree": 7,
        "parties": [_P[3], _P[5]],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Étude de fonction, inégalités et compléments",
        "intro": "Variations, limite par encadrement, fonction différence, angles associés, intégrales et suites.",
        "duree": 7,
        "parties": [_P[4], _P[6], _P[7]],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
