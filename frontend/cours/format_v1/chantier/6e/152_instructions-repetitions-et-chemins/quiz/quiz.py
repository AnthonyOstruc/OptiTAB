# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Instructions, répétitions et chemins » (6e, notion 152).

Format : format_v1/QUIZ.md ; de la 6e au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours (consignes
des 03 et 04/12), puis l'épreuve de synthèse (exercice.py).
Figures : figures/figures.py (vrais blocs Scratch 3, tracés du lutin produits par l'exécution des scripts,
quadrillages du robot avec chemins calculés à partir des flèches).
Vérifications : verif_quiz.py (scripts exécutés par leur traduction Python, chemins du robot simulés case par case,
ordres testés dans tous les rangements, appariements uniques, choix justes et faux recalculés).
Parties = sections I à VI du cours (cours_*.txt) ; quiz _P[0:3] et _P[3:6].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_152", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 152,
    "titre": "Instructions, répétitions et chemins",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : séquences, chemins, variables
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "L'ordre des instructions",
        "partie": _P[0],
        "enonce": r"On part du nombre $8$. L'instruction A est « multiplier par $4$ », l'instruction B est « ajouter $6$ » (figure). On exécute B, puis A. Quel nombre obtient-on ?",
        "figure": "a1_enonce",
        "choix": [r"$56$", r"$38$", r"$18$", r"$32$"],
        "bonne": 0,
        "explication": r"""1. **Exécuter B** : on ajoute $6$ au nombre de départ : $8 + 6 = 14$ (figure).
2. **Exécuter A ensuite** : on multiplie ce résultat par $4$ : $14 \times 4 = 56$.
3. **Comparer avec l'autre ordre** : A puis B donne $8 \times 4 = 32$, puis $32 + 6 = 38$ : l'ordre change le résultat.

::: resultat
On obtient $56$.
:::

::: attention Erreur fréquente
Exécuter les instructions dans l'ordre où elles sont écrites (A, puis B) et trouver $38$ : une séquence s'exécute dans l'ordre demandé. Ajouter $4$ au lieu de multiplier donne $18$.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le bon ordre des flèches",
        "partie": _P[1],
        "enonce": r"Un robot avance case par case et ne peut pas passer sur une case grise (figure). Le programme $3\rightarrow\ 2\uparrow$ le conduit de D à A.",
        "figure": "a2_enonce",
        "reponse": False,
        "explication": r"""1. **Exécuter flèche par flèche** : depuis D, le robot avance d'une case vers la droite, puis d'une autre : cette case est grise, il est bloqué (figure).
2. **Mêmes flèches, autre ordre** : $2\uparrow\ 3\rightarrow$ monte d'abord de deux cases, puis va vers la droite sans toucher de case grise.
3. **Vérifier l'arrivée** : $2$ cases vers le haut et $3$ vers la droite depuis D : le robot est bien sur A.

::: resultat
Faux : le robot est bloqué par une case grise ; $2\uparrow\ 3\rightarrow$ convient.
:::

::: attention Erreur fréquente
Vérifier seulement l'arrivée ($3$ cases à droite, $2$ en haut) sans suivre le chemin case par case.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Une variable ne change pas toute seule",
        "partie": _P[2],
        "enonce": r"Voici un programme Scratch qui utilise deux variables, a et b (figure). Que dit le lutin à la fin ?",
        "figure": "a3_enonce",
        "nature": "nombre",
        "reponses": ["19"],
        "acceptees": ["19"],
        "refusees": ["29", "17", "14"],
        "placeholder": "nombre",
        "explication": r"""1. **Suivre les variables ligne par ligne** : a vaut $7$, puis b vaut $7 \times 2 = 14$ (figure).
2. **Quand a change** : « mettre a à $12$ » ne modifie que a ; b garde sa valeur, $14$.
3. **L'instruction suivante modifie b** : « ajouter $5$ à b » : $14 + 5 = 19$ ; le lutin dit $19$.

::: resultat
Le lutin dit $19$.
:::

::: attention Erreur fréquente
Recalculer b avec la nouvelle valeur de a ($12 \times 2 + 5 = 29$) : une variable ne change que si une instruction la modifie. Dire $17$ ($12 + 5$) confond a et b ; $14$ oublie l'ajout.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Entrée et sortie",
        "partie": _P[2],
        "enonce": r"Le lutin pose une question, puis calcule avec la réponse (figure). Associer chaque réponse donnée au nombre que dit le lutin.",
        "figure": "a4_enonce",
        "gauche": [r"On répond $3{,}5$", r"On répond $4$", r"On répond $9$", r"On répond $12$"],
        "droite": [r"Il dit $2{,}5$", r"Il dit $5$", r"Il dit $30$", r"Il dit $45$"],
        "explication": r"""1. **Lire le programme** : l'entrée est la réponse ; r prend la valeur réponse $- 3$, puis r est multipliée par $5$ ; la sortie est r (figure).
