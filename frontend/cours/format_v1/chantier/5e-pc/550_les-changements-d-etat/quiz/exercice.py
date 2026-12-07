# -*- coding: utf-8 -*-
r"""Épreuve de synthèse du chapitre « Les changements d'état » (physique-chimie 5e, notion 550).

Consigne du 2026-12-05 : en 5e, 2 quiz de cours + l'épreuve (8 questions, 25 min, parties dans l'ordre du cours).
Le camping en montagne de Lila, à 3 000 m d'altitude : 600 g de neige à −10 °C chauffés sur un réchaud (figure : courbe
de température, chauffage régulier ; palier de fusion à 0 °C, puis palier d'ébullition à 90 °C, l'eau bouillant à
environ 90 °C à cette altitude) ; gouttelettes sur la toile de la tente (liquéfaction, test de l'eau) ; chaussettes à
sécher ; gourde de 500 mL d'eau qui gèle (environ 545 cm³ de glace) ; sucre qui se dissout dans le chocolat chaud.
Six parties du cours, dans l'ordre. Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Les noms des changements d’état",
    "Évaporation et ébullition",
    "La température pendant un changement d’état",
    "Masse et volume pendant un changement d’état",
    "Reconnaître l’eau",
    "Les erreurs à éviter",
]
_NOM, _EVA, _TEM, _MAS, _EAU, _ERR = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le camping en montagne de Lila",
    "intro": "Une épreuve en 8 questions : nommer un changement d’état, faire sécher plus vite, lire une courbe de chauffage, prévoir le volume de la glace, tester la présence d’eau et éviter les pièges.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Lila campe avec sa famille au bord d’un lac de montagne, à $3~000$ m d’altitude. Pour préparer un chocolat chaud, son père fait chauffer $600$ g de neige à $-10$ °C dans une casserole, sur un réchaud réglé toujours de la même façon, et Lila relève la température toutes les minutes (figure). Le matin, la toile de la tente est couverte de gouttelettes ; Lila a aussi des chaussettes mouillées à faire sécher et une gourde de $500$ mL d’eau.""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Les gouttelettes de la tente",
            "partie": _NOM,
            "enonce": r"Le matin, la vapeur d’eau de l’air devient des gouttelettes d’eau liquide au contact de la toile froide de la tente. Comment s’appelle ce changement d’état ?",
            "choix": [r"La liquéfaction.", r"La vaporisation.", r"La solidification.", r"La fusion."],
            "bonne": 0,
            "explication": r"""1. **Les états** : au départ, la vapeur d’eau est un gaz ; à l’arrivée, les gouttelettes sont de l’eau liquide (figure).
2. **Le nom** : le passage de l’état gazeux à l’état liquide s’appelle la liquéfaction.
3. **Vérifier** : pour liquéfier, il faut refroidir ; c’est bien la toile froide qui refroidit la vapeur d’eau.

::: resultat
C’est une liquéfaction : gaz $\to$ liquide.
:::

::: attention Erreur fréquente
Répondre « vaporisation » : la vaporisation va dans l’autre sens, du liquide vers le gaz.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Les chaussettes mouillées",
            "partie": _EVA,
            "enonce": r"Lila affirme : « Pour que mes chaussettes mouillées sèchent plus vite, il vaut mieux les laisser roulées en boule. »",
            "reponse": False,
            "explication": r"""1. **Comment elles sèchent** : l’eau des chaussettes s’en va par évaporation, une vaporisation lente qui se fait à la surface (figure).
2. **La surface** : plus l’eau est étalée, plus la surface en contact avec l’air est grande, et plus l’évaporation est rapide.
3. **Conclure** : roulées en boule, les chaussettes offrent peu de surface et sèchent lentement ; il faut les étaler, au soleil et au vent ; l’affirmation est fausse.

::: resultat
Faux : il faut étaler les chaussettes, pour augmenter la surface d’évaporation.
:::

::: attention Erreur fréquente
Croire que seule la température compte : la surface et le renouvellement de l’air accélèrent aussi l’évaporation.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "L’eau bout à quelle température ?",
            "partie": _TEM,
            "enonce": r"D’après la courbe, à quelle température l’eau bout-elle dans la casserole, à $3~000$ m d’altitude, en °C ?",
            "reponses": ["90"],
            "nature": "nombre",
            "unite": "°C",
            "acceptees": ["90"],
            "refusees": ["100", "0", "-10"],
            "explication": r"""1. **Les paliers** : la courbe montre deux paliers, des parties horizontales où la température ne change pas (figure).
2. **Le second palier** : il correspond à l’ébullition de l’eau ; on lit sa température sur l’axe vertical : $90$ °C.
3. **Interpréter** : en altitude, l’eau bout à une température plus basse qu’au niveau de la mer.

::: resultat
À $3~000$ m d’altitude, l’eau bout à $90$ °C.
:::

