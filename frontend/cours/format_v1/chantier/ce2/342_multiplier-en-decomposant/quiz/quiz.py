# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Multiplier en décomposant » (CE2, notion 342).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (collection de jetons coupée en deux parties ; arbres « séparer, multiplier chaque
partie, réunir » ; tableau des produits décomposés ; barres de dizaines ; encadrement sur une droite graduée ;
caisses et bouteilles d'un problème).
Vérifications : verif_quiz.py (chaque produit refait, chaque partie recalculée, encadrements recalculés, coupure
choisie testée dans la table ; pièges recalculés : unités ajoutées sans être multipliées, bornes non multipliées,
coupure hors de la table, partie du problème oubliée).
Parties = sections I à VI du cours (cours_*.txt) ; quiz _P[0:3] et _P[3:6].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Voir les deux parties d'une collection",
    "Séparer les dizaines et les unités",
    "Quand le petit facteur est écrit en premier",
    "Choisir des morceaux simples",
    "Vérifier le produit",
    "Dans les problèmes",
]

_CHAPITRE = {
    "notion": 342,
    "titre": "Multiplier en décomposant",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : décomposer pour multiplier
    {
        "id": "s1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Couper la collection",
        "partie": _P[0],
        "enonce": r"On coupe $13$ colonnes de $4$ jetons en $10$ colonnes et $3$ colonnes. Quel calcul donne le nombre de jetons ?",
        "figure": "s1_enonce",
        "choix": [r"$(10 \times 4) + (3 \times 4)$", r"$(10 \times 4) + 3$", r"$10 \times 4 \times 3$", r"$10 + 3 + 4$"],
        "bonne": 0,
        "explication": r"""1. **La grande partie** : $10$ colonnes de $4$ jetons font $10 \times 4 = 40$ jetons (figure).
2. **La petite partie** : $3$ colonnes de $4$ jetons font $3 \times 4 = 12$ jetons.
3. **Réunir** : $40 + 12 = 52$ ; couper la collection ne change pas le nombre de jetons, $13 \times 4 = 52$.

::: resultat
Le bon calcul est $(10 \times 4) + (3 \times 4)$ : $40 + 12 = 52$ jetons.
:::

::: attention Erreur fréquente
Ajouter $3$ au lieu de $3 \times 4$ : les $3$ colonnes ont chacune $4$ jetons, elles en comptent $12$.
:::""",
        "figure_corrige": "s1_corrige",
    },
    {
        "id": "s2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Dizaines, puis unités",
        "partie": _P[1],
        "enonce": r"$32 \times 3 = (30 \times 3) + (2 \times 3) = 96$.",
        "reponse": True,
        "explication": r"""1. **Séparer** : $32 = 30 + 2$, des dizaines et des unités (figure).
2. **Multiplier chaque partie** : $30 \times 3 = 90$ et $2 \times 3 = 6$.
3. **Réunir** : $90 + 6 = 96$.

::: resultat
Vrai : $32 \times 3 = 96$.
:::

::: attention Erreur fréquente
S'arrêter aux dizaines : $30 \times 3 = 90$ n'est que la première partie, il faut ajouter $2 \times 3$.
:::""",
        "figure_corrige": "s2_corrige",
    },
    {
        "id": "s3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Quatre produits",
        "partie": _P[1],
        "enonce": r"Associer chaque produit à son résultat.",
        "gauche": [r"$33 \times 5$", r"$14 \times 8$", r"$44 \times 2$", r"$31 \times 3$"],
        "droite": [r"$165$", r"$112$", r"$88$", r"$93$"],
        "explication": r"""1. **Séparer chaque nombre** : $33 = 30 + 3$ ; $14 = 10 + 4$ ; $44 = 40 + 4$ ; $31 = 30 + 1$ (figure).
2. **Multiplier et réunir** : $150 + 15 = 165$ ; $80 + 32 = 112$ ; $80 + 8 = 88$ ; $90 + 3 = 93$.
3. **Contrôler** : $33 \times 5$ est entre $30 \times 5 = 150$ et $40 \times 5 = 200$ ; $165$ est bien entre les deux.

::: resultat
$33 \times 5$ : $165$ ; $14 \times 8$ : $112$ ; $44 \times 2$ : $88$ ; $31 \times 3$ : $93$.
:::

::: attention Erreur fréquente
Ne pas multiplier les unités : pour $33 \times 5$, on trouverait $150 + 3 = 153$ au lieu de $165$.
:::""",
        "figure_corrige": "s3_corrige",
    },
    {
        "id": "s4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Toute la quantité",
        "partie": _P[1],
        "enonce": r"Pour $38 \times 2$, Léo calcule $(30 \times 2) + 8$ et trouve $68$. Son résultat est juste.",
        "reponse": False,
        "explication": r"""1. **Séparer** : $38 = 30 + 8$ ; les $8$ unités aussi sont prises $2$ fois (figure).
2. **Multiplier chaque partie** : $30 \times 2 = 60$ et $8 \times 2 = 16$.
3. **Réunir** : $60 + 16 = 76$ ; Léo a ajouté $8$ sans le multiplier.

::: resultat
Faux : $38 \times 2 = 76$.
:::

::: attention Erreur fréquente
Ajouter le chiffre des unités au lieu de le multiplier : la petite partie compte autant de fois que la grande.
:::""",
        "figure_corrige": "s4_corrige",
    },
    {
        "id": "s5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le petit facteur devant",
        "partie": _P[2],
        "enonce": r"On calcule $5 \times 29$. Cocher les affirmations justes.",
        "choix": [r"$5 \times 29 = 29 \times 5$.",
                  r"$5 \times 29 = (5 \times 20) + (5 \times 9)$.",
                  r"Le produit vaut $145$.",
                  r"$5 \times 29 = (5 \times 20) + 9$.",
                  r"On ne peut pas décomposer, car $5$ est écrit en premier."],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **L'ordre ne change rien** : $5 \times 29 = 29 \times 5$ ; on décompose $29 = 20 + 9$ comme d'habitude (figure).
2. **Multiplier chaque partie** : $5 \times 20 = 100$ et $5 \times 9 = 45$.
3. **Réunir** : $100 + 45 = 145$ ; les $9$ unités sont prises $5$ fois, pas une seule.

::: resultat
Justes : $5 \times 29 = 29 \times 5$ ; $5 \times 29 = (5 \times 20) + (5 \times 9)$ ; le produit vaut $145$.
:::

::: attention Erreur fréquente
Croire qu'on ne décompose que le nombre écrit en premier : on décompose le nombre à deux chiffres, où qu'il soit écrit.
:::""",
        "figure_corrige": "s5_corrige",
    },
    # ================================================================ quiz 2 : choisir, vérifier, résoudre
    {
        "id": "t1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Une méthode courte",
        "partie": _P[3],
        "enonce": r"Pour $60 \times 5$, inutile de décomposer : $6 \times 5 = 30$, donc $60 \times 5 = 300$.",
        "reponse": True,
        "explication": r"""1. **Voir les dizaines** : $60$, c'est $6$ dizaines ; on prend $5$ fois $6$ dizaines (figure).
2. **La table** : $6 \times 5 = 30$, donc $30$ dizaines.
3. **Convertir** : $30$ dizaines font $300$ ; pas besoin de couper $60$.

::: resultat
Vrai : $60 \times 5 = 300$.
:::

::: attention Erreur fréquente
Décomposer même quand ce n'est pas utile : avec des dizaines entières, la table suffit.
:::""",
        "figure_corrige": "t1_corrige",
    },
    {
        "id": "t2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Encadrer le produit",
        "partie": _P[4],
        "enonce": r"Sans calculer exactement, entre quels nombres se trouve $27 \times 3$ ?",
        "choix": [r"Entre $60$ et $90$.", r"Entre $30$ et $60$.", r"Entre $600$ et $900$.", r"Entre $20$ et $30$."],
        "bonne": 0,
        "explication": r"""1. **Encadrer $27$** : $27$ est entre $20$ et $30$ (figure).
2. **Multiplier les bornes** : $20 \times 3 = 60$ et $30 \times 3 = 90$.
3. **Conclure** : $27 \times 3$ est entre $60$ et $90$ ; en effet, $27 \times 3 = 81$.

::: resultat
$27 \times 3$ est entre $60$ et $90$.
:::

::: attention Erreur fréquente
S'arrêter à l'encadrement de $27$, entre $20$ et $30$ : il faut aussi multiplier les bornes par $3$.
:::""",
        "figure_corrige": "t2_corrige",
    },
    {
        "id": "t3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Un problème de cartons",
        "partie": _P[5],
        "enonce": r"Une librairie reçoit $6$ cartons de $15$ livres. Remettre dans l'ordre les étapes pour trouver le nombre de livres.",
        "etapes": [r"Repérer les groupes : $6$ cartons de $15$ livres chacun.",
                   r"Écrire le produit $6 \times 15$ pour les $6$ cartons.",
                   r"Décomposer $15$ en $10 + 5$ et prendre $6$ fois chaque partie.",
                   r"Réunir : $60 + 30 = 90$ livres en tout."],
        "explication": r"""1. **Repérer et écrire** : $6$ cartons de $15$ livres, c'est $6 \times 15$ (figure).
2. **Décomposer** : $15 = 10 + 5$, puis $6 \times 10 = 60$ et $6 \times 5 = 30$.
3. **Réunir et contrôler** : $60 + 30 = 90$ livres ; $6 \times 15$ est bien entre $6 \times 10 = 60$ et $6 \times 20 = 120$.

::: resultat
Repérer ; écrire le produit ; décomposer ; réunir : $6 \times 15 = 90$ livres.
:::

::: attention Erreur fréquente
Additionner les nombres de l'énoncé, $6 + 15 = 21$ : il y a $6$ groupes de $15$, c'est une multiplication.
:::""",
        "figure_corrige": "t3_corrige",
    },
    {
        "id": "t4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Choisir la coupure",
        "partie": _P[3],
        "enonce": r"Pour calculer $39 \times 4$, la coupure $39 = 20 + 19$ est la plus pratique.",
        "reponse": False,
        "explication": r"""1. **Tester la coupure** : avec $20 + 19$, il faudrait calculer $19 \times 4$, qui n'est pas dans la table (figure).
2. **Dizaines et unités** : $39 = 30 + 9$ ; $30 \times 4 = 120$ et $9 \times 4 = 36$, deux calculs faciles.
3. **Réunir** : $120 + 36 = 156$ ; la coupure en dizaines et unités est la plus pratique.

::: resultat
Faux : on coupe $39$ en $30 + 9$, et $39 \times 4 = 156$.
:::

::: attention Erreur fréquente
Prendre n'importe quelle coupure juste : $20 + 19$ ne donne pas un faux résultat, mais laisse un calcul difficile ; dizaines et unités utilisent la table.
:::""",
        "figure_corrige": "t4_corrige",
    },
    {
        "id": "t5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Caisses et bouteilles",
        "partie": _P[5],
        "enonce": r"Un magasin reçoit $9$ caisses de $26$ bouteilles et $3$ bouteilles seules. Combien de bouteilles reçoit-il en tout ?",
        "figure": "t5_enonce",
        "nature": "nombre",
        "reponses": ["237"],
        "acceptees": ["237"],
        "refusees": ["186", "234"],
        "placeholder": "nombre",
        "unite": "bouteilles",
        "explication": r"""1. **Les caisses** : $9 \times 26$ ; on sépare $26 = 20 + 6$ (figure).
2. **Multiplier et réunir** : $9 \times 20 = 180$ et $9 \times 6 = 54$, donc $180 + 54 = 234$ bouteilles dans les caisses.
3. **Ajouter les bouteilles seules** : $234 + 3 = 237$ ; contrôle : $9 \times 26$ est entre $9 \times 20 = 180$ et $9 \times 30 = 270$.

::: resultat
Le magasin reçoit $237$ bouteilles en tout.
:::

::: attention Erreur fréquente
Ne pas multiplier les unités : $180 + 6 = 186$ ; les $6$ bouteilles comptent dans chacune des $9$ caisses.
:::""",
        "figure_corrige": "t5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Décomposer pour multiplier",
        "intro": "Couper une collection en deux parties, multiplier les dizaines puis les unités, et réunir les deux produits.",
        "duree": 8,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("s1", "s2", "s3", "s4", "s5")],
    },
    {
        "titre": "Choisir, vérifier, résoudre",
        "intro": "Choisir une coupure pratique, encadrer le produit pour le vérifier et résoudre des problèmes de groupes.",
        "duree": 8,
        "parties": _P[3:6],
        "questions": [_Q[i] for i in ("t1", "t2", "t3", "t4", "t5")],
    },
]}
