# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Les molécules et les états de la matière » (PC 4e, notion 533).

Consigne du 2026-12-02 : un vrai exercice (une situation, questions enchaînées), 25 min.
L'atelier du chocolatier : Léo fait fondre 400 g de chocolat noir au bain-marie (courbe de chauffage sans palier :
20 °C à t = 0, 29 °C à 4 min, 34 °C à 10 min, 45 °C à 13 min), le verse dans des moules et le fait durcir au
réfrigérateur ; chocolat fondu 320 mL, solide 312 mL ; beurre de cacao « 100 % pur » (fond entre 30 et 36 °C),
menthol pur (fond à 43 °C). Les cinq parties du cours, dans l'ordre. Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Deux façons de regarder la matière",
    "Les trois états à l’échelle des molécules",
    "La température et l’agitation des molécules",
    "Les changements d’état expliqués par les molécules",
    "Corps pur et mélange",
]
_ECH, _ETATS, _AGIT, _CHANG, _PUR = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : l’atelier du chocolatier",
    "intro": "Une épreuve en 8 questions : molécules, états, agitation, changements d’état, masse et volume, corps pur ou mélange.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Léo, apprenti chocolatier, fait fondre $400$ g de chocolat noir au bain-marie : le bol de chocolat est posé sur une casserole d’eau chaude. Il relève la température du chocolat pendant le chauffage (figure). Il verse ensuite le chocolat fondu dans des moules, qu’il place au réfrigérateur.

Le chocolat noir contient surtout du beurre de cacao, du sucre (saccharose) et de la poudre de cacao.""",
    "contexte_figure": "x_courbe",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Les molécules du sucre",
            "partie": _ECH,
            "enonce": r"Le sucre utilisé par Léo est du saccharose pur. Que peut-on dire de ses molécules ?",
            "choix": [
                r"Elles sont toutes identiques.",
                r"Elles sont de plusieurs sortes.",
                r"Elles sont solides, car le sucre est solide.",
                r"On peut les voir avec un microscope optique.",
            ],
            "bonne": 0,
            "explication": r"""1. **Une espèce chimique pure** : le saccharose pur est formé d’une seule espèce chimique, donc de molécules toutes identiques (figure).
2. **L’état** : solide, liquide ou gaz décrit l’ensemble d’un très grand nombre de molécules, pas une molécule seule ; une molécule n’est pas « solide ».
3. **La taille** : les molécules sont beaucoup trop petites pour être vues, même au microscope optique.

::: resultat
Les molécules du saccharose pur sont toutes identiques.
:::

::: attention Erreur fréquente
Donner à une molécule les propriétés de l’objet : une molécule de sucre n’est ni solide, ni blanche, ni sucrée au toucher ; c’est l’ensemble des molécules qui forme le sucre solide.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "La tablette solide",
            "partie": _ETATS,
            "enonce": r"Affirmation : « Dans la tablette de chocolat solide, les molécules sont au contact les unes des autres et vibrent sur place. »",
            "reponse": True,
            "explication": r"""1. **Le solide** : la tablette garde sa forme et son volume ; ses molécules sont au contact et rangées (figure).
2. **Le mouvement** : les molécules ne sont jamais immobiles ; dans un solide, elles restent à leur place et vibrent sur place.
3. **La conclusion** : au contact, rangées et vibrant sur place, c’est bien la description d’un solide ; l’affirmation est vraie.

::: resultat
Vrai : au contact et vibrant sur place.
:::

::: attention Erreur fréquente
Croire que les molécules d’un solide sont immobiles : elles vibrent, d’autant plus que la température est élevée.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "L’odeur du chocolat chaud",
            "partie": _AGIT,
            "enonce": r"Pendant le chauffage, l’odeur du chocolat se répand dans l’atelier bien plus vite que lorsque la tablette est froide. Pourquoi ?",
            "choix": [
                r"Les molécules odorantes, plus agitées, se déplacent plus vite dans l’air.",
                r"Le chauffage fabrique de nouvelles sortes de molécules odorantes.",
                r"Les molécules odorantes grossissent en chauffant et se remarquent davantage.",
                r"L’air chaud ne contient plus de molécules et laisse passer l’odeur.",
            ],
            "bonne": 0,
            "explication": r"""1. **La diffusion** : des molécules odorantes passent à l’état gazeux et se déplacent dans toutes les directions, en heurtant sans cesse les molécules de l’air (figure).
