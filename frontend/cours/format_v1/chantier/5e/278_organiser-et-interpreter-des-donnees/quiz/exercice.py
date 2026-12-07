# -*- coding: utf-8 -*-
r"""Épreuve de synthèse du chapitre « Organiser et interpréter des données » (5e, notion 278).

Consigne du 2026-12-05 : en 5e, 2 quiz de cours + l'épreuve (8 questions, 25 min, parties dans l'ordre du cours).
La mangeoire du club nature (figure) : 80 oiseaux observés en cinq matinées ; mésanges 28, moineaux 22,
pinsons 16, rouges-gorges 10, merles 4 ; par matinée : 14, 19, 12, 21 et 14. Caractère qualitatif ; fréquence
des moineaux 27,5 % ; mésanges et moineaux 62,5 % ; 1 oiseau = 4,5° (mésanges 126°) ; semi-circulaire :
rouges-gorges 22,5° ; moyenne 16 oiseaux par matinée. Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Recueillir et organiser des données",
    "Effectifs et fréquences",
    "Représenter des données",
    "Calculer et interpréter une moyenne",
]
_ORG, _FRE, _REP, _MOY = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la mangeoire du club nature",
    "intro": "Une épreuve en 8 questions : lire un tableau d'effectifs, calculer des fréquences, construire des diagrammes circulaire et semi-circulaire, puis calculer et interpréter une moyenne.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Pendant cinq matinées, le club nature du collège a observé la mangeoire installée dans la cour. Chaque oiseau venu a été noté, avec son espèce. Le tableau donne le nombre d’oiseaux de chaque espèce ; le graphique, le nombre d’oiseaux venus chaque matinée (figure).""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "L’effectif total",
            "partie": _ORG,
            "enonce": r"Combien d’oiseaux le club a-t-il observés en tout ?",
            "choix": [r"$80$ oiseaux", r"$5$ oiseaux", r"$28$ oiseaux", r"$76$ oiseaux"],
            "bonne": 0,
            "explication": r"""1. **La définition** : l’effectif total est la somme des effectifs de toutes les valeurs (figure).
2. **Additionner** : $28 + 22 + 16 + 10 + 4 = 80$, sans oublier les $4$ merles.
3. **Conclure** : on obtient un effectif total de $80$ oiseaux.

::: resultat
Le club a observé $80$ oiseaux.
:::

::: attention Erreur fréquente
Confondre le nombre d’espèces ($5$) avec le nombre d’oiseaux, ou prendre le plus grand effectif ($28$) pour le total.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "La nature du caractère",
            "partie": _ORG,
            "enonce": r"Elsa affirme : « Le caractère étudié, l’espèce de l’oiseau, est un caractère quantitatif. »",
            "reponse": False,
            "explication": r"""1. **Le caractère** : c’est ce que l’on observe sur chaque oiseau, ici son espèce (figure).
2. **Ses valeurs** : mésange, moineau, pinson, rouge-gorge, merle ; ce sont des mots, pas des nombres.
3. **Conclure** : on obtient un caractère qualitatif ; Elsa se trompe.

::: resultat
Faux : l’espèce est un caractère qualitatif, car ses valeurs sont des mots.
:::

::: attention Erreur fréquente
Croire que le caractère est quantitatif parce que le tableau contient des nombres : ces nombres sont des effectifs ; les valeurs du caractère sont les noms des espèces.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La fréquence des moineaux",
            "partie": _FRE,
            "enonce": r"Quelle est la fréquence des moineaux parmi les oiseaux observés, en pourcentage ?",
            "reponses": ["27,5"],
            "nature": "nombre",
            "unite": "%",
            "acceptees": ["27,5"],
            "refusees": ["22", "0,275", "2,75"],
            "explication": r"""1. **La formule** : fréquence $= \dfrac{\text{effectif de la valeur}}{\text{effectif total}}$ (figure).
2. **Remplacer** : $\dfrac{22}{80} = 22 \div 80 = 0{,}275$.
3. **En pourcentage** : $0{,}275 = \dfrac{27{,}5}{100}$ ; on obtient $27{,}5\,\%$.

::: resultat
La fréquence des moineaux est $27{,}5\,\%$.
:::

