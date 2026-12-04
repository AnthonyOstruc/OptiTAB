# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Synthèse d'espèces chimiques » (physique-chimie Seconde, notion 506).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
L'huile de gaulthérie : salicylate de méthyle C8H8O3 synthétisé à partir d'acide salicylique C7H6O3 et de méthanol CH4O ;
synthétique identique à l'espèce naturelle ; acide sulfurique corrosif ; rôle du réfrigérant ; phase inférieure
(d = 1,18) ; CCM (front 6,5 cm ; taches 1,3 et 3,9 cm ; R_f = 0,60) ; 13,8 g d'acide (2,29e-25 kg par molécule)
→ 0,100 mol au plus ; programme Python. Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Espèces naturelles et espèces synthétiques",
    "Travailler en sécurité",
    "Les étapes d’une synthèse",
    "Identifier le produit et contrôler sa pureté",
    "L’équation d’une synthèse et la quantité de produit",
]
_I, _II, _III, _IV, _V = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : l'huile de gaulthérie",
    "intro": "Une épreuve en 8 questions : origine d'une espèce, sécurité, montage, décantation, chromatographie, quantité de produit et un programme Python.",
    "duree": 25,
    "parties": [_I, _II, _III, _IV, _V],
    "contexte": r"""L'huile essentielle de gaulthérie, extraite des feuilles d'un arbuste, est utilisée dans les baumes contre les douleurs musculaires. Elle contient surtout du salicylate de méthyle $\mathrm{C_8H_8O_3}$.

Au laboratoire, on le synthétise en chauffant à reflux de l'acide salicylique $\mathrm{C_7H_6O_3}$ avec du méthanol $\mathrm{CH_4O}$ en excès, en présence de quelques gouttes d'acide sulfurique concentré ; il se forme aussi de l'eau. Après la transformation, on isole le produit S par décantation, puis on le contrôle par chromatographie sur couche mince (figure) avec quatre dépôts : S, l'huile essentielle N, le salicylate de méthyle pur R et l'acide salicylique pur A. Depuis la ligne de dépôt, le front de l'éluant est à $6{,}5$ cm.

Données : salicylate de méthyle, liquide de densité $1{,}18$, très peu soluble dans l'eau ; la phase aqueuse a une densité proche de $1{,}0$.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Naturel ou synthétique ?",
            "partie": _I,
            "enonce": r"Le salicylate de méthyle obtenu au laboratoire est une espèce :",
            "choix": [
                "synthétique, identique à celle de l'huile de gaulthérie",
                "naturelle, puisqu'elle existe dans la gaulthérie",
                "artificielle, puisqu'elle est fabriquée au laboratoire",
                "synthétique, différente de celle de l'huile de gaulthérie",
            ],
            "bonne": 0,
            "explication": r"""1. **Son origine** : il est fabriqué par une transformation chimique ; c'est une espèce synthétique (figure).
2. **Existe-t-il dans la nature ?** Oui : l'huile de gaulthérie en contient ; l'espèce synthétique n'est donc pas artificielle.
3. **Conclure** : même formule $\mathrm{C_8H_8O_3}$, mêmes propriétés : c'est la même espèce que celle de la plante.

::: resultat
Une espèce synthétique, identique au salicylate de méthyle de l'huile de gaulthérie.
:::

::: attention Erreur fréquente
Appeler « artificielle » toute espèce fabriquée : une espèce n'est artificielle que si elle n'existe pas dans la nature.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "L'acide sulfurique",
            "partie": _II,
            "enonce": r"Le flacon d'acide sulfurique concentré porte le pictogramme « corrosif » : on le manipule avec des gants et des lunettes, même pour quelques gouttes.",
            "reponse": True,
            "explication": r"""1. **Lire le pictogramme** : « corrosif » signale un produit qui ronge la peau, les yeux et les métaux (figure).
2. **En déduire les protections** : gants et lunettes, en plus de la blouse fermée ; une seule goutte suffit à brûler la peau ou l'œil.
3. **Conclure** : l'affirmation est juste ; la petite quantité ne dispense d'aucune protection.

::: resultat
Vrai : un produit corrosif se manipule toujours avec gants et lunettes.
:::

::: attention Erreur fréquente
Croire que quelques gouttes sont sans danger : le danger d'un produit corrosif est immédiat, quelle que soit la quantité manipulée.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Le rôle du réfrigérant",
            "partie": _III,
            "enonce": r"Pendant le chauffage à reflux, quel est le rôle du réfrigérant à eau ?",
            "choix": [
                "condenser les vapeurs, qui retombent dans le ballon",
                "refroidir le mélange pour ralentir la transformation",
                "évacuer les vapeurs hors de la salle",
                "fermer le montage pour qu'aucun gaz ne s'échappe",
            ],
            "bonne": 0,
            "explication": r"""1. **Le chauffage** : le méthanol et les autres espèces se vaporisent en partie ; leurs vapeurs montent dans le réfrigérant.
