# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Sources, formes et conversions d'énergie » (PC 4e, notion 542).

Consigne du 2026-12-02 : un vrai exercice (une situation, questions enchaînées), 25 min.
Une ferme produit de l'électricité avec le biogaz de ses déchets (méthanisation) : moteur + alternateur.
Pour 650 kJ d'énergie chimique reçue, le moteur fournit 270 kJ d'énergie de mouvement (perte 380 kJ) ;
l'alternateur fournit 240 kJ d'énergie électrique (perte 30 kJ) ; au total 650 - 240 = 410 kJ perdus.
Puissance électrique 250 kW pendant 20 h par jour : 5 000 kWh ; vendus 0,18 € le kWh : 900 €.
Cinq parties du cours, dans l'ordre (P0, P1, P2, P2, P3, P3, P4, P4). Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Les formes d’énergie",
    "Les sources d’énergie",
    "Les conversions d’énergie",
    "L’énergie se conserve",
    r"Calculer une énergie : $E = P \times t$",
]
_FORMES, _SOURCES, _CONV, _CONS, _CALC = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : l’électricité du biogaz de la ferme",
    "intro": "Une épreuve en 8 questions : forme et source d’énergie, chaîne énergétique, énergie perdue, conservation, énergie produite en kWh et sa valeur.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Dans une ferme, le fumier et les restes de récolte fermentent dans une grande cuve fermée : ils produisent du **biogaz**. Ce biogaz est brûlé dans un moteur, qui fait tourner un alternateur ; l’électricité produite est envoyée sur le réseau électrique.

Pour $650$ kJ d’énergie reçue du biogaz, le moteur fournit $270$ kJ d’énergie de mouvement à l’alternateur, et l’alternateur fournit $240$ kJ d’énergie électrique au réseau.
L’alternateur fournit une puissance électrique de $250$ kW, $20$ heures par jour. L’électricité est vendue $0{,}18$ € le kWh.""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "L’énergie du biogaz",
            "partie": _FORMES,
            "enonce": r"Sous quelle forme l’énergie est-elle stockée dans le biogaz ?",
            "choix": [
                r"Énergie chimique.",
                r"Énergie électrique.",
                r"Énergie de position.",
                r"Énergie lumineuse.",
            ],
            "bonne": 0,
            "explication": r"""1. **Ce qu’est le biogaz** : un gaz combustible, qui libère son énergie en brûlant, comme un carburant (figure).
2. **La forme d’énergie** : l’énergie stockée dans les carburants, les aliments et les piles est de l’énergie chimique.
3. **La conclusion** : le biogaz stocke de l’énergie chimique ; le moteur la libère en le brûlant.

::: resultat
Énergie chimique.
:::

::: attention Erreur fréquente
Répondre « énergie thermique » : le biogaz chauffe en brûlant, mais avant de brûler, son énergie est stockée sous forme chimique.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Une source renouvelable ?",
            "partie": _SOURCES,
            "enonce": r"Le biogaz, produit avec le fumier et les restes de récolte de la ferme, est une source d’énergie renouvelable.",
            "reponse": True,
            "explication": r"""1. **La définition** : une source est renouvelable si elle se reconstitue rapidement, à l’échelle d’une vie humaine (figure).
2. **Le biogaz** : le fumier et les restes de récolte sont produits de nouveau chaque année par la ferme.
3. **La conclusion** : la source se reconstitue en quelques mois ; l’affirmation est vraie.

::: resultat
Vrai : le biogaz vient de déchets qui se reconstituent chaque année.
:::

::: attention Erreur fréquente
Confondre biogaz et gaz naturel : le gaz naturel est fossile (non renouvelable), le biogaz est produit en continu par la ferme.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "La chaîne énergétique",
            "partie": _CONV,
            "enonce": r"Remettre dans l’ordre la chaîne énergétique de l’installation, du réservoir au réseau.",
            "etapes": [
                r"Le biogaz : le réservoir d’énergie chimique.",
                r"Le moteur : il convertit l’énergie chimique en énergie de mouvement.",
                r"L’alternateur : il convertit l’énergie de mouvement en énergie électrique.",
                r"Le réseau électrique : il reçoit l’énergie électrique.",
            ],
            "explication": r"""1. **Le réservoir** : l’énergie vient du biogaz, qui la stocke sous forme chimique (figure).
2. **Les convertisseurs** : le moteur convertit l’énergie chimique en énergie de mouvement ; l’alternateur convertit cette énergie de mouvement en énergie électrique.
3. **La fin de la chaîne** : l’énergie électrique est transférée au réseau.

::: resultat
Biogaz, moteur, alternateur, réseau électrique.
:::

::: attention Erreur fréquente
Placer l’alternateur avant le moteur : l’alternateur ne produit de l’électricité que s’il est mis en mouvement, ici par le moteur.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Le moteur chauffe",
            "partie": _CONV,
            "enonce": r"Le moteur devient très chaud en fonctionnant. Dans la chaîne énergétique, cette énergie thermique est :",
            "choix": [
                r"de l’énergie perdue.",
                r"de l’énergie utile.",
                r"le réservoir d’énergie.",
                r"de l’énergie qui disparaît.",
            ],
            "bonne": 0,
            "explication": r"""1. **Le but de l’installation** : produire de l’énergie électrique ; c’est l’énergie utile (figure).
