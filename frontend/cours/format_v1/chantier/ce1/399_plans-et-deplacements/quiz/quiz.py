# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Plans et déplacements » (CE1, notion 399).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12). Format album du CE1 : énoncés courts, une image par question.
Figures : figures/figures.py (plans vus de dessus avec légende ou noms, repères près / loin ; formes vues de dessus ;
pion et son regard sur un quadrillage ; au corrigé, les distances, les quarts de tour et les trajets en vert).
Vérifications : verif_quiz.py (pièces voisines recalculées sur les murs communs, distances près / loin recalculées
sur le plan, trajets simulés case par case avec le regard du pion, ordre des instructions unique, erreurs des élèves :
droite du plan au lieu de la droite du pion, tourner pris pour avancer, repère oublié, dernier pas oublié).
Parties = sections 1 à 4 du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:4].
Aucun choix de qcm ni d'associer n'est nommé A, B, C ou D (le site met déjà ces lettres sur les boutons).
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Le plan",
    "Près ou loin",
    "Le pion et son regard",
    "Suivre et coder un trajet",
]

_CHAPITRE = {
    "notion": 399,
    "titre": "Plans et déplacements",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : le plan, près ou loin
    {
        "id": "s1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Lire la légende",
        "partie": _P[0],
        "enonce": r"Sur ce plan, quelle pièce est entre la cuisine et la chambre ?",
        "figure": "s1_enonce",
        "choix": [r"la salle de bain", r"le salon", r"l'entrée", r"le garage"],
        "bonne": 0,
        "explication": r"""1. **La légende** : chaque couleur correspond à une pièce (figure).
2. **Les voisines** : la cuisine touche le salon et la salle de bain ; la chambre touche seulement la salle de bain.
3. **Conclure** : la salle de bain est entre la cuisine et la chambre.

::: resultat
La salle de bain.
:::

::: attention Erreur fréquente
Confondre deux couleurs : je vérifie chaque pièce dans la légende avant de répondre.
:::""",
        "figure_corrige": "s1_corrige",
    },
    {
        "id": "s2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Vu de dessus",
        "partie": _P[0],
        "enonce": r"Sur un plan, cette table ronde, vue de dessus, est dessinée par un disque.",
        "figure": "s2_enonce",
        "reponse": True,
        "explication": r"""1. **Le dessin** : la table est vue de côté ; on voit le plateau et le pied (figure).
2. **Vue de dessus** : on voit seulement le plateau rond ; le pied est caché dessous.
3. **Conclure** : sur un plan, la table ronde est un disque.

::: resultat
Vrai : vue de dessus, la table ronde est un disque.
:::

::: attention Erreur fréquente
Dessiner la table vue de côté sur un plan : un plan montre toujours les lieux vus de dessus.
:::""",
        "figure_corrige": "s2_corrige",
    },
    {
        "id": "s3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Des objets vus de dessus",
        "partie": _P[0],
        "enonce": r"Associer chaque objet à son dessin vu de dessus.",
        "figure": "s3_enonce",
        "gauche": [r"une assiette", r"un dé", r"une règle", r"une part de pizza"],
        "droite": [r"le dessin $E$", r"le dessin $F$", r"le dessin $G$", r"le dessin $H$"],
        "explication": r"""1. **Rond** : l'assiette vue de dessus est un disque, c'est le dessin $E$ (figure).
2. **Carré ou long** : le dé montre une face carrée, $F$ ; la règle est un rectangle long et fin, $G$.
3. **La pointe** : la part de pizza est un morceau de disque qui finit en pointe, $H$.

::: resultat
Assiette : $E$ ; dé : $F$ ; règle : $G$ ; part de pizza : $H$.
:::

::: attention Erreur fréquente
Penser à l'objet vu de côté : de côté, l'assiette serait un trait, pas un disque.
:::""",
        "figure_corrige": "s3_corrige",
    },
    {
        "id": "s4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Changer de repère",
        "partie": _P[1],
        "enonce": r"Sur ce plan, le frigo est près de la fenêtre, donc il est aussi près de la porte.",
        "figure": "s4_enonce",
        "reponse": False,
        "explication": r"""1. **Repère : la fenêtre** : le frigo est juste à côté, il est près (figure).
2. **Repère : la porte** : le frigo est à l'autre bout de la cuisine, il est loin.
3. **Conclure** : la réponse change avec le repère ; près de la fenêtre ne veut pas dire près de la porte.

::: resultat
Faux : le frigo est loin de la porte.
:::

::: attention Erreur fréquente
Dire « près » sans dire de quoi : il faut toujours nommer le repère.
:::""",
        "figure_corrige": "s4_corrige",
    },
    {
        "id": "s5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Près ou loin dans le parc",
        "partie": _P[1],
        "enonce": r"Sur ce plan du parc, cocher les phrases justes.",
        "figure": "s5_enonce",
        "choix": [r"Le banc est près de la fontaine.", r"Le toboggan est loin de l'entrée.", r"Le bac à sable est près de l'entrée.",
                  r"La fontaine est près de l'entrée.", r"Le toboggan est près du banc."],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Un repère à la fois** : pour chaque phrase, je regarde l'objet et son repère (figure).
2. **Près** : le banc est juste sous la fontaine ; le bac à sable est juste à côté de l'entrée.
3. **Loin** : le toboggan est à l'autre bout du parc, loin de l'entrée et loin du banc ; la fontaine est loin de l'entrée.

::: resultat
Justes : Le banc est près de la fontaine ; Le toboggan est loin de l'entrée ; Le bac à sable est près de l'entrée.
:::

::: attention Erreur fréquente
Garder le même repère pour toutes les phrases : chaque phrase a son propre repère.
:::""",
        "figure_corrige": "s5_corrige",
    },
    # ================================================================ quiz 2 : le pion et son regard, les trajets
    {
        "id": "t1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Tourner sur place",
        "partie": _P[2],
        "enonce": r"Le pion regarde vers la gauche. « Tourne à droite » le fait aller sur la case de droite.",
        "figure": "t1_enonce",
        "reponse": False,
        "explication": r"""1. **Tourner** : un quart de tour sur place ; le pion reste sur sa case (figure).
2. **Le regard** : il regardait vers la gauche ; après un quart de tour à droite, il regarde vers le haut.
3. **Changer de case** : seule l'instruction « avance de… » fait changer de case.

::: resultat
Faux : le pion reste sur sa case et regarde vers le haut.
:::

::: attention Erreur fréquente
Croire que « tourne à droite » fait aller à droite : tourner ne fait jamais changer de case.
:::""",
        "figure_corrige": "t1_corrige",
    },
    {
        "id": "t2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La gauche du pion",
        "partie": _P[2],
        "enonce": r"Le pion regarde vers le bas. Il tourne à gauche. Vers où regarde-t-il maintenant, sur le plan ?",
        "figure": "t2_enonce",
        "choix": [r"vers la droite du plan", r"vers la gauche du plan", r"vers le haut du plan", r"toujours vers le bas"],
        "bonne": 0,
        "explication": r"""1. **Se mettre à sa place** : le pion regarde vers le bas du plan (figure).
2. **Sa gauche** : quand il regarde vers le bas, sa gauche est à droite sur le plan.
3. **Le quart de tour** : il tourne vers sa gauche, il regarde donc vers la droite du plan.

::: resultat
Vers la droite du plan.
:::

::: attention Erreur fréquente
Prendre la gauche du plan au lieu de la gauche du pion.
:::""",
        "figure_corrige": "t2_corrige",
    },
    {
        "id": "t3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Écrire un programme",
        "partie": _P[3],
        "enonce": r"Ranger les instructions du programme qui mène le pion de $D$ à l'étoile.",
        "figure": "t3_enonce",
        "etapes": [r"Partir de la case $D$, en regardant vers le haut.",
                   r"Avancer de $3$ cases.",
                   r"Tourner à droite.",
                   r"Avancer de $2$ cases jusqu'à l'étoile."],
        "explication": r"""1. **Le départ** : on écrit d'abord la case $D$ et le regard, vers le haut (figure).
2. **Monter** : l'étoile est $3$ cases plus haut et $2$ cases à droite ; on avance de $3$ en regardant vers le haut.
3. **Tourner puis avancer** : un quart de tour à droite pour regarder vers la droite, puis on avance de $2$.

::: resultat
Départ en $D$, avancer de $3$, tourner à droite, avancer de $2$.
:::

::: attention Erreur fréquente
Tourner avant d'avancer de $3$ : le pion partirait vers la droite et manquerait l'étoile.
:::""",
        "figure_corrige": "t3_corrige",
    },
    {
        "id": "t4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Deux quarts de tour",
        "partie": _P[2],
        "enonce": r"Le pion regarde vers la droite. Après « tourne à gauche » puis encore « tourne à gauche », il regarde vers la gauche du plan.",
        "figure": "t4_enonce",
        "reponse": True,
        "explication": r"""1. **Premier quart de tour** : il regardait vers la droite ; il regarde maintenant vers le haut (figure).
2. **Deuxième quart de tour** : depuis le haut, un quart de tour à gauche le fait regarder vers la gauche.
3. **Conclure** : deux quarts de tour font un demi-tour, toujours sur la même case.

::: resultat
Vrai : il regarde vers la gauche du plan.
:::

::: attention Erreur fréquente
Compter un seul quart de tour : il regarderait vers le haut, pas vers la gauche.
:::""",
        "figure_corrige": "t4_corrige",
    },
    {
        "id": "t5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Suivre un trajet",
        "partie": _P[3],
        "enonce": r"Départ en $D$, regard vers le haut : avance de $4$, tourne à droite, avance de $2$, tourne à droite, avance de $1$. À combien de cases au-dessus de $D$ le pion arrive-t-il ?",
        "figure": "t5_enonce",
        "nature": "nombre",
        "reponses": ["3"],
        "acceptees": ["3"],
        "refusees": ["4", "5", "7"],
        "unite": "cases",
        "placeholder": "nombre",
        "explication": r"""1. **Monter** : le pion avance de $4$ cases vers le haut (figure).
2. **Tourner deux fois** : à droite, il regarde vers la droite et avance de $2$ ; encore à droite, il regarde vers le bas.
3. **Redescendre** : il avance de $1$ vers le bas : $4 - 1 = 3$ cases au-dessus de $D$.

::: resultat
Le pion arrive $3$ cases au-dessus de $D$, et $2$ cases à droite.
:::

::: attention Erreur fréquente
Répondre $4$ : on oublie que le dernier pas descend, car le pion regarde vers le bas.
:::""",
        "figure_corrige": "t5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Lire un plan, près ou loin",
        "intro": "Un plan montre les lieux vus de dessus ; près ou loin se dit toujours par rapport à un repère.",
        "duree": 6,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("s1", "s2", "s3", "s4", "s5")],
    },
    {
        "titre": "Le pion, son regard et ses trajets",
        "intro": "Avancer change de case, tourner change le regard ; je me mets à la place du pion.",
        "duree": 6,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("t1", "t2", "t3", "t4", "t5")],
    },
]}
