# -*- coding: utf-8 -*-
r"""Épreuve de synthèse du chapitre « Dissolution, solubilité et miscibilité » (physique-chimie 5e, notion 552).

Consigne du 2026-12-05 : en 5e, 2 quiz de cours + l'épreuve (8 questions, 25 min, parties dans l'ordre du cours).
Mathis prépare des olives en saumure : 1,5 L d'eau (1 500 g) et 120 g de gros sel, puis une fine couche d'huile d'olive
sur la saumure du bocal. Données : solubilité du sel à 20 °C, 360 g/L ; 1 mL de saumure ≈ 1,05 g (120 g de sel dans
1 500 g d'eau, soit 7,4 % en masse : 1,05 g/mL à 20 °C) ; 1 mL d'huile d'olive ≈ 0,91 g. Recette hypothétique de la
grand-mère : 600 g de sel pour 1,5 L, soit 600 − 540 = 60 g au fond. Le sel fond vers 801 °C.
Sept parties du cours, dans l'ordre (la dernière deux fois). Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Dissoudre un solide dans un liquide",
    "La masse se conserve",
    "Saturation et solubilité",
    "Dissoudre plus vite",
    "Ne pas confondre dissolution et fusion",
    "Mélanger deux liquides",
    "Les erreurs à éviter",
]
_DIS, _MAS, _SAT, _VIT, _FUS, _LIQ, _ERR = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : les olives en saumure",
    "intro": "Une épreuve en 8 questions : nommer une solution, calculer sa masse, prévoir ce qui reste au fond, dissoudre plus vite, distinguer dissolution et fusion, prévoir la place de l’huile et corriger les erreurs classiques.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Mathis prépare des olives en saumure avec sa grand-mère. Dans une jatte, il verse $1{,}5$ L d’eau froide, soit $1~500$ g, puis $120$ g de gros sel, et remue. Il mettra ensuite les olives dans un bocal, les recouvrira de saumure, puis versera par-dessus une fine couche d’huile d’olive (figure). Données : à $20$ °C, on peut dissoudre au plus $360$ g de sel dans $1$ L d’eau ; $1$ mL de saumure a une masse d’environ $1{,}05$ g ; $1$ mL d’huile d’olive, d’environ $0{,}91$ g.""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "La saumure limpide",
            "partie": _DIS,
            "enonce": r"Une fois le sel dissous, on ne le voit plus : la saumure est limpide et incolore. Comment la décrire ?",
            "choix": [r"C’est une solution aqueuse : un mélange homogène d’eau et de sel dissous.",
                      r"C’est un corps pur, puisqu’on ne voit plus le sel.",
                      r"C’est un mélange hétérogène, puisqu’elle contient deux substances.",
                      r"C’est un solvant, puisque le sel y a disparu."],
            "bonne": 0,
            "explication": r"""1. **Les mots** : le sel, que l’on dissout, est le soluté ; l’eau, qui le reçoit, est le solvant ; le mélange obtenu est une solution (figure).
2. **L’aspect** : on ne distingue qu’une seule partie, limpide : c’est un mélange homogène ; comme le solvant est l’eau, la solution est aqueuse.
3. **Écarter les pièges** : la saumure contient deux substances, ce n’est donc pas un corps pur ; un mélange de deux substances peut être homogène.

::: resultat
La saumure est une solution aqueuse, un mélange homogène d’eau et de sel dissous.
:::

