# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Molécules organiques et spectroscopie infrarouge » (physique-chimie Première, notion 485).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py (formules brutes recomptées depuis les formules
semi-développées, valence de chaque atome, chaîne principale cherchée dans le graphe des carbones, noms reconstruits
par la règle des plus petits numéros, familles déduites du groupe, bandes infrarouges comparées au tableau du cours,
nombres d'onde recalculés).
Parties = sections I à IV du cours (cours_487.txt).
Espèces différentes du cours et des exercices : acide 2-méthylpropanoïque, pentane en équerre, nonane, isomères de
C6H14 et 2-méthylhexane, 3-méthylpentane, hexan-3-one, hexan-2-one, acide hexanoïque, 3-méthylbutanal, pentan-2-ol ;
épreuve : du pentan-1-ol à l'acide pentanoïque.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_485", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 485,
    "titre": "Molécules organiques et spectroscopie infrarouge",
    "parties": [
        "Écrire la formule d’une molécule organique",
        "Nommer les alcanes",
        "Groupes caractéristiques et familles",
        "La spectroscopie infrarouge",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : formules et alcanes
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Formule brute",
        "partie": _P[0],
        "enonce": r"Quelle est la formule brute de l'acide 2-méthylpropanoïque $\ce{CH3-CH(CH3)-COOH}$ ?",
        "choix": [r"$\ce{C4H8O2}$", r"$\ce{C4H7O2}$", r"$\ce{C3H8O2}$", r"$\ce{C4H8O}$"],
        "bonne": 0,
        "explication": r"""1. **Carbones** : $\ce{CH3}$, $\ce{CH}$, $\ce{CH3}$ et le carbone de $\ce{COOH}$ : $4$.
2. **Hydrogènes** : $3 + 1 + 3 + 1 = 8$, sans oublier celui du groupe $-\ce{COOH}$.
3. **Oxygènes** : les $2$ du groupe carboxyle ; dans l'ordre C, H, O : $\ce{C4H8O2}$ (figure).

::: resultat
La formule brute est $\ce{C4H8O2}$.
:::

::: attention Erreur fréquente
Oublier l'hydrogène du groupe $-\ce{COOH}$ ($\ce{C4H7O2}$) : on compte **tous** les hydrogènes, y compris ceux liés à l'oxygène.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Une chaîne en équerre",
        "partie": _P[0],
        "enonce": r"Le squelette carboné de la molécule représentée (figure) est ramifié.",
        "figure": "a2_enonce",
        "reponse": False,
        "explication": r"""1. **Critère** : un squelette est ramifié si un carbone est lié à **trois ou quatre** autres carbones.
2. **Ici** : chaque carbone est lié à un ou deux carbones seulement ; la chaîne fait un coude sur le dessin, c'est tout.
3. **Conclusion** : les $5$ carbones se suivent sans embranchement : chaîne linéaire, c'est le pentane (figure).

::: resultat
Faux : le squelette est **linéaire** ; seul le dessin forme une équerre.
:::

::: attention Erreur fréquente
Juger d'après l'allure du dessin : une formule semi-développée peut être écrite en équerre sans que la chaîne soit ramifiée.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le nonane",
        "partie": _P[1],
        "enonce": r"Le nonane est l'alcane linéaire à $9$ atomes de carbone. Combien d'atomes d'hydrogène contient sa molécule ?",
        "nature": "nombre",
        "reponses": ["20"],
        "acceptees": ["20", "2*9+2"],
        "refusees": ["18", "22", "9", "16", "19"],
        "tolerance": 0,
        "unite": "atomes H",
        "placeholder": "nombre d'atomes",
        "explication": r"""1. **Formule générale** : un alcane a pour formule brute $\ce{C_nH_{2n+2}}$.
2. **Ici** : $n = 9$, donc $2 \times 9 + 2 = 20$ hydrogènes : $\ce{C9H20}$.
3. **Contrôle** : les deux $\ce{CH3}$ des bouts et les sept $\ce{CH2}$ : $2 \times 3 + 7 \times 2 = 20$ (figure).

::: resultat
La molécule de nonane contient $20$ atomes d'hydrogène.
:::

::: attention Erreur fréquente
Écrire $2n = 18$ : les deux carbones des extrémités portent chacun un hydrogène de plus, d'où le « $+ 2$ ».
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Nommer des alcanes",
        "partie": _P[1],
        "enonce": r"Associer chaque formule semi-développée à son nom.",
        "gauche": [
            r"$\ce{CH3-C(CH3)2-CH2-CH3}$",
            r"$\ce{CH3-CH(CH3)-CH(CH3)-CH3}$",
            r"$\ce{CH3-CH2-CH2-CH2-CH2-CH3}$",
            r"$\ce{CH3-CH(CH3)-CH2-CH2-CH2-CH3}$",
        ],
        "droite": ["2,2-diméthylbutane", "2,3-diméthylbutane", "hexane", "2-méthylhexane"],
        "explication": r"""1. **$\ce{CH3-C(CH3)2-CH2-CH3}$** : chaîne principale de $4$ carbones, deux méthyl sur le carbone $2$ : 2,2-diméthylbutane.
2. **$\ce{CH3-CH(CH3)-CH(CH3)-CH3}$** : $4$ carbones, un méthyl sur le carbone $2$ et un sur le carbone $3$ : 2,3-diméthylbutane.
3. **Six carbones en ligne** : hexane.
4. **$\ce{CH3-CH(CH3)-(CH2)3-CH3}$** : chaîne de $6$ carbones, méthyl sur le carbone $2$ en numérotant depuis la gauche : 2-méthylhexane (figure).

::: resultat
2,2-diméthylbutane ; 2,3-diméthylbutane ; hexane ; 2-méthylhexane.
:::

::: attention Erreur fréquente
Numéroter depuis le mauvais bout (« 5-méthylhexane ») : on numérote de façon que les groupes alkyle portent les **plus petits** numéros.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "La chaîne la plus longue",
        "partie": _P[1],
        "enonce": r"On considère l'alcane représenté sur la figure. Quelles affirmations sont justes ?",
        "figure": "a5_enonce",
        "choix": [
            r"Sa chaîne principale compte $5$ carbones",
            "Il s'appelle 2-éthylbutane",
            "Il s'appelle 3-méthylpentane",
            r"Sa formule brute est $\ce{C6H14}$",
            "Son squelette carboné est linéaire",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Chaîne principale** : en passant par la branche verticale, on enchaîne $5$ carbones ; la ligne horizontale n'en compte que $4$ : juste pour $5$.
2. **Nom** : pentane portant un méthyl ; numéroté d'un bout ou de l'autre, il est sur le carbone $3$ : 3-méthylpentane, juste ; « 2-éthylbutane » repose sur une chaîne trop courte : faux.
3. **Formule brute** : $6$ carbones et $3 + 1 + 2 + 3 + 2 + 3 = 14$ hydrogènes : $\ce{C6H14}$, juste.
4. **Squelette** : le carbone central est lié à trois carbones : ramifié, pas linéaire : faux (figure).

::: resultat
Justes : chaîne principale de $5$ carbones, nom 3-méthylpentane, formule brute $\ce{C6H14}$.
:::

::: attention Erreur fréquente
Prendre la ligne horizontale du dessin pour la chaîne principale : il faut chercher la chaîne **la plus longue**, même si elle fait un coude.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : alcanes et familles
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Reconnaître une famille",
        "partie": _P[2],
        "enonce": r"À quelle famille appartient l'hexan-3-one $\ce{CH3-CH2-CO-CH2-CH2-CH3}$ ?",
        "choix": ["cétone", "aldéhyde", "alcool", "acide carboxylique"],
        "bonne": 0,
        "explication": r"""1. **Groupe** : $\ce{CO}$ au milieu de la chaîne : un groupe carbonyle $\ce{C=O}$.
2. **Position** : son carbone est lié à deux autres carbones : il est à l'intérieur de la chaîne.
3. **Famille** : carbonyle à l'intérieur de la chaîne : cétone, d'où la terminaison « -one » (figure).

::: resultat
L'hexan-3-one est une **cétone**.
:::

::: attention Erreur fréquente
Répondre « aldéhyde » dès qu'on voit $\ce{C=O}$ : un aldéhyde a son carbonyle en bout de chaîne, le carbone portant un hydrogène ($-\ce{CHO}$).
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Deux isomères",
        "partie": _P[1],
        "enonce": r"Le 2,3-diméthylbutane $\ce{CH3-CH(CH3)-CH(CH3)-CH3}$ et l'hexane sont des isomères.",
        "reponse": True,
        "explication": r"""1. **2,3-diméthylbutane** : $4 + 2 = 6$ carbones et $3 + 1 + 3 + 1 + 3 + 3 = 14$ hydrogènes : $\ce{C6H14}$.
2. **Hexane** : alcane linéaire à $6$ carbones : $\ce{C6H14}$.
3. **Conclusion** : même formule brute, enchaînements différents (l'un ramifié, l'autre linéaire) : ce sont des isomères (figure).

::: resultat
Vrai : même formule brute $\ce{C6H14}$, formules semi-développées différentes.
:::

::: attention Erreur fréquente
Croire que des isomères ont le même nom de base : le nom suit la chaîne principale, qui n'a pas la même longueur dans les deux molécules.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "L'acide hexanoïque",
        "partie": _P[2],
        "enonce": r"L'acide hexanoïque, à l'odeur de chèvre, est l'acide carboxylique à chaîne linéaire de $6$ carbones. Combien sa molécule compte-t-elle d'atomes d'hydrogène ?",
        "nature": "nombre",
        "reponses": ["12"],
        "acceptees": ["12", "3+4*2+1"],
        "refusees": ["11", "13", "14", "10"],
        "tolerance": 0,
        "unite": "atomes H",
        "placeholder": "nombre d'atomes",
        "explication": r"""1. **Formule** : « hex- » : $6$ carbones, dont celui du groupe $-\ce{COOH}$ en bout de chaîne : $\ce{CH3-CH2-CH2-CH2-CH2-COOH}$.
2. **Hydrogènes** : $3$ pour $\ce{CH3}$, $4 \times 2 = 8$ pour les $\ce{CH2}$, $1$ pour $\ce{COOH}$ : $3 + 8 + 1 = 12$.
3. **Formule brute** : $\ce{C6H12O2}$ (figure).

::: resultat
La molécule compte $12$ atomes d'hydrogène : $\ce{C6H12O2}$.
:::

::: attention Erreur fréquente
Ajouter un sixième carbone en plus du groupe $-\ce{COOH}$ : le carbone du groupe carboxyle fait partie des $6$ carbones de la chaîne.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Nommer un aldéhyde ramifié",
        "partie": _P[2],
        "enonce": r"On veut nommer $\ce{CH3-CH(CH3)-CH2-CHO}$. Remettre les étapes dans l'ordre.",
        "etapes": [
            r"Repérer le groupe $-\ce{CHO}$ : la molécule est un aldéhyde",
            "Choisir la chaîne la plus longue contenant le carbone du groupe : 4 carbones",
            r"Numéroter à partir du carbone du groupe $-\ce{CHO}$, qui porte le numéro 1",
            "Situer le groupe méthyl : sur le carbone 3",
            "Écrire le nom : 3-méthylbutanal",
        ],
        "explication": r"""1. **Famille** : groupe $-\ce{CHO}$ en bout de chaîne : aldéhyde, terminaison « -al ».
2. **Chaîne principale** : $4$ carbones, celui du groupe compris : « butan- ».
3. **Numérotation** : le carbone du groupe $-\ce{CHO}$ est le carbone $1$.
4. **Groupe alkyle** : le méthyl est alors sur le carbone $3$.
5. **Nom** : 3-méthylbutanal (figure).

::: resultat
Famille, chaîne principale, numérotation depuis $-\ce{CHO}$, position du méthyl, puis le nom : **3-méthylbutanal**.
:::

::: attention Erreur fréquente
Numéroter depuis l'autre bout pour donner au méthyl le numéro $2$ : pour un aldéhyde, le carbone du groupe est toujours le carbone $1$.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le pentan-2-ol",
        "partie": _P[2],
        "enonce": r"On considère le pentan-2-ol $\ce{CH3-CH(OH)-CH2-CH2-CH3}$. Quelles affirmations sont justes ?",
        "choix": [
            r"C'est un alcool : il porte un groupe hydroxyle $-\ce{OH}$",
            "En numérotant depuis la droite, on doit l'appeler pentan-4-ol",
            r"Sa formule brute est $\ce{C5H12O}$",
            r"Il est isomère de la pentan-2-one $\ce{CH3-CO-CH2-CH2-CH3}$",
            r"Il est isomère du pentan-1-ol $\ce{CH3-CH2-CH2-CH2-CH2-OH}$",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Famille** : groupe $-\ce{OH}$ porté par un carbone lié seulement à des C et des H : alcool : juste.
2. **Numéro** : on choisit le plus petit numéro pour le carbone du groupe : $2$ et non $4$ : faux.
3. **Formule brute** : $5$ carbones, $3 + 1 + 1 + 2 + 2 + 3 = 12$ hydrogènes, $1$ oxygène : $\ce{C5H12O}$ : juste.
4. **Pentan-2-one** : $\ce{C5H10O}$, deux hydrogènes de moins : pas isomère : faux.
5. **Pentan-1-ol** : $\ce{C5H12O}$ aussi, groupe placé autrement : isomère : juste (figure).

::: resultat
Justes : c'est un alcool, de formule $\ce{C5H12O}$, isomère du pentan-1-ol.
:::

::: attention Erreur fréquente
Déclarer isomères deux molécules au même squelette sans recompter les hydrogènes : la cétone en a deux de moins que l'alcool.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : familles et infrarouge
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La bande C=O",
        "partie": _P[3],
        "enonce": r"Dans un spectre infrarouge, la liaison C=O se repère par :",
        "choix": [
            r"une bande fine et très intense entre $1\,650$ et $1\,750\ \mathrm{cm^{-1}}$",
            r"une bande large et forte entre $3\,200$ et $3\,400\ \mathrm{cm^{-1}}$",
            r"une bande moyenne entre $2\,800$ et $3\,100\ \mathrm{cm^{-1}}$",
            r"une bande forte entre $1\,000$ et $1\,300\ \mathrm{cm^{-1}}$",
        ],
        "bonne": 0,
        "explication": r"""1. **Tableau de référence** : C=O absorbe entre $1\,650$ et $1\,750\ \mathrm{cm^{-1}}$.
2. **Allure** : la bande est fine et très intense, facile à repérer.
3. **Les autres domaines** : O–H d'alcool ($3\,200$–$3\,400$, large), C–H ($2\,800$–$3\,100$), C–O ($1\,000$–$1\,300$) (figure).

::: resultat
C=O : bande **fine et très intense** entre $1\,650$ et $1\,750\ \mathrm{cm^{-1}}$.
:::

::: attention Erreur fréquente
Confondre C=O et C–O : la double liaison, plus forte, absorbe à un nombre d'onde plus grand ($\approx 1\,700$ contre $\approx 1\,100\ \mathrm{cm^{-1}}$).
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Aldéhyde ou cétone ?",
        "partie": _P[2],
        "enonce": r"L'hexan-2-one $\ce{CH3-CO-CH2-CH2-CH2-CH3}$ est un aldéhyde, puisqu'elle contient un groupe carbonyle.",
        "reponse": False,
        "explication": r"""1. **Groupe carbonyle** : il est bien présent, mais aldéhydes et cétones en ont tous deux un.
2. **Position** : le carbone du $\ce{C=O}$ est lié à deux carbones : il est à l'intérieur de la chaîne.
3. **Famille** : c'est une cétone ; un aldéhyde aurait un groupe $-\ce{CHO}$ en bout de chaîne (figure).

::: resultat
Faux : l'hexan-2-one est une **cétone**.
:::

::: attention Erreur fréquente
Se fier au seul groupe carbonyle : c'est la position du carbone du groupe (bout de chaîne ou intérieur) qui distingue aldéhyde et cétone.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Du micromètre au nombre d'onde",
        "partie": _P[3],
        "enonce": r"Une liaison absorbe un rayonnement infrarouge de longueur d'onde $\lambda = 3{,}45\ \mathrm{\mu m}$. Calculer le nombre d'onde $\sigma$ correspondant, en $\mathrm{cm^{-1}}$ (arrondi à l'unité). Rappel : $1\ \mathrm{\mu m} = 10^{-4}\ \mathrm{cm}$.",
        "nature": "nombre",
        "reponses": ["2899"],
        "acceptees": ["2899", "2898,6", "10000/3,45", "1/0,000345"],
        "refusees": ["0,29", "290", "3450", "28986", "2,899"],
        "tolerance": 1,
        "unite": "cm⁻¹",
        "placeholder": "nombre d'onde",
        "explication": r"""1. **Conversion** : $\lambda = 3{,}45\ \mathrm{\mu m} = 3{,}45 \times 10^{-4}\ \mathrm{cm}$.
2. **Nombre d'onde** : $\sigma = \dfrac{1}{\lambda} = \dfrac{1}{3{,}45 \times 10^{-4}} \approx 2\,899\ \mathrm{cm^{-1}}$.
3. **Interprétation** : cette valeur tombe dans le domaine $2\,800$–$3\,100\ \mathrm{cm^{-1}}$ des liaisons C–H (figure).

::: resultat
$\sigma \approx 2\,899\ \mathrm{cm^{-1}}$ : zone des liaisons C–H.
:::

::: attention Erreur fréquente
Garder $\lambda$ en micromètres ($1 / 3{,}45 \approx 0{,}29$) : le nombre d'onde s'exprime en $\mathrm{cm^{-1}}$, il faut convertir $\lambda$ en centimètres.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Lire un spectre",
        "partie": _P[3],
        "enonce": r"Voici le spectre infrarouge d'une espèce organique sèche, formée de C, H et O (figure). À quelle famille appartient-elle ?",
        "figure": "c4_enonce",
        "choix": ["alcool", "cétone", "acide carboxylique", "aldéhyde"],
        "bonne": 0,
        "explication": r"""1. **Bande large vers $3\,320\ \mathrm{cm^{-1}}$** : O–H d'un alcool ($3\,200$ à $3\,400$, large et forte).
2. **Vers $1\,700\ \mathrm{cm^{-1}}$** : aucune bande : pas de C=O, ce qui écarte cétone, aldéhyde et acide.
3. **Autres bandes** : C–H vers $2\,900$ et C–O vers $1\,050\ \mathrm{cm^{-1}}$, compatibles avec un alcool (figure).

::: resultat
L'espèce est un **alcool**.
:::

::: attention Erreur fréquente
Conclure « acide carboxylique » dès qu'il y a une bande O–H : un acide a aussi une bande C=O fine et intense vers $1\,700\ \mathrm{cm^{-1}}$, absente ici.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Comparer deux spectres",
        "partie": _P[3],
        "enonce": r"On oxyde un alcool A en une espèce B. La figure donne leurs spectres infrarouges. Quelles affirmations sont justes ?",
        "figure": "c5_enonce",
        "choix": [
            r"La bande large vers $3\,300\ \mathrm{cm^{-1}}$ du spectre A révèle la liaison O–H de l'alcool",
            "Le spectre B ne révèle aucune liaison O–H",
            r"La bande fine et intense vers $1\,720\ \mathrm{cm^{-1}}$ du spectre B révèle une liaison C=O",
            "B est un acide carboxylique : un groupe carboxyle est apparu",
            r"Les bandes situées sous $1\,500\ \mathrm{cm^{-1}}$ suffisent à identifier les familles",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Spectre A** : bande large et forte vers $3\,300\ \mathrm{cm^{-1}}$ : O–H d'alcool : juste.
2. **Spectre B, O–H** : une bande très large de $2\,500$ à $3\,200\ \mathrm{cm^{-1}}$ est présente : O–H d'acide : « aucune liaison O–H » est faux.
3. **Spectre B, C=O** : bande fine et intense vers $1\,720\ \mathrm{cm^{-1}}$ : juste.
4. **Bilan** : O–H d'acide et C=O sur le même carbone : groupe carboxyle, B est un acide : juste.
5. **Empreinte digitale** : sous $1\,500\ \mathrm{cm^{-1}}$, les bandes sont nombreuses et difficiles à attribuer : faux (figure).

::: resultat
Justes : O–H d'alcool dans A ; C=O dans B ; B est un acide carboxylique.
:::

::: attention Erreur fréquente
Ne pas reconnaître la bande O–H d'un acide parce qu'elle ne ressemble pas à celle d'un alcool : elle est **très large**, de $2\,500$ à $3\,200\ \mathrm{cm^{-1}}$, et recouvre les bandes C–H.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Formules et noms des alcanes",
        "intro": "Une formule brute, une chaîne en équerre, la formule des alcanes, nommer des alcanes, la chaîne la plus longue.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Alcanes, groupes caractéristiques et familles",
        "intro": "Reconnaître une famille, des isomères, un acide, nommer un aldéhyde, un alcool à cinq carbones.",
        "duree": 8,
        "parties": _P[1:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Familles et spectroscopie infrarouge",
        "intro": "La bande C=O, aldéhyde ou cétone, le nombre d'onde, lire un spectre, comparer deux spectres.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
