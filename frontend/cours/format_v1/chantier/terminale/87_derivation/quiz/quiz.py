# -*- coding: utf-8 -*-
"""Quiz du chapitre « Dérivation et convexité » (Terminale, notion 87) : 3 quiz de 5 questions + épreuve de synthèse.

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py. Construction : python outils/construire_quiz.py <dossier>

Parties = sections du cours (cours_88.txt) : I + II, III, IV, V + VI + IX, VII + VIII + X. Autres fonctions que le cours.
"""

_CHAPITRE = {
    "notion": 87,
    "titre": "Dérivation et convexité",
    "parties": [
        "Dérivée d'une fonction composée",
        "Dérivée seconde et convexité",
        "Point d'inflexion",
        "Convexité et inégalités",
        "Étude complète et dérivabilité",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : fonctions composées
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Composée",
        "partie": "Dérivée d'une fonction composée",
        "enonce": r"On pose $u(x) = 2x - 1$ et $v(x) = x^{2}$. Pour tout réel $x$, $(v \circ u)(x)$ est égal à :",
        "choix": [r"$(2x - 1)^{2}$", r"$2x^{2} - 1$", r"$2(x - 1)^{2}$", r"$(2x - 1)\,x^{2}$"],
        "bonne": 0,
        "explication": r"""$(v \circ u)(x) = v\big(u(x)\big)$ : on applique **d'abord $u$**, puis $v$ au résultat.

$x \;\longmapsto\; u(x) = 2x - 1 \;\longmapsto\; v(2x - 1) = (2x - 1)^{2}$

::: resultat
$(v \circ u)(x) = (2x - 1)^{2}$
:::

::: attention Erreur fréquente
Appliquer les fonctions dans l'autre ordre : $(u \circ v)(x) = 2x^{2} - 1$, c'est une autre fonction.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "saisie",
        "niveau": "Découverte",
        "theme": "Dérivée de eᵘ",
        "partie": "Dérivée d'une fonction composée",
        "enonce": r"$f(x) = e^{3x - 2}$. Écrire $f'(x)$.",
        "nature": "expression",
        "variable": "x",
        "reponses": ["3e^(3x-2)"],
        "placeholder": "une expression en x",
        "acceptees": ["3e^(3x-2)", "3*exp(3x-2)", "3exp(3x-2)", "e^(3x-2)*3"],
        "refusees": ["e^(3x-2)", "(3x-2)e^(3x-2)", "3x*e^(3x-2)", "3e^(3x-3)"],
        "explication": r"""Forme $e^{u}$ avec $u(x) = 3x - 2$ et $u'(x) = 3$ : $\left(e^{u}\right)' = u'\,e^{u}$.

::: resultat
$f'(x) = 3e^{3x - 2}$
:::

::: attention Erreur fréquente
Oublier le facteur $u'(x) = 3$ : la dérivée de $e^{3x - 2}$ n'est pas $e^{3x - 2}$.
:::""",
    },
    {
        "id": "a3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Dériver une composée",
        "partie": "Dérivée d'une fonction composée",
        "enonce": r"Associer chaque fonction à sa dérivée.",
        "gauche": [r"$\sqrt{x^{2} + 5}$", r"$e^{-x^{2}}$", r"$\dfrac{1}{3x + 1}$", r"$(1 - x)^{3}$"],
        "droite": [r"$\dfrac{x}{\sqrt{x^{2} + 5}}$", r"$-2x\,e^{-x^{2}}$", r"$-\dfrac{3}{(3x + 1)^{2}}$", r"$-3(1 - x)^{2}$"],
        "explication": r"""On repère la fonction intérieure $u$, on calcule $u'$, puis on applique la formule.

- $\left(\sqrt{u}\right)' = \dfrac{u'}{2\sqrt{u}}$ avec $u' = 2x$ : $\dfrac{2x}{2\sqrt{x^{2} + 5}} = \dfrac{x}{\sqrt{x^{2} + 5}}$.
- $\left(e^{u}\right)' = u'e^{u}$ avec $u' = -2x$.
- $\left(\dfrac{1}{u}\right)' = -\dfrac{u'}{u^{2}}$ avec $u' = 3$.
- $\left(u^{3}\right)' = 3u'u^{2}$ avec $u' = -1$.

