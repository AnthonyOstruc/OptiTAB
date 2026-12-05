# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Actions mécaniques, forces et poids » (PC 4e, notion 541).

Consigne du 2026-12-02 : un vrai exercice (une situation, questions enchaînées), 25 min.
Sur un chantier, une grue tient immobile, au-dessus du sol, un bac de briques de 450 kg accroché à son crochet par
l'anneau A. P = 450 × 9,8 = 4 410 N ; flèche de 4,41 cm avec 1 cm pour 1 000 N ; sur la Lune 450 × 1,6 = 720 N ;
avec 30 briques de 3 kg en plus : 540 kg et 540 × 9,8 = 5 292 N, valeur de la force du crochet (bac immobile).
Six parties du cours, dans l'ordre (P0, P1, P2, P3, P3, P4, P5, P5). Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Les actions mécaniques",
    "Le diagramme objet-interactions",
    "Modéliser une action par une force",
    "Le poids",
    "Masse et poids : deux grandeurs différentes",
    "Un objet immobile posé sur un support",
]
_ACTIONS, _DOI, _FORCE, _POIDS, _MASSE, _IMMOBILE = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le bac de briques du chantier",
    "intro": "Une épreuve en 8 questions : type d’action, diagramme objet-interactions, caractéristiques d’une force, poids et représentation à l’échelle, masse et poids, objet immobile.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Sur un chantier, une grue soulève un bac rempli de briques, puis le tient immobile au-dessus du sol. Le bac est accroché au crochet de la grue par un anneau A, au milieu de son bord supérieur.
La masse du bac rempli est $m = 450$ kg. On prend $g = 9{,}8$ N/kg sur la Terre et on néglige l’action de l’air.""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Le crochet et le bac",
            "partie": _ACTIONS,
            "enonce": r"Le crochet de la grue tient le bac par son anneau A. Comment qualifier l’action du crochet sur le bac ?",
            "choix": [
                r"Une action de contact localisée.",
                r"Une action de contact répartie.",
                r"Une action à distance.",
                r"Ce n’est pas une action mécanique, car le bac ne bouge pas.",
            ],
            "bonne": 0,
            "explication": r"""1. **Le contact** : le crochet touche le bac ; c’est donc une action de contact, pas une action à distance (figure).
2. **Localisée ou répartie** : le crochet ne touche le bac qu’en un seul endroit, l’anneau A ; l’action est localisée en ce point.
3. **Un effet bien réel** : maintenir un objet immobile est l’un des effets d’une action mécanique ; sans le crochet, le bac tomberait.

::: resultat
Une action de contact localisée.
:::

::: attention Erreur fréquente
Penser qu’il n’y a pas d’action quand rien ne bouge : maintenir un objet immobile est aussi un effet d’une action mécanique.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Le diagramme du bac",
            "partie": _DOI,
            "enonce": r"Affirmation : « Dans le diagramme objet-interactions du bac suspendu, la Terre est reliée au bac par un trait en pointillés. »",
            "reponse": True,
            "explication": r"""1. **Les objets qui agissent** : le crochet, qui touche le bac, et la Terre, qui l’attire ; l’air est négligé (figure).
2. **Le type de trait** : un trait plein pour une action de contact, un trait en pointillés pour une action à distance.
3. **La conclusion** : la Terre attire le bac sans le toucher : elle est bien reliée par des pointillés. L’affirmation est vraie.

::: resultat
Vrai : la Terre agit à distance, son trait est en pointillés.
:::

::: attention Erreur fréquente
Oublier la Terre dans le diagramme : tout objet proche de la Terre est attiré par elle, même s’il est suspendu.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "associer",
            "niveau": "Entraînement",
            "theme": "La force du crochet",
            "partie": _FORCE,
            "enonce": r"On modélise l’action du crochet sur le bac par une force. Associer chacune de ses caractéristiques à sa description.",
            "gauche": [
                r"Point d’application",
                r"Direction",
                r"Sens",
                r"Unité de la valeur",
            ],
            "droite": [
                r"L’anneau A, où le crochet touche le bac",
                r"La verticale, celle du câble",
                r"Vers le haut",
                r"Le newton (N)",
            ],
            "explication": r"""1. **Le point d’application** : pour une action de contact localisée, c’est le point de contact : l’anneau A (figure).
2. **La direction et le sens** : le crochet tire le bac selon la verticale du câble, vers le haut.
3. **La valeur** : comme pour toute force, elle s’exprime en newtons (N).

::: resultat
Point d’application : l’anneau A ; direction : la verticale ; sens : vers le haut ; unité : le newton (N).
:::

::: attention Erreur fréquente
Placer le point d’application de cette force au centre de gravité G : c’est le point d’application du poids, pas celui de l’action du crochet.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Le poids du bac",
            "partie": _POIDS,
            "enonce": r"Calculer le poids $P$ du bac rempli de briques, sur la Terre.",
            "nature": "nombre",
            "reponses": ["4410"],
            "acceptees": ["4410", "4 410"],
            "refusees": ["450", "45,9"],
            "unite": "N",
            "placeholder": "poids en N",
            "explication": r"""1. **La relation** : $P = m \times g$, avec $m$ en kilogrammes et $g = 9{,}8$ N/kg sur la Terre (figure).
