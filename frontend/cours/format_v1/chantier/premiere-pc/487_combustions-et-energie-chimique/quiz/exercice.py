# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Combustions et énergie chimique » (notion 487).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Le kérosène d'un avion, modélisé par le dodécane C12H26 (M = 170 g/mol, masse volumique 0,75 kg/L,
E_r = -7 514 kJ/mol, eau formée à l'état de vapeur) ; 3 000 L brûlés par heure de vol ; énergies de liaison du cours ;
mesure au laboratoire : 0,85 g brûlé sous 420 g d'eau qui gagne 12,5 °C. Vérifications : verif_quiz.py.
"""

_CO = "Combustibles et combustions"
_EQ = "Écrire l’équation d’une combustion complète"
_EN = "L’énergie libérée par une combustion"
_LI = "Interprétation microscopique : les énergies de liaison"
_ME = "Mesurer un pouvoir calorifique"
_SO = "Combustions et enjeux de société"

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le kérosène d'un avion",
    "intro": "Une épreuve en 8 questions : comburant, équation, pouvoir calorifique, énergie d'une heure de vol, énergies de liaison, mesure, dioxyde de carbone et biocarburant.",
    "duree": 30,
    "parties": [_CO, _EQ, _EN, _LI, _ME, _SO],
    "contexte": r"""Le **kérosène**, carburant des avions, est modélisé par le dodécane $\ce{C12H26}$, un alcane. Un avion moyen-courrier en brûle environ $3\,000$ L par heure de vol ; ses réacteurs prélèvent dans l'air le dioxygène nécessaire, et la combustion est supposée complète.

