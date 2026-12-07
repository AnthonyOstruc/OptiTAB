# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Statistiques et diagrammes » (4e, notion 260).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
Le club de tir à l'arc : nombre de flèches dans le cœur de la cible (sur 10) pour 25 archers, diagramme en
bâtons 6 → 2, 7 → 3, 8 → 5, 9 → 8, 10 → 7 ; fréquence de 10 : 28 % ; moyenne 215/25 = 8,6 ; médiane
(13e valeur) 9 ; étendue 4 ; secteur de 10 : 100,8° ; 60 % au moins 9 ; club voisin : moyenne 8,7, étendue 9.
Les cinq parties du cours dans l'ordre.
"""
PARTIES = [
    "Effectifs et fréquences",
    "La moyenne",
    "La médiane et l'étendue",
    "Lire et construire des diagrammes",
    "Tableur, comparaison et regard critique",
]
_EFF, _MOY, _MED, _DIA, _TAB = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le club de tir à l'arc",
    "intro": "Une épreuve en 8 questions : effectif total et fréquence, moyenne, médiane et étendue, diagrammes en bâtons et circulaire, puis comparaison de deux clubs.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Lors d'un entraînement, chaque archer d'un club de tir à l'arc tire $10$ flèches. On note combien de ses flèches atteignent le cœur de la cible.

Le diagramme en bâtons ci-dessous donne les résultats de tous les archers du club.""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "saisie",
            "niveau": "Découverte",
            "theme": "L'effectif total",
            "partie": _EFF,
            "enonce": r"Combien d'archers le club compte-t-il ?",
            "nature": "nombre",
            "reponses": ["25"],
            "acceptees": ["25"],
            "refusees": ["5", "40", "215"],
            "unite": "archers",
            "placeholder": "un nombre d'archers",
            "explication": r"""1. **Lire l'effectif de chaque valeur** : la hauteur de chaque bâton, soit $2$, $3$, $5$, $8$ et $7$ archers (figure).
2. **Additionner les effectifs** : $2 + 3 + 5 + 8 + 7 = 25$.
3. **Conclure** : l'effectif total est $N = 25$.

::: resultat
Le club compte $25$ archers.
:::

::: attention Erreur fréquente
Additionner les valeurs ($6 + 7 + 8 + 9 + 10 = 40$) au lieu des effectifs : les valeurs sont des nombres de flèches, les effectifs des nombres d'archers.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "La fréquence de la valeur 10",
            "partie": _EFF,
            "enonce": r"Quelle est la fréquence des archers qui ont mis leurs $10$ flèches dans le cœur de la cible ?",
            "choix": [
                r"$28\ \%$",
                r"$7\ \%$",
                r"$70\ \%$",
                r"$10\ \%$",
            ],
            "bonne": 0,
            "explication": r"""1. **Lire l'effectif de la valeur $10$** : $7$ archers (figure).
2. **Diviser par l'effectif total** : $\dfrac{7}{25} = 0{,}28$.
3. **Écrire en pourcentage** : $0{,}28 = \dfrac{28}{100}$, soit $28\ \%$.

::: resultat
La fréquence est $28\ \%$.
:::

::: attention Erreur fréquente
Recopier l'effectif comme un pourcentage ($7\ \%$) : une fréquence compare l'effectif à l'effectif total, ici $25$ et non $100$.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La moyenne du club",
            "partie": _MOY,
            "enonce": r"Calculer le nombre moyen de flèches dans le cœur de la cible par archer.",
            "nature": "nombre",
            "reponses": ["8,6"],
            "acceptees": ["8,6", "8.6", "8,60"],
            "refusees": ["8", "43", "8,5"],
            "unite": "flèches",
            "placeholder": "un nombre de flèches",
            "explication": r"""1. **Multiplier chaque valeur par son effectif** : $6 \times 2 = 12$ ; $7 \times 3 = 21$ ; $8 \times 5 = 40$ ; $9 \times 8 = 72$ ; $10 \times 7 = 70$ (figure).
2. **Additionner les produits** : $12 + 21 + 40 + 72 + 70 = 215$ flèches.
3. **Diviser par l'effectif total** : $215 \div 25 = 8{,}6$.

::: resultat
La moyenne est de $8{,}6$ flèches par archer.
:::

::: attention Erreur fréquente
Oublier les effectifs : $\dfrac{6 + 7 + 8 + 9 + 10}{5} = 8$ compte chaque valeur une seule fois, comme s'il n'y avait qu'un archer par valeur.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "La médiane",
            "partie": _MED,
            "enonce": r"Quelle est la médiane de cette série ?",
            "choix": [
                r"$9$",
                r"$8$",
                r"$8{,}6$",
                r"$5$",
            ],
            "bonne": 0,
            "explication": r"""1. **Repérer le rang du milieu** : $N = 25$ est impair, la médiane est la valeur de rang $\dfrac{25 + 1}{2} = 13$ (figure).
2. **Cumuler les effectifs** : les $6$ occupent les rangs $1$ à $2$, les $7$ les rangs $3$ à $5$, les $8$ les rangs $6$ à $10$, les $9$ les rangs $11$ à $18$.
3. **Lire la valeur de rang $13$** : c'est un $9$.

::: resultat
La médiane est $9$ : au moins la moitié des archers ont mis $9$ flèches ou plus dans le cœur.
:::

::: attention Erreur fréquente
Prendre la valeur du milieu de la liste $6$ ; $7$ ; $8$ ; $9$ ; $10$ (soit $8$) : il faut tenir compte des effectifs, la série compte $25$ valeurs.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "L'étendue",
            "partie": _MED,
            "enonce": r"L'étendue de la série est $6$, car les effectifs vont de $2$ à $8$.",
            "reponse": False,
            "explication": r"""1. **Rappeler la définition** : l'étendue est l'écart entre la plus grande et la plus petite **valeur** de la série (figure).
