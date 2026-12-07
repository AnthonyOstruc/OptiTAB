# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Penser et programmer par blocs » (5e, notion 280).

Format : format_v1/QUIZ.md ; en 5e, 2 quiz de 5 questions qui couvrent ensemble tout le cours, puis l'épreuve de
synthèse (exercice.py) — consigne du 2026-12-05.
Figures : figures/figures.py (vrais blocs Scratch ; chaque script y est décrit une fois et exécuté par verif_quiz.py).
Parties = sections I à VI du cours (cours_275.txt) ; quiz _P[0:3] (scripts, variables, déplacements) et _P[3:6]
(boucle, « si … alors », événements).
Données différentes du cours (résultat ← (nombre + 5) ∗ 2 ; blocs emboîtés n ∗ 2 + 1 ; lettre L ; carré de côté 60 ;
score > 50 ; flèches ± 10), des exercices (4x + 6 ; carré 50 ; rectangle 80 × 40 ; 4n + 3 ; triangle 120 ; hexagone
50 ; tarif du cinéma ; pilotage au clavier ; escalier ; tirelire ; clôture du potager) et de la fiche.
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_280", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 280,
    "titre": "Penser et programmer par blocs",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : scripts, variables, déplacements
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le bloc chapeau",
        "partie": _P[0],
        "enonce": r"Voici un script du lutin (figure). Quand ce script s'exécute-t-il ?",
        "figure": "a1_enonce",
        "choix": [r"À chaque appui sur la flèche haut du clavier", r"Quand on clique sur le drapeau vert",
                  r"Une seule fois, à l'ouverture du projet", r"Quand le lutin dit « Je monte ! »"],
        "bonne": 0,
        "explication": r"""1. **Le chapeau** : un script commence par un événement ; ici, c'est « quand la touche flèche haut est pressée » (figure).
2. **Le déclenchement** : chaque appui sur la flèche haut lance le script ; « dire Je monte ! » puis « ajouter 30 à y » s'exécutent alors, de haut en bas.
3. **Le drapeau** : ce script n'a pas le chapeau du drapeau vert, un clic sur le drapeau ne le lance donc pas ; on obtient : à chaque appui sur la flèche haut.

::: resultat
Le script s'exécute à chaque appui sur la flèche haut du clavier.
:::

::: attention Erreur fréquente
Croire que tous les scripts démarrent avec le drapeau vert : chaque script attend l'événement écrit dans son chapeau.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "« mettre » remplace la valeur",
        "partie": _P[1],
        "enonce": r"On clique sur le drapeau vert pour exécuter le script de la figure. Kylian affirme : « Le lutin dit $9$. »",
        "figure": "a2_enonce",
        "reponse": False,
        "explication": r"""1. **Les deux premiers blocs** : « mettre étoiles à 4 » donne $4$, puis « ajouter 3 à étoiles » donne $4 + 3 = 7$ (figure).
2. **« mettre étoiles à 2 »** remplace la valeur $7$ par $2$ : ce bloc n'ajoute pas $2$.
3. **La sortie** : « dire étoiles » affiche la valeur actuelle de la variable ; on obtient $2$ : Kylian se trompe.

::: resultat
Faux : le lutin dit $2$.
:::

::: attention Erreur fréquente
Additionner tous les nombres du script ($4 + 3 + 2 = 9$) : « mettre » remplace la valeur, seul « ajouter » l'augmente.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Des blocs emboîtés",
        "partie": _P[1],
        "enonce": r"On clique sur le drapeau et on répond $9$ (figure). Quel nombre le lutin dit-il ?",
        "figure": "a3_enonce",
        "nature": "nombre",
        "reponses": ["35"],
        "acceptees": ["35"],
        "refusees": ["43", "7", "45", "-1"],
        "placeholder": "nombre dit",
        "explication": r"""1. **L'entrée** : « mettre n à réponse » range $9$ dans la variable n (figure).
2. **Le bloc intérieur d'abord** : « n − 2 » vaut $9 - 2 = 7$ ; puis le bloc extérieur : $7 \times 5 = 35$.
3. **La sortie** : « dire r » affiche la valeur de r ; on obtient $35$.

::: resultat
Le lutin dit $35$.
:::

::: attention Erreur fréquente
Commencer par $2 \times 5$ et calculer $9 - 10 = -1$ : le bloc le plus à l'intérieur, « n − 2 », est calculé en premier ; il joue le rôle des parenthèses.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Les positions du lutin",
        "partie": _P[2],
        "enonce": r"On clique sur le drapeau (figure). Ranger les positions du lutin dans l'ordre où il les occupe, du départ à l'arrivée.",
        "figure": "a4_enonce",
        "etapes": [r"$(0\ ;\ 0).$", r"$(0\ ;\ 50).$", r"$(70\ ;\ 50).$", r"$(70\ ;\ 0).$", r"$(40\ ;\ 0).$"],
        "explication": r"""1. **Le départ** : « aller à x : 0 y : 0 » puis « s'orienter à 0 » : le lutin est en $(0\ ;\ 0)$, tourné vers le haut ; « avancer de 50 pas » l'amène en $(0\ ;\ 50)$ (figure).
