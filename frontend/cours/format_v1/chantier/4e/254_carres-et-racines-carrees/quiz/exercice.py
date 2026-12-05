# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Carrés et racines carrées » (4e, notion 254).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
Les potagers carrés du collège : A de côté 1,6 m (aire 2,56 m²) ; B d'aire 9 m² (côté 3 m, pas 4,5) ; C d'aire 14 m²
(3 < √14 < 4, √14 ≈ 3,7) ; D d'aire 7,29 m² (c = 2,7, la solution négative est écartée) ; E = deux carrés
identiques, 162 m² (2c² = 162, c = 9) ; G d'aire A + B = 11,56 m² (côté 3,4 et non 4,6) ; H d'aire B + C = 23 m²
(côté √23 ≈ 4,8). Les cinq parties du cours dans l'ordre. Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Le carré d'un nombre",
    "La racine carrée d'un nombre positif",
    "Encadrer et approcher une racine carrée",
    "Les nombres qui ont un carré donné",
    "Vers le théorème de Pythagore",
]
_CAR, _RAC, _ENC, _EQ, _PYT = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : les potagers carrés du collège",
    "intro": "Une épreuve en 8 questions : aire d'un carré, côté d'un carré d'aire donnée, encadrement et arrondi d'une racine carrée, équation x² = a, puis somme d'aires de carrés.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Le collège aménage des potagers carrés dans sa cour.

Le potager A a un côté de $1{,}6$ m ; le potager B a une aire de $9$ m² ; le potager C a une aire de $14$ m².""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "L'aire du potager A",
            "partie": _CAR,
            "enonce": r"Quelle est l'aire du potager A ?",
            "choix": [
                r"$2{,}56$ m²",
                r"$3{,}2$ m²",
                r"$0{,}256$ m²",
                r"$25{,}6$ m²",
            ],
            "bonne": 0,
            "explication": r"""1. **L'aire d'un carré** : c'est côté $\times$ côté, soit $1{,}6^2 = 1{,}6 \times 1{,}6$ (figure).
2. **Calculer** : $16 \times 16 = 256$, et le produit a $1 + 1 = 2$ chiffres après la virgule : $1{,}6^2 = 2{,}56$.
3. **Contrôler l'ordre de grandeur** : $1{,}5^2 = 2{,}25$ et $2^2 = 4$ ; $2{,}56$ est bien entre les deux.

::: resultat
L'aire du potager A est $2{,}56$ m².
:::

::: attention Erreur fréquente
Calculer $2 \times 1{,}6 = 3{,}2$ : le carré d'un nombre est ce nombre multiplié par lui-même, pas par $2$.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Le côté du potager B",
            "partie": _RAC,
            "enonce": r"Le côté du potager B mesure $4{,}5$ m.",
            "reponse": False,
            "explication": r"""1. **Le côté d'un carré d'aire $9$ m²** : c'est $\sqrt{9}$ m, le nombre positif dont le carré vaut $9$ (figure).
2. **Calculer** : $3^2 = 9$, donc $\sqrt{9} = 3$ : le côté mesure $3$ m.
3. **Contrôler** : un carré de côté $4{,}5$ m aurait une aire de $4{,}5^2 = 20{,}25$ m², bien plus que $9$ m². L'affirmation est fausse.

::: resultat
Faux : le côté du potager B mesure $\sqrt{9} = 3$ m.
:::

::: attention Erreur fréquente
Prendre la moitié de l'aire : $9 \div 2 = 4{,}5$ ; la racine carrée n'est pas la moitié.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Encadrer le côté du potager C",
            "partie": _ENC,
            "enonce": r"Le côté du potager C mesure $\sqrt{14}$ m. Entre quels entiers consécutifs ce nombre se trouve-t-il ?",
            "choix": [
                r"Entre $3$ et $4$",
                r"Entre $7$ et $8$",
                r"Entre $4$ et $5$",
                r"Entre $2$ et $3$",
            ],
            "bonne": 0,
            "explication": r"""1. **Les carrés parfaits qui entourent $14$** : $9 < 14 < 16$ (figure).
2. **Écrire avec des carrés** : $3^2 = 9 < 14 < 16 = 4^2$.
3. **Prendre les racines** : deux nombres positifs sont rangés comme leurs carrés, donc $3 < \sqrt{14} < 4$.

::: resultat
$3 < \sqrt{14} < 4$ : le côté du potager C mesure entre $3$ m et $4$ m.
:::

::: attention Erreur fréquente
Diviser $14$ par $2$ et répondre « entre $7$ et $8$ » : $7^2 = 49$, bien plus que $14$.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Arrondir le côté du potager C",
            "partie": _ENC,
            "enonce": r"Donner la longueur du côté du potager C arrondie au dixième de mètre.",
            "nature": "nombre",
            "reponses": ["3,7"],
            "acceptees": ["3,7", "3.7", "3,70"],
            "refusees": ["7", "196", "3,8"],
            "unite": "m",
            "placeholder": "arrondi au dixième",
            "explication": r"""1. **Encadrer au dixième** : $3{,}7^2 = 13{,}69 < 14 < 14{,}44 = 3{,}8^2$, donc $3{,}7 < \sqrt{14} < 3{,}8$ (figure).
2. **Choisir le plus proche** : $3{,}74^2 = 13{,}987\,6 < 14 < 14{,}062\,5 = 3{,}75^2$, donc $\sqrt{14} < 3{,}75$ ; la calculatrice affiche $3{,}741\,6\ldots$
3. **Arrondir** : le chiffre des centièmes est $4$, on garde $3{,}7$ et on écrit $\sqrt{14} \approx 3{,}7$.