Données :
- dodécane : $M = 170\ \mathrm{g\cdot mol^{-1}}$ ; masse volumique $0{,}75$ kg/L ; énergie molaire de combustion $E_r = -7\,514\ \mathrm{kJ\cdot mol^{-1}}$ (eau formée à l'état de vapeur) ;
- $M(\ce{CO2}) = 44{,}0\ \mathrm{g\cdot mol^{-1}}$ ; $c_{\text{eau}} = 4{,}18\ \mathrm{J\cdot g^{-1}\cdot {}^{\circ}C^{-1}}$ ;
- énergies de liaison : voir le tableau de la figure.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Combustible et comburant",
            "partie": _CO,
            "enonce": r"Dans les réacteurs de l'avion, le dioxygène de l'air est le combustible.",
            "reponse": False,
            "explication": r"""1. **Combustible** : l'espèce qui brûle et que l'on embarque comme source d'énergie : le kérosène.
2. **Comburant** : l'espèce qui réagit avec lui, le dioxygène de l'air.
3. **Énergie d'activation** : au démarrage, des étincelles (allumeurs) déclenchent la combustion (figure).

::: resultat
Faux : le dioxygène est le **comburant** ; le combustible est le kérosène.
:::

::: attention Erreur fréquente
Appeler « combustible » tout réactif d'une combustion : le dioxygène est indispensable, mais c'est le comburant.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "L'équation de combustion",
            "partie": _EQ,
            "enonce": r"L'équation de la combustion complète du dodécane, ajustée avec les plus petits nombres entiers, est :",
            "choix": [
                r"$\ce{C12H26 + 37 O2 -> 12 CO2 + 13 H2O}$",
                r"$\ce{2 C12H26 + 37 O2 -> 24 CO2 + 26 H2O}$",
                r"$\ce{2 C12H26 + 25 O2 -> 24 CO2 + 26 H2O}$",
                r"$\ce{C12H26 + 19 O2 -> 12 CO2 + 13 H2O}$",
            ],
            "bonne": 1,
            "explication": r"""1. **Carbone** : $12$ C donnent $12$ $\ce{CO2}$.
2. **Hydrogène** : $26$ H donnent $13$ $\ce{H2O}$.
3. **Oxygène** : à droite, $12 \times 2 + 13 = 37$ atomes, soit $\dfrac{37}{2}$ $\ce{O2}$ ; on multiplie tout par $2$ (figure).

::: resultat
$\ce{2 C12H26 + 37 O2 -> 24 CO2 + 26 H2O}$ : $24$ C, $52$ H et $74$ O de chaque côté.
:::

::: attention Erreur fréquente
Doubler seulement le coefficient du dioxygène : quand on multiplie pour supprimer la fraction, on multiplie **tous** les coefficients.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Le pouvoir calorifique",
            "partie": _EN,
            "enonce": r"Calculer le pouvoir calorifique massique du dodécane, en $\mathrm{MJ\cdot kg^{-1}}$.",
            "nature": "nombre",
            "reponses": ["44,2"],
            "acceptees": ["44,2", "44,20", "7514/170"],
            "refusees": ["-44,2", "7514", "0,0226", "1277", "170"],
            "tolerance": 0.1,
            "unite": "MJ/kg",
            "placeholder": "pouvoir calorifique",
            "explication": r"""1. **Formule** : $PC = \dfrac{|E_r|}{M}$.
2. **Calcul** : $PC = \dfrac{7\,514\ \mathrm{kJ\cdot mol^{-1}}}{170\ \mathrm{g\cdot mol^{-1}}} = 44{,}2\ \mathrm{kJ\cdot g^{-1}}$.
3. **Unité** : $1\ \mathrm{kJ\cdot g^{-1}} = 1\ \mathrm{MJ\cdot kg^{-1}}$ (figure).

::: resultat
$PC \approx 44{,}2\ \mathrm{MJ\cdot kg^{-1}}$.
:::

::: attention Erreur fréquente
Garder le signe moins : le pouvoir calorifique est une énergie libérée, positive ; on divise $|E_r|$.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Une heure de vol",
            "partie": _EN,
            "enonce": r"Calculer l'énergie libérée par la combustion du kérosène brûlé en une heure de vol, en MJ (on pourra utiliser le résultat précédent).",
            "nature": "nombre",
            "reponses": ["99450"],
            "acceptees": ["99450", "99500", "99000", "2250*44,2", "9,945*10^4"],
            "refusees": ["132600", "99,45", "2250", "132,6", "44,2"],
            "tolerance": 500,
            "unite": "MJ",
            "placeholder": "énergie",
            "explication": r"""1. **Masse de kérosène** : $m = \rho V = 0{,}75 \times 3\,000 = 2\,250$ kg.
2. **Énergie** : $Q = m \times PC = 2\,250 \times 44{,}2 = 99\,450$ MJ.
3. **Ordre de grandeur** : $Q \approx 9{,}9 \times 10^4$ MJ, soit environ $27\,600$ kWh, puisque $1$ kWh $= 3{,}6$ MJ (figure).

::: resultat
$Q \approx 9{,}9 \times 10^4$ MJ par heure de vol.
:::

::: attention Erreur fréquente
Multiplier le volume par le pouvoir calorifique ($3\,000 \times 44{,}2$) : le pouvoir calorifique est **massique** ; il faut d'abord la masse, $m = \rho V$.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "multi",
            "niveau": "Entraînement",
            "theme": "Les liaisons du dodécane",
            "partie": _LI,
            "enonce": r"On estime l'énergie molaire de combustion du dodécane gazeux à partir des énergies de liaison de la figure. Quelles affirmations sont justes ?",
            "choix": [
                "Une molécule de dodécane contient 26 liaisons C–H et 11 liaisons C–C",
                "Les liaisons formées sont moins solides que les liaisons rompues",
                "Pour une mole de dodécane, on forme 24 liaisons C=O et 26 liaisons O–H",
                r"L'estimation donne $E_r \approx -7\,500\ \mathrm{kJ\cdot mol^{-1}}$, proche de la valeur des données",
                "La méthode s'applique au kérosène liquide sans aucune correction",
            ],
            "bonnes": [0, 2, 3],
            "explication": r"""1. **Dodécane** : $26$ H, chacun lié à un carbone, et une chaîne de $12$ carbones, donc $11$ liaisons C–C : juste.
2. **Bilan des liaisons** : rompues, $26 \times 415 + 11 \times 348 + 18{,}5 \times 498 = 23\,831$ kJ ; formées, $24 \times 804 + 26 \times 463 = 31\,334$ kJ.
3. **Solidité** : les liaisons formées libèrent plus que ne coûtent les liaisons rompues : elles sont plus solides ; l'affirmation est fausse.
4. **Produits** : $12$ $\ce{CO2}$ et $13$ $\ce{H2O}$ par mole, soit $24$ C=O et $26$ O–H : juste.
5. **Estimation** : $E_r \approx 23\,831 - 31\,334 = -7\,503\ \mathrm{kJ\cdot mol^{-1}}$, proche de $-7\,514$ : juste ; mais la méthode ne vaut qu'en phase gazeuse : l'affirmation sur le kérosène liquide « sans aucune correction » est fausse (figure).

::: resultat
Justes : $26$ C–H et $11$ C–C ; $24$ C=O et $26$ O–H formées ; $E_r \approx -7\,500\ \mathrm{kJ\cdot mol^{-1}}$.
:::

::: attention Erreur fréquente
Oublier que la méthode vaut en phase gazeuse et avec des énergies moyennes : c'est une estimation, pas une valeur exacte.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Une mesure au laboratoire",
            "partie": _ME,
            "enonce": r"Au laboratoire, on brûle $0{,}85$ g de kérosène sous une canette contenant $420$ g d'eau ; la température de l'eau s'élève de $12{,}5$ °C. L'écart relatif entre le pouvoir calorifique mesuré et celui de la question 3 vaut environ :",
            "choix": [r"$19\ \%$", r"$58\ \%$", r"$42\ \%$", r"$71\ \%$"],
            "bonne": 2,
            "explication": r"""1. **Énergie reçue par l'eau** : $Q = 420 \times 4{,}18 \times 12{,}5 = 21\,945$ J, soit $21{,}9$ kJ.
2. **Pouvoir calorifique mesuré** : $PC \approx \dfrac{21{,}9}{0{,}85} \approx 25{,}8\ \mathrm{kJ\cdot g^{-1}}$.
3. **Écart relatif** : $\dfrac{44{,}2 - 25{,}8}{44{,}2} \approx 0{,}42$, soit $42\ \%$.
4. **Interprétation** : une grande part de l'énergie chauffe l'air et la canette ; la mesure sous-estime le pouvoir calorifique (figure).

::: resultat
L'écart relatif vaut environ $42\ \%$.
:::

::: attention Erreur fréquente
Diviser l'écart par la valeur mesurée ($\dfrac{18{,}4}{25{,}8} = 71\ \%$) : l'écart relatif se rapporte à la valeur de référence, $44{,}2$.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Le dioxyde de carbone d'une heure de vol",
            "partie": _SO,
            "enonce": r"Calculer la masse de dioxyde de carbone émise en une heure de vol, en tonnes.",
            "nature": "nombre",
            "reponses": ["7,0"],
            "acceptees": ["7,0", "7", "6,99", "6,988", "2250/170*12*44/1000"],
            "refusees": ["0,58", "14,0", "2,25", "7000", "3,5"],
            "tolerance": 0.1,
            "unite": "t",
            "placeholder": "masse",
            "explication": r"""1. **Quantité de dodécane** : $n = \dfrac{m}{M} = \dfrac{2{,}25 \times 10^6\ \mathrm{g}}{170\ \mathrm{g\cdot mol^{-1}}} = 1{,}32 \times 10^4$ mol.
2. **Dioxyde de carbone** : d'après l'équation, $1$ mol de dodécane donne $12$ mol de $\ce{CO2}$ : $n_{\ce{CO2}} = 1{,}59 \times 10^5$ mol.
3. **Masse** : $m = 1{,}59 \times 10^5 \times 44{,}0 = 6{,}99 \times 10^6$ g, soit $7{,}0$ t (figure).

::: resultat
Environ $7{,}0$ t de $\ce{CO2}$ par heure de vol.
:::

::: attention Erreur fréquente
Prendre le coefficient $24$ de l'équation écrite pour $2$ molécules : par mole de dodécane, il se forme $12$ mol de $\ce{CO2}$.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Le biokérosène",
            "partie": _SO,
            "enonce": r"Un biokérosène fabriqué à partir d'huiles végétales a presque la même composition que le kérosène fossile, et sa combustion émet autant de dioxyde de carbone. Pourquoi est-il pourtant présenté comme meilleur pour le climat ?",
            "choix": [
                "Sa combustion ne forme pas de dioxyde de carbone",
                "Il libère beaucoup plus d'énergie par kilogramme",
                "Le carbone qu'il rejette a été prélevé peu avant dans l'air par les plantes",
                "Sa combustion est toujours incomplète",
            ],
            "bonne": 2,
            "explication": r"""1. **Émissions** : brûler du biokérosène rejette bien du $\ce{CO2}$, comme le kérosène fossile.
2. **Origine du carbone** : les plantes qui ont fourni l'huile avaient absorbé ce $\ce{CO2}$ dans l'air peu de temps avant, par photosynthèse.
3. **Bilan** : sur le cycle complet, le carbone retourne à l'air d'où il vient ; le kérosène fossile, lui, ajoute du carbone stocké depuis des millions d'années (figure).

::: resultat
Le carbone rejeté a été **prélevé récemment dans l'air par les plantes** : le bilan sur le cycle est bien plus faible.
:::

::: attention Erreur fréquente
Croire qu'un biocarburant ne rejette pas de $\ce{CO2}$ : il en rejette autant ; c'est l'origine de son carbone qui change le bilan.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
