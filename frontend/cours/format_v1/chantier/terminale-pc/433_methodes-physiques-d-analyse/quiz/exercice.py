# -*- coding: utf-8 -*-
"""Quiz 4 « Épreuve de synthèse » du chapitre « Méthodes physiques d'analyse » (notion 433) : le colorant d'un sirop.

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Ponceau 4R (E124), λmax = 507 nm, M = 604 g/mol ; droite A = k c avec k = 0,0260 L/µmol (ε = 2,60 × 10⁴ L/mol/cm,
cuve de 1,00 cm) ; sirop dilué 25 fois, A_S = 0,468 -> c_S = 18,0 µmol/L -> sirop 450 µmol/L -> 0,272 g/L.
Vérifications : verif_quiz.py.
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le colorant d'un sirop de grenadine",
    "intro": "Une épreuve type bac en 8 questions : longueur d'onde de travail, couleur perçue, dosage par étalonnage, dilution, concentration en masse et choix de la méthode.",
    "duree": 25,
    "parties": [
        "Absorbance et spectre d'absorption",
        "Loi de Beer-Lambert et étalonnage",
        "Conductimétrie et loi de Kohlrausch",
    ],
    "contexte": r"""Un sirop de grenadine contient un colorant rouge, le ponceau 4R (E124), de masse molaire $M = 604\ \mathrm{g\cdot mol^{-1}}$. Le spectre d'absorption d'une solution de ce colorant (figure) présente un maximum à $\lambda_{\max} = 507\ \mathrm{nm}$.

On prépare une gamme d'étalons de $5{,}0$ à $30{,}0\ \mu\mathrm{mol\cdot L^{-1}}$ et on mesure leur absorbance à $507\ \mathrm{nm}$, dans une cuve de $1{,}00\ \mathrm{cm}$. La droite d'étalonnage a pour équation $A = k\,c$ avec $k = 0{,}0260\ \mathrm{L\cdot \mu mol^{-1}}$.

