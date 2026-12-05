# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Circuits électriques : intensité et tension » (physique-chimie 3e, notion 528).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Parties = les six sections du cours ; quiz _P[0:2] (circuit, série et dérivation),
_P[2:4] (intensité, loi des nœuds), _P[4:6] (tension, dangers).
Données différentes du cours (0,30 / 0,18 / 0,12 A, 6,0 / 3,5 / 2,5 V, 0,25 A, 0,15 A, 12 V et 8,9 V, multiprise
de 16 A) et des exercices (maquette de train, 9,0 et 5,6 V, 4,5 V et 0,20 / 0,30 A, guirlandes de 24 V, multiprise,
fourgon, court-circuit, voilier, lampe frontale) : trois lampes en série, trois lampes en dérivation, circuit à
lampe principale ; intensités 0,07 A / 95 mA / 210 mA / 0,4 A, 0,52 / 0,21 / 0,17 A, nœud à 0,35 A, aquarium ;
7,5 / 3,9 / 2,2 V, port USB de 5 V, prise de terre, buanderie. Épreuve : le robot de Lina (exercice.py).
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_528", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 528,
    "titre": "Circuits électriques : intensité et tension",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : le circuit, série et dérivation
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le sens du courant",
        "partie": _P[0],
        "enonce": r"Par convention, dans quel sens circule le courant électrique à l’extérieur du générateur ?",
        "choix": [
            r"De la borne $+$ vers la borne $-$.",
            r"De la borne $-$ vers la borne $+$.",
            r"Dans les deux sens à la fois.",
            r"Cela dépend des récepteurs branchés.",
        ],
        "bonne": 0,
        "explication": r"""1. **La convention** : à l’extérieur du générateur, le courant va de la borne $+$ vers la borne $-$ (figure).
2. **Le repère sur la pile** : la borne $+$ est le trait long et fin du symbole, la borne $-$ le trait court et épais.
3. **Sur un schéma** : on représente le courant par une flèche posée sur un fil, qui part du côté de la borne $+$.

::: resultat
À l’extérieur du générateur, le courant circule de la borne $+$ vers la borne $-$.
:::

::: attention Erreur fréquente
Inverser les bornes de la pile : le trait long et fin est la borne $+$, pas la borne $-$.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Une lampe grillée en série",
        "partie": _P[1],
        "enonce": r"Affirmation : « Trois lampes sont branchées en série sur une pile. Si la deuxième grille, la première et la troisième restent allumées. »",
        "reponse": False,
        "explication": r"""1. **Le montage** : en série, les trois lampes sont dans une seule boucle (figure).
2. **La lampe grillée** : elle ne laisse plus passer le courant ; la boucle est ouverte en $L_2$.
3. **Conséquence** : le courant ne circule plus nulle part, $L_1$ et $L_3$ s’éteignent aussi ; l’affirmation est fausse.

::: resultat
Faux : en série, une lampe grillée ouvre l’unique boucle et toutes les lampes s’éteignent.
:::

::: attention Erreur fréquente
Raisonner comme en dérivation, où les autres branches continuent de fonctionner : en série, il n’y a qu’un seul chemin pour le courant.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Quatre symboles normalisés",
        "partie": _P[0],
        "enonce": r"Associer chaque symbole normalisé (figure) au dipôle qu’il représente.",
        "figure": "a3_enonce",
        "gauche": [r"Symbole 1", r"Symbole 2", r"Symbole 3", r"Symbole 4"],
        "droite": [r"une diode électroluminescente (DEL)", r"un interrupteur ouvert", r"une résistance", r"une lampe"],
        "explication": r"""1. **La DEL** : un triangle suivi d’un trait, avec deux petites flèches de lumière ; c’est le symbole 1 (figure).
2. **L’interrupteur et la résistance** : le symbole 2 a un trait levé qui ne touche pas l’autre borne, c’est un interrupteur ouvert ; le symbole 3, un simple rectangle, est une résistance.
3. **La lampe** : un cercle avec une croix, c’est le symbole 4 (le moteur est un cercle avec la lettre M).

::: resultat
Symbole 1 : DEL ; symbole 2 : interrupteur ouvert ; symbole 3 : résistance ; symbole 4 : lampe.
:::

::: attention Erreur fréquente
Confondre interrupteur ouvert et fermé : fermé, le trait relie les deux bornes ; ouvert, il est levé et le courant ne passe pas.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Compter les nœuds",
        "partie": _P[1],
        "enonce": r"Trois lampes sont branchées en dérivation sur une pile (figure). Combien ce circuit compte-t-il de nœuds ?",
        "figure": "a4_enonce",
        "nature": "nombre",
        "reponses": ["4"],
        "acceptees": ["4"],
        "refusees": ["2", "3", "8"],
        "placeholder": "nombre de nœuds",
        "explication": r"""1. **La définition** : un nœud est un point où se rejoignent au moins trois fils (figure).
