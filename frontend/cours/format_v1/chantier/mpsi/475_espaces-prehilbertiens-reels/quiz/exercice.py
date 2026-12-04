# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Espaces préhilbertiens réels » (MPSI, 475).
Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
R³ muni du produit scalaire pondéré x₁y₁ + 2x₂y₂ + 3x₃y₃ et le vecteur u = (1, −1, 1) : caractère défini,
norme, orthogonalité (comparée au produit canonique), coordonnées dans une base orthonormée, projeté sur Vect(u),
inégalité de Cauchy-Schwarz et son cas d'égalité, distance au plan u⊥, procédé de Gram-Schmidt.
Données différentes du cours et des exercices. Tous les calculs sont refaits par verif_quiz.py.
"""
PARTIES = [
    "Produit scalaire",
    "Norme associée à un produit scalaire",
    "Orthogonalité",
    "Bases orthonormées",
    "Projection orthogonale sur un sous-espace de dimension finie",
]
_I, _II, _III, _IV, _V = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : un produit scalaire pondéré sur l'espace",
    "intro": "Une épreuve en 8 questions sur un produit scalaire de l'espace autre que le produit canonique : caractère défini, norme, orthogonalité, base orthonormée, projeté orthogonal, Cauchy-Schwarz, distance à un plan, Gram-Schmidt.",
    "duree": 30,
    "parties": PARTIES,
    "contexte": r"""On munit $\mathbb{R}^3$ de l'application définie, pour $x = (x_1, x_2, x_3)$ et $y = (y_1, y_2, y_3)$, par
$$\langle x, y \rangle = x_1y_1 + 2x_2y_2 + 3x_3y_3.$$
On admet qu'elle est bilinéaire et symétrique ; on note $\|\cdot\|$ la norme associée et l'on pose $u = (1, -1, 1)$.

Plusieurs questions comparent ce produit scalaire au produit scalaire canonique $x_1y_1 + x_2y_2 + x_3y_3$ : les résultats changent avec le produit scalaire choisi.""",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Caractère défini positif",
            "partie": _I,
            "enonce": r"Quelle justification établit que $\langle \cdot, \cdot \rangle$ est défini positif ?",
            "choix": [
                r"$\langle x, x \rangle = x_1^2 + 2x_2^2 + 3x_3^2$ est une somme de termes positifs, nulle seulement si $x_1 = x_2 = x_3 = 0$.",
                r"L'application est symétrique.",
                r"On a $\langle x, x \rangle \ge 0$ pour tout $x$.",
                r"Les coefficients $1$, $2$ et $3$ sont deux à deux distincts.",
            ],
            "bonne": 0,
            "explication": r"""1. **Ce qu'il faut montrer** : $\langle x, x \rangle \ge 0$ pour tout $x$ (positivité) et $\langle x, x \rangle = 0 \implies x = 0$ (caractère défini).
2. **Le calcul** : $\langle x, x \rangle = x_1^2 + 2x_2^2 + 3x_3^2$ ; chaque terme est positif car les poids $1$, $2$, $3$ sont strictement positifs (figure).
3. **Le cas nul** : une somme de termes positifs est nulle si et seulement si chacun l'est : $x_1 = x_2 = x_3 = 0$, donc $x = 0$.

::: resultat
$\langle x, x \rangle = x_1^2 + 2x_2^2 + 3x_3^2$ est positif et ne s'annule qu'en $x = 0$ : c'est un produit scalaire.
:::

