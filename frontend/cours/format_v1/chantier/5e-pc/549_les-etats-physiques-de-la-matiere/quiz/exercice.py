# -*- coding: utf-8 -*-
r"""Épreuve de synthèse du chapitre « Les états physiques de la matière » (physique-chimie 5e, notion 549).

Consigne du 2026-12-05 : en 5e, 2 quiz de cours + l'épreuve (8 questions, 25 min, parties dans l'ordre du cours).
Le baptême de plongée de Samir (figure) : bouteille en acier de 12 L, qui contient une fois gonflée l'air qui
occuperait 2 400 L à l'air libre (volume divisé par 200) ; pesées du moniteur : 14,6 kg presque vide, 17,5 kg gonflée,
soit 2,9 kg d'air (2 400 L × 1,2 g/L ≈ 2,9 kg) ; plombs, eau de mer, bulles ; talc en poudre ; buée du masque.
Six parties du cours, dans l'ordre. Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Les trois états de la matière",
    "Les propriétés des gaz",
    "Poudres et liquides : attention !",
    "Un modèle pour expliquer : les particules",
    "L’eau dans la nature",
    "Les erreurs à éviter",
]
_ETA, _GAZ, _POU, _MOD, _NAT, _ERR = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le baptême de plongée de Samir",
    "intro": "Une épreuve en 8 questions : reconnaître les états, comprimer et peser un gaz, démasquer une poudre, utiliser le modèle des particules, expliquer la buée et éviter les pièges.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Samir fait son baptême de plongée avec un club. Sa bouteille de plongée, en acier, a un volume de $12$ L ; une fois gonflée, elle contient l’air qui occuperait $2~400$ L à l’air libre. Avant la sortie, le moniteur pèse une bouteille presque vide : $14{,}6$ kg ; puis la même bouteille, gonflée : $17{,}5$ kg (figure). Pour enfiler plus facilement sa combinaison, Samir se met du talc sur les bras ; sous l’eau, il porte une ceinture de plombs et un masque.""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Sous l’eau",
            "partie": _ETA,
            "enonce": r"Sous l’eau, Samir porte sa ceinture de plombs, il est entouré d’eau de mer et voit monter les bulles d’air qu’il expire. Quel est l’état physique de chacun ?",
            "choix": [r"Plombs : solide ; eau de mer : liquide ; bulles d’air : gaz.",
                      r"Plombs : solide ; eau de mer : liquide ; bulles d’air : liquide.",
                      r"Plombs : liquide ; eau de mer : liquide ; bulles d’air : gaz.",
                      r"Plombs : solide ; eau de mer : gaz ; bulles d’air : gaz."],
            "bonne": 0,
            "explication": r"""1. **Les plombs** : ils ont une forme propre et un volume propre, on peut les saisir avec les doigts : c’est un solide (figure).
2. **L’eau de mer** : elle a un volume propre, mais prend la forme de ce qui la contient et elle coule : c’est un liquide.
3. **Les bulles d’air** : l’air n’a ni forme propre ni volume propre, il est invisible ; on ne voit que la limite entre l’air et l’eau : c’est un gaz.

::: resultat
Plombs : solide ; eau de mer : liquide ; bulles d’air : gaz.
:::

::: attention Erreur fréquente
Croire que les bulles sont liquides parce qu’on les voit dans l’eau : ce qu’on voit, c’est leur bord ; l’air qu’elles contiennent est un gaz.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Tant d’air dans si peu de place",
            "partie": _GAZ,
            "enonce": r"Samir affirme : « Il est impossible de faire entrer $2~400$ L d’air dans une bouteille de $12$ L. »",
            "reponse": False,
            "explication": r"""1. **Un gaz est compressible** : on peut comprimer un gaz, c’est-à-dire lui faire occuper un volume plus petit (figure).
2. **Le gonflage** : un compresseur pousse sans cesse de l’air dans la bouteille fermée ; l’air y est de plus en plus comprimé.
3. **Conclure** : les $2~400$ L d’air libre tiennent dans les $12$ L de la bouteille ; l’affirmation est fausse.

::: resultat
Faux : l’air est un gaz, il se comprime ; $2~400$ L d’air libre tiennent dans la bouteille de $12$ L.
:::

::: attention Erreur fréquente
Raisonner comme pour un liquide : un liquide est pratiquement incompressible, mais un gaz se laisse comprimer.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Combien de fois moins de place ?",
            "partie": _GAZ,
            "enonce": r"Quand on fait entrer les $2~400$ L d’air libre dans la bouteille de $12$ L, par combien le volume de cet air est-il divisé ?",
            "reponses": ["200"],
            "nature": "nombre",
            "unite": "",
            "acceptees": ["200"],
            "refusees": ["2388", "28800", "2400"],
            "explication": r"""1. **Les deux volumes** : à l’air libre, l’air occupe $2~400$ L ; dans la bouteille, il n’occupe plus que $12$ L (figure).
2. **Diviser** : pour savoir par combien le volume est divisé, on divise le grand volume par le petit : $2~400 \div 12$.
3. **Calculer** : $2~400 \div 12 = 200$ ; on vérifie : $12 \times 200 = 2~400$.

::: resultat
Le volume de l’air est divisé par $200$.
:::

