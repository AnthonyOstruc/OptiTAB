# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Lire et écrire jusqu'à 10 000 » (CE2, notion 333).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (matériel de numération : gros cubes, plaques, barres, petits cubes ; tableaux de
numération ; nombres coupés en deux morceaux pour la lecture ; suite de cent en cent).
Vérifications : verif_quiz.py (matériel recompté dans les schémas, valeurs des chiffres recalculées, décompositions,
écritures en lettres produites par un programme, suites recalculées).
Parties = sections I à V du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:5].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Des groupes de mille, de cent et de dix",
    "La place du chiffre donne sa valeur",
    "Le zéro garde un rang vide",
    "Écrire les nombres en lettres",
    "Continuer la suite et atteindre dix-mille",
]

_CHAPITRE = {
    "notion": 333,
    "titre": "Lire et écrire jusqu’à 10 000",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : groupes et valeur des chiffres
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Compter le matériel",
        "partie": _P[0],
        "enonce": r"Un gros cube vaut $1\,000$, une plaque $100$, une barre $10$ et un petit cube $1$. Quel nombre ce matériel représente-t-il ?",
        "figure": "a1_enonce",
        "choix": [r"$2\,436$", r"$6\,342$", r"$2\,346$", r"$15$"],
        "bonne": 0,
        "explication": r"""1. **Compter chaque sorte** : $2$ gros cubes, $4$ plaques, $3$ barres et $6$ petits cubes (figure).
2. **Un chiffre par rang** : $2$ milliers, $4$ centaines, $3$ dizaines et $6$ unités.
3. **Écrire le nombre** : $2\,000 + 400 + 30 + 6 = 2\,436$.

::: resultat
Ce matériel représente $2\,436$.
:::

::: attention Erreur fréquente
Compter les pièces comme des objets : $2 + 4 + 3 + 6 = 15$ pièces, mais une plaque vaut $100$, pas $1$.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "La valeur d'un chiffre",
        "partie": _P[1],
        "enonce": r"Dans le nombre $7\,385$, le chiffre $3$ vaut $300$.",
        "reponse": True,
        "explication": r"""1. **Placer les chiffres** : $7$ milliers, $3$ centaines, $8$ dizaines et $5$ unités (figure).
2. **Le rang du $3$** : il est au rang des centaines.
3. **Sa valeur** : $3$ centaines, c'est $300$.

::: resultat
Vrai : dans $7\,385$, le chiffre $3$ vaut $300$.
:::

::: attention Erreur fréquente
Dire que le $3$ vaut $3$ : un chiffre vaut plus ou moins selon son rang ; ici, il compte des centaines.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Décomposer",
        "partie": _P[1],
        "enonce": r"Ces quatre nombres ont les mêmes chiffres. Associer chaque nombre à sa décomposition.",
        "gauche": [r"$6\,213$", r"$2\,163$", r"$1\,632$", r"$3\,621$"],
        "droite": [r"$6\,000 + 200 + 10 + 3$", r"$2\,000 + 100 + 60 + 3$", r"$1\,000 + 600 + 30 + 2$", r"$3\,000 + 600 + 20 + 1$"],
        "explication": r"""1. **Le premier chiffre** : il donne les milliers : $6\,213$ commence par $6\,000$, $2\,163$ par $2\,000$ (figure).
2. **Les rangs suivants** : centaines, dizaines puis unités : $1\,632 = 1\,000 + 600 + 30 + 2$.
3. **Vérifier** : $3\,000 + 600 + 20 + 1 = 3\,621$ ; chaque somme redonne son nombre.

::: resultat
$6\,213$ : $6\,000 + 200 + 10 + 3$ ; $2\,163$ : $2\,000 + 100 + 60 + 3$ ; $1\,632$ : $1\,000 + 600 + 30 + 2$ ; $3\,621$ : $3\,000 + 600 + 20 + 1$.
:::

::: attention Erreur fréquente
Regarder seulement les chiffres : les quatre nombres ont les mêmes chiffres ; c'est leur rang qui change leur valeur.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Un groupe n'est pas un objet",
        "partie": _P[0],
        "enonce": r"Ce dessin montre $9$ pièces de matériel, donc il représente $9$ objets.",
        "figure": "a4_enonce",
        "reponse": False,
        "explication": r"""1. **Compter chaque sorte** : $1$ gros cube, $3$ plaques et $5$ petits cubes ; aucune barre (figure).
2. **La valeur des pièces** : $1\,000 + 300 + 5$.
3. **Calculer** : $1\,000 + 300 + 5 = 1\,305$ objets.

::: resultat
Faux : ce dessin représente $1\,305$ objets.
:::

::: attention Erreur fréquente
Compter chaque pièce pour $1$ : un gros cube vaut $1\,000$ objets et une plaque $100$.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le nombre 4 708",
        "partie": _P[1],
        "enonce": r"On étudie le nombre $4\,708$. Cocher les affirmations justes.",
        "choix": [r"Le chiffre des centaines est $7$.",
                  r"Le chiffre $4$ vaut $4\,000$.",
                  r"Le chiffre des dizaines est $8$.",
                  r"$4\,708 = 4\,000 + 700 + 8$",
                  r"Le chiffre $8$ vaut $80$."],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Placer les chiffres** : $4$ milliers, $7$ centaines, $0$ dizaine et $8$ unités (figure).
2. **Les valeurs** : le $4$ vaut $4\,000$, le $7$ vaut $700$ et le $8$ vaut $8$ ; le chiffre des dizaines est $0$.
3. **Décomposer** : $4\,000 + 700 + 8 = 4\,708$.

::: resultat
Justes : le chiffre des centaines est $7$ ; le chiffre $4$ vaut $4\,000$ ; $4\,708 = 4\,000 + 700 + 8$.
:::

::: attention Erreur fréquente
Oublier le zéro des dizaines : le $8$ est au rang des unités, il vaut $8$ et non $80$.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : zéros, lettres et suites
    {
        "id": "b1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Des mots aux chiffres",
        "partie": _P[2],
        "enonce": r"« trois-mille-quarante » s'écrit $3\,040$.",
        "reponse": True,
        "explication": r"""1. **Les milliers** : « trois-mille » : $3$ milliers (figure).
2. **Les rangs vides** : il n'y a pas de centaine : on écrit $0$ ; « quarante », c'est $4$ dizaines et $0$ unité.
3. **Écrire** : $3$, $0$, $4$, $0$ : $3\,040$.

::: resultat
Vrai : « trois-mille-quarante » s'écrit $3\,040$.
:::

::: attention Erreur fréquente
Oublier le zéro des centaines et écrire $340$ : sans lui, le $3$ ne compte plus des milliers.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Écrire en lettres",
        "partie": _P[3],
        "enonce": r"Comment s'écrit le nombre $2\,300$ en lettres ?",
        "choix": [r"deux-mille-trois-cents", r"deux-mille-trois-cent", r"deux-milles-trois-cents", r"deux-mille-trente"],
        "bonne": 0,
        "explication": r"""1. **Lire en deux morceaux** : les milliers, $2$, puis les trois derniers chiffres, $300$ (figure).
2. **Chaque morceau** : $2$ milliers : « deux-mille » ; $300$ : « trois-cents ».
3. **Les accords** : mille ne prend jamais de s ; cent prend un s car il est multiplié et finit le nombre.

::: resultat
$2\,300$ s'écrit deux-mille-trois-cents.
:::

::: attention Erreur fréquente
Mettre un s à mille : mille ne prend jamais de s, même pour deux-mille.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "De cent en cent",
        "partie": _P[4],
        "enonce": r"On compte de cent en cent. Remettre ces nombres dans l'ordre de la suite, du plus petit au plus grand.",
        "etapes": [r"$4\,700$", r"$4\,800$", r"$4\,900$", r"$5\,000$", r"$5\,100$"],
        "explication": r"""1. **Ajouter cent** : à chaque pas, le chiffre des centaines augmente de $1$ : $4\,700$, $4\,800$, $4\,900$ (figure).
2. **L'échange** : $4\,900 + 100 = 5\,000$ : dix centaines forment un millier.
3. **Continuer** : $5\,000 + 100 = 5\,100$.

::: resultat
$4\,700$ ; $4\,800$ ; $4\,900$ ; $5\,000$ ; $5\,100$.
:::

::: attention Erreur fréquente
Oublier l'échange après $4\,900$ : dix centaines ne restent pas au rang des centaines, elles forment un millier ; on passe à $5\,000$.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "La place du zéro",
        "partie": _P[2],
        "enonce": r"« huit-mille-six » s'écrit $8\,600$.",
        "reponse": False,
        "explication": r"""1. **Les milliers** : « huit-mille » : $8$ milliers (figure).
2. **Les autres rangs** : « six » donne $6$ unités ; il n'y a ni centaine ni dizaine : deux zéros.
3. **Écrire** : $8$, $0$, $0$, $6$ : $8\,006$ ; $8\,600$ se lit huit-mille-six-cents.

::: resultat
Faux : « huit-mille-six » s'écrit $8\,006$.
:::

::: attention Erreur fréquente
Écrire le $6$ juste après le $8$ : chaque chiffre doit être à son rang ; les zéros gardent les rangs vides.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "De dix en dix",
        "partie": _P[4],
        "enonce": r"On compte de dix en dix : $3\,970$ ; $3\,980$ ; $3\,990$ ; … Quel nombre vient ensuite ?",
        "nature": "nombre",
        "reponses": ["4000"],
        "acceptees": ["4000", "4 000"],
        "refusees": ["3991", "39100", "4010"],
        "placeholder": "nombre",
        "explication": r"""1. **Ajouter dix** : $3\,990 + 10$ : on ajoute $1$ au chiffre des dizaines (figure).
2. **Premier échange** : $9$ dizaines et $1$ dizaine font $10$ dizaines, soit $1$ centaine ; les centaines passent à $10$.
3. **Second échange** : $10$ centaines font $1$ millier : $3\,990 + 10 = 4\,000$.

::: resultat
Après $3\,990$ vient $4\,000$.
:::

::: attention Erreur fréquente
Ajouter $1$ au lieu de $10$ : on trouverait $3\,991$ ; ici, on compte de dix en dix.
:::""",
        "figure_corrige": "b5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Groupes et valeur des chiffres",
        "intro": "Compter le matériel de numération, donner la valeur d'un chiffre selon son rang, décomposer un nombre.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Zéros, lettres et suites",
        "intro": "Garder un zéro pour un rang vide, écrire en lettres, continuer une suite jusqu'à dix-mille.",
        "duree": 8,
        "parties": _P[2:5],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
]}
