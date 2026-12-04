# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Structures algébriques usuelles » (MPSI, notion 465).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (table de la loi 2x + y, puissances de 2 en échelle logarithmique, inverse pour la
loi x + y − 3, chaîne de calcul quand x² = e, permutations de {1, 2, 3} ; quatre droites de z⁴ ∈ ℝ, multiples
de 4 et de 6, f(n) = 2ⁿ, noyaux, n ↦ 2n ; conditions de sous-anneau, fonctions nulles en 0, conjugué dans
ℤ[√7], anneau intègre fini, développement de (a + b)²).
Vérifications : verif_quiz.py (calcul exact par sympy, tables de lois, permutations, recherches exhaustives).
Parties = sections I à V du cours (cours_466.txt) ; quiz _P[0:2], _P[2:4], _P[4:5].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py) : 2x + y, x + y − 3,
{2ⁿ}, x² = e ⇒ commutatif, ab = ca, (ℝ*, ×) × (ℤ, +) ; z⁴ ∈ ℝ, 4ℤ ∩ 6ℤ, f(3) = 8, e^{4it}, z³, iⁿ, x²,
x³, ℤ ≅ 2ℤ ; ℤ[√3], a/3, f(0) = 0, ℤ[√7], intègre fini, x ↦ 3x ; épreuve : la loi x + y + xy.
Consigne du 04/12 : les choix sont mélangés à l'affichage, aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_465", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 465,
    "titre": "Structures algébriques usuelles",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : lois de composition, groupes
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Associativité et commutativité",
        "partie": _P[0],
        "enonce": r"Sur $\mathbb{R}$, on pose $x \star y = 2x + y$. Quelle affirmation est vraie ?",
        "choix": [
            r"La loi $\star$ n'est ni commutative, ni associative.",
            r"La loi $\star$ est commutative, mais pas associative.",
            r"La loi $\star$ est associative, mais pas commutative.",
            r"La loi $\star$ est associative et commutative.",
        ],
        "bonne": 0,
        "explication": r"""1. **Commutativité** : un contre-exemple suffit : $1 \star 0 = 2$ alors que $0 \star 1 = 1$ ; la table de la loi n'est pas symétrique (figure).
2. **Associativité, en général** : $(x \star y) \star z = 2(2x + y) + z = 4x + 2y + z$, alors que $x \star (y \star z) = 2x + (2y + z) = 2x + 2y + z$ ; ces expressions diffèrent dès que $x \ne 0$.
3. **Un contre-exemple chiffré** : $(1 \star 0) \star 0 = 2 \star 0 = 4$, mais $1 \star (0 \star 0) = 1 \star 0 = 2$ : la loi n'est pas associative.

::: resultat
$\star$ n'est ni commutative ($1 \star 0 \ne 0 \star 1$), ni associative ($(1 \star 0) \star 0 \ne 1 \star (0 \star 0)$).
:::

::: attention Erreur fréquente
Conclure à l'associativité sur un exemple favorable, comme $(0 \star 0) \star 0 = 0 \star (0 \star 0)$ : une égalité vraie pour quelques valeurs ne prouve rien ; pour nier, en revanche, un seul contre-exemple suffit.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Un groupe multiplicatif",
        "partie": _P[1],
        "enonce": r"L'ensemble $\{2^n \mid n \in \mathbb{Z}\}$, muni de la multiplication, est un groupe.",
        "reponse": True,
        "explication": r"""1. **Loi interne et associative** : $2^m \times 2^n = 2^{m+n}$, avec $m + n \in \mathbb{Z}$ : le produit reste dans l'ensemble ; la multiplication des réels est associative.
2. **Neutre** : $1 = 2^0$ appartient à l'ensemble.
3. **Inverses** : l'inverse de $2^n$ est $2^{-n}$, qui appartient à l'ensemble, car $-n \in \mathbb{Z}$ (figure).

::: resultat
Vrai : c'est un groupe (et même un sous-groupe de $\left(\mathbb{R}_+^*, \times\right)$).
:::