2. **Le réfrigérant** : au contact du tube refroidi par l'eau, les vapeurs se condensent et retombent dans le ballon (figure).
3. **Conclure** : on chauffe longtemps sans perte de matière ; le haut reste ouvert, le montage n'est jamais fermé.

::: resultat
Le réfrigérant condense les vapeurs, qui retombent dans le ballon.
:::

::: attention Erreur fréquente
Croire que le réfrigérant refroidit le mélange : il ne touche que les vapeurs ; le mélange reste chaud, c'est ce qui accélère la transformation.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "La position des phases",
            "partie": _III,
            "enonce": r"Dans l'ampoule à décanter, le salicylate de méthyle forme la phase supérieure, comme la plupart des liquides organiques.",
            "reponse": False,
            "explication": r"""1. **Relever les densités** : salicylate de méthyle $1{,}18$ ; phase aqueuse environ $1{,}0$.
2. **Comparer** : le liquide le moins dense se place au-dessus ; ici, c'est la phase aqueuse (figure).
3. **Conclure** : le salicylate de méthyle forme la phase **inférieure** ; on le recueille par le robinet.

::: resultat
Faux : plus dense que la phase aqueuse ($1{,}18 > 1{,}0$), le salicylate de méthyle forme la phase inférieure.
:::

::: attention Erreur fréquente
Placer d'office la phase organique au-dessus : seule la comparaison des densités permet de conclure ; on jetterait ici le produit avec la phase aqueuse.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Le rapport frontal du produit",
            "partie": _IV,
            "enonce": r"Sur le chromatogramme, une tache du dépôt S est à $3{,}9$ cm de la ligne de dépôt. Calculer son rapport frontal.",
            "nature": "nombre",
            "reponses": ["0,60"],
            "acceptees": ["0,60", "0,6"],
            "refusees": ["1,67", "1,7", "3,9", "60"],
            "tolerance": 0.005,
            "unite": "",
            "placeholder": "rapport frontal",
            "explication": r"""1. **La relation** : $R_f = \dfrac{d}{D}$, distances mesurées depuis la ligne de dépôt.
2. **Calculer** : $R_f = \dfrac{3{,}9}{6{,}5} = 0{,}60$ (figure).
3. **Interpréter** : la référence R a sa tache à la même hauteur, donc le même $R_f$ sur la même plaque : cette tache est du salicylate de méthyle.

::: resultat
$R_f = 0{,}60$.
:::

::: attention Erreur fréquente
Diviser $D$ par $d$ : on trouverait $1{,}67$ ; un rapport frontal est toujours compris entre $0$ et $1$.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Lire le chromatogramme",
            "partie": _IV,
            "enonce": r"Cocher les affirmations vraies sur le chromatogramme de la figure.",
            "choix": [
                "Le produit S contient du salicylate de méthyle.",
                "Le produit S est pur.",
                "Le produit S contient encore de l'acide salicylique, un réactif.",
                "L'huile N ne contient pas de salicylate de méthyle.",
                "Le salicylate de méthyle de l'huile N et celui du produit S sont la même espèce.",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""1. **Repérer les hauteurs** : R donne une tache à $3{,}9$ cm, A à $1{,}3$ cm ; S en donne deux, à $1{,}3$ et $3{,}9$ cm (figure).
2. **Le produit S** : il contient du salicylate de méthyle (vrai) et de l'acide salicylique (vrai) ; deux taches, il n'est pas pur (faux).
3. **L'huile N** : elle a une tache à $3{,}9$ cm, comme R et S ; elle contient donc du salicylate de méthyle (l'affirmation contraire est fausse), la même espèce que dans S (vrai).

