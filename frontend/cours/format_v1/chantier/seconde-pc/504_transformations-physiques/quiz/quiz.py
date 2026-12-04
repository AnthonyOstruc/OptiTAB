# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Transformations physiques » (physique-chimie Seconde, notion 504).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py.
Parties = sections I à VII du cours (cours_506.txt) ; quiz _P[0:3], _P[3:5], _P[5:7].
Données différentes du cours, des exercices et de la fiche : mercure d'un thermomètre ; paraffine d'une bougie ;
boules antimites, chocolat, canette, cire ; bloc de glace de 750 mL ; plomb, diiode, éthanol, diazote, soufre ;
cruche en terre poreuse ; bronze dans un moule ; 2,0 kg d'aluminium (3,97e5 J/kg) ; hammam 6,78e6 J ; gallium
(40 g, 3,2e3 J) ; courbe de chauffage de 200 g d'acide éthanoïque (paliers 17 et 118 °C, 38 et 80 kJ) ; vinaigre ;
programme des durées de paliers (P = 250 W).
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_504", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 504,
    "titre": "Transformations physiques",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : états, changements d'état, équations
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Un métal liquide",
        "partie": _P[0],
        "enonce": r"Dans un ancien thermomètre, le mercure est liquide à température ambiante. Comment sont ses entités, des atomes de mercure ?",
        "choix": [
            "rapprochées et désordonnées",
            "rapprochées et ordonnées",
            "éloignées et désordonnées",
            "éloignées et ordonnées",
        ],
        "bonne": 0,
        "explication": r"""1. **L'état** : le mercure du thermomètre est liquide ; il a un volume propre mais prend la forme du tube.
2. **Le modèle du liquide** : les entités sont au contact les unes des autres, mais sans ordre ; elles glissent les unes sur les autres (figure).
3. **Comparer** : rapprochées et ordonnées, c'est le solide ; éloignées et désordonnées, c'est le gaz.

::: resultat
Les entités du mercure liquide, ses atomes, sont rapprochées et désordonnées.
:::

::: attention Erreur fréquente
Croire qu'un métal est forcément ordonné : c'est vrai à l'état solide ; le mercure, liquide à température ambiante, a des atomes en désordre.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Les mêmes entités",
        "partie": _P[0],
        "enonce": r"Dans la paraffine solide d'une bougie, les molécules sont ordonnées ; dans la paraffine fondue, ce sont d'autres molécules, plus petites et plus mobiles.",
        "reponse": False,
        "explication": r"""1. **Le solide** : dans la paraffine solide, les molécules sont rapprochées et ordonnées ; elles vibrent sur place.
2. **Le liquide** : dans la paraffine fondue, ce sont **les mêmes** molécules, toujours rapprochées, mais désordonnées et plus mobiles (figure).
3. **Conclure** : un changement d'état ne modifie pas les entités, seulement leur disposition et leur mouvement.

::: resultat
Faux : les molécules sont les mêmes ; seuls leur ordre et leur mouvement changent.
:::

::: attention Erreur fréquente
Penser que les molécules changent de taille ou de nature en fondant : si c'était le cas, ce serait une transformation chimique.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Nommer des changements d'état",
        "partie": _P[1],
        "enonce": r"Associer chaque situation au changement d'état qu'elle illustre.",
        "gauche": [
            "des boules antimites qui rapetissent dans une armoire",
            "du chocolat fondu qui durcit au réfrigérateur",
            "des gouttes qui apparaissent sur une canette sortie du réfrigérateur",
            "la cire d'une bougie qui coule près de la flamme",
        ],
        "droite": ["sublimation", "solidification", "liquéfaction", "fusion"],
        "explication": r"""1. **Repérer les états** : antimites solide → gaz ; chocolat liquide → solide ; vapeur d'eau de l'air gaz → liquide sur la canette froide ; cire solide → liquide (figure).
2. **Nommer** : solide → gaz, sublimation ; liquide → solide, solidification ; gaz → liquide, liquéfaction ; solide → liquide, fusion.
3. **Vérifier** : dans chaque cas, l'espèce reste la même ; ce sont des transformations physiques.

::: resultat
Antimites → sublimation ; chocolat → solidification ; canette → liquéfaction ; cire → fusion.
:::

::: attention Erreur fréquente
Croire que les gouttes sur la canette viennent de la boisson : elles viennent de la vapeur d'eau de l'air, qui se liquéfie au contact de la paroi froide.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La masse se conserve",
        "partie": _P[2],
        "enonce": r"On démoule un bloc de glace de $750$ mL, qui fond entièrement. Quel volume d'eau liquide obtient-on, en mL ? Données : masse volumique de la glace $0{,}92$ g/mL ; de l'eau liquide $1{,}00$ g/mL.",
        "nature": "nombre",
        "reponses": ["690"],
        "acceptees": ["690", "690,0"],
        "refusees": ["750", "815", "0,69", "60"],
        "tolerance": 1,
        "unite": "mL",
        "placeholder": "volume",
        "explication": r"""1. **La masse de glace** : $m = 0{,}92 \times 750 = 690$ g.