2. **Les quarts de tour ↻** : orientation $90$ (droite) et $70$ pas : $(70\ ;\ 50)$ ; orientation $180$ (bas) et $50$ pas : $(70\ ;\ 0)$.
3. **Le dernier quart de tour** : orientation $-90$ (gauche) et $30$ pas : $70 - 30 = 40$ ; on obtient l'arrivée en $(40\ ;\ 0)$.

::: resultat
Ordre : $(0\ ;\ 0)$, $(0\ ;\ 50)$, $(70\ ;\ 50)$, $(70\ ;\ 0)$, puis $(40\ ;\ 0)$.
:::

::: attention Erreur fréquente
Faire partir le lutin vers la droite : « s'orienter à 0 » le tourne vers le haut, donc le premier déplacement change l'ordonnée.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "associer",
        "niveau": "Approfondissement",
        "theme": "Orientation et déplacement",
        "partie": _P[2],
        "enonce": r"Le lutin est en $(20\ ;\ 10)$, orienté à $90$ (figure). Chaque suite de blocs est exécutée à partir de cette position : associer chacune à son point d'arrivée.",
        "figure": "a5_enonce",
        "gauche": [r"« s'orienter à 0 » puis « avancer de 30 pas »", r"« s'orienter à 180 » puis « avancer de 30 pas »",
                   r"« s'orienter à −90 » puis « avancer de 30 pas »", r"« avancer de 30 pas » seulement"],
        "droite": [r"$(20\ ;\ 40)$", r"$(20\ ;\ {-20})$", r"$(-10\ ;\ 10)$", r"$(50\ ;\ 10)$"],
        "explication": r"""1. **Les orientations** : $0$ vers le haut, $180$ vers le bas, $-90$ vers la gauche ; sans nouveau bloc, le lutin garde l'orientation $90$, vers la droite (figure).
2. **Vers le haut ou vers le bas** : seule l'ordonnée change : $10 + 30 = 40$ et $10 - 30 = -20$.
3. **Vers la gauche ou vers la droite** : seule l'abscisse change : $20 - 30 = -10$ et $20 + 30 = 50$ ; on obtient les quatre points d'arrivée.

::: resultat
Orientation $0$ : $(20\ ;\ 40)$ ; orientation $180$ : $(20\ ;\ {-20})$ ; orientation $-90$ : $(-10\ ;\ 10)$ ; orientation $90$ gardée : $(50\ ;\ 10)$.
:::

::: attention Erreur fréquente
Confondre $180$ et $-90$ : l'orientation $180$ est le bas, l'orientation $-90$ est la gauche.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : boucle, condition, événements
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Les blocs d'une boucle",
        "partie": _P[3],
        "enonce": r"On clique sur le drapeau (figure). Combien de fois le bloc « avancer de 40 pas » est-il exécuté ?",
        "figure": "b1_enonce",
        "choix": [r"$5$", r"$1$", r"$10$", r"$6$"],
        "bonne": 0,
        "explication": r"""1. **La boucle** : « répéter 5 fois » exécute $5$ fois de suite tout ce qu'elle contient (figure).
2. **Le contenu** : à chaque tour, « avancer de 40 pas » puis « tourner ↻ de 72 degrés » : un seul « avancer » par tour.
3. **Après la boucle** : « dire Fini ! » n'est exécuté qu'une fois ; on obtient $5$ exécutions de « avancer ».

::: resultat
Le bloc « avancer de 40 pas » est exécuté $5$ fois.
:::