2. **Repérer les valeurs extrêmes** : le meilleur archer a mis $10$ flèches dans le cœur, le moins bon $6$.
3. **Calculer** : $10 - 6 = 4$. L'étendue vaut $4$, pas $6$ : l'affirmation est fausse.

::: resultat
Faux : l'étendue vaut $10 - 6 = 4$ flèches.
:::

::: attention Erreur fréquente
Calculer l'étendue avec les effectifs ($8 - 2 = 6$) : elle se calcule avec les valeurs, ici des nombres de flèches.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Un secteur du diagramme circulaire",
            "partie": _DIA,
            "enonce": r"On représente la série par un diagramme circulaire. Quel est l'angle, en degrés, du secteur des archers qui ont mis leurs $10$ flèches dans le cœur ?",
            "nature": "nombre",
            "reponses": ["100,8"],
            "acceptees": ["100,8", "100.8"],
            "refusees": ["28", "7", "70", "252"],
            "unite": "°",
            "placeholder": "un angle en degrés",
            "explication": r"""1. **Rappeler la règle** : l'angle d'un secteur est proportionnel à l'effectif, angle $=$ fréquence $\times 360^\circ$ (figure).
2. **Utiliser la fréquence** : $7$ archers sur $25$, soit $\dfrac{7}{25} = 0{,}28$.
3. **Calculer** : $0{,}28 \times 360 = 100{,}8^\circ$ ; contrôle : un archer vaut $360 \div 25 = 14{,}4^\circ$, et $7 \times 14{,}4 = 100{,}8^\circ$.

::: resultat
Le secteur mesure $100{,}8^\circ$.
:::

::: attention Erreur fréquente
Prendre un degré par archer ($7^\circ$) ou par pourcentage ($28^\circ$) : le disque entier, $360^\circ$, représente les $25$ archers.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Lire le diagramme",
            "partie": _DIA,
            "enonce": r"Cocher les affirmations vraies.",
            "choix": [
                r"Le bâton de la valeur $9$ est le plus haut : $9$ est la valeur la plus fréquente.",
                r"Les archers qui ont mis au moins $9$ flèches dans le cœur représentent $60\ \%$ du club.",
                r"On peut relier le sommet des bâtons pour lire combien d'archers ont mis $8{,}5$ flèches dans le cœur.",
                r"Dans un diagramme circulaire, la valeur $6$ occuperait un secteur de $28{,}8^\circ$.",
                r"On pourrait graduer l'axe vertical à partir de $2$ pour mieux voir les différences.",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""1. **Lire les bâtons** : le plus haut est celui de $9$ ($8$ archers) ; au moins $9$ flèches : $8 + 7 = 15$ archers, et $\dfrac{15}{25} = 60\ \%$ (figure).
2. **Le secteur de la valeur $6$** : $2$ archers, soit $2 \times 14{,}4 = 28{,}8^\circ$.
3. **Les deux pièges** : un nombre de flèches est entier, on ne relie pas les bâtons ; l'axe vertical se gradue **à partir de $0$**, sinon les hauteurs ne sont plus proportionnelles aux effectifs.

::: resultat
Vraies : $9$ est la valeur la plus fréquente ; $60\ \%$ ont mis au moins $9$ flèches ; un secteur de $28{,}8^\circ$ pour la valeur $6$.
:::

::: attention Erreur fréquente
Couper l'axe vertical pour « mieux voir » : un bâton deux fois plus haut ne représenterait plus un effectif deux fois plus grand.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Comparer avec un autre club",
            "partie": _TAB,
            "enonce": r"Dans un club voisin, à la même épreuve, la moyenne est de $8{,}7$ flèches et l'étendue de $9$ flèches. Quelle conclusion est correcte ?",
            "choix": [
                r"Les moyennes sont très proches, mais notre club est bien plus régulier : étendue $4$ contre $9$.",
                r"Le club voisin est meilleur en tout, car sa moyenne est plus grande.",
                r"Les deux clubs sont identiques, car leurs moyennes sont presque égales.",
                r"Le club voisin est plus régulier, car son étendue est plus grande.",
            ],
            "bonne": 0,
            "explication": r"""1. **Comparer une position** : moyennes $8{,}6$ et $8{,}7$, presque égales (figure).
2. **Comparer une dispersion** : étendues $4$ et $9$ ; dans le club voisin, l'écart entre le meilleur et le moins bon archer atteint $9$ flèches, contre $4$ chez nous.
3. **Conclure** : niveaux moyens proches, mais notre club est bien plus homogène, plus régulier.

::: resultat
Moyennes très proches, mais notre club est plus régulier : étendue $4$ contre $9$.
:::

::: attention Erreur fréquente
Comparer deux séries avec la seule moyenne : il faut aussi regarder la dispersion (l'étendue).
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
