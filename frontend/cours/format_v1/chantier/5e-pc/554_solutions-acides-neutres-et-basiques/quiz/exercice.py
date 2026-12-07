# -*- coding: utf-8 -*-
r"""Épreuve de synthèse du chapitre « Solutions acides, neutres et basiques » (physique-chimie 5e, notion 554).

Consigne du 2026-12-05 : en 5e, 2 quiz de cours + l'épreuve (8 questions, 25 min, parties dans l'ordre du cours).
Le stand du pH d'Élise et Nolan à la fête de la science : jus de pomme (pH 3,4), eau gazeuse (5,7), solution de
bicarbonate de soude (8,3), nettoyant pour four corrosif (13,2), papier pH, pH-mètre, eau distillée, gants et lunettes.
Classer, ranger sur l'échelle, écart à 7 (13,2 − 7 = 6,2), papier pH, dilution du jus (pH entre 3,4 et 7), projection
de nettoyant, erreurs des visiteurs, « basique » ne veut pas dire « aussi dangereux ».
Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Le pH d’une solution",
    "Des solutions de la vie courante",
    "Mesurer le pH",
    "Ajouter de l’eau : la dilution",
    "Manipuler en sécurité",
    "Les erreurs à éviter",
]
_PH, _VIE, _MES, _DIL, _SEC, _ERR = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le stand du pH",
    "intro": "Une épreuve en 8 questions : classer une solution, ranger des liquides sur l’échelle de pH, mesurer avec le papier pH, prévoir l’effet d’une dilution, réagir à une projection et corriger les erreurs classiques.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Pour la fête de la science, Élise et Nolan tiennent un stand sur le pH. Sur la table : un jus de pomme, une eau gazeuse, une solution de bicarbonate de soude et un nettoyant pour four, dont l’étiquette porte le pictogramme « corrosif ». Avec un pH-mètre, Élise a mesuré : jus de pomme $3{,}4$ ; eau gazeuse $5{,}7$ ; solution de bicarbonate $8{,}3$ ; nettoyant pour four $13{,}2$. Des bandelettes de papier pH, de l’eau distillée, des gants et des lunettes de protection sont aussi prêts (figure).""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "L’eau gazeuse",
            "partie": _PH,
            "enonce": r"Sur l’affiche du stand, Élise doit classer l’eau gazeuse. Que doit-elle écrire ?",
            "choix": [r"Acide, car son pH est inférieur à $7$.",
                      r"Neutre, car c’est de l’eau.",
                      r"Basique, car elle fait des bulles.",
                      r"Neutre, car son pH est proche de $7$."],
            "bonne": 0,
            "explication": r"""1. **Lire le pH** : l’eau gazeuse a un pH de $5{,}7$ (figure).
2. **Comparer à $7$** : $5{,}7$ est inférieur à $7$.
3. **Conclure** : l’eau gazeuse est acide ; ce n’est pas de l’eau pure, elle contient un gaz dissous, le dioxyde de carbone.

::: resultat
L’eau gazeuse est acide : $5{,}7 < 7$.
:::

::: attention Erreur fréquente
Croire qu’une boisson qui ressemble à de l’eau est forcément neutre : seul le pH permet de conclure, et ici il est inférieur à $7$.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Le classement du stand",
            "partie": _VIE,
            "enonce": r"Nolan range les quatre liquides sur la table, du plus acide au plus basique. Quel ordre est juste ?",
            "choix": [r"Jus de pomme, eau gazeuse, solution de bicarbonate, nettoyant pour four.",
                      r"Nettoyant pour four, solution de bicarbonate, eau gazeuse, jus de pomme.",
                      r"Eau gazeuse, jus de pomme, solution de bicarbonate, nettoyant pour four.",
                      r"Jus de pomme, solution de bicarbonate, eau gazeuse, nettoyant pour four."],
            "bonne": 0,
            "explication": r"""1. **Placer les valeurs sur l’échelle** : $3{,}4$ ; $5{,}7$ ; $8{,}3$ ; $13{,}2$ (figure).
2. **Les deux bouts** : le plus acide a le plus petit pH, le jus de pomme ; le plus basique a le plus grand pH, le nettoyant pour four.
3. **Ranger par pH croissant** : $3{,}4 < 5{,}7 < 8{,}3 < 13{,}2$.

::: resultat
Jus de pomme, eau gazeuse, solution de bicarbonate, nettoyant pour four.
:::

::: attention Erreur fréquente
Ranger à l’envers : plus le pH est petit, plus la solution est acide ; la plus acide est celle dont le pH est le plus petit.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Loin de 7",
            "partie": _VIE,
            "enonce": r"De combien le pH du nettoyant pour four dépasse-t-il $7$ ?",
            "reponses": ["6,2"],
            "nature": "nombre",
            "unite": "",
            "acceptees": ["6,2", "6.2"],
            "refusees": ["13,2", "20,2", "3,6"],
            "explication": r"""1. **Le repère** : $7$ est le pH d’une solution neutre ; plus le pH en est loin, plus la solution est acide ou basique (figure).
