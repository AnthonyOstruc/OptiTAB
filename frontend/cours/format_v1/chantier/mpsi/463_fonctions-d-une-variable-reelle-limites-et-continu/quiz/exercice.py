# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Fonctions d'une variable réelle : limites, continuité,
dérivabilité » (MPSI, 463). Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions
enchaînées), 30 min au plus.
La fonction f(x) = x/(eˣ − 1) : prolongement par continuité en 0, limites en ±∞, nombre dérivé en 0, sens de
variation (numérateur N(x) = eˣ − 1 − x eˣ), valeurs remarquables (f(ln 2) = ln 2), suite u_{n+1} = f(u_n),
vitesse par l'inégalité des accroissements finis, convexité (admise) et conséquences.
Données différentes du cours et des exercices. Tous les nombres sont recalculés par verif_quiz.py (sympy).
"""
PARTIES = [
    "Limite d’une fonction en un point",
    "Continuité en un point",
    "Continuité sur un intervalle",
    "Dérivabilité",
    "Les théorèmes de Rolle et des accroissements finis",
    "Suites récurrentes et vitesse de convergence",
    "Fonctions de classe $\\mathcal{C}^k$",
    "Fonctions à valeurs complexes",
    "Convexité",
]
_I, _II, _III, _IV, _V, _VI, _VII, _VIII, _IX = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la fonction x/(eˣ − 1)",
    "intro": "Une épreuve en 8 questions : un prolongement par continuité, des limites, un nombre dérivé, le sens de variation, des valeurs remarquables, une suite récurrente, sa vitesse et la convexité.",
    "duree": 25,
    "parties": [_I, _II, _IV, _V, _VI, _IX],
    "contexte": r"""On considère la fonction $f$ définie sur $\mathbb{R}^*$ par
$$f(x) = \dfrac{x}{\mathrm{e}^x - 1}.$$
Elle intervient en physique (rayonnement du corps noir) et en analyse (nombres de Bernoulli).""",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Prolongement par continuité",
            "partie": _II,
            "enonce": r"Quelle valeur faut-il donner à $f(0)$ pour que $f$ soit continue en $0$ ?",
            "choix": [r"$1$", r"$0$", r"$\mathrm{e}$", r"Aucune : $f$ n'a pas de limite finie en $0$."],
            "bonne": 0,
            "explication": r"""1. **Reconnaître un taux d'accroissement** : $\dfrac{\mathrm{e}^x - 1}{x} = \dfrac{\mathrm{e}^x - \mathrm{e}^0}{x - 0}$ tend vers $\exp'(0) = 1$ quand $x \to 0$.
2. **Passer à l'inverse** : $f(x) = \dfrac{1}{\frac{\mathrm{e}^x - 1}{x}}$ tend vers $\dfrac{1}{1} = 1$, à gauche comme à droite de $0$.
3. **Prolonger** : en posant $f(0) = 1$, on obtient une fonction continue en $0$ ; la courbe passe par le point $(0\,;1)$, sans trou (figure).

::: resultat
$f(0) = 1$ : c'est le prolongement par continuité de $f$ en $0$.
:::

