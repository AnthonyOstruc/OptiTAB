# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Multiplier en colonnes par un chiffre » (CE2, notion 344).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (multiplications posées dans un tableau U, D, C, M avec les retenues en orange au-dessus
de la colonne qui les reçoit ; boîtes égales ; tableau de vérification par les rangs).
Vérifications : verif_quiz.py (chaque produit refait, chaque retenue recalculée rang par rang, chaque calcul de rang
« multiplier, puis ajouter la retenue » refait ; pièges recalculés : retenue ajoutée avant de multiplier, retenues
oubliées, millier oublié, dernière retenue oubliée).
Parties = sections I à V du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:5].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Réunir des groupes égaux",
    "Poser et comprendre les retenues",
    "Écrire les zéros et les milliers",
    "Vérifier et répondre",
    "Dans les problèmes",
]

_CHAPITRE = {
    "notion": 344,
    "titre": "Multiplier en colonnes par un chiffre",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : poser et retenir
    {
        "id": "w1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Des groupes égaux",
        "partie": _P[0],
        "enonce": r"Quelle multiplication donne le même résultat que $132 + 132 + 132$ ?",
        "choix": [r"$132 \times 3$", r"$132 \times 2$", r"$132 + 3$", r"$132 \times 4$"],
        "bonne": 0,
        "explication": r"""1. **Compter les groupes** : $132$ est écrit $3$ fois ; ce sont $3$ groupes égaux de $132$ (figure).
2. **Écrire le produit** : $3$ groupes de $132$, c'est $132 \times 3$.
3. **Calculer** : en colonnes, $2 \times 3 = 6$, $3 \times 3 = 9$, $1 \times 3 = 3$, donc $132 \times 3 = 396$.

::: resultat
$132 + 132 + 132 = 132 \times 3 = 396$.
:::

::: attention Erreur fréquente
Écrire $132 + 3$ : on ajoute $132$ trois fois, on ne lui ajoute pas $3$.
:::""",
        "figure_corrige": "w1_corrige",
    },
    {
        "id": "w2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Placer les nombres",
        "partie": _P[0],
        "enonce": r"Pour poser $243 \times 2$, on écrit le $2$ sous le chiffre des unités de $243$, puis on commence par les unités.",
        "reponse": True,
        "explication": r"""1. **Placer** : le facteur à un chiffre se place sous les unités, puis on trace le trait (figure).
2. **De droite à gauche** : $3 \times 2 = 6$ ; $4 \times 2 = 8$ ; $2 \times 2 = 4$.
3. **Lire** : $243 \times 2 = 486$.

::: resultat
Vrai : on place le $2$ sous les unités et on commence par les unités ; $243 \times 2 = 486$.
:::

::: attention Erreur fréquente
Commencer par la gauche : avec des retenues, on ne saurait pas encore ce qu'il faut ajouter au rang suivant.
:::""",
        "figure_corrige": "w2_corrige",
    },
    {
        "id": "w3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Poser avec des retenues",
        "partie": _P[1],
        "enonce": r"Associer chaque produit à son résultat.",
        "gauche": [r"$127 \times 3$", r"$154 \times 5$", r"$238 \times 2$", r"$119 \times 6$"],
        "droite": [r"$381$", r"$770$", r"$476$", r"$714$"],
        "explication": r"""1. **Poser chaque produit** : unités d'abord, retenue écrite en haut de la colonne suivante (figure).
2. **Rang par rang** : pour $154 \times 5$ : $4 \times 5 = 20$, on écrit $0$, on retient $2$ ; $5 \times 5 = 25$, puis $25 + 2 = 27$ ; $1 \times 5 = 5$, puis $5 + 2 = 7$.
3. **Lire les produits** : $381$ ; $770$ ; $476$ ; $714$.

::: resultat
$127 \times 3$ : $381$ ; $154 \times 5$ : $770$ ; $238 \times 2$ : $476$ ; $119 \times 6$ : $714$.
:::

::: attention Erreur fréquente
Oublier la retenue au rang suivant : pour $119 \times 6$, on trouverait $664$ au lieu de $714$.
:::""",
        "figure_corrige": "w3_corrige",
    },
    {
        "id": "w4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Multiplier, puis ajouter",
        "partie": _P[1],
        "enonce": r"Pour $147 \times 3$, aux dizaines, Sam ajoute d'abord la retenue $2$ : $(4 + 2) \times 3 = 18$. Sa méthode est juste.",
        "reponse": False,
        "explication": r"""1. **Les unités** : $7 \times 3 = 21$ ; on écrit $1$, on retient $2$ dizaines (figure).
2. **Les dizaines** : on multiplie d'abord, $4 \times 3 = 12$, puis on ajoute la retenue : $12 + 2 = 14$ ; on écrit $4$, on retient $1$.
3. **Les centaines** : $1 \times 3 = 3$, puis $3 + 1 = 4$ ; $147 \times 3 = 441$.

::: resultat
Faux : on multiplie, puis on ajoute la retenue ; $147 \times 3 = 441$.
:::

::: attention Erreur fréquente
Ajouter la retenue avant de multiplier : la retenue est déjà un résultat, elle ne doit pas être multipliée par $3$.
:::""",
        "figure_corrige": "w4_corrige",
    },
    {
        "id": "w5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Deux retenues",
        "partie": _P[1],
        "enonce": r"On pose $268 \times 3$. Cocher les affirmations justes.",
        "choix": [r"Aux unités, on écrit $4$ et on retient $2$.",
                  r"Aux dizaines, on calcule $6 \times 3 + 2 = 20$.",
                  r"Le produit est $804$.",
                  r"Le produit est $684$.",
                  r"Aux dizaines, on écrit $20$."],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Les unités** : $8 \times 3 = 24$ ; on écrit $4$, on retient $2$ (figure).
2. **Les dizaines** : $6 \times 3 = 18$, puis $18 + 2 = 20$ ; on écrit $0$, on retient $2$.
3. **Les centaines** : $2 \times 3 = 6$, puis $6 + 2 = 8$ ; $268 \times 3 = 804$.

::: resultat
Justes : aux unités, on écrit $4$ et on retient $2$ ; aux dizaines, on calcule $6 \times 3 + 2 = 20$ ; le produit est $804$.
:::

::: attention Erreur fréquente
Oublier les retenues : on écrirait $4$, $8$ et $6$, soit $684$ ; ou écrire $20$ en entier dans la colonne des dizaines.
:::""",
        "figure_corrige": "w5_corrige",
    },
    # ================================================================ quiz 2 : zéros, milliers, vérifier
    {
        "id": "x1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le zéro reçoit la retenue",
        "partie": _P[2],
        "enonce": r"$305 \times 3 = 915$.",
        "reponse": True,
        "explication": r"""1. **Les unités** : $5 \times 3 = 15$ ; on écrit $5$, on retient $1$ (figure).
2. **Le zéro** : $0 \times 3 = 0$, puis $0 + 1 = 1$ ; la colonne du zéro reçoit la retenue.
3. **Les centaines** : $3 \times 3 = 9$ ; $305 \times 3 = 915$.

::: resultat
Vrai : $305 \times 3 = 915$.
:::

::: attention Erreur fréquente
Écrire $0$ sous le zéro sans ajouter la retenue : on trouverait $905$.
:::""",
        "figure_corrige": "x1_corrige",
    },
    {
        "id": "x2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Un millier apparaît",
        "partie": _P[2],
        "enonce": r"Combien vaut $452 \times 4$ ?",
        "choix": [r"$1\,808$", r"$808$", r"$1\,608$", r"$16\,208$"],
        "bonne": 0,
        "explication": r"""1. **Unités et dizaines** : $2 \times 4 = 8$ ; $5 \times 4 = 20$, on écrit $0$, on retient $2$ (figure).
2. **Au rang des centaines** : $4 \times 4 = 16$, puis $16 + 2 = 18$ : $18$ centaines, soit $1$ millier et $8$ centaines.
3. **Écrire tout le dernier nombre** : $452 \times 4 = 1\,808$.

::: resultat
$452 \times 4 = 1\,808$.
:::

::: attention Erreur fréquente
N'écrire que le $8$ de $18$ au dernier rang : on perd le millier et on trouve $808$.
:::""",
        "figure_corrige": "x2_corrige",
    },
    {
        "id": "x3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Vérifier par les rangs",
        "partie": _P[3],
        "enonce": r"Remettre dans l'ordre la vérification de $258 \times 3$ par les rangs.",
        "etapes": [r"$258 = 200 + 50 + 8$",
                   r"$(200 \times 3) + (50 \times 3) + (8 \times 3)$",
                   r"$600 + 150 + 24$",
                   r"$774$, le même produit que l'opération posée."],
        "explication": r"""1. **Décomposer selon les rangs** : $258 = 200 + 50 + 8$ (figure).
2. **Multiplier chaque partie** : $200 \times 3 = 600$ ; $50 \times 3 = 150$ ; $8 \times 3 = 24$.
3. **Réunir** : $600 + 150 + 24 = 774$ ; l'opération posée donne aussi $774$.

::: resultat
Décomposer ; multiplier chaque partie ; écrire les trois produits ; additionner : $258 \times 3 = 774$.
:::

::: attention Erreur fréquente
Ne multiplier que les chiffres, $2 \times 3$, $5 \times 3$ et $8 \times 3$, puis les additionner : on oublie la valeur de chaque rang.
:::""",
        "figure_corrige": "x3_corrige",
    },
    {
        "id": "x4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Contrôler un résultat",
        "partie": _P[3],
        "enonce": r"Tom pose $236 \times 3$ et trouve $608$. Son résultat est juste.",
        "reponse": False,
        "explication": r"""1. **Reprendre l'opération posée** : $6 \times 3 = 18$, on retient $1$ ; $3 \times 3 + 1 = 10$, on écrit $0$, on retient $1$ (figure).
2. **Au rang des centaines** : $2 \times 3 = 6$, puis $6 + 1 = 7$ : Tom a oublié cette retenue.
3. **Vérifier par les rangs** : $600 + 90 + 18 = 708$ ; donc $236 \times 3 = 708$.

::: resultat
Faux : $236 \times 3 = 708$.
:::

::: attention Erreur fréquente
Oublier la dernière retenue : l'encadrement entre $600$ et $900$ ne suffit pas toujours, la vérification par les rangs la retrouve.
:::""",
        "figure_corrige": "x4_corrige",
    },
    {
        "id": "x5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Des boîtes de perles",
        "partie": _P[4],
        "enonce": r"Un club achète $7$ boîtes de $165$ perles. Combien de perles a-t-il en tout ?",
        "figure": "x5_enonce",
        "nature": "nombre",
        "reponses": ["1 155"],
        "acceptees": ["1155", "1 155"],
        "refusees": ["725", "155"],
        "placeholder": "nombre",
        "unite": "perles",
        "explication": r"""1. **Repérer et poser** : $7$ boîtes égales de $165$ perles, c'est $165 \times 7$ (figure).
2. **Calculer** : $5 \times 7 = 35$, on écrit $5$, on retient $3$ ; $6 \times 7 + 3 = 45$, on écrit $5$, on retient $4$ ; $1 \times 7 + 4 = 11$, on écrit $11$.
3. **Vérifier** : $165 \times 7$ est entre $100 \times 7 = 700$ et $200 \times 7 = 1\,400$ ; $1\,155$ convient.

::: resultat
Le club a $1\,155$ perles.
:::

::: attention Erreur fréquente
N'écrire que le $1$ de $11$ au dernier rang : on trouverait $155$, moins que $7$ boîtes de $100$.
:::""",
        "figure_corrige": "x5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Poser et retenir",
        "intro": "Écrire un produit de groupes égaux, poser la multiplication et placer les retenues.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("w1", "w2", "w3", "w4", "w5")],
    },
    {
        "titre": "Zéros, milliers et vérification",
        "intro": "Garder les zéros, écrire les milliers, vérifier par les rangs et résoudre un problème.",
        "duree": 8,
        "parties": _P[2:5],
        "questions": [_Q[i] for i in ("x1", "x2", "x3", "x4", "x5")],
    },
]}
