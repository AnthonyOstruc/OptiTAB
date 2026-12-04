# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Ondes mécaniques » (notion 494).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
La chasse d'une chauve-souris : cris ultrasonores (9 périodes en 0,20 ms, soit 45 kHz), célérité 340 m/s, écho reçu
12 ms puis 10 ms après l'émission, moustique de 3 mm, programme Python des distances d'après les durées d'écho.
Vérifications : verif_quiz.py.
"""

_OP = "Onde mécanique progressive"
_CR = "Célérité et retard"
_PS = "Ondes périodiques sinusoïdales"
_PY = "Ondes et programmation"

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la chasse d'une chauve-souris",
    "intro": "Une épreuve en 8 questions : nature des ultrasons, écho et distance d'une proie, fréquence lue sur un enregistrement, longueur d'onde, taille des proies détectables, programme Python.",
    "duree": 30,
    "parties": [_OP, _CR, _PS, _PY],
    "contexte": r"""La nuit, une chauve-souris chasse par **écholocation** : elle émet de brefs cris ultrasonores et capte les échos renvoyés par ses proies (figure). Un microphone a enregistré l'un de ses cris : on y compte $9$ périodes en $0{,}20$ ms.

Données : célérité des ultrasons dans l'air : $v = 340\ \mathrm{m \cdot s^{-1}}$ ; on néglige le déplacement de la chauve-souris et de sa proie pendant la durée d'un aller-retour.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "La nature des ultrasons",
            "partie": _OP,
            "enonce": r"De quelle nature sont les ultrasons émis par la chauve-souris ?",
            "choix": [
                "Une onde lumineuse, invisible pour l'œil humain",
                "Une onde mécanique longitudinale, comme le son audible",
                "Une onde mécanique transversale, comme les vagues",
                "Un courant d'air qui se déplace jusqu'à la proie",
            ],
            "bonne": 1,
            "explication": r"""1. **Ultrasons** : ce sont des sons de fréquence supérieure à $20$ kHz, inaudibles pour l'être humain ; ils se propagent comme le son.
2. **Onde mécanique** : il s'agit d'une suite de compressions et de dilatations de l'air, qui a besoin d'un milieu matériel.
3. **Longitudinale** : les tranches d'air oscillent parallèlement à la direction de propagation ; l'air, lui, ne voyage pas jusqu'à la proie (figure).

::: resultat
Une onde mécanique longitudinale.
:::

::: attention Erreur fréquente
Croire que l'air se déplace de la chauve-souris jusqu'à la proie : chaque tranche d'air oscille sur place ; c'est l'énergie qui se propage.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Des ultrasons dans le vide ?",
            "partie": _OP,
            "enonce": r"Dans le vide, les ultrasons de la chauve-souris atteindraient leur cible encore plus vite, sans air pour les freiner.",
            "reponse": False,
            "explication": r"""1. **Onde mécanique** : les ultrasons se propagent de proche en proche, chaque tranche d'air poussant la suivante.
2. **Dans le vide** : il n'y a plus de matière pour transmettre la perturbation.
3. **Conclusion** : les ultrasons ne se propagent pas du tout dans le vide ; la chauve-souris ne pourrait pas chasser par écholocation (figure).

::: resultat
Faux : une onde mécanique ne se propage pas dans le vide.
:::