::: resultat
$\sqrt{x^{2} + 5} \to \dfrac{x}{\sqrt{x^{2} + 5}}$ ; $e^{-x^{2}} \to -2x\,e^{-x^{2}}$ ; $\dfrac{1}{3x + 1} \to -\dfrac{3}{(3x + 1)^{2}}$ ; $(1 - x)^{3} \to -3(1 - x)^{2}$.
:::

::: attention Erreur fréquente
Oublier le signe de $u'$ : pour $(1 - x)^{3}$, $u'(x) = -1$, d'où le « $-$ ».
:::""",
    },
    {
        "id": "a4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Dérivée de √u",
        "partie": "Dérivée d'une fonction composée",
        "enonce": r"La dérivée de $x \mapsto \sqrt{x^{2} + 4}$ est $x \mapsto \dfrac{1}{2\sqrt{x^{2} + 4}}$.",
        "reponse": False,
        "explication": r"""$\left(\sqrt{u}\right)' = \dfrac{u'}{2\sqrt{u}}$ : il manque $u'(x) = 2x$ au numérateur.

$$\frac{2x}{2\sqrt{x^{2} + 4}} = \frac{x}{\sqrt{x^{2} + 4}}$$

::: resultat
Faux : la dérivée est $x \mapsto \dfrac{x}{\sqrt{x^{2} + 4}}$.
:::

::: attention Erreur fréquente
Dériver seulement la fonction extérieure ($\sqrt{\phantom{x}}$) en oubliant de multiplier par la dérivée de l'intérieur.
:::""",
    },
    {
        "id": "a5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Composée en cascade",
        "partie": "Dérivée d'une fonction composée",
        "enonce": r"$f(x) = \sqrt{1 + e^{2x}}$. Calculer la valeur exacte de $f'(0)$.",
        "nature": "nombre",
        "reponses": ["sqrt(2)/2"],
        "placeholder": "valeur exacte",
        "acceptees": ["sqrt(2)/2", "1/sqrt(2)", "√2/2", "1/√2"],
        "refusees": ["1/2", "sqrt(2)", "2", "1/(2sqrt(2))", "1"],
        "explication": r"""$u(x) = 1 + e^{2x}$, donc $u'(x) = 2e^{2x}$ (forme $e^{u}$ à l'intérieur).

$$f'(x) = \frac{2e^{2x}}{2\sqrt{1 + e^{2x}}} = \frac{e^{2x}}{\sqrt{1 + e^{2x}}}$$

En $0$ : $f'(0) = \dfrac{1}{\sqrt{2}}$.

::: resultat
$f'(0) = \dfrac{\sqrt{2}}{2}$
:::

::: attention Erreur fréquente
Écrire $u'(x) = e^{2x}$ : la dérivée de $e^{2x}$ est $2e^{2x}$, il y a deux composées emboîtées.
:::""",
    },

    # ================================================================ quiz 2 : dérivée seconde, convexité, inflexion
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Reconnaître une fonction convexe",
        "partie": "Dérivée seconde et convexité",
        "enonce": r"Laquelle de ces courbes représente une fonction **convexe sur $[-2\,;2]$** ?",
        "choix_figures": ["b1_a", "b1_b", "b1_c", "b1_d"],
        "bonne": 0,
        "explication": r"""Une fonction convexe a une courbe « en creux » : elle est **au-dessus de ses tangentes** et **en dessous de ses sécantes**.

