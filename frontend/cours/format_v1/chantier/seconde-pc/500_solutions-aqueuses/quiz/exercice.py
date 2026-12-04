# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Solutions aqueuses » (physique-chimie Seconde, notion 500).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
Un flacon de bleu de méthylène pour aquarium annoncé à 12 g/L ; mode d'emploi 1 mL pour 10 L → 12 mg versés ;
solution mère à 30 mg/L dans une fiole de 200,0 mL → 6,0 mg à peser ; étalons à 3, 6, 9, 12 et 15 mg/L dans des
fioles de 50,0 mL → 5,0 / 10,0 / 15,0 / 20,0 / 25,0 mL prélevés ; flacon dilué 1 000 fois (trois dilutions au
dixième) : D entre 9 et 12 mg/L → flacon ≈ 10,5 g/L, moins que l'étiquette ; programme Python des trois dilutions.
Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Solvant, soluté, solution",
    "La concentration en masse",
    "Préparer une solution par dissolution",
    "Préparer une solution par dilution",
    "Doser une solution par étalonnage",
    "Dilutions successives avec Python",
]
_I, _II, _III, _IV, _V, _VI = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le bleu de méthylène de l'aquarium",
    "intro": "Une épreuve en 8 questions : soluté, concentration, dissolution, échelle de teintes, dilutions et un programme Python.",
    "duree": 25,
    "parties": [_I, _II, _III, _IV, _V, _VI],
    "contexte": r"""Un aquariophile soigne ses poissons avec une solution aqueuse de bleu de méthylène, annoncée sur le flacon à $12$ g/L. Le mode d'emploi indique : « $1$ mL de solution pour $10$ L d'eau d'aquarium ».

Au laboratoire, on contrôle ce flacon. On prépare une solution mère de bleu de méthylène à $30$ mg/L, puis, dans des fioles jaugées de $50{,}0$ mL, une échelle de teintes : étalons à $3$, $6$, $9$, $12$ et $15$ mg/L. La solution du flacon est diluée $1\,000$ fois, par trois dilutions successives au dixième : on obtient la solution D, placée dans un tube identique à ceux des étalons (figure).""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Soluté et solvant",
            "partie": _I,
            "enonce": r"Dans la solution du flacon, le bleu de méthylène est :",
            "choix": ["le soluté", "le solvant", "la solution", "une solution saturée"],
            "bonne": 0,
            "explication": r"""1. **Le solvant** : c'est le liquide majoritaire dans lequel on dissout ; ici l'eau, puisque la solution est aqueuse.
2. **Le soluté** : c'est l'espèce dissoute dans le solvant ; ici le bleu de méthylène, qui colore la solution (figure).
3. **La solution** : c'est le mélange homogène entier, eau et bleu de méthylène ; ce n'est pas le bleu de méthylène seul.

::: resultat
Le bleu de méthylène est le soluté.
:::

::: attention Erreur fréquente
Penser que l'espèce qui donne la couleur est le solvant parce qu'on « voit » surtout elle : le solvant est l'espèce majoritaire, l'eau ; le colorant n'est présent qu'en petite quantité.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Masse de soluté versée",
            "partie": _II,
            "enonce": r"En suivant le mode d'emploi, on verse $12$ mg de bleu de méthylène pour $10$ L d'eau d'aquarium.",
            "reponse": True,
            "explication": r"""1. **La relation** : la masse de soluté contenue dans un volume $V$ de solution vaut $m = C_m \times V$.
2. **Les unités** : $V = 1$ mL $= 0{,}001$ L, et $C_m = 12$ g/L.
3. **Le calcul** : $m = 12 \times 0{,}001 = 0{,}012$ g, soit $12$ mg (figure) ; c'est bien la masse versée pour $10$ L d'eau.

::: resultat
Vrai : $1$ mL de solution apporte $12$ mg de bleu de méthylène.
:::

::: attention Erreur fréquente
Multiplier par $1$ sans convertir les millilitres en litres : on trouverait $12$ g, mille fois trop, une masse énorme pour une seule goutte de solution.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Préparer la solution mère",
            "partie": _III,
            "enonce": r"La solution mère à $30$ mg/L est préparée par dissolution dans une fiole jaugée de $200{,}0$ mL. Quelle masse de bleu de méthylène faut-il peser, en milligrammes ?",
            "nature": "nombre",
            "reponses": ["6,0"],
            "acceptees": ["6", "6,0", "6,00", "30*0,2"],
            "refusees": ["6000", "0,006", "150", "6,67", "0,15"],
            "tolerance": 0.05,
            "unite": "mg",
            "placeholder": "masse à peser",
            "explication": r"""1. **La relation** : pour une dissolution, on pèse $m = C_m \times V$.
