# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Atomes, molécules et équations de réaction » (PC 4e, notion 537).

Consigne du 2026-12-02 : un vrai exercice (une situation, questions enchaînées), 25 min.
Le chalumeau du plombier : l'acétylène C2H2 brûle dans le dioxygène pur ; équation fournie
2 C2H2 + 5 O2 → 4 CO2 + 2 H2O (4 C, 4 H, 10 O de chaque côté) ; 10 C2H2 consomment 25 O2 ;
5,2 g d'acétylène + 16,0 g de dioxygène → 17,6 g de dioxyde de carbone + 3,6 g d'eau
(masses molaires C2H2 26, O2 32, CO2 44, H2O 18 : 0,2 mol + 0,5 mol → 0,4 mol + 0,2 mol).
Quatre parties du cours, dans l'ordre (P0, P1, P1, P2, P2, P2, P2, P3). Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Les atomes",
    "Les molécules et leur formule",
    "Les atomes se conservent",
    "Pourquoi la masse se conserve",
]
_ATOMES, _FORMULES, _CONSERV, _MASSE = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le chalumeau du plombier",
    "intro": "Une épreuve en 8 questions : symboles, formules et modèles, équation de réaction, conservation des atomes et de la masse.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Pour souder des tuyaux en cuivre, un plombier utilise un chalumeau (figure). Il y brûle de l’acétylène, de formule $\mathrm{C_2H_2}$, dans du dioxygène pur, $\mathrm{O_2}$ : la flamme dépasse $3\,000$ °C. Les produits sont le dioxyde de carbone et l’eau.

L’équation de la réaction est : $\mathrm{2\,C_2H_2 + 5\,O_2 \rightarrow 4\,CO_2 + 2\,H_2O}$.""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Les sortes d’atomes",
            "partie": _ATOMES,
            "enonce": r"Quelles sortes d’atomes l’acétylène ($\mathrm{C_2H_2}$) et le dioxygène ($\mathrm{O_2}$) contiennent-ils à eux deux ?",
            "choix": [
                r"Des atomes de carbone, d’hydrogène et d’oxygène.",
                r"Des atomes de carbone et d’hydrogène seulement.",
                r"Des atomes de calcium, d’hydrogène et d’oxygène.",
                r"Des atomes de carbone, d’hélium et d’oxygène.",
            ],
            "bonne": 0,
            "explication": r"""1. **Lire les symboles** : C est le symbole du carbone, H celui de l’hydrogène, O celui de l’oxygène (figure).
2. **Les deux formules** : $\mathrm{C_2H_2}$ contient des atomes C et H ; $\mathrm{O_2}$ contient des atomes O : trois sortes en tout.
3. **Les pièges** : le calcium s’écrit Ca et l’hélium He, avec une minuscule : ils n’apparaissent dans aucune des deux formules.

::: resultat
Carbone, hydrogène et oxygène.
:::

::: attention Erreur fréquente
Confondre un symbole d’une lettre avec un symbole de deux lettres : C (carbone) n’est pas Ca (calcium), H (hydrogène) n’est pas He (hélium).
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "La molécule d’acétylène",
            "partie": _FORMULES,
            "enonce": r"Affirmation : « Une molécule d’acétylène, $\mathrm{C_2H_2}$, est formée de $4$ atomes. »",
            "reponse": True,
            "explication": r"""1. **Les indices** : l’indice $2$ après C indique $2$ atomes de carbone ; l’indice $2$ après H, $2$ atomes d’hydrogène (figure).
2. **Le total** : $2 + 2 = 4$ atomes.
3. **La conclusion** : l’affirmation est vraie.

::: resultat
Vrai : $2$ atomes de carbone et $2$ atomes d’hydrogène, soit $4$ atomes.
:::

::: attention Erreur fréquente
Ne compter que les sortes d’atomes ($2$ : C et H) au lieu des atomes eux-mêmes.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Le bon modèle",
            "partie": _FORMULES,
            "enonce": r"Voici quatre modèles moléculaires (figure ; carbone en noir, hydrogène en blanc, oxygène en rouge). Lequel représente une molécule d’acétylène, $\mathrm{C_2H_2}$ ?",
            "figure": "x3_enonce",
            "choix": [r"Le modèle 2.", r"Le modèle 1.", r"Le modèle 3.", r"Le modèle 4."],
            "bonne": 0,
            "explication": r"""1. **Ce qu’il faut trouver** : $2$ boules noires (carbone) et $2$ boules blanches (hydrogène), et rien d’autre (figure).
2. **Les modèles** : le modèle 1 a $4$ atomes d’hydrogène ($\mathrm{C_2H_4}$), le modèle 3 contient de l’oxygène, le modèle 4 a $6$ atomes d’hydrogène ($\mathrm{C_2H_6}$).
3. **La conclusion** : seul le modèle 2 compte $2$ C et $2$ H.

::: resultat
Le modèle 2.
:::

::: attention Erreur fréquente
Ne regarder que les atomes de carbone : les modèles 1, 2 et 4 en ont tous deux ; ce sont les atomes d’hydrogène qui les distinguent.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "L’oxygène à gauche",
            "partie": _CONSERV,
            "enonce": r"Dans l’équation $\mathrm{2\,C_2H_2 + 5\,O_2 \rightarrow 4\,CO_2 + 2\,H_2O}$, combien d’atomes d’oxygène y a-t-il à gauche de la flèche ?",
            "nature": "nombre",
            "reponses": ["10"],
            "acceptees": ["10"],
            "refusees": ["5", "2", "7"],
            "unite": "",
            "placeholder": "nombre d’atomes",
            "explication": r"""1. **Repérer l’oxygène à gauche** : seul $\mathrm{5\,O_2}$ en contient ; l’acétylène n’en a pas (figure).
