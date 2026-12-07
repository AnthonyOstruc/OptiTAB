# -*- coding: utf-8 -*-
r"""Quiz du chapitre « L'intensité du courant électrique » (PC 4e, notion 543).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (symboles normalisés du cours, sens conventionnel de + vers − à l'extérieur du générateur,
ampèremètre en série avec entrée par A et sortie par COM, DEL dans le sens passant sauf pile retournée).
Parties = les sept sections de contenu du cours ; la section VIII « Les erreurs à éviter » récapitule les pièges des
parties I à VII : chacun est repris dans les erreurs fréquentes des corrections, elle n'est donc pas une partie à part
du bilan. Quiz _P[0:2] (schéma, sens), _P[2:4] (montage, mesure), _P[4:7] (unicité, nœuds, court-circuit).
Données différentes du cours (lampe de poche, guirlande, 0,25 A, 80 mA, 0,18 + 0,12 = 0,30 A, 0,1 + 0,2 + 0,3 A,
disjoncteur) et des exercices (voiture et fusible de 15 A, vélo, multiprise, 0,32 A, 0,45 A, 3,2 A…) : règle en
plastique, ventilateur à DEL témoin, maquette de maison, 0,065 A, multimètre 0,46 A, 0,14 A en série, 0,74 - 0,26 A,
maquette de train (0,27 A, 90 mA, 0,16 A), cabane de jardin (0,9 A, 340 mA, chargeur 0,75 A, pompe 1,1 A, fusible 2 A).
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_543", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 543,
    "titre": "L’intensité du courant électrique",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : schématiser, sens du courant
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le symbole mystère",
        "partie": _P[0],
        "enonce": r"Dans un schéma électrique, quel dipôle ce symbole normalisé représente-t-il ?",
        "figure": "a1_enonce",
        "choix": [
            r"Une lampe.",
            r"Un ampèremètre.",
            r"Une résistance.",
            r"Un fusible.",
        ],
        "bonne": 0,
        "explication": r"""1. **Ce qu’on voit** : un cercle traversé par une croix, relié à deux fils (figure).
2. **Les symboles voisins** : l’ampèremètre est un cercle qui porte la lettre A ; la résistance et le fusible sont des rectangles.
3. **La conclusion** : le cercle barré d’une croix est le symbole de la lampe.

::: resultat
Une lampe.
:::

::: attention Erreur fréquente
Confondre la lampe et l’ampèremètre parce que les deux symboles sont des cercles : celui de l’ampèremètre contient la lettre A, celui de la lampe une croix.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "La règle en plastique",
        "partie": _P[0],
        "enonce": r"Dans un circuit qui allume une lampe, on remplace un fil de connexion par une règle en plastique. La lampe reste allumée.",
        "reponse": False,
        "explication": r"""1. **Le rôle des fils** : les fils de connexion sont en cuivre, un métal conducteur : ils laissent passer le courant (figure).
2. **Le plastique** : c’est un isolant, il ne laisse pas passer le courant.
3. **La conclusion** : la boucle n’est plus faite de conducteurs, le courant ne circule plus et la lampe s’éteint : l’affirmation est fausse.

::: resultat
Faux.
:::

::: attention Erreur fréquente
Penser qu’il suffit que la boucle soit fermée par n’importe quel objet : elle doit être formée de conducteurs d’un bout à l’autre.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Lire les symboles",
        "partie": _P[0],
        "enonce": r"Associer chaque symbole numéroté de la figure au dipôle qu’il représente.",
        "figure": "a3_enonce",
        "gauche": [
            r"Symbole 1 : un triangle contre un trait, avec deux petites flèches",
            r"Symbole 2 : un trait long et fin à côté d’un trait court et épais",
            r"Symbole 3 : un cercle avec une lettre",
            r"Symbole 4 : un trait incliné qui ne touche pas le second point",
        ],
        "droite": [
            r"Diode électroluminescente",
            r"Pile",
            r"Moteur",
            r"Interrupteur ouvert",
        ],
        "explication": r"""1. **Le triangle et les traits parallèles** : le triangle contre un trait, avec deux flèches de lumière, est la diode électroluminescente ; le trait long et fin à côté d’un trait court et épais est la pile (figure).
2. **Le cercle** : il contient la lettre M : c’est le moteur.
3. **Le trait incliné** : il laisse un espace avant le second point, le circuit est coupé : c’est un interrupteur ouvert.

::: resultat
1 → diode électroluminescente ; 2 → pile ; 3 → moteur ; 4 → interrupteur ouvert.
:::

