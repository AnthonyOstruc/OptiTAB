# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Atomes, molécules et transformations chimiques » (PC 3e, notion 518).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
Le ruban de magnésium : 3,6 g de magnésium Mg brûlent dans un flacon de dioxygène en consommant 2,4 g de dioxygène ;
il se forme 6,0 g d'oxyde de magnésium MgO, poudre blanche (2 Mg + O2 → 2 MgO ; proportions réelles :
2 × 24,3 g de Mg pour 32 g de O2). Les six parties du cours. Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Les atomes",
    "Les molécules",
    "La transformation chimique",
    "L’équation de réaction",
    "La conservation de la masse",
    "Les combustions",
]
_AT, _MOL, _TR, _EQ, _MASSE, _COMB = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le ruban de magnésium",
    "intro": "Une épreuve en 8 questions : symbole, formule, réactifs et produit, équation, conservation de la masse et combustion.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""En classe, le professeur enflamme un ruban de magnésium, un métal gris, et le plonge dans un flacon rempli de dioxygène $\ce{O2}$. Le métal brûle avec une flamme blanche éblouissante en dégageant beaucoup de chaleur ; à la fin, il ne reste qu’une poudre blanche, l’oxyde de magnésium $\ce{MgO}$. Tout le ruban a brûlé.

Les données sont dans le tableau (figure). L’équation, encore à ajuster, s’écrit $\ce{Mg + O2 -> MgO}$.""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Le symbole Mg",
            "partie": _AT,
            "enonce": r"Dans le tableau, que représente l’écriture « Mg » ?",
            "choix": [
                r"Le symbole de l’atome de magnésium.",
                r"Une masse en milligrammes.",
                r"Une molécule formée d’un atome M et d’un atome g.",
                r"Le symbole de la molécule d’oxyde de magnésium.",
            ],
            "bonne": 0,
            "explication": r"""1. **Un symbole d’atome** commence par une majuscule, parfois suivie d’une minuscule : « Mg » est un seul symbole (figure).
2. **Il désigne** l’atome, ou l’élément, magnésium.
3. **Les pièges** : « mg », tout en minuscules, est le milligramme, une unité ; l’oxyde de magnésium s’écrit $\ce{MgO}$.

::: resultat
« Mg » est le symbole de l’atome de magnésium.
:::

::: attention Erreur fréquente
Lire chaque lettre comme un atome : une minuscule n’est jamais un symbole seul, elle complète la majuscule qui la précède.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "La molécule de dioxygène",
            "partie": _MOL,
            "enonce": r"Que signifie le $2$ dans la formule $\ce{O2}$ du dioxygène ?",
            "choix": [
                r"Une molécule de dioxygène est formée de $2$ atomes d’oxygène liés.",
                r"Il y a $2$ molécules de dioxygène dans le flacon.",
                r"Le dioxygène contient $2$ sortes d’atomes.",
                r"Une molécule de dioxygène contient $2$ atomes de magnésium.",
            ],
            "bonne": 0,
            "explication": r"""1. **L’indice** s’écrit en bas à droite du symbole : il donne le nombre de cet atome dans **une** molécule (figure).
2. **Lire** $\ce{O2}$ : une seule sorte d’atome, l’oxygène, présent $2$ fois.
3. **Ne pas confondre** avec un coefficient : $\ce{2 O2}$, avec le $2$ devant, désignerait deux molécules.

::: resultat
Une molécule de dioxygène $\ce{O2}$ est formée de $2$ atomes d’oxygène.
:::

::: attention Erreur fréquente
Confondre indice et coefficient : l’indice compte les atomes dans une molécule, le coefficient compte les molécules.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Réactifs et produit",
            "partie": _TR,
            "enonce": r"Quels sont les réactifs et le produit de cette transformation chimique ?",
            "choix": [
                r"Réactifs : le magnésium et le dioxygène ; produit : l’oxyde de magnésium.",
                r"Réactif : le magnésium ; produits : le dioxygène et l’oxyde de magnésium.",
                r"Réactif : l’oxyde de magnésium ; produits : le magnésium et le dioxygène.",
                r"Réactifs : le magnésium et la flamme ; produit : la chaleur.",
            ],
            "bonne": 0,
            "explication": r"""1. **Les réactifs** disparaissent : le ruban de magnésium et le dioxygène du flacon (figure).
2. **Le produit** apparaît : la poudre blanche d’oxyde de magnésium, une nouvelle espèce.
3. **La flamme et la chaleur** ne sont pas des espèces chimiques : ce sont des signes que la transformation libère de l’énergie.

::: resultat
Réactifs : magnésium et dioxygène ; produit : oxyde de magnésium.
:::

::: attention Erreur fréquente
Oublier le dioxygène parmi les réactifs parce qu’on ne le voit pas : un gaz incolore peut être consommé.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Ajuster l’équation",
            "partie": _EQ,
            "enonce": r"Quelle équation est correctement ajustée ?",
            "choix": [
                r"$\ce{2 Mg + O2 -> 2 MgO}$",
                r"$\ce{Mg + O2 -> MgO2}$",
                r"$\ce{Mg + O -> MgO}$",
                r"$\ce{Mg + O2 -> MgO}$",
            ],
            "bonne": 0,
            "explication": r"""1. **Compter** dans $\ce{Mg + O2 -> MgO}$ : $2$ atomes O à gauche, $1$ à droite ; l’équation n’est pas ajustée.
