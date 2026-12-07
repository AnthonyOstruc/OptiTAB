# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Lire et comparer des fractions » (CE1, notion 388).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12). Format album du CE1 : énoncés courts, une image par question.
Figures : figures/figures.py (bandes de même longueur, parts coloriées ; pizzas de tailles différentes ; au corrigé,
les parts en vert, la fraction écrite et la comparaison).
Vérifications : verif_quiz.py (bandes relues : nombre de parts égales, parts coloriées, même longueur ; fractions
et noms recalculés ; comparaisons recalculées avec des fractions exactes ; erreurs des élèves retrouvées :
numérateur et dénominateur inversés, grand dénominateur cru plus grand, touts différents comparés).
Parties = sections 1 à 5 du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:5].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Lire une fraction",
    "Comparer avec le même dénominateur",
    "Comparer une seule part",
    "Le tout entier",
    "Comparer sur le même tout",
]

_CHAPITRE = {
    "notion": 388,
    "titre": "Lire et comparer des fractions",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : lire, comparer avec le même dénominateur
    {
        "id": "h1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Lire une fraction",
        "partie": _P[0],
        "enonce": r"La bande est partagée en $5$ parts égales ; $3$ sont coloriées. Comment lit-on la fraction coloriée ?",
        "figure": "h1_enonce",
        "choix": [r"trois cinquièmes", r"cinq tiers", r"deux cinquièmes", r"trois huitièmes"],
        "bonne": 0,
        "explication": r"""1. **Le dénominateur** : $5$ parts égales : ce sont des cinquièmes (figure).
2. **Le numérateur** : $3$ parts coloriées : trois.
3. **Lire** : trois cinquièmes, $\dfrac{3}{5}$.

::: resultat
On lit « trois cinquièmes » : $\dfrac{3}{5}$.
:::

::: attention Erreur fréquente
Lire « cinq tiers » : on inverse ; le nom des parts vient du nombre de parts égales, $5$.
:::""",
        "figure_corrige": "h1_corrige",
    },
    {
        "id": "h2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Numérateur et dénominateur",
        "partie": _P[0],
        "enonce": r"Dans $\dfrac{5}{8}$, le numérateur est $8$.",
        "figure": "h2_enonce",
        "reponse": False,
        "explication": r"""1. **En bas, le dénominateur** : $8$, le nombre de parts égales du tout (figure).
2. **En haut, le numérateur** : $5$, le nombre de parts prises.
3. **Lire** : cinq huitièmes.

::: resultat
Faux : le numérateur est $5$ ; $8$ est le dénominateur.
:::

::: attention Erreur fréquente
Inverser les deux mots : le numérateur est en haut, le dénominateur en bas.
:::""",
        "figure_corrige": "h2_corrige",
    },
    {
        "id": "h3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Quatre bandes",
        "partie": _P[0],
        "enonce": r"Associer chaque bande à sa fraction coloriée.",
        "figure": "h3_enonce",
        "gauche": [r"Bande E", r"Bande F", r"Bande G", r"Bande H"],
        "droite": [r"$\dfrac{2}{3}$", r"$\dfrac{3}{10}$", r"$\dfrac{4}{6}$", r"$\dfrac{3}{4}$"],
        "explication": r"""1. **Compter les parts égales** (le dénominateur) : E : $3$ ; F : $10$ ; G : $6$ ; H : $4$ (figure).
2. **Compter les parts coloriées** (le numérateur) : E : $2$ ; F : $3$ ; G : $4$ ; H : $3$.
3. **Écrire** : le numérateur en haut, le dénominateur en bas.

::: resultat
E : $\dfrac{2}{3}$ ; F : $\dfrac{3}{10}$ ; G : $\dfrac{4}{6}$ ; H : $\dfrac{3}{4}$.
:::

::: attention Erreur fréquente
Confondre F et H, qui ont toutes les deux $3$ parts coloriées : on regarde aussi le nombre de parts du tout.
:::""",
        "figure_corrige": "h3_corrige",
    },
    {
        "id": "h4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Même dénominateur",
        "partie": _P[1],
        "enonce": r"Sur deux bandes identiques, $\dfrac{2}{8}$ est plus petit que $\dfrac{6}{8}$.",
        "figure": "h4_enonce",
        "reponse": True,
        "explication": r"""1. **Même dénominateur** : $8$ ; les parts ont la même taille (figure).
2. **Comparer les numérateurs** : $2$ parts contre $6$ parts.
3. **Conclure** : $2$ est plus petit que $6$, donc $\dfrac{2}{8}$ est plus petit que $\dfrac{6}{8}$.

::: resultat
Vrai : $\dfrac{2}{8}$ est plus petit que $\dfrac{6}{8}$.
:::

::: attention Erreur fréquente
Regarder seulement le $8$ commun et dire qu'elles sont égales : ce sont les numérateurs qui changent.
:::""",
        "figure_corrige": "h4_corrige",
    },
    {
        "id": "h5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Comparer des dixièmes",
        "partie": _P[1],
        "enonce": r"Deux bandes identiques montrent $\dfrac{6}{10}$ et $\dfrac{3}{10}$. Cocher les phrases justes.",
        "figure": "h5_enonce",
        "choix": [r"Les parts ont la même taille.", r"$\dfrac{6}{10}$ est plus grand que $\dfrac{3}{10}$.",
                  r"On compare les numérateurs $6$ et $3$.", r"$\dfrac{3}{10}$ est plus grand que $\dfrac{6}{10}$.",
                  r"On compare les dénominateurs."],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Même dénominateur** : $10$ parts égales sur deux bandes identiques : les parts ont la même taille (figure).
2. **Comparer les numérateurs** : $6$ parts contre $3$ parts.
3. **Conclure** : $\dfrac{6}{10}$ est plus grand que $\dfrac{3}{10}$ ; les dénominateurs, eux, sont les mêmes.

::: resultat
Justes : Les parts ont la même taille ; $\dfrac{6}{10}$ est plus grand que $\dfrac{3}{10}$ ; On compare les numérateurs $6$ et $3$.
:::

::: attention Erreur fréquente
Comparer les dénominateurs : ils sont égaux ($10$), ils ne disent pas laquelle est la plus grande.
:::""",
        "figure_corrige": "h5_corrige",
    },
    # ================================================================ quiz 2 : une seule part, le tout entier, le même tout
    {
        "id": "k1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Une seule part",
        "partie": _P[2],
        "enonce": r"Sur deux bandes identiques, un cinquième est plus grand qu'un huitième.",
        "figure": "k1_enonce",
        "reponse": True,
        "explication": r"""1. **Le même tout** : les deux bandes ont la même longueur (figure).
2. **Plus de parts, parts plus petites** : partagée en $8$, la bande donne des parts plus petites que partagée en $5$.
3. **Conclure** : $\dfrac{1}{5}$ est plus grand que $\dfrac{1}{8}$.

::: resultat
Vrai : un cinquième est plus grand qu'un huitième.
:::

::: attention Erreur fréquente
Croire que $\dfrac{1}{8}$ est plus grand parce que $8$ est plus grand que $5$ : plus on partage, plus la part est petite.
:::""",
        "figure_corrige": "k1_corrige",
    },
    {
        "id": "k2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Toutes les parts",
        "partie": _P[3],
        "enonce": r"La bande est partagée en $10$ parts égales ; toutes sont coloriées. Quelle fraction de la bande est coloriée ?",
        "figure": "k2_enonce",
        "choix": [r"$\dfrac{10}{10}$", r"$\dfrac{1}{10}$", r"$\dfrac{9}{10}$", r"$\dfrac{5}{10}$"],
        "bonne": 0,
        "explication": r"""1. **Le dénominateur** : $10$ parts égales (figure).
2. **Le numérateur** : toutes les parts sont coloriées : $10$.
3. **Le tout** : $\dfrac{10}{10}$, c'est la bande entière : la fraction vaut $1$.

::: resultat
$\dfrac{10}{10}$ : toute la bande est coloriée.
:::

::: attention Erreur fréquente
Répondre $\dfrac{1}{10}$ : une seule part, c'est un dixième ; ici on prend les $10$ parts.
:::""",
        "figure_corrige": "k2_corrige",
    },
    {
        "id": "k3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Jusqu'au tout",
        "partie": _P[3],
        "enonce": r"Quatre bandes identiques sont partagées en $6$ parts égales. Ranger les fractions coloriées de la plus petite à la plus grande.",
        "figure": "k3_enonce",
        "etapes": [r"Un sixième : $\dfrac{1}{6}$ de la bande.",
                   r"Trois sixièmes : $\dfrac{3}{6}$ de la bande.",
                   r"Cinq sixièmes : $\dfrac{5}{6}$ de la bande.",
                   r"Six sixièmes : la bande entière."],
        "explication": r"""1. **Même dénominateur** : $6$ ; les parts ont la même taille (figure).
2. **Comparer les numérateurs** : $1$, puis $3$, puis $5$, puis $6$.
3. **Le tout** : six sixièmes, c'est toute la bande : c'est le plus grand.

::: resultat
$\dfrac{1}{6}$, puis $\dfrac{3}{6}$, puis $\dfrac{5}{6}$, puis $\dfrac{6}{6}$, la bande entière.
:::

::: attention Erreur fréquente
Croire que $\dfrac{5}{6}$ est déjà toute la bande : il manque encore une part.
:::""",
        "figure_corrige": "k3_corrige",
    },
    {
        "id": "k4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Le même tout",
        "partie": _P[4],
        "enonce": r"Un tiers d'une grande pizza et un tiers d'une petite pizza, c'est la même quantité de pizza.",
        "figure": "k4_enonce",
        "reponse": False,
        "explication": r"""1. **Deux touts** : les deux pizzas n'ont pas la même taille (figure).
2. **Les parts** : un tiers de la grande pizza est plus gros qu'un tiers de la petite.
3. **La règle** : on ne compare deux fractions que sur le même tout.

::: resultat
Faux : un tiers de la grande pizza est plus gros.
:::

::: attention Erreur fréquente
Regarder seulement la fraction : le même $\dfrac{1}{3}$ ne fait pas la même quantité si les touts sont différents.
:::""",
        "figure_corrige": "k4_corrige",
    },
    {
        "id": "k5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Ce qui manque",
        "partie": _P[3],
        "enonce": r"On a colorié $\dfrac{5}{8}$ d'une bande. Combien de huitièmes faut-il encore colorier pour colorier toute la bande ?",
        "figure": "k5_enonce",
        "nature": "nombre",
        "reponses": ["3"],
        "acceptees": ["3"],
        "refusees": ["5", "8", "13"],
        "unite": "huitièmes",
        "placeholder": "nombre",
        "explication": r"""1. **Le tout** : la bande entière, c'est $\dfrac{8}{8}$, les $8$ parts (figure).
2. **Ce qui est fait** : $5$ parts coloriées.
3. **Ce qui manque** : $8 - 5 = 3$ parts.

::: resultat
Il faut encore colorier $3$ huitièmes.
:::

::: attention Erreur fréquente
Répondre $8$ : c'est le nombre de parts du tout ; on enlève les $5$ déjà coloriées.
:::""",
        "figure_corrige": "k5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Lire, comparer avec le même dénominateur",
        "intro": "Numérateur et dénominateur, lire une fraction, comparer quand les parts ont la même taille.",
        "duree": 6,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("h1", "h2", "h3", "h4", "h5")],
    },
    {
        "titre": "Une seule part, le tout, le même tout",
        "intro": "Comparer une part de deux partages, reconnaître le tout entier, comparer seulement sur le même tout.",
        "duree": 6,
        "parties": _P[2:5],
        "questions": [_Q[i] for i in ("k1", "k2", "k3", "k4", "k5")],
    },
]}
