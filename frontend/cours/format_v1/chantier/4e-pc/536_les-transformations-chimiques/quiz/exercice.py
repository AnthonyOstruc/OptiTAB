# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Les transformations chimiques » (PC 4e, notion 536).

Consigne du 2026-12-02 : un vrai exercice (une situation, questions enchaînées), 25 min.
Le réchaud du camp : Tom chauffe de l'eau sur un réchaud à alcool (éthanol, qui brûle dans l'air) ; il identifie les
deux produits (buée → sulfate de cuivre anhydre ; bocal retourné → eau de chaux), dissout du café soluble (physique),
pèse le réchaud (− 46 g) ; 46 g d'éthanol + 96 g de dioxygène → 142 g de produits (88 g de dioxyde de carbone et
54 g d'eau : C2H6O + 3 O2 → 2 CO2 + 3 H2O). Sa gamelle en fer rayée rouille : 1,12 g de fer + 0,48 g de dioxygène
→ 1,60 g d'oxyde de fer (4 Fe + 3 O2 → 2 Fe2O3 : 224 + 96 = 320).
Six parties du cours, dans l'ordre (P0, P1, P2, P2, P3, P4, P4, P5). Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Reconnaître une transformation chimique",
    "Réactifs, produits et bilan",
    "Identifier les produits : les tests",
    "Transformation physique ou chimique ?",
    "La masse se conserve",
    "Un exemple : la rouille",
]
_SIGNES, _BILAN, _TESTS, _PHYS, _MASSE, _ROUILLE = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le réchaud du camp",
    "intro": "Une épreuve en 8 questions : signes, réactifs, tests d’identification des produits, physique ou chimique, conservation de la masse, rouille.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Pendant un camp, Tom fait chauffer de l’eau sur un réchaud à alcool (figure). Le combustible, l’éthanol (l’alcool à brûler), brûle dans l’air avec une flamme bleue et dégage beaucoup de chaleur. Cette combustion forme deux produits, que Tom veut identifier.

Le soir, il retrouve sa vieille gamelle en fer, à la peinture rayée, restée dehors sous la pluie.""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Un signe dans le réchaud",
            "partie": _SIGNES,
            "enonce": r"Quel signe montre qu’une transformation chimique a lieu dans le réchaud ?",
            "choix": [
                r"Une flamme et un fort dégagement de chaleur.",
                r"L’alcool est un liquide.",
                r"Le réchaud est en métal.",
                r"L’eau de la casserole finit par bouillir.",
            ],
            "bonne": 0,
            "explication": r"""1. **Les signes** : une transformation chimique s’accompagne souvent d’un dégagement de chaleur ou de lumière, de gaz, d’un changement de couleur (figure).
2. **Dans le réchaud** : l’éthanol brûle, avec une flamme et beaucoup de chaleur ; il est consommé, de nouvelles espèces se forment.
3. **Les autres choix** : l’état liquide de l’alcool ou le métal du réchaud ne sont pas des changements ; l’ébullition de l’eau est une transformation physique.

::: resultat
La flamme et le dégagement de chaleur.
:::

::: attention Erreur fréquente
Prendre l’ébullition de l’eau pour une transformation chimique : l’eau devient de la vapeur d’eau, c’est la même espèce.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Les réactifs de la combustion",
            "partie": _BILAN,
            "enonce": r"Affirmation : « Dans le réchaud, les réactifs sont l’éthanol et le dioxygène de l’air. »",
            "reponse": True,
            "explication": r"""1. **Les réactifs** : ce sont les espèces consommées, présentes au début (figure).
2. **La combustion** : l’éthanol brûle grâce au dioxygène de l’air ; tous deux sont consommés : ce sont les réactifs.
3. **Les produits** : ce sont les espèces nouvelles formées ; Tom les identifie par des tests. L’affirmation est vraie.

::: resultat
Vrai : les réactifs sont l’éthanol et le dioxygène.
:::

