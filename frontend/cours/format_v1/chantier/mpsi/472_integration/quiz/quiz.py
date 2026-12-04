# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Intégration » (MPSI, notion 472).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (deux points proches aux images éloignées pour ln, fonction prolongée sur un segment,
escalier de ⌊2x⌋, quatre fonctions classées, liens entre lipschitzienne, uniformément continue et continue ;
rectangle de la valeur moyenne, fonction d'intégrale nulle, parties paire et impaire, rectangles d'une somme de
Riemann, propriétés vérifiées ; dérivée d'une intégrale, primitive de ⌊t⌋ et son angle, bornes variables, chaîne de
Taylor, inégalités vérifiées ; épreuve : pente bornée, escalier de ⌊3e^{−t}⌋, aires des rectangles, quatre sommes,
bornes variables, écarts de Taylor, encadrement de G, rectangles au-dessus de la courbe).
Vérifications : verif_quiz.py (intégrales, limites, dérivées et sommes recalculées par sympy ; affirmations testées
sur des exemples, des contre-exemples et des valeurs numériques).
Parties = sections I à VI du cours (cours_473.txt) ; quiz _P[0:2], _P[2:4], _P[4:6].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Consigne du 04/12 : les choix sont mélangés à l'affichage, aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_472", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 472,
    "titre": "Intégration",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : continuité uniforme, fonctions en escalier
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Continuité uniforme",
        "partie": _P[0],
        "enonce": r"Laquelle de ces fonctions n'est pas uniformément continue sur l'intervalle indiqué ?",
        "choix": [
            r"$\ln$ sur $\left]0\,;1\right]$",
            r"$x \mapsto \sin(2x)$ sur $\mathbb{R}$",
            r"$x \mapsto x^4$ sur $[-1\,;3]$",
            r"$x \mapsto \sqrt{x^2 + 1}$ sur $\mathbb{R}$",
        ],
        "bonne": 0,
        "explication": r"""1. **Les fonctions uniformément continues** : $x \mapsto \sin(2x)$ est $2$-lipschitzienne ; $x \mapsto \sqrt{x^2 + 1}$ a pour dérivée $\frac{x}{\sqrt{x^2 + 1}}$, de valeur absolue au plus $1$ : elle est $1$-lipschitzienne ; $x \mapsto x^4$ est continue sur le **segment** $[-1\,;3]$ (théorème de Heine).
2. **Le logarithme près de $0$** : $x_n = \mathrm{e}^{-n}$ et $y_n = \mathrm{e}^{-n-1}$ sont dans $\left]0\,;1\right]$, avec $x_n - y_n \to 0$, mais $\ln x_n - \ln y_n = 1$ pour tout $n$ (figure).
3. **Conclure** : aucun $\delta$ ne convient pour $\varepsilon = \frac{1}{2}$ : $\ln$ n'est pas uniformément continue sur $\left]0\,;1\right]$, intervalle borné mais pas fermé.

::: resultat
$\ln$ n'est pas uniformément continue sur $\left]0\,;1\right]$.
:::

::: attention Erreur fréquente
Croire qu'un intervalle borné suffit : le théorème de Heine demande un segment, et $\ln$ devient infiniment raide près de $0$.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Théorème de Heine",
        "partie": _P[0],
        "enonce": r"La fonction $x \mapsto \sqrt{x}\,\ln x$, prolongée par $0$ en $0$, est uniformément continue sur $[0\,;1]$.",
        "reponse": True,
        "explication": r"""1. **Continuité en $0$** : $\sqrt{x}\,\ln x \to 0$ quand $x \to 0^+$ (croissances comparées), donc la fonction prolongée par $0$ est continue en $0$.
2. **Continuité ailleurs** : sur $\left]0\,;1\right]$, c'est un produit de fonctions continues ; la fonction est donc continue sur le **segment** $[0\,;1]$ (figure).
3. **Théorème de Heine** : une fonction continue sur un segment y est uniformément continue.

::: resultat
Vrai : la fonction prolongée est continue sur le segment $[0\,;1]$, donc uniformément continue.
:::