::: resultat
Le côté du potager C mesure environ $3{,}7$ m ($\sqrt{14} \approx 3{,}7$).
:::

::: attention Erreur fréquente
Écrire $\sqrt{14} = 3{,}7$ : $3{,}7^2 = 13{,}69$, ce n'est pas $14$ ; une valeur approchée s'écrit avec « $\approx$ ».
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Le côté du potager D",
            "partie": _EQ,
            "enonce": r"Le potager D a une aire de $7{,}29$ m². Son côté $c$, en mètres, vérifie donc $c^2 = 7{,}29$. Que faut-il retenir ?",
            "choix": [
                r"$c = 2{,}7$",
                r"$c = 2{,}7$ ou $c = -2{,}7$",
                r"$c = 3{,}645$",
                r"$c = 53{,}144\,1$",
            ],
            "bonne": 0,
            "explication": r"""1. **Résoudre $x^2 = 7{,}29$** : comme $7{,}29 > 0$, l'équation a deux solutions, $\sqrt{7{,}29}$ et $-\sqrt{7{,}29}$ (figure).
2. **Calculer la racine** : $2{,}7^2 = 7{,}29$, donc les solutions sont $2{,}7$ et $-2{,}7$.
3. **Tenir compte de la situation** : une longueur est positive, on garde seulement $c = 2{,}7$ m.

::: resultat
Le côté du potager D mesure $c = 2{,}7$ m.
:::

::: attention Erreur fréquente
Garder la solution $-2{,}7$ : elle est juste pour l'équation, mais une longueur ne peut pas être négative.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Deux carrés identiques",
            "partie": _EQ,
            "enonce": r"Le potager E est formé de deux carrés identiques posés côte à côte. Son aire totale est $162$ m². Quel est le côté $c$ de chacun des deux carrés, en mètres ?",
            "nature": "nombre",
            "reponses": ["9"],
            "acceptees": ["9", "9,0"],
            "refusees": ["81", "-9", "40,5"],
            "unite": "m",
            "placeholder": "côté en mètres",
            "explication": r"""1. **Mettre en équation** : deux carrés d'aire $c^2$ font $2c^2 = 162$ (figure).
2. **Isoler $c^2$** : $c^2 = 162 \div 2 = 81$ ; l'équation $c^2 = 81$ a deux solutions, $9$ et $-9$.
3. **Garder la longueur** : $c$ est positif, donc $c = 9$ m ; contrôle : $2 \times 9^2 = 2 \times 81 = 162$.

::: resultat
Chaque carré a un côté de $9$ m.
:::

::: attention Erreur fréquente
S'arrêter à $c^2 = 81$ et répondre $81$ : il reste à prendre la racine carrée.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Un potager d'aire A + B",
            "partie": _PYT,
            "enonce": r"Le collège veut un potager carré G dont l'aire est égale à la somme des aires des potagers A et B. Cocher les affirmations vraies.",
            "choix": [
                r"L'aire du potager G est $11{,}56$ m².",
                r"Le côté du potager G mesure $1{,}6 + 3 = 4{,}6$ m.",
                r"Le côté du potager G mesure $\sqrt{11{,}56} = 3{,}4$ m.",
                r"Le côté du potager G mesure $11{,}56 \div 2 = 5{,}78$ m.",
                r"On peut vérifier que $3{,}4 \times 3{,}4 = 11{,}56$.",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""1. **Additionner les aires** : $2{,}56 + 9 = 11{,}56$ m² (figure).
2. **Le côté** : c'est la racine carrée de l'aire, $\sqrt{11{,}56} = 3{,}4$ m, car $3{,}4 \times 3{,}4 = 11{,}56$.
3. **Écarter les pièges** : $1{,}6 + 3 = 4{,}6$ additionne les côtés, et $4{,}6^2 = 21{,}16 \neq 11{,}56$ ; diviser par $2$ ne donne pas une racine carrée.

::: resultat
Vraies : l'aire de G est $11{,}56$ m² ; son côté mesure $\sqrt{11{,}56} = 3{,}4$ m ; on vérifie $3{,}4 \times 3{,}4 = 11{,}56$.
:::

::: attention Erreur fréquente
Additionner les côtés : la racine d'une somme n'est pas la somme des racines, $\sqrt{2{,}56 + 9} \neq \sqrt{2{,}56} + \sqrt{9}$.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Un potager d'aire B + C",
            "partie": _PYT,
            "enonce": r"Un potager carré H a pour aire la somme des aires des potagers B et C. Combien mesure son côté ?",
            "choix": [
                r"$\sqrt{23} \approx 4{,}8$ m",
                r"$3 + \sqrt{14} \approx 6{,}7$ m",
                r"$11{,}5$ m",
                r"$23$ m",
            ],
            "bonne": 0,
            "explication": r"""1. **L'aire du potager H** : $9 + 14 = 23$ m² (figure).
2. **Son côté** : $\sqrt{23}$ m ; comme $4^2 = 16 < 23 < 25 = 5^2$, il est entre $4$ m et $5$ m.
3. **Une valeur approchée** : la calculatrice donne $\sqrt{23} \approx 4{,}796$, soit $\sqrt{23} \approx 4{,}8$ m au dixième.

::: resultat
Le côté du potager H mesure $\sqrt{23} \approx 4{,}8$ m.
:::

::: attention Erreur fréquente
Ajouter les côtés de B et de C ($3 + \sqrt{14} \approx 6{,}7$ m) : c'est l'aire qui est la somme, pas le côté.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
