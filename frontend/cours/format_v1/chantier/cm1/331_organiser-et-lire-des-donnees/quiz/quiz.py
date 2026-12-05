# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Organiser et lire des données » (CM1, notion 331).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (relevé à bâtons, tableaux simples et à double entrée, diagrammes en barres, points
et courbes dans un repère quadrillé avec légende).
Vérifications : verif_quiz.py (bâtons recomptés, totaux recalculés dans les deux sens, hauteurs des barres et des
points relues dans les schémas, écarts recalculés).
Parties = sections I à V du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:5].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "De la question au tableau",
    "Croiser une ligne et une colonne",
    "Construire et lire des barres",
    "Placer des points et lire une évolution",
    "Lire deux courbes avec leur légende",
]

_CHAPITRE = {
    "notion": 331,
    "titre": "Organiser et lire des données",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : recueillir et lire des tableaux
    {
        "id": "n1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Compter des bâtons",
        "partie": _P[0],
        "enonce": r"À la question « Quel est ton animal préféré ? », Inès note chaque réponse par un bâton, en groupant les bâtons par cinq. Combien d'élèves ont choisi le chat ?",
        "figure": "n1_enonce",
        "choix": [r"$13$", r"$3$", r"$11$", r"$15$"],
        "bonne": 0,
        "explication": r"""1. **Repérer les paquets** : sur la ligne du chat, il y a $2$ paquets barrés ; chaque paquet compte $5$ bâtons (figure).
2. **Les bâtons seuls** : il reste $3$ bâtons à côté des paquets.
3. **Additionner** : $5 + 5 + 3 = 13$.

::: resultat
$13$ élèves ont choisi le chat.
:::

::: attention Erreur fréquente
Oublier le trait qui barre chaque paquet : on compterait $4$ bâtons par paquet et on trouverait $4 + 4 + 3 = 11$.
:::""",
        "figure_corrige": "n1_corrige",
    },
    {
        "id": "n2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Vérifier le total",
        "partie": _P[0],
        "enonce": r"Chaque élève interrogé a choisi un seul sport. D'après ce tableau, $25$ élèves ont répondu.",
        "figure": "n2_enonce",
        "reponse": True,
        "explication": r"""1. **Une réponse par élève** : chaque élève est compté une seule fois, dans une seule catégorie (figure).
2. **Additionner les effectifs** : $7 + 6 + 9 + 3 = 25$, catégorie « autre » comprise.
3. **Comparer** : la somme des effectifs est bien égale au nombre d'élèves annoncé.

::: resultat
Vrai : $25$ élèves ont répondu.
:::

::: attention Erreur fréquente
Oublier la catégorie « autre » : on ne trouverait que $7 + 6 + 9 = 22$ élèves.
:::""",
        "figure_corrige": "n2_corrige",
    },
    {
        "id": "n3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Un tableau à double entrée",
        "partie": _P[1],
        "enonce": r"Ce tableau donne l'atelier choisi par les enfants de deux groupes d'un centre de loisirs ; chaque enfant a choisi un seul atelier. Associer chaque question à sa réponse.",
        "figure": "n3_enonce",
        "gauche": [r"les Lutins, en cuisine", r"le jardinage, deux groupes réunis", r"les Castors, tous ateliers", r"tous les enfants"],
        "droite": [r"$13$ enfants", r"$22$ enfants", r"$21$ enfants", r"$41$ enfants"],
        "explication": r"""1. **Une case** : ligne « Lutins », colonne « cuisine » : $13$ enfants (figure).
2. **Un total de colonne ou de ligne** : jardinage : $7 + 15 = 22$ ; Castors : $6 + 15 = 21$.
3. **Le total général, dans les deux sens** : par les lignes, $20 + 21 = 41$ ; par les colonnes, $19 + 22 = 41$.

::: resultat
Lutins en cuisine : $13$ enfants ; jardinage : $22$ enfants ; Castors : $21$ enfants ; tous les enfants : $41$.
:::

::: attention Erreur fréquente
Prendre une case pour un total : $15$ ne compte que les Castors en jardinage, pas tout le jardinage.
:::""",
        "figure_corrige": "n3_corrige",
    },
    {
        "id": "n4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Une case n'est pas un total",
        "partie": _P[1],
        "enonce": r"Ce tableau donne le jeu choisi par les élèves de deux classes à la récréation ; chaque élève a choisi un seul jeu. En tout, $14$ élèves ont choisi le ballon.",
        "figure": "n4_enonce",
        "reponse": False,
        "explication": r"""1. **Lire la case** : $14$ est au croisement de la ligne « CE2 » et de la colonne « ballon » : il ne concerne que le CE2 (figure).
2. **Le total de la colonne** : $14 + 8 = 22$ élèves ont choisi le ballon.
3. **Conclure** : en tout, ce sont $22$ élèves, et non $14$.

::: resultat
Faux : en tout, $22$ élèves ont choisi le ballon.
:::

::: attention Erreur fréquente
Prendre une case pour un total : une case ne concerne qu'une ligne et une colonne ; le total additionne toute la colonne.
:::""",
        "figure_corrige": "n4_corrige",
    },
    {
        "id": "n5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Compléter une enquête",
        "partie": _P[0],
        "enonce": r"Lina a interrogé $20$ camarades sur leur couleur préférée ; chacun a donné une seule réponse. Cocher les affirmations justes.",
        "figure": "n5_enonce",
        "choix": [r"L'effectif de la catégorie « autre » est $5$.",
                  r"On peut oublier les réponses « autre ».",
                  r"La somme des quatre effectifs est $20$.",
                  r"Le vert a $4$ réponses de moins que le bleu.",
                  r"Le rouge a plus de réponses que le vert."],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **L'effectif manquant** : $8 + 3 + 4 = 15$ et $20 - 15 = 5$ : la catégorie « autre » compte $5$ réponses (figure).
2. **Le total** : $8 + 3 + 4 + 5 = 20$ ; sans la catégorie « autre », le total ne redonnerait pas les $20$ élèves.
3. **Comparer** : $8 - 4 = 4$, le vert a $4$ réponses de moins que le bleu ; le rouge, avec $3$ réponses, en a moins que le vert.

::: resultat
Justes : l'effectif de « autre » est $5$ ; la somme des quatre effectifs est $20$ ; le vert a $4$ réponses de moins que le bleu.
:::

::: attention Erreur fréquente
Laisser de côté les réponses imprévues : elles vont dans la catégorie « autre », sinon le total ne redonne pas le nombre d'élèves interrogés.
:::""",
        "figure_corrige": "n5_corrige",
    },
    # ================================================================ quiz 2 : barres, points et courbes
    {
        "id": "o1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Un écart entre deux barres",
        "partie": _P[2],
        "enonce": r"Ce diagramme donne le nombre de sorties en kayak d'un club, du lundi au jeudi. Le jeudi, il y a eu $10$ sorties de plus que le mercredi.",
        "figure": "o1_enonce",
        "reponse": True,
        "explication": r"""1. **L'échelle d'abord** : sur l'axe vertical, un intervalle vaut $5$ (figure).
2. **Lire les deux barres** : mercredi, $10$ sorties ; jeudi, $20$ sorties.
3. **L'écart** : $20 - 10 = 10$ sorties de plus.

::: resultat
Vrai : le jeudi, il y a eu $10$ sorties de plus que le mercredi.
:::

::: attention Erreur fréquente
Compter les intervalles sans lire l'échelle : $2$ intervalles d'écart ne font pas $2$ sorties, mais $2 \times 5 = 10$ sorties.
:::""",
        "figure_corrige": "o1_corrige",
    },
    {
        "id": "o2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Lire un point",
        "partie": _P[3],
        "enonce": r"On a mesuré un tournesol une fois par semaine ; chaque mesure est un point. Quelle était sa hauteur à la semaine $3$ ?",
        "figure": "o2_enonce",
        "choix": [r"$40$ cm", r"$60$ cm", r"$3$ cm", r"$30$ cm"],
        "bonne": 0,
        "explication": r"""1. **L'axe horizontal** : on part de la semaine $3$ (figure).
2. **Monter jusqu'au point** : on monte tout droit jusqu'au point de la semaine $3$.
3. **L'axe vertical** : du point, on va horizontalement jusqu'à l'axe des hauteurs : on lit $40$ cm.

::: resultat
À la semaine $3$, le tournesol mesurait $40$ cm.
:::

::: attention Erreur fréquente
Confondre les deux axes : $3$ est le numéro de la semaine ; la hauteur se lit sur l'axe vertical.
:::""",
        "figure_corrige": "o2_corrige",
    },
    {
        "id": "o3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Comparer deux courbes",
        "partie": _P[4],
        "enonce": r"Ce graphique donne la température de l'eau de deux bassins, A et B, relevée chaque jour à midi. Remettre dans l'ordre les étapes pour trouver l'écart de température entre les deux bassins au jour $3$.",
        "figure": "o3_enonce",
        "etapes": [r"Lire la légende : les ronds pour le bassin A, les carrés pour le bassin B.",
                   r"Repérer le jour $3$ sur l'axe horizontal.",
                   r"Lire les deux températures du jour $3$ : $24$ °C pour A et $20$ °C pour B.",
                   r"Calculer l'écart : $24 - 20 = 4.$",
                   r"Répondre avec l'unité : l'écart est de $4$ °C."],
        "explication": r"""1. **La légende d'abord** : les ronds reliés par un trait plein donnent le bassin A ; les carrés reliés par des tirets, le bassin B (figure).
2. **Au même moment** : au jour $3$, on lit $24$ °C pour A et $20$ °C pour B.
3. **Calculer et répondre** : $24 - 20 = 4$ ; l'écart est de $4$ °C.

::: resultat
Lire la légende ; repérer le jour $3$ ; lire $24$ °C et $20$ °C ; calculer $24 - 20 = 4$ ; répondre $4$ °C.
:::

::: attention Erreur fréquente
Comparer les deux bassins à des jours différents : on lit les deux courbes au même jour, sur la même verticale.
:::""",
        "figure_corrige": "o3_corrige",
    },
    {
        "id": "o4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Entre deux mesures",
        "partie": _P[3],
        "enonce": r"On a mesuré la profondeur d'une mare le premier jour de chaque mois. On peut affirmer que le $15$ avril, l'eau était profonde d'exactement $30$ cm.",
        "figure": "o4_enonce",
        "reponse": False,
        "explication": r"""1. **Les mesures** : un point par mois ; $35$ cm le premier avril et $25$ cm le premier mai (figure).
2. **Entre deux points** : aucune mesure n'a été faite le $15$ avril.
3. **Conclure** : $30$ cm n'est qu'une supposition ; on ne peut pas affirmer une valeur exacte.

::: resultat
Faux : entre deux mesures, on ne connaît pas la profondeur exacte.
:::

::: attention Erreur fréquente
Prendre le milieu entre deux points pour une mesure : l'eau a pu baisser vite, puis lentement ; seule une mesure faite le $15$ avril le dirait.
:::""",
        "figure_corrige": "o4_corrige",
    },
    {
        "id": "o5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Additionner les barres",
        "partie": _P[2],
        "enonce": r"Ce diagramme donne les votes pour le nom de la mascotte de l'école ; chaque élève a voté une seule fois. Combien d'élèves ont voté ?",
        "figure": "o5_enonce",
        "nature": "nombre",
        "reponses": ["38"],
        "acceptees": ["38"],
        "refusees": ["19", "4", "14"],
        "placeholder": "nombre d'élèves",
        "unite": "élèves",
        "explication": r"""1. **L'échelle** : les nombres vont de $4$ en $4$, et chaque intervalle vaut $2$ (figure).
2. **Lire chaque barre** : Pirouette $8$, Caramel $14$, Filou $6$, Noisette $10$.
3. **Additionner** : $8 + 14 + 6 + 10 = 38$.

::: resultat
$38$ élèves ont voté.
:::

::: attention Erreur fréquente
Croire qu'un intervalle vaut $1$ : on lirait $4$, $7$, $3$ et $5$, et on trouverait $19$, la moitié du vrai total.
:::""",
        "figure_corrige": "o5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Recueillir et lire des tableaux",
        "intro": "Compter des réponses, vérifier un total, lire une case et des totaux dans un tableau à double entrée.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("n1", "n2", "n3", "n4", "n5")],
    },
    {
        "titre": "Barres, points et courbes",
        "intro": "Lire l'échelle d'un diagramme en barres, lire un point, ne rien inventer entre deux mesures, comparer deux courbes.",
        "duree": 8,
        "parties": _P[2:5],
        "questions": [_Q[i] for i in ("o1", "o2", "o3", "o4", "o5")],
    },
]}
