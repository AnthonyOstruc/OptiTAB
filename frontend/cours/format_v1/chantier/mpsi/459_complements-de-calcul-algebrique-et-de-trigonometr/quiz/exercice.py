# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Compléments de calcul algébrique et de trigonométrie » (MPSI, 459).
Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Une fonction a cos x + b sin x : f(π/4) = 0 et f(3π/4) = −√2 donnent a = 1, b = −1 (système 2 × 2 par le pivot),
f(x) = cos x − sin x = √2 cos(x + π/4) ; majorant et maximum ; équations et inéquation sur [0 ; 2π[ ;
|f(x) − f(y)| ≤ √2 |x − y| (transformation d'une différence en produit) ; somme de 43 carrés regroupés par paquets
de 8. Données différentes de l'exercice 5593 (√3 cos x + sin x, cos x ≥ −1/2).
Tous les nombres sont recalculés par verif_quiz.py (sympy, balayages fins).
"""
PARTIES = [
    "Sommes et produits",
    "Petits systèmes linéaires : la méthode du pivot",
    "Inégalités",
    "Trigonométrie",
]
_I, _II, _III, _IV = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : une fonction a cos x + b sin x",
    "intro": "Une épreuve en 8 questions : un système par le pivot, la forme R cos(x + φ), maximum, équations et inéquation trigonométriques, une majoration et une somme.",
    "duree": 25,
    "parties": [_I, _II, _III, _IV],
    "contexte": r"""Soient $a$ et $b$ deux réels. On définit la fonction $f : \mathbb{R} \to \mathbb{R}$ par $f(x) = a\cos x + b\sin x$, et l'on impose
$$f\left(\frac{\pi}{4}\right) = 0 \quad \text{et} \quad f\left(\frac{3\pi}{4}\right) = -\sqrt{2}.$$
La figure rappelle les points $M\left(\frac{\pi}{4}\right)$ et $M\left(\frac{3\pi}{4}\right)$ du cercle trigonométrique.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Un système de deux équations",
            "partie": _II,
            "enonce": r"Les deux conditions forment un système d'inconnues $a$ et $b$. Quelle est sa solution $(a, b)$ ?",
            "choix": [r"$(1, -1)$", r"$(-1, 1)$", r"$\left(\dfrac{\sqrt{2}}{2}, -\dfrac{\sqrt{2}}{2}\right)$", r"$(1, 1)$"],
            "bonne": 0,
            "explication": r"""1. **Le système** : $\cos\frac{\pi}{4} = \sin\frac{\pi}{4} = \frac{\sqrt{2}}{2}$, $\cos\frac{3\pi}{4} = -\frac{\sqrt{2}}{2}$ et $\sin\frac{3\pi}{4} = \frac{\sqrt{2}}{2}$ ; en divisant chaque condition par $\frac{\sqrt{2}}{2}$ : $a + b = 0$ $(L_1)$ et $-a + b = -2$ $(L_2)$.
2. **Le pivot** : $L_2 \leftarrow L_2 + L_1$ donne $2b = -2$, soit $b = -1$ ; puis $L_1$ donne $a = 1$. Les deux droites se coupent en un seul point (figure).
3. **Contrôle** : $f\left(\frac{\pi}{4}\right) = \frac{\sqrt{2}}{2} - \frac{\sqrt{2}}{2} = 0$ et $f\left(\frac{3\pi}{4}\right) = -\frac{\sqrt{2}}{2} - \frac{\sqrt{2}}{2} = -\sqrt{2}$.

::: resultat
$(a, b) = (1, -1)$ : $f(x) = \cos x - \sin x$.
:::

::: attention Erreur fréquente
Diviser le premier membre par $\frac{\sqrt{2}}{2}$ sans diviser le second : on écrit $-a + b = -\sqrt{2}$ et l'on trouve $\left(\frac{\sqrt{2}}{2}, -\frac{\sqrt{2}}{2}\right)$, qui donne $f\left(\frac{3\pi}{4}\right) = -1$.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Écrire f(x) sous la forme R cos(x + φ)",
            "partie": _IV,
            "enonce": r"Avec ces valeurs, $f(x) = \cos x - \sin x$. Pour tout réel $x$, $f(x) = \sqrt{2}\cos\left(x + \dfrac{\pi}{4}\right)$.",
            "reponse": True,
            "explication": r"""1. **Factoriser par $\sqrt{a^2 + b^2}$** : $\sqrt{1 + 1} = \sqrt{2}$, donc $f(x) = \sqrt{2}\left(\frac{\sqrt{2}}{2}\cos x - \frac{\sqrt{2}}{2}\sin x\right)$.
2. **Reconnaître un angle** : $\frac{\sqrt{2}}{2} = \cos\frac{\pi}{4} = \sin\frac{\pi}{4}$ ; le vecteur $(1, -1)$ a pour longueur $\sqrt{2}$ et fait l'angle $-\frac{\pi}{4}$ avec l'axe des abscisses (figure).
3. **Formule d'addition** : $\cos x\cos\frac{\pi}{4} - \sin x\sin\frac{\pi}{4} = \cos\left(x + \frac{\pi}{4}\right)$, d'où $f(x) = \sqrt{2}\cos\left(x + \frac{\pi}{4}\right)$.

::: resultat
Vrai : $f(x) = \sqrt{2}\cos\left(x + \dfrac{\pi}{4}\right)$ pour tout réel $x$.
:::

::: attention Erreur fréquente
Écrire $\sqrt{2}\cos\left(x - \frac{\pi}{4}\right)$ : $\cos(x - \varphi) = \cos x\cos\varphi + \sin x\sin\varphi$ donnerait un signe $+$ devant $\sin x$.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Majorant et maximum",
            "partie": _III,
            "enonce": r"L'inégalité triangulaire donne $|f(x)| \le |\cos x| + |\sin x| \le 2$ pour tout réel $x$. Quelle est la plus grande valeur prise par $f$ sur $\mathbb{R}$ ? (Valeur exacte : la touche √ écrit une racine.)",
            "nature": "nombre",
            "reponses": ["sqrt(2)"],
            "acceptees": ["sqrt(2)", "√2", "√(2)", "1,414", "2^(1/2)"],
            "refusees": ["2", "1", "0", "1,5"],
            "tolerance": 0.01,
            "placeholder": "valeur exacte",
            "explication": r"""1. **La bonne écriture** : $f(x) = \sqrt{2}\cos\left(x + \frac{\pi}{4}\right)$ (question 2) et $\cos$ prend ses valeurs dans $[-1\,;1]$, donc $f(x) \le \sqrt{2}$ pour tout réel $x$.
2. **La valeur est atteinte** : $f\left(\frac{7\pi}{4}\right) = \sqrt{2}\cos 2\pi = \sqrt{2}$ ; $\sqrt{2}$ est donc le maximum de $f$ (figure).
3. **La borne grossière** : $2$ n'est jamais atteint, car il faudrait $|\cos x| = 1$ et $|\sin x| = 1$ en même temps, ce qu'interdit $\cos^2 x + \sin^2 x = 1$.

::: resultat
Le maximum de $f$ sur $\mathbb{R}$ est $\sqrt{2} \approx 1{,}41$, atteint en $\dfrac{7\pi}{4}$ (à $2\pi$ près).
:::

::: attention Erreur fréquente
Prendre le majorant $2$ pour le maximum : un majorant n'est le maximum que s'il est **atteint**.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "associer",
            "niveau": "Entraînement",
            "theme": "Équations trigonométriques",
            "partie": _IV,
            "enonce": r"Associer chaque équation à l'ensemble de ses solutions dans $\left[0\,;2\pi\right[$.",
            "gauche": [r"$f(x) = \sqrt{2}$", r"$f(x) = 1$", r"$f(x) = 0$", r"$f(x) = -1$"],
            "droite": [
                r"$\left\{\dfrac{7\pi}{4}\right\}$",
                r"$\left\{0, \dfrac{3\pi}{2}\right\}$",
                r"$\left\{\dfrac{\pi}{4}, \dfrac{5\pi}{4}\right\}$",
                r"$\left\{\dfrac{\pi}{2}, \pi\right\}$",
            ],
            "explication": r"""1. **Se ramener à $\cos X = c$** : avec $X = x + \frac{\pi}{4}$, l'équation $f(x) = k$ équivaut à $\cos X = \frac{k}{\sqrt{2}}$.
2. **Résoudre en $X$** : $\cos X = 1 \iff X \equiv 0\ [2\pi]$ ; $\cos X = \frac{\sqrt{2}}{2} \iff X \equiv \pm\frac{\pi}{4}\ [2\pi]$ ; $\cos X = 0 \iff X \equiv \frac{\pi}{2}\ [\pi]$ ; $\cos X = -\frac{\sqrt{2}}{2} \iff X \equiv \pm\frac{3\pi}{4}\ [2\pi]$.
3. **Revenir à $x = X - \frac{\pi}{4}$ dans $\left[0\,;2\pi\right[$** : $\left\{\frac{7\pi}{4}\right\}$, $\left\{0, \frac{3\pi}{2}\right\}$, $\left\{\frac{\pi}{4}, \frac{5\pi}{4}\right\}$ et $\left\{\frac{\pi}{2}, \pi\right\}$ ; ce sont les abscisses des points où la courbe coupe les droites horizontales (figure).

::: resultat
$f(x) = \sqrt{2}$ : $\left\{\frac{7\pi}{4}\right\}$ ; $f(x) = 1$ : $\left\{0, \frac{3\pi}{2}\right\}$ ; $f(x) = 0$ : $\left\{\frac{\pi}{4}, \frac{5\pi}{4}\right\}$ ; $f(x) = -1$ : $\left\{\frac{\pi}{2}, \pi\right\}$.
:::

::: attention Erreur fréquente
Oublier de ramener les solutions dans $\left[0\,;2\pi\right[$ : $X = 0$ donne $x = -\frac{\pi}{4}$, qu'il faut remplacer par $-\frac{\pi}{4} + 2\pi = \frac{7\pi}{4}$.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Inéquation trigonométrique",
            "partie": _IV,
            "enonce": r"Quel est l'ensemble des solutions de l'inéquation $f(x) \ge 1$ dans $\left[0\,;2\pi\right[$ ?",
            "choix": [
                r"$\{0\} \cup \left[\dfrac{3\pi}{2}\,;2\pi\right[$",
                r"$\left[\dfrac{3\pi}{2}\,;2\pi\right[$",
                r"$\left[0\,;\dfrac{3\pi}{2}\right]$",
                r"$\left[-\dfrac{\pi}{2}\,;0\right]$",
            ],
            "bonne": 0,
            "explication": r"""1. **Sur le cercle** : $f(x) \ge 1 \iff \cos X \ge \frac{\sqrt{2}}{2}$ avec $X = x + \frac{\pi}{4}$, soit $X \in \left[-\frac{\pi}{4}\,;\frac{\pi}{4}\right]$ modulo $2\pi$.
2. **Revenir à $x$** : $x \in \left[-\frac{\pi}{2}\,;0\right]$ modulo $2\pi$ : l'arc va de $M\left(-\frac{\pi}{2}\right) = M\left(\frac{3\pi}{2}\right)$ à $M(0)$ (figure).
3. **Dans $\left[0\,;2\pi\right[$** : la borne $x = 0$ est une solution isolée au début de l'intervalle, et le reste de l'arc donne $\left[2\pi - \frac{\pi}{2}\,;2\pi\right[ = \left[\frac{3\pi}{2}\,;2\pi\right[$.

::: resultat
$S = \{0\} \cup \left[\dfrac{3\pi}{2}\,;2\pi\right[$.
:::

::: attention Erreur fréquente
Oublier la solution $x = 0$ : l'arc se termine en $M(0) = M(2\pi)$, et seul $0$ représente ce point dans $\left[0\,;2\pi\right[$. Répondre $\left[-\frac{\pi}{2}\,;0\right]$ sort de l'intervalle demandé.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "ordre",
            "niveau": "Approfondissement",
            "theme": "Une majoration de |f(x) − f(y)|",
            "partie": _III,
            "enonce": r"On veut démontrer que, pour tous réels $x$ et $y$, $|f(x) - f(y)| \le \sqrt{2}\,|x - y|$. Remettre les étapes dans l'ordre.",
            "etapes": [
                r"Poser $X = x + \dfrac{\pi}{4}$ et $Y = y + \dfrac{\pi}{4}$ : $f(x) - f(y) = \sqrt{2}\,(\cos X - \cos Y)$",
                r"Transformer la différence : $\cos X - \cos Y = -2\sin\dfrac{X + Y}{2}\sin\dfrac{X - Y}{2}$",
                r"Majorer : $\left|\sin\dfrac{X + Y}{2}\right| \le 1$ et $\left|\sin\dfrac{X - Y}{2}\right| \le \dfrac{|X - Y|}{2}$",
                r"Conclure : $|f(x) - f(y)| \le \sqrt{2}\,|X - Y| = \sqrt{2}\,|x - y|$",
            ],
            "explication": r"""1. **Se ramener au cosinus** : d'après la question 2, $f(x) - f(y) = \sqrt{2}\,(\cos X - \cos Y)$, et $X - Y = x - y$.
2. **Une différence en produit** : la formule $2\sin p\sin q = \cos(p - q) - \cos(p + q)$, avec $p = \frac{X + Y}{2}$ et $q = \frac{X - Y}{2}$ (donc $p - q = Y$ et $p + q = X$), donne $\cos X - \cos Y = -2\sin\frac{X + Y}{2}\sin\frac{X - Y}{2}$.
3. **Majorer le produit** : $|\sin u| \le 1$ et $|\sin u| \le |u|$ pour tout réel $u$ ; d'où $|f(x) - f(y)| \le \sqrt{2} \times 2 \times 1 \times \frac{|X - Y|}{2} = \sqrt{2}\,|x - y|$. La courbe reste entre les droites de pentes $\sqrt{2}$ et $-\sqrt{2}$ issues de chacun de ses points (figure).

::: resultat
Ordre : poser $X$ et $Y$ ; transformer $\cos X - \cos Y$ en produit ; majorer chaque sinus ; conclure.
:::

::: attention Erreur fréquente
Majorer $|\cos X - \cos Y|$ par $|\cos X| + |\cos Y| \le 2$ : on obtient $|f(x) - f(y)| \le 2\sqrt{2}$, une borne vraie mais qui ne fait pas intervenir $|x - y|$.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Une somme regroupée par paquets",
            "partie": _I,
            "enonce": r"Calculer $S = \displaystyle\sum_{k=0}^{42} \left(f\left(\frac{k\pi}{4}\right)\right)^2$.",
            "nature": "nombre",
            "reponses": ["42"],
            "acceptees": ["42"],
            "refusees": ["43", "40", "41", "44"],
            "tolerance": 0,
            "placeholder": "S = …",
            "explication": r"""1. **Les premiers termes** : $f\left(\frac{k\pi}{4}\right) = \sqrt{2}\cos\frac{(k + 1)\pi}{4}$ ; pour $k = 0, 1, \dots, 7$, on trouve $1, 0, -1, -\sqrt{2}, -1, 0, 1, \sqrt{2}$, de carrés $1, 0, 1, 2, 1, 0, 1, 2$, dont la somme vaut $8$ (figure).
2. **La périodicité** : $f$ est $2\pi$-périodique, donc le terme d'indice $k + 8$ est égal au terme d'indice $k$.
3. **Regrouper par paquets de huit** (relation de Chasles) : les indices de $0$ à $39$ forment $5$ paquets complets, soit $5 \times 8 = 40$ ; les indices $40$, $41$ et $42$ reprennent les trois premiers carrés $1$, $0$ et $1$. Donc $S = 40 + 2 = 42$.

::: resultat
$S = 42$.
:::

::: attention Erreur fréquente
Compter $43$ termes « valant $1$ en moyenne » et répondre $43$ : la moyenne $1$ ne vaut que sur des paquets complets ; les trois derniers termes valent $1$, $0$ et $1$.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Bilan de l'épreuve",
            "partie": _II,
            "enonce": r"Cocher les affirmations vraies.",
            "choix": [
                r"Le système de la question 1 a une unique solution : ses deux droites sont sécantes",
                r"Le majorant $2$ de $|f|$ donné par l'inégalité triangulaire est atteint",
                r"Le maximum $\sqrt{2}$ de $f$ est atteint en $\dfrac{7\pi}{4}$",
                r"Pour tous réels $x$ et $y$, $|f(x) - f(y)| \le \sqrt{2}\,|x - y|$",
                r"Pour tout réel $x$, $f(x + \pi) = f(x)$",
            ],
            "bonnes": [0, 2, 3],
            "explication": r"""1. **Le système** : les coefficients $(1, 1)$ et $(-1, 1)$ ne sont pas proportionnels, car $1 \times 1 - 1 \times (-1) = 2 \ne 0$ : droites sécantes, solution unique (vrai ; figure).
2. **Majorant et maximum** : $2$ majore $|f|$ sans être atteint (faux) ; $f\left(\frac{7\pi}{4}\right) = \sqrt{2}$ est le maximum (vrai) ; la majoration de la question 6 est démontrée (vrai).
3. **La période** : $f(x + \pi) = \sqrt{2}\cos\left(x + \frac{\pi}{4} + \pi\right) = -f(x)$ ; $f$ est $2\pi$-périodique, pas $\pi$-périodique (faux).

::: resultat
Justes : le système de la question 1 a une unique solution ; le maximum $\sqrt{2}$ de $f$ est atteint en $\dfrac{7\pi}{4}$ ; pour tous réels $x$ et $y$, $|f(x) - f(y)| \le \sqrt{2}\,|x - y|$.
:::

::: attention Erreur fréquente
Croire $f$ de période $\pi$, comme la tangente : $\cos(X + \pi) = -\cos X$, donc $f(x + \pi) = -f(x)$.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
