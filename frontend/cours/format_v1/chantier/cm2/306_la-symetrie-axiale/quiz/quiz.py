# -*- coding: utf-8 -*-
r"""Quiz du chapitre « La symétrie axiale » (CM2, notion 306).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (point sur l'axe, symétrique sur quadrillage avec axe vertical, segment [FF'], deux
points et un axe horizontal, triangle et axe horizontal, axes de quatre figures, diagonale qui monte, triangle
construit sommet par sommet, flèche glissée ou retournée, diagonale qui descend).
Vérifications : verif_quiz.py (symétriques recalculés par les formules de réflexion, distances à l'axe, milieux sur
l'axe, axes des figures comptés par réflexion de leurs tracés, ordre des étapes, données absentes des sources).
Parties = sections I à VI du cours (cours_*.txt) ; quiz _P[0:3] et _P[3:6].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Le pliage donne la règle",
    "Un axe vertical",
    "Un axe horizontal",
    "Un axe en diagonale",
    "Une figure entière",
    "Les axes d'une figure",
]

_CHAPITRE = {
    "notion": 306,
    "titre": "La symétrie axiale",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : pliage, axe vertical, axe horizontal
    {
        "id": "k1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Un point sur l'axe",
        "partie": _P[0],
        "enonce": r"On plie une feuille le long d'un axe de symétrie. Un point $P$ situé sur cet axe est son propre symétrique : $P'$ et $P$ sont le même point.",
        "reponse": True,
        "explication": r"""1. **Le pliage** : deux points symétriques se superposent quand on plie le long de l'axe (figure).
2. **Un point de l'axe** : il est sur la pliure ; pendant le pliage, il ne bouge pas et se superpose à lui-même.
3. **Conclure** : son symétrique est le point lui-même.

::: resultat
Vrai : un point de l'axe ne bouge pas, $P'$ est le point $P$.
:::

::: attention Erreur fréquente
Chercher le symétrique d'un point de l'axe « de l'autre côté » : il est sur la pliure, il n'a pas d'autre côté.
:::""",
        "figure_corrige": "k1_corrige",
    },
    {
        "id": "k2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Un axe vertical",
        "partie": _P[1],
        "enonce": r"Sur ce quadrillage, quel point est le symétrique de $A$ par rapport à l'axe vertical en pointillés ?",
        "figure": "k2_enonce",
        "choix": [r"$B$", r"$C$", r"$D$", r"$E$"],
        "bonne": 0,
        "explication": r"""1. **Compter jusqu'à l'axe** : depuis $A$, sur sa ligne, il y a $3$ intervalles jusqu'à l'axe (figure).
2. **Reporter de l'autre côté** : on continue sur la même ligne, $3$ intervalles après l'axe : on arrive en $B$.
3. **Écarter les autres points** : $C$ est à $4$ intervalles de l'axe ; $D$ n'est pas sur la même ligne ; $E$ vient d'un comptage jusqu'au bord du quadrillage.

::: resultat
Le symétrique de $A$ est $B$ : $3$ intervalles de chaque côté de l'axe, sur la même ligne.
:::

::: attention Erreur fréquente
Compter depuis le bord du quadrillage au lieu de compter jusqu'à l'axe.
:::""",
        "figure_corrige": "k2_corrige",
    },
    {
        "id": "k3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Un point loin de l'axe",
        "partie": _P[1],
        "enonce": r"Sur un quadrillage, le point $F$ est à $7$ intervalles à gauche d'un axe vertical. Combien d'intervalles mesure le segment $[FF']$, où $F'$ est le symétrique de $F$ ?",
        "nature": "nombre",
        "reponses": ["14"],
        "acceptees": ["14"],
        "refusees": ["7"],
        "placeholder": "nombre d'intervalles",
        "explication": r"""1. **Jusqu'à l'axe** : $F$ est à $7$ intervalles de l'axe (figure).
