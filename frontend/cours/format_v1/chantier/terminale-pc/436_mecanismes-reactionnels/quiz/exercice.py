# -*- coding: utf-8 -*-
"""Quiz 4 « Épreuve de synthèse » du chapitre « Mécanismes réactionnels » (notion 436) : la saponification d'un ester.

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Éthanoate d'éthyle + ion hydroxyde, trois actes : addition sur C=O (intermédiaire I), départ de l'ion éthanolate,
transfert d'un ion H+. Vérifications : verif_quiz.py.
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la saponification d'un ester",
    "intro": "Une épreuve type bac en 8 questions : sites donneurs et accepteurs, flèches courbes, intermédiaires, bilan du mécanisme et facteurs cinétiques.",
    "duree": 25,
    "parties": [
        "Du bilan au mécanisme réactionnel",
        "Sites donneurs et accepteurs de doublets d'électrons",
        "Flèches courbes",
        "Catalyse et mécanisme",
        "Interprétation microscopique des facteurs cinétiques",
    ],
    "contexte": r"""On fabrique des savons en faisant réagir des esters avec l'ion hydroxyde : c'est la **saponification**. On l'étudie sur un ester simple, l'éthanoate d'éthyle :

$$\ce{CH3COOC2H5 + HO-}$$
$$\ce{-> CH3COO- + C2H5OH}$$

