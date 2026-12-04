# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Fonctions de deux variables » (MPSI, 477).
Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
Autour de f(x, y) = 2x³ + 6xy + 3y² : fonction partielle (coupe), gradient, plan tangent, dérivées selon des
vecteurs et règle de la chaîne, points critiques, col et minimum local non global, minimum sur un carré fermé,
plus forte pente, tangente à une ligne de niveau, dérivée en polaires.
Les huit questions couvrent les quatre parties du cours. Données différentes du cours et des exercices. Tous les
calculs sont refaits par verif_quiz.py.
"""
PARTIES = [
    r"Le plan $\mathbb{R}^2$, fonctions de deux variables",
    "Dérivées partielles, développement limité, plan tangent",
    "Dérivée selon un vecteur, règle de la chaîne",
    "Extremums",
]
_I, _II, _III, _IV = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : un col et une cuvette",
    "intro": "Une épreuve en 8 questions autour d'une seule fonction polynomiale : coupe, gradient, plan tangent, dérivées selon des vecteurs, règle de la chaîne, points critiques, col, minimum local, minimum sur un carré fermé.",
    "duree": 30,
    "parties": PARTIES,
    "contexte": r"""Dans toute l'épreuve, $f$ est la fonction définie sur $\mathbb{R}^2$ par
$$f(x, y) = 2x^3 + 6xy + 3y^2.$$
Elle est polynomiale, donc de classe $\mathcal{C}^1$ sur $\mathbb{R}^2$.""",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Fonction partielle et coupe",
            "partie": _I,
            "enonce": r"Quelle est la fonction partielle $x \mapsto f(x, -1)$ ?",
            "choix": [r"$x \mapsto 2x^3 - 6x + 3$", r"$x \mapsto 2x^3 + 6x + 3$", r"$x \mapsto 2x^3 - 6x - 3$", r"$x \mapsto 6x^2 - 6$"],
            "bonne": 0,
            "explication": r"""1. **Geler $y$** : on remplace $y$ par $-1$ ; alors $6xy = -6x$ et $3y^2 = 3 \times (-1)^2 = 3$.
2. **La fonction partielle** : $x \mapsto 2x^3 - 6x + 3$ ; son graphe est la coupe de la surface $z = f(x, y)$ par le plan $y = -1$ (figure).
3. **Lecture de la coupe** : sa dérivée $6x^2 - 6$ s'annule en $x = -1$ et en $x = 1$ ; en $x = 1$, la coupe a un minimum local, de valeur $f(1, -1) = -1$ : ce point reviendra.

::: resultat
$f(x, -1) = 2x^3 - 6x + 3$.
:::

::: attention Erreur fréquente
Oublier que $(-1)^2 = 1$ est positif (on trouverait $2x^3 - 6x - 3$), ou donner la dérivée $6x^2 - 6$ au lieu de la fonction partielle elle-même.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Dérivées partielles et gradient",
            "partie": _II,
            "enonce": r"Le gradient de $f$ au point $(1, 1)$ est $(12, 12)$.",
            "reponse": True,
            "explication": r"""1. **Par rapport à $x$** ($y$ gelé) : $\dfrac{\partial f}{\partial x}(x, y) = 6x^2 + 6y$.
2. **Par rapport à $y$** ($x$ gelé) : $\dfrac{\partial f}{\partial y}(x, y) = 6x + 6y$.
3. **Au point $(1, 1)$** : $\nabla f(1, 1) = (6 + 6, 6 + 6) = (12, 12)$ (figure).

::: resultat
Vrai : $\nabla f(1, 1) = (12, 12)$.
:::

::: attention Erreur fréquente
Dériver $6xy$ en $6$, comme si les deux variables bougeaient : par rapport à $x$, $6xy$ donne $6y$ ; par rapport à $y$, il donne $6x$.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Plan tangent",
            "partie": _II,
            "enonce": r"Le plan tangent à la surface d'équation $z = f(x, y)$ au point $(1, 1, 11)$ a une équation de la forme $z = 12x + 12y + c$. Que vaut $c$ ?",
            "nature": "nombre",
            "reponses": ["-13"],
            "acceptees": ["-13"],
            "refusees": ["11", "-1", "13"],
            "placeholder": "entier",
            "explication": r"""1. **La formule** : $z = f(1, 1) + \dfrac{\partial f}{\partial x}(1, 1)\,(x - 1) + \dfrac{\partial f}{\partial y}(1, 1)\,(y - 1)$, avec $f(1, 1) = 2 + 6 + 3 = 11$.
2. **Développer** : $z = 11 + 12(x - 1) + 12(y - 1) = 12x + 12y - 13$.
3. **Contrôle sur une coupe** : dans le plan $y = 1$, la surface donne $z = 2x^3 + 6x + 3$ et le plan donne $z = 12x - 1$ ; ils se touchent en $x = 1$ avec la même pente $12$ (figure).

