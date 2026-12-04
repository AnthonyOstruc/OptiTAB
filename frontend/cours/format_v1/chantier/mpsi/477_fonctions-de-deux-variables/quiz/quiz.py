# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Fonctions de deux variables » (MPSI, notion 477).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (ellipse ouverte et boule incluse, valeurs constantes sur les demi-droites issues de
l'origine, approximation affine, plans tangents, contre-exemples ; ligne de niveau, gradient et vecteur, tangente à
une ellipse, règle de la chaîne sur un graphe, droites où f est constante, lignes de niveau de x eʸ ; ellipses de
niveau autour d'un minimum, deux coupes d'un point critique, extremums sur un carré, nature de points critiques,
profil radial ; épreuve : coupes, gradient, plan tangent, points critiques, carré fermé, ligne de niveau).
Vérifications : verif_quiz.py (dérivées partielles, plans tangents, gradients et extremums recalculés avec sympy ;
natures des points critiques par développement exact et par sondage autour du point ; bords des carrés étudiés
côté par côté ; contre-exemples contrôlés).
Parties = sections I à IV du cours (cours_478.txt) ; quiz _P[0:2], _P[2:3], _P[3:4].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Consigne du 04/12 : les choix sont mélangés à l'affichage, aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_477", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 477,
    "titre": "Fonctions de deux variables",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : ouverts, continuité, dérivées partielles
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Parties ouvertes",
        "partie": _P[0],
        "enonce": r"Laquelle de ces parties de $\mathbb{R}^2$ est un ouvert ?",
        "choix": [
            r"$\{(x, y) \mid x^2 + 4y^2 \lt 4\}$",
            r"$\{(x, y) \mid 0 \lt x \le 1\}$",
            r"$\{(x, y) \mid y = 2x + 1\}$",
            r"$\{(x, y) \mid x^2 + y^2 \le 1\} \setminus \{(0, 0)\}$",
        ],
        "bonne": 0,
        "explication": r"""1. **Une inégalité stricte** : $\{x^2 + 4y^2 \lt 4\} = \{g \gt 0\}$ avec $g(x, y) = 4 - x^2 - 4y^2$, continue car polynomiale : c'est un ouvert ; autour de chaque point de l'intérieur de l'ellipse tient une boule ouverte (figure).
2. **La bande** : elle contient $(1, 0)$, mais toute boule $B\big((1, 0), r\big)$ contient le point $\left(1 + \dfrac{r}{2}, 0\right)$, d'abscisse strictement supérieure à $1$ : elle n'est pas ouverte.
3. **La droite et le disque privé de l'origine** : une boule centrée sur la droite en déborde ; le disque fermé privé de $(0, 0)$ contient toujours $(1, 0)$, et le même argument que pour la bande s'applique.

::: resultat
Seule $\{(x, y) \mid x^2 + 4y^2 \lt 4\}$ est un ouvert.
:::

::: attention Erreur fréquente
Croire qu'enlever un point rend une partie ouverte : ce sont les points du bord, ici ceux du cercle $x^2 + y^2 = 1$, qui empêchent le disque fermé d'être ouvert, et ils y sont toujours.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Continuité en un point",
        "partie": _P[0],
        "enonce": r"La fonction $f$ définie par $f(x, y) = \dfrac{x^2 + 2y^2}{x^2 + y^2}$ si $(x, y) \ne (0, 0)$, et $f(0, 0) = 1$, est continue en $(0, 0)$.",
        "reponse": False,
        "explication": r"""1. **Le long de l'axe des abscisses** : $f(t, 0) = 1$ pour $t \ne 0$, qui tend vers $1 = f(0, 0)$ : ce chemin ne contredit rien.
