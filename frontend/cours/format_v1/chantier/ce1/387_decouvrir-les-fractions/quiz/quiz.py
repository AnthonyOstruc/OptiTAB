# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Découvrir les fractions » (CE1, notion 387).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12). Format album du CE1 : énoncés courts, une image par question.
Figures : figures/figures.py (drapeau, crêpe aux morceaux inégaux, carré coupé par ses diagonales, tarte, bandes,
tablette, rubans de même longueur, galette ; au corrigé, la part en vert, le nombre de parts égales et la fraction).
Vérifications : verif_quiz.py (parts relues dans les figures : égales ou non, nombre de parts, parts coloriées ;
fraction et nom recalculés ; rangement des parts recalculé ; erreurs des élèves retrouvées : morceaux inégaux,
haut et bas inversés, un huitième cru plus grand qu'un quart, traits comptés à la place des parts).
Parties = sections 1 à 4 du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:4].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Le tout et les parts égales",
    "Un demi, un quart, un tiers",
    "Lire une fraction",
    "Refaire le tout",
]

_CHAPITRE = {
    "notion": 387,
    "titre": "Découvrir les fractions",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : le tout, les parts égales, les noms
    {
        "id": "f1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Une part sur trois",
        "partie": _P[1],
        "enonce": r"Le drapeau est partagé en $3$ bandes égales ; une est coloriée. Quelle fraction du drapeau est coloriée ?",
        "figure": "f1_enonce",
        "choix": [r"un tiers", r"un demi", r"un quart", r"un sixième"],
        "bonne": 0,
        "explication": r"""1. **Le tout** : le drapeau entier, partagé en $3$ parts égales (figure).
2. **Une part sur trois** : $1$ part coloriée sur $3$ parts égales.
3. **Le nom** : $3$ parts égales, ce sont des tiers : $\dfrac{1}{3}$.

::: resultat
Un tiers du drapeau est colorié : $\dfrac{1}{3}$.
:::

::: attention Erreur fréquente
Dire « un demi » parce qu'il y a une bande coloriée et deux blanches : on compte toutes les parts du tout, ici $3$.
:::""",
        "figure_corrige": "f1_corrige",
    },
    {
        "id": "f2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Des parts égales",
        "partie": _P[0],
        "enonce": r"Une crêpe est coupée en $4$ morceaux. Le morceau colorié est un quart de la crêpe.",
        "figure": "f2_enonce",
        "reponse": False,
        "explication": r"""1. **Regarder les morceaux** : ils n'ont pas la même taille (figure).
2. **Des quarts** : il faut $4$ parts **égales** ; ici, le morceau colorié est plus gros que les autres.
3. **Un vrai quart** : les pointillés partagent la crêpe en $4$ parts égales.

::: resultat
Faux : les morceaux ne sont pas égaux, ce ne sont pas des quarts.
:::

::: attention Erreur fréquente
Compter seulement les morceaux : $4$ morceaux ne sont des quarts que s'ils sont égaux.
:::""",
        "figure_corrige": "f2_corrige",
    },
    {
        "id": "f3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Quatre figures",
        "partie": _P[1],
        "enonce": r"Associer chaque figure à sa fraction coloriée.",
        "figure": "f3_enonce",
        "gauche": [r"Figure E", r"Figure F", r"Figure G", r"Figure H"],
        "droite": [r"un demi", r"un tiers", r"un quart", r"un sixième"],
        "explication": r"""1. **Compter les parts égales** de chaque tout : E : $2$ ; F : $3$ ; G : $4$ ; H : $6$ (figure).
2. **Une part** est coloriée dans chaque figure.
3. **Le nom** vient du nombre de parts : demi, tiers, quart, sixième.

::: resultat
E : un demi ; F : un tiers ; G : un quart ; H : un sixième.
:::

::: attention Erreur fréquente
Se laisser tromper par la forme : un quart peut être un carré, une bande ou un disque ; on compte les parts égales.
:::""",
        "figure_corrige": "f3_corrige",
    },
    {
        "id": "f4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Des quarts en triangles",
        "partie": _P[0],
        "enonce": r"Le carré est coupé par ses deux diagonales en $4$ triangles. Chaque triangle est un quart du carré.",
        "figure": "f4_enonce",
        "reponse": True,
        "explication": r"""1. **Le tout** : le carré entier (figure).
2. **Comparer les parts** : les $4$ triangles sont pareils ; en tournant le carré, ils se superposent.
3. **Des quarts** : $4$ parts égales, donc chaque triangle est $\dfrac{1}{4}$ du carré.

::: resultat
Vrai : chaque triangle est un quart du carré.
:::

::: attention Erreur fréquente
Croire qu'un quart doit être un petit carré : la forme peut changer, il faut seulement $4$ parts égales.
:::""",
        "figure_corrige": "f4_corrige",
    },
    {
        "id": "f5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Partager une tarte",
        "partie": _P[0],
        "enonce": r"On partage équitablement une tarte entre $5$ amis. Cocher les phrases justes.",
        "figure": "f5_enonce",
        "choix": [r"Les $5$ parts doivent être égales.", r"Chaque ami a un cinquième de la tarte.",
                  r"$5$ cinquièmes font la tarte entière.", r"Chaque ami a un cinquième, même si une part est plus grosse.",
                  r"Chaque ami a $\dfrac{5}{1}$ de la tarte."],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Équitablement** : les $5$ parts sont égales (figure).
2. **Le nom** : $5$ parts égales, ce sont des cinquièmes ; chaque ami a $\dfrac{1}{5}$ de la tarte, et les $5$ parts refont la tarte.
3. **Les autres** : une part plus grosse n'est plus un cinquième ; et $\dfrac{5}{1}$ inverse le haut et le bas.

::: resultat
Justes : Les $5$ parts doivent être égales ; Chaque ami a un cinquième de la tarte ; $5$ cinquièmes font la tarte entière.
:::

::: attention Erreur fréquente
Écrire $\dfrac{5}{1}$ : en bas, le nombre de parts égales ($5$) ; en haut, la part prise ($1$).
:::""",
        "figure_corrige": "f5_corrige",
    },
    # ================================================================ quiz 2 : lire une fraction, refaire le tout
    {
        "id": "g1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le nombre du bas",
        "partie": _P[2],
        "enonce": r"Dans $\dfrac{1}{6}$, le $6$ du bas dit combien de parts on prend.",
        "figure": "g1_enonce",
        "reponse": False,
        "explication": r"""1. **En bas** : le nombre de parts égales du tout, ici $6$ (figure).
2. **En haut** : le nombre de parts prises, ici $1$.
3. **Lire** : $\dfrac{1}{6}$, un sixième : $1$ part prise sur $6$ parts égales.

::: resultat
Faux : le $6$ dit en combien de parts égales on partage le tout.
:::

::: attention Erreur fréquente
Inverser le haut et le bas : en bas, les parts du tout ; en haut, celles qu'on prend.
:::""",
        "figure_corrige": "g1_corrige",
    },
    {
        "id": "g2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Écrire la fraction",
        "partie": _P[2],
        "enonce": r"La tablette a $8$ carreaux égaux ; un carreau est colorié. Quelle fraction de la tablette est coloriée ?",
        "figure": "g2_enonce",
        "choix": [r"$\dfrac{1}{8}$", r"$\dfrac{8}{1}$", r"$\dfrac{1}{7}$", r"$\dfrac{7}{8}$"],
        "bonne": 0,
        "explication": r"""1. **Le tout** : la tablette entière, $8$ carreaux égaux : en bas, $8$ (figure).
2. **La part prise** : $1$ carreau colorié : en haut, $1$.
3. **Écrire et lire** : $\dfrac{1}{8}$, un huitième.

::: resultat
$\dfrac{1}{8}$ de la tablette est colorié : un huitième.
:::

::: attention Erreur fréquente
Écrire $\dfrac{1}{7}$ en comptant les carreaux blancs : en bas, on compte tous les carreaux du tout.
:::""",
        "figure_corrige": "g2_corrige",
    },
    {
        "id": "g3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Du plus petit au plus grand",
        "partie": _P[3],
        "enonce": r"Quatre rubans pareils sont partagés en $3$, $8$, $2$ et $4$ parts égales. Ranger les parts du plus petit au plus grand.",
        "figure": "g3_enonce",
        "etapes": [r"Un huitième : $\dfrac{1}{8}$ du ruban.",
                   r"Un quart : $\dfrac{1}{4}$ du ruban.",
                   r"Un tiers : $\dfrac{1}{3}$ du ruban.",
                   r"Un demi : $\dfrac{1}{2}$ du ruban."],
        "explication": r"""1. **Le même tout** : les quatre rubans ont la même longueur (figure).
2. **Plus de parts, parts plus petites** : partagé en $8$, chaque part est la plus petite ; partagé en $2$, la plus grande.
3. **Ranger** : $8$ parts, puis $4$, puis $3$, puis $2$.

::: resultat
Du plus petit au plus grand : $\dfrac{1}{8}$, $\dfrac{1}{4}$, $\dfrac{1}{3}$, $\dfrac{1}{2}$.
:::

::: attention Erreur fréquente
Croire que $\dfrac{1}{8}$ est plus grand que $\dfrac{1}{4}$ parce que $8$ est plus grand que $4$ : plus on partage, plus la part est petite.
:::""",
        "figure_corrige": "g3_corrige",
    },
    {
        "id": "g4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Refaire la galette",
        "partie": _P[3],
        "enonce": r"Une galette est partagée en $3$ parts égales. Il faut $3$ tiers pour refaire la galette entière.",
        "figure": "g4_enonce",
        "reponse": True,
        "explication": r"""1. **Un tiers** : une des $3$ parts égales (figure).
2. **Assembler** : $1$ tiers, $2$ tiers, $3$ tiers : toutes les parts sont là.
3. **Le tout** : $3$ tiers refont la galette entière.

::: resultat
Vrai : $3$ tiers font la galette entière.
:::

::: attention Erreur fréquente
Penser qu'un tiers suffit, ou qu'il en faut $4$ : il faut autant de parts que le nombre du bas.
:::""",
        "figure_corrige": "g4_corrige",
    },
    {
        "id": "g5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Combien de dixièmes ?",
        "partie": _P[3],
        "enonce": r"La bande est partagée en $10$ parts égales. Combien de dixièmes faut-il pour refaire la bande entière ?",
        "figure": "g5_enonce",
        "nature": "nombre",
        "reponses": ["10"],
        "acceptees": ["10"],
        "refusees": ["1", "9"],
        "unite": "dixièmes",
        "placeholder": "nombre",
        "explication": r"""1. **Un dixième** : une des $10$ parts égales de la bande (figure).
2. **Assembler** : on met les parts bout à bout jusqu'à couvrir toute la bande.
3. **Compter** : il faut les $10$ parts, donc $10$ dixièmes.

::: resultat
Il faut $10$ dixièmes.
:::

::: attention Erreur fréquente
Compter les traits entre les parts ($9$) : on compte les parts, il y en a $10$.
:::""",
        "figure_corrige": "g5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Des parts égales et leurs noms",
        "intro": "Repérer le tout, vérifier que les parts sont égales, reconnaître un demi, un tiers, un quart.",
        "duree": 6,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("f1", "f2", "f3", "f4", "f5")],
    },
    {
        "titre": "Lire une fraction, refaire le tout",
        "intro": "Le nombre du bas et celui du haut, ranger des parts, compter les parts qui refont le tout.",
        "duree": 6,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("g1", "g2", "g3", "g4", "g5")],
    },
]}
