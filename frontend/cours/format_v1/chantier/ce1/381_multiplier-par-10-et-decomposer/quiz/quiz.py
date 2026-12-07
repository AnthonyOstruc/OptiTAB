# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Multiplier par 10 et décomposer » (CE1, notion 381).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12). Format album du CE1 : énoncés courts, une image par question.
Figures : figures/figures.py (matériel de numération : cubes, barres, plaques ; tableaux centaines, dizaines,
unités ; groupes de points coupés après 10 groupes ; sachets de 3 ; boîtes de feutres).
Vérifications : verif_quiz.py (matériel recompté ; chiffres du tableau relus et glissés d'un rang ; morceaux
« 10 groupes + le reste » recalculés ; erreurs des élèves retrouvées).
Parties = sections 1 à 4 du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:4].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Fois 10 : chaque chiffre glisse d’un rang",
    "S’entraîner à multiplier par 10",
    "Couper en 10 groupes et le reste",
    "Calculer vite avec les deux morceaux",
]

_CHAPITRE = {
    "notion": 381,
    "titre": "Multiplier par 10 et décomposer",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : fois 10
    {
        "id": "m1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Fois 10 avec le matériel",
        "partie": _P[0],
        "enonce": r"Combien font $34 \times 10$ ?",
        "figure": "m1_enonce",
        "choix": [r"$340$", r"$44$", r"$304$", r"$34$"],
        "bonne": 0,
        "explication": r"""1. **Le matériel** : $34$, c'est $3$ barres et $4$ cubes (figure).
2. **Fois 10** : chaque barre devient une plaque et chaque cube devient une barre : $3$ plaques et $4$ barres.
3. **Lire** : $3$ centaines, $4$ dizaines et $0$ unité : $340$.

::: resultat
$34 \times 10 = 340$.
:::

::: attention Erreur fréquente
Ajouter $10$ ($34 + 10 = 44$) : fois $10$, chaque chiffre glisse d'un rang vers la gauche.
:::""",
        "figure_corrige": "m1_corrige",
    },
    {
        "id": "m2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le chiffre qui glisse",
        "partie": _P[0],
        "enonce": r"Quand on multiplie $61$ par $10$, le chiffre $6$ devient le chiffre des centaines.",
        "figure": "m2_enonce",
        "reponse": True,
        "explication": r"""1. **Avant** : dans $61$, le $6$ est aux dizaines et le $1$ aux unités (figure).
2. **Glisser** : fois $10$, chaque chiffre glisse d'un rang vers la gauche ; un $0$ vient aux unités.
3. **Lire** : $61 \times 10 = 610$ : le $6$ est aux centaines.

::: resultat
Vrai : $61 \times 10 = 610$, le $6$ est le chiffre des centaines.
:::

::: attention Erreur fréquente
Écrire le $0$ à gauche ($061$) : le $0$ vient au rang des unités, à droite.
:::""",
        "figure_corrige": "m2_corrige",
    },
    {
        "id": "m3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Mêmes chiffres, rangs différents",
        "partie": _P[1],
        "enonce": r"Associer chaque calcul à son résultat.",
        "figure": "m3_enonce",
        "gauche": [r"$19 \times 10$", r"$91 \times 10$", r"$90 \times 10$", r"$9 \times 10$"],
        "droite": [r"$190$", r"$910$", r"$900$", r"$90$"],
        "explication": r"""1. **La règle** : fois $10$, on écrit un $0$ à droite du nombre (figure).
2. **Écrire le 0** : $19$ donne $190$ ; $91$ donne $910$ ; $90$ donne $900$ ; $9$ donne $90$.
3. **Vérifier un rang** : dans $910$, le $9$ glisse des dizaines aux centaines.

::: resultat
$19 \times 10 = 190$ ; $91 \times 10 = 910$ ; $90 \times 10 = 900$ ; $9 \times 10 = 90$.
:::

::: attention Erreur fréquente
Mélanger $190$ et $910$ : on garde l'ordre des chiffres et on ajoute le $0$ à droite.
:::""",
        "figure_corrige": "m3_corrige",
    },
    {
        "id": "m4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Un de plus, dix de plus",
        "partie": _P[1],
        "enonce": r"Je sais que $41 \times 10 = 410$. Donc $42 \times 10 = 411$.",
        "figure": "m4_enonce",
        "reponse": False,
        "explication": r"""1. **Le résultat connu** : $41 \times 10 = 410$, c'est $4$ plaques et $1$ barre (figure).
2. **Un de plus** : $42$, c'est $41$ et encore $1$ ; fois $10$, ce $1$ devient une barre de $10$.
3. **Ajouter une dizaine** : $410 + 10 = 420$.

::: resultat
Faux : $42 \times 10 = 420$.
:::

::: attention Erreur fréquente
Ajouter $1$ au lieu de $10$ : un de plus avant fois $10$, c'est dix de plus après.
:::""",
        "figure_corrige": "m4_corrige",
    },
    {
        "id": "m5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Ce qui change",
        "partie": _P[0],
        "enonce": r"Cocher ce qui est vrai pour $57 \times 10$.",
        "figure": "m5_enonce",
        "choix": [r"$57 \times 10 = 570$", r"Le $7$ devient le chiffre des dizaines.", r"$57 \times 10 = 67$",
                  r"Le résultat a $0$ unité.", r"Le $5$ reste le chiffre des dizaines."],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Avant** : $57$, c'est $5$ dizaines et $7$ unités (figure).
2. **Glisser** : le $5$ passe aux centaines, le $7$ passe aux dizaines, un $0$ vient aux unités : $570$.
3. **Les autres** : $67$, c'est $57 + 10$ ; et le $5$ ne reste pas aux dizaines, il monte aux centaines.

::: resultat
Justes : $57 \times 10 = 570$ ; le $7$ devient le chiffre des dizaines ; le résultat a $0$ unité.
:::

::: attention Erreur fréquente
Ne faire glisser qu'un seul chiffre : tous les chiffres glissent d'un rang en même temps.
:::""",
        "figure_corrige": "m5_corrige",
    },
    # ================================================================ quiz 2 : 10 groupes et le reste
    {
        "id": "n1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Deux morceaux",
        "partie": _P[2],
        "enonce": r"Pour calculer $14 \times 3$, on peut calculer $10 \times 3$, puis $4 \times 3$, et ajouter.",
        "figure": "n1_enonce",
        "reponse": True,
        "explication": r"""1. **Couper** : $14$ groupes de $3$, c'est $10$ groupes de $3$ et encore $4$ groupes de $3$ (figure).
2. **Les deux morceaux** : $10 \times 3 = 30$ et $4 \times 3 = 12$.
3. **Ajouter** : $30 + 12 = 42$, donc $14 \times 3 = 42$.

::: resultat
Vrai : $14 \times 3 = 30 + 12 = 42$.
:::

::: attention Erreur fréquente
Calculer seulement $10 \times 3$ : il manque alors les $4$ groupes du reste.
:::""",
        "figure_corrige": "n1_corrige",
    },
    {
        "id": "n2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le morceau du reste",
        "partie": _P[2],
        "enonce": r"On coupe $13$ groupes de $5$ en $10$ groupes et le reste. Combien de points a le morceau du reste ?",
        "figure": "n2_enonce",
        "choix": [r"$15$", r"$3$", r"$50$", r"$8$"],
        "bonne": 0,
        "explication": r"""1. **Le reste** : après $10$ groupes, il reste $3$ groupes de $5$ (figure).
2. **Calculer** : $3 \times 5 = 15$.
3. **Vérifier** : $5$, $10$, $15$ : $3$ groupes de $5$ font $15$ points.

::: resultat
$15$ points.
:::

::: attention Erreur fréquente
Répondre $3$ : c'est le nombre de groupes ; le morceau du reste compte les points, $3 \times 5$.
:::""",
        "figure_corrige": "n2_corrige",
    },
    {
        "id": "n3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Calculer 12 × 3",
        "partie": _P[3],
        "enonce": r"Pour calculer $12 \times 3$ avec les deux morceaux, ranger les étapes dans l'ordre.",
        "figure": "n3_enonce",
        "etapes": [r"Couper $12$ en $10$ et $2.$",
                   r"Calculer les morceaux : $10 \times 3 = 30$ et $2 \times 3 = 6.$",
                   r"Ajouter les deux morceaux : $30 + 6 = 36.$",
                   r"Conclure : $12 \times 3 = 36.$"],
        "explication": r"""1. **Couper** : $12$ sachets, c'est $10$ sachets et $2$ sachets (figure).
2. **Les morceaux** : $10 \times 3 = 30$ et $2 \times 3 = 6$.
3. **Ajouter** : $30 + 6 = 36$.

::: resultat
Couper $12$ en $10$ et $2$, calculer les morceaux, les ajouter, conclure : $12 \times 3 = 36$.
:::

::: attention Erreur fréquente
Ajouter avant d'avoir calculé les morceaux : on calcule d'abord $10 \times 3$ et $2 \times 3$.
:::""",
        "figure_corrige": "n3_corrige",
    },
    {
        "id": "n4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Le calcul de Lou",
        "partie": _P[3],
        "enonce": r"Lou calcule $15 \times 3$ : $10 \times 3 = 30$, puis $30 + 5 = 35$. Elle a raison.",
        "figure": "n4_enonce",
        "reponse": False,
        "explication": r"""1. **Les deux morceaux** : $10$ groupes de $3$ et encore $5$ groupes de $3$ (figure).
2. **Le reste** : $5 \times 3 = 15$, pas $5$.
3. **Ajouter** : $30 + 15 = 45$, donc $15 \times 3 = 45$.

::: resultat
Faux : $15 \times 3 = 45$.
:::

::: attention Erreur fréquente
Ajouter le nombre de groupes ($5$) au lieu du morceau du reste ($5 \times 3 = 15$).
:::""",
        "figure_corrige": "n4_corrige",
    },
    {
        "id": "n5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Les boîtes de feutres",
        "partie": _P[2],
        "enonce": r"La classe a $13$ boîtes de $6$ feutres. Combien de feutres y a-t-il en tout ?",
        "figure": "n5_enonce",
        "nature": "nombre",
        "reponses": ["78"],
        "acceptees": ["78"],
        "refusees": ["60", "63", "19"],
        "unite": "feutres",
        "placeholder": "nombre",
        "explication": r"""1. **Couper** : $13$ boîtes, c'est $10$ boîtes et encore $3$ boîtes (figure).
2. **Les deux morceaux** : $10 \times 6 = 60$ et $3 \times 6 = 18$.
3. **Ajouter** : $60 + 18 = 78$, donc $13 \times 6 = 78$.

::: resultat
$78$ feutres.
:::

::: attention Erreur fréquente
Oublier le reste ($60$) ou ajouter $3$ au lieu de $3 \times 6$ ($63$) : le reste, ce sont $3$ boîtes de $6$.
:::""",
        "figure_corrige": "n5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Fois 10",
        "intro": "Multiplier par 10 avec le matériel et le tableau : chaque chiffre glisse d'un rang, un 0 vient aux unités.",
        "duree": 6,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("m1", "m2", "m3", "m4", "m5")],
    },
    {
        "titre": "10 groupes et le reste",
        "intro": "Couper un produit en 10 groupes et le reste, puis ajouter les deux morceaux.",
        "duree": 6,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("n1", "n2", "n3", "n4", "n5")],
    },
]}
