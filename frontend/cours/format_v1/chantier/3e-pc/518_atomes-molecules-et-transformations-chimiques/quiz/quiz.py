# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Atomes, molécules et transformations chimiques » (physique-chimie 3e, notion 518).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Parties = les six sections du cours ; quiz _P[0:2] (atomes, molécules),
_P[2:4] (transformation chimique, équation), _P[4:6] (conservation de la masse, combustions).
Données différentes du cours (H2O, CO2, glucose, ammoniac, méthane, synthèse de l'eau, propane, chocolat, clou,
bougie, bouteille à 318,6 g, 12 g de carbone, bécher à 205,4 g, triangle du feu de la poêle, braises) et des exercices
(molécules A B C, glaçon, sucre dans le thé, pain grillé, tests 1 à 4, charbon de bois, éthanol, bouteille de Nina,
chaufferette, bougie de Théo, électrolyse, butane, pile à combustible) : sodium Na ; heptane C7H16 ; ozone, dioxyde de
soufre, chlorure d'hydrogène, diazote ; deux molécules NO2 ; œuf, beurre, flaque, sirop ; caramel ; paille, plante
aquatique, zinc, buée sur un miroir ; N2 + 3 H2 → 2 NH3 ; éthylène C2H4 ; S + O2 → SO2 ; fer et soufre 5,6 g + 3,2 g ;
comprimé effervescent 215,0 g → 213,7 g ; feu de forêt. Épreuve : le ruban de magnésium (exercice.py).
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_518", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 518,
    "titre": "Atomes, molécules et transformations chimiques",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : atomes et molécules
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Un symbole à reconnaître",
        "partie": _P[0],
        "enonce": r"Que désigne le symbole Na ?",
        "choix": [
            r"L’atome de sodium.",
            r"L’atome d’azote.",
            r"Une molécule formée d’un atome N et d’un atome a.",
            r"Deux atomes d’azote.",
        ],
        "bonne": 0,
        "explication": r"""1. **Lire le symbole** : une majuscule suivie d’une minuscule forme un seul symbole, Na (figure).
2. **Le retrouver dans le tableau** des symboles à connaître : Na est le sodium.
3. **Les pièges** : l’azote s’écrit N, seul ; deux atomes d’azote s’écriraient $\ce{N2}$ ou $\ce{2 N}$.

::: resultat
Na est le symbole de l’atome de sodium.
:::

::: attention Erreur fréquente
Confondre N (azote) et Na (sodium) : la minuscule fait partie du symbole et change l’élément.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "La couleur des atomes",
        "partie": _P[0],
        "enonce": r"Dans les modèles de molécules, l’atome d’oxygène est représenté par une boule rouge. Affirmation : « Un véritable atome d’oxygène est rouge. »",
        "reponse": False,
        "explication": r"""1. **Le modèle des boules** donne à chaque sorte d’atome une couleur conventionnelle : oxygène rouge, carbone noir, hydrogène blanc, azote bleu (figure).
2. **C’est une convention** : elle sert seulement à reconnaître les atomes sur un dessin.
3. **Conclure** : les atomes, bien trop petits pour être vus, n’ont pas de couleur ; l’affirmation est fausse.

::: resultat
Faux : la couleur est une convention du modèle ; un atome n’a pas de couleur.
:::

