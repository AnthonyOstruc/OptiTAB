# -*- coding: utf-8 -*-
r"""Épreuve de synthèse du chapitre « Mélanges et corps purs » (physique-chimie 5e, notion 551).

Consigne du 2026-12-05 : en 5e, 2 quiz de cours + l'épreuve (8 questions, 25 min, parties dans l'ordre du cours).
Le club sciences analyse l'eau de la mare du collège : eau trouble, débris de feuilles qui flottent, dépôt de terre ;
décantation, filtration, évaporation de 250 mL de filtrat (150 mg de résidu, soit 600 mg par litre), distillation, puis
courbe de chauffage du distillat (figure : palier à 100 °C). Sept parties du cours, dans l'ordre (la dernière deux fois).
Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Corps pur et mélange",
    "Mélanges homogènes et hétérogènes",
    "Séparer les constituants d’un mélange hétérogène",
    "Séparer les constituants d’un mélange homogène",
    "Reconnaître un corps pur",
    "Choisir la bonne technique",
    "Les erreurs à éviter",
]
_PUR, _HOM, _HET, _HOMS, _REC, _CHO, _ERR = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : l’eau de la mare du collège",
    "intro": "Une épreuve en 8 questions : reconnaître un mélange, le séparer étape par étape, calculer un résidu sec, reconnaître un corps pur à son palier et éviter les pièges.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Le club sciences du collège analyse l’eau de la mare. Rayan en remplit un bocal : l’eau est trouble, des débris de feuilles flottent et, au bout d’une heure, un dépôt de terre s’est formé au fond. Le club laisse reposer cette eau, la filtre, fait évaporer $250$ mL de filtrat, puis distille une autre partie du filtrat. Pour finir, il chauffe le distillat jusqu’à l’ébullition en relevant la température (figure).""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Ce que contient la mare",
            "partie": _PUR,
            "enonce": r"Rayan lit sur une fiche que l’eau de la mare contient de l’eau, de la terre, des débris de feuilles et des sels minéraux dissous. Comment qualifier l’eau de la mare ?",
            "choix": [r"C’est un mélange, car elle contient plusieurs constituants.", r"C’est un corps pur, car c’est une eau naturelle.",
                      r"C’est un corps pur, car elle contient surtout de l’eau.", r"C’est un mélange seulement quand on la remue."],
            "bonne": 0,
            "explication": r"""1. **Compter les substances** : l’eau de la mare contient de l’eau, de la terre, des débris de feuilles et des sels dissous, soit plusieurs substances (figure).
2. **La définition** : un corps pur est fait d’une seule substance ; un mélange en contient plusieurs, appelées ses constituants.
3. **Conclure** : l’eau de la mare est un mélange, qu’on la remue ou non.

::: resultat
L’eau de la mare est un mélange : elle contient plusieurs constituants.
:::

::: attention Erreur fréquente
Croire qu’une eau « naturelle » est pure : en chimie, « pur » veut dire « une seule substance ».
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Le bocal de Rayan",
            "partie": _HOM,
            "enonce": r"Dans le bocal, Rayan distingue l’eau trouble, des débris de feuilles qui flottent et un dépôt de terre au fond. Il affirme : « L’eau de la mare est un mélange homogène. »",
            "reponse": False,
            "explication": r"""1. **Observer à l’œil nu** : on distingue plusieurs parties : des débris qui flottent, une eau trouble et un dépôt au fond (figure).
2. **La règle** : un mélange est homogène si l’on ne distingue qu’une seule partie, hétérogène si l’on en distingue au moins deux.
3. **Conclure** : l’eau de la mare est un mélange hétérogène ; l’affirmation est fausse.

::: resultat
Faux : on distingue au moins deux parties, l’eau de la mare est un mélange hétérogène.
:::

::: attention Erreur fréquente
Confondre « mélange » et « mélange homogène » : un mélange peut être homogène ou hétérogène, on le décide en comptant les parties visibles.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Du bocal au filtrat",
            "partie": _HET,
            "enonce": r"Le club veut obtenir un liquide limpide à partir de l’eau du bocal, puis chercher s’il contient des substances dissoutes. Remettre les étapes dans l’ordre.",
            "etapes": [
                r"Laisser reposer le bocal sans le remuer, pour que la terre forme un dépôt.",
                r"Verser doucement l’eau du dessus dans un bécher, sans entraîner le dépôt.",
                r"Filtrer cette eau, encore un peu trouble, pour obtenir un filtrat limpide.",
                r"Faire évaporer un peu de filtrat dans une coupelle et chercher un résidu.",
            ],
            "explication": r"""1. **La décantation** : on laisse d’abord reposer ; la terre tombe au fond et forme un dépôt, puis on verse doucement l’eau du dessus (figure).
2. **La filtration** : l’eau récupérée est encore un peu trouble ; le papier filtre retient les grains et laisse passer un filtrat limpide.
3. **Le test** : on fait évaporer un peu de filtrat ; un résidu montre qu’il contenait des substances dissoutes.

::: resultat
Repos, transvasement de l’eau du dessus, filtration, évaporation d’un peu de filtrat.
:::