::: attention Erreur fréquente
S'arrêter à $\langle x, x \rangle \ge 0$ : la positivité ne suffit pas, il faut aussi que seul le vecteur nul donne $0$ ; la symétrie, elle, est une autre propriété.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Norme associée",
            "partie": _II,
            "enonce": r"Pour ce produit scalaire, $\|u\| = \sqrt{6}$.",
            "reponse": True,
            "explication": r"""1. **Définition** : $\|u\| = \sqrt{\langle u, u \rangle}$, avec les poids $1$, $2$, $3$.
2. **Calcul** : $\langle u, u \rangle = 1 \times 1^2 + 2 \times (-1)^2 + 3 \times 1^2 = 1 + 2 + 3 = 6$ (figure).
3. **Conclure** : $\|u\| = \sqrt{6}$, alors que la norme canonique de $u$ vaut $\sqrt{3}$.

::: resultat
Vrai : $\|u\| = \sqrt{6}$.
:::

::: attention Erreur fréquente
Calculer la norme canonique $\sqrt{1 + 1 + 1} = \sqrt{3}$ : la norme dépend du produit scalaire choisi, ici les carrés sont pondérés par $1$, $2$ et $3$.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Vecteurs orthogonaux",
            "partie": _III,
            "enonce": r"Pour quelle valeur du réel $a$ le vecteur $(a, 1, 2)$ est-il orthogonal au vecteur $(1, 1, -1)$ pour ce produit scalaire ?",
            "nature": "nombre",
            "reponses": ["4"],
            "acceptees": ["4"],
            "refusees": ["1", "-4", "6"],
            "tolerance": 0,
            "placeholder": "valeur",
            "explication": r"""1. **Traduire** : les deux vecteurs sont orthogonaux si et seulement si leur produit scalaire est nul.
2. **Calculer avec les poids** : $\langle (a, 1, 2), (1, 1, -1) \rangle = a \times 1 + 2 \times 1 \times 1 + 3 \times 2 \times (-1) = a + 2 - 6$ (figure).
3. **Résoudre** : $a - 4 = 0$, donc $a = 4$.

::: resultat
$a = 4$.
:::

::: attention Erreur fréquente
Utiliser le produit scalaire canonique : $a + 1 - 2 = 0$ donnerait $a = 1$ ; l'orthogonalité dépend du produit scalaire choisi.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "associer",
            "niveau": "Entraînement",
            "theme": "Coordonnées dans une base orthonormée",
            "partie": _IV,
            "enonce": r"La famille $e_1 = (1, 0, 0)$, $e_2 = \left(0, \frac{1}{\sqrt{2}}, 0\right)$, $e_3 = \left(0, 0, \frac{1}{\sqrt{3}}\right)$ est une base orthonormée pour ce produit scalaire. Pour $x = (4, 1, 1)$, associer chaque quantité à sa valeur.",
            "gauche": [r"$\langle x, e_1 \rangle$", r"$\langle x, e_2 \rangle$", r"$\langle x, e_3 \rangle$", r"$\|x\|^2$"],
            "droite": [r"$4$", r"$\sqrt{2}$", r"$\sqrt{3}$", r"$21$"],
            "explication": r"""1. **Coordonnées** : dans une base orthonormée, la coordonnée de $x$ sur $e_i$ est $\langle x, e_i \rangle$, à calculer avec les poids.
2. **Calculs** : $\langle x, e_1 \rangle = 4$ ; $\langle x, e_2 \rangle = 2 \times 1 \times \frac{1}{\sqrt{2}} = \sqrt{2}$ ; $\langle x, e_3 \rangle = 3 \times 1 \times \frac{1}{\sqrt{3}} = \sqrt{3}$ (figure).
3. **Norme** : dans une base orthonormée, $\|x\|^2$ est la somme des carrés des coordonnées : $16 + 2 + 3 = 21$, ce que confirme $16 + 2 \times 1 + 3 \times 1$.

::: resultat
$\langle x, e_1 \rangle = 4$ ; $\langle x, e_2 \rangle = \sqrt{2}$ ; $\langle x, e_3 \rangle = \sqrt{3}$ ; $\|x\|^2 = 21$.
:::

::: attention Erreur fréquente
Lire les coordonnées $4$, $1$, $1$ de $x$ dans la base canonique : la base canonique n'est pas orthonormée pour ce produit scalaire ($\|(0, 1, 0)\|^2 = 2$).
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Projeté sur une droite",
            "partie": _V,
            "enonce": r"Quel est le projeté orthogonal de $x = (4, 1, 1)$ sur la droite $\operatorname{Vect}(u)$, pour ce produit scalaire ?",
            "choix": [r"$\dfrac{5}{6}\,u$", r"$\dfrac{4}{3}\,u$", r"$\dfrac{5}{\sqrt{6}}\,u$", r"$5\,u$"],
            "bonne": 0,
            "explication": r"""1. **La formule** : le projeté orthogonal sur $\operatorname{Vect}(u)$ est $\dfrac{\langle x, u \rangle}{\|u\|^2}\,u$.
