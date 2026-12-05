# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Mélanges, solutions et masse volumique » (PC 3e, notion 517).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
La saumure de Lucie : 1,000 L d'eau du robinet + 155 g de gros sel → 1 155 g de saumure, 1 050 mL, ρ = 1,10 g/mL ;
solubilité du sel 360 g/L ; grains d'argile retirés par filtration ; pomme de terre crue 1,08 g/mL (test traditionnel :
la saumure est assez salée quand la pomme de terre flotte). Les cinq parties du cours. Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Corps purs et mélanges",
    "Les solutions",
    "Séparer les constituants d’un mélange",
    "La masse volumique",
    "Flotter ou couler",
]
_MEL, _SOL, _SEP, _RHO, _FLOT = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la saumure de Lucie",
    "intro": "Une épreuve en 8 questions : mélange homogène, soluté et solvant, masse et solubilité, filtration, masse volumique, flotter ou couler.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Lucie prépare une saumure pour conserver des olives. Elle verse $155$ g de gros sel dans $1{,}000$ L d’eau du robinet et agite jusqu’à ce que le sel ait disparu. Le gros sel contenait quelques impuretés insolubles, de minuscules grains d’argile, qui troublent légèrement le liquide. Elle mesure ensuite le volume de la saumure obtenue.

Pour savoir si sa saumure est assez salée, Lucie utilise une méthode de grand-mère : on y dépose une pomme de terre crue ; si elle flotte, la saumure est prête. Les données sont dans le tableau (figure).""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "La saumure, une fois filtrée",
            "partie": _MEL,
            "enonce": r"Une fois filtrée, la saumure est un liquide limpide et incolore. Qu’est-ce que c’est ?",
            "choix": [
                r"Un mélange homogène : on ne distingue pas l’eau et le sel, mais les deux sont là.",
                r"Un corps pur, puisqu’on ne voit qu’un seul liquide.",
                r"Un mélange hétérogène, puisqu’il contient du sel.",
                r"De l’eau pure : le sel a disparu.",
            ],
            "bonne": 0,
            "explication": r"""1. **Observer** : on ne distingue qu’un seul liquide, limpide ; le mélange est donc homogène (figure).
2. **Compter les espèces** : la saumure contient de l’eau et du sel dissous ; avec deux espèces, ce n’est pas un corps pur.
3. **Le sel n’a pas disparu** : il est dispersé dans l’eau en particules trop petites pour être vues ; on le sent d’ailleurs au goût.

::: resultat
La saumure filtrée est un mélange homogène d’eau et de sel.
:::

::: attention Erreur fréquente
Confondre « limpide » et « pur » : un liquide limpide peut contenir des espèces dissoutes invisibles.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Le solvant de la saumure",
            "partie": _SOL,
            "enonce": r"Dans la saumure de Lucie, quel est le solvant ?",
            "choix": [r"L’eau", r"Le sel", r"La saumure", r"Les grains d’argile"],
            "bonne": 0,
            "explication": r"""1. **Le solvant** est le liquide qui dissout : ici, l’eau (figure).
2. **Le soluté** est l’espèce dissoute : le sel ; **la solution** est le mélange obtenu : la saumure.
3. **Les grains d’argile** ne se dissolvent pas : ils ne font pas partie de la solution, on les retire.

::: resultat
Le solvant est l’eau ; le sel est le soluté et la saumure, la solution.
:::

::: attention Erreur fréquente
Inverser soluté et solvant : le solvant est le liquide, présent en grande quantité, qui dissout l’autre espèce.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La masse de la saumure",
            "partie": _SOL,
            "enonce": r"Quelle est la masse de la saumure obtenue, en grammes ? On néglige la masse des grains d’argile.",
            "nature": "nombre",
            "reponses": ["1155"],
            "acceptees": ["1155", "1 155", "1155,0"],
            "refusees": ["1000", "155", "845", "1050"],
            "placeholder": "masse en g",
            "explication": r"""1. **La masse de l’eau** : l’eau a une masse volumique de $1{,}00$ g/mL, donc $1{,}000$ L $= 1\,000$ mL d’eau ont une masse de $1\,000$ g (figure).
2. **La masse se conserve** lors d’une dissolution : $m_{\text{solution}} = m_{\text{solvant}} + m_{\text{soluté}}$.
3. **Calculer** : $1\,000 + 155 = 1\,155$ g.

::: resultat
La saumure a une masse de $1\,155$ g.
:::

::: attention Erreur fréquente
Penser que le sel dissous ne pèse plus rien parce qu’on ne le voit plus : sa masse s’ajoute à celle de l’eau.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "Tout le sel se dissout-il ?",
            "partie": _SOL,
            "enonce": r"Affirmation : « Les $155$ g de sel se dissolvent entièrement dans $1{,}000$ L d’eau : la saumure n’est pas saturée. »",
            "reponse": True,
            "explication": r"""1. **Calculer la masse maximale dissoute** : solubilité × volume d’eau, soit $360 \times 1{,}000 = 360$ g (figure).
2. **Comparer** : $155$ g $< 360$ g.
3. **Conclure** : tout le sel se dissout et la solution n’est pas saturée ; on pourrait encore dissoudre $360 - 155 = 205$ g de sel.

::: resultat
Vrai : $155 < 360$, tout le sel se dissout ; la saumure n’est pas saturée.
:::

