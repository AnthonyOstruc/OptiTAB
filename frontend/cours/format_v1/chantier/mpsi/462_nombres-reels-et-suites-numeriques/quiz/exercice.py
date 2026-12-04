# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Nombres réels et suites numériques » (MPSI, 462).
Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
La méthode de Héron pour √11 : f(x) = (x + 11/x)/2, u₀ = 3, u_{n+1} = f(u_n). Point fixe, intervalle stable
[√11 ; +∞[ (à partir du rang 1), premiers termes, expressions utiles, convergence (limite monotone, point fixe),
vitesse e_{n+1} ≤ e_n²/6, borne inférieure d'une partie de ℚ (ℚ n'a pas la propriété de la borne supérieure),
valeur décimale approchée de √11 à 10⁻⁶.
Données différentes du cours (√(2 + u_n), 2/(1 + u_n)) et des exercices (√7 à 10⁻³ près). Tous les nombres sont
recalculés par verif_quiz.py (fractions exactes et sympy).
"""
PARTIES = [
    "Les nombres réels",
    "La propriété de la borne supérieure",
    "Approximations décimales et densité",
    "Suites réelles : généralités",
    "Limite d’une suite réelle",
    "Suites monotones",
    "Suites extraites",
    "Traduction séquentielle",
    "Suites complexes",
    "Suites particulières",
]
_I, _II, _III, _IV, _V, _VI, _VII, _VIII, _IX, _X = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : approcher √11",
    "intro": "Une épreuve en 8 questions : un point fixe, un intervalle stable, les premiers termes, la convergence, la vitesse, une borne inférieure dans ℚ et une valeur décimale approchée.",
    "duree": 25,
    "parties": [_II, _III, _IV, _V, _VI, _X],
    "contexte": r"""On considère la fonction $f$ définie sur $\left]0\,;+\infty\right[$ par
$$f(x) = \dfrac{1}{2}\left(x + \dfrac{11}{x}\right),$$
et la suite $(u_n)$ définie par $u_0 = 3$ et, pour tout $n \in \mathbb{N}$, $u_{n+1} = f(u_n)$. On admet que tous les termes sont bien définis et strictement positifs.""",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Point fixe",
            "partie": _X,
            "enonce": r"Quel est l'unique point fixe de $f$ sur $\left]0\,;+\infty\right[$, c'est-à-dire l'unique réel $x \gt 0$ tel que $f(x) = x$ ?",
            "choix": [r"$\sqrt{11}$", r"$\dfrac{11}{2}$", r"$11$", r"$\dfrac{\sqrt{11}}{2}$"],
            "bonne": 0,
            "explication": r"""1. **Écrire l'équation** : $f(x) = x$ équivaut à $x + \dfrac{11}{x} = 2x$, c'est-à-dire $\dfrac{11}{x} = x$.
2. **La résoudre** : pour $x \gt 0$, cela donne $x^2 = 11$, donc $x = \sqrt{11}$ ; la solution $-\sqrt{11}$ est exclue, car $f$ n'est définie que sur $\left]0\,;+\infty\right[$.
3. **Lecture graphique** : le point fixe est l'abscisse du point où la courbe de $f$ coupe la droite d'équation $y = x$ (figure).

::: resultat
L'unique point fixe de $f$ est $\sqrt{11} \approx 3{,}317$.
:::

::: attention Erreur fréquente
Résoudre $f(x) = 0$ au lieu de $f(x) = x$ : un point fixe est un réel que $f$ **laisse en place**, et c'est la seule limite possible de la suite si elle converge.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Intervalle stable",
            "partie": _X,
            "enonce": r"Pour tout réel $x \gt 0$, $f(x) \ge \sqrt{11}$.",
            "reponse": True,
            "explication": r"""1. **Calculer l'écart** : $f(x) - \sqrt{11} = \dfrac{x^2 - 2\sqrt{11}\,x + 11}{2x} = \dfrac{\left(x - \sqrt{11}\right)^2}{2x}$.
2. **Son signe** : un carré divisé par $2x \gt 0$ est positif, donc $f(x) \ge \sqrt{11}$, avec égalité seulement en $x = \sqrt{11}$ : la courbe de $f$ reste au-dessus de la droite $y = \sqrt{11}$ et la touche en son minimum (figure).
3. **Conséquence** : $\left[\sqrt{11}\,;+\infty\right[$ est stable par $f$, et $u_n = f(u_{n-1}) \ge \sqrt{11}$ pour tout $n \ge 1$, même si $u_0 = 3 \lt \sqrt{11}$.

::: resultat
Vrai : $f(x) - \sqrt{11} = \dfrac{\left(x - \sqrt{11}\right)^2}{2x} \ge 0$.
:::

::: attention Erreur fréquente
Conclure que $u_n \ge \sqrt{11}$ pour **tout** $n$ : c'est faux pour $n = 0$, puisque $u_0 = 3$. L'inégalité vaut à partir du rang $1$, car chaque terme $u_n$ avec $n \ge 1$ est une image par $f$.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Premiers termes",
            "partie": _IV,
            "enonce": r"Que vaut $u_2$ ? (Fraction, ou valeur approchée à $10^{-6}$ près.)",
            "nature": "nombre",
            "reponses": ["199/60"],
            "acceptees": ["199/60", "3,316667"],
            "refusees": ["10/3", "3", "sqrt(11)", "3,3"],
            "tolerance": 0.000001,
            "placeholder": "u₂",
            "explication": r"""1. **Le premier terme** : $u_1 = f(3) = \dfrac{1}{2}\left(3 + \dfrac{11}{3}\right) = \dfrac{1}{2} \times \dfrac{20}{3} = \dfrac{10}{3}$.
2. **Le deuxième** : $u_2 = f\left(\dfrac{10}{3}\right) = \dfrac{1}{2}\left(\dfrac{10}{3} + \dfrac{33}{10}\right) = \dfrac{1}{2} \times \dfrac{100 + 99}{30} = \dfrac{199}{60}$.
3. **Contrôle** : $u_2 \approx 3{,}316\,667$, alors que $\sqrt{11} \approx 3{,}316\,625$ ; l'écart, environ $4{,}2 \times 10^{-5}$, est déjà très petit (figure).

::: resultat
$u_2 = \dfrac{199}{60} \approx 3{,}316\,667$.
:::

::: attention Erreur fréquente
Écrire $f\left(\frac{10}{3}\right) = \frac{1}{2}\left(\frac{10}{3} + \frac{11}{3}\right)$ : on divise $11$ par $x = \frac{10}{3}$, ce qui donne $11 \times \frac{3}{10} = \frac{33}{10}$, et non $\frac{11}{3}$.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "associer",
            "niveau": "Entraînement",
            "theme": "Expressions utiles",
            "partie": _X,
            "enonce": r"Associer chaque expression (pour $x \gt 0$) à une forme simplifiée.",
            "gauche": [r"$f(x) - x$", r"$f(x) - \sqrt{11}$", r"$f'(x)$", r"$f\left(\dfrac{11}{x}\right)$"],
            "droite": [
                r"$\dfrac{11 - x^2}{2x}$",
                r"$\dfrac{\left(x - \sqrt{11}\right)^2}{2x}$",
                r"$\dfrac{x^2 - 11}{2x^2}$",
                r"$f(x)$",
            ],
            "explication": r"""1. **Les deux écarts** : $f(x) - x = \dfrac{11}{2x} - \dfrac{x}{2} = \dfrac{11 - x^2}{2x}$ (signe de la monotonie) ; $f(x) - \sqrt{11} = \dfrac{\left(x - \sqrt{11}\right)^2}{2x}$ (position par rapport à la limite).
2. **La dérivée** : $f'(x) = \dfrac{1}{2}\left(1 - \dfrac{11}{x^2}\right) = \dfrac{x^2 - 11}{2x^2}$, nulle en $\sqrt{11}$ : la tangente y est horizontale, d'où une convergence très rapide.
3. **Une symétrie** : $f\left(\dfrac{11}{x}\right) = \dfrac{1}{2}\left(\dfrac{11}{x} + x\right) = f(x)$ ; par exemple $f(2) = f(5{,}5) = 3{,}75$ (figure).

::: resultat
$\dfrac{11 - x^2}{2x}$ ; $\dfrac{\left(x - \sqrt{11}\right)^2}{2x}$ ; $\dfrac{x^2 - 11}{2x^2}$ ; $f(x)$.
:::

::: attention Erreur fréquente
Confondre $f(x) - x$ et $f(x) - \sqrt{11}$ : le premier donne le **sens de variation** de $(u_n)$, puisque $u_{n+1} - u_n = f(u_n) - u_n$ ; le second donne l'**écart à la limite**.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Convergence",
            "partie": _VI,
            "enonce": r"Remettre dans l'ordre les étapes de la preuve de la convergence de $(u_n)$ vers $\sqrt{11}$.",
            "etapes": [
                r"Pour tout $n \ge 1$, $u_n = f(u_{n-1}) \ge \sqrt{11}$ : la suite est minorée à partir du rang $1$.",
                r"Pour tout $n \ge 1$, $u_{n+1} - u_n = \frac{11 - u_n^2}{2u_n} \le 0$ : la suite décroît à partir du rang $1$.",
                r"Décroissante et minorée, la suite converge vers un réel $\ell \ge \sqrt{11}.$",
                r"$f$ est continue en $\ell \gt 0$ ; en passant à la limite dans $u_{n+1} = f(u_n)$, on obtient $f(\ell) = \ell.$",
                r"Donc $\ell^2 = 11$ avec $\ell \gt 0$, soit $\ell = \sqrt{11}.$",
            ],
            "explication": r"""1. **Qualitatif d'abord** : la minoration (question 2) puis le signe de $f(u_n) - u_n = \frac{11 - u_n^2}{2u_n}$, négatif dès que $u_n \ge \sqrt{11}$ ; sur la figure, l'escalier descend vers le point fixe à partir de $u_1$.
2. **Le théorème de la limite monotone** : une suite décroissante et minorée converge ; la limite vérifie $\ell \ge \sqrt{11}$ par passage à la limite dans une inégalité **large** (figure).
3. **Identifier la limite** : $(u_{n+1})$ tend aussi vers $\ell$, et $f(u_n) \to f(\ell)$ par continuité ; l'unique point fixe de $f$ sur $\left]0\,;+\infty\right[$ est $\sqrt{11}$.

::: resultat
$(u_n)$ décroît à partir du rang $1$, est minorée par $\sqrt{11}$ et converge vers $\sqrt{11}$.
:::

::: attention Erreur fréquente
Commencer par résoudre $f(\ell) = \ell$ : cette équation donne seulement la **seule limite possible** ; il faut d'abord démontrer que la suite converge.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Vitesse de convergence",
            "partie": _V,
            "enonce": r"On pose $e_n = u_n - \sqrt{11}$. Pour $n \ge 1$, $e_{n+1} = \dfrac{e_n^2}{2u_n}$, et $2u_n \ge 2\sqrt{11} \gt 6$, donc $0 \le e_{n+1} \le \dfrac{e_n^2}{6}$. On admet que $0 \le e_2 \le 10^{-4}$. Quel est le plus grand entier $k$ pour lequel ces inégalités garantissent $e_4 \le 10^{-k}$ ?",
            "nature": "nombre",
            "reponses": ["18"],
            "acceptees": ["18"],
            "refusees": ["16", "19", "8", "12"],
            "tolerance": 0,
            "placeholder": "k",
            "explication": r"""1. **Un premier pas** : $e_3 \le \dfrac{e_2^2}{6} \le \dfrac{10^{-8}}{6} \approx 1{,}7 \times 10^{-9}$.
2. **Un second pas** : $e_4 \le \dfrac{e_3^2}{6} \le \dfrac{1}{6}\left(\dfrac{10^{-8}}{6}\right)^2 = \dfrac{10^{-16}}{216} \approx 4{,}6 \times 10^{-19}$.
3. **Lire $k$** : $4{,}6 \times 10^{-19} \le 10^{-18}$, mais $4{,}6 \times 10^{-19} \gt 10^{-19}$ : on garantit $e_4 \le 10^{-18}$, pas mieux. À chaque étape, le nombre de décimales exactes double à peu près : c'est une convergence **quadratique** (figure).

::: resultat
$k = 18$ : $e_4 \le \dfrac{10^{-16}}{216} \lt 10^{-18}$.
:::

::: attention Erreur fréquente
Oublier les divisions par $6$ et écrire $e_4 \le e_2^4 \le 10^{-16}$ : c'est vrai, mais trop faible ; les deux facteurs $\frac{1}{6}$ font gagner plus de deux puissances de $10$.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Une borne inférieure hors de ℚ",
            "partie": _II,
            "enonce": r"On note $A = \{u_n,\ n \ge 1\}$. Cocher les affirmations vraies.",
            "choix": [
                r"Tous les termes $u_n$ sont des nombres rationnels.",
                r"$A$ admet une borne inférieure dans $\mathbb{R}$, égale à $\sqrt{11}$.",
                r"$A$ admet un plus petit élément.",
                r"Parmi les minorants rationnels de $A$, il y en a un plus grand que tous les autres.",
                r"Pour tout $\varepsilon \gt 0$, il existe $n \ge 1$ tel que $u_n \lt \sqrt{11} + \varepsilon$.",
            ],
            "bonnes": [0, 1, 4],
            "explication": r"""1. **Des rationnels** : $u_0 = 3$, et si $u_n$ est un rationnel non nul, $u_{n+1} = \frac{1}{2}\left(u_n + \frac{11}{u_n}\right)$ l'est aussi (récurrence) : vrai. Comme $\sqrt{11}$ est irrationnel, aucun $u_n$ ne vaut $\sqrt{11}$.
2. **Borne inférieure** : $\sqrt{11}$ minore $A$, et $u_n \to \sqrt{11}$ ; d'où, pour tout $\varepsilon \gt 0$, un $u_n \lt \sqrt{11} + \varepsilon$ (vrai), et $\inf A = \sqrt{11}$ (vrai). Elle n'appartient pas à $A$ : pas de plus petit élément (faux) (figure).
3. **Dans $\mathbb{Q}$** : un minorant rationnel $r$ vérifie $r \le \sqrt{11}$, donc $r \lt \sqrt{11}$ ; par densité, il existe un rationnel $s$ avec $r \lt s \lt \sqrt{11}$, qui minore aussi $A$ et dépasse $r$ : aucun n'est le plus grand (faux). $\mathbb{Q}$ n'a pas la propriété de la borne inférieure.

::: resultat
Justes : tous les termes $u_n$ sont rationnels ; $A$ a pour borne inférieure $\sqrt{11}$ ; pour tout $\varepsilon \gt 0$, il existe $n \ge 1$ tel que $u_n \lt \sqrt{11} + \varepsilon$.
:::

::: attention Erreur fréquente
Confondre borne inférieure et plus petit élément : $\inf A = \sqrt{11}$ existe dans $\mathbb{R}$, mais n'est pas atteinte ; une suite de rationnels peut converger vers un irrationnel.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Valeur décimale approchée",
            "partie": _III,
            "enonce": r"On calcule $u_3 = \dfrac{79\,201}{23\,880} \approx 3{,}316\,624\,79$, et l'on sait que $0 \le u_3 - \sqrt{11} \le 2 \times 10^{-9}$. Quelle est la valeur décimale approchée par défaut de $\sqrt{11}$ à $10^{-6}$ près ?",
            "choix": [r"$3{,}316\,624$", r"$3{,}316\,625$", r"$3{,}316\,623$", r"$3{,}316\,62$"],
            "bonne": 0,
            "explication": r"""1. **Un encadrement** : $u_3 - 2 \times 10^{-9} \le \sqrt{11} \le u_3$, soit $3{,}316\,624\,788 \le \sqrt{11} \le 3{,}316\,624\,791$ (en arrondissant vers l'extérieur).
2. **La définition** : la valeur approchée par défaut à $10^{-6}$ près est $d_6 = \dfrac{\lfloor 10^6\sqrt{11}\rfloor}{10^6}$, l'unique décimal à six chiffres après la virgule tel que $d_6 \le \sqrt{11} \lt d_6 + 10^{-6}$.
3. **Conclure** : tout l'encadrement est dans $[3{,}316\,624\,;3{,}316\,625[$, donc $d_6 = 3{,}316\,624$ (figure).

::: resultat
$\sqrt{11} \approx 3{,}316\,624$ par défaut à $10^{-6}$ près.
:::

::: attention Erreur fréquente
Arrondir $u_3$ au plus proche, ou donner la valeur par excès $3{,}316\,625$ : la valeur **par défaut** est toujours inférieure ou égale au réel, et l'on doit vérifier que tout l'encadrement tombe dans le même intervalle $[d_6\,;d_6 + 10^{-6}[$.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