::: attention Erreur fréquente
Donner l’effectif ($22$) au lieu de la fréquence, ou s’arrêter à $0{,}275$ sans multiplier par $100$ pour passer au pourcentage.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "Plus de la moitié ?",
            "partie": _FRE,
            "enonce": r"Selim affirme : « À elles deux, les mésanges et les moineaux représentent plus de la moitié des oiseaux observés. »",
            "reponse": True,
            "explication": r"""1. **Les deux espèces** : $28 + 22 = 50$ oiseaux (figure).
2. **La moitié du total** : $80 \div 2 = 40$, et $50 > 40$.
3. **La fréquence** : $\dfrac{50}{80} = 0{,}625 = 62{,}5\,\%$ ; on obtient plus de $50\,\%$ : Selim a raison.

::: resultat
Vrai : mésanges et moineaux font $62{,}5\,\%$ des oiseaux, plus de la moitié.
:::

::: attention Erreur fréquente
Comparer $50$ à la moitié de $100$ : la moitié se calcule sur l’effectif total, ici $80$, pas sur $100$.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Le diagramme circulaire",
            "partie": _REP,
            "enonce": r"Dans un diagramme circulaire des espèces, quel angle faut-il donner au secteur des mésanges, en degrés ?",
            "reponses": ["126"],
            "nature": "nombre",
            "unite": "°",
            "acceptees": ["126"],
            "refusees": ["28", "35", "63"],
            "explication": r"""1. **La règle** : le disque entier, $360^\circ$, représente les $80$ oiseaux ; les angles sont proportionnels aux effectifs (figure).
2. **Un oiseau** : $360^\circ \div 80 = 4{,}5^\circ$.
3. **Les mésanges** : $28 \times 4{,}5^\circ = 126^\circ$ ; on obtient un secteur de $126^\circ$.

::: resultat
Le secteur des mésanges mesure $126^\circ$.
:::

::: attention Erreur fréquente
Prendre l’effectif ($28^\circ$) ou le pourcentage ($35^\circ$) comme angle, ou utiliser $180^\circ$ au lieu de $360^\circ$ ($63^\circ$) : le disque entier fait $360^\circ$.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Le diagramme semi-circulaire",
            "partie": _REP,
            "enonce": r"Le club représente maintenant les espèces par un diagramme semi-circulaire. Quel angle faut-il donner au secteur des rouges-gorges ?",
            "choix": [r"$22{,}5^\circ$", r"$45^\circ$", r"$12{,}5^\circ$", r"$10^\circ$"],
            "bonne": 0,
            "explication": r"""1. **La règle** : le demi-disque, $180^\circ$, représente les $80$ oiseaux ; angle $=$ fréquence $\times 180^\circ$ (figure).
2. **La fréquence** : $\dfrac{10}{80} = 0{,}125$.
3. **L’angle** : $0{,}125 \times 180 = 22{,}5$ ; on obtient $22{,}5^\circ$.

::: resultat
Le secteur des rouges-gorges mesure $22{,}5^\circ$.
:::

::: attention Erreur fréquente
Multiplier par $360^\circ$ comme pour un disque entier ($45^\circ$), ou prendre le pourcentage $12{,}5$ comme angle.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "La moyenne par matinée",
            "partie": _MOY,
            "enonce": r"À l’aide du graphique, calculer le nombre moyen d’oiseaux venus par matinée.",
            "reponses": ["16"],
            "nature": "nombre",
            "unite": "oiseaux",
            "acceptees": ["16"],
            "refusees": ["16,5", "80", "20"],
            "explication": r"""1. **Lire le graphique** : $14$, $19$, $12$, $21$ et $14$ oiseaux selon les matinées (figure).
2. **La somme** : $14 + 19 + 12 + 21 + 14 = 80$, en comptant les deux matinées à $14$.
3. **Diviser par le nombre de matinées** : $80 \div 5 = 16$ ; on obtient une moyenne de $16$ oiseaux.

::: resultat
En moyenne, $16$ oiseaux sont venus par matinée.
:::

::: attention Erreur fréquente
Ne compter qu’une fois la valeur $14$ ($66 \div 4 = 16{,}5$), ou diviser par $4$ au lieu de $5$ ($80 \div 4 = 20$) : on divise par le nombre de valeurs.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Interpréter la moyenne",
            "partie": _MOY,
            "enonce": r"Cocher toutes les affirmations justes.",
            "choix": [
                r"Deux matinées ont reçu plus de $16$ oiseaux.",
                r"Une matinée a reçu exactement $16$ oiseaux.",
                r"La moyenne est comprise entre $12$ et $21$.",
                r"Si les $80$ oiseaux s’étaient répartis également, chaque matinée en aurait reçu $16$.",
                r"Sans la matinée de $21$ oiseaux, la moyenne serait encore $16$.",
            ],
            "bonnes": [0, 2, 3],
            "explication": r"""1. **Comparer à $16$** : seules les matinées de $19$ et de $21$ oiseaux dépassent $16$ ; aucune n’en a exactement $16$ (figure).
2. **Interpréter** : la moyenne est comprise entre la plus petite valeur, $12$, et la plus grande, $21$ ; c’est la part de chaque matinée si le total était partagé également : $80 \div 5 = 16$.
3. **Sans la matinée de $21$** : $59 \div 4 = 14{,}75$ ; la moyenne change ; on obtient trois affirmations justes.

::: resultat
Vraies : deux matinées ont reçu plus de $16$ oiseaux ; la moyenne est comprise entre $12$ et $21$ ; un partage égal donnerait $16$ oiseaux par matinée.
:::

::: attention Erreur fréquente
Croire que la moyenne est forcément l’une des valeurs de la série : aucune matinée n’a reçu $16$ oiseaux.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