2. **En haut** : les fils de $L_1$ et de $L_2$ se raccordent au fil principal en deux nœuds ; le fil de $L_3$ arrive dans un coin, qui ne relie que deux fils.
3. **En bas** : de même, deux nœuds, sous $L_1$ et sous $L_2$ ; au total $2 + 2 = 4$ nœuds.

::: resultat
Le circuit compte $4$ nœuds.
:::

::: attention Erreur fréquente
Compter aussi les coins ($8$ points en tout) : un coin ne relie que deux fils, ce n’est pas un nœud.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Une lampe dans la branche principale",
        "partie": _P[1],
        "enonce": r"Une pile alimente deux lampes $L_1$, $L_2$ et un moteur $M$ (figure). Cocher les affirmations justes.",
        "figure": "a5_enonce",
        "choix": [
            r"Si l’on dévisse $L_2$, le moteur s’arrête.",
            r"La lampe $L_1$ est dans la branche principale.",
            r"Si l’on relie les deux bornes de $L_2$ par un fil, le moteur continue de tourner.",
            r"Si l’on dévisse $L_1$, $L_2$ s’éteint et le moteur s’arrête.",
            r"Le circuit compte deux nœuds.",
        ],
        "bonnes": [1, 3, 4],
        "explication": r"""1. **Les nœuds** : deux points relient trois fils, au-dessus et au-dessous de $L_2$ ; la branche qui contient la pile et $L_1$ est la branche principale (figure).
2. **Dévisser une lampe** : $L_2$ dévissée n’ouvre que sa branche, le moteur tourne encore ; $L_1$ dévissée ouvre la branche principale, tout s’arrête.
3. **Le fil sur $L_2$** : $L_2$ et $M$ sont reliés aux mêmes nœuds ; ce fil relie donc aussi les bornes du moteur : les deux sont court-circuités, le moteur s’arrête.

::: resultat
Vraies : $L_1$ est dans la branche principale ; si l’on dévisse $L_1$, tout s’arrête ; le circuit compte deux nœuds.
:::

::: attention Erreur fréquente
Croire qu’un court-circuit ne touche que le dipôle visé : tous les dipôles branchés entre les mêmes nœuds sont court-circuités.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : intensité, loi des nœuds
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Brancher un ampèremètre",
        "partie": _P[2],
        "enonce": r"Comment faut-il brancher un ampèremètre pour mesurer l’intensité du courant qui traverse un moteur ?",
        "choix": [
            r"En série avec le moteur, après avoir ouvert le circuit.",
            r"En dérivation, aux deux bornes du moteur.",
            r"Directement aux deux bornes de la pile.",
            r"À la place du moteur, que l’on retire.",
        ],
        "bonne": 0,
        "explication": r"""1. **Le principe** : l’ampèremètre mesure le courant qui le traverse ; il se branche en série (figure).
2. **La méthode** : ouvrir le circuit à l’endroit de la mesure, puis insérer l’ampèremètre, borne COM du côté de la borne $-$ de la pile.
3. **Les dangers** : en dérivation, il court-circuiterait le moteur ; aux bornes de la pile, il provoquerait un court-circuit.

