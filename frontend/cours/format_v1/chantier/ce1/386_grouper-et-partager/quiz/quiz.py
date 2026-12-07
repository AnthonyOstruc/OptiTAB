# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Grouper et partager » (CE1, notion 386).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12). Format album du CE1 : énoncés courts, une image par question.
Figures : figures/figures.py (objets rangés en lignes ; au corrigé, chaque groupe entouré en vert et le reste entouré
en pointillés ; partage dans des assiettes ; piles de cartes comparées au partage équitable ; tableau total, taille,
nombre de groupes ; paquets de dix et le paquet de plus).
Vérifications : verif_quiz.py (groupes et reste recalculés : groupes × taille + reste = total, reste plus petit
qu'un groupe ; figures relues ; erreurs des élèves retrouvées : un groupe de trop, le reste oublié, la page de plus
oubliée, les chiffres inversés).
Parties = sections 1 à 6 du cours (cours_*.txt) ; quiz _P[0:3] et _P[3:6].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Deux questions différentes",
    "Partager équitablement",
    "Faire des groupes",
    "Le reste",
    "Avec des paquets de dix",
    "Vérifier",
]

_CHAPITRE = {
    "notion": 386,
    "titre": "Grouper et partager",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : partager ou grouper
    {
        "id": "p1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Une part",
        "partie": _P[1],
        "enonce": r"On partage équitablement $15$ billes entre $3$ enfants. Combien de billes reçoit chaque enfant ?",
        "figure": "p1_enonce",
        "choix": [r"$5$", r"$3$", r"$12$", r"$18$"],
        "bonne": 0,
        "explication": r"""1. **Partager** : on connaît le nombre de parts, $3$ ; on cherche ce qu'il y a dans une part (figure).
2. **Distribuer** : une bille à chaque enfant, chacun son tour, jusqu'à la dernière : chacun en a $5$.
3. **Vérifier** : $5 \times 3 = 15$.

::: resultat
Chaque enfant reçoit $5$ billes.
:::

::: attention Erreur fréquente
Enlever $3$ ($15 - 3 = 12$) : on ne retire pas les enfants, on fait $3$ parts égales.
:::""",
        "figure_corrige": "p1_corrige",
    },
    {
        "id": "p2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Partager ou grouper ?",
        "partie": _P[0],
        "enonce": r"On range $30$ œufs dans des boîtes de $5$. On cherche le nombre de boîtes.",
        "figure": "p2_enonce",
        "reponse": True,
        "explication": r"""1. **Lire la question** : on connaît la taille d'une boîte, $5$ œufs (figure).
2. **Grouper** : on remplit des boîtes de $5$ ; on cherche combien de boîtes on remplit.
3. **Trouver** : $6$ boîtes, car $6 \times 5 = 30$.

::: resultat
Vrai : on cherche le nombre de boîtes ; il y en a $6$.
:::

::: attention Erreur fréquente
Croire qu'on cherche le nombre d'œufs dans une boîte : il est déjà donné, c'est $5$.
:::""",
        "figure_corrige": "p2_corrige",
    },
    {
        "id": "p3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Combien de groupes ?",
        "partie": _P[2],
        "enonce": r"Associer chaque rangement à son nombre de groupes.",
        "figure": "p3_enonce",
        "gauche": [r"$16$ en groupes de $2$", r"$21$ en groupes de $3$", r"$24$ en groupes de $4$", r"$45$ en groupes de $5$"],
        "droite": [r"$8$", r"$7$", r"$6$", r"$9$"],
        "explication": r"""1. **Chercher dans la table** de la taille du groupe : combien de fois pour faire le total (figure).
2. **Les tables** : $8 \times 2 = 16$ ; $7 \times 3 = 21$ ; $6 \times 4 = 24$ ; $9 \times 5 = 45$.
3. **Associer** : le nombre de groupes est le nombre de fois.

::: resultat
$16$ : $8$ groupes ; $21$ : $7$ groupes ; $24$ : $6$ groupes ; $45$ : $9$ groupes.
:::

::: attention Erreur fréquente
Chercher dans la mauvaise table : pour des groupes de $4$, on cherche dans la table de $4$.
:::""",
        "figure_corrige": "p3_corrige",
    },
    {
        "id": "p4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Équitablement",
        "partie": _P[1],
        "enonce": r"Tom partage $24$ cartes entre $4$ amis : $7$, $5$, $6$ et $6$ cartes. Le partage est équitable.",
        "figure": "p4_enonce",
        "reponse": False,
        "explication": r"""1. **Équitable** : chaque ami doit avoir le même nombre de cartes (figure).
2. **Comparer** : $7$, $5$, $6$ et $6$ : les piles n'ont pas la même hauteur.
3. **Le bon partage** : $6$ cartes chacun, car $6 \times 4 = 24$.

::: resultat
Faux : pour être équitable, chaque ami reçoit $6$ cartes.
:::

::: attention Erreur fréquente
Vérifier seulement le total : toutes les cartes sont données, mais pas le même nombre à chacun.
:::""",
        "figure_corrige": "p4_corrige",
    },
    {
        "id": "p5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Lire un groupement",
        "partie": _P[2],
        "enonce": r"On fait des groupes de $4$ avec $28$ élèves. Cocher les phrases justes.",
        "figure": "p5_enonce",
        "choix": [r"On cherche le nombre de groupes.", r"On obtient $7$ groupes.", r"On le vérifie avec $7 \times 4 = 28$.",
                  r"On obtient $4$ groupes.", r"Chaque groupe a $7$ élèves."],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Grouper** : on connaît la taille d'un groupe, $4$ ; on cherche le nombre de groupes (figure).
2. **La table de 4** : $7 \times 4 = 28$ : on obtient $7$ groupes.
3. **Les autres** : $4$ est la taille d'un groupe ; chaque groupe a $4$ élèves, pas $7$.

::: resultat
Justes : On cherche le nombre de groupes ; On obtient $7$ groupes ; On le vérifie avec $7 \times 4 = 28$.
:::

::: attention Erreur fréquente
Confondre le nombre de groupes ($7$) et la taille d'un groupe ($4$).
:::""",
        "figure_corrige": "p5_corrige",
    },
    # ================================================================ quiz 2 : le reste, les paquets de dix, vérifier
    {
        "id": "r1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le reste",
        "partie": _P[3],
        "enonce": r"On fait des bouquets de $5$ avec $23$ fleurs. On obtient $4$ bouquets et il reste $3$ fleurs.",
        "figure": "r1_enonce",
        "reponse": True,
        "explication": r"""1. **La table de 5** : $4 \times 5 = 20$ ne dépasse pas $23$ ; $5 \times 5 = 25$ dépasse (figure).
2. **Le reste** : $23 - 20 = 3$ fleurs, et $3$ est plus petit que $5$.
3. **Vérifier** : $4 \times 5 + 3 = 23$.

::: resultat
Vrai : $4$ bouquets, et il reste $3$ fleurs.
:::

::: attention Erreur fréquente
Prendre un bouquet de trop : $5$ bouquets demandent $25$ fleurs, c'est plus que $23$.
:::""",
        "figure_corrige": "r1_corrige",
    },
    {
        "id": "r2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Ce qui reste à part",
        "partie": _P[3],
        "enonce": r"On range $29$ billes en sachets de $4$, seulement des sachets pleins. Combien de billes restent à part ?",
        "figure": "r2_enonce",
        "choix": [r"$1$", r"$7$", r"$3$", r"$5$"],
        "bonne": 0,
        "explication": r"""1. **La table de 4** : $7 \times 4 = 28$ ne dépasse pas $29$ ; $8 \times 4 = 32$ dépasse (figure).
2. **Le reste** : $29 - 28 = 1$.
3. **Vérifier** : $7 \times 4 + 1 = 29$, et $1$ est plus petit que $4$.

::: resultat
Il reste $1$ bille à part.
:::

::: attention Erreur fréquente
Répondre $7$ : c'est le nombre de sachets pleins ; la question demande ce qui reste.
:::""",
        "figure_corrige": "r2_corrige",
    },
    {
        "id": "r3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Vérifier un rangement",
        "partie": _P[5],
        "enonce": r"Lou range $38$ cartes en paquets de $5$. Elle trouve $7$ paquets et un reste de $3$. Ranger les étapes pour vérifier.",
        "figure": "r3_enonce",
        "etapes": [r"Multiplier : $7 \times 5 = 35$ cartes.",
                   r"Ajouter le reste : $35 + 3 = 38$ cartes.",
                   r"Comparer : on retrouve bien les $38$ cartes.",
                   r"Conclure : $7$ paquets et un reste de $3$, c'est juste."],
        "explication": r"""1. **La règle** : on multiplie le nombre de paquets par leur taille, puis on ajoute le reste (figure).
2. **Calculer** : $7 \times 5 = 35$, puis $35 + 3 = 38$.
3. **Comparer** : on retrouve les $38$ cartes ; et le reste $3$ est plus petit que $5$.

::: resultat
Multiplier, ajouter le reste, comparer au total, conclure : c'est juste.
:::

::: attention Erreur fréquente
Oublier le reste : $35$ cartes seulement, on ne retrouve pas le total.
:::""",
        "figure_corrige": "r3_corrige",
    },
    {
        "id": "r4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Des paquets de dix",
        "partie": _P[4],
        "enonce": r"On range $64$ cartes en paquets de $10$. On fait $4$ paquets et il reste $6$ cartes.",
        "figure": "r4_enonce",
        "reponse": False,
        "explication": r"""1. **Les dizaines** : $64$, c'est $6$ dizaines et $4$ unités (figure).
2. **Les paquets de 10** : $6$ paquets de $10$, et il reste $4$ cartes.
3. **Vérifier** : $6 \times 10 + 4 = 64$.

::: resultat
Faux : on fait $6$ paquets et il reste $4$ cartes.
:::

::: attention Erreur fréquente
Inverser les chiffres : c'est le chiffre des dizaines qui donne le nombre de paquets de $10$.
:::""",
        "figure_corrige": "r4_corrige",
    },
    {
        "id": "r5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Tout ranger",
        "partie": _P[4],
        "enonce": r"On range $57$ ballons dans des filets de $10$. Tous les ballons doivent être rangés. Combien de filets faut-il ?",
        "figure": "r5_enonce",
        "nature": "nombre",
        "reponses": ["6"],
        "acceptees": ["6"],
        "refusees": ["5", "7", "57"],
        "unite": "filets",
        "placeholder": "nombre",
        "explication": r"""1. **Les filets pleins** : $57$, c'est $5$ dizaines : $5$ filets pleins, soit $50$ ballons (figure).
2. **Le reste** : $57 - 50 = 7$ ballons, qui doivent aussi être rangés.
3. **Un filet de plus** : $5 + 1 = 6$ filets.

::: resultat
Il faut $6$ filets.
:::

::: attention Erreur fréquente
Répondre $5$ : les $7$ ballons qui restent ont besoin d'un filet de plus.
:::""",
        "figure_corrige": "r5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Partager ou faire des groupes",
        "intro": "Reconnaître la question, partager équitablement, chercher le nombre de groupes dans la table.",
        "duree": 6,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("p1", "p2", "p3", "p4", "p5")],
    },
    {
        "titre": "Le reste, les paquets de dix, vérifier",
        "intro": "Trouver le reste, ranger en paquets de dix sans oublier le paquet de plus, vérifier un rangement.",
        "duree": 6,
        "parties": _P[3:6],
        "questions": [_Q[i] for i in ("r1", "r2", "r3", "r4", "r5")],
    },
]}
