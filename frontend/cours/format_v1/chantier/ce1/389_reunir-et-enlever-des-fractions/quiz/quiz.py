# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Réunir et enlever des fractions » (CE1, notion 389).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12). Format album du CE1 : énoncés courts, une image par question.
Figures : figures/figures.py (bandes partagées en parts égales, deux couleurs pour les deux morceaux réunis, parts
barrées pour les parts enlevées, tarte en huitièmes ; au corrigé, le résultat en vert et la fraction écrite).
Vérifications : verif_quiz.py (bandes relues : parts égales, parts de chaque couleur, parts barrées ; sommes,
différences et compléments recalculés avec des fractions exactes ; erreurs des élèves retrouvées : dénominateurs
ajoutés, part enlevée prise pour le reste, complément mal compté).
Parties = sections 1 à 3 du cours (cours_*.txt) ; quiz _P[0:1] et _P[1:3].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Réunir des parts",
    "Enlever des parts",
    "Compléter jusqu’au tout",
]

_CHAPITRE = {
    "notion": 389,
    "titre": "Réunir et enlever des fractions",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : réunir des parts
    {
        "id": "m1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Réunir des dixièmes",
        "partie": _P[0],
        "enonce": r"Combien font $\dfrac{3}{10} + \dfrac{5}{10}$ de la même bande ?",
        "figure": "m1_enonce",
        "choix": [r"$\dfrac{8}{10}$", r"$\dfrac{8}{20}$", r"$\dfrac{2}{10}$", r"$\dfrac{10}{8}$"],
        "bonne": 0,
        "explication": r"""1. **Compter les parts** : $3$ dixièmes et encore $5$ dixièmes (figure).
2. **Ajouter les numérateurs** : $3 + 5 = 8$.
3. **Le dénominateur reste $10$** : les parts sont toujours des dixièmes.

::: resultat
$\dfrac{3}{10} + \dfrac{5}{10} = \dfrac{8}{10}$.
:::

::: attention Erreur fréquente
Ajouter aussi les dénominateurs ($\dfrac{8}{20}$) : en réunissant les parts, on ne change pas leur taille.
:::""",
        "figure_corrige": "m1_corrige",
    },
    {
        "id": "m2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le dénominateur ne change pas",
        "partie": _P[0],
        "enonce": r"Un cinquième plus deux cinquièmes font trois dixièmes.",
        "figure": "m2_enonce",
        "reponse": False,
        "explication": r"""1. **Compter les parts** : $1$ cinquième et $2$ cinquièmes de la même bande (figure).
2. **Ajouter les numérateurs** : $1 + 2 = 3$.
3. **Les parts restent des cinquièmes** : $\dfrac{1}{5} + \dfrac{2}{5} = \dfrac{3}{5}$.

::: resultat
Faux : on obtient trois cinquièmes, $\dfrac{3}{5}$.
:::

::: attention Erreur fréquente
Ajouter les dénominateurs ($5 + 5 = 10$) : les parts ne deviennent pas plus petites quand on les réunit.
:::""",
        "figure_corrige": "m2_corrige",
    },
    {
        "id": "m3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Quatre sommes",
        "partie": _P[0],
        "enonce": r"Associer chaque calcul à son résultat.",
        "figure": "m3_enonce",
        "gauche": [r"$\dfrac{1}{5} + \dfrac{3}{5}$", r"$\dfrac{2}{8} + \dfrac{4}{8}$", r"$\dfrac{1}{6} + \dfrac{4}{6}$", r"$\dfrac{4}{10} + \dfrac{5}{10}$"],
        "droite": [r"$\dfrac{4}{5}$", r"$\dfrac{6}{8}$", r"$\dfrac{5}{6}$", r"$\dfrac{9}{10}$"],
        "explication": r"""1. **Même dénominateur** dans chaque calcul : il reste le même (figure).
2. **Ajouter les numérateurs** : $1 + 3 = 4$ ; $2 + 4 = 6$ ; $1 + 4 = 5$ ; $4 + 5 = 9$.
3. **Écrire** : le nouveau numérateur sur le même dénominateur.

::: resultat
$\dfrac{1}{5} + \dfrac{3}{5} = \dfrac{4}{5}$ ; $\dfrac{2}{8} + \dfrac{4}{8} = \dfrac{6}{8}$ ; $\dfrac{1}{6} + \dfrac{4}{6} = \dfrac{5}{6}$ ; $\dfrac{4}{10} + \dfrac{5}{10} = \dfrac{9}{10}$.
:::

::: attention Erreur fréquente
Chercher un résultat avec un autre dénominateur : la taille des parts ne change pas.
:::""",
        "figure_corrige": "m3_corrige",
    },
    {
        "id": "m4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Compter les parts",
        "partie": _P[0],
        "enonce": r"Un huitième et encore six huitièmes de la même bande font sept huitièmes.",
        "figure": "m4_enonce",
        "reponse": True,
        "explication": r"""1. **Compter les parts** : $1$ huitième, puis $6$ huitièmes (figure).
2. **Ajouter les numérateurs** : $1 + 6 = 7$.
3. **Le dénominateur reste $8$** : $\dfrac{1}{8} + \dfrac{6}{8} = \dfrac{7}{8}$.

::: resultat
Vrai : on obtient sept huitièmes.
:::

::: attention Erreur fréquente
Compter deux fois une même part : on compte chaque part coloriée une seule fois.
:::""",
        "figure_corrige": "m4_corrige",
    },
    {
        "id": "m5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Réunir sur une tarte",
        "partie": _P[0],
        "enonce": r"On réunit $\dfrac{2}{10}$ et $\dfrac{5}{10}$ d'une même tarte. Cocher les phrases justes.",
        "figure": "m5_enonce",
        "choix": [r"On ajoute les numérateurs : $2 + 5 = 7$.", r"Le dénominateur reste $10$.",
                  r"On obtient $\dfrac{7}{10}$ de la tarte.", r"On obtient $\dfrac{7}{20}$ de la tarte.",
                  r"Les parts deviennent plus petites."],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Même dénominateur** : $10$ ; les parts ont la même taille (figure).
2. **Ajouter les numérateurs** : $2 + 5 = 7$ ; le dénominateur reste $10$.
3. **Les autres** : $\dfrac{7}{20}$ ajoute aussi les dénominateurs ; et les parts ne changent pas de taille.

::: resultat
Justes : On ajoute les numérateurs : $2 + 5 = 7$ ; Le dénominateur reste $10$ ; On obtient $\dfrac{7}{10}$ de la tarte.
:::

::: attention Erreur fréquente
Cocher $\dfrac{7}{20}$ : on n'ajoute jamais les dénominateurs.
:::""",
        "figure_corrige": "m5_corrige",
    },
    # ================================================================ quiz 2 : enlever des parts, compléter jusqu'au tout
    {
        "id": "n1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Enlever des parts",
        "partie": _P[1],
        "enonce": r"Cinq huitièmes moins deux huitièmes font trois huitièmes.",
        "figure": "n1_enonce",
        "reponse": True,
        "explication": r"""1. **Barrer** : sur les $5$ parts coloriées, on barre $2$ parts (figure).
2. **Enlever les numérateurs** : $5 - 2 = 3$.
3. **Le dénominateur reste $8$** : $\dfrac{5}{8} - \dfrac{2}{8} = \dfrac{3}{8}$.

::: resultat
Vrai : il reste trois huitièmes.
:::

::: attention Erreur fréquente
Enlever aussi les dénominateurs : la bande reste partagée en $8$ parts égales.
:::""",
        "figure_corrige": "n1_corrige",
    },
    {
        "id": "n2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Ce qui reste",
        "partie": _P[1],
        "enonce": r"J'ai colorié $\dfrac{6}{8}$ d'une bande ; j'en barre $\dfrac{5}{8}$. Quelle fraction reste coloriée ?",
        "figure": "n2_enonce",
        "choix": [r"$\dfrac{1}{8}$", r"$\dfrac{11}{8}$", r"$\dfrac{5}{8}$", r"$\dfrac{6}{8}$"],
        "bonne": 0,
        "explication": r"""1. **Barrer** : sur les $6$ parts coloriées, on barre $5$ parts (figure).
2. **Enlever les numérateurs** : $6 - 5 = 1$.
3. **Le dénominateur reste $8$** : $\dfrac{6}{8} - \dfrac{5}{8} = \dfrac{1}{8}$.

::: resultat
Il reste $\dfrac{1}{8}$ coloriée.
:::

::: attention Erreur fréquente
Répondre $\dfrac{5}{8}$ : ce sont les parts barrées ; on cherche celles qui restent.
:::""",
        "figure_corrige": "n2_corrige",
    },
    {
        "id": "n3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Trouver le complément",
        "partie": _P[2],
        "enonce": r"$\dfrac{4}{10}$ d'une bande sont coloriés. Ranger les étapes pour trouver ce qui manque pour faire la bande entière.",
        "figure": "n3_enonce",
        "etapes": [r"Compter les parts non coloriées : $10 - 4 = 6$ parts.",
                   r"Écrire ce qui manque : $\dfrac{6}{10}$ de la bande.",
                   r"Vérifier : $\dfrac{4}{10} + \dfrac{6}{10} = \dfrac{10}{10}$ de la bande.",
                   r"Conclure : on retrouve la bande entière."],
        "explication": r"""1. **Ce qui manque** : les parts non coloriées, $10 - 4 = 6$ (figure).
2. **Écrire** : il manque $\dfrac{6}{10}$.
3. **Vérifier** : $\dfrac{4}{10} + \dfrac{6}{10} = \dfrac{10}{10}$, c'est le tout.

::: resultat
Compter, écrire $\dfrac{6}{10}$, vérifier, conclure : il manque $\dfrac{6}{10}$.
:::

::: attention Erreur fréquente
Oublier que toutes les parts font le tout : $\dfrac{10}{10}$, c'est la bande entière.
:::""",
        "figure_corrige": "n3_corrige",
    },
    {
        "id": "n4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Ce qui manque",
        "partie": _P[2],
        "enonce": r"Il manque un quart à $\dfrac{2}{4}$ d'une tablette pour faire la tablette entière.",
        "figure": "n4_enonce",
        "reponse": False,
        "explication": r"""1. **Le tout** : $4$ quarts (figure).
2. **Ce qui manque** : $4 - 2 = 2$ parts non coloriées : $\dfrac{2}{4}$.
3. **Vérifier** : $\dfrac{2}{4} + \dfrac{2}{4} = \dfrac{4}{4}$, la tablette entière.

::: resultat
Faux : il manque deux quarts, $\dfrac{2}{4}$.
:::

::: attention Erreur fréquente
Ajouter un seul quart sans vérifier : $\dfrac{2}{4} + \dfrac{1}{4}$ ne refait pas le tout.
:::""",
        "figure_corrige": "n4_corrige",
    },
    {
        "id": "n5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "La tarte mangée",
        "partie": _P[1],
        "enonce": r"Une tarte est coupée en $8$ parts égales. On mange $3$ parts, puis $2$ parts. Combien de huitièmes de la tarte reste-t-il ?",
        "figure": "n5_enonce",
        "nature": "nombre",
        "reponses": ["3"],
        "acceptees": ["3"],
        "refusees": ["5", "8", "6"],
        "unite": "huitièmes",
        "placeholder": "nombre",
        "explication": r"""1. **Le tout** : $\dfrac{8}{8}$, la tarte entière (figure).
2. **Enlever** : on mange $3$ parts, puis $2$ parts : $8 - 3 = 5$, puis $5 - 2 = 3$.
3. **Écrire** : il reste $\dfrac{3}{8}$ de la tarte.

::: resultat
Il reste $3$ huitièmes de la tarte.
:::

::: attention Erreur fréquente
Répondre $5$ : ce sont les parts mangées en tout ; la question demande ce qui reste.
:::""",
        "figure_corrige": "n5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Réunir des parts",
        "intro": "Ajouter les numérateurs, garder le même dénominateur, compter chaque part une seule fois.",
        "duree": 6,
        "parties": _P[0:1],
        "questions": [_Q[i] for i in ("m1", "m2", "m3", "m4", "m5")],
    },
    {
        "titre": "Enlever, compléter jusqu'au tout",
        "intro": "Barrer les parts enlevées, trouver ce qui manque pour faire le tout, vérifier.",
        "duree": 6,
        "parties": _P[1:3],
        "questions": [_Q[i] for i in ("n1", "n2", "n3", "n4", "n5")],
    },
]}
