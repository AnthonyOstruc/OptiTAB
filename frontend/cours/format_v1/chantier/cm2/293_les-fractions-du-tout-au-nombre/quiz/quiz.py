# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Les fractions, du tout au nombre » (CM2, notion 293).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (bandes partagées en parts égales, unités regroupées, demi-droites graduées avec ou sans
le zéro, rubans mesurés avec une unité u, tableaux de décomposition).
Vérifications : verif_quiz.py (fractions lues sur les bandes, décompositions et encadrements recalculés, pas des
graduations comptés, mesures recalculées, ordre unique, appariement unique, éléments des figures relus).
Parties = sections I à VII du cours (cours_*.txt) ; quiz _P[0:4] et _P[4:7].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Partager une unité en parts égales",
    "Une fraction peut dépasser une unité",
    "Décomposer et recomposer",
    "Encadrer par deux entiers consécutifs",
    "Les fractions sont des nombres",
    "Mesurer une longueur",
    "Trois façons de voir une fraction",
]

_CHAPITRE = {
    "notion": 293,
    "titre": "Les fractions, du tout au nombre",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : lire, décomposer, encadrer
    {
        "id": "g1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Une bande en dixièmes",
        "partie": _P[0],
        "enonce": r"La bande entière est l'unité ; elle est partagée en parts égales (figure). Quelle fraction de la bande est colorée ?",
        "figure": "g1_enonce",
        "choix": [r"$\dfrac{7}{10}$", r"$\dfrac{10}{7}$", r"$\dfrac{7}{3}$", r"$\dfrac{3}{10}$"],
        "bonne": 0,
        "explication": r"""1. **Compter les parts de l'unité** : la bande est partagée en $10$ parts égales : c'est le dénominateur (figure).
2. **Compter les parts prises** : $7$ parts sont colorées : c'est le numérateur.
3. **Écrire et lire** : $\dfrac{7}{10}$ se lit « sept dixièmes » ; les $3$ parts blanches forment les $\dfrac{3}{10}$ restants de la bande.

::: resultat
La partie colorée représente $\dfrac{7}{10}$ de la bande (sept dixièmes).
:::

::: attention Erreur fréquente
Comparer les parts colorées aux parts blanches ($\dfrac{7}{3}$) : le dénominateur compte **toutes** les parts de l'unité, ici $10$.
:::""",
        "figure_corrige": "g1_corrige",
    },
    {
        "id": "g2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Neuvièmes et quarts",
        "partie": _P[0],
        "enonce": r"Comme $9 > 4$, la fraction $\dfrac{1}{9}$ est plus grande que la fraction $\dfrac{1}{4}$.",
        "reponse": False,
        "explication": r"""1. **Prendre la même unité** : deux bandes de même longueur, l'une partagée en $9$ parts égales, l'autre en $4$ (figure).
2. **Comparer une part** : plus on partage l'unité, plus les parts sont petites : un neuvième est plus petit qu'un quart.
3. **Conclure** : même numérateur $1$ ; le plus grand dénominateur donne la plus petite fraction : $\dfrac{1}{9} < \dfrac{1}{4}$.

::: resultat
Faux : $\dfrac{1}{9} < \dfrac{1}{4}$, car une bande partagée en $9$ a des parts plus petites qu'une bande partagée en $4$.
:::

::: attention Erreur fréquente
Comparer les dénominateurs comme des nombres entiers : un plus grand dénominateur donne des parts **plus petites**.
:::""",
        "figure_corrige": "g2_corrige",
    },
    {
        "id": "g3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Six unités en septièmes",
        "partie": _P[1],
        "enonce": r"Une fraction de dénominateur $7$ est égale au nombre entier $6$. Quel est son numérateur ?",
        "nature": "nombre",
        "reponses": ["42"],
        "acceptees": ["42"],
        "refusees": ["13", "6", "35", "49"],
        "placeholder": "numérateur",
        "explication": r"""1. **Une unité en septièmes** : une unité, c'est $7$ septièmes : $\dfrac{7}{7} = 1$ (figure).
2. **Six unités** : $6$ unités font $6 \times 7 = 42$ septièmes.
3. **Contrôler** : $42 = 6 \times 7$ : le numérateur est un multiple du dénominateur, et $\dfrac{42}{7} = 6$.

::: resultat
Le numérateur est $42$ : $\dfrac{42}{7} = 6$.
:::

::: attention Erreur fréquente
Additionner $6 + 7 = 13$ : chaque unité contient **sept** septièmes, il faut multiplier.
:::""",
        "figure_corrige": "g3_corrige",
    },
    {
        "id": "g4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Des neuvièmes regroupés",
        "partie": _P[2],
        "enonce": r"Avec $\dfrac{38}{9}$, on peut former $4$ unités complètes et il reste $\dfrac{2}{9}$ : $\dfrac{38}{9} = 4 + \dfrac{2}{9}$.",
        "reponse": True,
        "explication": r"""1. **Faire des groupes de $9$** : une unité, c'est $9$ neuvièmes ; $4 \times 9 = 36$ et $5 \times 9 = 45$ : on forme $4$ unités, pas $5$ (figure).
2. **Le reste** : $38 - 36 = 2$ neuvièmes, et $2 < 9$ : il reste moins d'une unité.
3. **Contrôler dans l'autre sens** : $4 \times 9 + 2 = 38$ neuvièmes : on retrouve $\dfrac{38}{9}$.

::: resultat
Vrai : $\dfrac{38}{9} = 4 + \dfrac{2}{9}$, car $38 = 4 \times 9 + 2$ avec $2 < 9$.
:::

::: attention Erreur fréquente
S'arrêter à $3$ unités ($3 + \dfrac{11}{9}$) : il reste alors $11$ neuvièmes, plus qu'une unité ; on peut encore former un groupe de $9$.
:::""",
        "figure_corrige": "g4_corrige",
    },
    {
        "id": "g5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Deux entiers voisins",
        "partie": _P[3],
        "enonce": r"Cocher les encadrements justes par deux entiers consécutifs.",
        "choix": [r"$4 < \dfrac{31}{7} < 5$",
                  r"$2 < \dfrac{27}{9} < 3$",
                  r"$6 < \dfrac{20}{3} < 7$",
                  r"$3 < \dfrac{29}{7} < 4$",
                  r"$5 \leq \dfrac{40}{8} < 6$"],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Décomposer chaque fraction** : $31 = 4 \times 7 + 3$ ; $20 = 6 \times 3 + 2$ ; $29 = 4 \times 7 + 1$ ; $27 = 3 \times 9$ et $40 = 5 \times 8$, sans reste (figure).
2. **Encadrer** : $4 < \dfrac{31}{7} < 5$ et $6 < \dfrac{20}{3} < 7$ ; $\dfrac{29}{7} = 4 + \dfrac{1}{7}$ est entre $4$ et $5$, pas entre $3$ et $4$.
3. **Les fractions entières** : $\dfrac{27}{9} = 3$, donc $3 \leq \dfrac{27}{9} < 4$ : l'encadrement entre $2$ et $3$ ne convient pas ; $\dfrac{40}{8} = 5$, donc $5 \leq \dfrac{40}{8} < 6$ est juste.

::: resultat
Justes : $4 < \dfrac{31}{7} < 5$ ; $6 < \dfrac{20}{3} < 7$ ; $5 \leq \dfrac{40}{8} < 6$.
:::

::: attention Erreur fréquente
Oublier le cas de l'égalité : quand la fraction est un entier ($\dfrac{27}{9} = 3$), elle n'est pas strictement entre deux entiers ; on écrit $\leq$.
:::""",
        "figure_corrige": "g5_corrige",
    },
    # ================================================================ quiz 2 : graduer, mesurer, trois regards
    {
        "id": "h1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Une graduation en tiers",
        "partie": _P[4],
        "enonce": r"Sur cette demi-droite graduée régulièrement (figure), le point $A$ repère le nombre $\dfrac{7}{3}$.",
        "figure": "h1_enonce",
        "reponse": True,
        "explication": r"""1. **Compter les intervalles d'une unité** : entre $0$ et $1$, il y a $3$ intervalles égaux : un pas vaut $\dfrac{1}{3}$ (figure).
2. **Compter les pas** : de $0$ à $A$, il y a $7$ pas ; $A$ est aussi $1$ pas après $2$.
3. **Écrire le nombre** : $7$ pas de $\dfrac{1}{3}$ font $\dfrac{7}{3}$ ; et $2 \times 3 + 1 = 7$ : $2 + \dfrac{1}{3} = \dfrac{7}{3}$.

::: resultat
Vrai : $A$ repère $\dfrac{7}{3} = 2 + \dfrac{1}{3}$.
:::

::: attention Erreur fréquente
Compter les traits au lieu des intervalles : entre $0$ et $1$, il y a $4$ traits mais seulement $3$ intervalles ; on lirait des quarts.
:::""",
        "figure_corrige": "h1_corrige",
    },
    {
        "id": "h2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le ruban et l'unité u",
        "partie": _P[5],
        "enonce": r"On mesure le ruban $AB$ avec l'unité $u$, partagée en $5$ parts égales ; les petits traits de $AB$ ont le même écart (figure). Quelle est la longueur de $AB$ ?",
        "figure": "h2_enonce",
        "choix": [r"$\dfrac{14}{5}\,u$", r"$\dfrac{4}{5}\,u$", r"$\dfrac{6}{5}\,u$", r"$\dfrac{5}{14}\,u$"],
        "bonne": 0,
        "explication": r"""1. **Reporter l'unité** : on reporte $u$ deux fois sur $AB$, sans trou ni chevauchement ; il reste un morceau plus court que $u$ (figure).
2. **Mesurer le reste** : ce morceau couvre $4$ des $5$ parts de $u$ : il mesure $\dfrac{4}{5}\,u$.
3. **Écrire la mesure** : $2\,u$ et $\dfrac{4}{5}\,u$, soit $2 \times 5 + 4 = 14$ cinquièmes de $u$.

::: resultat
$AB = \dfrac{14}{5}\,u = \left(2 + \dfrac{4}{5}\right)u$.
:::

::: attention Erreur fréquente
Ne garder que le morceau restant ($\dfrac{4}{5}\,u$) : il faut compter **toutes** les parts depuis $A$, y compris celles des unités reportées.
:::""",
        "figure_corrige": "h2_corrige",
    },
    {
        "id": "h3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Placer un point sans le zéro",
        "partie": _P[4],
        "enonce": r"On veut placer le point $P$ au nombre $\dfrac{27}{5}$ sur cette portion de demi-droite graduée, où le zéro n'est pas visible (figure). Remettre les étapes dans l'ordre.",
        "figure": "h3_enonce",
        "etapes": [
            r"$27 = 5 \times 5 + 2$ : on forme $5$ unités de cinq cinquièmes, et il reste $2$ cinquièmes.",
            r"Donc $\dfrac{27}{5} = 5 + \dfrac{2}{5}$ : le point $P$ est entre $5$ et $6.$",
            r"Entre $5$ et $6$, on compte $5$ intervalles égaux : un pas vaut $\dfrac{1}{5}.$",
            r"On part de la graduation $5$ et on avance de $2$ pas de $\dfrac{1}{5}.$",
            r"On marque $P$ sur ce trait : il repère $5 + \dfrac{2}{5} = \dfrac{27}{5}.$",
        ],
        "explication": r"""1. **Décomposer** : $27 = 5 \times 5 + 2$, donc $\dfrac{27}{5} = 5 + \dfrac{2}{5}$ : $P$ est entre $5$ et $6$ (figure).
2. **Lire la graduation** : entre deux entiers voisins, il y a $5$ intervalles égaux : un pas vaut $\dfrac{1}{5}$.
3. **Placer** : partir de $5$ (le zéro n'est pas sur le dessin) et avancer de $2$ pas, puis marquer $P$.

::: resultat
Décomposer, situer entre $5$ et $6$, lire le pas ($\dfrac{1}{5}$), avancer de $2$ pas depuis $5$, marquer $P$.
:::

::: attention Erreur fréquente
Compter les pas depuis le premier trait visible comme s'il valait $0$ : ce trait vaut $4$ ; on part de l'entier connu le plus proche.
:::""",
        "figure_corrige": "h3_corrige",
    },
    {
        "id": "h4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Le ruban de Yanis",
        "partie": _P[5],
        "enonce": r"Un ruban mesure $3$ unités $u$ et encore $\dfrac{2}{9}$ de $u$. Yanis écrit que sa longueur est $\dfrac{5}{9}\,u$.",
        "reponse": False,
        "explication": r"""1. **Changer les unités en parts** : chaque unité $u$ contient $9$ neuvièmes ; $3$ unités font $3 \times 9 = 27$ neuvièmes (figure).
2. **Ajouter le reste** : $27 + 2 = 29$ neuvièmes : le ruban mesure $\dfrac{29}{9}\,u$.
3. **Contrôler l'ordre de grandeur** : $\dfrac{5}{9}\,u$ est plus court qu'une seule unité, alors que le ruban dépasse $3\,u$.

::: resultat
Faux : le ruban mesure $\left(3 + \dfrac{2}{9}\right)u = \dfrac{29}{9}\,u$, et non $\dfrac{5}{9}\,u$.
:::

::: attention Erreur fréquente
Additionner l'entier et le numérateur ($3 + 2 = 5$) : une unité vaut **neuf** neuvièmes, pas un seul.
:::""",
        "figure_corrige": "h4_corrige",
    },
    {
        "id": "h5",
        "type": "associer",
        "niveau": "Approfondissement",
        "theme": "Une fraction, trois regards",
        "partie": _P[6],
        "enonce": r"Associer chaque description à la fraction qui lui correspond.",
        "gauche": [r"$2$ bandes pleines et $5$ septièmes d'une autre bande",
                   r"Un ruban de $3\,u$ et un tiers de $u$",
                   r"Le point $3$ pas après $1$, sur une graduation en cinquièmes",
                   r"Le point $1$ pas avant $3$, sur une graduation en sixièmes"],
        "droite": [r"$\dfrac{19}{7}$", r"$\dfrac{10}{3}$", r"$\dfrac{8}{5}$", r"$\dfrac{17}{6}$"],
        "explication": r"""1. **Une partie** : $2$ bandes pleines font $2 \times 7 = 14$ septièmes ; avec $5$ de plus : $\dfrac{19}{7}$ (figure).
2. **Une mesure** : $3\,u$ font $3 \times 3 = 9$ tiers de $u$ ; avec un tiers de plus : $\dfrac{10}{3}\,u$.
3. **Des nombres** : $1 + \dfrac{3}{5} = \dfrac{8}{5}$ ; un pas avant $3$ : $3 \times 6 - 1 = 17$ sixièmes, soit $\dfrac{17}{6}$.

::: resultat
Les bandes : $\dfrac{19}{7}$. Le ruban : $\dfrac{10}{3}$. Trois pas après $1$ : $\dfrac{8}{5}$. Un pas avant $3$ : $\dfrac{17}{6}$.
:::

::: attention Erreur fréquente
Avancer au lieu de reculer : $1$ pas **avant** $3$ donne $\dfrac{17}{6}$, et non $3 + \dfrac{1}{6} = \dfrac{19}{6}$.
:::""",
        "figure_corrige": "h5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Lire, regrouper et encadrer",
        "intro": "Lire une fraction sur une bande, comparer des parts, écrire un entier en fraction, décomposer en unités et encadrer entre deux entiers.",
        "duree": 6,
        "parties": _P[0:4],
        "questions": [_Q[i] for i in ("g1", "g2", "g3", "g4", "g5")],
    },
    {
        "titre": "Graduer, mesurer et voir autrement",
        "intro": "Lire et placer une fraction sur une demi-droite graduée, mesurer avec une unité u et relier les trois façons de voir une fraction.",
        "duree": 6,
        "parties": _P[4:7],
        "questions": [_Q[i] for i in ("h1", "h2", "h3", "h4", "h5")],
    },
]}
