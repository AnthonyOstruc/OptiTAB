# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Nombres rationnels et fractions » (3e, notion 233).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
Un trail en relais de 81 km : Inès court les 2/9 du parcours (18 km), Malo les 7/27 (21 km) ; ensemble 13/27, il reste
14/27 ; Sacha court les 4/7 du reste = 8/27 du parcours (24 km) ; Lou termine : 6/27 = 2/9 (18 km). Ravitaillement
tous les 27/4 km (81 ÷ 27/4 = 12 portions) ; Malo court 21 km en 7/3 h (2 h 20 min, 9 km/h).
Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Nombres rationnels",
    "Additionner et soustraire",
    "Multiplier et diviser",
    "Fraction d’une quantité",
    "Comparer des fractions",
]
_RAT, _ADD, _MUL, _QTE, _COMP = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : un trail en relais",
    "intro": "Une épreuve en 8 questions : écriture décimale, fraction d'une distance, somme, comparaison, division par une fraction, fraction du reste, vitesse et valeurs approchées.",
    "duree": 25,
    "parties": [_RAT, _ADD, _MUL, _QTE, _COMP],
    "contexte": r"""Inès, Malo, Sacha et Lou courent, dans cet ordre, un trail en relais de $81$ km.

Inès court les $\dfrac{2}{9}$ du parcours et Malo les $\dfrac{7}{27}$ du parcours. Sacha court ensuite les $\dfrac{4}{7}$ de la distance qui reste, puis Lou termine la course.""",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "L'écriture décimale d'une part",
            "partie": _RAT,
            "enonce": r"Quelle est l'écriture décimale de $\dfrac{2}{9}$, la part du parcours courue par Inès ?",
            "choix": [
                r"$0{,}222\ldots$, avec des $2$ sans fin",
                r"$0{,}29$",
                r"$0{,}2$",
                r"$4{,}5$",
            ],
            "bonne": 0,
            "explication": r"""1. **Diviser** : on pose $2 \div 9$ ; $20 = 2 \times 9 + 2$, le quotient commence par $0{,}2$ et il reste $2$ (figure).
2. **Le reste revient** : à chaque étape, on retrouve $20$ et le reste $2$ ; le chiffre $2$ se répète sans fin.
3. **Écarter les pièges** : $0{,}29$ accole les deux nombres, $0{,}2 = \dfrac{2}{10}$ et $4{,}5 = \dfrac{9}{2}$ est l'inverse.

::: resultat
$\dfrac{2}{9} = 0{,}222\ldots$ : une écriture décimale illimitée et périodique.
:::

::: attention Erreur fréquente
Écrire $\dfrac{2}{9} = 0{,}29$ en accolant le numérateur et le dénominateur : une fraction est un quotient, on divise.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "La distance courue par Inès",
            "partie": _QTE,
            "enonce": r"Inès court $18$ km.",
            "reponse": True,
            "explication": r"""1. **Une part** : on partage $81$ km en $9$ parts égales : $81 \div 9 = 9$ km (figure).
2. **Prendre deux parts** : $2 \times 9 = 18$ km.
3. **Contrôler par le produit** : $\dfrac{2}{9} \times 81 = \dfrac{162}{9} = 18$ ; l'affirmation est vraie.

::: resultat
Vrai : Inès court $\dfrac{2}{9} \times 81 = 18$ km.
:::