::: attention Erreur fréquente
Compter $10$ en multipliant les $2$ blocs de la boucle par $5$ : la question porte seulement sur le bloc « avancer ».
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Un octogone régulier",
        "partie": _P[3],
        "enonce": r"On clique sur le drapeau (figure). Lou affirme : « Ce script trace un octogone régulier : $8$ côtés de même longueur, et le lutin revient à son point de départ. »",
        "figure": "b2_enonce",
        "reponse": True,
        "explication": r"""1. **Les côtés** : la boucle fait $8$ tours ; à chaque tour, le lutin avance de $30$ pas : $8$ côtés de $30$ pas (figure).
2. **Les rotations** : $8 \times 45^\circ = 360^\circ$, un tour complet : le lutin revient à son point de départ.
3. **La propriété** : pour un polygone régulier à $8$ côtés, on tourne de $360 \div 8 = 45$ degrés ; on obtient un octogone régulier : Lou a raison.

::: resultat
Vrai : le script trace un octogone régulier de côté $30$ pas.
:::

::: attention Erreur fréquente
Penser qu'il faut tourner de l'angle de l'octogone ($135^\circ$) : le lutin tourne de l'angle qui prolonge sa direction, $360 \div 8 = 45^\circ$.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La valeur frontière",
        "partie": _P[4],
        "enonce": r"On clique sur le drapeau et on répond $80$ (figure). Quel nombre le lutin dit-il ?",
        "figure": "b3_enonce",
        "nature": "nombre",
        "reponses": ["80"],
        "acceptees": ["80"],
        "refusees": ["100", "20", "0"],
        "placeholder": "nombre dit",
        "explication": r"""1. **La condition** : avec la réponse $80$, « réponse > 80 » devient $80 > 80$, qui est fausse (figure).
2. **Le « si »** : le bloc intérieur n'est pas exécuté : bonus garde la valeur $0$.
3. **La sortie** : « réponse + bonus » vaut $80 + 0 = 80$ ; on obtient $80$.

::: resultat
Le lutin dit $80$.
:::

::: attention Erreur fréquente
Répondre $100$ en ajoutant le bonus : $80$ n'est pas strictement supérieur à $80$, la condition est fausse.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Des touches qui déplacent le lutin",
        "partie": _P[5],
        "enonce": r"On clique sur le drapeau, puis on appuie dans l'ordre sur : flèche droite, flèche droite, flèche haut, flèche droite (figure). Où se trouve le lutin à la fin ?",
        "figure": "b4_enonce",
        "choix": [r"$(30\ ;\ 10)$", r"$(10\ ;\ 10)$", r"$(10\ ;\ 30)$", r"$(50\ ;\ 0)$"],
        "bonne": 0,
        "explication": r"""1. **Le drapeau** : le script 1 place le lutin en $(-30\ ;\ 0)$ (figure).
2. **Chaque touche lance son script** : la flèche droite ajoute $20$ à $x$ ; la flèche haut ajoute $10$ à $y$.
3. **Le bilan** : $3$ appuis sur la flèche droite, $x = -30 + 3 \times 20 = 30$ ; $1$ appui sur la flèche haut, $y = 10$ ; on obtient $(30\ ;\ 10)$.

::: resultat
Le lutin finit en $(30\ ;\ 10)$.
:::

::: attention Erreur fréquente
Échanger les rôles de $x$ et de $y$ : « ajouter à x » déplace le lutin horizontalement, « ajouter à y » verticalement.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le compteur de vies",
        "partie": _P[5],
        "enonce": r"Dans un jeu, le lutin a les deux scripts de la figure. On clique sur le drapeau, puis on appuie trois fois sur la touche espace. Cocher toutes les affirmations justes.",
        "figure": "b5_enonce",
        "choix": [
            r"Après le premier appui sur espace, la variable vies vaut $2$.",
            r"Le lutin dit « Perdu ! » au troisième appui sur espace.",
            r"Le lutin dit « Perdu ! » dès le clic sur le drapeau.",
            r"Le lutin dit « Perdu ! » au deuxième appui sur espace.",
            r"Un nouveau clic sur le drapeau remet la variable vies à $3$.",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **Le drapeau** : le script 1 met vies à $3$ ; le script 2 attend la touche espace (figure).
2. **Chaque appui** : « ajouter −1 à vies » donne $3 - 1 = 2$, puis $1$, puis $0$ ; le test « vies < 1 » est faux pour $2$ et pour $1$, vrai pour $0$.
3. **Le drapeau à nouveau** : il relance le script 1, qui remet vies à $3$ ; on obtient trois affirmations justes.

::: resultat
Vraies : après le premier appui, vies vaut $2$ ; le lutin dit « Perdu ! » au troisième appui ; un nouveau clic sur le drapeau remet vies à $3$.
:::

::: attention Erreur fréquente
Croire que « Perdu ! » apparaît au deuxième appui : vies vaut alors $1$, et $1 < 1$ est faux.
:::""",
        "figure_corrige": "b5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Scripts, variables et déplacements du lutin",
        "intro": "Reconnaître l'événement qui lance un script, suivre les variables, calculer avec des blocs emboîtés, placer le lutin selon son orientation.",
        "duree": 6,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Boucles, conditions et événements",
        "intro": "Compter les tours d'une boucle, tracer un polygone régulier, tester une valeur frontière, suivre les scripts lancés par les touches.",
        "duree": 6,
        "parties": _P[3:6],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    EXERCICE,
]}
