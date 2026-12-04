# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Cohésion, dissolution et extraction » (physique-chimie Première, notion 484).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py (concentrations recalculées depuis l'équation de
dissolution et la neutralité ; masses dissoutes depuis la solubilité ; position des phases depuis les densités ;
choix du solvant depuis le tableau de données ; ponts hydrogène depuis la nature des atomes liés à H).
Parties = sections I à V du cours (cours_486.txt).
Espèces différentes du cours et des exercices : fluorure de calcium, éthanol (ébullition), méthanol, méthanal, propane,
nitrate de calcium, phosphate de sodium, urée, méthanol + eau, acide benzoïque, acétate d'éthyle, 1,2-dichloroéthane,
acétone, β-carotène, dodécylsulfate, oléate ; épreuve : le limonène de l'orange (propan-2-ol, heptane, chloroforme).
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_484", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 484,
    "titre": "Cohésion, dissolution et extraction",
    "parties": [
        "La cohésion des solides",
        "Dissoudre un solide ionique dans l’eau",
        "Solubilité et choix d’un solvant",
        "L’extraction liquide-liquide",
        "Savons et espèces amphiphiles",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : cohésion et dissolution
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Un solide ionique",
        "partie": _P[0],
        "enonce": r"Le fluorure de calcium $\ce{CaF2}$, minéral appelé fluorine, est un solide ionique formé d'ions calcium $\ce{Ca^2+}$ et d'ions fluorure $\ce{F-}$. Il fond à $1\,418$ °C. Sa cohésion est assurée par :",
        "choix": [
            "l'interaction électrostatique entre ions de signes opposés",
            r"des ponts hydrogène entre molécules $\ce{CaF2}$",
            "des interactions de van der Waals seulement",
            "des liaisons covalentes entre atomes de calcium",
        ],
        "bonne": 0,
        "explication": r"""1. **Nature des entités** : le solide est formé d'ions, pas de molécules : c'est un solide ionique.
2. **Interaction** : chaque ion $\ce{Ca^2+}$ attire les ions $\ce{F-}$ voisins, de signe opposé : c'est l'interaction électrostatique.
3. **Cohérence** : cette interaction est forte, d'où la température de fusion très élevée, $1\,418$ °C (figure).

::: resultat
La cohésion est assurée par l'**interaction électrostatique** entre les ions $\ce{Ca^2+}$ et $\ce{F-}$.
:::

::: attention Erreur fréquente
Parler de « molécules $\ce{CaF2}$ » : un solide ionique ne contient pas de molécules ; sa formule indique seulement les proportions des ions (un $\ce{Ca^2+}$ pour deux $\ce{F-}$).
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "L'ébullition de l'éthanol",
        "partie": _P[0],
        "enonce": r"Quand l'éthanol $\ce{C2H5OH}$ bout, les liaisons covalentes O–H de ses molécules se rompent.",
        "reponse": False,
        "explication": r"""1. **Changement d'état** : à l'ébullition, les molécules passent du liquide au gaz en s'éloignant les unes des autres.
2. **Ce qui est rompu** : les interactions **entre** molécules, ici les ponts hydrogène et les interactions de van der Waals.
3. **Ce qui reste** : les liaisons covalentes **dans** chaque molécule, dont O–H, sont intactes : la vapeur contient toujours des molécules $\ce{C2H5OH}$ (figure).

::: resultat
Faux : seules les interactions entre molécules sont rompues ; les liaisons O–H restent intactes.
:::

::: attention Erreur fréquente
Confondre liaison covalente (dans la molécule, très forte) et pont hydrogène (entre molécules, bien plus faible).
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Qui forme des ponts hydrogène ?",
        "partie": _P[0],
        "enonce": r"Entre les molécules de laquelle de ces espèces s'établissent des ponts hydrogène ?",
        "choix": [
            r"le méthanol $\ce{CH3-OH}$",
            r"le méthanal $\ce{H2C=O}$",
            r"le chlorométhane $\ce{CH3-Cl}$",
            r"le propane $\ce{CH3-CH2-CH3}$",
        ],
        "bonne": 0,
        "explication": r"""1. **Condition** : il faut un atome H lié à O, N ou F, attiré par un doublet non liant d'un atome O, N ou F voisin.
2. **Méthanol** : son H est lié à O, et O porte deux doublets non liants : ponts hydrogène possibles.
3. **Les autres** : dans le méthanal, l'oxygène a des doublets mais tous les H sont liés au carbone ; le chlorométhane et le propane n'ont que des H liés au carbone (figure).

::: resultat
Seul le **méthanol** forme des ponts hydrogène entre ses molécules.
:::

::: attention Erreur fréquente
Retenir le méthanal parce qu'il contient un oxygène : il faut aussi un hydrogène lié à O, N ou F, ce qu'il n'a pas.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le nitrate de calcium",
        "partie": _P[1],
        "enonce": r"On dissout $m = 3{,}28\ \mathrm{g}$ de nitrate de calcium $\ce{Ca(NO3)2}$ ($M = 164{,}1\ \mathrm{g\cdot mol^{-1}}$) dans une fiole jaugée de $200{,}0\ \mathrm{mL}$, selon $\ce{Ca(NO3)2(s) -> Ca^2+(aq) + 2 NO3-(aq)}$. Quelle est la concentration en ions nitrate $\ce{NO3-}$, en $\mathrm{mol\cdot L^{-1}}$ ?",
        "nature": "nombre",
        "reponses": ["0,200"],
        "acceptees": ["0,200", "0,2", "0,1999", "2*3,28/164,1/0,2"],
        "refusees": ["0,100", "0,0999", "0,400", "0,0200", "0,0400"],
        "tolerance": 0.002,
        "unite": "mol/L",
        "placeholder": "concentration",
        "explication": r"""1. **Quantité de matière** : $n = \dfrac{m}{M} = \dfrac{3{,}28}{164{,}1} = 2{,}00 \times 10^{-2}\ \mathrm{mol}$.
2. **Concentration en soluté apporté** : $c = \dfrac{n}{V} = \dfrac{2{,}00 \times 10^{-2}}{0{,}2000} = 0{,}100\ \mathrm{mol\cdot L^{-1}}$.
3. **Ions nitrate** : nombre stœchiométrique $2$ : $[\ce{NO3-}] = 2c = 0{,}200\ \mathrm{mol\cdot L^{-1}}$ ; contrôle de neutralité : $2 \times 0{,}100 = 0{,}200$ (figure).

::: resultat
$[\ce{NO3-}] = 0{,}200\ \mathrm{mol\cdot L^{-1}}$.
:::

::: attention Erreur fréquente
Donner $c = 0{,}100\ \mathrm{mol\cdot L^{-1}}$ pour tous les ions : chaque unité $\ce{Ca(NO3)2}$ libère **deux** ions nitrate.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le phosphate de sodium",
        "partie": _P[1],
        "enonce": r"On prépare une solution de phosphate de sodium $\ce{Na3PO4}$ de concentration en soluté apporté $c = 0{,}040\ \mathrm{mol\cdot L^{-1}}$. Le solide contient des ions sodium $\ce{Na+}$ et des ions phosphate $\ce{PO4^3-}$. Quelles affirmations sont justes ?",
        "choix": [
            r"$[\ce{Na+}] = [\ce{PO4^3-}] = 0{,}040\ \mathrm{mol\cdot L^{-1}}$",
            r"L'équation de dissolution s'écrit $\ce{Na3PO4(s) -> 3 Na+(aq) + PO4^3-(aq)}$",
            "Lors de la solvatation, chaque ion sodium s'entoure de molécules d'eau tournées vers lui par leur atome d'oxygène",
            "La dissociation des ions a lieu après leur dispersion dans la solution",
            r"$[\ce{Na+}] = 3\,[\ce{PO4^3-}]$, ce qui traduit la neutralité de la solution",
        ],
        "bonnes": [1, 2, 4],
        "explication": r"""1. **Équation** : trois ions $\ce{Na+}$ pour un ion $\ce{PO4^3-}$, avec $\ce{(s)}$ et $\ce{(aq)}$ : juste.
2. **Concentrations** : $[\ce{Na+}] = 3c = 0{,}120$ et $[\ce{PO4^3-}] = c = 0{,}040\ \mathrm{mol\cdot L^{-1}}$ : elles ne sont pas égales : faux ; et $0{,}120 \times 1 = 0{,}040 \times 3$ : la relation de neutralité est juste.
3. **Solvatation** : l'oxygène, porteur de $\delta-$, se tourne vers le cation : juste.
4. **Ordre des étapes** : dissociation, puis solvatation, puis dispersion ; la dispersion vient en dernier : faux (figure).

::: resultat
Justes : l'équation de dissolution, la solvatation par l'oxygène et la relation $[\ce{Na+}] = 3\,[\ce{PO4^3-}]$.
:::

::: attention Erreur fréquente
Écrire $[\ce{Na+}] = [\ce{PO4^3-}]$ pour « équilibrer » les charges : c'est la somme des concentrations multipliées par les charges qui est la même pour les cations et pour les anions.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : solubilité et extraction
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "L'urée",
        "partie": _P[2],
        "enonce": r"L'urée $\ce{CO(NH2)2}$ est une molécule polaire, porteuse de liaisons N–H. Dans lequel de ces solvants est-elle très soluble ?",
        "choix": ["l'eau", "le cyclohexane", "l'huile de tournesol", "le white-spirit, mélange d'hydrocarbures apolaires"],
        "bonne": 0,
        "explication": r"""1. **Nature de l'espèce** : l'urée est polaire et peut former des ponts hydrogène (H lié à N).
2. **Nature des solvants** : l'eau est polaire et forme des ponts hydrogène ; le cyclohexane, l'huile et le white-spirit sont apolaires.
3. **Conclusion** : « qui se ressemble s'assemble » : l'urée est très soluble dans l'eau (figure).

::: resultat
L'urée est très soluble dans **l'eau**.
:::

::: attention Erreur fréquente
Penser qu'un solvant organique dissout mieux toute espèce organique : une molécule polaire à ponts hydrogène se dissout dans un solvant polaire.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Eau et méthanol",
        "partie": _P[2],
        "enonce": r"Quand on mélange de l'eau et du méthanol $\ce{CH3OH}$, on obtient deux phases.",
        "reponse": False,
        "explication": r"""1. **Eau** : polaire, ponts hydrogène entre ses molécules.
2. **Méthanol** : polaire, avec une liaison O–H : il forme aussi des ponts hydrogène, y compris avec l'eau.
3. **Conclusion** : les deux liquides sont miscibles ; le mélange ne forme qu'une seule phase (figure).

::: resultat
Faux : l'eau et le méthanol sont **miscibles** : une seule phase.
:::

::: attention Erreur fréquente
Croire que deux liquides différents forment toujours deux phases : deux liquides polaires capables de ponts hydrogène se mélangent.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Une solution saturée",
        "partie": _P[2],
        "enonce": r"La solubilité de l'acide benzoïque dans l'eau à $20$ °C est $s = 2{,}4\ \mathrm{g\cdot L^{-1}}$. On introduit $1{,}00\ \mathrm{g}$ d'acide benzoïque dans $200\ \mathrm{mL}$ d'eau à $20$ °C et on agite longuement. Quelle masse d'acide benzoïque reste non dissoute, en g ?",
        "nature": "nombre",
        "reponses": ["0,52"],
        "acceptees": ["0,52", "0,520", "1-0,48", "1-2,4*0,2"],
        "refusees": ["0,48", "0,76", "0", "1", "0,24"],
        "tolerance": 0.005,
        "unite": "g",
        "placeholder": "masse",
        "explication": r"""1. **Masse maximale dissoute** : $m_{\max} = s \times V = 2{,}4 \times 0{,}200 = 0{,}48\ \mathrm{g}$.
2. **Comparaison** : $1{,}00\ \mathrm{g} > 0{,}48\ \mathrm{g}$ : tout ne se dissout pas ; la solution est saturée.
3. **Reste** : $1{,}00 - 0{,}48 = 0{,}52\ \mathrm{g}$ de solide au fond (figure).

::: resultat
Il reste $0{,}52\ \mathrm{g}$ d'acide benzoïque non dissous.
:::

::: attention Erreur fréquente
Oublier de convertir $200\ \mathrm{mL}$ en $0{,}200\ \mathrm{L}$ : la solubilité est une masse **par litre** de solvant.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Où sera le solvant ?",
        "partie": _P[3],
        "enonce": r"On verse chaque solvant dans une solution aqueuse ($d = 1{,}00$), on agite puis on laisse reposer. Associer chaque solvant à ce que l'on observe.",
        "gauche": [
            r"acétate d'éthyle, non miscible avec l'eau, $d = 0{,}90$",
            r"1,2-dichloroéthane, non miscible avec l'eau, $d = 1{,}25$",
            "acétone, miscible avec l'eau",
        ],
        "droite": [
            "deux phases, le solvant au-dessus",
            "deux phases, le solvant en dessous",
            "une seule phase : inutilisable pour une extraction",
        ],
        "explication": r"""1. **Acétate d'éthyle** : non miscible, $0{,}90 < 1{,}00$ : il forme la phase supérieure.
2. **1,2-dichloroéthane** : non miscible, $1{,}25 > 1{,}00$ : il forme la phase inférieure.
3. **Acétone** : miscible : une seule phase ; elle ne peut pas servir de solvant extracteur (figure).

::: resultat
Acétate d'éthyle : au-dessus ; 1,2-dichloroéthane : en dessous ; acétone : une seule phase.
:::

::: attention Erreur fréquente
Placer tout solvant organique au-dessus : seule la comparaison des densités décide de la position des phases.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Extraire le colorant de la carotte",
        "partie": _P[3],
        "enonce": r"On extrait le $\beta$-carotène, colorant orangé et apolaire, d'un jus de carotte avec du cyclohexane, dans une ampoule à décanter. Quelles affirmations sont justes ?",
        "choix": [
            "Après avoir agité, on dégaze en ouvrant le robinet, ampoule tête en bas",
            "On ouvre le robinet sans ôter le bouchon pour recueillir la phase inférieure",
            r"Deux extractions avec $10\ \mathrm{mL}$ de cyclohexane chacune récupèrent plus de colorant qu'une seule avec $20\ \mathrm{mL}$",
            "On peut jeter la phase supérieure dès la fin de la décantation",
            r"Le cyclohexane convient : il n'est pas miscible avec l'eau et le $\beta$-carotène y est très soluble",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Dégazage** : l'agitation fait monter la pression ; on l'évacue ampoule tête en bas, robinet ouvert : juste.
2. **Bouchon** : bouchon en place, l'air n'entre pas et le liquide s'écoule mal ; on l'ôte avant d'ouvrir le robinet : faux.
3. **Deux extractions** : deux petits volumes successifs récupèrent davantage d'espèce qu'un seul grand : juste.
4. **Aucune phase jetée** : la phase supérieure (cyclohexane, $d = 0{,}78$) contient justement le colorant : faux.
5. **Solvant** : non miscible et bon solvant du $\beta$-carotène, apolaire : juste (figure).

::: resultat
Justes : le dégazage tête en bas, les deux extractions successives et le choix du cyclohexane.
:::

::: attention Erreur fréquente
Jeter une phase avant de l'avoir identifiée : ici, c'est la phase supérieure, orangée, qui contient le colorant extrait.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : extraction et savons
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Quelle phase est aqueuse ?",
        "partie": _P[3],
        "enonce": r"Après une extraction, l'ampoule contient deux phases (figure), mais on a oublié la densité du solvant. Pour savoir quelle phase est aqueuse, on :",
        "figure": "c1_enonce",
        "choix": [
            "ajoute quelques gouttes d'eau et observe la phase qu'elles rejoignent",
            "considère que la phase aqueuse est toujours en dessous",
            "considère que la phase la plus colorée est la phase aqueuse",
            "agite de nouveau l'ampoule et attend",
        ],
        "bonne": 0,
        "explication": r"""1. **Ce qu'on cherche** : la phase aqueuse peut être au-dessus ou en dessous, selon la densité du solvant.
2. **Le test** : quelques gouttes d'eau se mêlent à la phase aqueuse et traversent la phase organique sans s'y mélanger.
3. **Lecture** : la phase que rejoignent les gouttes est la phase aqueuse (figure).

::: resultat
On **ajoute quelques gouttes d'eau** et l'on observe la phase qu'elles rejoignent.
:::

::: attention Erreur fréquente
Supposer que l'eau est toujours en bas : avec un solvant moins dense que l'eau, la phase aqueuse est en dessous, mais avec un solvant plus dense, elle est au-dessus.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "La queue du savon",
        "partie": _P[4],
        "enonce": r"Dans l'ion carboxylate d'un savon, la longue chaîne carbonée est hydrophile.",
        "reponse": False,
        "explication": r"""1. **La chaîne carbonée** : formée de C et de H, elle est apolaire : elle a de l'affinité pour les corps gras.
2. **La tête** $-\ce{COO-}$ : chargée, c'est elle qui est hydrophile.
3. **Bilan** : la queue est **lipophile** (hydrophobe), la tête hydrophile : l'ion est amphiphile (figure).

::: resultat
Faux : la chaîne carbonée est **lipophile** ; seule la tête $-\ce{COO-}$ est hydrophile.
:::

::: attention Erreur fréquente
Inverser les rôles : « hydrophile » signifie « qui aime l'eau » ; une chaîne apolaire n'aime pas l'eau.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "L'ampoule à décanter",
        "partie": _P[3],
        "enonce": r"Remettre dans l'ordre les étapes d'une extraction liquide-liquide avec une ampoule à décanter.",
        "etapes": [
            "Verser la solution aqueuse, robinet fermé, puis le solvant extracteur",
            "Boucher et agiter vigoureusement",
            "Dégazer : ampoule tête en bas, ouvrir le robinet",
            "Laisser décanter, ampoule posée sur son support",
            "Ôter le bouchon, puis recueillir la phase inférieure par le robinet",
        ],
        "explication": r"""1. **Remplir** : robinet fermé, la solution aqueuse puis le solvant.
2. **Agiter** : bouchon en place, pour mettre en contact les deux liquides.
3. **Dégazer** : tête en bas, robinet ouvert, pour libérer la pression.
4. **Décanter** : sur le support, les phases se séparent, la moins dense au-dessus.
5. **Séparer** : bouchon ôté, on recueille la phase inférieure par le robinet (figure).

::: resultat
Verser, boucher et agiter, dégazer, laisser décanter, ôter le bouchon et recueillir la phase inférieure.
:::

::: attention Erreur fréquente
Oublier de dégazer : la pression monte pendant l'agitation et peut faire sauter le bouchon.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Un tensioactif des shampooings",
        "partie": _P[4],
        "enonce": r"L'ion dodécylsulfate $\ce{C12H25OSO3-}$, présent dans les shampooings, est représenté sur la figure. Cet ion est :",
        "figure": "c4_enonce",
        "choix": [
            "amphiphile : la partie 1, chargée, est hydrophile ; la partie 2, chaîne carbonée, est lipophile",
            "hydrophile dans son ensemble, puisqu'il porte une charge",
            "lipophile dans son ensemble, puisque sa chaîne carbonée est longue",
            "amphiphile : la partie 1 est lipophile, la partie 2 est hydrophile",
        ],
        "bonne": 0,
        "explication": r"""1. **Partie 1** : le groupe $-\ce{OSO3-}$ est chargé : il a de l'affinité pour l'eau, il est hydrophile.
2. **Partie 2** : la chaîne de $12$ atomes de carbone est apolaire : elle est lipophile.
3. **Conclusion** : une partie hydrophile et une partie lipophile : l'ion est amphiphile, comme un ion carboxylate de savon (figure).

::: resultat
L'ion est **amphiphile** : tête chargée hydrophile (1), queue carbonée lipophile (2).
:::

::: attention Erreur fréquente
Classer l'ion d'après une seule de ses parties : c'est justement la présence des deux parties opposées qui en fait un tensioactif.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le savon à l'oléate",
        "partie": _P[4],
        "enonce": r"Un savon liquide contient des ions oléate $\ce{C17H33COO-}$. On s'en sert pour laver une poêle grasse. Quelles affirmations sont justes ?",
        "choix": [
            "Les ions oléate sont amphiphiles",
            "Dans une micelle, les têtes $-\\ce{COO-}$ sont tournées vers la gouttelette d'huile",
            "Les micelles, dispersées dans l'eau, sont emportées par l'eau de rinçage",
            r"Dans une eau dure, les ions calcium précipitent avec les ions oléate : le savon lave moins bien",
            "Le savon transforme la graisse en ions solubles dans l'eau",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Amphiphile** : tête $-\ce{COO-}$ hydrophile, longue queue carbonée lipophile : juste.
2. **Micelle** : les queues plongent dans la graisse et les têtes restent au contact de l'eau ; tournées vers l'huile : faux.
3. **Rinçage** : les micelles, entourées de têtes chargées, sont dispersées et emportées par l'eau : juste.
4. **Eau dure** : les ions $\ce{Ca^2+}$ forment avec les ions oléate un dépôt insoluble : juste.
5. **Graisse** : elle n'est pas transformée, seulement enfermée au cœur des micelles : faux (figure).

::: resultat
Justes : les ions oléate sont amphiphiles ; les micelles sont emportées au rinçage ; l'eau dure réduit l'efficacité du savon.
:::

::: attention Erreur fréquente
Retourner la micelle : ce sont les queues lipophiles qui entourent la graisse ; les têtes hydrophiles forment l'enveloppe, côté eau.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Cohésion des solides et dissolution",
        "intro": "Un solide ionique, l'ébullition, les ponts hydrogène, la concentration des ions, la solvatation.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Solubilité et choix d'un solvant",
        "intro": "Qui se ressemble s'assemble, la miscibilité, une solution saturée, la position des phases, une extraction.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Extraction et savons",
        "intro": "Repérer la phase aqueuse, la queue du savon, les étapes de l'extraction, un tensioactif, les micelles.",
        "duree": 8,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
