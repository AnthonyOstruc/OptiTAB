# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Reconnaître des fractions égales » (CE2, notion 352).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (bandes de même longueur partagées en parts égales, parts recoupées sous la bande
de départ, groupes de parts marqués par des traits épais, parts inégales signalées en orange, règles graduées de même
unité avec les points alignés).
Vérifications : verif_quiz.py (chaque bande relue part par part : parts égales, nombre de parts et de parts
coloriées ; chaque recoupage et chaque regroupement refait ; chaque égalité de fractions recalculée ; pièges
recalculés : parts inégales, partie blanche, numérateur gardé, seules les parts coloriées coupées).
Parties = sections I à V du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:5].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Lire une fraction",
    "Recouper sans changer la quantité",
    "Regrouper des petites parts",
    "L’unité et la graduation",
    "Les pièges",
]

_CHAPITRE = {
    "notion": 352,
    "titre": "Reconnaître des fractions égales",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : lire et recouper
    {
        "id": "u1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Des parts égales",
        "partie": _P[0],
        "enonce": r"Les quatre bandes ont la même longueur. Sur quelle bande la partie coloriée représente-t-elle $\dfrac{1}{4}$ de la bande ?",
        "figure": "u1_enonce",
        "choix": [r"La bande B", r"La bande A", r"La bande C", r"La bande D"],
        "bonne": 0,
        "explication": r"""1. **Des parts égales** : la bande A a $4$ morceaux de longueurs différentes : ce ne sont pas des quarts (figure).
2. **Le dénominateur** : les bandes B et D ont $4$ parts égales ; la bande C en a $5$, ce sont des cinquièmes.
3. **Le numérateur** : la bande B a $1$ part coloriée sur $4$ ; la bande D en a $3$, soit $\dfrac{3}{4}$.

::: resultat
La bande B : $1$ part coloriée sur $4$ parts égales.
:::

::: attention Erreur fréquente
Compter les morceaux sans vérifier qu'ils sont égaux : la bande A a $4$ morceaux, mais pas $4$ quarts.
:::""",
        "figure_corrige": "u1_corrige",
    },
    {
        "id": "u2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le nom des parts",
        "partie": _P[0],
        "enonce": r"Deux bandes identiques sont partagées, l'une en $8$ parts égales, l'autre en $4$ parts égales. Un huitième de la bande est plus petit qu'un quart de la bande.",
        "reponse": True,
        "explication": r"""1. **Même unité** : les deux bandes ont la même longueur, on peut comparer leurs parts (figure).
2. **Plus de parts** : la même bande est partagée en $8$ au lieu de $4$ : chaque part est plus petite.
3. **Comparer** : un huitième n'occupe que la moitié d'un quart.

::: resultat
Vrai : $\dfrac{1}{8} < \dfrac{1}{4}$ ; plus il y a de parts égales, plus chaque part est petite.
:::

::: attention Erreur fréquente
Croire qu'un huitième est plus grand qu'un quart parce que $8$ est plus grand que $4$.
:::""",
        "figure_corrige": "u2_corrige",
    },
    {
        "id": "u3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Recouper toutes les parts",
        "partie": _P[1],
        "enonce": r"Une bande est coloriée, puis on recoupe toutes ses parts, les blanches comme les coloriées. Associer chaque cas à la fraction obtenue.",
        "gauche": [r"$\dfrac{1}{6}$, chaque sixième coupé en $2$",
                   r"$\dfrac{2}{4}$, chaque quart coupé en $3$",
                   r"$\dfrac{2}{6}$, chaque sixième coupé en $2$",
                   r"$\dfrac{3}{3}$, chaque tiers coupé en $2$"],
        "droite": [r"$\dfrac{2}{12}$", r"$\dfrac{6}{12}$", r"$\dfrac{4}{12}$", r"$\dfrac{6}{6}$"],
        "explication": r"""1. **Compter les parts** : chaque part est coupée : $6 \times 2 = 12$ ; $4 \times 3 = 12$ ; $3 \times 2 = 6$ parts (figure).
2. **Compter les parts coloriées** : elles sont coupées de la même façon : $1 \times 2 = 2$ ; $2 \times 3 = 6$ ; $2 \times 2 = 4$ ; $3 \times 2 = 6$.
3. **Contrôler** : la longueur coloriée ne change pas ; la bande entière reste entière : $\dfrac{3}{3} = \dfrac{6}{6} = 1$.

::: resultat
$\dfrac{1}{6} = \dfrac{2}{12}$ ; $\dfrac{2}{4} = \dfrac{6}{12}$ ; $\dfrac{2}{6} = \dfrac{4}{12}$ ; $\dfrac{3}{3} = \dfrac{6}{6}$.
:::

::: attention Erreur fréquente
Ne compter que les nouvelles parts de la bande : $\dfrac{1}{6}$ ne devient pas $\dfrac{1}{12}$, car la part coloriée est coupée elle aussi.
:::""",
        "figure_corrige": "u3_corrige",
    },
    {
        "id": "u4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Couper toutes les parts",
        "partie": _P[1],
        "enonce": r"Une bande est coloriée à moitié : $\dfrac{1}{2}$. Sacha coupe en $3$ parts égales seulement la moitié coloriée. Il dit : « Ma bande est maintenant coloriée aux $\dfrac{3}{4}$. »",
        "figure": "u4_enonce",
        "reponse": False,
        "explication": r"""1. **Des parts inégales** : Sacha obtient $3$ petites parts et $1$ grande : ce ne sont pas des quarts (figure).
2. **Couper toutes les parts** : chaque moitié coupée en $3$ : $2 \times 3 = 6$ parts égales, dont $1 \times 3 = 3$ coloriées.
3. **La bonne écriture** : $\dfrac{1}{2} = \dfrac{3}{6}$ ; la longueur coloriée n'a pas changé, elle reste la moitié.

::: resultat
Faux : les parts de Sacha ne sont pas égales ; la bande est coloriée aux $\dfrac{3}{6}$.
:::

::: attention Erreur fréquente
Couper seulement les parts coloriées : les parts blanches doivent être coupées de la même façon.
:::""",
        "figure_corrige": "u4_corrige",
    },
    {
        "id": "u5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Ce qui change, ce qui reste",
        "partie": _P[1],
        "enonce": r"On coupe chaque part d'une bande en $2$ parts égales, les blanches comme les coloriées. Cocher les affirmations justes.",
        "choix": [r"Le nombre de parts de la bande est multiplié par $2$.",
                  r"Le nombre de parts coloriées est multiplié par $2$.",
                  r"La longueur coloriée reste la même.",
                  r"La longueur coloriée est multipliée par $2$.",
                  r"Le numérateur ne change pas : seul le dénominateur est multiplié par $2$."],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Les parts** : sur l'exemple, chacune des $6$ parts devient $2$ petites parts : $6 \times 2 = 12$ parts (figure).
2. **Les parts coloriées** : elles sont coupées aussi : $3 \times 2 = 6$ petites parts coloriées : $\dfrac{3}{6} = \dfrac{6}{12}$.
3. **La longueur** : on trace seulement de nouveaux traits ; la partie coloriée s'arrête au même endroit.

::: resultat
Justes : le nombre de parts est multiplié par $2$ ; le nombre de parts coloriées aussi ; la longueur coloriée reste la même.
:::

::: attention Erreur fréquente
Garder le numérateur : $\dfrac{3}{12}$ ne recouvre que la moitié de la longueur coloriée au départ.
:::""",
        "figure_corrige": "u5_corrige",
    },
    # ================================================================ quiz 2 : regrouper, l'unité et les pièges
    {
        "id": "v1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Des groupes de deux",
        "partie": _P[2],
        "enonce": r"Une bande a $12$ parts égales, dont $2$ coloriées. En regroupant les parts $2$ par $2$, on voit que la partie coloriée représente $\dfrac{1}{6}$ de la bande.",
        "reponse": True,
        "explication": r"""1. **Regrouper toute la bande** : $12$ parts forment $6$ groupes de $2$ : la bande est partagée en sixièmes (figure).
2. **Regrouper les parts coloriées** : les $2$ parts coloriées forment $1$ groupe.
3. **Écrire** : $\dfrac{2}{12} = \dfrac{1}{6}$ ; la longueur coloriée ne change pas.

::: resultat
Vrai : $1$ groupe colorié sur $6$ : $\dfrac{2}{12} = \dfrac{1}{6}$.
:::

::: attention Erreur fréquente
Regrouper seulement les parts coloriées : il faut aussi compter les groupes de toute la bande pour trouver le dénominateur.
:::""",
        "figure_corrige": "v1_corrige",
    },
    {
        "id": "v2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Toute la bande",
        "partie": _P[3],
        "enonce": r"Quelle fraction est égale à $1$, c'est-à-dire à toute la bande ?",
        "choix": [r"$\dfrac{7}{7}$", r"$\dfrac{1}{7}$", r"$\dfrac{6}{7}$", r"$\dfrac{4}{8}$"],
        "bonne": 0,
        "explication": r"""1. **Toute la bande** : la fraction égale à $1$ prend toutes les parts de l'unité (figure).
2. **Numérateur et dénominateur** : $\dfrac{7}{7}$ prend $7$ parts sur $7$ : $\dfrac{7}{7} = 1$.
3. **Écarter les autres** : $\dfrac{1}{7}$ et $\dfrac{6}{7}$ laissent des parts blanches ; $\dfrac{4}{8}$ n'est que la moitié.

::: resultat
$\dfrac{7}{7} = 1$ : toute la bande est coloriée.
:::

::: attention Erreur fréquente
Croire qu'une fraction égale à $1$ a $1$ au numérateur : $\dfrac{1}{7}$ n'est qu'une petite part de la bande.
:::""",
        "figure_corrige": "v2_corrige",
    },
    {
        "id": "v3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Écrire en quarts",
        "partie": _P[2],
        "enonce": r"Une bande a $12$ parts égales, dont $6$ coloriées. Remettre dans l'ordre les étapes pour écrire cette fraction en quarts.",
        "etapes": [r"Compter les parts de la bande : $12$ parts égales, dont $6$ coloriées.",
                   r"Former des groupes de $3$ parts : la bande entière fait $4$ groupes.",
                   r"Compter les groupes coloriés : les $6$ parts coloriées font $2$ groupes.",
                   r"Écrire l'égalité : $\dfrac{6}{12} = \dfrac{2}{4}.$"],
        "explication": r"""1. **Compter** : $12$ parts égales, dont $6$ coloriées (figure).
2. **Regrouper par $3$** : $12 = 4 \times 3$ : $4$ groupes, des quarts ; $6 = 2 \times 3$ : $2$ groupes coloriés.
3. **Écrire** : $\dfrac{6}{12} = \dfrac{2}{4}$ ; la longueur coloriée n'a pas changé.

::: resultat
Compter les parts, former des groupes de $3$, compter les groupes coloriés, puis écrire $\dfrac{6}{12} = \dfrac{2}{4}$.
:::

::: attention Erreur fréquente
Former des groupes de tailles différentes : toutes les parts, blanches comme coloriées, vont dans des groupes complets de $3$.
:::""",
        "figure_corrige": "v3_corrige",
    },
    {
        "id": "v4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Le même numérateur",
        "partie": _P[4],
        "enonce": r"Sur deux bandes identiques, on colorie $\dfrac{2}{3}$ de la première et $\dfrac{2}{6}$ de la seconde. Mila dit : « Ces deux fractions sont égales, car elles ont le même numérateur. »",
        "reponse": False,
        "explication": r"""1. **Même unité** : les bandes sont identiques, on peut comparer les longueurs coloriées (figure).
2. **La taille des parts** : un sixième est plus petit qu'un tiers ; $2$ sixièmes recouvrent moins de longueur que $2$ tiers.
3. **Conclure** : $\dfrac{2}{6} < \dfrac{2}{3}$ ; les fractions ne sont pas égales.

::: resultat
Faux : $\dfrac{2}{6} < \dfrac{2}{3}$, car un sixième est plus petit qu'un tiers.
:::

::: attention Erreur fréquente
Comparer seulement les numérateurs : il faut aussi regarder la taille des parts, donnée par le dénominateur.
:::""",
        "figure_corrige": "v4_corrige",
    },
    {
        "id": "v5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Deux règles de même unité",
        "partie": _P[3],
        "enonce": r"Deux règles ont la même unité, de $0$ à $1$ : la première est graduée en quarts, la seconde en dixièmes. Le point A est à $\dfrac{2}{4}$ sur la première règle. Le point B de la seconde règle est juste sous A. Combien de dixièmes faut-il pour atteindre B ?",
        "figure": "v5_enonce",
        "nature": "nombre",
        "reponses": ["5"],
        "acceptees": ["5"],
        "refusees": ["2", "8"],
        "placeholder": "nombre",
        "unite": "dixièmes",
        "explication": r"""1. **Repérer A** : $\dfrac{2}{4}$, ce sont $2$ quarts sur $4$ : la moitié de l'unité (figure).
2. **Descendre sur la seconde règle** : même unité, donc même endroit ; la moitié de $10$ dixièmes, c'est $5$ dixièmes.
3. **Écrire l'égalité** : $\dfrac{2}{4} = \dfrac{5}{10}$.

::: resultat
B est à $\dfrac{5}{10}$ : il faut $5$ dixièmes.
:::

::: attention Erreur fréquente
Garder le numérateur $2$, ou ajouter $6$ en haut parce que l'on passe de $4$ à $10$ en bas : $\dfrac{8}{10}$ dépasse la moitié.
:::""",
        "figure_corrige": "v5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Lire et recouper",
        "intro": "Lire une fraction avec des parts égales, puis recouper toutes les parts sans changer la quantité.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("u1", "u2", "u3", "u4", "u5")],
    },
    {
        "titre": "Regrouper, l'unité et les pièges",
        "intro": "Regrouper des petites parts, reconnaître l'unité, placer des fractions égales et éviter les pièges.",
        "duree": 8,
        "parties": _P[2:5],
        "questions": [_Q[i] for i in ("v1", "v2", "v3", "v4", "v5")],
    },
]}
