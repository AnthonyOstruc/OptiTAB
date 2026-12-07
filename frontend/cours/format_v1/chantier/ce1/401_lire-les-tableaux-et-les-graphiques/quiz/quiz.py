# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Lire les tableaux et les graphiques » (CE1, notion 401).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12). Format album du CE1 : énoncés courts, une image par question.
Figures : figures/figures.py (tableaux à double entrée, diagrammes en barres une case par vote avec axe gradué ; au
corrigé, la ligne et la colonne teintées, la case lue en vert, les totaux, les hauteurs et les écarts en vert).
Vérifications : verif_quiz.py (cases relues au croisement de la ligne et de la colonne, totaux d'une ligne ou d'une
colonne recalculés, écarts recalculés, plus haute barre recherchée, hauteurs recomptées case par case ; erreurs des
élèves : mauvaise ligne ou mauvaise colonne, ligne additionnée au lieu de la colonne, barre oubliée, addition au lieu
d'une soustraction).
Parties = sections 1 à 3 du cours (cours_*.txt) ; quiz _P[0:1] et _P[1:3].
Aucun choix de qcm ni d'associer n'est nommé A, B, C ou D (le site met déjà ces lettres sur les boutons).
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Le tableau à double entrée",
    "Totaux et comparaisons",
    "Le diagramme en barres",
]

