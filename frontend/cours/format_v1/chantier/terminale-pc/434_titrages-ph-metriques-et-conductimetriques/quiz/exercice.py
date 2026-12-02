# -*- coding: utf-8 -*-
"""Quiz 4 « Épreuve de synthèse » du chapitre « Titrages pH-métriques et conductimétriques » (notion 434).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Détartrant en poudre : acide sulfamique H2NSO3H (acide fort, M = 97,1 g/mol), étiquette 98 %. 1,00 g dans 200,0 mL ;
20,0 mL titrés par la soude à 0,100 mol/L ; courbe calculée (figures.py), tangentes -> VE = 10,1 mL ;
c = 5,05e-2 mol/L ; n total = 1,01e-2 mol ; m = 0,981 g -> 98,1 %. Vérifications : verif_quiz.py.
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la pureté d'un détartrant",
    "intro": "Une épreuve type bac en 8 questions : réaction support, indicateur coloré, méthode des tangentes, concentration, composition du bécher et pureté du produit.",
    "duree": 25,
    "parties": [
        "Principe d'un titrage",
        "Composition du système au cours du titrage",
        "Titrage avec suivi pH-métrique",
        "Exploiter un titrage et évaluer l'incertitude",
    ],
    "contexte": r"""Un détartrant pour cafetière est vendu en poudre. Son étiquette indique : « acide sulfamique : $98\ \%$ en masse ». L'acide sulfamique $\ce{H2NSO3H}$ est un acide fort, de masse molaire $M = 97{,}1\ \mathrm{g\cdot mol^{-1}}$.

On dissout $m = 1{,}00\ \mathrm{g}$ de poudre dans de l'eau distillée, dans une fiole jaugée de $200{,}0\ \mathrm{mL}$ : c'est la solution $S$. On titre $V_\mathrm{A} = 20{,}0\ \mathrm{mL}$ de $S$ par la soude $(\ce{Na+}, \ce{HO-})$ à $c_\mathrm{B} = 0{,}100\ \mathrm{mol\cdot L^{-1}}$, avec suivi pH-métrique. Réaction support :

$$\ce{H2NSO3H + HO- -> H2NSO3- + H2O}$$

