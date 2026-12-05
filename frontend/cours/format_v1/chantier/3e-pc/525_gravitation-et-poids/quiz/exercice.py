# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Gravitation et poids » (PC 3e, notion 525).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
Le robot lunaire : un robot de 140 kg est envoyé sur la Lune ; avant de se poser, le vaisseau tourne autour de la
Lune, moteurs éteints. g Terre 9,8 N/kg, g Lune 1,6 N/kg ; bras limité à 104 N ; échelle 1 cm pour 80 N.
Les six parties du cours dans l'ordre. Vérifications : verif_quiz.py.
"""
PARTIES = [
    "L’interaction gravitationnelle",
    "Le poids d’un objet",
    "Masse et poids",
    "Le poids sur d’autres astres",
    "La gravitation gouverne les mouvements des astres",
    "Le poids dans des situations concrètes",
]
_GRAV, _POIDS, _MASSE, _ASTRES, _MOUV, _SIT = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le robot lunaire",
    "intro": "Une épreuve en 8 questions : interaction gravitationnelle, poids, masse et poids, poids sur la Lune, mouvement autour d’un astre et calcul d’une charge maximale.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Une agence spatiale envoie sur la Lune un robot explorateur de masse $140$ kg (figure). Avant de se poser, le vaisseau qui le transporte tourne plusieurs fois autour de la Lune, moteurs éteints. Données : $g_{\text{Terre}} = 9{,}8$ N/kg ; $g_{\text{Lune}} = 1{,}6$ N/kg.""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Deux forces d’attraction",
            "partie": _GRAV,
            "enonce": r"Pendant les tours autour de la Lune, la Lune et le robot s’attirent. Comparer la force exercée par la Lune sur le robot et celle exercée par le robot sur la Lune.",
            "choix": [
                r"Elles ont la même valeur.",
                r"Celle de la Lune est bien plus grande, car la Lune est bien plus lourde.",
                r"Celle du robot est nulle : un petit objet n’attire pas un astre.",
                r"Elles sont dirigées dans le même sens.",
            ],
            "bonne": 0,
            "explication": r"""1. **L’interaction** : deux objets qui ont une masse s’attirent ; l’interaction est modélisée par deux forces (figure).
2. **Leurs caractéristiques** : même direction (la droite qui joint les centres), sens opposés, chacune vers l’autre objet.
3. **La valeur** : l’expression $F = G \times \dfrac{m_A \times m_B}{d^2}$ est la même pour les deux forces : elles ont la même valeur.

::: resultat
Les deux forces ont la même valeur (et des sens opposés).
:::

::: attention Erreur fréquente
Croire que l’objet le plus massif attire plus fort : la Lune attire le robot exactement autant que le robot attire la Lune ; c’est l’effet qui diffère, pas la force.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Un poids sur la Lune",
            "partie": _POIDS,
            "enonce": r"Affirmation : « Posé sur la Lune, le robot n’a plus de poids, puisqu’il est très loin de la Terre. »",
            "reponse": False,
            "explication": r"""1. **Le poids** : c’est l’action à distance de l’astre sur lequel se trouve l’objet ; sur la Lune, c’est l’attraction de la Lune (figure).
2. **Ses caractéristiques** : il part du centre de gravité G du robot, il est vertical et dirigé vers le centre de la Lune.
3. **Conclure** : le robot a bien un poids sur la Lune ; l’affirmation est fausse.

::: resultat
Faux : sur la Lune, le robot a un poids, dû à l’attraction de la Lune.
:::

::: attention Erreur fréquente
Penser que seul l’objet sur Terre a un poids : sur tout astre, le poids est l’attraction de cet astre ; il est seulement plus faible sur la Lune.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Le poids sur Terre",
            "partie": _MASSE,
            "enonce": r"Avant le départ, sur Terre, on suspend le robot à un dynamomètre. Quelle valeur indique-t-il, en N ?",
            "nature": "nombre",
            "reponses": ["1372"],
            "acceptees": ["1372"],
            "refusees": ["140", "224", "14", "13720"],
            "placeholder": "valeur en N",
            "explication": r"""1. **Ce que mesure le dynamomètre** : un poids, en newtons (figure).
2. **La relation** : $P = m \times g$, avec $m = 140$ kg et $g_{\text{Terre}} = 9{,}8$ N/kg.
3. **Calculer** : $P = 140 \times 9{,}8 = 1\,372$ N.

::: resultat
Le dynamomètre indique $1\,372$ N.
:::