::: resultat
Vraies : S contient du salicylate de méthyle ; S contient encore de l'acide salicylique ; le salicylate de méthyle de N et celui de S sont la même espèce.
:::

::: attention Erreur fréquente
Conclure qu'un produit est pur parce qu'il contient l'espèce attendue : il faut aussi qu'il ne donne qu'une seule tache.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "La quantité maximale de produit",
            "partie": _V,
            "enonce": r"""L'équation de la synthèse est $\mathrm{C_7H_6O_3 + CH_4O \rightarrow C_8H_8O_3 + H_2O}$. On introduit $13{,}8$ g d'acide salicylique et $0{,}50$ mol de méthanol. Quelle quantité maximale de salicylate de méthyle peut-on obtenir, en moles ?

Données : masse d'une molécule d'acide salicylique $2{,}29 \times 10^{-25}$ kg ; $N_A = 6{,}02 \times 10^{23}\ \text{mol}^{-1}$.""",
            "nature": "nombre",
            "reponses": ["0,10"],
            "acceptees": ["0,10", "0,1", "0,100"],
            "refusees": ["0,50", "6,0", "13,8", "0,60", "100"],
            "tolerance": 0.002,
            "unite": "mol",
            "placeholder": "quantité",
            "explication": r"""1. **La quantité d'acide** : $N = \dfrac{1{,}38 \times 10^{-2}}{2{,}29 \times 10^{-25}} = 6{,}03 \times 10^{22}$ molécules ; $n = \dfrac{N}{N_A} = 0{,}100$ mol (figure).
2. **Le réactif limitant** : les nombres stœchiométriques valent $1$ ; on compare $0{,}100$ mol d'acide et $0{,}50$ mol de méthanol : l'acide est limitant.
3. **La quantité maximale** : $n(\mathrm{C_8H_8O_3}) = 0{,}100$ mol, que l'on ne peut pas dépasser.

::: resultat
On peut obtenir au plus $0{,}10$ mol de salicylate de méthyle.
:::

::: attention Erreur fréquente
Garder la masse en grammes avec une masse d'entité en kilogrammes : on trouverait un nombre $1\,000$ fois trop grand ; on convertit $13{,}8$ g en $1{,}38 \times 10^{-2}$ kg.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Faire varier l'acide en Python",
            "partie": _V,
            "enonce": r"""On garde $0{,}50$ mol de méthanol et l'on fait varier la quantité d'acide salicylique, en moles.

```python
n_al = 0.50
for n_ac in [0.10, 0.30, 0.60]:
    x = min(n_ac, n_al)
    reste = round(n_al - x, 2)
    print(n_ac, x, reste)
```

Cocher les affirmations vraies.""",
            "choix": [
                "`x` est la quantité maximale d'ester, car les nombres stœchiométriques valent $1$.",
                "Pour `n_ac = 0.6`, le méthanol est le réactif limitant.",
                "La deuxième ligne affichée est `0.3 0.3 0.2`.",
                "Pour `n_ac = 0.1`, il reste $0{,}4$ mol d'acide salicylique.",
                "Le programme affiche quatre lignes.",
            ],
            "bonnes": [0, 1, 2],
            "explication": r"""1. **Le calcul de `x`** : `min` garde la plus petite des deux quantités ; avec des nombres stœchiométriques égaux à $1$, c'est la quantité maximale d'ester (vrai).
2. **Les affichages** : trois lignes, `0.1 0.1 0.4`, `0.3 0.3 0.2` (vrai) et `0.6 0.5 0.0` ; il n'y en a pas quatre (faux). Pour $0{,}6$ mol d'acide, le méthanol limite : `x` vaut $0{,}5$ (vrai) (figure).
3. **La dernière colonne** : `reste`, égal à `n_al - x`, est le méthanol restant ; pour `n_ac = 0.1`, il reste $0{,}4$ mol de méthanol, pas d'acide (faux).

::: resultat
Vraies : `x` est la quantité maximale d'ester ; pour `n_ac = 0.6`, le méthanol est limitant ; la deuxième ligne est `0.3 0.3 0.2`.
:::

::: attention Erreur fréquente
Prendre la dernière colonne pour l'acide restant : `reste` porte sur le méthanol, le réactif en excès dans les deux premiers cas.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
