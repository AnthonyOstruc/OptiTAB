# -*- coding: utf-8 -*-
"""Quiz 4 « Épreuve de synthèse » du chapitre « Transformations acide-base » (notion 432) : l'eau d'une piscine.

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
HClO/ClO− désinfecte ; pH 7,8 trop élevé, ramené à 7,2 par un « pH moins » à l'hydrogénosulfate (HSO4−/SO4²−).
Vérifications : verif_quiz.py.
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le pH d'une piscine",
    "intro": "Une épreuve type bac en 8 questions : couples, équation d'une réaction acide-base, espèce amphotère, calculs de pH et de concentration.",
    "duree": 25,
    "parties": [
        "Acides et bases de Brönsted",
        "Réaction acide-base",
        "Couples à connaître et espèces amphotères",
        "pH d'une solution",
    ],
    "contexte": r"""L'eau d'une piscine est désinfectée par l'acide hypochloreux $\ce{HClO}$, de schéma de Lewis $\ce{H-O-Cl}$ (couple $\ce{HClO}/\ce{ClO-}$). Pour qu'il soit efficace, le pH de l'eau doit rester entre $7{,}0$ et $7{,}4$ (à $25\ ^\circ\mathrm{C}$).

Un jour, on mesure $\mathrm{pH} = 7{,}8$. On ajoute alors un produit « pH moins » qui contient des ions hydrogénosulfate $\ce{HSO4-}$ (couple $\ce{HSO4-}/\ce{SO4^2-}$), jusqu'à obtenir $\mathrm{pH} = 7{,}2$.""",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Base conjuguée",
            "partie": "Acides et bases de Brönsted",
            "enonce": r"La base conjuguée de l'acide hypochloreux $\ce{HClO}$ est :",
            "choix": [r"$\ce{ClO-}$", r"$\ce{Cl-}$", r"$\ce{H2ClO+}$", r"$\ce{ClO2-}$"],
            "bonne": 0,
            "explication": r"""$\ce{HClO = ClO- + H+}$ : la base a un $\mathrm{H}$ de moins et une charge de moins.

::: resultat
$\ce{ClO-}$, l'ion hypochlorite.
:::

::: attention Erreur fréquente
Choisir $\ce{H2ClO+}$ : on a ajouté un $\ce{H+}$ au lieu de l'enlever.
:::""",
        },
        {
            "id": "x2",
            "type": "saisie",
            "niveau": "Découverte",
            "theme": "Facteur de concentration",
            "partie": "pH d'une solution",
            "enonce": r"Le pH passe de $7{,}8$ à $7{,}2$. Par quel facteur la concentration $[\ce{H3O+}]$ est-elle multipliée ? (arrondi à l'unité)",
            "nature": "nombre",
            "reponses": ["4"],
            "placeholder": "un entier",
            "tolerance": 0.05,
            "acceptees": ["4", "10^0,6"],
            "refusees": ["0,6", "6", "0,25", "60"],
            "explication": r"""Le pH diminue de $0{,}6$, donc $[\ce{H3O+}]$ est multipliée par $10^{0{,}6} \approx 3{,}98$.

::: resultat
La concentration en ion oxonium est multipliée par environ $4$.
:::

::: attention Erreur fréquente
Répondre $0{,}6$ (l'écart de pH) ou diviser au lieu de multiplier : le pH baisse, donc $[\ce{H3O+}]$ **augmente**.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "figure_corrige": "x2_corrige",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "Acide, neutre ou basique",
            "partie": "pH d'une solution",
            "enonce": r"À $25\ ^\circ\mathrm{C}$, une eau de pH $7{,}8$ est basique.",
            "reponse": True,
            "explication": r"""$\mathrm{pH} > 7$ à $25\ ^\circ\mathrm{C}$ : la solution est basique (légèrement).

::: resultat
Vrai.
:::""",
        },
        {
            "id": "x4",
            "figure_corrige": "x4_corrige",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Action du « pH moins »",
            "partie": "Réaction acide-base",
            "enonce": r"Remettre dans l'ordre l'explication de l'action du « pH moins » sur l'eau.",
            "etapes": [
                r"$\ce{HSO4-}$ est un acide : $\ce{HSO4- = SO4^2- + H+}$",
                r"L'eau capte l'ion $\ce{H+}$ : $\ce{H2O + H+ = H3O+}$",
                r"Équation : $\ce{HSO4- + H2O}$ $\ce{-> SO4^2- + H3O+}$",
                r"$[\ce{H3O+}]$ augmente : le pH diminue",
            ],
            "explication": r"""On écrit les deux demi-équations dans le bon sens, on les additionne, puis on interprète l'effet sur le pH.

::: resultat
$\ce{HSO4- + H2O -> SO4^2- + H3O+}$ : il se forme des ions oxonium, le pH baisse.
:::

::: attention Erreur fréquente
Croire que $\ce{SO4^2-}$ fait baisser le pH : c'est la formation de $\ce{H3O+}$ qui le fait.
:::""",
        },
        {
            "id": "x5",
            "type": "associer",
            "niveau": "Entraînement",
            "theme": "Rôles dans la réaction",
            "partie": "Réaction acide-base",
            "enonce": r"Dans la réaction $\ce{HSO4- + H2O -> SO4^2- + H3O+}$, associer chaque espèce à son rôle.",
            "gauche": [r"$\ce{HSO4-}$", r"$\ce{H2O}$", r"$\ce{SO4^2-}$", r"$\ce{H3O+}$"],
            "droite": [r"acide qui cède $\ce{H+}$", r"base qui capte $\ce{H+}$", r"base conjuguée de $\ce{HSO4-}$", r"acide conjugué de $\ce{H2O}$"],
            "explication": r"""Deux couples : $\ce{HSO4-}/\ce{SO4^2-}$ et $\ce{H3O+}/\ce{H2O}$. L'acide du premier couple réagit avec la base du second.

::: resultat
Acide ; base ; base conjuguée ; acide conjugué.
:::

::: attention Erreur fréquente
Associer $\ce{H3O+}$ à $\ce{HSO4-}$ : chaque espèce se rattache à **son** couple.
:::""",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Bilan sur les couples",
            "partie": "Couples à connaître et espèces amphotères",
            "enonce": r"Cocher les affirmations **vraies**.",
            "choix": [
                r"Ici l'eau joue le rôle d'une base, mais face à $\ce{HO-}$ elle jouerait celui d'un acide.",
                r"$\ce{HSO4-}$ et $\ce{SO4^2-}$ forment un couple acide-base.",
                r"$\ce{H2SO4}$ et $\ce{SO4^2-}$ forment un couple acide-base.",
                r"Un pH de $7{,}2$ est dans la plage recommandée.",
                r"Passer de pH $7{,}8$ à pH $7{,}2$ divise $[\ce{H3O+}]$ par $4$.",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""- L'eau est amphotère : couples $\ce{H3O+}/\ce{H2O}$ et $\ce{H2O}/\ce{HO-}$.
- Ils diffèrent d'un seul $\ce{H+}$.
- Faux : ils diffèrent de **deux** ions $\ce{H+}$.
- $7{,}0 \leqslant 7{,}2 \leqslant 7{,}4$.
- Faux : le pH baisse, la concentration est **multipliée** par environ $4$.

::: resultat
Vraies : l'eau amphotère, le couple $\ce{HSO4-}/\ce{SO4^2-}$, et le pH dans la plage.
:::""",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Du pH à la concentration",
            "partie": "pH d'une solution",
            "enonce": r"Une autre mesure donne $[\ce{H3O+}] = 6{,}3 \times 10^{-8}\ \mathrm{mol\cdot L^{-1}}$. Calculer le pH, avec deux décimales.",
            "nature": "nombre",
            "reponses": ["7.20"],
            "placeholder": "un nombre",
            "tolerance": 0.005,
            "acceptees": ["7,20", "7.2", "7,2"],
            "refusees": ["8,00", "6,80", "-7,20", "7,80"],
            "explication": r"""$\mathrm{pH} = -\log\left(6{,}3 \times 10^{-8}\right) = 8 - \log(6{,}3) \approx 8 - 0{,}80$.

::: resultat
$\mathrm{pH} = 7{,}20$ : l'eau est dans la plage recommandée.
:::

::: attention Erreur fréquente
Prendre seulement l'exposant : $8{,}00$.
:::""",
        },
        {
            "id": "x8",
            "figure_corrige": "x8_corrige",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Hydrogène cédé",
            "partie": "Acides et bases de Brönsted",
            "enonce": r"Dans la molécule $\ce{H-O-Cl}$, l'ion $\ce{H+}$ cédé par l'acide provient de la liaison :",
            "choix": [r"$\mathrm{O{-}H}$", r"$\mathrm{O{-}Cl}$", r"$\mathrm{H{-}Cl}$", r"aucune : la molécule n'a pas d'hydrogène cédable"],
            "bonne": 0,
            "explication": r"""Le seul hydrogène de la molécule est lié à l'oxygène, très électronégatif : la liaison $\mathrm{O{-}H}$ est polarisée et se rompt en libérant $\ce{H+}$, comme dans un groupe carboxyle.

::: resultat
La liaison $\mathrm{O{-}H}$ ; il reste $\ce{ClO-}$, chargé négativement sur l'oxygène.
:::

::: attention Erreur fréquente
Imaginer une liaison $\mathrm{H{-}Cl}$ : la formule $\ce{HClO}$ ne donne pas l'enchaînement des atomes, c'est le schéma $\ce{H-O-Cl}$ qui le donne.
:::""",
        },
    ],
}
