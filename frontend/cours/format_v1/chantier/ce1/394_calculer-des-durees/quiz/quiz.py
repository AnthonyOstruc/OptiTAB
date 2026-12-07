# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Calculer des durées » (CE1, notion 394).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12). Format album du CE1 : énoncés courts, une image par question.
Figures : figures/figures.py (frises du temps à l'échelle, graduées de 5 en 5 minutes, bonds en arc jusqu'à l'heure
ronde ; barres de minutes à l'échelle ; cadran, sablier, ticket et cartes de durées ; au corrigé, les bonds en vert).
Vérifications : verif_quiz.py (positions des graduations, des horaires et des bonds relues sur les frises ; chaque
bond égal à l'écart entre ses deux horaires ; conversions et comparaisons recalculées ; erreurs des élèves retrouvées :
horaire pris pour une durée, une heure comptée pour 100 minutes, recul au lieu d'avance, horaires soustraits).
Parties = sections 1 à 5 du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:5].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Horaire ou durée ?",
    "Une heure = 60 minutes",
    "Calculer une durée avec une frise",
    "Trouver la fin ou le début",
    "Changer d’unité pour comparer",
]

_CHAPITRE = {
    "notion": 394,
    "titre": "Calculer des durées",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : horaire ou durée, une heure = 60 minutes
    {
        "id": "i1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Horaire ou durée",
        "partie": _P[0],
        "enonce": r"Quelle phrase donne une durée ?",
        "figure": "i1_enonce",
        "choix": [r"La sieste dure $40$ min.", r"La piscine ferme à $19$ h.", r"Le bus passe à $7$ h $40$.", r"Le marché ouvre à $8$ h."],
        "bonne": 0,
        "explication": r"""1. **Un horaire dit quand** : « à $19$ h », « à $7$ h $40$ », « à $8$ h » sont des moments, comme sur l'horloge (figure).
2. **Une durée dit combien de temps** : le mot « dure » annonce un temps qui passe, comme dans le sablier.
3. **La sieste** : elle dure $40$ min, c'est une durée.

::: resultat
La phrase « La sieste dure $40$ min. » donne une durée.
:::

::: attention Erreur fréquente
Choisir le bus parce que l'on voit $40$ : « à $7$ h $40$ » est un horaire, le moment où le bus passe.
:::""",
        "figure_corrige": "i1_corrige",
    },
    {
        "id": "i2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Les quarts d'heure",
        "partie": _P[1],
        "enonce": r"Trois quarts d'heure, c'est $45$ minutes.",
        "figure": "i2_enonce",
        "reponse": True,
        "explication": r"""1. **Une heure en quatre quarts** : $1$ h, c'est $60$ min, partagée en $4$ quarts égaux (figure).
2. **Un quart d'heure** : $15$ minutes, car $15 + 15 + 15 + 15 = 60$.
3. **Trois quarts** : $15 + 15 + 15 = 45$.

::: resultat
Vrai : trois quarts d'heure, c'est $45$ minutes.
:::

::: attention Erreur fréquente
Compter $25$ minutes par quart, comme un quart de $100$ : une heure vaut $60$ minutes.
:::""",
        "figure_corrige": "i2_corrige",
    },
    {
        "id": "i3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Des heures en minutes",
        "partie": _P[1],
        "enonce": r"Associer chaque durée à son nombre de minutes.",
        "figure": "i3_enonce",
        "gauche": [r"une demi-heure", r"$1$ h", r"$1$ h $5$ min", r"$1$ h $50$ min"],
        "droite": [r"$30$ min", r"$60$ min", r"$65$ min", r"$110$ min"],
        "explication": r"""1. **Les repères** : une demi-heure, $30$ min ; $1$ h, $60$ min (figure).
2. **$1$ h $5$ min** : $60$ min et encore $5$ min, $60 + 5 = 65$.
3. **$1$ h $50$ min** : $60$ min et encore $50$ min, $60 + 50 = 110$.

::: resultat
Une demi-heure : $30$ min ; $1$ h : $60$ min ; $1$ h $5$ min : $65$ min ; $1$ h $50$ min : $110$ min.
:::

::: attention Erreur fréquente
Écrire $150$ min pour $1$ h $50$ min : c'est compter $100$ minutes dans une heure.
:::""",
        "figure_corrige": "i3_corrige",
    },
    {
        "id": "i4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Horaire de fin ou durée",
        "partie": _P[0],
        "enonce": r"Le cours de danse va de $17$ h à $17$ h $45$ : il dure $17$ h $45$.",
        "figure": "i4_enonce",
        "reponse": False,
        "explication": r"""1. **Deux horaires** : $17$ h, le début ; $17$ h $45$, la fin (figure).
2. **Un bond sur la frise** : de $17$ h à $17$ h $45$, il passe $45$ minutes.
3. **La durée** : $45$ min, un temps qui passe, et non un moment.

::: resultat
Faux : $17$ h $45$ est l'horaire de fin ; le cours dure $45$ min.
:::

::: attention Erreur fréquente
Donner l'horaire de fin comme durée : la durée se compte entre le début et la fin.
:::""",
        "figure_corrige": "i4_corrige",
    },
    {
        "id": "i5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Un film en minutes",
        "partie": _P[1],
        "enonce": r"Un film dure $1$ h $40$ min. Cocher les phrases justes.",
        "figure": "i5_enonce",
        "choix": [r"Il dure $100$ minutes.", r"Il dure plus d'une heure et demie.", r"Il dure $140$ minutes.",
                  r"Il dure moins de $2$ heures.", r"Il dure moins d'une heure."],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Convertir** : $1$ h, c'est $60$ min ; $60 + 40 = 100$ minutes (figure).
2. **Comparer** : une heure et demie, c'est $90$ min, et $100 > 90$ ; $2$ heures, c'est $120$ min, et $100 < 120$.
3. **Les autres** : $140$ compte $100$ minutes dans une heure ; et le film dure plus d'une heure.

::: resultat
Justes : Il dure $100$ minutes ; Il dure plus d'une heure et demie ; Il dure moins de $2$ heures.
:::

::: attention Erreur fréquente
Écrire $140$ minutes : une heure vaut $60$ minutes, pas $100$.
:::""",
        "figure_corrige": "i5_corrige",
    },
    # ================================================================ quiz 2 : la frise, la fin ou le début, changer d'unité
    {
        "id": "j1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Jusqu'à l'heure ronde",
        "partie": _P[2],
        "enonce": r"De $10$ h $40$ à $11$ h, il y a $20$ minutes.",
        "figure": "j1_enonce",
        "reponse": True,
        "explication": r"""1. **Sur la frise** : $10$ h $40$ au début, $11$ h à la fin (figure).
2. **Compter de $5$ en $5$** : $10$ h $45$, $10$ h $50$, $10$ h $55$, $11$ h ; cela fait $4$ bonds de $5$ min.
3. **Ajouter** : $5 + 5 + 5 + 5 = 20$.

::: resultat
Vrai : de $10$ h $40$ à $11$ h, il y a $20$ minutes.
:::

::: attention Erreur fréquente
Soustraire $1100 - 1040$ comme deux nombres : on trouverait $60$, alors qu'on compte les minutes jusqu'à l'heure ronde.
:::""",
        "figure_corrige": "j1_corrige",
    },
    {
        "id": "j2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Trouver la fin",
        "partie": _P[3],
        "enonce": r"Un jeu commence à $14$ h $10$ et dure $30$ min. À quelle heure finit-il ?",
        "figure": "j2_enonce",
        "choix": [r"$14$ h $40$", r"$13$ h $40$", r"$15$ h $10$", r"$14$ h $30$"],
        "bonne": 0,
        "explication": r"""1. **On cherche la fin** : on avance depuis le début, $14$ h $10$ (figure).
2. **Avancer de $30$ min** : $10 + 30 = 40$ ; on n'atteint pas l'heure ronde.
3. **La fin** : $14$ h $40$.

::: resultat
Le jeu finit à $14$ h $40$.
:::

::: attention Erreur fréquente
Reculer et trouver $13$ h $40$ : pour trouver la fin, on avance depuis le début.
:::""",
        "figure_corrige": "j2_corrige",
    },
    {
        "id": "j3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Deux bonds",
        "partie": _P[2],
        "enonce": r"Ranger les étapes pour calculer la durée de $8$ h $50$ à $9$ h $25$.",
        "figure": "j3_enonce",
        "etapes": [r"Repérer l'heure ronde entre les deux horaires : $9$ h.",
                   r"Faire un premier bond, de $8$ h $50$ à $9$ h : $10$ minutes.",
                   r"Faire un deuxième bond, de $9$ h à $9$ h $25$ : $25$ minutes.",
                   r"Ajouter les deux bonds : $35$ minutes en tout."],
        "explication": r"""1. **L'heure ronde** : entre $8$ h $50$ et $9$ h $25$, c'est $9$ h (figure).
2. **Deux bonds** : $10$ min jusqu'à $9$ h, puis $25$ min jusqu'à $9$ h $25$.
3. **Ajouter** : $10 + 25 = 35$.

::: resultat
Repérer l'heure ronde, faire le premier bond, puis le deuxième, ajouter : $35$ minutes.
:::

::: attention Erreur fréquente
Soustraire $925 - 850$ comme deux nombres : on trouverait $75$, alors qu'une heure vaut $60$ minutes.
:::""",
        "figure_corrige": "j3_corrige",
    },
    {
        "id": "j4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Comparer deux durées",
        "partie": _P[4],
        "enonce": r"Une sieste de $1$ h $15$ min dure plus longtemps qu'une sieste de $90$ min.",
        "figure": "j4_enonce",
        "reponse": False,
        "explication": r"""1. **Tout en minutes** : $1$ h $15$ min, c'est $60 + 15 = 75$ minutes (figure).
2. **Comparer** : $75 < 90$.
3. **Conclure** : la sieste de $90$ min est la plus longue.

::: resultat
Faux : $1$ h $15$ min, c'est $75$ min, moins que $90$ min.
:::

::: attention Erreur fréquente
Lire « $1$ h $15$ » comme $115$ minutes : une heure vaut $60$ minutes, pas $100$.
:::""",
        "figure_corrige": "j4_corrige",
    },
    {
        "id": "j5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Trouver le début",
        "partie": _P[3],
        "enonce": r"Un spectacle dure $40$ min et finit à $16$ h $10$. Il a commencé à $15$ h et combien de minutes ?",
        "figure": "j5_enonce",
        "nature": "nombre",
        "reponses": ["30"],
        "acceptees": ["30"],
        "refusees": ["50", "70", "40"],
        "unite": "min",
        "placeholder": "nombre",
        "explication": r"""1. **On cherche le début** : on recule depuis la fin, $16$ h $10$ (figure).
2. **Reculer jusqu'à l'heure ronde** : de $16$ h $10$ à $16$ h, $10$ min ; il reste $40 - 10 = 30$ min à reculer.
3. **Reculer encore $30$ min** : de $16$ h à $15$ h $30$.

::: resultat
Le spectacle a commencé à $15$ h $30$.
:::

::: attention Erreur fréquente
Calculer $1610 - 40$ comme deux nombres : on trouverait « $15$ h $70$ », un horaire qui n'existe pas.
:::""",
        "figure_corrige": "j5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Horaire, durée et minutes",
        "intro": "Un horaire dit quand, une durée dit combien de temps ; une heure, c'est 60 minutes.",
        "duree": 6,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("i1", "i2", "i3", "i4", "i5")],
    },
    {
        "titre": "Frise, fin, début et comparaison",
        "intro": "Des bonds jusqu'à l'heure ronde, avancer pour la fin, reculer pour le début, tout écrire en minutes.",
        "duree": 6,
        "parties": _P[2:5],
        "questions": [_Q[i] for i in ("j1", "j2", "j3", "j4", "j5")],
    },
]}