_CHAPITRE = {
    "notion": 401,
    "titre": "Lire les tableaux et les graphiques",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : lire une case du tableau
    {
        "id": "w1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Lire une case",
        "partie": _P[0],
        "enonce": r"Au centre de loisirs, combien d'enfants font de la piscine l'après-midi ?",
        "figure": "w1_enonce",
        "choix": [r"$8$", r"$5$", r"$4$", r"$7$"],
        "bonne": 0,
        "explication": r"""1. **Repérer les titres** : la ligne « Piscine » à gauche, la colonne « Après-midi » en haut (figure).
2. **Croiser** : un doigt glisse sur la ligne, un autre sur la colonne, jusqu'à la case où ils se rencontrent.
3. **Lire la case** : elle contient $8$.

::: resultat
$8$ enfants font de la piscine l'après-midi.
:::

::: attention Erreur fréquente
Lire la case du matin, $5$ : une erreur de colonne donne un autre nombre.
:::""",
        "figure_corrige": "w1_corrige",
    },
    {
        "id": "w2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "La bonne ligne",
        "partie": _P[0],
        "enonce": r"Dans ce tableau des sorties, la case où se croisent la ligne « Vélo » et la colonne « Samedi » contient $8$.",
        "figure": "w2_enonce",
        "reponse": False,
        "explication": r"""1. **La ligne Vélo** : je repère son titre, à gauche (figure).
2. **La colonne Samedi** : je repère son titre, en haut, puis je croise les deux.
3. **Lire la case** : elle contient $5$, pas $8$.

::: resultat
Faux : la case contient $5$.
:::

::: attention Erreur fréquente
Lire la ligne « Roller » : $8$, c'est le nombre de rollers le samedi.
:::""",
        "figure_corrige": "w2_corrige",
    },
    {
        "id": "w3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Quatre cases",
        "partie": _P[0],
        "enonce": r"Voici les oiseaux comptés au lac et au parc. Associer chaque groupe d'oiseaux à son nombre.",
        "figure": "w3_enonce",
        "gauche": [r"canards au lac", r"canards au parc", r"pigeons au lac", r"pigeons au parc"],
        "droite": [r"$9$", r"$2$", r"$3$", r"$11$"],
        "explication": r"""1. **Lignes et colonnes** : une ligne par oiseau, une colonne par endroit (figure).
2. **Les canards** : la ligne « Canards » croise la colonne « Lac » sur $9$, la colonne « Parc » sur $2$.
3. **Les pigeons** : la ligne « Pigeons » croise la colonne « Lac » sur $3$, la colonne « Parc » sur $11$.

::: resultat
Canards au lac : $9$ ; canards au parc : $2$ ; pigeons au lac : $3$ ; pigeons au parc : $11$.
:::

::: attention Erreur fréquente
Glisser sur la ligne des pigeons au lieu de celle des canards : je garde le doigt sur la bonne ligne.
:::""",
        "figure_corrige": "w3_corrige",
    },
    {
        "id": "w4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Une case à zéro",
        "partie": _P[0],
        "enonce": r"D'après ce tableau, on n'a ramassé aucune noix le mardi.",
        "figure": "w4_enonce",
        "reponse": True,
        "explication": r"""1. **La ligne Noix** : je repère son titre, à gauche (figure).
2. **La colonne Mardi** : je la suis vers le bas jusqu'à la ligne « Noix ».
3. **Lire la case** : elle contient $0$ : aucune noix ce jour-là.

::: resultat
Vrai : la case contient $0$.
:::

::: attention Erreur fréquente
Lire une case voisine, $9$ ou $2$ : ce sont les noix du lundi et du jeudi.
:::""",
        "figure_corrige": "w4_corrige",
    },
    {
        "id": "w5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Les ateliers",
        "partie": _P[0],
        "enonce": r"Voici les élèves inscrits aux ateliers. Cocher les phrases justes.",
        "figure": "w5_enonce",
        "choix": [r"$9$ élèves de CE2 font du théâtre.", r"$5$ élèves de CE1 font du chant.",
                  r"En CE1, le chant a le plus d'élèves.", r"Le nombre $3$ est sur la ligne « Échecs ».",
                  r"Le tableau a $2$ lignes et $3$ colonnes de nombres."],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Croiser** : théâtre et CE2 donnent $9$ ; chant et CE1 donnent $7$, pas $5$ (figure).
2. **La colonne CE1** : chant $7$, théâtre $4$, échecs $6$ : le chant a le plus d'élèves ; le $3$ est sur la ligne « Échecs », en CE2.
3. **Lignes et colonnes** : $3$ lignes de nombres (chant, théâtre, échecs) et $2$ colonnes (CE1, CE2).

::: resultat
Justes : $9$ élèves de CE2 font du théâtre ; En CE1, le chant a le plus d'élèves ; Le nombre $3$ est sur la ligne « Échecs ».
:::

::: attention Erreur fréquente
Confondre lignes et colonnes : une ligne se lit de gauche à droite, une colonne de haut en bas.
:::""",
        "figure_corrige": "w5_corrige",
    },
    # ================================================================ quiz 2 : totaux, écarts, diagrammes en barres
    {
        "id": "x1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le total d'une colonne",
        "partie": _P[1],
        "enonce": r"Le samedi, $12$ tickets ont été vendus en tout.",
        "figure": "x1_enonce",
        "reponse": True,
        "explication": r"""1. **La colonne Samedi** : grande roue $7$, carrousel $5$ (figure).
2. **Le total** : j'ajoute toute la colonne : $7 + 5 = 12$.
3. **Conclure** : $12$ tickets ont été vendus le samedi.

::: resultat
Vrai : $12$ tickets le samedi.
:::

::: attention Erreur fréquente
Ajouter la ligne « Grande roue », $7 + 8 = 15$ : c'est le total de la grande roue, pas celui du samedi.
:::""",
        "figure_corrige": "x1_corrige",
    },
    {
        "id": "x2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La plus haute barre",
        "partie": _P[2],
        "enonce": r"Sur ce diagramme, quel fruit a eu le plus de votes ?",
        "figure": "x2_enonce",
        "choix": [r"la fraise", r"la pêche", r"le melon", r"la cerise"],
        "bonne": 0,
        "explication": r"""1. **Les noms** : sous chaque barre, le nom d'un fruit (figure).
2. **La plus haute barre** : celle de la fraise, au niveau du $7$ sur l'axe gradué.
3. **Comparer** : pêche $6$, melon $5$, cerise $3$ : toutes plus basses.

::: resultat
La fraise, avec $7$ votes.
:::

::: attention Erreur fréquente
Choisir la pêche, presque aussi haute : je lis la graduation en haut de chaque barre.
:::""",
        "figure_corrige": "x2_corrige",
    },
    {
        "id": "x3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Calculer un écart",
        "partie": _P[1],
        "enonce": r"Ranger les étapes pour trouver combien de glaces à la vanille de plus ont été vendues le dimanche.",
        "figure": "x3_enonce",
        "etapes": [r"Repérer la ligne « Vanille » et les colonnes « Samedi » et « Dimanche ».",
                   r"Lire les deux nombres de la ligne : $8$ le samedi et $13$ le dimanche.",
                   r"Soustraire le plus petit nombre du plus grand.",
                   r"Écrire la réponse : $5$ glaces de plus le dimanche."],
        "explication": r"""1. **Repérer** : d'abord la ligne et les deux colonnes (figure).
2. **Lire puis comparer** : $8$ et $13$ ; l'écart est $13 - 8 = 5$.
3. **Répondre** : une phrase avec « de plus ».

::: resultat
Repérer, lire les deux nombres, soustraire, puis écrire la réponse.
:::

::: attention Erreur fréquente
Ajouter les deux nombres, $8 + 13 = 21$ : pour comparer, on soustrait.
:::""",
        "figure_corrige": "x3_corrige",
    },
    {
        "id": "x4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Le total des votes",
        "partie": _P[2],
        "enonce": r"Sur ce diagramme des sorties préférées, $15$ élèves ont voté en tout.",
        "figure": "x4_enonce",
        "reponse": False,
        "explication": r"""1. **Lire chaque barre** : zoo $6$, ferme $4$, musée $2$, cirque $5$ (figure).
2. **Ajouter toutes les hauteurs** : $6 + 4 + 2 + 5 = 17$.
3. **Conclure** : $17$ élèves ont voté, pas $15$.

::: resultat
Faux : $17$ élèves ont voté.
:::

::: attention Erreur fréquente
Oublier la petite barre du musée : $6 + 4 + 5 = 15$.
:::""",
        "figure_corrige": "x4_corrige",
    },
    {
        "id": "x5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "L'écart sur le diagramme",
        "partie": _P[2],
        "enonce": r"Sur ce diagramme des légumes préférés, combien de votes la carotte a-t-elle de plus que le haricot ?",
        "figure": "x5_enonce",
        "nature": "nombre",
        "reponses": ["5"],
        "acceptees": ["5"],
        "refusees": ["4", "13", "9"],
        "unite": "votes",
        "placeholder": "nombre",
        "explication": r"""1. **Lire les deux barres** : carotte $9$, haricot $4$ (figure).
2. **Comparer** : je soustrais le plus petit du plus grand : $9 - 4 = 5$.
3. **Conclure** : la carotte a $5$ votes de plus que le haricot.

::: resultat
$5$ votes de plus.
:::

::: attention Erreur fréquente
Ajouter au lieu de comparer, $9 + 4 = 13$ ; ou répondre $4$, la hauteur de la barre du haricot.
:::""",
        "figure_corrige": "x5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Lire une case du tableau",
        "intro": "Croiser une ligne et une colonne, sans se tromper de titre.",
        "duree": 6,
        "parties": _P[0:1],
        "questions": [_Q[i] for i in ("w1", "w2", "w3", "w4", "w5")],
    },
    {
        "titre": "Totaux, écarts et diagrammes en barres",
        "intro": "Ajouter une colonne, comparer deux nombres, lire et additionner des barres.",
        "duree": 6,
        "parties": _P[1:3],
        "questions": [_Q[i] for i in ("x1", "x2", "x3", "x4", "x5")],
    },
]}
