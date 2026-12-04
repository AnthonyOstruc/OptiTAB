# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Triangles et cercle circonscrit » (6e, notion 142).

Format : format_v1/QUIZ.md ; de la 6e au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours (consignes
des 03 et 04/12), puis l'épreuve de synthèse (exercice.py).
Figures : figures/figures.py (triangles construits à partir des données, codages, arcs de compas, angles à leur vraie
mesure, médiatrices et cercle circonscrit calculés).
Vérifications : verif_quiz.py (longueurs et angles remesurés sur les coordonnées, natures déduites des données,
inégalité triangulaire, somme des angles, médiatrices et centre du cercle recalculés, étapes exécutées dans tous les
ordres, appariements uniques).
Parties = sections I à IV du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:4].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_142", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 142,
    "titre": "Triangles et cercle circonscrit",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : vocabulaire, triangles particuliers, construire
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Lire un codage",
        "partie": _P[0],
        "enonce": r"D'après le codage de la figure, quelle est la nature du triangle $DEF$ ?",
        "figure": "a1_enonce",
        "choix": [r"Isocèle en $D$", r"Équilatéral", r"Rectangle en $D$", r"Isocèle en $E$"],
        "bonne": 0,
        "explication": r"""1. **Lire le codage** : les côtés $[DE]$ et $[DF]$ portent le même petit trait ; ils ont la même longueur (figure).
2. **Le sommet principal** : les deux côtés égaux partent de $D$ ; le triangle est isocèle en $D$, de base $[EF]$.
3. **Ce que le codage ne dit pas** : $[EF]$ n'a pas de trait et aucun angle droit n'est codé ; on ne peut affirmer ni « équilatéral » ni « rectangle ».

::: resultat
Le triangle $DEF$ est isocèle en $D$.
:::

::: attention Erreur fréquente
Conclure « équilatéral » parce que le dessin en a l'air : seuls les codages et les données comptent.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Deux angles et un côté",
        "partie": _P[1],
        "enonce": r"Pour construire le triangle $JKL$ avec $KL = 6{,}1\ \text{cm}$, $\widehat{JKL} = 38^\circ$ et $\widehat{JLK} = 49^\circ$, on trace les deux angles de part et d'autre du segment $[KL]$.",
        "reponse": False,
        "explication": r"""1. **La méthode** : on trace $[KL]$, puis l'angle de $38^\circ$ en $K$ et l'angle de $49^\circ$ en $L$ (figure).
2. **Du même côté** : $J$ est sur les deux demi-droites à la fois ; elles doivent partir du même côté de $[KL]$ pour se couper.
3. **De part et d'autre** : une demi-droite au-dessus, l'autre au-dessous, elles ne se rencontrent jamais ; il n'y a pas de point $J$.

::: resultat
Faux : les deux angles se tracent du même côté de $[KL]$.
:::

::: attention Erreur fréquente
Tracer un angle de chaque côté du segment : les deux demi-droites ne se coupent pas.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Un triangle aplati",
        "partie": _P[1],
        "enonce": r"On a $AB = 8{,}6\ \text{cm}$ et $AC = 4{,}7\ \text{cm}$. Quelle longueur faut-il donner au plus grand côté $[BC]$ pour que le triangle $ABC$ soit aplati ?",
        "nature": "nombre",
        "reponses": ["13,3"],
        "acceptees": ["13,3"],
        "refusees": ["3,9", "13", "8,6"],
        "placeholder": "longueur",
        "unite": "cm",
        "explication": r"""1. **La règle** : on compare le plus grand côté à la somme des deux autres ; en cas d'égalité, le triangle est aplati (figure).
2. **Le plus grand côté** : c'est $[BC]$ ; il faut donc $BC = AB + AC$.
3. **Calculer** : $8{,}6 + 4{,}7 = 13{,}3$ ; le point $A$ est alors sur le segment $[BC]$.

::: resultat
$BC = 13{,}3\ \text{cm}$ : le triangle est aplati.
:::

::: attention Erreur fréquente
Calculer la différence $8{,}6 - 4{,}7 = 3{,}9$ : avec $BC = 3{,}9\ \text{cm}$, le triangle est aussi aplati, mais $[BC]$ est alors le plus petit côté.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Triangles particuliers",
        "partie": _P[0],
        "enonce": r"Associer chaque triangle $PQR$ à sa nature.",
        "gauche": [
            r"$PQ = PR = 4{,}9\ \text{cm}$ et $QR = 3{,}6\ \text{cm}$",
            r"$PQ = QR = PR = 4{,}9\ \text{cm}$",
            r"$\widehat{PQR} = 90^\circ$, $PQ = 3{,}6\ \text{cm}$ et $QR = 4{,}9\ \text{cm}$",
            r"$\widehat{QPR} = 90^\circ$ et $PQ = PR$",
        ],
        "droite": [r"isocèle en $P$", r"équilatéral", r"rectangle en $Q$", r"isocèle rectangle en $P$"],
        "explication": r"""1. **Compter les côtés égaux** : deux côtés égaux issus de $P$ : isocèle en $P$ ; trois côtés égaux : équilatéral (figure).
