# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « États et changements d'état de la matière » (PC 3e, notion 516).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
La glace minute du chef Hugo : azote liquide (corps pur, fusion −210 °C, ébullition −196 °C ; 1,0 L de liquide = 808 g,
qui donne environ 700 L de gaz à 20 °C) versé sur une crème ; 0,25 L versés → 202 g de gaz, environ 175 L.
Les cinq parties du cours. Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Les trois états de la matière",
    "Le modèle particulaire",
    "Les six changements d’état",
    "Température de changement d’état : corps pur ou mélange",
    "Ce qui se conserve et ce qui change",
]
_ETATS, _MODELE, _CHANG, _TEMP, _CONS = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la glace minute du chef Hugo",
    "intro": "Une épreuve en 8 questions : états, modèle particulaire, changements d’état, températures et conservation de la masse.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Le chef Hugo prépare une « glace minute ». Il verse de l’azote liquide, conservé dans une bouteille isotherme, sur une crème à la vanille qu’il mélange dans un bol. La crème durcit en quelques secondes et l’azote disparaît en bouillonnant ; un nuage blanc se forme au-dessus du bol et du givre se dépose sur l’extérieur du bol. La cuisine est à $20$ °C.

L’azote est un corps pur ; ses données sont dans le tableau (figure).""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "L’azote liquide dans le bol",
            "partie": _ETATS,
            "enonce": r"Hugo verse l’azote liquide de la bouteille isotherme dans le bol. Que garde l’azote liquide ?",
            "choix": [
                r"Son volume, mais pas sa forme : il prend la forme du bol.",
                r"Sa forme et son volume.",
                r"Ni sa forme ni son volume : il occupe tout le bol.",
                r"Sa forme, mais pas son volume.",
            ],
            "bonne": 0,
            "explication": r"""1. **Les propriétés des trois états** : solide, forme et volume propres ; liquide, volume propre seulement ; gaz, ni l’un ni l’autre (figure).
2. **L’azote est liquide** : il garde son volume, mais il prend la forme de la bouteille, puis celle du bol.
3. **Les autres réponses** : garder sa forme, c’est le propre d’un solide ; occuper tout l’espace disponible, celui d’un gaz.

::: resultat
L’azote liquide garde son volume mais prend la forme du bol.
:::

::: attention Erreur fréquente
Croire qu’un liquide n’a pas de volume propre parce qu’il « coule » : il change de forme, pas de volume.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Le nuage blanc",
            "partie": _ETATS,
            "enonce": r"Affirmation : « Le nuage blanc qui se forme au-dessus du bol est de l’azote gazeux. »",
            "reponse": False,
            "explication": r"""1. **Un gaz est invisible** : comme la vapeur d’eau, l’azote gazeux ne se voit pas (figure).
2. **Ce que l’on voit** : l’air de la cuisine contient de la vapeur d’eau ; refroidie par l’azote très froid, elle forme de fines gouttelettes d’eau, qui forment le nuage blanc.
3. **Conclure** : le nuage est fait d’eau, pas d’azote gazeux ; l’affirmation est fausse.

::: resultat
Faux : le nuage blanc est formé de fines gouttelettes d’eau ; l’azote gazeux est invisible.
:::

::: attention Erreur fréquente
Appeler « vapeur » ou « gaz » une fumée blanche que l’on voit : un gaz est invisible, ce que l’on voit, ce sont des gouttelettes.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "L’azote gazeux vu de près",
            "partie": _MODELE,
            "enonce": r"Quelle description correspond, avec le modèle particulaire, à l’azote gazeux qui s’échappe du bol ?",
            "choix": [
                r"Des particules éloignées et désordonnées, qui se déplacent dans toute la cuisine.",
                r"Des particules rapprochées et désordonnées, qui glissent les unes sur les autres.",
                r"Des particules rapprochées et rangées, qui vibrent sur place.",
                r"Des particules plus grosses que celles de l’azote liquide.",
            ],
            "bonne": 0,
            "explication": r"""1. **Repérer l’état** : l’azote qui s’échappe est un gaz (figure).
2. **Le modèle du gaz** : particules éloignées les unes des autres, en désordre, qui se déplacent dans tout l’espace disponible.
3. **Les autres descriptions** : rapprochées et désordonnées, c’est un liquide ; rapprochées et rangées, un solide ; les particules, elles, restent les mêmes d’un état à l’autre.

::: resultat
Particules éloignées et désordonnées, qui se déplacent dans toute la cuisine.
:::

::: attention Erreur fréquente
Penser que les particules grossissent quand la matière devient gazeuse : ce sont les mêmes particules, seulement plus éloignées.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "associer",
            "niveau": "Entraînement",
            "theme": "Quatre changements d’état en cuisine",
            "partie": _CHANG,
            "enonce": r"Associer chaque phénomène de la recette à son changement d’état.",
            "gauche": [
                r"L’azote liquide devient gazeux dans le bol.",
                r"La crème liquide durcit en glace.",
                r"Du givre se dépose sur l’extérieur du bol, à partir de la vapeur d’eau de l’air.",
                r"La glace fond dans la bouche.",
            ],
            "droite": [r"Vaporisation", r"Solidification", r"Condensation", r"Fusion"],
            "explication": r"""1. **Repérer l’état de départ et l’état d’arrivée** de chaque phénomène (figure).
