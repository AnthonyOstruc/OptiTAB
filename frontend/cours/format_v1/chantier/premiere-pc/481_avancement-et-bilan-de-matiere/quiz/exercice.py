# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Avancement et bilan de matière » (notion 481).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
La pluie d'or : 20,0 mL de nitrate de plomb à 0,100 mol/L + 30,0 mL d'iodure de potassium à 0,100 mol/L ;
Pb²⁺ + 2 I⁻ → PbI2 ; n0 = 2,00 et 3,00 mmol ; I⁻ limitant (pourtant plus abondant), xmax = 1,50 mmol ;
m attendue = 1,50 × 10⁻³ × 461,0 ≈ 0,692 g ; pesée 0,69 g → totale ; mélange stœchiométrique avec 40,0 mL ;
programme Python : 1.5 0.5 0.0.
Vérifications : verif_quiz.py.
"""

_EV = "Décrire l’évolution d’un système"
_AV = "L’avancement d’une réaction"
_LI = "Avancement maximal et réactif limitant"
_FI = "Avancement final : transformation totale ou non totale"
_PY = "Prévoir l’état final avec Python"

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la pluie d'or",
    "intro": "Une épreuve en 8 questions : ions spectateurs, quantités initiales, tableau d'avancement, réactif limitant, masse de précipité, bilan et programme Python.",
    "duree": 30,
    "parties": [_EV, _AV, _LI, _FI, _PY],
    "contexte": r"""La **pluie d'or** est une expérience spectaculaire : de fines paillettes jaunes d'iodure de plomb $\ce{PbI2}$ apparaissent dans un tube et retombent lentement, comme de la poudre d'or.

On verse $V_2 = 30{,}0\ \mathrm{mL}$ d'une solution d'iodure de potassium ($\ce{K+}$, $\ce{I-}$) de concentration $c_2 = 0{,}100\ \mathrm{mol\cdot L^{-1}}$ dans $V_1 = 20{,}0\ \mathrm{mL}$ d'une solution de nitrate de plomb ($\ce{Pb^2+}$, $\ce{NO3-}$) de concentration $c_1 = 0{,}100\ \mathrm{mol\cdot L^{-1}}$ (figure). Un précipité jaune se forme :

$$\ce{Pb^2+ + 2 I- -> PbI2}$$

- Le précipité est filtré, rincé et séché, puis pesé : $m = 0{,}69\ \mathrm{g}$.
- Le filtrat contient encore des ions plomb : il donne un nouveau précipité jaune si l'on y ajoute de l'iodure de potassium.

Donnée : $M(\ce{PbI2}) = 461{,}0\ \mathrm{g\cdot mol^{-1}}$.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Les ions spectateurs",
            "partie": _EV,
            "enonce": r"Les ions potassium $\ce{K+}$ et nitrate $\ce{NO3-}$ sont :",
            "choix": [
                "des ions spectateurs : ils ne réagissent pas",
                "des réactifs, consommés avec les ions plomb",
                "des produits de la réaction",
                "des réactifs limitants",
            ],
            "bonne": 0,
            "explication": r"""1. **Équation** : seuls $\ce{Pb^2+}$ et $\ce{I-}$ réagissent pour former $\ce{PbI2}$.
2. **Ions $\ce{K+}$ et $\ce{NO3-}$** : apportés avec les réactifs, ils restent en solution, en même quantité avant et après (figure).
3. **Nom** : des espèces présentes qui ne réagissent pas sont dites **spectatrices**.

::: resultat
$\ce{K+}$ et $\ce{NO3-}$ sont des ions **spectateurs** ; ils ne figurent pas dans l'équation.
:::

::: attention Erreur fréquente
Écrire l'équation avec les solutions entières ($\ce{Pb(NO3)2}$, $\ce{KI}$) : on n'y fait figurer que les espèces qui réagissent.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "saisie",
            "niveau": "Découverte",
            "theme": "Quantité initiale d'ions iodure",
            "partie": _AV,
            "enonce": r"Quelle est la quantité initiale d'ions iodure $n_0(\ce{I-})$, en millimoles ?",
            "nature": "nombre",
            "reponses": ["3,00"],
            "acceptees": ["3,00", "3", "0,1*30"],
            "refusees": ["2,00", "2", "30", "6,00", "300"],
            "tolerance": 0.02,
            "unite": "mmol",
            "placeholder": "quantité initiale",
            "explication": r"""1. **Formule** : $n = c \times V$.
