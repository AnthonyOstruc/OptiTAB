# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Vers des entités plus stables » (physique-chimie Seconde, notion 502).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
Le fluor du dentifrice : gaz noble le plus proche du fluor (néon) ; ion fluorure F− (anion) ; fluorine CaF2 ;
schéma de Lewis du difluor F2 (1 doublet liant, 6 non liants, octet, 14 électrons de valence) ; énergie de la
liaison F–F, 1,6 eV = 2,56e-19 J ; réactivité du difluor (liaison faible) ; NaF et F2 ; programme Python des ions
à 10 électrons. Vérifications : verif_quiz.py.
"""
PARTIES = [
    "La stabilité des gaz nobles",
    "Les ions monoatomiques",
    "Les molécules",
    "L’énergie de liaison",
    "Liaisons et doublets avec Python",
]
_I, _II, _III, _IV, _V = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le fluor du dentifrice",
    "intro": "Une épreuve en 8 questions : gaz nobles, ions, solides ioniques, schéma de Lewis, énergie de liaison et un programme Python.",
    "duree": 25,
    "parties": [_I, _II, _III, _IV, _V],
    "contexte": r"""Pour renforcer l'émail des dents, beaucoup de dentifrices contiennent du fluorure de sodium, un solide ionique formé d'ions sodium $\text{Na}^{+}$ et d'ions fluorure. Dans la nature, le fluor se trouve surtout dans un minéral, la fluorine, formé d'ions calcium $\text{Ca}^{2+}$ et d'ions fluorure. À l'état de corps simple, il forme le difluor $\text{F}_2$, un gaz jaune pâle extrêmement réactif (figure).

Données : fluor $Z = 9$ ; néon $Z = 10$ ; sodium $Z = 11$ ; énergie de la liaison $\text{F–F}$ : $1{,}6$ eV ; $1$ eV $= 1{,}60 \times 10^{-19}$ J.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Le gaz noble le plus proche",
            "partie": _I,
            "enonce": r"Quel est le gaz noble le plus proche du fluor dans le tableau périodique ?",
            "choix": [
                "le néon ($Z = 10$)",
                "l'hélium ($Z = 2$)",
                "l'argon ($Z = 18$)",
                "le chlore ($Z = 17$)",
            ],
            "bonne": 0,
            "explication": r"""1. **Les gaz nobles** : ce sont les éléments de la colonne $18$, l'hélium ($Z = 2$), le néon ($Z = 10$) et l'argon ($Z = 18$).
2. **Les écarts** : le fluor a $Z = 9$ ; il est à $1$ case du néon, à $7$ de l'hélium et à $9$ de l'argon (figure).
3. **Conclure** : le néon est le plus proche ; le fluor cherche à obtenir sa configuration, $1s^2\,2s^2\,2p^6$.

::: resultat
Le gaz noble le plus proche du fluor est le néon.
:::

::: attention Erreur fréquente
Choisir le chlore parce qu'il est juste sous le fluor : il est dans la même colonne, la $17$, mais ce n'est pas un gaz noble.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Cation ou anion",
            "partie": _II,
            "enonce": r"En gagnant un électron, l'atome de fluor devient un cation.",
            "reponse": False,
            "explication": r"""1. **Gagner un électron** : l'atome de fluor ($9$ protons, $9$ électrons) passe à $10$ électrons, comme le néon.
2. **La charge** : $9$ charges $+e$ et $10$ charges $-e$, soit $(9 - 10) \times e = -e$ (figure).
3. **Le nom** : un ion chargé négativement est un **anion** : c'est l'ion fluorure $\text{F}^{-}$.

::: resultat
Faux : en gagnant un électron, le fluor devient l'anion $\text{F}^{-}$.
:::