::: attention Erreur fréquente
Prendre le modèle pour la réalité : un modèle est une représentation simplifiée, pas une photographie.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Compter les atomes d’une molécule",
        "partie": _P[1],
        "enonce": r"L’heptane, un constituant de l’essence, a pour formule $\ce{C7H16}$. Combien d’atomes en tout une molécule d’heptane contient-elle ?",
        "nature": "nombre",
        "reponses": ["23"],
        "acceptees": ["23"],
        "refusees": ["7", "16", "2", "112", "9"],
        "placeholder": "nombre d’atomes",
        "explication": r"""1. **Repérer les symboles** : C (carbone) et H (hydrogène) (figure).
2. **Lire les indices** : $7$ atomes de carbone et $16$ atomes d’hydrogène.
3. **Additionner** : $7 + 16 = 23$ atomes.

::: resultat
Une molécule d’heptane contient $23$ atomes.
:::

::: attention Erreur fréquente
Répondre $2$ en comptant les sortes d’atomes : on demande le nombre total d’atomes, on additionne les indices.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Lire quatre formules",
        "partie": _P[1],
        "enonce": r"Associer chaque formule aux atomes de sa molécule (S est le symbole du soufre).",
        "gauche": [r"$\ce{O3}$ (ozone)", r"$\ce{SO2}$ (dioxyde de soufre)", r"$\ce{HCl}$ (chlorure d’hydrogène)", r"$\ce{N2}$ (diazote)"],
        "droite": [
            r"$3$ atomes d’oxygène",
            r"$1$ atome de soufre et $2$ atomes d’oxygène",
            r"$1$ atome d’hydrogène et $1$ atome de chlore",
            r"$2$ atomes d’azote",
        ],
        "explication": r"""1. **Repérer chaque symbole** : O, S, H, Cl, N ; Cl est un seul symbole, le chlore (figure).
2. **Lire l’indice** placé après chaque symbole ; sans indice, l’atome est présent une fois.
3. **Associer** : $\ce{O3}$, trois O ; $\ce{SO2}$, un S et deux O ; $\ce{HCl}$, un H et un Cl ; $\ce{N2}$, deux N.

::: resultat
Ozone : $3$ O ; dioxyde de soufre : $1$ S et $2$ O ; chlorure d’hydrogène : $1$ H et $1$ Cl ; diazote : $2$ N.
:::

::: attention Erreur fréquente
Lire $\ce{HCl}$ comme trois atomes H, C et l : la minuscule l appartient au symbole Cl du chlore.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "qcm",
        "niveau": "Approfondissement",
        "theme": "Coefficient ou indice ?",
        "partie": _P[1],
        "enonce": r"Le schéma représente des molécules de dioxyde d’azote (figure). Quelle écriture leur correspond ?",
        "choix": [r"$\ce{2 NO2}$", r"$\ce{N2O4}$", r"$\ce{NO2}$", r"$\ce{2 N2O}$"],
        "bonne": 0,
        "explication": r"""1. **Compter les molécules** : il y a $2$ assemblages séparés, donc $2$ molécules, ce qui s’écrit avec le coefficient $2$ (figure).
2. **Lire une molécule** : $1$ boule bleue (azote) et $2$ boules rouges (oxygène), soit la formule $\ce{NO2}$.
3. **Conclure** : $\ce{2 NO2}$ ; $\ce{N2O4}$ serait une seule molécule de $6$ atomes liés, une autre espèce.

::: resultat
Les deux molécules s’écrivent $\ce{2 NO2}$.
:::

::: attention Erreur fréquente
Regrouper tous les atomes dans une seule formule ($\ce{N2O4}$) : le coefficient compte les molécules, l’indice les atomes d’une molécule.
:::""",
        "figure": "a5_enonce",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : transformation chimique et équation
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Physique ou chimique ?",
        "partie": _P[2],
        "enonce": r"Laquelle de ces situations est une transformation chimique ?",
        "choix": [
            r"Un œuf qui cuit et durcit.",
            r"Du beurre qui fond dans une poêle.",
            r"Une flaque d’eau qui gèle.",
            r"Du sirop que l’on mélange à de l’eau.",
        ],
        "bonne": 0,
        "explication": r"""1. **La question à se poser** : une nouvelle espèce chimique apparaît-elle (figure) ?
2. **L’œuf qui cuit** : le blanc devient blanc opaque et dur, de façon définitive ; de nouvelles espèces se sont formées, la transformation est chimique.
3. **Les autres** : le beurre fond et l’eau gèle (changements d’état), le sirop se mélange à l’eau ; les espèces restent les mêmes, ce sont des transformations physiques.

::: resultat
L’œuf qui cuit subit une transformation chimique.
:::

::: attention Erreur fréquente
Classer un changement d’état parmi les transformations chimiques : le beurre fondu est toujours du beurre.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Du sucre au caramel",
        "partie": _P[2],
        "enonce": r"On chauffe du sucre blanc dans une casserole : il fond, puis devient brun foncé en dégageant une fumée et une odeur de caramel. Affirmation : « La formation du caramel est une transformation chimique. »",
        "reponse": True,
        "explication": r"""1. **Repérer les indices** : changement de couleur (blanc → brun), fumée, nouvelle odeur (figure).
