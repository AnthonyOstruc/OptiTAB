# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Espaces vectoriels et applications linéaires » (MPSI, 469).
Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
Dans ℝ³ : la forme φ(x, y, z) = 2x + y − 2z, l'hyperplan H = Ker φ, le vecteur w = (2, −1, 1) (φ(w) = 1), la
droite D = Vect(w), l'endomorphisme p(v) = v − φ(v)w (projecteur sur H parallèlement à D) et s = 2p − id.
Base de H, supplémentaires, décomposition v = h + λw, images de la base canonique, rang, projecteur et symétrie,
théorème du rang (f ∘ p = 0), équations p(v) = b (sous-espaces affines).
Données différentes du cours et des exercices. Tous les calculs sont refaits par verif_quiz.py.
"""
PARTIES = [
    "Espaces vectoriels",
    "Sous-espaces vectoriels",
    "Familles de vecteurs",
    "Somme de deux sous-espaces",
    "Espaces de dimension finie",
    "Sous-espaces et dimension",
    "Applications linéaires",
    "Endomorphismes",
    "Applications linéaires et bases",
    "Le théorème du rang",
    "Formes linéaires et hyperplans",
    "Sous-espaces affines",
]
_I, _II, _III, _IV, _V, _VI, _VII, _VIII, _IX, _X, _XI, _XII = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : un hyperplan, un projecteur et une symétrie de l'espace",
    "intro": "Une épreuve en 8 questions : base d'un hyperplan, sous-espaces supplémentaires, décomposition d'un vecteur, images d'une base, rang, projecteur et symétrie, théorème du rang et équations linéaires.",
    "duree": 25,
    "parties": [_IV, _V, _VI, _VIII, _IX, _X, _XI, _XII],
    "contexte": r"""Dans $\mathbb{R}^3$, on considère la forme linéaire $\varphi(x, y, z) = 2x + y - 2z$, l'hyperplan $H = \operatorname{Ker}\varphi$, le vecteur $w = (2, -1, 1)$, pour lequel $\varphi(w) = 1$, et la droite $D = \operatorname{Vect}(w)$. Pour $v \in \mathbb{R}^3$, on pose $p(v) = v - \varphi(v)\,w$, et on note $s = 2p - \mathrm{id}$.
L'épreuve étudie l'hyperplan $H$, la décomposition de $\mathbb{R}^3$ selon $H$ et $D$, l'endomorphisme $p$ (images d'une base, rang, nature), la symétrie $s$, puis les équations $p(v) = b$.""",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Base d'un hyperplan",
            "partie": _XI,
            "enonce": r"Quelle famille est une base de l'hyperplan $H$ ?",
            "choix": [
                r"$\big((1, -2, 0), (0, 2, 1)\big)$",
                r"$\big((1, -2, 0), (-2, 4, 0)\big)$",
                r"$\big((1, -2, 0), (2, -1, 1)\big)$",
                r"$\big((1, -2, 0), (0, 2, 1), (2, -2, 1)\big)$",
            ],
            "bonne": 0,
            "explication": r"""1. **Dimension** : $\varphi$ est une forme linéaire non nulle, donc $H = \operatorname{Ker}\varphi$ est un hyperplan de $\mathbb{R}^3$ : $\dim H = 3 - 1 = 2$. Une base de $H$ est formée de deux vecteurs de $H$ non colinéaires.
2. **Appartenance** : $\varphi(1, -2, 0) = 2 - 2 - 0 = 0$ et $\varphi(0, 2, 1) = 0 + 2 - 2 = 0$ ; ces deux vecteurs de $H$ ne sont pas colinéaires (figure).
3. **Les autres familles** : $(-2, 4, 0) = -2\,(1, -2, 0)$ est colinéaire au premier vecteur ; $\varphi(2, -1, 1) = 1 \ne 0$, ce vecteur n'est pas dans $H$ ; trois vecteurs d'un plan forment toujours une famille liée.

::: resultat
Une base de $H$ est $\big((1, -2, 0), (0, 2, 1)\big)$.
:::

::: attention Erreur fréquente
Chercher trois vecteurs parce qu'on est dans $\mathbb{R}^3$ : un hyperplan de $\mathbb{R}^3$ est de dimension $2$, ses bases ont deux vecteurs.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Sous-espaces supplémentaires",
            "partie": _VI,
            "enonce": r"Les sous-espaces $H$ et $D$ sont supplémentaires dans $\mathbb{R}^3$.",
            "reponse": True,
            "explication": r"""1. **Dimensions** : $\dim H + \dim D = 2 + 1 = 3 = \dim \mathbb{R}^3$.
2. **Intersection** : si $\lambda w \in H$, alors $\varphi(\lambda w) = \lambda\,\varphi(w) = \lambda = 0$ ; donc $H \cap D = \{0\}$.
3. **Conclure** : en dimension finie, deux sous-espaces d'intersection nulle dont les dimensions ont pour somme $\dim E$ sont supplémentaires (figure).

::: resultat
Vrai : $\mathbb{R}^3 = H \oplus D$, car $\varphi(w) = 1 \ne 0$.
:::

::: attention Erreur fréquente
Se contenter de $\dim H + \dim D = 3$ : il faut aussi $H \cap D = \{0\}$ ; une droite contenue dans $H$ aurait la même dimension sans être un supplémentaire.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Décomposer un vecteur",
            "partie": _IV,
            "enonce": r"Le vecteur $v = (3, 1, 2)$ s'écrit de façon unique $v = h + \lambda w$, avec $h \in H$ et $\lambda \in \mathbb{R}$. Que vaut $\lambda$ ?",
            "nature": "nombre",
            "reponses": ["3"],
            "acceptees": ["3"],
            "refusees": ["-3", "1", "2"],
            "tolerance": 0,
            "placeholder": "valeur de λ",
            "explication": r"""1. **Appliquer $\varphi$** : $\varphi(v) = \varphi(h) + \lambda\,\varphi(w) = 0 + \lambda \times 1$, donc $\lambda = \varphi(v)$.
