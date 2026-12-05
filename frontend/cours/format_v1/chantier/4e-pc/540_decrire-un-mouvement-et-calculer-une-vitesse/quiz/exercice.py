# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Décrire un mouvement et calculer une vitesse » (PC 4e, notion 540).

Consigne du 2026-12-02 : un vrai exercice (une situation, questions enchaînées), 25 min.
Le footing de Yanis dans un parc : départ (chronophotographie, positions toutes les 0,5 s), allée droite de 0 à 4 min
(840 m), arrêt au passage piéton de 4 à 6 min, tour du bassin circulaire à allure régulière de 6 à 10 min (de 840 à
1 500 m). 840 ÷ 240 = 3,5 m/s = 12,6 km/h ; 660 ÷ 240 = 2,75 m/s = 9,9 km/h ; 1 500 ÷ 600 = 2,5 m/s = 9 km/h.
Six parties du cours, dans l'ordre (P0, P1, P2, P3, P3, P4, P5, P5). Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Un mouvement dépend de l’observateur",
    "La trajectoire",
    "Une vitesse qui change ou non : la chronophotographie",
    "Calculer une vitesse moyenne",
    "Caractériser une vitesse",
    "Le graphique distance-temps",
]
_REFERENCE, _TRAJECTOIRE, _CHRONO, _MOYENNE, _CARACTERISER, _GRAPHIQUE = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le footing de Yanis",
    "intro": "Une épreuve en 8 questions : objet de référence, trajectoire, chronophotographie, vitesse moyenne et conversion, caractéristiques d’une vitesse, graphique distance-temps.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Yanis fait un footing dans un parc, une montre GPS au poignet. Il démarre, court sur une longue allée toute droite, attend au passage piéton, puis fait le tour d’un grand bassin circulaire à allure régulière.
La montre enregistre la distance parcourue au cours du temps (graphique ci-dessous).""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "La montre GPS",
            "partie": _REFERENCE,
            "enonce": r"Pendant le footing, par rapport à quoi la montre GPS de Yanis est-elle immobile ?",
            "choix": [
                r"Le poignet de Yanis.",
                r"L’allée du parc.",
                r"Le bord du bassin.",
                r"Un banc du parc.",
            ],
            "bonne": 0,
            "explication": r"""1. **Le critère** : un objet est immobile par rapport à une référence si sa position par rapport à elle ne change pas (figure).
2. **Le poignet** : la montre y est attachée ; elle reste toujours au même endroit du poignet : elle est immobile par rapport à lui.
3. **Le parc** : l’allée, le bassin et le banc sont fixes ; la montre s’en éloigne ou s’en rapproche : elle est en mouvement par rapport à eux.

::: resultat
Le poignet de Yanis.
:::

::: attention Erreur fréquente
Dire « la montre bouge » sans préciser par rapport à quoi : elle bouge par rapport au parc, mais pas par rapport au poignet.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Autour du bassin",
            "partie": _TRAJECTOIRE,
            "enonce": r"Affirmation : « Par rapport au sol, la trajectoire de Yanis autour du bassin est rectiligne. »",
            "reponse": False,
            "explication": r"""1. **La trajectoire** : c’est l’ensemble des positions successives occupées par Yanis (figure).
2. **Autour du bassin** : le bassin est circulaire ; en suivant son bord, Yanis décrit un cercle.
3. **La conclusion** : la trajectoire est circulaire, pas rectiligne ; elle n’était rectiligne que sur l’allée droite. L’affirmation est fausse.

::: resultat
Faux : autour du bassin, la trajectoire est circulaire.
:::

::: attention Erreur fréquente
Confondre « à allure régulière » et « en ligne droite » : l’allure concerne la vitesse, la forme du chemin, c’est la trajectoire.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Le départ",
            "partie": _CHRONO,
            "enonce": r"La chronophotographie montre les positions de Yanis au départ, toutes les $0{,}5$ s. Quel est son mouvement pendant ces premières secondes ?",
            "figure": "x3_enonce",
            "choix": [
                r"Accéléré.",
                r"Uniforme.",
                r"Ralenti.",
                r"Circulaire.",
            ],
            "bonne": 0,
            "explication": r"""1. **Les intervalles** : les positions sont prises toutes les $0{,}5$ s, à intervalles de temps égaux (figure).
2. **Les écarts** : entre deux positions successives, les écarts augmentent : $0{,}175$ m, puis $0{,}525$ m, $0{,}875$ m, $1{,}225$ m et $1{,}575$ m.
3. **La conclusion** : pendant chaque demi-seconde, Yanis parcourt une distance de plus en plus grande : son mouvement est accéléré.

::: resultat
Accéléré.
:::

::: attention Erreur fréquente
Répondre « circulaire » : c’est une forme de trajectoire ; ici la question porte sur l’évolution de la vitesse.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Sur l’allée",
            "partie": _MOYENNE,
            "enonce": r"D’après le graphique, Yanis parcourt $840$ m pendant les $4$ premières minutes. Calculer sa vitesse moyenne sur ce parcours, en m/s.",
            "nature": "nombre",
            "reponses": ["3,5"],
            "acceptees": ["3,5", "3,50"],
            "refusees": ["210", "0,29", "12,6"],
            "unite": "m/s",
            "placeholder": "vitesse en m/s",
            "explication": r"""1. **Les unités** : pour obtenir des m/s, la distance doit être en mètres et la durée en secondes : $4$ min $= 4 \times 60 = 240$ s (figure).
