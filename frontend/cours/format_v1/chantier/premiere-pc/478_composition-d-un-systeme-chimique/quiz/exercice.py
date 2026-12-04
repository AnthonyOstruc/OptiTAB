# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Composition d'un système chimique » (notion 478).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Permanganate de potassium KMnO4 (M = 39,1 + 54,9 + 4 × 16,0 = 158,0 g/mol) ; S0 : 500,0 mL à 2,00 × 10⁻² mol/L
→ n = 1,00 × 10⁻² mol, m = 1,58 g, t = 3,16 g/L, [K+] = [MnO4−] = 2,00 × 10⁻² mol/L ; S1 : 100,0 mL à
5,00 × 10⁻⁴ mol/L → F = 40, V0 = 2,50 mL, n1 = 5,00 × 10⁻⁵ mol, N = 3,01 × 10¹⁹ ions permanganate.
Vérifications : verif_quiz.py.
"""

_NA = "La quantité de matière"
_MM = "Masse molaire et quantité de matière"
_ED = "Les espèces dissoutes"
_CM = "La composition d’un mélange"
_U = r"\ \mathrm{g\cdot mol^{-1}}"
_C = r"\ \mathrm{mol\cdot L^{-1}}"

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la solution de permanganate",
    "intro": "Une épreuve en 8 questions : masse molaire, dissolution, dilution, composition d'une solution et nombre d'ions.",
    "duree": 30,
    "parties": [_NA, _MM, _ED, _CM],
    "contexte": r"""Un technicien de laboratoire prépare des solutions de permanganate de potassium $\ce{KMnO4}$, un solide violet qui se dissout dans l'eau en ions potassium $\ce{K+}$ et permanganate $\ce{MnO4-}$.

- **Solution mère $S_0$** : $500{,}0\ \mathrm{mL}$ de solution à $c_0 = 2{,}00 \times 10^{-2}\ \mathrm{mol\cdot L^{-1}}$, préparée par dissolution du solide.
- **Solution fille $S_1$** : $100{,}0\ \mathrm{mL}$ de solution à $c_1 = 5{,}00 \times 10^{-4}\ \mathrm{mol\cdot L^{-1}}$, préparée par dilution de $S_0$ (figure).

Données : $M(\ce{K}) = 39{,}1$ ; $M(\ce{Mn}) = 54{,}9$ ; $M(\ce{O}) = 16{,}0\ \mathrm{g\cdot mol^{-1}}$ ; $N_{\mathrm{A}} = 6{,}02 \times 10^{23}\ \mathrm{mol^{-1}}$.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Masse molaire",
            "partie": _MM,
            "enonce": r"La masse molaire du permanganate de potassium $\ce{KMnO4}$ vaut :",
            "choix": [r"$158{,}0" + _U + "$", r"$110{,}0" + _U + "$", r"$94{,}0" + _U + "$", r"$322{,}7" + _U + "$"],
            "bonne": 0,
            "explication": r"""1. **Compter** : $1$ atome de potassium, $1$ de manganèse et $4$ d'oxygène (figure).
2. **Additionner** : $M = 39{,}1 + 54{,}9 + 4 \times 16{,}0 = 39{,}1 + 54{,}9 + 64{,}0$.
3. **Résultat** : $M = 158{,}0\ \mathrm{g\cdot mol^{-1}}$.

::: resultat
$M(\ce{KMnO4}) = 158{,}0\ \mathrm{g\cdot mol^{-1}}$.
:::

::: attention Erreur fréquente
Oublier l'indice $4$ de l'oxygène ($110{,}0\ \mathrm{g\cdot mol^{-1}}$) : l'indice qui suit un symbole multiplie la masse molaire de cet élément.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Quantité de soluté",
            "partie": _ED,
            "enonce": r"Calculer la quantité de matière de permanganate de potassium dissoute dans $S_0$.",
            "nature": "nombre",
            "reponses": ["0,01"],
            "placeholder": "une quantité de matière",
            "unite": "mol",
            "tolerance": 0.00005,
            "acceptees": ["0,01", "0,0100", "0,02*0,5"],
            "refusees": ["10", "0,04", "0,1", "0,02"],
            "explication": r"""1. **Relation** : $c_0 = \dfrac{n}{V}$, donc $n = c_0 \times V$.
2. **Volume en litres** : $V = 500{,}0\ \mathrm{mL} = 0{,}5000\ \mathrm{L}$ (figure).
3. **Calcul** : $n = 2{,}00 \times 10^{-2} \times 0{,}5000 = 1{,}00 \times 10^{-2}\ \mathrm{mol}$.

::: resultat
$n = 1{,}00 \times 10^{-2}\ \mathrm{mol}$, soit $0{,}0100\ \mathrm{mol}$.
:::