2. **Calculer** : $\varphi(3, 1, 2) = 6 + 1 - 4 = 3$, donc $\lambda = 3$.
3. **Vérifier** : $h = v - 3w = (3 - 6,\ 1 + 3,\ 2 - 3) = (-3, 4, -1)$, et $\varphi(h) = -6 + 4 + 2 = 0$ : $h$ est bien dans $H$ (figure).

::: resultat
$\lambda = 3$, et $v = (-3, 4, -1) + 3\,(2, -1, 1)$.
:::

::: attention Erreur fréquente
Résoudre un système à trois inconnues sans penser à $\varphi$ : appliquer $\varphi$ fait disparaître $h$ et donne directement $\lambda = \dfrac{\varphi(v)}{\varphi(w)}$.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "associer",
            "niveau": "Entraînement",
            "theme": "Images d'une base",
            "partie": _IX,
            "enonce": r"Associer chaque vecteur à son image par $p$.",
            "gauche": [r"$(1, 0, 0)$", r"$(0, 1, 0)$", r"$(0, 0, 1)$", r"$(2, -1, 1)$"],
            "droite": [r"$(-3, 2, -2)$", r"$(-2, 2, -1)$", r"$(4, -2, 3)$", r"$(0, 0, 0)$"],
            "explication": r"""1. **Formule** : $p(v) = v - \varphi(v)\,w$ ; on calcule $\varphi(1, 0, 0) = 2$, $\varphi(0, 1, 0) = 1$, $\varphi(0, 0, 1) = -2$ et $\varphi(w) = 1$.
2. **Images** : $p(1, 0, 0) = (1, 0, 0) - 2w = (-3, 2, -2)$ ; $p(0, 1, 0) = (0, 1, 0) - w = (-2, 2, -1)$ ; $p(0, 0, 1) = (0, 0, 1) + 2w = (4, -2, 3)$ ; $p(w) = w - w = 0$ (figure).
3. **Conclure** : une application linéaire est déterminée par les images d'une base ; celles de la base canonique donnent $p(x, y, z) = (-3x - 2y + 4z,\ 2x + 2y - 2z,\ -2x - y + 3z)$.

::: resultat
$(1, 0, 0) \to (-3, 2, -2)$ ; $(0, 1, 0) \to (-2, 2, -1)$ ; $(0, 0, 1) \to (4, -2, 3)$ ; $(2, -1, 1) \to (0, 0, 0)$.
:::

::: attention Erreur fréquente
Oublier le signe de $\varphi(0, 0, 1) = -2$ : on retranche $-2w$, c'est-à-dire qu'on **ajoute** $2w$.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Rang d'une famille",
            "partie": _V,
            "enonce": r"Quel est le rang de la famille $\big((-3, 2, -2), (-2, 2, -1), (4, -2, 3)\big)$ des images par $p$ des vecteurs de la base canonique ?",
            "choix": [r"$2$", r"$3$", r"$1$", r"$0$"],
            "bonne": 0,
            "explication": r"""1. **Une relation** : $w = 2\,(1, 0, 0) - (0, 1, 0) + (0, 0, 1)$ et $p(w) = 0$, donc $2\,p(1, 0, 0) - p(0, 1, 0) + p(0, 0, 1) = 0$ (figure) : la famille est liée, son rang vaut au plus $2$.
2. **Deux vecteurs libres** : $(-3, 2, -2)$ et $(-2, 2, -1)$ ne sont pas colinéaires, car $\dfrac{-3}{-2} \ne \dfrac{2}{2}$.
3. **Conclure** : la famille engendre un plan, son rang vaut $2$ ; ce plan est $\operatorname{Im} p$, c'est-à-dire $H$.

::: resultat
Le rang vaut $2$.
:::

