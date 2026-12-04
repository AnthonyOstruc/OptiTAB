# -*- coding: utf-8 -*-
"""Quiz 4 « Épreuve de synthèse » du chapitre « Structure des molécules organiques » (notion 442) : le plexiglas.

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Méthacrylate de méthyle (MMA) CH2=C(CH3)-COO-CH3, C5H8O2, M = 100,0 g/mol ; PMMA, polymère d'addition, motif
-CH2-C(CH3)(COO-CH3)- ; chaîne de 1,2 x 10^5 g/mol -> n = 1 200 ; isomères parmi quatre esters et acides.
Vérifications : verif_quiz.py (molécules relues sur le code des dessins, programme Python exécuté).
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le plexiglas, du monomère au polymère",
    "intro": "Une épreuve type bac en 8 questions : familles, formule brute, motif, degré de polymérisation, isomères et programme Python.",
    "duree": 25,
    "parties": [
        "Représenter une molécule organique",
        "Les familles fonctionnelles",
        "Isomérie de constitution",
        "Les polymères",
    ],
    "contexte": r"""Le plexiglas, ou PMMA, est un verre organique transparent et léger (aquariums, feux arrière des voitures). On l'obtient par polymérisation du méthacrylate de méthyle (MMA), représenté ci-dessous.

Données : $M(\ce{C}) = 12{,}0\ \mathrm{g\cdot mol^{-1}}$ ; $M(\ce{H}) = 1{,}0\ \mathrm{g\cdot mol^{-1}}$ ; $M(\ce{O}) = 16{,}0\ \mathrm{g\cdot mol^{-1}}$.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Groupes du monomère",
            "partie": "Les familles fonctionnelles",
            "enonce": r"Que contient la molécule de MMA ?",
            "choix": [
                r"une liaison $\ce{C=C}$ et un groupe ester",
                r"une liaison $\ce{C=C}$ et un groupe carboxyle",
                r"un groupe ester seulement",
                r"un groupe cétone et un groupe hydroxyle",
            ],
            "bonne": 0,
            "explication": r"""À gauche, deux traits parallèles entre deux carbones : une liaison $\ce{C=C}$. À droite, un carbone lié à un $\ce{O}$ par une double liaison **et** à un $\ce{O}$ relié à un autre carbone : un groupe ester.

::: resultat
Une liaison $\ce{C=C}$ et un groupe ester.
:::

::: attention Erreur fréquente
Voir un groupe carboxyle : il faudrait un $\ce{OH}$ sur le carbone du $\ce{C=O}$ ; ici l'oxygène porte un méthyle.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "saisie",
            "niveau": "Découverte",
            "theme": "Masse molaire du monomère",
            "partie": "Représenter une molécule organique",
            "enonce": r"Calculer la masse molaire moléculaire du MMA, en $\mathrm{g\cdot mol^{-1}}$.",
            "nature": "nombre",
            "reponses": ["100"],
            "placeholder": "un nombre",
            "tolerance": 0.5,
            "acceptees": ["100,0", "5*12+8+2*16"],
            "refusees": ["86", "102", "68", "114"],
            "explication": r"""Formule brute : $5$ carbones ; $2 + 3 + 3 = 8$ hydrogènes ($\ce{CH2}$ de la double liaison, deux méthyles) ; $2$ oxygènes : $\ce{C5H8O2}$.

$$M = 5 \times 12{,}0 + 8 \times 1{,}0 + 2 \times 16{,}0$$

::: resultat
$M = 100{,}0\ \mathrm{g\cdot mol^{-1}}$.
:::

::: attention Erreur fréquente
Oublier le méthyle lié à l'oxygène ($\ce{C4H6O2}$, $86\ \mathrm{g\cdot mol^{-1}}$) : l'extrémité de ce trait est un carbone.
:::""",
        },
        {
            "id": "x3",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Type de polymère",
            "partie": "Les polymères",
            "enonce": r"Le PMMA est un polymère d'addition.",
            "reponse": True,
            "explication": r"""Le monomère possède une liaison $\ce{C=C}$, qui s'ouvre pour enchaîner les molécules ; aucune petite molécule n'est éliminée.

::: resultat
Vrai.
:::""",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Motif du PMMA",
            "partie": "Les polymères",
            "enonce": r"Quel est le motif du PMMA ?",
            "choix": [
                r"$\ce{-CH2-C(CH3)(COO-CH3)\bond{-}}$",
                r"$\ce{-CH2-CH(COO-CH3)\bond{-}}$",
                r"$\ce{-CH2-CH(CH3)\bond{-}}$",
                r"$\ce{-O-CH2-CO\bond{-}}$",
            ],
            "bonne": 0,
            "explication": r"""Pour un polymère d'addition, le motif contient exactement les atomes du monomère : la double liaison $\ce{C=C}$ s'ouvre et ses deux carbones se lient aux motifs voisins.

::: resultat
$\ce{-CH2-C(CH3)(COO-CH3)\bond{-}}$, de formule $\ce{C5H8O2}$.
:::