2. **Le long de l'axe des ordonnées** : $f(0, t) = \dfrac{2t^2}{t^2} = 2$ pour $t \ne 0$ ; quand $t \to 0$, $(0, t) \to (0, 0)$ mais $f(0, t)$ ne tend pas vers $f(0, 0) = 1$.
3. **En polaires** : $f(r\cos\theta, r\sin\theta) = 1 + \sin^2\theta$ ; $f$ est constante sur chaque demi-droite issue de l'origine, avec une valeur comprise entre $1$ et $2$ qui dépend de la direction (figure).

::: resultat
Faux : $f(0, t) = 2$ pour tout $t \ne 0$, qui ne tend pas vers $f(0, 0) = 1$.
:::

::: attention Erreur fréquente
Conclure à la continuité parce que la limite le long d'un axe est la bonne : il faut la même limite par tous les chemins, et un seul chemin qui donne une autre limite suffit à nier la continuité.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Développement limité à l'ordre 1",
        "partie": _P[1],
        "enonce": r"À l'aide du développement limité à l'ordre $1$ de $f(x, y) = \sqrt{x^2 + y^2}$ au point $(3, 4)$, donner une valeur approchée de $\sqrt{3{,}02^2 + 3{,}97^2}$.",
        "nature": "nombre",
        "reponses": ["4,988"],
        "acceptees": ["4,988", "4.988"],
        "refusees": ["5,036", "4,998", "5"],
        "placeholder": "nombre décimal",
        "explication": r"""1. **Les valeurs en $(3, 4)$** : $f(3, 4) = 5$ ; $\dfrac{\partial f}{\partial x} = \dfrac{x}{\sqrt{x^2 + y^2}}$ et $\dfrac{\partial f}{\partial y} = \dfrac{y}{\sqrt{x^2 + y^2}}$ valent $\dfrac{3}{5}$ et $\dfrac{4}{5}$ ; $f$ est de classe $\mathcal{C}^1$ hors de l'origine.
2. **Les accroissements** : $h = 3{,}02 - 3 = 0{,}02$ et $k = 3{,}97 - 4 = -0{,}03$.
3. **L'approximation affine** : $5 + \dfrac{3}{5} \times 0{,}02 + \dfrac{4}{5} \times (-0{,}03) = 5 + 0{,}012 - 0{,}024 = 4{,}988$ ; la calculatrice donne $4{,}98811\ldots$ (figure).

::: resultat
$\sqrt{3{,}02^2 + 3{,}97^2} \approx 4{,}988$.
:::

::: attention Erreur fréquente
Prendre $k = +0{,}03$ (on trouve $5{,}036$) ou échanger les deux dérivées partielles ($4{,}998$) : $k = 3{,}97 - 4$ est négatif, et $\dfrac{3}{5}$ multiplie l'accroissement de $x$.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Plan tangent",
        "partie": _P[1],
        "enonce": r"Associer chaque fonction à l'équation du plan tangent à sa surface représentative au-dessus du point $(1, 1)$.",
        "gauche": [r"$x^2y$", r"$xy^2$", r"$\mathrm{e}^{x - y}$", r"$\sqrt{xy}$"],
        "droite": [r"$z = 2x + y - 2$", r"$z = x + 2y - 2$", r"$z = x - y + 1$", r"$z = \dfrac{x + y}{2}$"],
        "explication": r"""1. **La formule** : $z = f(1, 1) + \dfrac{\partial f}{\partial x}(1, 1)\,(x - 1) + \dfrac{\partial f}{\partial y}(1, 1)\,(y - 1)$ ; les quatre fonctions valent $1$ en $(1, 1)$.
2. **Les dérivées partielles en $(1, 1)$** : $(2xy, x^2)$ donne $(2, 1)$ ; $(y^2, 2xy)$ donne $(1, 2)$ ; $(\mathrm{e}^{x - y}, -\mathrm{e}^{x - y})$ donne $(1, -1)$ ; $\left(\dfrac{y}{2\sqrt{xy}}, \dfrac{x}{2\sqrt{xy}}\right)$ donne $\left(\dfrac{1}{2}, \dfrac{1}{2}\right)$ (figure).
3. **Les plans** : $z = 1 + 2(x - 1) + (y - 1) = 2x + y - 2$ ; de même $z = x + 2y - 2$, $z = x - y + 1$ et $z = \dfrac{x + y}{2}$.