2. **Les unités** : $C_m = 30$ mg/L et $V = 200{,}0$ mL $= 0{,}2000$ L ; le résultat sera en milligrammes.
3. **Le calcul** : $m = 30 \times 0{,}2000 = 6{,}0$ mg (figure) ; on dissout cette masse dans la fiole, puis on complète au trait de jauge.

::: resultat
Il faut peser $m = 6{,}0$ mg de bleu de méthylène.
:::

::: attention Erreur fréquente
Garder le volume en millilitres : $30 \times 200 = 6\,000$, mille fois trop ; une concentration en mg/L se multiplie par un volume en litres.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "associer",
            "niveau": "Entraînement",
            "theme": "Préparer l'échelle de teintes",
            "partie": _IV,
            "enonce": r"Chaque étalon est préparé dans une fiole jaugée de $50{,}0$ mL à partir de la solution mère à $30$ mg/L. Associer chaque étalon au volume de solution mère à prélever.",
            "gauche": [
                "étalon à $3$ mg/L",
                "étalon à $6$ mg/L",
                "étalon à $12$ mg/L",
                "étalon à $15$ mg/L",
            ],
            "droite": [
                "$5{,}0$ mL",
                "$10{,}0$ mL",
                "$20{,}0$ mL",
                "$25{,}0$ mL",
            ],
            "explication": r"""1. **La conservation du soluté** : $C_0 \times V_0 = C_1 \times V_1$, d'où $V_0 = \dfrac{C_1 \times V_1}{C_0}$, avec $C_0 = 30$ mg/L et $V_1 = 50{,}0$ mL.
2. **Les calculs** : $V_0 = \dfrac{3 \times 50{,}0}{30} = 5{,}0$ mL ; $\dfrac{6 \times 50{,}0}{30} = 10{,}0$ mL ; $\dfrac{12 \times 50{,}0}{30} = 20{,}0$ mL ; $\dfrac{15 \times 50{,}0}{30} = 25{,}0$ mL (figure).
3. **Contrôle** : plus l'étalon est concentré, plus on prélève de solution mère ; l'étalon à $15$ mg/L, deux fois moins concentré que la mère, demande la moitié de la fiole, $25{,}0$ mL.

::: resultat
$3$ mg/L → $5{,}0$ mL ; $6$ mg/L → $10{,}0$ mL ; $12$ mg/L → $20{,}0$ mL ; $15$ mg/L → $25{,}0$ mL.
:::

::: attention Erreur fréquente
Inverser le rapport et calculer $\dfrac{30 \times 50{,}0}{C_1}$ : on trouverait des volumes plus grands que la fiole ; le volume prélevé est toujours plus petit que le volume final.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Lire l'échelle de teintes",
            "partie": _V,
            "enonce": r"D'après la figure, que peut-on dire de la concentration $C_D$ de la solution D ?",
            "choix": [
                "$9$ mg/L $< C_D < 12$ mg/L",
                "$12$ mg/L $< C_D < 15$ mg/L",
                "$6$ mg/L $< C_D < 9$ mg/L",
                "$C_D = 12$ mg/L exactement",
            ],
            "bonne": 0,
            "explication": r"""1. **Comparer les teintes** : la solution D est plus foncée que l'étalon à $9$ mg/L et plus claire que celui à $12$ mg/L (figure).
2. **Encadrer** : plus une solution est concentrée, plus elle est foncée ; la concentration de D est donc comprise entre $9$ et $12$ mg/L.
3. **Conclure** : on écrit $9$ mg/L $< C_D < 12$ mg/L ; on peut l'estimer au milieu, environ $10{,}5$ mg/L.

::: resultat
$9$ mg/L $< C_D < 12$ mg/L.
:::