2. **Interpréter** : ces indices montrent l’apparition de nouvelles espèces, qui ne sont plus du sucre.
3. **Distinguer les deux étapes** : la fusion du sucre est physique, mais sa transformation en caramel est chimique ; l’affirmation est vraie.

::: resultat
Vrai : de nouvelles espèces apparaissent ; c’est une transformation chimique.
:::

::: attention Erreur fréquente
S’arrêter à la fusion du début : un changement de couleur et une fumée montrent qu’il se passe autre chose qu’un changement d’état.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Identifier quatre espèces",
        "partie": _P[2],
        "enonce": r"Associer chaque observation à l’espèce qu’elle met en évidence.",
        "gauche": [
            r"On souffle dans de l’eau de chaux avec une paille : elle se trouble.",
            r"Le gaz dégagé par une plante aquatique au soleil rallume une bûchette incandescente.",
            r"Le gaz formé par du zinc dans un acide produit une petite détonation à l’approche d’une flamme.",
            r"La buée déposée sur un miroir froid quand on souffle dessus fait bleuir le sulfate de cuivre anhydre.",
        ],
        "droite": [r"Dioxyde de carbone", r"Dioxygène", r"Dihydrogène", r"Eau"],
        "explication": r"""1. **Eau de chaux troublée** : dioxyde de carbone, présent dans l’air que l’on expire (figure).
2. **Bûchette qui se rallume** : dioxygène, produit par la plante à la lumière ; **petite détonation** : dihydrogène.
3. **Sulfate de cuivre anhydre qui bleuit** : eau, présente dans l’air expiré, qui se dépose sur le miroir froid.

::: resultat
Paille : dioxyde de carbone ; plante : dioxygène ; zinc : dihydrogène ; buée du miroir : eau.
:::

::: attention Erreur fréquente
Inverser les deux tests de gaz à la flamme : la bûchette incandescente qui se rallume, c’est le dioxygène ; la détonation, le dihydrogène.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Ajuster la synthèse de l’ammoniac",
        "partie": _P[3],
        "enonce": r"Le diazote $\ce{N2}$ réagit avec le dihydrogène $\ce{H2}$ pour former de l’ammoniac $\ce{NH3}$. Remettre dans l’ordre les étapes de l’ajustement de l’équation.",
        "etapes": [
            r"Écrire les formules sans les modifier : $\ce{N2 + H2 -> NH3}$.",
            r"Compter : $2$ atomes N à gauche, $1$ seul à droite.",
            r"Placer $2$ devant $\ce{NH3}$ : $2$ N de chaque côté, mais $6$ H à droite.",
            r"Placer $3$ devant $\ce{H2}$ : $6$ H de chaque côté.",
            r"Vérifier : $\ce{N2 + 3 H2 -> 2 NH3}$ est ajustée.",
        ],
        "explication": r"""1. **Écrire puis compter** : on part des formules exactes et on compte chaque sorte d’atome des deux côtés (figure).
2. **Égaliser un élément après l’autre** : d’abord l’azote ($2$ devant $\ce{NH3}$), puis l’hydrogène ($3$ devant $\ce{H2}$).
3. **Vérifier** : $2$ N et $6$ H de chaque côté.

::: resultat
Écrire, compter, $2$ devant $\ce{NH3}$, $3$ devant $\ce{H2}$, vérifier : $\ce{N2 + 3 H2 -> 2 NH3}$.
:::

