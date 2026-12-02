# -*- coding: utf-8 -*-
"""Quiz du chapitre « Calcul intégral » (Terminale, notion 89) : 3 quiz de 5 questions + épreuve de synthèse.

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py. Construction : python outils/construire_quiz.py <dossier>

Parties = sections du cours (cours_97.txt) : I + II, III + IX + X, IV + V, VI, VII, VIII. Autres fonctions que le cours.
"""

_CHAPITRE = {
    "notion": 89,
    "titre": "Calcul intégral",
    "parties": [
        "Intégrale, aire et primitive",
        "Propriétés et encadrements",
        "Aires et valeur moyenne",
        "Intégration par parties",
        "Méthode des rectangles",
        "Fonction définie par une intégrale",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : aire, primitive, propriétés
    {
        "id": "a1",
        "type": "saisie",
        "niveau": "Découverte",
        "theme": "Intégrale et aire",
        "partie": "Intégrale, aire et primitive",
        "enonce": r"La figure représente une fonction $f$ positive sur $[0\,;4]$. Calculer $\displaystyle\int_0^4 f(x)\,\mathrm{d}x$ en lisant le graphique.",
        "figure": "a1_enonce",
        "nature": "nombre",
        "reponses": ["6"],
        "placeholder": "un nombre",
        "acceptees": ["6", "6,0", "4+2"],
        "refusees": ["8", "4", "2", "10"],
        "explication": r"""$f$ est positive : l'intégrale est l'**aire** du domaine sous la courbe, en unités d'aire. On le découpe en figures simples.

- Sur $[0\,;2]$ : un rectangle de côtés $2$ et $2$, d'aire $4$.
- Sur $[2\,;4]$ : un triangle de base $2$ et de hauteur $2$, d'aire $\dfrac{2 \times 2}{2} = 2$.

::: resultat
$\displaystyle\int_0^4 f(x)\,\mathrm{d}x = 4 + 2 = 6$ u.a.
:::

::: attention Erreur fréquente
Compter le triangle comme un rectangle (on trouve $8$) : l'aire d'un triangle est la moitié de base × hauteur.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Calcul avec une primitive",
        "partie": "Intégrale, aire et primitive",
        "enonce": r"$\displaystyle\int_0^2 \left(3x^{2} - 1\right)\mathrm{d}x$ est égal à :",
        "choix": [r"$6$", r"$10$", r"$12$", r"$8$"],
        "bonne": 0,
        "explication": r"""Une primitive de $3x^{2} - 1$ est $F(x) = x^{3} - x$.

$$\int_0^2 \left(3x^{2} - 1\right)\mathrm{d}x = \big[x^{3} - x\big]_0^2 = (8 - 2) - 0$$

::: resultat
L'intégrale vaut $6$.
:::

::: attention Erreur fréquente
Calculer avec la **dérivée** $6x$ (on trouve $12$) au lieu d'une primitive.
:::""",
    },
    {
        "id": "a3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Calculer avec une primitive",
        "partie": "Intégrale, aire et primitive",
        "enonce": r"Associer chaque intégrale à sa valeur.",
        "gauche": [
            r"$\displaystyle\int_1^4 \frac{1}{\sqrt{x}}\,\mathrm{d}x$",
            r"$\displaystyle\int_0^{\frac{\pi}{2}} \cos x\,\mathrm{d}x$",
            r"$\displaystyle\int_0^1 e^{2x}\,\mathrm{d}x$",
            r"$\displaystyle\int_0^1 x^{3}\,\mathrm{d}x$",
        ],
        "droite": [r"$2$", r"$1$", r"$\dfrac{e^{2} - 1}{2}$", r"$\dfrac{1}{4}$"],
        "explication": r"""On choisit une primitive $F$, puis on calcule $F(b) - F(a)$.

- $\big[2\sqrt{x}\big]_1^4 = 4 - 2 = 2$ ;
- $\big[\sin x\big]_0^{\frac{\pi}{2}} = 1 - 0 = 1$ ;
- $\left[\dfrac{1}{2}e^{2x}\right]_0^1 = \dfrac{e^{2}}{2} - \dfrac{1}{2} = \dfrac{e^{2} - 1}{2}$ ;
- $\left[\dfrac{x^{4}}{4}\right]_0^1 = \dfrac{1}{4}$.

::: resultat
$2$ ; $1$ ; $\dfrac{e^{2} - 1}{2}$ ; $\dfrac{1}{4}$.
:::

::: attention Erreur fréquente
Calculer $F(a) - F(b)$ : c'est toujours **borne du haut moins borne du bas**. Et ne pas oublier le $\frac{1}{2}$ de la primitive de $e^{2x}$.
:::""",
    },
    {
        "id": "a4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Relation de Chasles",
        "partie": "Propriétés et encadrements",
        "enonce": r"Si $\displaystyle\int_0^3 f(x)\,\mathrm{d}x = 5$ et $\displaystyle\int_1^3 f(x)\,\mathrm{d}x = 2$, alors $\displaystyle\int_0^1 f(x)\,\mathrm{d}x = 3$.",
        "reponse": True,
        "explication": r"""Relation de Chasles : $\displaystyle\int_0^3 f = \int_0^1 f + \int_1^3 f$, donc $5 = \displaystyle\int_0^1 f + 2$.

::: resultat
Vrai : $\displaystyle\int_0^1 f(x)\,\mathrm{d}x = 5 - 2 = 3$.
:::

::: attention Erreur fréquente
Additionner au lieu de soustraire ($7$) : l'intervalle $[0\,;3]$ est découpé en $[0\,;1]$ et $[1\,;3]$.
:::""",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Encadrer une intégrale",
        "partie": "Propriétés et encadrements",
        "enonce": r"On pose $I = \displaystyle\int_0^1 e^{x^{2}}\,\mathrm{d}x$ (on ne connaît pas de primitive simple). Cocher les affirmations **vraies**.",
        "choix": [
            r"$I \ge 1$",
            r"$I \le e$",
            r"$I \ge \dfrac{4}{3}$",
            r"$I \le 1$",
            r"$I = e - 1$",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""Sur $[0\,;1]$, $0 \le x^{2} \le 1$, donc $1 \le e^{x^{2}} \le e$ ; de plus $e^{u} \ge 1 + u$, donc $e^{x^{2}} \ge 1 + x^{2}$. Les bornes sont dans l'ordre croissant : on intègre.

- $\displaystyle\int_0^1 1\,\mathrm{d}x = 1 \le I \le \int_0^1 e\,\mathrm{d}x = e$.
- $I \ge \displaystyle\int_0^1 \left(1 + x^{2}\right)\mathrm{d}x = 1 + \frac{1}{3} = \frac{4}{3}$.
- $I \le 1$ contredit $I \ge \frac{4}{3}$ ; $e - 1$ serait l'intégrale de $e^{x}$, pas de $e^{x^{2}}$ (en fait $I \approx 1{,}46$).

::: resultat
Vraies : $I \ge 1$, $I \le e$ et $I \ge \dfrac{4}{3}$.
:::

::: attention Erreur fréquente
Intégrer $e^{x^{2}}$ comme $e^{x}$ : sans forme $u'e^{u}$, on ne peut qu'**encadrer**.
:::""",
        "figure_corrige": "a5_corrige",
    },

    # ================================================================ quiz 2 : aires, valeur moyenne, intégration par parties
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Aire algébrique",
        "partie": "Aires et valeur moyenne",
        "enonce": r"$\displaystyle\int_{-2}^{2} x^{3}\,\mathrm{d}x$ est égal à :",
        "choix": [r"$0$", r"$8$", r"$4$", r"$16$"],
        "bonne": 0,
        "explication": r"""$$\int_{-2}^{2} x^{3}\,\mathrm{d}x = \left[\frac{x^{4}}{4}\right]_{-2}^{2} = 4 - 4$$

L'intégrale est une aire **algébrique** : la partie sous l'axe ($x \lt 0$) compte négativement et compense exactement la partie au-dessus.

::: resultat
L'intégrale vaut $0$, alors que l'aire coloriée vaut $4 + 4 = 8$ u.a.
:::

::: attention Erreur fréquente
Confondre intégrale et aire : pour une aire, on intègre $-f$ sur la partie où $f \le 0$.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "saisie",
        "niveau": "Découverte",
        "theme": "Valeur moyenne",
        "partie": "Aires et valeur moyenne",
        "enonce": r"Calculer la valeur moyenne de $f(x) = 3x^{2}$ sur $[0\,;2]$.",
        "nature": "nombre",
        "reponses": ["4"],
        "placeholder": "un nombre",
        "acceptees": ["4", "4,0", "8/2"],
        "refusees": ["3", "6", "8", "12"],
        "explication": r"""$$\mu = \frac{1}{2 - 0}\int_0^2 3x^{2}\,\mathrm{d}x = \frac{1}{2}\big[x^{3}\big]_0^2 = \frac{8}{2}$$

::: resultat
$\mu = 4$ : le rectangle de base $[0\,;2]$ et de hauteur $4$ a la même aire ($8$) que le domaine sous la courbe.
:::

::: attention Erreur fréquente
Prendre $\dfrac{f(0) + f(2)}{2} = 6$ ou $f(1) = 3$ : la valeur moyenne se calcule avec une **intégrale**.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Aire entre deux courbes",
        "partie": "Aires et valeur moyenne",
        "enonce": r"Quelle est l'aire du domaine compris entre la droite $y = 2x$ et la parabole $y = x^{2}$, pour $x \in [0\,;2]$ ?",
        "figure": "b3_enonce",
        "choix": [r"$\dfrac{4}{3}$ u.a.", r"$-\dfrac{4}{3}$ u.a.", r"$\dfrac{8}{3}$ u.a.", r"$4$ u.a."],
        "bonne": 0,
        "explication": r"""Sur $[0\,;2]$, $2x - x^{2} = x(2 - x) \ge 0$ : la droite est **au-dessus** de la parabole.

$$
\begin{aligned}
\mathcal{A} &= \int_0^2 \left(2x - x^{2}\right)\mathrm{d}x \\
&= \left[x^{2} - \frac{x^{3}}{3}\right]_0^2 = 4 - \frac{8}{3}
\end{aligned}
$$

::: resultat
$\mathcal{A} = \dfrac{4}{3}$ u.a.
:::

::: attention Erreur fréquente
Intégrer « bas moins haut » ($x^{2} - 2x$) : on trouve $-\frac{4}{3}$, et une aire n'est jamais négative.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Intégration par parties",
        "partie": "Intégration par parties",
        "enonce": r"Remettre dans l'ordre le calcul de $\displaystyle\int_0^{\pi} x\sin x\,\mathrm{d}x$ par parties.",
        "etapes": [
            r"On pose $u(x) = x$ et $v'(x) = \sin x$, donc $u'(x) = 1$ et $v(x) = -\cos x$.",
            r"$\displaystyle\int_0^{\pi} x\sin x\,\mathrm{d}x = \big[-x\cos x\big]_0^{\pi} - \int_0^{\pi} (-\cos x)\,\mathrm{d}x$",
            r"$\big[-x\cos x\big]_0^{\pi} = -\pi\cos\pi - 0 = \pi$",
            r"$\displaystyle\int_0^{\pi} \cos x\,\mathrm{d}x = \big[\sin x\big]_0^{\pi} = 0$, donc l'intégrale vaut $\pi$.",
        ],
        "explication": r"""Formule : $\displaystyle\int_a^b uv' = \big[uv\big]_a^b - \int_a^b u'v$. On dérive $x$ (il disparaît) et on primitive $\sin x$.

::: resultat
$\displaystyle\int_0^{\pi} x\sin x\,\mathrm{d}x = \pi$
:::

::: attention Erreur fréquente
Se tromper de signe : $v(x) = -\cos x$, et la formule contient déjà un « $-$ » devant la seconde intégrale.
:::""",
    },
    {
        "id": "b5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Par parties avec ln",
        "partie": "Intégration par parties",
        "enonce": r"Calculer la valeur exacte de $\displaystyle\int_1^e x\ln x\,\mathrm{d}x$.",
        "nature": "nombre",
        "reponses": ["(e^2+1)/4"],
        "placeholder": "valeur exacte",
        "acceptees": ["(e^2+1)/4", "e^2/4+1/4", "(exp(2)+1)/4", "(e²+1)/4"],
        "refusees": ["e^2/2", "(e^2-1)/4", "1", "e^2/4", "(e^2+1)/2"],
        "explication": r"""On dérive $\ln x$ : $u(x) = \ln x$, $u'(x) = \dfrac{1}{x}$ ; $v'(x) = x$, $v(x) = \dfrac{x^{2}}{2}$.

$$
\begin{aligned}
\int_1^e x\ln x\,\mathrm{d}x &= \left[\frac{x^{2}}{2}\ln x\right]_1^e - \int_1^e \frac{x}{2}\,\mathrm{d}x \\
&= \frac{e^{2}}{2} - \left[\frac{x^{2}}{4}\right]_1^e \\
&= \frac{e^{2}}{2} - \frac{e^{2} - 1}{4}
\end{aligned}
$$

::: resultat
$\displaystyle\int_1^e x\ln x\,\mathrm{d}x = \dfrac{e^{2} + 1}{4}$
:::

::: attention Erreur fréquente
Choisir $u(x) = x$ : il faudrait alors une primitive de $\ln x$, ce qui complique tout. On dérive le $\ln$.
:::""",
    },

    # ================================================================ quiz 3 : rectangles, fonction intégrale
    {
        "id": "c1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Dérivée d'une fonction intégrale",
        "partie": "Fonction définie par une intégrale",
        "enonce": r"Pour $x \ge 0$, on pose $F(x) = \displaystyle\int_2^x \sqrt{1 + t^{3}}\,\mathrm{d}t$. Alors $F'(x) = \sqrt{1 + x^{3}}$.",
        "reponse": True,
        "explication": r"""$t \mapsto \sqrt{1 + t^{3}}$ est continue sur $[0\,;+\infty[$ : $F$ est sa primitive qui s'annule en $2$. On remplace simplement $t$ par $x$, **sans** chercher de primitive.

::: resultat
Vrai : $F'(x) = \sqrt{1 + x^{3}}$ (et $F(2) = 0$).
:::

::: attention Erreur fréquente
Vouloir calculer une primitive de $\sqrt{1 + t^{3}}$ : elle n'est pas nécessaire, et d'ailleurs elle ne s'exprime pas simplement.
:::""",
    },
    {
        "id": "c2",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Rectangles à gauche",
        "partie": "Méthode des rectangles",
        "enonce": r"On approche $\displaystyle\int_0^1 x^{2}\,\mathrm{d}x$ avec $4$ rectangles « à gauche » (figure). Leur aire totale vaut :",
        "figure": "c2_enonce",
        "choix": [r"$0{,}218\,75$", r"$0{,}468\,75$", r"$\dfrac{1}{3}$", r"$0{,}25$"],
        "bonne": 0,
        "explication": r"""Largeur $h = \dfrac{1 - 0}{4} = 0{,}25$ ; hauteurs à gauche : $f(0)$, $f(0{,}25)$, $f(0{,}5)$, $f(0{,}75)$.

$$0{,}25 \times (0 + 0{,}0625 + 0{,}25 + 0{,}5625) = 0{,}25 \times 0{,}875$$

::: resultat
Aire des rectangles : $0{,}218\,75$, valeur approchée **par défaut** de $\dfrac{1}{3}$ (la fonction est croissante).
:::

::: attention Erreur fréquente
Prendre les hauteurs à droite ($0{,}468\,75$, approximation par excès) ou oublier de multiplier par la largeur $h$.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Variations d'une fonction intégrale",
        "partie": "Fonction définie par une intégrale",
        "enonce": r"Pour $x \ge 0$, on pose $F(x) = \displaystyle\int_0^x (t - 1)\,e^{t}\,\mathrm{d}t$. Sur $[0\,;+\infty[$, $F$ admet un minimum en :",
        "choix": [r"$x = 1$", r"$x = 0$", r"$x = 2$", r"$F$ n'a pas de minimum"],
        "bonne": 0,
        "explication": r"""$F'(x) = (x - 1)e^{x}$, du signe de $x - 1$ : $F$ décroît sur $[0\,;1]$ puis croît sur $[1\,;+\infty[$.

Valeur du minimum (par parties, $(t - 2)e^{t}$ est une primitive) : $F(1) = \big[(t - 2)e^{t}\big]_0^1 = -e + 2$.

::: resultat
$F$ admet un minimum en $x = 1$, égal à $2 - e \approx -0{,}72$.
:::

::: attention Erreur fréquente
Répondre $x = 0$ parce que $F(0) = 0$ : $F$ continue à décroître après $0$, car $(t - 1)e^{t} \lt 0$ sur $[0\,;1[$.
:::""",
    },
    {
        "id": "c4",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Encadrement par les rectangles",
        "partie": "Méthode des rectangles",
        "enonce": r"On encadre $\displaystyle\int_1^2 \frac{1}{x}\,\mathrm{d}x$ avec $2$ rectangles de largeur $0{,}5$. Cocher les affirmations **vraies**.",
        "choix": [
            r"La somme des rectangles à gauche vaut $\dfrac{5}{6}$.",
            r"Comme $x \mapsto \frac{1}{x}$ est décroissante, la somme à gauche est une valeur approchée **par excès**.",
            r"$\dfrac{7}{12} \le \ln 2 \le \dfrac{5}{6}$.",
            r"La somme des rectangles à droite est une valeur approchée par excès.",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""- À gauche : $0{,}5 \times \left(f(1) + f(1{,}5)\right) = 0{,}5 \times \left(1 + \frac{2}{3}\right) = \frac{5}{6}$.
- À droite : $0{,}5 \times \left(\frac{2}{3} + \frac{1}{2}\right) = \frac{7}{12}$.
- $f$ décroissante : la hauteur à gauche est la plus grande sur chaque intervalle, donc somme à gauche **par excès**, somme à droite **par défaut**.
- $\displaystyle\int_1^2 \frac{1}{x}\,\mathrm{d}x = \ln 2 \approx 0{,}693$, bien entre $\frac{7}{12} \approx 0{,}583$ et $\frac{5}{6} \approx 0{,}833$.

::: resultat
Vraies : somme à gauche $\frac{5}{6}$, par excès ; $\frac{7}{12} \le \ln 2 \le \frac{5}{6}$.
:::

::: attention Erreur fréquente
Retenir « à gauche = par défaut » sans regarder le sens de variation : c'est vrai pour une fonction **croissante** seulement.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Limite d'une fonction intégrale",
        "partie": "Fonction définie par une intégrale",
        "enonce": r"Pour $x \ge 0$, $G(x) = \displaystyle\int_0^x t\,e^{-t^{2}}\,\mathrm{d}t$. Déterminer $\lim\limits_{x \to +\infty} G(x)$.",
        "nature": "nombre",
        "reponses": ["1/2"],
        "placeholder": "valeur exacte",
        "acceptees": ["1/2", "0,5", "0.5"],
        "refusees": ["0", "1", "+infini", "-1/2", "2"],
        "explication": r"""Forme $u'e^{u}$ avec $u(t) = -t^{2}$, $u'(t) = -2t$ : $t\,e^{-t^{2}} = -\dfrac{1}{2} \times (-2t)e^{-t^{2}}$, de primitive $-\dfrac{1}{2}e^{-t^{2}}$.

$$G(x) = \left[-\frac{1}{2}e^{-t^{2}}\right]_0^x = \frac{1}{2} - \frac{1}{2}e^{-x^{2}}$$

Quand $x \to +\infty$, $e^{-x^{2}} \to 0$.

::: resultat
$\lim\limits_{x \to +\infty} G(x) = \dfrac{1}{2}$
:::

::: attention Erreur fréquente
Penser qu'une intégrale « jusqu'à l'infini » est infinie : la fonction intégrée tend très vite vers $0$, l'aire reste finie.
:::""",
    },
]

# Quiz 4 « Épreuve de synthèse » (consigne du 2026-12-02) : fichier exercice.py, dans le même dossier
import importlib.util as _ilu
from pathlib import Path as _Path
_spec = _ilu.spec_from_file_location("exercice89", _Path(__file__).with_name("exercice.py"))
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Aire, primitive et propriétés",
        "intro": "Lire une intégrale comme une aire, la calculer avec une primitive, utiliser Chasles et encadrer.",
        "duree": 6,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Aires, valeur moyenne et parties",
        "intro": "Aire algébrique, aire entre deux courbes, valeur moyenne et intégration par parties.",
        "duree": 7,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Rectangles et fonctions intégrales",
        "intro": "Approcher une intégrale par des rectangles, étudier une fonction définie par une intégrale.",
        "duree": 7,
        "parties": _P[4:6],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
