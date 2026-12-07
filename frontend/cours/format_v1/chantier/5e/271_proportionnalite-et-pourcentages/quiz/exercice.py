# -*- coding: utf-8 -*-
r"""Épreuve de synthèse du chapitre « Proportionnalité et pourcentages » (5e, notion 271).

Consigne du 2026-12-05 : en 5e, 2 quiz de cours + l'épreuve (8 questions, 25 min, parties dans l'ordre du cours).
La sortie des 56 élèves au parc de loisirs, plan au 1/5 000 (figure). Vélos : formule Simple 3 €/h (proportionnelle) ou
formule Club 5 € + 2 €/h (non) ; 4 glaces 9,20 € → 10 glaces 23 € ; taboulé 1,2 kg pour 8 → 8,4 kg pour 56 ; canoë 42/56 = 75 % ; entrée
12 € − 15 % = 10,20 € (et non 10,80 €) ; course d'orientation 36 cm → 1,8 km ; plage – base 6 cm → 300 m ; dépliant
1,8 km pour 9 cm → 1/20 000. Quatre parties du cours, dans l'ordre. Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Reconnaître une situation de proportionnalité",
    "Calculer une quatrième proportionnelle",
    "Proportions et pourcentages",
    "Échelles",
]
_REC, _QP, _POUR, _ECH = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la sortie au parc de loisirs",
    "intro": "Une épreuve en 8 questions : reconnaître la proportionnalité, calculer une quatrième proportionnelle, un pourcentage, une remise et utiliser l’échelle d’un plan.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Les $56$ élèves de 5e passent une journée au parc de loisirs du lac. Le plan du parc est à l’échelle $\dfrac{1}{5\,000}$ (figure).""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "La location de vélos",
            "partie": _REC,
            "enonce": r"Pour louer un vélo, le parc propose deux formules : formule Simple, $3$ € par heure ; formule Club, $5$ € puis $2$ € par heure. Pour quelle formule le prix est-il proportionnel à la durée ?",
            "choix": [r"La formule Simple seulement", r"La formule Club seulement", r"Les deux formules", r"Aucune des deux"],
            "bonne": 0,
            "explication": r"""1. **Calculer quelques prix** : pour $1$ h, $2$ h et $4$ h, la formule Simple coûte $3$ €, $6$ € et $12$ € ; la formule Club coûte $7$ €, $9$ € et $13$ € (figure).
2. **Les quotients de la formule Simple** : $3 \div 1 = 6 \div 2 = 12 \div 4 = 3$ : un même coefficient, donc proportionnalité.
3. **Les quotients de la formule Club** : $7 \div 1 = 7$, mais $9 \div 2 = 4{,}5$ : les $5$ € fixes empêchent la proportionnalité.

::: resultat
La formule Simple seulement.
:::

::: attention Erreur fréquente
Croire que la formule Club est proportionnelle parce que le prix augmente avec la durée : pour $2$ h, on paie $9$ €, et non $2 \times 7 = 14$ €.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Les glaces du snack",
            "partie": _QP,
            "enonce": r"Au snack, $4$ glaces coûtent $9{,}20$ €. Maëlle affirme que $10$ glaces coûtent $23$ €.",
            "reponse": True,
            "explication": r"""1. **Passer par l’unité** : une glace coûte $9{,}20 \div 4 = 2{,}30$ € (figure).
2. **Multiplier** : $10$ glaces coûtent $10 \times 2{,}30 = 23$ €.
3. **Conclure** : Maëlle a raison ; le coefficient de proportionnalité est $2{,}3$.

::: resultat
Vrai : $10 \times 2{,}30 = 23$ €.
:::

::: attention Erreur fréquente
Ajouter $6$ aux deux lignes, comme si $10$ glaces coûtaient $9{,}20 + 6 = 15{,}20$ € : dans une situation de proportionnalité, on multiplie, on n’ajoute pas un même nombre.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Le taboulé du pique-nique",
            "partie": _QP,
            "enonce": r"Pour $8$ élèves, la cantine prévoit $1{,}2$ kg de taboulé. Quelle masse de taboulé faut-il pour les $56$ élèves ?",
            "nature": "nombre",
            "reponses": ["8,4"],
            "placeholder": "masse en kg",
            "unite": "kg",
            "acceptees": ["8,4"],
            "refusees": ["49,2", "67,2", "9,6"],
            "explication": r"""1. **Comparer les effectifs** : $56 = 7 \times 8$ : il y a $7$ fois plus d’élèves (figure).
2. **Multiplier la masse** : $7 \times 1{,}2 = 8{,}4$ kg.
3. **Contrôler par l’unité** : $1{,}2 \div 8 = 0{,}15$ kg par élève, et $56 \times 0{,}15 = 8{,}4$ kg.

::: resultat
$8{,}4$ kg
:::