2. **Millimoles** : avec $c$ en $\mathrm{mol\cdot L^{-1}}$ et $V$ en $\mathrm{mL}$, le produit donne directement des millimoles.
3. **Calcul** : $n_0(\ce{I-}) = 0{,}100 \times 30{,}0 = 3{,}00\ \mathrm{mmol}$ ; de même $n_0(\ce{Pb^2+}) = 0{,}100 \times 20{,}0 = 2{,}00\ \mathrm{mmol}$ (figure).

::: resultat
$n_0(\ce{I-}) = 3{,}00\ \mathrm{mmol}$.
:::

::: attention Erreur fréquente
Prendre le volume de l'autre solution ($20{,}0\ \mathrm{mL}$) : chaque ion est apporté par **sa** solution, avec **son** volume.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Tableau d'avancement",
            "partie": _AV,
            "enonce": r"En cours de transformation, la quantité d'ions iodure s'écrit (en mmol) :",
            "choix": [
                r"$3{,}00 - 2x$",
                r"$3{,}00 - x$",
                r"$3{,}00 + 2x$",
                r"$2{,}00 - 2x$",
            ],
            "bonne": 0,
            "explication": r"""1. **Réactif** : sa quantité diminue de $a\,x$, où $a$ est son nombre stœchiométrique.
2. **Ions iodure** : $a = 2$ et $n_0 = 3{,}00\ \mathrm{mmol}$, donc $n(\ce{I-}) = 3{,}00 - 2x$.
3. **Tableau complet** : $n(\ce{Pb^2+}) = 2{,}00 - x$ et $n(\ce{PbI2}) = x$ (figure).

::: resultat
$n(\ce{I-}) = 3{,}00 - 2x$.
:::

::: attention Erreur fréquente
Oublier le $2$ devant $x$ : chaque fois qu'un ion plomb réagit, **deux** ions iodure disparaissent.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Réactif limitant",
            "partie": _LI,
            "enonce": r"Réactif limitant et avancement maximal :",
            "choix": [
                r"les ions iodure ; $x_{\max} = 1{,}50\ \mathrm{mmol}$",
                r"les ions plomb ; $x_{\max} = 2{,}00\ \mathrm{mmol}$",
                r"les ions iodure ; $x_{\max} = 3{,}00\ \mathrm{mmol}$",
                "aucun : le mélange est stœchiométrique",
            ],
            "bonne": 0,
            "explication": r"""1. **Ions plomb** : $2{,}00 - x = 0$ donne $x = 2{,}00\ \mathrm{mmol}$.
2. **Ions iodure** : $3{,}00 - 2x = 0$ donne $x = 1{,}50\ \mathrm{mmol}$.
3. **Comparaison** : la plus petite valeur est $1{,}50\ \mathrm{mmol}$ (figure) ; il reste $2{,}00 - 1{,}50 = 0{,}50\ \mathrm{mmol}$ d'ions plomb, ce que confirme le test du filtrat.

::: resultat
Les ions iodure sont limitants : $x_{\max} = 1{,}50\ \mathrm{mmol}$.
:::

::: attention Erreur fréquente
Désigner les ions plomb parce qu'ils sont moins nombreux : il faut comparer $\dfrac{2{,}00}{1}$ et $\dfrac{3{,}00}{2}$, pas $2{,}00$ et $3{,}00$.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Masse de précipité attendue",
            "partie": _LI,
            "enonce": r"Quelle masse d'iodure de plomb attend-on si la transformation est totale ?",
            "nature": "nombre",
            "reponses": ["0,692"],
            "acceptees": ["0,692", "0,69", "0,6915", "0,0015*461"],
            "refusees": ["0,922", "1,38", "0,461", "692"],
            "tolerance": 0.004,
            "unite": "g",
            "placeholder": "masse",
            "explication": r"""1. **Quantité formée** : $n(\ce{PbI2}) = x_{\max} = 1{,}50\ \mathrm{mmol} = 1{,}50 \times 10^{-3}\ \mathrm{mol}$.
2. **Masse** : $m = n \times M = 1{,}50 \times 10^{-3} \times 461{,}0 \approx 0{,}692\ \mathrm{g}$ (figure).

::: resultat
On attend environ $0{,}692\ \mathrm{g}$ d'iodure de plomb.
:::

::: attention Erreur fréquente
Calculer avec $2{,}00\ \mathrm{mmol}$ (et trouver $0{,}922\ \mathrm{g}$) : le précipité est limité par les ions iodure, pas par les ions plomb.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "Totale ou non ?",
            "partie": _FI,
            "enonce": r"La masse pesée, $m = 0{,}69\ \mathrm{g}$, montre que la transformation est totale.",
            "reponse": True,
            "explication": r"""1. **Quantité pesée** : $n = \dfrac{m}{M} = \dfrac{0{,}69}{461{,}0} \approx 1{,}50 \times 10^{-3}\ \mathrm{mol}$.