::: resultat
$c = -13$ : le plan tangent a pour équation $z = 12x + 12y - 13$.
:::

::: attention Erreur fréquente
Écrire $z = 11 + 12x + 12y$, sans les décalages $x - 1$ et $y - 1$ : le plan tangent doit passer par le point $(1, 1, 11)$.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "associer",
            "niveau": "Entraînement",
            "theme": "Dérivées selon un vecteur, règle de la chaîne",
            "partie": _III,
            "enonce": r"Associer chaque quantité, calculée au point $a = (1, 1)$, à sa valeur.",
            "gauche": [r"$D_{(1, 0)}f(a)$", r"$D_{(1, -1)}f(a)$", r"$D_{(1, 1)}f(a)$",
                       r"$(f \circ \gamma)'(0)$, où $\gamma(t) = (\mathrm{e}^t, 1 + 2t)$"],
            "droite": [r"$12$", r"$0$", r"$24$", r"$36$"],
            "explication": r"""1. **Une seule formule** : $f$ est de classe $\mathcal{C}^1$, donc $D_v f(a) = \langle \nabla f(a), v \rangle$, avec $\nabla f(a) = (12, 12)$.
2. **Les trois vecteurs** : $\langle (12, 12), (1, 0) \rangle = 12$ (c'est $\dfrac{\partial f}{\partial x}(a)$) ; $\langle (12, 12), (1, -1) \rangle = 0$ ($(1, -1)$ est tangent à la ligne de niveau) ; $\langle (12, 12), (1, 1) \rangle = 24$ (figure).
3. **La règle de la chaîne** : $\gamma(0) = (1, 1) = a$ et $\gamma'(0) = (1, 2)$, donc $(f \circ \gamma)'(0) = \big\langle \nabla f(a), \gamma'(0) \big\rangle = 12 + 24 = 36$.

::: resultat
$D_{(1, 0)}f(a) = 12$ ; $D_{(1, -1)}f(a) = 0$ ; $D_{(1, 1)}f(a) = 24$ ; $(f \circ \gamma)'(0) = 36$.
:::

::: attention Erreur fréquente
Rendre les vecteurs unitaires avant de calculer (on trouverait $12\sqrt{2}$ pour $(1, 1)$) : $D_v f(a)$ se calcule avec le vecteur $v$ tel qu'il est donné.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Points critiques",
            "partie": _IV,
            "enonce": r"Quels sont les points critiques de $f$ ?",
            "choix": [r"$(0, 0)$ et $(1, -1)$", r"$(0, 0)$ seulement", r"$(1, -1)$ seulement", r"$(0, 0)$ et $(-1, 1)$"],
            "bonne": 0,
            "explication": r"""1. **Le système** : $\nabla f(x, y) = (0, 0)$ s'écrit $6x^2 + 6y = 0$ et $6x + 6y = 0$.
2. **Résoudre** : l'équation $6x + 6y = 0$ donne $y = -x$ ; en reportant, $6x^2 - 6x = 6x(x - 1) = 0$, donc $x = 0$ ou $x = 1$.
3. **Les points** : $(0, 0)$ et $(1, -1)$, tous deux sur la droite $y = -x$, le long de laquelle $f(t, -t) = 2t^3 - 3t^2$ a pour dérivée $6t^2 - 6t$, nulle en $t = 0$ et en $t = 1$ (figure).

::: resultat
Les points critiques de $f$ sont $(0, 0)$ et $(1, -1)$.
:::

::: attention Erreur fréquente
Diviser $6x^2 - 6x = 0$ par $x$ et perdre la solution $x = 0$ : on factorise, $6x(x - 1) = 0$.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Nature des points critiques",
            "partie": _IV,
            "enonce": r"Cocher les affirmations vraies.",
            "choix": [
                r"$f$ admet un minimum local en $(0, 0)$.",
                r"$f$ admet un minimum local strict en $(1, -1)$.",
                r"$f$ admet en $(1, -1)$ un minimum global sur $\mathbb{R}^2$.",
                r"Pour tous réels $h$ et $k$, $f(1 + h, -1 + k) + 1 = 3(h + k)^2 + 3h^2 + 2h^3$.",
                r"$f$ n'admet aucun maximum local sur $\mathbb{R}^2$.",
            ],
            "bonnes": [1, 3, 4],
            "explication": r"""1. **En $(0, 0)$** : $f(0, t) = 3t^2 \gt 0$, mais $f(t, -t) = 2t^3 - 3t^2 = t^2(2t - 3) \lt 0$ pour $0 \lt |t| \lt \dfrac{3}{2}$ : deux directions de signes contraires, c'est un col.
2. **En $(1, -1)$** : en développant, $f(1 + h, -1 + k) + 1 = 3(h + k)^2 + h^2(3 + 2h)$, strictement positif dès que $0 \lt \|(h, k)\| \lt \dfrac{3}{2}$ : minimum local strict, de valeur $-1$ (figure).
3. **Rien de global, aucun maximum** : $f(x, 0) = 2x^3 \longrightarrow -\infty$ quand $x \to -\infty$, donc $-1$ n'est pas un minimum global ; un maximum local sur l'ouvert $\mathbb{R}^2$ serait un point critique, or le col et le minimum local n'en sont pas.

::: resultat
Justes : le minimum local strict en $(1, -1)$ ; l'écriture $3(h + k)^2 + 3h^2 + 2h^3$ ; aucun maximum local.
:::

::: attention Erreur fréquente
Prendre le minimum local en $(1, -1)$ pour un minimum global : il faudrait une inégalité valable sur tout $\mathbb{R}^2$, et $f(-2, 0) = -16 \lt -1$.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Extremums sur une partie fermée bornée",
            "partie": _IV,
            "enonce": r"Quel est le minimum de $f$ sur le carré fermé $K = [-1\,;1]^2$ ?",
            "nature": "nombre",
            "reponses": ["-5"],
            "acceptees": ["-5"],
            "refusees": ["-1", "0", "-11"],
            "placeholder": "entier",
            "explication": r"""1. **Existence et intérieur** : $f$ est continue sur $K$, fermé et borné, donc le minimum est atteint ; dans l'intérieur $]-1\,;1[^2$, le seul point critique est le col $(0, 0)$, où $f = 0$ ; le point $(1, -1)$ est un coin de $K$.
