# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Les nombres entiers jusqu’à 999 999 » (CM1, notion 312).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (tableaux de numération à deux classes, tableaux d'écritures, demi-droites graduées).
Vérifications : verif_quiz.py (nombres relus dans les tableaux, lectures en lettres, décompositions recalculées,
chiffre et nombre de centaines, comparaisons et rangement, encadrement, pas des droites graduées, données absentes
des sources).
Parties = sections I à V du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:5].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Six rangs, deux classes",
    "Échanger et décomposer",
    "Comparer et ranger",
    "Encadrer et le nombre suivant",
    "Une demi-droite graduée",
]

_CHAPITRE = {
    "notion": 312,
    "titre": "Les nombres entiers jusqu’à 999 999",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : lire, écrire, décomposer
    {
        "id": "w1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Écrire en chiffres",
        "partie": _P[0],
        "enonce": r"Comment s'écrit en chiffres le nombre « quatre-cent-six-mille-quatre-vingts » ?",
        "choix": [r"$406\,080$", r"$46\,080$", r"$406\,800$", r"$460\,080$"],
        "bonne": 0,
        "explication": r"""1. **La classe des mille** : « quatre-cent-six-mille » : on écrit $406$ devant le mot « mille » (figure).
2. **La classe des unités simples** : « quatre-vingts » s'écrit sur trois rangs : $0$ centaine, $8$ dizaines, $0$ unité.
3. **Assembler** : $406$, puis $080$ : $406\,080$.

::: resultat
« quatre-cent-six-mille-quatre-vingts » s'écrit $406\,080$.
:::

::: attention Erreur fréquente
Oublier les zéros : $46\,080$ se lit quarante-six-mille-quatre-vingts ; chaque classe garde ses trois rangs.
:::""",
        "figure_corrige": "w1_corrige",
    },
    {
        "id": "w2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Lire classe par classe",
        "partie": _P[0],
        "enonce": r"Le nombre $70\,509$ se lit « sept-mille-cinq-cent-neuf ».",
        "reponse": False,
        "explication": r"""1. **Grouper par trois depuis la droite** : la classe des unités simples contient $509$, la classe des mille contient $70$ (figure).
2. **Lire la classe des mille** : $70$ se lit soixante-dix, puis on dit « mille ».
3. **Lire les unités simples** : $509$ se lit cinq-cent-neuf.

::: resultat
Faux : $70\,509$ se lit « soixante-dix-mille-cinq-cent-neuf ».
:::

::: attention Erreur fréquente
Sauter le zéro des unités de mille : « sept-mille-cinq-cent-neuf », c'est $7\,509$, un nombre de quatre chiffres seulement.
:::""",
        "figure_corrige": "w2_corrige",
    },
    {
        "id": "w3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Plusieurs écritures",
        "partie": _P[1],
        "enonce": r"Associer chaque écriture au nombre qu'elle représente.",
        "gauche": [r"$500$ milliers et $3$ unités", r"$5 \times 10\,000 + 3 \times 10$", r"$5\,003$ centaines", r"$50$ milliers et $3$ centaines"],
        "droite": [r"$500\,003$", r"$50\,030$", r"$500\,300$", r"$50\,300$"],
        "explication": r"""1. **Des milliers** : $500 \times 1\,000 + 3 = 500\,003$ et $50 \times 1\,000 + 300 = 50\,300$ (figure).
2. **Des produits** : $5 \times 10\,000 + 3 \times 10 = 50\,000 + 30 = 50\,030$.
3. **Des centaines** : $5\,003 \times 100 = 500\,300$.

::: resultat
$500$ milliers et $3$ unités donnent $500\,003$ ; le produit $5 \times 10\,000 + 3 \times 10$ donne $50\,030$ ; $5\,003$ centaines donnent $500\,300$ ; $50$ milliers et $3$ centaines donnent $50\,300$.
:::

::: attention Erreur fréquente
Recopier les chiffres sans tenir compte des rangs : $5\,003$ centaines, ce n'est pas $5\,003$, c'est $5\,003 \times 100$.
:::""",
        "figure_corrige": "w3_corrige",
    },
    {
        "id": "w4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Chiffre ou nombre de centaines",
        "partie": _P[1],
        "enonce": r"Dans $463\,859$, le chiffre des centaines est $8$ et ce nombre contient $4\,638$ centaines complètes.",
        "reponse": True,
        "explication": r"""1. **Le chiffre des centaines** : c'est le chiffre placé au rang c : $8$ (figure).
2. **Le nombre de centaines** : on garde tous les chiffres jusqu'au rang des centaines : $4\,638$.
3. **Vérifier** : $4\,638 \times 100 + 59 = 463\,859$ : il reste $59$ unités.

::: resultat
Vrai : le chiffre des centaines est $8$, et il y a $4\,638$ centaines complètes.
:::

::: attention Erreur fréquente
Confondre le chiffre des centaines, $8$, et le nombre de centaines, qui compte aussi les centaines contenues dans les milliers.
:::""",
        "figure_corrige": "w4_corrige",
    },
    {
        "id": "w5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Échanger et regrouper",
        "partie": _P[1],
        "enonce": r"Quelles écritures représentent le nombre $36\,270$ ?",
        "choix": [
            r"$36$ milliers et $27$ dizaines",
            r"$3\,627$ dizaines",
            r"$36$ milliers et $27$ centaines",
            r"$35$ milliers, $12$ centaines et $7$ dizaines",
            r"$362$ centaines et $7$ unités",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Calculer chaque écriture** : $36\,000 + 270 = 36\,270$ et $3\,627 \times 10 = 36\,270$ (figure).
2. **Avec un échange** : $35\,000 + 1\,200 + 70 = 36\,270$ : les $12$ centaines contiennent un millier.
3. **Les autres** : $36\,000 + 2\,700 = 38\,700$ et $36\,200 + 7 = 36\,207$.

::: resultat
Justes : $36$ milliers et $27$ dizaines ; $3\,627$ dizaines ; $35$ milliers, $12$ centaines et $7$ dizaines.
:::

::: attention Erreur fréquente
Confondre dizaines et centaines : $27$ centaines valent $2\,700$, pas $270$.
:::""",
        "figure_corrige": "w5_corrige",
    },
    # ================================================================ quiz 2 : comparer, encadrer, graduer
    {
        "id": "x1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le nombre de chiffres d'abord",
        "partie": _P[2],
        "enonce": r"$99\,870 < 100\,005$.",
        "reponse": True,
        "explication": r"""1. **Compter les chiffres** : $99\,870$ a $5$ chiffres, $100\,005$ en a $6$ (figure).
2. **Comparer** : un nombre de $5$ chiffres est plus petit qu'un nombre de $6$ chiffres.
3. **Contrôler** : le plus grand nombre de $5$ chiffres est $99\,999$, et $99\,999 < 100\,000$.

::: resultat
Vrai : $99\,870 < 100\,005$.
:::

::: attention Erreur fréquente
Se laisser impressionner par les $9$ : c'est le nombre de chiffres qui décide d'abord.
:::""",
        "figure_corrige": "x1_corrige",
    },
    {
        "id": "x2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Encadrer au bon rang",
        "partie": _P[3],
        "enonce": r"Entre quelles centaines consécutives se trouve $73\,468$ ?",
        "choix": [r"$73\,400$ et $73\,500$", r"$73\,000$ et $74\,000$", r"$73\,460$ et $73\,470$", r"$73\,300$ et $73\,400$"],
        "bonne": 0,
        "explication": r"""1. **Le rang demandé** : on regarde les centaines : $73\,468$ contient $734$ centaines complètes (figure).
2. **Les deux centaines** : $734 \times 100 = 73\,400$, et la centaine suivante est $73\,500$.
3. **Vérifier** : $73\,400 < 73\,468 < 73\,500$.

::: resultat
$73\,468$ se trouve entre $73\,400$ et $73\,500$.
:::

::: attention Erreur fréquente
Encadrer au mauvais rang : $73\,000$ et $74\,000$ sont deux milliers, $73\,460$ et $73\,470$ deux dizaines.
:::""",
        "figure_corrige": "x2_corrige",
    },
    {
        "id": "x3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Ranger",
        "partie": _P[2],
        "enonce": r"Ranger ces nombres dans l'ordre croissant, du plus petit au plus grand.",
        "etapes": [r"$34\,500$", r"$43\,050$", r"$304\,050$", r"$304\,500$", r"$340\,005$"],
        "explication": r"""1. **Le nombre de chiffres** : $34\,500$ et $43\,050$ ont $5$ chiffres : ils passent avant les nombres de $6$ chiffres (figure).
2. **Le premier rang différent** : $34\,500 < 43\,050$, car aux dizaines de mille $3 < 4$ ; $304\,050 < 304\,500$, car aux centaines $0 < 5$.
3. **Le plus grand** : $340\,005$ a $4$ dizaines de mille, alors que $304\,500$ en a $0$.

::: resultat
$34\,500 < 43\,050 < 304\,050 < 304\,500 < 340\,005$.
:::

::: attention Erreur fréquente
Ranger d'après le premier chiffre seulement : $34\,500$ commence par $3$, mais il n'a que $5$ chiffres.
:::""",
        "figure_corrige": "x3_corrige",
    },
    {
        "id": "x4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Trouver le pas",
        "partie": _P[4],
        "enonce": r"Sur cette demi-droite graduée, le point A correspond au nombre $387\,000$.",
        "figure": "x4_enonce",
        "reponse": False,
        "explication": r"""1. **Le pas** : de $380\,000$ à $390\,000$, il y a $5$ intervalles égaux : $10\,000 \div 5 = 2\,000$ (figure).
2. **Avancer** : A est $2$ traits après $390\,000$.
3. **Calculer** : $390\,000 + 2 \times 2\,000 = 394\,000$.

::: resultat
Faux : le point A correspond à $394\,000$.
:::

::: attention Erreur fréquente
Croire qu'un intervalle vaut $1\,000$ : on trouverait $387\,000$ ; le pas se calcule avant de lire.
:::""",
        "figure_corrige": "x4_corrige",
    },
    {
        "id": "x5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Lire un point",
        "partie": _P[4],
        "enonce": r"Sur cette demi-droite graduée, quel nombre correspond au point B ?",
        "figure": "x5_enonce",
        "nature": "nombre",
        "reponses": ["121600"],
        "acceptees": ["121600", "121 600"],
        "refusees": ["120800", "128000"],
        "placeholder": "nombre",
        "explication": r"""1. **Le pas** : de $120\,000$ à $120\,600$, il y a $3$ intervalles égaux : $600 \div 3 = 200$ (figure).
2. **Compter les traits** : B est $5$ traits après $120\,600$.
3. **Calculer** : $120\,600 + 5 \times 200 = 121\,600$.

::: resultat
Le point B correspond à $121\,600$.
:::

::: attention Erreur fréquente
Prendre un pas de $100$, on trouverait $120\,800$, ou de $1\,000$, on trouverait $128\,000$ : le pas se calcule.
:::""",
        "figure_corrige": "x5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Lire, écrire, décomposer",
        "intro": "Lire et écrire les nombres jusqu'à 999 999, garder les zéros, échanger et décomposer.",
        "duree": 7,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("w1", "w2", "w3", "w4", "w5")],
    },
    {
        "titre": "Comparer, encadrer, graduer",
        "intro": "Comparer et ranger, encadrer au bon rang, trouver le pas d'une demi-droite graduée.",
        "duree": 7,
        "parties": _P[2:5],
        "questions": [_Q[i] for i in ("x1", "x2", "x3", "x4", "x5")],
    },
]}
