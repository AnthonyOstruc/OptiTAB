# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Longueurs et périmètres » (CM1, notion 322).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (tableaux de repères et de conversions, barres comparées à la même échelle, règle
graduée décalée, carré, triangle et rectangle cotés à l'échelle, reports bout à bout, enclos avec sa porte).
Vérifications : verif_quiz.py (unités et préfixes recalculés, conversions recalculées, comparaisons dans la même
unité, lecture de règle, périmètres recalculés, côtés des figures mesurés à l'échelle, étapes enchaînées, données
absentes des sources).
Parties = sections I à V du cours (cours_*.txt) ; quiz _P[0:3] et _P[3:5].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Des unités et des repères",
    "Une même longueur, plusieurs écritures",
    "Mesurer avec une règle",
    "Le périmètre : la longueur du contour",
    "Comparer au compas et résoudre",
]

_CHAPITRE = {
    "notion": 322,
    "titre": "Longueurs et périmètres",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : unités, conversions, mesure
    {
        "id": "s1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Estimer une longueur",
        "partie": _P[0],
        "enonce": r"Quelle est la longueur la plus vraisemblable d'un lit ?",
        "choix": [r"$2$ m", r"$2$ cm", r"$20$ m", r"$2$ km"],
        "bonne": 0,
        "explication": r"""1. **Prendre un repère** : un lit est un peu plus long qu'un adulte allongé, comme une porte couchée (figure).
2. **Écarter les unités extrêmes** : $2$ cm, c'est la largeur d'un pouce ; $2$ km, environ une demi-heure de marche.
3. **Écarter $20$ m** : c'est à peu près la longueur de cinq voitures à la file, bien trop pour un lit.

::: resultat
Un lit mesure environ $2$ m.
:::

::: attention Erreur fréquente
Regarder seulement le nombre : $2$ cm, $2$ m et $2$ km ont le même nombre, mais l'unité change tout.
:::""",
        "figure_corrige": "s1_corrige",
    },
    {
        "id": "s2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le préfixe hecto",
        "partie": _P[0],
        "enonce": r"Un chemin de $4$ hm mesure $400$ m.",
        "reponse": True,
        "explication": r"""1. **Le préfixe** : hecto veut dire cent : $1$ hm vaut $100$ m (figure).
2. **Multiplier** : $4$ hm, c'est $4 \times 100 = 400$ m.
3. **Dans le tableau** : le $4$ dans la colonne hm, un $0$ en dam et un $0$ en m : on lit $400$ m.

::: resultat
Vrai : $4$ hm, c'est $400$ m.
:::

::: attention Erreur fréquente
Confondre hecto (cent) et kilo (mille) : $4$ km feraient $4\,000$ m.
:::""",
        "figure_corrige": "s2_corrige",
    },
    {
        "id": "s3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Changer d'unité",
        "partie": _P[1],
        "enonce": r"Associer chaque longueur à la même longueur écrite dans une autre unité.",
        "gauche": [r"$3{,}07$ m", r"$307$ mm", r"$0{,}37$ km", r"$37$ dm"],
        "droite": [r"$307$ cm", r"$30{,}7$ cm", r"$370$ m", r"$3{,}7$ m"],
        "explication": r"""1. **Repérer le sens** : vers une unité plus petite, on multiplie ; vers une unité plus grande, on divise (figure).
2. **Multiplier** : $3{,}07 \times 100 = 307$, donc $3{,}07$ m font $307$ cm ; $0{,}37 \times 1\,000 = 370$, donc $0{,}37$ km font $370$ m.
3. **Diviser** : $307 \div 10 = 30{,}7$, donc $307$ mm font $30{,}7$ cm ; $37 \div 10 = 3{,}7$, donc $37$ dm font $3{,}7$ m.

::: resultat
$3{,}07$ m : $307$ cm ; $307$ mm : $30{,}7$ cm ; $0{,}37$ km : $370$ m ; $37$ dm : $3{,}7$ m.
:::

::: attention Erreur fréquente
Se fier aux chiffres $3$, $0$, $7$ sans regarder l'unité : $307$ mm et $307$ cm ne sont pas la même longueur.
:::""",
        "figure_corrige": "s3_corrige",
    },
    {
        "id": "s4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Comparer dans la même unité",
        "partie": _P[1],
        "enonce": r"$0{,}9$ m est plus court que $86$ cm.",
        "reponse": False,
        "explication": r"""1. **Choisir la même unité** : $1$ m vaut $100$ cm, donc $0{,}9$ m, c'est $0{,}9 \times 100 = 90$ cm (figure).
2. **Comparer** : $90 > 86$.
3. **Conclure** : $0{,}9$ m est plus long que $86$ cm, de $90 - 86 = 4$ cm.

::: resultat
Faux : $0{,}9$ m est plus long que $86$ cm.
:::

::: attention Erreur fréquente
Comparer $0{,}9$ et $86$ sans convertir : on compare toujours deux longueurs dans la même unité.
:::""",
        "figure_corrige": "s4_corrige",
    },
    {
        "id": "s5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Lire une règle décalée",
        "partie": _P[2],
        "enonce": r"Le segment [AB] est posé sur une règle : A est sur la graduation $1{,}7$ cm et B sur la graduation $8{,}2$ cm. Cocher les écritures de la longueur AB.",
        "figure": "s5_enonce",
        "choix": [r"$6{,}5$ cm", r"$8{,}2$ cm", r"$65$ mm", r"$9{,}9$ cm", r"$0{,}65$ dm"],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **La règle est décalée** : le segment ne part pas de $0$ ; on soustrait la graduation du départ de celle de l'arrivée (figure).
2. **Calculer** : $8{,}2 - 1{,}7 = 6{,}5$, donc AB mesure $6{,}5$ cm.
3. **Convertir** : $6{,}5 \times 10 = 65$, soit $65$ mm ; $6{,}5 \div 10 = 0{,}65$, soit $0{,}65$ dm.

::: resultat
Justes : $6{,}5$ cm ; $65$ mm ; $0{,}65$ dm.
:::

::: attention Erreur fréquente
Lire seulement la graduation de B, $8{,}2$ cm : ce serait juste si A était sur le zéro.
:::""",
        "figure_corrige": "s5_corrige",
    },
    # ================================================================ quiz 2 : périmètres
    {
        "id": "t1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le périmètre d'un carré",
        "partie": _P[3],
        "enonce": r"Un carré de $7$ cm de côté a un périmètre de $28$ cm.",
        "reponse": True,
        "explication": r"""1. **Le contour** : un carré a quatre côtés de même longueur, ici $7$ cm (figure).
2. **Additionner les quatre côtés** : $7 + 7 + 7 + 7 = 28$.
3. **Plus vite** : $4 \times 7 = 28$.

::: resultat
Vrai : le périmètre est $28$ cm.
:::

::: attention Erreur fréquente
Calculer $7 + 7 = 14$ cm : on oublie deux côtés du contour.
:::""",
        "figure_corrige": "t1_corrige",
    },
    {
        "id": "t2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le périmètre d'un triangle",
        "partie": _P[3],
        "enonce": r"Un triangle a des côtés de $4{,}6$ cm, $3$ cm et $6{,}2$ cm. Quel est son périmètre ?",
        "figure": "t2_enonce",
        "choix": [r"$13{,}8$ cm", r"$7{,}6$ cm", r"$10{,}8$ cm", r"$9{,}2$ cm"],
        "bonne": 0,
        "explication": r"""1. **Le contour** : on additionne les trois côtés, chacun une seule fois (figure).
2. **Additionner** : $4{,}6 + 3 = 7{,}6$, puis $7{,}6 + 6{,}2 = 13{,}8$.
3. **Estimer** : $5 + 3 + 6 = 14$, proche de $13{,}8$.

::: resultat
Le périmètre est $13{,}8$ cm.
:::

::: attention Erreur fréquente
Oublier un côté : $7{,}6$, $10{,}8$ et $9{,}2$ ne comptent que deux côtés sur trois.
:::""",
        "figure_corrige": "t2_corrige",
    },
    {
        "id": "t3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Retrouver la largeur",
        "partie": _P[3],
        "enonce": r"Un rectangle a un périmètre de $26$ cm et une longueur de $8$ cm. On cherche sa largeur. Ranger les étapes dans l'ordre.",
        "etapes": [r"Le périmètre compte deux longueurs et deux largeurs.",
                   r"Les deux longueurs mesurent $8 + 8 = 16$ cm.",
                   r"Les deux largeurs mesurent ensemble $26 - 16 = 10$ cm.",
                   r"Une largeur mesure $10 \div 2 = 5$ cm.",
                   r"On contrôle : $8 + 5 + 8 + 5 = 26.$"],
        "explication": r"""1. **Le contour d'un rectangle** : deux longueurs et deux largeurs (figure).
2. **Retirer les longueurs** : $8 + 8 = 16$ et $26 - 16 = 10$ : il reste $10$ cm pour les deux largeurs.
3. **Partager en deux** : $10 \div 2 = 5$ ; contrôle : $8 + 5 + 8 + 5 = 26$.

::: resultat
Contour ; deux longueurs ; deux largeurs ; une largeur ; contrôle. La largeur mesure $5$ cm.
:::

::: attention Erreur fréquente
Calculer $26 - 8 = 18$ : le périmètre contient deux longueurs, pas une seule.
:::""",
        "figure_corrige": "t3_corrige",
    },
    {
        "id": "t4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Comparer deux périmètres",
        "partie": _P[4],
        "enonce": r"Un carré de $5$ cm de côté et un rectangle de $7$ cm sur $2$ cm ont le même périmètre.",
        "reponse": False,
        "explication": r"""1. **Reporter bout à bout** : on aligne les côtés de chaque figure sur une ligne, départs alignés (figure).
2. **Calculer les deux contours** : carré $5 + 5 + 5 + 5 = 20$ ; rectangle $7 + 2 + 7 + 2 = 18$.
3. **Comparer** : $20 > 18$ : le report du carré est plus long de $2$ cm.

::: resultat
Faux : $20$ cm pour le carré, $18$ cm pour le rectangle.
:::

::: attention Erreur fréquente
Comparer seulement le plus long côté : $7 > 5$, mais le rectangle a deux côtés très courts.
:::""",
        "figure_corrige": "t4_corrige",
    },
    {
        "id": "t5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Une clôture et une porte",
        "partie": _P[4],
        "enonce": r"Un enclos rectangulaire mesure $14{,}5$ m sur $9$ m. On pose une clôture tout autour, sauf devant une porte de $1{,}4$ m. Quelle longueur de clôture faut-il, en mètres ?",
        "figure": "t5_enonce",
        "nature": "nombre",
        "reponses": ["45.6"],
        "acceptees": ["45,6", "45.6", "45,60"],
        "refusees": ["47", "22,1", "48,4"],
        "placeholder": "nombre à virgule",
        "explication": r"""1. **Le périmètre de l'enclos** : $14{,}5 + 9 + 14{,}5 + 9 = 47$ (figure).
2. **Retirer la porte** : la clôture ne passe pas devant la porte : $47 - 1{,}4 = 45{,}6$.
3. **Contrôler** : $45{,}6 + 1{,}4 = 47$, le tour complet.

::: resultat
Il faut $45{,}6$ m de clôture.
:::

::: attention Erreur fréquente
Donner le périmètre entier, $47$ m : la porte est une ouverture, on la retire.
:::""",
        "figure_corrige": "t5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Unités, conversions, mesure",
        "intro": "Choisir une unité et estimer, convertir et comparer des longueurs, mesurer avec une règle décalée.",
        "duree": 8,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("s1", "s2", "s3", "s4", "s5")],
    },
    {
        "titre": "Périmètres",
        "intro": "Calculer le périmètre d'un carré, d'un triangle, d'un rectangle, comparer des contours, résoudre un problème.",
        "duree": 8,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("t1", "t2", "t3", "t4", "t5")],
    },
]}