2. **La formule** : $v = \dfrac{d}{t}$.
3. **Le calcul** : $v = 840 \div 240 = 3{,}5$ m/s.

::: resultat
$3{,}5$ m/s.
:::

::: attention Erreur fréquente
Diviser par $4$ sans convertir : $840 \div 4 = 210$ donne des mètres par minute, pas des m/s.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "En km/h",
            "partie": _MOYENNE,
            "enonce": r"Convertir en km/h la vitesse de Yanis sur l’allée.",
            "nature": "nombre",
            "reponses": ["12,6"],
            "acceptees": ["12,6", "12,60"],
            "refusees": ["0,97", "3,5", "210"],
            "unite": "km/h",
            "placeholder": "vitesse en km/h",
            "explication": r"""1. **La règle** : $1$ m/s $= 3{,}6$ km/h ; pour passer des m/s aux km/h, on multiplie par $3{,}6$ (figure).
2. **Le calcul** : $3{,}5 \times 3{,}6 = 12{,}6$ km/h.
3. **Le contrôle** : en une heure, à $3{,}5$ m/s, Yanis parcourrait $3{,}5 \times 3~600 = 12~600$ m, soit $12{,}6$ km.

::: resultat
$12{,}6$ km/h.
:::

::: attention Erreur fréquente
Diviser par $3{,}6$ : le nombre en km/h est toujours plus grand que le nombre en m/s.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "La vitesse autour du bassin",
            "partie": _CARACTERISER,
            "enonce": r"Autour du bassin, Yanis court à allure régulière. Cocher les affirmations vraies.",
            "choix": [
                r"Comme son allure est régulière, sa vitesse ne change pas.",
                r"La valeur de sa vitesse reste la même.",
                r"La flèche qui représente sa vitesse est tangente au bord du bassin.",
                r"Son mouvement est rectiligne uniforme.",
                r"La direction de sa vitesse change à chaque instant.",
            ],
            "bonnes": [1, 2, 4],
            "explication": r"""1. **La valeur** : à allure régulière, Yanis parcourt des distances égales en des durées égales : la valeur de sa vitesse est constante (vrai) ; les flèches ont toutes la même longueur (figure).
2. **La direction** : la flèche reste tangente au cercle (vrai) ; elle tourne donc sans cesse : la direction change à chaque instant (vrai).
3. **La conclusion** : une vitesse est définie par sa direction, son sens et sa valeur ; la direction change, donc la vitesse change (faux pour « ne change pas »). Le mouvement est circulaire uniforme, pas rectiligne (faux).

::: resultat
Vraies : la valeur reste la même ; la flèche est tangente au bord du bassin ; la direction change à chaque instant.
:::

::: attention Erreur fréquente
Croire qu’une vitesse de valeur constante ne change pas : sur un cercle, sa direction change en permanence.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Le tour du bassin",
            "partie": _GRAPHIQUE,
            "enonce": r"D’après le graphique, calculer la vitesse de Yanis autour du bassin, de la $6^{e}$ à la $10^{e}$ minute, en km/h.",
            "nature": "nombre",
            "reponses": ["9,9"],
            "acceptees": ["9,9", "9,90"],
            "refusees": ["165", "2,75", "22,5"],
            "unite": "km/h",
            "placeholder": "vitesse en km/h",
            "explication": r"""1. **La lecture** : à $6$ min, Yanis a parcouru $840$ m ; à $10$ min, $1~500$ m : autour du bassin, il parcourt $1~500 - 840 = 660$ m en $4$ min (figure).
2. **En m/s** : $4$ min $= 240$ s ; $v = 660 \div 240 = 2{,}75$ m/s.
3. **En km/h** : $2{,}75 \times 3{,}6 = 9{,}9$ km/h.

::: resultat
$9{,}9$ km/h.
:::

::: attention Erreur fréquente
Prendre la distance totale $1~500$ m au lieu de la distance parcourue pendant cette phase : on soustrait les deux lectures.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "La vitesse moyenne du footing",
            "partie": _GRAPHIQUE,
            "enonce": r"Quelle est la vitesse moyenne de Yanis sur tout le footing, arrêt compris ?",
            "choix": [
                r"$9$ km/h",
                r"$11{,}25$ km/h",
                r"$150$ km/h",
                r"$2{,}5$ km/h",
            ],
            "bonne": 0,
            "explication": r"""1. **Le trajet entier** : $1~500$ m en $10$ min, soit $600$ s, en comptant les $2$ min d’arrêt (figure).
2. **En m/s** : $v = 1~500 \div 600 = 2{,}5$ m/s.
3. **En km/h** : $2{,}5 \times 3{,}6 = 9$ km/h. Faire la moyenne des deux allures, ou oublier l’arrêt, donne $11{,}25$ km/h ; $150$ et $2{,}5$ sont des valeurs dans d’autres unités.

::: resultat
$9$ km/h.
:::

::: attention Erreur fréquente
Faire la moyenne des vitesses des deux phases : la vitesse moyenne se calcule avec la distance totale et la durée totale, arrêt compris.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
