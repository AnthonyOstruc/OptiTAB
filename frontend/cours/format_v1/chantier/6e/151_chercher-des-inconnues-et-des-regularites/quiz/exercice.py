# -*- coding: utf-8 -*-
r"""Épreuve de synthèse du chapitre « Chercher des inconnues et des régularités » (6e, notion 151).
De la 6e au CE1 : 2 quiz de cours puis cette épreuve (numéro 4). La journée portes ouvertes du club jardinage :
sachets de graines (enlever puis partager), pots de fleurs et d'aromatiques (« 4 fois plus »), deux rangs de salades
(somme et écart), quatre balances de pots (même chose des deux côtés), étapes d'une balance, jardinières fleuries
(partie fixe), fanions répétitifs (période et reste), vente de pots et de sachets (essais organisés).
Les huit questions couvrent les six parties du cours. Données différentes du cours, des exercices et de la fiche.
Tout est recalculé par verif_quiz.py.
"""
PARTIES = [
    "Une quantité que l'on ne connaît pas encore",
    "Comparer deux quantités avec des barres",
    "Une égalité, c'est une balance en équilibre",
    "Un motif qui grandit",
    "Un motif qui se répète",
    "Chercher, tester, expliquer",
]
_I, _II, _III, _IV, _V, _VI = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le club jardinage",
    "intro": "Une épreuve en 8 questions : barres, balances, motifs et essais autour d'une journée portes ouvertes.",
    "duree": 15,
    "parties": PARTIES,
    "contexte": r"""Le club jardinage du collège prépare sa journée portes ouvertes. Ses membres rangent des graines en sachets identiques, comptent leurs pots et leurs salades, pèsent des pots de terre identiques sur une balance de Roberval, plantent des fleurs dans des jardinières alignées le long de l'allée et décorent cette allée avec des fanions. Au stand de vente, un pot de fleurs coûte $3\ \text{€}$ et un sachet de graines $2\ \text{€}$.""",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Des sachets identiques",
            "partie": _I,
            "enonce": r"Le club a rempli $5$ sachets identiques et garde $9$ graines à part : il a $64$ graines en tout (figure). Combien de graines contient un sachet ?",
            "figure": "x1_enonce",
            "choix": [r"$11$", r"$12{,}8$", r"$14{,}6$", r"$55$"],
            "bonne": 0,
            "explication": r"""1. **Enlever ce qui est connu** : les $9$ graines à part ne sont dans aucun sachet : $64 - 9 = 55$ graines dans les sachets (figure).
2. **Partager** : $5$ sachets identiques : $55 \div 5 = 11$.
3. **Vérifier** : $5 \times 11 + 9 = 55 + 9 = 64$.

::: resultat
Un sachet contient $11$ graines.
:::

::: attention Erreur fréquente
Diviser $64$ par $5$ tout de suite ($12{,}8$) : il faut d'abord enlever les $9$ graines à part, qui ne sont dans aucun sachet.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Quatre fois plus",
            "partie": _II,
            "enonce": r"Le club a $4$ fois plus de pots de fleurs que de pots d'herbes aromatiques ; il a $45$ pots en tout (figure). Il a donc $9$ pots d'herbes aromatiques.",
            "figure": "x2_enonce",
            "reponse": True,
            "explication": r"""1. **Les parts** : une part pour les aromatiques, $4$ parts identiques pour les fleurs : $5$ parts en tout (figure).
2. **Partager** : $45 \div 5 = 9$ : une part vaut $9$ pots.
3. **Vérifier** : fleurs : $4 \times 9 = 36$ ; $36 + 9 = 45$.

::: resultat
Vrai : il y a $9$ pots d'herbes aromatiques, et $36$ pots de fleurs.
:::

