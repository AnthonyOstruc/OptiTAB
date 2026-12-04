# -*- coding: utf-8 -*-
"""Quiz 4 « Épreuve de synthèse » du chapitre « Force des acides et des bases » (notion 440) : la vitamine C.

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Acide ascorbique AH, pKa = 4,1 ; c = 1,0e-2 mol/L, pH mesuré 3,07 (cohérent avec Ka = 10^-4,1) ; estomac pH 1,5 ;
pH 4,6 -> 76 % d'ion ascorbate ; réaction avec HCO3- (pKa 6,4) : K = 10^2,3. Vérifications : verif_quiz.py.
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la vitamine C, un acide faible",
    "intro": "Une épreuve type bac en 8 questions : acide fort ou faible, constante d'acidité, taux d'avancement, diagramme de distribution et réaction acide-base.",
    "duree": 25,
    "parties": [
        "Le produit ionique de l'eau",
        "Acides forts et bases fortes",
        "La constante d'acidité",
        "Prédominance, indicateurs colorés et solutions tampons",
    ],
    "contexte": r"""La vitamine C est l'acide ascorbique, noté $\mathrm{AH}$ ; sa base conjuguée est l'ion ascorbate $\mathrm{A^-}$. Le $\mathrm{p}K_\mathrm{A}$ du couple $\mathrm{AH}/\mathrm{A^-}$ vaut $4{,}1$ à $25\ ^\circ\mathrm{C}$.

On dissout un comprimé dans de l'eau pour obtenir une solution de concentration apportée $c = 1{,}0 \times 10^{-2}\ \mathrm{mol\cdot L^{-1}}$ ; son pH mesuré vaut $3{,}07$.