::: attention Erreur fréquente
Conclure à $3$ parce que les vecteurs sont deux à deux non colinéaires : la relation $2\,p(1, 0, 0) - p(0, 1, 0) + p(0, 0, 1) = 0$ rend la famille liée.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Projecteur et symétrie",
            "partie": _VIII,
            "enonce": r"Cocher les affirmations vraies.",
            "choix": [
                r"$\operatorname{Ker}(p - \mathrm{id}) = D$.",
                r"$s \circ s = \mathrm{id}$.",
                r"$s$ est la symétrie par rapport à $D$ parallèlement à $H$.",
                r"$s(w) = -w$.",
                r"$p \circ s = p$.",
            ],
            "bonnes": [1, 3, 4],
            "explication": r"""1. **Nature de $p$** : pour $v = h + \lambda w$ (avec $h \in H$), $p(v) = h$ ; $p$ est le projecteur sur $H$ parallèlement à $D$. Ses vecteurs fixes sont ceux de $H$ : $\operatorname{Ker}(p - \mathrm{id}) = H$, et non $D$.
2. **Nature de $s$** : $s(h + \lambda w) = 2h - (h + \lambda w) = h - \lambda w$ ; $s$ fixe $H$ et change $w$ en $-w$ : c'est la symétrie par rapport à $H$ parallèlement à $D$, et $s \circ s = 4p^2 - 4p + \mathrm{id} = \mathrm{id}$ (figure).
3. **Composée** : $p \circ s = p \circ (2p - \mathrm{id}) = 2p^2 - p = p$.

::: resultat
Justes : $s \circ s = \mathrm{id}$ ; $s(w) = -w$ ; $p \circ s = p$.
:::

::: attention Erreur fréquente
Inverser les rôles : $s$ est la symétrie **par rapport à $H$** (l'ensemble de ses vecteurs fixes) parallèlement à $D$, pas l'inverse.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Théorème du rang",
            "partie": _X,
            "enonce": r"On cherche les endomorphismes $f$ de $\mathbb{R}^3$ tels que $f \circ p = 0$. Quel est le plus grand rang possible pour un tel $f$ ?",
            "choix": [r"$1$", r"$2$", r"$0$", r"$3$"],
            "bonne": 0,
            "explication": r"""1. **Traduire** : $f \circ p = 0$ signifie que $f$ s'annule sur $\operatorname{Im} p = H$, c'est-à-dire $H \subset \operatorname{Ker} f$.
2. **Théorème du rang** : $\operatorname{rg} f = 3 - \dim \operatorname{Ker} f \le 3 - \dim H = 1$ (figure).
3. **La borne est atteinte** : $f = \mathrm{id} - p$, c'est-à-dire $f(v) = \varphi(v)\,w$, vérifie $f \circ p = p - p^2 = 0$, et son image est $D$ : $\operatorname{rg} f = 1$.

::: resultat
Le plus grand rang possible est $1$, atteint par $f = \mathrm{id} - p$.
:::

::: attention Erreur fréquente
Répondre $0$ en croyant que $f \circ p = 0$ impose $f = 0$ : $f$ doit seulement s'annuler sur $\operatorname{Im} p$.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Équations linéaires",
            "partie": _XII,
            "enonce": r"Pour $b \in \mathbb{R}^3$, on note $\mathcal{S}_b$ l'ensemble des $v \in \mathbb{R}^3$ tels que $p(v) = b$. Cocher les affirmations vraies.",
            "choix": [
                r"$\mathcal{S}_{(1, 2, 2)} = (1, 2, 2) + \operatorname{Vect}\big((2, -1, 1)\big)$.",
                r"$\mathcal{S}_{(0, 0, 0)} = H$.",
                r"$\mathcal{S}_{(2, -1, 1)} = \varnothing$.",
                r"$\mathcal{S}_{(1, 2, 2)}$ est un sous-espace vectoriel de $\mathbb{R}^3$.",
                r"Chaque $\mathcal{S}_b$ non vide est une droite affine dirigée par $D$.",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""1. **Structure** : l'équation $p(v) = b$ a des solutions si et seulement si $b \in \operatorname{Im} p = H$ ; alors $\mathcal{S}_b = v_0 + \operatorname{Ker} p = v_0 + D$, où $v_0$ est une solution particulière : une droite affine dirigée par $D$.
2. **Pour $b = (1, 2, 2)$** : $\varphi(b) = 2 + 2 - 4 = 0$, donc $b \in H$ et $p(b) = b$ ; d'où $\mathcal{S}_b = (1, 2, 2) + \operatorname{Vect}\big((2, -1, 1)\big)$, qui ne contient pas $0$ : ce n'est pas un sous-espace vectoriel (figure).
3. **Pour $b = w$ et $b = 0$** : $\varphi(w) = 1 \ne 0$, donc $w \notin \operatorname{Im} p$ et $\mathcal{S}_w = \varnothing$ ; et $\mathcal{S}_0 = \operatorname{Ker} p = D$, et non $H$.

::: resultat
Justes : $\mathcal{S}_{(1, 2, 2)} = (1, 2, 2) + \operatorname{Vect}\big((2, -1, 1)\big)$ ; $\mathcal{S}_{(2, -1, 1)} = \varnothing$ ; chaque $\mathcal{S}_b$ non vide est une droite affine dirigée par $D$.
:::

::: attention Erreur fréquente
Confondre noyau et image : les solutions de $p(v) = 0$ forment $\operatorname{Ker} p = D$, alors que $H = \operatorname{Im} p$ est l'ensemble des seconds membres possibles.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