::: resultat
$x^2y$ : $z = 2x + y - 2$ ; $xy^2$ : $z = x + 2y - 2$ ; $\mathrm{e}^{x - y}$ : $z = x - y + 1$ ; $\sqrt{xy}$ : $z = \dfrac{x + y}{2}$.
:::

::: attention Erreur fréquente
Échanger les plans de $x^2y$ et de $xy^2$ en dérivant par rapport à la mauvaise variable : pour $\dfrac{\partial}{\partial x}$, c'est $y$ qui est gelé, donc $\dfrac{\partial}{\partial x}\big(x^2y\big) = 2xy$.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Dérivées partielles, continuité, classe C¹",
        "partie": _P[1],
        "enonce": r"Cocher les affirmations vraies.",
        "choix": [
            r"Si $f$ admet des dérivées partielles en $(0, 0)$, alors $f$ est continue en $(0, 0)$.",
            r"La fonction $(x, y) \mapsto |x| + y$ n'admet pas de dérivée partielle par rapport à $x$ en $(0, 0)$.",
            r"Si $f$ est de classe $\mathcal{C}^1$ sur $\mathbb{R}^2$, alors $f$ admet un développement limité à l'ordre $1$ en $(0, 0)$.",
            r"Si $f$ est continue en $(0, 0)$ et y admet des dérivées partielles, alors $f$ admet un développement limité à l'ordre $1$ en $(0, 0)$.",
            r"Le gradient de $(x, y) \mapsto x^2y + 3y$ au point $(1, 2)$ est $(4, 4)$.",
        ],
        "bonnes": [1, 2, 4],
        "explication": r"""1. **Des dérivées partielles sans continuité** : soit $f(x, y) = 1$ si $xy \ne 0$ et $f(x, y) = 0$ sinon ; $f$ est nulle sur les deux axes, donc ses dérivées partielles en $(0, 0)$ existent et sont nulles, mais $f(t, t) = 1$ ne tend pas vers $f(0, 0) = 0$.
2. **Continue, des dérivées partielles, pas de développement limité** : $g(x, y) = \sqrt{|xy|}$ est continue et nulle sur les axes, donc ses dérivées partielles en $(0, 0)$ sont nulles ; un développement limité s'écrirait $g(h, k) = o\big(\|(h, k)\|\big)$, mais $g(t, t) = |t|$ alors que $\|(t, t)\| = \sqrt{2}\,|t|$ (figure).
3. **Les trois affirmations justes** : le taux $\dfrac{|h|}{h}$ vaut $1$ ou $-1$ et n'a pas de limite ; la classe $\mathcal{C}^1$ donne le développement limité $f(h, k) = f(0, 0) + \dfrac{\partial f}{\partial x}(0, 0)\,h + \dfrac{\partial f}{\partial y}(0, 0)\,k + o\big(\|(h, k)\|\big)$ (théorème du cours) ; $\nabla\big(x^2y + 3y\big) = \big(2xy, x^2 + 3\big)$ vaut $(4, 4)$ en $(1, 2)$.

::: resultat
Justes : pas de dérivée partielle de $|x| + y$ par rapport à $x$ en $(0, 0)$ ; le développement limité d'une fonction de classe $\mathcal{C}^1$ ; le gradient $(4, 4)$.
:::

::: attention Erreur fréquente
Croire que continuité et dérivées partielles suffisent pour le développement limité : c'est la **continuité des dérivées partielles** (classe $\mathcal{C}^1$) qui le garantit.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : dérivée selon un vecteur, règle de la chaîne
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Dérivée selon un vecteur",
        "partie": _P[2],
        "enonce": r"Soit $f(x, y) = x^2 - xy + 2y^2$. Que vaut la dérivée de $f$ au point $a = (1, 1)$ selon le vecteur $v = (2, -1)$ ?",
        "choix": [r"$-1$", r"$5$", r"$-\dfrac{1}{\sqrt{5}}$", r"$\sqrt{10}$"],
        "bonne": 0,
        "explication": r"""1. **Le gradient** : $\dfrac{\partial f}{\partial x} = 2x - y$ et $\dfrac{\partial f}{\partial y} = -x + 4y$, donc $\nabla f(1, 1) = (1, 3)$ ; $f$ est polynomiale, donc de classe $\mathcal{C}^1$.