::: attention Erreur fréquente
Comparer $155$ g à $1{,}000$ L sans calculer la masse maximale : on multiplie d’abord la solubilité par le volume d’eau, en litres.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Retirer les grains d’argile",
            "partie": _SEP,
            "enonce": r"Comment Lucie peut-elle retirer les minuscules grains d’argile qui troublent la saumure, sans retirer le sel ?",
            "choix": [
                r"Par filtration : le filtre retient les grains et laisse passer la saumure.",
                r"Par évaporation : en chauffant, les grains d’argile s’évaporent.",
                r"Par distillation : on récupère l’eau pure dans un autre récipient.",
                r"En ajoutant de l’eau : les grains finissent par se dissoudre.",
            ],
            "bonne": 0,
            "explication": r"""1. **Observer** : les grains d’argile sont solides et ne se dissolvent pas ; le mélange est hétérogène (figure).
2. **Choisir la technique** : la filtration retient les particules solides ; le sel, dissous, traverse le filtre avec l’eau.
3. **Écarter les autres** : l’évaporation et la distillation retirent l’eau, pas l’argile ; et l’argile ne se dissout pas, même avec plus d’eau.

::: resultat
Par filtration : le filtrat est une saumure limpide, toujours salée.
:::

::: attention Erreur fréquente
Croire que la filtration retire aussi le sel : elle n’arrête que les grains visibles, pas les espèces dissoutes.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "La masse volumique de la saumure",
            "partie": _RHO,
            "enonce": r"Calculer la masse volumique de la saumure, en g/mL, arrondie au centième.",
            "nature": "nombre",
            "reponses": ["1,10"],
            "acceptees": ["1,10", "1,1", "1.10"],
            "refusees": ["0,91", "1,155", "1,05", "0,15"],
            "placeholder": "en g/mL",
            "explication": r"""1. **Les deux mesures** : la masse de la saumure, $m = 1\,155$ g, et son volume, $V = 1\,050$ mL (figure).
2. **La formule** : $\rho = \dfrac{m}{V}$, la masse divisée par le volume.
3. **Calculer** : $\rho = \dfrac{1\,155}{1\,050} = 1{,}10$ g/mL.

::: resultat
La saumure a une masse volumique de $1{,}10$ g/mL.
:::

::: attention Erreur fréquente
Diviser le volume par la masse ($1\,050 \div 1\,155 \approx 0{,}91$) : la masse volumique est une masse divisée par un volume.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Le test de la pomme de terre",
            "partie": _FLOT,
            "enonce": r"Lucie dépose la pomme de terre crue dans sa saumure. Que se passe-t-il ?",
            "choix": [
                r"Elle flotte, car $1{,}08$ g/mL est plus petit que $1{,}10$ g/mL : la saumure est prête.",
                r"Elle coule, car $1{,}08$ g/mL est plus grand que $1{,}00$ g/mL.",
                r"Elle coule, car une pomme de terre est lourde.",
                r"Elle reste à mi-hauteur, car les deux masses volumiques sont proches.",
            ],
            "bonne": 0,
            "explication": r"""1. **Comparer au bon liquide** : la pomme de terre est dans la saumure ($1{,}10$ g/mL), pas dans l’eau pure (figure).
2. **Comparer** : $1{,}08 < 1{,}10$ ; la pomme de terre est moins dense que la saumure.
3. **Conclure** : elle flotte, presque entièrement immergée, car les deux valeurs sont proches ; la saumure est prête.

::: resultat
La pomme de terre flotte ; la saumure est assez salée.
:::

::: attention Erreur fréquente
Comparer à la masse volumique de l’eau ($1{,}00$ g/mL) : on compare toujours à celle du liquide où se trouve l’objet.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Flotter ou couler, en changeant le liquide ou l’objet",
            "partie": _FLOT,
            "enonce": r"Cocher les affirmations justes.",
            "choix": [
                r"Dans de l’eau du robinet ($1{,}00$ g/mL), cette pomme de terre coulerait.",
                r"Coupée en deux, chaque moitié coulerait dans la saumure de Lucie.",
                r"Une bille de bois de masse volumique $0{,}65$ g/cm³ flotterait aussi sur la saumure.",
                r"En ajoutant de l’eau à la saumure, Lucie l’aiderait à porter la pomme de terre.",
                r"Dans une saumure moins salée, de masse volumique $1{,}05$ g/mL, la pomme de terre coulerait.",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""1. **Changer de liquide** : $1{,}08 > 1{,}00$ et $1{,}08 > 1{,}05$, la pomme de terre coule dans l’eau du robinet et dans la saumure à $1{,}05$ g/mL (vrai, vrai) ; ajouter de l’eau dilue la saumure, sa masse volumique baisse : cela n’aide pas (faux) (figure).
2. **Couper l’objet** : chaque moitié est faite de la même matière, de même masse volumique $1{,}08$ g/mL ; elle flotte encore (faux).
3. **Le bois** : $0{,}65$ g/cm³ $= 0{,}65$ g/mL $< 1{,}10$ g/mL ; la bille flotte (vrai).

::: resultat
Vraies : la pomme de terre coulerait dans l’eau du robinet ; la bille de bois flotterait ; elle coulerait dans une saumure à $1{,}05$ g/mL.
:::

::: attention Erreur fréquente
Croire qu’un morceau plus petit flotte mieux : flotter dépend de la masse volumique, pas de la taille de l’objet.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