::: resultat
En série avec le moteur, après avoir ouvert le circuit.
:::

::: attention Erreur fréquente
Le brancher comme un voltmètre, en dérivation : l’ampèremètre se comporte presque comme un fil et court-circuite le moteur.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Comparer des intensités",
        "partie": _P[2],
        "enonce": r"Ranger ces intensités de la plus petite à la plus grande : $0{,}4$ A ; $95$ mA ; $0{,}07$ A ; $210$ mA.",
        "etapes": [r"0,07 A", r"95 mA", r"210 mA", r"0,4 A"],
        "explication": r"""1. **Une seule unité** : tout convertir en milliampères, avec $1$ A $= 1\,000$ mA (figure).
2. **Convertir** : $0{,}07$ A $= 70$ mA et $0{,}4$ A $= 400$ mA ; $95$ mA et $210$ mA restent tels quels.
3. **Ranger** : $70 < 95 < 210 < 400$.

::: resultat
$0{,}07$ A, $95$ mA, $210$ mA, $0{,}4$ A.
:::

::: attention Erreur fréquente
Comparer les nombres sans regarder l’unité : $0{,}4$ A semble petit, mais il vaut $400$ mA, la plus grande de ces intensités.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "L’intensité dans le moteur",
        "partie": _P[3],
        "enonce": r"Une pile alimente deux lampes $L_1$, $L_2$ et un moteur, branchés en dérivation (figure). Calculer l’intensité $I_3$ du courant qui traverse le moteur, en A.",
        "figure": "b3_enonce",
        "nature": "nombre",
        "reponses": ["0,14"],
        "acceptees": ["0,14"],
        "refusees": ["0,9", "0,31", "0,35"],
        "placeholder": "intensité en A",
        "explication": r"""1. **La loi des nœuds** : l’intensité dans la branche principale est la somme des intensités des branches : $I = I_1 + I_2 + I_3$ (figure).
2. **Isoler $I_3$** : $I_3 = I - I_1 - I_2$.
3. **Calculer** : $I_3 = 0{,}52 - 0{,}21 - 0{,}17 = 0{,}14$ A.

::: resultat
Le moteur est traversé par un courant de $0{,}14$ A.
:::

::: attention Erreur fréquente
Additionner toutes les valeurs ($0{,}52 + 0{,}21 + 0{,}17 = 0{,}9$) : $0{,}52$ A est déjà la somme des intensités des trois branches.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Vérifier la loi des nœuds",
        "partie": _P[3],
        "enonce": r"Au nœud N d’un circuit arrive un courant de $0{,}35$ A ; il en repart $0{,}2$ A vers une lampe et $150$ mA vers un moteur. Affirmation : « Ces mesures respectent la loi des nœuds. »",
        "reponse": True,
        "explication": r"""1. **La loi** : la somme des intensités qui arrivent à un nœud est égale à la somme des intensités qui en repartent (figure).
2. **Convertir** : $150$ mA $= 0{,}15$ A.
3. **Vérifier** : $0{,}2 + 0{,}15 = 0{,}35$ A, l’intensité qui arrive ; l’affirmation est vraie.

::: resultat
Vrai : $0{,}2 + 0{,}15 = 0{,}35$ A.
:::

::: attention Erreur fréquente
Additionner sans convertir ($0{,}2 + 150 = 150{,}2$) et conclure, à tort, que la loi n’est pas respectée.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "La multiprise de l’aquarium",
        "partie": _P[3],
        "enonce": r"Sur la multiprise d’un aquarium sont branchés, en dérivation, une pompe ($0{,}09$ A), un chauffage ($0{,}65$ A) et un éclairage à DEL ($40$ mA). Cocher les affirmations justes.",
        "choix": [
            r"Les trois appareils sont traversés par la même intensité.",
            r"L’intensité dans le câble de la multiprise vaut $0{,}78$ A.",
            r"En additionnant les trois valeurs affichées, on trouve l’intensité dans le câble : $40{,}74$ A.",
            r"Si l’on débranche le chauffage, l’intensité dans le câble passe à $0{,}13$ A.",
            r"L’intensité dans le câble est plus grande que celle de chacun des appareils.",
        ],
        "bonnes": [1, 3, 4],
        "explication": r"""1. **Convertir** : $40$ mA $= 0{,}04$ A (figure).
