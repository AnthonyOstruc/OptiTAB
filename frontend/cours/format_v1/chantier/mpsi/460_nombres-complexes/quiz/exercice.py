# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Nombres complexes » (MPSI, 460).
Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Le polynôme P(z) = z³ + 6z + 20 : racine évidente −2, factorisation (z + 2)(z² − 2z + 10), racines 1 ± 3i ;
formes trigonométriques de b − a, c − a, b − c et du quotient (c − a)/(b − a) = −i ; triangle ABC rectangle
isocèle en A ; cercle circonscrit |z − 1| = 3 ; plus petit n tel que (b − a)ⁿ soit un réel négatif ; bilan
(carré ABDC, racines carrées, exponentielle, racine quatrième, rotation).
Données différentes du cours (z³ − 3z² + 4z − 2) et des exercices. Tous les nombres sont recalculés par
verif_quiz.py (sympy).
"""
PARTIES = [
    "L’ensemble $\\mathbb{C}$ et le plan complexe",
    "Conjugaison et module",
    "Nombres complexes de module 1 et trigonométrie",
    "Forme trigonométrique",
    "Équations algébriques",
    "Racines $n$-ièmes",
    "L’exponentielle complexe",
    "Nombres complexes et géométrie plane",
]
_I, _II, _III, _IV, _V, _VI, _VII, _VIII = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : les racines d'un polynôme de degré 3",
    "intro": "Une épreuve en 8 questions : une racine évidente, une factorisation, le second degré dans ℂ, des formes trigonométriques, la nature d'un triangle, son cercle circonscrit, une puissance et un bilan.",
    "duree": 25,
    "parties": [_IV, _V, _VI, _VIII],
    "contexte": r"""On considère la fonction polynomiale $P$ définie sur $\mathbb{C}$ par
$$P(z) = z^3 + 6z + 20.$$
Dans le plan complexe muni d'un repère orthonormé direct, on note $A$, $B$ et $C$ les points images des trois racines de $P$ : $A$ est sur l'axe réel et $B$ a une ordonnée strictement positive. On note $a$, $b$, $c$ leurs affixes.""",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Une racine évidente",
            "partie": _V,
            "enonce": r"Parmi les nombres suivants, lequel est une racine de $P$ ?",
            "choix": [r"$-2$", r"$2$", r"$-1$", r"$\mathrm{i}$"],
            "bonne": 0,
            "explication": r"""1. **Tester chaque candidat** : $P(-2) = (-2)^3 + 6 \times (-2) + 20 = -8 - 12 + 20 = 0$.