2. **Chercher l'angle droit** : $\widehat{PQR} = 90^\circ$ : rectangle en $Q$ ; $\widehat{QPR} = 90^\circ$ avec $PQ = PR$ : isocèle et rectangle en $P$.
3. **Une seule façon d'associer** : l'équilatéral et le triangle isocèle rectangle sont aussi isocèles, mais chacun a sa nature plus précise ; « isocèle en $P$ » revient au triangle de base $3{,}6\ \text{cm}$.

::: resultat
$PQ = PR$ et $QR = 3{,}6\ \text{cm}$ : isocèle en $P$ ; trois côtés égaux : équilatéral ; $\widehat{PQR} = 90^\circ$ : rectangle en $Q$ ; $\widehat{QPR} = 90^\circ$ et $PQ = PR$ : isocèle rectangle en $P$.
:::

::: attention Erreur fréquente
Placer l'angle droit au mauvais sommet : dans $\widehat{PQR}$, le sommet est la lettre du milieu, $Q$.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Trois longueurs",
        "partie": _P[1],
        "enonce": r"Avec lesquels de ces triplets de longueurs (en cm) peut-on construire un vrai triangle, non aplati ?",
        "choix": [
            r"$3{,}8$ ; $5{,}1$ ; $8{,}4$",
            r"$2{,}7$ ; $4{,}4$ ; $7{,}1$",
            r"$6{,}7$ ; $6{,}7$ ; $6{,}7$",
            r"$1{,}9$ ; $3{,}2$ ; $5{,}7$",
            r"$9{,}3$ ; $4{,}8$ ; $4{,}9$",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **La méthode** : pour chaque triplet, on compare la plus grande longueur à la somme des deux autres (figure).
2. **Les triangles qui existent** : $3{,}8 + 5{,}1 = 8{,}9 > 8{,}4$ ; $6{,}7 + 6{,}7 = 13{,}4 > 6{,}7$ ; $4{,}8 + 4{,}9 = 9{,}7 > 9{,}3$.
3. **Les autres** : $2{,}7 + 4{,}4 = 7{,}1$, il y a égalité, le triangle est aplati ; $1{,}9 + 3{,}2 = 5{,}1 < 5{,}7$, aucun triangle.

::: resultat
Justes : ($3{,}8$ ; $5{,}1$ ; $8{,}4$), ($6{,}7$ ; $6{,}7$ ; $6{,}7$) et ($9{,}3$ ; $4{,}8$ ; $4{,}9$).
:::

::: attention Erreur fréquente
Comparer la longueur écrite à la fin au lieu de la plus grande : dans $9{,}3$ ; $4{,}8$ ; $4{,}9$, la plus grande est $9{,}3$.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : angles, médiatrices et cercle circonscrit
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le troisième angle",
        "partie": _P[2],
        "enonce": r"Dans le triangle $RST$, $\widehat{R} = 43^\circ$ et $\widehat{S} = 69^\circ$. Combien mesure $\widehat{T}$ ?",
        "choix": [r"$68^\circ$", r"$112^\circ$", r"$248^\circ$", r"$22^\circ$"],
        "bonne": 0,
        "explication": r"""1. **La propriété** : dans un triangle, la somme des trois angles vaut $180^\circ$ (figure).
2. **Additionner les angles connus** : $43^\circ + 69^\circ = 112^\circ$.
3. **Soustraire** : $\widehat{T} = 180^\circ - 112^\circ = 68^\circ$ ; contrôle : $43 + 69 + 68 = 180$.

::: resultat
$\widehat{T} = 68^\circ$.
:::

::: attention Erreur fréquente
Répondre $112^\circ$ : c'est la somme des deux angles connus, pas le troisième angle.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Deux angles possibles ?",
        "partie": _P[2],
        "enonce": r"Un triangle peut avoir deux angles qui mesurent $94^\circ$ et $87^\circ$.",
        "reponse": False,
        "explication": r"""1. **La somme des angles** : les trois angles d'un triangle font $180^\circ$ en tout (figure).
2. **Additionner** : $94^\circ + 87^\circ = 181^\circ$, déjà plus que $180^\circ$.
3. **Conclure** : il ne resterait rien pour le troisième angle ; les deux côtés tracés depuis la base ne se rencontrent pas.

::: resultat
Faux : $94 + 87 = 181 > 180$, un tel triangle n'existe pas.
:::

::: attention Erreur fréquente
Croire que seul un deuxième angle obtus pose problème : $87^\circ$ est aigu, mais la somme dépasse déjà $180^\circ$.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Angles d'un triangle isocèle",
        "partie": _P[2],
        "enonce": r"Le triangle $LMN$ est isocèle en $L$ et $\widehat{MLN} = 46^\circ$ (figure). Combien mesure l'angle $\widehat{LMN}$ ?",
        "figure": "b3_enonce",
        "nature": "nombre",
        "reponses": ["67"],
        "acceptees": ["67"],
        "refusees": ["134", "46", "44", "23"],
        "placeholder": "mesure",
        "unite": "°",
        "explication": r"""1. **Les angles à la base** : isocèle en $L$, donc les angles à la base $\widehat{LMN}$ et $\widehat{LNM}$ sont égaux (figure).
2. **Ce qu'ils se partagent** : $180^\circ - 46^\circ = 134^\circ$ pour les deux angles à la base.
3. **Partager en deux** : $134^\circ \div 2 = 67^\circ$ ; contrôle : $46 + 67 + 67 = 180$.

::: resultat
$\widehat{LMN} = 67^\circ$.
:::

::: attention Erreur fréquente
Oublier de partager : $134^\circ$ est la somme des deux angles à la base, pas un seul angle.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Tracer le cercle circonscrit",
        "partie": _P[3],
        "enonce": r"On veut tracer le cercle circonscrit au triangle $ABC$. Ranger les étapes dans l'ordre.",
        "etapes": [
            r"Construire le triangle $ABC.$",
            r"Tracer au compas les médiatrices de $[AB]$ et de $[BC].$",
            r"Placer leur point d'intersection $O.$",
            r"Tracer le cercle de centre $O$ passant par $A.$",
            r"Vérifier que ce cercle passe aussi par $B$ et par $C.$",
        ],
        "explication": r"""1. **Le triangle d'abord** : les médiatrices se tracent à partir des côtés ; il faut donc d'abord le triangle (figure).
2. **Le centre** : deux médiatrices suffisent ; leur point d'intersection $O$ vérifie $OA = OB = OC$.
3. **Le cercle puis le contrôle** : centre $O$, rayon $OA$ ; le cercle doit passer par $B$ et par $C$, sinon une médiatrice est mal tracée.

::: resultat
Le triangle, les deux médiatrices, le point $O$, le cercle de centre $O$ passant par $A$, puis le contrôle en $B$ et en $C$.
:::

::: attention Erreur fréquente
Prendre pour centre le milieu d'un côté : le centre est le point de concours des médiatrices, pas un milieu.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le point de concours",
        "partie": _P[3],
        "enonce": r"Sur la figure, les médiatrices de $[AB]$ et de $[AC]$ se coupent en $O$. Cocher les affirmations justes.",
        "figure": "b5_enonce",
        "choix": [
            r"$OA = OB = OC$",
            r"$O$ est sur la médiatrice de $[BC]$",
            r"Le cercle de centre $O$ passant par $A$ passe aussi par $B$ et par $C$",
            r"$O$ est le milieu de $[BC]$",
            r"Le cercle circonscrit passe par les milieux des côtés",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Sur deux médiatrices** : $O$ est sur la médiatrice de $[AB]$, donc $OA = OB$ ; sur celle de $[AC]$, donc $OA = OC$ (figure).
2. **Conséquences** : $OB = OC$, donc $O$ est aussi sur la médiatrice de $[BC]$ ; le cercle de centre $O$ et de rayon $OA$ passe par $A$, $B$ et $C$.
3. **Les pièges** : le triangle n'est pas rectangle, $O$ n'est pas sur $[BC]$ ; le cercle passe par les sommets, pas par les milieux des côtés.

::: resultat
Justes : $OA = OB = OC$ ; $O$ est sur la médiatrice de $[BC]$ ; le cercle de centre $O$ passant par $A$ passe aussi par $B$ et par $C$.
:::

::: attention Erreur fréquente
Croire que le cercle circonscrit passe par les milieux des côtés : il passe par les trois sommets.
:::""",
        "figure_corrige": "b5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Triangles particuliers et constructions",
        "intro": "Lire un codage, reconnaître un triangle isocèle, équilatéral ou rectangle, construire un triangle et savoir si trois longueurs conviennent.",
        "duree": 6,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Angles et cercle circonscrit",
        "intro": "Utiliser la somme des angles d'un triangle, les angles d'un triangle isocèle, les médiatrices et le cercle circonscrit.",
        "duree": 6,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    EXERCICE,
]}