2. **La formule** : $D_v f(a) = \langle \nabla f(a), v \rangle = 1 \times 2 + 3 \times (-1) = -1$ (figure).
3. **Contrôle direct** : $\varphi(t) = f(1 + 2t, 1 - t) = 2 - t + 8t^2$, et $\varphi'(0) = -1$.

::: resultat
$D_v f(1, 1) = -1$.
:::

::: attention Erreur fréquente
Diviser par $\|v\| = \sqrt{5}$ : la dérivée selon $v$ se calcule avec $v$ lui-même ; $-\dfrac{1}{\sqrt{5}}$ est la dérivée selon le vecteur unitaire $\dfrac{v}{\|v\|}$, et $\sqrt{10} = \|\nabla f(a)\|$ est la plus forte pente.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Gradient et lignes de niveau",
        "partie": _P[2],
        "enonce": r"Pour $f(x, y) = x^2 + 4y^2$, la tangente au point $(2, 1)$ à la ligne de niveau $8$ de $f$ a pour équation $x + 2y = 4$.",
        "reponse": True,
        "explication": r"""1. **Le point** : $f(2, 1) = 4 + 4 = 8$ ; le point $(2, 1)$ est bien sur la ligne de niveau $8$, une ellipse.
2. **Le gradient** : $\nabla f(x, y) = (2x, 8y)$, donc $\nabla f(2, 1) = (4, 8)$, non nul ; il est orthogonal à la ligne de niveau (figure).
3. **La tangente** : $\big\langle (4, 8), (x - 2, y - 1) \big\rangle = 0$, soit $4x + 8y - 16 = 0$, c'est-à-dire $x + 2y = 4$.

::: resultat
Vrai : la tangente a pour équation $x + 2y = 4$ ; elle est orthogonale à $\nabla f(2, 1) = (4, 8)$.
:::

::: attention Erreur fréquente
Prendre le gradient pour un vecteur directeur de la tangente : c'en est un vecteur **normal** ; un vecteur directeur est $(2, -1)$.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Règle de la chaîne",
        "partie": _P[2],
        "enonce": r"Soient $f(x, y) = x^2 - 3xy + y^3$ et $\gamma(t) = (2t + 1, t^2 - 1)$. Calculer $(f \circ \gamma)'(1)$.",
        "nature": "nombre",
        "reponses": ["-6"],
        "acceptees": ["-6"],
        "refusees": ["-2", "-3", "12"],
        "placeholder": "entier",
        "explication": r"""1. **Le point et la vitesse** : $\gamma(1) = (3, 0)$ et $\gamma'(t) = (2, 2t)$, donc $\gamma'(1) = (2, 2)$.
2. **Le gradient au bon point** : $\nabla f(x, y) = \big(2x - 3y, -3x + 3y^2\big)$, évalué en $\gamma(1) = (3, 0)$ : $(6, -9)$.
3. **La règle de la chaîne** : $(f \circ \gamma)'(1) = \big\langle \nabla f(3, 0), \gamma'(1) \big\rangle = 12 - 18 = -6$ : c'est la pente de la tangente en $t = 1$ au graphe de $f \circ \gamma$ (figure).

::: resultat
$(f \circ \gamma)'(1) = -6$.
:::