Le mécanisme proposé comporte trois actes élémentaires (I est une entité de formule $\ce{C4H9O3-}$, à quatre liaisons autour de l'ancien carbone du groupe $\mathrm{C{=}O}$) :
- acte 1 : $\ce{CH3COOC2H5 + HO- -> I}$
- acte 2 : $\ce{I -> CH3COOH + C2H5O-}$
- acte 3 : $\ce{CH3COOH + C2H5O-}$ $\ce{-> CH3COO- + C2H5OH}$

Électronégativités : $\chi(\mathrm{C}) = 2{,}55$ ; $\chi(\mathrm{O}) = 3{,}44$ ; $\chi(\mathrm{H}) = 2{,}20$.""",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Site accepteur",
            "partie": "Sites donneurs et accepteurs de doublets d'électrons",
            "enonce": r"Dans l'ester, quel atome est le site accepteur attaqué par l'ion hydroxyde à l'acte 1 ?",
            "choix": [
                r"le carbone du groupe $\mathrm{C{=}O}$",
                r"l'oxygène du groupe $\mathrm{C{=}O}$",
                r"un hydrogène du groupe $\ce{CH3}$",
                r"le carbone terminal du groupe éthyle",
            ],
            "bonne": 0,
            "explication": r"""$\Delta\chi(\mathrm{C{-}O}) = 3{,}44 - 2{,}55 = 0{,}89$ : le carbone, lié à deux atomes d'oxygène, porte $\delta^+$. C'est le site accepteur ; l'oxygène de $\ce{HO-}$ est le site donneur.

::: resultat
Le carbone du groupe $\mathrm{C{=}O}$.
:::

::: attention Erreur fréquente
Choisir l'oxygène de $\mathrm{C{=}O}$ : il porte $\delta^-$, c'est un site donneur.
:::""",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Intermédiaire",
            "partie": "Du bilan au mécanisme réactionnel",
            "enonce": r"L'ion éthanolate $\ce{C2H5O-}$, formé à l'acte 2 puis consommé à l'acte 3, est un intermédiaire réactionnel.",
            "reponse": True,
            "explication": r"""Formé puis consommé, il n'apparaît pas dans l'équation de la réaction.

::: resultat
Vrai.
:::""",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Flèches de l'acte 1",
            "partie": "Flèches courbes",
            "enonce": r"Les schémas de Lewis des réactifs de l'acte 1 sont donnés ci-dessous. Quelles flèches courbes représentent cet acte ?",
            "figure": "x3_enonce",
            "choix": [
                r"Du doublet de $\mathrm{O}$ ($\ce{HO-}$) vers $\mathrm{C}$, et de la double liaison $\mathrm{C{=}O}$ vers son $\mathrm{O}$",
                r"De $\mathrm{C}$ vers l'oxygène de $\ce{HO-}$, et de l'oxygène de $\mathrm{C{=}O}$ vers $\mathrm{C}$",
                r"Du doublet de $\mathrm{O}$ ($\ce{HO-}$) vers $\mathrm{C}$ seulement",
                r"De la liaison $\mathrm{C{-}O}$ (côté éthyle) vers l'oxygène de $\ce{HO-}$",
            ],
            "bonne": 0,
            "explication": r"""Le doublet de l'oxygène de $\ce{HO-}$ forme une liaison avec le carbone $\delta^+$. Ce carbone a déjà quatre liaisons : l'une des deux liaisons de $\mathrm{C{=}O}$ se rompt, son doublet part sur l'oxygène, plus électronégatif, qui devient chargé négativement.

::: resultat
Deux flèches : $\mathrm{O}$ de $\ce{HO-}$ vers $\mathrm{C}$, double liaison vers $\mathrm{O}$.
:::

::: attention Erreur fréquente
Oublier la seconde flèche : le carbone aurait cinq liaisons.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Bilan du mécanisme",
            "partie": "Du bilan au mécanisme réactionnel",
            "enonce": r"Remettre dans l'ordre la vérification du bilan du mécanisme.",
            "etapes": [
                r"Écrire les trois actes les uns sous les autres (aucun n'est à multiplier)",
                r"Additionner les trois actes membre à membre",
                r"Simplifier I, $\ce{CH3COOH}$ et $\ce{C2H5O-}$, présents des deux côtés",
                r"Vérifier les éléments et la charge : $-1$ de chaque côté",
            ],
            "explication": r"""Chaque intermédiaire est formé une fois et consommé une fois : les trois actes s'additionnent tels quels. Après simplification, on retrouve l'équation de la saponification.

::: resultat
Écrire, additionner, simplifier, vérifier.
:::

::: attention Erreur fréquente
Oublier de vérifier la charge : elle doit valoir $-1$ dans les deux membres.
:::""",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Compter les intermédiaires",
            "partie": "Du bilan au mécanisme réactionnel",
            "enonce": r"Combien ce mécanisme compte-t-il d'intermédiaires réactionnels ?",
            "nature": "nombre",
            "reponses": ["3"],
            "placeholder": "un nombre",
            "tolerance": 0.01,
            "acceptees": ["3", "1+2"],
            "refusees": ["1", "2", "4", "0"],
            "explication": r"""I (formé à l'acte 1, consommé à l'acte 2), $\ce{CH3COOH}$ et $\ce{C2H5O-}$ (formés à l'acte 2, consommés à l'acte 3).

::: resultat
$3$ intermédiaires réactionnels.
:::

::: attention Erreur fréquente
Oublier $\ce{CH3COOH}$ : on croit souvent que seules les entités chargées ou instables sont des intermédiaires.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Flèche de l'acte 3",
            "partie": "Flèches courbes",
            "enonce": r"À l'acte 3, la flèche courbe qui forme la nouvelle liaison $\mathrm{O{-}H}$ de l'éthanol part :",
            "choix": [
                r"d'un doublet non liant de l'oxygène de $\ce{C2H5O-}$",
                r"de l'atome d'hydrogène de $\ce{CH3COOH}$",
                r"de la double liaison $\mathrm{C{=}O}$ de l'acide",
                r"de la liaison $\mathrm{O{-}C_2H_5}$ de l'ion éthanolate",
            ],
            "bonne": 0,
            "explication": r"""L'acte 3 est un transfert d'ion $\ce{H+}$ : le doublet de l'oxygène chargé de l'ion éthanolate (donneur) va vers l'hydrogène $\delta^+$ de l'acide ; la liaison $\mathrm{O{-}H}$ de l'acide se rompt et son doublet reste sur l'oxygène.

::: resultat
D'un doublet non liant de l'oxygène de $\ce{C2H5O-}$.
:::

::: attention Erreur fréquente
Faire partir la flèche de l'hydrogène : il est le site **accepteur**.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Fréquence des chocs",
            "partie": "Interprétation microscopique des facteurs cinétiques",
            "enonce": r"On triple la concentration de l'ester et on double celle des ions hydroxyde. Par quel nombre la fréquence des chocs de l'acte 1 est-elle multipliée ?",
            "nature": "nombre",
            "reponses": ["6"],
            "placeholder": "un nombre",
            "tolerance": 0.01,
            "acceptees": ["6", "3*2"],
            "refusees": ["5", "3", "2", "9"],
            "explication": r"""L'acte 1 est un choc entre l'ester et l'ion hydroxyde : sa fréquence est proportionnelle au produit des deux concentrations.

$$3 \times 2 = 6$$

::: resultat
Elle est multipliée par $6$.
:::

::: attention Erreur fréquente
Additionner les facteurs ($3 + 2 = 5$) au lieu de les multiplier.
:::""",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Mécanisme et facteurs cinétiques",
            "partie": "Catalyse et mécanisme",
            "enonce": r"Cocher les affirmations **vraies**.",
            "choix": [
                r"Chauffer le mélange accélère surtout la réaction parce que les chocs deviennent plus souvent efficaces.",
                r"Les ions hydroxyde sont un catalyseur de la saponification.",
                r"L'acte 1 est une addition sur la double liaison $\mathrm{C{=}O}$.",
                r"Un intermédiaire réactionnel figure dans l'équation de la réaction.",
                r"La charge totale vaut $-1$ avant et après chacun des trois actes.",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""- Effet principal de la température : plus de chocs assez énergétiques.
- Faux : $\ce{HO-}$ est consommé et n'est pas régénéré ; c'est un réactif.
- $\ce{HO-}$ se lie au carbone de $\mathrm{C{=}O}$, une liaison de la double liaison se rompt.
- Faux : formé puis consommé, il disparaît du bilan.
- Acte 1 : $0 - 1 = -1$ ; acte 2 : $-1 = 0 - 1$ ; acte 3 : $0 - 1 = -1 + 0$.

::: resultat
Vraies : l'effet de la température, l'addition sur $\mathrm{C{=}O}$, et la conservation de la charge.
:::""",
        },
    ],
}
