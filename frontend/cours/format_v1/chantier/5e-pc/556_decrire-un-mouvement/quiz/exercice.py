# -*- coding: utf-8 -*-
r"""Épreuve de synthèse du chapitre « Décrire un mouvement » (physique-chimie 5e, notion 556).
Consigne du 2026-12-05 : en 5e, 2 quiz de cours + l'épreuve (8 questions, 25 min, parties dans l'ordre du cours).
La sortie au lac (figure x_contexte) : piste cyclable de 8 km (14 h 00 → 14 h 40), chronophotographie de l'arrivée
(figures.ARRIVEE), retour en 1 h 15 min ; vitesses recalculées par verif_quiz.py.
"""
PARTIES = [
    "Mouvement ou immobilité : par rapport à quoi ?",
    "La trajectoire",
    "La vitesse change-t-elle ?",
    "Calculer une vitesse moyenne",
    "Des km/h aux m/s",
    "Les erreurs à éviter",
]
_REF, _TRA, _CHR, _VIT, _CONV, _ERR = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la sortie au lac",
    "intro": "Une épreuve en 8 questions : choisir l’objet de référence, nommer une trajectoire, lire une chronophotographie, calculer des vitesses moyennes, convertir des km/h en m/s et éviter les pièges classiques.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Elio et sa sœur Margaux partent à vélo de leur maison à 14 h 00 pour rejoindre le lac par la piste cyclable, longue de $8$ km, qui serpente entre les champs (schéma). Ils roulent côte à côte et arrivent au lac à 14 h 40. Au bord du lac, Elio photographie l’arrivée de Margaux, qui freine : une image chaque seconde (chronophotographie sous la carte).""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Côte à côte",
            "partie": _REF,
            "enonce": r"Sur la piste, Margaux roule à côté d’Elio, à la même vitesse. Par rapport à Elio, Margaux est…",
            "choix": [r"Immobile", r"En mouvement vers l’avant", r"En mouvement vers l’arrière", r"On ne peut pas le dire, car tous les deux roulent"],
            "bonne": 0,
            "explication": r"""1. **L’objet de référence** : ici, c’est Elio (figure).
2. **La position** : Margaux reste à la même distance d’Elio, au même endroit à côté de lui : sa position par rapport à Elio ne change pas.
3. **Conclure** : on obtient : par rapport à Elio, Margaux est immobile ; par rapport au sol, elle est en mouvement.
::: resultat
Par rapport à Elio, Margaux est immobile.
:::
::: attention Erreur fréquente
Répondre « en mouvement » sans regarder l’objet de référence : c’est vrai par rapport au sol, pas par rapport à Elio.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "La piste qui serpente",
            "partie": _TRA,
            "enonce": r"Elio affirme : « La piste fait des virages, donc notre trajectoire est circulaire. »",
            "reponse": False,
            "explication": r"""1. **Observer la piste** : elle fait des virages irréguliers entre les champs ; elle ne forme pas un cercle (figure).
2. **Les définitions** : circulaire, c’est un cercle ; une courbe quelconque, c’est curviligne.
3. **Conclure** : la trajectoire est curviligne ; on obtient une affirmation fausse.
::: resultat
Faux : la piste est une courbe quelconque ; la trajectoire est curviligne, pas circulaire.
:::
::: attention Erreur fréquente
Appeler « circulaire » toute trajectoire qui tourne : il faut que ce soit un cercle.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "L’arrivée de Margaux",
            "partie": _CHR,
            "enonce": r"D’après la chronophotographie de l’arrivée de Margaux, comment est son mouvement ?",
            "choix": [r"Ralenti", r"Accéléré", r"Uniforme", r"Circulaire"],
            "bonne": 0,
            "explication": r"""1. **La durée entre deux images** : une seconde, toujours la même (figure).
2. **Lire les écarts** : sur la règle, Margaux parcourt $5$ m, puis $4$ m, puis $3$ m, puis $2$ m, puis $1$ m.
3. **Comparer** : les écarts sont de plus en plus petits : la vitesse diminue ; on obtient : le mouvement est ralenti.
::: resultat
Le mouvement de Margaux est ralenti : les écarts diminuent ($5$, $4$, $3$, $2$, $1$ m).
:::
::: attention Erreur fréquente
Croire que des points qui se rapprochent montrent une accélération : des écarts plus petits pour une même durée veulent dire une vitesse plus faible.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La vitesse à l’aller",
            "partie": _VIT,
            "enonce": r"Quelle a été la vitesse moyenne d’Elio et de Margaux à l’aller, en km/h ?",
            "nature": "nombre",
            "reponses": ["12"],
            "acceptees": ["12"],
            "refusees": ["0,2", "20", "3,2", "320"],
            "placeholder": "vitesse en km/h",
            "explication": r"""1. **Les données** : la distance est $8$ km ; la durée va de 14 h 00 à 14 h 40 : $40$ min (figure).
