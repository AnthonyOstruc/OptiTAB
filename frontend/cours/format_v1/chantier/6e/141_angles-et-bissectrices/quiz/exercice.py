# -*- coding: utf-8 -*-
r"""Épreuve de synthèse du chapitre « Angles et bissectrices » (6e, notion 141).
De la 6e au CE1 : 2 quiz de cours puis cette épreuve (numéro 4). Autour du partage de pizzas pour la fête de la
classe : nommer l'angle d'une part, coupe droite (angle plat), comparer deux parts par superposition, construire une
part au rapporteur, parts égales d'un tour complet, deux coupes droites (angles opposés et supplémentaires), parts
coupées par leur bissectrice, dernière part d'une pizza.
Les huit questions couvrent les six parties du cours. Données différentes du cours, des exercices et de la fiche.
Tout est recalculé par verif_quiz.py.
"""
PARTIES = [
    "Qu'est-ce qu'un angle ?",
    "Comparer des angles",
    "Mesurer un angle",
    "Construire un angle de mesure donnée",
    "Angles adjacents, supplémentaires, opposés",
    "La bissectrice d'un angle",
]
_I, _II, _III, _IV, _V, _VI = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : les pizzas de la fête",
    "intro": "Une épreuve en 8 questions autour du partage de pizzas : nommer, comparer, mesurer et construire des angles, angles opposés et supplémentaires, bissectrice.",
    "duree": 15,
    "parties": PARTIES,
    "contexte": r"""Pour la fête de la classe, Inès partage de grandes pizzas rondes. Elle coupe toujours en ligne droite à partir du centre $O$ de la pizza.""",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "L'angle d'une part",
            "partie": _I,
            "enonce": r"La part colorée a pour sommet le centre $O$ ; ses bords droits arrivent aux points $J$ et $K$ de la croûte (figure). Comment nommer l'angle de cette part ?",
            "figure": "x1_enonce",
            "choix": [r"$\widehat{JOK}$", r"$\widehat{OJK}$", r"$\widehat{O}$", r"$\widehat{JKO}$"],
            "bonne": 0,
            "explication": r"""1. **Le sommet** : les deux bords de la part partent du centre $O$, c'est le sommet de l'angle (figure).
2. **Écrire** : un point sur chaque côté, $J$ et $K$, et le sommet au milieu : $\widehat{JOK}$.
3. **Éliminer** : $\widehat{OJK}$ et $\widehat{JKO}$ ont pour sommet $J$ et $K$ ; $\widehat{O}$ ne suffit pas, car plusieurs angles ont leur sommet en $O$.

::: resultat
L'angle de la part est $\widehat{JOK}$.
:::

::: attention Erreur fréquente
Écrire $\widehat{O}$ alors que plusieurs coupes partent de $O$ : on ne sait plus de quelle part on parle.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Une coupe droite",
            "partie": _III,
            "enonce": r"Inès fait une coupe droite qui traverse toute une pizza en passant par le centre $O$. De chaque côté de cette coupe, l'angle de sommet $O$ mesure $180^\circ$.",
            "reponse": True,
            "explication": r"""1. **La coupe** : elle part du centre dans deux directions opposées ; ses deux moitiés forment une droite (figure).
2. **L'angle plat** : deux côtés qui forment une droite font un angle plat, un demi-tour.
3. **La mesure** : un angle plat mesure $180^\circ$ ; la pizza est partagée en deux angles plats ($180^\circ + 180^\circ = 360^\circ$).

::: resultat
Vrai : de chaque côté, l'angle est plat et mesure $180^\circ$.
:::

::: attention Erreur fréquente
Penser qu'il n'y a pas d'angle quand les côtés sont alignés : c'est un angle plat de $180^\circ$.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Comparer deux parts",
            "partie": _II,
            "enonce": r"Pour comparer deux parts, Inès pose la part $1$ sur la part $2$, pointes l'une sur l'autre et un bord sur un bord (figure). Quelle conclusion est juste ?",
            "figure": "x3_enonce",
            "choix": [
                r"L'angle de la part $1$ est le plus grand",
                r"L'angle de la part $2$ est le plus grand",
                r"Les deux angles sont égaux",
                r"On ne peut pas comparer sans rapporteur",
            ],
            "bonne": 0,
            "explication": r"""1. **La superposition** : les deux sommets coïncident et un bord est commun ; on compare la position des deux autres bords (figure).
2. **Observer** : l'autre bord de la part $1$ dépasse à l'extérieur de la part $2$.
3. **Conclure** : l'ouverture de la part $1$ est plus grande ; la superposition suffit, sans rapporteur.

::: resultat
L'angle de la part $1$ est le plus grand.
:::

::: attention Erreur fréquente
Croire qu'il faut toujours mesurer : la superposition (ou un calque) permet de comparer deux angles sans rapporteur.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Construire une part",
            "partie": _IV,
            "enonce": r"Pour tracer une part de $71^\circ$, Inès trace le bord $[Ou)$, puis pose le rapporteur : centre sur $O$, zéro sur $[Ou)$. Où doit-elle marquer la croix ?",
            "choix": [
                r"À $71$ sur la graduation qui part de $0$ sur $[Ou)$",
                r"À $71$ sur l'autre graduation",
                r"À $109$ sur la graduation qui part de $0$ sur $[Ou)$",
                r"À $19$ sur la graduation qui part de $0$ sur $[Ou)$",
            ],
            "bonne": 0,
            "explication": r"""1. **La bonne graduation** : on lit toujours la graduation qui part de $0$ sur le côté déjà tracé, ici $[Ou)$ (figure).
