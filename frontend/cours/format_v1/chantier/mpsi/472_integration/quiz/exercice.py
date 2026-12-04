# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Intégration » (MPSI, 472).
Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
La fonction f : t ↦ e^{−t} sur [0 ; +∞[, la fonction en escalier t ↦ ⌊3e^{−t}⌋, les sommes de Riemann
S_n = (1/n) Σ_{k=0}^{n−1} e^{−k/n} et la fonction G(x) = ∫_x^{3x} e^{−t}/t dt : continuité uniforme, fonction en
escalier et son intégrale, sommes de Riemann, dérivée d'une intégrale à bornes variables, Taylor-Lagrange, limite
de G en 0 par encadrement, comportement de S_n.
Données différentes du cours et des exercices. Tous les calculs sont refaits par verif_quiz.py.
"""
PARTIES = [
    "Continuité uniforme",
    "Fonctions en escalier, fonctions continues par morceaux",
    "Intégrale d’une fonction continue par morceaux",
    "Sommes de Riemann",
    "Intégrale et primitives",
    "Formules de Taylor globales",
]
_I, _II, _III, _IV, _V, _VI = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : l'exponentielle décroissante et ses intégrales",
    "intro": "Une épreuve en 8 questions : continuité uniforme, fonction en escalier et son intégrale, sommes de Riemann, dérivée d'une intégrale à bornes variables, inégalités de Taylor, limite par encadrement.",
    "duree": 25,
    "parties": [_I, _II, _III, _IV, _V, _VI],
    "contexte": r"""On note $f$ la fonction $t \mapsto \mathrm{e}^{-t}$, définie sur $\left[0\,;+\infty\right[$. Pour $n \ge 1$, on pose
$$S_n = \frac{1}{n}\sum_{k=0}^{n-1} \mathrm{e}^{-k/n}$$
et, pour $x \gt 0$,
$$G(x) = \int_x^{3x} \frac{\mathrm{e}^{-t}}{t}\,\mathrm{d}t$$
L'épreuve étudie la régularité de $f$, une fonction en escalier construite à partir de $f$, des sommes de Riemann, la fonction $G$ et des inégalités de Taylor.""",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Continuité uniforme",
            "partie": _I,
            "enonce": r"La fonction $f$ est-elle uniformément continue sur $\left[0\,;+\infty\right[$ ?",
            "choix": [
                r"Oui, car $f$ est $1$-lipschitzienne sur $\left[0\,;+\infty\right[$.",
                r"Oui, d'après le théorème de Heine.",
                r"Oui, car $f$ est bornée sur $\left[0\,;+\infty\right[$.",
                r"Non, car l'intervalle $\left[0\,;+\infty\right[$ n'est pas borné.",
            ],
            "bonne": 0,
            "explication": r"""1. **La dérivée** : $f'(t) = -\mathrm{e}^{-t}$, donc $|f'(t)| = \mathrm{e}^{-t} \le 1$ pour tout $t \ge 0$.
2. **Accroissements finis** : $|f(x) - f(y)| \le |x - y|$ pour tous $x, y \ge 0$ : $f$ est $1$-lipschitzienne, donc uniformément continue ; $\delta = \varepsilon$ convient (figure).
3. **Les autres raisons** : le théorème de Heine ne s'applique qu'à un **segment** ; être bornée ne suffit pas (la fonction $t \mapsto \sin\left(\mathrm{e}^t\right)$ est bornée sans être uniformément continue sur $\left[0\,;+\infty\right[$) ; un intervalle non borné n'empêche rien quand la pente est bornée.

::: resultat
Oui : $f$ est $1$-lipschitzienne sur $\left[0\,;+\infty\right[$, donc uniformément continue.
:::

::: attention Erreur fréquente
Invoquer le théorème de Heine sur $\left[0\,;+\infty\right[$ : il demande un segment, fermé **et borné**.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Fonction en escalier",
            "partie": _II,
            "enonce": r"La fonction $g : t \mapsto \lfloor 3\mathrm{e}^{-t} \rfloor$ est en escalier sur $[0\,;2]$.",
            "reponse": True,
            "explication": r"""1. **Les valeurs de $3\mathrm{e}^{-t}$** : la fonction est continue et décroissante sur $[0\,;2]$, de $3$ à $3\mathrm{e}^{-2} \approx 0{,}41$.
2. **Les seuils** : $3\mathrm{e}^{-t} \ge 2$ si et seulement si $t \le \ln\frac{3}{2}$, et $3\mathrm{e}^{-t} \ge 1$ si et seulement si $t \le \ln 3$ ; donc $g(0) = 3$, $g = 2$ sur $\left]0\,;\ln\frac{3}{2}\right]$, $g = 1$ sur $\left]\ln\frac{3}{2}\,;\ln 3\right]$ et $g = 0$ sur $\left]\ln 3\,;2\right]$ (figure).
3. **Conclure** : $g$ est constante sur chaque intervalle ouvert de la subdivision $\left(0, \ln\frac{3}{2}, \ln 3, 2\right)$, qui lui est adaptée.