::: attention Erreur fréquente
Oublier les exposants négatifs : $\{2^n \mid n \in \mathbb{N}\}$ n'est **pas** un groupe, car l'inverse $\frac{1}{2}$ de $2$ n'y est pas.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Neutre et inverse pour une loi",
        "partie": _P[0],
        "enonce": r"Sur $\mathbb{Z}$, la loi $x \star y = x + y - 3$ est associative et commutative. Quel est l'inverse de $10$ pour la loi $\star$ ?",
        "nature": "nombre",
        "reponses": ["-4"],
        "acceptees": ["-4"],
        "refusees": ["4", "-10", "-7", "3"],
        "tolerance": 0,
        "placeholder": "inverse",
        "explication": r"""1. **Le neutre d'abord** : $x \star e = x$ s'écrit $x + e - 3 = x$, donc $e = 3$ ; et $3 \star x = x$ aussi, la loi étant commutative.
2. **L'inverse** : on cherche $y$ tel que $10 \star y = 3$, c'est-à-dire $10 + y - 3 = 3$, d'où $y = -4$ ; et $y \star 10 = 3$ par commutativité.
3. **Lecture** : $x \star y = 3 \iff x + y = 6$ : l'inverse de $x$ est $6 - x$, le symétrique de $x$ par rapport à $3$ (figure).

::: resultat
L'inverse de $10$ pour $\star$ est $-4$ : $10 \star (-4) = 10 - 4 - 3 = 3$, le neutre.
:::

::: attention Erreur fréquente
Chercher $y$ tel que $10 \star y = 0$ : l'inverse ramène au **neutre de la loi**, ici $3$, et non au neutre de l'addition ; $0$ ne joue aucun rôle particulier pour $\star$.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Un groupe où tout carré vaut e",
        "partie": _P[1],
        "enonce": r"Soit $(G, \cdot)$ un groupe de neutre $e$ tel que $x^2 = e$ pour tout $x \in G$. Remettre dans l'ordre les étapes de la preuve : $G$ est commutatif.",
        "etapes": [
            r"Soient $x$ et $y$ dans $G$ : par hypothèse, $(xy)^2 = e$, c'est-à-dire $xyxy = e.$",
            r"En multipliant à gauche par $x$ : $x^2\,yxy = x$, donc $yxy = x.$",
            r"Puis, en multipliant à droite par $y$ : $yxy^2 = xy$, donc $yx = xy.$",
            r"Comme $x$ et $y$ sont quelconques, $G$ est commutatif.",
        ],
        "explication": r"""1. **Appliquer l'hypothèse à un produit** : elle vaut pour tout élément, donc aussi pour $xy$ : $xyxy = e$ (figure).
2. **Faire disparaître les facteurs extrêmes** : multiplier à gauche par $x$, avec $x^2 = e$, supprime le premier $x$ ; multiplier ensuite à droite par $y$, avec $y^2 = e$, supprime le dernier $y$.
3. **Conclure** : il reste $yx = xy$ pour tous $x$, $y$ : c'est la commutativité. Autre lecture : $x^2 = e$ signifie $x^{-1} = x$, d'où $xy = (xy)^{-1} = y^{-1}x^{-1} = yx$.

::: resultat
$xyxy = e$, puis $yxy = x$, puis $yx = xy$ : $G$ est commutatif.
:::

