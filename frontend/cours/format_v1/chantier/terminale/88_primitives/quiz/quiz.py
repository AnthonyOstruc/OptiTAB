# -*- coding: utf-8 -*-
"""Quiz du chapitre « Primitives » (Terminale, notion 88) : 3 quiz de 5 questions + épreuve de synthèse.

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py. Construction : python outils/construire_quiz.py <dossier>

Parties = sections du cours (cours_93.txt) : I + II + VII, III, IV + XII, V, VI + VIII + IX + X + XI. Autres fonctions que le cours.
"""

_CHAPITRE = {
    "notion": 88,
    "titre": "Primitives",
    "parties": [
        "Primitives d'une fonction",
        "Primitives usuelles",
        "Formes composées",
        "Primitive d'un produit",
        "Lecture graphique et applications",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : définition, constante, primitives usuelles
    {
        "id": "a1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Vérifier une primitive",
        "partie": "Primitives d'une fonction",
        "enonce": r"$F(x) = x^{3} + 2x - 7$ définit une primitive de $f(x) = 3x^{2} + 2$ sur $\mathbb{R}$.",
        "reponse": True,
        "explication": r"""On **dérive** $F$ : $F'(x) = 3x^{2} + 2 + 0 = f(x)$ pour tout réel $x$.

La constante $-7$ disparaît en dérivant : elle ne change rien.

::: resultat
Vrai : $F' = f$ sur $\mathbb{R}$, donc $F$ est une primitive de $f$.
:::

::: attention Erreur fréquente
Croire qu'une primitive ne peut pas contenir de constante : $x^{3} + 2x + C$ convient pour **tout** réel $C$.
:::""",
    },
    {
        "id": "a2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Primitive de xⁿ",
        "partie": "Primitives usuelles",
        "enonce": r"Une primitive de $f(x) = x^{4}$ sur $\mathbb{R}$ est :",
        "choix": [r"$\dfrac{x^{5}}{5}$", r"$4x^{3}$", r"$x^{5}$", r"$5x^{5}$"],
        "bonne": 0,
        "explication": r"""Une primitive de $x^{n}$ est $\dfrac{x^{n+1}}{n + 1}$ : on **augmente** l'exposant de $1$ et on divise par le nouvel exposant.

Contrôle : $\left(\dfrac{x^{5}}{5}\right)' = \dfrac{5x^{4}}{5} = x^{4}$.

::: resultat
$F(x) = \dfrac{x^{5}}{5}$
:::

::: attention Erreur fréquente
Répondre $4x^{3}$ : c'est la **dérivée** de $x^{4}$, pas une primitive.
:::""",
    },
    {
        "id": "a3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Tableau des primitives",
        "partie": "Primitives usuelles",
        "enonce": r"Associer chaque fonction (sur $]0\,;+\infty[$) à une de ses primitives.",
        "gauche": [r"$\dfrac{1}{x^{2}}$", r"$\dfrac{1}{\sqrt{x}}$", r"$\sin x$", r"$\dfrac{1}{x}$"],
        "droite": [r"$-\dfrac{1}{x}$", r"$2\sqrt{x}$", r"$-\cos x$", r"$\ln x$"],
        "explication": r"""On lit le tableau des dérivées « à l'envers », puis on contrôle en dérivant.

- $\left(-\dfrac{1}{x}\right)' = \dfrac{1}{x^{2}}$ ;
- $\left(2\sqrt{x}\right)' = 2 \times \dfrac{1}{2\sqrt{x}} = \dfrac{1}{\sqrt{x}}$ ;
- $(-\cos x)' = \sin x$ ;
- $(\ln x)' = \dfrac{1}{x}$.

::: resultat
$\dfrac{1}{x^{2}} \to -\dfrac{1}{x}$ ; $\dfrac{1}{\sqrt{x}} \to 2\sqrt{x}$ ; $\sin x \to -\cos x$ ; $\dfrac{1}{x} \to \ln x$.
:::

::: attention Erreur fréquente
Oublier le signe « $-$ » : une primitive de $\sin x$ est $-\cos x$, car $(\cos x)' = -\sin x$.
:::""",
    },
    {
        "id": "a4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Primitive avec une condition",
        "partie": "Primitives d'une fonction",
        "enonce": r"$F$ est la primitive de $f(x) = 2x - 3$ sur $\mathbb{R}$ telle que $F(2) = 5$. Calculer $F(0)$.",
        "nature": "nombre",
        "reponses": ["7"],
        "placeholder": "un nombre",
        "acceptees": ["7", "7,0", "5+2"],
        "refusees": ["5", "0", "-2", "3", "9"],
        "explication": r"""1. Une primitive de $f$ : $x^{2} - 3x$. Les primitives sont $F(x) = x^{2} - 3x + C$.
2. Condition : $F(2) = 4 - 6 + C = 5$, donc $C = 7$.
3. $F(x) = x^{2} - 3x + 7$, d'où $F(0) = 7$.

::: resultat
$F(0) = 7$
:::

::: attention Erreur fréquente
Oublier la constante $C$ : sans elle, on ne peut pas satisfaire la condition $F(2) = 5$.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Linéarité",
        "partie": "Primitives d'une fonction",
        "enonce": r"Cocher les fonctions qui sont des primitives de $f(x) = 6x^{2} - 4x + 1$ sur $\mathbb{R}$.",
        "choix": [
            r"$2x^{3} - 2x^{2} + x$",
            r"$2x^{3} - 2x^{2} + x + 10$",
            r"$12x - 4$",
            r"$6x^{3} - 4x^{2} + x$",
            r"$2x^{3} - 2x^{2} + x - \pi$",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""Par linéarité, une primitive est $6 \times \dfrac{x^{3}}{3} - 4 \times \dfrac{x^{2}}{2} + x = 2x^{3} - 2x^{2} + x$ ; les autres s'en déduisent en ajoutant une constante ($10$, $-\pi$…).

- $12x - 4$ est la **dérivée** de $f$.
- $\left(6x^{3} - 4x^{2} + x\right)' = 18x^{2} - 8x + 1 \neq f(x)$ : on a oublié de diviser.

::: resultat
Primitives : $2x^{3} - 2x^{2} + x$, et cette même fonction $+ 10$ ou $- \pi$.
:::

::: attention Erreur fréquente
Garder les coefficients sans diviser par le nouvel exposant : la primitive de $6x^{2}$ est $2x^{3}$, pas $6x^{3}$.
:::""",
    },

    # ================================================================ quiz 2 : formes composées
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Primitive d'une exponentielle",
        "partie": "Formes composées",
        "enonce": r"Une primitive de $f(x) = e^{3x}$ sur $\mathbb{R}$ est :",
        "choix": [r"$\dfrac{1}{3}e^{3x}$", r"$3e^{3x}$", r"$e^{3x}$", r"$\dfrac{1}{3}e^{x}$"],
        "bonne": 0,
        "explication": r"""Une primitive de $e^{ax + b}$ est $\dfrac{1}{a}e^{ax + b}$, ici avec $a = 3$.

Contrôle : $\left(\dfrac{1}{3}e^{3x}\right)' = \dfrac{1}{3} \times 3e^{3x} = e^{3x}$.

::: resultat
$F(x) = \dfrac{1}{3}e^{3x}$
:::

::: attention Erreur fréquente
Multiplier par $3$ au lieu de diviser : $3e^{3x}$ est la **dérivée** de $e^{3x}$.
:::""",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Forme u'/u",
        "partie": "Formes composées",
        "enonce": r"Une primitive de $x \mapsto \dfrac{x}{x^{2} + 4}$ sur $\mathbb{R}$ est $x \mapsto \ln\left(x^{2} + 4\right)$.",
        "reponse": False,
        "explication": r"""Avec $u(x) = x^{2} + 4 \gt 0$ : $u'(x) = 2x$. Le numérateur $x$ vaut $\dfrac{1}{2}u'(x)$, donc

$$\frac{x}{x^{2} + 4} = \frac{1}{2} \times \frac{u'(x)}{u(x)}$$

Contrôle : $\left(\ln\left(x^{2} + 4\right)\right)' = \dfrac{2x}{x^{2} + 4}$, le double de la fonction donnée.

::: resultat
Faux : une primitive est $x \mapsto \dfrac{1}{2}\ln\left(x^{2} + 4\right)$.
:::

::: attention Erreur fréquente
Oublier d'ajuster la constante : on écrit $f = k \times \dfrac{u'}{u}$ **avant** d'appliquer le tableau.
:::""",
    },
    {
        "id": "b3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Reconnaître la forme",
        "partie": "Formes composées",
        "enonce": r"Associer chaque fonction à une de ses primitives.",
        "gauche": [
            r"$3x^{2}\left(x^{3} - 1\right)^{4}$",
            r"$\cos x\,e^{\sin x}$",
            r"$\dfrac{2x}{\left(x^{2} + 3\right)^{2}}$",
            r"$\dfrac{1}{\sqrt{2x + 1}}$ sur $\left]-\frac{1}{2}\,;+\infty\right[$",
        ],
        "droite": [
            r"$\dfrac{\left(x^{3} - 1\right)^{5}}{5}$",
            r"$e^{\sin x}$",
            r"$-\dfrac{1}{x^{2} + 3}$",
            r"$\sqrt{2x + 1}$",
        ],
        "explication": r"""On repère $u$ et $u'$ dans chaque expression.

- $u = x^{3} - 1$, $u' = 3x^{2}$ : forme $u'u^{4}$, primitive $\dfrac{u^{5}}{5}$.
- $u = \sin x$, $u' = \cos x$ : forme $u'e^{u}$, primitive $e^{u}$.
- $u = x^{2} + 3$, $u' = 2x$ : forme $\dfrac{u'}{u^{2}}$, primitive $-\dfrac{1}{u}$.
- $u = 2x + 1$, $u' = 2$ : $\dfrac{1}{\sqrt{u}} = \dfrac{1}{2} \times \dfrac{u'}{\sqrt{u}}$, primitive $\dfrac{1}{2} \times 2\sqrt{u} = \sqrt{u}$.

::: resultat
$\dfrac{\left(x^{3} - 1\right)^{5}}{5}$ ; $e^{\sin x}$ ; $-\dfrac{1}{x^{2} + 3}$ ; $\sqrt{2x + 1}$.
:::

::: attention Erreur fréquente
Pour $\dfrac{u'}{u^{2}}$, répondre $\ln\left(u^{2}\right)$ : la bonne primitive est $-\dfrac{1}{u}$.
:::""",
    },
    {
        "id": "b4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Primitive de cos(ax)",
        "partie": "Formes composées",
        "enonce": r"$F$ est la primitive de $f(x) = \cos(2x)$ sur $\mathbb{R}$ telle que $F(0) = 1$. Calculer $F\left(\dfrac{\pi}{4}\right)$.",
        "nature": "nombre",
        "reponses": ["3/2"],
        "placeholder": "valeur exacte",
        "acceptees": ["3/2", "1,5", "1.5", "1+1/2"],
        "refusees": ["2", "1/2", "1", "3"],
        "explication": r"""Une primitive de $\cos(ax + b)$ est $\dfrac{1}{a}\sin(ax + b)$ : $F(x) = \dfrac{1}{2}\sin(2x) + C$.

Condition : $F(0) = 0 + C = 1$, donc $C = 1$.

$$F\left(\frac{\pi}{4}\right) = \frac{1}{2}\sin\frac{\pi}{2} + 1 = \frac{1}{2} + 1$$

::: resultat
$F\left(\dfrac{\pi}{4}\right) = \dfrac{3}{2}$
:::

::: attention Erreur fréquente
Oublier le facteur $\frac{1}{2}$ (on trouve alors $2$) : la dérivée de $\sin(2x)$ est $2\cos(2x)$.
:::""",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Primitive et intervalle",
        "partie": "Formes composées",
        "enonce": r"Dans quels cas $F$ est-elle une primitive de $f$ sur l'intervalle indiqué ? Cocher les cas **justes**.",
        "choix": [
            r"$f(x) = \dfrac{1}{x - 2}$, $F(x) = \ln(x - 2)$ sur $]2\,;+\infty[$",
            r"$f(x) = \dfrac{1}{x}$, $F(x) = \ln x$ sur $]-\infty\,;0[$",
            r"$f(x) = \dfrac{x}{\sqrt{x^{2} + 1}}$, $F(x) = \sqrt{x^{2} + 1}$ sur $\mathbb{R}$",
            r"$f(x) = e^{x^{2}}$, $F(x) = \dfrac{e^{x^{2}}}{2x}$ sur $]0\,;+\infty[$",
            r"$f(x) = (2x + 1)^{2}$, $F(x) = \dfrac{(2x + 1)^{3}}{6}$ sur $\mathbb{R}$",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""On dérive chaque $F$ (et on vérifie qu'elle existe sur l'intervalle).

- $\ln(x - 2)$ : forme $\ln u$ avec $u = x - 2 \gt 0$ sur $]2\,;+\infty[$, dérivée $\dfrac{1}{x - 2}$.
- $\ln x$ n'existe pas pour $x \lt 0$ : sur $]-\infty\,;0[$, une primitive de $\dfrac{1}{x}$ est $\ln(-x)$.
- $\left(\sqrt{x^{2} + 1}\right)' = \dfrac{2x}{2\sqrt{x^{2} + 1}} = \dfrac{x}{\sqrt{x^{2} + 1}}$.
- $\dfrac{e^{x^{2}}}{2x}$ a pour dérivée $e^{x^{2}} - \dfrac{e^{x^{2}}}{2x^{2}}$, pas $e^{x^{2}}$ : on ne peut ajuster qu'un facteur **constant**.
- $\left(\dfrac{(2x + 1)^{3}}{6}\right)' = \dfrac{3 \times 2(2x + 1)^{2}}{6} = (2x + 1)^{2}$.

::: resultat
Justes : $\ln(x - 2)$ sur $]2\,;+\infty[$, $\sqrt{x^{2} + 1}$ et $\dfrac{(2x + 1)^{3}}{6}$.
:::

::: attention Erreur fréquente
Diviser par un facteur qui dépend de $x$ (ici $2x$) : la méthode d'ajustement ne marche qu'avec une constante.
:::""",
    },

    # ================================================================ quiz 3 : produit, lecture graphique, applications
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Position et vitesse",
        "partie": "Lecture graphique et applications",
        "enonce": r"Un mobile a pour vitesse $v(t) = 2t + 3$ (en m/s). Sa position $x(t)$ (en m) est une primitive de $v$, avec $x(0) = 0$. Alors $x(t)$ est égal à :",
        "choix": [r"$t^{2} + 3t$", r"$2$", r"$t^{2} + 3t + 5$", r"$2t^{2} + 3t$"],
        "bonne": 0,
        "explication": r"""Les primitives de $v$ sont $x(t) = t^{2} + 3t + C$. La condition $x(0) = 0$ donne $C = 0$.

::: resultat
$x(t) = t^{2} + 3t$
:::

::: attention Erreur fréquente
Répondre $2$ : c'est la **dérivée** de la vitesse, c'est-à-dire l'accélération.
:::""",
    },
    {
        "id": "c2",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Signe de f, variations de F",
        "partie": "Lecture graphique et applications",
        "enonce": r"La figure représente une fonction $f$. Sur quel intervalle toute primitive $F$ de $f$ est-elle **décroissante** ?",
        "figure": "c2_enonce",
        "choix": [r"$[0\,;2]$", r"$]-\infty\,;1]$", r"$[2\,;+\infty[$", r"$\mathbb{R}$"],
        "bonne": 0,
        "explication": r"""$F' = f$ : $F$ est décroissante là où $f$ est **négative**, c'est-à-dire là où la courbe de $f$ est **sous** l'axe des abscisses.

Sur la figure, $f(x) \le 0$ entre $0$ et $2$ (en fait $f(x) = x^{2} - 2x = x(x - 2)$).

::: resultat
$F$ est décroissante sur $[0\,;2]$, croissante sur $]-\infty\,;0]$ et sur $[2\,;+\infty[$.
:::

::: attention Erreur fréquente
Lire où $f$ **décroît** ($]-\infty\,;1]$) : les variations de $F$ dépendent du **signe** de $f$, pas de ses variations.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Intégration par parties",
        "partie": "Primitive d'un produit",
        "enonce": r"Remettre dans l'ordre le calcul d'une primitive de $f(x) = x\cos x$ sur $\mathbb{R}$ par intégration par parties.",
        "etapes": [
            r"On pose $u(x) = x$ et $v'(x) = \cos x$.",
            r"Alors $u'(x) = 1$ et $v(x) = \sin x$.",
            r"Une primitive de $u'v = \sin x$ est $G(x) = -\cos x$.",
            r"$F = uv - G$ : $F(x) = x\sin x + \cos x$.",
        ],
        "explication": r"""On choisit pour $u$ le facteur que la dérivation simplifie ($x$) et pour $v'$ celui dont on connaît une primitive ($\cos x$), puis $F = uv - G$ avec $G$ primitive de $u'v$.

Contrôle : $F'(x) = \sin x + x\cos x - \sin x = x\cos x$.

::: resultat
Une primitive de $x\cos x$ est $x\sin x + \cos x$.
:::

::: attention Erreur fréquente
Écrire $F = uv + G$ : avec $G(x) = -\cos x$, on obtiendrait $x\sin x - \cos x$, dont la dérivée n'est pas $x\cos x$.
:::""",
    },
    {
        "id": "c4",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Identification",
        "partie": "Primitive d'un produit",
        "enonce": r"On cherche une primitive de $f(x) = (2x + 1)e^{x}$ de la forme $F(x) = (ax + b)e^{x}$. Donner la valeur de $b$.",
        "nature": "nombre",
        "reponses": ["-1"],
        "placeholder": "un nombre",
        "acceptees": ["-1", "1-2"],
        "refusees": ["1", "2", "0", "3"],
        "explication": r"""On dérive la forme cherchée : $F'(x) = ae^{x} + (ax + b)e^{x} = (ax + a + b)e^{x}$.

On identifie avec $(2x + 1)e^{x}$ : $a = 2$ et $a + b = 1$, donc $b = -1$.

Contrôle : $\big((2x - 1)e^{x}\big)' = 2e^{x} + (2x - 1)e^{x} = (2x + 1)e^{x}$.

::: resultat
$b = -1$ : $F(x) = (2x - 1)e^{x}$.
:::

::: attention Erreur fréquente
Identifier directement $b = 1$ en oubliant le terme $ae^{x}$ qui vient de la dérivée du produit.
:::""",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Vrai ou faux du bac",
        "partie": "Lecture graphique et applications",
        "enonce": r"Cocher les affirmations **vraies**.",
        "choix": [
            r"Toute fonction continue sur un intervalle admet une infinité de primitives sur cet intervalle.",
            r"Deux primitives d'une même fonction sur un intervalle sont égales.",
            r"Si $f$ est positive sur $I$, toute primitive de $f$ est croissante sur $I$.",
            r"Les solutions de l'équation différentielle $y' = 3x^{2}$ sont les fonctions $x \mapsto x^{3} + C$, $C \in \mathbb{R}$.",
            r"Une primitive de $f \times g$ est $F \times G$.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""- Une fonction continue a des primitives, qui diffèrent d'une **constante** : il y en a une infinité.
- Deux primitives diffèrent d'une constante ; elles ne sont égales que si elles coïncident en un point.
- $F' = f \ge 0$ : $F$ est croissante.
- Les solutions de $y' = f$ sont exactement les primitives de $f$.
- Contre-exemple : $f = g = 1$, $F = G = x$ ; $F \times G = x^{2}$ a pour dérivée $2x \neq 1$.

::: resultat
Vraies : une infinité de primitives ; $f \ge 0 \Rightarrow F$ croissante ; $y' = 3x^{2} \iff y = x^{3} + C$.
:::

::: attention Erreur fréquente
Inventer une règle du produit pour les primitives : il n'y en a pas, on passe par une forme composée, l'identification ou l'intégration par parties.
:::""",
    },
]

# Quiz 4 « Épreuve de synthèse » (consigne du 2026-12-02) : fichier exercice.py, dans le même dossier
import importlib.util as _ilu
from pathlib import Path as _Path
_spec = _ilu.spec_from_file_location("exercice88", _Path(__file__).with_name("exercice.py"))
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Primitives et primitives usuelles",
        "intro": "Vérifier une primitive, fixer la constante, utiliser le tableau et la linéarité.",
        "duree": 6,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Formes composées",
        "intro": "Reconnaître u'uⁿ, u'/u, u'/u², u'/√u, u'eᵘ et ajuster la constante.",
        "duree": 7,
        "parties": _P[2:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Produits, lecture graphique et applications",
        "intro": "Intégration par parties, identification, signe de f et variations de F, vitesse et position.",
        "duree": 7,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