::: attention Erreur fréquente
Répondre $100$ °C par habitude : cette valeur ne vaut qu’au niveau de la mer ; on lit toujours le palier sur la courbe.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Le premier palier",
            "partie": _TEM,
            "enonce": r"Que contient la casserole pendant le premier palier de la courbe ?",
            "choix": [r"De la neige et de l’eau liquide, toutes les deux à $0$ °C.", r"Seulement de la neige, qui se réchauffe.",
                      r"Seulement de l’eau liquide, à $0$ °C.", r"De la vapeur d’eau, car l’eau bout."],
            "bonne": 0,
            "explication": r"""1. **Repérer le palier** : le premier palier est à $0$ °C, la température de fusion de l’eau (figure).
2. **Ce qui se passe** : pendant tout le palier, la neige fond ; l’énergie reçue sert à changer d’état, pas à chauffer.
3. **Conclure** : tant que la fusion n’est pas finie, il reste de la neige ; la casserole contient de la neige et de l’eau liquide, à $0$ °C.

::: resultat
De la neige et de l’eau liquide, toutes les deux à $0$ °C.
:::

::: attention Erreur fréquente
Croire que la neige a fini de fondre au début du palier : la fusion dure pendant tout le palier.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La gourde gelée",
            "partie": _MAS,
            "enonce": r"Lila oublie dehors, une nuit à $-12$ °C, sa gourde pleine de $500$ mL d’eau. Sachant que $100$ mL d’eau liquide donnent environ $109$ cm$^3$ de glace, quel volume la glace occupe-t-elle au matin, en cm$^3$ ?",
            "reponses": ["545"],
            "nature": "nombre",
            "unite": "cm³",
            "acceptees": ["545"],
            "refusees": ["500", "509", "109"],
            "explication": r"""1. **La proportionnalité** : le volume de glace est proportionnel au volume d’eau ; $500$ mL, c’est $5$ fois $100$ mL (figure).
2. **Calculer** : $109 \times 5 = 545$ ; la glace occupe environ $545$ cm$^3$.
3. **Interpréter** : en gelant, l’eau prend plus de place ; dans une gourde pleine et fermée, la glace pousse sur les parois.

::: resultat
La glace occupe environ $545$ cm$^3$.
:::

::: attention Erreur fréquente
Ajouter seulement $9$ ($509$ cm$^3$) : les $9$ cm$^3$ de plus valent pour $100$ mL ; pour $500$ mL, la glace a $45$ cm$^3$ de plus.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Le test des gouttelettes",
            "partie": _EAU,
            "enonce": r"Lila recueille quelques gouttelettes sur la toile de la tente et les dépose sur du sulfate de cuivre anhydre, qui devient bleu. Cocher toutes les affirmations justes.",
            "choix": [
                r"Les gouttelettes contiennent de l’eau.",
                r"Avant le test, la poudre était blanche.",
                r"Le test prouve que ces gouttelettes sont de l’eau pure.",
                r"Ces gouttelettes viennent de la vapeur d’eau de l’air, qui s’est liquéfiée.",
                r"Si la poudre était restée blanche, les gouttelettes auraient contenu de l’eau.",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""1. **Le test** : le sulfate de cuivre anhydre est une poudre blanche, qui devient bleue en présence d’eau (figure).
2. **Ce qu’il prouve** : la poudre bleuit, donc les gouttelettes contiennent de l’eau ; le test ne dit pas si l’eau est pure, ni ce qu’elle contient d’autre ; une poudre restée blanche aurait montré l’absence d’eau.
3. **L’origine** : la vapeur d’eau de l’air s’est liquéfiée sur la toile froide.

::: resultat
Vraies : les gouttelettes contiennent de l’eau ; avant le test, la poudre était blanche ; elles viennent de la vapeur d’eau de l’air, qui s’est liquéfiée.
:::

::: attention Erreur fréquente
Croire que le test prouve que le liquide est de l’eau pure : il montre seulement que le liquide contient de l’eau.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "vf",
            "niveau": "Approfondissement",
            "theme": "Pousser le réchaud",
            "partie": _ERR,
            "enonce": r"Pendant l’ébullition, son père pousse le réchaud au maximum pour que l’eau soit plus chaude. Lila affirme : « Tant que l’eau bout, elle ne dépassera pas $90$ °C, même avec le réchaud au maximum. »",
            "reponse": True,
            "explication": r"""1. **Le palier** : pendant l’ébullition, la courbe est horizontale, à $90$ °C (figure).
2. **Chauffer plus fort** : l’énergie reçue sert à vaporiser l’eau ; l’eau bout plus vite, mais sa température ne monte pas.
3. **Conclure** : tant qu’il reste de l’eau liquide, elle reste à $90$ °C ; l’affirmation est vraie.

::: resultat
Vrai : pendant l’ébullition, la température reste constante, à $90$ °C ici.
:::

::: attention Erreur fréquente
Penser que la température continue de monter pendant l’ébullition : elle reste constante tant que l’eau bout.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Le sucre du chocolat chaud",
            "partie": _ERR,
            "enonce": r"Lila verse du sucre dans son chocolat chaud ; après avoir tourné la cuillère, on ne voit plus le sucre. Elle dit : « Le sucre a fondu. » Quelle phrase est juste ?",
            "choix": [r"Le sucre s’est dissous : c’est une dissolution, pas une fusion.", r"Le sucre a fondu : c’est une fusion.",
                      r"Le sucre s’est évaporé : c’est une vaporisation.", r"Le sucre a disparu : il n’y en a plus dans la tasse."],
            "bonne": 0,
            "explication": r"""1. **La fusion** : c’est le passage d’un solide à l’état liquide, quand on le chauffe ; le sucre fond vers $185$ °C, bien plus chaud qu’un chocolat chaud (figure).
2. **Ce qui se passe** : le sucre se disperse dans le liquide, en morceaux si petits qu’on ne les voit plus : c’est une dissolution.
3. **Vérifier** : le sucre est toujours là, puisque le chocolat est sucré.

::: resultat
Le sucre s’est dissous : c’est une dissolution, pas une fusion.
:::

::: attention Erreur fréquente
Dire que le sucre « fond » dans une boisson : il se dissout ; la fusion est un changement d’état d’une seule substance.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
