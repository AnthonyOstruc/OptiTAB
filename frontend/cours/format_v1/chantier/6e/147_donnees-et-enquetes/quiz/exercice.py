# -*- coding: utf-8 -*-
r"""Épreuve de synthèse du chapitre « Données et enquêtes » (6e, notion 147).
De la 6e au CE1 : 2 quiz de cours puis cette épreuve (numéro 4). Une classe de 6e mène une enquête sur le
petit-déjeuner : vocabulaire, réponses multiples, case effacée d'un tableau d'effectifs, durées notées dans des unités
différentes, filtrage selon deux critères, diagramme dont l'axe ne part pas de 0, conclusions honnêtes, tableau à
double entrée à compléter.
Les huit questions couvrent les six parties du cours. Données différentes du cours, des exercices et de la fiche.
Tout est recalculé par verif_quiz.py.
"""
PARTIES = [
    "Le vocabulaire de l'enquête",
    "Planifier l'enquête",
    "Recueillir les données",
    "Organiser les données",
    "Filtrer selon des critères",
    "Présenter et conclure",
]
_I, _II, _III, _IV, _V, _VI = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : l'enquête du petit-déjeuner",
    "intro": "Une épreuve en 8 questions sur une enquête menée dans une classe : vocabulaire, réponses multiples, mesures comparables, tableaux, filtrage, diagramme et conclusion.",
    "duree": 15,
    "parties": PARTIES,
    "contexte": r"""Les élèves de la 6e C, une classe de $27$ élèves, mènent une enquête sur le petit-déjeuner. Ils demandent à chaque élève de la classe ce qu'il boit le matin (lait, jus de fruits, chocolat, eau ou rien : une seule réponse) et à quelle heure il se lève.""",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "La boisson du matin",
            "partie": _I,
            "enonce": r"Dans cette enquête, qu'est-ce que « la boisson du matin » ?",
            "choix": [r"Un caractère qualitatif", r"Un caractère quantitatif", r"Un individu", r"La population"],
            "bonne": 0,
            "explication": r"""1. **Le vocabulaire** : la population, ce sont les $27$ élèves de la 6e C ; un individu, c'est un élève ; un caractère, c'est ce que l'on étudie pour chaque élève (figure).
2. **La boisson du matin** : on la demande à chaque élève, c'est donc un caractère ; ses valeurs sont « lait », « chocolat »… des mots.
3. **Qualitatif ou quantitatif** : un caractère dont les valeurs sont des mots est qualitatif ; l'heure du lever, elle, est un nombre : c'est un caractère quantitatif.

::: resultat
La boisson du matin est un caractère qualitatif.
:::

::: attention Erreur fréquente
Confondre le caractère (ce que l'on étudie) avec l'individu (l'élève à qui on le demande) ou avec la population (toute la classe).
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Une seule réponse ou plusieurs",
            "partie": _II,
            "enonce": r"Si chaque élève avait pu cocher plusieurs boissons, la somme des effectifs aurait pu dépasser $27$.",
            "reponse": True,
            "explication": r"""1. **Une seule réponse** : chaque élève donne une réponse ; la somme des effectifs est alors égale au nombre d'élèves, $27$.
2. **Plusieurs réponses** : un élève qui boit du lait et du jus de fruits est compté deux fois ; si $5$ élèves cochent deux boissons, on obtient $27 + 5 = 32$ réponses (figure).
3. **Conclure** : on compte alors des réponses, pas des élèves ; la somme des effectifs peut dépasser $27$.

::: resultat
Vrai : avec plusieurs réponses possibles, la somme des effectifs peut dépasser le nombre d'élèves.
:::