2. **Les autres ne conviennent pas** : $P(2) = 8 + 12 + 20 = 40$, $P(-1) = -1 - 6 + 20 = 13$ et $P(\mathrm{i}) = \mathrm{i}^3 + 6\mathrm{i} + 20 = 20 + 5\mathrm{i}$ (figure).
3. **Une seule racine réelle** : pour $x$ réel, $x \mapsto x^3 + 6x + 20$ est strictement croissante (somme de deux fonctions strictement croissantes et d'une constante) ; elle ne s'annule qu'en $-2$. Les deux autres racines ne sont donc pas réelles.

::: resultat
$P(-2) = 0$ : $a = -2$ est la racine réelle de $P$.
:::

::: attention Erreur fréquente
Écrire $(-2)^3 = 8$ : on trouve $P(-2) = 16$ et l'on écarte la bonne racine. Une puissance **impaire** d'un nombre négatif est négative.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Factoriser par z − a",
            "partie": _V,
            "enonce": r"Pour tout complexe $z$, $P(z) = (z + 2)\left(z^2 - 2z + 10\right)$.",
            "reponse": True,
            "explication": r"""1. **Le théorème de factorisation** : $-2$ est une racine de $P$, donc $P(z) = (z + 2)\left(z^2 + \beta z + \gamma\right)$ ; en développant, $(z + 2)\left(z^2 + \beta z + \gamma\right) = z^3 + (\beta + 2)z^2 + (\gamma + 2\beta)z + 2\gamma$.
2. **Identifier les coefficients** avec $P(z) = z^3 + 0z^2 + 6z + 20$ : $\beta + 2 = 0$ et $2\gamma = 20$ donnent $\beta = -2$ et $\gamma = 10$ ; la condition restante est vérifiée : $\gamma + 2\beta = 10 - 4 = 6$ (figure).
3. **Contrôle en un point** : pour $z = 1$, $P(1) = 27$ et $(1 + 2)(1 - 2 + 10) = 3 \times 9 = 27$.

::: resultat
Vrai : $P(z) = (z + 2)\left(z^2 - 2z + 10\right)$ pour tout complexe $z$.
:::

::: attention Erreur fréquente
Oublier que le coefficient de $z^2$ dans $P$ est **nul** : on écrit $\beta + 2 = 1$, et le trinôme obtenu est faux. Écrire d'abord $P(z) = z^3 + 0z^2 + 6z + 20$.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Équation du second degré dans ℂ",
            "partie": _V,
            "enonce": r"Les deux autres racines de $P$ sont les solutions de $z^2 - 2z + 10 = 0$. Elles s'écrivent $1 - \mathrm{i}\beta$ et $1 + \mathrm{i}\beta$, avec $\beta$ réel strictement positif. Que vaut $\beta$ ?",
            "nature": "nombre",
            "reponses": ["3"],
            "acceptees": ["3"],
            "refusees": ["6", "36", "9", "1"],
            "tolerance": 0,
            "placeholder": "β",
            "explication": r"""1. **Le discriminant** : $\Delta = (-2)^2 - 4 \times 1 \times 10 = -36$ : un réel strictement négatif.
2. **Une racine carrée de $\Delta$** : $\delta = 6\mathrm{i}$, car $(6\mathrm{i})^2 = -36$ ; les solutions sont $\frac{2 - 6\mathrm{i}}{2} = 1 - 3\mathrm{i}$ et $\frac{2 + 6\mathrm{i}}{2} = 1 + 3\mathrm{i}$, conjuguées comme il se doit pour des coefficients réels (figure).
3. **Contrôle par la somme et le produit** : $(1 + 3\mathrm{i}) + (1 - 3\mathrm{i}) = 2$ et $(1 + 3\mathrm{i})(1 - 3\mathrm{i}) = 1 + 9 = 10$ : ce sont bien $-\frac{b}{a}$ et $\frac{c}{a}$ pour $z^2 - 2z + 10$.

::: resultat
$\beta = 3$ : les racines de $P$ sont $a = -2$, $b = 1 + 3\mathrm{i}$ et $c = 1 - 3\mathrm{i}$.
:::

::: attention Erreur fréquente
Oublier de diviser par $2a = 2$ : on obtient $2 \pm 6\mathrm{i}$, soit $\beta = 6$. Contrôler avec le produit : $(2 + 6\mathrm{i})(2 - 6\mathrm{i}) = 40 \ne 10$.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "associer",
            "niveau": "Entraînement",
            "theme": "Formes trigonométriques",
            "partie": _IV,
            "enonce": r"On a donc $a = -2$, $b = 1 + 3\mathrm{i}$ et $c = 1 - 3\mathrm{i}$. Associer chaque complexe à sa forme trigonométrique.",
            "gauche": [r"$b - a$", r"$c - a$", r"$b - c$", r"$\dfrac{c - a}{b - a}$"],
            "droite": [
                r"$3\sqrt{2}\,\mathrm{e}^{\mathrm{i}\pi/4}$",
                r"$3\sqrt{2}\,\mathrm{e}^{-\mathrm{i}\pi/4}$",
                r"$6\,\mathrm{e}^{\mathrm{i}\pi/2}$",
                r"$\mathrm{e}^{-\mathrm{i}\pi/2}$",
            ],
            "explication": r"""1. **Les différences** : $b - a = 3 + 3\mathrm{i}$, $c - a = 3 - 3\mathrm{i}$ et $b - c = 6\mathrm{i}$ ; ce sont les affixes de $\overrightarrow{AB}$, $\overrightarrow{AC}$ et $\overrightarrow{CB}$.
2. **Module, puis angle** : $|3 + 3\mathrm{i}| = \sqrt{18} = 3\sqrt{2}$ et $3 + 3\mathrm{i} = 3\sqrt{2}\left(\frac{\sqrt{2}}{2} + \mathrm{i}\frac{\sqrt{2}}{2}\right) = 3\sqrt{2}\,\mathrm{e}^{\mathrm{i}\pi/4}$ ; son conjugué $3 - 3\mathrm{i}$ vaut $3\sqrt{2}\,\mathrm{e}^{-\mathrm{i}\pi/4}$, et $6\mathrm{i} = 6\,\mathrm{e}^{\mathrm{i}\pi/2}$ (figure).
3. **Le quotient** : on divise les modules et l'on retranche les arguments : $\frac{c - a}{b - a} = \frac{3\sqrt{2}}{3\sqrt{2}}\,\mathrm{e}^{\mathrm{i}(-\pi/4 - \pi/4)} = \mathrm{e}^{-\mathrm{i}\pi/2} = -\mathrm{i}$.

::: resultat
$b - a = 3\sqrt{2}\,\mathrm{e}^{\mathrm{i}\pi/4}$ ; $c - a = 3\sqrt{2}\,\mathrm{e}^{-\mathrm{i}\pi/4}$ ; $b - c = 6\,\mathrm{e}^{\mathrm{i}\pi/2}$ ; $\dfrac{c - a}{b - a} = \mathrm{e}^{-\mathrm{i}\pi/2}$.
:::

::: attention Erreur fréquente
Retrancher les arguments dans le mauvais ordre : $\frac{b - a}{c - a} = \mathrm{e}^{\mathrm{i}\pi/2}$ est l'**inverse** du quotient demandé. L'argument de $\frac{c - a}{b - a}$ est $\arg(c - a) - \arg(b - a)$.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Nature d'un triangle",
            "partie": _VIII,
            "enonce": r"Quelle est la nature du triangle $ABC$ ?",
            "choix": [
                r"rectangle isocèle en $A$",
                r"équilatéral",
                r"rectangle en $B$, non isocèle",
                r"isocèle en $A$, non rectangle",
            ],
            "bonne": 0,
            "explication": r"""1. **Le quotient** $\frac{c - a}{b - a} = -\mathrm{i}$ (question précédente) a pour module $1$ et pour argument $-\frac{\pi}{2}$.
2. **Traduire** : son module est $\frac{AC}{AB}$, d'où $AC = AB$ ; son argument mesure l'angle $\left(\overrightarrow{AB}, \overrightarrow{AC}\right) \equiv -\frac{\pi}{2}\ [2\pi]$ : l'angle en $A$ est droit (figure).
3. **Contrôle par les longueurs** : $AB = AC = 3\sqrt{2}$ et $BC = |b - c| = |6\mathrm{i}| = 6$ ; Pythagore : $AB^2 + AC^2 = 18 + 18 = 36 = BC^2$.

::: resultat
Le triangle $ABC$ est rectangle isocèle en $A$.
:::

::: attention Erreur fréquente
Conclure « équilatéral » dès que $AB = AC$ : il faudrait aussi $BC = AB$, or $BC = 6 \ne 3\sqrt{2}$. Un quotient égal à $\mathrm{e}^{\pm\mathrm{i}\pi/3}$ caractérise l'équilatéral, pas un quotient égal à $-\mathrm{i}$.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "ordre",
            "niveau": "Approfondissement",
            "theme": "Cercle circonscrit",
            "partie": _VIII,
            "enonce": r"On cherche le cercle $\Gamma$ qui passe par $A$, $B$ et $C$. Remettre les étapes dans l'ordre.",
            "etapes": [
                r"Le triangle $ABC$ est rectangle en $A$.",
                r"Son hypoténuse $[BC]$ est donc un diamètre de $\Gamma$.",
                r"Le centre $\Omega$ est le milieu de $[BC]$ : $\omega = \frac{b + c}{2} = 1$.",
                r"Le rayon vaut $\Omega A = |a - \omega| = |-2 - 1| = 3$.",
                r"Conclure : $\Gamma$ est l'ensemble des points $M(z)$ tels que $|z - 1| = 3$.",
            ],
            "explication": r"""1. **L'angle droit** : $ABC$ est rectangle en $A$ (question précédente) ; un triangle rectangle est inscrit dans le cercle qui a pour diamètre son hypoténuse (figure).
2. **Le centre, puis le rayon** : le centre est le milieu de $[BC]$, d'affixe $\frac{(1 + 3\mathrm{i}) + (1 - 3\mathrm{i})}{2} = 1$, et le rayon est la distance de ce centre à $A$ : $|-2 - 1| = 3$. Contrôle : $|b - 1| = |3\mathrm{i}| = 3$ et $|c - 1| = |-3\mathrm{i}| = 3$.
3. **L'équation** : le cercle de centre $\Omega(1)$ et de rayon $3$ est l'ensemble des points $M(z)$ tels que $|z - 1| = 3$, puisque $|z - 1|$ est la distance $\Omega M$.

::: resultat
$\Gamma$ est le cercle de centre $\Omega(1)$ et de rayon $3$ : $|z - 1| = 3$.
:::

::: attention Erreur fréquente
Prendre pour centre le centre de gravité, d'affixe $\frac{a + b + c}{3} = 0$ : il n'est équidistant des sommets que dans un triangle équilatéral ; ici $|a - 0| = 2$ mais $|b - 0| = \sqrt{10}$.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Puissances et arguments",
            "partie": _IV,
            "enonce": r"Quel est le plus petit entier $n \ge 1$ tel que $(b - a)^n$ soit un réel strictement négatif ?",
            "nature": "nombre",
            "reponses": ["4"],
            "acceptees": ["4"],
            "refusees": ["8", "2", "1", "3"],
            "tolerance": 0,
            "placeholder": "n",
            "explication": r"""1. **Forme trigonométrique et formule de Moivre** : $b - a = 3\sqrt{2}\,\mathrm{e}^{\mathrm{i}\pi/4}$, donc $(b - a)^n = \left(3\sqrt{2}\right)^n\mathrm{e}^{\mathrm{i}n\pi/4}$, avec $\left(3\sqrt{2}\right)^n \gt 0$.
2. **Traduire « réel strictement négatif »** : c'est un argument congru à $\pi$ modulo $2\pi$, donc $\frac{n\pi}{4} \equiv \pi\ [2\pi]$, c'est-à-dire $n \equiv 4\ [8]$ (figure).
3. **Le plus petit** : $n = 4$, et $(b - a)^4 = 324\,\mathrm{e}^{\mathrm{i}\pi} = -324$. Contrôle : $(3 + 3\mathrm{i})^2 = 9 + 18\mathrm{i} - 9 = 18\mathrm{i}$, puis $(18\mathrm{i})^2 = -324$.

::: resultat
$n = 4$ : $(b - a)^4 = -324$.
:::

::: attention Erreur fréquente
Répondre $n = 8$ : $(b - a)^8 = 104\,976$ est bien réel, mais **positif** (argument $2\pi$). Et $n = 2$ donne $18\mathrm{i}$, imaginaire pur.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Bilan",
            "partie": _VI,
            "enonce": r"Cocher les affirmations vraies.",
            "choix": [
                r"Le point $D$ d'affixe $d = 4$ est tel que $ABDC$ est un carré.",
                r"$b$ et $c$ sont les deux racines carrées de $-8 + 6\mathrm{i}$.",
                r"Les solutions de $\mathrm{e}^z = b - a$ sont les complexes $\ln\left(3\sqrt{2}\right) + \mathrm{i}\dfrac{\pi}{4} + 2\mathrm{i}k\pi$, $k \in \mathbb{Z}$.",
                r"$b$ est une racine quatrième de $28 - 96\mathrm{i}$.",
                r"$C$ est l'image de $B$ par la rotation de centre $A$ et d'angle $\dfrac{\pi}{2}$.",
            ],
            "bonnes": [0, 2, 3],
            "explication": r"""1. **Le carré** : $d - c = 4 - (1 - 3\mathrm{i}) = 3 + 3\mathrm{i} = b - a$, donc $\overrightarrow{CD} = \overrightarrow{AB}$ et $ABDC$ est un parallélogramme ; il a un angle droit en $A$ et deux côtés consécutifs égaux ($AB = AC$) : c'est un carré (vrai ; figure).
2. **Racines carrées et racine quatrième** : $b^2 = (1 + 3\mathrm{i})^2 = 1 + 6\mathrm{i} - 9 = -8 + 6\mathrm{i}$, mais $c^2 = \overline{b^2} = -8 - 6\mathrm{i}$ : les racines carrées de $-8 + 6\mathrm{i}$ sont $b$ et $-b$ (faux). Puis $b^4 = (-8 + 6\mathrm{i})^2 = 64 - 96\mathrm{i} - 36 = 28 - 96\mathrm{i}$ (vrai).
3. **Exponentielle et rotation** : $b - a = 3\sqrt{2}\,\mathrm{e}^{\mathrm{i}\pi/4}$ avec $3\sqrt{2} \gt 0$, d'où les solutions $\ln\left(3\sqrt{2}\right) + \mathrm{i}\frac{\pi}{4} + 2\mathrm{i}k\pi$ (vrai) ; enfin $c - a = -\mathrm{i}(b - a) = \mathrm{e}^{-\mathrm{i}\pi/2}(b - a)$ : la rotation de centre $A$ qui envoie $B$ sur $C$ a pour angle $-\frac{\pi}{2}$ (faux).

::: resultat
Justes : $ABDC$ est un carré pour $d = 4$ ; les solutions de $\mathrm{e}^z = b - a$ sont les $\ln\left(3\sqrt{2}\right) + \mathrm{i}\dfrac{\pi}{4} + 2\mathrm{i}k\pi$, $k \in \mathbb{Z}$ ; $b$ est une racine quatrième de $28 - 96\mathrm{i}$.
:::

::: attention Erreur fréquente
Croire que deux complexes **conjugués** sont les deux racines carrées d'un même nombre : les racines carrées d'un complexe non nul sont **opposées** ($b$ et $-b$), et $c^2$ est le conjugué de $b^2$.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
