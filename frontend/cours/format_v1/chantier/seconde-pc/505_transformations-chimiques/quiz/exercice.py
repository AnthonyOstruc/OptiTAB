# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Transformations chimiques » (physique-chimie Seconde, notion 505).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
La soudure des rails par aluminothermie : Fe2O3 + 2 Al → Al2O3 + 2 Fe, 50 mol d'oxyde de fer et 90 mol d'aluminium ;
produits fer et oxyde d'aluminium ; exothermique ; quotients 50 et 45 → aluminium limitant (x = 45 mol) ; 90 mol de fer ;
état final (5 mol d'oxyde de fer restant, 45 mol d'oxyde d'aluminium) ; 100 mol d'aluminium pour un mélange
stœchiométrique ; programme Python. Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Le système chimique et sa transformation",
    "L’équation de la réaction",
    "Les proportions et le réactif limitant",
    "Les effets thermiques",
    "Déterminer l’état final avec Python",
]
_I, _II, _III, _IV, _V = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : souder des rails",
    "intro": "Une épreuve en 8 questions : réactifs et produits, effet thermique, équation, réactif limitant, état final et un programme Python.",
    "duree": 25,
    "parties": [_I, _II, _III, _IV, _V],
    "contexte": r"""Pour souder deux rails de chemin de fer, on place au-dessus de l'espace qui les sépare un creuset contenant un mélange de poudre d'oxyde de fer $\mathrm{Fe_2O_3}$ et de poudre d'aluminium $\mathrm{Al}$ (figure). Une fois allumé, le mélange réagit violemment : il se forme du fer, si chaud qu'il est liquide, qui coule dans le moule et soude les rails, et de l'oxyde d'aluminium $\mathrm{Al_2O_3}$, qui flotte sur le fer. C'est l'aluminothermie.

La charge du creuset contient $50$ mol d'oxyde de fer et $90$ mol d'aluminium. La transformation est totale.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Les produits de la réaction",
            "partie": _I,
            "enonce": r"Quels sont les produits de la transformation ?",
            "choix": [
                "le fer et l'oxyde d'aluminium",
                "l'oxyde de fer et l'aluminium",
                "le fer seul",
                "l'aluminium et le fer",
            ],
            "bonne": 0,
            "explication": r"""1. **Comparer les deux états** : dans l'état initial, le creuset contient de l'oxyde de fer et de l'aluminium ; dans l'état final, du fer et de l'oxyde d'aluminium sont apparus (figure).
2. **Classer** : les espèces qui apparaissent sont les produits ; celles dont la quantité diminue, l'oxyde de fer et l'aluminium, sont les réactifs.
3. **Conclure** : les produits sont le fer et l'oxyde d'aluminium ; le fer est le produit utile, l'oxyde d'aluminium forme une croûte qu'on retire.

::: resultat
Les produits sont le fer et l'oxyde d'aluminium.
:::

::: attention Erreur fréquente
Oublier l'oxyde d'aluminium : il ne sert pas à la soudure, mais c'est bien une espèce qui apparaît, donc un produit.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "L'effet thermique",
            "partie": _IV,
            "enonce": r"Le fer sort du creuset à l'état liquide, à plus de $2\,000$ °C : la transformation est endothermique.",
            "reponse": False,
            "explication": r"""1. **Observer** : le milieu (le creuset, les rails, l'air) est fortement chauffé ; le fer formé est même fondu.
2. **Appliquer la définition** : une transformation qui cède de l'énergie au milieu extérieur, dont la température augmente, est exothermique (figure).
3. **Conclure** : l'aluminothermie est très exothermique ; c'est cette énergie qui fond le fer et chauffe les extrémités des rails.

::: resultat
Faux : la transformation est exothermique ; elle cède de l'énergie au milieu, qui s'échauffe.
:::

::: attention Erreur fréquente
Confondre les deux mots : « endo » signifie « vers l'intérieur » ; une transformation endothermique reçoit de l'énergie et refroidit le milieu, ce n'est pas le cas ici.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "L'équation ajustée",
            "partie": _II,
            "enonce": r"Quelle est l'équation ajustée de la réaction ?",
            "choix": [
                r"$\mathrm{Fe_2O_3 + 2\,Al \rightarrow Al_2O_3 + 2\,Fe}$",
                r"$\mathrm{Fe_2O_3 + Al \rightarrow Al_2O_3 + Fe}$",
                r"$\mathrm{Fe_2O_3 + 2\,Al \rightarrow Al_2O_3 + Fe_2}$",
                r"$\mathrm{2\,Fe_2O_3 + 2\,Al \rightarrow 2\,Al_2O_3 + 4\,Fe}$",
            ],
            "bonne": 0,
            "explication": r"""1. **Écrire les formules** : $\mathrm{Fe_2O_3}$ et $\mathrm{Al}$ à gauche, $\mathrm{Al_2O_3}$ et $\mathrm{Fe}$ à droite ; on ne les modifie plus.