::: resultat
Vrai : $g$ est en escalier sur $[0\,;2]$, de subdivision adaptée $\left(0, \ln\frac{3}{2}, \ln 3, 2\right)$.
:::

::: attention Erreur fréquente
Croire qu'une fonction qui fait intervenir l'exponentielle ne peut pas être en escalier : la partie entière ne garde que quatre valeurs, prises sur des intervalles.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Intégrale d'une fonction en escalier",
            "partie": _III,
            "enonce": r"Calculer $\displaystyle\int_0^2 \lfloor 3\mathrm{e}^{-t} \rfloor\,\mathrm{d}t$ (valeur exacte).",
            "nature": "nombre",
            "reponses": ["ln(9/2)"],
            "acceptees": ["ln(9/2)", "ln(4,5)", "2ln(3)-ln(2)"],
            "refusees": ["3", "ln(3)", "2ln(3/2)"],
            "placeholder": "ln(...)",
            "explication": r"""1. **Définition** : l'intégrale d'une fonction en escalier est la somme des aires des rectangles, longueur de chaque intervalle fois la valeur prise ; la valeur $3$ prise au seul point $0$ ne compte pas.
2. **Les rectangles** : $2 \times \ln\frac{3}{2}$, puis $1 \times \left(\ln 3 - \ln\frac{3}{2}\right) = \ln 2$, puis $0 \times (2 - \ln 3) = 0$ (figure).
3. **Total** : $2\ln\frac{3}{2} + \ln 2 = \ln\frac{9}{4} + \ln 2 = \ln\frac{9}{2} \approx 1{,}50$.

::: resultat
$\displaystyle\int_0^2 \lfloor 3\mathrm{e}^{-t} \rfloor\,\mathrm{d}t = \ln\frac{9}{2}$.
:::

::: attention Erreur fréquente
Additionner les valeurs prises sans les multiplier par les longueurs : $3 + 2 + 1 + 0$ n'est pas une aire.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "associer",
            "niveau": "Entraînement",
            "theme": "Limites de sommes de Riemann",
            "partie": _IV,
            "enonce": r"Associer chaque somme à sa limite quand $n \to +\infty$.",
            "gauche": [
                r"$S_n = \dfrac{1}{n}\displaystyle\sum_{k=0}^{n-1} \mathrm{e}^{-k/n}$",
                r"$\dfrac{1}{n}\displaystyle\sum_{k=1}^{n} \mathrm{e}^{-2k/n}$",
                r"$\dfrac{1}{n}\displaystyle\sum_{k=1}^{2n} \mathrm{e}^{-k/n}$",
                r"$\dfrac{1}{n^2}\displaystyle\sum_{k=1}^{n} \mathrm{e}^{-k/n}$",
            ],
            "droite": [r"$1 - \mathrm{e}^{-1}$", r"$\dfrac{1 - \mathrm{e}^{-2}}{2}$", r"$1 - \mathrm{e}^{-2}$", r"$0$"],
            "explication": r"""1. **Reconnaître** : $S_n$ est une somme de Riemann de $f$ sur $[0\,;1]$ (points à gauche) ; $\frac{1}{n}\sum_{k=1}^{n} \mathrm{e}^{-2k/n}$ en est une de $t \mapsto \mathrm{e}^{-2t}$ sur $[0\,;1]$ (points à droite).
2. **Sur $[0\,;2]$** : avec $h = \frac{1}{n} = \frac{2 - 0}{2n}$, la somme $\frac{1}{n}\sum_{k=1}^{2n} \mathrm{e}^{-k/n}$ est une somme de Riemann de $f$ sur $[0\,;2]$, à $2n$ rectangles ; elle tend vers $\int_0^2 \mathrm{e}^{-t}\,\mathrm{d}t = 1 - \mathrm{e}^{-2}$ (figure).
3. **Les deux autres limites** : $\int_0^1 \mathrm{e}^{-t}\,\mathrm{d}t = 1 - \mathrm{e}^{-1}$ et $\int_0^1 \mathrm{e}^{-2t}\,\mathrm{d}t = \frac{1 - \mathrm{e}^{-2}}{2}$ ; enfin, $\frac{1}{n^2}\sum_{k=1}^{n} \mathrm{e}^{-k/n} \le \frac{n}{n^2} = \frac{1}{n}$ tend vers $0$.

