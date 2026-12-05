# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Comparer des masses : g, kg et t » (CE2, notion 358).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (balances à deux plateaux, penchées ou en équilibre, masses marquées empilées ; tableau
des échanges ; tableau m c d u pour la place des zéros ; tableau des unités et des repères ; masses rangées ; barre
du sac dont on retire une partie).
Vérifications : verif_quiz.py (chaque balance relue : côté le plus bas = plus lourd, équilibre = même masse ; chaque
échange et chaque calcul refaits en grammes ; pièges recalculés : grammes et kilogrammes ajoutés sans échange, zéros
mal placés, taille prise pour la masse, kilogramme oublié dans un retrait).
Parties = sections I à IV du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:4].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Lire une balance",
    "Les unités de masse",
    "Comparer des masses",
    "Choisir et estimer",
]

_CHAPITRE = {
    "notion": 358,
    "titre": "Comparer des masses : g, kg et t",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : la balance et les unités
    {
        "id": "g1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Une balance qui penche",
        "partie": _P[0],
        "enonce": r"La balance penche. Quel objet est le plus lourd ?",
        "figure": "g1_enonce",
        "choix": ["Le melon", "La brique de lait", "Les deux ont la même masse", "On ne peut pas les comparer"],
        "bonne": 0,
        "explication": r"""1. **Regarder les plateaux** : le plateau du melon est plus bas que celui de la brique de lait (figure).
2. **La règle** : le plateau le plus bas porte la masse la plus grande.
3. **Conclure** : le melon est plus lourd ; il y aurait égalité seulement si les plateaux étaient au même niveau.

::: resultat
Le melon.
:::

::: attention Erreur fréquente
Croire que le plateau le plus haut porte l'objet le plus lourd : c'est le plus lourd qui fait descendre son plateau.
:::""",
        "figure_corrige": "g1_corrige",
    },
    {
        "id": "g2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Peser avec des masses marquées",
        "partie": _P[0],
        "enonce": r"La balance est en équilibre. L'ananas pèse $820$ g.",
        "figure": "g2_enonce",
        "reponse": True,
        "explication": r"""1. **L'équilibre** : les plateaux sont au même niveau, donc les deux côtés ont la même masse (figure).
2. **Réunir les masses marquées** : $500 + 200 + 100 + 20 = 820$.
3. **Conclure** : l'ananas pèse autant que les masses, soit $820$ g.

::: resultat
Vrai : l'ananas pèse $820$ g.
:::

::: attention Erreur fréquente
Oublier une des masses marquées : on les additionne toutes.
:::""",
        "figure_corrige": "g2_corrige",
    },
    {
        "id": "g3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Échanger les unités de masse",
        "partie": _P[1],
        "enonce": r"Associer chaque masse à son écriture dans une unité plus petite.",
        "gauche": [r"$5$ kg", r"$2$ t", r"$4$ kg et $60$ g", r"$4$ kg et $600$ g"],
        "droite": [r"$5\,000$ g", r"$2\,000$ kg", r"$4\,060$ g", r"$4\,600$ g"],
        "explication": r"""1. **Les relations** : $1\,\text{kg}=1\,000\,\text{g}$ et $1\,\text{t}=1\,000\,\text{kg}$ (figure).
2. **Multiplier par mille** : $5 \times 1\,000 = 5\,000$ ; $2 \times 1\,000 = 2\,000$.
3. **Ajouter le reste** : $4\,000 + 60 = 4\,060$ et $4\,000 + 600 = 4\,600$.

::: resultat
$5$ kg : $5\,000$ g ; $2$ t : $2\,000$ kg ; $4$ kg et $60$ g : $4\,060$ g ; $4$ kg et $600$ g : $4\,600$ g.
:::

::: attention Erreur fréquente
Confondre $60$ g et $600$ g : les $60$ g s'écrivent dans les dizaines, pas dans les centaines.
:::""",
        "figure_corrige": "g3_corrige",
    },
    {
        "id": "g4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "La place des zéros",
        "partie": _P[1],
        "enonce": r"Rayan dit : « $2$ kg et $7$ g font $2\,700$ g. »",
        "reponse": False,
        "explication": r"""1. **Échanger les kilogrammes** : $2$ kg font $2\,000$ g (figure).
2. **Ajouter les grammes** : $2\,000 + 7 = 2\,007$ ; le $7$ va dans les unités.
3. **Comprendre l'erreur** : $2\,700$ g, c'est $2$ kg et $700$ g.

::: resultat
Faux : $2$ kg et $7$ g font $2\,007$ g.
:::

::: attention Erreur fréquente
Écrire le $7$ juste après le $2$ : il faut garder les zéros des centaines et des dizaines.
:::""",
        "figure_corrige": "g4_corrige",
    },
    {
        "id": "g5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Peser en kilogrammes et en grammes",
        "partie": _P[0],
        "enonce": r"La balance est en équilibre. Cocher les affirmations justes.",
        "figure": "g5_enonce",
        "choix": [r"La citrouille pèse $2\,320$ g.",
                  r"La citrouille pèse $2$ kg et $320$ g.",
                  r"La citrouille pèse moins de $3$ kg.",
                  r"La citrouille pèse $322$ g.",
                  r"La citrouille pèse plus de $3$ kg."],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **L'équilibre** : la citrouille pèse autant que les masses marquées (figure).
2. **Une unité commune** : $2$ kg font $2\,000$ g, puis $2\,000 + 200 + 100 + 20 = 2\,320$.
3. **Écrire et comparer** : $2\,320$ g, c'est $2$ kg et $320$ g ; et $2\,320 < 3\,000$.

::: resultat
Justes : la citrouille pèse $2\,320$ g, soit $2$ kg et $320$ g, donc moins de $3$ kg.
:::

::: attention Erreur fréquente
Ajouter $2 + 200 + 100 + 20 = 322$ sans échanger les kilogrammes en grammes.
:::""",
        "figure_corrige": "g5_corrige",
    },
    # ================================================================ quiz 2 : comparer, choisir, estimer
    {
        "id": "h1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Comparer kilogrammes et grammes",
        "partie": _P[2],
        "enonce": r"$3$ kg, c'est plus lourd que $2\,900$ g.",
        "reponse": True,
        "explication": r"""1. **Une unité commune** : $3$ kg font $3\,000$ g (figure).
2. **Comparer** : $3\,000 > 2\,900$.
3. **Conclure** : sur une balance, le plateau des $3$ kg descendrait.

::: resultat
Vrai : $3\,\text{kg}=3\,000\,\text{g}$, plus que $2\,900$ g.
:::

::: attention Erreur fréquente
Comparer $3$ et $2\,900$ sans échanger : les nombres ne sont pas dans la même unité.
:::""",
        "figure_corrige": "h1_corrige",
    },
    {
        "id": "h2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Estimer la masse d'un œuf",
        "partie": _P[3],
        "enonce": r"Quelle est la masse la plus vraisemblable pour un œuf de poule ?",
        "choix": [r"$60$ g", r"$60$ kg", r"$60$ t", r"$6$ kg"],
        "bonne": 0,
        "explication": r"""1. **Une petite masse** : un œuf se tient dans la main ; on compte en grammes (figure).
2. **Comparer à un repère** : il faut plus de $15$ œufs pour équilibrer un paquet de farine de $1$ kg.
3. **Choisir** : $60$ g convient ; $6$ kg ou $60$ kg, c'est la masse d'un bébé ou d'un adulte.

::: resultat
$60$ g.
:::

::: attention Erreur fréquente
Garder le bon nombre avec une mauvaise unité : $60$ kg n'est pas la masse d'un œuf.
:::""",
        "figure_corrige": "h2_corrige",
    },
    {
        "id": "h3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Ranger des masses",
        "partie": _P[2],
        "enonce": r"Ranger ces objets du plus léger au plus lourd.",
        "etapes": [r"Un sac de farine de $1$ kg.",
                   r"Une boule de pâte de $1\,009$ g.",
                   r"Un pot de peinture de $1$ kg et $90$ g.",
                   r"Un chou de $1\,900$ g."],
        "explication": r"""1. **Une unité commune** : tout en grammes : $1$ kg font $1\,000$ g ; $1$ kg et $90$ g font $1\,090$ g (figure).
2. **Comparer les nombres** : $1\,000 < 1\,009 < 1\,090 < 1\,900$.
3. **Ranger** : la farine, la pâte, la peinture, puis le chou.

::: resultat
Du plus léger au plus lourd : farine ($1\,000$ g), pâte ($1\,009$ g), peinture ($1\,090$ g), chou ($1\,900$ g).
:::

::: attention Erreur fréquente
Lire $1$ kg et $90$ g comme $1\,900$ g : les $90$ g vont dans les dizaines.
:::""",
        "figure_corrige": "h3_corrige",
    },
    {
        "id": "h4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "La taille ne donne pas la masse",
        "partie": _P[2],
        "enonce": r"Un grand oreiller pèse $800$ g et un petit pot de miel pèse $1$ kg et $100$ g. L'oreiller est le plus lourd, car il est plus gros.",
        "reponse": False,
        "explication": r"""1. **Une unité commune** : $1$ kg et $100$ g font $1\,100$ g (figure).
2. **Comparer** : $1\,100 > 800$.
3. **Conclure** : le petit pot de miel est plus lourd ; la taille ne dit pas la masse.

::: resultat
Faux : le pot de miel ($1\,100$ g) est plus lourd que l'oreiller ($800$ g).
:::

::: attention Erreur fréquente
Juger à la taille : un gros objet peut être léger, un petit objet peut être lourd.
:::""",
        "figure_corrige": "h4_corrige",
    },
    {
        "id": "h5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Ce qui reste dans le cageot",
        "partie": _P[2],
        "enonce": r"Un cageot contient $3$ kg de pommes de terre. On en retire $1$ kg et $400$ g. Combien de grammes de pommes de terre reste-t-il ?",
        "figure": "h5_enonce",
        "nature": "nombre",
        "reponses": ["1600"],
        "acceptees": ["1600", "1 600"],
        "refusees": ["2600", "4400"],
        "placeholder": "nombre",
        "unite": "g",
        "explication": r"""1. **Une unité commune** : $3$ kg font $3\,000$ g ; $1$ kg et $400$ g font $1\,400$ g (figure).
2. **Retirer** : $3\,000 - 1\,400 = 1\,600$.
3. **Vérifier** : $1\,600 + 1\,400 = 3\,000$ : on retrouve le cageot plein.

::: resultat
Il reste $1\,600$ g de pommes de terre.
:::

::: attention Erreur fréquente
Oublier le kilogramme retiré ($2\,600$ g), ou ajouter au lieu de retirer ($4\,400$ g).
:::""",
        "figure_corrige": "h5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "La balance et les unités",
        "intro": "Lire une balance, peser avec des masses marquées et échanger g, kg et t.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("g1", "g2", "g3", "g4", "g5")],
    },
    {
        "titre": "Comparer et estimer",
        "intro": "Comparer et calculer dans une même unité, choisir une unité et estimer.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("h1", "h2", "h3", "h4", "h5")],
    },
]}
