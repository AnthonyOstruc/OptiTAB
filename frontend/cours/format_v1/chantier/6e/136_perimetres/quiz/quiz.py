# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Périmètres » (6e, notion 136).

Format : format_v1/QUIZ.md ; de la 6e au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours (consignes
des 03 et 04/12), puis l'épreuve de synthèse (exercice.py).
Figures : figures/figures.py (carrés et rectangles cotés à l'échelle, demi-tour d'un rectangle, cercles avec rayon
et diamètre, demi-cercle, quart de disque, figures composées dont le contour est surligné, traits intérieurs en
pointillés, tableaux des calculs, rouleaux de bordure à l'échelle).
Vérifications : verif_quiz.py (périmètres recalculés avec π ≈ 3,14 en fractions exactes, rangement contrôlé aussi
avec la vraie valeur de π, figures mesurées sur le dessin, appariements uniques).
Parties = sections I à III du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:3].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_136", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 136,
    "titre": "Périmètres",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : carré, rectangle et disque
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Périmètre d'un carré",
        "partie": _P[0],
        "enonce": r"Un carré a pour côté $6{,}3$ cm. Quel est son périmètre ?",
        "choix": [r"$25{,}2$ cm", r"$39{,}69$ cm", r"$12{,}6$ cm", r"$10{,}3$ cm"],
        "bonne": 0,
        "explication": r"""1. **Quatre côtés égaux** : le carré a $4$ côtés de $6{,}3$ cm (figure).
2. **La formule** : $P = 4 \times c = 4 \times 6{,}3$.
3. **Calculer** : $4 \times 6{,}3 = 25{,}2$ ; contrôle : $6{,}3 + 6{,}3 + 6{,}3 + 6{,}3 = 25{,}2$.

::: resultat
Le périmètre du carré est $25{,}2$ cm.
:::

::: attention Erreur fréquente
Calculer $6{,}3 \times 6{,}3 = 39{,}69$ : c'est l'aire du carré (en cm²), pas son périmètre.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Périmètre d'un rectangle",
        "partie": _P[0],
        "enonce": r"Un rectangle mesure $23$ m sur $6$ m. Son périmètre est $2 \times 23 + 6 = 52$ m.",
        "reponse": False,
        "explication": r"""1. **Le contour** : deux longueurs de $23$ m et **deux** largeurs de $6$ m (figure).
2. **La formule** : $P = 2 \times (L + \ell) = 2 \times (23 + 6) = 2 \times 29$.
3. **Calculer** : $2 \times 29 = 58$ ; contrôle : $23 + 6 + 23 + 6 = 58$.

::: resultat
Faux : le périmètre est $58$ m ; $2 \times 23 + 6$ ne compte qu'une largeur.
:::

::: attention Erreur fréquente
Oublier les parenthèses : $2 \times 23 + 6$ ne double que la longueur.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Retrouver une dimension",
        "partie": _P[0],
        "enonce": r"Un rectangle a un périmètre de $62$ cm et une longueur de $19$ cm. Quelle est sa largeur, en cm ?",
        "nature": "nombre",
        "reponses": ["12"],
        "acceptees": ["12"],
        "refusees": ["43", "24", "31", "81"],
        "placeholder": "nombre de cm",
        "explication": r"""1. **Le demi-périmètre** : un demi-tour vaut $L + \ell = 62 \div 2 = 31$ cm (figure).
2. **Retirer la longueur** : $\ell = 31 - 19 = 12$ cm.
3. **Vérifier** : $2 \times (19 + 12) = 2 \times 31 = 62$.

::: resultat
La largeur mesure $12$ cm.
:::

::: attention Erreur fréquente
Calculer $62 - 19 = 43$ : le périmètre compte **deux** longueurs et **deux** largeurs.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Rayon ou diamètre",
        "partie": _P[1],
        "enonce": r"On prend $\pi \approx 3{,}14$. Associer chaque cercle à la valeur approchée de son périmètre.",
        "gauche": [
            r"Un cercle de rayon $11$ cm",
            r"Un cercle de diamètre $11$ cm",
            r"Un cercle de rayon $2$ cm",
            r"Un cercle de diamètre $2$ cm",
        ],
        "droite": [r"Environ $69{,}08$ cm", r"Environ $34{,}54$ cm", r"Environ $12{,}56$ cm", r"Environ $6{,}28$ cm"],
        "explication": r"""1. **Le diamètre d'abord** : $D = 2 \times R$ ; un rayon de $11$ cm donne $D = 22$ cm, un rayon de $2$ cm donne $D = 4$ cm (figure).
