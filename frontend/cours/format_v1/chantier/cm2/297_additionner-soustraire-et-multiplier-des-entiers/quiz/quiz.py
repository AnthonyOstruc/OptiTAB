# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Additionner, soustraire et multiplier des entiers » (CM2, notion 297).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (barres « quatre fois autant », tableaux de rangs des opérations posées avec retenues,
échanges et produits partiels, grille de multiplication, chaînes de calcul de tête, tableau des parenthèses).
Vérifications : verif_quiz.py (opérations recalculées, tableaux relus chiffre par chiffre, échanges qui gardent la
même quantité, pièges expliqués, appariement unique, ordre des étapes, données absentes des sources).
Parties = sections I à VII du cours (cours_*.txt) ; quiz _P[0:4] et _P[4:7].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Choisir l'opération",
    "Additionner en colonnes",
    "Soustraire en faisant des échanges",
    "Multiplier",
    "Calculer de tête",
    "Les parenthèses indiquent les groupes",
    "Estimer, calculer, vérifier",
]

_CHAPITRE = {
    "notion": 297,
    "titre": "Additionner, soustraire et multiplier des entiers",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : choisir et poser
    {
        "id": "o1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Quatre fois autant",
        "partie": _P[0],
        "enonce": r"Un cinéma a accueilli $238$ spectateurs samedi, et quatre fois autant dimanche. Combien de spectateurs a-t-il accueillis dimanche ?",
        "choix": [r"$952$ spectateurs", r"$242$ spectateurs", r"$1\,190$ spectateurs", r"$234$ spectateurs"],
        "bonne": 0,
        "explication": r"""1. **Le sens de la question** : « quatre fois autant » répète quatre fois la même quantité : c'est un **produit** (figure).
2. **Calculer** : $200 \times 4 = 800$ et $38 \times 4 = 152$, donc $238 \times 4 = 800 + 152 = 952$.
3. **Contrôler** : $952$ est bien plus grand que $238$, et proche de $240 \times 4 = 960$.

::: resultat
Dimanche, le cinéma a accueilli $952$ spectateurs.
:::

::: attention Erreur fréquente
Calculer $238 + 4$ : « quatre fois autant » n'est pas « quatre de plus ». Et $1\,190$ est le total des deux jours, pas ce qu'on demande.
:::""",
        "figure_corrige": "o1_corrige",
    },
    {
        "id": "o2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Trois retenues",
        "partie": _P[1],
        "enonce": r"$2\,687 + 548 = 3\,235$.",
        "reponse": True,
        "explication": r"""1. **Aligner les rangs** : unités sous unités, donc $548$ se place sous $687$ (figure).
2. **Calculer rang par rang** : unités $7 + 8 = 15$, on écrit $5$ et on retient $1$ ; dizaines $8 + 4 + 1 = 13$, on écrit $3$ et on retient $1$ ; centaines $6 + 5 + 1 = 12$, on écrit $2$ et on retient $1$ ; milliers $2 + 1 = 3$.
3. **Contrôler par une estimation** : $2\,700 + 500 = 3\,200$, proche de $3\,235$.

::: resultat
Vrai : $2\,687 + 548 = 3\,235$.
:::

::: attention Erreur fréquente
Oublier une retenue (on trouverait $3\,225$ sans celle des unités) : chaque retenue, c'est dix unités d'un rang échangées contre une unité du rang suivant.
:::""",
        "figure_corrige": "o2_corrige",
    },
    {
        "id": "o3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Soustraire à travers les zéros",
        "partie": _P[2],
        "enonce": r"Calculer $6\,000 - 2\,374$.",
        "nature": "nombre",
        "reponses": ["3626"],
        "acceptees": ["3626", "3 626"],
        "refusees": ["4374", "3736", "4626", "8374"],
        "placeholder": "nombre entier",
        "explication": r"""1. **Aligner les rangs** : $2\,374$ sous $6\,000$, unités sous unités (figure).
2. **Faire les échanges à travers les zéros** : un millier devient $9$ centaines, $9$ dizaines et $10$ unités ; il reste $5$ milliers.
3. **Retirer rang par rang** : $10 - 4 = 6$ ; $9 - 7 = 2$ ; $9 - 3 = 6$ ; $5 - 2 = 3$. Contrôle : $3\,626 + 2\,374 = 6\,000$.

::: resultat
$6\,000 - 2\,374 = 3\,626$.
:::

::: attention Erreur fréquente
Retirer le petit chiffre du grand dans chaque colonne ($4 - 0$, $7 - 0$…) et trouver $4\,374$ : on ne retourne jamais les chiffres, on fait des échanges.
:::""",
        "figure_corrige": "o3_corrige",
    },
    {
        "id": "o4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Le produit partiel des dizaines",
        "partie": _P[3],
        "enonce": r"Pour poser $347 \times 26$, on calcule deux produits partiels. Celui qui correspond au chiffre $2$ de $26$ est $694$.",
        "reponse": False,
        "explication": r"""1. **Décomposer le multiplicateur** : $26 = 20 + 6$ ; le produit partiel des unités est $347 \times 6 = 2\,082$ (figure).
2. **Le produit partiel des dizaines** : $347 \times 20 = 6\,940$ ; il se termine par un zéro.
3. **Réunir** : $2\,082 + 6\,940 = 9\,022$, donc $347 \times 26 = 9\,022$.

::: resultat
Faux : le produit partiel des dizaines est $6\,940$, c'est-à-dire $347 \times 20$.
:::

::: attention Erreur fréquente
Multiplier par $2$ au lieu de $20$ : le $2$ de $26$ est le chiffre des **dizaines**, il vaut $20$.
:::""",
        "figure_corrige": "o4_corrige",
    },
    {
        "id": "o5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Décomposer un produit",
        "partie": _P[3],
        "enonce": r"Cocher les égalités justes.",
        "choix": [r"$214 \times 23 = 214 \times 20 + 214 \times 3$",
                  r"$214 \times 23 = 214 \times 2 + 214 \times 3$",
                  r"$214 \times 23 = 200 \times 23 + 14 \times 23$",
                  r"$214 \times 23 = 4\,922$",
                  r"$214 \times 23 = 214 \times 20 + 3$"],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Décomposer $23$** : $23 = 20 + 3$, donc $214 \times 23 = 214 \times 20 + 214 \times 3 = 4\,280 + 642$ (figure).
2. **Ou décomposer $214$** : $214 = 200 + 14$, donc $214 \times 23 = 200 \times 23 + 14 \times 23 = 4\,600 + 322$.
3. **Calculer et écarter les autres** : $4\,280 + 642 = 4\,922$ et $4\,600 + 322 = 4\,922$. Avec $214 \times 2 + 214 \times 3$, on ne compte que $5$ fois $214$ ; avec $214 \times 20 + 3$, le $3$ n'est pas multiplié.

::: resultat
Justes : $214 \times 23 = 214 \times 20 + 214 \times 3$ ; $214 \times 23 = 200 \times 23 + 14 \times 23$ ; $214 \times 23 = 4\,922$.
:::

::: attention Erreur fréquente
Ne multiplier qu'une partie : quand on décompose $23$ en $20 + 3$, les **deux** morceaux doivent être multipliés par $214$.
:::""",
        "figure_corrige": "o5_corrige",
    },
    # ================================================================ quiz 2 : de tête, parenthèses, vérifier
    {
        "id": "p1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Ajouter presque deux cents",
        "partie": _P[4],
        "enonce": r"$536 + 199 = 735$.",
        "reponse": True,
        "explication": r"""1. **Remplacer par un nombre rond** : $199 = 200 - 1$ (figure).
2. **Ajouter le nombre rond** : $536 + 200 = 736$.
3. **Compenser** : on a ajouté $1$ de trop, on le retire : $736 - 1 = 735$.

::: resultat
Vrai : $536 + 199 = 735$.
:::

::: attention Erreur fréquente
Ajouter $200$ et oublier de compenser : on trouverait $736$, un de trop.
:::""",
        "figure_corrige": "p1_corrige",
    },
    {
        "id": "p2",
        "type": "associer",
        "niveau": "Découverte",
        "theme": "Le rôle des parenthèses",
        "partie": _P[5],
        "enonce": r"Associer chaque calcul à son résultat.",
        "gauche": [r"$7 \times (8 + 3)$", r"$7 \times 8 + 3$", r"$(7 + 8) \times 3$", r"$7 \times (8 - 3)$"],
        "droite": [r"$77$", r"$59$", r"$45$", r"$35$"],
        "explication": r"""1. **Repérer le groupe** : les parenthèses indiquent ce qu'on calcule d'abord (figure).
2. **Calculer le groupe, puis le reste** : $7 \times (8 + 3) = 7 \times 11 = 77$ ; $(7 + 8) \times 3 = 15 \times 3 = 45$ ; $7 \times (8 - 3) = 7 \times 5 = 35$.
3. **Sans parenthèses** : dans $7 \times 8 + 3$, on multiplie puis on ajoute : $56 + 3 = 59$.

::: resultat
$7 \times (8 + 3)$ : $77$. $7 \times 8 + 3$ : $59$. $(7 + 8) \times 3$ : $45$. $7 \times (8 - 3)$ : $35$.
:::

::: attention Erreur fréquente
Ignorer les parenthèses : dans $7 \times (8 + 3)$, c'est **tout le groupe** $8 + 3$ qui est multiplié par $7$, pas seulement le $8$.
:::""",
        "figure_corrige": "p2_corrige",
    },
    {
        "id": "p3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Estimer, calculer, vérifier",
        "partie": _P[6],
        "enonce": r"Remettre dans l'ordre les étapes du calcul de $4\,385 + 2\,917$.",
        "etapes": [r"Estimer avec des nombres ronds : $4\,400 + 2\,900 = 7\,300.$",
                   r"Poser l'addition en alignant les unités.",
                   r"Calculer : $4\,385 + 2\,917 = 7\,302.$",
                   r"Comparer : $7\,302$ est proche de $7\,300$, le résultat est vraisemblable.",
                   r"Contrôler par l'opération inverse : $7\,302 - 2\,917 = 4\,385.$"],
        "explication": r"""1. **D'abord estimer** : arrondir à la centaine donne un ordre de grandeur, $7\,300$ (figure).
2. **Puis poser et calculer** : unités $5 + 7 = 12$, dizaines $8 + 1 + 1 = 10$, centaines $3 + 9 + 1 = 13$, milliers $4 + 2 + 1 = 7$ : on trouve $7\,302$.
3. **Enfin vérifier** : $7\,302$ est proche de l'estimation, et $7\,302 - 2\,917 = 4\,385$ redonne le premier nombre.

::: resultat
Estimer, poser, calculer, comparer à l'estimation, puis contrôler par l'opération inverse.
:::

::: attention Erreur fréquente
Estimer après avoir calculé, en arrondissant le résultat trouvé : l'estimation ne permet plus de repérer une erreur.
:::""",
        "figure_corrige": "p3_corrige",
    },
    {
        "id": "p4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Estimation ou résultat ?",
        "partie": _P[6],
        "enonce": r"On estime $3\,912 - 1\,895$ par $3\,900 - 1\,900$, soit $2\,000$. Donc le résultat exact de $3\,912 - 1\,895$ est $2\,000$.",
        "reponse": False,
        "explication": r"""1. **Ce que donne une estimation** : un ordre de grandeur ; le résultat exact est **proche** de $2\,000$, pas forcément égal (figure).
2. **Calculer avec des échanges** : une dizaine devient $10$ unités et $12 - 5 = 7$ ; une centaine devient $10$ dizaines et $10 - 9 = 1$ ; puis $8 - 8 = 0$ et $3 - 1 = 2$ : on trouve $2\,017$.
3. **Contrôler** : $2\,017 + 1\,895 = 3\,912$.

::: resultat
Faux : $3\,912 - 1\,895 = 2\,017$, un nombre proche de $2\,000$ mais différent.
:::

::: attention Erreur fréquente
Prendre l'estimation pour le résultat : elle sert à repérer une erreur grossière, pas à remplacer le calcul.
:::""",
        "figure_corrige": "p4_corrige",
    },
    {
        "id": "p5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Multiplier par presque cent",
        "partie": _P[4],
        "enonce": r"Calculer de tête $47 \times 99$.",
        "nature": "nombre",
        "reponses": ["4653"],
        "acceptees": ["4653", "4 653"],
        "refusees": ["4699", "4700", "4747"],
        "placeholder": "nombre entier",
        "explication": r"""1. **Un nombre rond tout proche** : $99 = 100 - 1$ ; $47 \times 99$, c'est $100$ fois $47$, moins une fois $47$ (figure).
2. **Cent fois** : $47 \times 100 = 4\,700$.
3. **Compenser** : on a compté une fois $47$ de trop : $4\,700 - 47 = 4\,653$.

::: resultat
$47 \times 99 = 4\,653$.
:::

::: attention Erreur fréquente
Retirer $1$ au lieu de $47$ (on trouverait $4\,699$) : on a compté en trop une fois **tout le nombre** $47$, pas une unité.
:::""",
        "figure_corrige": "p5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Choisir et poser les opérations",
        "intro": "Choisir l'opération qui répond à la question, additionner avec des retenues, soustraire avec des échanges et multiplier par un nombre à deux chiffres.",
        "duree": 7,
        "parties": _P[0:4],
        "questions": [_Q[i] for i in ("o1", "o2", "o3", "o4", "o5")],
    },
    {
        "titre": "Calcul de tête, parenthèses et vérification",
        "intro": "Calculer de tête en passant par un nombre rond, respecter les parenthèses, estimer un résultat puis le vérifier.",
        "duree": 7,
        "parties": _P[4:7],
        "questions": [_Q[i] for i in ("p1", "p2", "p3", "p4", "p5")],
    },
]}
