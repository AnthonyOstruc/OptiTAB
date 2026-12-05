# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Calculer et comparer des durées » (CE2, notion 363).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (frises verticales comme dans le cours : le temps descend dans le sens de la flèche,
instants à droite, bonds à gauche, passage par les heures entières en vert ; bande de deux heures et trente minutes ;
tableaux instant ou durée, bonds des intervalles, durées en minutes).
Vérifications : verif_quiz.py (chaque frise relue : instants écrits = instants calculés, durée de chaque bond =
écart entre ses deux instants ; chaque durée convertie en minutes ; pièges recalculés : une heure prise pour cent
minutes, bond compté deux fois, soustraction des écritures comme des nombres, heure qui change prise pour une
heure écoulée, heures entières oubliées en reculant).
Parties = sections I à IV du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:4].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Heures et minutes",
    "Calculer une durée",
    "Trouver l’arrivée",
    "Trouver le départ",
]

_CHAPITRE = {
    "notion": 363,
    "titre": "Calculer et comparer des durées",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : heures, minutes et durées
    {
        "id": "q1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Instant ou durée",
        "partie": _P[0],
        "enonce": r"Laquelle de ces phrases indique une durée ?",
        "choix": [r"La partie de cartes dure $35$ min.", r"Le train part à $7$ h $36$.", r"La piscine ouvre à $13$ h $30$.",
                  r"Le marché ferme à $12$ h $40$."],
        "bonne": 0,
        "explication": r"""1. **Un instant** : « à $7$ h $36$ », « à $13$ h $30$ », « à $12$ h $40$ » répondent à la question « à quelle heure ? » (figure).
2. **Une durée** : « $35$ min » répond à la question « combien de temps ? » : c'est le temps qui passe pendant la partie.
3. **Conclure** : seule la phrase sur la partie de cartes donne une durée.

::: resultat
La partie de cartes dure $35$ min.
:::

::: attention Erreur fréquente
Prendre une heure de la journée pour une durée : $7$ h $36$ dit quand le train part, pas combien de temps il roule.
:::""",
        "figure_corrige": "q1_corrige",
    },
    {
        "id": "q2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Des heures en minutes",
        "partie": _P[0],
        "enonce": r"$2$ h $30$ min, c'est $150$ min.",
        "reponse": True,
        "explication": r"""1. **Une heure** : une heure vaut $60$ minutes, pas $100$ (figure).
2. **Les deux heures** : $2 \times 60 = 120$ minutes.
3. **Ajouter les minutes** : $120 + 30 = 150$ minutes.

::: resultat
Vrai : $2$ h $30$ min font $150$ min.
:::

::: attention Erreur fréquente
Écrire $230$ min en collant les nombres, comme si une heure valait cent minutes.
:::""",
        "figure_corrige": "q2_corrige",
    },
    {
        "id": "q3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Quatre intervalles",
        "partie": _P[1],
        "enonce": r"Associer chaque intervalle à sa durée.",
        "gauche": [r"De $7$ h $40$ à $8$ h $05$", r"De $19$ h $35$ à $20$ h $15$", r"De $16$ h $35$ à $17$ h $05$",
                   r"De $6$ h $40$ à $7$ h $45$"],
        "droite": [r"$25$ min", r"$40$ min", r"$30$ min", r"$1$ h $05$ min"],
        "explication": r"""1. **Passer par l'heure entière** : de $7$ h $40$ à $8$ h, $60 - 40 = 20$ min ; de $19$ h $35$ à $20$ h, $25$ min ; de $16$ h $35$ à $17$ h, $25$ min ; de $6$ h $40$ à $7$ h, $20$ min (figure).
2. **Ajouter la suite** : $20 + 5 = 25$ ; $25 + 15 = 40$ ; $25 + 5 = 30$ ; $20 + 45 = 65$.
3. **Écrire la durée** : $65$ min, c'est $60$ min et $5$ min, soit $1$ h $05$ min.

::: resultat
$7$ h $40$ à $8$ h $05$ : $25$ min ; $19$ h $35$ à $20$ h $15$ : $40$ min ; $16$ h $35$ à $17$ h $05$ : $30$ min ; $6$ h $40$ à $7$ h $45$ : $1$ h $05$ min.
:::

::: attention Erreur fréquente
Compter une heure dès que le nombre d'heures change : de $16$ h $35$ à $17$ h $05$, il ne passe que $30$ minutes.
:::""",
        "figure_corrige": "q3_corrige",
    },
    {
        "id": "q4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "L'heure qui change",
        "partie": _P[1],
        "enonce": r"De $11$ h $50$ à $12$ h $05$, il s'écoule une heure, car on passe de onze heures à midi.",
        "reponse": False,
        "explication": r"""1. **Jusqu'à midi** : de $11$ h $50$ à $12$ h, $60 - 50 = 10$ min (figure).
2. **Après midi** : de $12$ h à $12$ h $05$, $5$ min.
3. **Conclure** : $10 + 5 = 15$ min, et non une heure.

::: resultat
Faux : il s'écoule $15$ min.
:::

::: attention Erreur fréquente
Regarder seulement le nombre d'heures : il change, mais seules quelques minutes passent.
:::""",
        "figure_corrige": "q4_corrige",
    },
    {
        "id": "q5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Un trajet du matin",
        "partie": _P[1],
        "enonce": r"Un trajet en train va de $5$ h $45$ à $7$ h $35$. Cocher les affirmations justes.",
        "choix": [r"Il dure $110$ min.",
                  r"Il dure $1$ h $50$ min.",
                  r"Il dure plus longtemps que $100$ min.",
                  r"Il dure $2$ h, car on passe de $5$ h à $7$ h.",
                  r"Il dure moins d'une heure et demie."],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Compter par bonds** : $15$ min jusqu'à $6$ h, $60$ min jusqu'à $7$ h, puis $35$ min jusqu'à $7$ h $35$ (figure).
2. **Additionner** : $15 + 60 + 35 = 110$ min, soit $60$ min et $50$ min : $1$ h $50$ min.
3. **Comparer** : $110 > 100$ ; une heure et demie, c'est $90$ min, et $110 > 90$.

::: resultat
Justes : le trajet dure $110$ min, soit $1$ h $50$ min, donc plus longtemps que $100$ min.
:::

::: attention Erreur fréquente
Compter deux heures parce que l'on passe de $5$ h à $7$ h : on compte les minutes de chaque bond.
:::""",
        "figure_corrige": "q5_corrige",
    },
    # ================================================================ quiz 2 : arrivée et départ
    {
        "id": "r1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Reculer jusqu'au départ",
        "partie": _P[3],
        "enonce": r"Une séance de piscine finit à $15$ h $15$ et dure $35$ min. Elle a commencé à $14$ h $40$.",
        "reponse": True,
        "explication": r"""1. **Reculer jusqu'à l'heure entière** : de $15$ h $15$, on recule de $15$ min jusqu'à $15$ h (figure).
2. **Reculer du reste** : il reste $35 - 15 = 20$ min ; $20$ min avant $15$ h, il est $14$ h $40$.
3. **Vérifier** : de $14$ h $40$ à $15$ h, $20$ min, puis $15$ min jusqu'à $15$ h $15$ : $20 + 15 = 35$.

::: resultat
Vrai : la séance a commencé à $14$ h $40$.
:::

::: attention Erreur fréquente
Vouloir enlever $35$ à $15$ directement : on recule d'abord jusqu'à l'heure entière.
:::""",
        "figure_corrige": "r1_corrige",
    },
    {
        "id": "r2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Un atelier",
        "partie": _P[2],
        "enonce": r"Un atelier commence à $17$ h $50$ et dure $35$ min. À quelle heure finit-il ?",
        "choix": [r"$18$ h $25$", r"$18$ h $35$", r"$17$ h $25$", r"$19$ h $25$"],
        "bonne": 0,
        "explication": r"""1. **Jusqu'à l'heure entière** : de $17$ h $50$ à $18$ h, on avance de $60 - 50 = 10$ min (figure).
2. **Le reste** : il reste $35 - 10 = 25$ min à ajouter après $18$ h.
3. **Conclure** : l'atelier finit à $18$ h $25$.

::: resultat
$18$ h $25$.
:::

::: attention Erreur fréquente
Ajouter toutes les $35$ minutes après $18$ h ($18$ h $35$) : les $10$ premières minutes sont alors comptées deux fois.
:::""",
        "figure_corrige": "r2_corrige",
    },
    {
        "id": "r3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Ajouter plus d'une heure",
        "partie": _P[2],
        "enonce": r"Un car part à $18$ h $40$ et roule $2$ h $30$ min sans s'arrêter. Ranger les étapes du calcul de son heure d'arrivée.",
        "etapes": [r"On cherche une heure d'arrivée : on avance dans le temps.",
                   r"On ajoute d'abord les deux heures : $20$ h $40.$",
                   r"On avance de $20$ min jusqu'à $21$ h.",
                   r"On ajoute les $10$ min qui restent : $21$ h $10.$"],
        "explication": r"""1. **Lire l'énoncé** : on connaît le départ et la durée, on cherche l'arrivée : on avance (figure).
2. **Les heures entières** : $18$ h $40$ plus deux heures donne $20$ h $40$.
3. **Les minutes** : $20$ min jusqu'à $21$ h, puis $30 - 20 = 10$ min : $21$ h $10$.

::: resultat
Avancer, ajouter les deux heures ($20$ h $40$), aller jusqu'à $21$ h, ajouter les $10$ minutes ($21$ h $10$).
:::

::: attention Erreur fréquente
Écrire $20$ h $70$ : soixante minutes font une heure, on passe donc à $21$ h.
:::""",
        "figure_corrige": "r3_corrige",
    },
    {
        "id": "r4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Reculer de plus d'une heure",
        "partie": _P[3],
        "enonce": r"Un spectacle finit à $19$ h $10$ et dure $2$ h $20$ min. Il a commencé à $18$ h $50$.",
        "reponse": False,
        "explication": r"""1. **Reculer des minutes** : de $19$ h $10$, $10$ min jusqu'à $19$ h, puis $10$ min jusqu'à $18$ h $50$ (figure).
2. **Reculer des heures** : il faut encore reculer de deux heures : $16$ h $50$.
3. **Vérifier** : de $16$ h $50$, deux heures mènent à $18$ h $50$, puis $20$ min à $19$ h $10$.

::: resultat
Faux : le spectacle a commencé à $16$ h $50$.
:::

::: attention Erreur fréquente
Reculer seulement des $20$ minutes et oublier les deux heures de la durée.
:::""",
        "figure_corrige": "r4_corrige",
    },
    {
        "id": "r5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Deux temps à la suite",
        "partie": _P[2],
        "enonce": r"Le car de la classe part à $8$ h $35$ et arrive au musée à $9$ h $25$. La visite dure ensuite $2$ h. Combien de minutes s'écoulent du départ du car à la fin de la visite ?",
        "figure": "r5_enonce",
        "nature": "nombre",
        "reponses": ["170"],
        "acceptees": ["170"],
        "refusees": ["210", "250"],
        "unite": "min",
        "placeholder": "nombre",
        "explication": r"""1. **Le trajet** : $25$ min de $8$ h $35$ à $9$ h, puis $25$ min jusqu'à $9$ h $25$ : $25 + 25 = 50$ min (figure).
2. **La visite** : $2$ h font $2 \times 60 = 120$ min.
3. **Réunir** : $50 + 120 = 170$ min.

::: resultat
$170$ min, soit $2$ h $50$ min.
:::

::: attention Erreur fréquente
Calculer $925 - 835 = 90$ comme avec des nombres ordinaires, ou compter $200$ min pour deux heures.
:::""",
        "figure_corrige": "r5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Heures, minutes et durées",
        "intro": "Distinguer un instant et une durée, échanger heures et minutes, calculer et comparer des durées.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("q1", "q2", "q3", "q4", "q5")],
    },
    {
        "titre": "Arrivée et départ",
        "intro": "Trouver une heure d'arrivée, retrouver une heure de départ et réunir deux durées.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("r1", "r2", "r3", "r4", "r5")],
    },
]}
