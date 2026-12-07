# -*- coding: utf-8 -*-
r"""Épreuve de synthèse du chapitre « Sources de lumière et propagation » (physique-chimie 5e, notion 561).

Consigne du 2026-12-05 : en 5e, 2 quiz de cours + l'épreuve (8 questions, 25 min, parties dans l'ordre du cours).
La veillée au camping (figure x_contexte) : plan vu de dessus avec le feu de camp, un camping-car opaque, la tente et
quatre campeurs ; qui voit les flammes est calculé par alignement (verif_quiz.py).
"""
PARTIES = [
    "Sources primaires et objets diffusants",
    "Comment voit-on un objet ?",
    "La lumière se propage en ligne droite",
    "Rayon et faisceau",
    "Transparent, translucide, opaque",
    "Les erreurs à éviter",
]
_SRC, _VOI, _DRO, _RAY, _MAT, _ERR = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la veillée au camping",
    "intro": "Une épreuve en 8 questions : reconnaître une source de lumière, décrire le trajet de la lumière, utiliser la propagation en ligne droite, représenter un faisceau, classer des matériaux et corriger des erreurs classiques.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Le soir, au camping, Nina, Bilal, Côme et Lisa se retrouvent autour du feu de camp (plan vu de dessus). La Lune et les étoiles brillent dans le ciel ; Lisa a laissé une lampe allumée dans la tente ; Bilal porte une lampe frontale. Un camping-car blanc, opaque et plus haut que les campeurs, est garé près du feu.""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "La source primaire du camping",
            "partie": _SRC,
            "enonce": r"Parmi ces objets du camping, lequel est une source primaire de lumière ?",
            "choix": [r"Le feu de camp", r"La Lune", r"La toile de la tente", r"La pancarte blanche de l’accueil"],
            "bonne": 0,
            "explication": r"""1. **La définition** : une source primaire produit sa propre lumière ; un objet diffusant renvoie la lumière qu’il reçoit (figure).
2. **Examiner chaque objet** : la Lune renvoie la lumière du Soleil ; la toile laisse passer la lumière de la lampe de Lisa ; la pancarte renvoie la lumière du feu ou des lampes.
3. **Conclure** : les flammes du feu produisent leur lumière ; on obtient le feu de camp.

::: resultat
Le feu de camp est une source primaire de lumière.
:::

::: attention Erreur fréquente
Choisir la toile de la tente parce qu’elle paraît lumineuse : elle ne produit rien, elle laisse seulement passer la lumière de la lampe placée dedans.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Pourquoi Bilal voit la Lune",
            "partie": _VOI,
            "enonce": r"Bilal regarde la Lune. Il affirme : « Je vois la Lune parce qu’une partie de la lumière du Soleil, renvoyée par la Lune, entre dans mes yeux. »",
            "reponse": True,
            "explication": r"""1. **La source** : la Lune ne produit pas de lumière ; elle est éclairée par le Soleil (figure).
2. **L’objet diffusant** : la Lune renvoie une partie de cette lumière dans toutes les directions, en particulier vers la Terre.
3. **L’œil** : une partie de cette lumière entre dans les yeux de Bilal ; on obtient la chaîne Soleil $\to$ Lune $\to$ œil : Bilal a raison.

::: resultat
Vrai : la lumière du Soleil, renvoyée par la Lune, entre dans les yeux de Bilal.
:::

::: attention Erreur fréquente
Penser que la Lune brille d’elle-même parce qu’on la voit la nuit : c’est le Soleil, sous l’horizon pour Bilal, qui l’éclaire.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "La pancarte dans le faisceau",
            "partie": _VOI,
            "enonce": r"Grâce à la lampe frontale de Bilal, Nina lit la pancarte « Accueil » du camping. Quel est le trajet de la lumière ?",
            "choix": [r"Lampe frontale $\to$ pancarte $\to$ œil de Nina", r"Œil de Nina $\to$ pancarte",
                      r"Pancarte $\to$ lampe frontale $\to$ œil de Nina", r"Œil de Nina $\to$ lampe frontale $\to$ pancarte"],
            "bonne": 0,
            "explication": r"""1. **Le départ** : la lumière part toujours d’une source primaire ; ici, la lampe frontale allumée de Bilal (figure).
2. **L’objet éclairé** : la pancarte reçoit cette lumière et en renvoie une partie dans toutes les directions.
3. **L’arrivée** : une partie de la lumière renvoyée entre dans l’œil de Nina ; on obtient lampe frontale $\to$ pancarte $\to$ œil de Nina.

::: resultat
Le trajet est : lampe frontale $\to$ pancarte $\to$ œil de Nina.
:::

::: attention Erreur fréquente
Faire partir la lumière de l’œil de Nina : l’œil reçoit la lumière, il n’en envoie pas.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Qui voit les flammes ?",
            "partie": _DRO,
            "enonce": r"Sur le plan, combien des quatre campeurs voient les flammes du feu de camp ?",
            "nature": "nombre",
            "reponses": ["2"],
            "acceptees": ["2"],
            "refusees": ["4", "3", "1"],
            "placeholder": "nombre de campeurs",
            "explication": r"""1. **En ligne droite** : la lumière des flammes se propage en ligne droite ; on relie à la règle le feu à chaque campeur (figure).
