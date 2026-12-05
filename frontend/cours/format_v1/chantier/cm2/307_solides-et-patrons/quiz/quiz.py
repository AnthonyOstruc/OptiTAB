# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Solides et patrons » (CM2, notion 307).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (cône, pyramide à base hexagonale, quatre solides et leurs sommets, six carrés en U,
patron en escalier, patron d'un pavé, pavé à bouts carrés, assemblages de cubes, plan des hauteurs, vues).
Vérifications : verif_quiz.py (faces vues et arêtes cachées recalculées, sommets comptés, relation d'Euler, patrons
pliés en trois dimensions, faces opposées, assemblages recomptés, vues recalculées, reconstruction unique à partir
des vues, ordre des étapes, données absentes des sources).
Parties = sections I à VI du cours (cours_*.txt) ; quiz _P[0:3] et _P[3:6].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Les solides usuels",
    "Décrire un polyèdre",
    "Le patron d'un cube",
    "Le patron d'un pavé",
    "Compter un assemblage de cubes",
    "Les vues",
]

_CHAPITRE = {
    "notion": 307,
    "titre": "Solides et patrons",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : solides, sommets, patrons du cube
    {
        "id": "m1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le cône",
        "partie": _P[0],
        "enonce": r"Un cône a une face plane, le disque de sa base. Pourtant, ce n'est pas un polyèdre.",
        "reponse": True,
        "explication": r"""1. **La règle** : un polyèdre n'a que des faces planes, sans aucune partie arrondie (figure).
2. **Le cône** : sa base est un disque plat, mais le reste du cône est une surface courbe qui monte jusqu'à la pointe.
3. **Conclure** : une seule surface courbe suffit : le cône n'est pas un polyèdre.

::: resultat
Vrai : le cône a une face plane et une surface courbe, ce n'est pas un polyèdre.
:::

::: attention Erreur fréquente
Croire qu'un solide pointu est forcément un polyèdre, comme une pyramide : c'est la surface courbe qui décide, pas la pointe.
:::""",
        "figure_corrige": "m1_corrige",
    },
    {
        "id": "m2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Nommer un solide",
        "partie": _P[0],
        "enonce": r"Comment s'appelle ce solide ? Les arêtes cachées sont en pointillés.",
        "figure": "m2_enonce",
        "choix": [r"Une pyramide", r"Un prisme droit", r"Un cône", r"Un pavé droit"],
        "bonne": 0,
        "explication": r"""1. **Observer les faces** : une seule base, un hexagone, en dessous, et six faces triangulaires (figure).
2. **Le sommet commun** : les six triangles se rejoignent en un même point, en haut : c'est une pyramide.
3. **Écarter les autres** : un cône a une surface courbe ; un prisme droit a deux bases égales et des faces rectangulaires ; un pavé droit n'a que des faces rectangulaires.

::: resultat
Ce solide est une pyramide ; sa base est un hexagone.
:::

::: attention Erreur fréquente
Le prendre pour un cône parce qu'il est pointu : ici, toutes les faces sont planes.
:::""",
        "figure_corrige": "m2_corrige",
    },
    {
        "id": "m3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Compter les sommets",
        "partie": _P[1],
        "enonce": r"Associer chaque solide à son nombre de sommets. Les arêtes cachées sont en pointillés.",
        "figure": "m3_enonce",
        "gauche": [r"Le cube", r"La pyramide à base triangulaire", r"La pyramide à base pentagonale",
                   r"Le prisme droit à bases pentagonales"],
        "droite": [r"$8$ sommets", r"$4$ sommets", r"$6$ sommets", r"$10$ sommets"],
        "explication": r"""1. **Un sommet** : c'est un point où des arêtes se rejoignent ; on compte aussi ceux du bout des arêtes cachées, en pointillés (figure).
2. **Les pyramides** : les sommets de la base, plus le sommet du haut : $3 + 1 = 4$ pour la base triangulaire, $5 + 1 = 6$ pour la base pentagonale.
3. **Le cube et le prisme** : deux bases, chacune avec ses sommets : $4 + 4 = 8$ pour le cube, $5 + 5 = 10$ pour le prisme à bases pentagonales.

::: resultat
Cube : $8$ sommets. Pyramide à base triangulaire : $4$. Pyramide à base pentagonale : $6$. Prisme à bases pentagonales : $10$.
:::

::: attention Erreur fréquente
Oublier les sommets cachés derrière le solide, au bout des arêtes en pointillés.
:::""",
        "figure_corrige": "m3_corrige",
    },
    {
        "id": "m4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Six carrés ne suffisent pas",
        "partie": _P[2],
        "enonce": r"Ces six carrés, pliés le long de leurs côtés communs, forment un cube.",
        "figure": "m4_enonce",
        "reponse": False,
        "explication": r"""1. **Le tour** : la ligne de quatre carrés se replie en faisant le tour du cube (figure).
2. **Les deux carrés du haut** : l'un est collé au premier carré de la ligne, l'autre au dernier ; au pliage, ils se rabattent tous les deux sur le même côté du cube et se superposent.
3. **Conclure** : le côté d'en face reste ouvert : il manque une face.

::: resultat
Faux : deux carrés se superposent et un côté reste ouvert ; ce n'est pas un patron de cube.
:::

::: attention Erreur fréquente
Compter seulement les carrés : il y en a bien six, mais il faut imaginer le pliage pour vérifier que chacun devient une face différente.
:::""",
        "figure_corrige": "m4_corrige",
    },
    {
        "id": "m5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Les faces opposées",
        "partie": _P[2],
        "enonce": r"On plie ce patron pour former un cube. Cocher les paires de faces opposées.",
        "figure": "m5_enonce",
        "choix": [r"$A$ et $C$ sont opposées.",
                  r"$C$ et $D$ sont opposées.",
                  r"$B$ et $E$ sont opposées.",
                  r"$A$ et $F$ sont opposées.",
                  r"$D$ et $F$ sont opposées."],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Les lignes de trois** : sur la ligne $A$, $B$, $C$, le premier et le troisième carré sont opposés : $A$ et $C$ ; de même, sur la ligne $D$, $E$, $F$ : $D$ et $F$ (figure).
2. **La dernière paire** : il reste $B$ et $E$ : ce sont les deux dernières faces, opposées l'une à l'autre.
3. **Écarter les autres** : $C$ et $D$ ont un côté commun, ce sont des faces voisines ; $A$ et $F$, loin l'une de l'autre sur le patron, se touchent par une arête une fois le cube fermé.

::: resultat
Justes : $A$ et $C$, $B$ et $E$, $D$ et $F$.
:::

::: attention Erreur fréquente
Croire que deux carrés éloignés sur le patron sont opposés sur le cube : $A$ et $F$ deviennent voisines.
:::""",
        "figure_corrige": "m5_corrige",
    },
    # ================================================================ quiz 2 : patron d'un pavé, assemblages, vues
    {
        "id": "n1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Les faces d'un pavé",
        "partie": _P[3],
        "enonce": r"Un pavé droit mesure $6\ \text{cm}$ de long, $3\ \text{cm}$ de large et $2\ \text{cm}$ de haut. Combien de rectangles de $6\ \text{cm}$ sur $2\ \text{cm}$ son patron contient-il ?",
        "choix": [r"$2$", r"$1$", r"$4$", r"$6$"],
        "bonne": 0,
        "explication": r"""1. **Les faces d'un pavé** : $6$ faces, rangées en trois paires de faces superposables (figure).
2. **Les trois paires** : $6\ \text{cm}$ sur $3\ \text{cm}$ pour le dessus et le dessous, $6\ \text{cm}$ sur $2\ \text{cm}$ pour le devant et l'arrière, $3\ \text{cm}$ sur $2\ \text{cm}$ pour les deux côtés.
3. **Compter** : la paire de $6\ \text{cm}$ sur $2\ \text{cm}$ compte $2$ rectangles.

::: resultat
Le patron contient $2$ rectangles de $6\ \text{cm}$ sur $2\ \text{cm}$.
:::

::: attention Erreur fréquente
Répondre $4$ en pensant que toutes les faces du tour ont la même taille : les deux côtés ne mesurent que $3\ \text{cm}$ sur $2\ \text{cm}$.
:::""",
        "figure_corrige": "n1_corrige",
    },
    {
        "id": "n2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Un pavé à bouts carrés",
        "partie": _P[3],
        "enonce": r"Un pavé droit de $7\ \text{cm}$ de long, $2\ \text{cm}$ de large et $2\ \text{cm}$ de haut a exactement deux faces carrées.",
        "reponse": True,
        "explication": r"""1. **Les trois paires** : le dessus et le dessous, le devant et l'arrière mesurent $7\ \text{cm}$ sur $2\ \text{cm}$ ; les deux bouts mesurent $2\ \text{cm}$ sur $2\ \text{cm}$ (figure).
2. **Repérer les carrés** : seuls les deux bouts ont leurs côtés égaux, $2\ \text{cm}$ et $2\ \text{cm}$.
3. **Conclure** : les deux bouts sont des carrés ; les quatre autres faces sont des rectangles allongés.

::: resultat
Vrai : le pavé a deux faces carrées, à ses deux bouts.
:::

::: attention Erreur fréquente
Croire qu'un pavé droit n'a jamais de face carrée : seul le cube a ses six faces carrées, mais un pavé peut en avoir deux.
:::""",
        "figure_corrige": "n2_corrige",
    },
    {
        "id": "n3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Le plan des hauteurs",
        "partie": _P[4],
        "enonce": r"Les piles de cet assemblage sont posées sur la table, sans cube suspendu. Remettre dans l'ordre les étapes pour compter ses cubes avec le plan des hauteurs.",
        "figure": "n3_enonce",
        "etapes": [r"Repérer toutes les piles, même celles de l'arrière.",
                   r"Dessiner la vue de dessus : une case par pile repérée.",
                   r"Écrire dans chaque case le nombre de cubes de sa pile.",
                   r"Additionner les nombres écrits : $2 + 1 + 1 + 3 + 2 = 9.$",
                   r"Contrôler en comptant étage par étage : $5 + 3 + 1 = 9.$"],
        "explication": r"""1. **Les piles** : on repère d'abord les $5$ piles, puis on dessine la vue de dessus, une case par pile (figure).
2. **Le plan des hauteurs** : dans chaque case, on écrit la hauteur de sa pile, puis on additionne : $2 + 1 + 1 + 3 + 2 = 9$.
3. **Contrôler** : $5$ cubes à l'étage du bas, $3$ au deuxième étage, $1$ au troisième : $5 + 3 + 1 = 9$.

::: resultat
On repère les piles, on dessine la vue de dessus, on écrit les hauteurs, on additionne, puis on contrôle par étages : $9$ cubes.
:::

::: attention Erreur fréquente
Écrire les hauteurs avant d'avoir repéré toutes les piles : une pile cachée à l'arrière serait oubliée.
:::""",
        "figure_corrige": "n3_corrige",
    },
    {
        "id": "n4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "La vue de face",
        "partie": _P[5],
        "enonce": r"Le dessin placé à droite de cet assemblage est sa vue de face.",
        "figure": "n4_enonce",
        "reponse": False,
        "explication": r"""1. **Ce que montre la vue de face** : pour chaque colonne, de gauche à droite, la pile la plus haute, qu'elle soit devant ou derrière (figure).
2. **Colonne par colonne** : à gauche, la pile de derrière a $3$ cubes ; au milieu, la plus haute a $2$ cubes ; à droite, celle de derrière a $2$ cubes : la vue de face a $3$, $2$ et $2$ carrés de haut.
3. **Comparer** : le dessin a $1$, $2$ et $1$ carrés de haut : il ne montre que la rangée de devant.

::: resultat
Faux : la vue de face a des colonnes de $3$, $2$ et $2$ carrés ; le dessin ne montre que la rangée de devant.
:::

::: attention Erreur fréquente
Dessiner seulement les cubes de la rangée de devant : les piles plus hautes de l'arrière dépassent et se voient de face.
:::""",
        "figure_corrige": "n4_corrige",
    },
    {
        "id": "n5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Retrouver un assemblage",
        "partie": _P[5],
        "enonce": r"Voici trois vues d'un assemblage de piles de cubes posées sur la table, sans cube suspendu. Combien de cubes contient-il ?",
        "figure": "n5_enonce",
        "nature": "nombre",
        "reponses": ["6"],
        "acceptees": ["6"],
        "refusees": ["5", "4"],
        "placeholder": "nombre de cubes",
        "explication": r"""1. **La vue de dessus** : trois places sont occupées : devant à gauche, derrière à gauche et derrière à droite (figure).
2. **Croiser les vues** : de droite, la rangée de devant n'a qu'un cube de haut, donc la pile de devant a $1$ cube ; de face, la colonne de gauche a $3$ cubes de haut : c'est la pile de derrière à gauche ; la colonne de droite n'a qu'une pile, de $2$ cubes.
3. **Additionner et contrôler** : $1 + 3 + 2 = 6$ ; de droite, la rangée de derrière a bien $3$ cubes de haut.

::: resultat
L'assemblage contient $6$ cubes.
:::

::: attention Erreur fréquente
Additionner les colonnes de la vue de face, $3 + 2 = 5$ : la petite pile de devant, cachée par la grande, est oubliée.
:::""",
        "figure_corrige": "n5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Solides, sommets et patrons du cube",
        "intro": "Reconnaître les solides usuels, compter les sommets d'un polyèdre et imaginer le pliage d'un patron de cube.",
        "duree": 7,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("m1", "m2", "m3", "m4", "m5")],
    },
    {
        "titre": "Patron d'un pavé, assemblages et vues",
        "intro": "Trouver les faces d'un pavé, compter les cubes d'un assemblage avec le plan des hauteurs et lire ses vues.",
        "duree": 7,
        "parties": _P[3:6],
        "questions": [_Q[i] for i in ("n1", "n2", "n3", "n4", "n5")],
    },
]}