::: attention Erreur fréquente
Choisir la valeur de l'étalon le plus proche, ici $12$ mg/L : une échelle de teintes donne un encadrement, pas une valeur exacte ; D n'a la teinte d'aucun étalon.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Concentration du flacon",
            "partie": _IV,
            "enonce": r"En prenant pour $C_D$ le milieu de l'encadrement, estimer la concentration en masse de la solution du flacon, en g/L.",
            "nature": "nombre",
            "reponses": ["10,5"],
            "acceptees": ["10,5", "10,50", "10500/1000"],
            "refusees": ["0,0105", "10500", "12", "1,05", "105"],
            "tolerance": 0.05,
            "unite": "g/L",
            "placeholder": "concentration du flacon",
            "explication": r"""1. **L'estimation** : le milieu de l'encadrement vaut $C_D \approx \dfrac{9 + 12}{2} = 10{,}5$ mg/L.
2. **Remonter la dilution** : le flacon a été dilué $1\,000$ fois, sa concentration est donc $1\,000$ fois plus grande : $10{,}5 \times 1\,000 = 10\,500$ mg/L (figure).
3. **Convertir** : $10\,500$ mg/L $= 10{,}5$ g/L, puisque $1$ g $= 1\,000$ mg.

::: resultat
La solution du flacon a une concentration d'environ $10{,}5$ g/L.
:::

::: attention Erreur fréquente
Diviser par $1\,000$ au lieu de multiplier : la solution D est la solution **diluée** ; le flacon, lui, est plus concentré, d'où $10{,}5$ g/L et non $0{,}0105$ mg/L.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Conformité du flacon",
            "partie": _V,
            "enonce": r"L'étiquette annonce $12$ g/L. Que conclure ?",
            "choix": [
                "Non conforme : d'après l'encadrement, le flacon contient entre $9$ et $12$ g/L, donc moins qu'annoncé.",
                "Conforme : la solution D est bleue, comme les étalons.",
                "On ne peut rien conclure, car la solution D a été diluée.",
                "Non conforme : le flacon est $1\\,000$ fois trop concentré.",
            ],
            "bonne": 0,
            "explication": r"""1. **Encadrer le flacon** : en multipliant l'encadrement de D par $1\,000$, on obtient $9\,000$ mg/L $< C < 12\,000$ mg/L, soit $9$ g/L $< C < 12$ g/L (figure).
2. **Comparer** : la valeur annoncée, $12$ g/L, n'est pas dans l'intervalle ; elle en est la borne supérieure, exclue, car D est nettement plus claire que l'étalon à $12$ mg/L.
3. **Conclure** : le flacon est moins concentré qu'annoncé (environ $10{,}5$ g/L) ; une dilution connue n'empêche pas de conclure, il suffit de la « remonter ».

::: resultat
Le flacon n'est pas conforme : il contient moins de $12$ g/L.
:::

::: attention Erreur fréquente
Croire qu'on ne peut rien dire d'une solution diluée : quand le facteur de dilution est connu, on multiplie la concentration lue par ce facteur.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Les trois dilutions avec Python",
            "partie": _VI,
            "enonce": r"""Pour suivre les trois dilutions au dixième, on écrit le programme suivant, où `C` est en mg/L.

```python
C = 12000.0
for etape in range(1, 4):
    C = C / 10
    print(etape, C)
```

Cocher les affirmations vraies.""",
            "choix": [
                "La valeur `12000.0` est la concentration annoncée du flacon, en mg/L.",
                "Le programme affiche quatre lignes.",
                "La dernière ligne affichée est `3 12.0` : c'est la concentration qu'aurait D si l'étiquette était juste.",
                "Au total, la concentration est divisée par $30$.",
                "Avec `C = 10500.0` en première ligne, la dernière valeur affichée serait `10.5`.",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""1. **La valeur de départ** : $12$ g/L $= 12\,000$ mg/L, la concentration annoncée (vrai).
2. **La boucle** : `range(1, 4)` donne `etape` $= 1$, $2$ puis $3$ ; trois passages, donc trois lignes, `1 1200.0`, `2 120.0` et `3 12.0` (« quatre lignes » est faux) ; chaque passage divise par $10$, soit $10 \times 10 \times 10 = 1\,000$ au total, et non $30$ (faux) (figure).
3. **Comparer** : si l'étiquette était juste, D serait à $12$ mg/L (vrai) ; en partant de $10\,500$, on obtient $1\,050$, $105$ puis `10.5` (vrai), la valeur estimée pour D.

::: resultat
Vraies : `12000.0` est la concentration annoncée du flacon, en mg/L ; la dernière ligne, `3 12.0`, est la concentration qu'aurait D si l'étiquette était juste ; avec `C = 10500.0`, la dernière valeur serait `10.5`.
:::

::: attention Erreur fréquente
Additionner les facteurs ($10 + 10 + 10 = 30$) : des dilutions successives se **multiplient** ; trois dilutions au dixième divisent la concentration par $1\,000$.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