2. **L’obstacle** : les segments vers Nina et vers Lisa traversent le camping-car, opaque et plus haut qu’eux : la lumière est arrêtée ; ceux vers Bilal et Côme passent à côté.
3. **Compter** : on obtient $2$ campeurs qui voient les flammes, Bilal et Côme.

::: resultat
$2$ campeurs voient les flammes : Bilal et Côme.
:::

::: attention Erreur fréquente
Croire que la lumière contourne le camping-car pour atteindre Nina ou Lisa : elle ne change pas de direction, elle va en ligne droite.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Le faisceau de la lampe frontale",
            "partie": _RAY,
            "enonce": r"Sur un schéma, comment représenter toute la lumière qui sort de la lampe frontale de Bilal ?",
            "choix": [r"Par plusieurs rayons qui s’écartent", r"Par un seul rayon", r"Par plusieurs rayons parallèles",
                      r"Par des rayons qui partent des yeux de Bilal"],
            "bonne": 0,
            "explication": r"""1. **Un faisceau** : la lampe frontale envoie un ensemble de rayons : c’est un faisceau (figure).
2. **Sa forme** : la zone éclairée s’élargit quand on s’éloigne de la lampe : les rayons s’écartent.
3. **Le dessin** : chaque rayon est une droite tracée à la règle, avec une flèche ; on obtient un faisceau divergent, représenté par plusieurs rayons qui s’écartent.

::: resultat
On représente la lumière de la lampe frontale par plusieurs rayons qui s’écartent : un faisceau divergent.
:::

::: attention Erreur fréquente
Tracer un seul rayon : on le fait seulement pour un faisceau très fin, comme celui d’un laser.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Les matériaux du camping-car",
            "partie": _MAT,
            "enonce": r"Le camping-car a une carrosserie blanche et une vitre propre. Cocher toutes les affirmations justes.",
            "choix": [
                r"La vitre propre du camping-car est transparente : on voit nettement à travers.",
                r"Le camping-car est opaque parce qu’il est peint en blanc.",
                r"La carrosserie du camping-car est opaque : la lumière du feu ne la traverse pas.",
                r"Un matériau translucide ne laisse passer aucune lumière.",
                r"Si l’on accroche une épaisse couverture devant la vitre, la lumière ne passe plus.",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""1. **La vitre** : la lumière la traverse et l’on voit net à travers : elle est transparente (figure).
2. **La carrosserie** : la lumière ne la traverse pas : elle est opaque, et sa couleur blanche n’y change rien ; une épaisse couverture, opaque elle aussi, arrête la lumière devant la vitre.
3. **Le piège** : un matériau translucide laisse passer la lumière, mais on voit flou à travers ; on obtient trois affirmations justes.

::: resultat
Vraies : la vitre propre est transparente ; la carrosserie est opaque, la lumière du feu ne la traverse pas ; une épaisse couverture devant la vitre arrête la lumière.
:::

::: attention Erreur fréquente
Lier opaque et couleur sombre : un objet blanc peut être opaque, comme la carrosserie blanche du camping-car.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "La toile de la tente",
            "partie": _ERR,
            "enonce": r"Nina dit : « Je vois la lueur de la lampe de Lisa à travers la toile de la tente, mais pas les objets à l’intérieur ; la toile est donc transparente. » Comment corriger Nina ?",
            "choix": [r"La toile est translucide : la lumière passe, mais on ne voit pas net à travers.",
                      r"La toile est opaque : la lumière ne la traverse pas.",
                      r"La toile est une source primaire : c’est elle qui produit la lueur.",
                      r"Nina a raison : tout matériau qui laisse passer la lumière est transparent."],
            "bonne": 0,
            "explication": r"""1. **Ce que voit Nina** : une lueur passe à travers la toile, mais les objets de la tente restent invisibles (figure).
2. **Les définitions** : transparent, on voit net à travers ; translucide, la lumière passe mais on voit flou ; opaque, la lumière ne passe pas.
3. **Conclure** : la lumière passe sans que l’on voie net : on obtient une toile translucide, pas transparente.

::: resultat
La toile est translucide : la lumière passe, mais on ne voit pas net à travers.
:::

::: attention Erreur fréquente
Confondre translucide et transparent : les deux laissent passer la lumière, mais seul un matériau transparent permet de voir net à travers.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "vf",
            "niveau": "Approfondissement",
            "theme": "Étoiles et Lune",
            "partie": _ERR,
            "enonce": r"Côme affirme : « La Lune et les étoiles sont toutes des sources primaires, puisqu’elles brillent toutes la nuit au-dessus du camping. »",
            "reponse": False,
            "explication": r"""1. **Les étoiles** : comme le Soleil, elles produisent leur propre lumière ; ce sont des sources primaires (figure).
2. **La Lune** : elle ne produit pas de lumière ; elle renvoie celle du Soleil : c’est un objet diffusant.
3. **Conclure** : briller dans le ciel ne suffit pas ; on obtient une affirmation fausse, car la Lune n’est pas une source primaire : Côme se trompe.

::: resultat
Faux : les étoiles sont des sources primaires, mais la Lune est un objet diffusant.
:::

::: attention Erreur fréquente
Classer la Lune parmi les sources primaires parce qu’elle paraît très lumineuse : elle ne fait que renvoyer la lumière du Soleil.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