::: attention Erreur fréquente
Partager $45$ en $4$ en oubliant la part des aromatiques : il faut compter toutes les parts, $4 + 1 = 5$.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Deux rangs de salades",
            "partie": _II,
            "enonce": r"Deux rangs de salades en comptent $34$ en tout ; le premier rang en a $6$ de plus que le second (figure). Combien de salades y a-t-il dans le premier rang ?",
            "figure": "x3_enonce",
            "nature": "nombre",
            "reponses": ["20"],
            "acceptees": ["20"],
            "refusees": ["14", "17", "28"],
            "placeholder": "salades",
            "explication": r"""1. **Enlever l'écart** : $34 - 6 = 28$ : il reste deux barres égales (figure).
2. **Partager en deux** : $28 \div 2 = 14$ : c'est le second rang.
3. **Ajouter l'écart** : premier rang : $14 + 6 = 20$ ; vérification : $20 + 14 = 34$ et $20 - 14 = 6$.

::: resultat
Le premier rang compte $20$ salades.
:::

::: attention Erreur fréquente
Partager $34$ en deux tout de suite ($17$ et $17$) : la somme est juste, mais l'écart est nul ; ou répondre $14$, le nombre du second rang.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "associer",
            "niveau": "Entraînement",
            "theme": "Quatre balances",
            "partie": _III,
            "enonce": r"Le club pèse des pots de terre identiques sur quatre balances en équilibre (figure). Associer chaque balance à la masse d'un pot.",
            "figure": "x4_enonce",
            "gauche": [r"Balance 1 : $2$ pots et $3\ \text{kg}$ contre $11\ \text{kg}$", r"Balance 2 : $3$ pots contre $1$ pot et $10\ \text{kg}$",
                       r"Balance 3 : $4$ pots et $1\ \text{kg}$ contre $2$ pots et $7\ \text{kg}$", r"Balance 4 : $5$ pots contre $2$ pots et $18\ \text{kg}$"],
            "droite": [r"$4\ \text{kg}$", r"$5\ \text{kg}$", r"$3\ \text{kg}$", r"$6\ \text{kg}$"],
            "explication": r"""1. **La même chose des deux côtés** : on enlève les pots présents sur les deux plateaux, puis les kilogrammes en trop (figure).
2. **Ce qui reste** : balance 1 : $2$ pots contre $11 - 3 = 8\ \text{kg}$ ; balance 2 : $2$ pots contre $10\ \text{kg}$ ; balance 3 : $2$ pots contre $7 - 1 = 6\ \text{kg}$ ; balance 4 : $3$ pots contre $18\ \text{kg}$.
3. **Partager** : $8 \div 2 = 4$ ; $10 \div 2 = 5$ ; $6 \div 2 = 3$ ; $18 \div 3 = 6$.

::: resultat
Balance 1 : $4\ \text{kg}$ ; balance 2 : $5\ \text{kg}$ ; balance 3 : $3\ \text{kg}$ ; balance 4 : $6\ \text{kg}$.
:::

::: attention Erreur fréquente
Oublier les pots posés sur l'autre plateau (balance 4 : $18 \div 5$) : on doit d'abord enlever $2$ pots de chaque côté.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Les étapes d'une pesée",
            "partie": _III,
            "enonce": r"Sur la balance 3, on a $4$ pots et $1\ \text{kg}$ contre $2$ pots et $7\ \text{kg}$ (figure). Ranger les étapes qui donnent la masse d'un pot.",
            "figure": "x5_enonce",
            "etapes": [
                r"Enlever $2$ pots de chaque plateau : il reste $2$ pots et $1\ \text{kg}$ d'un côté, $7\ \text{kg}$ de l'autre.",
                r"Enlever $1\ \text{kg}$ de chaque plateau : $2$ pots équilibrent $6\ \text{kg}$ à eux seuls.",
                r"Partager en deux : un pot équilibre $3\ \text{kg}$, c'est sa masse.",
                r"Vérifier sur la balance de départ : $13\ \text{kg}$ sur chaque plateau.",
            ],
            "explication": r"""1. **Enlever les pots** : on retire $2$ pots de chaque plateau ; il reste $2$ pots et $1\ \text{kg}$ contre $7\ \text{kg}$ (figure).
2. **Enlever les kilogrammes, puis partager** : on retire $1\ \text{kg}$ de chaque plateau : $2$ pots contre $6\ \text{kg}$ ; un pot pèse $6 \div 2 = 3\ \text{kg}$.
3. **Vérifier** : $4 \times 3 + 1 = 13\ \text{kg}$ et $2 \times 3 + 7 = 13\ \text{kg}$ : la balance de départ est bien en équilibre.

::: resultat
Enlever $2$ pots, puis $1\ \text{kg}$ de chaque plateau, partager en deux, puis vérifier : un pot pèse $3\ \text{kg}$.
:::

::: attention Erreur fréquente
Partager en deux avant d'avoir tout enlevé, ou retirer des pots d'un seul plateau : l'équilibre est perdu.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "vf",
            "niveau": "Approfondissement",
            "theme": "Des jardinières alignées",
            "partie": _IV,
            "enonce": r"Le long de l'allée, on aligne des jardinières : chacune reçoit $3$ fleurs, et l'on plante une grande fleur à chaque bout de la rangée (figure). Pour $1$ jardinière, il faut donc $5$ fleurs. Emma affirme que pour $9$ jardinières, il faut $5 \times 9 = 45$ fleurs. Emma a raison.",
            "figure": "x6_enonce",
            "reponse": False,
            "explication": r"""1. **Compter les premières étapes** : $1$ jardinière : $5$ fleurs ; $2$ : $8$ ; $3$ : $11$ : on ajoute $3$ fleurs par jardinière (figure).