2. **Calculer l’écart** : $13{,}2 - 7 = 6{,}2$ ; comme le pH, cet écart s’écrit sans unité.
3. **Comparer** : le jus de pomme n’est qu’à $7 - 3{,}4 = 3{,}6$ de $7$ ; le nettoyant est bien plus loin de la neutralité : il est très basique.

::: resultat
Le pH du nettoyant pour four dépasse $7$ de $6{,}2$.
:::

::: attention Erreur fréquente
Répondre $13{,}2$ : c’est le pH lui-même ; on demande l’écart avec $7$, c’est-à-dire $13{,}2 - 7$.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "multi",
            "niveau": "Entraînement",
            "theme": "Le papier pH du visiteur",
            "partie": _MES,
            "enonce": r"Un visiteur veut mesurer lui-même le pH du jus de pomme avec une bandelette de papier pH. Cocher tous les conseils justes.",
            "choix": [r"Déposer une seule goutte de jus sur la bandelette, avec un agitateur en verre propre.",
                      r"Comparer la couleur obtenue avec le nuancier de la boîte.",
                      r"Tremper la bandelette dans le verre de jus pour bien la colorer.",
                      r"Rincer l’agitateur avant de tester un autre liquide.",
                      r"Le papier pH affichera $3{,}4$, la même valeur que le pH-mètre."],
            "bonnes": [0, 1, 3],
            "explication": r"""1. **Déposer une goutte** : on pose la bandelette sur une soucoupe propre et on y dépose une goutte avec un agitateur propre ; on ne trempe jamais le papier, qui salirait le jus (figure).
2. **Lire** : on compare la couleur au nuancier ; le papier pH donne une valeur entière approchée, ici environ $3$ ; le pH-mètre, au dixième, est plus précis.
3. **Entre deux liquides** : on rince l’agitateur pour ne pas mélanger les solutions.

::: resultat
Vraies : déposer une seule goutte avec un agitateur propre ; comparer la couleur au nuancier ; rincer l’agitateur entre deux liquides.
:::

::: attention Erreur fréquente
Attendre du papier pH une valeur au dixième : il ne donne qu’une valeur entière approchée.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "Le jus dilué",
            "partie": _DIL,
            "enonce": r"Nolan verse un peu de jus de pomme dans un grand verre d’eau distillée, puis affirme : « Le pH de ce mélange est compris entre $3{,}4$ et $7$ : le jus dilué est moins acide, mais il reste acide. »",
            "reponse": True,
            "explication": r"""1. **Diluer** : ajouter de l’eau à une solution, c’est la diluer (figure).
2. **L’effet sur le pH** : quand on dilue une solution acide, son pH augmente et se rapproche de $7$, sans jamais le dépasser.
3. **Conclure** : le pH passe au-dessus de $3{,}4$ mais reste en dessous de $7$ : le jus dilué est moins acide, et toujours acide.

::: resultat
Vrai : le pH du jus dilué est compris entre $3{,}4$ et $7$.
:::