2. **La température** : plus la température est élevée, plus les molécules sont agitées ; elles se déplacent plus vite.
3. **La conclusion** : l’odeur du chocolat chaud se répand plus vite ; les molécules ne changent ni de taille ni de nature, et l’air chaud contient toujours des molécules.

::: resultat
Les molécules odorantes, plus agitées, se déplacent plus vite.
:::

::: attention Erreur fréquente
Penser que le chauffage fait grossir les molécules : il change seulement leur vitesse, pas leur taille.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La masse après solidification",
            "partie": _CHANG,
            "enonce": r"Le chocolat fondu ($400$ g) occupe $320$ mL. Une fois solide, dans les moules, il n’occupe plus que $312$ mL. Rien n’a été perdu. Quelle est alors la masse du chocolat, en grammes ?",
            "nature": "nombre",
            "reponses": ["400"],
            "acceptees": ["400", "400,0"],
            "refusees": ["390", "312", "392"],
            "unite": "g",
            "placeholder": "masse en g",
            "explication": r"""1. **Le changement d’état** : le chocolat liquide devient solide, c’est une solidification ; les molécules restent les mêmes et en même nombre (figure).
2. **La masse** : puisque les molécules sont les mêmes et en même nombre, la masse se conserve : $400$ g.
3. **Le volume** : seul le volume change, de $320$ mL à $312$ mL, car les molécules se rapprochent.

::: resultat
La masse du chocolat solide est $400$ g.
:::

::: attention Erreur fréquente
Faire diminuer la masse comme le volume ($400 \times \dfrac{312}{320} = 390$ g) : lors d’un changement d’état, le volume change, la masse ne change pas.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "associer",
            "niveau": "Entraînement",
            "theme": "Les changements d’état de l’atelier",
            "partie": _CHANG,
            "enonce": r"Associer chaque situation de l’atelier au changement d’état qu’elle montre.",
            "gauche": [
                r"Le chocolat fond au bain-marie.",
                r"Le chocolat durcit au réfrigérateur.",
                r"Le niveau d’eau de la casserole baisse lentement.",
                r"Des gouttelettes d’eau se forment sous le couvercle froid posé à côté.",
            ],
            "droite": [r"fusion", r"solidification", r"vaporisation", r"liquéfaction"],
            "explication": r"""1. **Le chocolat** : solide → liquide au bain-marie, c’est une fusion (il faut chauffer) ; liquide → solide au réfrigérateur, c’est une solidification (il faut refroidir) (figure).
2. **L’eau de la casserole** : une partie de l’eau liquide passe à l’état gazeux, le niveau baisse : c’est une vaporisation, ici une évaporation lente.
3. **Le couvercle froid** : la vapeur d’eau, invisible, redevient liquide à son contact : c’est une liquéfaction.

::: resultat
Fond : fusion ; durcit : solidification ; le niveau baisse : vaporisation ; gouttelettes : liquéfaction.
:::