Le sirop, trop coloré, est dilué $25$ fois : on prélève $2{,}00\ \mathrm{mL}$ de sirop et on complète à $50{,}0\ \mathrm{mL}$ avec de l'eau distillée. La solution diluée $S$ a pour absorbance $A_S = 0{,}468$.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "figure_corrige": "x1_corrige",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Longueur d'onde de travail",
            "partie": "Absorbance et spectre d'absorption",
            "enonce": r"Pourquoi mesure-t-on les absorbances à $507\ \mathrm{nm}$ ?",
            "choix": [
                r"L'absorbance y est maximale : la mesure est la plus sensible.",
                r"Le colorant n'y absorbe pas : la lumière est entièrement transmise.",
                r"C'est la longueur d'onde de la couleur perçue, le rouge.",
                r"La loi de Beer-Lambert n'est valable qu'à cette longueur d'onde.",
            ],
            "bonne": 0,
            "explication": r"""On se place à $\lambda_{\max}$ : l'absorbance y est la plus grande, donc ses variations avec $c$ aussi, et elle change peu si la longueur d'onde est légèrement mal réglée.

::: resultat
$507\ \mathrm{nm} = \lambda_{\max}$ : la mesure est la plus sensible.
:::

::: attention Erreur fréquente
Croire qu'on mesure à la longueur d'onde de la couleur perçue : à $650\ \mathrm{nm}$ (rouge), le sirop n'absorbe presque pas.
:::""",
        },
        {
            "id": "x2",
            "figure_corrige": "x2_corrige",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Couleur perçue",
            "partie": "Absorbance et spectre d'absorption",
            "enonce": r"Le sirop paraît rouge parce qu'il absorbe surtout la lumière rouge.",
            "reponse": False,
            "explication": r"""Le colorant absorbe surtout vers $507\ \mathrm{nm}$, entre le cyan et le vert. Il transmet le rouge : la couleur perçue est la couleur **complémentaire** de la couleur absorbée.

::: resultat
Faux : il absorbe le bleu-vert et transmet le rouge.
:::

::: attention Erreur fréquente
Confondre couleur absorbée et couleur perçue.
:::""",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Exploiter la droite d'étalonnage",
            "partie": "Loi de Beer-Lambert et étalonnage",
            "enonce": r"Calculer la concentration $c_S$ de la solution diluée $S$, en $\mu\mathrm{mol\cdot L^{-1}}$.",
            "nature": "nombre",
            "reponses": ["18.0"],
            "placeholder": "un nombre",
            "tolerance": 0.05,
            "acceptees": ["18", "18,0", "0,468/0,026"],
            "refusees": ["0,0122", "12,2", "450", "0,018"],
            "explication": r"""$A_S = k\,c_S$, donc

$$c_S = \frac{A_S}{k} = \frac{0{,}468}{0{,}0260}$$

::: resultat
$c_S = 18{,}0\ \mu\mathrm{mol\cdot L^{-1}}$, bien dans la gamme d'étalonnage ($5{,}0$ à $30{,}0$).
:::

::: attention Erreur fréquente
Multiplier par $k$ au lieu de diviser : $0{,}468 \times 0{,}0260 \approx 0{,}0122$.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Réaliser la dilution",
            "partie": "Loi de Beer-Lambert et étalonnage",
            "enonce": r"Remettre dans l'ordre les étapes de la préparation et de la mesure de $S$.",
            "etapes": [
                r"Prélever $2{,}00\ \mathrm{mL}$ de sirop avec une pipette jaugée",
                r"Les verser dans une fiole jaugée de $50{,}0\ \mathrm{mL}$",
                r"Compléter avec de l'eau distillée jusqu'au trait de jauge",
                r"Boucher la fiole et la retourner plusieurs fois pour homogénéiser",
                r"Faire le blanc, puis mesurer l'absorbance $A_S$ de la solution",
            ],
            "explication": r"""Prélèvement précis (pipette jaugée), transfert dans la fiole jaugée, ajustement au trait, homogénéisation, et seulement ensuite la mesure.

::: resultat
Pipette, fiole, trait de jauge, homogénéisation, mesure.
:::

::: attention Erreur fréquente
Utiliser une éprouvette graduée ou un bécher : la dilution ne serait pas précise.
:::""",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Facteur de dilution",
            "partie": "Loi de Beer-Lambert et étalonnage",
            "enonce": r"En déduire la concentration en colorant du sirop, en $\mu\mathrm{mol\cdot L^{-1}}$.",
            "nature": "nombre",
            "reponses": ["450"],
            "placeholder": "un nombre",
            "tolerance": 0.5,
            "acceptees": ["450", "25*18"],
            "refusees": ["18", "0,72", "11,7", "45"],
            "explication": r"""Le sirop est $25$ fois plus concentré que $S$ :

$$c_\text{sirop} = 25 \times c_S = 25 \times 18{,}0$$

::: resultat
$c_\text{sirop} = 450\ \mu\mathrm{mol\cdot L^{-1}} = 0{,}450\ \mathrm{mmol\cdot L^{-1}}$.
:::

::: attention Erreur fréquente
Diviser par le facteur de dilution ($0{,}72$) : la solution d'origine est **plus** concentrée que la solution diluée.
:::""",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Validité et choix de la méthode",
            "partie": "Conductimétrie et loi de Kohlrausch",
            "enonce": r"Cocher les affirmations **vraies**.",
            "choix": [
                r"Le facteur de dilution vaut $F = \dfrac{50{,}0}{2{,}00} = 25$.",
                r"Sans dilution, l'absorbance du sirop serait d'environ $11{,}7$ : hors du domaine de validité de la loi de Beer-Lambert.",
                r"On aurait pu mesurer le sirop pur et prolonger la droite d'étalonnage.",
                r"La conductimétrie ne conviendrait pas : la conductivité dépend de tous les ions du sirop, pas seulement du colorant.",
                r"Avec une cuve de $2{,}00\ \mathrm{cm}$, le coefficient $k$ serait divisé par $2$.",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""- $F = \dfrac{V_\text{fiole}}{V_\text{prélevé}} = 25$.
- $A = 25 \times 0{,}468 = 11{,}7$, bien au-delà de $1{,}5$.
- Faux : on n'extrapole jamais une droite d'étalonnage.
- La conductimétrie n'est pas sélective : tous les ions contribuent à $\sigma$.
- Faux : $k = \varepsilon\,\ell$ est **doublé** si $\ell$ double.

::: resultat
Vraies : $F = 25$, l'absorbance $11{,}7$ hors validité, et la conductimétrie non sélective.
:::""",
        },
        {
            "id": "x7",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Concentration en masse",
            "partie": "Loi de Beer-Lambert et étalonnage",
            "enonce": r"La concentration en masse du colorant dans le sirop vaut environ :",
            "choix": [
                r"$0{,}272\ \mathrm{g\cdot L^{-1}}$",
                r"$10{,}9\ \mathrm{mg\cdot L^{-1}}$",
                r"$7{,}45 \times 10^{-7}\ \mathrm{g\cdot L^{-1}}$",
                r"$6{,}80\ \mathrm{g\cdot L^{-1}}$",
            ],
            "bonne": 0,
            "explication": r"""$c_\text{m} = c \times M$, avec $c = 450 \times 10^{-6}\ \mathrm{mol\cdot L^{-1}}$ :

$$c_\text{m} = 450 \times 10^{-6} \times 604$$

::: resultat
$c_\text{m} \approx 0{,}272\ \mathrm{g\cdot L^{-1}}$, soit $272\ \mathrm{mg\cdot L^{-1}}$.
:::

::: attention Erreur fréquente
Utiliser $c_S$ au lieu de $c_\text{sirop}$ ($10{,}9\ \mathrm{mg\cdot L^{-1}}$), ou diviser par $M$ au lieu de multiplier.
:::""",
        },
        {
            "id": "x8",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Proportionnalité",
            "partie": "Loi de Beer-Lambert et étalonnage",
            "enonce": r"Un élève dilue le sirop $20$ fois au lieu de $25$. Quelle absorbance mesure-t-il à $507\ \mathrm{nm}$ ?",
            "nature": "nombre",
            "reponses": ["0.585"],
            "placeholder": "un nombre",
            "tolerance": 0.002,
            "acceptees": ["0,585", "0,468*25/20"],
            "refusees": ["0,374", "0,468", "11,7", "0,0234"],
            "explication": r"""La nouvelle solution est à $\dfrac{450}{20} = 22{,}5\ \mu\mathrm{mol\cdot L^{-1}}$, et $A$ est proportionnelle à $c$ :

$$A = 0{,}0260 \times 22{,}5$$

::: resultat
$A = 0{,}585$, toujours dans la gamme d'étalonnage.
:::

::: attention Erreur fréquente
Écrire $0{,}468 \times \dfrac{20}{25} \approx 0{,}374$ : moins diluée, la solution absorbe **plus**.
:::""",
        },
    ],
}