Zones de virage : hélianthine $3{,}1$ à $4{,}4$ ; bleu de bromothymol $6{,}0$ à $7{,}6$ ; phénolphtaléine $8{,}2$ à $10{,}0$.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Réaction support",
            "partie": "Principe d'un titrage",
            "enonce": r"La réaction support d'un titrage doit être :",
            "choix": [r"totale, rapide et unique", r"totale, mais elle peut être lente", r"équilibrée, donc non totale", r"forcément une réaction d'oxydo-réduction"],
            "bonne": 0,
            "explication": r"""**Totale** pour que toute l'espèce titrée réagisse, **rapide** pour que chaque mesure corresponde à l'état final, **unique** pour que la soude ne réagisse qu'avec l'acide sulfamique.

::: resultat
Totale, rapide et unique : c'est le cas d'un acide fort avec la soude.
:::

::: attention Erreur fréquente
Croire qu'un titrage est forcément une oxydo-réduction : ici, c'est une réaction acide-base.
:::""",
        },
        {
            "id": "x2",
            "figure_corrige": "x2_corrige",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Indicateur coloré",
            "partie": "Titrage avec suivi pH-métrique",
            "enonce": r"Sans pH-mètre, le bleu de bromothymol aurait permis de repérer l'équivalence de ce titrage.",
            "reponse": True,
            "explication": r"""Acide fort titré par une base forte : le bécher contient à l'équivalence des ions spectateurs, $\mathrm{pH_E} = 7{,}0$. Ce pH est dans la zone de virage du BBT ($6{,}0$ à $7{,}6$), au milieu du saut.

::: resultat
Vrai.
:::""",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Méthode des tangentes",
            "partie": "Titrage avec suivi pH-métrique",
            "enonce": r"Par la méthode des tangentes parallèles, déterminer le volume à l'équivalence $V_\mathrm{E}$, en $\mathrm{mL}$.",
            "nature": "nombre",
            "reponses": ["10.1"],
            "placeholder": "un nombre",
            "tolerance": 0.15,
            "acceptees": ["10,1", "10,10"],
            "refusees": ["7", "12", "20", "5"],
            "explication": r"""On trace deux tangentes parallèles, de part et d'autre du saut, puis la parallèle $D$ à égale distance : elle coupe la courbe au point d'équivalence $E$.

::: resultat
$V_\mathrm{E} = 10{,}1\ \mathrm{mL}$ et $\mathrm{pH_E} \approx 7{,}0$.
:::

::: attention Erreur fréquente
Lire l'abscisse du début ou de la fin du saut : $E$ est au **milieu** du saut.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Exploiter le titrage",
            "partie": "Exploiter un titrage et évaluer l'incertitude",
            "enonce": r"Remettre dans l'ordre la démarche qui mène de la courbe à la pureté du détartrant.",
            "etapes": [
                r"Lire $V_\mathrm{E}$ sur la courbe",
                r"Calculer la quantité d'acide dans la prise d'essai : $n = c_\mathrm{B} \times V_\mathrm{E}$",
                r"Multiplier cette quantité par $10$ pour avoir celle de toute la fiole de $200{,}0\ \mathrm{mL}$",
                r"Calculer la masse d'acide sulfamique de la fiole : $m_\text{acide} = n_\text{fiole} \times M$",
                r"Diviser par $1{,}00\ \mathrm{g}$ et comparer aux $98\ \%$ de l'étiquette",
            ],
            "explication": r"""On remonte du volume lu à la quantité titrée, puis de la prise d'essai ($20{,}0\ \mathrm{mL}$) à toute la solution $S$ ($200{,}0\ \mathrm{mL}$, facteur $10$), puis à la masse et au pourcentage.

::: resultat
Lecture, quantité titrée, facteur $10$, masse, pourcentage.
:::

::: attention Erreur fréquente
Oublier le facteur $10$ : on ne titre qu'un dixième de la solution $S$.
:::""",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Concentration de S",
            "partie": "Principe d'un titrage",
            "enonce": r"Calculer la concentration $c_\mathrm{A}$ de la solution $S$ en acide sulfamique, en $\mathrm{mol\cdot L^{-1}}$.",
            "nature": "nombre",
            "reponses": ["0.0505"],
            "placeholder": "un nombre",
            "tolerance": 0.0003,
            "acceptees": ["0,0505", "5,05*10^(-2)", "0,100*10,1/20"],
            "refusees": ["0,198", "0,505", "0,00505", "0,101"],
            "explication": r"""À l'équivalence, $c_\mathrm{A}\,V_\mathrm{A} = c_\mathrm{B}\,V_\mathrm{E}$ (coefficients $1$ et $1$) :

$$c_\mathrm{A} = \frac{0{,}100 \times 10{,}1}{20{,}0}$$

::: resultat
$c_\mathrm{A} = 5{,}05 \times 10^{-2}\ \mathrm{mol\cdot L^{-1}}$.
:::

::: attention Erreur fréquente
Inverser les volumes : $\dfrac{0{,}100 \times 20{,}0}{10{,}1} \approx 0{,}198$.
:::""",
        },
        {
            "id": "x6",
            "figure_corrige": "x6_corrige",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Composition après l'équivalence",
            "partie": "Composition du système au cours du titrage",
            "enonce": r"Quelle quantité d'ions $\ce{HO-}$, en $\mathrm{mmol}$, le bécher contient-il après l'ajout de $15{,}0\ \mathrm{mL}$ de soude ?",
            "nature": "nombre",
            "reponses": ["0.49"],
            "placeholder": "un nombre",
            "tolerance": 0.005,
            "acceptees": ["0,49", "0,490", "1,5-1,01"],
            "refusees": ["1,5", "1,01", "2,51", "0"],
            "explication": r"""Après l'équivalence, l'acide a disparu. Soude versée : $0{,}100 \times 15{,}0 = 1{,}50\ \mathrm{mmol}$ ; acide titré : $0{,}100 \times 10{,}1 = 1{,}01\ \mathrm{mmol}$.

$$n(\ce{HO-}) = 1{,}50 - 1{,}01$$

::: resultat
$n(\ce{HO-}) = 0{,}49\ \mathrm{mmol}$ en excès.
:::

::: attention Erreur fréquente
Répondre $1{,}50\ \mathrm{mmol}$ : $1{,}01\ \mathrm{mmol}$ d'ions $\ce{HO-}$ ont été consommés par l'acide.
:::""",
        },
        {
            "id": "x7",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Pureté du produit",
            "partie": "Exploiter un titrage et évaluer l'incertitude",
            "enonce": r"Le pourcentage en masse d'acide sulfamique dans la poudre vaut :",
            "choix": [r"$98{,}1\ \%$", r"$9{,}81\ \%$", r"$1{,}01\ \%$", r"$196\ \%$"],
            "bonne": 0,
            "explication": r"""$n_\text{fiole} = 10 \times 1{,}01 \times 10^{-3} = 1{,}01 \times 10^{-2}\ \mathrm{mol}$, puis

$$m_\text{acide} = 1{,}01 \times 10^{-2} \times 97{,}1 \approx 0{,}981\ \mathrm{g}$$

::: resultat
$\dfrac{0{,}981}{1{,}00} = 98{,}1\ \%$ : l'indication de l'étiquette ($98\ \%$) est confirmée.
:::

::: attention Erreur fréquente
Oublier le facteur $10$ ($9{,}81\ \%$) ou la masse molaire ($1{,}01\ \%$) ; un pourcentage supérieur à $100\ \%$ signale une erreur.
:::""",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Protocole et méthodes",
            "partie": "Titrage avec suivi pH-métrique",
            "enonce": r"Cocher les affirmations **vraies**.",
            "choix": [
                r"Ajouter $30\ \mathrm{mL}$ d'eau distillée dans le bécher pour immerger la sonde ne modifie pas $V_\mathrm{E}$.",
                r"On rince la burette à l'eau distillée juste avant de la remplir de soude.",
                r"Un suivi conductimétrique aurait aussi permis de repérer l'équivalence.",
                r"$\mathrm{pH_E} \gt 7$ car l'ion $\ce{H2NSO3-}$ est une base.",
                r"À l'équivalence, la quantité d'ions $\ce{HO-}$ versée est égale à la quantité d'acide de la prise d'essai.",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""- L'eau ne change pas la quantité d'acide titré.
- Faux : on la rince avec la **soude**, sinon l'eau restante la diluerait et $V_\mathrm{E}$ serait trop grand.
- Des ions $\ce{H3O+}$ très conducteurs disparaissent, puis des ions $\ce{HO-}$ s'accumulent : deux droites.
- Faux : l'acide est fort, sa base conjuguée n'a pas de propriété basique ; $\mathrm{pH_E} = 7{,}0$.
- Coefficients $1$ et $1$ dans la réaction support.

::: resultat
Vraies : l'eau ajoutée sans effet, le suivi conductimétrique possible, et l'égalité des quantités à l'équivalence.
:::""",
        },
    ],
}