2. **Coefficient $\times$ indice** : $5$ molécules de $2$ atomes : $5 \times 2 = 10$.
3. **Le résultat** : $10$ atomes d’oxygène à gauche.

::: resultat
$10$ atomes d’oxygène.
:::

::: attention Erreur fréquente
Ne lire que le coefficient ($5$) ou que l’indice ($2$) : il faut les multiplier.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Une équation ajustée ?",
            "partie": _CONSERV,
            "enonce": r"L’équation $\mathrm{2\,C_2H_2 + 5\,O_2 \rightarrow 4\,CO_2 + 2\,H_2O}$ est-elle ajustée ?",
            "choix": [
                r"Oui : il y a $4$ atomes C, $4$ atomes H et $10$ atomes O de chaque côté.",
                r"Non : il y a $7$ molécules à gauche et $6$ à droite.",
                r"Non : il y a $10$ atomes O à gauche et $8$ à droite.",
                r"Non : il y a $2$ atomes H à gauche et $4$ à droite.",
            ],
            "bonne": 0,
            "explication": r"""1. **À gauche** : C : $2 \times 2 = 4$ ; H : $2 \times 2 = 4$ ; O : $5 \times 2 = 10$ (figure).
2. **À droite** : C : $4$ ; H : $2 \times 2 = 4$ ; O : $4 \times 2 + 2 \times 1 = 10$.
3. **La conclusion** : même nombre de chaque sorte d’atome des deux côtés : l’équation est ajustée.

::: resultat
Oui : $4$ C, $4$ H et $10$ O de chaque côté.
:::

::: attention Erreur fréquente
Oublier l’oxygène de l’eau à droite ($8$ au lieu de $10$) : chaque molécule $\mathrm{H_2O}$ contient un atome O, même sans indice.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Ce que dit l’équation",
            "partie": _CONSERV,
            "enonce": r"À propos de l’équation $\mathrm{2\,C_2H_2 + 5\,O_2 \rightarrow 4\,CO_2 + 2\,H_2O}$, cocher les affirmations vraies.",
            "choix": [
                r"$7$ molécules de réactifs donnent $6$ molécules de produits.",
                r"Le nombre de molécules se conserve, comme le nombre d’atomes.",
                r"On pourrait aussi écrire $\mathrm{C_2H_2 + O_2 \rightarrow CO_2 + H_2O}$, puisque ce sont les mêmes espèces.",
                r"Les atomes de carbone de l’acétylène se retrouvent dans les molécules de dioxyde de carbone.",
                r"Les atomes d’hydrogène de l’acétylène se retrouvent dans les molécules d’eau.",
            ],
            "bonnes": [0, 3, 4],
            "explication": r"""1. **Les molécules** : $2 + 5 = 7$ avant, $4 + 2 = 6$ après : leur nombre ne se conserve pas (vrai, puis faux pour « se conserve ») (figure).
2. **Les atomes se redistribuent** : le carbone ne se retrouve que dans $\mathrm{CO_2}$, l’hydrogène que dans $\mathrm{H_2O}$ (vrai, vrai).
3. **Sans les coefficients** : $\mathrm{C_2H_2 + O_2 \rightarrow CO_2 + H_2O}$ n’est pas ajustée ($2$ C à gauche, $1$ à droite) : elle est fausse.

::: resultat
Vraies : $7$ molécules en donnent $6$ ; le carbone passe dans $\mathrm{CO_2}$ ; l’hydrogène passe dans $\mathrm{H_2O}$.
:::

::: attention Erreur fréquente
Croire que les molécules se conservent : seuls les atomes se conservent, en nature et en nombre.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Le dioxygène nécessaire",
            "partie": _CONSERV,
            "enonce": r"D’après l’équation, combien de molécules de dioxygène faut-il pour brûler $10$ molécules d’acétylène ?",
            "nature": "nombre",
            "reponses": ["25"],
            "acceptees": ["25"],
            "refusees": ["5", "50", "10"],
            "unite": "",
            "placeholder": "nombre de molécules",
            "explication": r"""1. **Lire les coefficients** : $2$ molécules d’acétylène réagissent avec $5$ molécules de dioxygène (figure).
2. **La proportion** : $10$ molécules d’acétylène, c’est $5$ fois $2$ ; il faut donc $5$ fois $5$ molécules de dioxygène.
3. **Le calcul** : $5 \times 5 = 25$.

::: resultat
Il faut $25$ molécules de dioxygène.
:::

::: attention Erreur fréquente
Répondre $5$ (le coefficient seul) : il correspond à $2$ molécules d’acétylène, pas à $10$.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "La masse de dioxyde de carbone",
            "partie": _MASSE,
            "enonce": r"$5{,}2$ g d’acétylène brûlent avec $16{,}0$ g de dioxygène ; il se forme $3{,}6$ g d’eau. Quelle masse de dioxyde de carbone se forme ? Donner la réponse en grammes.",
            "nature": "nombre",
            "reponses": ["17,6"],
            "acceptees": ["17,6", "17.6", "17,60"],
            "refusees": ["21,2", "24,8", "12,4"],
            "unite": "g",
            "placeholder": "masse en g",
            "explication": r"""1. **La conservation** : les atomes se conservent, donc la masse des réactifs est égale à la masse des produits (figure).
2. **Les réactifs** : $5{,}2 + 16{,}0 = 21{,}2$ g ; les produits pèsent donc aussi $21{,}2$ g.
3. **Le dioxyde de carbone** : $21{,}2 - 3{,}6 = 17{,}6$ g.

::: resultat
Il se forme $17{,}6$ g de dioxyde de carbone.
:::

::: attention Erreur fréquente
S’arrêter à $21{,}2$ g : c’est la masse de tous les produits ; il faut enlever celle de l’eau.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