::: attention Erreur fréquente
Confondre l’interrupteur ouvert et l’interrupteur fermé : fermé, le trait relie les deux points ; ouvert, il est relevé et ne touche pas le second.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Le trajet du courant",
        "partie": _P[1],
        "enonce": r"Dans le circuit de la figure, le courant sort de la pile. Remettre dans l’ordre ce qu’il traverse, jusqu’à son retour dans la pile.",
        "figure": "a4_enonce",
        "etapes": [
            r"Le moteur",
            r"La lampe",
            r"L’interrupteur",
            r"La borne $-$ de la pile",
        ],
        "explication": r"""1. **La borne $+$** : sur le symbole de la pile, le trait long et fin est la borne $+$ ; ici, il est en bas (figure).
2. **Le sens conventionnel** : le courant sort par la borne $+$ et suit la boucle : le fil du bas et le moteur, puis la lampe, puis l’interrupteur.
3. **Le retour** : il rentre dans la pile par la borne $-$, en haut.

::: resultat
Le moteur, la lampe, l’interrupteur, puis la borne $-$ de la pile.
:::

::: attention Erreur fréquente
Partir du haut de la pile par habitude : il faut d’abord repérer la borne $+$ sur le symbole, le trait long et fin.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le ventilateur à témoin lumineux",
        "partie": _P[1],
        "enonce": r"Un petit ventilateur (moteur) et une diode électroluminescente témoin sont branchés en série avec une pile (figure) : la diode brille et le ventilateur tourne. On retourne la pile. Cocher toutes les affirmations justes.",
        "figure": "a5_enonce",
        "choix": [
            r"La diode se retrouve dans son sens bloquant.",
            r"Le ventilateur tourne dans l’autre sens.",
            r"Le ventilateur s’arrête.",
            r"Le courant circule toujours, mais dans l’autre sens.",
            r"Si l’on retourne aussi la diode, le ventilateur tourne dans le sens inverse du départ.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **La diode** : la pile retournée voudrait faire circuler le courant dans l’autre sens ; il arriverait sur la diode dans son sens bloquant (figure).
2. **Le circuit en série** : la diode bloque le courant dans toute la boucle ; aucun courant ne circule, la diode s’éteint et le ventilateur s’arrête.
3. **La diode retournée à son tour** : elle redevient passante ; le courant circule dans le sens inverse du départ, et le moteur tourne à l’envers.

::: resultat
Vraies : la diode est dans son sens bloquant ; le ventilateur s’arrête ; en retournant aussi la diode, il tourne à l’envers.
:::

::: attention Erreur fréquente
Appliquer « pile retournée, moteur à l’envers » sans regarder la diode : en série, une diode dans son sens bloquant arrête le courant dans tout le circuit.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : série ou dérivation, mesure de l'intensité
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La maquette de maison",
        "partie": _P[2],
        "enonce": r"Dans la maquette d’une maison, une lampe et un ventilateur (moteur) sont branchés sur une pile comme sur la figure. La lampe grille. Que fait le ventilateur ?",
        "figure": "b1_enonce",
        "choix": [
            r"Il continue de tourner.",
            r"Il s’arrête.",
            r"Il tourne dans l’autre sens.",
            r"Il s’arrête, puis repart quand la lampe a refroidi.",
        ],
        "bonne": 0,
        "explication": r"""1. **Le montage** : le circuit a deux nœuds et deux boucles : la lampe et le ventilateur sont en dérivation (figure).
2. **La lampe grillée** : sa branche est ouverte, mais la boucle formée par la pile et le ventilateur reste fermée.
3. **La conclusion** : le ventilateur continue de tourner.

::: resultat
Il continue de tourner.
:::

::: attention Erreur fréquente
Raisonner comme pour un circuit en série, où tout s’arrête : en dérivation, seule la branche de la lampe grillée est coupée.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "L’interrupteur d’une branche",
        "partie": _P[2],
        "enonce": r"Dans le circuit de la figure, les deux lampes brillent. On ouvre l’interrupteur $K$. La lampe $L_2$ reste allumée.",
        "figure": "b2_enonce",
        "reponse": True,
        "explication": r"""1. **La place de $K$** : il se trouve dans la branche de $L_1$, après le nœud (figure).
2. **$K$ ouvert** : la boucle de $L_1$ est coupée et $L_1$ s’éteint ; la boucle de $L_2$ passe par d’autres fils et reste fermée.
3. **La conclusion** : $L_2$ reste allumée : l’affirmation est vraie.

::: resultat
Vrai.
:::

::: attention Erreur fréquente
Croire qu’un interrupteur coupe toujours tout le circuit : il ne commande que la branche où il se trouve, sauf s’il est dans la branche principale.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La petite lampe à diodes",
        "partie": _P[3],
        "enonce": r"Un ampèremètre indique $0{,}065$ A dans une petite lampe à diodes. Quelle est cette intensité en milliampères ?",
        "nature": "nombre",
        "reponses": ["65"],
        "placeholder": "intensité en mA",
        "acceptees": ["65"],
        "refusees": ["0,000065", "6,5", "650", "0,065"],
        "explication": r"""1. **La relation** : $1$ A $= 1~000$ mA ; pour passer des ampères aux milliampères, on multiplie par $1~000$ (figure).