::: attention Erreur fréquente
Conclure « forme $\frac{0}{0}$, donc pas de limite » : une forme indéterminée n'est pas une absence de limite ; ici, le taux d'accroissement de l'exponentielle la lève.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Limites en l'infini",
            "partie": _I,
            "enonce": r"$f(x)$ tend vers $0$ quand $x$ tend vers $+\infty$, et vers $+\infty$ quand $x$ tend vers $-\infty$.",
            "reponse": True,
            "explication": r"""1. **En $+\infty$** : $f(x) = \dfrac{x}{\mathrm{e}^x} \times \dfrac{1}{1 - \mathrm{e}^{-x}}$ ; par croissances comparées, $\frac{x}{\mathrm{e}^x} \to 0$, et le second facteur tend vers $1$.
2. **En $-\infty$** : $\mathrm{e}^x \to 0$, donc $\mathrm{e}^x - 1 \to -1$ et $f(x) = \dfrac{-x}{1 - \mathrm{e}^x}$ tend vers $+\infty$, comme $-x$.
3. **Sur la figure** : à droite, la courbe s'écrase sur l'axe des abscisses ; à gauche, elle se rapproche de la droite d'équation $y = -x$ (figure).

::: resultat
Vrai : $\displaystyle\lim_{x \to +\infty} f(x) = 0$ et $\displaystyle\lim_{x \to -\infty} f(x) = +\infty$.
:::

::: attention Erreur fréquente
Croire que $f$ tend vers $0$ des deux côtés « parce que l'exponentielle l'emporte » : en $-\infty$, $\mathrm{e}^x$ tend vers $0$ ; c'est le numérateur $x$ qui impose la limite.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Nombre dérivé en 0",
            "partie": _IV,
            "enonce": r"On prolonge $f$ en posant $f(0) = 1$. On admet que $\mathrm{e}^x = 1 + x + \dfrac{x^2}{2} + x^2\varepsilon(x)$, avec $\varepsilon(x) \to 0$ quand $x \to 0$. Que vaut $f'(0)$ ?",
            "nature": "nombre",
            "reponses": ["-1/2"],
            "acceptees": ["-1/2", "-0,5"],
            "refusees": ["1/2", "0", "1", "-1"],
            "tolerance": 0,
            "placeholder": "f'(0)",
            "explication": r"""1. **Le taux d'accroissement** : pour $x \ne 0$, $\dfrac{f(x) - f(0)}{x} = \dfrac{1}{x}\left(\dfrac{x}{\mathrm{e}^x - 1} - 1\right) = \dfrac{x - \mathrm{e}^x + 1}{x\left(\mathrm{e}^x - 1\right)}$.
2. **Le développement** : le numérateur vaut $-\dfrac{x^2}{2} - x^2\varepsilon(x)$, et le dénominateur $x\left(\mathrm{e}^x - 1\right) = x^2\big(1 + \eta(x)\big)$ avec $\eta(x) \to 0$.
3. **La limite** : le quotient vaut $\dfrac{-\frac{1}{2} - \varepsilon(x)}{1 + \eta(x)} \to -\dfrac{1}{2}$ ; la tangente en $(0\,;1)$ a pour équation $y = 1 - \frac{x}{2}$ (figure).

::: resultat
$f$ est dérivable en $0$ et $f'(0) = -\dfrac{1}{2}$.
:::

::: attention Erreur fréquente
Dériver la formule $\frac{x}{\mathrm{e}^x - 1}$ et remplacer $x$ par $0$ : cette formule n'est pas définie en $0$. On revient au taux d'accroissement, avec la valeur $f(0) = 1$ choisie au prolongement.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Sens de variation",
            "partie": _V,
            "enonce": r"Remettre dans l'ordre les étapes de la preuve : $f$ (prolongée par $f(0) = 1$) est strictement décroissante sur $\mathbb{R}$.",
            "etapes": [
                r"Pour $x \ne 0$, $f'(x) = \frac{N(x)}{\left(\mathrm{e}^x - 1\right)^2}$, avec $N(x) = \mathrm{e}^x - 1 - x\,\mathrm{e}^x.$",
                r"$N'(x) = -x\,\mathrm{e}^x$ : $N$ croît sur $\left]-\infty\,;0\right]$ et décroît sur $\left[0\,;+\infty\right[.$",
                r"$N(0) = 0$ est le maximum de $N$, atteint seulement en $0$ : $N(x) \lt 0$ pour tout $x \ne 0.$",
                r"Donc $f' \lt 0$ sur $\mathbb{R}^*$ ; $f$ étant continue en $0$, elle est strictement décroissante sur $\mathbb{R}.$",
            ],
            "explication": r"""1. **Dériver un quotient** : $f'(x) = \dfrac{\left(\mathrm{e}^x - 1\right) - x\,\mathrm{e}^x}{\left(\mathrm{e}^x - 1\right)^2}$ ; le dénominateur est positif, tout se joue sur le signe du numérateur $N$.
2. **Étudier $N$** : $N'(x) = \mathrm{e}^x - \mathrm{e}^x - x\,\mathrm{e}^x = -x\,\mathrm{e}^x$, du signe de $-x$ ; donc $N$ atteint son maximum $N(0) = 0$ en $0$, et seulement là (figure).
3. **Conclure** : $f$ est strictement décroissante sur $\left]-\infty\,;0\right]$ et sur $\left[0\,;+\infty\right[$ (dérivée négative à l'intérieur, continuité aux bords), donc sur $\mathbb{R}$.

::: resultat
$N(x) \lt 0$ pour $x \ne 0$ : $f$ est strictement décroissante sur $\mathbb{R}$.
:::

::: attention Erreur fréquente
Conclure seulement « $f' \lt 0$ sur $\left]-\infty\,;0\right[$ et sur $\left]0\,;+\infty\right[$ » : sans l'argument de continuité en $0$, on n'a pas $f(-1) \gt f(1)$ (penser à $x \mapsto \frac{1}{x}$, décroissante sur chaque intervalle mais pas sur $\mathbb{R}^*$).
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "associer",
            "niveau": "Entraînement",
            "theme": "Valeurs remarquables",
            "partie": _IV,
            "enonce": r"Associer chaque expression à sa valeur.",
            "gauche": [r"$f(\ln 2)$", r"$f(-\ln 2)$", r"$f'(\ln 2)$", r"$f(x) + \dfrac{x}{2}$ (pour $x \ne 0$)"],
            "droite": [
                r"$\ln 2$",
                r"$2\ln 2$",
                r"$1 - 2\ln 2$",
                r"$\dfrac{x}{2} \times \dfrac{\mathrm{e}^x + 1}{\mathrm{e}^x - 1}$",
            ],
            "explication": r"""1. **En $\pm\ln 2$** : $\mathrm{e}^{\ln 2} - 1 = 1$, donc $f(\ln 2) = \ln 2$ : $\ln 2$ est un **point fixe** de $f$ ; $\mathrm{e}^{-\ln 2} - 1 = -\frac{1}{2}$, donc $f(-\ln 2) = \dfrac{-\ln 2}{-1/2} = 2\ln 2$.
