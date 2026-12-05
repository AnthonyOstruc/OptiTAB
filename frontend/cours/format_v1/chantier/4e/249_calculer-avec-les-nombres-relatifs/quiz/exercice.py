# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Calculer avec les nombres relatifs » (4e, notion 249).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
Le réservoir du barrage : niveau repéré par rapport à une marque ; lundi matin 18 cm ; variations de la semaine
−7, −9, +4, −12, +5 (soirs : 11, 2, 6, −6, −1). Jeudi : 24 × (−0,5) = −12 ; mardi : −9 en 6 h, soit −1,5 cm/h ;
été : (−28) : (−3,5) = 8 jours ; prévision −1 + 3 × (−4) + 2 × 5 = −3 ; moyenne (−19)/5 = −3,8 ;
écart 18 − (−6) = 24 ; pour remonter à 10 cm : 10 − (−1) = 11. Les cinq parties du cours dans l'ordre.
Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Rappels : opposés, addition et soustraction",
    "Multiplier des nombres relatifs",
    "Diviser des nombres relatifs",
    "Enchaîner les calculs : les priorités",
    "Résoudre des problèmes avec des relatifs",
]
_ADD, _MUL, _DIV, _PRIO, _PB = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le réservoir du barrage",
    "intro": "Une épreuve en 8 questions : suivre le niveau de l'eau d'un réservoir avec des additions, des produits et des quotients de relatifs, les priorités, une moyenne, un écart et une variation.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Le niveau de l'eau d'un réservoir est repéré par rapport à une marque peinte sur le barrage : un niveau positif est au-dessus de la marque, un niveau négatif en dessous.

Lundi matin, le niveau est de $18$ cm. Le tableau donne la variation du niveau (en cm) au cours de chaque journée de la semaine (figure).""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Le niveau mardi soir",
            "partie": _ADD,
            "enonce": r"Quel est le niveau de l'eau mardi soir ?",
            "choix": [
                r"$2$ cm",
                r"$34$ cm",
                r"$-2$ cm",
                r"$-16$ cm",
            ],
            "bonne": 0,
            "explication": r"""1. **Lundi** : $18 + (-7) = 11$ ; deux nombres de signes contraires, on soustrait les distances à zéro, $18 - 7 = 11$, et on garde le signe de $18$ (figure).
2. **Mardi** : $11 + (-9) = 2$, car $11 - 9 = 2$ et $11$ est plus loin de zéro que $-9$.
3. **Contrôler** : le niveau a baissé de $7 + 9 = 16$ cm en deux jours, et $18 - 16 = 2$.

::: resultat
Mardi soir, le niveau est de $2$ cm au-dessus de la marque.
:::

::: attention Erreur fréquente
Oublier le niveau de départ et répondre $(-7) + (-9) = -16$ cm : c'est la variation des deux jours, pas le niveau.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "La baisse de jeudi",
            "partie": _MUL,
            "enonce": r"Jeudi, le niveau a baissé régulièrement de $0{,}5$ cm par heure pendant $24$ heures. Affirmation : cela donne bien la variation $-12$ cm du tableau.",
            "reponse": True,
            "explication": r"""1. **Traduire** : une baisse de $0{,}5$ cm par heure est une variation de $-0{,}5$ cm chaque heure (figure).
2. **Multiplier** : $24 \times (-0{,}5)$ ; signes contraires, le produit est négatif ; $24 \times 0{,}5 = 12$, donc $24 \times (-0{,}5) = -12$.
3. **Comparer** : le tableau indique $-12$ cm pour jeudi ; l'affirmation est vraie.

::: resultat
Vrai : $24 \times (-0{,}5) = -12$ cm.
:::

::: attention Erreur fréquente
Écrire $24 \times (-0{,}5) = 12$ en oubliant le signe : une baisse répétée donne une variation négative.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La baisse de mardi, heure par heure",
            "partie": _DIV,
            "enonce": r"Mardi, la baisse de $9$ cm s'est faite régulièrement en $6$ heures, vanne ouverte. Quelle a été la variation du niveau chaque heure, en cm ?",
            "nature": "nombre",
            "reponses": ["-1,5"],
            "acceptees": ["-1,5", "-3/2", "-9/6"],
            "refusees": ["1,5", "-54", "-15"],
            "unite": "cm",
            "placeholder": "variation par heure",
            "explication": r"""1. **Poser la division** : on partage la variation $-9$ cm en $6$ parts égales : $(-9) : 6$ (figure).
2. **Le signe et la valeur** : signes contraires, le quotient est négatif ; $9 : 6 = 1{,}5$, donc $(-9) : 6 = -1{,}5$.
3. **Contrôler par le produit** : $(-1{,}5) \times 6 = -9$ ; on retrouve la variation de mardi.

::: resultat
Le niveau a varié de $-1{,}5$ cm par heure.
:::

::: attention Erreur fréquente
Répondre $1{,}5$ : le niveau baisse, la variation par heure est négative, comme la variation de la journée.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Une baisse en été",
            "partie": _DIV,
            "enonce": r"En été, le niveau baisse de $3{,}5$ cm par jour. Combien de jours faut-il pour une variation de $-28$ cm ?",
            "choix": [
                r"$8$ jours",
                r"$-8$ jours",
                r"$98$ jours",
                r"$24{,}5$ jours",
            ],
            "bonne": 0,
            "explication": r"""1. **Poser la division** : on cherche combien de fois la variation $-3{,}5$ cm est contenue dans $-28$ cm : $(-28) : (-3{,}5)$ (figure).
