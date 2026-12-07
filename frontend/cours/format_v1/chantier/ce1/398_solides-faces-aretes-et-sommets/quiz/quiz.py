# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Solides : faces, arêtes et sommets » (CE1, notion 398).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12). Format album du CE1 : énoncés courts, une image par question.
Figures : figures/figures.py (pavé droit et pyramide en perspective cavalière, faces vues calculées, arêtes cachées
en tirets ; cylindre, cône et boule, génératrices du cône tangentes à la base ; objets du quotidien ; squelette de
cube ; au corrigé, les faces, arêtes, sommets et déplacements en vert).
Vérifications : verif_quiz.py (faces, arêtes et sommets recomptés sur les sommets en 3D, relation d'Euler, arêtes
cachées retrouvées par le calcul des faces vues ; erreurs des élèves : faces cachées oubliées, tirets non comptés,
sommet caché oublié, cylindre pris pour une boule, cône à deux bases).
Parties = sections 1 à 5 du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:5].
Aucun choix de qcm ni d'associer n'est nommé A, B, C ou D (le site met déjà ces lettres sur les boutons).
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Les solides à faces plates",
    "Les solides ronds",
    "Faces, arêtes, sommets",
    "Compter sans rien oublier",
    "Ce qu’on ne voit pas",
]