2. **La masse se conserve** : la fusion ne change pas les molécules ; l'eau liquide a aussi une masse de $690$ g (figure).
3. **Le volume d'eau** : $V = \dfrac{690}{1{,}00} = 690$ mL : le volume diminue, la masse reste la même.

::: resultat
On obtient $690$ mL d'eau liquide.
:::

::: attention Erreur fréquente
Croire que le volume se conserve et répondre $750$ mL : c'est la masse qui se conserve lors d'un changement d'état, pas le volume.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Des équations de changement d'état",
        "partie": _P[2],
        "enonce": r"Cocher les équations qui traduisent correctement le changement d'état indiqué.",
        "choix": [
            r"solidification du plomb fondu : $\mathrm{Pb(l) \rightarrow Pb(s)}$",
            r"sublimation du diiode : $\mathrm{I_2(s) \rightarrow I_2(g)}$",
            r"vaporisation de l'éthanol : $\mathrm{C_2H_6O(l) \rightarrow CO_2(g) + H_2O(g)}$",
            r"liquéfaction du diazote : $\mathrm{N_2(g) \rightarrow N_2(s)}$",
            r"fusion du soufre : $\mathrm{S(s) \rightarrow S(l)}$",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **La même formule des deux côtés** : un changement d'état conserve l'espèce. Pour l'éthanol, l'équation proposée fait apparaître $\mathrm{CO_2}$ et $\mathrm{H_2O}$ : c'est une combustion, une transformation chimique (faux) ; la vaporisation s'écrit $\mathrm{C_2H_6O(l) \rightarrow C_2H_6O(g)}$ (figure).
2. **Les bons états** : solidification $(l) \rightarrow (s)$ pour le plomb (vrai) ; sublimation $(s) \rightarrow (g)$ pour le diiode (vrai) ; fusion $(s) \rightarrow (l)$ pour le soufre (vrai).
3. **Le diazote** : une liquéfaction mène à l'état liquide : $\mathrm{N_2(g) \rightarrow N_2(l)}$ ; l'équation proposée, qui aboutit au solide, décrit une condensation (faux).

::: resultat
Vraies : $\mathrm{Pb(l) \rightarrow Pb(s)}$ ; $\mathrm{I_2(s) \rightarrow I_2(g)}$ ; $\mathrm{S(s) \rightarrow S(l)}$.
:::

::: attention Erreur fréquente
Confondre liquéfaction (gaz → liquide) et condensation (gaz → solide) : l'état final, $(l)$ ou $(s)$, fait toute la différence.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : énergie, énergie massique
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La cruche qui rafraîchit",
        "partie": _P[3],
        "enonce": r"Dans les pays chauds, on garde l'eau fraîche dans une cruche en terre poreuse : un peu d'eau traverse la paroi et s'évapore à sa surface. Pourquoi l'eau de la cruche reste-t-elle fraîche ?",
        "choix": [
            "L'évaporation est endothermique : l'eau qui s'évapore prélève de l'énergie à la cruche et à son contenu.",
            "L'évaporation est exothermique : elle cède du froid à la cruche.",
            "La terre cuite produit du froid quand elle est mouillée.",
            "L'eau qui traverse la paroi se solidifie et refroidit la cruche.",
        ],
        "bonne": 0,
        "explication": r"""1. **Le changement d'état** : l'eau passe de l'état liquide à l'état gazeux : c'est une vaporisation, ici lente, une évaporation.
2. **L'énergie** : les molécules s'éloignent, il faut leur fournir de l'énergie : la vaporisation est endothermique (figure).
3. **D'où vient l'énergie** : elle est prélevée à la paroi de la cruche, donc à l'eau qu'elle contient, qui se refroidit.

::: resultat
L'évaporation est endothermique : elle prélève de l'énergie à la cruche et à l'eau qu'elle contient.
:::

::: attention Erreur fréquente
Parler de « froid cédé » : le froid n'est pas une énergie ; un corps se refroidit parce qu'il **perd** de l'énergie.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le métal qui se fige",
        "partie": _P[3],
        "enonce": r"Quand du bronze fondu se solidifie dans un moule, il cède de l'énergie au moule.",
        "reponse": True,
        "explication": r"""1. **Le changement d'état** : le bronze passe de l'état liquide à l'état solide : c'est une solidification.
2. **Les entités** : elles se rapprochent et s'ordonnent ; le métal cède de l'énergie : la solidification est exothermique (figure).
3. **Conclure** : cette énergie est reçue par le moule, qui s'échauffe.

::: resultat
Vrai : la solidification est exothermique ; le bronze cède de l'énergie au moule.
:::

::: attention Erreur fréquente
Penser qu'une transformation à haute température est forcément endothermique : la solidification du bronze, vers $900$ °C, est exothermique.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Fondre de l'aluminium",
        "partie": _P[4],
        "enonce": r"Pour recycler des canettes, on fait fondre $2{,}0$ kg d'aluminium déjà porté à sa température de fusion, $660$ °C. Quelle énergie faut-il lui fournir, en kilojoules ? Donnée : énergie massique de fusion de l'aluminium $L_{\text{fus}} = 3{,}97 \times 10^{5}$ J/kg.",
        "nature": "nombre",
        "reponses": ["794"],
        "acceptees": ["794", "790", "7,94×10^2"],
        "refusees": ["794000", "199", "0,794", "397"],
        "tolerance": 5,
        "unite": "kJ",
        "placeholder": "énergie",
        "explication": r"""1. **La relation** : $Q = m \times L_{\text{fus}}$, avec $m = 2{,}0$ kg, déjà en kilogrammes.
2. **Calculer** : $Q = 2{,}0 \times 3{,}97 \times 10^{5} = 7{,}94 \times 10^{5}$ J (figure).
3. **Convertir** : $1$ kJ $= 10^{3}$ J, donc $Q = 794$ kJ, reçus par l'aluminium (fusion endothermique).

::: resultat
Il faut fournir $Q = 794$ kJ à l'aluminium.
:::

::: attention Erreur fréquente
Oublier de convertir les joules en kilojoules : on écrirait $794\,000$ kJ, mille fois trop.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "La vapeur d'un hammam",
        "partie": _P[4],
        "enonce": r"Le générateur de vapeur d'un hammam fournit $6{,}78 \times 10^{6}$ J à de l'eau qui bout, à $100$ °C. Remettre dans l'ordre les étapes du calcul de la masse d'eau vaporisée.",
        "etapes": [
            "Nommer le changement d'état : vaporisation de l'eau",
            r"Choisir l'énergie massique : $L_{\text{vap}} = 2{,}26 \times 10^{6}$ J/kg",
            r"Exprimer la masse : $m = Q / L_{\text{vap}}$",
            r"Calculer : $m = 3{,}00$ kg",
            "Contrôler : quelques kilogrammes d'eau, un résultat plausible",
        ],
        "explication": r"""1. **Nommer et choisir** : l'eau bout, elle se vaporise ; on prend donc $L_{\text{vap}}$, et non $L_{\text{fus}}$.
2. **Isoler et calculer** : $m = \dfrac{Q}{L_{\text{vap}}} = \dfrac{6{,}78 \times 10^{6}}{2{,}26 \times 10^{6}} = 3{,}00$ kg (figure).
3. **Contrôler** : $3{,}00$ kg d'eau, soit $3$ L, pour remplir de vapeur une salle de hammam : c'est plausible.

::: resultat
Nommer, choisir $L_{\text{vap}}$, exprimer $m = Q / L_{\text{vap}}$, calculer $3{,}00$ kg, contrôler.
:::

::: attention Erreur fréquente
Utiliser $L_{\text{fus}}$ : on trouverait $20{,}3$ kg ; l'énergie massique doit correspondre au changement d'état réellement observé.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le métal qui fond dans la main",
        "partie": _P[4],
        "enonce": r"Le gallium est un métal qui fond à $29{,}8$ °C : il fond dans la main. On mesure qu'il faut $3{,}2 \times 10^{3}$ J pour faire fondre $40$ g de gallium à cette température. Donnée : $L_{\text{fus}}$(glace) $= 3{,}34 \times 10^{5}$ J/kg. Cocher les affirmations vraies.",
        "choix": [
            r"L'énergie massique de fusion du gallium vaut $8{,}0 \times 10^{4}$ J/kg.",
            "En gardant la masse en grammes, on trouverait $80$ J/kg, une valeur mille fois trop petite.",
            "Faire fondre $40$ g de glace demanderait moins d'énergie que $40$ g de gallium.",
            r"Quand ces $40$ g de gallium se solidifient, ils cèdent $3{,}2 \times 10^{3}$ J.",
            "La fusion du gallium est exothermique, puisqu'elle se produit à basse température.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **L'énergie massique** : $L = \dfrac{Q}{m} = \dfrac{3{,}2 \times 10^{3}}{0{,}040} = 8{,}0 \times 10^{4}$ J/kg (vrai) ; avec $m = 40$, on trouverait $80$ J/kg, mille fois trop peu (vrai).
2. **Comparer avec la glace** : $Q = 0{,}040 \times 3{,}34 \times 10^{5} = 1{,}3 \times 10^{4}$ J, environ quatre fois plus que pour le gallium (faux) (figure).
3. **Le sens des échanges** : la fusion est endothermique, quelle que soit la température (faux) ; la solidification inverse cède la même énergie, $3{,}2 \times 10^{3}$ J (vrai).

::: resultat
Vraies : $L_{\text{fus}} = 8{,}0 \times 10^{4}$ J/kg ; $80$ J/kg en gardant les grammes ; la solidification cède $3{,}2 \times 10^{3}$ J.
:::

::: attention Erreur fréquente
Juger endothermique ou exothermique d'après la température : c'est le sens du changement d'état (entités qui s'éloignent ou se rapprochent) qui compte.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : courbe de chauffage et Python
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Lire un palier",
        "partie": _P[5],
        "enonce": r"On chauffe $200$ g d'acide éthanoïque solide et l'on obtient la courbe de chauffage de la figure. Que se passe-t-il pendant le palier [DE], à $118$ °C ?",
        "figure": "c_courbe",
        "choix": [
            "L'acide bout : il passe de l'état liquide à l'état gazeux, à température constante.",
            "L'acide fond : il passe de l'état solide à l'état liquide.",
            "L'acide ne reçoit plus d'énergie, donc sa température ne varie plus.",
            "L'acide se refroidit, car il cède de l'énergie.",
        ],
        "bonne": 0,
        "explication": r"""1. **Repérer les paliers** : la courbe en présente deux, à $17$ °C ([BC]) puis à $118$ °C ([DE]) (figure).
2. **Identifier** : le premier palier, à la température la plus basse, est la fusion ; le second est l'ébullition, passage de l'état liquide à l'état gazeux.
3. **L'énergie** : pendant le palier, l'acide reçoit toujours de l'énergie (l'abscisse augmente), mais elle sert au changement d'état.

::: resultat
Pendant [DE], l'acide éthanoïque bout : il passe de l'état liquide à l'état gazeux à $118$ °C.
:::

::: attention Erreur fréquente
Penser que le chauffage s'arrête pendant un palier : l'énergie reçue continue d'augmenter ; elle éloigne les molécules au lieu d'élever la température.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Corps pur ou mélange",
        "partie": _P[5],
        "enonce": r"Si l'on chauffait du vinaigre, mélange d'eau et d'acide éthanoïque, on observerait des paliers aussi nets que pour l'acide pur.",
        "reponse": False,
        "explication": r"""1. **Le corps pur** : l'acide éthanoïque pur change d'état à température constante : sa courbe présente des paliers nets.
2. **Le mélange** : pour le vinaigre, la température continue d'évoluer pendant le changement d'état : pas de palier net (figure).
3. **Conclure** : l'absence de palier net permet justement de reconnaître un mélange.

::: resultat
Faux : le vinaigre est un mélange ; sa courbe ne présente pas de palier net.
:::

::: attention Erreur fréquente
Croire que tout liquide bout à température fixe : seul un corps pur change d'état à température constante, sous une pression donnée.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Retrouver une énergie massique",
        "partie": _P[5],
        "enonce": r"À l'aide de la courbe de chauffage des $200$ g d'acide éthanoïque (figure), calculer son énergie massique de vaporisation. Écrire le résultat sous la forme $L_{\text{vap}} = \ldots \times 10^{5}$ J/kg et saisir le nombre qui précède $\times 10^{5}$.",
        "figure": "c_courbe",
        "nature": "nombre",
        "reponses": ["4,0"],
        "acceptees": ["4,0", "4"],
        "refusees": ["8,2", "0,80", "1,9", "4,2"],
        "tolerance": 0.05,
        "unite": "× 10⁵ J/kg",
        "placeholder": "nombre",
        "explication": r"""1. **Lire le palier** : le palier de vaporisation [DE] va de $84$ kJ à $164$ kJ ; l'acide reçoit $Q = 164 - 84 = 80$ kJ $= 8{,}0 \times 10^{4}$ J (figure).
2. **La relation** : $Q = m \times L_{\text{vap}}$, donc $L_{\text{vap}} = \dfrac{Q}{m}$, avec $m = 0{,}200$ kg.
3. **Calculer** : $L_{\text{vap}} = \dfrac{8{,}0 \times 10^{4}}{0{,}200} = 4{,}0 \times 10^{5}$ J/kg.

::: resultat
$L_{\text{vap}} = 4{,}0 \times 10^{5}$ J/kg.
:::

::: attention Erreur fréquente
Prendre l'abscisse de la fin du palier, $164$ kJ, au lieu de sa longueur : on trouverait $8{,}2 \times 10^{5}$ J/kg ; seule l'énergie reçue **pendant** le palier sert à la vaporisation.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "États sur la courbe",
        "partie": _P[5],
        "enonce": r"Sur la courbe de chauffage de l'acide éthanoïque (figure), associer chaque partie de la courbe à ce que contient le récipient.",
        "figure": "c_courbe",
        "gauche": ["partie [AB]", "partie [BC]", "partie [CD]", "partie [DE]"],
        "droite": ["du solide seul", "du solide et du liquide", "du liquide seul", "du liquide et du gaz"],
        "explication": r"""1. **Avant le premier palier** : [AB], la température du solide monte jusqu'à $17$ °C : il n'y a que du solide.
2. **Les paliers** : pendant [BC], l'acide fond : solide et liquide coexistent ; pendant [DE], il bout : liquide et gaz coexistent (figure).
3. **Entre les paliers** : [CD], tout le solide a fondu ; le liquide seul s'échauffe jusqu'à $118$ °C.

::: resultat
[AB] → solide seul ; [BC] → solide et liquide ; [CD] → liquide seul ; [DE] → liquide et gaz.
:::

::: attention Erreur fréquente
Croire que pendant un palier il n'y a qu'un seul état : c'est justement pendant le palier que les deux états coexistent.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "La durée des paliers en Python",
        "partie": _P[6],
        "enonce": r"""On chauffe les $200$ g d'acide éthanoïque avec un réchaud de puissance $P = 250$ W ; la durée d'un palier vaut $t = \dfrac{Q}{P}$. On exécute ce programme.

```python
P = 250
m = 0.20
for L in [1.9e5, 4.0e5]:
    Q = m * L
    t = Q / P
    print(L, round(Q), round(t))
```

Cocher les affirmations vraies.""",
        "choix": [
            "Le programme calcule la durée de chaque palier, en secondes.",
            "Pour la fusion, il affiche une durée de `152` s.",
            "Le palier de vaporisation dure plus de deux fois plus longtemps que celui de fusion.",
            "Avec un réchaud deux fois plus puissant, `P = 500`, les durées affichées doubleraient.",
            "La variable `Q` est la masse d'acide qui change d'état.",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Ce que calcule la boucle** : pour chaque énergie massique `L`, elle calcule l'énergie `Q = m * L` en joules, puis la durée `t = Q / P` en secondes (vrai) ; `Q` est une énergie, pas une masse (faux).
2. **Les affichages** : `190000.0 38000 152` pour la fusion, soit $152$ s (vrai), et `400000.0 80000 320` pour la vaporisation (figure).
3. **Comparer** : $\dfrac{320}{152} = 2{,}1$ : plus de deux fois plus long (vrai). Avec `P = 500`, chaque durée serait divisée par deux, pas doublée (faux).

::: resultat
Vraies : le programme calcule la durée de chaque palier en secondes ; $152$ s pour la fusion ; le palier de vaporisation dure plus de deux fois plus longtemps.
:::

::: attention Erreur fréquente
Croire qu'une puissance plus grande allonge le palier : $t = \dfrac{Q}{P}$ ; plus $P$ est grande, plus l'énergie nécessaire est fournie vite.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "États de la matière et changements d'état",
        "intro": "Modèle microscopique, nom des changements d'état, conservation de la masse et équations.",
        "duree": 7,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Énergie et énergie massique",
        "intro": "Transformations endothermiques ou exothermiques, calculs avec Q = m × L dans les deux sens.",
        "duree": 7,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Courbe de chauffage et Python",
        "intro": "Lire les paliers d'une courbe, en déduire une énergie massique, et un programme qui calcule leur durée.",
        "duree": 7,
        "parties": _P[5:7],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