::: attention Erreur fréquente
Ajouter $48$ des deux côtés, élèves et kilogrammes : $1{,}2 + 48 = 49{,}2$ kg n’a pas de sens ; on multiplie les deux lignes par $7$.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "L’activité canoë",
            "partie": _POUR,
            "enonce": r"$42$ des $56$ élèves choisissent l’activité canoë. Quel pourcentage des élèves cela représente-t-il ?",
            "choix": [r"$75\,\%$", r"$42\,\%$", r"$25\,\%$", r"$14\,\%$"],
            "bonne": 0,
            "explication": r"""1. **La proportion** : partie sur total, $\dfrac{42}{56}$ (figure).
2. **Simplifier** : $42 = 3 \times 14$ et $56 = 4 \times 14$, donc la proportion vaut $\dfrac{3}{4}$.
3. **En pourcentage** : $\dfrac{3}{4} = \dfrac{75}{100} = 75\,\%$.

::: resultat
$75\,\%$ des élèves
:::

::: attention Erreur fréquente
Répondre $42\,\%$ : $42$ est un effectif, pas un pourcentage ; on le divise par le total, $56$.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "La remise de groupe",
            "partie": _POUR,
            "enonce": r"L’entrée coûte $12$ € par élève, avec une remise de $15\,\%$ pour les groupes. Léo affirme que chaque élève paiera $10{,}80$ €.",
            "reponse": False,
            "explication": r"""1. **Le montant de la remise** : $12 \times \dfrac{15}{100} = 1{,}80$ € (figure).
2. **Le prix payé** : on soustrait la remise : $12 - 1{,}80 = 10{,}20$ €.
3. **Conclure** : $10{,}80$ € correspondrait à une remise de $10\,\%$, soit $1{,}20$ € ; Léo a tort.

::: resultat
Faux : chaque élève paie $10{,}20$ €.
:::

::: attention Erreur fréquente
Confondre la remise ($1{,}80$ €) et le prix payé ($10{,}20$ €), ou calculer $10\,\%$ au lieu de $15\,\%$.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "La course d’orientation",
            "partie": _ECH,
            "enonce": r"Sur le plan du parc, le parcours de la course d’orientation mesure $36$ cm. Quelle est sa longueur réelle, en km ?",
            "nature": "nombre",
            "reponses": ["1,8"],
            "placeholder": "longueur en km",
            "unite": "km",
            "acceptees": ["1,8"],
            "refusees": ["180", "18", "0,18"],
            "explication": r"""1. **Lire l’échelle** : $1$ cm sur le plan représente $5\,000$ cm en réalité (figure).
2. **Multiplier** : $36 \times 5\,000 = 180\,000$ cm.
3. **Convertir** : $180\,000$ cm $= 1\,800$ m $= 1{,}8$ km.

::: resultat
$1{,}8$ km
:::

::: attention Erreur fréquente
Oublier de convertir : $180\,000$ est un nombre de centimètres ; $1$ km $= 100\,000$ cm.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Lire le plan",
            "partie": _ECH,
            "enonce": r"Sur le plan (figure), la plage et la base de canoës sont à $6$ cm l’une de l’autre. Cocher toutes les affirmations justes.",
            "choix": [
                r"Sur ce plan, $1$ cm représente $50$ m.",
                r"En ligne droite, la plage et la base de canoës sont à $300$ m l’une de l’autre.",
                r"Un ponton de $20$ m de long mesure $4$ cm sur le plan.",
                r"L’échelle signifie que $5\,000$ cm du plan représentent $1$ cm en réalité.",
                r"Une distance réelle de $1$ km mesure $20$ cm sur le plan.",
            ],
            "bonnes": [0, 1, 4],
            "explication": r"""1. **Ce que représente $1$ cm** : $5\,000$ cm, soit $50$ m (figure).
2. **Du plan à la réalité, et retour** : $6 \times 50 = 300$ m ; $1$ km $= 1\,000$ m et $1\,000 \div 50 = 20$ cm.
3. **Les erreurs** : un ponton de $20$ m mesure $20 \div 50 = 0{,}4$ cm ; l’échelle se lit « $1$ cm du plan pour $5\,000$ cm réels », pas l’inverse.

::: resultat
Vraies : $1$ cm représente $50$ m ; la plage et la base sont à $300$ m ; $1$ km mesure $20$ cm sur le plan.
:::

::: attention Erreur fréquente
Lire l’échelle à l’envers : le plan est plus petit que la réalité ; pour passer d’une longueur réelle au plan, on divise par $5\,000$.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "L’échelle du dépliant",
            "partie": _ECH,
            "enonce": r"Sur le dépliant du parc, le même parcours de $1{,}8$ km mesure $9$ cm. Quelle est l’échelle du dépliant ?",
            "choix": [r"$\dfrac{1}{20\,000}$", r"$\dfrac{1}{2\,000}$", r"$\dfrac{1}{200}$", r"$\dfrac{9}{1{,}8}$"],
            "bonne": 0,
            "explication": r"""1. **La même unité** : $1{,}8$ km $= 180\,000$ cm (figure).
2. **Ce que représente $1$ cm** : $180\,000 \div 9 = 20\,000$ cm.
3. **Conclure et contrôler** : l’échelle est $\dfrac{1}{20\,000}$ ; contrôle : $9 \times 20\,000 = 180\,000$.

::: resultat
$\dfrac{1}{20\,000}$
:::

::: attention Erreur fréquente
Écrire $\dfrac{9}{1{,}8}$ sans convertir : les deux longueurs doivent être dans la même unité, ici le centimètre.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