::: attention Erreur fréquente
Multiplier « d'un côté ou de l'autre » sans y prendre garde : tant que la commutativité n'est pas démontrée, multiplier à gauche et multiplier à droite donnent des résultats différents ; il faut suivre exactement le côté.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Calculer dans un groupe",
        "partie": _P[1],
        "enonce": r"Dans cette question, $(G, \cdot)$ désigne un groupe et $a$, $b$, $c$ des éléments de $G$. Cocher les affirmations vraies.",
        "choix": [
            r"Si $ab = ca$, alors $b = c$.",
            r"L'équation $xa = b$, d'inconnue $x \in G$, a pour unique solution $x = ba^{-1}$.",
            r"$(ab)^2 = a^2b^2$.",
            r"Le groupe des permutations de $\{1, 2, 3\}$ n'est pas commutatif.",
            r"Le neutre du groupe produit $(\mathbb{R}^*, \times) \times (\mathbb{Z}, +)$ est $(1, 0)$.",
        ],
        "bonnes": [1, 3, 4],
        "explication": r"""1. **Simplifier du bon côté** : de $xa = b$ on tire $x = ba^{-1}$ en multipliant **à droite** par $a^{-1}$, et cette valeur convient (vrai). Mais $ab = ca$ ne permet pas de simplifier par $a$, qui n'est pas du même côté : avec les permutations $\sigma$ (qui échange $1$ et $2$) et $\tau$ (qui échange $2$ et $3$), $a = \sigma$, $b = \tau$ et $c = \sigma\tau\sigma$, on a $ca = \sigma\tau\sigma^2 = \sigma\tau = ab$, mais $c \ne b$ (faux).
2. **Non-commutativité** : $\sigma\tau(1) = 2$ et $\tau\sigma(1) = 3$, donc $\sigma\tau \ne \tau\sigma$ : $S_3$ n'est pas commutatif (vrai, figure). Pour la même raison, $(ab)^2 = abab$ diffère en général de $a^2b^2 = aabb$ : $(\sigma\tau)^2 \ne \mathrm{Id} = \sigma^2\tau^2$ (faux).
3. **Groupe produit** : les neutres sont $1$ pour $\times$ et $0$ pour $+$, donc le neutre du produit est $(1, 0)$ (vrai).

::: resultat
Justes : $xa = b$ a pour unique solution $ba^{-1}$ ; le groupe des permutations de $\{1, 2, 3\}$ n'est pas commutatif ; le neutre de $(\mathbb{R}^*, \times) \times (\mathbb{Z}, +)$ est $(1, 0)$.
:::

::: attention Erreur fréquente
Simplifier $ab = ca$ en $b = c$ « comme avec des nombres » : on ne simplifie que du **même côté** ($ab = ac$ ou $ba = ca$) ; dans un groupe non commutatif, l'ordre des facteurs compte.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : sous-groupes, morphismes
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Reconnaître un sous-groupe",
        "partie": _P[2],
        "enonce": r"Lequel de ces ensembles est un sous-groupe de $(\mathbb{C}^*, \times)$ ?",
        "choix": [
            r"$\{z \in \mathbb{C}^* \mid z^4 \in \mathbb{R}\}$",
            r"$\{z \in \mathbb{C}^* \mid |z| = 2\}$",
            r"$\{z \in \mathbb{C}^* \mid \mathrm{Re}(z) \gt 0\}$",
            r"$\{z \in \mathbb{C}^* \mid |z| \le 1\}$",
        ],
        "bonne": 0,
        "explication": r"""1. **La caractérisation** : $H$ est un sous-groupe de $\mathbb{C}^*$ si $1 \in H$ et si $zw^{-1} \in H$ pour tous $z$, $w$ de $H$.
2. **Le bon candidat** : $1^4 = 1 \in \mathbb{R}$ ; si $z^4$ et $w^4$ sont réels (et non nuls), $\left(zw^{-1}\right)^4 = \dfrac{z^4}{w^4} \in \mathbb{R}$ : c'est un sous-groupe, formé des complexes non nuls d'argument multiple de $\frac{\pi}{4}$ (figure).
3. **Les autres** : $1$ n'est pas de module $2$ ; $\mathrm{Re}(1 + \mathrm{i}) \gt 0$, mais $(1 + \mathrm{i})^2 = 2\mathrm{i}$ a une partie réelle nulle ; $\frac{1}{2}$ est de module au plus $1$, mais pas son inverse $2$.

::: resultat
$\{z \in \mathbb{C}^* \mid z^4 \in \mathbb{R}\}$ est un sous-groupe de $(\mathbb{C}^*, \times)$.
:::