::: attention Erreur fréquente
Évaluer les dérivées partielles en $(1, 1)$, c'est-à-dire en $t$, au lieu de $\gamma(1) = (3, 0)$ : on trouverait $-2$.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Équation aux dérivées partielles",
        "partie": _P[2],
        "enonce": r"Remettre dans l'ordre la résolution, sur $\mathbb{R}^2$, de l'équation $2\dfrac{\partial f}{\partial x} - \dfrac{\partial f}{\partial y} = 0$, d'inconnue $f$ de classe $\mathcal{C}^1$.",
        "etapes": [
            r"Poser $u = x$ et $v = x + 2y$ : bijection de $\mathbb{R}^2$ sur $\mathbb{R}^2$, de réciproque $x = u$, $y = \dfrac{v - u}{2}.$",
            r"Définir $g(u, v) = f\left(u, \dfrac{v - u}{2}\right)$, de classe $\mathcal{C}^1$, de sorte que $f(x, y) = g(x, x + 2y).$",
            r"Règle de la chaîne : $\dfrac{\partial g}{\partial u} = \dfrac{\partial f}{\partial x} - \dfrac{1}{2}\,\dfrac{\partial f}{\partial y} = \dfrac{1}{2}\left(2\dfrac{\partial f}{\partial x} - \dfrac{\partial f}{\partial y}\right).$",
            r"L'équation équivaut à $\dfrac{\partial g}{\partial u} = 0$, donc $g(u, v) = \varphi(v)$ avec $\varphi$ de classe $\mathcal{C}^1$ sur $\mathbb{R}.$",
            r"Conclure : les solutions sont les fonctions $f(x, y) = \varphi(x + 2y).$",
        ],
        "explication": r"""1. **Changer de variables** : $v = x + 2y$ est constant le long des droites dirigées par $(2, -1)$, la direction selon laquelle l'équation dit que $f$ ne varie pas, car $D_{(2, -1)}f = 2\dfrac{\partial f}{\partial x} - \dfrac{\partial f}{\partial y} = 0$ (figure).
2. **Dériver la composée** : avec $x = u$ et $y = \dfrac{v - u}{2}$, la règle de la chaîne donne $\dfrac{\partial g}{\partial u} = \dfrac{\partial f}{\partial x} - \dfrac{1}{2}\,\dfrac{\partial f}{\partial y}$, les dérivées de $f$ étant prises au point $\left(u, \dfrac{v - u}{2}\right)$.
3. **Intégrer, puis vérifier** : sur $\mathbb{R}^2$, $\dfrac{\partial g}{\partial u} = 0$ donne $g(u, v) = \varphi(v)$ ; réciproquement, $f(x, y) = \varphi(x + 2y)$ vérifie $2\varphi'(x + 2y) - 2\varphi'(x + 2y) = 0$.

::: resultat
Changement de variables, composée, règle de la chaîne, intégration en $u$ : les solutions sont les $f(x, y) = \varphi(x + 2y)$, avec $\varphi$ de classe $\mathcal{C}^1$.
:::

::: attention Erreur fréquente
Conclure que $g$ est constante : $\dfrac{\partial g}{\partial u} = 0$ dit seulement que $g$ ne dépend pas de $u$ ; elle peut dépendre de $v$ de façon quelconque, pourvu que $\varphi$ soit de classe $\mathcal{C}^1$.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Plus forte pente et coordonnées polaires",
        "partie": _P[2],
        "enonce": r"Soient $f(x, y) = x\,\mathrm{e}^{y}$ et $a = (2, 0)$. Cocher les affirmations vraies.",
        "choix": [
            r"La plus forte pente de $f$ en $a$ vaut $\sqrt{5}$ ; elle est obtenue dans la direction du vecteur unitaire $\dfrac{1}{\sqrt{5}}(1, 2)$.",
            r"Pour tout vecteur unitaire $u$, $D_u f(a) \ge -\sqrt{5}$.",
            r"La dérivée de $f$ en $a$ selon le vecteur $(2, -1)$ est nulle.",
            r"Si $g(r, \theta) = f(r\cos\theta, r\sin\theta)$, alors $\dfrac{\partial g}{\partial \theta}(r, \theta) = \dfrac{\partial f}{\partial y}(r\cos\theta, r\sin\theta)$.",
            r"La dérivée de $f$ en $a$ selon le vecteur $(3, 4)$ vaut $\dfrac{11}{5}$.",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Le gradient** : $\nabla f(x, y) = \big(\mathrm{e}^y, x\,\mathrm{e}^y\big)$, donc $\nabla f(2, 0) = (1, 2)$, de norme $\sqrt{5}$ ; par Cauchy-Schwarz, $-\sqrt{5} \le D_u f(a) \le \sqrt{5}$ pour tout $u$ unitaire, la valeur $\sqrt{5}$ étant atteinte pour $u = \dfrac{1}{\sqrt{5}}(1, 2)$.
2. **Deux directions** : $\langle (1, 2), (2, -1) \rangle = 0$ : $(2, -1)$ dirige la tangente en $a$ à la ligne de niveau $2$ (figure) ; $\langle (1, 2), (3, 4) \rangle = 11$, et $\dfrac{11}{5}$ serait la dérivée selon le vecteur unitaire $\dfrac{1}{5}(3, 4)$.
3. **Les polaires** : $\dfrac{\partial g}{\partial \theta} = -r\sin\theta\,\dfrac{\partial f}{\partial x} + r\cos\theta\,\dfrac{\partial f}{\partial y}$ ; en $(r, \theta) = (2, 0)$, cela vaut $2 \times 2 = 4$, alors que $\dfrac{\partial f}{\partial y}(2, 0) = 2$.

::: resultat
Justes : la plus forte pente $\sqrt{5}$ dans la direction $\dfrac{1}{\sqrt{5}}(1, 2)$ ; la minoration $D_u f(a) \ge -\sqrt{5}$ ; la dérivée nulle selon $(2, -1)$.
:::

::: attention Erreur fréquente
Confondre $g(r, \theta)$ et $f(x, y)$ : dériver par rapport à $\theta$ fait intervenir les deux dérivées partielles de $f$, multipliées par $-r\sin\theta$ et $r\cos\theta$.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : extremums
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Points critiques",
        "partie": _P[3],
        "enonce": r"Quel est l'unique point critique de $f(x, y) = x^2 + xy + y^2 - 3x$ ?",
        "choix": [r"$(2, -1)$", r"$(-1, 2)$", r"$\left(\dfrac{3}{2}, 0\right)$", r"$(1, 1)$"],
        "bonne": 0,
        "explication": r"""1. **Les dérivées partielles** : $\dfrac{\partial f}{\partial x} = 2x + y - 3$ et $\dfrac{\partial f}{\partial y} = x + 2y$.