2. **Ajuster avec les coefficients** : $2$ devant $\ce{MgO}$ donne $2$ O à droite, mais $2$ Mg ; on met $2$ devant $\ce{Mg}$ (figure).
3. **Écarter les autres** : $\ce{MgO2}$ change la formule du produit, $\ce{O}$ seul n’est pas la formule du dioxygène.

::: resultat
$\ce{2 Mg + O2 -> 2 MgO}$ : $2$ Mg et $2$ O de chaque côté.
:::

::: attention Erreur fréquente
Modifier un indice ($\ce{MgO2}$) pour équilibrer les O : on ne change jamais une formule, seulement les coefficients.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La masse de poudre blanche",
            "partie": _MASSE,
            "enonce": r"Quelle masse d’oxyde de magnésium s’est formée, en grammes ?",
            "nature": "nombre",
            "reponses": ["6,0"],
            "acceptees": ["6,0", "6", "6.0"],
            "refusees": ["3,6", "2,4", "1,2", "8,64"],
            "placeholder": "masse en g",
            "explication": r"""1. **La loi de conservation** : la masse des réactifs consommés est égale à la masse des produits formés (figure).
2. **Les réactifs consommés** : $3{,}6$ g de magnésium et $2{,}4$ g de dioxygène.
3. **Calculer** : $m_{\ce{MgO}} = 3{,}6 + 2{,}4 = 6{,}0$ g.

::: resultat
Il s’est formé $6{,}0$ g d’oxyde de magnésium.
:::

::: attention Erreur fréquente
Oublier la masse du dioxygène, gaz invisible : ses atomes d’oxygène se retrouvent dans la poudre.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "vf",
            "niveau": "Approfondissement",
            "theme": "La poudre pèse plus que le ruban",
            "partie": _MASSE,
            "enonce": r"Un élève remarque que la poudre ($6{,}0$ g) est plus lourde que le ruban ($3{,}6$ g). Affirmation : « La masse ne s’est donc pas conservée. »",
            "reponse": False,
            "explication": r"""1. **Faire le bilan complet** : les réactifs ne sont pas seulement le ruban, il faut compter le dioxygène consommé (figure).
2. **Comparer les bonnes masses** : réactifs, $3{,}6 + 2{,}4 = 6{,}0$ g ; produit, $6{,}0$ g ; elles sont égales.
3. **Conclure** : les $2{,}4$ g gagnés sont les atomes d’oxygène venus du flacon ; la masse s’est conservée. L’affirmation est fausse.

::: resultat
Faux : $3{,}6 + 2{,}4 = 6{,}0$ g ; la masse totale se conserve.
:::

::: attention Erreur fréquente
Comparer seulement le solide de départ et le solide d’arrivée : un gaz consommé ou produit compte aussi dans la masse.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Du dioxyde de carbone ?",
            "partie": _COMB,
            "enonce": r"Après la combustion, on verse de l’eau de chaux dans le flacon et on agite. Que peut-on prévoir ?",
            "choix": [
                r"Elle reste limpide : les réactifs ne contiennent pas de carbone, il ne peut pas se former de dioxyde de carbone.",
                r"Elle se trouble : toute combustion produit du dioxyde de carbone.",
                r"Elle se trouble, car le magnésium contient du carbone.",
                r"Elle bleuit, car il s’est formé de l’eau.",
            ],
            "bonne": 0,
            "explication": r"""1. **Faire l’inventaire des atomes** : les réactifs, $\ce{Mg}$ et $\ce{O2}$, ne contiennent que des atomes de magnésium et d’oxygène (figure).
2. **Les atomes se conservent** : les produits ne peuvent contenir que ces atomes ; pas de carbone, donc pas de $\ce{CO2}$, et pas d’hydrogène, donc pas d’eau.
3. **Conclure** : l’eau de chaux reste limpide ; seules les combustions de combustibles carbonés produisent du dioxyde de carbone.

::: resultat
L’eau de chaux reste limpide : aucun dioxyde de carbone ne se forme.
:::

::: attention Erreur fréquente
Croire que toute combustion donne du dioxyde de carbone : il faut des atomes de carbone dans le combustible.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Le feu de magnésium",
            "partie": _COMB,
            "enonce": r"Cocher les affirmations justes.",
            "choix": [
                r"Le magnésium est le combustible, le dioxygène le comburant.",
                r"Recouvrir du magnésium en feu de sable sec prive la combustion de dioxygène.",
                r"Le magnésium brûle sans flamme, comme les braises d’un barbecue.",
                r"La flamme éblouissante et la chaleur montrent que la combustion libère de l’énergie.",
                r"Le magnésium ne peut pas brûler dans l’air, qui contient moins de dioxygène qu’un flacon de dioxygène pur.",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""1. **Le triangle du feu** : combustible (le magnésium), comburant (le dioxygène) et chaleur pour démarrer (vrai) ; le sable sec étouffe le feu en supprimant le comburant (vrai) (figure).
2. **L’énergie** : flamme blanche éblouissante et chaleur montrent l’énergie libérée (vrai) ; la flamme est bien visible, ce n’est pas une braise (faux).
3. **Dans l’air** : il y a environ $21\ \%$ de dioxygène, assez pour que le magnésium brûle, moins vivement (faux).

::: resultat
Vraies : magnésium combustible et dioxygène comburant ; le sable sec prive le feu de dioxygène ; la combustion libère de l’énergie.
:::

::: attention Erreur fréquente
Penser que l’eau éteint tous les feux : sur du magnésium en feu, elle est dangereuse ; on étouffe le feu avec du sable sec.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