::: attention Erreur fréquente
Croire qu’une solution limpide est un corps pur : le sel dissous est invisible, mais il est toujours là.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "saisie",
            "niveau": "Découverte",
            "theme": "La masse de la saumure",
            "partie": _MAS,
            "enonce": r"Une fois tout le sel dissous, quelle est la masse de la saumure obtenue dans la jatte, en g ?",
            "reponses": ["1620"],
            "nature": "nombre",
            "unite": "g",
            "acceptees": ["1620", "1 620"],
            "refusees": ["1500", "120", "1380"],
            "explication": r"""1. **La règle** : lors d’une dissolution, la masse se conserve : masse de la solution $=$ masse du solvant $+$ masse du soluté (figure).
2. **Calculer** : $1~500 + 120 = 1~620$ g.
3. **Vérifier** : le sel ne se voit plus, mais il est toujours là : on le retrouverait en faisant évaporer l’eau.

::: resultat
La saumure a une masse de $1~620$ g.
:::

::: attention Erreur fréquente
Répondre $1~500$ g, comme si le sel avait disparu : sa masse compte toujours.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La recette très salée",
            "partie": _SAT,
            "enonce": r"La grand-mère de Mathis se souvient d’une recette bien plus salée : $600$ g de sel pour les mêmes $1{,}5$ L d’eau, à $20$ °C. Avec cette recette, quelle masse de sel resterait au fond de la jatte, en g ?",
            "reponses": ["60"],
            "nature": "nombre",
            "unite": "g",
            "acceptees": ["60"],
            "refusees": ["540", "240", "0"],
            "explication": r"""1. **La masse maximale** : masse maximale $=$ solubilité $\times$ volume, soit $360 \times 1{,}5 = 540$ g de sel dans $1{,}5$ L d’eau (figure).
2. **Comparer** : $600$ g $> 540$ g : tout le sel ne peut pas se dissoudre, la saumure serait saturée.
3. **Ce qui reste** : $600 - 540 = 60$ g de sel resteraient au fond.

::: resultat
Il resterait $60$ g de sel au fond de la jatte.
:::

::: attention Erreur fréquente
Calculer $600 - 360 = 240$ g : $360$ g est la masse maximale pour $1$ L ; ici, il y a $1{,}5$ L d’eau.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "multi",
            "niveau": "Entraînement",
            "theme": "Le gros sel est lent",
            "partie": _VIT,
            "enonce": r"Dans l’eau froide, le gros sel se dissout lentement. Cocher toutes les façons de le dissoudre plus vite.",
            "choix": [
                r"Remuer l’eau avec une cuillère.",
                r"Remplacer le gros sel par la même masse de sel fin.",
                r"Utiliser de l’eau tiède plutôt que de l’eau froide.",
                r"Verser davantage de sel dans la jatte.",
                r"Mettre la jatte d’eau au réfrigérateur avant de remuer.",
            ],
            "bonnes": [0, 1, 2],
            "explication": r"""1. **Les trois moyens** : agiter, chauffer le solvant et utiliser le solide en grains fins plutôt qu’en gros morceaux accélèrent la dissolution (figure).
2. **Écarter les pièges** : ajouter du sel ne fait pas aller plus vite, il y a seulement plus de sel à dissoudre ; l’eau refroidie au réfrigérateur ralentit la dissolution.
3. **Retenir** : ces moyens font aller plus vite, mais ne permettent pas de dissoudre davantage.

::: resultat
Vraies : remuer avec une cuillère ; remplacer le gros sel par du sel fin ; utiliser de l’eau tiède.
:::

::: attention Erreur fréquente
Croire qu’en ajoutant du sel, la dissolution va plus vite : il faut au contraire plus de temps pour tout dissoudre.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "Fondre ou se dissoudre ?",
            "partie": _FUS,
            "enonce": r"Mathis explique à son petit frère : « Le sel ne fond pas dans l’eau : il s’y dissout, sans qu’on ait besoin de chauffer. »",
            "reponse": True,
            "explication": r"""1. **La dissolution** : elle fait intervenir deux substances, le sel (le soluté) et l’eau (le solvant), et se fait sans chauffer (figure).
2. **La fusion** : elle concerne une seule substance qui, chauffée, passe de l’état solide à l’état liquide ; pour faire fondre le sel, il faudrait le chauffer seul, vers $801$ °C.
3. **Conclure** : dans la jatte d’eau froide, le sel se dissout ; l’affirmation est vraie.

::: resultat
Vrai : le sel se dissout dans l’eau, il ne fond pas.
:::

