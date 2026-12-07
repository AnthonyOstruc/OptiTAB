# -*- coding: utf-8 -*-
r"""Épreuve de synthèse du chapitre « Les formes et les conversions d'énergie » (physique-chimie 5e, notion 558).

Consigne du 2026-12-05 : en 5e, 2 quiz de cours + l'épreuve (8 questions, 25 min, parties dans l'ordre du cours).
Le refuge de montagne (figure x_contexte) : panneaux solaires, pompe électrique et réservoir, poêle à bois, réchaud à
gaz ; puissances des appareils dans figures.REFUGE (rapport recalculé par verif_quiz.py).
"""
PARTIES = [
    "Les formes d’énergie",
    "Les sources d’énergie",
    "Les convertisseurs d’énergie",
    "Les chaînes d’énergie",
    "La lumière peut chauffer",
    "La puissance d’un appareil",
    "Les erreurs à éviter",
]
_FOR, _SRC, _CONV, _CHA, _LUM, _PUI, _ERR = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le refuge de montagne",
    "intro": "Une épreuve en 8 questions : reconnaître une forme d’énergie, juger les sources, construire un diagramme et une chaîne d’énergie, expliquer un chauffage par la lumière, comparer des puissances et éviter les confusions classiques.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Marc garde un refuge de montagne, loin de tout réseau électrique (schéma). Des panneaux solaires sur le toit fournissent l’électricité : elle alimente une pompe qui monte l’eau de la source jusqu’à un réservoir, un réfrigérateur et des lampes LED. Un poêle à bois chauffe la salle, et un réchaud à gaz sert à cuisiner. Les puissances des appareils électriques sont indiquées sous le schéma.""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Le poêle à bois",
            "partie": _FOR,
            "enonce": r"Le soir, le poêle réchauffe la salle du refuge. Quelle forme d’énergie fournit-il à la pièce ?",
            "choix": [r"De l’énergie thermique", r"De l’énergie électrique", r"De l’énergie de mouvement", r"Aucune : le bois n’est pas une forme d’énergie"],
            "bonne": 0,
            "explication": r"""1. **Observer l’effet** : le poêle fait monter la température de la salle : il chauffe (figure).
2. **Associer l’effet à la forme** : chauffer correspond à l’énergie thermique.
3. **Conclure** : on obtient : le poêle fournit de l’énergie thermique à la pièce.

::: resultat
Le poêle fournit de l’énergie thermique à la salle du refuge.
:::

::: attention Erreur fréquente
Confondre la source et la forme d’énergie : le bois est la source utilisée ; ce que reçoit la pièce, c’est de l’énergie thermique.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Les sources du refuge",
            "partie": _SRC,
            "enonce": r"Marc affirme : « Au refuge, toutes les sources d’énergie que j’utilise sont renouvelables. »",
            "reponse": False,
            "explication": r"""1. **Les sources du refuge** : le Soleil (panneaux), le bois (poêle) et le gaz (réchaud) (figure).
2. **Les juger** : le Soleil brille chaque jour, le bois repousse si l’on replante : ils sont renouvelables ; le gaz naturel s’est formé en des millions d’années et son stock est limité : il ne l’est pas.
3. **Conclure** : une source n’est pas renouvelable ; on obtient une affirmation fausse : Marc se trompe.

::: resultat
Faux : le Soleil et le bois sont renouvelables, mais pas le gaz du réchaud.
:::

::: attention Erreur fréquente
Oublier une source parce qu’elle sert peu : il suffit d’une source non renouvelable pour que l’affirmation soit fausse.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Le diagramme de la pompe",
            "partie": _CONV,
            "enonce": r"Quel diagramme énergétique décrit la pompe électrique du refuge ?",
            "choix": [r"Elle reçoit de l’énergie électrique ; elle fournit de l’énergie de mouvement (utile) et de l’énergie thermique (perdue)",
                      r"Elle reçoit de l’énergie de mouvement ; elle fournit de l’énergie électrique (utile) et de l’énergie thermique (perdue)",
                      r"Elle reçoit de l’énergie électrique ; elle fournit de l’énergie thermique (utile) et de l’énergie de mouvement (perdue)",
                      r"Elle reçoit de l’énergie lumineuse ; elle fournit de l’énergie de mouvement (utile)"],
            "bonne": 0,
            "explication": r"""1. **L’énergie reçue** : la pompe est branchée au circuit électrique du refuge : elle reçoit de l’énergie électrique (figure).
2. **L’énergie utile** : la pompe sert à faire monter l’eau, donc à la mettre en mouvement : énergie de mouvement, utile.
3. **L’énergie perdue** : son moteur chauffe un peu : énergie thermique, perdue ; on obtient le diagramme : électrique → mouvement (utile) + thermique (perdue).

::: resultat
La pompe reçoit de l’énergie électrique et fournit de l’énergie de mouvement (utile) et de l’énergie thermique (perdue).
:::

::: attention Erreur fréquente
Oublier l’énergie thermique perdue : tous les appareils chauffent un peu.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "La chaîne de l’eau courante",
            "partie": _CHA,
            "enonce": r"Ranger les étapes de la chaîne d’énergie qui permet de remplir le réservoir, de la première à la dernière.",
            "etapes": [r"Le Soleil éclaire les panneaux : ils reçoivent de l’énergie lumineuse.",
                       r"Les panneaux fournissent de l’énergie électrique.",
                       r"Le moteur de la pompe reçoit cette énergie électrique.",
                       r"La pompe fournit de l’énergie de mouvement : l’eau monte jusqu’au réservoir."],
            "explication": r"""1. **Le départ** : la chaîne commence par la source, le Soleil, dont la lumière arrive sur les panneaux (figure).