::: attention Erreur fréquente
Confondre avec la lumière, qui se propage dans le vide : ce n'est pas une onde mécanique.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "La distance d'un papillon de nuit",
            "partie": _CR,
            "enonce": r"L'écho renvoyé par un papillon de nuit revient $12$ ms après l'émission du cri. À quelle distance de la chauve-souris se trouve le papillon ?",
            "choix": [r"$4{,}1$ m", r"$2{,}0$ m", r"$28$ m", r"$0{,}020$ m"],
            "bonne": 1,
            "explication": r"""1. **Aller-retour** : pendant $\Delta t = 12$ ms $= 0{,}012$ s, les ultrasons vont jusqu'au papillon puis reviennent : ils parcourent $2 d$.
2. **Relation** : $2 d = v \times \Delta t = 340 \times 0{,}012 \approx 4{,}1$ m.
3. **Distance** : $d \approx 2{,}0$ m (figure).

::: resultat
Le papillon est à environ $2{,}0$ m.
:::

::: attention Erreur fréquente
Oublier l'aller-retour : $340 \times 0{,}012 \approx 4{,}1$ m est le trajet total des ultrasons, deux fois la distance cherchée.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La fréquence du cri",
            "partie": _PS,
            "enonce": r"D'après l'enregistrement ($9$ périodes en $0{,}20$ ms), quelle est la fréquence du cri ? Donner le résultat en kilohertz.",
            "nature": "nombre",
            "reponses": ["45"],
            "acceptees": ["45", "45,0"],
            "refusees": ["0,045", "4,5", "22", "22,2"],
            "tolerance": 0.5,
            "unite": "kHz",
            "placeholder": "fréquence",
            "explication": r"""1. **Période** : $9 T = 0{,}20$ ms, donc $T = \dfrac{0{,}20}{9} \approx 0{,}022$ ms $\approx 2{,}2 \times 10^{-5}$ s (figure).
2. **Fréquence** : $f = \dfrac{1}{T} = \dfrac{9}{0{,}20 \times 10^{-3}} = 45\,000$ Hz.
3. **Conversion** : $f = 45$ kHz, bien au-delà de $20$ kHz : ce sont des ultrasons.

::: resultat
$f = 45$ kHz.
:::

::: attention Erreur fréquente
Donner la période ($0{,}022$ ms, soit $22$ microsecondes) au lieu de la fréquence : il faut ensuite calculer $f = \dfrac{1}{T}$.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La longueur d'onde du cri",
            "partie": _PS,
            "enonce": r"Quelle est la longueur d'onde de ces ultrasons dans l'air ? Donner le résultat en millimètres.",
            "nature": "nombre",
            "reponses": ["7,6"],
            "acceptees": ["7,6", "7,56"],
            "refusees": ["0,0076", "132", "15", "15,1"],
            "tolerance": 0.05,
            "unite": "mm",
            "placeholder": "longueur d'onde",
            "explication": r"""1. **Relation** : $\lambda = \dfrac{v}{f}$, avec $f = 45\,000$ Hz.
2. **Calcul** : $\lambda = \dfrac{340}{45\,000} \approx 7{,}6 \times 10^{-3}$ m.
3. **Conversion** : $\lambda \approx 7{,}6$ mm (figure).

::: resultat
$\lambda \approx 7{,}6$ mm.
:::

::: attention Erreur fréquente
Calculer $\dfrac{f}{v} \approx 132$ : ce nombre n'est pas une longueur ; $\lambda = \dfrac{v}{f}$ s'exprime bien en mètres.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "La chauve-souris se rapproche",
            "partie": _CR,
            "enonce": r"Un peu plus tard, l'écho du papillon revient $10$ ms après l'émission. Quelles affirmations sont justes ?",
            "choix": [
                r"Le papillon est maintenant à environ $1{,}7$ m",
                r"La distance a diminué d'environ $0{,}34$ m",
                "Les ultrasons vont plus vite à l'aller qu'au retour",
                "Pour une proie deux fois plus éloignée, l'écho reviendrait deux fois plus tard",
                "L'écho revient plus tôt parce que les ultrasons accélèrent à l'approche de la proie",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""1. **Nouvelle distance** : $d' = \dfrac{v \times \Delta t'}{2} = \dfrac{340 \times 0{,}010}{2} = 1{,}7$ m : juste.
2. **Variation** : $2{,}04 - 1{,}70 = 0{,}34$ m : juste (figure).
3. **Proportionnalité** : $\Delta t = \dfrac{2 d}{v}$ est proportionnelle à $d$ : distance doublée, durée doublée : juste.
4. **Célérité** : elle ne dépend que du milieu, l'air, identique à l'aller et au retour, et ne change pas à l'approche de la proie : les deux autres affirmations sont fausses.

::: resultat
Justes : $d' \approx 1{,}7$ m, rapprochement de $0{,}34$ m, durée proportionnelle à la distance.
:::

::: attention Erreur fréquente
Attribuer un écho plus rapide à des ultrasons plus rapides : la célérité est fixée par le milieu ; c'est la distance qui a diminué.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Détecter un moustique",
            "partie": _PS,
            "enonce": r"On admet qu'une proie n'est bien détectée que si sa taille est au moins de l'ordre de la longueur d'onde des ultrasons. Avec ses cris à $45$ kHz, la chauve-souris peut-elle bien repérer un moustique de $3$ mm ?",
            "choix": [
                "Oui : les ultrasons vont beaucoup plus vite que le moustique",
                "Oui : il lui suffit de crier plus fort",
                r"Non : $\lambda \approx 7{,}6$ mm dépasse la taille du moustique ; il faudrait $\lambda \approx 3$ mm, soit une fréquence d'environ $110$ kHz",
                r"Non : il lui faudrait des cris de fréquence plus basse, vers $20$ kHz",
            ],
            "bonne": 2,
            "explication": r"""1. **Comparaison** : $\lambda \approx 7{,}6$ mm est plus de deux fois plus grande que le moustique ($3$ mm) : la détection est mauvaise.
