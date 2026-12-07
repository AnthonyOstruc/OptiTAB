# -*- coding: utf-8 -*-
r"""Épreuve de synthèse du chapitre « Les transformations chimiques » (physique-chimie 5e, notion 553).

Consigne du 2026-12-05 : en 5e, 2 quiz de cours + l'épreuve (8 questions, 25 min, parties dans l'ordre du cours).
Maëlys visite la forge d'Armand : charbon de bois (presque tout en carbone) qui brûle dans le foyer, soufflet qui envoie
de l'air sur les braises, barre de fer chauffée au rouge puis plongée dans un seau d'eau (nuage blanc de gouttelettes
d'eau : vaporisation puis liquéfaction, aucune nouvelle substance). Donnée : 2,5 kg de charbon brûlés par heure, forge
allumée 7 h, soit 17,5 kg. Six parties du cours, dans l'ordre (la combustion et les erreurs deux fois).
Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Reconnaître une transformation chimique",
    "Réactifs et produits",
    "La combustion du carbone",
    "Transformation chimique, changement d’état ou mélange ?",
    "Dans la vie courante",
    "Les erreurs à éviter",
]
_REC, _REA, _COM, _CLA, _VIE, _ERR = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la forge d’Armand",
    "intro": "Une épreuve en 8 questions : reconnaître une combustion, identifier le gaz produit, calculer une masse de charbon consommée, expliquer le rôle du soufflet, classer ce qu’on observe à la forge et corriger les erreurs classiques.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Pendant une sortie au village, Maëlys visite la forge d’Armand. Dans le foyer, Armand brûle du charbon de bois, presque entièrement fait de carbone ; avec un soufflet, il envoie de l’air sur les braises. Il chauffe une barre de fer jusqu’à ce qu’elle devienne rouge, la martèle, puis la plonge dans un seau d’eau froide : un nuage blanc s’élève en sifflant (figure). Donnée : la forge brûle environ $2{,}5$ kg de charbon de bois par heure.""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Les braises du foyer",
            "partie": _REC,
            "enonce": r"Dans le foyer, les braises rougeoient, dégagent de la chaleur, et le tas de charbon de bois diminue peu à peu. Que peut-on en conclure ?",
            "choix": [r"Le charbon de bois subit une transformation chimique : il est consommé et de nouvelles substances se forment.",
                      r"Le charbon de bois fond : c’est un changement d’état.",
                      r"Le charbon de bois se dissout dans l’air : c’est un mélange.",
                      r"Il ne se passe rien de chimique : le charbon de bois est seulement chauffé."],
            "bonne": 0,
            "explication": r"""1. **Observer** : les braises dégagent de la chaleur et de la lumière, et le charbon de bois diminue peu à peu (figure).
2. **Se demander s’il y a une nouvelle substance** : le charbon disparaît en formant un gaz et un peu de cendres, des substances qui n’existaient pas avant.
3. **Conclure** : c’est une transformation chimique, une combustion ; ce n’est ni une fusion ni une dissolution.

::: resultat
Le charbon de bois subit une transformation chimique : il est consommé et de nouvelles substances se forment.
:::