::: attention Erreur fréquente
Se contenter de la stabilité par produit : $\{z \mid |z| \le 1\}$ contient $1$ et est stable par produit, mais les inverses en sortent ; les trois conditions sont nécessaires.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Intersection de sous-groupes",
        "partie": _P[2],
        "enonce": r"$4\mathbb{Z} \cap 6\mathbb{Z} = 12\mathbb{Z}$.",
        "reponse": True,
        "explication": r"""1. **Structure** : l'intersection de deux sous-groupes de $(\mathbb{Z}, +)$ est un sous-groupe de $\mathbb{Z}$.
2. **Les éléments** : un entier est dans $4\mathbb{Z} \cap 6\mathbb{Z}$ s'il est multiple de $4$ et de $6$, c'est-à-dire multiple de leur PPCM $12$ (figure).
3. **Les deux inclusions** : $12k = 4 \times 3k = 6 \times 2k$ donne $12\mathbb{Z} \subset 4\mathbb{Z} \cap 6\mathbb{Z}$ ; un multiple commun de $4$ et de $6$ est un multiple de $4 \vee 6 = 12$, d'où l'autre inclusion.

::: resultat
Vrai : $4\mathbb{Z} \cap 6\mathbb{Z} = 12\mathbb{Z}$, un sous-groupe de $\mathbb{Z}$.
:::

::: attention Erreur fréquente
Répondre $24\mathbb{Z}$ en multipliant $4$ par $6$ : on prend le **PPCM**, $12$, et non le produit ; $12$ est déjà multiple de $4$ et de $6$.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Un morphisme déterminé par une valeur",
        "partie": _P[3],
        "enonce": r"Soit $f$ un morphisme de groupes de $(\mathbb{Z}, +)$ dans $(\mathbb{R}^*, \times)$ tel que $f(3) = 8$. Que vaut $f(5)$ ?",
        "nature": "nombre",
        "reponses": ["32"],
        "acceptees": ["32"],
        "refusees": ["40", "13", "8", "16", "24"],
        "tolerance": 0,
        "placeholder": "f(5)",
        "explication": r"""1. **Multiples et puissances** : un morphisme transforme les multiples en puissances : $f(n) = f(n \times 1) = f(1)^n$ pour tout $n \in \mathbb{Z}$.
2. **Trouver $f(1)$** : $f(3) = f(1)^3 = 8$ ; la fonction cube est injective sur $\mathbb{R}$, donc $f(1) = 2$.
3. **Calculer** : $f(5) = 2^5 = 32$ ; plus généralement, $f(n) = 2^n$ pour tout $n \in \mathbb{Z}$ (figure).

::: resultat
$f(5) = 32$.
:::

::: attention Erreur fréquente
Appliquer la proportionnalité, $f(5) = \frac{5}{3} \times 8$, ou ajouter des valeurs : $f$ transforme l'**addition** de $\mathbb{Z}$ en **multiplication** de $\mathbb{R}^*$, $f(3 + 2) = f(3)\,f(2)$.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Noyaux de morphismes",
        "partie": _P[3],
        "enonce": r"Associer chaque morphisme de groupes à son noyau.",
        "gauche": [
            r"$t \mapsto \mathrm{e}^{4\mathrm{i}t}$, de $(\mathbb{R}, +)$ dans $(\mathbb{U}, \times)$",
            r"$z \mapsto z^3$, de $(\mathbb{C}^*, \times)$ dans $(\mathbb{C}^*, \times)$",
            r"$n \mapsto \mathrm{i}^n$, de $(\mathbb{Z}, +)$ dans $(\mathbb{C}^*, \times)$",
            r"$x \mapsto x^2$, de $(\mathbb{R}^*, \times)$ dans $(\mathbb{R}^*, \times)$",
        ],
        "droite": [
            r"$\dfrac{\pi}{2}\mathbb{Z}$",
            r"$\mathbb{U}_3$",
            r"$4\mathbb{Z}$",
            r"$\{-1, 1\}$",
        ],
        "explication": r"""1. **Résoudre $f(x) = e'$** : le noyau est l'ensemble des antécédents du neutre d'arrivée, qui vaut $1$ dans les quatre cas (figure).
2. **Les calculs** : $\mathrm{e}^{4\mathrm{i}t} = 1 \iff 4t \in 2\pi\mathbb{Z} \iff t \in \frac{\pi}{2}\mathbb{Z}$ ; $z^3 = 1 \iff z \in \mathbb{U}_3$ ; $\mathrm{i}^n = 1 \iff n \in 4\mathbb{Z}$, car les puissances de $\mathrm{i}$ parcourent $1$, $\mathrm{i}$, $-1$, $-\mathrm{i}$ ; $x^2 = 1 \iff x = \pm 1$.
3. **Contrôle** : chaque noyau est bien un sous-groupe du groupe de départ ; aucun n'est réduit au neutre, donc aucun de ces morphismes n'est injectif.

::: resultat
$\mathrm{e}^{4\mathrm{i}t} \to \frac{\pi}{2}\mathbb{Z}$ ; $z^3 \to \mathbb{U}_3$ ; $\mathrm{i}^n \to 4\mathbb{Z}$ ; $x^2 \to \{-1, 1\}$.
:::

::: attention Erreur fréquente
Chercher les $x$ tels que $f(x) = 0$ : le noyau est l'ensemble des antécédents du **neutre** du groupe d'arrivée ; pour un groupe multiplicatif, c'est $1$, et $0$ n'appartient même pas au groupe.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Morphismes et isomorphismes",
        "partie": _P[3],
        "enonce": r"Cocher les affirmations vraies.",
        "choix": [
            r"$x \mapsto x^3$ est un morphisme du groupe $(\mathbb{R}, +)$ dans lui-même.",
            r"$x \mapsto 2x$ est un automorphisme du groupe $(\mathbb{R}, +)$.",
            r"Les groupes $(\mathbb{Z}, +)$ et $(2\mathbb{Z}, +)$ sont isomorphes.",
            r"Si $f : G \to G'$ est un morphisme de groupes et si $G$ est commutatif, alors $G'$ est commutatif.",
            r"Si $f$ est un morphisme de groupes et si $f(a) = f(b)$, alors $ab^{-1} \in \operatorname{Ker} f$.",
        ],
        "bonnes": [1, 2, 4],
        "explication": r"""1. **Tester la relation** : $(1 + 1)^3 = 8$, alors que $1^3 + 1^3 = 2$ (faux) ; $2(x + y) = 2x + 2y$, et $x \mapsto 2x$ est bijective, de réciproque $y \mapsto \frac{y}{2}$ (vrai).