::: attention Erreur fréquente
Diviser par $2$ puis multiplier par $9$ ($364{,}5$ km, plus que tout le parcours) : on divise par le dénominateur et on multiplie par le numérateur.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La part d'Inès et de Malo",
            "partie": _ADD,
            "enonce": r"Quelle fraction du parcours Inès et Malo courent-ils à eux deux ? Écrire le résultat sous forme de fraction.",
            "nature": "nombre",
            "reponses": ["13/27"],
            "acceptees": ["13/27", "26/54", "39/81"],
            "refusees": ["9/36", "14/27", "39"],
            "unite": "",
            "placeholder": "fraction du parcours",
            "explication": r"""1. **Un dénominateur commun** : $27 = 9 \times 3$, donc $\dfrac{2}{9} = \dfrac{2 \times 3}{9 \times 3} = \dfrac{6}{27}$ (figure).
2. **Additionner les numérateurs** : $\dfrac{6}{27} + \dfrac{7}{27} = \dfrac{13}{27}$.
3. **Vérifier l'irréductibilité** : $13$ est premier et ne divise pas $27$ ; en kilomètres, $18 + 21 = 39$ km et $\dfrac{39}{81} = \dfrac{13}{27}$.

::: resultat
Inès et Malo courent les $\dfrac{13}{27}$ du parcours.
:::

::: attention Erreur fréquente
Additionner numérateurs et dénominateurs : $\dfrac{2 + 7}{9 + 27} = \dfrac{9}{36}$ est faux ; on additionne des parts de même taille.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Qui court le plus ?",
            "partie": _COMP,
            "enonce": r"Qui court la plus grande distance : Inès ou Malo ?",
            "choix": [
                r"Malo, car $\dfrac{2}{9} = \dfrac{6}{27}$ et $\dfrac{6}{27} \lt \dfrac{7}{27}$",
                r"Inès, car le dénominateur $9$ est plus petit que $27$",
                r"Malo, car $7$ est plus grand que $2$",
                "Ils courent la même distance.",
            ],
            "bonne": 0,
            "explication": r"""1. **Même dénominateur** : $\dfrac{2}{9} = \dfrac{6}{27}$ ; les deux parts sont comptées en vingt-septièmes (figure).
2. **Comparer les numérateurs** : $6 \lt 7$, donc $\dfrac{2}{9} \lt \dfrac{7}{27}$ : Malo court plus.
3. **Contrôler en kilomètres** : Inès $18$ km, Malo $\dfrac{7}{27} \times 81 = 21$ km ; « $7 \gt 2$ » donne la bonne réponse avec un raisonnement faux.

::: resultat
Malo court la plus grande distance : $\dfrac{6}{27} \lt \dfrac{7}{27}$, soit $18$ km contre $21$ km.
:::