2. **La dérivée en $\ln 2$** : avec la question précédente, $f'(\ln 2) = \dfrac{N(\ln 2)}{1^2} = 2 - 1 - 2\ln 2 = 1 - 2\ln 2 \approx -0{,}386$.
3. **Une symétrie** : $f(x) + \dfrac{x}{2} = \dfrac{2x + x\left(\mathrm{e}^x - 1\right)}{2\left(\mathrm{e}^x - 1\right)} = \dfrac{x}{2} \times \dfrac{\mathrm{e}^x + 1}{\mathrm{e}^x - 1}$, qui est une fonction paire ; on retrouve $f(-\ln 2) - f(\ln 2) = \ln 2$ (figure).

::: resultat
$\ln 2$ ; $2\ln 2$ ; $1 - 2\ln 2$ ; $\dfrac{x}{2} \times \dfrac{\mathrm{e}^x + 1}{\mathrm{e}^x - 1}$.
:::

::: attention Erreur fréquente
Écrire $\mathrm{e}^{-\ln 2} = -2$ : $\mathrm{e}^{-\ln 2} = \frac{1}{\mathrm{e}^{\ln 2}} = \frac{1}{2}$. L'exponentielle est toujours strictement positive.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Une suite récurrente",
            "partie": _VI,
            "enonce": r"On pose $u_0 = 1$ et, pour tout $n \in \mathbb{N}$, $u_{n+1} = f(u_n)$. On admet que l'intervalle $\left[\frac{1}{2}\,;1\right]$ est stable par $f$ et que $|f'(x)| \le 0{,}42$ sur cet intervalle. Que peut-on dire de la suite $(u_n)$ ?",
            "choix": [
                r"Elle converge vers $\ln 2$, et ses termes sont alternativement au-dessus et au-dessous de $\ln 2$.",
                r"Elle est décroissante et converge vers $\ln 2$.",
                r"Elle converge vers $1$.",
                r"Elle n'a pas de limite, car $f$ est décroissante.",
            ],
            "bonne": 0,
            "explication": r"""1. **Convergence** : $\ln 2 \in \left[\frac{1}{2}\,;1\right]$ et $f(\ln 2) = \ln 2$ ; l'inégalité des accroissements finis donne $|u_{n+1} - \ln 2| = |f(u_n) - f(\ln 2)| \le 0{,}42\,|u_n - \ln 2|$, donc $|u_n - \ln 2| \le 0{,}42^n\,|u_0 - \ln 2| \to 0$.
2. **Position** : $f$ est strictement décroissante ; si $u_n \gt \ln 2$, alors $u_{n+1} = f(u_n) \lt f(\ln 2) = \ln 2$, et inversement : les termes changent de côté à chaque étape.
3. **Contrôle** : $u_0 = 1$, $u_1 = \frac{1}{\mathrm{e} - 1} \approx 0{,}582$, $u_2 \approx 0{,}737$, $u_3 \approx 0{,}676$ : l'escalier devient un escargot autour de $\ln 2 \approx 0{,}693$ (figure).

::: resultat
$(u_n)$ converge vers $\ln 2$, en passant alternativement au-dessus et au-dessous de $\ln 2$.
:::

::: attention Erreur fréquente
Croire qu'une suite $u_{n+1} = f(u_n)$ est monotone dès que $f$ l'est : c'est vrai si $f$ est **croissante** ; si $f$ est décroissante, ce sont les suites $(u_{2n})$ et $(u_{2n+1})$ qui sont monotones, de sens contraires.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Vitesse de convergence",
            "partie": _VI,
            "enonce": r"Avec les données de la question précédente, $|u_n - \ln 2| \le 0{,}42^n\,(1 - \ln 2)$ pour tout $n$. Quel est le plus petit entier $n$ pour lequel cette majoration garantit $|u_n - \ln 2| \le 10^{-6}$ ?",
            "nature": "nombre",
            "reponses": ["15"],
            "acceptees": ["15"],
            "refusees": ["14", "16", "17", "6"],
            "tolerance": 0,
            "placeholder": "n",
            "explication": r"""1. **L'inéquation** : $0{,}42^n\,(1 - \ln 2) \le 10^{-6}$ équivaut à $n\ln 0{,}42 \le \ln\dfrac{10^{-6}}{1 - \ln 2}$.
