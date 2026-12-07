# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Puissances et notation scientifique » (4e, notion 252).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
La culture de bactéries : une bactérie au départ, le nombre double toutes les 20 min, une bactérie mesure 3 µm.
2 h = 6 doublements : 2^6 = 64 ; 10 doublements = 200 min = 3 h 20 min (2^10 = 1 024) ; 2^40 ≈ (10^3)^4 = 10^12 ;
3 µm = 3 × 10^-6 m ; file de 1 024 bactéries : 3 072 × 10^-6 m = 3,072 × 10^-3 m ; 2^30 ≈ 1,07 × 10^9 ;
file de 2^30 bactéries : 3,21 × 10^3 m, ordre de grandeur 10^3 m ; 3,21 × 10^9 m est incohérent.
Les cinq parties du cours dans l'ordre. Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Puissances d'un nombre relatif",
    "Les puissances de 10",
    "Les préfixes de nano à giga",
    "La notation scientifique",
    "Ordres de grandeur",
]
_PUI, _DIX, _PRE, _SCI, _ORD = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la culture de bactéries",
    "intro": "Une épreuve en 8 questions : puissances de 2, règles des puissances de 10, préfixe micro, notation scientifique, puis ordre de grandeur et contrôle d'un résultat.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Dans un laboratoire, on observe une culture de bactéries. Au départ, il y a une seule bactérie ; toutes les $20$ minutes, chaque bactérie se divise en deux, si bien que le nombre de bactéries double.

On suppose que cette croissance continue sans s'arrêter. Une bactérie mesure environ $3$ µm de long.""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Le nombre de bactéries au bout de 2 heures",
            "partie": _PUI,
            "enonce": r"Combien y a-t-il de bactéries au bout de $2$ heures ?",
            "choix": [
                r"$64$",
                r"$12$",
                r"$36$",
                r"$4$",
            ],
            "bonne": 0,
            "explication": r"""1. **Compter les doublements** : $2$ h $= 120$ min, et $120 \div 20 = 6$ : le nombre de bactéries double $6$ fois (figure).
2. **Écrire une puissance** : on part de $1$ et on multiplie $6$ fois par $2$, soit $2^6 = 2 \times 2 \times 2 \times 2 \times 2 \times 2$.
3. **Calculer** : $2 \to 4 \to 8 \to 16 \to 32 \to 64$, donc $2^6 = 64$.

::: resultat
Au bout de $2$ heures, il y a $2^6 = 64$ bactéries.
:::

::: attention Erreur fréquente
Compter en heures ($2^2 = 4$) ou calculer $2 \times 6 = 12$ : le nombre double à chaque période de $20$ min, et l'exposant n'est pas un facteur.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Le temps de 10 doublements",
            "partie": _PUI,
            "enonce": r"Il faut $3$ h $20$ min pour obtenir $2^{10} = 1\,024$ bactéries.",
            "reponse": True,
            "explication": r"""1. **Le nombre de doublements** : $2^{10}$ correspond à $10$ doublements à partir d'une seule bactérie (figure).
2. **La durée** : $10 \times 20$ min $= 200$ min $= 180$ min $+ 20$ min $= 3$ h $20$ min.
3. **Contrôler la valeur** : $2^{10} = 2^5 \times 2^5 = 32 \times 32 = 1\,024$. L'affirmation est vraie.

::: resultat
Vrai : $10$ doublements durent $200$ min, soit $3$ h $20$ min, et $2^{10} = 1\,024$.
:::