2. **La chaleur du moteur** : elle ne sert pas à ce but ; elle part dans l’air autour du moteur.
3. **La conclusion** : c’est de l’énergie perdue, sous forme thermique ; elle ne disparaît pas.

::: resultat
De l’énergie perdue.
:::

::: attention Erreur fréquente
Oublier l’énergie perdue en dessinant la chaîne : chaque convertisseur a une sortie « énergie perdue », le plus souvent thermique.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "L’énergie perdue par le moteur",
            "partie": _CONS,
            "enonce": r"Le moteur reçoit $650$ kJ et fournit $270$ kJ d’énergie de mouvement. Quelle énergie perd-il, en kJ ?",
            "nature": "nombre",
            "reponses": ["380"],
            "placeholder": "énergie en kJ",
            "acceptees": ["380"],
            "refusees": ["920", "270", "650", "410"],
            "explication": r"""1. **La conservation** : énergie reçue $=$ énergie utile $+$ énergie perdue.
2. **Le calcul** : énergie perdue $= 650 - 270 = 380$ kJ.
3. **Le contrôle** : $270 + 380 = 650$ kJ, l’énergie reçue (figure).

::: resultat
$380$ kJ
:::

::: attention Erreur fréquente
Additionner les deux énergies ($650 + 270 = 920$) : l’énergie perdue est une partie de l’énergie reçue, elle ne peut pas la dépasser.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Bilan de l’installation",
            "partie": _CONS,
            "enonce": r"L’alternateur reçoit $270$ kJ et fournit $240$ kJ d’énergie électrique. Cocher toutes les affirmations justes.",
            "choix": [
                r"L’alternateur perd $30$ kJ.",
                r"Pour $650$ kJ reçus du biogaz, l’installation perd $410$ kJ au total.",
                r"L’énergie perdue a disparu.",
                r"Pour chaque convertisseur, énergie reçue $=$ énergie utile $+$ énergie perdue.",
                r"L’alternateur fournit plus d’énergie qu’il n’en reçoit.",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""1. **L’alternateur** : $270 - 240 = 30$ kJ perdus ; il fournit moins d’énergie qu’il n’en reçoit, jamais plus (figure).
2. **Toute l’installation** : $650 - 240 = 410$ kJ perdus, soit $380$ kJ dans le moteur et $30$ kJ dans l’alternateur.
3. **La conservation** : reçue $=$ utile $+$ perdue pour chaque convertisseur ; l’énergie perdue ne disparaît pas, elle chauffe l’air autour des machines.

::: resultat
Vraies : l’alternateur perd $30$ kJ ; l’installation perd $410$ kJ au total ; reçue $=$ utile $+$ perdue.
:::

::: attention Erreur fréquente
Dire que l’énergie perdue « disparaît » : elle n’est pas utile, mais elle existe toujours, sous forme thermique.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "L’énergie d’une journée",
            "partie": _CALC,
            "enonce": r"L’alternateur fournit une puissance de $250$ kW pendant $20$ h par jour. Quelle énergie électrique produit-il chaque jour, en kWh ?",
            "nature": "nombre",
            "reponses": ["5000"],
            "placeholder": "énergie en kWh",
            "acceptees": ["5000", "5 000"],
            "refusees": ["270", "12,5", "300000", "5"],
            "explication": r"""1. **Les unités** : $P$ en kW et $t$ en h donnent $E$ en kWh ; ici, aucune conversion n’est nécessaire.
2. **Le calcul** : $E = P \times t = 250 \times 20 = 5~000$ kWh.
3. **La conclusion** : l’installation produit $5~000$ kWh d’énergie électrique par jour (figure).

::: resultat
$E = 5~000$ kWh
:::

::: attention Erreur fréquente
Diviser la puissance par la durée ($250 \div 20 = 12{,}5$) : l’énergie est le produit $P \times t$.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "La recette d’une journée",
            "partie": _CALC,
            "enonce": r"L’électricité est vendue $0{,}18$ € le kWh. Combien rapporte la production d’une journée ($5~000$ kWh) ?",
            "choix": [
                r"$900$ €",
                r"$45$ €",
                r"$3{,}60$ €",
                r"$27~778$ €",
            ],
            "bonne": 0,
            "explication": r"""1. **La relation** : coût (ou recette) $=$ énergie en kWh $\times$ prix d’un kWh.
2. **Le calcul** : $5~000 \times 0{,}18 = 900$ € (figure).
3. **Le contrôle** : $250 \times 0{,}18 = 45$ € utiliserait la puissance au lieu de l’énergie, et $20 \times 0{,}18 = 3{,}60$ € la durée seule.

::: resultat
$900$ €
:::

::: attention Erreur fréquente
Multiplier la puissance (en kW) par le prix : le prix porte sur l’énergie, en kWh, pas sur la puissance.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
