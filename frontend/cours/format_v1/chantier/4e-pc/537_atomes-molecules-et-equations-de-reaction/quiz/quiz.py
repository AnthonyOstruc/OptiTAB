# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Atomes, molécules et équations de réaction » (PC 4e, notion 537).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (modèles moléculaires aux couleurs conventionnelles : H blanc, C noir, O rouge, N bleu ;
soufre jaune et magnésium gris, légendés).
Parties = les quatre sections de contenu du cours ; la section V « Les erreurs à éviter » récapitule les pièges des
parties I à IV : chacun est repris dans les erreurs fréquentes des corrections, elle n'est donc pas une partie à part
du bilan. Quiz _P[0:2] (atomes, formules), _P[2:3] (conservation des atomes), _P[3:4] (masse).
Données différentes du cours (H2O, CO2, CH4, CO, N2O ; C + O2 ; CH4 + 2 O2 ; 2 H2 + O2 ; 12 + 32 = 44 ;
16 + 64 = 80), des exercices (modèles A-D ; tableau périodique ; boîte d'Emma ; propane, éthanol, glucose, caféine ;
charbon ; fusée ; quatre équations du méthane ; ammoniac 28 + 6 = 34 ; protoxyde d'azote 88 → 56) et de la fiche :
magnésium Mg ; butane C4H10 ; H2O2, NO2, N2O4, C2H4 ; acétone C3H6O ; N2 + 2 O2 → 2 NO2 ; 3 CO2 ;
4 Fe + 3 O2 → 2 Fe2O3 ; 2 CO + O2 → 2 CO2 ; 2 H2O2 → 2 H2O + O2 ; S + O2 → SO2 (4,8 + 4,8 = 9,6 g) ;
2 C + O2 → 2 CO ; masses d'atomes 2,0 et 2,7 × 10^-23 g ; 2 Mg + O2 → 2 MgO (2,4 + 1,6 = 4,0 g).
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_537", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 537,
    "titre": "Atomes, molécules et équations de réaction",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : atomes, molécules et formules
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Écrire un symbole",
        "partie": _P[0],
        "enonce": r"Le symbole de l’atome de magnésium s’écrit avec les lettres M et G. Quelle écriture est correcte ?",
        "choix": [r"Mg", r"MG", r"mg", r"mG"],
        "bonne": 0,
        "explication": r"""1. **La règle** : un symbole commence par une lettre majuscule, parfois suivie d’une lettre minuscule (figure).
2. **Le magnésium** : majuscule M, puis minuscule g : Mg ; on le trouve ainsi dans le tableau périodique, à côté du sodium Na.
3. **Les autres écritures** : deux majuscules (MG) désigneraient deux atomes différents ; une minuscule en tête (mg, mG) n’est jamais un symbole.

::: resultat
Mg.
:::

::: attention Erreur fréquente
Négliger majuscules et minuscules : Co est un seul atome (le cobalt), CO deux atomes (carbone et oxygène).
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Les couleurs des modèles",
        "partie": _P[0],
        "enonce": r"Dans les modèles moléculaires, l’atome d’oxygène est représenté par une boule rouge. Affirmation : « Les atomes d’oxygène sont donc rouges. »",
        "reponse": False,
        "explication": r"""1. **Un modèle** : les boules sont une représentation simplifiée des atomes, pas une photographie (figure).
2. **Les couleurs** : elles sont conventionnelles (oxygène rouge, carbone noir, hydrogène blanc, azote bleu) ; elles servent à reconnaître et compter les atomes.
3. **La réalité** : un atome (environ $10^{-10}$ m) est bien trop petit pour avoir une couleur ou pour être vu au microscope ordinaire. L’affirmation est fausse.

::: resultat
Faux : la couleur rouge est une convention du modèle.
:::

::: attention Erreur fréquente
Prendre le modèle pour la réalité : les atomes ne sont ni des boules ni colorés.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La molécule de butane",
        "partie": _P[1],
        "enonce": r"Le butane des briquets a pour formule $\mathrm{C_4H_{10}}$. Combien d’atomes une molécule de butane contient-elle en tout ?",
        "nature": "nombre",
        "reponses": ["14"],
        "acceptees": ["14"],
        "refusees": ["2", "40", "4"],
        "unite": "",
        "placeholder": "nombre d’atomes",
        "explication": r"""1. **Lire les symboles** : C (carbone) et H (hydrogène) : deux sortes d’atomes (figure).
2. **Lire les indices** : $4$ atomes de carbone et $10$ atomes d’hydrogène.
3. **Additionner** : $4 + 10 = 14$ atomes.

::: resultat
$14$ atomes.
:::

::: attention Erreur fréquente
Multiplier les indices ($4 \times 10 = 40$) ou ne compter que les sortes d’atomes ($2$) : on additionne les atomes de chaque sorte.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Formules et compositions",
        "partie": _P[1],
        "enonce": r"Associer chaque formule à la composition de sa molécule.",
        "gauche": [r"$\mathrm{H_2O_2}$", r"$\mathrm{NO_2}$", r"$\mathrm{N_2O_4}$", r"$\mathrm{C_2H_4}$"],
        "droite": [
            r"$2$ atomes d’hydrogène et $2$ atomes d’oxygène",
            r"$1$ atome d’azote et $2$ atomes d’oxygène",
            r"$2$ atomes d’azote et $4$ atomes d’oxygène",
            r"$2$ atomes de carbone et $4$ atomes d’hydrogène",
        ],
        "explication": r"""1. **Les symboles** : H hydrogène, O oxygène, N azote, C carbone (figure).
2. **Les indices** : chacun compte les atomes du symbole qui le précède ; sans indice, il y a un seul atome (le N de $\mathrm{NO_2}$).
3. **Les pièges** : $\mathrm{NO_2}$ ($1$ N, $2$ O) et $\mathrm{N_2O_4}$ ($2$ N, $4$ O) ont les mêmes sortes d’atomes, mais pas le même nombre : ce sont deux molécules différentes.

::: resultat
$\mathrm{H_2O_2}$ : $2$ H et $2$ O ; $\mathrm{NO_2}$ : $1$ N et $2$ O ; $\mathrm{N_2O_4}$ : $2$ N et $4$ O ; $\mathrm{C_2H_4}$ : $2$ C et $4$ H.
:::

::: attention Erreur fréquente
Oublier qu’un symbole sans indice compte pour un atome : $\mathrm{NO_2}$ contient bien un atome d’azote.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "La molécule d’acétone",
        "partie": _P[1],
        "enonce": r"L’acétone, qui sert à retirer le vernis à ongles, a pour formule $\mathrm{C_3H_6O}$. Cocher les affirmations vraies.",
        "choix": [
            r"La molécule contient trois sortes d’atomes.",
            r"La molécule contient $3$ atomes en tout.",
            r"La molécule contient $10$ atomes en tout.",
            r"La molécule contient $6$ atomes d’oxygène.",
            r"La molécule contient deux fois plus d’atomes d’hydrogène que d’atomes de carbone.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Les sortes d’atomes** : C, H et O : trois sortes (vrai) (figure).
2. **Le nombre de chaque sorte** : $3$ C, $6$ H et $1$ O (pas d’indice) ; le $6$ est l’indice de H, pas de O (faux pour « $6$ atomes d’oxygène ») ; $6 = 2 \times 3$ : deux fois plus de H que de C (vrai).
3. **Le total** : $3 + 6 + 1 = 10$ atomes (vrai) ; $3$ est le nombre de sortes ou d’atomes de carbone, pas le total (faux).

::: resultat
Vraies : trois sortes d’atomes ; $10$ atomes en tout ; deux fois plus de H que de C.
:::

::: attention Erreur fréquente
Attribuer un indice au mauvais symbole : un indice compte toujours le symbole placé juste avant lui.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : les atomes se conservent
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Ce que deviennent les atomes",
        "partie": _P[2],
        "enonce": r"Au cours d’une transformation chimique, que deviennent les atomes des réactifs ?",
        "choix": [
            r"Ils se réassemblent autrement pour former les produits : ils se conservent en nature et en nombre.",
            r"Ils disparaissent et de nouveaux atomes apparaissent.",
            r"Ils se transforment en atomes d’une autre sorte.",
            r"Ils restent assemblés dans les mêmes molécules.",
        ],
        "bonne": 0,
        "explication": r"""1. **Les molécules se cassent** : les molécules des réactifs sont « démontées » (figure).
2. **Les atomes se réassemblent** : ils forment les molécules des produits, comme les briques d’un jeu de construction qu’on réutilise.
3. **La conservation** : aucun atome n’apparaît, aucun ne disparaît, aucun ne change de sorte : ils se conservent en nature et en nombre.

::: resultat
Ils se réassemblent autrement : ils se conservent en nature et en nombre.
:::

::: attention Erreur fréquente
Croire que les molécules se conservent : ce sont les atomes qui se conservent, les molécules changent.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Coefficient et indice",
        "partie": _P[2],
        "enonce": r"Affirmation : « L’écriture $\mathrm{3\,CO_2}$ représente $3$ atomes de carbone et $6$ atomes d’oxygène. »",
        "reponse": True,
        "explication": r"""1. **Le coefficient** : le $3$ placé devant indique $3$ molécules de dioxyde de carbone (figure).
2. **L’indice** : chaque molécule $\mathrm{CO_2}$ contient $1$ atome C et $2$ atomes O.
3. **Coefficient $\times$ indice** : C : $3 \times 1 = 3$ ; O : $3 \times 2 = 6$. L’affirmation est vraie.

::: resultat
Vrai : $3$ atomes de carbone et $6$ atomes d’oxygène.
:::

::: attention Erreur fréquente
Confondre coefficient et indice : le coefficient (devant) multiplie toute la molécule, l’indice (en bas) ne compte que le symbole qui le précède.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La rouille en formules",
        "partie": _P[2],
        "enonce": r"La formation de la rouille peut s’écrire $\mathrm{4\,Fe + 3\,O_2 \rightarrow 2\,Fe_2O_3}$. Combien d’atomes d’oxygène y a-t-il à droite de la flèche ?",
        "nature": "nombre",
        "reponses": ["6"],
        "acceptees": ["6"],
        "refusees": ["3", "5", "2"],
        "unite": "",
        "placeholder": "nombre d’atomes",
        "explication": r"""1. **À droite** : $\mathrm{2\,Fe_2O_3}$, soit $2$ fois la formule $\mathrm{Fe_2O_3}$, qui contient $3$ atomes O (figure).
2. **Coefficient $\times$ indice** : $2 \times 3 = 6$ atomes d’oxygène.
3. **Contrôle** : à gauche, $\mathrm{3\,O_2}$ apporte aussi $3 \times 2 = 6$ atomes O : l’oxygène se conserve.

::: resultat
$6$ atomes d’oxygène.
:::

::: attention Erreur fréquente
Lire seulement l’indice ($3$) en oubliant le coefficient $2$ placé devant la formule.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Vérifier une équation",
        "partie": _P[2],
        "enonce": r"Pour vérifier que l’équation $\mathrm{2\,CO + O_2 \rightarrow 2\,CO_2}$ est ajustée, remettre les étapes dans l’ordre.",
        "etapes": [
            r"Compter les atomes de chaque molécule à gauche : $\mathrm{2\,CO}$ donne $2$ C et $2$ O ; $\mathrm{O_2}$ donne $2$ O.",
            r"Faire le total à gauche : $2$ C et $4$ O.",
            r"Compter à droite : $\mathrm{2\,CO_2}$ donne $2$ C et $4$ O.",
            r"Comparer : mêmes nombres des deux côtés, l’équation est ajustée.",
        ],
        "explication": r"""1. **À gauche** : on compte molécule par molécule (coefficient $\times$ indice), puis on fait le total : $2$ C et $2 + 2 = 4$ O (figure).
2. **À droite** : $\mathrm{2\,CO_2}$ : $2$ C et $2 \times 2 = 4$ O.
3. **Comparer** : pour chaque sorte d’atome, le même nombre des deux côtés : l’équation est ajustée.

::: resultat
Compter à gauche ; total à gauche ; compter à droite ; comparer.
:::

::: attention Erreur fréquente
Conclure avant d’avoir compté chaque sorte d’atome des deux côtés : une seule sorte qui ne correspond pas suffit à rendre l’équation fausse.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "L’eau oxygénée se décompose",
        "partie": _P[2],
        "enonce": r"L’eau oxygénée se décompose lentement : $\mathrm{2\,H_2O_2 \rightarrow 2\,H_2O + O_2}$. Cocher les affirmations vraies.",
        "choix": [
            r"L’équation est ajustée.",
            r"Il y a $2$ atomes d’oxygène à gauche de la flèche.",
            r"Il y a $4$ atomes d’hydrogène de chaque côté de la flèche.",
            r"Deux molécules de réactif donnent trois molécules de produits.",
            r"Le nombre de molécules se conserve, comme le nombre d’atomes.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **À gauche** : $\mathrm{2\,H_2O_2}$ : H : $2 \times 2 = 4$ ; O : $2 \times 2 = 4$ (et non $2$ : faux) (figure).
2. **À droite** : $\mathrm{2\,H_2O}$ : $4$ H et $2$ O ; $\mathrm{O_2}$ : $2$ O ; total $4$ H et $4$ O : $4$ H de chaque côté (vrai), l’équation est ajustée (vrai).
3. **Les molécules** : $2$ molécules avant, $2 + 1 = 3$ après (vrai) : leur nombre ne se conserve pas (faux).

::: resultat
Vraies : l’équation est ajustée ; $4$ atomes H de chaque côté ; $2$ molécules en donnent $3$.
:::

::: attention Erreur fréquente
Compter l’indice sans le coefficient : $\mathrm{2\,H_2O_2}$ contient $4$ atomes d’oxygène, pas $2$.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : pourquoi la masse se conserve
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "L’explication par les atomes",
        "partie": _P[3],
        "enonce": r"Pourquoi la masse totale se conserve-t-elle au cours d’une transformation chimique ?",
        "choix": [
            r"Parce que les atomes se conservent en nature et en nombre, et que la masse de chaque atome ne change pas.",
            r"Parce que les molécules se conservent.",
            r"Parce que les produits sont les mêmes espèces que les réactifs.",
            r"Parce que les gaz formés n’ont pas de masse.",
        ],
        "bonne": 0,
        "explication": r"""1. **Les atomes se conservent** : les mêmes atomes, en même nombre, se retrouvent dans les produits (figure).
2. **Leur masse ne change pas** : chaque atome garde sa masse quand il change de molécule.
3. **La conclusion** : la masse totale des produits est donc égale à celle des réactifs : c’est l’explication de la loi de Lavoisier.

::: resultat
Parce que les atomes, dont la masse ne change pas, se conservent.
:::

::: attention Erreur fréquente
Dire que « les molécules se conservent » : elles changent ; ce sont les atomes qui se conservent.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le soufre brûle",
        "partie": _P[3],
        "enonce": r"Le soufre brûle dans le dioxygène : $\mathrm{S + O_2 \rightarrow SO_2}$. $4{,}8$ g de soufre réagissent exactement avec $4{,}8$ g de dioxygène. Quelle masse de dioxyde de soufre se forme ? Donner la réponse en grammes.",
        "nature": "nombre",
        "reponses": ["9,6"],
        "acceptees": ["9,6", "9.6", "9,60"],
        "refusees": ["4,8", "0", "23,04"],
        "unite": "g",
        "placeholder": "masse en g",
        "explication": r"""1. **La conservation** : masse des réactifs consommés $=$ masse des produits formés (figure).
2. **Les réactifs** : $4{,}8 + 4{,}8 = 9{,}6$ g.
3. **Le produit** : le seul produit, le dioxyde de soufre, pèse donc $9{,}6$ g.

::: resultat
Il se forme $9{,}6$ g de dioxyde de soufre.
:::

::: attention Erreur fréquente
Ne garder que la masse du soufre ($4{,}8$ g) : le dioxygène, invisible, est aussi un réactif et ses atomes passent dans le produit.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Moins de particules",
        "partie": _P[3],
        "enonce": r"Quand l’air manque, le carbone brûle en monoxyde de carbone : $\mathrm{2\,C + O_2 \rightarrow 2\,CO}$. Affirmation : « Il y a $3$ particules avant (deux atomes et une molécule) et seulement $2$ molécules après : la masse totale diminue. »",
        "reponse": False,
        "explication": r"""1. **Compter les atomes** : à gauche $2$ C et $2$ O ; à droite, $\mathrm{2\,CO}$ : $2$ C et $2$ O (figure).
2. **Les mêmes atomes** : ils se sont seulement réassemblés ; chacun garde sa masse.
3. **La conclusion** : la masse totale se conserve, même si le nombre de particules change. L’affirmation est fausse.

::: resultat
Faux : les atomes se conservent, donc la masse aussi.
:::

::: attention Erreur fréquente
Juger la masse au nombre de molécules : c’est le nombre d’atomes de chaque sorte qui compte.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "La masse d’une molécule",
        "partie": _P[3],
        "enonce": r"Un atome de carbone a une masse de $2{,}0 \times 10^{-23}$ g et un atome d’oxygène une masse de $2{,}7 \times 10^{-23}$ g. Quelle est la masse d’une molécule de dioxyde de carbone, $\mathrm{CO_2}$ ?",
        "choix": [
            r"$7{,}4 \times 10^{-23}$ g",
            r"$4{,}7 \times 10^{-23}$ g",
            r"$9{,}4 \times 10^{-23}$ g",
            r"$5{,}4 \times 10^{-23}$ g",
        ],
        "bonne": 0,
        "explication": r"""1. **La composition** : $\mathrm{CO_2}$ contient $1$ atome C et $2$ atomes O (figure).
2. **Additionner les masses des atomes** : $2{,}0 + 2 \times 2{,}7 = 2{,}0 + 5{,}4 = 7{,}4$, en $10^{-23}$ g.
3. **L’idée** : la masse d’une molécule est la somme des masses de ses atomes ; c’est pourquoi, si les atomes se conservent, la masse se conserve.

::: resultat
$7{,}4 \times 10^{-23}$ g.
:::

::: attention Erreur fréquente
Oublier l’indice $2$ de l’oxygène ($2{,}0 + 2{,}7 = 4{,}7$) : il y a deux atomes d’oxygène dans la molécule.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le magnésium brûle",
        "partie": _P[3],
        "enonce": r"Le magnésium brûle dans le dioxygène : $\mathrm{2\,Mg + O_2 \rightarrow 2\,MgO}$ (oxyde de magnésium). $2{,}4$ g de magnésium réagissent exactement avec $1{,}6$ g de dioxygène. Cocher les affirmations vraies.",
        "choix": [
            r"Les atomes de magnésium se transforment en atomes d’oxygène.",
            r"Il y a $2$ atomes de magnésium et $2$ atomes d’oxygène de chaque côté de la flèche.",
            r"Il se forme $4{,}0$ g d’oxyde de magnésium.",
            r"Le dioxygène est un gaz léger : il ne compte pas, et il se forme $2{,}4$ g d’oxyde de magnésium.",
            r"La masse se conserve parce que les atomes se conservent.",
        ],
        "bonnes": [1, 2, 4],
        "explication": r"""1. **Les atomes** : à gauche $2$ Mg et $2$ O ; à droite $\mathrm{2\,MgO}$ : $2$ Mg et $2$ O (vrai) ; aucun atome ne change de sorte (faux pour « se transforment ») (figure).
2. **Les masses** : $2{,}4 + 1{,}6 = 4{,}0$ g d’oxyde de magnésium (vrai) ; le dioxygène est un réactif, sa masse compte (faux pour $2{,}4$ g).
3. **L’explication** : les atomes se conservent et gardent leur masse, donc la masse totale se conserve (vrai).

::: resultat
Vraies : $2$ Mg et $2$ O de chaque côté ; $4{,}0$ g d’oxyde de magnésium ; la masse se conserve parce que les atomes se conservent.
:::

::: attention Erreur fréquente
Négliger la masse d’un réactif gazeux : le dioxygène est invisible, mais ses atomes se retrouvent dans le produit.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Atomes, molécules et formules",
        "intro": "Écrire un symbole, comprendre le modèle des boules, lire une formule et compter ses atomes.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Les atomes se conservent",
        "intro": "Redistribution des atomes, coefficients et indices, vérifier qu’une équation de réaction est ajustée.",
        "duree": 8,
        "parties": _P[2:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Pourquoi la masse se conserve",
        "intro": "Expliquer la conservation de la masse par celle des atomes et calculer une masse de produit.",
        "duree": 8,
        "parties": _P[3:4],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