::: attention Erreur fréquente
Ajuster l’hydrogène avant d’avoir fixé l’azote : le coefficient de $\ce{NH3}$ change le nombre d’H, il faut le placer d’abord.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "La combustion de l’éthylène",
        "partie": _P[3],
        "enonce": r"L’éthylène $\ce{C2H4}$, le gaz qui fait mûrir les fruits, brûle dans le dioxygène : $\ce{C2H4} + \;\ldots\; \ce{O2} \longrightarrow \ce{2 CO2 + 2 H2O}$. Quel coefficient faut-il écrire devant $\ce{O2}$ ?",
        "nature": "nombre",
        "reponses": ["3"],
        "acceptees": ["3"],
        "refusees": ["6", "2", "1", "4"],
        "placeholder": "coefficient",
        "explication": r"""1. **Vérifier C et H** : $2$ C à gauche, $2 \times 1 = 2$ à droite ; $4$ H à gauche, $2 \times 2 = 4$ à droite (figure).
2. **Compter les O à droite** : $2 \times 2 + 2 \times 1 = 6$ atomes d’oxygène.
3. **Ajuster à gauche** : chaque $\ce{O2}$ apporte $2$ atomes O ; il en faut $6 \div 2 = 3$.

::: resultat
On écrit $3$ : $\ce{C2H4 + 3 O2 -> 2 CO2 + 2 H2O}$.
:::

::: attention Erreur fréquente
Répondre $6$, le nombre d’atomes O : le coefficient compte des molécules $\ce{O2}$, qui ont chacune $2$ atomes.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : conservation de la masse, combustions
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Que deviennent les atomes ?",
        "partie": _P[4],
        "enonce": r"Le soufre brûle dans le dioxygène et forme du dioxyde de soufre : $\ce{S + O2 -> SO2}$. Que deviennent les atomes pendant cette transformation ?",
        "choix": [
            r"Ils se réarrangent : aucun n’apparaît, aucun ne disparaît.",
            r"Les atomes de soufre disparaissent et de nouveaux atomes apparaissent.",
            r"Ils se transforment en d’autres sortes d’atomes.",
            r"Une partie d’entre eux s’évapore avec la chaleur.",
        ],
        "bonne": 0,
        "explication": r"""1. **Compter à gauche** : $1$ atome S et $2$ atomes O (figure).
2. **Compter à droite** : $1$ atome S et $2$ atomes O, les mêmes, autrement assemblés.
3. **Conclure** : les atomes se réarrangent ; aucun n’est créé, détruit ou changé en un autre : c’est pour cela que la masse se conserve.

::: resultat
Les atomes se réarrangent ; aucun n’apparaît ni ne disparaît.
:::

::: attention Erreur fréquente
Croire que les réactifs « disparaissent » complètement : ce sont les molécules qui disparaissent, leurs atomes se retrouvent dans les produits.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Fer et soufre",
        "partie": _P[4],
        "enonce": r"Dans un tube fermé, $5{,}6$ g de fer réagissent entièrement avec $3{,}2$ g de soufre : il se forme du sulfure de fer, seul produit. Quelle masse de sulfure de fer obtient-on, en grammes ?",
        "nature": "nombre",
        "reponses": ["8,8"],
        "acceptees": ["8,8", "8.8", "8,80"],
        "refusees": ["2,4", "5,6", "3,2", "17,92"],
        "placeholder": "masse en g",
        "explication": r"""1. **La loi de conservation de la masse** : $m_{\text{réactifs}} = m_{\text{produits}}$ (figure).
2. **Les réactifs consommés** : $5{,}6$ g de fer et $3{,}2$ g de soufre.
3. **Calculer** : $5{,}6 + 3{,}2 = 8{,}8$ g.

::: resultat
On obtient $8{,}8$ g de sulfure de fer.
:::

::: attention Erreur fréquente
Soustraire les masses ($5{,}6 - 3{,}2$) : les deux réactifs se retrouvent dans le produit, on additionne.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Un comprimé effervescent",
        "partie": _P[4],
        "enonce": r"On pose sur une balance un verre d’eau et, à côté, un comprimé effervescent, puis on plonge le comprimé dans l’eau ; le verre reste ouvert (figure). Affirmation : « $1{,}3$ g de gaz s’est échappé dans l’air. »",
        "reponse": True,
        "explication": r"""1. **Le système est ouvert** : le gaz formé par l’effervescence part dans l’air, la balance ne le pèse plus (figure).
