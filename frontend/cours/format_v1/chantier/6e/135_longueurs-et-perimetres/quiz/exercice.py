# -*- coding: utf-8 -*-
r"""Épreuve de synthèse du chapitre « Longueurs et périmètres » (6e, notion 135).
De la 6e au CE1 : 2 quiz de cours puis cette épreuve (numéro 4). Autour de l'exposition de fin d'année :
unités, estimation, conversions (unités mélangées, longueurs égales), périmètre d'un cadre, report au compas,
guirlande avec une porte, comparaison dans la même unité.
Les huit questions couvrent les six parties du cours. Données différentes du cours, des exercices et de la fiche.
Tout est recalculé par verif_quiz.py.
"""
PARTIES = [
    "Les unités de longueur",
    "Convertir une longueur",
    "Mesurer, comparer, estimer",
    "Le périmètre d'un polygone",
    "Reporter des longueurs au compas",
    "Résoudre un problème de longueurs",
]
_I, _II, _III, _IV, _V, _VI = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : l'exposition de fin d'année",
    "intro": "Une épreuve en 8 questions autour d'une exposition : unités et estimations, conversions, périmètre d'un cadre, report au compas, guirlande et comparaison de longueurs.",
    "duree": 15,
    "parties": PARTIES,
    "contexte": r"""Pour l'exposition de fin d'année, la classe encadre des dessins et décore la salle avec une guirlande.""",
    "questions": [
        {
            "id": "x1",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Les unités",
            "partie": _I,
            "enonce": r"Le couloir de l'exposition mesure $0{,}4$ hm, c'est-à-dire $40$ m.",
            "reponse": True,
            "explication": r"""1. **Le sens du préfixe** : « hecto » signifie cent, donc $1$ hm $= 100$ m (figure).
2. **Convertir** : $0{,}4$ hm $= 0{,}4 \times 100$ m $= 40$ m.
3. **Contrôler** : on passe à une unité plus petite, le nombre augmente ($40 > 0{,}4$).

::: resultat
Vrai : $0{,}4$ hm $= 40$ m.
:::

::: attention Erreur fréquente
Confondre hecto (cent) et déca (dix) : $0{,}4$ dam ne ferait que $4$ m.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Estimer",
            "partie": _III,
            "enonce": r"Quelle longueur est vraisemblable pour le côté d'un cadre de dessin ?",
            "choix": [r"$42$ cm", r"$42$ m", r"$42$ mm", r"$42$ km"],
            "bonne": 0,
            "explication": r"""1. **Se donner des repères** : $1$ cm, la largeur d'un ongle ; $1$ m, un grand pas (figure).
2. **Comparer** : $42$ mm, à peine quatre ongles côte à côte, c'est trop petit ; $42$ m dépasse une piscine de $25$ m ; $42$ km, c'est la distance d'un marathon.
3. **Choisir** : $42$ cm, un peu moins d'un demi-mètre, convient pour un cadre de dessin.

::: resultat
Le côté du cadre mesure $42$ cm.
:::

::: attention Erreur fréquente
Choisir l'unité au hasard : un résultat comme « un cadre de $42$ m » signale une erreur d'unité.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Unités mélangées",
            "partie": _II,
            "enonce": r"Une guirlande mesure $4$ m $5$ cm. Combien de centimètres cela fait-il ?",
            "nature": "nombre",
            "reponses": ["405"],
            "acceptees": ["405"],
            "refusees": ["45", "450", "4,05", "4005"],
            "placeholder": "nombre de cm",
            "explication": r"""1. **Convertir les mètres** : $1$ m $= 100$ cm, donc $4$ m $= 400$ cm (figure).
2. **Ajouter les centimètres** : $400 + 5 = 405$ cm.
3. **Contrôler en mètres** : $5$ cm, ce sont $5$ centièmes de mètre ; $4$ m $5$ cm $= 4{,}05$ m $= 405$ cm.

::: resultat
La guirlande mesure $405$ cm.
:::

::: attention Erreur fréquente
Écrire $4{,}5$ m, donc $450$ cm : $5$ cm ne sont pas $5$ dixièmes de mètre mais $5$ centièmes.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Périmètre",
            "partie": _IV,
            "enonce": r"Un cadre rectangulaire mesure $42$ cm sur $29{,}7$ cm. Quel est son périmètre ?",
            "choix": [r"$143{,}4$ cm", r"$71{,}7$ cm", r"$1\,247{,}4$ cm", r"$114{,}6$ cm"],
            "bonne": 0,
            "explication": r"""1. **Le contour** : le cadre a $4$ côtés, deux de $42$ cm et deux de $29{,}7$ cm (figure).
2. **Additionner les quatre côtés** : $42 + 29{,}7 + 42 + 29{,}7 = 143{,}4$.
3. **Contrôler** : $2 \times 42 = 84$ et $2 \times 29{,}7 = 59{,}4$ ; $84 + 59{,}4 = 143{,}4$.

::: resultat
Le périmètre du cadre est $143{,}4$ cm.
:::

::: attention Erreur fréquente
N'additionner que deux côtés ($71{,}7$ cm) : le contour comprend les **quatre** côtés.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "associer",
            "niveau": "Entraînement",
            "theme": "Longueurs égales",
            "partie": _II,
            "enonce": r"Associer chaque longueur à la longueur égale.",
            "gauche": [r"$0{,}26$ km", r"$26$ dm", r"$26$ mm", r"$2{,}6$ dam"],
            "droite": [r"$260$ m", r"$260$ cm", r"$2{,}6$ cm", r"$26$ m"],
            "explication": r"""1. **Écrire les relations** : $1$ km $= 1\,000$ m ; $1$ dm $= 10$ cm ; $10$ mm $= 1$ cm ; $1$ dam $= 10$ m (figure).
2. **Vers une unité plus petite, on multiplie** : $0{,}26 \times 1\,000 = 260$ m ; $26 \times 10 = 260$ cm ; $2{,}6 \times 10 = 26$ m.
3. **Vers une unité plus grande, on divise** : $26 \div 10 = 2{,}6$, donc $26$ mm $= 2{,}6$ cm.

::: resultat
$0{,}26$ km $= 260$ m ; $26$ dm $= 260$ cm ; $26$ mm $= 2{,}6$ cm ; $2{,}6$ dam $= 26$ m.
:::

::: attention Erreur fréquente
Associer $26$ dm et $26$ m parce que le nombre est le même : $26$ dm ne font que $2{,}6$ m.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Reporter au compas",
            "partie": _V,
            "enonce": r"Lou reporte au compas les côtés $AB$, $BC$, $CD$ et $DA$ d'un cadre, bout à bout, sur une demi-droite graduée en centimètres (figure). Cocher les affirmations justes.",
            "figure": "x6_enonce",
            "choix": [
                r"Le périmètre du cadre est $12$ cm",
                r"$AB = 3{,}5$ cm",
                r"$CD = 3{,}5$ cm",
                r"$BC = 6$ cm",
                r"$DA = 12$ cm",
            ],
            "bonnes": [0, 1, 2],
            "explication": r"""1. **Lire les graduations des arcs** : $3{,}5$ ; $6$ ; $9{,}5$ ; $12$ (figure).
2. **Chaque côté est un écart entre deux arcs** : $AB = 3{,}5$ ; $BC = 6 - 3{,}5 = 2{,}5$ ; $CD = 9{,}5 - 6 = 3{,}5$ ; $DA = 12 - 9{,}5 = 2{,}5$ (en cm).
3. **Le périmètre** : les côtés mis bout à bout vont de $O$ à $12$, donc $12$ cm ; contrôle : $3{,}5 + 2{,}5 + 3{,}5 + 2{,}5 = 12$.

::: resultat
Justes : le périmètre est $12$ cm ; $AB = 3{,}5$ cm ; $CD = 3{,}5$ cm.
:::

::: attention Erreur fréquente
Lire la graduation d'un arc comme la longueur d'un côté ($BC = 6$ cm) : un côté est la **différence** de deux graduations.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Un contour avec une porte",
            "partie": _VI,
            "enonce": r"La guirlande fait le tour de la salle, un rectangle de $7{,}5$ m sur $5$ m, sauf devant la porte, large de $1{,}1$ m. Quelle longueur de guirlande faut-il, en mètres ?",
            "nature": "nombre",
            "reponses": ["23,9"],
            "acceptees": ["23,9", "23.9", "23,90"],
            "refusees": ["25", "26,1", "11,4", "13,6", "24"],
            "placeholder": "nombre à virgule",
            "explication": r"""1. **Comprendre** : on cherche le contour de la salle, moins la largeur de la porte (figure).
2. **Le périmètre de la salle** : $7{,}5 + 5 + 7{,}5 + 5 = 25$ m.
3. **Retirer la porte** : $25 - 1{,}1 = 23{,}9$ m ; contrôle : $23{,}9 + 1{,}1 = 25$.

::: resultat
Il faut $23{,}9$ m de guirlande.
:::

::: attention Erreur fréquente
Ajouter la largeur de la porte ($26{,}1$ m) au lieu de la retirer : devant la porte, il n'y a pas de guirlande.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "vf",
            "niveau": "Approfondissement",
            "theme": "Comparer dans la même unité",
            "partie": _III,
            "enonce": r"Le dessin de Tom mesure $0{,}7$ m de large, celui de Léa $690$ mm. Le dessin de Léa est le plus large, car $690 > 0{,}7$.",
            "reponse": False,
            "explication": r"""1. **Même unité** : $1$ m $= 1\,000$ mm, donc $0{,}7$ m $= 700$ mm (figure).
2. **Comparer** : $700 > 690$ ; le dessin de Tom est le plus large.
3. **L'écart** : $700 - 690 = 10$ mm, soit $1$ cm.

::: resultat
Faux : le dessin de Tom ($700$ mm) est plus large que celui de Léa ($690$ mm), de $1$ cm.
:::

::: attention Erreur fréquente
Comparer les nombres sans regarder les unités : on écrit d'abord les deux longueurs dans la **même unité**.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