2. **La loi des nœuds** : $I = 0{,}09 + 0{,}65 + 0{,}04 = 0{,}78$ A, plus que chaque appareil ; sans le chauffage, $I = 0{,}09 + 0{,}04 = 0{,}13$ A.
3. **Pas d’unicité ici** : l’intensité n’est la même partout qu’en série ; en dérivation, chaque appareil a la sienne.

::: resultat
Vraies : l’intensité dans le câble vaut $0{,}78$ A ; sans le chauffage, elle passe à $0{,}13$ A ; elle est plus grande que celle de chacun des appareils.
:::

::: attention Erreur fréquente
Additionner des milliampères et des ampères ($0{,}09 + 0{,}65 + 40 = 40{,}74$) : il faut d’abord tout exprimer dans la même unité.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : tension, dangers
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La tension d’un fil",
        "partie": _P[4],
        "enonce": r"Dans un circuit qui fonctionne, quelle est la tension aux bornes d’un fil de connexion ?",
        "choix": [
            r"$0$ V.",
            r"La tension du générateur.",
            r"La moitié de la tension du générateur.",
            r"Elle dépend de la longueur du fil.",
        ],
        "bonne": 0,
        "explication": r"""1. **La mesure** : un voltmètre branché en dérivation aux deux extrémités d’un fil indique $0$ V (figure).
2. **La règle** : la tension aux bornes d’un fil de connexion, comme celle d’un interrupteur fermé, est nulle.
3. **Où est la tension** : la tension du générateur se retrouve aux bornes des récepteurs.

::: resultat
La tension aux bornes d’un fil de connexion est nulle : $0$ V.
:::

::: attention Erreur fréquente
Confondre tension et intensité : le fil est parcouru par un courant, mais la tension à ses bornes est nulle.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Trois récepteurs en série",
        "partie": _P[4],
        "enonce": r"Un générateur alimente, en série, un moteur et deux lampes $L_1$ et $L_2$ (figure). Calculer la tension $U_2$ aux bornes de $L_2$, en V.",
        "figure": "c2_enonce",
        "nature": "nombre",
        "reponses": ["1,4"],
        "acceptees": ["1,4"],
        "refusees": ["13,6", "3,6", "6,1"],
        "placeholder": "tension en V",
        "explication": r"""1. **L’additivité** : en série, la tension du générateur est la somme des tensions des récepteurs : $U_G = U_M + U_1 + U_2$ (figure).
2. **Isoler $U_2$** : $U_2 = U_G - U_M - U_1$.
3. **Calculer** : $U_2 = 7{,}5 - 3{,}9 - 2{,}2 = 1{,}4$ V.

::: resultat
La tension aux bornes de $L_2$ vaut $1{,}4$ V.
:::