::: attention Erreur fréquente
Conclure « non » parce que la dérivée $\frac{\ln x + 2}{2\sqrt{x}}$ n'est pas bornée près de $0$ : la fonction n'est pas lipschitzienne, mais elle reste uniformément continue.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Intégrale d'une fonction en escalier",
        "partie": _P[1],
        "enonce": r"Calculer $\displaystyle\int_0^2 \lfloor 2x \rfloor\,\mathrm{d}x$.",
        "nature": "nombre",
        "reponses": ["3"],
        "acceptees": ["3"],
        "refusees": ["6", "4", "2"],
        "tolerance": 0,
        "placeholder": "valeur",
        "explication": r"""1. **Fonction en escalier** : $\lfloor 2x \rfloor$ vaut $0$ sur $\left[0\,;\frac{1}{2}\right[$, $1$ sur $\left[\frac{1}{2}\,;1\right[$, $2$ sur $\left[1\,;\frac{3}{2}\right[$ et $3$ sur $\left[\frac{3}{2}\,;2\right[$ ; la subdivision $\left(0, \frac{1}{2}, 1, \frac{3}{2}, 2\right)$ lui est adaptée.
2. **Somme des rectangles** : chaque intervalle a pour longueur $\frac{1}{2}$, d'où $\frac{1}{2}(0 + 1 + 2 + 3)$ (figure).
3. **Calcul** : $\frac{1}{2} \times 6 = 3$ ; la valeur $4$ prise au seul point $2$ ne compte pas.

::: resultat
$\displaystyle\int_0^2 \lfloor 2x \rfloor\,\mathrm{d}x = 3$.
:::

::: attention Erreur fréquente
Oublier la largeur $\frac{1}{2}$ des marches : on trouve $0 + 1 + 2 + 3 = 6$.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Classer des fonctions sur un segment",
        "partie": _P[1],
        "enonce": r"Sur $[0\,;2]$, associer chaque fonction à sa nature.",
        "gauche": [
            r"$x \mapsto (-1)^{\lfloor x \rfloor}$",
            r"$x \mapsto |x^2 - 1|$",
            r"$x \mapsto x\lfloor x \rfloor$",
            r"$x \mapsto 1$ si $x$ est rationnel, $0$ sinon",
        ],
        "droite": [
            r"en escalier",
            r"continue, pas en escalier",
            r"continue par morceaux, ni continue ni en escalier",
            r"pas continue par morceaux",
        ],
        "explication": r"""1. **En escalier** : $(-1)^{\lfloor x \rfloor}$ vaut $1$ sur $[0\,;1[$ et $-1$ sur $[1\,;2[$ (et $1$ en $2$) : elle est constante sur les intervalles ouverts de la subdivision $(0, 1, 2)$.
2. **Continue ou par morceaux** : $|x^2 - 1|$ est continue sans être constante par morceaux ; $x\lfloor x \rfloor$ vaut $0$ sur $[0\,;1[$ et $x$ sur $[1\,;2[$ : elle saute de $0$ à $1$ en $x = 1$, avec des limites finies de chaque côté, et n'est pas constante sur $\left]1\,;2\right[$ (figure).
3. **Pas continue par morceaux** : l'indicatrice des rationnels n'a de limite en aucun point, puisque tout intervalle contient des rationnels et des irrationnels ; aucune subdivision ne peut convenir.

::: resultat
$(-1)^{\lfloor x \rfloor} \to$ en escalier ; $|x^2 - 1| \to$ continue, pas en escalier ; $x\lfloor x \rfloor \to$ continue par morceaux, ni continue ni en escalier ; indicatrice des rationnels $\to$ pas continue par morceaux.
:::

::: attention Erreur fréquente
Croire qu'une fonction qui ne prend que deux valeurs est en escalier : encore faut-il que ces valeurs soient prises sur un nombre **fini** d'intervalles.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Continuité uniforme",
        "partie": _P[0],
        "enonce": r"Soit $I$ un intervalle. Cocher les affirmations vraies.",
        "choix": [
            r"Toute fonction uniformément continue sur $I$ est lipschitzienne sur $I$.",
            r"Toute fonction lipschitzienne sur $I$ est uniformément continue sur $I$.",
            r"Si $f$ et $g$ sont uniformément continues sur $\mathbb{R}$, alors $fg$ l'est aussi.",
            r"Une fonction continue sur un segment y est uniformément continue.",
            r"La somme de deux fonctions uniformément continues sur $I$ est uniformément continue sur $I$.",
        ],
        "bonnes": [1, 3, 4],
        "explication": r"""1. **Les implications** : si $|f(x) - f(y)| \le K|x - y|$, alors $\delta = \frac{\varepsilon}{K}$ convient (pour $K \gt 0$) ; une fonction continue sur un segment est uniformément continue (théorème de Heine) ; pour une somme, on prend le plus petit des deux $\delta$ associés à $\frac{\varepsilon}{2}$.
2. **Réciproque fausse** : $x \mapsto \sqrt[3]{x}$ est continue sur le segment $[-1\,;1]$, donc uniformément continue, mais le taux $\frac{\sqrt[3]{x} - 0}{x - 0} = x^{-2/3}$ n'est pas borné près de $0$ : elle n'est pas lipschitzienne (figure).
3. **Produit** : $x \mapsto x$ et $\sin$ sont uniformément continues sur $\mathbb{R}$ ; avec $x_n = 2n\pi + \frac{1}{n}$ et $y_n = 2n\pi$, on a $x_n - y_n \to 0$, mais $x_n\sin x_n - y_n\sin y_n = \left(2n\pi + \frac{1}{n}\right)\sin\frac{1}{n} \to 2\pi$ : le produit $x \mapsto x\sin x$ n'est pas uniformément continu.

::: resultat
Justes : lipschitzienne entraîne uniformément continue ; continue sur un segment entraîne uniformément continue ; une somme de fonctions uniformément continues est uniformément continue.
:::

::: attention Erreur fréquente
Penser que la continuité uniforme se transmet au produit comme la continuité : elle passe aux sommes et aux composées, pas aux produits sur un intervalle non borné.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : intégrale, sommes de Riemann
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Valeur moyenne",
        "partie": _P[2],
        "enonce": r"Quelle est la valeur moyenne de $t \mapsto 3t^2$ sur $[0\,;2]$ ?",
        "choix": [r"$4$", r"$8$", r"$6$", r"$12$"],
        "bonne": 0,
        "explication": r"""1. **Définition** : $\mu = \frac{1}{b - a}\int_a^b f(t)\,\mathrm{d}t$, ici avec $b - a = 2$.
2. **L'intégrale** : $\int_0^2 3t^2\,\mathrm{d}t = \left[t^3\right]_0^2 = 8$.
3. **La moyenne** : $\mu = \frac{8}{2} = 4$ ; le rectangle de base $[0\,;2]$ et de hauteur $4$ a la même aire que le domaine sous la courbe (figure).

::: resultat
La valeur moyenne vaut $4$.
:::

::: attention Erreur fréquente
Faire la moyenne des valeurs aux bornes, $\frac{0 + 12}{2} = 6$ : cela ne vaut que pour une fonction affine.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Intégrale nulle",
        "partie": _P[2],
        "enonce": r"Si $f$ est continue sur $[0\,;1]$, à valeurs réelles, et $\displaystyle\int_0^1 f(t)\,\mathrm{d}t = 0$, alors $f$ est la fonction nulle.",
        "reponse": False,
        "explication": r"""1. **Le bon énoncé** : une fonction continue, **positive** et d'intégrale nulle sur $[a\,;b]$ est nulle ; ici, rien n'impose le signe de $f$.
2. **Contre-exemple** : $f(t) = 2t - 1$ est continue, et $\int_0^1 (2t - 1)\,\mathrm{d}t = \left[t^2 - t\right]_0^1 = 0$ ; pourtant $f(1) = 1 \ne 0$.
3. **Lecture** : les aires algébriques au-dessous de l'axe, sur $\left[0\,;\frac{1}{2}\right]$, et au-dessus, sur $\left[\frac{1}{2}\,;1\right]$, se compensent (figure).

::: resultat
Faux : $t \mapsto 2t - 1$ est d'intégrale nulle sur $[0\,;1]$ sans être nulle.
:::

::: attention Erreur fréquente
Oublier l'hypothèse de signe : sans elle, des aires positives et négatives peuvent se compenser.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Parité",
        "partie": _P[2],
        "enonce": r"Calculer $\displaystyle\int_{-2}^{2} \left(t^3\cos t + |t|\right)\mathrm{d}t$.",
        "nature": "nombre",
        "reponses": ["4"],
        "acceptees": ["4"],
        "refusees": ["0", "2", "8"],
        "tolerance": 0,
        "placeholder": "valeur",
        "explication": r"""1. **Linéarité** : l'intégrale est la somme de $\int_{-2}^{2} t^3\cos t\,\mathrm{d}t$ et de $\int_{-2}^{2} |t|\,\mathrm{d}t$.
2. **Parité** : $t \mapsto t^3\cos t$ est impaire, son intégrale sur $[-2\,;2]$ est nulle ; $t \mapsto |t|$ est paire, d'où $\int_{-2}^{2} |t|\,\mathrm{d}t = 2\int_0^2 t\,\mathrm{d}t$ (figure).
3. **Calcul** : $2\int_0^2 t\,\mathrm{d}t = 2 \times 2 = 4$.

::: resultat
L'intégrale vaut $4$.
:::

::: attention Erreur fréquente
Chercher une primitive de $t^3\cos t$ : trois intégrations par parties, alors que la parité donne $0$ sans calcul.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Limite d'une somme de Riemann",
        "partie": _P[3],
        "enonce": r"On pose $S_n = \displaystyle\sum_{k=1}^{n} \frac{n}{(n + k)^2}$. Remettre dans l'ordre les étapes du calcul de sa limite.",
        "etapes": [
            r"Factoriser par $\dfrac{1}{n}$ : $S_n = \dfrac{1}{n}\displaystyle\sum_{k=1}^{n} \frac{1}{\left(1 + \frac{k}{n}\right)^2}.$",
            r"Reconnaître une somme de Riemann, points à droite, de $t \mapsto \dfrac{1}{(1 + t)^2}$, continue sur $[0\,;1].$",
            r"Appliquer le théorème : $S_n \longrightarrow \displaystyle\int_0^1 \frac{\mathrm{d}t}{(1 + t)^2}.$",
            r"Calculer : $\left[-\dfrac{1}{1 + t}\right]_0^1 = 1 - \dfrac{1}{2} = \dfrac{1}{2}.$",
        ],
        "explication": r"""1. **Faire apparaître $\frac{k}{n}$** : $\frac{n}{(n + k)^2} = \frac{n}{n^2\left(1 + \frac{k}{n}\right)^2} = \frac{1}{n} \cdot \frac{1}{\left(1 + \frac{k}{n}\right)^2}$.
2. **Somme de Riemann** : la fonction $t \mapsto \frac{1}{(1 + t)^2}$ ne dépend pas de $n$ et est continue sur $[0\,;1]$ ; les points $\frac{k}{n}$, $1 \le k \le n$, sont les points à droite (figure).
3. **Limite** : $\int_0^1 \frac{\mathrm{d}t}{(1 + t)^2} = \left[-\frac{1}{1 + t}\right]_0^1 = \frac{1}{2}$.

::: resultat
Factorisation, reconnaissance, théorème, calcul : $S_n \to \dfrac{1}{2}$.
:::

::: attention Erreur fréquente
Garder $n$ dans la fonction, en écrivant $f(t) = \frac{n}{(n + t)^2}$ : la fonction d'une somme de Riemann doit être fixe, seul $\frac{k}{n}$ varie.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Sommes de Riemann",
        "partie": _P[3],
        "enonce": r"Cocher les affirmations vraies.",
        "choix": [
            r"Pour $f$ de classe $\mathcal{C}^1$ sur $[a\,;b]$, l'erreur de la méthode des rectangles est majorée par $\dfrac{C}{n^2}$, avec $C$ indépendant de $n$.",
            r"Pour $f$ continue sur $[0\,;1]$, $\dfrac{1}{n}\displaystyle\sum_{k=1}^{n} f\left(\frac{k}{n}\right)$ et $\dfrac{1}{n}\displaystyle\sum_{k=0}^{n-1} f\left(\frac{k}{n}\right)$ ont la même limite.",
            r"Si $f$ est croissante sur $[0\,;1]$, alors $\dfrac{1}{n}\displaystyle\sum_{k=0}^{n-1} f\left(\frac{k}{n}\right) \le \int_0^1 f$.",
            r"$\dfrac{1}{n}\displaystyle\sum_{k=1}^{n} \sin\left(\frac{k}{n^2}\right) \longrightarrow \int_0^1 \sin t\,\mathrm{d}t.$",
            r"Pour $f$ continue sur $[0\,;2]$, $\dfrac{1}{n}\displaystyle\sum_{k=1}^{2n} f\left(\frac{k}{n}\right) \longrightarrow \int_0^2 f$.",
        ],
        "bonnes": [1, 2, 4],
        "explication": r"""1. **Points à gauche, points à droite, autre segment** : les deux sommes diffèrent de $\frac{f(1) - f(0)}{n} \to 0$ ; avec $h = \frac{1}{n} = \frac{2 - 0}{2n}$, la somme jusqu'à $2n$ est une somme de Riemann de $f$ sur $[0\,;2]$.
2. **Sens de l'erreur** : si $f$ est croissante, sur $\left[\frac{k}{n}\,;\frac{k+1}{n}\right]$ on a $f \ge f\left(\frac{k}{n}\right)$ : chaque rectangle est sous la courbe (figure). Pour $f$ de classe $\mathcal{C}^1$, l'erreur est en $\frac{K(b - a)^2}{2n}$, d'ordre $1$ seulement ; pour $f(t) = t$ sur $[0\,;1]$, elle vaut exactement $\frac{1}{2n}$.
3. **Une fausse somme de Riemann** : $\frac{k}{n^2} \le \frac{1}{n}$, donc $0 \le \frac{1}{n}\sum_{k=1}^{n} \sin\left(\frac{k}{n^2}\right) \le \frac{1}{n}\sum_{k=1}^{n} \frac{k}{n^2} = \frac{n + 1}{2n^2} \to 0$, alors que $\int_0^1 \sin t\,\mathrm{d}t = 1 - \cos 1 \ne 0$.

::: resultat
Justes : mêmes limites avec les points à gauche ou à droite ; pour $f$ croissante, la somme à gauche minore l'intégrale ; la somme jusqu'à $2n$ tend vers $\int_0^2 f$.
:::

::: attention Erreur fréquente
Voir une somme de Riemann dès qu'il y a un $\frac{1}{n}$ devant : l'argument doit être $\frac{k}{n}$, pas $\frac{k}{n^2}$.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : primitives, Taylor
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Dérivée d'une intégrale",
        "partie": _P[4],
        "enonce": r"Pour $x$ réel, on pose $F(x) = \displaystyle\int_2^x \ln(1 + t^2)\,\mathrm{d}t$. Que vaut $F'(x)$ ?",
        "choix": [r"$\ln(1 + x^2)$", r"$\dfrac{2x}{1 + x^2}$", r"$\ln(1 + x^2) - \ln 5$", r"$x\ln(1 + x^2)$"],
        "bonne": 0,
        "explication": r"""1. **Hypothèse** : $t \mapsto \ln(1 + t^2)$ est continue sur l'intervalle $\mathbb{R}$, qui contient $2$.
2. **Théorème fondamental** : $F : x \mapsto \int_2^x f(t)\,\mathrm{d}t$ est de classe $\mathcal{C}^1$, et $F' = f$ ; la borne fixe $2$ ne change rien à la dérivée (figure).
3. **Conclure** : $F'(x) = \ln(1 + x^2)$, sans calculer de primitive.

::: resultat
$F'(x) = \ln(1 + x^2)$.
:::

::: attention Erreur fréquente
Dériver la fonction intégrée : $\frac{2x}{1 + x^2}$ est la dérivée de $\ln(1 + x^2)$, c'est-à-dire $F''(x)$.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Primitive d'une fonction continue par morceaux",
        "partie": _P[4],
        "enonce": r"La fonction $F : x \mapsto \displaystyle\int_0^x \lfloor t \rfloor\,\mathrm{d}t$, définie sur $[0\,;3]$, est dérivable en $1$.",
        "reponse": False,
        "explication": r"""1. **Calcul de $F$** : $\lfloor t \rfloor = 0$ sur $[0\,;1[$ et $1$ sur $[1\,;2[$, donc $F(x) = 0$ pour $0 \le x \le 1$ et $F(x) = x - 1$ pour $1 \le x \le 2$.
2. **Pentes en $1$** : la dérivée à gauche vaut $0$, la dérivée à droite vaut $1$ ; la courbe de $F$ fait un angle en $x = 1$ (figure).
3. **Conclure** : $F$ est continue, mais pas dérivable en $1$ ; le théorème $F' = f$ demande que $f$ soit **continue**, ce que $\lfloor t \rfloor$ n'est pas en $1$.

::: resultat
Faux : $F$ n'est pas dérivable en $1$ (pentes $0$ à gauche et $1$ à droite).
:::

::: attention Erreur fréquente
Appliquer $F' = f$ à une fonction seulement continue par morceaux : aux points de saut de $f$, $F$ peut ne pas être dérivable.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Bornes qui dépendent de x",
        "partie": _P[4],
        "enonce": r"Pour $x$ réel, on pose $G(x) = \displaystyle\int_x^{x^3} \frac{\mathrm{d}t}{1 + t^4}$. Que vaut $G'(1)$ ?",
        "nature": "nombre",
        "reponses": ["1"],
        "acceptees": ["1"],
        "refusees": ["0", "2", "1/2"],
        "tolerance": 0,
        "placeholder": "valeur",
        "explication": r"""1. **Primitive** : $f : t \mapsto \frac{1}{1 + t^4}$ est continue sur $\mathbb{R}$ ; si $F$ en est une primitive, $G(x) = F(x^3) - F(x)$.
2. **Dérivée** : $G'(x) = 3x^2 f(x^3) - f(x) = \frac{3x^2}{1 + x^{12}} - \frac{1}{1 + x^4}$ (figure).
3. **En $1$** : $G'(1) = \frac{3}{2} - \frac{1}{2} = 1$.

::: resultat
$G'(1) = 1$.
:::

::: attention Erreur fréquente
Oublier le facteur $3x^2$, dérivée de la borne $x^3$ : on trouverait $\frac{1}{2} - \frac{1}{2} = 0$.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Formule de Taylor avec reste intégral",
        "partie": _P[5],
        "enonce": r"Soit $x \ge 0$. Remettre dans l'ordre les étapes qui établissent $\cos x \ge 1 - \dfrac{x^2}{2}$.",
        "etapes": [
            r"Écrire la formule à l'ordre $1$ entre $0$ et $x$ : $\cos x = 1 - \displaystyle\int_0^x (x - t)\cos t\,\mathrm{d}t.$",
            r"Majorer la fonction intégrée : pour $0 \le t \le x$, $(x - t)\cos t \le x - t.$",
            r"Intégrer : $\displaystyle\int_0^x (x - t)\cos t\,\mathrm{d}t \le \int_0^x (x - t)\,\mathrm{d}t = \frac{x^2}{2}.$",
            r"Conclure : $\cos x \ge 1 - \dfrac{x^2}{2}.$",
        ],
        "explication": r"""1. **La formule** : $\cos$ est de classe $\mathcal{C}^2$, avec $\cos 0 = 1$, $\cos' 0 = -\sin 0 = 0$ et $\cos'' = -\cos$ ; le reste intégral à l'ordre $1$ est $\int_0^x (x - t)(-\cos t)\,\mathrm{d}t$.
2. **Majorer** : pour $0 \le t \le x$, $x - t \ge 0$ et $\cos t \le 1$, d'où $(x - t)\cos t \le x - t$ ; les bornes sont dans l'ordre croissant, la croissance de l'intégrale s'applique (figure).
3. **Conclure** : $\int_0^x (x - t)\,\mathrm{d}t = \left[-\frac{(x - t)^2}{2}\right]_0^x = \frac{x^2}{2}$, donc $\cos x \ge 1 - \frac{x^2}{2}$.

::: resultat
Formule, majoration, intégration, conclusion : $\cos x \ge 1 - \dfrac{x^2}{2}$ pour $x \ge 0$.
:::

::: attention Erreur fréquente
Chercher le signe du reste : $\cos t$ change de signe sur $[0\,;x]$ dès que $x \gt \frac{\pi}{2}$ ; c'est la **majoration** $\cos t \le 1$ qui conclut, pour tout $x \ge 0$.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Inégalité de Taylor-Lagrange",
        "partie": _P[5],
        "enonce": r"Cocher les affirmations vraies.",
        "choix": [
            r"Pour tout réel $x$, $\left|\sin x - x + \dfrac{x^3}{6}\right| \le \dfrac{|x|^5}{120}$.",
            r"Pour tout $x \in [0\,;1]$, $\left|\mathrm{e}^x - 1 - x\right| \le \dfrac{x^2}{2}$.",
            r"Pour tout réel $x$, $\left|\mathrm{e}^x - 1 - x - \dfrac{x^2}{2}\right| \le \dfrac{|x|^3}{6}$.",
            r"Si $f$ est de classe $\mathcal{C}^{n+1}$ sur $I$ et $\left|f^{(n+1)}\right| \le M$ sur $I$, alors, pour $a, x \in I$, l'écart entre $f(x)$ et son polynôme de Taylor d'ordre $n$ en $a$ est au plus $M\dfrac{|x - a|^{n+1}}{(n + 1)!}$.",
            r"Pour tout $x \ge 0$, $\left|\ln(1 + x) - x\right| \le \dfrac{x^2}{2}$.",
        ],
        "bonnes": [0, 3, 4],
        "explication": r"""1. **Le sinus** : son polynôme de Taylor d'ordre $4$ en $0$ est $x - \frac{x^3}{6}$, car le terme en $x^4$ est nul ; et $\left|\sin^{(5)}\right| = |\cos| \le 1$ sur $\mathbb{R}$, d'où la majoration par $\frac{|x|^5}{5!} = \frac{|x|^5}{120}$.
2. **Le logarithme** : $\frac{\mathrm{d}^2}{\mathrm{d}t^2}\ln(1 + t) = -\frac{1}{(1 + t)^2}$, de valeur absolue au plus $1$ sur $[0\,;x]$, d'où $\left|\ln(1 + x) - x\right| \le \frac{x^2}{2}$ ; c'est le théorème de Taylor-Lagrange, avec $M$ lu sur le segment d'extrémités $a$ et $x$.
3. **L'exponentielle** : $\left|\exp''\right|$ vaut jusqu'à $\mathrm{e}$ sur $[0\,;1]$, et $\mathrm{e} - 2 \approx 0{,}72 \gt \frac{1}{2}$ pour $x = 1$ ; pour $x = 3$, $\mathrm{e}^3 - 8{,}5 \approx 11{,}6 \gt 4{,}5$ (figure) : la borne $M = 1$ ne vaut que là où $\mathrm{e}^t \le 1$.

::: resultat
Justes : $\left|\sin x - x + \frac{x^3}{6}\right| \le \frac{|x|^5}{120}$ ; l'inégalité de Taylor-Lagrange ; $\left|\ln(1 + x) - x\right| \le \frac{x^2}{2}$ pour $x \ge 0$.
:::

::: attention Erreur fréquente
Majorer $\left|f^{(n+1)}\right|$ par sa valeur en $a$ : la borne $M$ doit valoir sur tout le segment entre $a$ et $x$.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Continuité uniforme et fonctions continues par morceaux",
        "intro": "Continuité uniforme, théorème de Heine, fonctions lipschitziennes, fonctions en escalier et continues par morceaux.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Intégrale et sommes de Riemann",
        "intro": "Valeur moyenne, intégrale nulle, parité, limite d'une somme de Riemann, méthode des rectangles.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Primitives et formules de Taylor",
        "intro": "Dérivée d'une intégrale, bornes variables, primitive d'une fonction continue par morceaux, reste intégral, inégalité de Taylor-Lagrange.",
        "duree": 8,
        "parties": _P[4:6],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
