# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Les transformations chimiques » (PC 4e, notion 536).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (balance repris du cours ; coupelles, tubes, bocaux, flacon à ballon dessinés ici).
Parties = les six sections de contenu du cours ; la section VII « Les erreurs à éviter » récapitule les pièges des
parties I à VI : chacun est repris dans les erreurs fréquentes des corrections, elle n'est donc pas une partie à part
du bilan. Quiz _P[0:2] (reconnaître, bilan), _P[2:4] (tests, physique ou chimique), _P[4:6] (masse, rouille).
Données différentes du cours (œuf, gâteau, lait qui tourne ; rouille du clou ; vinaigre et bicarbonate ; méthane ;
sucre et caramel ; sel ; bouteille à ballon 312,4 g ; bécher 268,5 → 267,2 g ; trois clous ; zinc), des exercices
(quatre situations ; Hugo ; comprimé de Lina 152,0 → 151,2 g ; laine de fer de Malo 5,00 → 5,62 g ; Nour ;
Sacha ; bougie de Zoé ; bouteille 285,4 g ; pain 850 → 720 g ; poudres d'Inès) et de la fiche : vin et vinaigre ;
eau gazeuse ; briquet au butane ; charbon de bois, eau oxygénée, cuivre, soufre ; magnésium (0,36 → 0,60 g) ;
plante aquatique éclairée ; air expiré ; beurre ; glace carbonique ; craie et jus de citron (236,8 g ;
184,7 → 183,6 g) ; vis en fer ; vélo peint.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_536", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 536,
    "titre": "Les transformations chimiques",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : reconnaître, réactifs et produits
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Ce qui définit une transformation chimique",
        "partie": _P[0],
        "enonce": r"Que se passe-t-il au cours d’une transformation chimique ?",
        "choix": [
            r"Des espèces chimiques disparaissent et de nouvelles espèces chimiques apparaissent.",
            r"Les espèces chimiques changent seulement d’état.",
            r"Une espèce se mélange à une autre sans changer.",
            r"La masse totale diminue toujours.",
        ],
        "bonne": 0,
        "explication": r"""1. **La définition** : au cours d’une transformation chimique, des espèces disparaissent et de nouvelles espèces apparaissent (figure).
2. **Un exemple** : un vin oublié à l’air tourne en vinaigre : l’éthanol du vin disparaît, l’acide acétique, à l’odeur et au goût aigres, apparaît.
3. **Les autres choix** : un changement d’état ou un mélange gardent les mêmes espèces (transformations physiques) ; la masse totale, elle, se conserve.

::: resultat
Des espèces disparaissent et de nouvelles espèces apparaissent.
:::

::: attention Erreur fréquente
Confondre transformation chimique et changement d’état : quand la glace fond, c’est toujours de l’eau ; aucune espèce nouvelle n’apparaît.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Les bulles de l’eau gazeuse",
        "partie": _P[0],
        "enonce": r"Quand on ouvre une bouteille d’eau gazeuse, de nombreuses bulles de dioxyde de carbone apparaissent. Affirmation : « Ces bulles prouvent qu’une transformation chimique a lieu. »",
        "reponse": False,
        "explication": r"""1. **D’où vient le gaz** : le dioxyde de carbone était déjà dissous dans l’eau, sous pression, avant l’ouverture (figure).
2. **Ce qui se passe** : à l’ouverture, une partie de ce gaz sort de l’eau et forme des bulles ; aucune espèce nouvelle n’apparaît.
3. **La conclusion** : c’est une transformation physique ; des bulles sont un signe possible, pas une preuve. L’affirmation est fausse.

::: resultat
Faux : le gaz était déjà dissous ; aucune espèce nouvelle n’apparaît.
:::

::: attention Erreur fréquente
Croire que toute apparition de bulles est une transformation chimique : il faut une espèce nouvelle.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "La flamme du briquet",
        "partie": _P[1],
        "enonce": r"Dans un briquet, le butane brûle dans l’air : butane $+$ dioxygène $\rightarrow$ dioxyde de carbone $+$ eau. Quels sont les produits de cette transformation ?",
        "choix": [
            r"Le dioxyde de carbone et l’eau.",
            r"Le butane et le dioxygène.",
            r"Le butane et l’eau.",
            r"Le dioxygène seulement.",
        ],
        "bonne": 0,
        "explication": r"""1. **La lecture du bilan** : à gauche de la flèche, les réactifs ; à droite, les produits (figure).
2. **Les réactifs** : le butane et le dioxygène, consommés pendant la combustion.
3. **Les produits** : le dioxyde de carbone et l’eau, espèces nouvelles formées par la flamme.

::: resultat
Les produits sont le dioxyde de carbone et l’eau.
:::

::: attention Erreur fréquente
Confondre réactifs et produits : les réactifs sont présents au début et disparaissent, les produits apparaissent.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Des transformations et leurs bilans",
        "partie": _P[1],
        "enonce": r"Associer chaque transformation à son bilan.",
        "gauche": [
            r"Le charbon de bois rougeoie dans un barbecue.",
            r"De l’eau oxygénée mousse au contact d’une rondelle de pomme de terre.",
            r"Un fil de cuivre chauffé dans la flamme noircit.",
            r"Du soufre brûle avec une flamme bleue et une odeur piquante.",
        ],
        "droite": [
            r"carbone $+$ dioxygène $\rightarrow$ dioxyde de carbone",
            r"eau oxygénée $\rightarrow$ eau $+$ dioxygène",
            r"cuivre $+$ dioxygène $\rightarrow$ oxyde de cuivre",
            r"soufre $+$ dioxygène $\rightarrow$ dioxyde de soufre",
        ],
        "explication": r"""1. **Repérer les réactifs** : le charbon de bois est surtout du carbone ; l’eau oxygénée se décompose seule ; le cuivre et le soufre réagissent avec le dioxygène de l’air (figure).
2. **Repérer les produits** : la combustion du carbone donne du dioxyde de carbone, celle du soufre du dioxyde de soufre (l’odeur piquante) ; le cuivre noircit en oxyde de cuivre ; l’eau oxygénée donne de l’eau et du dioxygène (la mousse).
3. **Écrire le bilan** : réactifs $\rightarrow$ produits, les espèces séparées par « $+$ ».

::: resultat
Charbon : carbone $+$ dioxygène ; eau oxygénée : eau $+$ dioxygène ; cuivre : oxyde de cuivre ; soufre : dioxyde de soufre.
:::

::: attention Erreur fréquente
Oublier le dioxygène de l’air parmi les réactifs d’une combustion : il est invisible, mais il est consommé.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le ruban de magnésium",
        "partie": _P[1],
        "enonce": r"Un ruban de magnésium, un métal gris, brûle dans l’air avec une lumière blanche éclatante ; il reste une poudre blanche, l’oxyde de magnésium. Cocher les affirmations vraies.",
        "choix": [
            r"C’est une transformation chimique : une espèce nouvelle, l’oxyde de magnésium, apparaît.",
            r"Les réactifs sont le magnésium et le dioxygène de l’air.",
            r"Le bilan s’écrit : magnésium $+$ dioxygène $\rightarrow$ oxyde de magnésium.",
            r"La lumière émise est un produit de la transformation.",
            r"L’oxyde de magnésium est un réactif, puisqu’il figure dans le bilan.",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Une espèce nouvelle** : la poudre blanche n’est pas du magnésium : c’est l’oxyde de magnésium, formé pendant la combustion (vrai) (figure).
2. **Les réactifs et le bilan** : le magnésium et le dioxygène de l’air sont consommés (vrai) : magnésium $+$ dioxygène $\rightarrow$ oxyde de magnésium (vrai) ; l’oxyde de magnésium est à droite de la flèche, c’est un produit (faux pour « réactif »).
3. **La lumière** : c’est de l’énergie libérée, un signe de la transformation, pas une espèce chimique (faux).

::: resultat
Vraies : transformation chimique ; réactifs magnésium et dioxygène ; magnésium $+$ dioxygène $\rightarrow$ oxyde de magnésium.
:::

::: attention Erreur fréquente
Écrire un signe « $=$ » au lieu de la flèche : les produits ne sont pas les mêmes espèces que les réactifs.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : les tests, physique ou chimique
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le test de l’eau",
        "partie": _P[2],
        "enonce": r"Quel test permet de mettre en évidence la présence d’eau dans un liquide ?",
        "choix": [
            r"Le sulfate de cuivre anhydre, qui passe du blanc au bleu.",
            r"L’eau de chaux, qui se trouble.",
            r"Une bûchette incandescente, qui se rallume.",
            r"Une bûchette enflammée, qui s’éteint.",
        ],
        "bonne": 0,
        "explication": r"""1. **Le réactif du test** : le sulfate de cuivre anhydre est une poudre blanche (figure).
2. **Le test** : on y verse quelques gouttes du liquide ; si la poudre devient bleue, le liquide contient de l’eau.
3. **Les autres choix** : l’eau de chaux et la bûchette servent à identifier des gaz, pas l’eau.

::: resultat
Le sulfate de cuivre anhydre, qui devient bleu.
:::

::: attention Erreur fréquente
Conclure qu’un liquide qui bleuit le sulfate de cuivre est de l’eau pure : il contient de l’eau, mais peut être un mélange.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Le test du dioxygène",
        "partie": _P[2],
        "enonce": r"Une plante aquatique éclairée dégage des bulles de gaz, recueillies dans un tube. Remettre dans l’ordre les étapes du test du dioxygène.",
        "etapes": [
            r"Allumer une bûchette.",
            r"Souffler la flamme : il reste un point rouge, la bûchette est incandescente.",
            r"Introduire la bûchette incandescente dans le tube de gaz.",
            r"Observer : si elle se rallume, le gaz est du dioxygène.",
        ],
        "explication": r"""1. **Préparer la bûchette** : on l’allume, puis on souffle la flamme : il ne reste qu’un point rouge, elle est incandescente (figure).
2. **Tester** : on l’introduit aussitôt dans le tube qui contient le gaz.
3. **Conclure** : si une flamme réapparaît, le gaz est du dioxygène.

::: resultat
Allumer ; souffler la flamme ; introduire la bûchette incandescente ; observer si elle se rallume.
:::

::: attention Erreur fréquente
Utiliser une bûchette enflammée : elle brûle aussi dans l’air ; seule une bûchette incandescente qui se rallume prouve la présence de dioxygène.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "L’air expiré",
        "partie": _P[2],
        "enonce": r"Avec une paille, on souffle l’air expiré dans de l’eau de chaux limpide : elle se trouble. Affirmation : « L’air expiré contient du dioxyde de carbone. »",
        "reponse": True,
        "explication": r"""1. **Le réactif** : l’eau de chaux, limpide au départ, sert à identifier le dioxyde de carbone (figure).
2. **Le résultat** : elle se trouble (devient blanchâtre) : le test est positif.
3. **La conclusion** : l’air expiré contient du dioxyde de carbone, produit par la respiration. L’affirmation est vraie.

::: resultat
Vrai : le trouble de l’eau de chaux montre la présence de dioxyde de carbone.
:::

::: attention Erreur fréquente
Confondre avec le test de l’eau : c’est le sulfate de cuivre anhydre qui identifie l’eau, pas l’eau de chaux.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Physique ou chimique",
        "partie": _P[3],
        "enonce": r"Laquelle de ces transformations est une transformation physique ?",
        "choix": [
            r"Le beurre fond dans une poêle chaude.",
            r"Une pomme coupée brunit à l’air.",
            r"Un feu d’artifice éclate en lumières colorées.",
            r"Un ruban de magnésium brûle.",
        ],
        "bonne": 0,
        "explication": r"""1. **Le critère** : dans une transformation physique, les espèces restent les mêmes ; dans une transformation chimique, des espèces nouvelles apparaissent (figure).
2. **Le beurre** : il passe de l’état solide à l’état liquide ; en refroidissant, il redevient solide : c’est toujours du beurre.
3. **Les autres** : la pomme qui brunit, le feu d’artifice et le magnésium qui brûle forment des espèces nouvelles : ce sont des transformations chimiques.

::: resultat
Le beurre qui fond : c’est une transformation physique.
:::

::: attention Erreur fréquente
Croire qu’un changement d’aspect suffit à rendre une transformation chimique : fondre change l’état, pas l’espèce.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "La glace carbonique",
        "partie": _P[3],
        "enonce": r"Un morceau de glace carbonique (du dioxyde de carbone solide, à $-78$ °C) posé dans de l’eau tiède dégage de grosses bulles et une épaisse « fumée » blanche. Le gaz des bulles trouble l’eau de chaux. Cocher les affirmations vraies.",
        "choix": [
            r"Le gaz des bulles est du dioxyde de carbone.",
            r"Les bulles prouvent qu’une transformation chimique a lieu.",
            r"Le passage du dioxyde de carbone de l’état solide à l’état gazeux est une transformation physique.",
            r"Le test de l’eau de chaux prouve qu’une espèce nouvelle s’est formée.",
            r"Le dioxyde de carbone était déjà présent avant l’expérience, à l’état solide.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Le test** : l’eau de chaux se trouble : le gaz est du dioxyde de carbone (vrai) (figure).
2. **D’où il vient** : la glace carbonique est du dioxyde de carbone solide ; il était là avant l’expérience (vrai) ; il passe à l’état gazeux : c’est un changement d’état, une transformation physique (vrai).
3. **Ni bulles ni test ne suffisent** : les bulles accompagnent ici un changement d’état (faux pour « prouvent ») ; le test identifie le dioxyde de carbone, mais ne dit pas qu’il est nouveau (faux).

::: resultat
Vraies : le gaz est du dioxyde de carbone ; passage solide → gaz, transformation physique ; il était déjà présent.
:::

::: attention Erreur fréquente
Croire qu’un test positif prouve une transformation chimique : il identifie une espèce, il faut aussi qu’elle soit nouvelle.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : la masse se conserve, la rouille
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "En récipient fermé",
        "partie": _P[4],
        "enonce": r"Une transformation chimique a lieu dans un flacon bien fermé, posé sur une balance. Comment varie la masse totale ?",
        "choix": [r"Elle reste la même.", r"Elle diminue.", r"Elle augmente.", r"Elle dépend de la couleur des produits."],
        "bonne": 0,
        "explication": r"""1. **La loi** : au cours d’une transformation chimique, la masse totale se conserve : la masse des réactifs consommés est égale à celle des produits formés (figure).
2. **Le flacon fermé** : rien n’entre et rien ne sort, même les gaz formés restent dans le ballon.
3. **La balance** : elle affiche la même masse avant et après, ici $236{,}8$ g.

::: resultat
La masse totale reste la même.
:::

::: attention Erreur fréquente
Penser que la masse diminue parce qu’un réactif disparaît : il se transforme en produits, qui ont la même masse totale.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La craie et le jus de citron",
        "partie": _P[4],
        "enonce": r"Dans un bécher ouvert posé sur une balance, on verse du jus de citron sur de la craie : une effervescence se produit (figure). La balance passe de $184{,}7$ g à $183{,}6$ g. Quelle masse de gaz s’est échappée ? Donner la réponse en grammes.",
        "figure": "c2_enonce",
        "nature": "nombre",
        "reponses": ["1,1"],
        "acceptees": ["1,1", "1.1", "1,10"],
        "refusees": ["368,3", "183,6", "184,7"],
        "unite": "g",
        "placeholder": "masse en g",
        "explication": r"""1. **Le récipient ouvert** : le gaz formé (du dioxyde de carbone) quitte le bécher et part dans l’air (figure).
2. **Le calcul** : masse échappée $= 184{,}7 - 183{,}6 = 1{,}1$ g.
3. **La conservation** : cette masse n’a pas disparu : elle est dans l’air ; dans un flacon fermé, la balance n’aurait pas bougé.

::: resultat
$1{,}1$ g de gaz s’est échappé.
:::

::: attention Erreur fréquente
Conclure que la masse ne se conserve pas : c’est le gaz échappé, que la balance ne pèse plus.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Le magnésium pesé",
        "partie": _P[4],
        "enonce": r"On fait brûler $0{,}36$ g de magnésium dans l’air ; la poudre blanche obtenue (oxyde de magnésium) pèse $0{,}60$ g. Affirmation : « La masse a augmenté : la conservation de la masse n’est pas respectée. »",
        "reponse": False,
        "explication": r"""1. **Les réactifs** : le magnésium et le dioxygène de l’air ; la balance n’a pesé que le magnésium (figure).
2. **Le dioxygène fixé** : $0{,}60 - 0{,}36 = 0{,}24$ g de dioxygène de l’air ont réagi.
3. **La conservation** : $0{,}36 + 0{,}24 = 0{,}60$ g : masse des réactifs $=$ masse du produit. L’affirmation est fausse.

::: resultat
Faux : la masse se conserve ; $0{,}24$ g de dioxygène de l’air se sont ajoutés.
:::

::: attention Erreur fréquente
Oublier un réactif gazeux pris dans l’air : invisible, le dioxygène a pourtant une masse.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "La vis qui rouille",
        "partie": _P[5],
        "enonce": r"Où une vis en fer nue rouille-t-elle le plus vite ?",
        "choix": [
            r"Dehors, sous la pluie.",
            r"Plongée dans un bocal rempli d’huile.",
            r"Dans un sachet fermé sous vide, bien sèche.",
            r"Dans un tiroir sec et fermé.",
        ],
        "bonne": 0,
        "explication": r"""1. **Les conditions** : pour rouiller, le fer a besoin à la fois d’eau et du dioxygène de l’air (figure).
2. **Les cas** : sous la pluie, la vis a les deux en abondance ; dans l’huile ou sous vide, elle n’a ni air ni eau ; dans un tiroir sec, il y a de l’air mais presque pas d’eau.
3. **La conclusion** : c’est dehors, sous la pluie, qu’elle rouille le plus vite.

::: resultat
Dehors, sous la pluie.
:::

::: attention Erreur fréquente
Penser que l’eau seule fait rouiller le fer : il faut aussi le dioxygène de l’air.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le vélo et la rouille",
        "partie": _P[5],
        "enonce": r"Le cadre en fer d’un vélo est peint et sa chaîne est graissée. Après une chute, la peinture du cadre est rayée. Cocher les affirmations vraies.",
        "choix": [
            r"La graisse de la chaîne lui apporte le dioxygène dont le fer a besoin.",
            r"La peinture protège le cadre en l’isolant de l’air et de l’eau.",
            r"À la rayure, le fer est à nu : il peut y rouiller.",
            r"Un objet en fer qui rouille perd de la masse, car le fer disparaît.",
            r"La rouille se forme selon le bilan : fer $+$ dioxygène $\rightarrow$ oxyde de fer, en présence d’eau.",
        ],
        "bonnes": [1, 2, 4],
        "explication": r"""1. **La protection** : peinture et graisse isolent le fer de l’air et de l’eau (vrai pour la peinture ; la graisse n’apporte pas de dioxygène, elle l’empêche d’arriver : faux) (figure).
2. **La rayure** : le fer y est à nu, au contact de l’air humide : il peut rouiller à cet endroit (vrai), selon le bilan fer $+$ dioxygène $\rightarrow$ oxyde de fer (vrai).
3. **La masse** : la rouille fixe du dioxygène ; un objet qui rouille devient plus lourd, il ne perd pas de masse (faux).

::: resultat
Vraies : la peinture isole le fer ; il peut rouiller à la rayure ; fer $+$ dioxygène $\rightarrow$ oxyde de fer.
:::

::: attention Erreur fréquente
Croire que la rouille « mange » le fer et l’allège : le fer se transforme en oxyde de fer, qui contient en plus le dioxygène fixé.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Reconnaître et écrire un bilan",
        "intro": "Reconnaître une transformation chimique, distinguer réactifs et produits, écrire et lire un bilan en mots.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Les tests, physique ou chimique",
        "intro": "Utiliser les tests de l’eau, du dioxyde de carbone et du dioxygène, et distinguer transformation physique et chimique.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "La masse se conserve, la rouille",
        "intro": "Utiliser la conservation de la masse en récipient fermé et ouvert, et expliquer la formation de la rouille.",
        "duree": 8,
        "parties": _P[4:6],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