::: attention Erreur fréquente
Oublier un récepteur ($7{,}5 - 3{,}9 = 3{,}6$ V) : en série, les tensions de tous les récepteurs s’additionnent.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Le port USB",
        "partie": _P[4],
        "enonce": r"Un port USB de $5$ V alimente une lampe et un petit ventilateur branchés en dérivation. Le ventilateur est parcouru par un courant plus intense que la lampe. Affirmation : « Le ventilateur a donc une tension plus grande à ses bornes que la lampe. »",
        "reponse": False,
        "explication": r"""1. **Le montage** : la lampe et le ventilateur sont branchés en dérivation sur le port USB (figure).
2. **La loi** : en dérivation, les dipôles ont la même tension à leurs bornes, ici $5$ V chacun.
3. **L’intensité** : elle peut changer d’une branche à l’autre sans changer la tension ; l’affirmation est fausse.

::: resultat
Faux : la lampe et le ventilateur ont tous deux $5$ V à leurs bornes.
:::

::: attention Erreur fréquente
Mélanger les lois : en dérivation, ce sont les intensités qui diffèrent et s’additionnent ; la tension est la même pour toutes les branches.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "La prise de terre",
        "partie": _P[5],
        "enonce": r"Quel est le rôle de la prise de terre dans une installation électrique ?",
        "choix": [
            r"Évacuer le courant vers le sol si la carcasse métallique d’un appareil est touchée par un fil.",
            r"Couper le courant quand l’intensité devient trop grande.",
            r"Fournir la tension de $230$ V aux prises.",
            r"Mesurer l’intensité du courant dans la maison.",
        ],
        "bonne": 0,
        "explication": r"""1. **La situation** : un fil abîmé touche la carcasse métallique d’un appareil, qui se retrouve sous tension (figure).
2. **La prise de terre** : reliée à la carcasse, elle évacue le courant vers le sol au lieu de le laisser traverser une personne.
3. **Les autres protections** : le fusible et le disjoncteur coupent si l’intensité est trop grande ; le disjoncteur différentiel coupe en cas de fuite vers la terre.

::: resultat
La prise de terre évacue le courant vers le sol quand la carcasse métallique d’un appareil est touchée par un fil.
:::

::: attention Erreur fréquente
La confondre avec le fusible ou le disjoncteur : la prise de terre ne coupe rien, elle offre au courant un chemin vers le sol.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le lave-linge de la buanderie",
        "partie": _P[5],
        "enonce": r"Dans une buanderie humide, un lave-linge à carcasse métallique est branché sur une prise de $230$ V. Cocher les affirmations justes.",
        "choix": [
            r"Pour nettoyer son filtre, il suffit d’arrêter la machine avec son bouton, sans la débrancher.",
            r"Dans ce lieu humide, une tension de $30$ V peut déjà être dangereuse.",
            r"Le fusible protège une personne qui toucherait un fil dénudé, car il fond dès qu’un courant traverse son corps.",
            r"Si une personne touche la carcasse mise sous tension par un fil abîmé, le disjoncteur différentiel coupe le courant.",
            r"Un câble dont la gaine est abîmée doit être remplacé.",
        ],
        "bonnes": [1, 3, 4],
        "explication": r"""1. **Le seuil de danger** : dans un lieu humide, une tension devient dangereuse dès $25$ V environ ; $30$ V dépasse ce seuil (figure).
2. **Les protections** : le disjoncteur différentiel coupe en cas de fuite vers la terre, par exemple à travers une personne ; le fusible ne fond que si l’intensité devient trop grande, et le courant qui traverse un corps, dangereux pour la personne, reste bien trop faible pour le faire fondre.
3. **Les bons gestes** : débrancher un appareil avant de le nettoyer ; remplacer tout câble dont la gaine est abîmée.

::: resultat
Vraies : $30$ V peut déjà être dangereux dans ce lieu humide ; le disjoncteur différentiel coupe le courant si une personne touche la carcasse sous tension ; un câble à la gaine abîmée doit être remplacé.
:::

::: attention Erreur fréquente
Compter sur le fusible pour protéger les personnes : il protège l’installation contre les intensités trop grandes ; c’est le disjoncteur différentiel qui protège les personnes.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Le circuit, en série et en dérivation",
        "intro": "Sens du courant, symboles normalisés, circuits en série et en dérivation, nœuds et branche principale.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "L’intensité et la loi des nœuds",
        "intro": "Brancher un ampèremètre, comparer des intensités en A et en mA, appliquer et vérifier la loi des nœuds.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "La tension et la sécurité électrique",
        "intro": "Tension d’un fil, additivité en série, égalité en dérivation, prise de terre, protections et bons gestes.",
        "duree": 8,
        "parties": _P[4:6],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
