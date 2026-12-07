# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Lire et écrire jusqu’à 1 000 » (CE1, notion 370).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12). Format album du CE1 : énoncés courts, une image par question.
Figures : figures/figures.py (plaques, barres et petits cubes en perspective ; collections ; tableaux centaines,
dizaines, unités ; nombres découpés en mots ; suite de 1 en 1).
Vérifications : verif_quiz.py (pièces recomptées dans le code des figures ; valeurs recalculées rang par rang ;
écriture en lettres recalculée par un outil indépendant ; erreurs des élèves retrouvées).
Parties = sections 1 à 6 du cours (cours_*.txt) ; quiz _P[0:3] et _P[3:6].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Unités, dizaines, centaines",
    "Compter une collection",
    "Le tableau des nombres",
    "Le zéro garde la place",
    "Écrire en lettres",
    "Jusqu’à 1 000",
]

_CHAPITRE = {
    "notion": 370,
    "titre": "Lire et écrire jusqu’à 1 000",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : le matériel et le tableau
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Une plaque en barres",
        "partie": _P[0],
        "enonce": r"Combien de barres faut-il pour faire une plaque ?",
        "figure": "c1_enonce",
        "choix": [r"$10$ barres", r"$100$ barres", r"$5$ barres", r"$20$ barres"],
        "bonne": 0,
        "explication": r"""1. **Une barre** : $10$ petits cubes, c'est une dizaine (figure).
2. **Une plaque** : $100$ petits cubes, c'est une centaine.
3. **Compter** : $10$ barres de $10$ cubes font $100$ cubes, une plaque.

::: resultat
$10$ barres.
:::

::: attention Erreur fréquente
Répondre $100$ : $100$, c'est le nombre de petits cubes, pas de barres.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Barres et cubes",
        "partie": _P[1],
        "enonce": r"Voici des barres et des petits cubes. Il y a $9$ petits cubes en tout.",
        "figure": "c2_enonce",
        "reponse": False,
        "explication": r"""1. **Les barres** : $2$ barres, c'est $20$ (figure).
2. **Les cubes** : $7$ cubes, c'est $7$.
3. **Ajouter** : $20 + 7 = 27$.

::: resultat
Faux : il y a $27$ petits cubes.
:::

::: attention Erreur fréquente
Compter les pièces, $2$ et $7$ : une barre vaut $10$, pas $1$.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Quatre collections",
        "partie": _P[1],
        "enonce": r"Associer chaque collection à son nombre.",
        "figure": "c3_enonce",
        "gauche": ["La collection K", "La collection L", "La collection M", "La collection N"],
        "droite": ["$132$", "$213$", "$123$", "$231$"],
        "explication": r"""1. **Dans l'ordre** : les plaques, puis les barres, puis les cubes (figure).
2. **K et M** : $1$ plaque ; K a $3$ barres et $2$ cubes, $132$ ; M a $2$ barres et $3$ cubes, $123$.
3. **L et N** : $2$ plaques ; L a $1$ barre et $3$ cubes, $213$ ; N a $3$ barres et $1$ cube, $231$.

::: resultat
K : $132$ ; L : $213$ ; M : $123$ ; N : $231$.
:::

::: attention Erreur fréquente
Regarder seulement les chiffres $1$, $2$ et $3$ : tout dépend de la pièce que l'on compte.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "La valeur d'un chiffre",
        "partie": _P[2],
        "enonce": r"Dans $574$, le chiffre $7$ vaut $70$.",
        "figure": "c4_enonce",
        "reponse": True,
        "explication": r"""1. **Sa place** : le $7$ est dans la colonne des dizaines (figure).
2. **Sa valeur** : $7$ dizaines, c'est $70$.
3. **Vérifier** : $500 + 70 + 4 = 574$.

::: resultat
Vrai : le $7$ est le chiffre des dizaines, il vaut $70$.
:::

::: attention Erreur fréquente
Dire que le $7$ vaut $7$ : c'est sa place qui donne sa valeur.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Deux chiffres pareils",
        "partie": _P[2],
        "enonce": r"Voici le nombre $646$. Cocher les phrases justes.",
        "figure": "c5_enonce",
        "choix": [r"Le $6$ des centaines vaut $600$.", r"Le $4$ vaut $4$.", r"Les deux $6$ ont la même valeur.",
                  r"Le $6$ des unités vaut $6$.", r"$646 = 600 + 40 + 6$"],
        "bonnes": [0, 3, 4],
        "explication": r"""1. **Les places** : $6$ centaines, $4$ dizaines, $6$ unités (figure).
2. **Les valeurs** : le $6$ des centaines vaut $600$, le $4$ vaut $40$, le $6$ des unités vaut $6$.
3. **Ajouter** : $600 + 40 + 6 = 646$ ; les deux $6$ n'ont pas la même valeur.

::: resultat
Justes : le $6$ des centaines vaut $600$ ; le $6$ des unités vaut $6$ ; $646 = 600 + 40 + 6$.
:::

::: attention Erreur fréquente
Croire qu'un même chiffre a toujours la même valeur : $600$ et $6$, ce n'est pas pareil.
:::""",
        "figure_corrige": "c5_corrige",
    },
    # ================================================================ quiz 2 : le zéro, les mots, jusqu'à 1 000
    {
        "id": "d1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Pas de barre",
        "partie": _P[3],
        "enonce": r"Ce matériel représente le nombre $53$.",
        "figure": "d1_enonce",
        "reponse": False,
        "explication": r"""1. **Compter** : $5$ plaques, aucune barre, $3$ cubes (figure).
2. **Le zéro** : pas de dizaine : on écrit $0$ à sa place.
3. **Le nombre** : $5$ centaines, $0$ dizaine, $3$ unités : $503$.

::: resultat
Faux : c'est $503$.
:::

::: attention Erreur fréquente
Oublier le zéro : sans lui, le $5$ passe chez les dizaines.
:::""",
        "figure_corrige": "d1_corrige",
    },
    {
        "id": "d2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le s de vingt",
        "partie": _P[4],
        "enonce": r"Comment s'écrit $280$ en lettres ?",
        "figure": "d2_enonce",
        "choix": ["deux-cent-quatre-vingts", "deux-cents-quatre-vingts", "deux-cent-quatre-vingt", "deux-cent-huit"],
        "bonne": 0,
        "explication": r"""1. **Les centaines** : $2$ centaines, deux-cent ; un mot suit : pas de s (figure).
2. **La fin** : $80$, quatre-vingts ; rien ne suit : un s.
3. **Assembler** : avec des traits d'union, deux-cent-quatre-vingts.

::: resultat
deux-cent-quatre-vingts.
:::

::: attention Erreur fréquente
Mettre un s à cent alors qu'un mot le suit, ou l'oublier à quatre-vingts en fin de nombre.
:::""",
        "figure_corrige": "d2_corrige",
    },
    {
        "id": "d3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Écrire un nombre en lettres",
        "partie": _P[4],
        "enonce": r"On écrit $485$ en lettres. Ranger les étapes dans l'ordre.",
        "figure": "d3_enonce",
        "etapes": ["Couper le nombre en deux : les centaines, puis la fin.",
                   "Dire les centaines : quatre-cent.",
                   "Dire la fin du nombre : quatre-vingt-cinq.",
                   "Relier les mots par des traits d'union : quatre-cent-quatre-vingt-cinq."],
        "explication": r"""1. **Couper** : $485$, c'est $4$ centaines et $85$ (figure).
2. **Dire** : les centaines, quatre-cent, puis la fin, quatre-vingt-cinq.
3. **Relier** : quatre-cent-quatre-vingt-cinq ; cent est suivi d'un mot : pas de s.

::: resultat
Couper, dire les centaines, dire la fin, relier par des traits d'union.
:::

::: attention Erreur fréquente
Dire la fin avant les centaines : on lit toujours de gauche à droite.
:::""",
        "figure_corrige": "d3_corrige",
    },
    {
        "id": "d4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Passer la centaine",
        "partie": _P[5],
        "enonce": r"En comptant de $1$ en $1$, juste après $699$, on dit $700$.",
        "figure": "d4_enonce",
        "reponse": True,
        "explication": r"""1. **Ajouter un** : on cherche $699 + 1$ (figure).
2. **Les deux 9** : ils deviennent des $0$, et le $6$ avance d'un : il devient $7$.
3. **Le nombre** : $699 + 1 = 700$.

::: resultat
Vrai : après $699$ vient $700$.
:::

::: attention Erreur fréquente
Répondre $690$ ou $610$ : on avance d'un seul, et les deux $9$ deviennent des $0$.
:::""",
        "figure_corrige": "d4_corrige",
    },
    {
        "id": "d5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Vers 1 000",
        "partie": _P[5],
        "enonce": r"Hugo a $6$ plaques et $10$ barres. Combien de plaques lui manque-t-il pour avoir $1\,000$ cubes ?",
        "figure": "d5_enonce",
        "nature": "nombre",
        "reponses": ["3"],
        "acceptees": ["3"],
        "refusees": ["4", "300"],
        "unite": "plaques",
        "placeholder": "nombre",
        "explication": r"""1. **Les barres** : $10$ barres font $1$ plaque (figure).
2. **Hugo a donc** : $6 + 1 = 7$ plaques.
3. **Pour $1\,000$ cubes** : il faut $10$ plaques ; $10 - 7 = 3$.

::: resultat
$3$ plaques.
:::

::: attention Erreur fréquente
Oublier les barres et répondre $4$ : $10$ barres valent une plaque.
:::""",
        "figure_corrige": "d5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Plaques, barres et tableau",
        "intro": "Unités, dizaines, centaines ; compter une collection ; la place de chaque chiffre.",
        "duree": 6,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    {
        "titre": "Le zéro, les mots et 1 000",
        "intro": "Le zéro qui garde la place, l'écriture en lettres, le passage d'une centaine à l'autre jusqu'à 1 000.",
        "duree": 6,
        "parties": _P[3:6],
        "questions": [_Q[i] for i in ("d1", "d2", "d3", "d4", "d5")],
    },
]}
