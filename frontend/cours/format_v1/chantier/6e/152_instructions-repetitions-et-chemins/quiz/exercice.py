# -*- coding: utf-8 -*-
r"""Épreuve de synthèse du chapitre « Instructions, répétitions et chemins » (6e, notion 152).
De la 6e au CE1 : 2 quiz de cours puis cette épreuve (numéro 4). Le petit jeu du club de programmation : une
instruction précise pour le robot, un chemin vers une pièce, le calcul du score (entrée, sortie), le lutin qui tourne
puis avance, les lettres ramassées pendant une répétition, une répétition dans une répétition, un chemin à déboguer,
une instruction placée après une répétition.
Les huit questions couvrent les six parties du cours. Données différentes du cours, des exercices et de la fiche.
Tout est recalculé par verif_quiz.py.
"""
PARTIES = [
    "Instructions et séquences",
    "Programmer un chemin",
    "Entrée, calculs, sortie",
    "Le lutin et ses déplacements",
    "Répéter une séquence",
    "Tester et corriger",
]
_I, _II, _III, _IV, _V, _VI = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le jeu du club de programmation",
    "intro": "Une épreuve en 8 questions : instructions, chemins, variables, lutin, répétitions et corrections autour d'un petit jeu.",
    "duree": 15,
    "parties": PARTIES,
    "contexte": r"""Au club de programmation du collège, Inès et Bastien préparent un petit jeu. Sur un plateau quadrillé, un robot avance case par case avec les flèches $\rightarrow$, $\leftarrow$, $\uparrow$ et $\downarrow$ pour ramasser des pièces ; il ne peut jamais passer sur une case grise. Dans Scratch, un lutin calcule les points et se déplace sur la scène.""",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Une instruction précise",
            "partie": _I,
            "enonce": r"Inès écrit des consignes pour le robot, placé sur la case D (figure). Laquelle est une instruction précise ?",
            "figure": "x1_enonce",
            "choix": [r"Avance de $2$ cases vers la droite.", r"Va chercher toutes les pièces.", r"Évite les cases grises.",
                      r"Avance un peu vers le haut."],
            "bonne": 0,
            "explication": r"""1. **Ce qu'est une instruction** : un ordre précis, que le robot peut exécuter sans avoir à choisir (figure).
2. **Tester chaque consigne** : « avance de $2$ cases vers la droite » dit combien de cases et dans quel sens ; le robot arrive sur une pièce.
3. **Les autres consignes** : « va chercher toutes les pièces » et « évite les cases grises » ne disent pas comment faire ; « un peu » ne dit pas combien de cases.

::: resultat
« Avance de $2$ cases vers la droite » est une instruction précise.
:::

::: attention Erreur fréquente
Prendre un but (« va chercher toutes les pièces ») pour une instruction : un but se découpe en instructions précises.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Atteindre la pièce",
            "partie": _II,
            "enonce": r"Sur ce plateau, le robot part de D (figure). Le programme $4\rightarrow\ 2\uparrow$ le conduit sur la pièce P sans passer sur une case grise.",
            "figure": "x2_enonce",
            "reponse": True,
            "explication": r"""1. **Exécuter les $4$ flèches $\rightarrow$** : le robot longe la ligne du bas, où il n'y a aucune case grise (figure).
2. **Exécuter les $2$ flèches $\uparrow$** : il monte de deux cases dans la colonne de la pièce, sans case grise.
3. **Vérifier l'arrivée** : $4$ cases à droite et $2$ en haut depuis D : c'est la case de la pièce.

::: resultat
Vrai : le programme conduit le robot sur la pièce.
:::

::: attention Erreur fréquente
Lire « $4\rightarrow$ » comme une seule case : le nombre devant la flèche dit combien de fois on l'exécute.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Le score du jeu",
            "partie": _III,
            "enonce": r"Bastien programme le calcul du score (figure). Le joueur répond $9$. Que dit le lutin ?",
            "figure": "x3_enonce",
            "nature": "nombre",
            "reponses": ["46"],
            "acceptees": ["46"],
            "refusees": ["76", "36", "23"],
            "placeholder": "score",
            "explication": r"""1. **L'entrée** : la réponse est $9$ (figure).
2. **Les calculs dans l'ordre** : score prend la valeur $9 \times 4 = 36$, puis on lui ajoute $10$ : $36 + 10 = 46$.
3. **La sortie** : le lutin dit la valeur de score, $46$.

::: resultat
Le lutin dit $46$.
:::

::: attention Erreur fréquente
Ajouter $10$ avant de multiplier ($(9 + 10) \times 4 = 76$), oublier l'ajout ($36$) ou additionner tous les nombres ($9 + 4 + 10 = 23$).
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "associer",
            "niveau": "Entraînement",
            "theme": "Avancer après un virage",
            "partie": _IV,
            "enonce": r"Le lutin est en $(10 ; 20)$, orienté à $90$, c'est-à-dire vers la droite (figure). Associer chaque programme au point où il arrive.",
            "figure": "x4_enonce",
            "gauche": [r"Avancer de $35$ pas", r"Tourner à gauche de $90$ degrés, puis avancer de $35$ pas",
                       r"Tourner à droite de $90$ degrés, puis avancer de $35$ pas",
                       r"Tourner deux fois à gauche de $90$ degrés, puis avancer de $35$ pas"],
            "droite": [r"$(45 ; 20)$", r"$(10 ; 55)$", r"$(10 ; -15)$", r"$(-25 ; 20)$"],
            "explication": r"""1. **La direction d'abord** : sans virage, le lutin regarde vers la droite ; à gauche de $90$ degrés, vers le haut ; à droite de $90$ degrés, vers le bas ; deux fois à gauche, vers la gauche (figure).