::: attention Erreur fréquente
Associer « gagner » à « positif » : un électron porte une charge négative ; en gagner rend l'ion négatif.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Formule d'un solide ionique",
            "partie": _II,
            "enonce": r"Quelle est la formule de la fluorine, formée d'ions calcium $\text{Ca}^{2+}$ et d'ions fluorure ?",
            "choix": [
                r"$\text{CaF}_2$",
                r"$\text{Ca}_2\text{F}$",
                r"$\text{CaF}$",
                r"$\text{F}_2\text{Ca}$",
            ],
            "bonne": 0,
            "explication": r"""1. **Les ions** : $\text{Ca}^{2+}$ porte $+2e$ ; l'ion fluorure $\text{F}^{-}$ porte $-e$.
2. **L'électroneutralité** : il faut deux ions $\text{F}^{-}$ pour compenser un ion $\text{Ca}^{2+}$ : $+2 - 1 - 1 = 0$ (figure).
3. **Écrire la formule** : le cation en premier, le nombre d'ions fluorure en indice : $\text{CaF}_2$.

::: resultat
La fluorine a pour formule $\text{CaF}_2$.
:::

::: attention Erreur fréquente
Recopier les charges à l'envers ($\text{Ca}_2\text{F}$) ou écrire l'anion en premier ($\text{F}_2\text{Ca}$) : on cherche les nombres d'ions qui annulent la charge, et le cation s'écrit d'abord.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "associer",
            "niveau": "Entraînement",
            "theme": "Schéma de Lewis du difluor",
            "partie": _III,
            "enonce": r"On établit le schéma de Lewis de la molécule de difluor $\text{F}_2$. Associer chaque grandeur à sa valeur.",
            "gauche": [
                "le nombre de doublets liants",
                "le nombre de doublets non liants",
                "le nombre d'électrons autour de chaque atome de fluor",
                "le nombre d'électrons de valence des deux atomes",
            ],
            "droite": ["$1$", "$6$", "$8$", "$14$"],
            "explication": r"""1. **Les électrons de valence** : le fluor, $1s^2\,2s^2\,2p^5$, en a $7$ ; il lui en manque $1$ pour l'octet : il forme $1$ liaison. Pour deux atomes : $7 + 7 = 14$ électrons.
2. **Le schéma** : une liaison simple $\text{F–F}$ ($1$ doublet liant) ; chaque fluor garde $7 - 1 = 6$ électrons, soit $3$ doublets non liants : $6$ en tout (figure).
3. **Vérifier** : autour de chaque fluor, $3$ doublets non liants et $1$ liant, soit $8$ électrons ; au total, $(1 + 6) \times 2 = 14$ électrons.

::: resultat
$1$ doublet liant ; $6$ doublets non liants ; $8$ électrons autour de chaque fluor ; $14$ électrons de valence.
:::

::: attention Erreur fréquente
Oublier le doublet liant en comptant l'octet : il appartient aux deux atomes à la fois et compte pour chacun.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Énergie de liaison en joules",
            "partie": _IV,
            "enonce": r"Convertir en joules l'énergie de la liaison $\text{F–F}$. Écrire le résultat sous la forme $E = \ldots \times 10^{-19}$ J et saisir le nombre qui précède $\times 10^{-19}$.",
            "nature": "nombre",
            "reponses": ["2,56"],
            "acceptees": ["2,56", "2,6"],
            "refusees": ["1,6", "1", "3,2", "0,256", "25,6"],
            "tolerance": 0.04,
            "unite": "× 10⁻¹⁹ J",
            "placeholder": "nombre",
            "explication": r"""1. **La conversion** : $1$ eV $= 1{,}60 \times 10^{-19}$ J ; pour passer des eV aux joules, on multiplie (figure).
2. **Le calcul** : $E = 1{,}6 \times 1{,}60 \times 10^{-19} = 2{,}56 \times 10^{-19}$ J.
3. **Contrôler l'ordre de grandeur** : une énergie de liaison de quelques eV vaut quelques $10^{-19}$ J : c'est cohérent.

::: resultat
$E \approx 2{,}56 \times 10^{-19}$ J.
:::

::: attention Erreur fréquente
Diviser par $1{,}60 \times 10^{-19}$ au lieu de multiplier : on trouverait un nombre immense, sans rapport avec l'énergie d'une seule liaison.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Une liaison fragile",
            "partie": _IV,
            "enonce": r"Le difluor réagit avec presque toutes les espèces chimiques. Quelle explication l'énergie de sa liaison apporte-t-elle ?",
            "choix": [
                r"Sa liaison $\text{F–F}$ est peu solide ($1{,}6$ eV, contre $4{,}5$ eV pour $\text{H–H}$) : il faut peu d'énergie pour séparer ses atomes.",
                r"Sa liaison $\text{F–F}$ est une liaison triple, donc très difficile à rompre.",
                r"Rompre la liaison $\text{F–F}$ libère beaucoup d'énergie, ce qui déclenche les réactions.",
                r"Le fluor est un gaz noble : sa couche externe est déjà pleine.",
            ],
            "bonne": 0,
            "explication": r"""1. **Comparer** : $1{,}6$ eV pour $\text{F–F}$, contre $4{,}5$ eV pour $\text{H–H}$ et $3{,}6$ eV pour $\text{C–C}$ : la liaison $\text{F–F}$ est la plus faible (figure).