2. **La formule** $P = \pi \times D$ : $3{,}14 \times 22 = 69{,}08$ ; $3{,}14 \times 11 = 34{,}54$.
3. **Les petits cercles** : $3{,}14 \times 4 = 12{,}56$ ; $3{,}14 \times 2 = 6{,}28$.

::: resultat
Rayon $11$ cm : $69{,}08$ cm ; diamètre $11$ cm : $34{,}54$ cm ; rayon $2$ cm : $12{,}56$ cm ; diamètre $2$ cm : $6{,}28$ cm (valeurs approchées).
:::

::: attention Erreur fréquente
Multiplier le rayon par $3{,}14$ : on n'obtient que la moitié du tour.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le nombre π",
        "partie": _P[1],
        "enonce": r"Un cercle de centre $O$ a pour diamètre $AB = 13$ cm (figure). On prend $\pi \approx 3{,}14$. Cocher les affirmations justes.",
        "figure": "a5_enonce",
        "choix": [
            r"Son rayon mesure $6{,}5$ cm",
            r"Son périmètre vaut environ $40{,}82$ cm",
            r"Un cercle de diamètre $26$ cm a un périmètre environ deux fois plus grand",
            r"Son périmètre vaut environ $20{,}41$ cm",
            r"Son périmètre vaut exactement $40{,}82$ cm",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Le rayon** : $R = D \div 2 = 13 \div 2 = 6{,}5$ cm (figure).
2. **Le périmètre** : $P = \pi \times D \approx 3{,}14 \times 13 = 40{,}82$ cm ; c'est une valeur **approchée**, car $\pi$ n'est pas un nombre décimal.
3. **Proportionnalité** : le périmètre est proportionnel au diamètre ; diamètre doublé ($26$ cm), périmètre doublé : $3{,}14 \times 26 = 81{,}64 = 2 \times 40{,}82$.

::: resultat
Justes : le rayon mesure $6{,}5$ cm ; le périmètre vaut environ $40{,}82$ cm ; avec un diamètre de $26$ cm, le périmètre est environ deux fois plus grand.
:::

::: attention Erreur fréquente
Calculer $3{,}14 \times 6{,}5 = 20{,}41$ : avec le rayon, il faut $2 \times \pi \times R$. Et avec $3{,}14$, on écrit « $\approx$ », jamais « $=$ ».
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : arcs et figures composées
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Demi-cercle",
        "partie": _P[2],
        "enonce": r"On prend $\pi \approx 3{,}14$. Quelle est la longueur d'un demi-cercle de diamètre $15$ cm ?",
        "choix": [r"Environ $23{,}55$ cm", r"Environ $47{,}1$ cm", r"Environ $38{,}55$ cm", r"Environ $94{,}2$ cm"],
        "bonne": 0,
        "explication": r"""1. **Le cercle entier** : $P = \pi \times D \approx 3{,}14 \times 15 = 47{,}1$ cm (figure).
2. **La moitié** : $47{,}1 \div 2 = 23{,}55$ cm.
3. **Seulement l'arc** : le diamètre ne fait pas partie du demi-cercle.

::: resultat
Le demi-cercle mesure environ $23{,}55$ cm.
:::

::: attention Erreur fréquente
Ajouter le diamètre : $23{,}55 + 15 = 38{,}55$ cm est le périmètre du demi-**disque**, pas la longueur du demi-cercle.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Quart de disque",
        "partie": _P[2],
        "enonce": r"On prend $\pi \approx 3{,}14$. Le périmètre d'un quart de disque de rayon $8$ cm est environ $12{,}56$ cm.",
        "reponse": False,
        "explication": r"""1. **L'arc** : quart de cercle $= 2 \times \pi \times R \div 4 \approx 2 \times 3{,}14 \times 8 \div 4 = 12{,}56$ cm (figure).
2. **Le contour du quart de disque** : l'arc **et** deux rayons de $8$ cm.
3. **Additionner** : $12{,}56 + 8 + 8 = 28{,}56$ cm.

::: resultat
Faux : le périmètre est environ $28{,}56$ cm ; $12{,}56$ cm n'est que la longueur de l'arc.
:::

::: attention Erreur fréquente
Oublier les deux rayons : le contour d'un quart de disque comprend l'arc et deux rayons.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Figure composée",
        "partie": _P[2],
        "enonce": r"Un bac à sable est formé d'un carré de côté $5$ m et d'un quart de disque de rayon $5$ m accolé à un côté du carré (figure). On prend $\pi \approx 3{,}14$. Quel est le périmètre du bac à sable, en m ?",
        "figure": "b3_enonce",
        "nature": "nombre",
        "reponses": ["27,85"],
        "acceptees": ["27,85", "27.85"],
        "refusees": ["32,85", "37,85", "22,85", "20", "7,85"],
        "placeholder": "nombre à virgule",
        "explication": r"""1. **Suivre le contour** : trois côtés du carré, un rayon et l'arc ; le côté commun, à l'intérieur, ne compte pas (figure).
2. **L'arc** : $2 \times 3{,}14 \times 5 \div 4 = 7{,}85$ m.
3. **Additionner** : $5 + 5 + 5 + 5 + 7{,}85 = 27{,}85$ m.

::: resultat
Le périmètre du bac à sable est environ $27{,}85$ m.
:::

::: attention Erreur fréquente
Compter le côté commun au carré et au quart de disque ($32{,}85$ m) : ce trait est à l'intérieur de la figure.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Comparer des périmètres",
        "partie": _P[2],
        "enonce": r"On prend $\pi \approx 3{,}14$. Ranger ces figures de celle qui a le plus petit périmètre à celle qui a le plus grand.",
        "etapes": [
            r"Rectangle de $5\ \text{cm}$ sur $2\ \text{cm}.$",
            r"Disque de diamètre $4{,}6\ \text{cm}.$",
            r"Demi-disque de diamètre $6{,}2\ \text{cm}.$",
            r"Carré de côté $4{,}2\ \text{cm}.$",
            r"Quart de disque de rayon $4{,}8\ \text{cm}.$",
        ],
        "explication": r"""1. **Calculer chaque périmètre** : rectangle $2 \times (5 + 2) = 14$ ; disque $3{,}14 \times 4{,}6 = 14{,}444$ ; carré $4 \times 4{,}2 = 16{,}8$ (figure).
2. **Les arcs avec leurs segments** : demi-disque $3{,}14 \times 6{,}2 \div 2 + 6{,}2 = 15{,}934$ ; quart de disque $2 \times 3{,}14 \times 4{,}8 \div 4 + 4{,}8 + 4{,}8 = 17{,}136$.
3. **Ranger** : $14 < 14{,}444 < 15{,}934 < 16{,}8 < 17{,}136$ (en cm).

::: resultat
Rectangle, disque, demi-disque, carré, quart de disque.
:::

::: attention Erreur fréquente
Oublier le diamètre du demi-disque ou les deux rayons du quart de disque : ces figures passeraient à tort en tête du rangement.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Un contour en arcs",
        "partie": _P[2],
        "enonce": r"Un logo est formé d'un carré de côté $2$ cm et d'un demi-disque de diamètre $2$ cm posé sur chacun de ses côtés, vers l'extérieur (figure). On prend $\pi \approx 3{,}14$. Cocher les affirmations justes.",
        "figure": "b5_enonce",
        "choix": [
            r"Le contour est formé de $4$ demi-cercles",
            r"Le périmètre du logo vaut environ $12{,}56$ cm",
            r"Le périmètre est le même que celui de deux cercles de diamètre $2$ cm",
            r"Les côtés du carré comptent dans le périmètre",
            r"Le périmètre vaut environ $20{,}56$ cm",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Suivre le contour** : on ne longe que les $4$ demi-cercles ; les côtés du carré sont à l'intérieur (figure).
2. **Regrouper** : $4$ demi-cercles font $2$ cercles entiers de diamètre $2$ cm.
3. **Calculer** : $2 \times 3{,}14 \times 2 = 12{,}56$ cm.

::: resultat
Justes : le contour est formé de $4$ demi-cercles ; le périmètre vaut environ $12{,}56$ cm ; c'est celui de deux cercles de diamètre $2$ cm.
:::

::: attention Erreur fréquente
Ajouter les côtés du carré ($12{,}56 + 8 = 20{,}56$ cm) : ce sont des traits intérieurs.
:::""",
        "figure_corrige": "b5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Carré, rectangle et disque",
        "intro": "Calculer le périmètre d'un carré ou d'un rectangle, retrouver une dimension, utiliser π pour le périmètre d'un disque.",
        "duree": 6,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Arcs et figures composées",
        "intro": "Demi-cercle, quart de cercle, demi-disque, quart de disque et contours de figures composées.",
        "duree": 6,
        "parties": _P[2:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    EXERCICE,
]}