2. **La proportionnalité** : $8$ km en $40$ min, donc $4$ km en $20$ min, donc $3 \times 4 = 12$ km en $60$ min, soit en $1$ h.
3. **Conclure** : en une heure, ils parcourraient $12$ km ; on obtient $v = 12$ km/h.
::: resultat
Leur vitesse moyenne à l’aller est de $12$ km/h.
:::
::: attention Erreur fréquente
Diviser $8$ par $40$ ou par $0{,}4$ : $40$ min ne font pas $0{,}4$ h ; il faut raisonner sur une heure entière.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Le compteur d’Elio",
            "partie": _CONV,
            "enonce": r"Sur une ligne droite, le compteur du vélo d’Elio indique $18$ km/h. Quelle est cette vitesse en m/s ?",
            "choix": [r"$5$ m/s", r"$64{,}8$ m/s", r"$18$ m/s", r"$0{,}5$ m/s"],
            "bonne": 0,
            "explication": r"""1. **La règle** : $1$ m/s $= 3{,}6$ km/h ; des km/h aux m/s, on divise par $3{,}6$ (figure).
2. **Le calcul** : $18 \div 3{,}6 = 5$.
3. **Conclure** : on obtient $18$ km/h $= 5$ m/s : Elio avance de $5$ m chaque seconde.
::: resultat
$18$ km/h $= 5$ m/s.
:::
::: attention Erreur fréquente
Multiplier par $3{,}6$ au lieu de diviser : $64{,}8$ m/s, ce serait plus vite qu’une voiture sur l’autoroute.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Qui va le plus vite ?",
            "partie": _CONV,
            "enonce": r"Sur la piste, Elio roule à $18$ km/h ; un joggeur court à $3$ m/s et une fille en rollers file à $6$ m/s. Cocher toutes les affirmations justes.",
            "choix": [
                r"Le joggeur va moins vite qu’Elio.",
                r"La fille en rollers va moins vite qu’Elio, car $6$ est plus petit que $18$.",
                r"$6$ m/s $= 21{,}6$ km/h.",
                r"Pour comparer ces vitesses, il faut les exprimer dans la même unité.",
                r"$3$ m/s $= 0{,}83$ km/h.",
            ],
            "bonnes": [0, 2, 3],
            "explication": r"""1. **Même unité** : on convertit en km/h, en multipliant par $3{,}6$ : $3$ m/s $= 10{,}8$ km/h et $6$ m/s $= 21{,}6$ km/h (figure).
2. **Comparer** : $10{,}8$ km/h $<$ $18$ km/h $<$ $21{,}6$ km/h : le joggeur va moins vite qu’Elio, la fille en rollers plus vite.
3. **Les pièges** : on ne compare pas $6$ et $18$ dans des unités différentes ; diviser $3$ par $3{,}6$ donne une valeur fausse ; on obtient trois affirmations justes.
::: resultat
Vraies : le joggeur va moins vite qu’Elio ; $6$ m/s $= 21{,}6$ km/h ; il faut comparer dans la même unité.
:::
::: attention Erreur fréquente
Comparer les nombres sans regarder les unités : $6$ m/s est plus rapide que $18$ km/h.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Le retour en côte",
            "partie": _ERR,
            "enonce": r"Au retour, la piste monte : ils mettent 1 h 15 min pour parcourir les $8$ km. Quelle est leur vitesse moyenne au retour, en km/h ?",
            "nature": "nombre",
            "reponses": ["6,4"],
            "acceptees": ["6,4", "6.4"],
            "refusees": ["6,96", "7", "0,53", "10"],
            "placeholder": "vitesse en km/h",
            "explication": r"""1. **Convertir la durée** : $15$ min, c’est un quart d’heure : $0{,}25$ h ; donc 1 h 15 min $= 1{,}25$ h (figure).
2. **Le calcul** : $v = d \div t = 8 \div 1{,}25 = 6{,}4$.
3. **Conclure** : on obtient une vitesse moyenne de $6{,}4$ km/h au retour.
::: resultat
Leur vitesse moyenne au retour est de $6{,}4$ km/h.
:::
::: attention Erreur fréquente
Écrire 1 h 15 min $= 1{,}15$ h : une heure compte $60$ minutes, pas $100$.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "vf",
            "niveau": "Approfondissement",
            "theme": "Durée en heures",
            "partie": _ERR,
            "enonce": r"Elio affirme : « Pour obtenir une vitesse en km/h, je dois d’abord exprimer la durée en heures. »",
            "reponse": True,
            "explication": r"""1. **La formule** : $v = d \div t$ ; l’unité de la vitesse dépend des unités de $d$ et de $t$ (figure).
2. **Les unités** : une distance en km divisée par une durée en heures donne des km/h ; divisée par des minutes, elle donnerait des km par minute.
3. **Conclure** : on obtient une affirmation juste : Elio a raison.
::: resultat
Vrai : pour une vitesse en km/h, la distance est en km et la durée en heures.
:::
::: attention Erreur fréquente
Diviser des km par des minutes et écrire « km/h » : l’unité ne correspond pas aux données.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