2. **Ajuster** : $2$ atomes d'aluminium dans $\mathrm{Al_2O_3}$, donc $2\,\mathrm{Al}$ ; $2$ atomes de fer dans $\mathrm{Fe_2O_3}$, donc $2\,\mathrm{Fe}$ ; l'oxygène, $3$ de chaque côté, est déjà conservé (figure).
3. **Vérifier** : $2$ Fe, $3$ O et $2$ Al de chaque côté, avec les plus petits entiers.

::: resultat
$\mathrm{Fe_2O_3 + 2\,Al \rightarrow Al_2O_3 + 2\,Fe}$.
:::

::: attention Erreur fréquente
Écrire $\mathrm{Fe_2}$ pour « équilibrer » le fer : le fer métallique s'écrit $\mathrm{Fe}$ ; on ajuste avec le nombre stœchiométrique $2$, jamais en changeant une formule.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "Le réactif limitant",
            "partie": _III,
            "enonce": r"L'oxyde de fer, présent en plus petite quantité ($50$ mol contre $90$ mol), est le réactif limitant.",
            "reponse": False,
            "explication": r"""1. **Les quotients** : oxyde de fer $\dfrac{50}{1} = 50$ ; aluminium $\dfrac{90}{2} = 45$ (figure).
2. **Comparer** : le plus petit quotient est celui de l'aluminium ; c'est lui le réactif limitant, avec $x = 45$ mol.
3. **Interpréter** : il faut deux fois plus d'aluminium que d'oxyde de fer ; $90$ mol d'aluminium ne suffisent que pour $45$ mol d'oxyde de fer.

::: resultat
Faux : l'aluminium est le réactif limitant ($45 < 50$), bien qu'il soit présent en plus grande quantité.
:::

::: attention Erreur fréquente
Comparer directement $50$ et $90$ : on doit d'abord diviser chaque quantité par son nombre stœchiométrique.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Le fer formé",
            "partie": _III,
            "enonce": r"Quelle quantité de fer se forme, en moles ?",
            "nature": "nombre",
            "reponses": ["90"],
            "acceptees": ["90", "90,0"],
            "refusees": ["100", "45", "180", "50"],
            "tolerance": 0.5,
            "unite": "mol",
            "placeholder": "quantité",
            "explication": r"""1. **Le réactif limitant** : l'aluminium, avec $x = \dfrac{90}{2} = 45$ mol.
2. **Le nombre stœchiométrique du fer** : $2$ ; il se forme $2 \times x$ de fer (figure).
3. **Calculer** : $n(\mathrm{Fe}) = 2 \times 45 = 90$ mol.

::: resultat
Il se forme $90$ mol de fer.
:::

