# -*- coding: utf-8 -*-
r"""Épreuve de synthèse du chapitre « Solides et patrons » (6e, notion 146).
De la 6e au CE1 : 2 quiz de cours puis cette épreuve (numéro 4). Un atelier d'emballages en carton : un étui en forme
de prisme droit à base triangulaire, une boîte cubique et une barquette sans couvercle. Reconnaître le prisme, compter
ses faces et ses arêtes, plier un patron de cube (coins qui se rejoignent, aire, faux patron), patron et étiquette de
la barquette.
Les huit questions couvrent les quatre parties du cours. Données différentes du cours, des exercices et de la fiche.
Tout est recalculé par verif_quiz.py.
"""
PARTIES = [
    "Les solides usuels",
    "Faces, arêtes, sommets",
    "Patrons d'un cube",
    "Patrons d'un pavé droit",
]
_I, _II, _III, _IV = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : l'atelier des emballages",
    "intro": "Une épreuve en 8 questions sur des emballages en carton : reconnaître un solide, compter faces et arêtes, plier des patrons de cube, calculer l'aire d'un patron.",
    "duree": 15,
    "parties": PARTIES,
    "contexte": r"""Dans un atelier, on fabrique trois emballages en carton : un étui en forme de prisme droit, long de $21\ \text{cm}$, dont les deux bases sont des triangles équilatéraux de $5{,}5\ \text{cm}$ de côté ; une boîte cubique de $7\ \text{cm}$ d'arête ; une barquette sans couvercle en forme de pavé droit, de $13\ \text{cm}$ de long, $9\ \text{cm}$ de large et $5\ \text{cm}$ de haut.""",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "La forme de l'étui",
            "partie": _I,
            "enonce": r"Pourquoi l'étui est-il un prisme droit, et non une pyramide ?",
            "choix": [r"Il a deux bases triangulaires identiques, face à face, reliées par des rectangles",
                      r"Il a une pointe où se rejoignent toutes ses faces",
                      r"Il a une surface courbe qui lui permet de rouler",
                      r"Toutes ses faces sont des carrés identiques"],
            "bonne": 0,
            "explication": r"""1. **Le prisme droit** : il a deux bases identiques, face à face, reliées par des faces rectangulaires (figure).
2. **L'étui** : ses deux bases sont des triangles équilatéraux de $5{,}5\ \text{cm}$ de côté, l'une devant, l'autre au bout des $21\ \text{cm}$ ; les trois autres faces sont des rectangles.
3. **La pyramide** : elle n'a qu'une base, et ses faces triangulaires se rejoignent en une pointe ; l'étui n'a pas de pointe.

::: resultat
L'étui a deux bases triangulaires identiques face à face, reliées par des rectangles : c'est un prisme droit.
:::

::: attention Erreur fréquente
Le prendre pour une pyramide à cause des triangles : une pyramide n'a qu'une base, et ses faces latérales se rejoignent en une pointe.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Les faces de l'étui",
            "partie": _II,
            "enonce": r"L'étui a $5$ faces : $2$ triangles et $3$ rectangles.",
            "reponse": True,
            "explication": r"""1. **Les bases** : $2$ triangles, l'un devant, l'autre au fond (figure).
2. **Les faces latérales** : une par côté du triangle, soit $3$ rectangles de $21\ \text{cm}$ sur $5{,}5\ \text{cm}$.
3. **Le total** : $2 + 3 = 5$ faces.

::: resultat
Vrai : l'étui a $5$ faces, $2$ triangles et $3$ rectangles.
:::

::: attention Erreur fréquente
Ne compter que les faces que l'on voit sur le dessin : les faces cachées, derrière ou dessous, existent aussi.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Du ruban sur les arêtes",
            "partie": _II,
            "enonce": r"On colle un ruban adhésif sur toutes les arêtes de l'étui, sans chevauchement. Quelle longueur de ruban faut-il ?",
            "nature": "nombre",
            "reponses": ["96"],
            "acceptees": ["96"],
            "refusees": ["79,5", "189"],
            "placeholder": "longueur",
            "unite": "cm",
            "explication": r"""1. **Compter par étages** : chaque base triangulaire a $3$ arêtes de $5{,}5\ \text{cm}$, soit $6$ arêtes de $5{,}5\ \text{cm}$ en tout ; $3$ arêtes de $21\ \text{cm}$ relient les deux bases (figure).
2. **Les deux longueurs** : $6 \times 5{,}5 = 33$ et $3 \times 21 = 63$.
3. **Additionner** : $33 + 63 = 96$.

::: resultat
Il faut $96\ \text{cm}$ de ruban.
:::

::: attention Erreur fréquente
Oublier la base du fond et trouver $63 + 16{,}5 = 79{,}5\ \text{cm}$ : elle est cachée, mais ses $3$ arêtes existent.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Deux coins qui se rejoignent",
            "partie": _III,
            "enonce": r"Voici un patron de la boîte cubique. Au pliage, quel point vient se coller sur le point $R$ ?",
            "figure": "x4_enonce",
            "choix": [r"Le point $T$", r"Le point $N$", r"Le point $P$", r"Le point $M$"],
            "bonne": 0,
            "explication": r"""1. **Le coin rentrant** : autour du point $N$, trois carrés se touchent ; le quatrième manque (figure).
