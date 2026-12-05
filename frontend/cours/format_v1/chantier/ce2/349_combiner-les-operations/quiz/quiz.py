# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Combiner les opérations » (CE2, notion 349).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (deux branches puis le total ; rangées de sièges ; kits identiques dessinés objet par
objet ; billet partagé entre achats et monnaie ; parts égales ; chaîne d'actions successives ; tableau des lots).
Vérifications : verif_quiz.py (chaque étape refaite, objets des dessins recomptés, monnaie et parts recalculées ;
pièges recalculés : additionner tous les nombres, oublier une sorte d'objets, partager une seule boîte, oublier un
achat, multiplier ce qui ne se répète pas, ajout « dans chaque » compté une seule fois).
Parties = sections I à V du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:5].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Des groupes différents à réunir",
    "Un kit, puis plusieurs kits",
    "Le prix, puis la monnaie",
    "Préparer un partage",
    "L’ordre des étapes",
]

_CHAPITRE = {
    "notion": 349,
    "titre": "Combiner les opérations",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : groupes et kits
    {
        "id": "m1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Deux sortes de groupes",
        "partie": _P[0],
        "enonce": r"Un fleuriste prépare $3$ bouquets de $7$ roses et $4$ bouquets de $5$ tulipes. Combien de fleurs utilise-t-il en tout ?",
        "choix": [r"$41$ fleurs", r"$19$ fleurs", r"$21$ fleurs", r"$84$ fleurs"],
        "bonne": 0,
        "explication": r"""1. **Les roses** : $3$ bouquets de $7$ roses : $3 \times 7 = 21$ roses (figure).
2. **Les tulipes** : $4$ bouquets de $5$ tulipes : $4 \times 5 = 20$ tulipes.
3. **En tout** : $21 + 20 = 41$ fleurs.

::: resultat
Le fleuriste utilise $41$ fleurs : $21 + 20 = 41$.
:::

::: attention Erreur fréquente
Additionner les quatre nombres : $3$ et $4$ comptent des bouquets, $7$ et $5$ des fleurs ; $3 + 7 + 4 + 5 = 19$ ne compte rien.
:::""",
        "figure_corrige": "m1_corrige",
    },
    {
        "id": "m2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Des rangées de sièges",
        "partie": _P[0],
        "enonce": r"Dans une salle, il y a $5$ rangées de $4$ sièges et $3$ rangées de $6$ sièges. Il y a $38$ sièges en tout.",
        "reponse": True,
        "explication": r"""1. **Le bloc de $5$ rangées** : $5$ rangées de $4$ sièges : $5 \times 4 = 20$ sièges (figure).
2. **Le bloc de $3$ rangées** : $3$ rangées de $6$ sièges : $3 \times 6 = 18$ sièges.
3. **En tout** : $20 + 18 = 38$ sièges.

::: resultat
Vrai : $20 + 18 = 38$ sièges.
:::

::: attention Erreur fréquente
Multiplier les rangées entre elles : chaque bloc a sa propre taille de rangée ; on calcule chaque bloc, puis on réunit.
:::""",
        "figure_corrige": "m2_corrige",
    },
    {
        "id": "m3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Un lot, puis plusieurs lots",
        "partie": _P[1],
        "enonce": r"Associer chaque préparation au nombre total d'objets.",
        "gauche": [r"$3$ colliers de $6$ perles rouges et $2$ bleues",
                   r"$6$ trousses de $4$ stylos et $1$ règle",
                   r"$7$ sachets de $3$ bonbons et $3$ sucettes",
                   r"$8$ assiettes de $2$ crêpes et $3$ fraises"],
        "droite": [r"$24$", r"$30$", r"$42$", r"$40$"],
        "explication": r"""1. **Compter un lot** : un collier a $6 + 2 = 8$ perles ; une trousse, $4 + 1 = 5$ objets ; un sachet, $3 + 3 = 6$ ; une assiette, $2 + 3 = 5$ (figure).
2. **Répéter le lot** : $3 \times 8 = 24$ ; $6 \times 5 = 30$ ; $7 \times 6 = 42$ ; $8 \times 5 = 40$.
3. **Contrôler** : pour les colliers, $3 \times 6 = 18$ rouges et $3 \times 2 = 6$ bleues, et $18 + 6 = 24$.

::: resultat
Colliers : $24$ ; trousses : $30$ ; sachets : $42$ ; assiettes : $40$.
:::

::: attention Erreur fréquente
Ne répéter qu'une sorte d'objets : $3 \times 6 = 18$ perles rouges, plus $2$ bleues seulement, oublie les perles bleues des autres colliers.
:::""",
        "figure_corrige": "m3_corrige",
    },
    {
        "id": "m4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Tout le kit se répète",
        "partie": _P[1],
        "enonce": r"Un kit de peinture contient $5$ feutres et $2$ pinceaux. Pour $6$ kits, Léo calcule $6 \times 5 = 30$, puis $30 + 2 = 32$ objets.",
        "reponse": False,
        "explication": r"""1. **Un kit** : $5 + 2 = 7$ objets ; les pinceaux sont dans chaque kit (figure).
2. **Six kits** : $6 \times 7 = 42$ objets.
3. **Vérifier autrement** : $6 \times 5 = 30$ feutres et $6 \times 2 = 12$ pinceaux, et $30 + 12 = 42$.

::: resultat
Faux : il faut $42$ objets, car $6 \times 7 = 42$.
:::

::: attention Erreur fréquente
Ajouter les pinceaux une seule fois : chaque kit en contient $2$, il y en a donc $12$ pour les six kits.
:::""",
        "figure_corrige": "m4_corrige",
    },
    {
        "id": "m5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Deux organisations",
        "partie": _P[1],
        "enonce": r"On remplit $3$ boîtes ; chacune contient $9$ biscuits au chocolat et $2$ biscuits à la vanille. Cocher les affirmations justes.",
        "choix": [r"Une boîte contient $9 + 2 = 11$ biscuits.",
                  r"Les $3$ boîtes contiennent $3 \times 11 = 33$ biscuits.",
                  r"On peut aussi calculer $3 \times 9 = 27$ et $3 \times 2 = 6$, puis $27 + 6 = 33$.",
                  r"Les $3$ boîtes contiennent $3 + 9 + 2 = 14$ biscuits.",
                  r"Les $3$ boîtes contiennent $27$ biscuits."],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Une boîte** : $9 + 2 = 11$ biscuits (figure).
2. **Trois boîtes** : $3 \times 11 = 33$ biscuits.
3. **L'autre organisation** : $3 \times 9 = 27$ au chocolat, $3 \times 2 = 6$ à la vanille, $27 + 6 = 33$ ; l'une vérifie l'autre.

::: resultat
Justes : une boîte contient $9 + 2 = 11$ biscuits ; les $3$ boîtes en contiennent $3 \times 11 = 33$ ; on peut aussi faire $27 + 6 = 33$.
:::

::: attention Erreur fréquente
Oublier une sorte : $27$ ne compte que les biscuits au chocolat ; ceux à la vanille manquent.
:::""",
        "figure_corrige": "m5_corrige",
    },
    # ================================================================ quiz 2 : monnaie, partages et ordre
    {
        "id": "n1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le prix, puis la monnaie",
        "partie": _P[2],
        "enonce": r"Tom achète $3$ classeurs à $6$ € chacun. Il paie avec un billet de $20$ €. On lui rend $2$ €.",
        "reponse": True,
        "explication": r"""1. **Le prix des classeurs** : $3 \times 6 = 18$ € (figure).
2. **La monnaie** : $20 - 18 = 2$ €.
3. **Vérifier** : $18 + 2 = 20$ ; le prix et la monnaie redonnent le billet.

::: resultat
Vrai : on lui rend $20 - 18 = 2$ €.
:::

::: attention Erreur fréquente
Retirer un seul prix du billet : $20 - 6$ oublie que Tom achète $3$ classeurs.
:::""",
        "figure_corrige": "n1_corrige",
    },
    {
        "id": "n2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Réunir, puis partager",
        "partie": _P[3],
        "enonce": r"On ouvre $5$ sachets de $8$ bonbons, puis on partage tous les bonbons entre $4$ enfants. Combien de bonbons chaque enfant reçoit-il ?",
        "choix": [r"$10$ bonbons", r"$2$ bonbons", r"$40$ bonbons", r"$17$ bonbons"],
        "bonne": 0,
        "explication": r"""1. **Réunir** : $5 \times 8 = 40$ bonbons à partager (figure).
2. **Partager** : $40 \div 4 = 10$ bonbons chacun.
3. **Vérifier** : $4 \times 10 = 40$ ; tous les bonbons sont distribués.

::: resultat
Chaque enfant reçoit $10$ bonbons : $40 \div 4 = 10$.
:::

::: attention Erreur fréquente
Partager un seul sachet : $8 \div 4 = 2$ ; on partage tous les bonbons, pas seulement ceux d'un sachet.
:::""",
        "figure_corrige": "n2_corrige",
    },
    {
        "id": "n3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Réunir, retirer, partager",
        "partie": _P[4],
        "enonce": r"Un club a $25$ balles. Il en reçoit $11$ ; puis $4$ balles abîmées sont mises de côté. On partage les autres entre $4$ équipes. Remettre dans l'ordre les étapes pour trouver la part d'une équipe.",
        "etapes": [r"Réunir : $25 + 11 = 36$ balles.",
                   r"Retirer les balles abîmées : $36 - 4 = 32$ balles à partager.",
                   r"Partager : $32 \div 4 = 8$ balles par équipe.",
                   r"Répondre : chaque équipe reçoit $8$ balles, et $4 \times 8 = 32$ le confirme."],
        "explication": r"""1. **Réunir et retirer** : $25 + 11 = 36$, puis $36 - 4 = 32$ balles (figure).
2. **Partager à la fin** : toute la quantité est connue : $32 \div 4 = 8$.
3. **Répondre et vérifier** : $8$ balles par équipe ; $4 \times 8 = 32$.

::: resultat
Réunir ($36$), retirer ($32$), partager ($32 \div 4 = 8$), puis répondre : $8$ balles par équipe.
:::

::: attention Erreur fréquente
Partager trop tôt : on ne fait les parts qu'à la fin, quand on connaît toutes les balles à partager.
:::""",
        "figure_corrige": "n3_corrige",
    },
    {
        "id": "n4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "« Dans chaque » ou « en tout » ?",
        "partie": _P[3],
        "enonce": r"On partage $24$ billes entre $4$ enfants, puis on ajoute $3$ billes dans chaque part. Chaque enfant a alors $9$ billes, et on a utilisé $27$ billes en tout.",
        "reponse": False,
        "explication": r"""1. **Le partage** : $24 \div 4 = 6$, puis $6 + 3 = 9$ billes par enfant (figure).
2. **Les billes ajoutées** : $3$ dans chaque part, pour $4$ parts : $4 \times 3 = 12$ billes.
3. **En tout** : $24 + 12 = 36$ billes ; contrôle : $4 \times 9 = 36$.

::: resultat
Faux : chaque enfant a bien $9$ billes, mais on a utilisé $36$ billes en tout.
:::

::: attention Erreur fréquente
Ajouter « dans chaque » une seule fois : $24 + 3$ oublie que chacune des $4$ parts reçoit $3$ billes.
:::""",
        "figure_corrige": "n4_corrige",
    },
    {
        "id": "n5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Trois résultats à nommer",
        "partie": _P[2],
        "enonce": r"Lou achète $4$ cahiers à $2$ € chacun et une trousse à $9$ €. Elle paie avec un billet de $50$ €. Combien d'euros lui rend-on ?",
        "nature": "nombre",
        "reponses": ["33"],
        "acceptees": ["33"],
        "refusees": ["42", "6"],
        "placeholder": "nombre",
        "unite": "€",
        "explication": r"""1. **Les cahiers** : $4 \times 2 = 8$ € (figure).
2. **Tous les achats** : $8 + 9 = 17$ € ; la trousse est achetée une seule fois.
3. **La monnaie** : $50 - 17 = 33$ € ; contrôle : $17 + 33 = 50$.

::: resultat
On lui rend $33$ € : $50 - 17 = 33$.
:::

::: attention Erreur fréquente
Oublier la trousse ($50 - 8 = 42$) ou multiplier son prix comme celui des cahiers : seul ce qui se répète se multiplie.
:::""",
        "figure_corrige": "n5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Groupes et kits",
        "intro": "Réunir des groupes de tailles différentes, compter un kit puis le répéter, et vérifier par une autre organisation.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("m1", "m2", "m3", "m4", "m5")],
    },
    {
        "titre": "Monnaie, partages et ordre",
        "intro": "Calculer un prix puis la monnaie, préparer un partage et enchaîner les étapes dans le bon ordre.",
        "duree": 8,
        "parties": _P[2:5],
        "questions": [_Q[i] for i in ("n1", "n2", "n3", "n4", "n5")],
    },
]}
