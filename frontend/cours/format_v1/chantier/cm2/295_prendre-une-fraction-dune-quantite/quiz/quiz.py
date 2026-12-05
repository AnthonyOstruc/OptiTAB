# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Prendre une fraction d'une quantité » (CM2, notion 295).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (barres partagées selon le dénominateur avec la valeur d'une part, morceaux répétés,
moitié d'un nombre impair, barre « du reste » sous la barre du tout, tableaux de calculs).
Vérifications : verif_quiz.py (chaque fraction d'une quantité recalculée : division par le dénominateur puis
multiplication par le numérateur ; touts retrouvés ; restes ; ordre unique ; appariement unique ; barres relues).
Parties = sections I à VI du cours (cours_*.txt) ; quiz _P[0:3] et _P[3:6].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Partager le tout, puis prendre des parts",
    "Une fraction d'une grandeur",
    "Multiplier une fraction par un entier",
    "Des relations utiles",
    "Un reste ou le tout ?",
    "Résoudre un problème",
]

_CHAPITRE = {
    "notion": 295,
    "titre": "Prendre une fraction d'une quantité",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : une fraction d'une quantité ou d'une grandeur
    {
        "id": "k1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Des perles en septièmes",
        "partie": _P[0],
        "enonce": r"Combien font les $\dfrac{4}{7}$ de $42$ perles ?",
        "choix": [r"$24$ perles", r"$6$ perles", r"$4$ perles", r"$38$ perles"],
        "bonne": 0,
        "explication": r"""1. **Partager selon le dénominateur** : on fait $7$ parts égales : $42 \div 7 = 6$ perles par part (figure).
2. **Prendre selon le numérateur** : on prend $4$ parts : $6 \times 4 = 24$ perles.
3. **Contrôler** : $\dfrac{4}{7}$ est plus petit que $1$, donc on trouve moins que les $42$ perles ; les $3$ parts restantes font $18$ perles, et $24 + 18 = 42$.

::: resultat
Les $\dfrac{4}{7}$ de $42$ perles font $24$ perles.
:::

::: attention Erreur fréquente
S'arrêter après le partage ($6$ perles) : ce n'est qu'**une** part ; il faut en prendre $4$.
:::""",
        "figure_corrige": "k1_corrige",
    },
    {
        "id": "k2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Trois dixièmes d'heure",
        "partie": _P[1],
        "enonce": r"Les $\dfrac{3}{10}$ d'une heure font $30$ minutes.",
        "reponse": False,
        "explication": r"""1. **Écrire le tout dans la bonne unité** : une heure, c'est $60$ minutes (figure).
2. **Un dixième** : $60 \div 10 = 6$ minutes.
3. **Trois dixièmes** : $6 \times 3 = 18$ minutes.

::: resultat
Faux : les $\dfrac{3}{10}$ d'une heure font $18$ minutes.
:::

::: attention Erreur fréquente
Lire « $3$ dixièmes » comme « $30$ minutes » : on partage les $60$ minutes en $10$, une heure ne compte pas $100$ minutes.
:::""",
        "figure_corrige": "k2_corrige",
    },
    {
        "id": "k3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Une fraction de deux kilos",
        "partie": _P[1],
        "enonce": r"Combien de grammes font les $\dfrac{7}{10}$ de $2\ \text{kg}$ de farine ?",
        "nature": "nombre",
        "reponses": ["1400"],
        "acceptees": ["1400", "1 400"],
        "refusees": ["14", "200", "600", "140"],
        "placeholder": "nombre",
        "unite": "g",
        "explication": r"""1. **Changer d'unité** : $2\ \text{kg}$, c'est $2\,000\ \text{g}$ (figure).
2. **Un dixième** : $2\,000 \div 10 = 200\ \text{g}$.
3. **Sept dixièmes** : $200 \times 7 = 1\,400\ \text{g}$ ; c'est moins que $2\,000\ \text{g}$, comme prévu.

::: resultat
Les $\dfrac{7}{10}$ de $2\ \text{kg}$ font $1\,400\ \text{g}$.
:::

::: attention Erreur fréquente
Calculer avec $2$ sans changer d'unité ($2 \times 7 = 14$) : on demande des grammes, il faut partir de $2\,000\ \text{g}$.
:::""",
        "figure_corrige": "k3_corrige",
    },
    {
        "id": "k4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Quatre planchettes",
        "partie": _P[2],
        "enonce": r"Quatre planchettes de $\dfrac{2}{7}\ \text{m}$, mis bout à bout, mesurent $\dfrac{8}{7}\ \text{m}$.",
        "reponse": True,
        "explication": r"""1. **Une addition répétée** : $4 \times \dfrac{2}{7} = \dfrac{2}{7} + \dfrac{2}{7} + \dfrac{2}{7} + \dfrac{2}{7}$ (figure).
2. **Compter les parts** : $4 \times 2 = 8$ septièmes de mètre ; les parts restent des septièmes : $\dfrac{8}{7}\ \text{m}$.
3. **Comparer à $1\ \text{m}$** : $\dfrac{8}{7} = 1 + \dfrac{1}{7}$ : un peu plus d'un mètre.

::: resultat
Vrai : $4 \times \dfrac{2}{7} = \dfrac{8}{7}$, soit $\left(1 + \dfrac{1}{7}\right)\ \text{m}$.
:::

::: attention Erreur fréquente
Multiplier aussi le dénominateur ($\dfrac{8}{28}$) : $\dfrac{8}{28} = \dfrac{2}{7}$, c'est la longueur d'**une seule** planchette, pas de quatre.
:::""",
        "figure_corrige": "k4_corrige",
    },
    {
        "id": "k5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Vérifier des calculs",
        "partie": _P[1],
        "enonce": r"Cocher les affirmations justes.",
        "choix": [r"Les $\dfrac{5}{9}$ de $45\ \text{€}$ font $25\ \text{€}$.",
                  r"Les $\dfrac{4}{9}$ de $27\ \text{€}$ font $4\ \text{€}$.",
                  r"Les $\dfrac{7}{4}$ de $24\ \text{m}$ font $42\ \text{m}$.",
                  r"$3 \times \dfrac{4}{11} = \dfrac{12}{33}$.",
                  r"Les $\dfrac{5}{6}$ d'une heure font $50\ \text{min}$."],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Diviser par le dénominateur, multiplier par le numérateur** : $45 \div 9 \times 5 = 25$ ; $27 \div 9 \times 4 = 12$, et non $4$ ; $24 \div 4 \times 7 = 42$ ; $60 \div 6 \times 5 = 50$ (figure).
2. **Plus que le tout** : $\dfrac{7}{4}$ dépasse $1$ : on trouve $42\ \text{m}$, plus que les $24\ \text{m}$ de départ, et c'est normal.
3. **Répéter une fraction** : $3 \times \dfrac{4}{11} = \dfrac{12}{11}$ : on garde des onzièmes.

::: resultat
Justes : les $\dfrac{5}{9}$ de $45\ \text{€}$ font $25\ \text{€}$ ; les $\dfrac{7}{4}$ de $24\ \text{m}$ font $42\ \text{m}$ ; les $\dfrac{5}{6}$ d'une heure font $50\ \text{min}$.
:::

::: attention Erreur fréquente
Prendre le numérateur pour un nombre d'objets (« $\dfrac{4}{9}$ de $27\ \text{€}$, c'est $4\ \text{€}$ ») : on partage d'abord les $27\ \text{€}$ en $9$.
:::""",
        "figure_corrige": "k5_corrige",
    },
    # ================================================================ quiz 2 : relations, restes, touts, problèmes
    {
        "id": "l1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "La moitié d'un nombre impair",
        "partie": _P[3],
        "enonce": r"La moitié de $17\ \text{m}$ est $8\ \text{m}$.",
        "reponse": False,
        "explication": r"""1. **Décomposer** : $17 = 16 + 1$ (figure).
2. **Partager** : la moitié de $16\ \text{m}$ est $8\ \text{m}$ ; le mètre restant se partage aussi : chacun reçoit encore un demi-mètre.
3. **Conclure** : la moitié de $17\ \text{m}$ est $\left(8 + \dfrac{1}{2}\right)\ \text{m}$ ; contrôle : deux moitiés font $16 + 1 = 17\ \text{m}$.

::: resultat
Faux : la moitié de $17\ \text{m}$ est $\left(8 + \dfrac{1}{2}\right)\ \text{m}$.
:::

::: attention Erreur fréquente
Oublier le mètre qui reste : deux moitiés de $8\ \text{m}$ ne font que $16\ \text{m}$.
:::""",
        "figure_corrige": "l1_corrige",
    },
    {
        "id": "l2",
        "type": "associer",
        "niveau": "Découverte",
        "theme": "Les fractions faciles",
        "partie": _P[3],
        "enonce": r"Associer chaque calcul à son résultat.",
        "gauche": [r"Le quart de $28$", r"La moitié de $19$", r"Le dixième de $130$", r"Les trois quarts de $28$"],
        "droite": [r"$7$", r"$9 + \dfrac{1}{2}$", r"$13$", r"$21$"],
        "explication": r"""1. **Le quart, moitié de la moitié** : la moitié de $28$ est $14$, la moitié de $14$ est $7$ : le quart de $28$ est $7$ (figure).
2. **Les trois quarts, moitié plus quart** : $14 + 7 = 21$ ; la moitié de $19$ : $19 = 18 + 1$, donc $9$ et un demi.
3. **Le dixième** : diviser par $10$ : $130 \div 10 = 13$.

::: resultat
Le quart de $28$ : $7$. La moitié de $19$ : $9 + \dfrac{1}{2}$. Le dixième de $130$ : $13$. Les trois quarts de $28$ : $21$.
:::

::: attention Erreur fréquente
Confondre le quart et les trois quarts : les trois quarts, c'est **trois** fois le quart ($3 \times 7 = 21$), pas $7$.
:::""",
        "figure_corrige": "l2_corrige",
    },
    {
        "id": "l3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Les tomates de la ferme",
        "partie": _P[5],
        "enonce": r"Une ferme récolte $96\ \text{kg}$ de tomates. Elle en vend les $\dfrac{5}{8}$, puis donne le tiers du reste à une association. Quelle masse de tomates lui reste-t-il ? Remettre les étapes dans l'ordre.",
        "etapes": [
            r"Le tout est $96\ \text{kg}$ : un huitième vaut $96 \div 8 = 12\ \text{kg}.$",
            r"Les cinq huitièmes vendus : $12 \times 5 = 60\ \text{kg}.$",
            r"Il reste $96 - 60 = 36\ \text{kg}$ : c'est le nouveau tout.",
            r"Le tiers de ce reste est donné : $36 \div 3 = 12\ \text{kg}.$",
            r"Il reste finalement $36 - 12 = 24\ \text{kg}$ ; contrôle : $60 + 12 + 24 = 96.$",
        ],
        "explication": r"""1. **Le premier tout** : $96\ \text{kg}$ ; un huitième vaut $12\ \text{kg}$, les $\dfrac{5}{8}$ vendus font $60\ \text{kg}$ (figure).
2. **Le nouveau tout** : le tiers se calcule sur le **reste** : $96 - 60 = 36\ \text{kg}$, puis $36 \div 3 = 12\ \text{kg}$ donnés.
3. **Répondre et contrôler** : il reste $36 - 12 = 24\ \text{kg}$ ; vendus, donnés et restants font bien $96\ \text{kg}$.

::: resultat
Un huitième, les cinq huitièmes vendus, le reste ($36\ \text{kg}$), le tiers du reste, puis la masse finale ($24\ \text{kg}$) et le contrôle.
:::

::: attention Erreur fréquente
Prendre le tiers des $96\ \text{kg}$ ($32\ \text{kg}$) : « le tiers du reste » se calcule sur les $36\ \text{kg}$ restants.
:::""",
        "figure_corrige": "l3_corrige",
    },
    {
        "id": "l4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Retrouver le sac entier",
        "partie": _P[4],
        "enonce": r"Les $\dfrac{7}{9}$ des billes d'un sac sont rouges : il y a $28$ billes rouges. Le sac contient donc $36$ billes en tout.",
        "reponse": True,
        "explication": r"""1. **Une part** : $7$ parts font $28$ billes, donc une part vaut $28 \div 7 = 4$ billes (figure).
2. **Le tout** : le sac compte $9$ parts : $4 \times 9 = 36$ billes.
3. **Contrôler** : $36 \div 9 \times 7 = 28$ : on retrouve les billes rouges ; et le tout est bien plus grand que la partie.

::: resultat
Vrai : le sac contient $36$ billes.
:::

::: attention Erreur fréquente
Calculer les $\dfrac{7}{9}$ de $28$ : $28$ est la **partie**, pas le tout ; on cherche le tout à partir d'une part.
:::""",
        "figure_corrige": "l4_corrige",
    },
    {
        "id": "l5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Compléter le réservoir",
        "partie": _P[4],
        "enonce": r"Un réservoir de $56\ \text{L}$ est rempli aux $\dfrac{5}{7}$. Combien de litres faut-il ajouter pour le remplir ?",
        "nature": "nombre",
        "reponses": ["16"],
        "acceptees": ["16"],
        "refusees": ["40", "8", "51", "2"],
        "placeholder": "nombre",
        "unite": "L",
        "explication": r"""1. **Une part** : $56 \div 7 = 8\ \text{L}$ (figure).
2. **La partie vide** : il manque $\dfrac{2}{7}$ du réservoir, soit $8 \times 2 = 16\ \text{L}$.
3. **Contrôler** : déjà rempli $8 \times 5 = 40\ \text{L}$ ; $40 + 16 = 56\ \text{L}$.

::: resultat
Il faut ajouter $16\ \text{L}$.
:::

::: attention Erreur fréquente
Répondre $40\ \text{L}$ : c'est ce qui est **déjà** dans le réservoir ; la question demande ce qui manque.
:::""",
        "figure_corrige": "l5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Une fraction d'une quantité",
        "intro": "Prendre une fraction d'une collection, d'une durée, d'une masse ou d'un prix, et répéter une fraction en gardant la taille des parts.",
        "duree": 6,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("k1", "k2", "k3", "k4", "k5")],
    },
    {
        "titre": "Restes, touts et problèmes",
        "intro": "Utiliser la moitié, le quart et le dixième, calculer un reste, retrouver un tout et résoudre un problème en deux étapes.",
        "duree": 6,
        "parties": _P[3:6],
        "questions": [_Q[i] for i in ("l1", "l2", "l3", "l4", "l5")],
    },
]}