2. **Diviser par $\ln 0{,}42 \lt 0$** (le sens change) : $n \ge \dfrac{\ln\left(10^{-6}/(1 - \ln 2)\right)}{\ln 0{,}42} \approx 14{,}56$.
3. **Contrôle** : $0{,}42^{14}(1 - \ln 2) \approx 1{,}6 \times 10^{-6}$ est trop grand, $0{,}42^{15}(1 - \ln 2) \approx 6{,}8 \times 10^{-7}$ convient : c'est une convergence **géométrique**, environ $0{,}38$ décimale de plus par itération (figure).

::: resultat
$n = 15$.
:::

::: attention Erreur fréquente
Garder le sens de l'inégalité en divisant par $\ln 0{,}42$ : ce logarithme est **négatif**, l'inégalité se retourne et l'on obtient une borne inférieure pour $n$.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Convexité",
            "partie": _IX,
            "enonce": r"On admet que $f$ (prolongée par $f(0) = 1$) est convexe et dérivable sur $\mathbb{R}$. Cocher les affirmations vraies.",
            "choix": [
                r"Pour tout réel $x$, $f(x) \ge 1 - \dfrac{x}{2}$.",
                r"Pour tous réels $a$ et $b$, $f\left(\dfrac{a + b}{2}\right) \le \dfrac{f(a) + f(b)}{2}$.",
                r"La fonction $f'$ est croissante sur $\mathbb{R}$.",
                r"Sur $[a\,;b]$, la courbe de $f$ est au-dessus de la corde qui joint ses extrémités.",
                r"$f(1) + f(-1) \le 2$.",
            ],
            "bonnes": [0, 1, 2],
            "explication": r"""1. **Tangente et dérivée** : une fonction convexe dérivable est au-dessus de ses tangentes ; en $0$, la tangente est $y = 1 - \frac{x}{2}$ (vrai) ; sa dérivée est croissante (vrai).
2. **Cordes** : la convexité, avec $\lambda = \frac{1}{2}$, donne $f\left(\frac{a + b}{2}\right) \le \frac{f(a) + f(b)}{2}$ (vrai) : la courbe est **sous** ses cordes, pas au-dessus (faux).
3. **Un calcul** : $f(1) + f(-1) = \dfrac{1}{\mathrm{e} - 1} + \dfrac{\mathrm{e}}{\mathrm{e} - 1} = \dfrac{\mathrm{e} + 1}{\mathrm{e} - 1} \approx 2{,}16 \gt 2 = 2f(0)$ (faux), comme le veut la convexité (figure).

::: resultat
Justes : pour tout réel $x$, $f(x) \ge 1 - \dfrac{x}{2}$ ; $f\left(\dfrac{a + b}{2}\right) \le \dfrac{f(a) + f(b)}{2}$ ; $f'$ est croissante sur $\mathbb{R}$.
:::

::: attention Erreur fréquente
Retenir « convexe : au-dessus de ses cordes » : c'est l'inverse. Une fonction convexe est **sous** ses cordes et **au-dessus** de ses tangentes, comme $x \mapsto x^2$.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
