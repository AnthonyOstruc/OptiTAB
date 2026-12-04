# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Techniques fondamentales de calcul différentiel et intégral »
(MPSI, 461). Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min
au plus.
La fonction f(x) = e^{−x} sin(4x) sur [0 ; +∞[ : dérivée d'un produit, équation y'' + 2y' + 17y = 0, premier
maximum (tan 4x₀ = 4), fonction complexe g(x) = e^{(−1+4i)x} (dérivée, module, partie imaginaire, primitive),
primitive F(x) = −e^{−x}(sin 4x + 4 cos 4x)/17, aires I_n en progression géométrique de raison e^{−π/4},
limite des aires (4/17)·coth(π/8), bilan.
Données différentes du cours (y'' + 2y' + 10y = 0, e^{−x} sin 3x ; primitive de e^{2x} sin x) et des exercices
(∫ e^{−x} sin 2x). Tous les nombres sont recalculés par verif_quiz.py (sympy).
"""
PARTIES = [
    "Généralités sur les fonctions",
    "Dérivation",
    "Fonctions usuelles",
    "Fonctions à valeurs complexes",
    "Primitives et calcul intégral",
    "Équations différentielles linéaires du premier ordre",
    "Équations différentielles linéaires du second ordre à coefficients constants",
]
_I, _II, _III, _IV, _V, _VI, _VII = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : une sinusoïde amortie",
    "intro": "Une épreuve en 8 questions : une dérivée, une équation différentielle, un maximum, une fonction à valeurs complexes, une primitive, des aires en progression géométrique, leur somme et un bilan.",
    "duree": 25,
    "parties": [_II, _IV, _V, _VII],
    "contexte": r"""On considère la fonction $f$ définie sur $\left[0\,;+\infty\right[$ par
$$f(x) = \mathrm{e}^{-x}\sin(4x).$$
Elle s'annule en chaque multiple de $\dfrac{\pi}{4}$ et change de signe à chacun de ces zéros.""",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Dériver un produit",
            "partie": _II,
            "enonce": r"Pour tout réel $x \ge 0$, que vaut $f'(x)$ ?",
            "choix": [
                r"$\mathrm{e}^{-x}\big(4\cos(4x) - \sin(4x)\big)$",
                r"$\mathrm{e}^{-x}\big(\cos(4x) - \sin(4x)\big)$",
                r"$\mathrm{e}^{-x}\big(\sin(4x) - 4\cos(4x)\big)$",
                r"$-4\,\mathrm{e}^{-x}\cos(4x)$",
            ],
            "bonne": 0,
            "explication": r"""1. **Un produit $uv$** : $u(x) = \mathrm{e}^{-x}$ et $v(x) = \sin(4x)$, avec $u'(x) = -\mathrm{e}^{-x}$ et $v'(x) = 4\cos(4x)$ (dérivée d'une composée : le facteur $4$ vient de $(4x)' = 4$).
2. **La formule $(uv)' = u'v + uv'$** : $f'(x) = -\mathrm{e}^{-x}\sin(4x) + 4\,\mathrm{e}^{-x}\cos(4x) = \mathrm{e}^{-x}\big(4\cos(4x) - \sin(4x)\big)$.
3. **Contrôle** : $f'(0) = 4$ ; la courbe de $f$ part de l'origine avec une pente $4$, et $f'$ s'annule là où $f$ atteint ses extremums (figure).

::: resultat
$f'(x) = \mathrm{e}^{-x}\big(4\cos(4x) - \sin(4x)\big)$.
:::

::: attention Erreur fréquente
Dériver $\sin(4x)$ en $\cos(4x)$ : on oublie le facteur $4$ de la composée et l'on obtient $\mathrm{e}^{-x}\big(\cos(4x) - \sin(4x)\big)$. La dérivée de $\sin(ax)$ est $a\cos(ax)$.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Équation du second ordre",
            "partie": _VII,
            "enonce": r"La fonction $f$ est solution sur $\left[0\,;+\infty\right[$ de l'équation différentielle $y'' + 2y' + 17y = 0$.",
            "reponse": True,
            "explication": r"""1. **L'équation caractéristique** : $r^2 + 2r + 17 = 0$ a pour discriminant $\Delta = 4 - 68 = -64 = (8\mathrm{i})^2$, d'où les racines $-1 \pm 4\mathrm{i}$.
2. **Les solutions** : ce sont les $x \mapsto \mathrm{e}^{-x}\big(\lambda\cos(4x) + \mu\sin(4x)\big)$ ; $f$ correspond à $\lambda = 0$ et $\mu = 1$.
3. **Contrôle direct** : $f''(x) = \mathrm{e}^{-x}\big(-8\cos(4x) - 15\sin(4x)\big)$ ; dans $f'' + 2f' + 17f$, les coefficients de $\mathrm{e}^{-x}\cos(4x)$ donnent $-8 + 8 + 0 = 0$ et ceux de $\mathrm{e}^{-x}\sin(4x)$ donnent $-15 - 2 + 17 = 0$ (figure).

::: resultat
Vrai : $f'' + 2f' + 17f = 0$.
:::

::: attention Erreur fréquente
Lire les racines $-1 \pm 4\mathrm{i}$ à l'envers : la partie **réelle** $-1$ donne le facteur $\mathrm{e}^{-x}$, la partie **imaginaire** $4$ donne $\cos(4x)$ et $\sin(4x)$, et non $\mathrm{e}^{4x}\big(\lambda\cos x + \mu\sin x\big)$.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Premier maximum",
            "partie": _II,
            "enonce": r"Le premier maximum de $f$ sur $\left]0\,;+\infty\right[$ est atteint en un réel $x_0$. Que vaut $\tan(4x_0)$ ?",
            "nature": "nombre",
            "reponses": ["4"],
            "acceptees": ["4"],
            "refusees": ["1", "1/4", "-4", "0"],
            "tolerance": 0,
            "placeholder": "tan(4x₀)",
            "explication": r"""1. **Annuler la dérivée** : $f'(x) = 0$ équivaut à $4\cos(4x) = \sin(4x)$ ; comme $\cos(4x) \ne 0$ en ces points (sinon $\sin(4x)$ serait nul aussi), c'est $\tan(4x) = 4$.
2. **Le signe de $f'$** : $f'(0) = 4 \gt 0$, et $f'$ change de signe en son premier zéro $x_0 = \frac{1}{4}\operatorname{Arctan} 4 \approx 0{,}331$ : $f$ croît puis décroît, c'est un maximum (figure).
3. **Contrôle** : $x_0 \approx 0{,}331$ est un peu avant $\frac{\pi}{8} \approx 0{,}393$, où $\sin(4x)$ vaut $1$ : le facteur $\mathrm{e}^{-x}$, qui décroît, avance le maximum.

::: resultat
$\tan(4x_0) = 4$, soit $x_0 = \dfrac{1}{4}\operatorname{Arctan} 4 \approx 0{,}331$.
:::

::: attention Erreur fréquente
Placer le maximum là où $\sin(4x) = 1$, en $x = \frac{\pi}{8}$ : on oublie le facteur $\mathrm{e}^{-x}$. On annule la dérivée du **produit**, pas celle du seul sinus.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "associer",
            "niveau": "Entraînement",
            "theme": "Une fonction à valeurs complexes",
            "partie": _IV,
            "enonce": r"On pose, pour tout réel $x$, $g(x) = \mathrm{e}^{(-1 + 4\mathrm{i})x}$. Associer chaque expression à sa valeur.",
            "gauche": [r"$g'(x)$", r"$|g(x)|$", r"$\operatorname{Im} g(x)$", r"une primitive de $g$"],
            "droite": [
                r"$(-1 + 4\mathrm{i})\,\mathrm{e}^{(-1 + 4\mathrm{i})x}$",
                r"$\mathrm{e}^{-x}$",
                r"$f(x)$",
                r"$-\dfrac{1 + 4\mathrm{i}}{17}\,\mathrm{e}^{(-1 + 4\mathrm{i})x}$",
            ],
            "explication": r"""1. **Dérivée de $\exp(\varphi)$** : avec $\varphi(x) = (-1 + 4\mathrm{i})x$, $g' = \varphi' \times g = (-1 + 4\mathrm{i})\,g$.
2. **Forme exponentielle** : $g(x) = \mathrm{e}^{-x}\,\mathrm{e}^{4\mathrm{i}x} = \mathrm{e}^{-x}\big(\cos(4x) + \mathrm{i}\sin(4x)\big)$ ; donc $|g(x)| = \mathrm{e}^{-x}$ et $\operatorname{Im} g(x) = \mathrm{e}^{-x}\sin(4x) = f(x)$ : le point $g(x)$ tourne autour de $O$ en se rapprochant de lui, et son ordonnée est $f(x)$ (figure).
3. **Une primitive** : $\dfrac{g}{-1 + 4\mathrm{i}}$, et $\dfrac{1}{-1 + 4\mathrm{i}} = \dfrac{-1 - 4\mathrm{i}}{(-1)^2 + 4^2} = -\dfrac{1 + 4\mathrm{i}}{17}$.

::: resultat
$g'(x) = (-1 + 4\mathrm{i})\,\mathrm{e}^{(-1 + 4\mathrm{i})x}$ ; $|g(x)| = \mathrm{e}^{-x}$ ; $\operatorname{Im} g(x) = f(x)$ ; une primitive : $-\dfrac{1 + 4\mathrm{i}}{17}\,\mathrm{e}^{(-1 + 4\mathrm{i})x}$.
:::

::: attention Erreur fréquente
Diviser par $4\mathrm{i}$ pour primitiver, en oubliant la partie réelle $-1$ de l'exposant : une primitive de $x \mapsto \mathrm{e}^{ax}$ ($a \in \mathbb{C}$ non nul) est $x \mapsto \frac{1}{a}\,\mathrm{e}^{ax}$, avec $a$ tout entier.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Primitive par l'exponentielle complexe",
            "partie": _V,
            "enonce": r"Laquelle de ces fonctions est une primitive de $f$ sur $\left[0\,;+\infty\right[$ ?",
            "choix": [
                r"$F : x \mapsto -\dfrac{1}{17}\,\mathrm{e}^{-x}\big(\sin(4x) + 4\cos(4x)\big)$",
                r"$F : x \mapsto \dfrac{1}{17}\,\mathrm{e}^{-x}\big(\sin(4x) + 4\cos(4x)\big)$",
                r"$F : x \mapsto -\dfrac{1}{17}\,\mathrm{e}^{-x}\big(4\sin(4x) + \cos(4x)\big)$",
                r"$F : x \mapsto -\dfrac{1}{4}\,\mathrm{e}^{-x}\cos(4x)$",
            ],
            "bonne": 0,
            "explication": r"""1. **Passer par $g$** : $f = \operatorname{Im} g$, donc $F = \operatorname{Im} G$, où $G(x) = -\frac{1 + 4\mathrm{i}}{17}\,\mathrm{e}^{-x}\big(\cos(4x) + \mathrm{i}\sin(4x)\big)$ est la primitive trouvée à la question précédente.
2. **Partie imaginaire** : $\operatorname{Im}\big[(1 + 4\mathrm{i})(\cos(4x) + \mathrm{i}\sin(4x))\big] = \sin(4x) + 4\cos(4x)$, d'où $F(x) = -\frac{1}{17}\,\mathrm{e}^{-x}\big(\sin(4x) + 4\cos(4x)\big)$.
3. **Contrôle par dérivation** : $17F'(x)$ vaut $\mathrm{e}^{-x}\big(\sin(4x) + 4\cos(4x)\big)$ moins $\mathrm{e}^{-x}\big(4\cos(4x) - 16\sin(4x)\big)$, soit $17\,\mathrm{e}^{-x}\sin(4x)$ : on retrouve $F' = f$ ; $F$ croît là où $f \gt 0$ et décroît là où $f \lt 0$ (figure).

::: resultat
$F(x) = -\dfrac{1}{17}\,\mathrm{e}^{-x}\big(\sin(4x) + 4\cos(4x)\big)$.
:::

::: attention Erreur fréquente
Primitiver chaque facteur séparément, ce qui donne $-\frac{1}{4}\,\mathrm{e}^{-x}\cos(4x)$ : une primitive d'un produit n'est **pas** le produit des primitives. Sa dérivée vaut $\mathrm{e}^{-x}\sin(4x) + \frac{1}{4}\mathrm{e}^{-x}\cos(4x) \ne f(x)$.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "ordre",
            "niveau": "Approfondissement",
            "theme": "Des aires en progression géométrique",
            "partie": _V,
            "figure": "x6_enonce",
            "enonce": r"Pour tout entier $n \ge 0$, on pose $I_n = \displaystyle\int_{n\pi/4}^{(n + 1)\pi/4} |f(x)|\,\mathrm{d}x$. Remettre dans l'ordre les étapes du calcul de $I_n$.",
            "etapes": [
                r"Sur $\left[\frac{n\pi}{4}\,;\frac{(n + 1)\pi}{4}\right]$, $\sin(4x)$ a le signe de $(-1)^n$, donc $|f(x)| = (-1)^n\,\mathrm{e}^{-x}\sin(4x).$",
                r"Changer de variable, $x = t + \frac{n\pi}{4}$ : $\sin(4t + n\pi) = (-1)^n\sin(4t)$ et $\mathrm{d}x = \mathrm{d}t.$",
                r"En déduire $I_n = \mathrm{e}^{-n\pi/4}\,I_0$ : la suite $(I_n)$ est géométrique de raison $\mathrm{e}^{-\pi/4}.$",
                r"Calculer $I_0 = F\left(\frac{\pi}{4}\right) - F(0)$, soit $I_0 = \frac{4\left(1 + \mathrm{e}^{-\pi/4}\right)}{17}.$",
            ],
            "explication": r"""1. **Enlever la valeur absolue** : sur chaque intervalle $\left[\frac{n\pi}{4}\,;\frac{(n + 1)\pi}{4}\right]$, $4x$ parcourt $[n\pi\,;(n + 1)\pi]$, où le sinus garde le signe de $(-1)^n$.
2. **Le changement de variable** : $I_n = \displaystyle\int_0^{\pi/4} (-1)^n\,\mathrm{e}^{-t - n\pi/4}\,(-1)^n\sin(4t)\,\mathrm{d}t = \mathrm{e}^{-n\pi/4}\int_0^{\pi/4}\mathrm{e}^{-t}\sin(4t)\,\mathrm{d}t = \mathrm{e}^{-n\pi/4}\,I_0$ : chaque arche a une aire égale à $\mathrm{e}^{-\pi/4} \approx 0{,}46$ fois celle de la précédente (figure).
3. **Le premier terme** : avec la primitive $F$, $F\left(\frac{\pi}{4}\right) = \frac{4}{17}\,\mathrm{e}^{-\pi/4}$ et $F(0) = -\frac{4}{17}$, donc $I_0 = \frac{4\left(1 + \mathrm{e}^{-\pi/4}\right)}{17} \approx 0{,}343$.

::: resultat
$I_n = \mathrm{e}^{-n\pi/4}\,I_0$, avec $I_0 = \dfrac{4\left(1 + \mathrm{e}^{-\pi/4}\right)}{17}$.
:::

::: attention Erreur fréquente
Oublier de changer les bornes en changeant de variable : quand $x$ va de $\frac{n\pi}{4}$ à $\frac{(n + 1)\pi}{4}$, $t = x - \frac{n\pi}{4}$ va de $0$ à $\frac{\pi}{4}$.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Somme des aires",
            "partie": _V,
            "enonce": r"On pose $A_N = \displaystyle\int_0^{N\pi/4} |f(x)|\,\mathrm{d}x$. Vers quelle limite tend $A_N$ quand $N$ tend vers $+\infty$ ? (Valeur exacte, ou approchée à $10^{-3}$ près.)",
            "nature": "nombre",
            "reponses": ["4(1+e^(-pi/4))/(17(1-e^(-pi/4)))"],
            "acceptees": ["4(1+e^(-pi/4))/(17(1-e^(-pi/4)))", "0,6297", "0,63"],
            "refusees": ["4/17", "4(1+e^(-pi/4))/17", "4/(17(1-e^(-pi/4)))", "1"],
            "tolerance": 0.001,
            "placeholder": "limite",
            "explication": r"""1. **Relation de Chasles** : $A_N = I_0 + I_1 + \dots + I_{N - 1}$, somme des $N$ premiers termes d'une suite géométrique de raison $q = \mathrm{e}^{-\pi/4}$.
2. **Somme géométrique** : $A_N = I_0\,\dfrac{1 - q^N}{1 - q}$, et $q^N \to 0$ car $0 \lt q \lt 1$ ; donc $A_N \to \dfrac{I_0}{1 - q}$ (figure).
3. **La valeur** : $\dfrac{I_0}{1 - q} = \dfrac{4\left(1 + \mathrm{e}^{-\pi/4}\right)}{17\left(1 - \mathrm{e}^{-\pi/4}\right)} \approx 0{,}630$ ; on peut l'écrire $\frac{4}{17}\operatorname{coth}\frac{\pi}{8}$, puisque $\frac{1 + \mathrm{e}^{-2a}}{1 - \mathrm{e}^{-2a}} = \frac{\operatorname{ch} a}{\operatorname{sh} a}$.

::: resultat
$\displaystyle\lim_{N \to +\infty} A_N = \dfrac{4\left(1 + \mathrm{e}^{-\pi/4}\right)}{17\left(1 - \mathrm{e}^{-\pi/4}\right)} \approx 0{,}630$.
:::

::: attention Erreur fréquente
Oublier la valeur absolue et calculer $\displaystyle\lim_{x \to +\infty}\big(F(x) - F(0)\big) = \frac{4}{17} \approx 0{,}235$ : dans cette intégrale, les arches situées sous l'axe se **retranchent** au lieu de s'ajouter.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Bilan",
            "partie": _VII,
            "enonce": r"Cocher les affirmations vraies.",
            "choix": [
                r"$f$ est la solution de $y'' + 2y' + 17y = 0$ telle que $y(0) = 0$ et $y'(0) = 4$.",
                r"$f$ est périodique de période $\dfrac{\pi}{2}$.",
                r"Pour tout réel $x \ge 0$, $|f(x)| \le \mathrm{e}^{-x}$.",
                r"Les maximums locaux de $f$ forment une suite géométrique de raison $\mathrm{e}^{-\pi/4}$.",
                r"$\displaystyle\int_0^{x} f(t)\,\mathrm{d}t$ tend vers $\dfrac{4}{17}$ quand $x$ tend vers $+\infty$.",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""1. **Problème de Cauchy** : $f$ est solution, avec $f(0) = 0$ et $f'(0) = 4$ (question 1) ; une telle solution est unique : c'est $f$ (vrai). Comme $|\sin(4x)| \le 1$, $|f(x)| \le \mathrm{e}^{-x}$ (vrai) : la courbe reste entre celles de $\pm\mathrm{e}^{-x}$ (figure).
2. **Ni périodique, ni de raison $\mathrm{e}^{-\pi/4}$** : $f\left(x + \frac{\pi}{2}\right) = \mathrm{e}^{-\pi/2}f(x) \ne f(x)$ dès que $f(x) \ne 0$ (faux) ; les points où $f'$ s'annule sont espacés de $\frac{\pi}{4}$, mais maximums et minimums alternent : deux maximums consécutifs sont distants de $\frac{\pi}{2}$, et leur rapport vaut $\mathrm{e}^{-\pi/2}$ (faux).
3. **L'intégrale** : $\displaystyle\int_0^x f(t)\,\mathrm{d}t = F(x) - F(0)$, avec $|F(x)| \le \frac{5}{17}\,\mathrm{e}^{-x} \to 0$ et $F(0) = -\frac{4}{17}$ : la limite vaut $\frac{4}{17}$ (vrai).

::: resultat
Justes : $f$ est la solution de $y'' + 2y' + 17y = 0$ telle que $y(0) = 0$ et $y'(0) = 4$ ; $|f(x)| \le \mathrm{e}^{-x}$ pour $x \ge 0$ ; $\displaystyle\int_0^{x} f(t)\,\mathrm{d}t$ tend vers $\dfrac{4}{17}$.
:::

::: attention Erreur fréquente
Prendre le rapport $\mathrm{e}^{-\pi/4}$ des aires $I_n$ pour celui des maximums : entre deux maximums consécutifs, on franchit **deux** arches (une au-dessus de l'axe, une au-dessous), d'où $\left(\mathrm{e}^{-\pi/4}\right)^2 = \mathrm{e}^{-\pi/2}$.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