2. **Un isomorphisme sur une partie stricte** : $n \mapsto 2n$ est un morphisme de $(\mathbb{Z}, +)$ dans $(2\mathbb{Z}, +)$, injectif (noyau $\{0\}$) et surjectif : les deux groupes sont isomorphes, bien que $2\mathbb{Z} \ne \mathbb{Z}$ (vrai, figure).
3. **Noyau et image** : $f(ab^{-1}) = f(a)\,f(b)^{-1} = e'$ (vrai) ; mais seule l'**image** de $f$ hérite de la commutativité : le morphisme constant $n \mapsto \mathrm{Id}$, de $(\mathbb{Z}, +)$ dans le groupe non commutatif $S_3$, est un contre-exemple (faux).

::: resultat
Justes : $x \mapsto 2x$ est un automorphisme de $(\mathbb{R}, +)$ ; $(\mathbb{Z}, +)$ et $(2\mathbb{Z}, +)$ sont isomorphes ; $f(a) = f(b)$ entraîne $ab^{-1} \in \operatorname{Ker} f$.
:::

::: attention Erreur fréquente
Croire qu'un groupe ne peut pas être isomorphe à l'une de ses parties strictes : c'est impossible pour un groupe **fini** (même nombre d'éléments), mais tout à fait possible pour un groupe infini comme $\mathbb{Z}$.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : anneaux et corps
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Reconnaître un sous-anneau",
        "partie": _P[4],
        "enonce": r"Lequel de ces ensembles est un sous-anneau de $\mathbb{R}$ ?",
        "choix": [
            r"$\{a + b\sqrt{3} \mid a, b \in \mathbb{Z}\}$",
            r"$\left\{\dfrac{a}{3} \mid a \in \mathbb{Z}\right\}$",
            r"$3\mathbb{Z}$",
            r"$\mathbb{R}_+$",
        ],
        "bonne": 0,
        "explication": r"""1. **Les conditions** : contenir $1$, être stable par différence et par produit.
2. **L'ensemble $\{a + b\sqrt{3}\}$** : $1 = 1 + 0\sqrt{3}$ ; $(a + b\sqrt{3}) - (c + d\sqrt{3}) = (a - c) + (b - d)\sqrt{3}$ et $(a + b\sqrt{3})(c + d\sqrt{3}) = (ac + 3bd) + (ad + bc)\sqrt{3}$ ont des coefficients entiers (figure).
3. **Les autres** : $\frac{1}{3} \times \frac{1}{3} = \frac{1}{9}$ ne s'écrit pas $\frac{a}{3}$ avec $a$ entier ; $3\mathbb{Z}$ ne contient pas $1$ ; $0 - 1 = -1 \notin \mathbb{R}_+$.

::: resultat
$\{a + b\sqrt{3} \mid a, b \in \mathbb{Z}\}$ est un sous-anneau de $\mathbb{R}$.
:::

::: attention Erreur fréquente
Oublier l'une des trois conditions : $\left\{\frac{a}{3} \mid a \in \mathbb{Z}\right\}$ contient $1$ et est stable par différence, mais pas par produit ; ce n'est qu'un sous-groupe de $(\mathbb{R}, +)$.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Un ensemble de fonctions",
        "partie": _P[4],
        "enonce": r"L'ensemble des fonctions $f : \mathbb{R} \to \mathbb{R}$ telles que $f(0) = 0$ est un sous-anneau de $\mathcal{F}(\mathbb{R}, \mathbb{R})$.",
        "reponse": False,
        "explication": r"""1. **Les stabilités** : si $f(0) = g(0) = 0$, alors $(f - g)(0) = 0$ et $(fg)(0) = 0$ : l'ensemble est stable par différence et par produit.