2. **La masse** : elle est déjà en kilogrammes : $m = 450$ kg.
3. **Le calcul** : $P = 450 \times 9{,}8 = 4~410$ N.

::: resultat
$P = 4~410$ N.
:::

::: attention Erreur fréquente
Répondre $450$ : c’est la masse, en kilogrammes ; le poids est une force et s’exprime en newtons.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Représenter le poids",
            "partie": _POIDS,
            "enonce": r"On représente le poids du bac avec l’échelle $1$ cm pour $1~000$ N. Quelle longueur doit avoir la flèche, en cm ?",
            "nature": "nombre",
            "reponses": ["4,41", "4,4"],
            "acceptees": ["4,41", "4,4"],
            "refusees": ["0,23", "4410", "441"],
            "unite": "cm",
            "placeholder": "longueur en cm",
            "explication": r"""1. **La règle** : longueur (cm) $=$ valeur (N) $\div$ nombre de newtons représentés par $1$ cm (figure).
2. **Le calcul** : $4~410 \div 1~000 = 4{,}41$ cm.
3. **Le tracé** : la flèche part du centre de gravité G du bac, verticale, vers le bas, et mesure environ $4{,}4$ cm.

::: resultat
Environ $4{,}4$ cm ($4{,}41$ cm).
:::

::: attention Erreur fréquente
Diviser dans le mauvais sens : $1~000 \div 4~410 \approx 0{,}23$ cm donnerait une flèche minuscule pour une force de plus de $4~000$ N.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Et sur la Lune ?",
            "partie": _MASSE,
            "enonce": r"On imagine le même bac transporté sur la Lune, où $g = 1{,}6$ N/kg. Cocher les affirmations vraies.",
            "choix": [
                r"Pour mesurer la masse du bac, on utilise une balance.",
                r"Le poids du bac s’exprime en kilogrammes.",
                r"Sur la Lune, la masse du bac serait toujours de $450$ kg.",
                r"Sur la Lune, le poids du bac serait toujours de $4~410$ N.",
                r"Sur la Lune, le poids du bac vaudrait $720$ N.",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""1. **Deux grandeurs** : la masse se mesure avec une balance, en kilogrammes (vrai) ; le poids est une force, en newtons (faux pour « en kilogrammes ») (figure).
2. **La masse** : c’est la quantité de matière ; elle ne dépend pas du lieu : toujours $450$ kg sur la Lune (vrai).
3. **Le poids** : il dépend de $g$ : $P = 450 \times 1{,}6 = 720$ N sur la Lune (vrai), et non plus $4~410$ N (faux).

::: resultat
Vraies : on mesure la masse avec une balance ; la masse reste $450$ kg sur la Lune ; le poids y vaut $720$ N.
:::

::: attention Erreur fréquente
Croire que la masse diminue sur la Lune : seule la valeur du poids change, car $g$ y est plus petit.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Trente briques de plus",
            "partie": _IMMOBILE,
            "enonce": r"Sur la Terre, on ajoute dans le bac $30$ briques de $3$ kg chacune. Le bac est de nouveau immobile, suspendu au crochet. Quelle est alors la valeur de la force exercée par le crochet sur le bac, en N ?",
            "nature": "nombre",
            "reponses": ["5292"],
            "acceptees": ["5292", "5 292"],
            "refusees": ["4410", "540", "882"],
            "unite": "N",
            "placeholder": "valeur en N",
            "explication": r"""1. **La nouvelle masse** : $30 \times 3 = 90$ kg de briques en plus, donc $m = 450 + 90 = 540$ kg (figure).
2. **Le nouveau poids** : $P = 540 \times 9{,}8 = 5~292$ N.
3. **Les forces se compensent** : le bac est immobile ; la force du crochet a la même direction que le poids, un sens opposé et la même valeur : $5~292$ N.

::: resultat
$5~292$ N.
:::

::: attention Erreur fréquente
Garder l’ancienne valeur $4~410$ N : le crochet compense le poids du bac tel qu’il est maintenant, briques ajoutées comprises.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Le bon schéma",
            "partie": _IMMOBILE,
            "enonce": r"Le bac est immobile. Quel schéma représente correctement les deux forces qui s’exercent sur lui (poids en rouge, force du crochet en bleu) ?",
            "figure": "x8_enonce",
            "choix": [
                r"Le schéma 1.",
                r"Le schéma 2.",
                r"Le schéma 3.",
                r"Le schéma 4.",
            ],
            "bonne": 2,
            "explication": r"""1. **Ce qu’il faut** : le poids part de G, vertical, vers le bas ; la force du crochet part de A, verticale, vers le haut ; immobile, le bac reçoit deux forces de même valeur, donc deux flèches de même longueur (figure).
2. **Les schémas faux** : dans le schéma 1, le poids part de A au lieu de G ; dans le schéma 2, la flèche du crochet est plus courte que celle du poids ; dans le schéma 4, le poids est penché au lieu d’être vertical.
3. **La conclusion** : seul le schéma 3 respecte les points d’application, les directions, les sens et l’égalité des longueurs.

::: resultat
Le schéma 3.
:::

::: attention Erreur fréquente
Faire partir le poids du point d’attache : le poids s’applique toujours au centre de gravité G de l’objet.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