- Une courbe « en bosse » est concave.
- Une courbe qui change de courbure (point d'inflexion) n'est ni convexe ni concave sur tout l'intervalle.

::: resultat
La courbe en creux sur tout $[-2\,;2]$ est celle d'une fonction convexe.
:::

::: attention Erreur fréquente
Confondre convexe et croissante : une courbe convexe peut descendre puis remonter.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "saisie",
        "niveau": "Découverte",
        "theme": "Dérivée seconde",
        "partie": "Dérivée seconde et convexité",
        "enonce": r"$f(x) = x^{3} - 6x^{2} + 1$. Calculer $f''(1)$.",
        "nature": "nombre",
        "reponses": ["-6"],
        "placeholder": "un nombre",
        "acceptees": ["-6", "6-12"],
        "refusees": ["-9", "6", "-4", "0"],
        "explication": r"""On dérive deux fois : $f'(x) = 3x^{2} - 12x$, puis $f''(x) = 6x - 12$.

$$f''(1) = 6 - 12$$

::: resultat
$f''(1) = -6$ : $f$ est concave au voisinage de $1$.
:::

::: attention Erreur fréquente
Donner $f'(1) = -9$ : on demande la dérivée **seconde**.
:::""",
    },
    {
        "id": "b3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Lire la courbe de f'",
        "partie": "Dérivée seconde et convexité",
        "enonce": r"La figure représente la courbe de la **dérivée** $f'$ d'une fonction $f$ définie sur $\mathbb{R}$. Sur quel intervalle $f$ est-elle convexe ?",
        "figure": "b3_enonce",
        "choix": [
            r"$]-\infty\,;1]$",
            r"$[1\,;+\infty[$",
            r"$\left[1 - \sqrt{2}\,;1 + \sqrt{2}\right]$",
            r"$\mathbb{R}$",
        ],
        "bonne": 0,
        "explication": r"""$f$ est convexe là où $f'$ est **croissante**. Sur la figure, $f'$ croît jusqu'à son maximum en $x = 1$, puis décroît.

::: resultat
$f$ est convexe sur $]-\infty\,;1]$ et concave sur $[1\,;+\infty[$ ; le point d'abscisse $1$ est un point d'inflexion.
:::

::: attention Erreur fréquente
Regarder le **signe** de $f'$ (positive entre $1 - \sqrt{2}$ et $1 + \sqrt{2}$) : il donne les variations de $f$, pas sa convexité.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Point d'inflexion",
        "partie": "Point d'inflexion",
        "enonce": r"$f(x) = x\,e^{x}$. Donner l'abscisse du point d'inflexion de sa courbe.",
        "nature": "nombre",
        "reponses": ["-2"],
        "placeholder": "un nombre",
        "acceptees": ["-2", "-2,0"],
        "refusees": ["-1", "0", "2", "1"],
        "explication": r"""$f'(x) = e^{x} + x\,e^{x} = (x + 1)e^{x}$, puis $f''(x) = e^{x} + (x + 1)e^{x} = (x + 2)e^{x}$.

$e^{x} \gt 0$ : $f''(x)$ a le signe de $x + 2$, qui s'annule en $-2$ **en changeant de signe**.

::: resultat
Le point d'inflexion a pour abscisse $-2$ : $f$ est concave sur $]-\infty\,;-2]$ et convexe sur $[-2\,;+\infty[$.
:::

::: attention Erreur fréquente
Répondre $-1$ : c'est là que $f'$ s'annule (minimum de $f$), pas $f''$.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Convexité et inflexion",
        "partie": "Point d'inflexion",
        "enonce": r"Cocher les affirmations **vraies**.",
        "choix": [
            r"Si $f''(a) = 0$, la courbe de $f$ a un point d'inflexion d'abscisse $a$.",
            r"$x \mapsto x^{4}$ est convexe sur $\mathbb{R}$.",
            r"$x \mapsto e^{-x}$ est convexe sur $\mathbb{R}$.",
            r"$\ln$ est convexe sur $]0\,;+\infty[$.",
            r"La courbe de $x \mapsto x^{3}$ traverse sa tangente au point d'abscisse $0$.",
        ],
        "bonnes": [1, 2, 4],
        "explication": r"""- $f''(a) = 0$ ne suffit pas, il faut un **changement de signe** : pour $x^{4}$, $f''(x) = 12x^{2} \ge 0$ s'annule en $0$ sans changer de signe.
- $\left(x^{4}\right)'' = 12x^{2} \ge 0$ : convexe.
- $\left(e^{-x}\right)'' = e^{-x} \gt 0$ : convexe.
- $\ln''(x) = -\dfrac{1}{x^{2}} \lt 0$ : concave.
- $\left(x^{3}\right)'' = 6x$ change de signe en $0$ : point d'inflexion, la courbe traverse sa tangente $y = 0$.

::: resultat
Vraies : $x^{4}$ et $e^{-x}$ sont convexes, et la courbe de $x^{3}$ traverse sa tangente en $0$.
:::

::: attention Erreur fréquente
Conclure « point d'inflexion » dès que $f''(a) = 0$ : on vérifie toujours le changement de signe.
:::""",
    },

    # ================================================================ quiz 3 : inégalités, position, étude, dérivabilité
    {
        "id": "c1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Convexe et croissante",
        "partie": "Étude complète et dérivabilité",
        "enonce": r"Une fonction convexe sur $\mathbb{R}$ est croissante sur $\mathbb{R}$.",
        "reponse": False,
        "explication": r"""Contre-exemple : $x \mapsto x^{2}$ est convexe sur $\mathbb{R}$ ($f'' = 2 \gt 0$), mais décroissante sur $]-\infty\,;0]$.

La convexité dit que $f'$ est croissante, pas que $f'$ est positive.

::: resultat
Faux : convexe ne veut pas dire croissante.
:::

::: attention Erreur fréquente
Confondre le sens de variation de $f$ (signe de $f'$) et la convexité (signe de $f''$).
:::""",
    },
    {
        "id": "c2",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Inégalité par une tangente",
        "partie": "Convexité et inégalités",
        "enonce": r"La fonction $x \mapsto \sqrt{x}$ est concave sur $]0\,;+\infty[$ et sa tangente au point d'abscisse $4$ a pour équation $y = \dfrac{x}{4} + 1$. On en déduit que, pour tout $x \gt 0$ :",
        "choix": [
            r"$\sqrt{x} \le \dfrac{x}{4} + 1$",
            r"$\sqrt{x} \ge \dfrac{x}{4} + 1$",
            r"$\sqrt{x} \le \dfrac{x}{4}$",
            r"$\sqrt{x} = \dfrac{x}{4} + 1$",
        ],
        "bonne": 0,
        "explication": r"""Une fonction **concave** a sa courbe **en dessous** de chacune de ses tangentes.

Contrôle de la tangente : $\sqrt{4} = 2$ et $\left(\sqrt{x}\right)' = \dfrac{1}{2\sqrt{x}}$ vaut $\dfrac{1}{4}$ en $4$, d'où $y = \dfrac{1}{4}(x - 4) + 2 = \dfrac{x}{4} + 1$.

::: resultat
Pour tout $x \gt 0$, $\sqrt{x} \le \dfrac{x}{4} + 1$, avec égalité seulement pour $x = 4$.
:::

::: attention Erreur fréquente
Inverser : « au-dessus des tangentes », c'est pour une fonction **convexe**.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Position courbe et tangente",
        "partie": "Convexité et inégalités",
        "enonce": r"$f(x) = x^{3} - 3x$. Remettre dans l'ordre l'étude de la position de la courbe par rapport à sa tangente au point d'abscisse $-1$.",
        "etapes": [
            r"$f(-1) = 2$ et $f'(-1) = 3 \times 1 - 3 = 0$ : la tangente a pour équation $y = 2$.",
            r"On étudie la différence $d(x) = f(x) - 2 = x^{3} - 3x - 2$.",
            r"On factorise : $d(x) = (x + 1)^{2}(x - 2)$.",
            r"$(x + 1)^{2} \ge 0$, donc $d(x)$ a le signe de $x - 2$ : courbe sous la tangente sur $]-\infty\,;2]$, au-dessus sur $[2\,;+\infty[$.",
        ],
        "explication": r"""Méthode **par une différence** : équation de la tangente, différence $d(x)$, factorisation (le facteur $(x + 1)^{2}$ traduit le contact en $-1$), signe.

Contrôle : $(x + 1)^{2}(x - 2) = \left(x^{2} + 2x + 1\right)(x - 2) = x^{3} - 3x - 2$.

::: resultat
La courbe est sous sa tangente $y = 2$ sur $]-\infty\,;2]$ et au-dessus sur $[2\,;+\infty[$.
:::

::: attention Erreur fréquente
Conclure « au-dessus partout » à cause du carré : il reste le facteur $x - 2$, qui change de signe.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "qcm",
        "niveau": "Approfondissement",
        "theme": "Point anguleux",
        "partie": "Étude complète et dérivabilité",
        "enonce": r"En quels points la fonction $x \mapsto \left|x^{2} - 4\right|$ n'est-elle **pas dérivable** ?",
        "choix": [r"En $-2$ et en $2$", r"En $0$", r"En $4$", r"Elle est dérivable sur $\mathbb{R}$"],
        "bonne": 0,
        "explication": r"""La valeur absolue peut créer un **point anguleux** là où l'intérieur s'annule en changeant de signe : $x^{2} - 4 = 0 \iff x = -2$ ou $x = 2$.

En $2$ : à gauche, $f(x) = 4 - x^{2}$, de pente $-4$ ; à droite, $f(x) = x^{2} - 4$, de pente $4$. Les deux demi-tangentes diffèrent (de même en $-2$).

En $0$, $f(x) = 4 - x^{2}$ est dérivable, avec $f'(0) = 0$ : c'est un maximum, pas un angle.

::: resultat
$f$ n'est pas dérivable en $-2$ et en $2$ (points anguleux).
:::

::: attention Erreur fréquente
Chercher les problèmes en $0$ : avec $|u|$, ce sont les valeurs où $u$ s'**annule** qui sont suspectes.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Étude avec f' et f''",
        "partie": "Étude complète et dérivabilité",
        "enonce": r"$f(x) = x^{3} - 3x^{2}$ sur $\mathbb{R}$. Cocher les affirmations **vraies**.",
        "choix": [
            r"$f$ est concave sur $]-\infty\,;1]$.",
            r"$f$ admet un maximum local en $0$.",
            r"Le point d'inflexion de la courbe a pour coordonnées $(1\,;-2)$.",
            r"$f$ est convexe sur $\mathbb{R}$.",
            r"$f'(2) = 0$, donc la courbe a un point d'inflexion d'abscisse $2$.",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""$f'(x) = 3x^{2} - 6x = 3x(x - 2)$ et $f''(x) = 6x - 6 = 6(x - 1)$.

- $f''(x) \le 0$ pour $x \le 1$ : concave sur $]-\infty\,;1]$ ; convexe sur $[1\,;+\infty[$, donc pas sur $\mathbb{R}$.
- $f'$ est positive avant $0$, négative entre $0$ et $2$ : maximum local $f(0) = 0$.
- $f''$ change de signe en $1$ et $f(1) = 1 - 3 = -2$ : inflexion en $(1\,;-2)$.
- $f'(2) = 0$ donne un **minimum** local, pas un point d'inflexion (c'est $f''$ qui compte).

::: resultat
Vraies : concave sur $]-\infty\,;1]$, maximum local en $0$, point d'inflexion $(1\,;-2)$.
:::

::: attention Erreur fréquente
Confondre les rôles : $f'$ donne les **variations** et les extremums, $f''$ la **convexité** et les points d'inflexion.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

# Quiz 4 « Épreuve de synthèse » (consigne du 2026-12-02) : fichier exercice.py, dans le même dossier
import importlib.util as _ilu
from pathlib import Path as _Path
_spec = _ilu.spec_from_file_location("exercice87", _Path(__file__).with_name("exercice.py"))
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Dériver une fonction composée",
        "intro": "Composer deux fonctions, puis dériver e^u, √u, 1/u et u^n sans oublier u'.",
        "duree": 6,
        "parties": _P[0:1],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Dérivée seconde, convexité et inflexion",
        "intro": "Reconnaître une fonction convexe, lire la courbe de f', trouver un point d'inflexion.",
        "duree": 7,
        "parties": _P[1:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Inégalités, position et étude complète",
        "intro": "Tangentes et inégalités, position d'une courbe, points anguleux, étude avec f' et f''.",
        "duree": 7,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