::: attention Erreur fréquente
Appeler « condensation » la formation des gouttelettes : la condensation est le passage gaz → solide ; gaz → liquide, c’est la liquéfaction.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Le chocolat se rétracte",
            "partie": _CHANG,
            "enonce": r"En durcissant, le chocolat passe de $320$ mL à $312$ mL : il se rétracte, ce qui permet de le démouler facilement. Cocher les affirmations vraies.",
            "choix": [
                r"Le chocolat se comporte comme l’eau, dont le volume augmente en gelant.",
                r"Le volume du chocolat diminue de $8$ mL.",
                r"Le nombre de molécules dans les moules ne change pas.",
                r"Dans le chocolat solide, les molécules sont plus petites.",
                r"En faisant geler $320$ mL d’eau, on obtiendrait environ $349$ mL de glace.",
            ],
            "bonnes": [1, 2, 4],
            "explication": r"""1. **Le volume** : $320 - 312 = 8$ mL, il diminue (vrai) ; c’est le cas général, le contraire de l’eau, qui gonfle en gelant (faux) (figure).
2. **Les molécules** : ce sont les mêmes, en même nombre (vrai) ; elles ne rétrécissent pas, elles se rapprochent et se rangent (faux pour « plus petites »).
3. **L’eau** : $1$ L d’eau liquide donne environ $1{,}09$ L de glace, donc $320 \times 1{,}09 \approx 349$ mL de glace (vrai).

::: resultat
Vraies : le volume diminue de $8$ mL ; le nombre de molécules ne change pas ; $320$ mL d’eau donnent environ $349$ mL de glace.
:::

::: attention Erreur fréquente
Expliquer un changement de volume par des molécules qui grossissent ou rétrécissent : c’est l’écartement des molécules qui change.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Lire la courbe de chauffage",
            "partie": _PUR,
            "enonce": r"Que peut-on conclure de la courbe de chauffage du chocolat (figure du contexte) ?",
            "choix": [
                r"Le chocolat est un mélange : sa température monte pendant toute la fusion, sans palier.",
                r"Le chocolat est un corps pur qui fond à $34$ °C.",
                r"Le chocolat est un corps pur, car il finit par fondre entièrement.",
                r"On ne peut rien conclure, car on a chauffé pendant toute l’expérience.",
            ],
            "bonne": 0,
            "explication": r"""1. **Chercher un palier** : la courbe monte moins vite entre $4$ et $10$ min, de $29$ °C à $34$ °C, mais elle n’a aucune partie horizontale (figure).
2. **La règle** : pendant le changement d’état d’un corps pur, la température reste constante (palier) ; pour un mélange, elle continue de varier.
3. **La conclusion** : pas de palier, donc le chocolat est un mélange ; c’est cohérent avec sa composition (beurre de cacao, sucre, poudre de cacao).

::: resultat
Le chocolat est un mélange : pas de palier pendant sa fusion.
:::

::: attention Erreur fréquente
Prendre une partie de la courbe qui monte moins vite pour un palier : un palier est horizontal, la température ne change pas du tout.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "« Pur » ou corps pur ?",
            "partie": _PUR,
            "enonce": r"Léo dispose d’un bloc de beurre de cacao étiqueté « $100$ % pur », qui fond progressivement entre $30$ °C et $36$ °C, et de cristaux de menthol pur, dont la température reste à $43$ °C pendant toute la fusion. Lequel est un corps pur au sens du chimiste ?",
            "choix": [
                r"Le menthol seulement.",
                r"Le beurre de cacao seulement, car son étiquette dit « pur ».",
                r"Les deux.",
                r"Aucun des deux.",
            ],
            "bonne": 0,
            "explication": r"""1. **Le menthol** : sa température reste constante à $43$ °C pendant la fusion : il y a un palier, c’est un corps pur (figure).
2. **Le beurre de cacao** : il fond entre $30$ °C et $36$ °C, sa température varie pendant la fusion : pas de palier, c’est un mélange de plusieurs espèces chimiques.
3. **L’étiquette** : « $100$ % pur » veut dire « sans rien d’ajouté » dans la vie courante, pas « une seule espèce chimique ».

::: resultat
Seul le menthol est un corps pur.
:::

::: attention Erreur fréquente
Confondre « pur » au sens de la vie courante et « corps pur » au sens du chimiste : seul le palier de température permet de conclure.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
