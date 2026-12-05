# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Horaires et durées » (CM1, notion 325).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (tableau horaire ou durée, horloges à deux aiguilles, tableau des conversions, barres de
durées à l'échelle, frises par paliers, en avançant, en reculant et en franchissant minuit).
Vérifications : verif_quiz.py (aiguilles recalculées, conversions et comparaisons recalculées, frises recalculées
palier par palier, changement de jour à minuit, données absentes des sources).
Parties = sections I à VI du cours (cours_*.txt) ; quiz _P[0:3] et _P[3:6].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Un instant ou un temps écoulé ?",
    "Lire et placer les aiguilles",
    "Convertir et comparer des durées",
    "Trouver le temps écoulé",
    "Une arrivée ou un départ",
    "Franchir minuit",
]

_CHAPITRE = {
    "notion": 325,
    "titre": "Horaires et durées",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : lire et convertir
    {
        "id": "y1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Horaire ou durée",
        "partie": _P[0],
        "enonce": r"Laquelle de ces phrases donne une durée ?",
        "choix": [r"La sieste du bébé dure $40$ min.",
                  r"Le marché ouvre à $7$ h $15$.",
                  r"Le spectacle commence à $20$ h $10$.",
                  r"Le bus passe à $12$ h $40$."],
        "bonne": 0,
        "explication": r"""1. **Un horaire dit quand** : « à $7$ h $15$ », « à $20$ h $10$ », « à $12$ h $40$ » sont des instants (figure).
2. **Une durée dit combien de temps** : « dure $40$ min » est un temps écoulé.
3. **Le mot qui aide** : « à » annonce un instant ; « dure » annonce une durée.

::: resultat
La phrase sur la sieste, qui dure $40$ min, donne une durée.
:::

::: attention Erreur fréquente
Prendre $12$ h $40$ pour une durée parce qu'il contient des minutes : c'est l'instant où passe le bus.
:::""",
        "figure_corrige": "y1_corrige",
    },
    {
        "id": "y2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Lire l'horloge",
        "partie": _P[1],
        "enonce": r"Cet après-midi, l'horloge indique $16$ h $10$.",
        "figure": "y2_enonce",
        "reponse": True,
        "explication": r"""1. **La grande aiguille** est sur le $2$ : $2 \times 5 = 10$ min (figure).
2. **La petite aiguille** vient de dépasser le $4$ et n'a pas atteint le $5$ : $4$ h sont passées.
3. **L'après-midi** : on ajoute $12$ : $4 + 12 = 16$.

::: resultat
Vrai : l'horloge indique $16$ h $10$.
:::

::: attention Erreur fréquente
Répondre $4$ h $10$ en oubliant que l'on est l'après-midi : le cadran ne compte que $12$ heures, il faut ajouter $12$.
:::""",
        "figure_corrige": "y2_corrige",
    },
    {
        "id": "y3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Des heures aux minutes",
        "partie": _P[2],
        "enonce": r"Associer chaque durée à sa valeur en minutes.",
        "gauche": [r"$2$ h $25$ min", r"$1$ h $05$ min", r"$3$ h $10$ min", r"$4$ h $25$ min"],
        "droite": [r"$145$ min", r"$65$ min", r"$190$ min", r"$265$ min"],
        "explication": r"""1. **Une heure, c'est $60$ min** : on remplace chaque heure par $60$ min (figure).
2. **Calculer** : $60 + 60 + 25 = 145$ ; $60 + 5 = 65$ ; $60 + 60 + 60 + 10 = 190$ ; $4 \times 60 + 25 = 265$.
3. **Contrôler** : $265 - 240 = 25$ : il reste bien les $25$ min.

::: resultat
$2$ h $25$ min : $145$ min ; $1$ h $05$ min : $65$ min ; $3$ h $10$ min : $190$ min ; $4$ h $25$ min : $265$ min.
:::

::: attention Erreur fréquente
Échanger par $100$ : $2$ h $25$ min ne vaut pas $225$ min, car une heure ne compte que $60$ min.
:::""",
        "figure_corrige": "y3_corrige",
    },
    {
        "id": "y4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Comparer deux durées",
        "partie": _P[2],
        "enonce": r"Un trajet de $1$ h $12$ min dure plus longtemps qu'un trajet de $79$ min.",
        "reponse": False,
        "explication": r"""1. **Tout en minutes** : $60 + 12 = 72$ : $1$ h $12$ min, c'est $72$ min (figure).
2. **Comparer** : $72 < 79$.
3. **Conclure** : le trajet de $79$ min dure $79 - 72 = 7$ min de plus.

::: resultat
Faux : $1$ h $12$ min, c'est $72$ min, moins que $79$ min.
:::

::: attention Erreur fréquente
Lire $1$ h $12$ min comme $112$ min : les minutes s'échangent par $60$, pas par $100$.
:::""",
        "figure_corrige": "y4_corrige",
    },
    {
        "id": "y5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Placer les aiguilles",
        "partie": _P[1],
        "enonce": r"Il est $10$ h $45$ le matin. Cocher les affirmations justes sur l'horloge.",
        "choix": [r"La grande aiguille est sur le $9$.",
                  r"La petite aiguille est exactement sur le $10$.",
                  r"La petite aiguille est plus près du $11$ que du $10$.",
                  r"Il reste un quart d'heure avant $11$ h.",
                  r"Le soir, la même position des aiguilles indique $20$ h $45$."],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **La grande aiguille** : $45 \div 5 = 9$ : elle est sur le $9$ (figure).
2. **La petite aiguille** : $45$ min, ce sont les trois quarts d'une heure ; elle a fait les trois quarts du chemin du $10$ vers le $11$.
3. **Le reste et le soir** : $60 - 45 = 15$, un quart d'heure avant $11$ h ; le soir, $10 + 12 = 22$ : la même position indique $22$ h $45$.

::: resultat
Justes : la grande aiguille est sur le $9$ ; la petite aiguille est plus près du $11$ que du $10$ ; il reste un quart d'heure avant $11$ h.
:::

::: attention Erreur fréquente
Laisser la petite aiguille sur le $10$ : elle avance avec les minutes ; à $45$ min, elle est presque sur le $11$.
:::""",
        "figure_corrige": "y5_corrige",
    },
    # ================================================================ quiz 2 : calculer avec des horaires
    {
        "id": "z1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Une durée par paliers",
        "partie": _P[3],
        "enonce": r"De $6$ h $50$ à $9$ h $05$, il s'écoule $2$ h $15$ min.",
        "reponse": True,
        "explication": r"""1. **Jusqu'à l'heure ronde** : de $6$ h $50$ à $7$ h, $10$ min (figure).
2. **Les heures entières, puis la fin** : de $7$ h à $9$ h, $2$ h ; de $9$ h à $9$ h $05$, $5$ min.
3. **Additionner** : $10 + 5 = 15$ min, et $2$ h : $2$ h $15$ min.

::: resultat
Vrai : il s'écoule $2$ h $15$ min.
:::

::: attention Erreur fréquente
Soustraire les minutes directement ($5 - 50$) : on avance plutôt par paliers, en passant par les heures rondes.
:::""",
        "figure_corrige": "z1_corrige",
    },
    {
        "id": "z2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Trouver une heure de fin",
        "partie": _P[4],
        "enonce": r"Un cours de judo commence à $14$ h $25$ et dure $45$ min. À quelle heure finit-il ?",
        "choix": [r"$15$ h $10$", r"$14$ h $70$", r"$15$ h $20$", r"$15$ h $45$"],
        "bonne": 0,
        "explication": r"""1. **Jusqu'à l'heure ronde** : de $14$ h $25$ à $15$ h, il faut $35$ min (figure).
2. **Le reste de la durée** : $45 - 35 = 10$ min après $15$ h.
3. **Contrôler** : $35 + 10 = 45$ : le cours finit à $15$ h $10$.

::: resultat
Le cours de judo finit à $15$ h $10$.
:::

::: attention Erreur fréquente
Écrire $14$ h $70$ : on n'écrit jamais plus de $59$ minutes ; $70$ min, c'est $1$ h et $10$ min.
:::""",
        "figure_corrige": "z2_corrige",
    },
    {
        "id": "z3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Trouver une heure de départ",
        "partie": _P[4],
        "enonce": r"Léa doit arriver à la piscine à $10$ h $15$ ; le trajet dure $25$ min. Remettre dans l'ordre les étapes pour trouver l'heure de départ.",
        "etapes": [r"Partir de l'heure d'arrivée : $10$ h $15.$",
                   r"Reculer de $15$ min jusqu'à $10$ h.",
                   r"Reculer encore de $25 - 15 = 10$ min.",
                   r"Trouver le départ : $9$ h $50.$",
                   r"Contrôler : $10 + 15 = 25$ min de trajet."],
        "explication": r"""1. **Reculer depuis l'arrivée** : pour trouver un départ, on part de l'heure d'arrivée et on remonte le temps (figure).
2. **Par paliers** : $15$ min jusqu'à $10$ h, puis $25 - 15 = 10$ min : départ à $9$ h $50$.
3. **Contrôler en avançant** : de $9$ h $50$ à $10$ h, $10$ min ; puis $15$ min ; $10 + 15 = 25$.

::: resultat
Arrivée à $10$ h $15$ ; recul de $15$ min jusqu'à $10$ h ; recul de $10$ min ; départ à $9$ h $50$ ; contrôle.
:::

::: attention Erreur fréquente
Ajouter la durée du trajet à l'heure d'arrivée : pour trouver un départ, on recule.
:::""",
        "figure_corrige": "z3_corrige",
    },
    {
        "id": "z4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Passer minuit",
        "partie": _P[5],
        "enonce": r"Une émission commence à $23$ h $20$ et dure $45$ min. Elle se termine à $00$ h $05$, le même jour.",
        "reponse": False,
        "explication": r"""1. **Jusqu'à minuit** : de $23$ h $20$ à minuit, $40$ min (figure).
2. **Après minuit** : $45 - 40 = 5$ min : fin à $00$ h $05$.
3. **Le jour** : à minuit, on passe au jour suivant : la fin a lieu le lendemain.

::: resultat
Faux : l'émission se termine à $00$ h $05$, mais le lendemain.
:::

::: attention Erreur fréquente
Oublier le changement de jour, ou écrire $24$ h $05$ : après $23$ h $59$ vient $00$ h $00$, au début du jour suivant.
:::""",
        "figure_corrige": "z4_corrige",
    },
    {
        "id": "z5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Une durée qui franchit minuit",
        "partie": _P[5],
        "enonce": r"Un train de nuit part à $23$ h $30$ et arrive à $1$ h $20$ le lendemain. Combien de minutes dure le trajet ?",
        "nature": "nombre",
        "reponses": ["110"],
        "acceptees": ["110"],
        "refusees": ["50", "80", "120"],
        "placeholder": "nombre",
        "explication": r"""1. **Jusqu'à minuit** : de $23$ h $30$ à minuit, $30$ min (figure).
2. **Après minuit** : de minuit à $1$ h, $60$ min ; puis $20$ min jusqu'à $1$ h $20$.
3. **Additionner** : $30 + 60 + 20 = 110$.

::: resultat
Le trajet dure $110$ min, soit $1$ h $50$ min.
:::

::: attention Erreur fréquente
Oublier les $30$ min d'avant minuit et répondre $80$ min : on compte depuis le départ, la veille au soir.
:::""",
        "figure_corrige": "z5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Lire l'heure et convertir des durées",
        "intro": "Distinguer horaire et durée, lire et placer les aiguilles, convertir et comparer des durées.",
        "duree": 8,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("y1", "y2", "y3", "y4", "y5")],
    },
    {
        "titre": "Calculer avec des horaires",
        "intro": "Trouver une durée, une heure de fin ou de départ, et franchir minuit.",
        "duree": 8,
        "parties": _P[3:6],
        "questions": [_Q[i] for i in ("z1", "z2", "z3", "z4", "z5")],
    },
]}