::: attention Erreur fréquente
Filtrer avant de laisser reposer : le dépôt boucherait vite le papier filtre ; on décante d’abord, on filtre ensuite.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Le résidu sec",
            "partie": _HOMS,
            "enonce": r"Le club fait évaporer $250$ mL de filtrat : il reste $150$ mg de résidu blanc. Quelle masse de résidu laisserait $1$ L de ce filtrat, en mg ?",
            "reponses": ["600"],
            "nature": "nombre",
            "unite": "mg",
            "acceptees": ["600"],
            "refusees": ["150", "37,5", "400"],
            "explication": r"""1. **Comparer les volumes** : $1$ L $= 1~000$ mL, soit $4$ fois $250$ mL (figure).
2. **Proportionnalité** : la masse de résidu est proportionnelle au volume évaporé : $150 \times 4 = 600$ mg.
3. **Interpréter** : le filtrat, pourtant limpide, contient environ $600$ mg de substances dissoutes par litre.

::: resultat
$1$ L de ce filtrat laisserait $600$ mg de résidu.
:::

::: attention Erreur fréquente
Diviser par $4$ au lieu de multiplier : $1$ L est plus grand que $250$ mL, il laisse donc plus de résidu.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Le palier du distillat",
            "partie": _REC,
            "enonce": r"D’après la courbe de chauffage du distillat (figure du contexte), que peut-on conclure ?",
            "choix": [r"Le distillat est un corps pur, de l’eau : il bout à température constante, $100$ °C.",
                      r"Le distillat est un mélange, car sa température monte au début.",
                      r"Le distillat est un mélange, car il finit par bouillir.",
                      r"On ne peut rien conclure sans goûter le distillat."],
            "bonne": 0,
            "explication": r"""1. **Lire la courbe** : la température monte, puis reste constante à $100$ °C pendant l’ébullition : c’est un palier (figure).
2. **La propriété** : un corps pur change d’état à température constante ; un mélange ne présente pas de palier.
3. **Conclure** : le distillat est un corps pur ; il bout à $100$ °C, comme l’eau pure au niveau de la mer.

::: resultat
Le distillat est un corps pur : de l’eau, qui bout à $100$ °C.
:::

::: attention Erreur fréquente
Regarder le début de la courbe : la température monte toujours avant le changement d’état ; c’est le palier qui révèle un corps pur.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Le choix des techniques",
            "partie": _CHO,
            "enonce": r"Le club discute du choix des techniques de séparation. Cocher toutes les affirmations justes.",
            "choix": [
                r"Pour enlever la terre en suspension, on peut filtrer l’eau de la mare.",
                r"Pour obtenir de l’eau pure à partir du filtrat, une deuxième filtration suffit.",
                r"Pour récupérer les substances dissoutes du filtrat, on fait évaporer l’eau.",
                r"La distillation permet de récupérer l’eau pure du filtrat.",
                r"Pour retirer les débris de feuilles qui flottent, il faut une distillation.",
            ],
            "bonnes": [0, 2, 3],
            "explication": r"""1. **Ce qui n’est pas dissous** : la terre et les débris de feuilles forment un mélange hétérogène ; la décantation et la filtration suffisent, sans distillation (figure).
2. **Ce qui est dissous** : les sels traversent le filtre ; une deuxième filtration ne change rien. Pour garder le solide, on fait évaporer l’eau ; pour garder l’eau pure, on distille.
3. **Conclure** : filtrer pour la terre, évaporer pour les substances dissoutes, distiller pour l’eau pure.

::: resultat
Vraies : on peut filtrer pour enlever la terre ; on fait évaporer l’eau pour récupérer les substances dissoutes ; la distillation donne l’eau pure du filtrat.
:::

::: attention Erreur fréquente
Croire qu’une filtration enlève les substances dissoutes : elles passent à travers le filtre avec l’eau.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Résidu ou filtrat ?",
            "partie": _ERR,
            "enonce": r"Après la filtration, Léon dit : « Le résidu, c’est le liquide limpide recueilli sous l’entonnoir. » Quelle correction est juste ?",
            "choix": [r"Le liquide recueilli est le filtrat ; le résidu est ce qui reste sur le papier filtre.",
                      r"Léon a raison : le résidu est le liquide recueilli.",
                      r"Le liquide recueilli est le dépôt ; le résidu est la terre au fond du bocal.",
                      r"Le liquide recueilli est le distillat, car il est limpide."],
            "bonne": 0,
            "explication": r"""1. **Le résidu** : c’est ce que le papier filtre retient, ici la terre (figure).
2. **Le filtrat** : c’est le liquide qui traverse le filtre et que l’on recueille sous l’entonnoir.
3. **Les autres mots** : le dépôt se forme au fond du bocal pendant la décantation ; le distillat s’obtient seulement par distillation.

::: resultat
Le liquide recueilli est le filtrat ; le résidu reste sur le papier filtre.
:::

::: attention Erreur fréquente
Appeler « résidu » le liquide filtré : le résidu reste sur le filtre, le liquide qui passe est le filtrat.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "vf",
            "niveau": "Approfondissement",
            "theme": "Peut-on goûter le filtrat ?",
            "partie": _ERR,
            "enonce": r"Rayan affirme : « Le filtrat est limpide, mais ce n’est pas de l’eau pure ; au laboratoire, on ne le goûte pas pour savoir ce qu’il contient. »",
            "reponse": True,
            "explication": r"""1. **Limpide n’est pas pur** : le filtrat est limpide, mais son évaporation laisse un résidu : il contient des substances dissoutes (figure).
2. **La sécurité** : au laboratoire, on ne goûte jamais un liquide ; il peut être dangereux, et l’eau d’une mare peut contenir des microbes.
3. **Conclure** : on utilise une expérience, comme l’évaporation ou la courbe de chauffage ; l’affirmation est vraie.

::: resultat
Vrai : le filtrat limpide est un mélange, et on ne goûte jamais un liquide au laboratoire.
:::

::: attention Erreur fréquente
Croire qu’un liquide limpide est forcément de l’eau pure : des substances dissoutes peuvent être invisibles.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
