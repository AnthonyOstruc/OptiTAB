# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Structures algébriques usuelles » (MPSI, 465).
Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
La loi x ⋆ y = x + y + xy sur G = ]−1 ; +∞[ : factorisation 1 + x ⋆ y = (1 + x)(1 + y), neutre, équation
x ⋆ x = 8, structure de groupe, isomorphisme φ : x ↦ 1 + x sur (ℝ₊*, ×), puissances, sous-groupes, et l'anneau
(ℝ, ⊤, ⋆) image de (ℝ, +, ×) par t ↦ t − 1.
Données différentes du cours et des exercices. Tous les calculs sont refaits par verif_quiz.py.
"""
PARTIES = [
    "Lois de composition interne",
    "Groupes",
    "Sous-groupes",
    "Morphismes de groupes",
    "Anneaux et corps",
]
_I, _II, _III, _IV, _V = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la loi x + y + xy",
    "intro": "Une épreuve en 8 questions : une loi interne, son neutre, une équation, la structure de groupe, un isomorphisme, des puissances, des sous-groupes et un anneau obtenu par transport.",
    "duree": 25,
    "parties": [_I, _II, _III, _IV, _V],
    "contexte": r"""On note $G = \left]-1\,;+\infty\right[$ et, pour $x$, $y$ dans $G$, on pose $x \star y = x + y + xy$. On note aussi $\varphi : G \to \mathbb{R}_+^*$ l'application $x \mapsto 1 + x$.
Le but de l'épreuve est d'étudier $(G, \star)$ et de le relier au groupe $\left(\mathbb{R}_+^*, \times\right)$.""",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Une factorisation",
            "partie": _I,
            "enonce": r"Pour $x$, $y$ dans $G$, à quoi est égal $1 + x \star y$ ?",
            "choix": [r"$(1 + x)(1 + y)$", r"$(1 + x) + (1 + y)$", r"$1 + xy$", r"$(1 - x)(1 - y)$"],
            "bonne": 0,
            "explication": r"""1. **Développer** : $(1 + x)(1 + y) = 1 + x + y + xy = 1 + x \star y$ (figure).
2. **Conséquence : la loi est interne** : si $x$, $y \in G$, alors $1 + x \gt 0$ et $1 + y \gt 0$, donc $1 + x \star y \gt 0$, c'est-à-dire $x \star y \gt -1$ : $x \star y \in G$.
3. **Traduction** : avec $\varphi(x) = 1 + x$, l'égalité s'écrit $\varphi(x \star y) = \varphi(x)\,\varphi(y)$ : $\varphi$ transforme la loi $\star$ en multiplication.

::: resultat
$1 + x \star y = (1 + x)(1 + y)$ ; en particulier, $\star$ est une loi interne sur $G$.
:::

::: attention Erreur fréquente
Oublier de vérifier que le résultat reste dans $G$ : sur $\mathbb{R}$ tout entier, $x \star y$ peut sortir de $G$, par exemple $(-2) \star 0 = -2$ ; c'est la factorisation qui garantit $x \star y \gt -1$ sur $G$.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Élément neutre",
            "partie": _I,
            "enonce": r"$0$ est élément neutre pour la loi $\star$ sur $G$.",
            "reponse": True,
            "explication": r"""1. **La définition** : il faut $0 \in G$ et $x \star 0 = 0 \star x = x$ pour tout $x \in G$.
2. **Le calcul** : $x \star 0 = x + 0 + x \times 0 = x$, et $0 \star x = x$ de même ; enfin $0 \gt -1$, donc $0 \in G$.
3. **Lecture par $\varphi$** : $\varphi(0) = 1$, le neutre de $\left(\mathbb{R}_+^*, \times\right)$ : le neutre de $\star$ correspond au neutre de la multiplication (figure).

::: resultat
Vrai : $0$ est l'élément neutre de $\star$.
:::

::: attention Erreur fréquente
Répondre $1$ par réflexe « multiplicatif » : $x \star 1 = 2x + 1$, qui ne vaut $x$ que pour $x = -1$ ; le neutre se trouve en résolvant $x \star e = x$ pour tout $x$.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Résoudre une équation",
            "partie": _II,
            "enonce": r"Quel est l'unique élément $x$ de $G$ tel que $x \star x = 8$ ?",
            "nature": "nombre",
            "reponses": ["2"],
            "acceptees": ["2"],
            "refusees": ["-4", "4", "8", "3"],
            "tolerance": 0,
            "placeholder": "x",
            "explication": r"""1. **Factoriser** : $x \star x = 8$ équivaut à $1 + x \star x = 9$, c'est-à-dire $(1 + x)^2 = 9$.
2. **Résoudre dans $G$** : $1 + x = 3$ ou $1 + x = -3$ ; comme $x \in G$, $1 + x \gt 0$, donc $1 + x = 3$ et $x = 2$ (figure).
3. **Vérifier** : $2 \star 2 = 2 + 2 + 2 \times 2 = 8$.

::: resultat
$x = 2$.
:::

::: attention Erreur fréquente
Garder aussi $x = -4$ : c'est une solution de $(1 + x)^2 = 9$ dans $\mathbb{R}$, mais $-4 \notin G$ ; l'équation est posée dans $G$.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Montrer que (G, ⋆) est un groupe",
            "partie": _II,
            "enonce": r"Remettre dans l'ordre les étapes de la preuve : $(G, \star)$ est un groupe.",
            "etapes": [
                r"Interne : $1 + x \star y = (1 + x)(1 + y) \gt 0$, donc $x \star y \in G.$",
                r"Associative : $1 + (x \star y) \star z = (1 + x)(1 + y)(1 + z) = 1 + x \star (y \star z).$",
                r"Neutre : $x \star 0 = 0 \star x = x$ pour tout $x \in G.$",
                r"Inverse : $y = \dfrac{1}{1 + x} - 1$ est dans $G$ et vérifie $x \star y = y \star x = 0.$",
            ],
            "explication": r"""1. **L'ordre de la méthode** : on vérifie que la loi est interne, puis associative, puis on trouve le neutre ; l'inverse ne se cherche qu'une fois le neutre connu.
2. **Le ressort** : toutes les vérifications passent par $1 + x \star y = (1 + x)(1 + y)$, qui ramène les calculs à la multiplication des réels strictement positifs (figure).
3. **L'inverse** : $x \star y = 0 \iff (1 + x)(1 + y) = 1 \iff 1 + y = \dfrac{1}{1 + x}$, qui est bien strictement positif : $y \in G$.

::: resultat
Interne, associative, de neutre $0$, et $x$ a pour inverse $\dfrac{1}{1 + x} - 1 = -\dfrac{x}{1 + x}$ : $(G, \star)$ est un groupe, commutatif.
:::

::: attention Erreur fréquente
Chercher l'inverse avant le neutre, ou oublier de vérifier qu'il est dans $G$ : c'est $\dfrac{1}{1 + x} \gt 0$ qui garantit $y \gt -1$.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "associer",
            "niveau": "Entraînement",
            "theme": "L'isomorphisme φ",
            "partie": _IV,
            "enonce": r"On admet que $\varphi : (G, \star) \to \left(\mathbb{R}_+^*, \times\right)$, $x \mapsto 1 + x$, est un isomorphisme de groupes. Associer chaque objet à sa valeur.",
            "gauche": [
                r"$\varphi(0)$",
                r"$\varphi(x \star y)$",
                r"$\varphi^{-1}(t)$, pour $t \gt 0$",
                r"$\operatorname{Ker} \varphi$",
            ],
            "droite": [
                r"$1$",
                r"$\varphi(x)\,\varphi(y)$",
                r"$t - 1$",
                r"$\{0\}$",
            ],
            "explication": r"""1. **Neutre et loi** : un morphisme envoie le neutre sur le neutre, $\varphi(0) = 1$ ; et $\varphi(x \star y) = 1 + x \star y = (1 + x)(1 + y) = \varphi(x)\,\varphi(y)$.
2. **La réciproque** : $t = 1 + x \iff x = t - 1$, et $t - 1 \gt -1$ pour $t \gt 0$ : $\varphi^{-1}(t) = t - 1$ (figure).
3. **Le noyau** : $\varphi(x) = 1 \iff x = 0$ : $\operatorname{Ker} \varphi = \{0\}$, ce qui confirme l'injectivité.

::: resultat
$\varphi(0) \to 1$ ; $\varphi(x \star y) \to \varphi(x)\,\varphi(y)$ ; $\varphi^{-1}(t) \to t - 1$ ; $\operatorname{Ker} \varphi \to \{0\}$.
:::

::: attention Erreur fréquente
Écrire $\operatorname{Ker} \varphi = \{-1\}$ en résolvant $\varphi(x) = 0$ : le neutre de $\left(\mathbb{R}_+^*, \times\right)$ est $1$, et d'ailleurs $-1 \notin G$.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Puissances pour la loi ⋆",
            "partie": _II,
            "enonce": r"Pour $x \in G$ et $n \in \mathbb{N}^*$, on note $x^{\star n} = x \star x \star \dots \star x$ ($n$ termes). Que vaut $1^{\star 5}$ ?",
            "nature": "nombre",
            "reponses": ["31"],
            "acceptees": ["31"],
            "refusees": ["5", "32", "1", "16", "15"],
            "tolerance": 0,
            "placeholder": "valeur",
            "explication": r"""1. **Transporter par $\varphi$** : $\varphi$ est un morphisme, donc $\varphi\left(x^{\star n}\right) = \varphi(x)^n$, c'est-à-dire $1 + x^{\star n} = (1 + x)^n$.
2. **Appliquer** : $1 + 1^{\star 5} = 2^5 = 32$, donc $1^{\star 5} = 31$.
3. **Contrôler pas à pas** : $1 \star 1 = 3$, $3 \star 1 = 7$, $7 \star 1 = 15$, $15 \star 1 = 31$ (figure).

::: resultat
$1^{\star 5} = 2^5 - 1 = 31$.
:::

::: attention Erreur fréquente
Confondre avec la puissance usuelle, $1^5 = 1$, ou s'arrêter à l'image $\varphi(1)^5 = 32$ : il faut revenir dans $G$ en retranchant $1$.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Sous-groupes de (G, ⋆)",
            "partie": _III,
            "enonce": r"Cocher les parties $H$ qui sont des sous-groupes de $(G, \star)$.",
            "choix": [
                r"$H = \left]-1\,;0\right]$",
                r"$H = \{2^n - 1 \mid n \in \mathbb{Z}\}$",
                r"$H = \mathbb{N}$",
                r"$H = \mathbb{Q} \cap G$",
                r"$H = \left]-1\,;1\right[$",
            ],
            "bonnes": [1, 3],
            "explication": r"""1. **Transporter** : $\varphi$ est un isomorphisme, donc $H$ est un sous-groupe de $(G, \star)$ si et seulement si $\varphi(H)$ est un sous-groupe de $\left(\mathbb{R}_+^*, \times\right)$ (figure).
2. **Les sous-groupes** : $\varphi\left(\{2^n - 1 \mid n \in \mathbb{Z}\}\right) = \{2^n \mid n \in \mathbb{Z}\}$ et $\varphi(\mathbb{Q} \cap G) = \mathbb{Q}_+^*$ sont des sous-groupes de $\mathbb{R}_+^*$ (vrai pour les deux).
3. **Les défauts** : l'inverse de $-\frac{1}{2}$ pour $\star$ est $1$, hors de $\left]-1\,;0\right]$ ; l'inverse de $1$ est $-\frac{1}{2}$, hors de $\mathbb{N}$ ; $\frac{1}{2} \star \frac{1}{2} = \frac{5}{4}$ sort de $\left]-1\,;1\right[$ (faux pour les trois).

::: resultat
Justes : $\{2^n - 1 \mid n \in \mathbb{Z}\}$ ; $\mathbb{Q} \cap G$.
:::

::: attention Erreur fréquente
Retenir $\mathbb{N}$ parce qu'il contient le neutre $0$ et qu'il est stable par $\star$ : la condition sur les inverses manque, exactement comme pour $\mathbb{N}$ dans $(\mathbb{Z}, +)$.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Un anneau obtenu par transport",
            "partie": _V,
            "enonce": r"Sur $\mathbb{R}$ tout entier, on pose $x \top y = x + y + 1$ et $x \star y = x + y + xy$ (même formule que sur $G$). On admet que $(\mathbb{R}, \top, \star)$ est un anneau : c'est l'image de l'anneau $(\mathbb{R}, +, \times)$ par la bijection $t \mapsto t - 1$. Quels sont ses éléments inversibles ?",
            "choix": [
                r"Tous les réels sauf $-1$.",
                r"Tous les réels sauf $0$.",
                r"Les éléments de $G = \left]-1\,;+\infty\right[$ seulement.",
                r"Tous les réels.",
            ],
            "bonne": 0,
            "explication": r"""1. **Les neutres** : la bijection $t \mapsto t - 1$ envoie $0$ sur $-1$ et $1$ sur $0$ ; en effet $x \top (-1) = x$ et $x \star 0 = x$ : le « zéro » de l'anneau est $-1$, son « un » est $0$ (figure).
2. **Les inversibles** : $x \star y = 0 \iff (1 + x)(1 + y) = 1$ ; il existe une solution $y = \dfrac{1}{1 + x} - 1$ si et seulement si $x \ne -1$.
3. **Interprétation** : tous les éléments sauf le « zéro » $-1$ sont inversibles : comme $\mathbb{R}$, cet anneau est un corps ; $G$ n'en est que la partie qui correspond à $\mathbb{R}_+^*$.

::: resultat
Les inversibles sont tous les réels sauf $-1$ : $(\mathbb{R}, \top, \star)$ est un corps.
:::

::: attention Erreur fréquente
Exclure $0$ par réflexe : ici $0$ est le neutre de $\star$, c'est-à-dire l'élément « un », donc inversible ; c'est le neutre $-1$ de $\top$ qui joue le rôle de zéro.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
