# -*- coding: utf-8 -*-
"""Quiz 4 « Épreuve de synthèse » du chapitre « Trigonométrie » (notion 157).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Éolienne : moyeu H à 60 m, pales de 30 m ; hauteur de l'extrémité P : h(t) = 60 + 30 sin t.
300° = 5π/3 ; arc 50π ≈ 157,1 m ; h(π/6) = 75 ; h(5π/3) = 60 − 15√3 ≈ 34,0 ; 30 ≤ h ≤ 90 ;
h = 60 + 15√2 pour t = π/4 ou 3π/4 ; à 70 m côté droit : sin t = 1/3, d = 20√2 ≈ 28,3 m.
Vérifications : verif_quiz.py.
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la pale d'une éolienne",
    "intro": "Une épreuve en 7 questions : convertir, longueur d'arc, valeur remarquable, angle associé, encadrement, équation et relation fondamentale.",
    "duree": 25,
    "parties": [
        "Cercle trigonométrique et radian",
        "Cosinus et sinus d’un nombre réel",
        "Valeurs remarquables",
        "Angles associés",
    ],
    "contexte": r"""Le moyeu $H$ d'une éolienne est à $60$ m du sol et ses pales mesurent $30$ m (figure). On suit une pale : sa position est repérée par l'angle $t$, en radians, qu'elle fait avec l'horizontale, mesuré dans le sens de rotation ; au départ, $t = 0$ (pale horizontale, à droite du moyeu).

