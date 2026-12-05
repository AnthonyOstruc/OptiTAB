# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Actions mécaniques et forces » (PC 3e, notion 524).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
Le voilier remorqué : un bateau à moteur tire un voilier avec une corde horizontale ; le voilier avance en ligne
droite à vitesse constante. Poids du voilier 24 000 N, force de la corde 750 N (lue sur un dynamomètre), échelle
1 cm pour 8 000 N pour les forces verticales. Les six parties du cours dans l'ordre. Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Les actions mécaniques",
    "Modéliser une action par une force",
    "Le diagramme objet-interaction",
    "Les actions réciproques",
    "Forces qui se compensent",
    "Deux situations fréquentes",
]
_ACT, _FORCE, _DOI, _RECI, _COMP, _SIT = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le voilier remorqué",
    "intro": "Une épreuve en 8 questions : actions de contact ou à distance, force, diagramme objet-interaction, actions réciproques, forces qui se compensent et poussée d’Archimède.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Dans un port, un bateau à moteur remorque un voilier à l’aide d’une corde horizontale (figure). Le voilier avance en ligne droite, à vitesse constante. Un dynamomètre placé sur la corde indique que la corde exerce sur le voilier une force de $750$ N. Le poids du voilier vaut $24\,000$ N. On néglige l’action de l’air.""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "L’action à distance",
            "partie": _ACT,
            "enonce": r"Parmi ces actions qui s’exercent sur le voilier, laquelle est une action à distance ?",
            "choix": [
                r"L’action de la Terre.",
                r"L’action de la corde.",
                r"L’action de l’eau.",
                r"L’action du bateau à moteur, transmise par la corde.",
            ],
            "bonne": 0,
            "explication": r"""1. **La règle** : une action est à distance lorsque l’acteur agit sans toucher le receveur (figure).
2. **La corde et l’eau** : la corde est attachée au voilier et l’eau touche sa coque : ce sont des actions de contact. Le bateau à moteur, lui, ne touche pas le voilier : il n’agit que par la corde.
3. **La Terre** : elle attire le voilier sans le toucher : c’est l’action à distance, le poids.

::: resultat
L’action de la Terre (le poids du voilier) est la seule action à distance.
:::

::: attention Erreur fréquente
Croire que le bateau à moteur agit directement sur le voilier : c’est la corde, en contact avec le voilier, qui exerce la force.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "La force de la corde",
            "partie": _FORCE,
            "enonce": r"Affirmation : « La force exercée par la corde sur le voilier est horizontale, et son point d’application est le point d’attache de la corde sur le voilier. »",
            "reponse": True,
            "explication": r"""1. **Le point d’application** : l’action d’un fil ou d’une corde part de son point d’attache sur l’objet (figure).
2. **La direction** : la corde est horizontale ; la force agit le long de la corde, elle est donc horizontale.
3. **Conclure** : les deux caractéristiques citées sont justes ; l’affirmation est vraie. Le sens est vers l’avant, vers le bateau à moteur.

::: resultat
Vrai : la force de la corde est horizontale et appliquée au point d’attache de la corde.
:::

::: attention Erreur fréquente
Faire partir la flèche du centre G du voilier : seul le poids part de G ; l’action d’une corde part du point d’attache.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Le diagramme du voilier",
            "partie": _DOI,
            "enonce": r"On construit le diagramme objet-interaction du voilier (on néglige l’air). Combien de traits pleins partent de la bulle du voilier ?",
            "nature": "nombre",
            "reponses": ["2"],
            "acceptees": ["2"],
            "refusees": ["3", "1", "4"],
            "placeholder": "nombre de traits pleins",
            "explication": r"""1. **Les objets en interaction** : la corde, l’eau et la Terre (figure).
2. **Contact ou à distance** : la corde et l’eau touchent le voilier (traits pleins) ; la Terre agit à distance (trait en pointillés).
3. **Compter** : deux traits pleins (corde, eau) et un trait en pointillés (Terre).

::: resultat
Deux traits pleins partent du voilier : la corde et l’eau.
:::

::: attention Erreur fréquente
Compter la Terre parmi les traits pleins : son action est à distance, on la relie au voilier par un trait en pointillés.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "L’action du voilier sur la corde",
            "partie": _RECI,
            "enonce": r"Le voilier exerce-t-il, lui aussi, une force sur la corde ?",
            "choix": [
                r"Oui : $750$ N, horizontale, vers l’arrière.",
                r"Non : seule la corde agit sur le voilier.",
                r"Oui, mais plus petite que $750$ N, puisque c’est le voilier qui est tiré.",
                r"Oui : $24\,000$ N, le poids du voilier.",
            ],
            "bonne": 0,
            "explication": r"""1. **Le principe** : si la corde agit sur le voilier, le voilier agit sur la corde : ce sont des actions réciproques (figure).
2. **Leurs caractéristiques** : même direction (horizontale), sens opposés, même valeur.
3. **Conclure** : la corde tire le voilier vers l’avant avec $750$ N ; le voilier tire la corde vers l’arrière avec $750$ N.