2. **Le système** : $x + 2y = 0$ donne $x = -2y$ ; puis $-4y + y - 3 = 0$, soit $y = -1$ et $x = 2$.
3. **Contrôle** : $\nabla f(2, -1) = (4 - 1 - 3, 2 - 2) = (0, 0)$ ; les lignes de niveau sont des ellipses centrées en ce point, où $f$ vaut $-3$ (figure).

::: resultat
L'unique point critique de $f$ est $(2, -1)$.
:::

::: attention Erreur fréquente
Oublier le terme $xy$ en dérivant (on trouverait $2x - 3 = 0$, puis $\left(\dfrac{3}{2}, 0\right)$) : $xy$ apporte $y$ à la dérivée par rapport à $x$, et $x$ à la dérivée par rapport à $y$.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Un point critique n'est qu'un candidat",
        "partie": _P[3],
        "enonce": r"La fonction $f(x, y) = y^2 - x^3$ admet un minimum local en $(0, 0)$, son unique point critique.",
        "reponse": False,
        "explication": r"""1. **Le point critique** : $\nabla f(x, y) = \big(-3x^2, 2y\big)$ ne s'annule qu'en $(0, 0)$, où $f$ vaut $0$.
2. **Deux coupes** : $f(0, t) = t^2 \ge 0$, mais $f(t, 0) = -t^3 \lt 0$ pour $t \gt 0$ (figure).
3. **Conclusion** : dans toute boule centrée en $(0, 0)$, $f$ prend des valeurs strictement négatives (aux points $(t, 0)$, $t \gt 0$) et strictement positives : ce n'est ni un minimum ni un maximum local.

::: resultat
Faux : $f(t, 0) = -t^3 \lt 0 = f(0, 0)$ pour $t \gt 0$ aussi petit que l'on veut.
:::

::: attention Erreur fréquente
Conclure à un minimum parce que $\nabla f(0, 0) = (0, 0)$, ou parce que la coupe $t \mapsto t^2$ en présente un : un point critique n'est qu'un candidat, et c'est le signe de $f(h, k) - f(0, 0)$ dans toutes les directions qui décide.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Extremums sur une partie fermée bornée",
        "partie": _P[3],
        "enonce": r"Quel est le maximum de $f(x, y) = x^2 - xy + y^2 - x$ sur le carré fermé $K = [0\,;1]^2$ ?",
        "nature": "nombre",
        "reponses": ["1"],
        "acceptees": ["1"],
        "refusees": ["-1/3", "0", "-1/4"],
        "placeholder": "nombre",
        "explication": r"""1. **Existence** : $f$ est continue sur $K$, fermé et borné : elle y atteint son maximum.
