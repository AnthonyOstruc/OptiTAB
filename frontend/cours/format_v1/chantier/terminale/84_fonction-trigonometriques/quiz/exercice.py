# -*- coding: utf-8 -*-
"""Quiz 4 « Épreuve de synthèse » du chapitre « Fonctions sinus et cosinus » (notion 84) : la marée dans un port.

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Modèle h(t) = 4 + 2 cos(πt/6) (en mètres, t en heures). Vérifications : verif_quiz.py.
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la marée dans un port",
    "intro": "Une épreuve type bac en 8 questions : période, dérivée, variations, extremum, inéquation sur le cercle et périodicité.",
    "duree": 25,
    "parties": [
        r"Fonctions $\sin(ax + b)$ et $\cos(ax + b)$",
        "Dérivées et variations",
        "Équations et inéquations",
        "Étude d'une fonction",
    ],
    "contexte": r"""Dans un port, la hauteur d'eau (en mètres) est modélisée, $t$ heures après minuit, par

$$h(t) = 4 + 2\cos\left(\frac{\pi t}{6}\right), \qquad t \in [0\,;24].$$

On étudie les variations de cette hauteur, puis les moments où un voilier peut entrer dans le port.""",
    "contexte_figure": "ex_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "saisie",
            "niveau": "Découverte",
            "theme": "Valeur initiale",
            "partie": "Étude d'une fonction",
            "enonce": r"Calculer $h(0)$, la hauteur d'eau à minuit (en mètres).",
            "nature": "nombre",
            "reponses": ["6"],
            "placeholder": "un nombre",
            "acceptees": ["6", "6,0", "4+2"],
            "refusees": ["4", "2", "8", "0"],
            "explication": r"""$h(0) = 4 + 2\cos 0 = 4 + 2 \times 1$.

::: resultat
$h(0) = 6$ : à minuit, il y a $6$ m d'eau.
:::

::: attention Erreur fréquente
Prendre $\cos 0 = 0$ : c'est $\sin 0$ qui vaut $0$, et $\cos 0 = 1$.
:::""",
        },
        {
            "id": "x2",
            "type": "saisie",
            "niveau": "Découverte",
            "theme": "Période",
            "partie": r"Fonctions $\sin(ax + b)$ et $\cos(ax + b)$",
            "enonce": r"Quelle est la période de la fonction $h$ (en heures) ?",
            "nature": "nombre",
            "reponses": ["12"],
            "placeholder": "un nombre",
            "acceptees": ["12", "12,0", "2pi/(pi/6)"],
            "refusees": ["6", "2pi", "24", "pi/6", "pi/3"],
            "explication": r"""$h$ est de la forme $4 + 2\cos(at)$ avec $a = \dfrac{\pi}{6}$ : sa période est

$$T = \frac{2\pi}{\frac{\pi}{6}} = 2\pi \times \frac{6}{\pi} = 12$$

::: resultat
La période est $12$ heures : le phénomène se répète toutes les $12$ h.
:::

::: attention Erreur fréquente
Répondre $2\pi$ : c'est la période de $\cos t$, pas celle de $\cos\left(\frac{\pi t}{6}\right)$.
:::""",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Dérivée",
            "partie": "Dérivées et variations",
            "enonce": r"Pour tout $t \in [0\,;24]$, $h'(t)$ est égal à :",
            "choix": [
                r"$-\dfrac{\pi}{3}\sin\left(\dfrac{\pi t}{6}\right)$",
                r"$-2\sin\left(\dfrac{\pi t}{6}\right)$",
                r"$\dfrac{\pi}{3}\sin\left(\dfrac{\pi t}{6}\right)$",
                r"$-\dfrac{\pi}{3}\cos\left(\dfrac{\pi t}{6}\right)$",
            ],
            "bonne": 0,
            "explication": r"""On applique $\big(\cos(at + b)\big)' = -a\sin(at + b)$ avec $a = \dfrac{\pi}{6}$ ; la constante $4$ a pour dérivée $0$.

$$h'(t) = 2 \times \left(-\frac{\pi}{6}\right)\sin\left(\frac{\pi t}{6}\right)$$

::: resultat
$h'(t) = -\dfrac{\pi}{3}\sin\left(\dfrac{\pi t}{6}\right)$
:::

::: attention Erreur fréquente
Oublier le facteur $\frac{\pi}{6}$ (on obtient alors $-2\sin\left(\frac{\pi t}{6}\right)$) ou le signe « $-$ » de $\cos' = -\sin$.
:::""",
        },
        {
            "id": "x4",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "Variations",
            "partie": "Dérivées et variations",
            "enonce": r"La fonction $h$ est décroissante sur $[0\,;6]$.",
            "reponse": True,
            "explication": r"""Pour $t \in [0\,;6]$, on a $\dfrac{\pi t}{6} \in [0\,;\pi]$, donc $\sin\left(\dfrac{\pi t}{6}\right) \ge 0$.

Comme $-\dfrac{\pi}{3} \lt 0$, on obtient $h'(t) \le 0$ sur $[0\,;6]$.

::: resultat
Vrai : $h$ est décroissante sur $[0\,;6]$ (la mer descend de minuit à $6$ h).
:::