2. **Interpréter** : plus l'énergie de liaison est petite, plus la liaison est facile à rompre ; les molécules $\text{F}_2$ se cassent donc très facilement et leurs atomes réagissent.
3. **Écarter les autres** : la liaison est simple (le fluor ne forme qu'une liaison) ; rompre une liaison **demande** de l'énergie ; le fluor est dans la colonne $17$, pas $18$.

::: resultat
La liaison $\text{F–F}$, de $1{,}6$ eV seulement, se rompt facilement : le difluor est très réactif.
:::

::: attention Erreur fréquente
Croire que rompre une liaison libère de l'énergie : il faut toujours en **fournir** ; c'est la formation des nouvelles liaisons qui en libère.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Ions et molécule",
            "partie": _II,
            "enonce": r"On compare le fluorure de sodium du dentifrice et le difluor. Cocher les affirmations vraies.",
            "choix": [
                r"Le fluorure de sodium a pour formule $\text{NaF}$ : un ion $\text{Na}^{+}$ pour un ion $\text{F}^{-}$.",
                r"Dans la molécule $\text{F}_2$, chaque atome de fluor a gagné un électron.",
                r"Les ions $\text{Na}^{+}$ et $\text{F}^{-}$ ont la même configuration électronique, $1s^2\,2s^2\,2p^6$.",
                r"L'ion sodium possède $11$ électrons.",
                r"Dans $\text{F}_2$, les deux atomes mettent en commun deux électrons, un chacun.",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""1. **Le solide ionique** : $\text{Na}^{+}$ ($+e$) et $\text{F}^{-}$ ($-e$) se compensent un pour un : $\text{NaF}$ (vrai) (figure).
2. **Les ions** : le sodium ($Z = 11$) perd $1$ électron et garde $10$ électrons (l'affirmation « $11$ électrons » est fausse) ; le fluor ($Z = 9$) en gagne $1$ et en a $10$ : tous deux ont la configuration du néon, $1s^2\,2s^2\,2p^6$ (vrai).
3. **La molécule** : dans $\text{F}_2$, aucun atome ne gagne d'électron (faux) ; chacun apporte un électron au doublet liant, mis en commun (vrai).

::: resultat
Vraies : la formule $\text{NaF}$ ; la même configuration $1s^2\,2s^2\,2p^6$ pour $\text{Na}^{+}$ et $\text{F}^{-}$ ; la mise en commun de deux électrons, un par atome, dans $\text{F}_2$.
:::

::: attention Erreur fréquente
Confondre ion et molécule : dans un ion, l'atome a perdu ou gagné des électrons ; dans une molécule, les atomes restent neutres et **partagent** des électrons.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Des ions à 10 électrons",
            "partie": _V,
            "enonce": r"""On écrit le programme suivant pour des atomes proches du néon.

```python
ions = {"Na": 11, "F": 9,
        "Mg": 12, "O": 8}
for nom in ions:
    Z = ions[nom]
    charge = Z - 10
    print(nom, charge, Z - charge)
```

Cocher les affirmations vraies.""",
            "choix": [
                "Le programme affiche quatre lignes, et le dernier nombre de chaque ligne vaut `10`.",
                "Pour le fluor, il affiche `F -1 10` : l'ion fluorure porte la charge $-e$.",
                "Une charge négative affichée correspond à un cation.",
                "Le dernier nombre de chaque ligne est le nombre de protons de l'ion.",
                "Pour le chlore ($Z = 17$), ce programme donnerait une charge fausse.",
            ],
            "bonnes": [0, 1, 4],
            "explication": r"""1. **Suivre la boucle** : quatre atomes, donc quatre lignes : `Na 1 10`, `F -1 10`, `Mg 2 10` et `O -2 10` (figure).
2. **Lire les nombres** : `charge = Z - 10` est la charge de l'ion, en $e$ ; `Z - charge` vaut toujours $10$ : c'est le nombre d'**électrons** de l'ion, pas de protons (faux) ; une charge négative correspond à un **anion** (faux).
3. **La limite** : le programme vise toujours le néon ; pour le chlore, il afficherait `7`, alors que le gaz noble le plus proche est l'argon ($Z = 18$) et que l'ion est $\text{Cl}^{-}$ (vrai).

::: resultat
Vraies : quatre lignes terminées par `10` ; la ligne `F -1 10` ; une charge fausse pour le chlore.
:::

::: attention Erreur fréquente
Lire `Z - charge` comme un nombre de protons : le noyau ne change pas ($Z$ protons) ; c'est le nombre d'électrons qui devient $10$.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
