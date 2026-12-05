# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Mesurer des contenances » (CE2, notion 359).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (transvasement d'une carafe dans un saladier, niveaux calculés à volume égal ; récipients
gradués à pas différents ; verres de deux tailles en barres ; barres d'échanges L, dL, cL ; tableau des contenances
rangées ; barre du bidon dont on remplit des tasses).
Vérifications : verif_quiz.py (chaque lecture de graduation refaite : pas, nombre d'intervalles, quantité ; volumes
du transvasement recalculés ; chaque échange et chaque calcul refaits en centilitres ; pièges recalculés : nombre de
verres comparé sans leur taille, intervalle compté pour 1 cL, quantité prise pour la contenance, unités non échangées).
Parties = sections I à IV du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:4].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Comparer des contenances",
    "Lire un récipient gradué",
    "Les unités",
    "Comparer et calculer",
]

_CHAPITRE = {
    "notion": 359,
    "titre": "Mesurer des contenances",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : comparer et lire
    {
        "id": "i1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Transvaser pour comparer",
        "partie": _P[0],
        "enonce": r"On remplit la carafe, puis on verse toute son eau dans le saladier vide. Quel récipient a la plus grande contenance ?",
        "figure": "i1_enonce",
        "choix": ["Le saladier", "La carafe", "Les deux ont la même contenance", "On ne peut pas savoir"],
        "bonne": 0,
        "explication": r"""1. **Observer** : toute l'eau de la carafe pleine tient dans le saladier, et le saladier n'est pas plein (figure).
2. **La règle** : le récipient qui n'est pas rempli peut contenir plus que l'autre.
3. **Conclure** : le saladier a la plus grande contenance, même s'il est moins haut que la carafe.

::: resultat
Le saladier.
:::

::: attention Erreur fréquente
Choisir la carafe parce qu'elle est plus haute : la hauteur seule ne donne pas la contenance.
:::""",
        "figure_corrige": "i1_corrige",
    },
    {
        "id": "i2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Lire un bac gradué",
        "partie": _P[1],
        "enonce": r"Ce bac est gradué en litres. Il contient $5$ L d'eau.",
        "figure": "i2_enonce",
        "reponse": True,
        "explication": r"""1. **Le pas des graduations** : de $4$ à $6$, il y a $2$ intervalles, donc chaque intervalle vaut $1$ L (figure).
2. **Lire le niveau** : la surface de l'eau est au trait juste au-dessus de $4$, soit $4 + 1 = 5$.
3. **Conclure** : le bac contient $5$ L d'eau.

::: resultat
Vrai : le bac contient $5$ L d'eau.
:::

::: attention Erreur fréquente
Lire le nombre écrit le plus proche, $4$ ou $6$, au lieu de compter les intervalles.
:::""",
        "figure_corrige": "i2_corrige",
    },
    {
        "id": "i3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Des graduations différentes",
        "partie": _P[1],
        "enonce": r"Les quatre récipients sont gradués en centilitres. Associer chacun à la quantité d'eau qu'il contient.",
        "figure": "i3_enonce",
        "gauche": ["Le récipient K", "Le récipient L", "Le récipient M", "Le récipient N"],
        "droite": [r"$15$ cL", r"$30$ cL", r"$60$ cL", r"$50$ cL"],
        "explication": r"""1. **Trouver le pas** : deux intervalles séparent deux nombres écrits ; K va de $5$ en $5$, L de $10$ en $10$, M de $20$ en $20$ et N de $50$ en $50$ (figure).
2. **Compter les intervalles** : l'eau de K, de L et de M monte jusqu'au troisième trait ; celle de N jusqu'au premier.
3. **Calculer** : K : $5 + 5 + 5 = 15$ ; L : $10 + 10 + 10 = 30$ ; M : $20 + 20 + 20 = 60$ ; N : $50$.

::: resultat
K : $15$ cL ; L : $30$ cL ; M : $60$ cL ; N : $50$ cL.
:::

::: attention Erreur fréquente
Croire qu'une même hauteur d'eau donne la même quantité : K, L et M n'ont pas les mêmes graduations.
:::""",
        "figure_corrige": "i3_corrige",
    },
    {
        "id": "i4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Des verres de tailles différentes",
        "partie": _P[0],
        "enonce": r"On remplit la casserole avec $6$ verres de $15$ cL, et la théière avec $4$ verres de $30$ cL. Alix dit : « La casserole a la plus grande contenance, car $6 > 4$. »",
        "reponse": False,
        "explication": r"""1. **Deux verres différents** : un verre de $30$ cL contient plus qu'un verre de $15$ cL ; compter les verres ne suffit pas (figure).
2. **Calculer** : casserole : $15 + 15 + 15 + 15 + 15 + 15 = 90$ ; théière : $30 + 30 + 30 + 30 = 120$.
3. **Comparer** : $90 < 120$ : la théière a la plus grande contenance.

::: resultat
Faux : la casserole contient $90$ cL et la théière $120$ cL.
:::

::: attention Erreur fréquente
Comparer des nombres de verres qui n'ont pas la même contenance : il faut le même verre, ou calculer.
:::""",
        "figure_corrige": "i4_corrige",
    },
    {
        "id": "i5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Quantité ou contenance",
        "partie": _P[1],
        "enonce": r"Plein jusqu'au dernier trait, ce récipient gradué contient $100$ cL. Cocher les affirmations justes.",
        "figure": "i5_enonce",
        "choix": [r"Il contient $70$ cL d'eau.",
                  r"Il faut encore $30$ cL d'eau pour le remplir.",
                  r"Sa contenance est de $70$ cL.",
                  r"Il contient $52$ cL d'eau.",
                  r"Il contient $7$ cL d'eau."],
        "bonnes": [0, 1],
        "explication": r"""1. **Le pas** : de $0$ à $50$, il y a $5$ intervalles ; chacun vaut $10$ cL (figure).
2. **Lire** : l'eau dépasse $50$ de $2$ intervalles : $50 + 10 + 10 = 70$ ; il manque $100 - 70 = 30$.
3. **Quantité ou contenance** : $70$ cL, c'est l'eau présente ; sa contenance, quand il est plein, est de $100$ cL.

::: resultat
Justes : il contient $70$ cL d'eau, et il faut encore $30$ cL pour le remplir.
:::

::: attention Erreur fréquente
Compter chaque intervalle pour $1$ cL ($52$ cL ou $7$ cL), ou confondre l'eau présente avec la contenance.
:::""",
        "figure_corrige": "i5_corrige",
    },
    # ================================================================ quiz 2 : unités, comparer, calculer
    {
        "id": "j1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Des litres en centilitres",
        "partie": _P[2],
        "enonce": r"$4$ L font $400$ cL.",
        "reponse": True,
        "explication": r"""1. **La relation** : $1\,\text{L}=100\,\text{cL}$ (figure).
2. **Quatre litres** : $100 + 100 + 100 + 100 = 400$.
3. **Conclure** : $4$ L font bien $400$ cL.

::: resultat
Vrai : $4\,\text{L}=400\,\text{cL}$.
:::

::: attention Erreur fréquente
Multiplier par $10$ au lieu de $100$ : $40$ cL, ce n'est que $4$ dL.
:::""",
        "figure_corrige": "j1_corrige",
    },
    {
        "id": "j2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Litres et centilitres réunis",
        "partie": _P[2],
        "enonce": r"Combien de centilitres font $3$ L et $40$ cL ?",
        "choix": [r"$340$ cL", r"$70$ cL", r"$43$ cL", r"$3\,040$ cL"],
        "bonne": 0,
        "explication": r"""1. **Échanger les litres** : $1\,\text{L}=100\,\text{cL}$, donc $3$ L font $300$ cL (figure).
2. **Ajouter les centilitres** : $300 + 40 = 340$.
3. **Vérifier** : $340$ cL, c'est $300$ cL et $40$ cL, soit $3$ L et $40$ cL.

::: resultat
$340$ cL.
:::

::: attention Erreur fréquente
Ajouter sans échanger ($3 + 40 = 43$), ou compter $10$ cL par litre ($30 + 40 = 70$).
:::""",
        "figure_corrige": "j2_corrige",
    },
    {
        "id": "j3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Ranger des contenances",
        "partie": _P[3],
        "enonce": r"Ranger ces récipients de la plus petite à la plus grande contenance.",
        "etapes": [r"Un bol de $27$ cL.",
                   r"Un gobelet de $4$ dL.",
                   r"Un vase de $9$ dL.",
                   r"Une brique de lait de $1$ L."],
        "explication": r"""1. **Une unité commune** : tout en centilitres : $4$ dL font $40$ cL, $9$ dL font $90$ cL et $1$ L fait $100$ cL (figure).
2. **Comparer** : $27 < 40 < 90 < 100$.
3. **Ranger** : le bol, le gobelet, le vase, puis la brique de lait.

::: resultat
De la plus petite à la plus grande : bol ($27$ cL), gobelet ($40$ cL), vase ($90$ cL), brique ($100$ cL).
:::

::: attention Erreur fréquente
Comparer $27$, $4$, $9$ et $1$ sans échanger : la brique de $1$ L n'est pas la plus petite.
:::""",
        "figure_corrige": "j3_corrige",
    },
    {
        "id": "j4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Décilitres et centilitres",
        "partie": _P[3],
        "enonce": r"Une gourde de $7$ dL contient moins qu'une cruche de $65$ cL, car $7 < 65$.",
        "reponse": False,
        "explication": r"""1. **Une unité commune** : $1\,\text{dL}=10\,\text{cL}$, donc $7$ dL font $70$ cL (figure).
2. **Comparer** : $70 > 65$.
3. **Conclure** : la gourde contient plus que la cruche.

::: resultat
Faux : $7$ dL font $70$ cL, plus que $65$ cL.
:::

::: attention Erreur fréquente
Comparer $7$ et $65$ sans échanger : les deux nombres ne sont pas dans la même unité.
:::""",
        "figure_corrige": "j4_corrige",
    },
    {
        "id": "j5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Ce qui reste dans le bidon",
        "partie": _P[3],
        "enonce": r"Un bidon contient $2$ L d'eau. On remplit $4$ tasses de $3$ dL. Combien de centilitres d'eau reste-t-il dans le bidon ?",
        "figure": "j5_enonce",
        "nature": "nombre",
        "reponses": ["80"],
        "acceptees": ["80"],
        "refusees": ["188", "320"],
        "placeholder": "nombre",
        "unite": "cL",
        "explication": r"""1. **Une unité commune** : $2$ L font $200$ cL ; une tasse de $3$ dL contient $30$ cL (figure).
2. **Calculer** : les tasses prennent $30 + 30 + 30 + 30 = 120$ ; il reste $200 - 120 = 80$.
3. **Vérifier** : $80 + 120 = 200$ : on retrouve l'eau du bidon plein.

::: resultat
Il reste $80$ cL d'eau dans le bidon.
:::

::: attention Erreur fréquente
Retirer $12$ sans échanger les décilitres ($188$), ou ajouter au lieu de retirer ($320$).
:::""",
        "figure_corrige": "j5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Comparer et lire",
        "intro": "Comparer des contenances en transvasant et lire un récipient gradué.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("i1", "i2", "i3", "i4", "i5")],
    },
    {
        "titre": "Unités et calculs",
        "intro": "Échanger L, dL et cL, comparer et calculer dans une même unité.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("j1", "j2", "j3", "j4", "j5")],
    },
]}