2. **Calculer la différence** : $215{,}0 - 213{,}7 = 1{,}3$ g.
3. **Conclure** : la masse perdue par le verre est celle du gaz échappé ; en le comptant, la masse se conserve. L’affirmation est vraie.

::: resultat
Vrai : $215{,}0 - 213{,}7 = 1{,}3$ g de gaz se sont échappés.
:::

::: attention Erreur fréquente
Conclure que la masse « disparaît » : elle est sortie du verre sous forme de gaz.
:::""",
        "figure": "c3_enonce",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "multi",
        "niveau": "Entraînement",
        "theme": "Ce que l’on sait des combustions",
        "partie": _P[5],
        "enonce": r"Cocher les affirmations justes.",
        "choix": [
            r"Une combustion a besoin d’un combustible et d’un comburant, le dioxygène.",
            r"La combustion du soufre $\ce{S}$ produit du dioxyde de carbone.",
            r"La combustion de l’heptane $\ce{C7H16}$ produit du dioxyde de carbone et de l’eau.",
            r"Une combustion absorbe de l’énergie.",
            r"Quand le dioxygène manque, il peut se former du monoxyde de carbone $\ce{CO}$, un gaz mortel.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Les réactifs d’une combustion** : un combustible et le dioxygène (vrai) ; elle dégage de l’énergie, chaleur et lumière : elle n’en absorbe pas (faux) (figure).
2. **Les produits dépendent des atomes du combustible** : le soufre ne contient pas de carbone, il ne peut pas donner de $\ce{CO2}$ (faux) ; l’heptane contient C et H, il donne $\ce{CO2}$ et $\ce{H2O}$ (vrai).
3. **La combustion incomplète** : sans assez de dioxygène, il se forme du monoxyde de carbone, inodore et mortel (vrai).

::: resultat
Vraies : combustible et comburant ; l’heptane donne $\ce{CO2}$ et de l’eau ; manque de dioxygène → monoxyde de carbone.
:::

::: attention Erreur fréquente
Penser que toute combustion produit du dioxyde de carbone : il faut du carbone dans le combustible.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "qcm",
        "niveau": "Approfondissement",
        "theme": "Arrêter un feu de forêt",
        "partie": _P[5],
        "enonce": r"Pour arrêter un feu de forêt, les pompiers coupent les arbres et les broussailles sur une large bande devant le feu : c’est un coupe-feu. Quel élément du triangle du feu suppriment-ils ainsi ?",
        "choix": [
            r"Le combustible : il n’y a plus rien à brûler devant le feu.",
            r"Le comburant : il n’y a plus de dioxygène sur la bande.",
            r"La chaleur : la bande refroidit le feu.",
            r"Les trois à la fois.",
        ],
        "bonne": 0,
        "explication": r"""1. **Le triangle du feu** : il faut à la fois un combustible, un comburant (le dioxygène de l’air) et de la chaleur (figure).
2. **Le coupe-feu** retire le bois et les broussailles, c’est-à-dire le combustible ; l’air, lui, est toujours là.
3. **Conclure** : arrivé à la bande, le feu ne trouve plus rien à brûler et s’arrête.

::: resultat
Le coupe-feu supprime le combustible.
:::

::: attention Erreur fréquente
Penser que le coupe-feu prive le feu d’air : la bande reste à l’air libre, seul le combustible a été enlevé.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Atomes et molécules",
        "intro": "Symboles des atomes, modèle des boules, lire une formule, compter les atomes, indice et coefficient.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Transformation chimique et équation de réaction",
        "intro": "Physique ou chimique, indices d’une transformation, tests d’identification, ajuster une équation.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Conservation de la masse et combustions",
        "intro": "Atomes conservés, masse des produits, système ouvert, combustible et comburant, triangle du feu.",
        "duree": 8,
        "parties": _P[4:6],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