2. **Calculer pour chaque entrée** : $3{,}5 - 3 = 0{,}5$ et $0{,}5 \times 5 = 2{,}5$ ; $4 - 3 = 1$ et $1 \times 5 = 5$ ; $9 - 3 = 6$ et $6 \times 5 = 30$ ; $12 - 3 = 9$ et $9 \times 5 = 45$.
3. **Vérifier un cas** : avec $12$, r vaut $9$, puis $45$ : le lutin dit $45$.

::: resultat
$3{,}5$ donne $2{,}5$ ; $4$ donne $5$ ; $9$ donne $30$ ; $12$ donne $45$.
:::

::: attention Erreur fréquente
Multiplier d'abord par $5$, puis enlever $3$ ($4 \times 5 - 3 = 17$) : les instructions s'exécutent dans l'ordre du programme.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Plusieurs chemins possibles",
        "partie": _P[1],
        "enonce": r"Le robot doit aller de D à A sans passer sur une case grise (figure). Cocher les affirmations justes.",
        "figure": "a5_enonce",
        "choix": [r"$3\uparrow\ 6\rightarrow$ conduit le robot de D à A.",
                  r"$6\rightarrow\ 3\uparrow$ conduit le robot de D à A.",
                  r"$2\rightarrow\ 3\uparrow\ 4\rightarrow$ conduit le robot de D à A.",
                  r"$1\uparrow\ 6\rightarrow\ 2\uparrow$ conduit le robot de D à A.",
                  r"Un programme qui convient compte au moins $9$ flèches."],
        "bonnes": [2, 3, 4],
        "explication": r"""1. **Exécuter chaque programme à la main** : $3\uparrow\ 6\rightarrow$ bute sur une case grise pendant la montée ; $6\rightarrow\ 3\uparrow$ bute sur une case grise de la ligne du bas (figure).
2. **Les chemins qui conviennent** : $2\rightarrow\ 3\uparrow\ 4\rightarrow$ et $1\uparrow\ 6\rightarrow\ 2\uparrow$ évitent les cases grises et arrivent en A.
3. **Compter les flèches** : A est $6$ cases à droite et $3$ cases au-dessus de D : il faut au moins $6 + 3 = 9$ flèches ; ces deux programmes en ont $9$.

::: resultat
Justes : $2\rightarrow\ 3\uparrow\ 4\rightarrow$ et $1\uparrow\ 6\rightarrow\ 2\uparrow$ conduisent le robot en A ; un programme qui convient compte au moins $9$ flèches.
:::

::: attention Erreur fréquente
Croire qu'il n'y a qu'un seul bon programme : plusieurs chemins peuvent convenir, et on vérifie chacun à la main, flèche par flèche.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : lutin, répétitions, corrections
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Suivre le lutin",
        "partie": _P[3],
        "enonce": r"Le lutin exécute ce programme (figure). Où se trouve-t-il à la fin ?",
        "figure": "b1_enonce",
        "choix": [r"$(45 ; 5)$", r"$(45 ; -45)$", r"$(70 ; -20)$", r"$(35 ; 15)$"],
        "bonne": 0,
        "explication": r"""1. **Le départ** : le lutin va en $(10 ; -20)$ et regarde vers la droite, car il est orienté à $90$ (figure).
2. **Avancer, puis tourner** : $35$ pas vers la droite : $x = 10 + 35 = 45$ ; tourner de $90$ degrés vers la gauche le fait regarder vers le haut, sans le déplacer.
3. **Le déplacement suivant** : $25$ pas vers le haut : $y = -20 + 25 = 5$.

::: resultat
Le lutin finit en $(45 ; 5)$, tourné vers le haut.
:::

::: attention Erreur fréquente
Croire que « tourner » fait avancer, ou tourner du mauvais côté : vers la droite, le lutin descendrait en $(45 ; -45)$. Sans virage, il continuerait jusqu'en $(70 ; -20)$.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Un polygone avec une répétition",
        "partie": _P[4],
        "enonce": r"Le lutin exécute ce programme (figure). Il trace un pentagone : $5$ côtés de même longueur, soit $125$ pas de tracé en tout.",
        "figure": "b2_enonce",
        "reponse": True,
        "explication": r"""1. **Ce qui est répété** : « avancer de $25$ pas » puis « tourner de $72$ degrés », $5$ fois : $5$ côtés de $25$ pas (figure).
2. **Le tour complet** : $5 \times 72 = 360$ : après $5$ virages, le lutin a fait un tour complet et revient à son point de départ.
3. **La longueur** : $5 \times 25 = 125$ pas.

::: resultat
Vrai : un pentagone de côté $25$ pas, soit $125$ pas de tracé.
:::

::: attention Erreur fréquente
Compter les instructions écrites ($2$) au lieu des instructions exécutées : la répétition les fait $5$ fois chacune.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Une variable dans une répétition",
        "partie": _P[4],
        "enonce": r"Voici un programme Scratch (figure). Que dit le lutin à la fin ?",
        "figure": "b3_enonce",
        "nature": "nombre",
        "reponses": ["47"],
        "acceptees": ["47"],
        "refusees": ["36", "20", "44"],
        "placeholder": "nombre",
        "explication": r"""1. **Avant la répétition** : total vaut $11$ (figure).
