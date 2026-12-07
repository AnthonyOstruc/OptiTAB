# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Enquêter, lire et construire des graphiques » (CE2, notion 368).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (cartes-questions d'enquête ; relevé à croix ; tris à ronds ; tableaux d'effectifs et
à double entrée ; diagrammes en barres gradués de 2 en 2, de 5 en 5 et de 10 en 10).
Vérifications : verif_quiz.py (critères d'une bonne question relus dans le texte des cartes ; croix et ronds
recomptés dans le code des figures ; totaux recalculés ; cases croisées ; hauteurs des barres relues dans le code
et rapportées à l'échelle ; erreurs des élèves retrouvées).
Parties = sections I à IV du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:4].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Mener une enquête",
    "Trier et compter",
    "Lire un tableau",
    "Le diagramme en barres",
]

_CHAPITRE = {
    "notion": 368,
    "titre": "Enquêter, lire et construire des graphiques",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : enquêter, trier et compter
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Une question bien posée",
        "partie": _P[0],
        "enonce": r"Nora prépare une enquête sur les jeux de la cour. Quelle question doit-elle poser ?",
        "figure": "a1_enonce",
        "choix": ["La question K", "La question L", "La question M", "La question N"],
        "bonne": 0,
        "explication": r"""1. **Des choix** : K propose trois jeux, billes, corde ou ballon ; M n'en propose aucun (figure).
2. **Une seule réponse** : L demande « quels jeux », au pluriel : on peut en citer plusieurs ; N pose deux questions à la fois.
3. **Conclure** : seule K propose des choix clairs et attend une seule réponse par personne.

::: resultat
La question K.
:::

::: attention Erreur fréquente
Choisir une question sans choix, comme M : chacun répond autre chose et l'on ne peut plus compter les réponses.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Une seule réponse par personne",
        "partie": _P[0],
        "enonce": r"Inès a demandé à chaque élève son goûter préféré et a noté une croix par réponse. Dans son relevé, chaque élève a donné une seule réponse.",
        "figure": "a2_enonce",
        "reponse": False,
        "explication": r"""1. **Lire chaque ligne** : une ligne par élève, une croix par réponse donnée (figure).
2. **La ligne de Tom** : elle porte deux croix, compote et gâteau.
3. **Conclure** : Tom a donné deux réponses ; Inès doit lui reposer la question pour n'en garder qu'une.

::: resultat
Faux : Tom a donné deux réponses.
:::

::: attention Erreur fréquente
Vérifier seulement que chaque élève a répondu, sans regarder s'il a donné une seule réponse.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Compter les ronds",
        "partie": _P[1],
        "enonce": r"Chaque rond est la réponse d'un élève sur son sport préféré. Associer chaque élément à son nombre.",
        "figure": "a3_enonce",
        "gauche": ["La natation", "Le judo", "La danse", "Les élèves interrogés"],
        "droite": ["$8$", "$5$", "$7$", "$20$"],
        "explication": r"""1. **Compter chaque ligne** : un rond par élève ; on pointe les ronds de la ligne, un par un (figure).
2. **Les effectifs** : natation $8$, judo $5$, danse $7$.
3. **Le total** : $8 + 5 + 7 = 20$ élèves interrogés.

::: resultat
Natation : $8$ ; judo : $5$ ; danse : $7$ ; élèves interrogés : $20$.
:::

::: attention Erreur fréquente
Compter deux fois le même rond, ou en sauter un : on pointe chaque rond une seule fois.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Vérifier le total",
        "partie": _P[1],
        "enonce": r"Léon a interrogé $18$ élèves sur leur saison préférée. D'après son tableau, il n'a oublié aucune réponse.",
        "figure": "a4_enonce",
        "reponse": True,
        "explication": r"""1. **Additionner les effectifs** : $5 + 7 + 2 + 4 = 18$ (figure).
2. **Comparer** : on retrouve les $18$ élèves interrogés.
3. **Conclure** : chaque élève a sa réponse dans le tableau : rien n'est oublié.

::: resultat
Vrai : la somme des effectifs fait bien $18$.
:::

::: attention Erreur fréquente
Compter les lignes du tableau ($4$ saisons) au lieu d'additionner les effectifs.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Lire un tri",
        "partie": _P[1],
        "enonce": r"Margot a interrogé $22$ élèves sur leur instrument préféré ; voici son tri. Cocher les phrases justes.",
        "figure": "a5_enonce",
        "choix": ["La guitare a le plus grand effectif.", r"Le piano a $2$ voix de plus que la flûte.",
                  r"Margot a trié les réponses des $22$ élèves.", "Il manque une réponse dans le tri de Margot.",
                  r"Le tambour a $1$ voix de plus que la flûte."],
        "bonnes": [0, 3, 4],
        "explication": r"""1. **Compter** : flûte $3$, piano $6$, guitare $8$, tambour $4$ ; la guitare a le plus grand effectif (figure).
2. **Comparer** : $6 - 3 = 3$, le piano a $3$ voix de plus que la flûte ; $4 - 3 = 1$ pour le tambour.
3. **Le total** : $3 + 6 + 8 + 4 = 21$, et non $22$ : il manque une réponse.

::: resultat
Justes : la guitare a le plus grand effectif ; il manque une réponse ; le tambour a $1$ voix de plus que la flûte.
:::

::: attention Erreur fréquente
Oublier de vérifier le total : $21$ ronds pour $22$ élèves, une réponse a été oubliée.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : lire un tableau et un diagramme
    {
        "id": "b1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Croiser une ligne et une colonne",
        "partie": _P[2],
        "enonce": r"Ce tableau compte les livres empruntés par la classe. Le jeudi, $14$ BD ont été empruntées.",
        "figure": "b1_enonce",
        "reponse": True,
        "explication": r"""1. **La ligne** : on suit la ligne BD (figure).
2. **La colonne** : on suit la colonne jeudi.
3. **La case commune** : elle contient $14$ : $14$ BD ont été empruntées le jeudi.

::: resultat
Vrai : la case de la ligne BD et de la colonne jeudi contient $14$.
:::

::: attention Erreur fréquente
Lire la case voisine, celle du vendredi ou celle des contes : on croise la bonne ligne et la bonne colonne.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le total d'une colonne",
        "partie": _P[2],
        "enonce": r"Combien d'élèves mangent à la cantine en tout ?",
        "figure": "b2_enonce",
        "choix": ["$27$ élèves", "$18$ élèves", "$15$ élèves", "$37$ élèves"],
        "bonne": 0,
        "explication": r"""1. **La colonne cantine** : garçons $12$, filles $15$ (figure).
2. **Additionner la colonne** : $12 + 15 = 27$.
3. **Conclure** : $27$ élèves mangent à la cantine.

::: resultat
$27$ élèves.
:::

::: attention Erreur fréquente
Additionner la ligne des garçons ($12$ et $6$) au lieu de la colonne cantine.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Construire le diagramme",
        "partie": _P[3],
        "enonce": r"On trace le diagramme en barres de ce tableau. Ranger les étapes dans l'ordre.",
        "figure": "b3_enonce",
        "etapes": ["Repérer le plus grand effectif du tableau : celui du zoo.",
                   r"Choisir une échelle de $2$ en $2$, pour que $16$ tienne en haut de l'axe.",
                   r"Graduer l'axe vertical de $2$ en $2$, en partant de zéro.",
                   "Tracer chaque barre jusqu'à son effectif, toutes de même largeur."],
        "explication": r"""1. **Le plus grand effectif** : $16$, pour le zoo (figure).
2. **L'échelle** : de $2$ en $2$, huit graduations suffisent, car $8 \times 2 = 16$ ; on gradue l'axe à partir de zéro.
3. **Les barres** : zoo $16$, cinéma $10$, musée $6$, toutes de même largeur.

::: resultat
Plus grand effectif, échelle, graduations, puis barres.
:::

::: attention Erreur fréquente
Tracer les barres avant d'avoir choisi l'échelle : la plus haute risque de sortir du graphique.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Lire avec l'échelle",
        "partie": _P[3],
        "enonce": r"La barre Théâtre s'arrête à la quatrième graduation : $4$ élèves sont inscrits au théâtre.",
        "figure": "b4_enonce",
        "reponse": False,
        "explication": r"""1. **L'échelle** : les nombres de l'axe vont de $5$ en $5$ : une graduation vaut $5$ (figure).
2. **La barre Théâtre** : elle s'arrête à la quatrième graduation, en face de $20$.
3. **Conclure** : $5 + 5 + 5 + 5 = 20$ : $20$ élèves sont inscrits, et non $4$.

::: resultat
Faux : $20$ élèves sont inscrits au théâtre.
:::

::: attention Erreur fréquente
Compter les graduations sans regarder ce que vaut chacune : ici, une graduation vaut $5$, pas $1$.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Entre deux graduations",
        "partie": _P[3],
        "enonce": r"Ce diagramme donne les points de trois équipes. Combien de points les Comètes ont-elles marqués de plus que les Éclairs ?",
        "figure": "b5_enonce",
        "nature": "nombre",
        "reponses": ["15"],
        "acceptees": ["15"],
        "refusees": ["10", "20", "65"],
        "unite": "points",
        "placeholder": "nombre",
        "explication": r"""1. **L'échelle** : les nombres de l'axe vont de $10$ en $10$ : une graduation vaut $10$ (figure).
2. **Lire les barres** : Comètes $40$ ; la barre des Éclairs s'arrête au milieu entre $20$ et $30$ : elle vaut $25$.
3. **L'écart** : on soustrait, $40 - 25 = 15$.

::: resultat
$15$ points.
:::

::: attention Erreur fréquente
Lire $20$ ou $30$ pour les Éclairs : une barre arrêtée au milieu entre deux graduations vaut le nombre du milieu.
:::""",
        "figure_corrige": "b5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Enquêter, trier et compter",
        "intro": "Poser une bonne question, relever les réponses, compter les effectifs et vérifier le total.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Lire un tableau et un diagramme",
        "intro": "Croiser une ligne et une colonne, calculer un total, tracer et lire un diagramme en barres avec son échelle.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
]}