::: attention Erreur fréquente
Croire que la somme des effectifs est toujours le nombre de personnes interrogées : c'est vrai seulement quand chacun donne une seule réponse.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Une case effacée",
            "partie": _IV,
            "enonce": r"Voici le tableau des effectifs de la boisson du matin ; une case a été effacée. Combien d'élèves de la 6e C boivent du jus de fruits ?",
            "figure": "x3_enonce",
            "nature": "nombre",
            "reponses": ["6"],
            "acceptees": ["6"],
            "refusees": ["21", "48"],
            "placeholder": "effectif",
            "unite": "élèves",
            "explication": r"""1. **Le contrôle** : chaque élève a donné une seule réponse, donc la somme des effectifs est égale à l'effectif total, $27$ (figure).
2. **Les effectifs connus** : $5 + 9 + 3 + 4 = 21$ élèves.
3. **La case effacée** : $27 - 21 = 6$ élèves boivent du jus de fruits.

::: resultat
$6$ élèves de la 6e C boivent du jus de fruits.
:::

::: attention Erreur fréquente
Répondre $21$, la somme des effectifs connus : il faut encore la retrancher du total, $27$.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Des durées notées autrement",
            "partie": _III,
            "enonce": r"Quatre élèves mesurent chez eux la durée de leur petit-déjeuner et la notent chacun à sa façon. Ranger ces durées de la plus courte à la plus longue.",
            "etapes": [
                r"Léna : $12\ \text{min}.$",
                r"Noé : $13\ \text{min}.$",
                r"Chloé : $840\ \text{s}.$",
                r"Yanis : un quart d'heure.",
            ],
            "explication": r"""1. **Une seule unité** : pour comparer, on convertit toutes les durées en minutes (figure).
2. **Convertir** : un quart d'heure, c'est $60 \div 4 = 15\ \text{min}$ ; $840\ \text{s}$, c'est $840 \div 60 = 14\ \text{min}$.
3. **Ranger** : $12 < 13 < 14 < 15$ : Léna, Noé, Chloé, puis Yanis.

::: resultat
Léna ($12\ \text{min}$), Noé ($13\ \text{min}$), Chloé ($14\ \text{min}$), Yanis ($15\ \text{min}$).
:::

::: attention Erreur fréquente
Placer Chloé en dernier parce que $840$ est le plus grand nombre : il est en secondes, et $840\ \text{s}$ ne font que $14\ \text{min}$.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Deux critères",
            "partie": _V,
            "enonce": r"Le tableau donne l'heure du lever et la boisson de huit élèves de la classe (figure). Combien de ces élèves se lèvent **avant** $7\ \text{h}$ **et** boivent du chocolat ?",
            "figure": "x5_enonce",
            "nature": "nombre",
            "reponses": ["3"],
            "acceptees": ["3"],
            "refusees": ["4", "5"],
            "placeholder": "nombre d'élèves",
            "unite": "élèves",
            "explication": r"""1. **Premier critère, avant $7\ \text{h}$** : on garde Anouk, Capucine, Elsa, Farès et Gaspard ; Bilal, levé à $7\ \text{h}\ 00$ pile, ne se lève pas avant $7\ \text{h}$ (figure).
2. **Second critère, sur les lignes restantes** : parmi ces cinq élèves, Anouk, Elsa et Gaspard boivent du chocolat ; Capucine boit du lait et Farès du jus de fruits.
3. **Compter** : il reste $3$ élèves.

::: resultat
$3$ élèves se lèvent avant $7\ \text{h}$ et boivent du chocolat.
:::

::: attention Erreur fréquente
Garder Bilal, levé à $7\ \text{h}\ 00$ : « avant $7\ \text{h}$ » exclut $7\ \text{h}$ pile.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "vf",
            "niveau": "Approfondissement",
            "theme": "Un diagramme qui trompe",
            "partie": _VI,
            "enonce": r"Un élève dessine ce diagramme en barres des boissons (figure). Il écrit : « La barre du chocolat est sept fois plus haute que celle de l'eau, donc sept fois plus d'élèves boivent du chocolat que de l'eau. » Son raisonnement est juste.",
            "figure": "x6_enonce",
            "reponse": False,
            "explication": r"""1. **Lire l'axe** : la graduation commence à $2$, pas à $0$ (figure).
