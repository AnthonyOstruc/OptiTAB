# -*- coding: utf-8 -*-
r"""Épreuve de synthèse du chapitre « Entiers et décimaux » (6e, notion 129).
Consigne du 2026-12-02 : un vrai exercice (une situation, questions enchaînées) ; de la 6e au CE1, 2 quiz de cours
puis cette épreuve (numéro 4). Autour d'une sonde spatiale imaginaire : lecture d'un grand nombre, chiffre des
millions, nombre de milliers, valeur des chiffres d'une masse, millièmes et dixièmes, conversion en grammes,
écritures d'une fraction décimale, écriture en chiffres d'une distance donnée en lettres.
Les huit questions couvrent les six parties du cours. Données différentes du cours, des exercices et de la fiche.
Tout est recalculé par verif_quiz.py.
"""
PARTIES = [
    "Les grands nombres entiers",
    "Le chiffre des… et le nombre de…",
    "Dixièmes, centièmes et millièmes",
    "Nombres décimaux",
    "Passer d'une écriture à une autre",
    "Des décimaux pour mesurer",
]
_I, _II, _III, _IV, _V, _VI = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le voyage de la sonde Albatros",
    "intro": "Une épreuve en 8 questions autour d'une sonde spatiale : lire et écrire de grands nombres, chiffre et nombre de, valeur des chiffres d'un décimal, fractions décimales, conversion de masse.",
    "duree": 15,
    "parties": PARTIES,
    "contexte": r"""La sonde spatiale imaginaire *Albatros* a déjà parcouru $2\,040\,306\,500$ kilomètres.
Elle rapporte un échantillon de roche de masse $4{,}307$ kg.
Dans le carnet de bord, l'épaisseur d'une plaque est notée $\dfrac{1\,045}{100}$ mm.""",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Lire un grand nombre",
            "partie": _I,
            "enonce": r"Comment se lit la distance déjà parcourue par la sonde, $2\,040\,306\,500$ km ?",
            "choix": [
                "deux milliards quarante millions trois-cent-six-mille-cinq-cents",
                "deux milliards quatre-cents millions trois-cent-six-mille-cinq-cents",
                "deux-cent-quatre millions trois-cent-six-mille-cinq-cents",
                "deux milliards quarante millions trois-cent-six-mille-cinq",
            ],
            "bonne": 0,
            "explication": r"""1. **Découper en classes** de trois chiffres, en partant de la droite : $2$ | $040$ | $306$ | $500$ (figure).
2. **Lire chaque classe suivie de son nom** : $2$ milliards ; $040$ millions, c'est-à-dire quarante millions ; $306$ mille ; $500$ unités.
3. **Assembler** : deux milliards quarante millions trois-cent-six-mille-cinq-cents ; « cinq-cents » prend un « s » car il est multiplié et termine le nombre.

::: resultat
$2\,040\,306\,500$ se lit « deux milliards quarante millions trois-cent-six-mille-cinq-cents ».
:::

::: attention Erreur fréquente
Lire « quatre-cents millions » : dans la classe des millions $040$, le $4$ est au rang des dizaines de millions ; il y a quarante millions, pas quatre-cents.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Le chiffre des millions",
            "partie": _II,
            "enonce": r"Le chiffre des millions de $2\,040\,306\,500$ est $0$.",
            "reponse": True,
            "explication": r"""1. **Repérer la classe des millions** : c'est la deuxième classe en partant de la gauche, $040$ (figure).
2. **Lire ses trois rangs** : centaines de millions $0$, dizaines de millions $4$, millions $0$.
3. **Conclure** : le chiffre des millions est le chiffre des unités de cette classe, $0$ ; le nombre de millions, lui, vaut $2\,040$.

::: resultat
Vrai : le chiffre des millions est $0$.
:::

::: attention Erreur fréquente
Répondre $4$ ou $40$ : le $4$ est le chiffre des **dizaines** de millions, et $40$ n'est pas un chiffre ; un chiffre est un seul symbole, de $0$ à $9$.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Le nombre de milliers",
            "partie": _II,
            "enonce": r"Combien de milliers de kilomètres la sonde a-t-elle déjà parcourus ? Donner le nombre de milliers de $2\,040\,306\,500$.",
            "nature": "nombre",
            "reponses": ["2 040 306"],
            "acceptees": ["2040306", "2 040 306"],
            "refusees": ["6", "306", "2040306500", "2040"],
            "placeholder": "nombre entier",
            "explication": r"""1. **Le rang des milliers** : c'est le rang des unités de la classe des mille, occupé ici par le chiffre $6$ (figure).
2. **Le nombre de milliers se lit avec tous les chiffres** jusqu'à ce rang : $2\,040\,306$.
3. **Contrôle** : $2\,040\,306 \times 1\,000 = 2\,040\,306\,000$, et il reste $500$ km, moins d'un millier.

::: resultat
La sonde a parcouru $2\,040\,306$ milliers de kilomètres.
:::

::: attention Erreur fréquente
Répondre $6$ (le chiffre des milliers) ou $306$ (la seule classe des mille) : les $2$ milliards et les $40$ millions contiennent eux aussi des milliers.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "associer",
            "niveau": "Entraînement",
            "theme": "Valeur des chiffres d'un décimal",
            "partie": _IV,
            "enonce": r"La masse de l'échantillon est $4{,}307$ kg. Associer chaque chiffre de $4{,}307$ à ce qu'il représente.",
            "gauche": [r"le chiffre $4$", r"le chiffre $3$", r"le chiffre $0$", r"le chiffre $7$"],
            "droite": [r"$4$ unités", r"$3$ dixièmes, soit $0{,}3$", r"$0$ centième", r"$7$ millièmes, soit $0{,}007$"],
            "explication": r"""1. **Avant la virgule** : la partie entière est $4$ ; le chiffre $4$ est au rang des unités (figure).