2. **Avancement final** : $n_{\mathrm{f}}(\ce{PbI2}) = x_{\mathrm{f}}$, donc $x_{\mathrm{f}} \approx 1{,}50\ \mathrm{mmol}$.
3. **Comparaison** : $x_{\mathrm{f}} = x_{\max}$ (figure) : le réactif limitant a entièrement disparu.

::: resultat
Vrai : $x_{\mathrm{f}} = x_{\max} = 1{,}50\ \mathrm{mmol}$, la transformation est **totale**.
:::

::: attention Erreur fréquente
Conclure « non totale » parce qu'il reste des ions plomb : c'est normal, ils sont en excès ; une transformation est totale quand le réactif **limitant** a disparu.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Mélange stœchiométrique",
            "partie": _LI,
            "enonce": r"Quel volume de solution d'iodure de potassium aurait-il fallu verser, dans les $20{,}0\ \mathrm{mL}$ de nitrate de plomb, pour obtenir un mélange stœchiométrique ?",
            "choix": [
                r"$40{,}0\ \mathrm{mL}$",
                r"$20{,}0\ \mathrm{mL}$",
                r"$10{,}0\ \mathrm{mL}$",
                r"$60{,}0\ \mathrm{mL}$",
            ],
            "bonne": 0,
            "explication": r"""1. **Condition** : $\dfrac{n_0(\ce{Pb^2+})}{1} = \dfrac{n_0(\ce{I-})}{2}$, donc $n_0(\ce{I-}) = 2 \times 2{,}00 = 4{,}00\ \mathrm{mmol}$.
2. **Volume** : $V = \dfrac{n}{c} = \dfrac{4{,}00}{0{,}100} = 40{,}0\ \mathrm{mL}$ (figure).

::: resultat
Il aurait fallu $40{,}0\ \mathrm{mL}$ de solution d'iodure de potassium.
:::

::: attention Erreur fréquente
Verser le même volume des deux solutions ($20{,}0\ \mathrm{mL}$) : à concentrations égales, il faut **deux fois** plus d'ions iodure que d'ions plomb.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Le programme de bilan",
            "partie": _PY,
            "enonce": r"""Un élève vérifie son bilan avec ce programme (quantités en millimoles). Quelles affirmations sont justes ?

```python
n1, n2 = 2.00, 3.00   # Pb2+, I-
a, b = 1, 2
xmax = min(n1 / a, n2 / b)
r1 = n1 - a * xmax   # restant
r2 = n2 - b * xmax
print(xmax, r1, r2)
```""",
            "choix": [
                r"Le programme affiche `1.5 0.5 0.0`",
                r"Remplacer `min` par `max` donnerait le même résultat",
                r"Il reste $0{,}50\ \mathrm{mmol}$ d'ions plomb dans l'état final",
                r"Avec `n2 = 4.00`, il afficherait `2.0 0.0 0.0` : mélange stœchiométrique",
                r"Le programme affiche aussi les ions nitrate restants",
            ],
            "bonnes": [0, 2, 3],
            "explication": r"""1. **Affichage** : `n1 / a` vaut $2{,}0$, `n2 / b` vaut $1{,}5$ ; `min` donne $1{,}5$, puis $2{,}00 - 1{,}5 = 0{,}5$ et $3{,}00 - 2 \times 1{,}5 = 0{,}0$ : juste.
2. **`max`** : on obtiendrait $x = 2{,}0$ et $3{,}00 - 2 \times 2{,}0 = -1{,}0$ : une quantité négative, impossible : faux.
3. **Ions plomb** : la deuxième valeur affichée, $0{,}5\ \mathrm{mmol}$ : juste.
4. **`n2 = 4.00`** : `n2 / b` vaut $2{,}0$, égal à `n1 / a` : les deux réactifs s'épuisent ensemble : juste (figure).
5. **Ions nitrate** : spectateurs, le programme ne les calcule pas : faux.

::: resultat
Justes : le programme affiche `1.5 0.5 0.0` ; il reste $0{,}50\ \mathrm{mmol}$ d'ions plomb ; avec `n2 = 4.00`, mélange stœchiométrique.
:::

::: attention Erreur fréquente
Utiliser `max` : l'avancement maximal est fixé par le premier réactif épuisé, donc par la **plus petite** des valeurs $\dfrac{n_0}{a}$.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
