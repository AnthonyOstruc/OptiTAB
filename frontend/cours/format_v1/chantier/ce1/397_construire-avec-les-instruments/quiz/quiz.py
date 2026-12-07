# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Construire avec les instruments » (CE1, notion 397).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12). Format album du CE1 : énoncés courts, une image par question.
Figures : figures/figures.py (règle, équerre et compas ; figures sur quadrillage repérées en carreaux ; rectangles,
triangle rectangle et losange à l'échelle, avec leurs codages ; étapes de construction en vignettes ; au corrigé,
les déplacements, l'équerre posée et le cercle en vert).
Vérifications : verif_quiz.py (déplacements recomptés en carreaux sur les sommets du quadrillage ; carreaux et traits
recomptés ; longueurs, angles droits et côtés opposés recalculés sur les coordonnées ; erreurs des élèves retrouvées :
traits comptés au lieu des carreaux, sens du déplacement inversé, équerre au mauvais sommet, côtés égaux sans angle
droit, ouverture prise sur le mauvais côté).
Parties = sections 1 à 4 du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:4].
Aucun choix de qcm ni d'associer n'est nommé A, B, C ou D (le site met déjà ces lettres sur les boutons).
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Mes instruments",
    "Reproduire sur quadrillage",
    "Construire un rectangle",
    "Triangle rectangle et cercle",
]