2. **Les convertisseurs** : les panneaux convertissent l’énergie lumineuse en énergie électrique, que reçoit le moteur de la pompe.
3. **L’arrivée** : la pompe convertit l’énergie électrique en énergie de mouvement de l’eau ; on obtient l’ordre : Soleil, panneaux, pompe, eau qui monte.

::: resultat
Ordre : la lumière du Soleil sur les panneaux, l’énergie électrique fournie, reçue par la pompe, puis l’eau mise en mouvement.
:::

::: attention Erreur fréquente
Placer la pompe avant les panneaux : chaque convertisseur reçoit l’énergie que fournit le précédent.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "La douche solaire",
            "partie": _LUM,
            "enonce": r"Pour la douche, Marc remplit d’eau froide une poche en plastique noir et la pose au soleil. Après quelques heures, l’eau est chaude. Comment a-t-elle été chauffée ?",
            "choix": [r"Par rayonnement : la poche sombre absorbe l’énergie lumineuse, convertie en énergie thermique",
                      r"Par l’électricité des panneaux solaires, qui passe dans la poche",
                      r"Par le vent de la montagne, qui frotte contre la poche",
                      r"Elle n’a pas reçu d’énergie : elle s’est réchauffée toute seule"],
            "bonne": 0,
            "explication": r"""1. **L’énergie reçue** : la lumière du Soleil transporte de l’énergie ; la poche éclairée la reçoit (figure).
2. **La conversion** : la poche convertit une partie de cette énergie lumineuse en énergie thermique : l’eau chauffe ; une surface sombre absorbe davantage la lumière qu’une surface claire.
3. **Conclure** : on obtient : l’eau est chauffée par rayonnement.

::: resultat
L’eau est chauffée par rayonnement : la poche noire absorbe la lumière du Soleil et la convertit en énergie thermique.
:::

::: attention Erreur fréquente
Croire qu’il faut un contact ou un fil électrique pour chauffer : la lumière chauffe sans contact.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "La pompe et le réfrigérateur",
            "partie": _PUI,
            "enonce": r"D’après les indications sous le schéma, combien de fois la pompe est-elle plus puissante que le réfrigérateur ?",
            "nature": "nombre",
            "reponses": ["5"],
            "acceptees": ["5"],
            "refusees": ["0,005", "200", "120", "6"],
            "placeholder": "nombre de fois",
            "explication": r"""1. **Même unité** : $1$ kW $= 1~000$ W, donc la pompe a une puissance de $0{,}6$ kW $= 600$ W (figure).
2. **Comparer** : on divise la plus grande puissance par la plus petite : $600 \div 120 = 5$.
3. **Conclure** : on obtient : la pompe est $5$ fois plus puissante que le réfrigérateur.

::: resultat
La pompe est $5$ fois plus puissante que le réfrigérateur : $600 \div 120 = 5$.
:::

::: attention Erreur fréquente
Comparer $0{,}6$ et $120$ sans convertir : il faut d’abord exprimer les deux puissances dans la même unité.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Halogène ou LED ?",
            "partie": _PUI,
            "enonce": r"Pour la salle, Marc hésite entre une lampe halogène de $40$ W et une lampe LED de $5$ W, qui éclairent autant. Cocher toutes les affirmations justes.",
            "choix": [
                r"La lampe halogène est la plus puissante.",
                r"La lampe halogène éclaire mieux, puisqu’elle est plus puissante.",
                r"La lampe halogène perd beaucoup plus d’énergie thermique que la lampe LED.",
                r"Allumée pendant la même durée, la lampe LED convertit moins d’énergie.",
                r"La lampe LED est une source d’énergie renouvelable.",
            ],
            "bonnes": [0, 2, 3],
            "explication": r"""1. **Les puissances** : $40$ W est plus grand que $5$ W : la lampe halogène est la plus puissante ; pendant une même durée, la lampe la moins puissante, la LED, convertit moins d’énergie (figure).
2. **L’efficacité** : les deux lampes éclairent autant ; l’énergie en plus que reçoit la lampe halogène part en énergie thermique perdue.
3. **Les pièges** : plus puissant ne veut pas dire meilleur, et une lampe est un convertisseur, pas une source ; on obtient trois affirmations justes.

::: resultat
Vraies : la lampe halogène est la plus puissante ; elle perd beaucoup plus d’énergie thermique ; pendant la même durée, la lampe LED convertit moins d’énergie.
:::

::: attention Erreur fréquente
Confondre puissance et efficacité : la lampe LED éclaire autant en gaspillant beaucoup moins d’énergie.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "vf",
            "niveau": "Approfondissement",
            "theme": "Source ou convertisseur ?",
            "partie": _ERR,
            "enonce": r"Un randonneur affirme : « Au refuge, c’est le Soleil qui convertit l’énergie lumineuse en énergie électrique. »",
            "reponse": False,
            "explication": r"""1. **La source** : le Soleil est la source d’énergie : il fournit la lumière (figure).
2. **Le convertisseur** : ce sont les panneaux solaires qui reçoivent cette énergie lumineuse et fournissent de l’énergie électrique.
3. **Conclure** : le randonneur confond la source et le convertisseur ; on obtient une affirmation fausse.

::: resultat
Faux : le Soleil est la source ; ce sont les panneaux solaires qui convertissent l’énergie lumineuse en énergie électrique.
:::

::: attention Erreur fréquente
Confondre la source (le Soleil, le vent) et le convertisseur (le panneau solaire, l’éolienne).
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