2. **Le neutre** : le neutre multiplicatif de $\mathcal{F}(\mathbb{R}, \mathbb{R})$ est la fonction constante égale à $1$, qui vaut $1 \ne 0$ en $0$ : elle n'appartient pas à l'ensemble (figure).
3. **Conclusion** : la condition « contenir $1$ » manque ; l'ensemble n'est qu'un sous-groupe de $(\mathcal{F}(\mathbb{R}, \mathbb{R}), +)$, stable par produit.

::: resultat
Faux : la fonction constante $1$ ne s'annule pas en $0$.
:::

::: attention Erreur fréquente
Ne vérifier que les stabilités, comme pour un sous-groupe : un sous-anneau doit en plus contenir le neutre $1$ **de l'anneau**, ici la fonction constante égale à $1$.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Inverse dans un anneau",
        "partie": _P[4],
        "enonce": r"Dans l'anneau $\mathbb{Z}[\sqrt{7}] = \{a + b\sqrt{7} \mid a, b \in \mathbb{Z}\}$, l'élément $8 + 3\sqrt{7}$ est inversible, d'inverse $a + b\sqrt{7}$ avec $a$ et $b$ entiers. Que vaut $b$ ?",
        "nature": "nombre",
        "reponses": ["-3"],
        "acceptees": ["-3"],
        "refusees": ["3", "8", "-8", "1"],
        "tolerance": 0,
        "placeholder": "b",
        "explication": r"""1. **Multiplier par le conjugué** : $(8 + 3\sqrt{7})(8 - 3\sqrt{7}) = 64 - 9 \times 7 = 64 - 63 = 1$ (figure).
2. **L'inverse** : donc $(8 + 3\sqrt{7})^{-1} = 8 - 3\sqrt{7}$, qui appartient bien à $\mathbb{Z}[\sqrt{7}]$ ; l'anneau étant commutatif, un seul produit suffit.
3. **Unicité de l'écriture** : $\sqrt{7}$ est irrationnel, donc $a + b\sqrt{7} = a' + b'\sqrt{7}$, avec des entiers, impose $a = a'$ et $b = b'$ : ici $a = 8$ et $b = -3$.

::: resultat
$b = -3$ : $(8 + 3\sqrt{7})^{-1} = 8 - 3\sqrt{7}$.
:::

::: attention Erreur fréquente
Écrire l'inverse $\frac{1}{8} + \frac{1}{3\sqrt{7}}$ : l'inverse d'une somme n'est pas la somme des inverses ; c'est le conjugué qui fait apparaître le produit entier $a^2 - 7b^2$.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Un anneau intègre fini",
        "partie": _P[4],
        "enonce": r"Soit $A$ un anneau intègre **fini**. Remettre dans l'ordre les étapes de la preuve : $A$ est un corps.",
        "etapes": [
            r"Soit $a \in A$ non nul ; on considère l'application $\varphi : x \mapsto ax$, de $A$ dans $A.$",
            r"Si $ax = ay$, alors $a(x - y) = 0$, donc $x = y$ car $A$ est intègre : $\varphi$ est injective.",
            r"$A$ est fini, donc l'injection $\varphi$ de $A$ dans $A$ est une bijection.",
            r"$1$ a un antécédent $b$ : $ab = ba = 1$ ($A$ est commutatif), donc $a$ est inversible et $A$ est un corps.",
        ],
        "explication": r"""1. **L'outil** : la multiplication par $a$, $\varphi : x \mapsto ax$ ; il s'agit de montrer que $1$ est dans son image.