On admet que la hauteur de l'extrémité $P$ de cette pale, en mètres, est $h(t) = 60 + 30\sin t$.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Conversion en radians",
            "partie": "Cercle trigonométrique et radian",
            "enonce": r"Depuis le départ, la pale tourne de $300^\circ$. Quelle est cette mesure en radians ?",
            "choix": [r"$\dfrac{5\pi}{3}$", r"$\dfrac{3\pi}{5}$", r"$\dfrac{5\pi}{6}$", r"$\dfrac{10\pi}{3}$"],
            "bonne": 0,
            "explication": r"""1. **Méthode** : $180^\circ = \pi$ rad, donc on multiplie par $\dfrac{\pi}{180}$.
2. **Calcul** : $300 \times \dfrac{\pi}{180} = \dfrac{300\pi}{180} = \dfrac{5\pi}{3}$.
3. **Contrôle** : $300^\circ$ est un peu moins d'un tour, et $\dfrac{5\pi}{3}$ un peu moins que $2\pi$.

::: resultat
$300^\circ = \dfrac{5\pi}{3}$ rad.
:::

::: attention Erreur fréquente
Renverser la fraction ($\dfrac{3\pi}{5}$ rad, c'est $108^\circ$) ou doubler ($\dfrac{10\pi}{3}$ rad, c'est $600^\circ$).
:::""",
        },
        {
            "id": "x2",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Longueur d'arc",
            "partie": "Cercle trigonométrique et radian",
            "enonce": r"Quelle distance l'extrémité $P$ a-t-elle parcourue pendant cette rotation de $300^\circ$ ? Donner la valeur en mètres, arrondie au dixième.",
            "nature": "nombre",
            "reponses": ["157,1"],
            "placeholder": "un nombre",
            "unite": "m",
            "tolerance": 0.05,
            "acceptees": ["157,1", "50π", "50pi", "157,08"],
            "refusees": ["9000", "5,2", "314,2", "78,5", "157"],
            "explication": r"""1. **Trajectoire** : l'extrémité $P$ décrit un cercle de centre $H$ et de rayon $R = 30$ m.
2. **Formule** : un angle de $\alpha$ radians intercepte un arc de longueur $\ell = R\alpha$.
3. **Calcul** : $\ell = 30 \times \dfrac{5\pi}{3} = 50\pi$.
4. **Arrondi** : $50\pi \approx 157{,}1$ m (figure).

::: resultat
$\ell = 50\pi \approx 157{,}1$ m.
:::

::: attention Erreur fréquente
Calculer avec les degrés ($30 \times 300 = 9\,000$) ou donner l'angle en radians ($\approx 5{,}2$) au lieu de la longueur.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Valeur remarquable",
            "partie": "Valeurs remarquables",
            "enonce": r"Quelle est la hauteur de l'extrémité $P$ lorsque $t = \dfrac{\pi}{6}$ ?",
            "nature": "nombre",
            "reponses": ["75"],
            "placeholder": "un nombre",
            "unite": "m",
            "tolerance": 0,
            "acceptees": ["75", "75,0"],
            "refusees": ["60", "90", "86", "30"],
            "explication": r"""1. **Valeur remarquable** : $\sin\dfrac{\pi}{6} = \dfrac{1}{2}$.
2. **Calcul** : $h\left(\dfrac{\pi}{6}\right) = 60 + 30 \times \dfrac{1}{2} = 60 + 15 = 75$.
3. **Contrôle** : la pale est au-dessus de l'horizontale, $P$ est plus haut que le moyeu ($60$ m).

::: resultat
$h\left(\dfrac{\pi}{6}\right) = 75$ m.
:::

::: attention Erreur fréquente
Prendre $\sin\dfrac{\pi}{6} = \dfrac{\sqrt{3}}{2}$ (c'est le cosinus) : on trouverait $60 + 15\sqrt{3} \approx 86$ m.
:::""",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Angle associé",
            "partie": "Angles associés",
            "enonce": r"Quelle est la hauteur de $P$ après la rotation de $300^\circ$, c'est-à-dire pour $t = \dfrac{5\pi}{3}$ ?",
            "choix": [r"$60 - 15\sqrt{3}$ m", r"$60 + 15\sqrt{3}$ m", r"$45$ m", r"$60 - 15\sqrt{2}$ m"],
            "bonne": 0,
            "explication": r"""1. **Se ramener à une valeur remarquable** : $\dfrac{5\pi}{3} = 2\pi - \dfrac{\pi}{3}$, même point image que $-\dfrac{\pi}{3}$.
2. **Angle associé** : $\sin\dfrac{5\pi}{3} = \sin\left(-\dfrac{\pi}{3}\right) = -\sin\dfrac{\pi}{3} = -\dfrac{\sqrt{3}}{2}$.
3. **Calcul** : $h\left(\dfrac{5\pi}{3}\right) = 60 + 30 \times \left(-\dfrac{\sqrt{3}}{2}\right) = 60 - 15\sqrt{3} \approx 34{,}0$ m.
4. **Contrôle** : la pale pointe sous l'horizontale (quatrième quadrant), $P$ est plus bas que le moyeu (figure).

::: resultat
$h\left(\dfrac{5\pi}{3}\right) = 60 - 15\sqrt{3} \approx 34{,}0$ m.
:::

::: attention Erreur fréquente
Oublier le signe du sinus ($60 + 15\sqrt{3}$ m) ou utiliser $\sin\dfrac{\pi}{6} = \dfrac{1}{2}$ au lieu de $\sin\dfrac{\pi}{3}$ ($45$ m).
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "Encadrement",
            "partie": "Cosinus et sinus d’un nombre réel",
            "enonce": r"Quelle que soit la position de la pale, l'extrémité $P$ est à une hauteur comprise entre $30$ m et $90$ m.",
            "reponse": True,
            "explication": r"""1. **Encadrement du sinus** : pour tout réel $t$, $-1 \le \sin t \le 1$.
2. **Multiplier par $30$** ($30 \gt 0$, l'ordre est conservé) : $-30 \le 30\sin t \le 30$.
3. **Ajouter $60$** : $30 \le 60 + 30\sin t \le 90$.
4. **Bornes atteintes** : $h = 90$ pour $t = \dfrac{\pi}{2}$ (pale vers le haut) et $h = 30$ pour $t = \dfrac{3\pi}{2}$ (pale vers le bas).

::: resultat
Vrai : $30 \le h(t) \le 90$ pour tout $t$.
:::

::: attention Erreur fréquente
Oublier que le sinus peut être négatif et écrire $60 \le h(t) \le 90$ : la pale passe aussi sous le moyeu.
:::""",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Équation sin t = a",
            "partie": "Angles associés",
            "enonce": r"Pour quelles valeurs de $t$ dans $[0\,;2\pi[$ la hauteur de $P$ vaut-elle $60 + 15\sqrt{2}$ m (environ $81{,}2$ m) ?",
            "choix": [r"$\dfrac{\pi}{4}$", r"$\dfrac{3\pi}{4}$", r"$\dfrac{5\pi}{4}$", r"$\dfrac{7\pi}{4}$", r"$\dfrac{\pi}{3}$"],
            "bonnes": [0, 1],
            "explication": r"""1. **Équation** : $60 + 30\sin t = 60 + 15\sqrt{2} \iff \sin t = \dfrac{15\sqrt{2}}{30} = \dfrac{\sqrt{2}}{2}$.
2. **Premier point** : $\sin\dfrac{\pi}{4} = \dfrac{\sqrt{2}}{2}$.
3. **Second point** : $\sin(\pi - x) = \sin x$, donc $\sin\dfrac{3\pi}{4} = \dfrac{\sqrt{2}}{2}$.
4. **Tri** : $\dfrac{5\pi}{4}$ et $\dfrac{7\pi}{4}$ donnent $-\dfrac{\sqrt{2}}{2}$ (pale sous l'horizontale) ; $\sin\dfrac{\pi}{3} = \dfrac{\sqrt{3}}{2}$ (figure).

::: resultat
$t = \dfrac{\pi}{4}$ ou $t = \dfrac{3\pi}{4}$.
:::

::: attention Erreur fréquente
Résoudre $\cos t = \dfrac{\sqrt{2}}{2}$ au lieu de $\sin t = \dfrac{\sqrt{2}}{2}$ (on trouverait $\dfrac{\pi}{4}$ et $\dfrac{7\pi}{4}$), ou oublier la seconde solution.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Relation fondamentale",
            "partie": "Cosinus et sinus d’un nombre réel",
            "enonce": r"L'extrémité $P$ est à $70$ m de hauteur, à droite du mât (donc $\cos t \ge 0$). Quelle est la distance horizontale $d$ entre $P$ et l'axe vertical du mât ? Donner la valeur en mètres, arrondie au dixième.",
            "nature": "nombre",
            "reponses": ["28,3"],
            "placeholder": "un nombre",
            "unite": "m",
            "tolerance": 0.05,
            "acceptees": ["28,3", "20√2", "20sqrt(2)", "28,28"],
            "refusees": ["10", "30", "20", "28"],
            "explication": r"""1. **Sinus** : $60 + 30\sin t = 70 \iff \sin t = \dfrac{10}{30} = \dfrac{1}{3}$.
2. **Cosinus** : $\cos^2 t = 1 - \dfrac{1}{9} = \dfrac{8}{9}$ ; comme $\cos t \ge 0$, $\cos t = \dfrac{\sqrt{8}}{3} = \dfrac{2\sqrt{2}}{3}$.
3. **Distance** : $d = 30\cos t = 30 \times \dfrac{2\sqrt{2}}{3} = 20\sqrt{2}$.
4. **Arrondi et contrôle** : $d \approx 28{,}3$ m ; avec Pythagore dans le triangle de côtés $30$ m et $10$ m : $\sqrt{900 - 100} = \sqrt{800} = 20\sqrt{2}$ (figure).

::: resultat
$d = 20\sqrt{2} \approx 28{,}3$ m.
:::

::: attention Erreur fréquente
Écrire $\cos t = 1 - \sin t = \dfrac{2}{3}$ (d'où $20$ m) : la relation fondamentale porte sur les **carrés**, $\cos^2 t + \sin^2 t = 1$.
:::""",
            "figure_corrige": "x7_corrige",
        },
    ],
}