_CHAPITRE = {
    "notion": 397,
    "titre": "Construire avec les instruments",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : les instruments, reproduire sur quadrillage
    {
        "id": "o1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le bon instrument",
        "partie": _P[0],
        "enonce": r"Pour vérifier qu'un angle est droit, quel instrument faut-il ?",
        "figure": "o1_enonce",
        "choix": [r"l'équerre", r"le compas", r"la règle graduée", r"le quadrillage"],
        "bonne": 0,
        "explication": r"""1. **Les trois instruments** : la règle, l'équerre et le compas (figure).
2. **Leur rôle** : la règle trace et mesure ; le compas trace les cercles ; l'équerre construit et vérifie les angles droits.
3. **Vérifier un angle droit** : on pose le coin de l'équerre au sommet.

::: resultat
Il faut l'équerre.
:::

::: attention Erreur fréquente
Vérifier un angle droit à l'œil ou avec le quadrillage : seul le coin de l'équerre permet de contrôler.
:::""",
        "figure_corrige": "o1_corrige",
    },
    {
        "id": "o2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "La règle",
        "partie": _P[0],
        "enonce": r"Avec la règle, on peut tracer un trait droit et mesurer sa longueur.",
        "figure": "o2_enonce",
        "reponse": True,
        "explication": r"""1. **Tracer** : le crayon suit le bord de la règle, le trait est droit (figure).
2. **Mesurer** : on place le $0$ au début du trait et on lit le nombre au bout.
3. **Ici** : le trait commence au $0$ et finit au $5$, il mesure $5$ cm.

::: resultat
Vrai : la règle trace et mesure.
:::

::: attention Erreur fréquente
Mesurer à partir du bord de la règle au lieu du $0$ : on ajoute un petit morceau en trop.
:::""",
        "figure_corrige": "o2_corrige",
    },
    {
        "id": "o3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Compter les carreaux",
        "partie": _P[1],
        "enonce": r"Associer chaque côté du modèle à son déplacement sur le quadrillage.",
        "figure": "o3_enonce",
        "gauche": [r"de $E$ à $F$", r"de $F$ à $G$", r"de $G$ à $H$", r"de $H$ à $E$"],
        "droite": [r"$4$ carreaux à droite", r"$3$ carreaux vers le haut", r"$2$ carreaux à gauche", r"$2$ carreaux à gauche et $3$ vers le bas"],
        "explication": r"""1. **Partir du même point** : on suit le contour à partir de $E$ (figure).
2. **Compter les carreaux** : $4$ vers la droite jusqu'à $F$, puis $3$ vers le haut jusqu'à $G$, puis $2$ vers la gauche jusqu'à $H$.
3. **Revenir au départ** : de $H$, $2$ carreaux à gauche et $3$ vers le bas ramènent en $E$.

::: resultat
$E$ à $F$ : $4$ à droite ; $F$ à $G$ : $3$ vers le haut ; $G$ à $H$ : $2$ à gauche ; $H$ à $E$ : $2$ à gauche et $3$ vers le bas.
:::

::: attention Erreur fréquente
Compter les traits du quadrillage : de $E$ à $F$, on croise $5$ traits mais on traverse $4$ carreaux.
:::""",
        "figure_corrige": "o3_corrige",
    },
    {
        "id": "o4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Les carreaux, pas les traits",
        "partie": _P[1],
        "enonce": r"Sur le modèle, il y a $5$ traits entre $E$ et $F$, en comptant ceux du bout : il faut donc avancer de $5$ carreaux.",
        "figure": "o4_enonce",
        "reponse": False,
        "explication": r"""1. **Les traits** : en comptant ceux de $E$ et de $F$, il y en a bien $5$ (figure).
2. **Les carreaux** : entre deux traits voisins, il y a un carreau ; on en traverse $4$.
3. **Avancer** : sur la copie, on avance de $4$ carreaux.

::: resultat
Faux : il faut avancer de $4$ carreaux, pas de $5$.
:::

::: attention Erreur fréquente
Compter les traits au lieu des carreaux : il y a toujours un trait de plus que de carreaux.
:::""",
        "figure_corrige": "o4_corrige",
    },
    {
        "id": "o5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Reproduire un triangle",
        "partie": _P[1],
        "enonce": r"Pour reproduire ce triangle sur le quadrillage en partant de $E$, cocher les phrases justes.",
        "figure": "o5_enonce",
        "choix": [r"De $E$ à $F$ : $5$ carreaux vers la droite.", r"De $F$ à $G$ : $3$ carreaux vers la gauche et $3$ vers le haut.",
                  r"De $G$ à $E$ : $2$ carreaux vers la gauche et $3$ vers le bas.", r"De $E$ à $F$ : $6$ carreaux vers la droite.",
                  r"De $F$ à $G$ : $3$ carreaux vers la droite et $3$ vers le haut."],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Le côté du bas** : de $E$ à $F$, on traverse $5$ carreaux vers la droite (figure).
2. **Les côtés penchés** : de $F$ à $G$, $3$ vers la gauche et $3$ vers le haut ; de $G$ à $E$, $2$ vers la gauche et $3$ vers le bas.
3. **Les autres** : $6$ compte les traits ; et $G$ est à gauche de $F$, pas à droite.

::: resultat
Justes : De $E$ à $F$ : $5$ carreaux vers la droite ; De $F$ à $G$ : $3$ carreaux vers la gauche et $3$ vers le haut ; De $G$ à $E$ : $2$ carreaux vers la gauche et $3$ vers le bas.
:::

::: attention Erreur fréquente
Se tromper de sens : on regarde sur le modèle si le point suivant est à droite ou à gauche, en haut ou en bas.
:::""",
        "figure_corrige": "o5_corrige",
    },
    # ================================================================ quiz 2 : construire un rectangle, triangle rectangle et cercle
    {
        "id": "p1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Les côtés d'un rectangle",
        "partie": _P[2],
        "enonce": r"Un rectangle de $6$ cm sur $3$ cm a deux côtés de $6$ cm et deux côtés de $3$ cm.",
        "figure": "p1_enonce",
        "reponse": True,
        "explication": r"""1. **Le rectangle** : ses côtés opposés sont égaux et ses $4$ angles sont droits (figure).
2. **Les longs côtés** : le côté du bas mesure $6$ cm, celui du haut aussi.
3. **Les petits côtés** : le côté de droite mesure $3$ cm, celui de gauche aussi.

::: resultat
Vrai : deux côtés de $6$ cm et deux côtés de $3$ cm.
:::

::: attention Erreur fréquente
Croire que les quatre côtés mesurent $6$ cm : ce serait un carré, pas un rectangle de $6$ cm sur $3$ cm.
:::""",
        "figure_corrige": "p1_corrige",
    },
    {
        "id": "p2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "L'équerre au bon sommet",
        "partie": _P[3],
        "enonce": r"On veut le triangle $EFG$ rectangle en $E$. Le côté $EF$ est tracé. Où pose-t-on le coin de l'équerre ?",
        "figure": "p2_enonce",
        "choix": [r"sur le point $E$", r"sur le point $F$", r"au milieu du côté $EF$", r"n'importe où sur la feuille"],
        "bonne": 0,
        "explication": r"""1. **Rectangle en $E$** : l'angle droit doit être au sommet $E$ (figure).
2. **Poser l'équerre** : son coin sur $E$, un bord le long de $EF$.
3. **Tracer** le deuxième côté le long de l'autre bord, placer $G$, puis relier $F$ et $G$.

::: resultat
On pose le coin de l'équerre sur le point $E$.
:::

::: attention Erreur fréquente
Poser l'équerre en $F$ : le triangle serait rectangle en $F$, pas en $E$.
:::""",
        "figure_corrige": "p2_corrige",
    },
    {
        "id": "p3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Construire un rectangle",
        "partie": _P[2],
        "enonce": r"Ranger les étapes pour construire un rectangle $EFGH$ de $7$ cm sur $4$ cm.",
        "figure": "p3_enonce",
        "etapes": [r"Tracer à la règle le côté $EF$, de $7$ cm.",
                   r"Tracer à l'équerre, en $E$ et en $F$, les deux côtés de $4$ cm.",
                   r"Relier à la règle les deux derniers points.",
                   r"Contrôler les longueurs à la règle et les angles à l'équerre, puis coder."],
        "explication": r"""1. **Le premier côté** : $EF$, tracé à la règle, à la bonne longueur (figure).
2. **Les angles droits** : l'équerre au bout de chaque côté pour tracer les côtés de $4$ cm ; puis on ferme.
3. **Le contrôle** vient à la fin : longueurs, angles, puis seulement le codage.

::: resultat
Premier côté, côtés de $4$ cm à l'équerre, fermer, contrôler et coder.
:::

::: attention Erreur fréquente
Coder un angle droit sans l'avoir vérifié : on contrôle d'abord à l'équerre, on code ensuite.
:::""",
        "figure_corrige": "p3_corrige",
    },
    {
        "id": "p4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Les angles comptent",
        "partie": _P[3],
        "enonce": r"Une figure a quatre côtés de $4$ cm : c'est sûrement un carré.",
        "figure": "p4_enonce",
        "reponse": False,
        "explication": r"""1. **Les longueurs** : avec quatre côtés de $4$ cm, on peut fermer un carré, mais aussi une figure penchée (figure).
2. **Les angles** : dans la figure penchée, l'équerre posée à un sommet ne colle pas aux deux côtés ; l'angle n'est pas droit.
3. **Conclure** : sans angles droits, ce n'est pas un carré ; « sûrement » est faux.

::: resultat
Faux : il faut aussi quatre angles droits pour un carré.
:::

::: attention Erreur fréquente
Oublier les angles : des côtés de bonne longueur ne suffisent pas.
:::""",
        "figure_corrige": "p4_corrige",
    },
    {
        "id": "p5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Un rectangle et un cercle",
        "partie": _P[3],
        "enonce": r"Dans le rectangle $EFGH$, $EF$ mesure $8$ cm et $FG$ mesure $3$ cm. Pour le cercle de centre $E$ passant par $H$, quelle ouverture du compas faut-il, en cm ?",
        "figure": "p5_enonce",
        "nature": "nombre",
        "reponses": ["3"],
        "acceptees": ["3"],
        "refusees": ["8", "11", "5"],
        "unite": "cm",
        "placeholder": "nombre",
        "explication": r"""1. **Le compas** : la pointe va sur $E$, la mine sur $H$ ; l'ouverture est la longueur $EH$ (figure).
2. **Côtés opposés** : dans un rectangle, $EH$ et $FG$ sont opposés, donc de même longueur.
3. **Conclure** : $EH$ mesure $3$ cm, comme $FG$.

::: resultat
Il faut une ouverture de $3$ cm.
:::

::: attention Erreur fréquente
Prendre $8$ cm : c'est la longueur de $EF$, pas celle de $EH$.
:::""",
        "figure_corrige": "p5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Les instruments et le quadrillage",
        "intro": "Règle, équerre, compas ; reproduire une figure en comptant les carreaux, pas les traits.",
        "duree": 6,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("o1", "o2", "o3", "o4", "o5")],
    },
    {
        "titre": "Rectangle, triangle rectangle et cercle",
        "intro": "Un côté, l'équerre au bout, fermer puis contrôler ; l'équerre au bon sommet ; le compas au bon endroit.",
        "duree": 6,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("p1", "p2", "p3", "p4", "p5")],
    },
]}