::: attention Erreur fréquente
Dire que le charbon « fond » parce qu’il diminue : il ne devient pas liquide, il brûle et se transforme en d’autres substances.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Le gaz de la cheminée",
            "partie": _REA,
            "enonce": r"Maëlys veut vérifier que le gaz qui s’échappe par la cheminée de la forge contient du dioxyde de carbone. Quel test peut-elle utiliser ?",
            "choix": [r"Faire barboter ce gaz dans de l’eau de chaux et regarder si elle se trouble.",
                      r"Mettre ce gaz au contact de sulfate de cuivre anhydre et regarder s’il bleuit.",
                      r"Regarder la couleur du gaz : s’il est gris, c’est du dioxyde de carbone.",
                      r"Faire passer ce gaz dans un verre d’eau : s’il fait des bulles, c’est du dioxyde de carbone."],
            "bonne": 0,
            "explication": r"""1. **Le test du dioxyde de carbone** : l’eau de chaux, limpide, se trouble au contact du dioxyde de carbone (figure).
2. **Écarter les autres tests** : le sulfate de cuivre anhydre détecte l’eau, pas le dioxyde de carbone ; la couleur et les bulles ne permettent pas de reconnaître un gaz.
3. **Conclure** : si l’eau de chaux se trouble, le gaz de la cheminée contient du dioxyde de carbone, un produit de la combustion.

::: resultat
Elle fait barboter le gaz dans de l’eau de chaux : si elle se trouble, il contient du dioxyde de carbone.
:::

::: attention Erreur fréquente
Confondre les deux tests : l’eau de chaux détecte le dioxyde de carbone ; le sulfate de cuivre anhydre détecte l’eau.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Le charbon de la journée",
            "partie": _COM,
            "enonce": r"Ce jour-là, la forge reste allumée pendant $7$ h. Quelle masse de charbon de bois est consommée par la combustion, en kg ?",
            "reponses": ["17,5"],
            "nature": "nombre",
            "unite": "kg",
            "acceptees": ["17,5", "17.5"],
            "refusees": ["9,5", "2,5", "2,8"],
            "explication": r"""1. **Proportionnalité** : la forge brûle $2{,}5$ kg de charbon de bois en $1$ h ; en $7$ h, elle en brûle $7$ fois plus (figure).
2. **Calculer** : $2{,}5 \times 7 = 17{,}5$ kg.
3. **Interpréter** : ce charbon, un réactif, est consommé ; il se transforme surtout en dioxyde de carbone, qui part par la cheminée.

::: resultat
La combustion consomme $17{,}5$ kg de charbon de bois.
:::