::: attention Erreur fréquente
Multiplier par $500$ au lieu de $0{,}5000$ ($10\ \mathrm{mol}$) : avec $c$ en $\mathrm{mol\cdot L^{-1}}$, le volume doit être en litres.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Masse à peser",
            "partie": _MM,
            "enonce": r"Quelle masse de solide le technicien doit-il peser pour préparer $S_0$ ?",
            "nature": "nombre",
            "reponses": ["1,58"],
            "placeholder": "une masse",
            "unite": "g",
            "tolerance": 0.005,
            "acceptees": ["1,58", "0,01*158"],
            "refusees": ["158", "0,158", "15,8", "1580"],
            "explication": r"""1. **Relation** : $n = \dfrac{m}{M}$, donc $m = n \times M$.
2. **Calcul** : $m = 1{,}00 \times 10^{-2} \times 158{,}0 = 1{,}58\ \mathrm{g}$ (figure).
3. **Ordre de grandeur** : un peu plus d'un gramme pour un demi-litre : une pesée courante au laboratoire.

::: resultat
Il faut peser $m = 1{,}58\ \mathrm{g}$ de permanganate de potassium.
:::

::: attention Erreur fréquente
Diviser par $M$ au lieu de multiplier ($6{,}3 \times 10^{-5}\ \mathrm{g}$) ou oublier la quantité de matière ($158\ \mathrm{g}$, la masse d'une mole entière).
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "La verrerie de la dissolution",
            "partie": _ED,
            "enonce": r"Pour préparer $S_0$ avec précision, le technicien utilise :",
            "choix": [
                r"une balance, puis une fiole jaugée de $500{,}0\ \mathrm{mL}$",
                r"une balance, puis une éprouvette graduée de $500\ \mathrm{mL}$",
                r"une balance, puis un bécher de $500\ \mathrm{mL}$",
                r"une balance, puis un erlenmeyer de $500\ \mathrm{mL}$",
            ],
            "bonne": 0,
            "explication": r"""1. **Peser** : la masse $m = 1{,}58\ \mathrm{g}$ se mesure à la balance, dans une coupelle.
2. **Volume précis** : seule la **fiole jaugée** donne $500{,}0\ \mathrm{mL}$ au trait de jauge, à quelques dixièmes de millilitre près (figure).
3. **Les autres récipients** : éprouvette, bécher et erlenmeyer ne donnent qu'un volume approximatif.

::: resultat
Une balance, puis une fiole jaugée de $500{,}0\ \mathrm{mL}$ complétée au trait de jauge.
:::

::: attention Erreur fréquente
Utiliser une éprouvette graduée pour une solution de concentration précise : elle sert aux volumes approximatifs ; la fiole jaugée fixe le volume final.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Volume à prélever",
            "partie": _ED,
            "enonce": r"Pour préparer $S_1$, quel volume de $S_0$ faut-il prélever à la pipette jaugée ?",
            "choix": [r"$2{,}50\ \mathrm{mL}$", r"$4\,000\ \mathrm{mL}$", r"$40{,}0\ \mathrm{mL}$", r"$25{,}0\ \mathrm{mL}$"],
            "bonne": 0,
            "explication": r"""1. **Facteur de dilution** : $F = \dfrac{c_0}{c_1} = \dfrac{2{,}00 \times 10^{-2}}{5{,}00 \times 10^{-4}} = 40$.
2. **Volume prélevé** : $V_0 = \dfrac{V_1}{F} = \dfrac{100{,}0}{40} = 2{,}50\ \mathrm{mL}$ (figure).
3. **Contrôle** : $c_0 V_0 = 2{,}00 \times 10^{-2} \times 2{,}50 = 5{,}00 \times 10^{-2}$ et $c_1 V_1 = 5{,}00 \times 10^{-4} \times 100{,}0 = 5{,}00 \times 10^{-2}$ (en $\mathrm{mmol}$) : égaux.

::: resultat
On prélève $V_0 = 2{,}50\ \mathrm{mL}$ de $S_0$.
:::

::: attention Erreur fréquente
Prendre $F$ comme volume à prélever ($40{,}0\ \mathrm{mL}$) ou multiplier $V_1$ par $F$ : le volume prélevé est $F$ fois **plus petit** que celui de la fiole.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "vf",
            "niveau": "Approfondissement",
            "theme": "Ce qui se conserve",
            "partie": _ED,
            "enonce": r"La solution $S_1$ ($100{,}0\ \mathrm{mL}$) contient la même quantité d'ions permanganate que les $2{,}50\ \mathrm{mL}$ de $S_0$ prélevés, soit $5{,}00 \times 10^{-5}\ \mathrm{mol}$.",
            "reponse": True,
            "explication": r"""1. **Dilution** : on ajoute seulement de l'eau ; tous les ions prélevés se retrouvent dans la fiole (figure).