::: attention Erreur fréquente
Croire que le pH diminue quand on dilue un acide : il augmente et se rapproche de $7$.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Une goutte sur la main",
            "partie": _SEC,
            "enonce": r"Pendant une démonstration, une goutte de nettoyant pour four tombe sur la main de Nolan. Que doit-il faire ?",
            "choix": [r"Rincer immédiatement et longuement sa main à l’eau, puis prévenir un adulte.",
                      r"Verser du jus de pomme sur la goutte pour la rendre neutre, puis continuer.",
                      r"Essuyer la goutte avec un mouchoir et continuer, puisqu’elle est petite.",
                      r"Attendre de voir si la peau rougit avant de faire quoi que ce soit."],
            "bonne": 0,
            "explication": r"""1. **Le danger** : le nettoyant pour four est très basique (pH $13{,}2$) et porte le pictogramme « corrosif » : il ronge la peau (figure).
2. **Le bon geste** : rincer tout de suite et longuement à l’eau, pour enlever le produit, puis prévenir un adulte ; avec des gants, la goutte n’aurait pas touché la peau.
3. **Écarter les pièges** : on ne verse pas un autre produit sur la peau, même un jus, car on ne mélange jamais les produits ; attendre ou seulement essuyer laisse le produit agir.

::: resultat
Rincer immédiatement et longuement à l’eau, puis prévenir un adulte.
:::

::: attention Erreur fréquente
Vouloir « neutraliser » le produit avec un autre liquide : on rince à l’eau, et on ne mélange jamais les produits.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "associer",
            "niveau": "Approfondissement",
            "theme": "Les phrases des visiteurs",
            "partie": _ERR,
            "enonce": r"Au stand, Élise entend quatre phrases fausses. Associer chacune à sa correction.",
            "gauche": [r"« L’eau gazeuse est neutre, puisque c’est de l’eau. »",
                       r"« Le nettoyant pour four est basique, donc sans danger. »",
                       r"« Avec beaucoup d’eau, le jus de pomme deviendrait basique. »",
                       r"« Pour aller plus vite, je trempe le papier pH dans le jus. »"],
            "droite": [r"Son pH, $5{,}7$, est inférieur à $7$ : elle est acide.",
                       r"Très basique, il est corrosif : gants et lunettes.",
                       r"Dilué, son pH se rapproche de $7$ sans le dépasser.",
                       r"On dépose une seule goutte avec un agitateur propre."],
            "explication": r"""1. **Acide ou neutre** : c’est le pH qui décide, pas l’aspect : $5{,}7 < 7$, l’eau gazeuse est acide (figure).
2. **Basique et dangereux** : un pH très éloigné de $7$, comme $13{,}2$, signale un produit corrosif, qu’il soit acide ou basique.
3. **Dilution et mesure** : la dilution rapproche le pH de $7$ sans le dépasser ; pour le papier pH, une goutte suffit et on ne trempe pas la bandelette.

::: resultat
Eau gazeuse : acide ; nettoyant : corrosif, donc gants et lunettes ; jus dilué : il reste acide ; papier pH : une seule goutte.
:::

::: attention Erreur fréquente
Croire que « basique » veut dire « inoffensif » : les solutions les plus dangereuses sont aux deux bouts de l’échelle de pH.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "vf",
            "niveau": "Approfondissement",
            "theme": "Aussi dangereux ?",
            "partie": _ERR,
            "enonce": r"Nolan affirme : « La solution de bicarbonate et le nettoyant pour four sont basiques tous les deux, donc ils sont aussi dangereux l’un que l’autre. »",
            "reponse": False,
            "explication": r"""1. **Tous deux basiques** : $8{,}3$ et $13{,}2$ sont supérieurs à $7$ (figure).
2. **Près ou loin de $7$** : la solution de bicarbonate est légèrement basique ($8{,}3 - 7 = 1{,}3$) ; le nettoyant est très basique ($13{,}2 - 7 = 6{,}2$).
3. **Le danger** : ce sont les solutions proches des bouts de l’échelle qui sont corrosives ; sur la table, seul le nettoyant porte le pictogramme « corrosif ».

::: resultat
Faux : les deux sont basiques, mais le nettoyant, très basique, est bien plus dangereux.
:::

::: attention Erreur fréquente
Penser que toutes les solutions basiques se valent : plus le pH est loin de $7$, plus la solution est basique et agressive.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
