# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Diviser : partages et restes » (CM1, notion 315).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (pots et sachets, groupes et reste, tableaux, divisions posées comme dans le cours,
moitiés successives).
Vérifications : verif_quiz.py (divisions refaites étape par étape, quotients et restes, reste plus petit que le
diviseur, pièges recalculés, contraintes, données absentes des sources).
Parties = sections I à VI du cours (cours_*.txt) ; quiz _P[0:3] et _P[3:6].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Partager ou regrouper",
    "Quotient et reste",
    "Poser une division",
    "Multiples et diviseurs",
    "Moitiés et estimation",
    "La question décide",
]

_CHAPITRE = {
    "notion": 315,
    "titre": "Diviser : partages et restes",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : partager, quotient et reste, poser
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Former des groupes",
        "partie": _P[0],
        "enonce": r"On range $132$ crayons dans des pots de $6$ crayons. Combien de pots remplit-on ?",
        "choix": [r"$22$ pots", r"$126$ pots", r"$138$ pots", r"$792$ pots"],
        "bonne": 0,
        "explication": r"""1. **Reconnaître la question** : on forme des groupes de $6$ crayons ; on cherche le nombre de groupes (figure).
2. **Choisir l'opération** : combien de fois $6$ dans $132$ ? C'est la division de $132$ par $6$.
3. **Calculer** : $13 = 6 \times 2 + 1$, puis $12 = 6 \times 2$ : $132 = 6 \times 22$.

::: resultat
On remplit $22$ pots.
:::

::: attention Erreur fréquente
Soustraire une seule fois : $132 - 6 = 126$, c'est le nombre de crayons qui restent après le premier pot.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Un reste trop grand",
        "partie": _P[1],
        "enonce": r"On a $41 = 6 \times 5 + 11$. Donc, dans la division de $41$ par $6$, le quotient est $5$ et le reste est $11$.",
        "reponse": False,
        "explication": r"""1. **L'égalité est juste** : $6 \times 5 + 11 = 30 + 11 = 41$.
2. **Comparer le reste au diviseur** : $11 > 6$ : avec $11$ jetons restants, on peut encore former un groupe de $6$ (figure).
3. **Finir la division** : $41 = 6 \times 6 + 5$, et $5 < 6$.

::: resultat
Faux : le quotient est $6$ et le reste est $5$.
:::

::: attention Erreur fréquente
S'arrêter dès que l'égalité est juste : le reste doit aussi être plus petit que le diviseur.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Quotient et reste",
        "partie": _P[1],
        "enonce": r"Associer chaque division à son quotient et à son reste.",
        "gauche": [r"$38$ divisé par $6$", r"$61$ divisé par $8$", r"$71$ divisé par $9$", r"$45$ divisé par $7$"],
        "droite": [r"quotient $6$, reste $2$", r"quotient $7$, reste $5$", r"quotient $7$, reste $8$", r"quotient $6$, reste $3$"],
        "explication": r"""1. **Le plus grand produit qui ne dépasse pas** : $6 \times 6 = 36$ pour $38$ ; $8 \times 7 = 56$ pour $61$ ; $9 \times 7 = 63$ pour $71$ ; $7 \times 6 = 42$ pour $45$ (figure).
2. **Le reste** : $38 - 36 = 2$ ; $61 - 56 = 5$ ; $71 - 63 = 8$ ; $45 - 42 = 3$.
3. **Contrôler** : chaque reste est plus petit que le diviseur, par exemple $8 < 9$.

::: resultat
$38 = 6 \times 6 + 2$ ; $61 = 8 \times 7 + 5$ ; $71 = 9 \times 7 + 8$ ; $45 = 7 \times 6 + 3$.
:::

::: attention Erreur fréquente
Prendre un produit trop grand : $9 \times 8 = 72$ dépasse $71$ ; le quotient de $71$ par $9$ est donc $7$.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Un zéro au quotient",
        "partie": _P[2],
        "enonce": r"En posant la division de $2\,842$ par $7$, on trouve le quotient $406$ et le reste $0$.",
        "reponse": True,
        "explication": r"""1. **Les centaines** : $28 = 7 \times 4$ : on écrit $4$ au quotient, il reste $0$ (figure).
2. **Les dizaines** : on abaisse le $4$ ; $4 < 7$ : on écrit $0$ au quotient.
3. **Les unités** : on abaisse le $2$ : $42 = 7 \times 6$ ; contrôle : $7 \times 406 = 2\,842$.

::: resultat
Vrai : $2\,842 = 7 \times 406$ : quotient $406$, reste $0$.
:::

::: attention Erreur fréquente
Oublier le zéro du quotient : on écrirait $46$, alors que $7 \times 46 = 322$.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Contrôler une division",
        "partie": _P[1],
        "enonce": r"On divise $157$ par $6$. Quelles affirmations sont justes ?",
        "choix": [
            r"Le quotient est $26$.",
            r"Le reste est $1$.",
            r"Le quotient est $25$ et le reste est $7$.",
            r"$6$ est un diviseur de $157$.",
            r"On vérifie : $6 \times 26 + 1 = 157$.",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **Poser** : $15 = 6 \times 2 + 3$ ; on abaisse le $7$ : $37 = 6 \times 6 + 1$ (figure).
2. **Lire le résultat** : quotient $26$, reste $1$ ; contrôle : $6 \times 26 + 1 = 157$ et $1 < 6$.
3. **Les autres** : $6 \times 25 + 7 = 157$ est juste, mais le reste $7$ dépasse $6$ ; le reste n'est pas $0$, donc $6$ n'est pas un diviseur de $157$.

::: resultat
Justes : le quotient est $26$ ; le reste est $1$ ; on vérifie avec $6 \times 26 + 1 = 157$.
:::

::: attention Erreur fréquente
Accepter $6 \times 25 + 7$ : l'égalité est juste, mais la division n'est pas finie.
:::""",
        "figure_corrige": "c5_corrige",
    },
    # ================================================================ quiz 2 : diviseurs, moitiés, lire la question
    {
        "id": "d1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Un diviseur",
        "partie": _P[3],
        "enonce": r"$7$ est un diviseur de $119$.",
        "reponse": True,
        "explication": r"""1. **Diviser** : $11 = 7 \times 1 + 4$ ; on abaisse le $9$ : $49 = 7 \times 7$ (figure).
2. **Lire le reste** : le reste est $0$ : $119 = 7 \times 17$.
3. **Conclure** : la division tombe juste : $7$ est un diviseur de $119$, et $119$ est un multiple de $7$.

::: resultat
Vrai : $119 = 7 \times 17$, reste $0$.
:::

::: attention Erreur fréquente
Chercher un critère sur le chiffre des unités : il n'existe que pour $2$, $5$ et $10$ ; pour $7$, on fait la division.
:::""",
        "figure_corrige": "d1_corrige",
    },
    {
        "id": "d2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Un quart, deux moitiés",
        "partie": _P[4],
        "enonce": r"Quel est le quart de $356$ ?",
        "choix": [r"$89$", r"$178$", r"$352$", r"$1\,424$"],
        "bonne": 0,
        "explication": r"""1. **Un quart, c'est deux moitiés** : on prend la moitié, puis encore la moitié (figure).
2. **Deux moitiés** : $356 \div 2 = 178$, puis $178 \div 2 = 89$.
3. **Contrôler** : $89 \times 4 = 356$.

::: resultat
Le quart de $356$ est $89$.
:::

::: attention Erreur fréquente
S'arrêter après une moitié : $178$ n'est que la moitié de $356$.
:::""",
        "figure_corrige": "d2_corrige",
    },
    {
        "id": "d3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Estimer, puis poser",
        "partie": _P[4],
        "enonce": r"On divise $4\,153$ par $6$. Remettre les étapes dans l'ordre.",
        "etapes": [
            r"Estimer : $6 \times 600 = 3\,600$ et $6 \times 700 = 4\,200$, donc le quotient est entre $600$ et $700.$",
            r"Partager les centaines : $41 = 6 \times 6 + 5.$",
            r"Abaisser le $5$ : $55 = 6 \times 9 + 1.$",
            r"Abaisser le $3$ : $13 = 6 \times 2 + 1.$",
            r"Contrôler : $6 \times 692 + 1 = 4\,153$ et $1 < 6.$",
        ],
        "explication": r"""1. **Estimer d'abord** : $6 \times 600 = 3\,600$ et $6 \times 700 = 4\,200$ : le quotient a trois chiffres et commence par $6$ (figure).
2. **Poser de gauche à droite** : $41 = 6 \times 6 + 5$, puis $55 = 6 \times 9 + 1$, puis $13 = 6 \times 2 + 1$.
3. **Contrôler** : $6 \times 692 + 1 = 4\,153$ et $1 < 6$ : quotient $692$, reste $1$.

::: resultat
Estimer, centaines, dizaines, unités, contrôler : $4\,153 = 6 \times 692 + 1$.
:::

::: attention Erreur fréquente
Abaisser le $5$ en oubliant le reste $5$ : il faut former $55$, pas $5$.
:::""",
        "figure_corrige": "d3_corrige",
    },
    {
        "id": "d4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Sachets pleins ou nécessaires",
        "partie": _P[5],
        "enonce": r"Pour emballer $230$ biscuits dans des sachets de $12$, il faut $19$ sachets.",
        "reponse": False,
        "explication": r"""1. **Diviser** : $12 \times 19 = 228$ et $12 \times 20 = 240$, donc $230 = 12 \times 19 + 2$ (figure).
2. **Lire la question** : $19$ sachets sont pleins, mais il reste $2$ biscuits à emballer.
3. **Tout emballer** : il faut un sachet de plus : $19 + 1 = 20$ sachets, le dernier avec $2$ biscuits.

::: resultat
Faux : il faut $20$ sachets ; $19$ seulement sont pleins.
:::

::: attention Erreur fréquente
Répondre par le quotient sans lire la question : $19$ compte les sachets pleins, pas les sachets nécessaires.
:::""",
        "figure_corrige": "d4_corrige",
    },
    {
        "id": "d5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Plusieurs contraintes",
        "partie": _P[5],
        "enonce": r"Pour un kit de dessin, il faut $3$ crayons et $5$ feuilles. On dispose de $43$ crayons et de $81$ feuilles. Combien de kits complets peut-on préparer au maximum ?",
        "nature": "nombre",
        "reponses": ["14"],
        "acceptees": ["14"],
        "refusees": ["16", "30"],
        "placeholder": "nombre",
        "explication": r"""1. **La limite des crayons** : $43 = 3 \times 14 + 1$ : assez pour $14$ kits (figure).
2. **La limite des feuilles** : $81 = 5 \times 16 + 1$ : assez pour $16$ kits.
3. **La plus petite limite décide** : pour $15$ kits, il faudrait $3 \times 15 = 45$ crayons, et $45 > 43$.

::: resultat
On peut préparer au maximum $14$ kits.
:::

::: attention Erreur fréquente
Prendre la plus grande limite, $16$ : les crayons manqueraient.
:::""",
        "figure_corrige": "d5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Partager, quotient et reste, poser",
        "intro": "Partager ou former des groupes, trouver le quotient et le reste, poser une division, même avec un zéro au quotient.",
        "duree": 8,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    {
        "titre": "Diviseurs, moitiés, lire la question",
        "intro": "Reconnaître un diviseur, prendre un quart, estimer puis poser, répondre à la question posée.",
        "duree": 8,
        "parties": _P[3:6],
        "questions": [_Q[i] for i in ("d1", "d2", "d3", "d4", "d5")],
    },
]}