::: attention Erreur fréquente
Lire le signe de $\sin$ sans tenir compte du facteur négatif $-\frac{\pi}{3}$ : $h'$ a le signe **contraire** de $\sin\left(\frac{\pi t}{6}\right)$.
:::""",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Minimum",
            "partie": "Étude d'une fonction",
            "enonce": r"Quelle est la hauteur d'eau minimale (à marée basse), en mètres ?",
            "nature": "nombre",
            "reponses": ["2"],
            "placeholder": "un nombre",
            "acceptees": ["2", "2,0", "4-2"],
            "refusees": ["6", "4", "0", "-2"],
            "explication": r"""$h$ décroît sur $[0\,;6]$ puis croît sur $[6\,;12]$ ($h' \ge 0$, car $\sin\left(\frac{\pi t}{6}\right) \le 0$ quand $\frac{\pi t}{6} \in [\pi\,;2\pi]$) : le minimum est atteint en $t = 6$.

$$h(6) = 4 + 2\cos\pi = 4 - 2$$

On le retrouve directement : $\cos$ vaut au minimum $-1$, donc $h(t) \ge 4 - 2$.

::: resultat
La hauteur minimale est $2$ m, à $6$ h (et à $18$ h).
:::

::: attention Erreur fréquente
Donner l'instant ($6$ h) au lieu de la hauteur ($2$ m), ou répondre $0$ en pensant que la mer se vide.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Inéquation",
            "partie": "Équations et inéquations",
            "enonce": r"Un voilier ne peut entrer dans le port que si la hauteur d'eau est **d'au moins $5$ m**. Sur $[0\,;12]$, $h(t) \ge 5$ équivaut à :",
            "choix": [
                r"$t \in [0\,;2] \cup [10\,;12]$",
                r"$t \in [2\,;10]$",
                r"$t \in [0\,;2]$",
                r"$t \in [0\,;4] \cup [8\,;12]$",
            ],
            "bonne": 0,
            "explication": r"""$$
\begin{aligned}
h(t) \ge 5 &\iff 2\cos\left(\frac{\pi t}{6}\right) \ge 1 \\
&\iff \cos\left(\frac{\pi t}{6}\right) \ge \frac{1}{2}
\end{aligned}
$$

On pose $u = \dfrac{\pi t}{6}$ : quand $t$ parcourt $[0\,;12]$, $u$ parcourt $[0\,;2\pi]$. Sur le cercle, $\cos u \ge \frac{1}{2}$ pour $u \in \left[0\,;\frac{\pi}{3}\right] \cup \left[\frac{5\pi}{3}\,;2\pi\right]$.

On revient à $t = \dfrac{6u}{\pi}$ : $u = \frac{\pi}{3}$ donne $t = 2$ et $u = \frac{5\pi}{3}$ donne $t = 10$.

::: resultat
$h(t) \ge 5 \iff t \in [0\,;2] \cup [10\,;12]$
:::

::: attention Erreur fréquente
Oublier le second morceau : sur un tour complet, $\cos u \ge \frac{1}{2}$ correspond à **deux** intervalles de $[0\,;2\pi]$, au début et à la fin.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Durée sur 24 h",
            "partie": "Étude d'une fonction",
            "enonce": r"Sur l'ensemble de la journée ($t \in [0\,;24]$), pendant combien d'heures **au total** le voilier peut-il entrer dans le port ?",
            "nature": "nombre",
            "reponses": ["8"],
            "placeholder": "un nombre d'heures",
            "acceptees": ["8", "8,0", "2+4+2"],
            "refusees": ["4", "6", "2", "12", "16"],
            "explication": r"""$h$ est périodique de période $12$ : sur $[12\,;24]$, on retrouve les mêmes intervalles décalés de $12$ h, soit $[12\,;14] \cup [22\,;24]$.

Sur $[0\,;24]$ : $h(t) \ge 5 \iff t \in [0\,;2] \cup [10\,;14] \cup [22\,;24]$.

$$2 + 4 + 2 = 8$$

::: resultat
Le voilier peut entrer pendant $8$ heures au total sur la journée.
:::

::: attention Erreur fréquente
Compter seulement $[0\,;12]$ ($4$ h) : la journée contient **deux** périodes.
:::""",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Synthèse",
            "partie": "Étude d'une fonction",
            "enonce": r"Cocher les affirmations **vraies**.",
            "choix": [
                r"Pour tout $t \in [0\,;12]$, $h(t + 12) = h(t)$.",
                r"Après minuit, la marée haute suivante a lieu à midi ($t = 12$).",
                r"$h(3) = 4$.",
                r"La hauteur d'eau dépasse $6$ m à certains moments.",
                r"La mer monte ou descend le plus vite à $t = 6$.",
            ],
            "bonnes": [0, 1, 2],
            "explication": r"""- $h(t + 12) = 4 + 2\cos\left(\frac{\pi t}{6} + 2\pi\right) = h(t)$ : période $12$.
- Le maximum $6$ m est atteint quand $\cos\left(\frac{\pi t}{6}\right) = 1$, soit $t = 0$, $12$ ou $24$.
- $h(3) = 4 + 2\cos\frac{\pi}{2} = 4 + 0 = 4$.
- $\cos \le 1$, donc $h(t) \le 6$ : jamais plus de $6$ m.
- La vitesse de variation est $h'(t)$ ; or $h'(6) = -\frac{\pi}{3}\sin\pi = 0$ : à $6$ h, la mer est **étale** (basse mer). La variation est la plus rapide quand $\left|\sin\left(\frac{\pi t}{6}\right)\right| = 1$, à $3$ h et à $9$ h.

::: resultat
Vraies : $h(t + 12) = h(t)$, la marée haute suivante est à midi, et $h(3) = 4$.
:::

::: attention Erreur fréquente
Confondre extremum et variation rapide : en un minimum, la dérivée est **nulle**, la mer ne bouge presque plus.
:::""",
        },
    ],
}