::: resultat
Oui : le voilier exerce sur la corde une force horizontale de $750$ N, dirigée vers l’arrière.
:::

::: attention Erreur fréquente
Penser que l’objet « qui tire » exerce une force plus grande : deux actions réciproques ont toujours la même valeur.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Les frottements de l’eau",
            "partie": _COMP,
            "enonce": r"L’eau freine le voilier par une force horizontale, vers l’arrière : les frottements. Quelle est leur valeur, en N ?",
            "nature": "nombre",
            "reponses": ["750"],
            "acceptees": ["750"],
            "refusees": ["0", "24000", "24750", "23250"],
            "placeholder": "valeur en N",
            "explication": r"""1. **Le mouvement** : le voilier avance en ligne droite à vitesse constante : son mouvement est rectiligne uniforme (figure).
2. **La conséquence** : les forces qui s’exercent sur lui se compensent ; à l’horizontale, la force de la corde compense les frottements.
3. **La valeur** : deux forces qui se compensent ont la même valeur : les frottements valent $750$ N.

::: resultat
Les frottements de l’eau sur le voilier valent $750$ N.
:::

::: attention Erreur fréquente
Comparer la force de la corde au poids : les forces se compensent direction par direction ; le poids (vertical) ne compense pas la force de la corde (horizontale).
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Prévoir le mouvement",
            "partie": _COMP,
            "enonce": r"Cocher les affirmations justes.",
            "choix": [
                r"Si la corde tire plus fort que les frottements, le voilier accélère.",
                r"Pour avancer à vitesse constante, la force de la corde doit être plus grande que les frottements.",
                r"Si la corde casse, les frottements ne sont plus compensés : le voilier ralentit.",
                r"Le poids du voilier compense la force de la corde.",
                r"À vitesse constante, les frottements compensent la force de la corde.",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""1. **À vitesse constante** : les forces se compensent, direction par direction : à l’horizontale, corde et frottements ($750$ N chacun) ; à la verticale, poids et poussée de l’eau (figure).
2. **Si la corde tire plus fort** : les forces ne se compensent plus, le mouvement change dans le sens de la plus grande force : le voilier accélère.
3. **Si la corde casse** : il ne reste à l’horizontale que les frottements, vers l’arrière : le voilier ralentit.

::: resultat
Vraies : si la corde tire plus fort, le voilier accélère ; si la corde casse, il ralentit ; à vitesse constante, les frottements compensent la force de la corde.
:::

::: attention Erreur fréquente
Croire qu’il faut une force vers l’avant plus grande pour avancer à vitesse constante : une force non compensée fait accélérer.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "La flèche de la poussée",
            "partie": _SIT,
            "enonce": r"L’eau exerce sur le voilier une poussée d’Archimède, verticale, vers le haut, que l’on modélise en G. À l’échelle $1$ cm pour $8\,000$ N, quelle est la longueur de sa flèche, en cm ?",
            "nature": "nombre",
            "reponses": ["3"],
            "acceptees": ["3", "3,0"],
            "refusees": ["8", "24", "0,1"],
            "placeholder": "longueur en cm",
            "explication": r"""1. **La valeur de la poussée** : le voilier ne monte ni ne descend ; à la verticale, la poussée compense le poids : elle vaut $24\,000$ N (figure).
2. **La longueur** : longueur $= \dfrac{\text{valeur}}{\text{échelle}} = \dfrac{24\,000}{8\,000} = 3$ cm.
3. **Vérifier** : $3 \times 8\,000 = 24\,000$ N.

::: resultat
La flèche de la poussée d’Archimède mesure $3$ cm.
:::

::: attention Erreur fréquente
Utiliser la force de la corde ($750$ N) au lieu du poids : à la verticale, c’est le poids que la poussée compense.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Le bon schéma du poids",
            "partie": _SIT,
            "enonce": r"Trois élèves ont représenté le poids du voilier à l’échelle $1$ cm pour $8\,000$ N (figure). Quel schéma est juste ?",
            "figure": "x8_enonce",
            "choix": [
                r"Le schéma B.",
                r"Le schéma A.",
                r"Le schéma C.",
                r"Aucun des trois.",
            ],
            "bonne": 0,
            "explication": r"""1. **Direction et sens** : le poids est toujours vertical, vers le bas ; la flèche du schéma C est dirigée vers le haut : il est faux (figure).
2. **La longueur** : $\dfrac{24\,000}{8\,000} = 3$ cm ; la flèche du schéma A mesure $2$ cm : elle représente $16\,000$ N, il est faux.
3. **Le schéma B** : flèche partant de G, verticale, vers le bas, de $3$ cm : toutes les caractéristiques sont justes.

::: resultat
Le schéma B est juste.
:::

::: attention Erreur fréquente
Ne regarder que le point de départ de la flèche : il faut aussi vérifier sa direction, son sens et sa longueur.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