::: attention Erreur fréquente
Écrire $200$ min $= 2$ h $00$ : une heure compte $60$ minutes, pas $100$.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Une puissance de 2 approchée par une puissance de 10",
            "partie": _DIX,
            "enonce": r"On admet que $2^{10} \approx 10^{3}$. Sachant que $2^{40} = \left(2^{10}\right)^4$, donner l'entier $n$ tel que $2^{40} \approx 10^{n}$.",
            "nature": "nombre",
            "reponses": ["12"],
            "acceptees": ["12"],
            "refusees": ["7", "40", "81"],
            "unite": "",
            "placeholder": "un nombre entier",
            "explication": r"""1. **Remplacer** : $2^{10} \approx 10^{3}$, donc $2^{40} = \left(2^{10}\right)^4 \approx \left(10^{3}\right)^4$ (figure).
2. **Puissance d'une puissance** : $\left(10^{n}\right)^{p} = 10^{n \times p}$, donc $\left(10^{3}\right)^4 = 10^{3 \times 4} = 10^{12}$.
3. **Conclure** : $2^{40} \approx 10^{12}$, soit environ mille milliards de bactéries au bout de $40$ doublements.

::: resultat
$n = 12$ : $2^{40} \approx 10^{12}$.
:::

::: attention Erreur fréquente
Additionner les exposants ($3 + 4 = 7$) : pour une puissance d'une puissance, on les multiplie.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "La longueur d'une bactérie en mètres",
            "partie": _PRE,
            "enonce": r"La longueur d'une bactérie, $3$ µm, vaut en mètres :",
            "choix": [
                r"$3 \times 10^{-6}$ m",
                r"$3 \times 10^{-3}$ m",
                r"$3 \times 10^{-9}$ m",
                r"$3 \times 10^{6}$ m",
            ],
            "bonne": 0,
            "explication": r"""1. **Le préfixe** : « µ » signifie micro, et micro correspond à $10^{-6}$ (figure).
2. **Remplacer** : $3$ µm $= 3 \times 10^{-6}$ m.
3. **Contrôler** : une bactérie est minuscule, sa longueur en mètres doit avoir un exposant négatif ; $3 \times 10^{-6}$ m $= 0{,}000\,003$ m.

::: resultat
$3$ µm $= 3 \times 10^{-6}$ m.
:::

::: attention Erreur fréquente
Confondre micro ($10^{-6}$) avec milli ($10^{-3}$) ou nano ($10^{-9}$) : d'un préfixe au suivant, on change de $10^{3}$.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "La file de 1 024 bactéries",
            "partie": _SCI,
            "enonce": r"On aligne bout à bout les $1\,024$ bactéries. Ranger dans l'ordre les étapes du calcul de la longueur $L$ de la file, en notation scientifique.",
            "etapes": [
                r"$L = 1\,024 \times 3 \times 10^{-6}$ m",
                r"$L = 3\,072 \times 10^{-6}$ m",
                r"$L = 3{,}072 \times 10^{3} \times 10^{-6}$ m",
                r"$L = 3{,}072 \times 10^{-3}$ m",
            ],
            "explication": r"""1. **Poser le calcul** : $L = 1\,024 \times 3 \times 10^{-6}$ m, puis $1\,024 \times 3 = 3\,072$ (figure).
2. **Corriger le premier facteur** : $3\,072$ n'est pas compris entre $1$ et $10$ ; on l'écrit $3{,}072 \times 10^{3}$.
3. **Regrouper les puissances de 10** : $10^{3} \times 10^{-6} = 10^{3 + (-6)} = 10^{-3}$.

::: resultat
$L = 1\,024 \times 3 \times 10^{-6} = 3\,072 \times 10^{-6} = 3{,}072 \times 10^{3} \times 10^{-6} = 3{,}072 \times 10^{-3}$ m, environ $3$ mm.
:::

::: attention Erreur fréquente
S'arrêter à $3\,072 \times 10^{-6}$ m : l'égalité est juste, mais ce n'est pas une notation scientifique, car $3\,072 \geq 10$.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Le nombre de bactéries au bout de 10 heures",
            "partie": _SCI,
            "enonce": r"Au bout de $10$ heures, soit $30$ doublements, il y a $2^{30} \approx 1{,}07 \times 10^{9}$ bactéries. Cocher les affirmations vraies.",
            "choix": [
                r"$1{,}07 \times 10^{9}$ est une notation scientifique.",
                r"$1{,}07 \times 10^{9} > 9{,}9 \times 10^{8}$.",
                r"$10{,}7 \times 10^{8}$ est aussi une notation scientifique.",
                r"$1{,}07 \times 10^{9} = 107\,000\,000$.",
                r"Il y a plus d'un milliard de bactéries.",
            ],
            "bonnes": [0, 1, 4],
            "explication": r"""1. **La forme** : dans $1{,}07 \times 10^{9}$, on a bien $1 \leq 1{,}07 < 10$ ; dans $10{,}7 \times 10^{8}$, le premier facteur $10{,}7$ dépasse $10$ (figure).