2. **Les vrais effectifs** : $9$ élèves boivent du chocolat et $3$ boivent de l'eau ; $9 \div 3 = 3$ : il y en a trois fois plus, pas sept.
3. **D'où vient le « sept »** : au-dessus de $2$, la barre du chocolat monte de $9 - 2 = 7$ unités et celle de l'eau de $3 - 2 = 1$ ; l'axe qui ne part pas de $0$ trompe l'œil.

::: resultat
Faux : $9 \div 3 = 3$, il y a trois fois plus d'élèves qui boivent du chocolat ; l'axe ne part pas de $0$ et exagère l'écart.
:::

::: attention Erreur fréquente
Comparer la hauteur des barres sans regarder où commence la graduation : on compare toujours les effectifs lus sur l'axe.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Des conclusions honnêtes",
            "partie": _VI,
            "enonce": r"Dans la 6e C, les effectifs sont : lait $5$, jus de fruits $6$, chocolat $9$, eau $3$, rien $4$. Cocher les conclusions honnêtes.",
            "choix": [r"Dans la 6e C, le chocolat est la boisson la plus citée.",
                      r"Un tiers des élèves de la 6e C boivent du chocolat le matin.",
                      r"$4$ élèves de la 6e C sur $27$ ne boivent rien le matin.",
                      r"La plupart des collégiens de France boivent du chocolat le matin.",
                      r"Plus de la moitié des élèves de la 6e C boivent du chocolat le matin."],
            "bonnes": [0, 1, 2],
            "explication": r"""1. **La population** : on a interrogé les $27$ élèves de la 6e C seulement ; on ne conclut que sur eux (figure).
2. **Les effectifs** : le chocolat ($9$) est la boisson la plus citée ; $9$ sur $27$, c'est un tiers, car $27 \div 3 = 9$ ; $4$ élèves ne boivent rien.
3. **Les conclusions abusives** : les collégiens de France n'ont pas été interrogés ; la moitié de $27$ est $13{,}5$ et $9 < 13{,}5$, ce n'est donc pas plus de la moitié.

::: resultat
Justes : dans la 6e C, le chocolat est la boisson la plus citée ; un tiers des élèves de la 6e C boivent du chocolat ; $4$ élèves de la 6e C sur $27$ ne boivent rien le matin.
:::

::: attention Erreur fréquente
Étendre le résultat à tous les collégiens de France : on conclut seulement sur la population interrogée.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Le tableau à double entrée",
            "partie": _IV,
            "enonce": r"Ce tableau croise le sexe et l'heure du lever des élèves de la classe ; des cases ont été effacées (figure). Combien de garçons se lèvent à $7\ \text{h}$ ou plus tard ?",
            "figure": "x8_enonce",
            "nature": "nombre",
            "reponses": ["9"],
            "acceptees": ["9"],
            "refusees": ["4", "17", "7"],
            "placeholder": "nombre de garçons",
            "unite": "garçons",
            "explication": r"""1. **Une case que l'on peut trouver** : dans la ligne « avant $7\ \text{h}$ », $10 - 6 = 4$ garçons (figure).
2. **La colonne des garçons** : $13 - 4 = 9$ garçons se lèvent à $7\ \text{h}$ ou plus tard.
3. **Contrôler** : les filles : $14 - 6 = 8$ ; la ligne « dès $7\ \text{h}$ » : $8 + 9 = 17$, et $27 - 10 = 17$.

::: resultat
$9$ garçons se lèvent à $7\ \text{h}$ ou plus tard.
:::

::: attention Erreur fréquente
Calculer $13 - 6 = 7$ en mélangeant une case des filles avec la colonne des garçons : on reste dans une même ligne ou dans une même colonne.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