2. **Le calcul** : $0{,}065 \times 1~000 = 65$.
3. **Le contrôle** : $0{,}065$ A est moins d’un dixième d’ampère, et $65$ mA moins de $100$ mA : c’est cohérent.

::: resultat
$65$ mA
:::

::: attention Erreur fréquente
Ne décaler la virgule que de deux rangs ($6{,}5$ mA) : multiplier par $1~000$, c’est la décaler de trois rangs vers la droite.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Mesurer une intensité",
        "partie": _P[3],
        "enonce": r"Remettre dans l’ordre les étapes de la mesure de l’intensité du courant qui traverse une lampe.",
        "etapes": [
            r"Ouvrir le circuit à l’endroit où l’on veut mesurer.",
            r"Brancher l’ampèremètre en série : le courant entre par la borne A et sort par la borne COM.",
            r"Choisir le plus grand calibre, puis fermer l’interrupteur.",
            r"Passer au plus petit calibre supérieur à la valeur lue.",
        ],
        "explication": r"""1. **Le branchement** : on ouvre le circuit, puis on y insère l’ampèremètre en série, le courant entrant par la borne A et sortant par la borne COM (figure).
2. **La première mesure** : on commence par le plus grand calibre, pour ne pas abîmer l’appareil, puis on ferme le circuit.
3. **La précision** : on passe ensuite au plus petit calibre supérieur à la valeur lue.

::: resultat
Ouvrir, brancher en série, plus grand calibre, puis le plus petit calibre qui convient.
:::

::: attention Erreur fréquente
Choisir tout de suite le plus petit calibre : si l’intensité le dépasse, la mesure est impossible et l’appareil peut être endommagé.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "L’écran du multimètre",
        "partie": _P[3],
        "enonce": r"Un multimètre, branché en ampèremètre sur le calibre $2$ A, affiche $0{,}46$ (figure). Ses autres calibres sont $200$ mA et $10$ A. Cocher toutes les affirmations justes.",
        "figure": "b5_enonce",
        "choix": [
            r"L’intensité mesurée vaut $460$ mA.",
            r"On peut passer au calibre $200$ mA pour une mesure plus précise.",
            r"Sur le calibre $10$ A, la mesure serait moins précise.",
            r"Si l’on inverse les fils branchés sur les bornes A et COM, l’écran affiche $-0{,}46$.",
            r"Branché aux bornes de la lampe, en dérivation, il mesurerait la même intensité.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **La lecture** : sur le calibre $2$ A, l’affichage est en ampères : $I = 0{,}46$ A $= 460$ mA (figure).
2. **Les calibres** : $460$ mA dépasse $200$ mA, ce calibre est impossible ; $2$ A est le plus petit qui convient, $10$ A serait moins précis.
3. **Le branchement** : bornes A et COM inversées, l’écran affiche $-0{,}46$ ; en dérivation, l’ampèremètre provoquerait un court-circuit : on ne le branche jamais ainsi.

::: resultat
Vraies : $460$ mA ; moins précis sur $10$ A ; $-0{,}46$ si les bornes sont inversées.
:::

::: attention Erreur fréquente
Croire qu’un plus petit calibre est toujours plus précis : il doit rester supérieur à la valeur mesurée.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : unicité, loi des nœuds, court-circuit
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Deux ampèremètres en série",
        "partie": _P[4],
        "enonce": r"Dans ce circuit en série, l’ampèremètre $A_1$ indique $0{,}14$ A. Qu’indique l’ampèremètre $A_2$ ?",
        "figure": "c1_enonce",
        "choix": [
            r"$0{,}14$ A",
            r"$0{,}07$ A",
            r"$0{,}28$ A",
            r"$0$ A",
        ],
        "bonne": 0,
        "explication": r"""1. **Le montage** : une seule boucle, sans nœud : le circuit est en série (figure).
2. **La loi d’unicité** : dans un circuit en série, l’intensité est la même en tout point, quel que soit l’ordre des dipôles.
3. **La conclusion** : $A_2$ indique, lui aussi, $0{,}14$ A.

::: resultat
$0{,}14$ A
:::

