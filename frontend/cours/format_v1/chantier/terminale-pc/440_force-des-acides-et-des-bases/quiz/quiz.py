# -*- coding: utf-8 -*-
"""Quiz du chapitre « Force des acides et des bases » (physique-chimie Terminale, notion 440).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (dilution, échelle de pKa, distribution, prédominance). Vérifications : verif_quiz.py.
Parties = sections du cours (cours_441.txt) ; autres couples que le cours et les exercices.
"""

_CHAPITRE = {
    "notion": 440,
    "titre": "Force des acides et des bases",
    "parties": [
        "Le produit ionique de l'eau",
        "Acides forts et bases fortes",
        "La constante d'acidité",
        "Prédominance, indicateurs colorés et solutions tampons",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : Ke, acides et bases forts
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Produit ionique de l'eau",
        "partie": "Le produit ionique de l'eau",
        "enonce": r"À $25\ ^\circ\mathrm{C}$, le produit ionique de l'eau $K_\mathrm{e} = [\ce{H3O+}]\,[\ce{HO-}]$ vaut :",
        "choix": [r"$1{,}0 \times 10^{-14}$", r"$1{,}0 \times 10^{-7}$", r"$14$", r"$7{,}0$"],
        "bonne": 0,
        "explication": r"""$K_\mathrm{e} = 1{,}0 \times 10^{-14}$, soit $\mathrm{p}K_\mathrm{e} = 14$. Dans l'eau pure, $[\ce{H3O+}] = [\ce{HO-}] = \sqrt{K_\mathrm{e}} = 1{,}0 \times 10^{-7}\ \mathrm{mol\cdot L^{-1}}$.

::: resultat
$K_\mathrm{e} = 1{,}0 \times 10^{-14}$ à $25\ ^\circ\mathrm{C}$.
:::

::: attention Erreur fréquente
Confondre $K_\mathrm{e}$ avec la concentration $10^{-7}$ des ions dans l'eau pure, ou avec $\mathrm{p}K_\mathrm{e} = 14$.
:::""",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Diluer un acide fort",
        "partie": "Acides forts et bases fortes",
        "enonce": r"Diluer dix fois une solution d'acide fort augmente son pH d'une unité.",
        "reponse": True,
        "explication": r"""$\mathrm{pH} = -\log c$ : diviser $c$ par $10$ augmente le pH de $1$. Pour un acide faible, la hausse est plus petite (figure).

::: resultat
Vrai (dans le domaine de validité du modèle).
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Concentration en ions hydroxyde",
        "partie": "Le produit ionique de l'eau",
        "enonce": r"Une solution a un pH de $9{,}5$ à $25\ ^\circ\mathrm{C}$. Calculer $[\ce{HO-}]$, en $\mathrm{mol\cdot L^{-1}}$ (réponse sous la forme 2,5*10^(-5)).",
        "nature": "nombre",
        "reponses": ["0.0000316"],
        "placeholder": "ex. 2,5*10^(-5)",
        "tolerance": 6e-7,
        "acceptees": ["3,2*10^(-5)", "3,16*10^(-5)", "10^(-4,5)"],
        "refusees": ["3,2*10^(-10)", "10^(-9,5)", "4,5", "3,2*10^(-4)"],
        "explication": r"""$[\ce{H3O+}] = 10^{-9{,}5}$, et $[\ce{HO-}] = \dfrac{K_\mathrm{e}}{[\ce{H3O+}]}$ :

$$[\ce{HO-}] = \frac{10^{-14}}{10^{-9{,}5}} = 10^{-4{,}5}$$

::: resultat
$[\ce{HO-}] \approx 3{,}2 \times 10^{-5}\ \mathrm{mol\cdot L^{-1}}$ : la solution est basique ($[\ce{HO-}] \gt [\ce{H3O+}]$).
:::

::: attention Erreur fréquente
Répondre $10^{-9{,}5}$ : c'est $[\ce{H3O+}]$, pas $[\ce{HO-}]$.
:::""",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "pH de solutions fortes",
        "partie": "Acides forts et bases fortes",
        "enonce": r"Associer chaque solution, à $25\ ^\circ\mathrm{C}$, à son pH.",
        "gauche": [r"acide nitrique à $1{,}0 \times 10^{-3}\ \mathrm{mol\cdot L^{-1}}$", r"potasse $(\ce{K+}, \ce{HO-})$ à $1{,}0 \times 10^{-3}\ \mathrm{mol\cdot L^{-1}}$",
                   r"eau pure", r"acide chlorhydrique à $5{,}0 \times 10^{-3}\ \mathrm{mol\cdot L^{-1}}$"],
        "droite": [r"$3{,}0$", r"$11{,}0$", r"$7{,}0$", r"$2{,}3$"],
        "explication": r"""- Acide fort : $\mathrm{pH} = -\log c$, soit $3{,}0$ et $-\log(5{,}0 \times 10^{-3}) \approx 2{,}3$.
- Base forte : $\mathrm{pH} = 14 + \log c = 14 - 3 = 11{,}0$.
- Eau pure : $7{,}0$.

::: resultat
$3{,}0$ ; $11{,}0$ ; $7{,}0$ ; $2{,}3$.
:::

::: attention Erreur fréquente
Calculer le pH de la potasse avec $-\log c$ ($3{,}0$) comme pour un acide.
:::""",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Fort ou faible ?",
        "partie": "Acides forts et bases fortes",
        "enonce": r"Cocher les affirmations **vraies** (à $25\ ^\circ\mathrm{C}$).",
        "choix": [
            r"Une solution d'acide à $1{,}0 \times 10^{-2}\ \mathrm{mol\cdot L^{-1}}$ de pH $2{,}0$ contient un acide fort.",
            r"Une solution de base à $1{,}0 \times 10^{-3}\ \mathrm{mol\cdot L^{-1}}$ de pH $10{,}1$ contient une base forte.",
            r"Un acide fort dilué à $1{,}0 \times 10^{-8}\ \mathrm{mol\cdot L^{-1}}$ donne une solution de pH $8$.",
            r"Dans toute solution aqueuse, $[\ce{H3O+}]\,[\ce{HO-}] = 1{,}0 \times 10^{-14}$.",
            r"La soude est une base forte.",
        ],
        "bonnes": [0, 3, 4],
        "explication": r"""- $-\log(10^{-2}) = 2{,}0$ : l'acide a totalement réagi.
- Faux : une base forte aurait $\mathrm{pH} = 14 - 3 = 11{,}0$ ; $10{,}1 \lt 11{,}0$, elle est faible.
- Faux : un acide ne peut pas rendre l'eau basique ; le pH reste voisin de $7$.
- C'est le produit ionique de l'eau.
- Elle libère directement les ions $\ce{HO-}$.

::: resultat
Vraies : l'acide fort à pH $2{,}0$, le produit ionique, et la soude.
:::""",
    },

    # ================================================================ quiz 2 : constante d'acidité
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "pKa et force",
        "partie": "La constante d'acidité",
        "enonce": r"Plus le $\mathrm{p}K_\mathrm{A}$ d'un couple est petit, plus son acide est :",
        "choix": [r"fort", r"faible", r"concentré", r"dilué"],
        "bonne": 0,
        "explication": r"""$\mathrm{p}K_\mathrm{A}$ petit, $K_\mathrm{A}$ grand : l'acide réagit davantage avec l'eau.

::: resultat
L'acide est plus fort.
:::

::: attention Erreur fréquente
Confondre force et concentration : la force est une propriété du couple, pas de la solution.
:::""",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "KA constante",
        "partie": "La constante d'acidité",
        "enonce": r"La constante d'acidité $K_\mathrm{A}$ d'un couple dépend de la concentration de la solution.",
        "reponse": False,
        "explication": r"""$K_\mathrm{A}$ est une constante d'équilibre : elle ne dépend que de la température. Le taux d'avancement, lui, dépend de la concentration.

::: resultat
Faux.
:::""",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Estimer un pKa",
        "partie": "La constante d'acidité",
        "enonce": r"Une solution d'acide nitreux $\ce{HNO2}$ à $c = 2{,}0 \times 10^{-2}\ \mathrm{mol\cdot L^{-1}}$ a un pH de $2{,}47$. Calculer le $\mathrm{p}K_\mathrm{A}$ du couple $\ce{HNO2}/\ce{NO2-}$ (deux décimales).",
        "nature": "nombre",
        "reponses": ["3.16"],
        "placeholder": "un nombre",
        "tolerance": 0.03,
        "acceptees": ["3,16", "3,15", "3,17"],
        "refusees": ["2,47", "1,7", "6,9", "4,94"],
        "explication": r"""$[\ce{H3O+}] = [\ce{NO2-}] = 10^{-2{,}47} \approx 3{,}39 \times 10^{-3}$ ; $[\ce{HNO2}] = c - [\ce{H3O+}] \approx 1{,}66 \times 10^{-2}\ \mathrm{mol\cdot L^{-1}}$.

$$K_\mathrm{A} = \frac{(3{,}39 \times 10^{-3})^2}{1{,}66 \times 10^{-2}} \approx 6{,}9 \times 10^{-4}$$

::: resultat
$\mathrm{p}K_\mathrm{A} = -\log K_\mathrm{A} \approx 3{,}16$.
:::

::: attention Erreur fréquente
Diviser par $c$ au lieu de $c - [\ce{H3O+}]$ : l'acide a en partie réagi.
:::""",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Classer des acides",
        "partie": "La constante d'acidité",
        "enonce": r"Ranger ces acides du **plus fort** au **plus faible**.",
        "etapes": [
            r"acide nitreux $\ce{HNO2}$ ($\mathrm{p}K_\mathrm{A} = 3{,}2$)",
            r"acide propanoïque $\ce{C2H5COOH}$ ($\mathrm{p}K_\mathrm{A} = 4{,}9$)",
            r"dioxyde de carbone dissous $\ce{CO2,H2O}$ ($\mathrm{p}K_\mathrm{A} = 6{,}4$)",
            r"ion ammonium $\ce{NH4+}$ ($\mathrm{p}K_\mathrm{A} = 9{,}2$)",
        ],
        "explication": r"""Plus le $\mathrm{p}K_\mathrm{A}$ est petit, plus l'acide est fort. Dans l'autre sens, $\ce{NH3}$ est la base la plus forte des quatre couples, $\ce{NO2-}$ la plus faible (figure).

::: resultat
$\ce{HNO2}$, $\ce{C2H5COOH}$, $\ce{CO2,H2O}$, $\ce{NH4+}$.
:::

::: attention Erreur fréquente
Ranger dans l'ordre des $\mathrm{p}K_\mathrm{A}$ décroissants : un grand $\mathrm{p}K_\mathrm{A}$ correspond à un acide faible.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Constante d'une réaction acide-base",
        "partie": "La constante d'acidité",
        "enonce": r"On fait réagir l'acide nitreux ($\mathrm{p}K_{\mathrm{A1}} = 3{,}2$) avec l'ammoniac ($\mathrm{p}K_{\mathrm{A2}} = 9{,}2$) : $\ce{HNO2 + NH3 -> NO2- + NH4+}$. Cocher les affirmations **vraies**.",
        "choix": [
            r"$K = 10^{\,9{,}2 - 3{,}2} = 10^{6}$ : la réaction est quasi totale.",
            r"$\ce{NH3}$ est une base plus forte que $\ce{NO2-}$.",
            r"La réaction inverse a pour constante $10^{6}$.",
            r"Pour $\ce{HNO2}$ à $2{,}0 \times 10^{-2}\ \mathrm{mol\cdot L^{-1}}$ et pH $2{,}47$, $\tau \approx 0{,}17$.",
            r"Le pH d'une solution d'acide faible vaut $-\log c$.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""- $K = \dfrac{K_{\mathrm{A1}}}{K_{\mathrm{A2}}} = 10^{\,\mathrm{p}K_{\mathrm{A2}} - \mathrm{p}K_{\mathrm{A1}}} = 10^{6} \gt 10^{4}$.
- Le $\mathrm{p}K_\mathrm{A}$ de $\ce{NH4+}/\ce{NH3}$ ($9{,}2$) est plus grand.
- Faux : $K' = 10^{-6}$.
- $\tau = \dfrac{10^{-2{,}47}}{2{,}0 \times 10^{-2}} \approx 0{,}17$.
- Faux : c'est vrai pour un acide **fort** ; un acide faible a un pH plus grand.

::: resultat
Vraies : $K = 10^{6}$, la base plus forte, et $\tau \approx 0{,}17$.
:::""",
        "figure_corrige": "b4_corrige",
    },

    # ================================================================ quiz 3 : prédominance, indicateurs, tampons
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Espèce prédominante",
        "partie": "Prédominance, indicateurs colorés et solutions tampons",
        "enonce": r"Pour un couple $\mathrm{AH}/\mathrm{A^-}$, si $\mathrm{pH} \lt \mathrm{p}K_\mathrm{A}$ :",
        "choix": [r"l'acide $\mathrm{AH}$ prédomine", r"la base $\mathrm{A^-}$ prédomine", r"$[\mathrm{AH}] = [\mathrm{A^-}]$", r"l'acide a entièrement disparu"],
        "bonne": 0,
        "explication": r"""$\mathrm{pH} = \mathrm{p}K_\mathrm{A} + \log\dfrac{[\mathrm{A^-}]}{[\mathrm{AH}]}$ : si $\mathrm{pH} \lt \mathrm{p}K_\mathrm{A}$, le logarithme est négatif, donc $[\mathrm{A^-}] \lt [\mathrm{AH}]$.

::: resultat
L'acide prédomine.
:::

::: attention Erreur fréquente
« Prédominer » ne veut pas dire « être seul » : l'autre forme est encore présente.
:::""",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Diagramme de distribution",
        "partie": "Prédominance, indicateurs colorés et solutions tampons",
        "enonce": r"Sur un diagramme de distribution, les courbes de l'acide et de la base se croisent pour $\mathrm{pH} = \mathrm{p}K_\mathrm{A}$.",
        "reponse": True,
        "explication": r"""À $\mathrm{pH} = \mathrm{p}K_\mathrm{A}$, $[\mathrm{AH}] = [\mathrm{A^-}]$ : chaque forme représente $50\ \%$.

::: resultat
Vrai.
:::""",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Pourcentage d'une forme",
        "partie": "Prédominance, indicateurs colorés et solutions tampons",
        "enonce": r"Couple $\ce{HNO2}/\ce{NO2-}$ ($\mathrm{p}K_\mathrm{A} = 3{,}2$). Quel pourcentage de l'acide nitreux reste sous la forme $\ce{HNO2}$ dans une solution de pH $2{,}2$ ?",
        "nature": "nombre",
        "reponses": ["90.9"],
        "placeholder": "un nombre",
        "tolerance": 0.3,
        "acceptees": ["90,9", "91", "100/1,1"],
        "refusees": ["9,1", "50", "99", "10"],
        "explication": r"""$\log\dfrac{[\ce{NO2-}]}{[\ce{HNO2}]} = 2{,}2 - 3{,}2 = -1$, donc $[\ce{NO2-}] = 0{,}1\,[\ce{HNO2}]$ :

$$\%\,\ce{HNO2} = \frac{100}{1 + 0{,}1}$$

::: resultat
Environ $91\ \%$ d'acide nitreux, lu aussi sur le diagramme de distribution.
:::

::: attention Erreur fréquente
Répondre $9\ \%$ : à un pH **inférieur** au $\mathrm{p}K_\mathrm{A}$, c'est l'acide qui prédomine.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Prédominance de l'acide nitreux",
        "partie": "Prédominance, indicateurs colorés et solutions tampons",
        "enonce": r"Couple $\ce{HNO2}/\ce{NO2-}$, $\mathrm{p}K_\mathrm{A} = 3{,}2$ : associer chaque pH à la composition de la solution.",
        "gauche": [r"$\mathrm{pH} = 1{,}5$", r"$\mathrm{pH} = 3{,}2$", r"$\mathrm{pH} = 4{,}2$", r"$\mathrm{pH} = 5{,}0$"],
        "droite": [r"$\ce{HNO2}$ à $98\ \%$", r"autant de $\ce{HNO2}$ que de $\ce{NO2-}$", r"$\ce{NO2-}$ à $91\ \%$", r"$\ce{NO2-}$ à $98\ \%$"],
        "explication": r"""On calcule $\mathrm{pH} - \mathrm{p}K_\mathrm{A}$ : $-1{,}7$ ; $0$ ; $+1$ ; $+1{,}8$. Plus l'écart est grand, plus une forme domine.

::: resultat
$98\ \%$ de $\ce{HNO2}$ ; moitié-moitié ; $91\ \%$ de $\ce{NO2-}$ ; $98\ \%$ de $\ce{NO2-}$.
:::

::: attention Erreur fréquente
Penser qu'au-delà du $\mathrm{p}K_\mathrm{A}$ l'acide a disparu : à une unité au-dessus, il en reste encore $9\ \%$.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Indicateurs et tampons",
        "partie": "Prédominance, indicateurs colorés et solutions tampons",
        "enonce": r"Cocher les affirmations **vraies**.",
        "choix": [
            r"Une solution tampon contient un acide faible et sa base conjuguée en quantités voisines.",
            r"Une solution tampon limite les variations de pH lors d'un ajout modéré d'acide, de base ou d'eau.",
            r"Le pH d'une solution tampon ne varie jamais, quel que soit l'ajout.",
            r"La zone de virage d'un indicateur coloré s'étend environ de $\mathrm{p}K_\mathrm{A} - 1$ à $\mathrm{p}K_\mathrm{A} + 1$.",
            r"Un indicateur coloré prend la teinte de sa forme basique quand $\mathrm{pH} \lt \mathrm{p}K_\mathrm{A} - 1$.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""- Ainsi $\mathrm{pH} \approx \mathrm{p}K_\mathrm{A}$.
- C'est la propriété d'un tampon (le sang, de pH voisin de $7{,}4$, en est un).
- Faux : un ajout important finit par le modifier.
- Entre les deux, les deux teintes se mélangent.
- Faux : en dessous de la zone, la forme **acide** prédomine.

::: resultat
Vraies : la composition d'un tampon, son effet, et la zone de virage.
:::""",
    },
]

# Quiz 4 « Épreuve de synthèse » (consigne du 2026-12-02) : fichier exercice.py, dans le même dossier
import importlib.util as _ilu
from pathlib import Path as _Path
_spec = _ilu.spec_from_file_location("exercice440", _Path(__file__).with_name("exercice.py"))
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Produit ionique, acides et bases forts",
        "intro": "Ke, pH des acides forts et des bases fortes, reconnaître un acide faible.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Constante d'acidité",
        "intro": "pKa et force, estimer un pKa, classer des acides, constante d'une réaction acide-base.",
        "duree": 8,
        "parties": [_P[2]],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Prédominance et tampons",
        "intro": "Espèce prédominante, diagramme de distribution, indicateurs colorés et solutions tampons.",
        "duree": 8,
        "parties": [_P[3]],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