::: attention Erreur fréquente
Oublier le dioxygène dans les réactifs : sans air, l’éthanol ne brûle pas.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "La buée sous la casserole",
            "partie": _TESTS,
            "enonce": r"Tom tient un instant une casserole froide au-dessus de la flamme : de fines gouttelettes apparaissent dessous. Quel test permet de montrer que ce liquide contient de l’eau ?",
            "choix": [
                r"Le déposer sur du sulfate de cuivre anhydre, qui devient bleu.",
                r"Le verser dans de l’eau de chaux, qui se trouble.",
                r"Y approcher une bûchette incandescente, qui se rallume.",
                r"Le goûter : l’eau n’a pas de goût.",
            ],
            "bonne": 0,
            "explication": r"""1. **Le test de l’eau** : on dépose quelques gouttes du liquide sur du sulfate de cuivre anhydre, une poudre blanche (figure).
2. **Le résultat** : si la poudre devient bleue, le liquide contient de l’eau ; ici, la combustion de l’éthanol forme de l’eau.
3. **Les autres choix** : l’eau de chaux et la bûchette servent à identifier des gaz, pas l’eau ; on ne goûte jamais un produit au laboratoire.

::: resultat
Le sulfate de cuivre anhydre, qui devient bleu.
:::

::: attention Erreur fréquente
Confondre les tests : seul le sulfate de cuivre anhydre identifie l’eau ; l’eau de chaux et la bûchette servent aux gaz.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Le second produit",
            "partie": _TESTS,
            "enonce": r"Pour identifier le second produit, Tom utilise un bocal en verre et de l’eau de chaux. Remettre ses étapes dans l’ordre.",
            "etapes": [
                r"Tenir un bocal sec, retourné, au-dessus de la flamme.",
                r"Retirer le bocal et le boucher aussitôt.",
                r"Verser un peu d’eau de chaux dans le bocal et agiter.",
                r"Observer l’eau de chaux : elle se trouble.",
            ],
            "explication": r"""1. **Recueillir** : le bocal retourné au-dessus de la flamme recueille les gaz formés ; on le bouche aussitôt pour les garder (figure).
2. **Tester** : on verse l’eau de chaux, limpide au départ, et on agite pour la mettre en contact avec le gaz.
3. **Conclure** : l’eau de chaux se trouble : la combustion forme du dioxyde de carbone.

::: resultat
Bocal au-dessus de la flamme ; le boucher ; eau de chaux et agiter ; observer le trouble.
:::

::: attention Erreur fréquente
Verser l’eau de chaux avant de recueillir le gaz : elle mouillerait le bocal et le test serait fait sans le gaz de la flamme.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Le café soluble",
            "partie": _PHYS,
            "enonce": r"Avec l’eau chaude, Tom prépare un café : il verse une cuillère de café soluble, la poudre disparaît et l’eau devient brune. Est-ce une transformation chimique ?",
            "choix": [
                r"Non : le café se dissout, c’est une transformation physique ; on le récupérerait en évaporant l’eau.",
                r"Oui : la couleur de l’eau change.",
                r"Oui : la poudre disparaît.",
                r"Oui : l’eau chaude détruit le café.",
            ],
            "bonne": 0,
            "explication": r"""1. **Ce qui se passe** : la poudre se disperse dans l’eau : c’est une dissolution (figure).
2. **Les espèces** : le café et l’eau restent les mêmes espèces ; en évaporant l’eau, on retrouverait la poudre de café.
3. **La conclusion** : aucune espèce nouvelle n’apparaît : c’est une transformation physique, malgré le changement de couleur.

::: resultat
Non : c’est une dissolution, une transformation physique.
:::

::: attention Erreur fréquente
Prendre un changement de couleur pour une preuve : un signe n’est pas une preuve, il faut une espèce nouvelle.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Le réchaud s’allège",
            "partie": _MASSE,
            "enonce": r"Tom pèse son réchaud avant et après la cuisson : sa masse a diminué de $46$ g. Cocher les affirmations vraies.",
            "choix": [
                r"L’éthanol brûlé a quitté le réchaud sous forme de produits gazeux (dioxyde de carbone et vapeur d’eau).",
                r"Cette diminution montre que la masse ne se conserve pas.",
                r"La masse des produits formés est plus grande que $46$ g, car le dioxygène de l’air a aussi réagi.",
                r"Pour vérifier la conservation de la masse, il faudrait réaliser la combustion dans un récipient fermé.",
                r"La masse du dioxygène consommé est nulle, puisqu’on ne le voit pas.",
            ],
            "bonnes": [0, 2, 3],
            "explication": r"""1. **Ce qui a quitté le réchaud** : $46$ g d’éthanol ont brûlé ; les produits, gazeux à la sortie de la flamme, sont partis dans l’air (vrai) (figure).