2. **Le bord, côté par côté** : $x = -1$ : $3y^2 - 6y - 2$, décroissante de $7$ à $-5$ ; $y = 1$ : $2x^3 + 6x + 3$, croissante de $-5$ à $11$ ; $x = 1$ : $3y^2 + 6y + 2$, croissante de $-1$ à $11$ ; $y = -1$ : $2x^3 - 6x + 3$, décroissante de $7$ à $-1$ (figure).
3. **Comparer** : le plus petit candidat est $f(-1, 1) = -2 - 6 + 3 = -5$.

::: resultat
Le minimum de $f$ sur $K$ vaut $-5$, atteint au coin $(-1, 1)$.
:::

::: attention Erreur fréquente
Répondre $-1$, la valeur du minimum local en $(1, -1)$ : un minimum local n'est pas le minimum sur $K$ ; il faut le comparer à toutes les valeurs prises sur le bord.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Gradient, ligne de niveau, coordonnées polaires",
            "partie": _III,
            "enonce": r"On note $a = (1, 1)$. Cocher les affirmations vraies.",
            "choix": [
                r"La plus forte pente de $f$ en $a$ vaut $12\sqrt{2}$, dans la direction du vecteur $(1, 1)$.",
                r"La tangente en $a$ à la ligne de niveau $11$ de $f$ a pour équation $x + y = 2$.",
                r"Si $g(t) = f(t, t)$, alors $g'(1) = 12$.",
                r"Si $h(r, \theta) = f(r\cos\theta, r\sin\theta)$, alors $\dfrac{\partial h}{\partial \theta}\left(\sqrt{2}, \dfrac{\pi}{4}\right) = 0$.",
                r"Pour tout vecteur unitaire $u$, $D_u f(a) \le 12$.",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""1. **Le gradient** : $\nabla f(a) = (12, 12)$, de norme $12\sqrt{2}$ : c'est la plus forte pente, atteinte pour $u = \dfrac{1}{\sqrt{2}}(1, 1)$ ; pour ce vecteur unitaire, $D_u f(a) = 12\sqrt{2} \gt 12$.
2. **La ligne de niveau** : $f(a) = 11$, et le gradient est orthogonal à la ligne de niveau : $12(x - 1) + 12(y - 1) = 0$, soit $x + y = 2$ (figure).
3. **La règle de la chaîne** : $g'(1) = \langle (12, 12), (1, 1) \rangle = 24$ ; en polaires, $\left(\sqrt{2}\cos\dfrac{\pi}{4}, \sqrt{2}\sin\dfrac{\pi}{4}\right) = (1, 1)$ et $\dfrac{\partial h}{\partial \theta} = -r\sin\theta\,\dfrac{\partial f}{\partial x} + r\cos\theta\,\dfrac{\partial f}{\partial y} = -12 + 12 = 0$.

::: resultat
Justes : la plus forte pente $12\sqrt{2}$ dans la direction $(1, 1)$ ; la tangente $x + y = 2$ ; $\dfrac{\partial h}{\partial \theta} = 0$ en $\left(\sqrt{2}, \dfrac{\pi}{4}\right)$.
:::

::: attention Erreur fréquente
Calculer $g'(1)$ avec une seule dérivée partielle (on trouverait $12$) : le long de $t \mapsto (t, t)$, les deux variables bougent, et $g'(t) = \dfrac{\partial f}{\partial x}(t, t) + \dfrac{\partial f}{\partial y}(t, t)$.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