::: attention Erreur fréquente
Partir de l'oxyde de fer comme s'il était limitant : on trouverait $2 \times 50 = 100$ mol, plus que ce que l'aluminium permet de former.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "L'état final",
            "partie": _III,
            "enonce": r"Cocher les affirmations vraies sur l'état final du creuset.",
            "choix": [
                "Il reste $5$ mol d'oxyde de fer.",
                "Il reste $40$ mol d'aluminium.",
                "Il s'est formé $45$ mol d'oxyde d'aluminium.",
                "Le mélange initial était stœchiométrique.",
                r"L'élément fer est conservé : $2 \times 50 = 2 \times 5 + 90$, en moles d'atomes de fer.",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""1. **Les réactifs** : l'aluminium, limitant, disparaît entièrement ($90 - 2 \times 45 = 0$) ; il reste $50 - 45 = 5$ mol d'oxyde de fer (vrai) ; le mélange n'était donc pas stœchiométrique (faux) (figure).
2. **Les produits** : $1 \times 45 = 45$ mol d'oxyde d'aluminium (vrai) et $2 \times 45 = 90$ mol de fer.
3. **Contrôler** : atomes de fer au départ $2 \times 50 = 100$ mol ; à la fin, $2 \times 5 + 90 = 100$ mol (vrai). Le « $40$ mol d'aluminium » vient de $90 - 50$, une soustraction sans sens (faux).

::: resultat
Vraies : il reste $5$ mol d'oxyde de fer ; il s'est formé $45$ mol d'oxyde d'aluminium ; l'élément fer est conservé.
:::

::: attention Erreur fréquente
Soustraire les quantités des deux réactifs entre elles ($90 - 50$) : chaque réactif perd « nombre stœchiométrique × $x$ », calculé séparément.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Ne rien gaspiller",
            "partie": _III,
            "enonce": r"Pour ne laisser aucun réactif, quelle quantité d'aluminium faudrait-il mélanger aux $50$ mol d'oxyde de fer, en moles ?",
            "nature": "nombre",
            "reponses": ["100"],
            "acceptees": ["100", "100,0"],
            "refusees": ["25", "50", "90", "45"],
            "tolerance": 0.5,
            "unite": "mol",
            "placeholder": "quantité",
            "explication": r"""1. **La condition** : aucun réactif restant, c'est un mélange stœchiométrique ; les quotients sont égaux : $\dfrac{n(\mathrm{Al})}{2} = \dfrac{50}{1}$.
2. **Calculer** : $n(\mathrm{Al}) = 2 \times 50 = 100$ mol (figure).
3. **Comparer** : la charge n'en contient que $90$ mol ; il manque $10$ mol d'aluminium pour consommer tout l'oxyde de fer.

::: resultat
Il faudrait $100$ mol d'aluminium.
:::

::: attention Erreur fréquente
Diviser au lieu de multiplier : $\dfrac{50}{2} = 25$ mol ; l'équation demande deux $\mathrm{Al}$ pour un $\mathrm{Fe_2O_3}$, il faut donc plus d'aluminium que d'oxyde de fer.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Le bilan en Python",
            "partie": _V,
            "enonce": r"""Le programme suivant calcule l'état final de la charge, les quantités étant en moles.

```python
n_ox, n_al = 50, 90
x = n_ox
if n_al / 2 < x:
    x = n_al / 2
print("x =", x)
print("fer :", 2 * x)
print("oxyde restant :", n_ox - x)
```

Cocher les affirmations vraies.""",
            "choix": [
                "`x` prend la plus petite des deux valeurs $50$ et $90 / 2$.",
                "Le programme affiche `fer : 90.0`.",
                "Le programme affiche `oxyde restant : 0`.",
                "Avec `n_al = 120`, la dernière ligne affichée serait `oxyde restant : 0`.",
                "Le programme calcule la quantité d'aluminium restante.",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""1. **Le test** : `x` vaut d'abord $50$ ; comme `n_al / 2` $= 45 < 50$, `x` devient $45{,}0$ : c'est le plus petit quotient (vrai).
2. **Les affichages** : `x = 45.0`, `fer : 90.0` (vrai) et `oxyde restant : 5.0`, pas $0$ (faux) (figure).
3. **Avec `n_al = 120`** : $120 / 2 = 60$ n'est pas inférieur à $50$, `x` reste $50$ et l'oxyde de fer est entièrement consommé : `oxyde restant : 0` (vrai). Aucune ligne ne calcule l'aluminium restant (faux).

::: resultat
Vraies : `x` prend la plus petite des deux valeurs ; le programme affiche `fer : 90.0` ; avec `n_al = 120`, la dernière ligne serait `oxyde restant : 0`.
:::

::: attention Erreur fréquente
Comparer `n_al` à `n_ox` sans diviser par $2$ : le programme compare bien les quotients, d'où `n_al / 2`.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
