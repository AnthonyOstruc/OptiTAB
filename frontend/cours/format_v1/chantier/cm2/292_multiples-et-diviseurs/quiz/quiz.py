# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Multiples et diviseurs » (CM2, notion 292).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (sachets et équipes, demi-droite des multiples, critères, paires de diviseurs, perles,
deux rythmes sur une même ligne).
Vérifications : verif_quiz.py (divisions et restes recalculés, critères testés, listes de diviseurs et de multiples
communs recalculées, ordre unique, appariement unique, éléments des figures relus).
Parties = sections I à VI du cours (cours_*.txt) ; quiz _P[0:3] et _P[3:6].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Des groupes sans reste",
    "Les multiples d'un nombre",
    "Trois tests sur le chiffre des unités",
    "Trouver tous les diviseurs",
    "Des diviseurs communs",
    "Des multiples communs",
]

_CHAPITRE = {
    "notion": 292,
    "titre": "Multiples et diviseurs",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : multiples, diviseurs, critères
    {
        "id": "e1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Des sachets de bonbons",
        "partie": _P[0],
        "enonce": r"On range $35$ bonbons dans des sachets de $7$ bonbons, sans reste (figure). Quelle phrase est juste ?",
        "figure": "e1_enonce",
        "choix": [r"$35$ est un multiple de $7$.", r"$35$ est un diviseur de $7$.", r"$7$ est un multiple de $35$.", r"$5$ est un multiple de $35$."],
        "bonne": 0,
        "explication": r"""1. **Écrire le produit** : $5$ sachets de $7$ bonbons : $5 \times 7 = 35$, sans reste (figure).
2. **Employer les mots** : $35$ est dans la table de $7$ : $35$ est un **multiple** de $7$, et $7$ est un **diviseur** de $35$.
3. **Contrôler le sens** : les multiples de $35$ sont $0$, $35$, $70$, $105$… : ni $7$ ni $5$ n'en font partie.

::: resultat
$35$ est un multiple de $7$ (et $7$ est un diviseur de $35$).
:::

::: attention Erreur fréquente
Inverser les mots : $7$ **divise** $35$, mais $35$ n'est pas un diviseur de $7$.
:::""",
        "figure_corrige": "e1_corrige",
    },
    {
        "id": "e2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Des équipes de six",
        "partie": _P[0],
        "enonce": r"On forme des équipes de $6$ avec $38$ élèves (figure). Comme $38 = 6 \times 6 + 2$, on peut dire que $6$ est un diviseur de $38$.",
        "figure": "e2_enonce",
        "reponse": False,
        "explication": r"""1. **Faire le partage** : $6$ équipes de $6$ élèves, soit $36$ élèves ; il reste $2$ élèves (figure).
2. **Regarder le reste** : $38 = 6 \times 6 + 2$ : le reste $2$ n'est pas nul.
3. **Conclure** : un diviseur permet un partage sans reste ; $38$ est entre $6 \times 6 = 36$ et $6 \times 7 = 42$, donc $6$ ne divise pas $38$.

::: resultat
Faux : il reste $2$ élèves, donc $6$ n'est pas un diviseur de $38$.
:::

::: attention Erreur fréquente
Se contenter d'un partage « presque juste » : dès qu'il reste quelque chose, le nombre n'est pas un diviseur.
:::""",
        "figure_corrige": "e2_corrige",
    },
    {
        "id": "e3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le multiple suivant",
        "partie": _P[1],
        "enonce": r"Quel est le plus petit multiple de $7$ qui est plus grand que $60$ ?",
        "nature": "nombre",
        "reponses": ["63"],
        "acceptees": ["63"],
        "refusees": ["61", "56", "67", "70"],
        "placeholder": "nombre",
        "explication": r"""1. **Encadrer $60$ dans la table de $7$** : $7 \times 8 = 56$ et $7 \times 9 = 63$ (figure).
2. **Comparer** : $56 < 60 < 63$ : $56$ est trop petit ; $63$ est le premier multiple de $7$ après $60$.
3. **Contrôler** : $61$ et $62$, entre $60$ et $63$, ne sont pas dans la table de $7$.

::: resultat
Le plus petit multiple de $7$ plus grand que $60$ est $63$.
:::

::: attention Erreur fréquente
Ajouter $7$ à $60$ (on trouve $67$) : $60$ n'est pas un multiple de $7$ ; il faut partir de la table : $7 \times 9 = 63$.
:::""",
        "figure_corrige": "e3_corrige",
    },
    {
        "id": "e4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Par 2 ou par 5 ?",
        "partie": _P[2],
        "enonce": r"Le nombre $2\,735$ est divisible par $5$ mais pas par $2$.",
        "reponse": True,
        "explication": r"""1. **Lire le chiffre des unités** : $2\,735$ finit par $5$ (figure).
2. **Le test de $5$** : le chiffre des unités doit être $0$ ou $5$ : c'est le cas, $2\,735$ est divisible par $5$.
3. **Le test de $2$** : il faudrait $0$, $2$, $4$, $6$ ou $8$ ; $5$ n'en fait pas partie : $2\,735$ est impair, il n'est pas divisible par $2$.

::: resultat
Vrai : $2\,735$ est divisible par $5$, mais pas par $2$.
:::

::: attention Erreur fréquente
Regarder le premier chiffre ($2$) au lieu du dernier : pour $2$, $5$ et $10$, c'est le chiffre des **unités** qui décide.
:::""",
        "figure_corrige": "e4_corrige",
    },
    {
        "id": "e5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Les tests du chiffre des unités",
        "partie": _P[2],
        "enonce": r"Cocher les affirmations justes.",
        "choix": [r"$1\,260$ est divisible par $10$.",
                  r"$846$ est divisible par $5$.",
                  r"$26$ finit par $6$, donc $26$ est divisible par $6$.",
                  r"$705$ est divisible par $5$.",
                  r"Un nombre divisible par $10$ est toujours divisible par $5$."],
        "bonnes": [0, 3, 4],
        "explication": r"""1. **Appliquer les tests** : par $10$, le chiffre des unités est $0$ ; par $5$, il est $0$ ou $5$ : $1\,260$ et $705$ conviennent, $846$ (qui finit par $6$) non (figure).
2. **Pas de test pour $6$** : le chiffre des unités ne suffit pas ; on calcule : $26 = 6 \times 4 + 2$, il reste $2$.
3. **Par $10$, donc par $5$** : un nombre divisible par $10$ finit par $0$, et $0$ est aussi accepté par le test de $5$.

::: resultat
Justes : $1\,260$ est divisible par $10$ ; $705$ est divisible par $5$ ; un nombre divisible par $10$ est toujours divisible par $5$.
:::

::: attention Erreur fréquente
Utiliser le chiffre des unités pour $6$ (ou $3$, $4$, $7$…) : ce test ne marche que pour $2$, $5$ et $10$.
:::""",
        "figure_corrige": "e5_corrige",
    },
    # ================================================================ quiz 2 : tous les diviseurs, diviseurs et multiples communs
    {
        "id": "f1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Les diviseurs de 28",
        "partie": _P[3],
        "enonce": r"Le nombre $28$ a exactement six diviseurs.",
        "reponse": True,
        "explication": r"""1. **Chercher par paires, dans l'ordre** : $28 = 1 \times 28 = 2 \times 14 = 4 \times 7$ ; $3$, $5$ et $6$ laissent un reste (figure).
2. **S'arrêter** : avec $7$, on retrouve la paire $7 \times 4$, déjà écrite.
3. **Compter** : $1$ ; $2$ ; $4$ ; $7$ ; $14$ ; $28$ : six diviseurs.

::: resultat
Vrai : $28$ a exactement six diviseurs : $1$ ; $2$ ; $4$ ; $7$ ; $14$ ; $28$.
:::

::: attention Erreur fréquente
N'écrire qu'un nombre de chaque paire (oublier $14$, par exemple) : chaque produit exact donne **deux** diviseurs.
:::""",
        "figure_corrige": "f1_corrige",
    },
    {
        "id": "f2",
        "type": "associer",
        "niveau": "Découverte",
        "theme": "Des diviseurs à retrouver",
        "partie": _P[3],
        "enonce": r"Associer chaque nombre à la liste de ses diviseurs autres que $1$ et lui-même.",
        "gauche": [r"$14$", r"$15$", r"$16$", r"$21$"],
        "droite": [r"$2$ ; $7$", r"$3$ ; $5$", r"$2$ ; $4$ ; $8$", r"$3$ ; $7$"],
        "explication": r"""1. **Chercher les paires** : $14 = 2 \times 7$ ; $15 = 3 \times 5$ ; $16 = 2 \times 8 = 4 \times 4$ ; $21 = 3 \times 7$ (figure).
2. **Écarter les listes impossibles** : $2$ ne divise ni $15$ ni $21$ (ils sont impairs) ; $3$ ne divise ni $14$ ni $16$.
3. **Associer** : $14$ avec $2$ ; $7$ — $15$ avec $3$ ; $5$ — $16$ avec $2$ ; $4$ ; $8$ — $21$ avec $3$ ; $7$.

::: resultat
$14$ : $2$ ; $7$. $15$ : $3$ ; $5$. $16$ : $2$ ; $4$ ; $8$. $21$ : $3$ ; $7$.
:::

::: attention Erreur fréquente
Associer $21$ et $2$ ; $7$ parce que $7$ divise $21$ : tous les nombres de la liste doivent être des diviseurs, et $2$ ne divise pas $21$.
:::""",
        "figure_corrige": "f2_corrige",
    },
    {
        "id": "f3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Les colliers de Maé",
        "partie": _P[4],
        "enonce": r"Maé a $30$ perles bleues et $45$ perles blanches (figure). Elle veut faire le plus grand nombre possible de colliers identiques en utilisant toutes les perles. Remettre son raisonnement dans l'ordre.",
        "figure": "f3_enonce",
        "etapes": [
            r"Les diviseurs de $30$ sont $1$ ; $2$ ; $3$ ; $5$ ; $6$ ; $10$ ; $15$ ; $30.$",
            r"Parmi eux, ceux qui divisent aussi $45$ sont $1$ ; $3$ ; $5$ ; $15.$",
            r"Le plus grand diviseur commun est $15$ : Maé peut faire $15$ colliers.",
            r"Chaque collier a $30 \div 15 = 2$ perles bleues et $45 \div 15 = 3$ perles blanches.",
            r"Vérification : $15 \times 2 = 30$ et $15 \times 3 = 45.$",
        ],
        "explication": r"""1. **Partager chaque collection** : le nombre de colliers doit diviser $30$ **et** $45$ ; on écrit les diviseurs de $30$, puis on garde ceux qui divisent aussi $45$ (figure).
2. **Choisir le plus grand** : les diviseurs communs sont $1$ ; $3$ ; $5$ ; $15$ : au plus $15$ colliers.
3. **Composer et vérifier** : $30 \div 15 = 2$ et $45 \div 15 = 3$ ; $15 \times 2 = 30$ et $15 \times 3 = 45$ : toutes les perles sont utilisées.

::: resultat
Diviseurs de $30$, puis diviseurs communs avec $45$, puis le plus grand ($15$ colliers), puis la composition ($2$ bleues et $3$ blanches), puis la vérification.
:::

::: attention Erreur fréquente
Partager le total : $30 + 45 = 75$ se partage en $25$, mais $25$ ne divise pas $30$ ; il faut que **chaque** collection se partage sans reste.
:::""",
        "figure_corrige": "f3_corrige",
    },
    {
        "id": "f4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Le car et la navette",
        "partie": _P[5],
        "enonce": r"Un car part toutes les $4\ \text{min}$ et une navette toutes les $10\ \text{min}$. Ils partent ensemble à midi. Ils repartent ensemble pour la première fois $40\ \text{min}$ plus tard.",
        "reponse": False,
        "explication": r"""1. **Les départs du car** : les multiples de $4$ : $4$ ; $8$ ; $12$ ; $16$ ; $20$ ; $24$… (figure).
2. **Les départs de la navette** : les multiples de $10$ : $10$ ; $20$ ; $30$ ; $40$…
3. **Le premier multiple commun** : $20$ est dans les deux listes, avant $40$ : ils repartent ensemble $20\ \text{min}$ après midi.

::: resultat
Faux : ils repartent ensemble pour la première fois $20\ \text{min}$ plus tard ; $40$ est un multiple commun, mais pas le plus petit.
:::

::: attention Erreur fréquente
Multiplier les deux durées ($4 \times 10 = 40$) : on trouve un multiple commun, mais pas forcément le premier.
:::""",
        "figure_corrige": "f4_corrige",
    },
    {
        "id": "f5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Deux frises",
        "partie": _P[5],
        "enonce": r"Deux frises commencent au même bord. L'une répète un motif de $8\ \text{cm}$, l'autre un motif de $12\ \text{cm}$. Sur $100\ \text{cm}$, combien de fois les deux motifs se terminent-ils exactement au même endroit ?",
        "nature": "nombre",
        "reponses": ["4"],
        "acceptees": ["4"],
        "refusees": ["24", "1", "12", "8"],
        "placeholder": "nombre de fois",
        "explication": r"""1. **Les fins de motif** : pour la première frise, les multiples de $8$ ; pour la seconde, les multiples de $12$ (figure).
2. **Le premier multiple commun** : $8$, $16$ non ; $24 = 12 \times 2$ oui : les motifs se terminent ensemble tous les $24\ \text{cm}$.
3. **Compter jusqu'à $100\ \text{cm}$** : $24$ ; $48$ ; $72$ ; $96$ ; le suivant, $120$, dépasse $100$ : cela fait $4$ fois.

::: resultat
Les deux motifs se terminent $4$ fois au même endroit : à $24$, $48$, $72$ et $96\ \text{cm}$.
:::

::: attention Erreur fréquente
Répondre $24$ : c'est la longueur du premier rendez-vous ; la question demande **combien de fois** cela arrive sur $100\ \text{cm}$.
:::""",
        "figure_corrige": "f5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Multiples, diviseurs et tests",
        "intro": "Employer les mots multiple et diviseur, reconnaître un partage sans reste, trouver un multiple et utiliser les tests de 2, 5 et 10.",
        "duree": 6,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("e1", "e2", "e3", "e4", "e5")],
    },
    {
        "titre": "Diviseurs et multiples communs",
        "intro": "Trouver tous les diviseurs d'un nombre par paires, partager deux collections avec des diviseurs communs et trouver des rendez-vous avec des multiples communs.",
        "duree": 6,
        "parties": _P[3:6],
        "questions": [_Q[i] for i in ("f1", "f2", "f3", "f4", "f5")],
    },
]}