::: attention Erreur fréquente
Additionner $2{,}5 + 7 = 9{,}5$ : il faut multiplier la masse brûlée en $1$ h par le nombre d’heures.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "multi",
            "niveau": "Entraînement",
            "theme": "Le soufflet",
            "partie": _COM,
            "enonce": r"Quand Armand actionne le soufflet, les braises deviennent plus vives et plus lumineuses. Cocher toutes les affirmations justes.",
            "choix": [
                r"Le soufflet apporte davantage d’air, donc davantage de dioxygène.",
                r"Le dioxygène est un réactif de la combustion.",
                r"Le soufflet fait fondre le charbon de bois plus vite.",
                r"Le bilan de la combustion s’écrit : carbone $+$ dioxygène $\to$ dioxyde de carbone.",
                r"Le dioxygène est un produit de la combustion.",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""1. **Le rôle du soufflet** : il pousse de l’air sur les braises ; l’air contient du dioxygène (figure).
2. **Un réactif** : le dioxygène est consommé par la combustion ; plus il en arrive, plus le charbon brûle vivement.
3. **Le bilan** : carbone $+$ dioxygène $\to$ dioxyde de carbone ; le charbon ne fond pas, il brûle.

::: resultat
Vraies : le soufflet apporte davantage de dioxygène ; le dioxygène est un réactif ; le bilan est carbone $+$ dioxygène $\to$ dioxyde de carbone.
:::

::: attention Erreur fréquente
Prendre le dioxygène pour un produit : il est présent au départ et il est consommé, c’est un réactif.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "Le nuage blanc du seau",
            "partie": _CLA,
            "enonce": r"Armand explique : « Le nuage blanc au-dessus du seau, c’est de l’eau : l’eau chauffée par la barre s’est vaporisée, puis s’est refroidie en fines gouttelettes. Aucune nouvelle substance ne s’est formée. »",
            "reponse": True,
            "explication": r"""1. **Ce qui se passe** : au contact de la barre très chaude, de l’eau se vaporise ; dans l’air froid, la vapeur se liquéfie en fines gouttelettes qui forment le nuage blanc (figure).
2. **Classer** : l’eau passe de l’état liquide à l’état gazeux, puis de nouveau à l’état liquide : ce sont des changements d’état ; l’eau reste de l’eau.
3. **Conclure** : aucune nouvelle substance n’apparaît ; l’explication d’Armand est vraie.

::: resultat
Vrai : le nuage blanc est fait d’eau ; ce sont des changements d’état, pas une transformation chimique.
:::

::: attention Erreur fréquente
Voir une transformation chimique dans le sifflement et le nuage : il faut se demander si une nouvelle substance est apparue.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Peut-on revenir en arrière ?",
            "partie": _VIE,
            "enonce": r"À la forge, Maëlys observe plusieurs changements. Lequel ne peut pas être inversé simplement ?",
            "choix": [r"Le charbon de bois transformé en gaz et en cendres.",
                      r"La barre de fer rouge, qui redevient grise en refroidissant.",
                      r"L’eau vaporisée au-dessus du seau, qui redevient liquide dans l’air froid.",
                      r"La barre de fer tordue au marteau, qu’on peut redresser."],
            "bonne": 0,
            "explication": r"""1. **Les changements réversibles** : la barre qui refroidit, l’eau qui se vaporise puis se liquéfie et la barre tordue puis redressée restent du fer ou de l’eau (figure).
2. **La combustion** : le charbon de bois s’est transformé en dioxyde de carbone et en cendres ; ces nouvelles substances ne redeviennent pas du charbon.
3. **Conclure** : comme on ne peut pas « décuire » un œuf, on ne peut pas « débrûler » le charbon : beaucoup de transformations chimiques ne s’inversent pas.

::: resultat
Le charbon de bois transformé en gaz et en cendres : c’est une transformation chimique, impossible à inverser simplement.
:::

::: attention Erreur fréquente
Croire que tout changement s’inverse comme une fusion : une transformation chimique crée de nouvelles substances, souvent pour de bon.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "associer",
            "niveau": "Approfondissement",
            "theme": "Les notes de Maëlys",
            "partie": _ERR,
            "enonce": r"Dans ses notes, Maëlys a écrit quatre phrases fausses. Associer chacune à sa correction.",
            "gauche": [r"« Dans le foyer, le charbon de bois fond. »",
                       r"« Le dioxyde de carbone est un réactif de la combustion. »",
                       r"« L’eau de chaux devient du dioxyde de carbone. »",
                       r"« Le charbon brûlé a disparu sans rien former. »"],
            "droite": [r"Il brûle : c’est une transformation chimique.",
                       r"C’est un produit : il apparaît pendant la combustion.",
                       r"Elle se trouble au contact du dioxyde de carbone.",
                       r"La matière s’est transformée, surtout en dioxyde de carbone."],
            "explication": r"""1. **Brûler n’est pas fondre** : le charbon ne devient pas liquide ; il est consommé et de nouvelles substances se forment (figure).
2. **Réactifs et produits** : le carbone et le dioxygène sont consommés, ce sont les réactifs ; le dioxyde de carbone apparaît, c’est le produit. L’eau de chaux sert seulement à le détecter : elle se trouble.
3. **La matière ne disparaît pas** : elle se transforme en d’autres substances, ici surtout en dioxyde de carbone, un gaz invisible qui part dans l’air.

::: resultat
« Fond » : il brûle ; dioxyde de carbone : un produit ; eau de chaux : elle se trouble ; charbon disparu : transformé en dioxyde de carbone.
:::

::: attention Erreur fréquente
Croire qu’un gaz invisible n’est « rien » : le dioxyde de carbone est une substance, que l’eau de chaux permet de mettre en évidence.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "vf",
            "niveau": "Approfondissement",
            "theme": "La barre qui brille",
            "partie": _ERR,
            "enonce": r"Maëlys affirme : « La barre de fer chauffée devient rouge et brille ; ce seul signe suffit à prouver qu’une nouvelle substance s’est formée. »",
            "reponse": False,
            "explication": r"""1. **Pourquoi la barre brille** : elle brille parce qu’elle est très chaude ; une lampe à filament brille elle aussi, sans qu’aucune nouvelle substance n’apparaisse (figure).
2. **Un signe ne suffit pas toujours** : comme les bulles de l’eau qui bout, la lumière d’un objet très chaud ne prouve pas une transformation chimique.
3. **Conclure** : il faut montrer qu’une nouvelle substance est apparue, si possible par un test ; l’affirmation est fausse.

::: resultat
Faux : un objet très chaud brille sans forcément changer de substance ; un seul signe ne suffit pas à prouver une transformation chimique.
:::

::: attention Erreur fréquente
Croire que toute lumière, toute chaleur ou toutes les bulles prouvent une transformation chimique : il faut une nouvelle substance.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