2. **Fréquence nécessaire** : pour $\lambda = 3$ mm, $f = \dfrac{v}{\lambda} = \dfrac{340}{3 \times 10^{-3}} \approx 1{,}1 \times 10^{5}$ Hz $\approx 110$ kHz.
3. **Sens** : plus la fréquence est élevée, plus la longueur d'onde est courte et plus les petites proies sont visibles ; l'intensité du cri ne change pas $\lambda$ (figure).

::: resultat
Non : il faudrait des cris d'environ $110$ kHz.
:::

::: attention Erreur fréquente
Croire qu'une fréquence plus basse aide : elle allonge la longueur d'onde ($17$ mm à $20$ kHz) et rend les petites proies encore moins détectables.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Les distances calculées en Python",
            "partie": _PY,
            "enonce": r"""Ce programme calcule la distance du papillon d'après trois durées d'écho successives, en millisecondes.

```python
v = 340
echos = [12.0, 10.0, 8.2]
for t in echos:
    d = v * t * 1e-3 / 2
    print(t, round(d, 2))
```

Il affiche `12.0 2.04`, `10.0 1.7` et `8.2 1.39`. Quel est le rôle de `* 1e-3 / 2` ?""",
            "choix": [
                "Convertir la durée en secondes, puis tenir compte de l'aller-retour",
                "Convertir la célérité en kilomètres par seconde, puis faire une moyenne",
                "Diviser par la fréquence du cri",
                "Arrondir la distance au millimètre",
            ],
            "bonne": 0,
            "explication": r"""1. **Conversion** : `t` est en millisecondes ; `t * 1e-3` donne la durée en secondes, puisque $1$ ms $= 10^{-3}$ s.
2. **Aller-retour** : `v * t * 1e-3` est le trajet total des ultrasons, $2 d$ ; la division par `2` donne la distance $d$.
3. **Lecture** : les distances affichées diminuent, $2{,}04$ m, $1{,}7$ m puis $1{,}39$ m : la chauve-souris se rapproche de sa proie (figure).

::: resultat
`* 1e-3` convertit les millisecondes en secondes ; `/ 2` tient compte de l'aller-retour.
:::

::: attention Erreur fréquente
Oublier `1e-3` : le programme afficherait des distances mille fois trop grandes, plus de $2$ km pour le premier écho.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