2. **Prélevé** : $n = c_0 V_0 = 2{,}00 \times 10^{-2} \times 2{,}50 \times 10^{-3} = 5{,}00 \times 10^{-5}\ \mathrm{mol}$.
3. **Dans $S_1$** : $n = c_1 V_1 = 5{,}00 \times 10^{-4} \times 0{,}1000 = 5{,}00 \times 10^{-5}\ \mathrm{mol}$ : c'est la même quantité, répartie dans un volume $40$ fois plus grand.

::: resultat
Vrai : la quantité de soluté se conserve, $5{,}00 \times 10^{-5}\ \mathrm{mol}$ ; seule la concentration est divisée par $40$.
:::

::: attention Erreur fréquente
Croire que diluer enlève du soluté : la quantité ne change pas ; c'est la concentration qui diminue, car le volume augmente.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Nombre d'ions",
            "partie": _NA,
            "enonce": r"Combien d'ions permanganate $\ce{MnO4-}$ la solution $S_1$ contient-elle ?",
            "choix": [r"$3{,}01 \times 10^{19}$", r"$3{,}01 \times 10^{22}$", r"$8{,}31 \times 10^{-29}$", r"$5{,}00 \times 10^{-5}$"],
            "bonne": 0,
            "explication": r"""1. **Quantité** : $n = 5{,}00 \times 10^{-5}\ \mathrm{mol}$ d'ions permanganate dans $S_1$ (question précédente).
2. **Nombre d'entités** : $N = n \times N_{\mathrm{A}} = 5{,}00 \times 10^{-5} \times 6{,}02 \times 10^{23} = 3{,}01 \times 10^{19}$ (figure).
3. **Contrôle** : $N$ est gigantesque et sans unité ; $5{,}00 \times 10^{-5}$ est la quantité de matière, pas le nombre d'ions.

::: resultat
$S_1$ contient $3{,}01 \times 10^{19}$ ions permanganate.
:::

::: attention Erreur fréquente
Diviser par $N_{\mathrm{A}}$ ($8{,}31 \times 10^{-29}$) : un nombre d'ions inférieur à $1$ n'a pas de sens ; de la mole au nombre d'entités, on **multiplie**.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Décrire la solution mère",
            "partie": _CM,
            "enonce": r"Cocher les affirmations justes sur la composition de la solution $S_0$.",
            "choix": [
                r"$S_0$ contient $1{,}58\ \mathrm{g}$ de permanganate de potassium dissous",
                r"$[\ce{K+}] = [\ce{MnO4-}] = 2{,}00 \times 10^{-2}" + _C + "$",
                r"Sa concentration en masse vaut $3{,}16\ \mathrm{g\cdot L^{-1}}$",
                r"$S_0$ contient $1{,}00 \times 10^{-2}\ \mathrm{mol}$ d'ions en tout",
                r"$3{,}16\ \mathrm{g\cdot L^{-1}}$ est la masse volumique de $S_0$",
            ],
            "bonnes": [0, 1, 2],
            "explication": r"""1. **Masse dissoute** : $1{,}58\ \mathrm{g}$ (question 3) : juste.
2. **Dissolution** : $\ce{KMnO4 -> K+ + MnO4-}$ : un ion de chaque sorte par unité dissoute : $[\ce{K+}] = [\ce{MnO4-}] = c_0$ : juste (figure).
3. **Concentration en masse** : $t = c_0 \times M = 2{,}00 \times 10^{-2} \times 158{,}0 = 3{,}16\ \mathrm{g\cdot L^{-1}}$, ou $\dfrac{1{,}58}{0{,}5000}$ : juste.
4. **Ions en tout** : $1{,}00 \times 10^{-2}\ \mathrm{mol}$ de $\ce{K+}$ **et** $1{,}00 \times 10^{-2}\ \mathrm{mol}$ de $\ce{MnO4-}$, soit $2{,}00 \times 10^{-2}\ \mathrm{mol}$ d'ions : faux.
5. **Masse volumique** : celle de la solution est proche de $1\,000\ \mathrm{g\cdot L^{-1}}$ ; $3{,}16$ ne concerne que le soluté : faux.

::: resultat
Justes : $1{,}58\ \mathrm{g}$ dissous ; $[\ce{K+}] = [\ce{MnO4-}] = 2{,}00 \times 10^{-2}\ \mathrm{mol\cdot L^{-1}}$ ; $t = 3{,}16\ \mathrm{g\cdot L^{-1}}$.
:::

::: attention Erreur fréquente
Confondre la concentration en masse $t$ du soluté avec la masse volumique $\rho$ de la solution : $t$ ne compte que le permanganate, $\rho$ compte toute la solution.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