2. **Plier** : on replie l'un vers l'autre les deux carrés en vert ; leurs côtés libres $[NR]$ et $[NT]$ se collent et forment une même arête du cube.
3. **Les extrémités** : $NR = NT$, car ce sont des côtés de carrés identiques ; en se collant, $R$ arrive exactement sur $T$.

::: resultat
Le point $R$ vient se coller sur le point $T$.
:::

::: attention Erreur fréquente
Choisir $N$, le point le plus proche de $R$ : $N$ est l'autre bout du côté $[NR]$, il reste à sa place.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Le carton de la boîte cubique",
            "partie": _III,
            "enonce": r"Quelle est l'aire du patron de la boîte cubique ?",
            "nature": "nombre",
            "reponses": ["294"],
            "acceptees": ["294"],
            "refusees": ["49", "196", "343"],
            "placeholder": "aire",
            "unite": "cm²",
            "explication": r"""1. **Les faces** : un cube a $6$ faces, des carrés identiques de $7\ \text{cm}$ de côté (figure).
2. **Une face** : $7 \times 7 = 49\ \text{cm}^2$.
3. **Le patron** : $6 \times 49 = 294\ \text{cm}^2$.

::: resultat
L'aire du patron est $294\ \text{cm}^2$.
:::

::: attention Erreur fréquente
Ne compter que les $4$ faces du tour ($196\ \text{cm}^2$), en oubliant le dessus et le dessous.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "vf",
            "niveau": "Approfondissement",
            "theme": "Un faux patron",
            "partie": _III,
            "enonce": r"Pour une autre boîte cubique, un apprenti dessine cette figure de $6$ carrés. Elle n'a ni bloc de $4$ carrés, ni $5$ carrés alignés : c'est donc un patron de cube.",
            "figure": "x6_enonce",
            "reponse": False,
            "explication": r"""1. **Les tests rapides ne suffisent pas** : pas de bloc de $4$ carrés, pas de $5$ carrés alignés ; il faut encore plier en pensée (figure).
2. **Plier la bande** : les $4$ carrés alignés font le tour du cube ; les deux carrés de la bande qui portent un rabat sont séparés par un seul carré : ce sont des faces opposées.
3. **Les rabats** : posés du même côté de la bande, ils se replient tous les deux sur le dessus ; ils se superposent, et le dessous reste ouvert.

::: resultat
Faux : en pliant, deux carrés se superposent sur le dessus et le dessous manque ; ce n'est pas un patron de cube.
:::

::: attention Erreur fréquente
Conclure avec les seuls tests du bloc de $4$ carrés et des $5$ carrés alignés : il faut toujours vérifier en pliant en pensée.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Le patron de la barquette",
            "partie": _IV,
            "enonce": r"On dessine le patron de la barquette, qui n'a pas de couvercle. Cocher les affirmations justes.",
            "choix": [r"Le patron est formé de $5$ rectangles.",
                      r"Il faut $337\ \text{cm}^2$ de carton.",
                      r"Il faut $454\ \text{cm}^2$ de carton.",
                      r"Le fond mesure $13\ \text{cm}$ sur $9\ \text{cm}$.",
                      r"Les deux grands côtés mesurent $13\ \text{cm}$ sur $9\ \text{cm}$."],
            "bonnes": [0, 1, 3],
            "explication": r"""1. **Les faces** : sans couvercle, il reste le fond, de $13\ \text{cm}$ sur $9\ \text{cm}$, et $4$ côtés : $2$ de $13\ \text{cm}$ sur $5\ \text{cm}$ et $2$ de $9\ \text{cm}$ sur $5\ \text{cm}$ ; soit $5$ rectangles (figure).
2. **Les aires** : $13 \times 9 = 117$, $13 \times 5 = 65$ et $9 \times 5 = 45$.
3. **Le carton** : $117 + 2 \times 65 + 2 \times 45 = 117 + 130 + 90 = 337\ \text{cm}^2$. Avec un couvercle, il en faudrait $337 + 117 = 454\ \text{cm}^2$.

::: resultat
Justes : le patron est formé de $5$ rectangles ; il faut $337\ \text{cm}^2$ de carton ; le fond mesure $13\ \text{cm}$ sur $9\ \text{cm}$.
:::

::: attention Erreur fréquente
Calculer le carton d'un pavé fermé ($454\ \text{cm}^2$) : la barquette n'a pas de couvercle, elle n'a que $5$ faces.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "L'étiquette tout autour",
            "partie": _IV,
            "enonce": r"On colle une étiquette qui fait tout le tour de la barquette, sur ses quatre côtés, sans chevauchement. Quelle est l'aire de l'étiquette ?",
            "nature": "nombre",
            "reponses": ["220"],
            "acceptees": ["220"],
            "refusees": ["110", "337"],
            "placeholder": "aire",
            "unite": "cm²",
            "explication": r"""1. **Dérouler** : les quatre côtés forment une bande de $5\ \text{cm}$ de haut (figure).
2. **La longueur de la bande** : elle fait le tour de la barquette : $13 + 9 + 13 + 9 = 44\ \text{cm}$.
3. **L'aire** : $44 \times 5 = 220\ \text{cm}^2$.

::: resultat
L'étiquette a une aire de $220\ \text{cm}^2$.
:::

::: attention Erreur fréquente
Ne prendre qu'un grand côté et un petit côté ($13 + 9 = 22$, d'où $110\ \text{cm}^2$) : l'étiquette fait le tour complet.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