2. **Le signe et la valeur** : même signe, le quotient est positif ; $28 : 3{,}5 = 8$.
3. **Contrôler par le produit** : $8 \times (-3{,}5) = -28$ ; un nombre de jours est bien positif.

::: resultat
Il faut $8$ jours.
:::

::: attention Erreur fréquente
Multiplier au lieu de diviser : $28 \times 3{,}5 = 98$ ; ou garder un signe moins, alors qu'un quotient de deux négatifs est positif.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Une prévision avec les priorités",
            "partie": _PRIO,
            "enonce": r"Vendredi soir, le niveau est de $-1$ cm. Pour la semaine suivante, on prévoit $3$ jours de baisse de $4$ cm par jour, puis $2$ jours de hausse de $5$ cm par jour. On calcule le niveau prévu avec $N = -1 + 3 \times (-4) + 2 \times 5$. Que vaut $N$ ?",
            "choix": [
                r"$-3$ cm",
                r"$2$ cm",
                r"$-30$ cm",
                r"$21$ cm",
            ],
            "bonne": 0,
            "explication": r"""1. **Les multiplications d'abord** : $3 \times (-4) = -12$ et $2 \times 5 = 10$ (figure).
2. **Puis les additions, de gauche à droite** : $N = -1 + (-12) + 10 = -13 + 10$.
3. **Conclure** : $N = -3$ ; le niveau prévu est $3$ cm sous la marque.

::: resultat
$N = -3$ cm.
:::

::: attention Erreur fréquente
Calculer de gauche à droite sans priorité : $(-1 + 3) \times (-4) = -8$, puis $(-8 + 2) \times 5 = -30$ ; les multiplications passent avant les additions.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "La variation moyenne",
            "partie": _PRIO,
            "enonce": r"La variation moyenne du niveau par jour, sur les cinq jours du tableau, est $M = \dfrac{(-7) + (-9) + 4 + (-12) + 5}{5}$. Cocher les affirmations vraies.",
            "choix": [
                r"On calcule d'abord le numérateur : le trait de fraction joue le rôle de parenthèses.",
                r"Le numérateur vaut $-37$.",
                r"$M = -3{,}8$ cm.",
                r"$M$ est positif, car on divise par $5$, qui est positif.",
                r"En moyenne, le niveau a baissé de $3{,}8$ cm par jour.",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""1. **Le trait de fraction** : il joue le rôle de parenthèses ; on calcule le numérateur avant de diviser (figure).
2. **Le numérateur** : les baisses font $-7 - 9 - 12 = -28$, les hausses $4 + 5 = 9$, donc $-28 + 9 = -19$ (et non $-37$, qui change le signe des hausses).
3. **Diviser** : $M = \dfrac{-19}{5} = -3{,}8$ ; signes contraires, le quotient est négatif : en moyenne, le niveau baisse de $3{,}8$ cm par jour.

::: resultat
Vraies : on calcule d'abord le numérateur, car le trait de fraction joue le rôle de parenthèses ; $M = -3{,}8$ cm ; en moyenne, le niveau a baissé de $3{,}8$ cm par jour.
:::

::: attention Erreur fréquente
Écrire $(-7) + (-9) + 4 + (-12) + 5 : 5$ sans parenthèses : seule la dernière variation serait divisée par $5$.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "L'écart des niveaux de la semaine",
            "partie": _PB,
            "enonce": r"On relève le niveau lundi matin, puis chaque soir de la semaine. Quel est l'écart, en cm, entre le niveau le plus haut et le niveau le plus bas relevés ?",
            "nature": "nombre",
            "reponses": ["24"],
            "acceptees": ["24", "24,0"],
            "refusees": ["12", "-24", "17"],
            "unite": "cm",
            "placeholder": "écart",
            "explication": r"""1. **Les niveaux relevés** : lundi matin $18$, puis les soirs $11$ ; $2$ ; $6$ ; $6 + (-12) = -6$ ; $-6 + 5 = -1$ (figure).
2. **Le plus haut et le plus bas** : le plus haut est $18$ cm (lundi matin), le plus bas $-6$ cm (jeudi soir).
3. **L'écart** : la plus grande valeur moins la plus petite, $18 - (-6) = 18 + 6 = 24$ cm.

::: resultat
L'écart est de $24$ cm.
:::

::: attention Erreur fréquente
Calculer $18 + (-6) = 12$ : un écart se calcule par une soustraction, la plus grande valeur moins la plus petite, et il est toujours positif.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Remonter au niveau voulu",
            "partie": _PB,
            "enonce": r"Vendredi soir, le niveau est de $-1$ cm. Quelle variation faut-il pour que le niveau remonte à $10$ cm au-dessus de la marque ?",
            "choix": [
                r"$+11$ cm",
                r"$+9$ cm",
                r"$-11$ cm",
                r"$-9$ cm",
            ],
            "bonne": 0,
            "explication": r"""1. **La formule** : variation $=$ valeur finale $-$ valeur initiale (figure).
2. **Calculer** : $10 - (-1) = 10 + 1 = 11$ ; soustraire $-1$, c'est ajouter son opposé $1$.
3. **Contrôler** : $-1 + 11 = 10$ ; la variation est positive, c'est une hausse.

::: resultat
Il faut une variation de $+11$ cm.
:::

::: attention Erreur fréquente
Calculer $10 + (-1) = 9$ : il faut d'abord remonter de $1$ cm jusqu'à la marque, puis de $10$ cm au-dessus.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
