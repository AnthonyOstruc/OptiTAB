# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Égalités, régularités et programmes » (CM2, notion 311).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (barres de même longueur, parts égales, tableau des nombres manquants, suites en
cases, programmes en chaîne, robot sur quadrillage, motif en L).
Vérifications : verif_quiz.py (égalités recalculées et nombres manquants cherchés, symboles, suites prolongées et
rangs, programmes exécutés et remontés, robot simulé case par case, motif recompté, données absentes des sources).
Parties = sections I à VI du cours (cours_*.txt) ; quiz _P[0:3] et _P[3:6].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Le signe égal",
    "Des symboles",
    "Les suites",
    "Aller loin sans tout écrire",
    "Programmes de calcul",
    "Programmes de déplacement",
]

_CHAPITRE = {
    "notion": 311,
    "titre": "Égalités, régularités et programmes",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : égalités, symboles, suites
    {
        "id": "u1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le nombre manquant",
        "partie": _P[0],
        "enonce": r"Quel nombre faut-il écrire dans la case pour que l'égalité soit juste : $27 + 19 = \square + 15$ ?",
        "choix": [r"$31$", r"$46$", r"$61$", r"$34$"],
        "bonne": 0,
        "explication": r"""1. **Le côté connu** : $27 + 19 = 46$ ; le signe égal dit que l'autre côté vaut aussi $46$ (figure).
2. **Chercher le nombre** : quel nombre, avec $15$, fait $46$ ? $46 - 15 = 31$.
3. **Vérifier** : $31 + 15 = 46$, comme $27 + 19$.

::: resultat
Il faut écrire $31$ : $27 + 19 = 31 + 15$.
:::

::: attention Erreur fréquente
Écrire $46$, le résultat de $27 + 19$ : le signe égal n'annonce pas un résultat, il relie deux écritures d'une même valeur.
:::""",
        "figure_corrige": "u1_corrige",
    },
    {
        "id": "u2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Un même symbole",
        "partie": _P[1],
        "enonce": r"On sait que $\triangle + \triangle + \triangle = 24$. Alors $\triangle + 5 = 13$.",
        "reponse": True,
        "explication": r"""1. **Trois parts égales** : les trois $\triangle$ ont la même valeur et font $24$ ensemble (figure).
2. **Une part** : $24 \div 3 = 8$, donc $\triangle = 8$.
3. **Remplacer** : $8 + 5 = 13$.

::: resultat
Vrai : $\triangle$ vaut $8$, et $8 + 5 = 13$.
:::

::: attention Erreur fréquente
Donner à $\triangle$ une autre valeur dans $\triangle + 5 = 13$ : un même symbole garde la même valeur.
:::""",
        "figure_corrige": "u2_corrige",
    },
    {
        "id": "u3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Remplacer pour vérifier",
        "partie": _P[0],
        "enonce": r"Dans chaque égalité, la case cache un nombre. Associer chaque égalité au nombre caché.",
        "gauche": [r"$\square - 15 = 28$", r"$6 \times \square = 42$", r"$(3 \times \square) + 4 = 31$", r"$29 + 14 = \square + 30$"],
        "droite": [r"$43$", r"$7$", r"$9$", r"$13$"],
        "explication": r"""1. **Une opération** : on fait le contraire : $28 + 15 = 43$ et $42 \div 6 = 7$ (figure).
2. **Deux opérations** : on les défait dans l'ordre inverse : $31 - 4 = 27$, puis $27 \div 3 = 9$.
3. **Deux côtés** : $29 + 14 = 43$, puis $43 - 30 = 13$ ; on remplace chaque case pour vérifier.

::: resultat
Dans $\square - 15 = 28$, la case vaut $43$ ; dans $6 \times \square = 42$, elle vaut $7$ ; dans $(3 \times \square) + 4 = 31$, elle vaut $9$ ; dans $29 + 14 = \square + 30$, elle vaut $13$.
:::

::: attention Erreur fréquente
Pour $(3 \times \square) + 4 = 31$, diviser d'abord par $3$ : il faut d'abord défaire l'ajout de $4$.
:::""",
        "figure_corrige": "u3_corrige",
    },
    {
        "id": "u4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Un début ne suffit pas",
        "partie": _P[2],
        "enonce": r"Une suite commence par $3$ ; $6$. Sans connaître la règle, on peut affirmer que le terme suivant est $9$.",
        "reponse": False,
        "explication": r"""1. **Une première règle** : « ajouter $3$ » donne $3$ ; $6$ ; $9$ (figure).
2. **Une autre règle** : « doubler » donne $3$ ; $6$ ; $12$, car $6 \times 2 = 12$.
3. **Conclure** : deux règles collent au même début et donnent des suites différentes.

::: resultat
Faux : le terme suivant peut être $9$ ou $12$ ; il faut connaître la règle.
:::

::: attention Erreur fréquente
Choisir la première règle qui vient : un début de deux termes ne suffit pas à trouver la règle.
:::""",
        "figure_corrige": "u4_corrige",
    },
    {
        "id": "u5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Trouver et utiliser une règle",
        "partie": _P[2],
        "enonce": r"Une suite commence par $7$ ; $11$ ; $15$ ; $19$ et on continue avec la même règle. Quelles affirmations sont justes ?",
        "choix": [
            r"Les écarts entre deux termes voisins valent tous $4$.",
            r"Le terme qui suit $19$ est $23$.",
            r"Le sixième terme est $28$.",
            r"Tous les termes de la suite sont impairs.",
            r"$30$ est un terme de la suite.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **La règle** : $11 - 7 = 4$, $15 - 11 = 4$, $19 - 15 = 4$ : on ajoute $4$ (figure).
2. **Continuer** : $19 + 4 = 23$, puis $23 + 4 = 27$ : le sixième terme est $27$.
3. **Pair ou impair** : on part de $7$, impair, et on ajoute des $4$ : les termes restent impairs ; après $27$ vient $31$, donc $30$ n'y est pas.

::: resultat
Justes : les écarts valent tous $4$ ; le terme qui suit $19$ est $23$ ; tous les termes sont impairs.
:::

::: attention Erreur fréquente
Compter mal les rangs : $23$ est le cinquième terme, et le sixième est $27$, pas $28$.
:::""",
        "figure_corrige": "u5_corrige",
    },
    # ================================================================ quiz 2 : rangs lointains, programmes
    {
        "id": "v1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Compter les ajouts",
        "partie": _P[3],
        "enonce": r"Une suite commence à $4$ et on ajoute $6$ à chaque fois. Le terme de rang $10$ est $58$.",
        "reponse": True,
        "explication": r"""1. **Les ajouts** : du rang $1$ au rang $10$, il y a $10 - 1 = 9$ ajouts (figure).
2. **Leur total** : $9 \times 6 = 54$.
3. **Le terme** : $4 + 54 = 58$.

::: resultat
Vrai : le terme de rang $10$ est $58$.
:::

::: attention Erreur fréquente
Compter $10$ ajouts au lieu de $9$ : on trouverait $64$ ; le premier terme est déjà là, sans ajout.
:::""",
        "figure_corrige": "v1_corrige",
    },
    {
        "id": "v2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Exécuter un programme",
        "partie": _P[4],
        "enonce": r"Programme : « multiplier par $3$, puis ajouter $7$ ». Quel nombre obtient-on en partant de $8$ ?",
        "choix": [r"$31$", r"$45$", r"$24$", r"$18$"],
        "bonne": 0,
        "explication": r"""1. **Première instruction** : $8 \times 3 = 24$ (figure).
2. **Seconde instruction** : elle part du résultat précédent : $24 + 7 = 31$.
3. **L'ordre** : on suit les instructions dans l'ordre écrit.

::: resultat
On obtient $31$.
:::

::: attention Erreur fréquente
Changer l'ordre : $8 + 7 = 15$ puis $15 \times 3 = 45$ ; l'ordre des instructions compte.
:::""",
        "figure_corrige": "v2_corrige",
    },
    {
        "id": "v3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Remonter un programme",
        "partie": _P[4],
        "enonce": r"Programme : « ajouter $5$, puis multiplier par $3$ ». On a obtenu $42$. Remettre dans l'ordre les étapes pour retrouver le nombre de départ.",
        "etapes": [
            r"Repérer la dernière instruction : multiplier par $3.$",
            r"La défaire avec son contraire : $42 \div 3 = 14.$",
            r"Défaire l'instruction d'avant : $14 - 5 = 9.$",
            r"Vérifier en avançant : $9 + 5 = 14$, puis $14 \times 3 = 42.$",
            r"Conclure : le nombre de départ était $9$, la vérification le confirme.",
        ],
        "explication": r"""1. **Partir de la fin** : la dernière instruction faite est « multiplier par $3$ » : on la défait en premier (figure).
2. **Les contraires, en ordre inverse** : $42 \div 3 = 14$, puis $14 - 5 = 9$.
3. **Vérifier puis conclure** : $9 + 5 = 14$ et $14 \times 3 = 42$ : le départ était bien $9$.

::: resultat
Repérer la dernière instruction, la défaire, défaire la précédente, vérifier, conclure.
:::

::: attention Erreur fréquente
Défaire dans l'ordre écrit : $42 - 5 = 37$, qui ne se divise pas par $3$ ; on défait d'abord la dernière instruction.
:::""",
        "figure_corrige": "v3_corrige",
    },
    {
        "id": "v4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Reculer sans tourner",
        "partie": _P[5],
        "enonce": r"Le robot est en C2 et regarde vers le haut. Il exécute : quart de tour à droite ; avancer de $2$ ; reculer de $1$. Il arrive en D2 et regarde vers la gauche.",
        "figure": "v4_enonce",
        "reponse": False,
        "explication": r"""1. **Tourner** : un quart de tour à droite se fait sur place : le robot reste en C2 et regarde vers la droite (figure).
2. **Avancer de $2$** : il suit son regard : D2, puis E2.
3. **Reculer de $1$** : il va en sens contraire de son regard, sans tourner : il arrive en D2 et regarde toujours vers la droite.

::: resultat
Faux : le robot arrive bien en D2, mais il regarde vers la droite.
:::

::: attention Erreur fréquente
Croire que reculer fait faire demi-tour : en reculant, le robot change de case mais garde son regard.
:::""",
        "figure_corrige": "v4_corrige",
    },
    {
        "id": "v5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Trouver l'étape",
        "partie": _P[3],
        "enonce": r"Ce motif en L a un coin et deux branches ; à chaque étape, chaque branche gagne un carreau. À quelle étape le motif compte-t-il $41$ carreaux ?",
        "figure": "v5_enonce",
        "nature": "nombre",
        "reponses": ["20"],
        "acceptees": ["20"],
        "refusees": ["40", "21"],
        "placeholder": "numéro de l'étape",
        "explication": r"""1. **La règle** : à l'étape $n$, le motif a un coin et deux branches de $n$ carreaux : $2 \times n + 1$ carreaux (figure).
2. **Enlever le coin** : $41 - 1 = 40$ carreaux pour les deux branches.
3. **Une branche** : $40 \div 2 = 20$ ; on vérifie : $2 \times 20 + 1 = 41$.

::: resultat
Le motif compte $41$ carreaux à l'étape $20$.
:::

::: attention Erreur fréquente
Répondre $40$ en oubliant de partager entre les deux branches, ou diviser $41$ par $2$ sans enlever le coin.
:::""",
        "figure_corrige": "v5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Égalités, symboles et suites",
        "intro": "Comprendre le signe égal, trouver un nombre manquant, utiliser des symboles et poursuivre une suite.",
        "duree": 7,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("u1", "u2", "u3", "u4", "u5")],
    },
    {
        "titre": "Rangs lointains et programmes",
        "intro": "Atteindre un rang lointain, exécuter et remonter un programme de calcul, suivre un programme de déplacement.",
        "duree": 7,
        "parties": _P[3:6],
        "questions": [_Q[i] for i in ("v1", "v2", "v3", "v4", "v5")],
    },
]}