::: attention Erreur fréquente
Perdre un groupe en ouvrant la double liaison : le carbone central garde son méthyle **et** son groupe ester.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Degré de polymérisation",
            "partie": "Les polymères",
            "enonce": r"Une chaîne de PMMA a pour masse molaire $1{,}2 \times 10^{5}\ \mathrm{g\cdot mol^{-1}}$. Calculer son degré de polymérisation $n$.",
            "nature": "nombre",
            "reponses": ["1200"],
            "placeholder": "un nombre entier",
            "tolerance": 5,
            "acceptees": ["1200,0", "120000/100"],
            "refusees": ["1395", "120", "12", "1176"],
            "explication": r"""Polymère d'addition : $M_{\text{motif}} = M(\text{MMA}) = 100{,}0\ \mathrm{g\cdot mol^{-1}}$.

$$n = \dfrac{1{,}2 \times 10^{5}}{100{,}0}$$

::: resultat
$n = 1\,200$.
:::

::: attention Erreur fréquente
Diviser par une masse molaire fausse du motif (par exemple $86$, ce qui donne $1\,395$) : reprendre la formule brute $\ce{C5H8O2}$.
:::""",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Isomères du MMA",
            "partie": "Isomérie de constitution",
            "enonce": r"Cocher les affirmations **vraies** sur les molécules A, B, C et D représentées.",
            "figure": "x6_enonce",
            "choix": [
                r"A est un isomère de constitution du MMA.",
                r"B est un isomère de constitution du MMA.",
                r"C est un isomère de constitution du MMA.",
                r"D est un isomère de constitution du MMA.",
                r"A et C appartiennent à la même famille.",
            ],
            "bonnes": [0, 2],
            "explication": r"""On compare les formules brutes à celle du MMA, $\ce{C5H8O2}$.
- A : $\ce{C5H8O2}$, ester avec une liaison $\ce{C=C}$ : isomère.
- B : $\ce{C5H10O2}$ (pas de $\ce{C=C}$) : pas isomère.
- C : $\ce{C5H8O2}$, acide carboxylique : isomère de fonction.
- D : $\ce{C6H10O2}$ (un carbone de plus) : pas isomère.
- Faux : A est un ester, C un acide carboxylique.

::: resultat
Vraies : A et C sont des isomères du MMA.
:::

::: attention Erreur fréquente
Se fier à la ressemblance des dessins : D ressemble beaucoup au MMA mais compte un carbone de plus.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Programme Python",
            "partie": "Les polymères",
            "enonce": r"""Qu'affiche le programme suivant ?

```python
M = {"C": 12.0, "H": 1.0, "O": 16.0}
motif = {"C": 5, "H": 8, "O": 2}
M_motif = sum(motif[e] * M[e] for e in motif)
def n(M_chaine):
    return round(M_chaine / M_motif)
print(n(5.0e4), n(1.2e5))
```""",
            "choix": [r"`500 1200`", r"`581 1395`", r"`490 1176`", r"`735 1765`"],
            "bonne": 0,
            "explication": r"""`M_motif` vaut $5 \times 12{,}0 + 8 \times 1{,}0 + 2 \times 16{,}0 = 100{,}0$. La fonction `n` divise la masse molaire de la chaîne par celle du motif et arrondit à l'entier.

::: resultat
Le programme affiche `500 1200`.
:::

::: attention Erreur fréquente
Recalculer `M_motif` avec une autre formule brute : $86$ pour $\ce{C4H6O2}$ donne `581 1395`, $102$ pour $\ce{C5H10O2}$ donne `490 1176`.
:::""",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Bilan sur le PMMA",
            "partie": "Les polymères",
            "enonce": r"Cocher les affirmations **vraies**.",
            "choix": [
                r"Le PMMA est un polymère synthétique.",
                r"Le motif du PMMA contient une liaison $\ce{C=C}$.",
                r"Une chaîne de $1\,200$ motifs a pour masse molaire $1{,}2 \times 10^{5}\ \mathrm{g\cdot mol^{-1}}$.",
                r"À chaque motif ajouté, une molécule d'eau est éliminée.",
                r"Le motif et le monomère ont la même formule brute, $\ce{C5H8O2}$.",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""- Il est fabriqué par l'industrie chimique.
- Faux : la liaison $\ce{C=C}$ s'est ouverte ; il reste la liaison $\ce{C=O}$ du groupe ester.
- $1\,200 \times 100{,}0 = 1{,}2 \times 10^{5}\ \mathrm{g\cdot mol^{-1}}$.
- Faux : c'est une addition, rien n'est éliminé.
- C'est le propre d'un polymère d'addition.

::: resultat
Vraies : polymère synthétique, masse de la chaîne, même formule brute pour le motif et le monomère.
:::

::: attention Erreur fréquente
Confondre la liaison $\ce{C=O}$ du groupe ester, qui reste, avec la liaison $\ce{C=C}$, qui s'ouvre.
:::""",
        },
    ],
}
