# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Calculer par compensation » (CE2, notion 338).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (droites des détours tracées à l'échelle : grand bond jusqu'à la dizaine entière en
bleu, petite correction en orange, résultat en vert ; tableaux des détours et des méthodes).
Vérifications : verif_quiz.py (chaque détour refait : nombre rond, écart, sens de la correction ; positions des
points proportionnelles aux nombres ; pièges recalculés : correction dans le mauvais sens, correction oubliée,
familles 8 et 9 confondues, opération inverse).
Parties = sections I à IV du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:4].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Un détour, puis une correction",
    "Ajouter presque une dizaine entière",
    "Retirer presque une dizaine entière",
    "Choisir une méthode",
]

_CHAPITRE = {
    "notion": 338,
    "titre": "Calculer par compensation",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : un détour pour ajouter
    {
        "id": "k1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le détour et la correction",
        "partie": _P[0],
        "enonce": r"Pour calculer $63 + 19$ par compensation, que fait-on ?",
        "choix": [r"on ajoute $20$, puis on retire $1$",
                  r"on ajoute $20$, puis on ajoute $1$",
                  r"on ajoute $10$, puis on retire $1$",
                  r"on ajoute $20$, puis on retire $9$"],
        "bonne": 0,
        "explication": r"""1. **Le nombre rond proche** : $19$ est proche de $20$ ; $20$ est trop grand de $1$ (figure).
2. **Le détour** : $63 + 20 = 83$ ; on a ajouté $1$ de trop.
3. **La correction** : on retire ce $1$ : $83 - 1 = 82$, donc $63 + 19 = 82$.

::: resultat
On ajoute $20$, puis on retire $1$ : $63 + 19 = 82$.
:::

::: attention Erreur fréquente
Ajouter encore $1$ au lieu de le retirer : on trouverait $84$, soit $2$ de trop.
:::""",
        "figure_corrige": "k1_corrige",
    },
    {
        "id": "k2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Ajouter 29",
        "partie": _P[0],
        "enonce": r"Pour $146 + 29$, on ajoute $30$ puis on retire $1$ : on trouve $175$.",
        "reponse": True,
        "explication": r"""1. **Le détour** : $29$ est proche de $30$ ; $146 + 30 = 176$ (figure).
2. **La correction** : $30$ est trop grand de $1$, on retire $1$ : $176 - 1 = 175$.
3. **Contrôler** : $175 - 29 = 146$, on retrouve le nombre de départ.

::: resultat
Vrai : $146 + 29 = 146 + 30 - 1 = 175$.
:::

::: attention Erreur fréquente
Ajouter les $3$ dizaines et oublier la correction : on trouverait $176$, une unité de trop.
:::""",
        "figure_corrige": "k2_corrige",
    },
    {
        "id": "k3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Les familles 8 et 9",
        "partie": _P[1],
        "enonce": r"Calculer chaque somme avec un détour, puis l'associer à son résultat.",
        "gauche": [r"$1\,437 + 18$", r"$2\,563 + 29$", r"$3\,615 + 38$", r"$4\,708 + 49$"],
        "droite": [r"$1\,455$", r"$2\,592$", r"$3\,653$", r"$4\,757$"],
        "explication": r"""1. **Les deux familles** : $18$ et $38$ finissent par $8$ : une dizaine entière, puis on retire $2$ ; $29$ et $49$ finissent par $9$ : on retire $1$ (figure).
2. **Les détours** : $1\,437 + 20 = 1\,457$ ; $2\,563 + 30 = 2\,593$ ; $3\,615 + 40 = 3\,655$ ; $4\,708 + 50 = 4\,758$.
3. **Les corrections** : $1\,457 - 2 = 1\,455$ ; $2\,593 - 1 = 2\,592$ ; $3\,655 - 2 = 3\,653$ ; $4\,758 - 1 = 4\,757$.

::: resultat
$1\,437 + 18$ : $1\,455$ ; $2\,563 + 29$ : $2\,592$ ; $3\,615 + 38$ : $3\,653$ ; $4\,708 + 49$ : $4\,757$.
:::

::: attention Erreur fréquente
Confondre les deux familles : retirer $1$ après avoir ajouté $20$ pour ajouter $18$ donne $1\,456$, une unité de trop.
:::""",
        "figure_corrige": "k3_corrige",
    },
    {
        "id": "k4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Le sens de la correction",
        "partie": _P[1],
        "enonce": r"Zoé calcule $2\,456 + 28$ : elle ajoute $30$, puis encore $2$, et trouve $2\,488$. Son résultat est juste.",
        "reponse": False,
        "explication": r"""1. **Le détour** : $28$ est proche de $30$ ; $2\,456 + 30 = 2\,486$ (figure).
2. **Le sens de la correction** : $30$ est trop grand de $2$ ; on a ajouté trop, donc on retire $2$ : $2\,486 - 2 = 2\,484$.
3. **Conclure** : Zoé a ajouté $32$ au lieu de $28$ ; son résultat a $4$ de trop.

::: resultat
Faux : $2\,456 + 28 = 2\,484$.
:::

::: attention Erreur fréquente
Corriger dans le mauvais sens : pour un ajout, on avait ajouté trop, donc on retire l'écart.
:::""",
        "figure_corrige": "k4_corrige",
    },
    {
        "id": "k5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Franchir un millier",
        "partie": _P[1],
        "enonce": r"On calcule $3\,987 + 19$ par compensation. Cocher les affirmations justes.",
        "choix": [r"On passe par $4\,007$.",
                  r"Le résultat est $4\,006$.",
                  r"On franchit le millier $4\,000$.",
                  r"Le résultat est $4\,008$.",
                  r"Le chiffre des milliers reste $3$."],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Le détour** : $19$ est proche de $20$ ; $3\,987 + 20 = 4\,007$ : on franchit le millier $4\,000$ (figure).
2. **La correction** : $20$ est trop grand de $1$ : $4\,007 - 1 = 4\,006$.
3. **Contrôler** : $4\,006 - 19 = 3\,987$ ; le chiffre des milliers passe de $3$ à $4$.

::: resultat
Justes : on passe par $4\,007$ ; le résultat est $4\,006$ ; on franchit le millier $4\,000$.
:::

::: attention Erreur fréquente
Ajouter $1$ au lieu de le retirer après le détour : on trouverait $4\,008$.
:::""",
        "figure_corrige": "k5_corrige",
    },
    # ================================================================ quiz 2 : retirer et choisir
    {
        "id": "l1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Retirer 19",
        "partie": _P[2],
        "enonce": r"Pour $635 - 19$, on retire $20$, puis on rend $1$ : on trouve $616$.",
        "reponse": True,
        "explication": r"""1. **Le détour** : $19$ est proche de $20$ ; $635 - 20 = 615$ (figure).
2. **Rendre** : on a retiré $1$ de trop, on le rend : $615 + 1 = 616$.
3. **Vérifier** : $616 + 19 = 635$, on retrouve le nombre de départ.

::: resultat
Vrai : $635 - 19 = 635 - 20 + 1 = 616$.
:::

::: attention Erreur fréquente
Retirer encore $1$ au lieu de le rendre : on trouverait $614$.
:::""",
        "figure_corrige": "l1_corrige",
    },
    {
        "id": "l2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Quand compenser ?",
        "partie": _P[3],
        "enonce": r"Pour lequel de ces calculs un détour par une dizaine entière est-il utile ?",
        "choix": [r"$1\,374 + 29$", r"$1\,374 + 30$", r"$1\,374 + 200$", r"$1\,374 + 10$"],
        "bonne": 0,
        "explication": r"""1. **Regarder le nombre ajouté** : $29$ est proche de $30$ ; $30$, $200$ et $10$ sont déjà des nombres ronds (figure).
2. **Avec un nombre rond** : on l'ajoute directement, sans correction : $1\,374 + 30 = 1\,404$ ; $1\,374 + 200 = 1\,574$ ; $1\,374 + 10 = 1\,384$.
3. **Avec $29$** : $1\,374 + 30 = 1\,404$, puis on retire $1$ : $1\,404 - 1 = 1\,403$.

::: resultat
Le détour est utile pour $1\,374 + 29$ : on trouve $1\,403$.
:::

::: attention Erreur fréquente
Faire un détour pour un nombre déjà rond, comme $30$ : on l'ajoute directement, aucune correction n'est utile.
:::""",
        "figure_corrige": "l2_corrige",
    },
    {
        "id": "l3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Retirer puis vérifier",
        "partie": _P[2],
        "enonce": r"Remettre dans l'ordre les étapes du calcul de $5\,213 - 39$, puis de sa vérification.",
        "etapes": [r"Remplacer $39$ par $40$, la dizaine entière la plus proche.",
                   r"Retirer $40$ : $5\,213 - 40 = 5\,173$ ; on a retiré un de trop.",
                   r"Rendre ce qu'on a retiré en trop : $5\,173 + 1 = 5\,174$, c'est le résultat.",
                   r"Vérifier en ajoutant ce qu'on a retiré : $5\,174 + 39 = 5\,213$, le nombre de départ."],
        "explication": r"""1. **Choisir le détour** : $39$ est proche de $40$ ; $40$ est trop grand de $1$ (figure).
2. **Retirer, puis rendre** : $5\,213 - 40 = 5\,173$, puis $5\,173 + 1 = 5\,174$.
3. **Vérifier** : $5\,174 + 39 = 5\,213$ : on retrouve le nombre de départ.

::: resultat
Remplacer ; retirer $40$ ; rendre $1$ ; vérifier : $5\,213 - 39 = 5\,174$.
:::

::: attention Erreur fréquente
Vérifier en retirant encore : on contrôle un retrait par une addition, pas par une autre soustraction.
:::""",
        "figure_corrige": "l3_corrige",
    },
    {
        "id": "l4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Rendre l'écart",
        "partie": _P[2],
        "enonce": r"Sam calcule $4\,082 - 29$ : il retire $30$, puis retire encore $1$, et trouve $4\,051$. Son résultat est juste.",
        "reponse": False,
        "explication": r"""1. **Le détour** : $4\,082 - 30 = 4\,052$ ; on a retiré $1$ de trop (figure).
2. **Le sens de la correction** : pour un retrait, on rend ce qu'on a retiré en trop : $4\,052 + 1 = 4\,053$.
3. **Vérifier** : $4\,053 + 29 = 4\,082$ ; avec le résultat de Sam, $4\,051 + 29 = 4\,080$, il manque $2$.

::: resultat
Faux : $4\,082 - 29 = 4\,053$.
:::

::: attention Erreur fréquente
Corriger un retrait comme un ajout : quand on a retiré trop, on rend l'écart, on ne le retire pas.
:::""",
        "figure_corrige": "l4_corrige",
    },
    {
        "id": "l5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Un problème de retrait",
        "partie": _P[3],
        "enonce": r"Une école a $2\,431$ cahiers. Elle en distribue $49$. Combien de cahiers lui reste-t-il ?",
        "nature": "nombre",
        "reponses": ["2382"],
        "acceptees": ["2382", "2 382"],
        "refusees": ["2380", "2381", "2480"],
        "placeholder": "nombre",
        "unite": "cahiers",
        "explication": r"""1. **Choisir l'opération et la méthode** : on cherche ce qui reste, $2\,431 - 49$ ; $49$ est proche de $50$, le détour est utile (figure).
2. **Retirer, puis rendre** : $2\,431 - 50 = 2\,381$ ; on a retiré $1$ de trop : $2\,381 + 1 = 2\,382$.
3. **Vérifier** : $2\,382 + 49 = 2\,431$ : on retrouve le nombre de départ.

::: resultat
Il reste $2\,382$ cahiers à l'école.
:::

::: attention Erreur fréquente
Retirer encore $1$ au lieu de le rendre : on trouverait $2\,380$.
:::""",
        "figure_corrige": "l5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Un détour pour ajouter",
        "intro": "Ajouter une dizaine entière un peu trop grande, puis retirer l'écart, même en franchissant une centaine ou un millier.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("k1", "k2", "k3", "k4", "k5")],
    },
    {
        "titre": "Retirer et choisir",
        "intro": "Retirer une dizaine entière, rendre l'écart, vérifier par une addition et choisir quand faire un détour.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("l1", "l2", "l3", "l4", "l5")],
    },
]}
