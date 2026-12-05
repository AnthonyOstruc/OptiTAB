# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Comprendre les prix en euros » (CE2, notion 360).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (pièces et billets dessinés, valeurs relues ; tableaux des écritures en centimes ;
tableau euros | centimes pour le zéro ; prix rangés ; sauts du prix jusqu'à la somme payée pour rendre la monnaie).
Vérifications : verif_quiz.py (chaque somme de pièces refaite ; chaque prix réécrit en centimes ; chaque monnaie
recalculée en complétant ; pièges recalculés : euros multipliés par 10 ou 1 000, zéro oublié ou déplacé, valeurs
des pièces ajoutées sans échange, centimes du prix rendus, euro compté deux fois).
Parties = sections I à IV du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:4].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Euros et centimes",
    "Lire et écrire un prix",
    "Comparer et composer",
    "Rendre la monnaie",
]

_CHAPITRE = {
    "notion": 360,
    "titre": "Comprendre les prix en euros",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : euros, centimes et écriture d'un prix
    {
        "id": "k1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Des euros en centimes",
        "partie": _P[0],
        "enonce": r"Combien de centimes font $4$ € ?",
        "choix": [r"$400$ c", r"$40$ c", r"$4$ c", r"$4\,000$ c"],
        "bonne": 0,
        "explication": r"""1. **La relation** : $1\,\text{€}=100\,\text{c}$ (figure).
2. **Quatre euros** : $100 + 100 + 100 + 100 = 400$.
3. **Conclure** : $4$ € font $400$ c ; on multiplie le nombre d'euros par $100$.

::: resultat
$400$ c.
:::

::: attention Erreur fréquente
Multiplier par $10$ ($40$ c) ou par $1\,000$ ($4\,000$ c) : un euro vaut cent centimes.
:::""",
        "figure_corrige": "k1_corrige",
    },
    {
        "id": "k2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Des pièces qui font un euro",
        "partie": _P[0],
        "enonce": r"Ces quatre pièces valent ensemble $1$ €.",
        "figure": "k2_enonce",
        "reponse": True,
        "explication": r"""1. **Lire chaque pièce** : $50$ c, $20$ c, $20$ c et $10$ c (figure).
2. **Additionner** : $50 + 20 + 20 + 10 = 100$.
3. **Conclure** : $100$ c, c'est $1$ €.

::: resultat
Vrai : les pièces valent $100$ c, soit $1$ €.
:::

::: attention Erreur fréquente
Compter les pièces au lieu d'additionner leurs valeurs : ce n'est pas le nombre de pièces qui compte.
:::""",
        "figure_corrige": "k2_corrige",
    },
    {
        "id": "k3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Un prix écrit en centimes",
        "partie": _P[1],
        "enonce": r"Associer chaque prix à son écriture en centimes.",
        "gauche": [r"$1{,}09$ €", r"$1{,}90$ €", r"$9{,}01$ €", r"$9{,}10$ €"],
        "droite": [r"$109$ c", r"$190$ c", r"$901$ c", r"$910$ c"],
        "explication": r"""1. **Lire le prix** : avant la virgule les euros, après la virgule les centimes ; $1{,}09$ €, c'est $1$ € et $9$ c (figure).
2. **Échanger les euros** : $1$ € font $100$ c et $9$ € font $900$ c.
3. **Ajouter les centimes** : $100 + 9 = 109$ ; $100 + 90 = 190$ ; $900 + 1 = 901$ ; $900 + 10 = 910$.

::: resultat
$1{,}09$ € : $109$ c ; $1{,}90$ € : $190$ c ; $9{,}01$ € : $901$ c ; $9{,}10$ € : $910$ c.
:::

::: attention Erreur fréquente
Lire $09$ comme $90$ centimes : un zéro juste après la virgule indique moins de dix centimes.
:::""",
        "figure_corrige": "k3_corrige",
    },
    {
        "id": "k4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Deux chiffres de centimes",
        "partie": _P[1],
        "enonce": r"Hugo écrit « huit euros et trois centimes » ainsi : $8{,}30$ €.",
        "reponse": False,
        "explication": r"""1. **Deux chiffres de centimes** : trois centimes s'écrivent $03$ après la virgule (figure).
2. **Écrire le prix** : huit euros et trois centimes s'écrivent $8{,}03$ €.
3. **Comprendre l'erreur** : $8{,}30$ €, c'est huit euros et trente centimes.

::: resultat
Faux : huit euros et trois centimes s'écrivent $8{,}03$ €.
:::

::: attention Erreur fréquente
Oublier le zéro : sans lui, les trois centimes deviennent trente centimes.
:::""",
        "figure_corrige": "k4_corrige",
    },
    {
        "id": "k5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Compter l'argent du porte-monnaie",
        "partie": _P[1],
        "enonce": r"Voici un billet et quatre pièces. Cocher les affirmations justes.",
        "figure": "k5_enonce",
        "choix": [r"Il y a $772$ c.",
                  r"Il y a $7{,}72$ €.",
                  r"Il y a « sept euros soixante-douze ».",
                  r"Il y a $7{,}27$ €.",
                  r"Il y a $79$ c."],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Lire chaque valeur** : le billet de $5$ € et la pièce de $2$ € font $500$ c et $200$ c ; puis $50$ c, $20$ c et $2$ c (figure).
2. **Additionner en centimes** : $500 + 200 + 50 + 20 + 2 = 772$.
3. **Écrire et lire** : $772$ c, c'est $7$ € et $72$ c, soit $7{,}72$ €, qui se lit « sept euros soixante-douze ».

::: resultat
Justes : il y a $772$ c, soit $7{,}72$ €, qui se lit « sept euros soixante-douze ».
:::

::: attention Erreur fréquente
Ajouter $5 + 2 + 50 + 20 + 2 = 79$ sans échanger les euros, ou inverser les chiffres des centimes ($7{,}27$ €).
:::""",
        "figure_corrige": "k5_corrige",
    },
    # ================================================================ quiz 2 : comparer, composer, rendre la monnaie
    {
        "id": "l1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Comparer deux prix",
        "partie": _P[2],
        "enonce": r"$6{,}04$ € est un prix plus petit que $6{,}40$ €.",
        "reponse": True,
        "explication": r"""1. **Écrire en centimes** : $6{,}04$ € font $604$ c et $6{,}40$ € font $640$ c (figure).
2. **Comparer** : $604 < 640$.
3. **Conclure** : les euros sont les mêmes ; $4$ centimes, c'est moins que $40$ centimes.

::: resultat
Vrai : $6{,}04$ € est moins cher que $6{,}40$ €.
:::

::: attention Erreur fréquente
Croire que les deux prix sont égaux parce qu'ils ont les mêmes chiffres : la place du zéro change tout.
:::""",
        "figure_corrige": "l1_corrige",
    },
    {
        "id": "l2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Former une somme exacte",
        "partie": _P[2],
        "enonce": r"Quelles pièces forment exactement $2{,}35$ € ?",
        "choix": [r"Une pièce de $2$ €, une de $20$ c, une de $10$ c et une de $5$ c",
                  r"Une pièce de $2$ €, une de $20$ c et une de $5$ c",
                  r"Deux pièces de $1$ €, une de $20$ c et une de $10$ c",
                  r"Trois pièces de $1$ €, une de $20$ c, une de $10$ c et une de $5$ c"],
        "bonne": 0,
        "explication": r"""1. **Écrire en centimes** : $2{,}35$ € font $235$ c (figure).
2. **Additionner chaque groupe** : $200 + 20 + 10 + 5 = 235$ ; les autres groupes font $225$ c, $230$ c et $335$ c.
3. **Choisir** : seules la pièce de $2$ €, celle de $20$ c, celle de $10$ c et celle de $5$ c donnent $235$ c.

::: resultat
Une pièce de $2$ €, une de $20$ c, une de $10$ c et une de $5$ c.
:::

::: attention Erreur fréquente
Oublier une pièce ou dépasser la somme : on vérifie en additionnant la valeur de chaque pièce.
:::""",
        "figure_corrige": "l2_corrige",
    },
    {
        "id": "l3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Ranger des prix",
        "partie": _P[2],
        "enonce": r"Ranger ces articles du moins cher au plus cher.",
        "etapes": [r"Une règle à $3{,}06$ €.",
                   r"Un feutre à $3{,}15$ €.",
                   r"Un tube de colle à $3{,}51$ €.",
                   r"Un cahier à $3{,}60$ €."],
        "explication": r"""1. **Écrire en centimes** : $306$ c, $315$ c, $351$ c et $360$ c (figure).
2. **Comparer** : $306 < 315 < 351 < 360$.
3. **Ranger** : la règle, le feutre, la colle, puis le cahier.

::: resultat
Du moins cher au plus cher : règle ($3{,}06$ €), feutre ($3{,}15$ €), colle ($3{,}51$ €), cahier ($3{,}60$ €).
:::

::: attention Erreur fréquente
Confondre $3{,}06$ € et $3{,}60$ € : le zéro juste après la virgule donne le prix le plus petit.
:::""",
        "figure_corrige": "l3_corrige",
    },
    {
        "id": "l4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "La monnaie sur 2 euros",
        "partie": _P[3],
        "enonce": r"Un jus de fruits coûte $1{,}80$ €. On paie avec une pièce de $2$ €. Le marchand rend $80$ c.",
        "reponse": False,
        "explication": r"""1. **Compléter** : de $1{,}80$ € à $2$ €, il manque $20$ c (figure).
2. **La monnaie** : c'est ce qui manque du prix jusqu'à la somme payée, soit $20$ c.
3. **Vérifier** : $180 + 20 = 200$, soit $2$ €.

::: resultat
Faux : le marchand rend $20$ c.
:::

::: attention Erreur fréquente
Rendre les centimes du prix ($80$ c) : la monnaie est ce qui manque pour aller jusqu'à $2$ €.
:::""",
        "figure_corrige": "l4_corrige",
    },
    {
        "id": "l5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Rendre la monnaie sur 10 euros",
        "partie": _P[3],
        "enonce": r"Une boîte de crayons coûte $3{,}35$ €. On paie avec un billet de $10$ €. Combien de centimes le marchand rend-il ?",
        "figure": "l5_enonce",
        "nature": "nombre",
        "reponses": ["665"],
        "acceptees": ["665"],
        "refusees": ["765", "1335"],
        "placeholder": "nombre",
        "unite": "c",
        "explication": r"""1. **Compléter jusqu'à l'euro suivant** : de $3{,}35$ € à $4$ €, il manque $65$ c (figure).
2. **Compléter jusqu'à $10$ €** : de $4$ € à $10$ €, il manque $6$ € ; on rend $6$ € et $65$ c, soit $665$ c.
3. **Vérifier** : $335 + 665 = 1\,000$ : on retrouve les $10$ € payés.

::: resultat
Le marchand rend $665$ c, soit $6{,}65$ €.
:::

::: attention Erreur fréquente
Faire $10 - 3 = 7$ puis ajouter $65$ c ($765$ c) : l'euro qui va de $3$ € à $4$ € est alors compté en trop ; ou ajouter le prix ($1\,335$ c).
:::""",
        "figure_corrige": "l5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Euros, centimes et écriture",
        "intro": "Échanger euros et centimes, compter des pièces, lire et écrire un prix.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("k1", "k2", "k3", "k4", "k5")],
    },
    {
        "titre": "Comparer et rendre la monnaie",
        "intro": "Comparer des prix, former une somme exacte et rendre la monnaie en complétant.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("l1", "l2", "l3", "l4", "l5")],
    },
]}
