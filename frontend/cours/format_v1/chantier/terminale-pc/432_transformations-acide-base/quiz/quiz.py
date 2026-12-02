# -*- coding: utf-8 -*-
"""Quiz du chapitre « Transformations acide-base » (physique-chimie Terminale, notion 432).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py (conservation des éléments et des charges, pH).
Parties = sections du cours (cours_433.txt) ; autres données que le cours et les exercices.
"""

_CHAPITRE = {
    "notion": 432,
    "titre": "Transformations acide-base",
    "parties": [
        "Acides et bases de Brönsted",
        "Réaction acide-base",
        "Couples à connaître et espèces amphotères",
        "Schémas de Lewis",
        "pH d'une solution",
        "Relation entre pH et concentration",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : Brönsted, réaction acide-base
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Définition d'une base",
        "partie": "Acides et bases de Brönsted",
        "enonce": r"Selon Brönsted, une base est une espèce chimique capable de :",
        "choix": [r"capter un ion $\ce{H+}$", r"céder un ion $\ce{H+}$", r"céder un électron", r"capter un électron"],
        "bonne": 0,
        "explication": r"""Un acide **cède** un ion hydrogène $\ce{H+}$ ; une base le **capte**.

::: resultat
Une base capte un ion $\ce{H+}$ (par exemple $\ce{NH3 + H+ -> NH4+}$).
:::

::: attention Erreur fréquente
Confondre avec l'oxydoréduction, où ce sont des **électrons** qui sont échangés.
:::""",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Couple acide-base",
        "partie": "Acides et bases de Brönsted",
        "enonce": r"$\ce{HSO4-}$ et $\ce{SO4^2-}$ forment un couple acide-base.",
        "reponse": True,
        "explication": r"""Ils ne diffèrent que d'**un** ion $\ce{H+}$ : $\ce{HSO4- = SO4^2- + H+}$ (un $\mathrm{H}$ de plus, une charge de plus).

::: resultat
Vrai : couple $\ce{HSO4-}/\ce{SO4^2-}$. En revanche, $\ce{H2SO4}$ et $\ce{SO4^2-}$, qui diffèrent de deux $\ce{H+}$, ne forment pas un couple.
:::""",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Base conjuguée",
        "partie": "Acides et bases de Brönsted",
        "enonce": r"Quelle est la charge (un entier, avec son signe) de la base conjuguée de l'ion $\ce{HPO4^2-}$ ?",
        "nature": "nombre",
        "reponses": ["-3"],
        "placeholder": "un entier",
        "acceptees": ["-3"],
        "refusees": ["-1", "3", "-2", "2"],
        "explication": r"""L'acide **perd** un ion $\ce{H+}$ : sa charge diminue d'une unité.

$$\ce{HPO4^2- = PO4^3- + H+}$$

::: resultat
La base conjuguée est $\ce{PO4^3-}$ : charge $-3$.
:::

::: attention Erreur fréquente
Répondre $-1$ : c'est la charge de l'**acide** conjugué $\ce{H2PO4-}$ (on a ajouté $\ce{H+}$ au lieu de l'enlever).
:::""",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Équations acide-base",
        "partie": "Réaction acide-base",
        "enonce": r"Associer chaque couple de réactifs aux produits de la réaction acide-base.",
        "gauche": [r"$\ce{CH3COOH + HO-}$", r"$\ce{NH3 + H3O+}$", r"$\ce{HCOOH + NH3}$", r"$\ce{CO3^2- + H3O+}$"],
        "droite": [r"$\ce{CH3COO- + H2O}$", r"$\ce{NH4+ + H2O}$", r"$\ce{HCOO- + NH4+}$", r"$\ce{HCO3- + H2O}$"],
        "explication": r"""Dans chaque cas, l'acide cède un ion $\ce{H+}$ à la base :

- $\ce{CH3COOH}$ cède $\ce{H+}$ à $\ce{HO-}$, qui devient $\ce{H2O}$ ;
- $\ce{H3O+}$ cède $\ce{H+}$ à $\ce{NH3}$, qui devient $\ce{NH4+}$ ;
- $\ce{HCOOH}$ cède $\ce{H+}$ à $\ce{NH3}$ ;
- $\ce{H3O+}$ cède $\ce{H+}$ à $\ce{CO3^2-}$, qui devient $\ce{HCO3-}$.

::: resultat
$\ce{CH3COO- + H2O}$ ; $\ce{NH4+ + H2O}$ ; $\ce{HCOO- + NH4+}$ ; $\ce{HCO3- + H2O}$.
:::

::: attention Erreur fréquente
Vérifier les charges : de chaque côté de la flèche, la somme des charges est la même.
:::""",
    },
    {
        "id": "a5",
        "figure_corrige": "a5_corrige",
        "type": "ordre",
        "niveau": "Approfondissement",
        "theme": "Établir une équation",
        "partie": "Réaction acide-base",
        "enonce": r"Remettre dans l'ordre l'écriture de l'équation de la réaction entre l'acide méthanoïque $\ce{HCOOH}$ et la méthylamine $\ce{CH3NH2}$.",
        "etapes": [
            r"$\ce{HCOOH}$ cède un ion $\ce{H+}$ (acide) et $\ce{CH3NH2}$ le capte (base)",
            r"Demi-équation de l'acide : $\ce{HCOOH = HCOO- + H+}$",
            r"On lui ajoute celle de la base, $\ce{CH3NH2 + H+ = CH3NH3+}$, et les ions $\ce{H+}$ s'éliminent",
            r"Bilan : $\ce{HCOOH + CH3NH2}$ $\ce{-> HCOO- + CH3NH3+}$",
        ],
        "explication": r"""Méthode : repérer l'acide et la base, écrire les demi-équations dans le bon sens, les additionner, vérifier les conservations (charges : $0 + 0 = -1 + 1$).

::: resultat
$\ce{HCOOH + CH3NH2 -> HCOO- + CH3NH3+}$.
:::

::: attention Erreur fréquente
Laisser des ions $\ce{H+}$ dans l'équation finale : ils doivent s'éliminer.
:::""",
    },

    # ================================================================ quiz 2 : couples, amphotères, Lewis
    {
        "id": "b1",
        "figure_corrige": "b1_corrige",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Espèce amphotère",
        "partie": "Couples à connaître et espèces amphotères",
        "enonce": r"Laquelle de ces espèces est amphotère ?",
        "choix": [r"$\ce{HCO3-}$", r"$\ce{CO3^2-}$", r"$\ce{NH4+}$", r"$\ce{Cl-}$"],
        "bonne": 0,
        "explication": r"""$\ce{HCO3-}$ est la base du couple $\ce{CO2,H2O}/\ce{HCO3-}$ et l'acide du couple $\ce{HCO3-}/\ce{CO3^2-}$.

::: resultat
$\ce{HCO3-}$ est amphotère.
:::

::: attention Erreur fréquente
Choisir $\ce{CO3^2-}$ : il ne peut que **capter** un ion $\ce{H+}$, ce n'est qu'une base.
:::""",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Charge de l'ion carboxylate",
        "partie": "Schémas de Lewis",
        "enonce": r"Dans l'ion éthanoate $\ce{CH3COO-}$, la charge négative est portée par un atome de carbone.",
        "reponse": False,
        "explication": r"""Pour l'oxygène qui a perdu l'hydrogène : $1$ liaison et $3$ doublets non liants, donc $z = 6 - 6 - 1 = -1$.

::: resultat
Faux : la charge négative est portée par un atome d'**oxygène**.
:::""",
        "figure_corrige": "b5_corrige",
    },
    {
        "id": "b3",
        "figure_corrige": "b3_corrige",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Compter les doublets",
        "partie": "Schémas de Lewis",
        "enonce": r"Combien de doublets (liants et non liants) le schéma de Lewis de la méthylamine $\ce{CH3NH2}$ comporte-t-il ?",
        "nature": "nombre",
        "reponses": ["7"],
        "placeholder": "un entier",
        "acceptees": ["7", "14/2"],
        "refusees": ["6", "14", "8", "5"],
        "explication": r"""Électrons de valence : $\mathrm{C}$ : $4$ ; $5$ atomes $\mathrm{H}$ : $5 \times 1$ ; $\mathrm{N}$ : $5$. Total $14$ électrons, soit $7$ doublets : $6$ liaisons ($3$ $\mathrm{C{-}H}$, $1$ $\mathrm{C{-}N}$, $2$ $\mathrm{N{-}H}$) et $1$ doublet non liant sur l'azote.

::: resultat
$7$ doublets, dont le doublet non liant de l'azote qui permet de capter $\ce{H+}$.
:::

::: attention Erreur fréquente
Répondre $14$ : c'est le nombre d'**électrons** ; on divise par $2$.
:::""",
    },
    {
        "id": "b4",
        "figure_corrige": "b1_corrige",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Rôle des espèces",
        "partie": "Couples à connaître et espèces amphotères",
        "enonce": r"Associer chaque espèce à son comportement acide-base.",
        "gauche": [r"$\ce{H2O}$", r"$\ce{CO3^2-}$", r"$\ce{CH3COOH}$", r"$\ce{CH3NH2}$"],
        "droite": [r"amphotère", r"base seulement (couple $\ce{HCO3-}/\ce{CO3^2-}$)", r"acide (groupe carboxyle)", r"base (doublet non liant de l'azote)"],
        "explication": r"""- $\ce{H2O}$ : base de $\ce{H3O+}/\ce{H2O}$, acide de $\ce{H2O}/\ce{HO-}$.
- $\ce{CO3^2-}$ ne peut que capter $\ce{H+}$.
- L'hydrogène de la liaison $\mathrm{O{-}H}$ du groupe carboxyle est cédé.
- L'azote de l'amine capte $\ce{H+}$ avec son doublet non liant.

::: resultat
Amphotère ; base seulement ; acide ; base.
:::

::: attention Erreur fréquente
Croire que tous les hydrogènes d'une molécule sont « acides » : seul celui du groupe carboxyle est cédé.
:::""",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Lire un schéma de Lewis",
        "partie": "Schémas de Lewis",
        "enonce": r"Cocher les affirmations **vraies**.",
        "choix": [
            r"L'hydrogène cédé par un acide carboxylique est celui de la liaison $\mathrm{O{-}H}$.",
            r"Dans l'ion ammonium $\ce{R-NH3+}$, l'azote porte encore un doublet non liant.",
            r"La liaison $\mathrm{O{-}H}$ est très polarisée, car l'oxygène est beaucoup plus électronégatif que l'hydrogène.",
            r"Les hydrogènes liés aux carbones de $\ce{CH3COOH}$ sont aussi cédés en solution.",
            r"Dans l'ion carboxylate, l'oxygène qui a $1$ liaison et $3$ doublets non liants porte la charge $-1$.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""- C'est l'hydrogène de la liaison $\mathrm{O{-}H}$, très polarisée.
- Faux : l'azote a utilisé son doublet pour la liaison avec $\ce{H+}$ ($4$ liaisons, charge $+1$).
- Électronégativité : $\mathrm{O}$ attire le doublet de la liaison.
- Faux : les liaisons $\mathrm{C{-}H}$ sont peu polarisées.
- $z = 6 - 6 - 1 = -1$.

::: resultat
Vraies : l'hydrogène de $\mathrm{O{-}H}$, la polarisation de cette liaison, et la charge de l'oxygène.
:::""",
        "figure_corrige": "b5_corrige",
    },

    # ================================================================ quiz 3 : pH
    {
        "id": "c1",
        "figure_corrige": "c1_corrige",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Calculer un pH",
        "partie": "pH d'une solution",
        "enonce": r"Une solution a une concentration en ion oxonium $[\ce{H3O+}] = 1{,}0 \times 10^{-3}\ \mathrm{mol\cdot L^{-1}}$. Son pH est :",
        "choix": [r"$3{,}00$", r"$-3{,}00$", r"$11{,}00$", r"$0{,}001$"],
        "bonne": 0,
        "explication": r"""$\mathrm{pH} = -\log\left(\dfrac{[\ce{H3O+}]}{c^\circ}\right) = -\log\left(1{,}0 \times 10^{-3}\right)$.

::: resultat
$\mathrm{pH} = 3{,}00$ (deux décimales, car la concentration a deux chiffres significatifs).
:::

::: attention Erreur fréquente
Oublier le signe moins ($-3$) : un pH de solution aqueuse diluée est positif.
:::""",
    },
    {
        "id": "c2",
        "figure_corrige": "c2_corrige",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Variation de pH",
        "partie": "pH d'une solution",
        "enonce": r"Si la concentration $[\ce{H3O+}]$ est multipliée par $100$, le pH diminue de $2$.",
        "reponse": True,
        "explication": r"""$-\log(100\,x) = -\log(x) - 2$ : chaque facteur $10$ fait baisser le pH d'une unité.

::: resultat
Vrai.
:::""",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "pH avec deux décimales",
        "partie": "pH d'une solution",
        "enonce": r"Calculer le pH (avec deux décimales) d'une solution où $[\ce{H3O+}] = 2{,}0 \times 10^{-3}\ \mathrm{mol\cdot L^{-1}}$.",
        "nature": "nombre",
        "reponses": ["2.70"],
        "placeholder": "un nombre",
        "tolerance": 0.005,
        "acceptees": ["2,70", "2.70", "2,7"],
        "refusees": ["3,00", "2,30", "-2,70", "11,30"],
        "explication": r"""$\mathrm{pH} = -\log\left(2{,}0 \times 10^{-3}\right) = 3 - \log 2 \approx 3 - 0{,}30$.

::: resultat
$\mathrm{pH} = 2{,}70$ : la solution est acide.
:::

::: attention Erreur fréquente
Ne garder que l'exposant ($3{,}00$) : le facteur $2{,}0$ compte aussi.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "figure_corrige": "c4_corrige",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Diluer d'un facteur 10",
        "partie": "Relation entre pH et concentration",
        "enonce": r"Remettre dans l'ordre le protocole de dilution d'un facteur $10$.",
        "etapes": [
            r"Prélever $10{,}0\ \mathrm{mL}$ de solution mère à la pipette jaugée",
            r"Les verser dans une fiole jaugée de $100{,}0\ \mathrm{mL}$",
            r"Compléter à l'eau distillée jusqu'au trait de jauge",
            r"Boucher et agiter pour homogénéiser",
        ],
        "explication": r"""La quantité d'acide se conserve : $c_0 \times 10{,}0 = c_1 \times 100{,}0$, donc $c_1 = \dfrac{c_0}{10}$.

::: resultat
Prélever, verser, compléter jusqu'au trait de jauge, homogénéiser.
:::

::: attention Erreur fréquente
Compléter au-delà du trait de jauge, ou mesurer le volume de solution mère avec une éprouvette (trop peu précise).
:::""",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Mesurer et exploiter des pH",
        "partie": "Relation entre pH et concentration",
        "enonce": r"Cocher les affirmations **vraies**.",
        "choix": [
            r"Diluer $10$ fois une solution d'acide chlorhydrique fait augmenter son pH d'environ $1$.",
            r"On mesure les pH de la solution la plus concentrée à la plus diluée.",
            r"On étalonne le pH-mètre avec deux solutions étalons avant les mesures.",
            r"Diluer une solution acide fait tendre son pH vers $7$, sans le dépasser.",
            r"Le papier pH donne le pH au centième près.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""- $\ce{HCl}$ réagit totalement avec l'eau : $[\ce{H3O+}] = c$, divisée par $10$, donc pH $+\,1$.
- Faux : on va de la plus **diluée** à la plus concentrée, pour ne pas fausser la mesure suivante.
- L'étalonnage corrige le vieillissement de la sonde.
- Pour une solution très diluée, les ions $\ce{H3O+}$ de l'eau ne sont plus négligeables.
- Faux : le papier pH donne un ordre de grandeur (à environ $1$ unité près).

::: resultat
Vraies : $+\,1$ par dilution d'un facteur $10$, l'étalonnage, et le pH qui tend vers $7$.
:::""",
    },
]

# Quiz 4 « Épreuve de synthèse » (consigne du 2026-12-02) : fichier exercice.py, dans le même dossier
import importlib.util as _ilu
from pathlib import Path as _Path
_spec = _ilu.spec_from_file_location("exercice432", _Path(__file__).with_name("exercice.py"))
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Acides, bases et réactions",
        "intro": "Acide et base de Brönsted, couples, demi-équations et équation d'une réaction acide-base.",
        "duree": 7,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Amphotères et schémas de Lewis",
        "intro": "Couples à connaître, espèces amphotères, groupes carboxyle et amino.",
        "duree": 7,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Le pH",
        "intro": "Du pH à la concentration, dilutions et mesures au pH-mètre.",
        "duree": 7,
        "parties": _P[4:6],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