2. **La masse se conserve** : masse des réactifs $=$ masse des produits ; les réactifs sont l’éthanol et le dioxygène, qui a une masse même s’il est invisible : les produits pèsent donc plus de $46$ g (vrai ; « nulle » est faux).
3. **Récipient ouvert ou fermé** : la balance ne pèse pas les gaz échappés ni le dioxygène pris à l’air ; la diminution ne contredit pas la conservation (faux) ; il faudrait un récipient fermé pour la vérifier (vrai).

::: resultat
Vraies : les produits gazeux ont quitté le réchaud ; ils pèsent plus de $46$ g ; il faudrait un récipient fermé.
:::

::: attention Erreur fréquente
Conclure qu’une masse qui diminue a disparu : en récipient ouvert, des gaz s’échappent et d’autres, comme le dioxygène, sont pris dans l’air.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "La masse des produits",
            "partie": _MASSE,
            "enonce": r"La combustion de $46$ g d’éthanol consomme $96$ g de dioxygène. Quelle masse totale de produits (dioxyde de carbone et eau) se forme ? Donner la réponse en grammes.",
            "nature": "nombre",
            "reponses": ["142"],
            "acceptees": ["142", "142,0"],
            "refusees": ["50", "46", "96"],
            "unite": "g",
            "placeholder": "masse en g",
            "explication": r"""1. **La conservation** : au cours d’une transformation chimique, la masse des réactifs consommés est égale à la masse des produits formés (figure).
2. **Les réactifs** : $46$ g d’éthanol et $96$ g de dioxygène, soit $46 + 96 = 142$ g.
3. **Les produits** : ils pèsent aussi $142$ g (en fait $88$ g de dioxyde de carbone et $54$ g d’eau).

::: resultat
Il se forme $142$ g de produits.
:::

::: attention Erreur fréquente
Oublier le dioxygène et répondre $46$ g : tous les réactifs comptent, y compris le gaz pris dans l’air.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "La gamelle rouillée",
            "partie": _ROUILLE,
            "enonce": r"Aux rayures de la peinture, $1{,}12$ g de fer de la gamelle se sont transformés en rouille (oxyde de fer) en fixant $0{,}48$ g de dioxygène de l’air. Quelle masse de rouille s’est formée ? Donner la réponse en grammes.",
            "nature": "nombre",
            "reponses": ["1,6"],
            "acceptees": ["1,6", "1,60", "1.6", "1.60"],
            "refusees": ["0,64", "1,12", "0,48"],
            "unite": "g",
            "placeholder": "masse en g",
            "explication": r"""1. **Le bilan** : fer $+$ dioxygène $\rightarrow$ oxyde de fer (rouille), en présence d’eau ; aux rayures, le fer est à nu, au contact de l’eau de pluie et de l’air (figure).
2. **La conservation** : la masse de rouille formée est égale à la masse des réactifs : $1{,}12 + 0{,}48 = 1{,}60$ g.
3. **L’interprétation** : la rouille pèse plus que le fer consommé, car elle contient aussi le dioxygène fixé.

::: resultat
Il s’est formé $1{,}60$ g de rouille.
:::

::: attention Erreur fréquente
Soustraire les masses ($1{,}12 - 0{,}48 = 0{,}64$ g) : le dioxygène s’ajoute au fer, la masse de rouille est la somme des deux.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