::: attention Erreur fréquente
Répondre $140$ : c’est la masse, en kg ; un dynamomètre affiche un poids, en N.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Masse et poids sur la Lune",
            "partie": _ASTRES,
            "enonce": r"Une fois posé sur la Lune, que deviennent la masse et le poids du robot ?",
            "choix": [
                r"Sa masse reste $140$ kg ; son poids devient plus petit.",
                r"Sa masse et son poids deviennent plus petits.",
                r"Sa masse devient plus petite ; son poids reste $1\,372$ N.",
                r"Sa masse et son poids ne changent pas.",
            ],
            "bonne": 0,
            "explication": r"""1. **La masse** : c’est la quantité de matière ; elle ne dépend pas du lieu : $140$ kg sur Terre comme sur la Lune (figure).
2. **Le poids** : $P = m \times g$ dépend de l’astre ; $g_{\text{Lune}} = 1{,}6$ N/kg est plus petit que $g_{\text{Terre}} = 9{,}8$ N/kg.
3. **Conclure** : même masse, poids plus petit sur la Lune.

::: resultat
La masse reste $140$ kg ; le poids devient plus petit.
:::

::: attention Erreur fréquente
Dire que l’objet « perd de la masse » sur la Lune : seule l’attraction change, donc seul le poids diminue.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Le poids sur la Lune",
            "partie": _ASTRES,
            "enonce": r"Calculer le poids du robot sur la Lune, en N.",
            "nature": "nombre",
            "reponses": ["224"],
            "acceptees": ["224"],
            "refusees": ["1372", "140", "87,5", "22,4"],
            "placeholder": "poids en N",
            "explication": r"""1. **La relation** : $P = m \times g$, avec le $g$ de l’astre où se trouve le robot (figure).
2. **Les valeurs** : $m = 140$ kg (inchangée) ; $g_{\text{Lune}} = 1{,}6$ N/kg.
3. **Calculer** : $P = 140 \times 1{,}6 = 224$ N, environ $6$ fois moins que sur Terre.

::: resultat
Sur la Lune, le poids du robot vaut $224$ N.
:::

::: attention Erreur fréquente
Diviser la masse par $g$ ($140 \div 1{,}6 = 87{,}5$) : un poids se calcule en multipliant la masse par $g$.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Les tours autour de la Lune",
            "partie": _MOUV,
            "enonce": r"Avant de se poser, le vaisseau tournait autour de la Lune, moteurs éteints. Cocher les affirmations justes.",
            "choix": [
                r"Moteurs éteints, aucune force ne s’exerce sur le vaisseau.",
                r"L’attraction de la Lune courbe sans cesse la trajectoire du vaisseau.",
                r"Sans l’attraction de la Lune, le vaisseau partirait en ligne droite.",
                r"L’attraction de la Lune sur le vaisseau est dirigée dans le sens de son mouvement.",
                r"À bord, le robot a encore un poids, même s’il flotte dans la cabine.",
            ],
            "bonnes": [1, 2, 4],
            "explication": r"""1. **La force qui agit** : moteurs éteints, le vaisseau subit encore l’attraction de la Lune, dirigée vers le centre de la Lune (figure).
2. **Son effet** : sans elle, le vaisseau irait en ligne droite à vitesse constante ; elle courbe sa trajectoire, qui devient presque circulaire.
3. **À bord** : le robot est toujours attiré, il a un poids ; s’il flotte, c’est que le vaisseau et lui « tombent » ensemble autour de la Lune.

::: resultat
Vraies : l’attraction de la Lune courbe la trajectoire ; sans elle, le vaisseau partirait en ligne droite ; le robot a encore un poids, même s’il flotte.
:::

::: attention Erreur fréquente
Croire qu’il faut une force dans le sens du mouvement pour tourner : la force est dirigée vers le centre de l’astre, perpendiculaire au mouvement.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Le bras du robot",
            "partie": _SIT,
            "enonce": r"Sur la Lune, le bras du robot peut soulever des roches dont le poids total ne dépasse pas $104$ N. Quelle masse maximale de roches peut-il soulever, en kg ?",
            "nature": "nombre",
            "reponses": ["65"],
            "acceptees": ["65"],
            "refusees": ["10,6", "166,4", "11", "104"],
            "placeholder": "masse en kg",
            "explication": r"""1. **La relation** : $P = m \times g$, donc $m = \dfrac{P}{g}$ (figure).
2. **Le bon $g$** : les roches sont soulevées sur la Lune : $g_{\text{Lune}} = 1{,}6$ N/kg.
3. **Calculer** : $m = \dfrac{104}{1{,}6} = 65$ kg.

::: resultat
Le bras peut soulever au plus $65$ kg de roches.
:::

::: attention Erreur fréquente
Utiliser $g_{\text{Terre}}$ ($104 \div 9{,}8 \approx 10{,}6$ kg) : sur la Lune, le même bras soulève une masse plus grande, car le poids y est plus faible.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Le bon schéma du poids",
            "partie": _SIT,
            "enonce": r"Trois élèves ont représenté le poids du robot sur la Lune, à l’échelle $1$ cm pour $80$ N (figure). Quel schéma est juste ?",
            "figure": "x8_enonce",
            "choix": [
                r"Le schéma C.",
                r"Le schéma A.",
                r"Le schéma B.",
                r"Aucun des trois.",
            ],
            "bonne": 0,
            "explication": r"""1. **La longueur** : $P = 224$ N, donc $\dfrac{224}{80} = 2{,}8$ cm ; la flèche du schéma A mesure $1{,}75$ cm : elle représente $140$ N, le nombre de la masse : il est faux (figure).
2. **Le point d’application** : le poids part de G ; la flèche du schéma B part du contact de la roue avec le sol : il est faux.
3. **Le schéma C** : flèche partant de G, verticale, vers le bas, de $2{,}8$ cm : toutes les caractéristiques sont justes.

::: resultat
Le schéma C est juste.
:::

::: attention Erreur fréquente
Tracer une flèche de longueur « masse $\div$ échelle » : l’échelle est en newtons, il faut d’abord calculer le poids.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