2. **Les $4$ tours** : chaque tour ajoute $9$ : $20$, $29$, $38$, puis $47$.
3. **Après la répétition** : le lutin dit total, soit $11 + 4 \times 9 = 47$.

::: resultat
Le lutin dit $47$.
:::

::: attention Erreur fréquente
Oublier la valeur de départ ($4 \times 9 = 36$), ne faire qu'un seul tour ($11 + 9 = 20$) ou multiplier $11$ par $4$ ($44$).
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Remettre les blocs dans l'ordre",
        "partie": _P[3],
        "enonce": r"Le lutin part de $(-30 ; -10)$, orienté à $90$ (vers la droite), stylo en position d'écriture. Il doit tracer la ligne de la figure. Ranger les instructions dans l'ordre.",
        "figure": "b4_enonce",
        "etapes": [
            r"Avancer de $45$ pas.",
            r"Tourner de $90$ degrés vers la gauche.",
            r"Avancer de $20$ pas.",
            r"Tourner de $90$ degrés vers la droite.",
            r"Avancer de $15$ pas.",
        ],
        "explication": r"""1. **Lire le tracé** : $45$ pas vers la droite (de $x = -30$ à $x = 15$), puis $20$ pas vers le haut, puis $15$ pas vers la droite (figure).
2. **Un virage avant chaque changement de direction** : pour monter, le lutin tourne à gauche ; pour repartir vers la droite, il tourne à droite.
3. **Vérifier en exécutant** : $(-30 ; -10)$, puis $(15 ; -10)$, puis $(15 ; 10)$, puis $(30 ; 10)$ : c'est le tracé demandé.

::: resultat
Avancer de $45$ pas, tourner à gauche de $90$ degrés, avancer de $20$ pas, tourner à droite de $90$ degrés, avancer de $15$ pas.
:::

::: attention Erreur fréquente
Tourner du mauvais côté : en tournant d'abord à droite, le lutin descendrait au lieu de monter.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Un rectangle raté",
        "partie": _P[5],
        "enonce": r"Élio veut tracer un rectangle de $38$ pas sur $14$ pas avec ce programme (figure). Cocher les affirmations justes.",
        "figure": "b5_enonce",
        "choix": [r"Le lutin ne trace pas un rectangle.",
                  r"Il manque « tourner de $90$ degrés vers la gauche » à la fin de chaque tour.",
                  r"Il suffit de remplacer « répéter $2$ fois » par « répéter $4$ fois ».",
                  r"À la fin, le lutin est en $(24 ; 52)$.",
                  r"Pour corriger, on change plusieurs instructions à la fois, puis on teste."],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Exécuter et observer** : $38$ pas vers la droite, virage, $14$ pas vers le haut ; au tour suivant, le lutin continue vers le haut ($38$ pas), tourne, puis fait $14$ pas vers la gauche : il finit en $(24 ; 52)$ (figure).
2. **Trouver l'instruction qui manque** : après les $14$ pas, il faut un autre virage à gauche pour repartir dans la bonne direction.
3. **Changer une seule chose et tester** : avec ce virage ajouté, on obtient le rectangle ; « répéter $4$ fois » sans ce virage tracerait un carré de $52$ pas de côté.

::: resultat
Justes : le lutin ne trace pas un rectangle ; il manque un virage à gauche à la fin de chaque tour ; il finit en $(24 ; 52)$.
:::

::: attention Erreur fréquente
Changer le nombre de répétitions au hasard : on cherche d'abord l'instruction fautive, puis on ne change qu'une chose à la fois et on teste à nouveau.
:::""",
        "figure_corrige": "b5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Séquences, chemins et variables",
        "intro": "Exécuter des instructions dans l'ordre, programmer un chemin sur un quadrillage, suivre l'entrée, les variables et la sortie d'un programme.",
        "duree": 6,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Lutin, répétitions et corrections",
        "intro": "Suivre le lutin qui avance et tourne, exécuter une répétition à la main, tester un programme et le corriger.",
        "duree": 6,
        "parties": _P[3:6],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    EXERCICE,
]}
