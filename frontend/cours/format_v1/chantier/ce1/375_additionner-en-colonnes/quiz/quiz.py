# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Additionner en colonnes » (CE1, notion 375).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12). Format album du CE1 : énoncés courts, une image par question.
Figures : figures/figures.py (additions posées dans des colonnes C, D, U et M ; retenues entourées ; poses justes et
fausses ; cartes de nombres).
Vérifications : verif_quiz.py (additions refaites colonne par colonne ; retenues recalculées et comparées aux figures ;
alignement des chiffres relu sur les figures ; erreurs des élèves retrouvées : retenues oubliées, 10 écrit dans une
colonne, nombres alignés à gauche).
Parties = sections 1 à 5 du cours (cours_*.txt) ; quiz _P[0:3] et _P[3:5].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Poser l’addition",
    "Calculer sans retenue",
    "La retenue",
    "Trois nombres",
    "Des zéros et 1 000",
]

_CHAPITRE = {
    "notion": 375,
    "titre": "Additionner en colonnes",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : poser, calculer, la retenue
    {
        "id": "m1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Bien poser",
        "partie": _P[0],
        "enonce": r"Pour calculer $517 + 62$, quelle pose est la bonne ?",
        "figure": "m1_enonce",
        "choix": [r"La pose L", r"La pose K", r"Les deux poses", r"Aucune des deux"],
        "bonne": 0,
        "explication": r"""1. **Unités sous unités** : le $2$ de $62$ doit aller sous le $7$ de $517$ (figure).
2. **La pose K** : $62$ est collé à gauche ; son $2$ tombe sous le $1$, dans la colonne des dizaines.
3. **La pose L** : les unités sont alignées à droite : c'est la bonne.

::: resultat
La pose L.
:::

::: attention Erreur fréquente
Aligner les nombres à gauche, comme des mots : on aligne toujours les unités, à droite.
:::""",
        "figure_corrige": "m1_corrige",
    },
    {
        "id": "m2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Par où commencer",
        "partie": _P[1],
        "enonce": r"Pour calculer $523 + 174$ en colonnes, on commence par la colonne des centaines.",
        "figure": "m2_enonce",
        "reponse": False,
        "explication": r"""1. **L'ordre** : on calcule de droite à gauche : unités, dizaines, puis centaines (figure).
2. **Calculer** : $3 + 4 = 7$ ; $2 + 7 = 9$ ; $5 + 1 = 6$.
3. **Le résultat** : $523 + 174 = 697$.

::: resultat
Faux : on commence par la colonne des unités.
:::

::: attention Erreur fréquente
Commencer à gauche, comme pour lire : dès qu'il y a une retenue, le calcul devient faux.
:::""",
        "figure_corrige": "m2_corrige",
    },
    {
        "id": "m3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Où va la retenue",
        "partie": _P[2],
        "enonce": r"Associer chaque addition à ses retenues.",
        "figure": "m3_enonce",
        "gauche": [r"$341 + 236$", r"$248 + 135$", r"$362 + 175$", r"$467 + 258$"],
        "droite": ["aucune retenue", "une retenue, sur les dizaines", "une retenue, sur les centaines", "deux retenues"],
        "explication": r"""1. **$341 + 236$** : $1 + 6 = 7$, $4 + 3 = 7$, $3 + 2 = 5$ : aucune colonne n'atteint $10$ (figure).
2. **Une retenue** : $248 + 135$ : $8 + 5 = 13$, retenue sur les dizaines ; $362 + 175$ : $6 + 7 = 13$, retenue sur les centaines.
3. **Deux retenues** : $467 + 258$ : $7 + 8 = 15$, puis $1 + 6 + 5 = 12$.

::: resultat
$341 + 236$ : aucune ; $248 + 135$ : sur les dizaines ; $362 + 175$ : sur les centaines ; $467 + 258$ : deux retenues.
:::

::: attention Erreur fréquente
Garder la retenue dans la même colonne : elle va toujours dans la colonne de gauche.
:::""",
        "figure_corrige": "m3_corrige",
    },
    {
        "id": "m4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Écrire et retenir",
        "partie": _P[2],
        "enonce": r"Dans $376 + 158$, la colonne des unités donne $14$ : on écrit $4$ et on retient $1$ dans la colonne des dizaines.",
        "figure": "m4_enonce",
        "reponse": True,
        "explication": r"""1. **Les unités** : $6 + 8 = 14$ (figure).
2. **Écrire et retenir** : $14$, c'est $1$ dizaine et $4$ unités : on écrit $4$, on retient $1$ en haut des dizaines.
3. **Finir** : $1 + 7 + 5 = 13$, puis $1 + 3 + 1 = 5$ : $376 + 158 = 534$.

::: resultat
Vrai : on écrit $4$ et on retient $1$.
:::

::: attention Erreur fréquente
Écrire $14$ en entier sous les unités : une colonne ne reçoit qu'un seul chiffre.
:::""",
        "figure_corrige": "m4_corrige",
    },
    {
        "id": "m5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "L'addition de Lina",
        "partie": _P[2],
        "enonce": r"Voici l'addition posée de Lina. Cocher les phrases justes.",
        "figure": "m5_enonce",
        "choix": [r"Lina a oublié les retenues.", r"Le bon résultat est $743$.", r"Il y a une seule retenue.",
                  r"Aux dizaines, on calcule $1 + 8 + 5 = 14$.", r"Le résultat de Lina, $633$, est vraisemblable."],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Les unités** : $7 + 6 = 13$ : on écrit $3$, on retient $1$ (figure).
2. **Les dizaines, puis les centaines** : $1 + 8 + 5 = 14$ : on écrit $4$, on retient $1$ ; $1 + 2 + 4 = 7$.
3. **Comparer** : le bon résultat est $743$ ; Lina a écrit $633$ : elle a oublié les deux retenues.

::: resultat
Justes : Lina a oublié les retenues ; le bon résultat est $743$ ; aux dizaines, $1 + 8 + 5 = 14$.
:::

::: attention Erreur fréquente
Croire que $633$ est vraisemblable : en arrondissant, $290 + 460 = 750$, bien plus que $633$.
:::""",
        "figure_corrige": "m5_corrige",
    },
    # ================================================================ quiz 2 : trois nombres, zéros et 1 000
    {
        "id": "n1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Poser trois nombres",
        "partie": _P[3],
        "enonce": r"Pour poser $214 + 53 + 312$, on écrit le $3$ de $53$ sous le $4$ de $214$.",
        "figure": "n1_enonce",
        "reponse": True,
        "explication": r"""1. **Unités sous unités** : le $3$ de $53$ et le $4$ de $214$ sont des unités (figure).
2. **Les dizaines** : le $5$ de $53$ va sous le $1$ de $214$.
3. **Calculer** : $4 + 3 + 2 = 9$ ; $1 + 5 + 1 = 7$ ; $2 + 3 = 5$ : le résultat est $579$.

::: resultat
Vrai : les unités sont alignées.
:::

::: attention Erreur fréquente
Aligner $53$ à gauche, sous le $2$ et le $1$ : on aligne toujours à droite.
:::""",
        "figure_corrige": "n1_corrige",
    },
    {
        "id": "n2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Trois nombres et deux retenues",
        "partie": _P[3],
        "enonce": r"Combien font $136 + 58 + 225$ ?",
        "figure": "n2_enonce",
        "choix": [r"$419$", r"$409$", r"$319$", r"$309$"],
        "bonne": 0,
        "explication": r"""1. **Unités** : $6 + 8 + 5 = 19$ : on écrit $9$, on retient $1$ (figure).
2. **Dizaines** : $1 + 3 + 5 + 2 = 11$ : on écrit $1$, on retient $1$.
3. **Centaines** : $1 + 1 + 2 = 4$ : $136 + 58 + 225 = 419$.

::: resultat
$419$.
:::

::: attention Erreur fréquente
Oublier une retenue, ou les deux : on trouve alors $409$, $319$ ou $309$.
:::""",
        "figure_corrige": "n2_corrige",
    },
    {
        "id": "n3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Arriver à mille",
        "partie": _P[4],
        "enonce": r"Pour calculer $275 + 725$ en colonnes, ranger les étapes dans l'ordre.",
        "figure": "n3_enonce",
        "etapes": [r"Unités : $5 + 5 = 10$ ; on écrit $0$ et on retient une dizaine.",
                   r"Dizaines : $1 + 7 + 2 = 10$ ; on écrit $0$ et on retient une centaine.",
                   r"Centaines : $1 + 2 + 7 = 10$ ; on écrit $0$ et on retient un millier.",
                   r"Milliers : on écrit la retenue : $275 + 725 = 1\,000.$"],
        "explication": r"""1. **Unités puis dizaines** : $5 + 5 = 10$, puis $1 + 7 + 2 = 10$ : chaque fois, on écrit $0$ et on retient $1$ (figure).
2. **Centaines** : $1 + 2 + 7 = 10$ : on écrit $0$ et on retient $1$ millier.
3. **Milliers** : on écrit ce $1$ : $275 + 725 = 1\,000$.

::: resultat
Unités, dizaines, centaines, puis milliers : $275 + 725 = 1\,000$.
:::

::: attention Erreur fréquente
Oublier d'écrire un $0$ ou la dernière retenue : le résultat n'aurait pas assez de chiffres.
:::""",
        "figure_corrige": "n3_corrige",
    },
    {
        "id": "n4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Le zéro s'écrit",
        "partie": _P[4],
        "enonce": r"Dans $438 + 262$, la colonne des unités fait $10$ : on écrit $10$ sous les unités.",
        "figure": "n4_enonce",
        "reponse": False,
        "explication": r"""1. **Les unités** : $8 + 2 = 10$, c'est $1$ dizaine et $0$ unité (figure).
2. **Écrire et retenir** : on écrit $0$ sous les unités et on retient $1$ dizaine.
3. **Finir** : $1 + 3 + 6 = 10$ : on écrit $0$, on retient $1$ ; $1 + 4 + 2 = 7$ : le résultat est $700$.

::: resultat
Faux : on écrit $0$ et on retient $1$ ; $438 + 262 = 700$.
:::

::: attention Erreur fréquente
Écrire $10$ dans une seule colonne : chaque colonne ne reçoit qu'un chiffre, et le $0$ s'écrit.
:::""",
        "figure_corrige": "n4_corrige",
    },
    {
        "id": "n5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Les cahiers",
        "partie": _P[4],
        "enonce": r"Une papeterie a $485$ cahiers. Elle en reçoit $515$. Combien de cahiers a-t-elle maintenant ?",
        "figure": "n5_enonce",
        "nature": "nombre",
        "reponses": ["1000"],
        "acceptees": ["1000", "1 000"],
        "refusees": ["990", "900"],
        "unite": "cahiers",
        "placeholder": "nombre",
        "explication": r"""1. **Poser** : $485$ sur $515$, unités sous unités (figure).
2. **Trois retenues** : $5 + 5 = 10$ ; $1 + 8 + 1 = 10$ ; $1 + 4 + 5 = 10$ : chaque fois, on écrit $0$ et on retient $1$.
3. **Les milliers** : on écrit la dernière retenue : $485 + 515 = 1\,000$.

::: resultat
$1\,000$ cahiers.
:::

::: attention Erreur fréquente
Oublier toutes les retenues ($990$) ou celle des dizaines ($900$).
:::""",
        "figure_corrige": "n5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Poser et retenir",
        "intro": "Poser unités sous unités, calculer de droite à gauche, placer la retenue dans la colonne de gauche.",
        "duree": 6,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("m1", "m2", "m3", "m4", "m5")],
    },
    {
        "titre": "Trois nombres et 1 000",
        "intro": "Additionner trois nombres, écrire les zéros, arriver jusqu'à 1 000.",
        "duree": 6,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("n1", "n2", "n3", "n4", "n5")],
    },
]}
