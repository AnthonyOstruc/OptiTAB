# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Solides et patrons du cube » (CE2, notion 366).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (solides en perspective cavalière : arêtes cachées calculées par l'orientation des
faces, en pointillés ; cylindre, cône et boule : contours tangents calculés, moitié cachée de la base en pointillés ;
patrons du cube : pliage simulé, carré par carré).
Vérifications : verif_quiz.py (visibilité des arêtes recalculée ; relation d'Euler ; contour du cône tangent à sa
base ; faces du pavé mesurées ; pliage des assemblages recalculé en faisant rouler un cube sur le patron ; faces
opposées retrouvées).
Parties = sections I à V du cours (cours_*.txt) ; quiz _P[0:3] et _P[3:5].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Des solides",
    "Face, arête, sommet",
    "Cube et pavé",
    "Les pyramides",
    "Les patrons du cube",
]

_CHAPITRE = {
    "notion": 366,
    "titre": "Solides et patrons du cube",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : solides, faces et pavés
    {
        "id": "w1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Aucune face plane",
        "partie": _P[0],
        "enonce": r"Lequel de ces solides n'a aucune face plane ?",
        "choix": ["La boule", "Le cylindre", "Le cône", "Le cube"],
        "bonne": 0,
        "explication": r"""1. **Le cylindre et le cône** : le cylindre a deux faces planes en disque, le cône en a une (figure).
2. **Le cube** : ses six faces sont planes : ce sont des carrés.
3. **La boule** : elle est arrondie de partout, elle n'a aucune face plane.

::: resultat
La boule.
:::

::: attention Erreur fréquente
Penser au cylindre parce qu'il roule : il roule sur son côté arrondi, mais ses deux bases sont planes.
:::""",
        "figure_corrige": "w1_corrige",
    },
    {
        "id": "w2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Face ou arête",
        "partie": _P[1],
        "enonce": r"La partie colorée de ce pavé est une arête.",
        "figure": "w2_enonce",
        "reponse": False,
        "explication": r"""1. **La partie colorée** : c'est une surface plane, le dessus du pavé (figure).
2. **Les mots** : une surface plane est une face ; une arête est le segment où deux faces se rejoignent.
3. **Conclure** : la partie colorée est une face, pas une arête.

::: resultat
Faux : c'est une face.
:::

::: attention Erreur fréquente
Confondre face et arête : la face est une surface, l'arête est un segment.
:::""",
        "figure_corrige": "w2_corrige",
    },
    {
        "id": "w3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Objets et solides",
        "partie": _P[0],
        "enonce": r"Associer chaque objet au solide dont il a la forme.",
        "gauche": ["un chapeau pointu de fête", "une bille", "une brique de jus de fruits", "une pile électrique"],
        "droite": ["un cône", "une boule", "un pavé", "un cylindre"],
        "explication": r"""1. **Le chapeau pointu** : une base ronde et plate, et une pointe : un cône (figure).
2. **La bille** : arrondie de partout : une boule ; **la brique** : six faces rectangulaires : un pavé.
3. **La pile** : deux bases en disque, et elle roule sur son côté : un cylindre.

::: resultat
Chapeau pointu : cône ; bille : boule ; brique : pavé ; pile : cylindre.
:::

::: attention Erreur fréquente
Confondre le cône et le cylindre : le cône a une seule base et une pointe, le cylindre a deux bases.
:::""",
        "figure_corrige": "w3_corrige",
    },
    {
        "id": "w4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Des faces carrées",
        "partie": _P[2],
        "enonce": r"Ce pavé mesure $5$ cm de longueur, $5$ cm de profondeur et $3$ cm de hauteur. Toutes ses faces sont des carrés.",
        "figure": "w4_enonce",
        "reponse": False,
        "explication": r"""1. **Le dessus et le dessous** : $5$ cm sur $5$ cm : ce sont deux carrés (figure).
2. **Les quatre autres faces** : $5$ cm sur $3$ cm : ce sont des rectangles qui ne sont pas des carrés.
3. **Conclure** : seules deux faces sont carrées ; ce pavé n'est pas un cube.

::: resultat
Faux : seules deux faces sont des carrés.
:::

::: attention Erreur fréquente
Juger sur une seule face : on regarde les trois mesures, longueur, profondeur et hauteur.
:::""",
        "figure_corrige": "w4_corrige",
    },
    {
        "id": "w5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Préparer les faces d'un pavé",
        "partie": _P[2],
        "enonce": r"Hugo veut construire un pavé de $6$ cm de longueur, $4$ cm de largeur et $2$ cm de hauteur avec des faces découpées. Cocher les affirmations justes.",
        "choix": [r"Il lui faut $6$ rectangles.", "Il lui faut six rectangles identiques.", r"Il lui faut deux rectangles de $6$ cm sur $4$ cm.",
                  "Il lui faut un carré.", r"Il lui faut deux rectangles de $4$ cm sur $2$ cm."],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Le nombre de faces** : un pavé a six faces, donc il faut $6$ rectangles (figure).
2. **Les paires** : les faces opposées sont identiques : deux de $6$ cm sur $4$ cm, deux de $6$ cm sur $2$ cm, deux de $4$ cm sur $2$ cm.
3. **Pas de carré** : les trois mesures sont différentes, donc aucune face n'est carrée.

::: resultat
Justes : il faut $6$ rectangles, dont deux de $6$ cm sur $4$ cm et deux de $4$ cm sur $2$ cm.
:::

::: attention Erreur fréquente
Préparer six rectangles identiques : seules les faces opposées sont pareilles.
:::""",
        "figure_corrige": "w5_corrige",
    },
    # ================================================================ quiz 2 : pyramides et patrons
    {
        "id": "x1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Nommer une pyramide",
        "partie": _P[3],
        "enonce": r"Ce solide est une pyramide à base triangulaire.",
        "figure": "x1_enonce",
        "reponse": True,
        "explication": r"""1. **La base** : le solide est posé sur un triangle (figure).
2. **Les autres faces** : ce sont des triangles qui montent tous vers la même pointe : c'est une pyramide.
3. **Le nom** : on nomme une pyramide d'après sa base : pyramide à base triangulaire.

::: resultat
Vrai : c'est une pyramide à base triangulaire.
:::

::: attention Erreur fréquente
Oublier la base cachée, dessinée en partie en pointillés : elle compte aussi.
:::""",
        "figure_corrige": "x1_corrige",
    },
    {
        "id": "x2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Reconnaître un patron",
        "partie": _P[4],
        "enonce": r"Chaque assemblage a six carrés identiques. Lequel est un patron du cube ?",
        "figure": "x2_enonce",
        "choix": ["L'assemblage M", "L'assemblage K", "L'assemblage L", "L'assemblage N"],
        "bonne": 0,
        "explication": r"""1. **Plier en pensée** : on choisit un carré pour le dessous, puis on relève les autres autour (figure).
2. **K, L et N** : deux carrés viennent sur la même face, une face reste ouverte (en orange).
3. **M** : les six carrés donnent six faces différentes : le cube se ferme.

::: resultat
L'assemblage M.
:::

::: attention Erreur fréquente
Choisir un assemblage parce qu'il a six carrés : tous en ont six, c'est la disposition qui compte.
:::""",
        "figure_corrige": "x2_corrige",
    },
    {
        "id": "x3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Compter les arêtes",
        "partie": _P[3],
        "enonce": r"On compte les arêtes d'une pyramide dont la base a $5$ côtés. Ranger les étapes dans l'ordre.",
        "figure": "x3_enonce",
        "etapes": [r"Compter les arêtes de la base, une par côté : il y en a $5.$",
                   r"Compter les arêtes qui montent à la pointe, une par sommet de la base : il y en a $5.$",
                   r"Ajouter les deux groupes : $5 + 5 = 10.$",
                   r"Conclure : la pyramide a $10$ arêtes en tout."],
        "explication": r"""1. **La base** : on compte d'abord ses côtés : $5$ arêtes (figure).
2. **Ce qui monte** : il monte une arête depuis chaque sommet de la base : $5$ arêtes.
3. **Le total** : $5 + 5 = 10$ arêtes.

::: resultat
Base, arêtes qui montent, addition, conclusion : $10$ arêtes.
:::

::: attention Erreur fréquente
Oublier les arêtes cachées en pointillés, ou compter seulement celles qui montent.
:::""",
        "figure_corrige": "x3_corrige",
    },
    {
        "id": "x4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Faces opposées",
        "partie": _P[4],
        "enonce": r"On plie ce patron pour former un cube. Les carrés K et L deviennent deux faces opposées.",
        "figure": "x4_enonce",
        "reponse": True,
        "explication": r"""1. **La rangée de trois** : K et L sont dans la même rangée, séparés par un seul carré (figure).
2. **Le pliage** : le carré du milieu devient le dessous ; K et L se relèvent de part et d'autre et se font face.
3. **Conclure** : K et L sont deux faces opposées du cube.

::: resultat
Vrai : K et L deviennent deux faces opposées.
:::

::: attention Erreur fréquente
Croire que deux carrés éloignés sur le patron restent éloignés sur le cube : on suit le pliage carré par carré.
:::""",
        "figure_corrige": "x4_corrige",
    },
    {
        "id": "x5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Les faces d'une pyramide",
        "partie": _P[3],
        "enonce": r"Une pyramide a une base à $6$ côtés. Combien a-t-elle de faces en tout ?",
        "figure": "x5_enonce",
        "nature": "nombre",
        "reponses": ["7"],
        "acceptees": ["7"],
        "refusees": ["6", "12"],
        "unite": "faces",
        "placeholder": "nombre",
        "explication": r"""1. **Les faces qui montent** : une face triangulaire part de chaque côté de la base : $6$ faces (figure).
2. **La base** : elle compte aussi : $1$ face.
3. **Le total** : $1 + 6 = 7$ faces.

::: resultat
$7$ faces.
:::

::: attention Erreur fréquente
Oublier la base et répondre $6$, ou compter les arêtes au lieu des faces.
:::""",
        "figure_corrige": "x5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Solides, faces et pavés",
        "intro": "Reconnaître les solides, distinguer face, arête et sommet, décrire un cube et un pavé.",
        "duree": 8,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("w1", "w2", "w3", "w4", "w5")],
    },
    {
        "titre": "Pyramides et patrons",
        "intro": "Nommer une pyramide, compter ses arêtes et ses faces, reconnaître et plier un patron du cube.",
        "duree": 8,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("x1", "x2", "x3", "x4", "x5")],
    },
]}