::: resultat
$S_n \to 1 - \mathrm{e}^{-1}$ ; $\frac{1}{n}\sum_{k=1}^{n} \mathrm{e}^{-2k/n} \to \frac{1 - \mathrm{e}^{-2}}{2}$ ; $\frac{1}{n}\sum_{k=1}^{2n} \mathrm{e}^{-k/n} \to 1 - \mathrm{e}^{-2}$ ; $\frac{1}{n^2}\sum_{k=1}^{n} \mathrm{e}^{-k/n} \to 0$.
:::

::: attention Erreur fréquente
Lire toute somme en $\frac{k}{n}$ comme une intégrale sur $[0\,;1]$ : quand l'indice va jusqu'à $2n$, les points $\frac{k}{n}$ parcourent $[0\,;2]$.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Dérivée d'une intégrale à bornes variables",
            "partie": _V,
            "enonce": r"Pour $x \gt 0$, que vaut $G'(x)$ ?",
            "choix": [
                r"$\dfrac{\mathrm{e}^{-3x} - \mathrm{e}^{-x}}{x}$",
                r"$\dfrac{\mathrm{e}^{-3x} - 3\mathrm{e}^{-x}}{3x}$",
                r"$\dfrac{\mathrm{e}^{-x} - \mathrm{e}^{-3x}}{x}$",
                r"$\dfrac{\mathrm{e}^{-3x}}{3x}$",
            ],
            "bonne": 0,
            "explication": r"""1. **Existence d'une primitive** : $\varphi : t \mapsto \frac{\mathrm{e}^{-t}}{t}$ est continue sur $\left]0\,;+\infty\right[$ ; elle y a une primitive $\Phi$, et $G(x) = \Phi(3x) - \Phi(x)$.
2. **Dériver** : $G'(x) = 3\,\varphi(3x) - \varphi(x) = 3 \times \frac{\mathrm{e}^{-3x}}{3x} - \frac{\mathrm{e}^{-x}}{x}$ (figure).
3. **Simplifier** : $G'(x) = \frac{\mathrm{e}^{-3x} - \mathrm{e}^{-x}}{x}$, qui est strictement négatif pour $x \gt 0$ : $G$ est décroissante.

::: resultat
$G'(x) = \dfrac{\mathrm{e}^{-3x} - \mathrm{e}^{-x}}{x}$.
:::

::: attention Erreur fréquente
Oublier le facteur $3$, dérivée de la borne $3x$ : on obtiendrait $\frac{\mathrm{e}^{-3x}}{3x} - \frac{\mathrm{e}^{-x}}{x}$.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Inégalités de Taylor",
            "partie": _VI,
            "enonce": r"Cocher les affirmations vraies.",
            "choix": [
                r"Pour tout $x \ge 0$, $\mathrm{e}^{-x} \le 1 - x$.",
                r"Pour tout $x \ge 0$, $\mathrm{e}^{-x} \le 1 - x + \dfrac{x^2}{2}$.",
                r"Pour tout $x \ge 0$, $\left|\mathrm{e}^{-x} - (1 - x)\right| \le \dfrac{x^2}{2}$.",
                r"Pour tout réel $x$, $\left|\mathrm{e}^{-x} - (1 - x)\right| \le \dfrac{x^2}{2}$.",
                r"$\left|\mathrm{e}^{-0{,}1} - 0{,}905\right| \le \dfrac{0{,}1^3}{6}.$",
            ],
            "bonnes": [1, 2, 4],
            "explication": r"""1. **Reste intégral à l'ordre $2$** : $\mathrm{e}^{-x} = 1 - x + \frac{x^2}{2} + \int_0^x \frac{(x - t)^2}{2}\left(-\mathrm{e}^{-t}\right)\mathrm{d}t$ ; pour $x \ge 0$, le reste est négatif, d'où $\mathrm{e}^{-x} \le 1 - x + \frac{x^2}{2}$. À l'ordre $1$, le reste $\int_0^x (x - t)\,\mathrm{e}^{-t}\,\mathrm{d}t$ est positif : $\mathrm{e}^{-x} \ge 1 - x$, et l'inégalité inverse est fausse dès que $x \gt 0$.