2. **De l'autre côté** : $F'$ est lui aussi à $7$ intervalles de l'axe, sur la même ligne, à droite.
3. **Additionner** : le segment $[FF']$ traverse l'axe : $7 + 7 = 14$ intervalles.

::: resultat
Le segment $[FF']$ mesure $14$ intervalles.
:::

::: attention Erreur fréquente
Répondre $7$ : c'est la distance de $F$ à l'axe, pas la longueur de $[FF']$.
:::""",
        "figure_corrige": "k3_corrige",
    },
    {
        "id": "k4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Retourner, pas glisser",
        "partie": _P[2],
        "enonce": r"Sur une même colonne, $G$ est $3$ intervalles au-dessus d'un axe horizontal et $H$ est $1$ intervalle au-dessus. Après la symétrie, $G'$ est plus près de l'axe que $H'$.",
        "reponse": False,
        "explication": r"""1. **Même colonne** : $G'$ est $3$ intervalles sous l'axe et $H'$ est $1$ intervalle sous l'axe (figure).
2. **Comparer** : $1 < 3$ : c'est $H'$ qui est le plus près de l'axe.
3. **Conclure** : la symétrie retourne la figure : le point le plus proche de l'axe reste le plus proche.

::: resultat
Faux : $H'$, à $1$ intervalle, est plus près de l'axe que $G'$, à $3$ intervalles.
:::

::: attention Erreur fréquente
Faire glisser les deux points vers le bas sans les retourner : on inverserait leur ordre par rapport à l'axe.
:::""",
        "figure_corrige": "k4_corrige",
    },
    {
        "id": "k5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Un triangle et un axe horizontal",
        "partie": _P[2],
        "enonce": r"Le triangle $ABC$ est au-dessus d'un axe horizontal ; son sommet $C$ est sur l'axe. On construit son symétrique $A'B'C'$. Cocher les affirmations justes.",
        "figure": "k5_enonce",
        "choix": [r"$A'$ est sur la même colonne que $A$.",
                  r"$A'$ est $3$ intervalles sous l'axe.",
                  r"$C'$ est un point différent de $C$.",
                  r"$B'$ est plus près de l'axe que $A'$.",
                  r"Le triangle $A'B'C'$ est le triangle $ABC$ glissé de $3$ intervalles vers le bas."],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Même colonne** : chaque sommet descend sur sa colonne d'autant d'intervalles qu'il était au-dessus de l'axe : $A'$ est $3$ intervalles sous l'axe, $B'$ $1$ intervalle sous l'axe (figure).
2. **Le point de l'axe** : $C$ est sur l'axe, il ne bouge pas : $C'$ est le point $C$.
3. **Retourner, pas glisser** : $B$, plus près de l'axe que $A$, donne $B'$ plus près de l'axe que $A'$ ; un glissement de $3$ intervalles vers le bas emmènerait $C$ sous l'axe.

::: resultat
Justes : $A'$ sur la même colonne que $A$ ; $A'$ à $3$ intervalles sous l'axe ; $B'$ plus près de l'axe que $A'$.
:::

::: attention Erreur fréquente
Faire glisser le triangle vers le bas : le sommet $C$ quitterait l'axe et l'image ne serait pas retournée.
:::""",
        "figure_corrige": "k5_corrige",
    },
    # ================================================================ quiz 2 : diagonales, figure entière, axes d'une figure
    {
        "id": "l1",
        "type": "associer",
        "niveau": "Découverte",
        "theme": "Combien d'axes ?",
        "partie": _P[5],
        "enonce": r"Associer chaque figure à son nombre d'axes de symétrie.",
        "gauche": [r"Un triangle isocèle qui n'est pas équilatéral", r"La lettre Z",
                   r"Un panneau « sens interdit » : un disque avec une barre horizontale au centre", r"Le signe $+$ aux quatre branches égales"],
        "droite": [r"Un seul axe", r"Aucun axe", r"Deux axes", r"Quatre axes"],
        "explication": r"""1. **Plier en pensée** : un axe partage la figure en deux moitiés qui se superposent exactement (figure).
2. **Les cas simples** : le triangle isocèle a un seul axe, qui passe par son sommet principal ; la lettre Z n'en a aucun : quelle que soit la pliure, sa barre oblique ne retombe pas sur elle-même.
3. **Plusieurs axes** : le panneau en a deux, la droite verticale et la droite horizontale qui passent par son centre ; le signe $+$ en a quatre, ses deux branches et les deux droites en diagonale.

::: resultat
Triangle isocèle : un seul axe. Lettre Z : aucun axe. Sens interdit : deux axes. Signe $+$ : quatre axes.
:::

::: attention Erreur fréquente
Prendre pour un axe une droite qui coupe la figure en deux morceaux de même taille qui ne se superposent pas, comme la barre oblique du Z.
:::""",
        "figure_corrige": "l1_corrige",
    },
    {
        "id": "l2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "La diagonale qui monte",
        "partie": _P[3],
        "enonce": r"L'axe suit une diagonale qui monte vers la droite et passe par le point $O$. Depuis $O$, le point $A$ est $4$ intervalles à droite et $1$ vers le haut. Alors $A'$ est $1$ intervalle à droite et $4$ vers le haut.",
        "reponse": True,
        "explication": r"""1. **La règle de la diagonale qui monte** : depuis $O$, droite devient haut et haut devient droite (figure).
2. **Échanger** : « $4$ à droite, $1$ vers le haut » devient « $4$ vers le haut, $1$ à droite ».
3. **Contrôler** : le segment $[AA']$ suit l'autre diagonale des carreaux et son milieu est sur l'axe.

::: resultat
Vrai : depuis $O$, $A'$ est $1$ intervalle à droite et $4$ vers le haut.
:::

::: attention Erreur fréquente
Garder les mêmes déplacements en changeant seulement leur sens : sur une diagonale, on échange les déplacements depuis un point de l'axe.
:::""",
        "figure_corrige": "l2_corrige",
    },
    {
        "id": "l3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Sommet par sommet",
        "partie": _P[4],
        "enonce": r"Remettre dans l'ordre les étapes pour construire le symétrique d'un triangle $RST$ par rapport à un axe, sur quadrillage.",
        "etapes": [r"Reproduire le triangle $RST$ et l'axe sur le quadrillage.",
                   r"Construire $R'$, le symétrique de $R$, en comptant les intervalles jusqu'à l'axe.",
                   r"Construire $S'$ et $T'$ de la même façon.",
                   r"Relier $R'$, $S'$ et $T'$ dans le même ordre que $R$, $S$ et $T.$",
                   r"Contrôler en pliant le long de l'axe : le triangle doit recouvrir son image."],
        "explication": r"""1. **Préparer** : on reproduit la figure et l'axe, puis on construit l'image d'un premier sommet, $R'$ (figure).
2. **Sommet par sommet** : $S'$ et $T'$ se construisent de la même façon, chacun sur sa ligne, à la même distance de l'axe ; on relie ensuite les images dans le même ordre.
3. **Contrôler** : pliée le long de l'axe, la figure recouvre exactement son image.

::: resultat
Reproduire, construire $R'$, puis $S'$ et $T'$, relier dans le même ordre, contrôler par pliage.
:::

::: attention Erreur fréquente
Relier les images dans un autre ordre que les sommets de départ : on obtiendrait une autre figure.
:::""",
        "figure_corrige": "l3_corrige",
    },
    {
        "id": "l4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Glisser n'est pas retourner",
        "partie": _P[4],
        "enonce": r"Sur ce quadrillage, la flèche de droite est le symétrique de la flèche de gauche par rapport à l'axe vertical.",
        "figure": "l4_enonce",
        "reponse": False,
        "explication": r"""1. **Ce que fait la symétrie** : chaque point passe de l'autre côté de l'axe, sur la même ligne et à la même distance : la flèche est retournée (figure).
2. **Tester la pointe** : la pointe de la flèche de gauche est à $5$ intervalles de l'axe ; son image doit être $5$ intervalles à droite de l'axe, et la flèche image pointe vers la droite. La flèche proposée pointe encore vers la gauche.
3. **Conclure** : la flèche de droite est seulement glissée, pas retournée : ce n'est pas le symétrique.

::: resultat
Faux : la flèche proposée est glissée ; le vrai symétrique pointe vers la droite.
:::

::: attention Erreur fréquente
Croire qu'une figure de même forme et de même taille, placée de l'autre côté, est forcément le symétrique : il faut que le pliage la superpose.
:::""",
        "figure_corrige": "l4_corrige",
    },
    {
        "id": "l5",
        "type": "qcm",
        "niveau": "Approfondissement",
        "theme": "La diagonale qui descend",
        "partie": _P[3],
        "enonce": r"L'axe suit une diagonale qui descend vers la droite et passe par le point $O$. Depuis $O$, le point $B$ est $3$ intervalles à droite et $2$ vers le haut. Où se trouve $B'$, depuis $O$ ?",
        "figure": "l5_enonce",
        "choix": [r"$2$ intervalles à gauche et $3$ vers le bas",
                  r"$3$ intervalles à gauche et $2$ vers le bas",
                  r"$2$ intervalles à droite et $3$ vers le haut",
                  r"$3$ intervalles à droite et $2$ vers le bas"],
        "bonne": 0,
        "explication": r"""1. **La règle de la diagonale qui descend** : depuis $O$, droite devient bas et haut devient gauche (figure).
2. **Échanger** : « $3$ à droite » devient « $3$ vers le bas » ; « $2$ vers le haut » devient « $2$ à gauche ».
3. **Contrôler** : le segment $[BB']$ suit l'autre diagonale des carreaux, celle qui monte, et son milieu est sur l'axe.

::: resultat
Depuis $O$, $B'$ est $2$ intervalles à gauche et $3$ vers le bas.
:::

::: attention Erreur fréquente
Appliquer la règle de la diagonale qui monte : on trouverait $2$ à droite et $3$ vers le haut.
:::""",
        "figure_corrige": "l5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Pliage, axe vertical, axe horizontal",
        "intro": "Comprendre la symétrie par pliage, puis construire des symétriques sur quadrillage en comptant les intervalles jusqu'à un axe vertical ou horizontal.",
        "duree": 7,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("k1", "k2", "k3", "k4", "k5")],
    },
    {
        "titre": "Diagonales, figures entières et axes",
        "intro": "Construire avec un axe en diagonale, construire l'image d'une figure sommet par sommet et compter les axes de symétrie d'une figure.",
        "duree": 7,
        "parties": _P[3:6],
        "questions": [_Q[i] for i in ("l1", "l2", "l3", "l4", "l5")],
    },
]}