2. **Partie fixe et partie qui grandit** : les $2$ grandes fleurs des bouts ne se répètent pas ; $3$ fleurs par jardinière : $3 \times 9 + 2 = 29$.
3. **Repérer l'erreur** : $5 \times 9$ compte les $2$ grandes fleurs $9$ fois au lieu d'une : $45 - 29 = 16$ fleurs de trop.

::: resultat
Faux : pour $9$ jardinières, il faut $29$ fleurs, pas $45$.
:::

::: attention Erreur fréquente
Multiplier l'étape $1$ par le nombre de jardinières : la partie fixe (les deux grandes fleurs) ne se répète pas.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Les fanions de l'allée",
            "partie": _V,
            "enonce": r"Pour décorer l'allée, on accroche des fanions en répétant toujours le même groupe : bleu, bleu, blanc, rouge, rouge (figure). Cocher les affirmations justes.",
            "figure": "x7_enonce",
            "choix": [r"Le $23$e fanion est blanc.",
                      r"Le $40$e fanion est rouge.",
                      r"Le $41$e fanion est rouge.",
                      r"Parmi les $40$ premiers fanions, $16$ sont bleus.",
                      r"Le $45$e fanion est bleu."],
            "bonnes": [0, 1, 3],
            "explication": r"""1. **La période** : le groupe qui se répète compte $5$ fanions : bleu, bleu, blanc, rouge, rouge (figure).
2. **Diviser par $5$** : $23 = 5 \times 4 + 3$ : $3$e fanion du groupe, blanc ; $40 = 5 \times 8 + 0$ : reste $0$, dernier du groupe, rouge ; $41 = 5 \times 8 + 1$ : début d'un groupe, bleu ; $45 = 5 \times 9 + 0$ : rouge.
3. **Compter les bleus** : $40$ fanions font $8$ groupes complets, avec $2$ bleus chacun : $8 \times 2 = 16$.

::: resultat
Justes : le $23$e fanion est blanc ; le $40$e fanion est rouge ; $16$ des $40$ premiers fanions sont bleus.
:::

::: attention Erreur fréquente
Oublier qu'un reste $0$ désigne le dernier fanion du groupe : le $45$e fanion n'est pas bleu, mais rouge.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Le stand de vente",
            "partie": _VI,
            "enonce": r"Au stand, le club vend $15$ objets, des pots de fleurs et des sachets de graines, et encaisse $38\ \text{€}$. Il note ses essais dans un tableau (figure). Combien de pots de fleurs a-t-il vendus ?",
            "figure": "x8_enonce",
            "nature": "nombre",
            "reponses": ["8"],
            "acceptees": ["8"],
            "refusees": ["7", "5", "10"],
            "placeholder": "pots",
            "explication": r"""1. **Les essais** : $5$ pots et $10$ sachets : $15 + 20 = 35\ \text{€}$, pas assez ; $10$ pots et $5$ sachets : $30 + 10 = 40\ \text{€}$, trop (figure).
2. **Corriger** : remplacer un sachet par un pot ajoute $3 - 2 = 1\ \text{€}$ ; avec $5$ pots, il manque $38 - 35 = 3\ \text{€}$ : il faut $3$ pots de plus, soit $8$ pots.
3. **Vérifier chaque phrase** : $8$ pots et $7$ sachets : $8 + 7 = 15$ objets, et $8 \times 3 + 7 \times 2 = 24 + 14 = 38\ \text{€}$.

::: resultat
Le club a vendu $8$ pots de fleurs (et $7$ sachets de graines).
:::

::: attention Erreur fréquente
Ne vérifier qu'une seule phrase de l'énoncé : $7$ pots et $8$ sachets font bien $15$ objets, mais seulement $37\ \text{€}$.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
