# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Solides, patrons et espace » (CM1, notion 329).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (solides en vue orthogonale, arêtes cachées calculées par les normales des faces, cône aux
génératrices tangentes calculées, cube aux arêtes groupées, patrons pliés par roulement du cube, plans quadrillés,
trajet codé, assemblage de cubes dessiné du plus loin au plus proche).
Vérifications : verif_quiz.py (faces, arêtes et sommets recomptés, arêtes cachées recalculées, tangence du cône,
patrons testés par roulement, adresse et trajet exécutés, cubes cachés et cubes à ajouter recomptés).
Parties = sections I à V du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:5].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Les solides usuels",
    "Décrire puis fabriquer",
    "Le patron du cube",
    "Compter les cubes",
    "Se repérer et se déplacer",
]

_CHAPITRE = {
    "notion": 329,
    "titre": "Solides, patrons et espace",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : reconnaître et décrire les solides
    {
        "id": "j1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Nommer un solide",
        "partie": _P[0],
        "enonce": r"Les arêtes cachées sont en pointillés. Comment s'appelle ce solide ?",
        "figure": "j1_enonce",
        "choix": [r"une pyramide", r"un prisme droit", r"un cône", r"un pavé"],
        "bonne": 0,
        "explication": r"""1. **Les faces** : toutes les faces sont planes ; ce sont des triangles (figure).
2. **La base** : une face sert de base ; les autres triangles se réunissent en un même point, le sommet.
3. **Conclure** : une base et des triangles réunis au sommet : c'est une pyramide, ici à base triangulaire.

::: resultat
Ce solide est une pyramide.
:::

::: attention Erreur fréquente
Le confondre avec un cône à cause de la pointe : un cône a une surface courbe, la pyramide n'a que des faces planes.
:::""",
        "figure_corrige": "j1_corrige",
    },
    {
        "id": "j2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le squelette d'un cube",
        "partie": _P[1],
        "enonce": r"Pour fabriquer le squelette d'un cube d'arête $7$ cm, avec une baguette par arête, il faut $84$ cm de baguettes.",
        "reponse": True,
        "explication": r"""1. **Compter les arêtes** : $4$ arêtes en haut, $4$ en bas et $4$ verticales : $4 + 4 + 4 = 12$ arêtes (figure).
2. **Une baguette par arête** : il faut $12$ baguettes de $7$ cm.
3. **La longueur totale** : $12 \times 7 = 84$ cm.

::: resultat
Vrai : il faut $84$ cm de baguettes.
:::

::: attention Erreur fréquente
Compter les $6$ faces au lieu des $12$ arêtes : on trouverait $6 \times 7 = 42$ cm, la moitié.
:::""",
        "figure_corrige": "j2_corrige",
    },
    {
        "id": "j3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Des objets et des solides",
        "partie": _P[0],
        "enonce": r"Associer chaque objet au solide qu'il évoque.",
        "gauche": [r"une boîte à chaussures", r"une bille", r"un chapeau pointu de fête", r"une tente canadienne"],
        "droite": [r"un pavé", r"une boule", r"un cône", r"un prisme droit"],
        "explication": r"""1. **Les faces planes** : la boîte a six faces rectangulaires, c'est un pavé ; la tente a deux triangles superposables reliés par des rectangles, c'est un prisme droit (figure).
2. **Les surfaces courbes** : la bille n'a aucune face plane, c'est une boule.
3. **Une base et une pointe** : le chapeau a une base en forme de disque et une surface courbe qui monte jusqu'à une pointe, c'est un cône.

::: resultat
Boîte à chaussures : un pavé ; bille : une boule ; chapeau pointu de fête : un cône ; tente canadienne : un prisme droit.
:::

::: attention Erreur fréquente
Associer la tente à une pyramide parce que son toit est pointu : elle a deux triangles aux extrémités, reliés par des rectangles.
:::""",
        "figure_corrige": "j3_corrige",
    },
    {
        "id": "j4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Cône ou pyramide ?",
        "partie": _P[0],
        "enonce": r"Ce solide a une base et une pointe : c'est une pyramide.",
        "figure": "j4_enonce",
        "reponse": False,
        "explication": r"""1. **La base** : elle a la forme d'un disque, pas d'un polygone (figure).
2. **Le reste du solide** : c'est une surface courbe qui monte jusqu'à la pointe ; il n'y a aucune face triangulaire.
3. **Conclure** : une base en disque et une surface courbe : c'est un cône, pas une pyramide.

::: resultat
Faux : ce solide est un cône.
:::

::: attention Erreur fréquente
Se fier seulement à la pointe : une pyramide n'a que des faces planes, le cône a une surface courbe.
:::""",
        "figure_corrige": "j4_corrige",
    },
    {
        "id": "j5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Décrire un prisme",
        "partie": _P[1],
        "enonce": r"Ce prisme droit a deux bases en forme de pentagone. Les arêtes cachées sont en pointillés. Cocher les affirmations justes.",
        "figure": "j5_enonce",
        "choix": [r"Il a $7$ faces.",
                  r"Ses faces latérales sont des triangles.",
                  r"Il a $10$ arêtes.",
                  r"Il a $10$ sommets.",
                  r"Ses deux bases sont des pentagones superposables."],
        "bonnes": [0, 3, 4],
        "explication": r"""1. **Les faces** : $2$ bases en pentagone, superposables, et $5$ rectangles sur les côtés : $2 + 5 = 7$ faces ; aucune n'est un triangle (figure).
2. **Les sommets** : $5$ en haut et $5$ en bas : $5 + 5 = 10$ sommets.
3. **Les arêtes** : $5$ autour de chaque base et $5$ verticales : $5 + 5 + 5 = 15$ arêtes, et non $10$.

::: resultat
Justes : il a $7$ faces ; il a $10$ sommets ; ses deux bases sont des pentagones superposables.
:::

::: attention Erreur fréquente
Oublier les arêtes cachées ou les arêtes verticales : on compte celles des deux bases, puis celles qui les relient.
:::""",
        "figure_corrige": "j5_corrige",
    },
    # ================================================================ quiz 2 : patrons, cubes et déplacements
    {
        "id": "k1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Un patron de cube",
        "partie": _P[2],
        "enonce": r"Ce dessin de six carrés est un patron de cube.",
        "figure": "k1_enonce",
        "reponse": True,
        "explication": r"""1. **Plier en pensée** : dans chaque rangée de trois carrés, les deux carrés des bouts se relèvent face à face : ils deviennent deux faces opposées (figure).
2. **Les faces opposées** : les deux carrés du milieu deviennent aussi opposés ; on obtient trois paires, notées $a$, $b$ et $c$, et aucune face ne se pose sur une autre.
3. **Conclure** : les six carrés deviennent les six faces différentes du cube, sans trou ni chevauchement.

::: resultat
Vrai : ce dessin est un patron de cube.
:::

::: attention Erreur fréquente
Croire qu'un patron de cube doit avoir la forme d'une croix : il existe plusieurs patrons ; on teste le pliage.
:::""",
        "figure_corrige": "k1_corrige",
    },
    {
        "id": "k2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Lire une adresse",
        "partie": _P[4],
        "enonce": r"Quelle est l'adresse de la case où se trouve l'étoile ?",
        "figure": "k2_enonce",
        "choix": [r"D2", r"D3", r"B2", r"C2"],
        "bonne": 0,
        "explication": r"""1. **La colonne** : on descend de l'étoile jusqu'aux lettres : colonne D (figure).
2. **La ligne** : on va vers la gauche jusqu'aux nombres, comptés de bas en haut : ligne $2$.
3. **Écrire l'adresse** : la colonne d'abord, puis la ligne : D2.

::: resultat
L'étoile est dans la case D2.
:::

::: attention Erreur fréquente
Compter les lignes à partir du haut : on lirait la ligne $3$ ; ici, les lignes sont numérotées de bas en haut.
:::""",
        "figure_corrige": "k2_corrige",
    },
    {
        "id": "k3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Fabriquer un cube",
        "partie": _P[2],
        "enonce": r"Remettre dans l'ordre les étapes pour fabriquer un cube à partir de son patron.",
        "etapes": [r"Tracer les six carrés du patron à la règle, sur quadrillage.",
                   r"Découper le contour extérieur du patron.",
                   r"Marquer les plis en pliant le long des côtés communs.",
                   r"Rabattre les faces pour fermer le cube, sans trou ni chevauchement.",
                   r"Fixer les arêtes restées ouvertes avec du ruban adhésif."],
        "explication": r"""1. **Préparer** : on trace le patron, puis on découpe seulement son contour ; les côtés communs ne sont pas coupés (figure).
2. **Plier** : on plie le long des côtés communs, en pointillés sur le schéma.
3. **Fermer** : on rabat les faces pour fermer le cube, puis on fixe les arêtes encore ouvertes.

::: resultat
Tracer le patron ; découper le contour ; plier sur les côtés communs ; fermer le cube ; fixer les arêtes.
:::

::: attention Erreur fréquente
Découper aussi les côtés communs : le patron tombe en six carrés séparés et ne se plie plus.
:::""",
        "figure_corrige": "k3_corrige",
    },
    {
        "id": "k4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Suivre un trajet codé",
        "partie": _P[4],
        "enonce": r"Le pion est en B1 et regarde vers l'est. Il avance de $3$ cases, fait un quart de tour à gauche, puis avance de $2$ cases. Il arrive en E3 et regarde vers le sud.",
        "figure": "k4_enonce",
        "reponse": False,
        "explication": r"""1. **Avancer** : vers l'est, le pion passe de B1 à E1 en $3$ cases (figure).
2. **Tourner** : un quart de tour à gauche, quand on regarde vers l'est, fait regarder vers le nord.
3. **Avancer encore** : $2$ cases vers le nord mènent de E1 à E3 ; le pion regarde toujours vers le nord.

::: resultat
Faux : le pion arrive bien en E3, mais il regarde vers le nord, pas vers le sud.
:::

::: attention Erreur fréquente
Croire qu'un quart de tour à gauche fait regarder vers la gauche de la feuille : on tourne par rapport au regard du pion.
:::""",
        "figure_corrige": "k4_corrige",
    },
    {
        "id": "k5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Compléter un assemblage",
        "partie": _P[3],
        "enonce": r"Les colonnes de cubes reposent sur le sol, sans trou. On veut compléter cet assemblage pour obtenir un pavé de $3$ cubes de long, $2$ de large et $3$ de haut. Combien de petits cubes faut-il ajouter ?",
        "figure": "k5_enonce",
        "nature": "nombre",
        "reponses": ["7"],
        "acceptees": ["7"],
        "refusees": ["10", "18", "11"],
        "placeholder": "nombre",
        "explication": r"""1. **Compter par colonnes** : devant, $1$, $2$ et $1$ cubes ; derrière, $2$, $3$ et $2$, cubes cachés compris : $1 + 2 + 1 + 2 + 3 + 2 = 11$ (figure).
2. **Le pavé complet** : $3$ étages de $3 \times 2 = 6$ cubes : $3 \times 6 = 18$ cubes.
3. **Ce qui manque** : $18 - 11 = 7$.

::: resultat
Il faut ajouter $7$ petits cubes.
:::

::: attention Erreur fréquente
Oublier les cubes cachés derrière ou sous les autres : on n'en compterait que $8$ et on croirait qu'il en manque $10$.
:::""",
        "figure_corrige": "k5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Reconnaître et décrire les solides",
        "intro": "Nommer les solides usuels, distinguer faces planes et surfaces courbes, compter faces, arêtes et sommets.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("j1", "j2", "j3", "j4", "j5")],
    },
    {
        "titre": "Patrons, cubes et déplacements",
        "intro": "Reconnaître un patron de cube, fabriquer un cube, compter des cubes cachés, lire une adresse et suivre un trajet.",
        "duree": 8,
        "parties": _P[2:5],
        "questions": [_Q[i] for i in ("k1", "k2", "k3", "k4", "k5")],
    },
]}
