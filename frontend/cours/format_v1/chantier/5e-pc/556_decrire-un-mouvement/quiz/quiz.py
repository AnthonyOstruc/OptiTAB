# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Décrire un mouvement » (physique-chimie 5e, notion 556).

Format : format_v1/QUIZ.md ; en 5e, 2 quiz de 5 questions qui couvrent ensemble tout le cours, puis l'épreuve de
synthèse (exercice.py) — consigne du 2026-12-05.
Figures : figures/figures.py (télécabine, escalier roulant, cinq trajectoires, quatre chronophotographies, balle de
golf, randonnée, drone, compteur de moto, étiquettes de vitesses, cahier de Jade, sortie au lac). Trajectoires et
chronophotographies tracées depuis leurs positions ; vitesses calculées et rangées depuis leurs relevés.
Vérifications : verif_quiz.py.
Parties = sections I à VI du cours (cours_558.txt) ; quiz _P[0:3] et _P[3:6].
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_556", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 556,
    "titre": "Décrire un mouvement",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]
_n = len(_P)

_LISTE = [
    # ================================================================ quiz 1 : référence, trajectoire, chronophotographie
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La télécabine",
        "partie": _P[0],
        "enonce": r"Hugo est assis dans une télécabine qui monte vers le sommet (figure). Par rapport à quel objet Hugo est-il immobile ?",
        "figure": "a1_enonce",
        "choix": [r"Par rapport à son siège dans la cabine", r"Par rapport au sol de la station", r"Par rapport au sommet de la montagne",
                  r"Par rapport à rien : la cabine bouge, donc Hugo bouge"],
        "bonne": 0,
        "explication": r"""1. **Choisir la référence** : on compare la position d’Hugo à celle de chaque objet proposé (figure).
2. **Comparer** : la cabine emmène Hugo et son siège ensemble : sa position par rapport au siège ne change pas ; par rapport au sol et au sommet, elle change.
3. **Conclure** : on obtient : Hugo est immobile par rapport à son siège, en mouvement par rapport au sol.
::: resultat
Hugo est immobile par rapport à son siège dans la cabine.
:::
::: attention Erreur fréquente
Dire qu’Hugo bouge « tout court » : immobile ou en mouvement, cela dépend toujours de l’objet de référence.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "L’escalier roulant",
        "partie": _P[0],
        "enonce": r"Maya reste immobile sur une marche de l’escalier roulant qui monte à l’étage du magasin (figure). Elle affirme : « Par rapport au sol du magasin, je suis immobile. »",
        "figure": "a2_enonce",
        "reponse": False,
        "explication": r"""1. **La référence** : Maya choisit le sol du magasin (figure).
2. **La position** : l’escalier l’emmène du rez-de-chaussée vers l’étage : sa position par rapport au sol change.
3. **Conclure** : par rapport au sol, Maya est en mouvement ; elle n’est immobile que par rapport à sa marche ; on obtient une affirmation fausse.
::: resultat
Faux : par rapport au sol du magasin, Maya est en mouvement ; elle est immobile par rapport à sa marche.
:::
::: attention Erreur fréquente
Croire qu’on est immobile dès qu’on ne marche pas : c’est l’escalier qui déplace Maya par rapport au sol.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Cinq trajectoires",
        "partie": _P[1],
        "enonce": r"Voici les positions successives de cinq objets et leur trajectoire en pointillés (figure). Combien de ces trajectoires sont rectilignes ?",
        "figure": "a3_enonce",
        "nature": "nombre",
        "reponses": ["2"],
        "acceptees": ["2"],
        "refusees": ["1", "3", "5", "0"],
        "placeholder": "nombre de trajectoires",
        "explication": r"""1. **Relier les positions** : pour chaque objet, on regarde la forme de la ligne qui relie ses positions (figure).
2. **Les droites** : le tramway avance en ligne droite ; la goutte tombe en ligne droite, verticale : deux trajectoires rectilignes.
3. **Les autres** : le siège du carrousel décrit un cercle (circulaire) ; la balle et le papillon suivent des courbes (curvilignes) ; on obtient $2$.
::: resultat
$2$ trajectoires sont rectilignes : celle du tramway et celle de la goutte.
:::
::: attention Erreur fréquente
Oublier la goutte parce que sa trajectoire est verticale : une droite reste une droite, qu’elle soit horizontale ou verticale.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Quatre chronophotographies",
        "partie": _P[2],
        "enonce": r"Voici quatre chronophotographies, avec une position toutes les $0{,}5$ s (figure). Associer chaque objet à la description de son mouvement.",
        "figure": "a4_enonce",
        "gauche": [r"La luge", r"Le palet de curling", r"Le petit train du manège", r"Le kayak sur la rivière"],
        "droite": [r"Rectiligne et accéléré.", r"Rectiligne et ralenti.", r"Circulaire et uniforme.", r"Curviligne et uniforme."],
        "explication": r"""1. **La trajectoire** : on regarde la forme du chemin : une droite pour la luge et le palet, un cercle pour le petit train, une courbe pour le kayak (figure).
2. **La vitesse** : les écarts grandissent pour la luge (accéléré), rétrécissent pour le palet (ralenti), restent égaux pour le petit train et le kayak (uniforme).
3. **Assembler** : on combine la forme et les écarts ; on obtient les quatre associations.
::: resultat
Luge : rectiligne et accéléré ; palet : rectiligne et ralenti ; petit train : circulaire et uniforme ; kayak : curviligne et uniforme.
:::
::: attention Erreur fréquente
Croire qu’un mouvement qui tourne ne peut pas être uniforme : la forme du chemin et l’évolution de la vitesse sont deux choses différentes.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "La balle de golf",
        "partie": _P[2],
        "enonce": r"Une balle de golf roule vers le trou ; la chronophotographie montre une position toutes les $0{,}2$ s, au-dessus d’une règle graduée en centimètres (figure). Cocher toutes les affirmations justes.",
        "figure": "a5_enonce",
        "choix": [
            r"La trajectoire de la balle est rectiligne.",
            r"Le mouvement de la balle est ralenti.",
            r"Le mouvement est uniforme, puisque la balle va toujours dans la même direction.",
            r"D’une image à la suivante, la balle parcourt chaque fois $6$ cm de moins.",
            r"La vitesse augmente, puisque les positions se rapprochent.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **La trajectoire** : les positions sont alignées : la trajectoire est rectiligne (figure).
2. **Les écarts** : on lit $0$, $24$, $42$, $54$ et $60$ cm : la balle parcourt $24$ cm, puis $18$, puis $12$, puis $6$ cm : chaque fois $6$ cm de moins.
3. **La vitesse** : pour des durées égales, les écarts diminuent : le mouvement est ralenti ; on obtient trois affirmations justes.
::: resultat
Vraies : la trajectoire est rectiligne ; le mouvement est ralenti ; la balle parcourt chaque fois $6$ cm de moins.
:::
::: attention Erreur fréquente
Confondre trajectoire et vitesse : aller toujours dans la même direction ne veut pas dire garder la même vitesse.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : vitesse moyenne, conversions, erreurs
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La randonnée de Malik",
        "partie": _P[3],
        "enonce": r"Malik part du village pour rejoindre le refuge à pied (figure). Quelle est sa vitesse moyenne ?",
        "figure": "b1_enonce",
        "choix": [r"$4{,}5$ km/h", r"$72$ km/h", r"$0{,}22$ km/h", r"$14$ km/h"],
        "bonne": 0,
        "explication": r"""1. **Les données** : la distance est $18$ km ; Malik part à 9 h 00 et arrive à 13 h 00 : la durée est $4$ h (figure).
2. **La formule** : $v = d \div t = 18 \div 4 = 4{,}5$.
3. **L’unité** : des km divisés par des heures donnent des km/h ; on obtient $4{,}5$ km/h, une vitesse normale pour un marcheur.
::: resultat
La vitesse moyenne de Malik est de $4{,}5$ km/h.
:::
::: attention Erreur fréquente
Multiplier la distance par la durée ($72$) ou diviser la durée par la distance ($0{,}22$) : la vitesse, c’est la distance divisée par la durée.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le drone de Nina",
        "partie": _P[3],
        "enonce": r"Le drone de Nina parcourt $600$ m en ligne droite en $1$ min (figure). Nina affirme : « Sa vitesse moyenne est de $10$ m/s. »",
        "figure": "b2_enonce",
        "reponse": True,
        "explication": r"""1. **Convertir la durée** : pour une vitesse en m/s, la durée doit être en secondes : $1$ min $= 60$ s (figure).
2. **Le calcul** : $v = d \div t = 600 \div 60 = 10$.
3. **Conclure** : on obtient $10$ m/s : Nina a raison.
::: resultat
Vrai : $v = 600 \div 60 = 10$ m/s.
:::
::: attention Erreur fréquente
Diviser par $1$ sans convertir et trouver $600$ : ce serait $600$ mètres par minute, pas par seconde.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le compteur de la moto",
        "partie": _P[4],
        "enonce": r"Le compteur de la moto indique sa vitesse (figure). Quelle est cette vitesse en m/s ?",
        "figure": "b3_enonce",
        "nature": "nombre",
        "reponses": ["15"],
        "acceptees": ["15"],
        "refusees": ["194,4", "54", "1,5", "150"],
        "placeholder": "vitesse en m/s",
        "explication": r"""1. **Lire le compteur** : $54$ km/h (figure).
2. **La règle** : $1$ m/s $= 3{,}6$ km/h ; des km/h aux m/s, on divise par $3{,}6$ : $54 \div 3{,}6 = 15$.
3. **Conclure** : on obtient $15$ m/s : la moto avance de $15$ m chaque seconde.
::: resultat
$54$ km/h $= 15$ m/s.
:::
::: attention Erreur fréquente
Multiplier par $3{,}6$ ($194{,}4$) : une vitesse en m/s s’écrit avec un nombre plus petit qu’en km/h.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Du plus lent au plus rapide",
        "partie": _P[4],
        "enonce": r"Voici quatre vitesses (figure). Les ranger de la plus petite à la plus grande.",
        "figure": "b4_enonce",
        "etapes": [r"Les rollers ($5$ m/s).", r"La trottinette ($20$ km/h).", r"Le cheval au galop ($50$ km/h).", r"La balle de tennis ($40$ m/s)."],
        "explication": r"""1. **Même unité** : on convertit les m/s en km/h, en multipliant par $3{,}6$ : $5$ m/s $= 18$ km/h et $40$ m/s $= 144$ km/h (figure).
2. **Comparer** : $18$ km/h, puis $20$ km/h, puis $50$ km/h, puis $144$ km/h.
3. **Conclure** : on obtient l’ordre : rollers, trottinette, cheval, balle de tennis.
::: resultat
Ordre : les rollers ($18$ km/h), la trottinette ($20$ km/h), le cheval ($50$ km/h), la balle de tennis ($144$ km/h).
:::
::: attention Erreur fréquente
Placer la balle de tennis avant le cheval parce que $40$ est plus petit que $50$ : ses $40$ m/s font $144$ km/h.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le calcul de Jade",
        "partie": _P[5],
        "enonce": r"Jade a calculé la vitesse moyenne de son trajet à vélo (figure). Cocher toutes les affirmations justes.",
        "figure": "b5_enonce",
        "choix": [
            r"Jade aurait dû exprimer la durée en heures avant de diviser.",
            r"$20$ min $= 0{,}2$ h.",
            r"La vitesse moyenne de Jade est $18$ km/h.",
            r"$0{,}3$ km/h est une vitesse plausible pour un vélo.",
            r"En $20$ min, Jade parcourt le tiers de la distance qu’elle parcourrait en $1$ h à la même vitesse.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **L’erreur** : Jade a divisé des km par des minutes et écrit « km/h » : il fallait raisonner en heures (figure).
2. **Le bon raisonnement** : $20$ min, c’est le tiers d’une heure ($3 \times 20 = 60$) et non $0{,}2$ h ; en $1$ h, elle parcourrait $3 \times 6 = 18$ km.
3. **Le contrôle** : $0{,}3$ km/h serait plus lent qu’une personne qui marche ; on obtient trois affirmations justes.
::: resultat
Vraies : il fallait exprimer la durée en heures ; la vitesse moyenne est $18$ km/h ; en $20$ min, Jade parcourt le tiers de la distance d’une heure.
:::
::: attention Erreur fréquente
Écrire $20$ min $= 0{,}2$ h : une heure compte $60$ minutes, pas $100$.
:::""",
        "figure_corrige": "b5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}
QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Référence, trajectoire et chronophotographie",
        "intro": "Dire si un objet bouge par rapport à un autre, reconnaître une trajectoire et lire une chronophotographie.",
        "duree": 6,
        "parties": _P[0:_n // 2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Vitesse moyenne et conversions",
        "intro": "Calculer une vitesse moyenne, passer des km/h aux m/s, comparer des vitesses et repérer les erreurs de calcul.",
        "duree": 6,
        "parties": _P[_n // 2:],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    EXERCICE,
]}
