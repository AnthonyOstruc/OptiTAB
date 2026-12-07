# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Résoudre en deux étapes » (CE1, notion 385).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12). Format album du CE1 : énoncés courts, une image par question.
Figures : figures/figures.py (histoire en deux temps : départ → milieu → fin, le changement écrit au-dessus de chaque
flèche ; schéma en barres du tout et de ses trois parties ; objets au même prix avec leur étiquette et le billet ;
au corrigé, les nombres trouvés en vert et les calculs de chaque étape).
Vérifications : verif_quiz.py (chaque étape recalculée à partir de l'énoncé ; nombres du milieu et de la fin relus
dans les figures ; erreurs des élèves retrouvées : répondre avec l'étape 1, repartir du départ, oublier une partie).
Parties = sections 1 à 4 du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:4].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Une histoire en deux temps",
    "Calculer chaque étape",
    "Plusieurs parties dans un tout",
    "Acheter plusieurs objets",
]

_CHAPITRE = {
    "notion": 385,
    "titre": "Résoudre en deux étapes",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : deux changements, l'un après l'autre
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Deux changements",
        "partie": _P[0],
        "enonce": r"Sami a $36$ billes. Il en gagne $19$, puis il en perd $23$. Combien a-t-il de billes à la fin ?",
        "figure": "c1_enonce",
        "choix": [r"$32$", r"$55$", r"$17$", r"$13$"],
        "bonne": 0,
        "explication": r"""1. **Dessiner l'histoire** : deux changements, l'un après l'autre (figure).
2. **Étape 1** : il gagne : $36 + 19 = 55$ ; c'est le nombre du milieu.
3. **Étape 2** : il perd, en partant de $55$ : $55 - 23 = 32$.

::: resultat
Sami a $32$ billes à la fin.
:::

::: attention Erreur fréquente
Répondre $55$, le nombre de l'étape 1 : il reste encore l'étape 2 à faire.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Calculer chaque étape",
        "partie": _P[1],
        "enonce": r"Yanis a $44$ cartes. Il en donne $16$, puis il en reçoit $30$. À la fin, il a $58$ cartes.",
        "figure": "c2_enonce",
        "reponse": True,
        "explication": r"""1. **Étape 1** : il donne : $44 - 16 = 28$ (figure).
2. **Étape 2** : il reçoit, en partant de $28$ : $28 + 30 = 58$.
3. **Vérifier à l'envers** : $58 - 30 = 28$ : on retrouve le nombre du milieu.

::: resultat
Vrai : Yanis a $58$ cartes à la fin.
:::

::: attention Erreur fréquente
S'arrêter à $28$ : c'est seulement l'étape 1, il faut encore ajouter les cartes reçues.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Quatre histoires",
        "partie": _P[1],
        "enonce": r"Associer chaque histoire à son nombre de la fin.",
        "figure": "c3_enonce",
        "gauche": [r"Histoire E", r"Histoire F", r"Histoire G", r"Histoire H"],
        "droite": [r"$27$", r"$34$", r"$57$", r"$23$"],
        "explication": r"""1. **Étape 1** : E : $20 + 15 = 35$ ; F : $40 - 12 = 28$ ; G : $25 + 18 = 43$ ; H : $50 - 20 = 30$ (figure).
2. **Étape 2** : E : $35 - 8 = 27$ ; F : $28 + 6 = 34$ ; G : $43 + 14 = 57$ ; H : $30 - 7 = 23$.
3. **Associer** : chaque histoire va avec le nombre trouvé à l'étape 2.

::: resultat
E : $27$ ; F : $34$ ; G : $57$ ; H : $23$.
:::

::: attention Erreur fréquente
Chercher le nombre du milieu ($35$, $28$, $43$ ou $30$) dans la liste : la fin arrive après l'étape 2.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Repartir du milieu",
        "partie": _P[1],
        "enonce": r"Un fleuriste a $60$ roses. Il en vend $24$, puis il en reçoit $15$. Pour l'étape 2, il calcule $60 + 15$.",
        "figure": "c4_enonce",
        "reponse": False,
        "explication": r"""1. **Étape 1** : il vend : $60 - 24 = 36$ ; c'est le nombre du milieu (figure).
2. **Étape 2** : on part de ce nombre, pas du départ : $36 + 15$.
3. **Calculer** : $36 + 15 = 51$ roses.

::: resultat
Faux : l'étape 2, c'est $36 + 15 = 51$.
:::

::: attention Erreur fréquente
Repartir du nombre de départ ($60$) : à l'étape 2, on part toujours du nombre trouvé à l'étape 1.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Vérifier chaque phrase",
        "partie": _P[0],
        "enonce": r"Noé a $32$ autocollants. Il en reçoit $14$, puis il en donne $25$. Cocher les phrases justes.",
        "figure": "c5_enonce",
        "choix": [r"Étape 1 : $32 + 14 = 46$ autocollants.", r"Étape 2 : $46 - 25 = 21$ autocollants.",
                  r"À la fin, Noé a $21$ autocollants.", r"À la fin, Noé a $46$ autocollants.",
                  r"Étape 2 : $32 - 25 = 7$ autocollants."],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Étape 1** : il reçoit : $32 + 14 = 46$ ; c'est le nombre du milieu (figure).
2. **Étape 2** : il donne, en partant de $46$ : $46 - 25 = 21$.
3. **Les autres** : $46$ est le nombre du milieu, pas celui de la fin ; et $32 - 25$ repart du départ.

::: resultat
Justes : Étape 1 : $32 + 14 = 46$ autocollants ; Étape 2 : $46 - 25 = 21$ autocollants ; À la fin, Noé a $21$ autocollants.
:::

::: attention Erreur fréquente
Cocher « $46$ autocollants à la fin » : c'est le nombre de l'étape 1, la réponse vient après l'étape 2.
:::""",
        "figure_corrige": "c5_corrige",
    },
    # ================================================================ quiz 2 : des parties dans un tout, des achats
    {
        "id": "d1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Des parties dans un tout",
        "partie": _P[2],
        "enonce": r"Une boîte a $100$ feutres : $35$ rouges, $28$ bleus, les autres verts. Il y a $65$ feutres verts.",
        "figure": "d1_enonce",
        "reponse": False,
        "explication": r"""1. **Réunir d'abord** les parties connues : $35 + 28 = 63$ feutres (figure).
2. **Enlever au tout** : $100 - 63 = 37$.
3. **Vérifier** : $37 + 63 = 100$ : on retrouve le tout.

::: resultat
Faux : il y a $37$ feutres verts.
:::

::: attention Erreur fréquente
Enlever seulement les rouges ($100 - 35 = 65$) : on oublie les bleus.
:::""",
        "figure_corrige": "d1_corrige",
    },
    {
        "id": "d2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Ce qui reste à faire",
        "partie": _P[2],
        "enonce": r"Un album a $90$ pages. Ali en colorie $24$ lundi et $31$ mardi. Combien de pages reste-t-il à colorier ?",
        "figure": "d2_enonce",
        "choix": [r"$35$", r"$55$", r"$66$", r"$59$"],
        "bonne": 0,
        "explication": r"""1. **Réunir d'abord** les pages coloriées : $24 + 31 = 55$ (figure).
2. **Enlever au tout** : $90 - 55 = 35$.
3. **Vérifier** : $35 + 55 = 90$.

::: resultat
Il reste $35$ pages à colorier.
:::

::: attention Erreur fréquente
Répondre $55$ : c'est le nombre de l'étape 1, les pages déjà coloriées.
:::""",
        "figure_corrige": "d2_corrige",
    },
    {
        "id": "d3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Trois étapes pour la monnaie",
        "partie": _P[3],
        "enonce": r"J'achète $3$ cahiers à $4$ € et une règle à $3$ €. Je paie avec un billet de $20$ €. Ranger les étapes.",
        "figure": "d3_enonce",
        "etapes": [r"Les cahiers : $3 \times 4 = 12$ €.",
                   r"Ajouter la règle : $12 + 3 = 15$ €.",
                   r"La monnaie : $20 - 15 = 5$ €.",
                   r"Vérifier : $15 + 5 = 20$ €."],
        "explication": r"""1. **Étape 1** : $3$ cahiers au même prix : une multiplication, $3 \times 4 = 12$ € (figure).
2. **Étape 2** : on ajoute la règle : $12 + 3 = 15$ €.
3. **Étape 3** : la monnaie : $20 - 15 = 5$ € ; vérification : $15 + 5 = 20$.

::: resultat
Les cahiers ($12$ €), puis la règle ($15$ €), puis la monnaie ($5$ €), puis la vérification.
:::

::: attention Erreur fréquente
Enlever tout de suite un prix au billet ($20 - 4$) : il faut d'abord savoir combien on paie en tout.
:::""",
        "figure_corrige": "d3_corrige",
    },
    {
        "id": "d4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Une multiplication, puis une addition",
        "partie": _P[3],
        "enonce": r"J'achète $5$ glaces à $3$ € chacune et un jus à $4$ €. Je paie $19$ €.",
        "figure": "d4_enonce",
        "reponse": True,
        "explication": r"""1. **Étape 1** : $5$ glaces au même prix : $5 \times 3 = 15$ € (figure).
2. **Étape 2** : on ajoute le jus : $15 + 4 = 19$ €.
3. **Vérifier** : $19 - 4 = 15$, et $15$ €, c'est bien $5$ fois $3$ €.

::: resultat
Vrai : je paie $19$ €.
:::

::: attention Erreur fréquente
Ajouter les deux prix sans multiplier ($3 + 4 = 7$ €) : il y a $5$ glaces, pas une seule.
:::""",
        "figure_corrige": "d4_corrige",
    },
    {
        "id": "d5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "La monnaie",
        "partie": _P[3],
        "enonce": r"Une classe achète $4$ ballons à $9$ € chacun. Elle paie avec un billet de $50$ €. Combien d'euros lui rend-on ?",
        "figure": "d5_enonce",
        "nature": "nombre",
        "reponses": ["14"],
        "acceptees": ["14"],
        "refusees": ["36", "37", "41"],
        "unite": "€",
        "placeholder": "nombre",
        "explication": r"""1. **Étape 1** : le prix des ballons : $4 \times 9 = 36$ € (figure).
2. **Étape 2** : la monnaie : $50 - 36 = 14$ €.
3. **Vérifier** : $36 + 14 = 50$ : on retrouve le billet.

::: resultat
On lui rend $14$ €.
:::

::: attention Erreur fréquente
Répondre $36$ : c'est le prix des ballons, trouvé à l'étape 1 ; la question demande la monnaie.
:::""",
        "figure_corrige": "d5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Deux étapes, l'une après l'autre",
        "intro": "Trouver le nombre du milieu, puis s'en servir pour répondre ; vérifier la dernière étape à l'envers.",
        "duree": 6,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    {
        "titre": "Des parties et des achats",
        "intro": "Réunir les parties connues avant d'enlever au tout ; acheter plusieurs objets : une multiplication, puis la suite.",
        "duree": 6,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("d1", "d2", "d3", "d4", "d5")],
    },
]}