::: attention Erreur fréquente
Comparer les numérateurs ou les dénominateurs de fractions qui n'ont pas le même dénominateur : on les réécrit d'abord avec un même dénominateur.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Les postes de ravitaillement",
            "partie": _MUL,
            "enonce": r"Un poste de ravitaillement est installé tous les $\dfrac{27}{4}$ km. Ranger dans l'ordre les étapes du calcul du nombre de portions de $\dfrac{27}{4}$ km dans le parcours.",
            "etapes": [
                r"$81 \div \dfrac{27}{4} = 81 \times \dfrac{4}{27}$",
                r"$= \dfrac{81 \times 4}{27}$",
                r"$= \dfrac{3 \times 27 \times 4}{27}$",
                r"$= 3 \times 4$",
                r"$= 12$ : le parcours compte $12$ portions de $\dfrac{27}{4}$ km.",
            ],
            "explication": r"""1. **Diviser par une fraction** : c'est multiplier par son inverse, $81 \div \dfrac{27}{4} = 81 \times \dfrac{4}{27}$ (figure).
2. **Simplifier avant de multiplier** : $81 = 3 \times 27$, on simplifie par $27$ et il reste $3 \times 4$.
3. **Conclure** : $3 \times 4 = 12$ portions ; contrôle : $12 \times \dfrac{27}{4} = 3 \times 27 = 81$ km.

::: resultat
Inverse → une seule fraction → décomposition de $81$ → simplification → $12$ portions.
:::

::: attention Erreur fréquente
Multiplier par $\dfrac{27}{4}$ au lieu de son inverse : $81 \times \dfrac{27}{4} = 546{,}75$, bien plus que le nombre de portions possibles.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "La part de Sacha",
            "partie": _QTE,
            "enonce": r"Sacha court les $\dfrac{4}{7}$ de la distance qui reste après les relais d'Inès et de Malo. Cocher les affirmations vraies.",
            "choix": [
                r"Après Inès et Malo, il reste les $\dfrac{14}{27}$ du parcours.",
                r"Sacha court les $\dfrac{8}{27}$ du parcours.",
                r"Sacha court les $\dfrac{4}{7}$ du parcours.",
                r"Sacha court $24$ km.",
                r"La part de Sacha se calcule par $\dfrac{4}{7} + \dfrac{14}{27}$.",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""1. **Le reste** : $1 - \dfrac{13}{27} = \dfrac{27}{27} - \dfrac{13}{27} = \dfrac{14}{27}$ du parcours (vrai) (figure).
2. **Fraction du reste** : « les $\dfrac{4}{7}$ de » est un produit : $\dfrac{4}{7} \times \dfrac{14}{27} = \dfrac{4 \times 2 \times 7}{7 \times 27} = \dfrac{8}{27}$ du parcours (vrai) ; ni $\dfrac{4}{7}$ du parcours, ni une somme (faux).
3. **En kilomètres** : $\dfrac{8}{27} \times 81 = 8 \times 3 = 24$ km (vrai).

::: resultat
Vraies : il reste les $\dfrac{14}{27}$ du parcours ; Sacha court les $\dfrac{8}{27}$ du parcours ; Sacha court $24$ km.
:::

::: attention Erreur fréquente
Oublier le tout de référence : les $\dfrac{4}{7}$ portent sur le reste, pas sur le parcours entier ($\dfrac{4}{7} \times 81 \approx 46$ km, impossible).
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "La vitesse de Malo",
            "partie": _MUL,
            "enonce": r"Malo court ses $21$ km en $\dfrac{7}{3}$ h. Cocher les affirmations vraies.",
            "choix": [
                r"Malo court pendant $2$ h $20$ min.",
                r"La vitesse moyenne de Malo est $21 \div \dfrac{7}{3} = 9$ km/h.",
                r"La vitesse moyenne de Malo est $21 \times \dfrac{7}{3} = 49$ km/h.",
                r"Diviser par $\dfrac{7}{3}$, c'est multiplier par $\dfrac{3}{7}$.",
                r"Malo court pendant exactement $2{,}33$ h.",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""1. **La durée** : $\dfrac{7}{3}$ h $= 2$ h $+ \dfrac{1}{3}$ h et $\dfrac{1}{3}$ h $= 20$ min (vrai) ; $2{,}33$ h n'est qu'une valeur approchée de $2{,}333\ldots$ h (faux) (figure).
2. **La vitesse** : distance divisée par durée ; diviser par $\dfrac{7}{3}$, c'est multiplier par l'inverse $\dfrac{3}{7}$ (vrai) : $21 \times \dfrac{3}{7} = 9$ km/h (vrai).
3. **Contrôler** : en $\dfrac{1}{3}$ h, Malo court $21 \div 7 = 3$ km, donc $9$ km en $1$ h ; $49$ km/h, vitesse d'une voiture, vient d'un produit au lieu d'un quotient (faux).

::: resultat
Vraies : Malo court pendant $2$ h $20$ min ; sa vitesse moyenne est $9$ km/h ; diviser par $\dfrac{7}{3}$, c'est multiplier par $\dfrac{3}{7}$.
:::

::: attention Erreur fréquente
Multiplier la distance par la durée : une vitesse est un quotient, $v = \dfrac{d}{t}$.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Comparer les quatre parts",
            "partie": _COMP,
            "enonce": r"On compare les parts du parcours des quatre coureurs. Cocher les affirmations vraies.",
            "choix": [
                r"Lou court les $\dfrac{2}{9}$ du parcours, autant qu'Inès.",
                r"$\dfrac{2}{9} \lt \dfrac{7}{27} \lt \dfrac{8}{27}$",
                r"$-\dfrac{7}{27} \lt -\dfrac{8}{27}$",
                r"$\dfrac{7}{27} \approx 0{,}26$ au centième près.",
                r"$\dfrac{7}{27} = 0{,}26$",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""1. **La part de Lou** : $\dfrac{14}{27} - \dfrac{8}{27} = \dfrac{6}{27} = \dfrac{2}{9}$, comme Inès (vrai) (figure).
2. **Comparer** : $\dfrac{6}{27} \lt \dfrac{7}{27} \lt \dfrac{8}{27}$ (vrai) ; entre deux négatifs, le plus petit est le plus loin de zéro : $-\dfrac{8}{27} \lt -\dfrac{7}{27}$ (faux).
3. **Valeur approchée** : $\dfrac{7}{27} = 0{,}259\,259\ldots \approx 0{,}26$ (vrai) ; écrire « $= 0{,}26$ » confond valeur exacte et valeur approchée (faux).

::: resultat
Vraies : Lou court les $\dfrac{2}{9}$ du parcours ; $\dfrac{2}{9} \lt \dfrac{7}{27} \lt \dfrac{8}{27}$ ; $\dfrac{7}{27} \approx 0{,}26$.
:::

::: attention Erreur fréquente
Garder l'ordre des positifs pour leurs opposés : comme $\dfrac{7}{27} \lt \dfrac{8}{27}$, on a $-\dfrac{8}{27} \lt -\dfrac{7}{27}$.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