2. **Comparer** : on compare d'abord les exposants, $9 > 8$, donc $1{,}07 \times 10^{9} > 9{,}9 \times 10^{8}$ ; et $1{,}07 \times 10^{9} > 1 \times 10^{9}$, un milliard.
3. **L'écriture décimale** : la virgule avance de $9$ rangs : $1{,}07 \times 10^{9} = 1\,070\,000\,000$, et non $107\,000\,000$.

::: resultat
Vraies : $1{,}07 \times 10^{9}$ est une notation scientifique ; $1{,}07 \times 10^{9} > 9{,}9 \times 10^{8}$ ; il y a plus d'un milliard de bactéries.
:::

::: attention Erreur fréquente
Comparer seulement les premiers facteurs ($1{,}07 < 9{,}9$) : on compare d'abord les exposants.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "L'ordre de grandeur d'une très longue file",
            "partie": _ORD,
            "enonce": r"On aligne bout à bout ces $1{,}07 \times 10^{9}$ bactéries de $3 \times 10^{-6}$ m. Quel est l'ordre de grandeur de la longueur de la file ?",
            "choix": [
                r"$10^{3}$ m",
                r"$10^{4}$ m",
                r"$10^{-54}$ m",
                r"$10^{15}$ m",
            ],
            "bonne": 0,
            "explication": r"""1. **Le produit** : longueur $= 1{,}07 \times 10^{9} \times 3 \times 10^{-6}$ m ; on regroupe : $1{,}07 \times 3 = 3{,}21$ et $10^{9} \times 10^{-6} = 10^{3}$ (figure).
2. **La notation scientifique** : la file mesure $3{,}21 \times 10^{3}$ m, soit environ $3$ km.
3. **L'ordre de grandeur** : le premier facteur $3{,}21$ est inférieur à $5$, on garde $10^{3}$ m.

::: resultat
L'ordre de grandeur de la longueur de la file est $10^{3}$ m.
:::

::: attention Erreur fréquente
Multiplier les exposants ($9 \times (-6) = -54$) ou les soustraire ($9 - (-6) = 15$) : pour un produit, on les additionne.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "vf",
            "niveau": "Approfondissement",
            "theme": "Contrôler un résultat",
            "partie": _ORD,
            "enonce": r"Une élève trouve à la calculatrice que cette file mesure $3{,}21 \times 10^{9}$ m. Ce résultat est cohérent avec une estimation faite avec les ordres de grandeur.",
            "reponse": False,
            "explication": r"""1. **Estimer** : $10^{9}$ bactéries de $3 \times 10^{-6}$ m donnent environ $3 \times 10^{9 - 6} = 3 \times 10^{3}$ m (figure).
2. **Comparer** : $3{,}21 \times 10^{9}$ m est $10^{9 - 3} = 10^{6}$ fois plus grand que l'estimation, un million de fois trop.
3. **Conclure** : le résultat n'est pas cohérent ; l'élève a sans doute tapé $10^{6}$ au lieu de $10^{-6}$. L'affirmation est fausse.

::: resultat
Faux : l'estimation donne environ $3 \times 10^{3}$ m ; $3{,}21 \times 10^{9}$ m est un million de fois trop grand.
:::

::: attention Erreur fréquente
Recopier le résultat de la calculatrice sans l'estimer : une erreur de signe sur un exposant change le résultat d'un facteur énorme.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