::: attention Erreur fréquente
Dire que le sel « fond » dans l’eau parce qu’on ne le voit plus : fondre, c’est devenir liquide en étant chauffé, seul.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "L’huile sur la saumure",
            "partie": _LIQ,
            "enonce": r"Mathis verse la fine couche d’huile d’olive sur la saumure du bocal, puis attend quelques minutes. Que va-t-il observer ?",
            "choix": [r"Deux phases : l’huile au-dessus de la saumure.",
                      r"Deux phases : l’huile au fond du bocal, sous la saumure.",
                      r"Une seule phase : l’huile se mélange à la saumure.",
                      r"Une seule phase : l’huile se dissout, comme le sel."],
            "bonne": 0,
            "explication": r"""1. **Miscibles ou non** : l’huile et l’eau ne se mélangent pas ; l’huile et la saumure, faite surtout d’eau, forment deux phases (figure).
2. **Comparer les masses d’un même volume** : $1$ mL d’huile d’olive a une masse de $0{,}91$ g, plus petite que celle de $1$ mL de saumure, $1{,}05$ g.
3. **Conclure** : le liquide le moins « lourd » se place au-dessus : l’huile forme une couche à la surface de la saumure.

::: resultat
Il observera deux phases : l’huile au-dessus de la saumure.
:::

::: attention Erreur fréquente
Croire que l’huile, plus épaisse, coule au fond : on compare la masse d’un même volume, pas l’épaisseur du liquide.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "associer",
            "niveau": "Approfondissement",
            "theme": "Les phrases à corriger",
            "partie": _ERR,
            "enonce": r"Pendant la préparation, Mathis entend quatre phrases fausses. Associer chacune à la correction qui convient.",
            "gauche": [r"« Le sel a disparu : il n’y en a plus dans l’eau. »",
                       r"« Le sel fond dans l’eau. »",
                       r"« L’eau tiède ne sert à rien : le sel se dissout aussi vite dans l’eau froide. »",
                       r"« L’huile va couler sous la saumure. »"],
            "droite": [r"Il est toujours là : en faisant évaporer l’eau, on le retrouve.",
                       r"C’est une dissolution : deux substances, sans chauffer.",
                       r"Chauffer le solvant accélère la dissolution.",
                       r"Pour un même volume, l’huile est moins « lourde » : elle reste au-dessus."],
            "explication": r"""1. **Le soluté est toujours là** : le sel dissous est invisible, mais sa masse compte et il réapparaît quand l’eau s’évapore (figure).
2. **Dissolution et fusion** : le sel se dissout dans l’eau sans chauffer ; fondre, c’est passer de l’état solide à l’état liquide en étant chauffé, seul.
3. **Vitesse et place des liquides** : chauffer, agiter ou utiliser des grains fins accélère la dissolution ; le liquide le moins « lourd » pour un même volume, ici l’huile, se place au-dessus.

::: resultat
« Disparu » : on le retrouve par évaporation ; « fond » : c’est une dissolution ; eau tiède : elle accélère la dissolution ; huile : elle reste au-dessus.
:::

::: attention Erreur fréquente
Remplacer une erreur par une autre, par exemple « le sel s’est évaporé » : c’est l’eau qui s’évapore ; le sel, lui, reste dans la coupelle.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "vf",
            "niveau": "Approfondissement",
            "theme": "Remuer plus longtemps ?",
            "partie": _ERR,
            "enonce": r"Avec la recette très salée de sa grand-mère, $600$ g de sel dans $1{,}5$ L d’eau à $20$ °C, du sel resterait au fond. Mathis affirme : « En remuant beaucoup plus longtemps, je finirais par tout dissoudre. »",
            "reponse": False,
            "explication": r"""1. **La limite** : à $20$ °C, on peut dissoudre au plus $540$ g de sel dans $1{,}5$ L d’eau ; au-delà, la saumure est saturée (figure).
2. **Le rôle de l’agitation** : remuer accélère la dissolution, mais ne change pas la masse maximale que l’on peut dissoudre.
3. **Conclure** : les $60$ g de sel en trop resteraient au fond, même en remuant pendant des heures ; l’affirmation est fausse.

::: resultat
Faux : remuer plus longtemps ne permet pas de dépasser la solubilité ; le sel en trop reste au fond.
:::

::: attention Erreur fréquente
Croire qu’agiter permet de dissoudre davantage : cela va seulement plus vite.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