2. **Les deux nombres** : $\langle x, u \rangle = 4 - 2 + 3 = 5$ et $\|u\|^2 = 6$ (figure).
3. **Conclure** : le projeté est $\dfrac{5}{6}\,u = \left(\dfrac{5}{6}, -\dfrac{5}{6}, \dfrac{5}{6}\right)$.

::: resultat
Le projeté orthogonal de $x$ sur $\operatorname{Vect}(u)$ est $\dfrac{5}{6}\,u$.
:::

::: attention Erreur fréquente
Diviser par $\|u\|$ au lieu de $\|u\|^2$ ($\dfrac{5}{\sqrt{6}}\,u$), ou calculer avec le produit canonique ($\dfrac{4}{3}\,u$).
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Inégalité de Cauchy-Schwarz",
            "partie": _II,
            "enonce": r"Cocher les affirmations vraies pour tous réels $x_1$, $x_2$, $x_3$.",
            "choix": [
                r"$(x_1 - 2x_2 + 3x_3)^2 \le 6\left(x_1^2 + 2x_2^2 + 3x_3^2\right)$",
                r"$(x_1 - 2x_2 + 3x_3)^2 \le 3\left(x_1^2 + 2x_2^2 + 3x_3^2\right)$",
                r"$(x_1 + x_2 + x_3)^2 \le \dfrac{11}{6}\left(x_1^2 + 2x_2^2 + 3x_3^2\right)$",
                r"L'inégalité de constante $6$ est une égalité si et seulement si $(x_1, x_2, x_3)$ est colinéaire à $u$.",
                r"L'inégalité de constante $6$ est une égalité pour $(x_1, x_2, x_3) = (1, -2, 3)$.",
            ],
            "bonnes": [0, 2, 3],
            "explication": r"""1. **Reconnaître un produit scalaire** : $x_1 - 2x_2 + 3x_3 = \langle x, u \rangle$, et Cauchy-Schwarz donne $\langle x, u \rangle^2 \le \|x\|^2\|u\|^2 = 6\left(x_1^2 + 2x_2^2 + 3x_3^2\right)$, avec égalité si et seulement si $x$ et $u$ sont colinéaires (figure).
2. **Le bon vecteur** : avec $v = \left(1, \frac{1}{2}, \frac{1}{3}\right)$, $\langle x, v \rangle = x_1 + x_2 + x_3$ et $\|v\|^2 = 1 + \frac{2}{4} + \frac{3}{9} = \frac{11}{6}$, d'où l'inégalité de constante $\dfrac{11}{6}$.
3. **Contre-exemples** : pour $x = u$, $36 \gt 3 \times 6 = 18$, donc la constante $3$ ne convient pas ; pour $x = (1, -2, 3)$, non colinéaire à $u$, on trouve $196 \lt 216$ : pas d'égalité.

::: resultat
Justes : la constante $6 = \|u\|^2$, la constante $\dfrac{11}{6}$ et le cas d'égalité « $x$ colinéaire à $u$ ».
:::

::: attention Erreur fréquente
Prendre pour cas d'égalité le vecteur des coefficients $(1, -2, 3)$ : avec un produit scalaire pondéré, $x_1 - 2x_2 + 3x_3 = \langle x, u \rangle$ avec $u = (1, -1, 1)$, et c'est à $u$ que $x$ doit être colinéaire.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Distance à un plan",
            "partie": _V,
            "enonce": r"On note $H$ le plan orthogonal à $u$ pour ce produit scalaire. Calculer le carré $d(x, H)^2$ de la distance de $x = (4, 1, 1)$ à $H$.",
            "nature": "nombre",
            "reponses": ["25/6"],
            "acceptees": ["25/6", "50/12"],
            "refusees": ["16/3", "5/6", "25/36"],
            "placeholder": "fraction",
            "explication": r"""1. **Vecteur normal** : $u$ est normal à $H = \{u\}^\perp$, donc la distance de $x$ à $H$ est la norme de la composante de $x$ sur $u$.