::: attention Erreur fréquente
Soustraire les volumes, $2~400 - 12 = 2~388$ : la question demande par combien le volume est divisé, on divise.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Le talc",
            "partie": _POU,
            "enonce": r"Samir verse du talc dans sa main : la poudre blanche coule du flacon et forme un petit tas dans sa paume. Quel est l’état physique du talc ?",
            "choix": [r"Solide : c’est une poudre faite de minuscules grains solides.", r"Liquide, car il coule du flacon.",
                      r"Liquide, car il prend la forme de la main.", r"Gaz, car il forme un petit nuage quand on secoue le flacon."],
            "bonne": 0,
            "explication": r"""1. **Ce qui trompe** : le talc coule et prend la forme de la main, comme le ferait un liquide (figure).
2. **La surface** : il forme un petit tas ; la surface d’un liquide au repos serait plane et horizontale.
3. **À la loupe** : on verrait de minuscules grains, qui gardent chacun leur forme : le talc est un solide en poudre.

::: resultat
Le talc est un solide : une poudre faite de minuscules grains.
:::

::: attention Erreur fréquente
Prendre une poudre pour un liquide parce qu’elle coule : chaque grain garde sa forme propre.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "L’air comprimé vu par le modèle",
            "partie": _MOD,
            "enonce": r"Dans la bouteille gonflée, l’air est très comprimé. Avec le modèle des particules, comment faut-il représenter cet air ?",
            "choix": [r"Par des particules plus rapprochées qu’à l’air libre, mais toujours en désordre et agitées.",
                      r"Par des particules serrées et rangées, car l’air est devenu solide.",
                      r"Par moins de particules qu’à l’air libre, car il y a moins de place.",
                      r"Par des particules plus petites qu’à l’air libre, car l’air est écrasé."],
            "bonne": 0,
            "explication": r"""1. **Les mêmes particules** : on n’a rien enlevé ; toutes les particules des $2~400$ L d’air libre sont entrées dans la bouteille (figure).
2. **Plus rapprochées** : elles ont moins de place, donc l’espace vide entre elles diminue ; les particules elles-mêmes ne changent pas de taille.
3. **Toujours un gaz** : elles restent en désordre et très agitées ; l’air comprimé est encore un gaz.

::: resultat
Par des particules plus rapprochées, mais toujours en désordre et agitées.
:::

::: attention Erreur fréquente
Croire que comprimer un gaz écrase les particules ou en fait disparaître : seul l’espace vide entre elles diminue.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "La buée du masque",
            "partie": _NAT,
            "enonce": r"Sous l’eau, Samir souffle un peu par le nez dans son masque. La vitre du masque, refroidie par l’eau, se couvre de buée. Cocher toutes les affirmations justes.",
            "choix": [
                r"La buée est faite de gouttelettes d’eau liquide.",
                r"L’air soufflé par Samir contient de la vapeur d’eau, invisible.",
                r"La buée est de la vapeur d’eau : c’est un gaz.",
                r"Au contact de la vitre froide, la vapeur d’eau devient des gouttelettes d’eau liquide.",
                r"Tout ce qui est blanc et flou, comme la buée, est forcément un gaz.",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""1. **Le souffle** : l’air soufflé par Samir contient de la vapeur d’eau, un gaz invisible (figure).
2. **La vitre froide** : à son contact, la vapeur d’eau devient de fines gouttelettes d’eau liquide : c’est la buée.
3. **Ce qu’on voit** : la buée se voit, la vapeur d’eau non ; la buée, comme les nuages, est faite d’eau liquide.

::: resultat
Vraies : la buée est faite de gouttelettes d’eau liquide ; l’air soufflé contient de la vapeur d’eau invisible ; au contact de la vitre froide, la vapeur d’eau devient des gouttelettes.
:::

::: attention Erreur fréquente
Appeler « vapeur » la buée : la vapeur d’eau est invisible ; ce qu’on voit, ce sont des gouttelettes d’eau liquide.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "vf",
            "niveau": "Approfondissement",
            "theme": "La bouteille « vide »",
            "partie": _ERR,
            "enonce": r"Le moniteur montre la bouteille presque vide. Samir affirme : « Même “vide”, cette bouteille n’est pas vraiment vide : elle est encore remplie d’air. »",
            "reponse": True,
            "explication": r"""1. **« Vide » dans la vie courante** : on dit que la bouteille est vide quand elle ne contient plus assez d’air pour respirer sous l’eau (figure).
2. **Un gaz occupe tout l’espace** : l’air qui reste occupe tout l’intérieur de la bouteille, c’est-à-dire ses $12$ L.
3. **Conclure** : la bouteille « vide » est encore remplie d’air, invisible ; l’affirmation est vraie.

::: resultat
Vrai : la bouteille « vide » contient encore de l’air, qui occupe ses $12$ L.
:::

::: attention Erreur fréquente
Croire qu’un récipient « vide » ne contient rien : il contient de l’air, que l’on ne voit pas.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "La masse de l’air",
            "partie": _ERR,
            "enonce": r"Samir pense que l’air ne pèse rien, car on ne le voit pas. Avec les deux pesées du moniteur, calculer la masse de l’air ajouté dans la bouteille, en kg.",
            "reponses": ["2,9"],
            "nature": "nombre",
            "unite": "kg",
            "acceptees": ["2,9", "2.9"],
            "refusees": ["0", "32,1", "17,5", "14,6"],
            "explication": r"""1. **Les deux pesées** : la bouteille presque vide a une masse de $14{,}6$ kg ; gonflée, $17{,}5$ kg (figure).
2. **Soustraire** : la masse de l’air ajouté est la différence : $17{,}5 - 14{,}6 = 2{,}9$.
3. **Conclure** : on obtient $2{,}9$ kg ; l’air est invisible, mais c’est de la matière : il a une masse.

::: resultat
L’air ajouté dans la bouteille a une masse de $2{,}9$ kg.
:::

::: attention Erreur fréquente
Penser qu’un gaz n’a pas de masse parce qu’il est invisible, ou additionner les deux pesées ($32{,}1$ kg).
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