_CHAPITRE = {
    "notion": 398,
    "titre": "Solides : faces, arêtes et sommets",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : solides à faces plates, solides ronds
    {
        "id": "q1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Que des faces plates",
        "partie": _P[0],
        "enonce": r"Quel solide n'a que des faces plates ?",
        "figure": "q1_enonce",
        "choix": [r"le solide $E$", r"le solide $F$", r"le solide $G$", r"le solide $H$"],
        "bonne": 1,
        "explication": r"""1. **Les parties rondes** : $E$ (cylindre), $G$ (cône) et $H$ (boule) ont une surface ronde (figure).
2. **Les faces plates** : $F$ est un pavé droit ; ses $6$ faces sont des rectangles plats.
3. **Conclure** : seul $F$ n'a que des faces plates.

::: resultat
Le solide $F$, le pavé droit.
:::

::: attention Erreur fréquente
Choisir le cylindre parce qu'il a deux bases plates : le tour du cylindre est rond.
:::""",
        "figure_corrige": "q1_corrige",
    },
    {
        "id": "q2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "La pyramide",
        "partie": _P[0],
        "enonce": r"La pyramide n'a que des faces plates, même si elle a une pointe.",
        "figure": "q2_enonce",
        "reponse": True,
        "explication": r"""1. **Ses faces** : $4$ triangles et $1$ base carrée, toutes plates (figure).
2. **La pointe** : c'est un sommet, là où des arêtes se rejoignent ; ce n'est pas une partie ronde.
3. **Conclure** : la pyramide est un solide à faces plates, comme le cube.

::: resultat
Vrai : toutes ses faces sont plates.
:::

::: attention Erreur fréquente
Croire qu'une pointe rend le solide rond : le cône a une pointe et un tour rond, la pyramide n'a que des faces plates.
:::""",
        "figure_corrige": "q2_corrige",
    },
    {
        "id": "q3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Les objets et les solides",
        "partie": _P[1],
        "enonce": r"Associer chaque objet au solide qu'il rappelle.",
        "figure": "q3_enonce",
        "gauche": [r"une orange", r"une pile", r"un chapeau pointu", r"une brique de jus"],
        "droite": [r"une boule", r"un cylindre", r"un cône", r"un pavé droit"],
        "explication": r"""1. **Tout rond** : l'orange roule dans tous les sens, c'est une boule (figure).
2. **Avec des disques** : la pile a deux bases en disque, c'est un cylindre ; le chapeau a une base en disque et une pointe, c'est un cône.
3. **Que des faces plates** : la brique de jus a $6$ faces rectangulaires, c'est un pavé droit.

::: resultat
Orange : boule ; pile : cylindre ; chapeau pointu : cône ; brique de jus : pavé droit.
:::

::: attention Erreur fréquente
Confondre le cylindre et le cône : le cylindre a deux disques, le cône un seul disque et une pointe.
:::""",
        "figure_corrige": "q3_corrige",
    },
    {
        "id": "q4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Rouler",
        "partie": _P[1],
        "enonce": r"Le cylindre roule dans tous les sens, comme la boule.",
        "figure": "q4_enonce",
        "reponse": False,
        "explication": r"""1. **La boule** : toute ronde, elle roule dans tous les sens (figure).
2. **Le cylindre couché** : il roule tout droit, en avant ou en arrière.
3. **Debout** : posé sur une base plate, il ne roule pas du tout.

::: resultat
Faux : le cylindre roule seulement tout droit.
:::

::: attention Erreur fréquente
Croire que tout solide rond roule comme une boule : le cylindre et le cône ont aussi une base plate.
:::""",
        "figure_corrige": "q4_corrige",
    },
    {
        "id": "q5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le cône",
        "partie": _P[1],
        "enonce": r"Cocher les phrases justes sur ce cône.",
        "figure": "q5_enonce",
        "choix": [r"Il a une base plate en forme de disque.", r"Il a une pointe.", r"Couché, il peut rouler.",
                  r"Il n'a que des faces plates.", r"Il a deux bases en forme de disque."],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **La base** : un disque plat, sur lequel le cône tient debout (figure).
2. **La pointe et le tour** : en haut, une pointe ; le tour est rond, donc couché, le cône roule en tournant autour de sa pointe.
3. **Les autres** : deux disques, c'est le cylindre ; et le tour rond n'est pas une face plate.

::: resultat
Justes : Il a une base plate en forme de disque ; Il a une pointe ; Couché, il peut rouler.
:::

::: attention Erreur fréquente
Cocher « deux bases » : c'est le cylindre qui a deux disques, le cône n'en a qu'un.
:::""",
        "figure_corrige": "q5_corrige",
    },
    # ================================================================ quiz 2 : faces, arêtes, sommets ; compter ; ce qu'on ne voit pas
    {
        "id": "r1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Une arête",
        "partie": _P[2],
        "enonce": r"La flèche montre une arête du pavé droit : un bord où deux faces se touchent.",
        "figure": "r1_enonce",
        "reponse": True,
        "explication": r"""1. **Où pointe la flèche** : sur un bord du pavé, entre deux coins (figure).
2. **Les deux faces** : la face de devant et la face du dessous, cachée, se touchent le long de ce bord.
3. **Conclure** : c'est bien une arête.

::: resultat
Vrai : la flèche montre une arête.
:::

::: attention Erreur fréquente
Confondre arête et sommet : le sommet est un coin, l'arête est le bord entre deux coins.
:::""",
        "figure_corrige": "r1_corrige",
    },
    {
        "id": "r2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Poser sur une face",
        "partie": _P[2],
        "enonce": r"On pose une boîte en forme de pavé droit sur la table. Sur combien de faces différentes peut-on la poser ?",
        "figure": "r2_enonce",
        "choix": [r"$6$", r"$3$", r"$4$", r"$12$"],
        "bonne": 0,
        "explication": r"""1. **Poser** : un solide peut reposer sur chacune de ses faces plates (figure).
2. **Compter** : $3$ faces vues et $3$ faces cachées, soit $6$ faces.
3. **Conclure** : la boîte peut reposer sur chacune de ses $6$ faces.

::: resultat
Sur $6$ faces.
:::

::: attention Erreur fréquente
Répondre $3$ : on oublie les faces cachées, derrière, à gauche et dessous.
:::""",
        "figure_corrige": "r2_corrige",
    },
    {
        "id": "r3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Compter les sommets",
        "partie": _P[3],
        "enonce": r"Ranger les étapes pour compter les sommets de ce pavé droit sans en oublier.",
        "figure": "r3_enonce",
        "etapes": [r"Choisir un premier sommet et le marquer d'une croix.",
                   r"Passer à un sommet voisin, le marquer, et continuer ainsi.",
                   r"S'arrêter quand tous les sommets, même cachés, ont une croix.",
                   r"Compter les croix : le pavé droit a $8$ sommets."],
        "explication": r"""1. **Marquer** : chaque sommet compté reçoit une croix, pour ne pas le compter deux fois (figure).
2. **Ne rien oublier** : le sommet caché, au bout des tirets, reçoit aussi sa croix.
3. **Compter les croix** : $4$ devant et $4$ derrière, $8$ sommets.

::: resultat
Marquer un premier sommet, continuer de voisin en voisin, s'arrêter quand tout est marqué, compter les croix.
:::

::: attention Erreur fréquente
Oublier le sommet caché : on trouve $7$ sommets au lieu de $8$.
:::""",
        "figure_corrige": "r3_corrige",
    },
    {
        "id": "r4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Les arêtes cachées",
        "partie": _P[4],
        "enonce": r"Sur ce dessin de pavé droit, les traits en tirets ne sont pas des arêtes : on ne les compte pas.",
        "figure": "r4_enonce",
        "reponse": False,
        "explication": r"""1. **Les tirets** : ce sont les arêtes cachées, derrière le pavé (figure).
2. **Elles existent** : sur une vraie boîte, en la tournant, on les voit.
3. **Compter** : $9$ arêtes en traits pleins et $3$ en tirets, $9 + 3 = 12$ arêtes.

::: resultat
Faux : les tirets sont des arêtes cachées, on les compte.
:::

::: attention Erreur fréquente
Compter seulement les traits pleins : on trouve $9$ arêtes au lieu de $12$.
:::""",
        "figure_corrige": "r4_corrige",
    },
    {
        "id": "r5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Le squelette d'un cube",
        "partie": _P[3],
        "enonce": r"Pour le squelette d'un cube, il faut une tige par arête. On a déjà mis en place les $4$ tiges du carré du bas. Combien de tiges manque-t-il ?",
        "figure": "r5_enonce",
        "nature": "nombre",
        "reponses": ["8"],
        "acceptees": ["8"],
        "refusees": ["12", "4", "16"],
        "unite": "tiges",
        "placeholder": "nombre",
        "explication": r"""1. **Toutes les tiges** : un cube a $12$ arêtes, il faut donc $12$ tiges (figure).
2. **Déjà posées** : les $4$ tiges du carré du bas.
3. **Il manque** : $12 - 4 = 8$ tiges, $4$ debout et $4$ pour le carré du haut.

::: resultat
Il manque $8$ tiges.
:::

::: attention Erreur fréquente
Répondre $4$ : on oublie le carré du haut ou les tiges debout.
:::""",
        "figure_corrige": "r5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Solides plats et solides ronds",
        "intro": "Cube, pavé droit et pyramide n'ont que des faces plates ; boule, cylindre et cône ont une partie ronde.",
        "duree": 6,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("q1", "q2", "q3", "q4", "q5")],
    },
    {
        "titre": "Faces, arêtes et sommets",
        "intro": "Une face pour poser, une arête entre deux faces, un sommet au coin ; compter sans oublier ce qui est caché.",
        "duree": 6,
        "parties": _P[2:5],
        "questions": [_Q[i] for i in ("r1", "r2", "r3", "r4", "r5")],
    },
]}
