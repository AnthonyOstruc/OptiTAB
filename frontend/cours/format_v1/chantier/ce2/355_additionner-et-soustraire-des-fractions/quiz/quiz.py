# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Additionner et soustraire des fractions » (CE2, notion 355).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (bandes de même longueur : parts réunies ou retirées, partie retirée hachurée, parts
recoupées en traits épais, part manquante jusqu'à l'unité ; tablette de chocolat en carrés ; tableau des calculs).
Vérifications : verif_quiz.py (chaque somme et chaque différence recalculée en fractions exactes ; chaque bande
relue part par part ; chaque recoupage refait ; pièges recalculés : dénominateurs additionnés, grandes parts non
recoupées, retrait oublié, parts mangées prises pour le reste).
Parties = sections I à IV du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:4].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Réunir des parts de même taille",
    "Retirer des parts de même taille",
    "Parts différentes : recouper",
    "Compléter l’unité",
]

_CHAPITRE = {
    "notion": 355,
    "titre": "Additionner et soustraire des fractions",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : réunir et retirer
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Compter des septièmes",
        "partie": _P[0],
        "enonce": r"Combien vaut $\dfrac{3}{7}+\dfrac{2}{7}$ ?",
        "choix": [r"$\dfrac{5}{7}$", r"$\dfrac{5}{14}$", r"$\dfrac{6}{7}$", r"$\dfrac{1}{7}$"],
        "bonne": 0,
        "explication": r"""1. **Des parts de même taille** : deux fractions en septièmes de la même unité (figure).
2. **Compter les parts** : $3 + 2 = 5$ septièmes.
3. **Garder le dénominateur** : les parts restent des septièmes : $\dfrac{3}{7}+\dfrac{2}{7}=\dfrac{5}{7}$.

::: resultat
$\dfrac{3}{7}+\dfrac{2}{7}=\dfrac{5}{7}$.
:::

::: attention Erreur fréquente
Additionner aussi les dénominateurs : $\dfrac{5}{14}$ parlerait de parts deux fois plus petites.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le dénominateur ne s'additionne pas",
        "partie": _P[0],
        "enonce": r"Léa écrit : $\dfrac{2}{9}+\dfrac{4}{9}=\dfrac{6}{18}$.",
        "reponse": False,
        "explication": r"""1. **La taille des parts** : le dénominateur $9$ dit que l'unité est partagée en neuvièmes (figure).
2. **Réunir** : $2 + 4 = 6$ neuvièmes ; les parts restent des neuvièmes.
3. **Contrôler** : $\dfrac{6}{18}$, c'est seulement $3$ neuvièmes ; la réunion serait plus petite que $\dfrac{4}{9}$ seul.

::: resultat
Faux : $\dfrac{2}{9}+\dfrac{4}{9}=\dfrac{6}{9}$.
:::

::: attention Erreur fréquente
Additionner les dénominateurs : le dénominateur dit la taille des parts, il ne change pas quand on les réunit.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Réunir ou retirer des neuvièmes",
        "partie": _P[0],
        "enonce": r"Toutes les fractions parlent de la même unité. Associer chaque calcul à son résultat.",
        "gauche": [r"$\dfrac{4}{9}+\dfrac{3}{9}$", r"$\dfrac{8}{9}-\dfrac{3}{9}$",
                   r"$\dfrac{1}{9}+\dfrac{2}{9}+\dfrac{5}{9}$", r"$\dfrac{6}{9}-\dfrac{4}{9}$"],
        "droite": [r"$\dfrac{7}{9}$", r"$\dfrac{5}{9}$", r"$\dfrac{8}{9}$", r"$\dfrac{2}{9}$"],
        "explication": r"""1. **Mêmes parts** : tout est en neuvièmes ; on calcule sur les numérateurs (figure).
2. **Réunir** : $4 + 3 = 7$ ; $1 + 2 + 5 = 8$.
3. **Retirer** : $8 - 3 = 5$ ; $6 - 4 = 2$.

::: resultat
$\dfrac{4}{9}+\dfrac{3}{9}=\dfrac{7}{9}$ ; $\dfrac{8}{9}-\dfrac{3}{9}=\dfrac{5}{9}$ ; $\dfrac{1}{9}+\dfrac{2}{9}+\dfrac{5}{9}=\dfrac{8}{9}$ ; $\dfrac{6}{9}-\dfrac{4}{9}=\dfrac{2}{9}$.
:::

::: attention Erreur fréquente
Lire le signe trop vite : avec $-$, on retire des parts, on ne les ajoute pas.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Vérifier un retrait",
        "partie": _P[1],
        "enonce": r"Pour vérifier $\dfrac{9}{12}-\dfrac{4}{12}=\dfrac{5}{12}$, on réunit le reste et la partie retirée : $\dfrac{5}{12}+\dfrac{4}{12}=\dfrac{9}{12}$. On retrouve le départ, donc le retrait est juste.",
        "reponse": True,
        "explication": r"""1. **Le retrait** : $9 - 4 = 5$ douzièmes restent (figure).
2. **La vérification** : on remet la partie retirée sur le reste : $5 + 4 = 9$ douzièmes.
3. **Conclure** : on retrouve les $\dfrac{9}{12}$ du départ : le calcul est juste.

::: resultat
Vrai : $\dfrac{5}{12}+\dfrac{4}{12}=\dfrac{9}{12}$, la quantité de départ.
:::

::: attention Erreur fréquente
Vérifier en retirant une seconde fois : on réunit le reste et la partie retirée, on n'enlève pas encore.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Deux coupes successives",
        "partie": _P[1],
        "enonce": r"Une bande mesure $\dfrac{7}{8}u$. On en coupe $\dfrac{3}{8}u$, puis encore $\dfrac{2}{8}u$. Cocher les affirmations justes.",
        "choix": [r"Après la première coupe, il reste $\dfrac{4}{8}u$.",
                  r"À la fin, il reste $\dfrac{2}{8}u$.",
                  r"Les deux morceaux coupés mesurent ensemble $\dfrac{5}{8}u$.",
                  r"Les deux morceaux coupés mesurent ensemble $\dfrac{5}{16}u$.",
                  r"À la fin, il reste $\dfrac{4}{8}u$."],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Première coupe** : $7 - 3 = 4$ : il reste $\dfrac{4}{8}u$ (figure).
2. **Seconde coupe** : $4 - 2 = 2$ : il reste $\dfrac{2}{8}u$ à la fin.
3. **Vérifier** : les morceaux coupés font $\dfrac{3}{8}+\dfrac{2}{8}=\dfrac{5}{8}$, et $\dfrac{2}{8}+\dfrac{5}{8}=\dfrac{7}{8}$ : on retrouve le départ.

::: resultat
Justes : après la première coupe, il reste $\dfrac{4}{8}u$ ; à la fin, $\dfrac{2}{8}u$ ; les morceaux coupés font $\dfrac{5}{8}u$.
:::

::: attention Erreur fréquente
Oublier la seconde coupe ($\dfrac{4}{8}u$), ou additionner les dénominateurs des morceaux ($\dfrac{5}{16}u$).
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : recouper et compléter l'unité
    {
        "id": "b1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Ce qui manque",
        "partie": _P[3],
        "enonce": r"Une bande est coloriée aux $\dfrac{7}{9}$. Pour la colorier entièrement, il manque $\dfrac{2}{9}$ de la bande.",
        "reponse": True,
        "explication": r"""1. **L'unité** : toute la bande, ce sont $9$ neuvièmes : $\dfrac{9}{9}=1$ (figure).
2. **Ce qui manque** : $9 - 7 = 2$ neuvièmes restent blancs.
3. **Vérifier** : $\dfrac{7}{9}+\dfrac{2}{9}=\dfrac{9}{9}=1$.

::: resultat
Vrai : $\dfrac{7}{9}+\dfrac{2}{9}=1$.
:::

::: attention Erreur fréquente
Compléter jusqu'à $10$ parts : l'unité compte autant de parts que le dénominateur, ici $9$.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Recouper un tiers",
        "partie": _P[2],
        "enonce": r"Combien vaut $\dfrac{1}{3}+\dfrac{5}{9}$ ?",
        "choix": [r"$\dfrac{8}{9}$", r"$\dfrac{6}{12}$", r"$\dfrac{6}{9}$", r"$\dfrac{8}{18}$"],
        "bonne": 0,
        "explication": r"""1. **Des parts différentes** : des tiers et des neuvièmes ; on garde le partage le plus fin, les neuvièmes (figure).
2. **Recouper** : chaque tiers coupé en $3$ donne trois neuvièmes : $\dfrac{1}{3}=\dfrac{3}{9}$.
3. **Compter** : $3 + 5 = 8$ neuvièmes : $\dfrac{3}{9}+\dfrac{5}{9}=\dfrac{8}{9}$.

::: resultat
$\dfrac{1}{3}+\dfrac{5}{9}=\dfrac{3}{9}+\dfrac{5}{9}=\dfrac{8}{9}$.
:::

::: attention Erreur fréquente
Additionner sans recouper : $1 + 5 = 6$ ne compte pas des parts de même taille.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Recouper, puis retirer",
        "partie": _P[2],
        "enonce": r"On calcule $\dfrac{4}{5}-\dfrac{3}{10}$. Remettre les étapes dans l'ordre.",
        "etapes": [r"Repérer des parts différentes : des cinquièmes et des dixièmes.",
                   r"Couper chaque cinquième en $2$ : $\dfrac{4}{5}=\dfrac{8}{10}.$",
                   r"Retirer les dixièmes : $\dfrac{8}{10}-\dfrac{3}{10}=\dfrac{5}{10}.$",
                   r"Vérifier : $\dfrac{5}{10}+\dfrac{3}{10}=\dfrac{8}{10}.$"],
        "explication": r"""1. **Le partage commun** : des cinquièmes et des dixièmes : on garde les dixièmes (figure).
2. **Recouper, puis retirer** : $4 \times 2 = 8$, donc $\dfrac{4}{5}=\dfrac{8}{10}$ ; puis $8 - 3 = 5$ dixièmes.
3. **Vérifier** : le reste et la partie retirée redonnent $\dfrac{8}{10}$.

::: resultat
Repérer les parts, recouper les cinquièmes, retirer, puis vérifier : $\dfrac{4}{5}-\dfrac{3}{10}=\dfrac{5}{10}$.
:::

::: attention Erreur fréquente
Retirer avant de recouper : $4 - 3 = 1$ n'a pas de sens, car les parts n'ont pas la même taille.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Des quarts et des douzièmes",
        "partie": _P[2],
        "enonce": r"Tom écrit : $\dfrac{3}{4}+\dfrac{1}{12}=\dfrac{4}{16}$.",
        "reponse": False,
        "explication": r"""1. **Des parts différentes** : des quarts et des douzièmes ; on recoupe chaque quart en $3$ (figure).
2. **Recouper** : $3 \times 3 = 9$, donc trois quarts valent neuf douzièmes : $\dfrac{3}{4}=\dfrac{9}{12}$.
3. **Compter** : $9 + 1 = 10$ douzièmes : $\dfrac{9}{12}+\dfrac{1}{12}=\dfrac{10}{12}$.

::: resultat
Faux : $\dfrac{3}{4}+\dfrac{1}{12}=\dfrac{9}{12}+\dfrac{1}{12}=\dfrac{10}{12}$.
:::

::: attention Erreur fréquente
Additionner les numérateurs entre eux et les dénominateurs entre eux : $\dfrac{4}{16}$ est plus petit que $\dfrac{3}{4}$ seul.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Ce qui reste de la tablette",
        "partie": _P[3],
        "enonce": r"Une tablette de chocolat a $10$ carrés égaux. Emma mange $\dfrac{1}{2}$ de la tablette, puis Jade en mange $\dfrac{1}{5}$. Combien de dixièmes de la tablette reste-t-il ?",
        "nature": "nombre",
        "reponses": ["3"],
        "acceptees": ["3"],
        "refusees": ["7", "8"],
        "placeholder": "nombre",
        "unite": "dixièmes",
        "explication": r"""1. **Recouper en dixièmes** : un carré est un dixième ; $\dfrac{1}{2}=\dfrac{5}{10}$ et $\dfrac{1}{5}=\dfrac{2}{10}$ (figure).
2. **Ce qui est mangé** : $5 + 2 = 7$ dixièmes.
3. **Ce qui reste** : la tablette entière vaut $\dfrac{10}{10}$ ; $10 - 7 = 3$ : $\dfrac{10}{10}-\dfrac{7}{10}=\dfrac{3}{10}$.

::: resultat
Il reste $\dfrac{3}{10}$ de la tablette : $3$ dixièmes.
:::

::: attention Erreur fréquente
Répondre $7$, la part mangée et non le reste ; ou retirer $1$ carré pour chaque fraction sans recouper ($8$).
:::""",
        "figure": "b5_enonce",
        "figure_corrige": "b5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Réunir et retirer des parts",
        "intro": "Réunir puis retirer des parts de même taille, et vérifier un retrait.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Recouper et compléter l'unité",
        "intro": "Recouper quand les parts sont différentes, puis compléter jusqu'à l'unité.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
]}
