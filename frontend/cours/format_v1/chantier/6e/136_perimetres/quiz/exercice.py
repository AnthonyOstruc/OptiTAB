# -*- coding: utf-8 -*-
r"""Épreuve de synthèse du chapitre « Périmètres » (6e, notion 136).
De la 6e au CE1 : 2 quiz de cours puis cette épreuve (numéro 4). Autour d'un jardin public : périmètre d'une
pelouse rectangulaire, formule du périmètre d'un disque, côté d'une aire de jeux carrée, bordure d'un massif rond,
arcs des allées, coin arrondi d'un terrain de pétanque, achat de rouleaux, diamètre doublé.
Les huit questions couvrent les trois parties du cours. Données différentes du cours, des exercices et de la fiche.
Tout est recalculé par verif_quiz.py.
"""
PARTIES = [
    "Périmètre du carré et du rectangle",
    "Le périmètre d'un disque",
    "Arcs de cercle et figures composées",
]
_I, _II, _III = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le jardin public",
    "intro": "Une épreuve en 8 questions autour d'un jardin public : rectangle et carré, périmètre d'un disque, arcs de cercle, figure composée et achat de bordure.",
    "duree": 15,
    "parties": PARTIES,
    "contexte": r"""La mairie aménage un jardin public : une pelouse rectangulaire, un massif de fleurs rond, une aire de jeux carrée, des allées en arc de cercle et un terrain de pétanque.""",
    "questions": [
        {
            "id": "x1",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Périmètre d'un rectangle",
            "partie": _I,
            "enonce": r"La pelouse rectangulaire mesure $24$ m sur $13$ m. Son périmètre est $74$ m.",
            "reponse": True,
            "explication": r"""1. **La formule** : $P = 2 \times (L + \ell)$ (figure).
2. **Le demi-périmètre** : $24 + 13 = 37$ m.
3. **Doubler** : $2 \times 37 = 74$ m ; contrôle : $24 + 13 + 24 + 13 = 74$.

::: resultat
Vrai : le périmètre de la pelouse est $74$ m.
:::

::: attention Erreur fréquente
Calculer $24 \times 13 = 312$ : c'est l'aire de la pelouse (en m²), pas son périmètre.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "La formule du disque",
            "partie": _II,
            "enonce": r"Le massif de fleurs est un disque de rayon $4{,}5$ m. Quel calcul donne son périmètre ?",
            "choix": [r"$2 \times \pi \times 4{,}5$", r"$\pi \times 4{,}5$", r"$\pi \times 4{,}5 \times 4{,}5$", r"$4 \times 4{,}5$"],
            "bonne": 0,
            "explication": r"""1. **Rayon et diamètre** : $D = 2 \times R = 2 \times 4{,}5 = 9$ m (figure).
2. **La formule** : $P = 2 \times \pi \times R = \pi \times D$, ici $2 \times \pi \times 4{,}5 = \pi \times 9$.
3. **Écarter les autres calculs** : $\pi \times 4{,}5$ ne fait que la moitié du tour ; $\pi \times 4{,}5 \times 4{,}5$ n'est pas la formule du périmètre ; $4 \times 4{,}5$ est le périmètre d'un carré.

::: resultat
Le périmètre du massif est $2 \times \pi \times 4{,}5$, c'est-à-dire $\pi \times 9$.
:::

::: attention Erreur fréquente
Utiliser $\pi \times R$ : on n'obtient que la longueur d'un demi-cercle.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Côté d'un carré",
            "partie": _I,
            "enonce": r"L'aire de jeux est un carré de périmètre $54$ m. Combien mesure son côté, en m ?",
            "nature": "nombre",
            "reponses": ["13,5"],
            "acceptees": ["13,5", "13.5", "13,50"],
            "refusees": ["27", "216", "50", "13"],
            "placeholder": "nombre de m",
            "explication": r"""1. **Quatre côtés égaux** : $P = 4 \times c$, donc $c = P \div 4$ (figure).
2. **Diviser** : $54 \div 4 = 13{,}5$ m.
3. **Vérifier** : $4 \times 13{,}5 = 54$.

::: resultat
Le côté de l'aire de jeux mesure $13{,}5$ m.
:::

::: attention Erreur fréquente
Diviser par $2$ ($27$ m) : un carré a **quatre** côtés égaux.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Bordure d'un massif rond",
            "partie": _II,
            "enonce": r"On pose une bordure tout autour du massif de rayon $4{,}5$ m. Avec $\pi \approx 3{,}14$, quelle longueur de bordure faut-il ?",
            "choix": [r"Environ $28{,}26$ m", r"Environ $14{,}13$ m", r"Environ $63{,}59$ m", r"Environ $18$ m"],
            "bonne": 0,
            "explication": r"""1. **Le diamètre** : $D = 2 \times 4{,}5 = 9$ m (figure).
2. **Le périmètre** : $P = \pi \times D \approx 3{,}14 \times 9 = 28{,}26$ m.
3. **Contrôler** : un tour mesure un peu plus de $3$ diamètres ; $3 \times 9 = 27$, et $28{,}26$ est un peu plus grand.

::: resultat
Il faut environ $28{,}26$ m de bordure.
:::

::: attention Erreur fréquente
Calculer $3{,}14 \times 4{,}5 = 14{,}13$ m : avec le rayon, on n'obtient que la moitié du tour.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "associer",
            "niveau": "Entraînement",
            "theme": "Arcs de cercle",
            "partie": _III,
            "enonce": r"Les allées du jardin suivent des arcs de cercle. On prend $\pi \approx 3{,}14$. Associer chaque contour à sa longueur.",
            "gauche": [
                r"Un demi-cercle de diamètre $16$ m",
                r"Un demi-disque de diamètre $16$ m",
                r"Un quart de cercle de rayon $7$ m",
                r"Un quart de disque de rayon $7$ m",
            ],
            "droite": [r"Environ $25{,}12$ m", r"Environ $41{,}12$ m", r"Environ $10{,}99$ m", r"Environ $24{,}99$ m"],
            "explication": r"""1. **Les arcs** : demi-cercle $3{,}14 \times 16 \div 2 = 25{,}12$ m ; quart de cercle $2 \times 3{,}14 \times 7 \div 4 = 10{,}99$ m (figure).
2. **Le demi-disque** : l'arc et le diamètre, $25{,}12 + 16 = 41{,}12$ m.
3. **Le quart de disque** : l'arc et deux rayons, $10{,}99 + 7 + 7 = 24{,}99$ m.

::: resultat
Demi-cercle : $25{,}12$ m ; demi-disque : $41{,}12$ m ; quart de cercle : $10{,}99$ m ; quart de disque : $24{,}99$ m (valeurs approchées).
:::

::: attention Erreur fréquente
Confondre cercle et disque : un demi-**cercle** n'est que l'arc ; le contour d'un demi-**disque** ajoute le diamètre.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Un coin arrondi",
            "partie": _III,
            "enonce": r"Le terrain de pétanque est un carré de côté $6$ m dont on a retiré un coin en quart de disque de rayon $2$ m, autour d'un arbre (figure). On prend $\pi \approx 3{,}14$. Cocher les affirmations justes.",
            "figure": "x6_enonce",
            "choix": [
                r"L'arc du coin mesure environ $3{,}14$ m",
                r"Le périmètre du terrain vaut environ $23{,}14$ m",
                r"Le périmètre a diminué de moins de $1$ m par rapport au carré",
                r"Le périmètre est toujours de $24$ m",
                r"Le périmètre vaut environ $20{,}86$ m",
            ],
            "bonnes": [0, 1, 2],
            "explication": r"""1. **Les segments** : deux côtés entiers de $6$ m et deux côtés raccourcis de $6 - 2 = 4$ m, soit $6 + 6 + 4 + 4 = 20$ m (figure).
2. **L'arc** : $2 \times 3{,}14 \times 2 \div 4 = 3{,}14$ m ; périmètre $\approx 20 + 3{,}14 = 23{,}14$ m.
3. **Comparer au carré** : $4 \times 6 = 24$ m ; $24 - 23{,}14 = 0{,}86$ m, moins de $1$ m.

::: resultat
Justes : l'arc mesure environ $3{,}14$ m ; le périmètre vaut environ $23{,}14$ m ; il a diminué de moins de $1$ m.
:::

::: attention Erreur fréquente
Retirer l'arc du périmètre du carré ($24 - 3{,}14 = 20{,}86$ m) : l'arc **remplace** les deux bouts de côtés de $2$ m enlevés.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Acheter des rouleaux",
            "partie": _I,
            "enonce": r"La bordure de la pelouse ($24$ m sur $13$ m) est vendue en rouleaux de $8$ m. Combien de rouleaux faut-il acheter ?",
            "nature": "nombre",
            "reponses": ["10"],
            "acceptees": ["10"],
            "refusees": ["9", "9,25", "74", "39"],
            "placeholder": "nombre de rouleaux",
            "explication": r"""1. **La longueur à couvrir** : le périmètre de la pelouse, $2 \times (24 + 13) = 74$ m (figure).
2. **Diviser** : $74 \div 8 = 9{,}25$ ; $9$ rouleaux ne font que $72$ m, trop peu.
3. **Le premier nombre entier suffisant** : $10$ rouleaux font $80$ m, assez pour $74$ m.

::: resultat
Il faut acheter $10$ rouleaux (il restera $6$ m de bordure).
:::

::: attention Erreur fréquente
Arrondir $9{,}25$ à $9$ : il manquerait $2$ m de bordure.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "vf",
            "niveau": "Approfondissement",
            "theme": "Diamètre doublé",
            "partie": _II,
            "enonce": r"Un second massif rond a un diamètre de $18$ m, le double de celui du premier massif. Sa bordure mesure donc environ $2 \times 28{,}26 = 56{,}52$ m.",
            "reponse": True,
            "explication": r"""1. **Proportionnalité** : le périmètre d'un disque est proportionnel à son diamètre (figure).
2. **Diamètre doublé** : $18 = 2 \times 9$, donc le périmètre double : $2 \times 28{,}26 = 56{,}52$ m.
3. **Contrôle direct** : $3{,}14 \times 18 = 56{,}52$ m.

::: resultat
Vrai : la bordure du second massif mesure environ $56{,}52$ m.
:::

::: attention Erreur fréquente
Ajouter $9$ m au périmètre au lieu de le doubler : quand le diamètre double, le périmètre double aussi.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