2. **Injectivité, puis bijectivité** : l'intégrité donne l'injectivité ; pour un ensemble **fini**, une application injective de l'ensemble dans lui-même est bijective (figure).
3. **L'inverse** : $1 = \varphi(b) = ab$, et $ba = 1$ car un anneau intègre est commutatif : tout $a \ne 0$ est inversible.

::: resultat
Un anneau intègre fini est un corps.
:::

::: attention Erreur fréquente
Oublier l'hypothèse de finitude : $\mathbb{Z}$ est intègre et $x \mapsto 2x$ y est injective, mais pas surjective ($1$ n'a pas d'antécédent) ; $\mathbb{Z}$ n'est pas un corps.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Calculs et morphismes d'anneaux",
        "partie": _P[4],
        "enonce": r"Dans cette question, $A$ et $B$ désignent des anneaux. Cocher les affirmations vraies.",
        "choix": [
            r"Pour tous $a$, $b$ de $A$ : $(a + b)^2 = a^2 + 2ab + b^2$.",
            r"Si $f : A \to B$ est un morphisme d'anneaux et si $a$ est inversible dans $A$, alors $f(a)$ est inversible dans $B$.",
            r"Un sous-anneau d'un corps est un anneau intègre.",
            r"$x \mapsto 3x$ est un morphisme d'anneaux de $\mathbb{Z}$ dans $\mathbb{Z}$.",
            r"Si $a$ est inversible dans $A$ et si $ab = 0$, alors $b = 0$.",
        ],
        "bonnes": [1, 2, 4],
        "explication": r"""1. **Commutation** : $(a + b)^2 = a^2 + ab + ba + b^2$, qui vaut $a^2 + 2ab + b^2$ seulement si $ab = ba$ ; dans l'anneau non commutatif $\mathcal{M}_2(\mathbb{R})$, ce n'est pas toujours le cas (faux, figure).
2. **Inversibles** : $f(a)\,f\left(a^{-1}\right) = f\left(aa^{-1}\right) = f(1) = 1$, et de même dans l'autre ordre : $f(a)$ est inversible (vrai) ; si $ab = 0$, alors $b = a^{-1}(ab) = a^{-1} \times 0 = 0$ (vrai).
3. **Intégrité et morphismes** : un produit nul dans le sous-anneau est un produit nul dans le corps, qui est intègre, et le sous-anneau est commutatif et non nul comme lui (vrai) ; $x \mapsto 3x$ envoie $1$ sur $3 \ne 1$, et $3 \times (2 \times 2) = 12 \ne (3 \times 2)(3 \times 2) = 36$ (faux).

::: resultat
Justes : $f(a)$ est inversible si $a$ l'est ; un sous-anneau d'un corps est intègre ; $a$ inversible et $ab = 0$ entraînent $b = 0$.
:::

::: attention Erreur fréquente
Prendre un morphisme de groupes additifs pour un morphisme d'anneaux : $x \mapsto 3x$ respecte l'addition, mais ni le produit ni l'élément $1$.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Lois de composition et groupes",
        "intro": "Associativité, commutativité, neutre et inverses pour une loi ; groupes, calcul dans un groupe, permutations, groupe produit.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Sous-groupes et morphismes",
        "intro": "Reconnaître un sous-groupe, intersection de sous-groupes, morphismes, noyaux, isomorphismes.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Anneaux et corps",
        "intro": "Sous-anneaux, inversibles, anneaux intègres et corps, morphismes d'anneaux, calculs avec ou sans commutation.",
        "duree": 8,
        "parties": _P[4:5],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