2. **La croix** : on la marque à $71$ sur cette graduation, puis on trace le second bord par la croix.
3. **Contrôler** : $71^\circ$ est entre $0^\circ$ et $90^\circ$, la part doit être un angle aigu.

::: resultat
La croix se marque à $71$ sur la graduation qui part de $0$ sur $[Ou)$.
:::

::: attention Erreur fréquente
Marquer $71$ sur l'autre graduation : on obtiendrait un angle obtus de $180^\circ - 71^\circ = 109^\circ$.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Des parts égales",
            "partie": _III,
            "enonce": r"Inès partage une très grande pizza en $20$ parts égales, toutes de sommet $O$. Combien mesure l'angle de chaque part ?",
            "nature": "nombre",
            "reponses": ["18"],
            "acceptees": ["18"],
            "refusees": ["9", "340", "20", "1,8"],
            "placeholder": "mesure",
            "unite": "°",
            "explication": r"""1. **Le tour complet** : autour du centre, les parts font un tour complet, un angle plein de $360^\circ$ (figure).
2. **Partager** : les $20$ parts sont égales, donc chaque angle mesure $360^\circ \div 20$.
3. **Calculer** : $360 \div 20 = 18$ ; contrôle : $20 \times 18 = 360$.

::: resultat
Chaque part a un angle de $18^\circ$.
:::

::: attention Erreur fréquente
Partager $180^\circ$ au lieu de $360^\circ$ ($9^\circ$) : les parts font le tour complet de la pizza, pas un demi-tour.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Deux coupes droites",
            "partie": _V,
            "enonce": r"Inès fait deux coupes droites qui passent par $O$ : l'une de $C$ à $L$, l'autre de $D$ à $N$, avec $\widehat{COD} = 76^\circ$ (figure). Cocher les affirmations justes.",
            "figure": "x6_enonce",
            "choix": [
                r"$\widehat{LON} = 76^\circ$",
                r"$\widehat{DOL} = 104^\circ$",
                r"Les quatre angles autour de $O$ font en tout $360^\circ$",
                r"$\widehat{COD}$ et $\widehat{LON}$ sont adjacents",
                r"$\widehat{NOC} = 76^\circ$",
            ],
            "bonnes": [0, 1, 2],
            "explication": r"""1. **Opposés par le sommet** : $\widehat{COD}$ et $\widehat{LON}$ ont leurs côtés dans le prolongement l'un de l'autre, donc $\widehat{LON} = 76^\circ$ (figure).
2. **Supplémentaires** : $C$, $O$, $L$ sont alignés, donc $\widehat{DOL} = 180^\circ - 76^\circ = 104^\circ$ ; son opposé $\widehat{NOC}$ mesure aussi $104^\circ$.
3. **Le tour** : $76 + 104 + 76 + 104 = 360$ ; $\widehat{COD}$ et $\widehat{LON}$ n'ont aucun côté commun, ils ne sont pas adjacents.

::: resultat
Justes : $\widehat{LON} = 76^\circ$ ; $\widehat{DOL} = 104^\circ$ ; les quatre angles font en tout $360^\circ$.
:::

::: attention Erreur fréquente
Donner $76^\circ$ à tous les angles : seuls les angles opposés par le sommet sont égaux ; deux angles voisins sont supplémentaires.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Deux bissectrices",
            "partie": _VI,
            "enonce": r"Une part a un angle de $136^\circ$. Inès la coupe en deux parts égales, puis coupe encore l'une de ces deux moitiés en deux parts égales. Combien mesure l'angle d'une des deux plus petites parts ?",
            "nature": "nombre",
            "reponses": ["34"],
            "acceptees": ["34"],
            "refusees": ["68", "272", "102", "17"],
            "placeholder": "mesure",
            "unite": "°",
            "explication": r"""1. **Première coupe** : couper en deux parts égales, c'est tracer la bissectrice ; chaque moitié mesure $136^\circ \div 2 = 68^\circ$ (figure).
2. **Deuxième coupe** : la bissectrice de l'une des moitiés la partage en $68^\circ \div 2 = 34^\circ$ et $34^\circ$.
3. **Contrôler** : $34 + 34 + 68 = 136$ ; les deux plus petites parts sont le quart de la part de départ.

::: resultat
Chacune des deux plus petites parts a un angle de $34^\circ$.
:::

::: attention Erreur fréquente
S'arrêter après la première coupe ($68^\circ$) : la moitié a été coupée une seconde fois.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "vf",
            "niveau": "Approfondissement",
            "theme": "La dernière part",
            "partie": _III,
            "enonce": r"Sur une autre pizza, Inès a déjà découpé trois parts de $96^\circ$, $122^\circ$ et $83^\circ$ ; ce qui reste forme la dernière part. L'angle de cette dernière part est obtus.",
            "reponse": False,
            "explication": r"""1. **Le tour complet** : les quatre parts font ensemble $360^\circ$ (figure).
2. **Calculer** : $96 + 122 + 83 = 301$, puis $360 - 301 = 59$ : la dernière part mesure $59^\circ$.
3. **La nature** : $59^\circ$ est entre $0^\circ$ et $90^\circ$, c'est un angle aigu.

::: resultat
Faux : la dernière part mesure $59^\circ$, c'est un angle aigu.
:::

::: attention Erreur fréquente
Retirer les parts de $180^\circ$ au lieu de $360^\circ$ : la pizza entière fait un tour complet.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
