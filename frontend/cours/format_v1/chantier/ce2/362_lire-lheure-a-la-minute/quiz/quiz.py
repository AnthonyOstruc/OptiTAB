# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Lire l'heure à la minute » (CE2, notion 362).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (cadrans à 60 graduations, aiguilles placées par le calcul : grande aiguille 6° par
minute, petite aiguille 30° par heure et 0,5° par minute ; quart d'heure et minutes manquantes en vert ; position
fausse de la petite aiguille en orange ; tableau des moments de la journée ; bande 1-12 / 13-24 ; affichage digital).
Vérifications : verif_quiz.py (chaque cadran relu : angle de chaque aiguille recalculé depuis l'heure ; chaque heure
dite en lettres traduite en heures et minutes ; pièges recalculés : aiguilles inversées, nombre lu comme des minutes,
petite aiguille qui n'avance pas, « moins » mal compté, 10 ajouté au lieu de 12).
Parties = sections I à V du cours (cours_*.txt) ; quiz _P[0:3] et _P[3:5].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Lire les deux aiguilles",
    "Compter les minutes",
    "La petite aiguille avance",
    "Dire l’heure autrement",
    "Matin, après-midi et soir",
]

_CHAPITRE = {
    "notion": 362,
    "titre": "Lire l’heure à la minute",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : lire les aiguilles
    {
        "id": "o1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Lire les deux aiguilles",
        "partie": _P[0],
        "enonce": r"Quelle heure indique l'horloge ?",
        "figure": "o1_enonce",
        "choix": [r"$11$ h $20$", r"$4$ h $57$", r"$11$ h $04$", r"$12$ h $20$"],
        "bonne": 0,
        "explication": r"""1. **La petite aiguille** : elle a dépassé le $11$ sans atteindre le $12$ : il est $11$ heures passées (figure).
2. **La grande aiguille** : elle est sur le $4$ : $4 \times 5 = 20$ minutes.
3. **Conclure** : il est $11$ h $20$.

::: resultat
$11$ h $20$.
:::

::: attention Erreur fréquente
Inverser les aiguilles ($4$ h $57$), ou lire le $4$ montré par la grande aiguille comme $4$ minutes ($11$ h $04$).
:::""",
        "figure_corrige": "o1_corrige",
    },
    {
        "id": "o2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Les petites graduations",
        "partie": _P[1],
        "enonce": r"L'horloge indique $1$ h $33$.",
        "figure": "o2_enonce",
        "reponse": True,
        "explication": r"""1. **La petite aiguille** : elle a dépassé le $1$ : il est $1$ heure passée (figure).
2. **Compter les minutes** : jusqu'au $6$, $6 \times 5 = 30$ ; puis trois petites graduations : $30 + 3 = 33$.
3. **Conclure** : il est bien $1$ h $33$.

::: resultat
Vrai : l'horloge indique $1$ h $33$.
:::

::: attention Erreur fréquente
Oublier les petites graduations après le $6$ et lire $1$ h $30$.
:::""",
        "figure_corrige": "o2_corrige",
    },
    {
        "id": "o3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Lire quatre horloges",
        "partie": _P[1],
        "enonce": r"Associer chaque horloge à l'heure qu'elle indique.",
        "figure": "o3_enonce",
        "gauche": ["L'horloge K", "L'horloge L", "L'horloge M", "L'horloge N"],
        "droite": [r"$2$ h $47$", r"$9$ h $12$", r"$5$ h $03$", r"$5$ h $58$"],
        "explication": r"""1. **Les heures** : la petite aiguille a dépassé le $2$ pour K, le $9$ pour L, le $5$ pour M et pour N (figure).
2. **Les minutes** : K : $9 \times 5 = 45$ et $45 + 2 = 47$ ; L : $2 \times 5 = 10$ et $10 + 2 = 12$ ; M : trois graduations après le $12$ ; N : $11 \times 5 = 55$ et $55 + 3 = 58$.
3. **Conclure** : chaque horloge a sa propre heure.

::: resultat
K : $2$ h $47$ ; L : $9$ h $12$ ; M : $5$ h $03$ ; N : $5$ h $58$.
:::

::: attention Erreur fréquente
Lire $6$ h $58$ pour N : la petite aiguille est tout près du $6$, mais elle ne l'a pas encore dépassé.
:::""",
        "figure_corrige": "o3_corrige",
    },
    {
        "id": "o4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Placer la petite aiguille",
        "partie": _P[2],
        "enonce": r"Pour placer $7$ h $50$, on met la grande aiguille sur le $10$ et la petite aiguille juste après le $7$.",
        "reponse": False,
        "explication": r"""1. **La grande aiguille** : $10 \times 5 = 50$ : elle va bien sur le $10$ (figure).
2. **La petite aiguille avance** : à $7$ h $50$, il ne reste que $10$ minutes avant $8$ h.
3. **Conclure** : la petite aiguille est presque sur le $8$, pas juste après le $7$.

::: resultat
Faux : à $7$ h $50$, la petite aiguille est tout près du $8$.
:::

::: attention Erreur fréquente
Laisser la petite aiguille sur le nombre des heures : elle avance un peu à chaque minute.
:::""",
        "figure_corrige": "o4_corrige",
    },
    {
        "id": "o5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Presque l'heure suivante",
        "partie": _P[2],
        "enonce": r"Cocher les affirmations justes sur cette horloge.",
        "figure": "o5_enonce",
        "choix": [r"La grande aiguille est trois graduations après le $10$.",
                  r"Il est $3$ h $53$.",
                  r"La petite aiguille est plus près du $4$ que du $3$.",
                  r"Il est $4$ h $53$.",
                  r"Il est $3$ h $13$."],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Les minutes** : la grande aiguille a passé le $10$ : $10 \times 5 = 50$, puis trois graduations : $50 + 3 = 53$ (figure).
2. **Les heures** : la petite aiguille a dépassé le $3$, pas le $4$ : il est $3$ heures passées.
3. **Sa position** : à $53$ minutes, l'heure est presque finie : la petite aiguille est tout près du $4$.

::: resultat
Justes : la grande aiguille est trois graduations après le $10$, il est $3$ h $53$, et la petite aiguille est plus près du $4$.
:::

::: attention Erreur fréquente
Lire $4$ h $53$ parce que la petite aiguille est près du $4$, ou compter $10$ minutes sur le $10$ au lieu de $50$.
:::""",
        "figure_corrige": "o5_corrige",
    },
    # ================================================================ quiz 2 : dire l'heure, matin et soir
    {
        "id": "p1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Et quart",
        "partie": _P[3],
        "enonce": r"$6$ h $15$, c'est six heures et quart.",
        "reponse": True,
        "explication": r"""1. **Un quart d'heure** : $15$ minutes font un quart d'heure, car $4 \times 15 = 60$ (figure).
2. **Lire** : $6$ h $15$, ce sont $6$ heures et $15$ minutes.
3. **Conclure** : on dit six heures et quart.

::: resultat
Vrai : $6$ h $15$ se dit six heures et quart.
:::

::: attention Erreur fréquente
Confondre « et quart » et « moins le quart » : six heures moins le quart, c'est $5$ h $45$.
:::""",
        "figure_corrige": "p1_corrige",
    },
    {
        "id": "p2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le mot moins",
        "partie": _P[3],
        "enonce": r"Comment dit-on $9$ h $35$ ?",
        "choix": ["Dix heures moins vingt-cinq", "Neuf heures moins vingt-cinq", "Dix heures moins trente-cinq", "Neuf heures et quart"],
        "bonne": 0,
        "explication": r"""1. **Ce qui manque** : de $9$ h $35$ à $10$ h, il manque $60 - 35 = 25$ minutes (figure).
2. **Le mot moins** : on part de l'heure suivante, $10$ heures, et l'on retire ces $25$ minutes.
3. **Conclure** : $9$ h $35$ se dit dix heures moins vingt-cinq.

::: resultat
Dix heures moins vingt-cinq.
:::

::: attention Erreur fréquente
Partir de $9$ heures (neuf heures moins vingt-cinq, c'est $8$ h $35$), ou retirer $35$ au lieu de $25$.
:::""",
        "figure_corrige": "p2_corrige",
    },
    {
        "id": "p3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Les moments d'une journée",
        "partie": _P[4],
        "enonce": r"Ranger ces moments d'une même journée, du plus tôt au plus tard.",
        "etapes": [r"Le réveil sonne à $6$ h $50.$",
                   r"La récréation commence à dix heures moins le quart.",
                   r"Le goûter est à $16$ h $20.$",
                   r"Le dîner est à neuf heures moins dix du soir."],
        "explication": r"""1. **Traduire** : dix heures moins le quart, c'est $9$ h $45$ ; neuf heures moins dix du soir, c'est $8$ h $50$ du soir, soit $20$ h $50$, car $8 + 12 = 20$ (figure).
2. **Comparer** : $6$ h $50$, puis $9$ h $45$, puis $16$ h $20$, puis $20$ h $50$.
3. **Ranger** : le réveil, la récréation, le goûter, puis le dîner.

::: resultat
Réveil ($6$ h $50$), récréation ($9$ h $45$), goûter ($16$ h $20$), dîner ($20$ h $50$).
:::

::: attention Erreur fréquente
Placer le dîner avant le goûter en lisant « neuf heures » : le soir, on ajoute $12$ aux heures.
:::""",
        "figure_corrige": "p3_corrige",
    },
    {
        "id": "p4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Une heure du soir",
        "partie": _P[4],
        "enonce": r"Sept heures dix du soir s'écrit $17$ h $10$.",
        "reponse": False,
        "explication": r"""1. **Le soir** : après midi, on ajoute $12$ au nombre des heures (figure).
2. **Calculer** : $7 + 12 = 19$.
3. **Conclure** : sept heures dix du soir s'écrit $19$ h $10$ ; $17$ h $10$, c'est cinq heures dix de l'après-midi.

::: resultat
Faux : sept heures dix du soir s'écrit $19$ h $10$.
:::

::: attention Erreur fréquente
Ajouter $10$ au lieu de $12$ : la journée compte $24$ heures, deux fois $12$.
:::""",
        "figure_corrige": "p4_corrige",
    },
    {
        "id": "p5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Du mot moins à l'affichage digital",
        "partie": _P[4],
        "enonce": r"Il est cinq heures moins vingt-cinq de l'après-midi. L'horloge digitale affiche $16$ avant les deux points. Quel nombre affiche-t-elle après les deux points ?",
        "figure": "p5_enonce",
        "nature": "nombre",
        "reponses": ["35"],
        "acceptees": ["35"],
        "refusees": ["25"],
        "placeholder": "nombre",
        "explication": r"""1. **Le mot moins** : cinq heures moins vingt-cinq, c'est $25$ minutes avant $5$ h : $60 - 25 = 35$, soit $4$ h $35$ (figure).
2. **L'après-midi** : $4 + 12 = 16$ : l'horloge affiche $16{:}35$.
3. **Vérifier** : de $16$ h $35$ à $17$ h, il manque bien $25$ minutes.

::: resultat
$35$ : l'horloge affiche $16{:}35$.
:::

::: attention Erreur fréquente
Écrire $25$ : ce sont les minutes qui manquent avant $17$ h, pas celles qu'affiche l'horloge.
:::""",
        "figure_corrige": "p5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Lire les aiguilles",
        "intro": "Lire les deux aiguilles, compter les minutes et placer la petite aiguille.",
        "duree": 8,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("o1", "o2", "o3", "o4", "o5")],
    },
    {
        "titre": "Dire l'heure, matin et soir",
        "intro": "Dire l'heure avec quart, demie et moins, et passer à l'heure de l'après-midi ou du soir.",
        "duree": 8,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("p1", "p2", "p3", "p4", "p5")],
    },
]}