2. **L'intérieur** : $\nabla f = (2x - y - 1, -x + 2y)$ s'annule seulement en $\left(\dfrac{2}{3}, \dfrac{1}{3}\right)$, où $f = -\dfrac{1}{3}$ : ce point critique donne le minimum, pas le maximum.
3. **Le bord, côté par côté** : $x = 0$ : $y^2 \in [0\,;1]$ ; $x = 1$ : $y^2 - y \in \left[-\dfrac{1}{4}\,;0\right]$ ; $y = 0$ : $x^2 - x \in \left[-\dfrac{1}{4}\,;0\right]$ ; $y = 1$ : $(x - 1)^2 \in [0\,;1]$. Le maximum vaut $1$, atteint en $(0, 1)$ (figure).

::: resultat
Le maximum de $f$ sur $K$ vaut $1$, atteint au point $(0, 1)$ du bord.
:::

::: attention Erreur fréquente
Ne chercher que les points critiques : le seul est intérieur et donne le minimum $-\dfrac{1}{3}$ ; le maximum est sur le bord, où le gradient n'a aucune raison d'être nul ($\nabla f(0, 1) = (-2, 2)$).
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Nature d'un point critique",
        "partie": _P[3],
        "enonce": r"Pour chaque fonction, $(0, 0)$ est un point critique. Associer chaque fonction à la nature de ce point critique.",
        "gauche": [r"$(x + y)^2 + y^4$", r"$-x^2 - xy - y^2$", r"$x^2 - 3xy + y^2$", r"$(x - 2y)^2$"],
        "droite": ["minimum local strict", "maximum local strict", "col : ni minimum ni maximum", "minimum local, non strict"],
        "explication": r"""1. **Des sommes de carrés** : $(x + y)^2 + y^4 \gt 0$ hors de $(0, 0)$, car il faudrait $y = 0$ puis $x = -y = 0$ : minimum strict ; $(x - 2y)^2 \ge 0$ s'annule sur toute la droite $x = 2y$ : minimum non strict.
2. **Une forme canonique** : $-x^2 - xy - y^2 = -\left(x + \dfrac{y}{2}\right)^2 - \dfrac{3}{4}\,y^2 \lt 0$ hors de $(0, 0)$ : maximum strict.
3. **Deux directions de signes contraires** : pour $x^2 - 3xy + y^2$, $f(t, 0) = t^2 \gt 0$ et $f(t, t) = -t^2 \lt 0$ pour $t \ne 0$ : c'est un col (figure).

::: resultat
$(x + y)^2 + y^4$ : minimum strict ; $-x^2 - xy - y^2$ : maximum strict ; $x^2 - 3xy + y^2$ : col ; $(x - 2y)^2$ : minimum non strict.
:::

::: attention Erreur fréquente
Voir un minimum dans $x^2 - 3xy + y^2$ parce que les termes carrés sont positifs : le terme $-3xy$ l'emporte dans la direction $(1, 1)$ ; c'est le signe de $f(h, k) - f(0, 0)$ dans **toutes** les directions qui décide.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Condition nécessaire et bornes atteintes",
        "partie": _P[3],
        "enonce": r"Cocher les affirmations vraies.",
        "choix": [
            r"Si $f$ est de classe $\mathcal{C}^1$ sur un ouvert $U$ et admet un extremum local en $a \in U$, alors $\nabla f(a) = (0, 0)$.",
            r"Sur le disque fermé $\{x^2 + y^2 \le 1\}$, la fonction $(x, y) \mapsto x$ atteint son maximum en $(1, 0)$, où son gradient n'est pas nul.",
            r"La fonction $(x, y) \mapsto \mathrm{e}^{x^2 + y^2}$ admet un maximum global sur $\mathbb{R}^2$.",
            r"Tout point critique d'une fonction de classe $\mathcal{C}^1$ sur $\mathbb{R}^2$ est un extremum local.",
            r"La fonction $(x, y) \mapsto \big(x^2 + y^2\big)\,\mathrm{e}^{-(x^2 + y^2)}$ atteint son maximum global, $\dfrac{1}{\mathrm{e}}$, en chaque point du cercle de centre $O$ et de rayon $1$.",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **La condition nécessaire** : sur un ouvert, en un extremum local, les deux fonctions partielles ont un extremum local, donc des dérivées nulles ; sur le disque fermé, le maximum de $x$ est au point $(1, 0)$ du **bord**, où le gradient vaut $(1, 0)$ : la condition ne vaut qu'à l'intérieur.
2. **Une fonction radiale** : avec $s = x^2 + y^2$, la fonction vaut $s\,\mathrm{e}^{-s}$, de dérivée $(1 - s)\,\mathrm{e}^{-s}$ : maximum $\dfrac{1}{\mathrm{e}}$ pour $s = 1$, c'est-à-dire sur tout le cercle unité (figure) ; en revanche, $\mathrm{e}^{x^2 + y^2} \ge \mathrm{e}^{x^2}$ n'est pas majorée.
3. **Un point critique sans extremum** : $(x, y) \mapsto xy$ a pour point critique $(0, 0)$, mais elle prend les deux signes près de l'origine ($t^2$ en $(t, t)$, $-t^2$ en $(t, -t)$) : c'est un col.

::: resultat
Justes : gradient nul en un extremum local intérieur à un ouvert ; le maximum de $x$ au bord du disque, gradient non nul ; le maximum $\dfrac{1}{\mathrm{e}}$ sur le cercle unité.
:::

::: attention Erreur fréquente
Appliquer « extremum local, donc point critique » sur une partie fermée : au bord, la condition tombe ; il faut étudier le bord à part, paramétré.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Ouverts, continuité et dérivées partielles",
        "intro": "Parties ouvertes, continuité en un point, dérivées partielles, développement limité à l'ordre 1, plan tangent, classe C¹.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Dérivée selon un vecteur et règle de la chaîne",
        "intro": "Dérivée selon un vecteur, gradient et lignes de niveau, plus forte pente, règle de la chaîne, équation aux dérivées partielles, coordonnées polaires.",
        "duree": 8,
        "parties": _P[2:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Extremums",
        "intro": "Points critiques, nature d'un point critique, col, minimum strict ou non, extremums sur une partie fermée et bornée.",
        "duree": 8,
        "parties": _P[3:4],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