2. **Liquide → gaz** : vaporisation ; **liquide → solide** : solidification.
3. **Gaz → solide**, sans passer par le liquide : condensation (le givre) ; **solide → liquide** : fusion.

::: resultat
Azote qui devient gaz : vaporisation ; crème qui durcit : solidification ; givre : condensation ; glace qui fond : fusion.
:::

::: attention Erreur fréquente
Appeler « liquéfaction » la formation du givre : la vapeur d’eau devient directement solide, c’est une condensation.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "L’azote à −200 °C",
            "partie": _TEMP,
            "enonce": r"Dans la bouteille isotherme, l’azote est à $-200$ °C. Dans quel état est-il ?",
            "choix": [r"Liquide", r"Solide", r"Gazeux", r"À la fois solide et liquide"],
            "bonne": 0,
            "explication": r"""1. **Comparer à la température de fusion** : $-200$ °C est au-dessus de $-210$ °C, donc l’azote n’est pas solide (figure).
2. **Comparer à la température d’ébullition** : $-200$ °C est en dessous de $-196$ °C, donc il n’est pas gazeux.
3. **Conclure** : entre la fusion et l’ébullition, l’azote est liquide.

::: resultat
À $-200$ °C, l’azote est liquide.
:::

::: attention Erreur fréquente
Se tromper dans l’ordre des nombres négatifs : $-200$ est plus grand que $-210$ et plus petit que $-196$.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "L’azote selon la température",
            "partie": _TEMP,
            "enonce": r"À l’aide du tableau, cocher les affirmations justes.",
            "choix": [
                r"À $-215$ °C, l’azote est solide.",
                r"À $-205$ °C, l’azote est liquide.",
                r"Pendant l’ébullition, à $-196$ °C, l’azote liquide et l’azote gazeux coexistent.",
                r"À $-100$ °C, l’azote est liquide.",
                r"Pendant l’ébullition, la température de l’azote liquide monte peu à peu de $-196$ °C à $20$ °C.",
            ],
            "bonnes": [0, 1, 2],
            "explication": r"""1. **Placer chaque température** sur l’axe : en dessous de $-210$ °C, solide ; entre $-210$ °C et $-196$ °C, liquide ; au-dessus de $-196$ °C, gaz (figure). Donc $-215$ °C : solide (vrai) ; $-205$ °C : liquide (vrai).
2. **Le palier d’un corps pur** : pendant l’ébullition, les deux états coexistent (vrai) et la température reste constante, à $-196$ °C ; elle ne monte pas peu à peu (faux).
3. **$-100$ °C** est au-dessus de $-196$ °C : l’azote y est gazeux (faux).

::: resultat
Vraies : à $-215$ °C, solide ; à $-205$ °C, liquide ; pendant l’ébullition, liquide et gaz coexistent.
:::

::: attention Erreur fréquente
Croire que $-100$ °C est « très froid », donc que l’azote y est liquide : on compare toujours aux températures de changement d’état du corps.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "La masse d’azote gazeux",
            "partie": _CONS,
            "enonce": r"Hugo verse $0{,}25$ L d’azote liquide. Quand tout cet azote s’est vaporisé, quelle masse d’azote gazeux, en grammes, s’est répandue dans la cuisine ?",
            "nature": "nombre",
            "reponses": ["202"],
            "acceptees": ["202"],
            "refusees": ["808", "250", "175", "0"],
            "placeholder": "masse en g",
            "explication": r"""1. **La masse du liquide versé** : $1{,}0$ L d’azote liquide a une masse de $808$ g, donc $0{,}25$ L ont une masse de $0{,}25 \times 808 = 202$ g (figure).
2. **La masse se conserve** lors d’un changement d’état : ce sont les mêmes particules, aussi nombreuses.
3. **Conclure** : l’azote gazeux a la même masse que l’azote liquide versé.

::: resultat
$202$ g d’azote gazeux se sont répandus dans la cuisine.
:::

::: attention Erreur fréquente
Penser que l’azote « disparaît » parce qu’on ne le voit plus : il est devenu un gaz invisible, de même masse.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Un volume énorme",
            "partie": _CONS,
            "enonce": r"Les $0{,}25$ L d’azote liquide donnent environ $0{,}25 \times 700 = 175$ L de gaz. Comment l’expliquer ?",
            "choix": [
                r"La masse reste $202$ g : les particules, aussi nombreuses, sont beaucoup plus éloignées les unes des autres.",
                r"La masse est multipliée par $700$, comme le volume.",
                r"La masse diminue, car un gaz est plus léger qu’un liquide.",
                r"De nouvelles particules apparaissent pour remplir les $175$ L.",
            ],
            "bonne": 0,
            "explication": r"""1. **Ce qui se conserve** : la masse, $202$ g, car les particules sont les mêmes et aussi nombreuses (figure).
2. **Ce qui change** : leur disposition ; dans le liquide, elles se touchent ; dans le gaz, elles sont très éloignées, avec beaucoup de vide entre elles.
3. **Conclure** : le volume est multiplié par environ $700$, alors que la masse ne change pas.

::: resultat
La masse reste $202$ g ; le volume augmente parce que les particules s’éloignent les unes des autres.
:::

::: attention Erreur fréquente
Croire que la masse suit le volume : lors d’un changement d’état, le volume peut changer beaucoup, la masse jamais.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