2. **Puis le déplacement de $35$ pas** : vers la droite, $x = 10 + 35 = 45$ ; vers le haut, $y = 20 + 35 = 55$ ; vers le bas, $y = 20 - 35 = -15$ ; vers la gauche, $x = 10 - 35 = -25$.
3. **Vérifier** : un virage ne change pas la position du lutin, seulement sa direction ; seule l'instruction « avancer » le déplace.

::: resultat
Sans virage : $(45 ; 20)$ ; à gauche : $(10 ; 55)$ ; à droite : $(10 ; -15)$ ; deux fois à gauche : $(-25 ; 20)$.
:::

::: attention Erreur fréquente
Confondre gauche et droite : le lutin regarde vers la droite, donc tourner à gauche le fait regarder vers le haut.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Les lettres ramassées",
            "partie": _V,
            "enonce": r"Le robot part de D et exécute « répéter $3$ fois : $2\uparrow\ 1\rightarrow\ 1\downarrow\ 1\rightarrow$ » (figure). Ranger les lettres dans l'ordre où il passe dessus.",
            "figure": "x5_enonce",
            "etapes": [
                r"La lettre B.",
                r"La lettre M.",
                r"La lettre K.",
                r"La lettre V.",
            ],
            "explication": r"""1. **Le premier tour** : $2\uparrow$ passe sur B ; après $1\rightarrow$, la flèche $1\downarrow$ arrive sur M (figure).
2. **Le tour suivant** : il repart de la case atteinte ; $2\uparrow$ passe sur K, puis $1\rightarrow$ et $1\downarrow$ arrivent sur V.
3. **La fin du programme** : le troisième tour ne passe sur aucune lettre ; F et R ne sont jamais sur le chemin.

::: resultat
B, puis M, puis K, puis V.
:::

::: attention Erreur fréquente
Recommencer chaque tour depuis D : un tour repart de la case où le précédent s'est arrêté.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "vf",
            "niveau": "Approfondissement",
            "theme": "Une répétition dans une répétition",
            "partie": _V,
            "enonce": r"Voici le programme qui compte les pièces (figure). À la fin, le lutin dit $14$.",
            "figure": "x6_enonce",
            "reponse": False,
            "explication": r"""1. **La répétition intérieure** : à chaque tour de la grande répétition, « ajouter $2$ à pièces » est exécuté $3$ fois, soit $6$ de plus (figure).
2. **La répétition extérieure** : elle fait $4$ tours : $4 \times 3 = 12$ ajouts de $2$.
3. **Le résultat** : pièces part de $0$ : $12 \times 2 = 24$.

::: resultat
Faux : le lutin dit $24$, pas $14$.
:::

::: attention Erreur fréquente
Additionner les nombres de tours ($4 + 3 = 7$, d'où $7 \times 2 = 14$) au lieu de les multiplier : la répétition intérieure s'exécute en entier à chaque tour.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Déboguer le chemin du robot",
            "partie": _VI,
            "enonce": r"Bastien veut conduire le robot de D à A avec « répéter $2$ fois : $3\rightarrow\ 2\uparrow$ » (figure). Le robot est bloqué par une case grise. Cocher les affirmations justes.",
            "figure": "x7_enonce",
            "choix": [r"Le robot est bloqué pendant le deuxième tour de la répétition.",
                      r"Sans les cases grises, ce programme conduirait bien le robot de D à A.",
                      r"« répéter $2$ fois : $2\uparrow\ 3\rightarrow$ » conduit le robot de D à A sans toucher de case grise.",
                      r"Le robot est bloqué dès le premier tour.",
                      r"Pour corriger, il vaut mieux changer toutes les instructions en même temps."],
            "bonnes": [0, 1, 2],
            "explication": r"""1. **Exécuter et observer** : le premier tour, $3\rightarrow\ 2\uparrow$, se passe bien ; au deuxième tour, le robot repart vers la droite et tombe sur une case grise (figure).
2. **Comparer avec ce que l'on voulait** : sans case grise, $2 \times 3 = 6$ cases à droite et $2 \times 2 = 4$ vers le haut mènent bien en A : seul l'ordre des flèches pose problème.
3. **Changer une seule chose et tester** : on inverse l'ordre dans la répétition ; $2\uparrow\ 3\rightarrow$, répété $2$ fois, évite les cases grises et arrive en A.

::: resultat
Justes : le robot est bloqué au deuxième tour ; sans les cases grises, le programme mènerait en A ; « répéter $2$ fois : $2\uparrow\ 3\rightarrow$ » convient.
:::

::: attention Erreur fréquente
Tout réécrire d'un coup : on ne sait plus ce qui a corrigé l'erreur ; on change une seule chose, puis on teste à nouveau.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Une instruction après la répétition",
            "partie": _V,
            "enonce": r"En fin de partie, le lutin calcule les points avec ce programme (figure). Que dit-il ?",
            "figure": "x8_enonce",
            "nature": "nombre",
            "reponses": ["58"],
            "acceptees": ["58"],
            "refusees": ["29", "34", "48"],
            "placeholder": "points",
            "explication": r"""1. **Avant et pendant la répétition** : points part de $5$ ; les $4$ tours ajoutent $6$ chacun : $5 + 4 \times 6 = 29$ (figure).
2. **Après la répétition** : « mettre points à points $\times 2$ » est exécuté une seule fois : $29 \times 2 = 58$.
3. **La sortie** : le lutin dit la valeur de points, $58$.

::: resultat
Le lutin dit $58$.
:::

::: attention Erreur fréquente
Oublier l'instruction placée après la répétition ($29$), doubler seulement le départ ($5 \times 2 + 24 = 34$) ou oublier la valeur de départ ($24 \times 2 = 48$).
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