2. **Taylor-Lagrange** : sur $[0\,;x]$, $\left|f''\right| = \mathrm{e}^{-t} \le 1$, d'où $\left|\mathrm{e}^{-x} - (1 - x)\right| \le \frac{x^2}{2}$ ; à l'ordre $2$, $|f'''| \le 1$ et $T_2(0{,}1) = 0{,}905$ donnent l'erreur $\le \frac{0{,}1^3}{6} \approx 1{,}7 \times 10^{-4}$ (figure).
3. **Pour $x \lt 0$** : sur $[x\,;0]$, $\mathrm{e}^{-t}$ va jusqu'à $\mathrm{e}^{-x} \gt 1$ ; pour $x = -2$, l'écart vaut $\mathrm{e}^2 - 3 \approx 4{,}4 \gt 2$.

::: resultat
Justes : $\mathrm{e}^{-x} \le 1 - x + \frac{x^2}{2}$ pour $x \ge 0$ ; $\left|\mathrm{e}^{-x} - (1 - x)\right| \le \frac{x^2}{2}$ pour $x \ge 0$ ; $\left|\mathrm{e}^{-0{,}1} - 0{,}905\right| \le \frac{0{,}1^3}{6}$.
:::

::: attention Erreur fréquente
Prendre $M = 1$ sans regarder le segment : la borne de $\left|f^{(n+1)}\right|$ se lit sur le segment d'extrémités $0$ et $x$, et $\mathrm{e}^{-t}$ dépasse $1$ quand $t \lt 0$.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Limite par encadrement",
            "partie": _III,
            "enonce": r"Que vaut la limite de $G(x)$ quand $x \to 0^+$ (valeur exacte) ?",
            "nature": "nombre",
            "reponses": ["ln(3)"],
            "acceptees": ["ln(3)", "ln3"],
            "refusees": ["0", "1", "3", "ln(2)"],
            "placeholder": "ln(...)",
            "explication": r"""1. **Encadrer la fonction** : pour $x \le t \le 3x$, la décroissance de l'exponentielle donne $\frac{\mathrm{e}^{-3x}}{t} \le \frac{\mathrm{e}^{-t}}{t} \le \frac{\mathrm{e}^{-x}}{t}$.
2. **Croissance de l'intégrale** : bornes dans l'ordre croissant, $\int_x^{3x} \frac{\mathrm{d}t}{t} = \ln(3x) - \ln x = \ln 3$, d'où $\mathrm{e}^{-3x}\ln 3 \le G(x) \le \mathrm{e}^{-x}\ln 3$ (figure).
3. **Conclure** : les deux bornes tendent vers $\ln 3$ quand $x \to 0^+$ ; par encadrement, $G(x) \to \ln 3$.

::: resultat
$\displaystyle\lim_{x \to 0^+} G(x) = \ln 3$.
:::

::: attention Erreur fréquente
Répondre $0$ parce que l'intervalle $[x\,;3x]$ se réduit à un point : la fonction intégrée explose en $\frac{1}{t}$, et l'aire garde la valeur $\ln 3$.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Méthode des rectangles",
            "partie": _IV,
            "enonce": r"On note $L = 1 - \mathrm{e}^{-1}$. Cocher les affirmations vraies.",
            "choix": [
                r"Pour tout $n \ge 1$, $S_n \ge L$.",
                r"Pour tout $n \ge 1$, $|S_n - L| \le \dfrac{1}{2n}$.",
                r"$S_n - L \sim \dfrac{1}{2n}$ quand $n \to +\infty$.",
                r"Pour tout $n \ge 1$, $S_n = \dfrac{1 - \mathrm{e}^{-1}}{n\left(1 - \mathrm{e}^{-1/n}\right)}$.",
                r"La suite $(S_n)$ est croissante.",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""1. **Sens de l'erreur** : $f$ est décroissante ; sur $\left[\frac{k}{n}\,;\frac{k+1}{n}\right]$, le rectangle de hauteur $f\left(\frac{k}{n}\right)$ est au-dessus de la courbe, donc $S_n \ge L$ ; et $f$ est $1$-lipschitzienne, d'où $|S_n - L| \le \frac{1 \times 1^2}{2n}$ (figure).
2. **Forme exacte** : $S_n = \frac{1}{n}\sum_{k=0}^{n-1} \left(\mathrm{e}^{-1/n}\right)^k = \frac{1}{n} \cdot \frac{1 - \mathrm{e}^{-1}}{1 - \mathrm{e}^{-1/n}}$ (somme géométrique de raison $\mathrm{e}^{-1/n} \ne 1$).
3. **Comportement** : avec $u(h) = \frac{h}{1 - \mathrm{e}^{-h}}$, croissante sur $\left]0\,;+\infty\right[$, on a $S_n = L\,u\left(\frac{1}{n}\right)$ : la suite décroît ; et $u(h) = 1 + \frac{h}{2} + o(h)$, donc $S_n - L \sim \frac{L}{2n}$, et non $\frac{1}{2n}$.

::: resultat
Justes : $S_n \ge L$ ; $|S_n - L| \le \frac{1}{2n}$ ; $S_n = \frac{1 - \mathrm{e}^{-1}}{n\left(1 - \mathrm{e}^{-1/n}\right)}$.
:::

::: attention Erreur fréquente
Confondre la majoration et l'équivalent : $\frac{1}{2n}$ majore l'erreur, mais l'erreur vaut environ $\frac{L}{2n} \approx \frac{0{,}32}{n}$.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