2. **Après la virgule, dans l'ordre** : $3$ au rang des dixièmes, $0$ au rang des centièmes, $7$ au rang des millièmes.
3. **Les valeurs** : $4{,}307 = 4 + 0{,}3 + 0{,}007$ ; le $0$ ne compte aucun centième mais garde la place des centièmes.

::: resultat
$4$ : $4$ unités ; $3$ : $3$ dixièmes ($0{,}3$) ; $0$ : $0$ centième ; $7$ : $7$ millièmes ($0{,}007$).
:::

::: attention Erreur fréquente
Placer le $7$ aux centièmes en oubliant le $0$ : c'est le troisième chiffre après la virgule, donc des millièmes.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "Millièmes et dixièmes",
            "partie": _III,
            "enonce": r"$307$ millièmes, c'est autant que $3$ dixièmes et $7$ millièmes.",
            "reponse": True,
            "explication": r"""1. **Un dixième vaut $100$ millièmes** : $\dfrac{1}{10} = \dfrac{100}{1\,000}$, donc $3$ dixièmes valent $300$ millièmes (figure).
2. **Ajouter les millièmes** : $300$ millièmes et $7$ millièmes font $307$ millièmes.
3. **Avec les fractions** : $\dfrac{3}{10} + \dfrac{7}{1\,000} = \dfrac{300}{1\,000} + \dfrac{7}{1\,000} = \dfrac{307}{1\,000}$.

::: resultat
Vrai : $\dfrac{307}{1\,000} = \dfrac{3}{10} + \dfrac{7}{1\,000}$.
:::

::: attention Erreur fréquente
Croire qu'un dixième vaut $10$ millièmes : c'est un **centième** qui vaut $10$ millièmes ; un dixième en vaut $100$.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Convertir une masse",
            "partie": _VI,
            "enonce": r"Quelle est la masse de l'échantillon, $4{,}307$ kg, en grammes ?",
            "nature": "nombre",
            "reponses": ["4 307"],
            "acceptees": ["4307", "4 307"],
            "refusees": ["430,7", "43,07", "4370", "4,307"],
            "placeholder": "nombre de grammes",
            "explication": r"""1. **Le lien** : $1$ kg $= 1\,000$ g, donc $1$ g est un millième de kilogramme.
2. **Lire la masse dans le tableau** : $4$ kg, puis $3$ centaines de grammes, $0$ dizaine, $7$ grammes (figure).
3. **Conclure** : $4{,}307$ kg $= 4$ kg $307$ g $= 4\,000$ g $+ 307$ g $= 4\,307$ g.

::: resultat
L'échantillon a une masse de $4\,307$ g.
:::

::: attention Erreur fréquente
Répondre $4\,370$ g en oubliant le zéro des dizaines de grammes, ou $430{,}7$ g en multipliant par $100$ au lieu de $1\,000$.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Écritures d'une fraction décimale",
            "partie": _V,
            "enonce": r"L'épaisseur de la plaque est notée $\dfrac{1\,045}{100}$ mm. Cocher les écritures égales à $\dfrac{1\,045}{100}$.",
            "choix": [
                r"$10{,}45$",
                r"$10 + \dfrac{45}{100}$",
                r"$1{,}045$",
                r"$10 + \dfrac{4}{10} + \dfrac{5}{100}$",
                r"$104{,}5$",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""1. **Le dénominateur $100$** : le dernier chiffre, $5$, est au rang des centièmes ; $\dfrac{1\,045}{100} = 10{,}45$ (figure).
2. **Le nombre mixte** : $\dfrac{1\,045}{100} = \dfrac{1\,000}{100} + \dfrac{45}{100} = 10 + \dfrac{45}{100}$.
3. **Rang par rang** : $10{,}45 = 10 + \dfrac{4}{10} + \dfrac{5}{100}$ ; en revanche $1{,}045 = \dfrac{1\,045}{1\,000}$ et $104{,}5 = \dfrac{1\,045}{10}$.

::: resultat
Justes : $10{,}45$, $10 + \dfrac{45}{100}$ et $10 + \dfrac{4}{10} + \dfrac{5}{100}$.
:::

::: attention Erreur fréquente
Placer la virgule au hasard ($1{,}045$ ou $104{,}5$) : le dénominateur $100$ impose deux chiffres après la virgule.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "ordre",
            "niveau": "Approfondissement",
            "theme": "Écrire un grand nombre en chiffres",
            "partie": _I,
            "enonce": r"Il reste à la sonde « trois milliards cinq millions » de kilomètres à parcourir. Remettre dans l'ordre les étapes pour écrire ce nombre en chiffres.",
            "etapes": [
                r"Écrire le nombre de milliards : $3.$",
                r"Écrire à sa droite la classe des millions, sur trois chiffres : $3\,005.$",
                r"Ajouter la classe des mille, absente : $3\,005\,000.$",
                r"Terminer par la classe des unités, absente elle aussi : $3\,005\,000\,000.$",
            ],
            "explication": r"""1. **Commencer par la classe la plus grande** : les milliards, $3$ ; la première classe peut avoir moins de trois chiffres.
2. **Chaque classe suivante a trois chiffres** : cinq millions s'écrit $005$ dans la classe des millions (figure).
3. **Les classes absentes s'écrivent $000$** : ni mille ni unités, donc $000$ puis $000$.

::: resultat
Trois milliards cinq millions $= 3\,005\,000\,000$.
:::

::: attention Erreur fréquente
Écrire $35\,000\,000$ ou $3\,500\,000\,000$ : sans les zéros de la classe des millions, le $5$ change de rang et la valeur change.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