2. **La formule** : $d(x, H) = \dfrac{|\langle x, u \rangle|}{\|u\|} = \dfrac{5}{\sqrt{6}}$ (figure).
3. **Le carré** : $d(x, H)^2 = \dfrac{25}{6}$ ; par Pythagore, $\|x\|^2 = 21$ se partage en $\dfrac{25}{6}$ (sur $u$) et $21 - \dfrac{25}{6} = \dfrac{101}{6}$ (dans $H$).

::: resultat
$d(x, H)^2 = \dfrac{25}{6}$.
:::

::: attention Erreur fréquente
Calculer avec le produit canonique, $\dfrac{4^2}{3} = \dfrac{16}{3}$ : le plan $H$ et la distance dépendent du produit scalaire choisi.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Procédé de Gram-Schmidt",
            "partie": _III,
            "enonce": r"On applique le procédé de Gram-Schmidt, pour ce produit scalaire, à la famille $\big(u, (1, 0, 0)\big)$ ; on note $w_2$ le second vecteur obtenu avant normalisation. Cocher les affirmations vraies.",
            "choix": [
                r"$w_2 = \left(\dfrac{5}{6}, \dfrac{1}{6}, -\dfrac{1}{6}\right)$",
                r"$w_2$ est orthogonal à $u$ pour ce produit scalaire.",
                r"$w_2$ est orthogonal à $u$ pour le produit scalaire canonique.",
                r"$\|w_2\|^2 = \dfrac{5}{6}$",
                r"$\left(\dfrac{u}{\sqrt{6}}, \dfrac{w_2}{\|w_2\|}\right)$ est orthonormée pour le produit scalaire canonique.",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""1. **Retirer la composante sur $u$** : $w_2 = v_2 - \dfrac{\langle v_2, u \rangle}{\|u\|^2}\,u$ avec $v_2 = (1, 0, 0)$, $\langle v_2, u \rangle = 1$ et $\|u\|^2 = 6$, d'où $w_2 = \left(\dfrac{5}{6}, \dfrac{1}{6}, -\dfrac{1}{6}\right)$ (figure).
2. **Contrôler** : $\langle w_2, u \rangle = \dfrac{5}{6} - \dfrac{2}{6} - \dfrac{3}{6} = 0$, mais le produit canonique vaut $\dfrac{5}{6} - \dfrac{1}{6} - \dfrac{1}{6} = \dfrac{1}{2} \ne 0$.
3. **Norme** : $\|w_2\|^2 = \dfrac{25}{36} + 2 \times \dfrac{1}{36} + 3 \times \dfrac{1}{36} = \dfrac{30}{36} = \dfrac{5}{6}$ ; la famille normalisée est orthonormée pour $\langle \cdot, \cdot \rangle$, pas pour le produit canonique.

::: resultat
Justes : $w_2 = \left(\dfrac{5}{6}, \dfrac{1}{6}, -\dfrac{1}{6}\right)$, $w_2 \perp u$ pour ce produit scalaire et $\|w_2\|^2 = \dfrac{5}{6}$.
:::

::: attention Erreur fréquente
Vérifier l'orthogonalité avec le produit canonique : la famille obtenue est orthonormée pour le produit scalaire **utilisé** dans le procédé, et pour lui seul.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