La figure donne le diagramme de distribution du couple.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Acide fort ou faible",
            "partie": "Acides forts et bases fortes",
            "enonce": r"Un acide fort de même concentration aurait un pH de $2{,}0$. L'acide ascorbique est donc :",
            "choix": [r"un acide faible", r"un acide fort", r"une base faible", r"une espèce amphotère"],
            "bonne": 0,
            "explication": r"""Le pH mesuré ($3{,}07$) est plus grand que $-\log c = 2{,}0$ : l'acide n'a réagi que partiellement avec l'eau.

::: resultat
Un acide faible.
:::

::: attention Erreur fréquente
Conclure « fort » parce que la solution est acide : un acide faible donne aussi un pH inférieur à $7$.
:::""",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Constante d'acidité",
            "partie": "La constante d'acidité",
            "enonce": r"La constante d'acidité du couple vaut $K_\mathrm{A} = 10^{-4{,}1} \approx 7{,}9 \times 10^{-5}$.",
            "reponse": True,
            "explication": r"""$\mathrm{p}K_\mathrm{A} = -\log K_\mathrm{A}$, donc $K_\mathrm{A} = 10^{-\mathrm{p}K_\mathrm{A}}$.

::: resultat
Vrai.
:::""",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Taux d'avancement final",
            "partie": "La constante d'acidité",
            "enonce": r"Calculer le taux d'avancement final $\tau$ de la réaction de l'acide ascorbique avec l'eau.",
            "nature": "nombre",
            "reponses": ["0.0851"],
            "placeholder": "un nombre",
            "tolerance": 0.003,
            "acceptees": ["0,085", "0,0851", "10^(-3,07)/0,01"],
            "refusees": ["3,07", "0,85", "0,0085", "1"],
            "explication": r"""$[\ce{H3O+}]_\mathrm{f} = 10^{-3{,}07} \approx 8{,}5 \times 10^{-4}\ \mathrm{mol\cdot L^{-1}}$ ; l'acide est limitant :

$$\tau = \frac{8{,}5 \times 10^{-4}}{1{,}0 \times 10^{-2}}$$

::: resultat
$\tau \approx 0{,}085$ : environ $8{,}5\ \%$ de l'acide a réagi.
:::

::: attention Erreur fréquente
Prendre $10^{3{,}07}$ ou oublier de diviser par $c$.
:::""",
        },
        {
            "id": "x4",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Vérifier le pKa",
            "partie": "La constante d'acidité",
            "enonce": r"Remettre dans l'ordre la vérification du $\mathrm{p}K_\mathrm{A}$ à partir du pH mesuré.",
            "etapes": [
                r"Calculer $[\ce{H3O+}] = 10^{-3{,}07}$",
                r"En déduire $[\mathrm{A^-}] = [\ce{H3O+}]$ et $[\mathrm{AH}] = c - [\ce{H3O+}]$",
                r"Calculer $K_\mathrm{A} = \dfrac{[\mathrm{A^-}]\,[\ce{H3O+}]}{[\mathrm{AH}]}$",
                r"Calculer $\mathrm{p}K_\mathrm{A} = -\log K_\mathrm{A}$ et comparer à $4{,}1$",
            ],
            "explication": r"""$[\ce{H3O+}] \approx 8{,}5 \times 10^{-4}$, $[\mathrm{AH}] \approx 9{,}15 \times 10^{-3}$, $K_\mathrm{A} \approx 7{,}9 \times 10^{-5}$, $\mathrm{p}K_\mathrm{A} \approx 4{,}1$ : la mesure confirme la valeur tabulée.

::: resultat
$[\ce{H3O+}]$, concentrations à l'équilibre, $K_\mathrm{A}$, $\mathrm{p}K_\mathrm{A}$.
:::

::: attention Erreur fréquente
Prendre $[\mathrm{AH}] = c$ : une partie de l'acide a réagi.
:::""",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Forme prédominante dans l'estomac",
            "partie": "Prédominance, indicateurs colorés et solutions tampons",
            "enonce": r"Dans l'estomac, le pH vaut environ $1{,}5$. Sous quelle forme se trouve la vitamine C ?",
            "choix": [
                r"presque entièrement sous forme d'acide $\mathrm{AH}$",
                r"presque entièrement sous forme d'ion ascorbate $\mathrm{A^-}$",
                r"moitié $\mathrm{AH}$, moitié $\mathrm{A^-}$",
                r"on ne peut pas le savoir sans connaître $c$",
            ],
            "bonne": 0,
            "explication": r"""$\mathrm{pH} = 1{,}5 \lt \mathrm{p}K_\mathrm{A} - 1$ : l'acide prédomine largement ; le diagramme donne près de $100\ \%$ de $\mathrm{AH}$.

::: resultat
Sous forme d'acide $\mathrm{AH}$ (plus de $99\ \%$).
:::

::: attention Erreur fréquente
Croire que la proportion dépend de $c$ : elle ne dépend que de $\mathrm{pH} - \mathrm{p}K_\mathrm{A}$.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Proportion d'ion ascorbate",
            "partie": "Prédominance, indicateurs colorés et solutions tampons",
            "enonce": r"Quel pourcentage de la vitamine C est sous forme d'ion ascorbate dans une solution de pH $4{,}6$ ?",
            "nature": "nombre",
            "reponses": ["76"],
            "placeholder": "un nombre",
            "tolerance": 1,
            "acceptees": ["76", "75,97"],
            "refusees": ["24", "50", "90", "10"],
            "explication": r"""$\dfrac{[\mathrm{A^-}]}{[\mathrm{AH}]} = 10^{\,4{,}6 - 4{,}1} = 10^{0{,}5} \approx 3{,}16$ :

$$\%\,\mathrm{A^-} = \frac{100 \times 3{,}16}{1 + 3{,}16}$$

::: resultat
Environ $76\ \%$ d'ion ascorbate ; le diagramme donne $24\ \%$ d'acide.
:::

::: attention Erreur fréquente
Lire la courbe de l'acide ($24\ \%$) au lieu de celle de la base.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Réaction avec l'ion hydrogénocarbonate",
            "partie": "La constante d'acidité",
            "enonce": r"Un comprimé effervescent contient de l'hydrogénocarbonate de sodium : $\mathrm{AH} + \ce{HCO3-} \to \mathrm{A^-} + \ce{CO2,H2O}$, avec $\mathrm{p}K_\mathrm{A}(\ce{CO2,H2O}/\ce{HCO3-}) = 6{,}4$. La constante de cette réaction vaut :",
            "choix": [r"$10^{2{,}3} \approx 2{,}0 \times 10^{2}$", r"$10^{-2{,}3} \approx 5{,}0 \times 10^{-3}$", r"$2{,}3$", r"$10^{10{,}5}$"],
            "bonne": 0,
            "explication": r"""$K = 10^{\,\mathrm{p}K_{\mathrm{A2}} - \mathrm{p}K_{\mathrm{A1}}}$, où $\mathrm{p}K_{\mathrm{A1}} = 4{,}1$ est celui de l'acide qui réagit et $\mathrm{p}K_{\mathrm{A2}} = 6{,}4$ celui de l'acide conjugué de la base :

$$K = 10^{\,6{,}4 - 4{,}1} = 10^{2{,}3}$$

::: resultat
$K \approx 2{,}0 \times 10^{2}$ : la réaction est bien avancée, le gaz $\ce{CO2}$ formé fait l'effervescence.
:::

::: attention Erreur fréquente
Inverser l'ordre des $\mathrm{p}K_\mathrm{A}$ ($10^{-2{,}3}$) ou les additionner ($10^{10{,}5}$).
:::""",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Bilan",
            "partie": "Le produit ionique de l'eau",
            "enonce": r"Cocher les affirmations **vraies** (à $25\ ^\circ\mathrm{C}$).",
            "choix": [
                r"Dans la solution de pH $3{,}07$, $[\ce{HO-}] \approx 1{,}2 \times 10^{-11}\ \mathrm{mol\cdot L^{-1}}$.",
                r"Diluer dix fois la solution augmenterait son pH d'exactement $1$.",
                r"À $\mathrm{pH} = 4{,}1$, la solution contient autant d'acide ascorbique que d'ion ascorbate.",
                r"Le $\mathrm{p}K_\mathrm{A}$ de la vitamine C dépend de la concentration du comprimé dissous.",
                r"L'acide ascorbique est plus fort que le dioxyde de carbone dissous.",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""- $[\ce{HO-}] = \dfrac{10^{-14}}{10^{-3{,}07}} \approx 1{,}2 \times 10^{-11}\ \mathrm{mol\cdot L^{-1}}$.
- Faux : pour un acide faible, la hausse est inférieure à $1$, car il réagit davantage quand on le dilue.
- À $\mathrm{pH} = \mathrm{p}K_\mathrm{A}$, $[\mathrm{AH}] = [\mathrm{A^-}]$.
- Faux : $K_\mathrm{A}$ ne dépend que de la température.
- $4{,}1 \lt 6{,}4$.

::: resultat
Vraies : $[\ce{HO-}]$, l'égalité à $\mathrm{pH} = \mathrm{p}K_\mathrm{A}$, et la comparaison des forces.
:::""",
        },
    ],
}