::: attention Erreur fréquente
Penser que le courant « s’use » dans la lampe et le moteur : les récepteurs convertissent de l’énergie, mais l’intensité reste la même partout.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La branche du moteur",
        "partie": _P[5],
        "enonce": r"Dans le circuit de la figure, $I = 0{,}74$ A dans la branche principale et $I_1 = 0{,}26$ A dans la branche de la lampe. Calculer $I_2$, l’intensité dans la branche du moteur, en ampères.",
        "figure": "c2_enonce",
        "nature": "nombre",
        "reponses": ["0,48"],
        "placeholder": "intensité en A",
        "acceptees": ["0,48", "0.48"],
        "refusees": ["1", "0,26", "0,74", "48"],
        "explication": r"""1. **La loi des nœuds** : $I = I_1 + I_2$ (figure).
2. **Le calcul** : $I_2 = I - I_1 = 0{,}74 - 0{,}26 = 0{,}48$ A.
3. **Le contrôle** : $0{,}26 + 0{,}48 = 0{,}74$ A, l’intensité de la branche principale.

::: resultat
$I_2 = 0{,}48$ A
:::

::: attention Erreur fréquente
Additionner $I$ et $I_1$ ($1$ A) : c’est l’intensité de la branche principale qui est la somme des intensités des branches dérivées, pas l’inverse.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La maquette de train",
        "partie": _P[5],
        "enonce": r"Sur une maquette de train, trois appareils sont branchés en dérivation sur le même générateur (figure) : la locomotive (moteur, $I_1 = 0{,}27$ A), le feu du passage à niveau (lampe, $I_2 = 90$ mA) et l’éclairage de la gare (lampe, $I_3 = 0{,}16$ A). Quelle est l’intensité $I$ dans la branche principale, en ampères ?",
        "figure": "c3_enonce",
        "nature": "nombre",
        "reponses": ["0,52"],
        "placeholder": "intensité en A",
        "acceptees": ["0,52", "0.52"],
        "refusees": ["90,43", "0,43", "520", "1,33"],
        "explication": r"""1. **Une seule unité** : $I_2 = 90$ mA $= 0{,}09$ A (figure).
2. **La loi des nœuds avec trois branches** : $I = I_1 + I_2 + I_3$.
3. **Le calcul** : $I = 0{,}27 + 0{,}09 + 0{,}16 = 0{,}52$ A.

::: resultat
$I = 0{,}52$ A
:::

::: attention Erreur fréquente
Additionner les $90$ mA avec des ampères ($90{,}43$) : il faut convertir toutes les intensités dans la même unité avant d’additionner.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Un fil sur le moteur",
        "partie": _P[6],
        "enonce": r"Dans ce circuit en série, un fil de connexion relie les deux bornes du moteur (figure). Le moteur s’arrête, et la lampe s’éteint elle aussi.",
        "figure": "c4_enonce",
        "reponse": False,
        "explication": r"""1. **Le moteur court-circuité** : le fil relie ses deux bornes ; le courant passe par le fil et plus par le moteur, qui s’arrête (figure).
2. **La boucle** : la pile, la lampe et le fil forment toujours une boucle fermée de conducteurs.
3. **La conclusion** : la lampe reste allumée ; elle brille même davantage. L’affirmation est fausse.

::: resultat
Faux.
:::

::: attention Erreur fréquente
Raisonner comme si le moteur avait été retiré : retiré, il ouvrirait le circuit ; court-circuité, il est contourné par le fil et le courant continue de circuler.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Un fil sur la pile",
        "partie": _P[6],
        "enonce": r"Pendant un montage, un fil de connexion relie par erreur les deux bornes d’une pile qui alimente une lampe (figure). Cocher toutes les affirmations justes.",
        "figure": "c5_enonce",
        "choix": [
            r"Le courant ne circule plus du tout.",
            r"La lampe s’éteint.",
            r"L’intensité du courant dans le fil devient très grande.",
            r"Un fusible placé dans la branche de la lampe protégerait la pile.",
            r"La pile et le fil chauffent : il y a un risque d’incendie.",
        ],
        "bonnes": [1, 2, 4],
        "explication": r"""1. **Le court-circuit du générateur** : le fil relie les bornes de la pile ; le courant passe par ce fil sans traverser la lampe, qui s’éteint (figure).
2. **Le danger** : rien ne limite le courant dans le fil : l’intensité devient très grande, la pile et le fil chauffent, ce qui peut provoquer un incendie.
3. **La protection** : un fusible doit être placé juste à la sortie de la pile, avant le fil ; dans la branche de la lampe, il ne serait pas traversé par le courant du fil.

::: resultat
Vraies : la lampe s’éteint ; l’intensité devient très grande ; la pile et le fil chauffent.
:::

::: attention Erreur fréquente
Croire qu’il ne passe plus de courant parce que la lampe s’éteint : au contraire, un courant très intense traverse le fil.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Schématiser un circuit et le sens du courant",
        "intro": "Symboles normalisés, conducteurs et isolants, sens conventionnel du courant, diode.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Série, dérivation et mesure de l’intensité",
        "intro": "Boucles et nœuds, ampère et milliampère, ampèremètre en série, calibres.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Lois des intensités et court-circuit",
        "intro": "Loi d’unicité en série, loi des nœuds, court-circuit et fusible.",
        "duree": 8,
        "parties": _P[4:7],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
