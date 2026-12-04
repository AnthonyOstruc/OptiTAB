# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Transformations chimiques » (physique-chimie Seconde, notion 505).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py.
Parties = sections I à V du cours (cours_507.txt) ; quiz _P[0:2], _P[1:3], _P[3:5].
Données différentes du cours, des exercices et de la fiche : pluie d'or (iodure de potassium et nitrate de plomb) ;
eau qui bout dans une casserole ; acétylène d'un chalumeau ; eau oxygénée, hydroxyde de fer(III), phosphore, éthane ;
arbre de Diane (cuivre et nitrate d'argent) ; cuivre chauffé à l'air ; monoxyde de carbone d'un pot catalytique ;
glucose brûlé (0,010 et 0,075 mol) ; dioxyde de soufre (0,50 et 0,20 mol) ; aluminium et ions hydrogène (0,020 mol,
courbe) ; plat auto-chauffant à la chaux vive ; levure chimique ; hydroxyde de baryum et chlorure d'ammonium
(21,0 → −8,5 °C) ; énergie des liaisons ; sodium et dichlore en Python.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_505", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 505,
    "titre": "Transformations chimiques",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : système chimique, équation
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La pluie d'or",
        "partie": _P[0],
        "enonce": r"On mélange une solution d'iodure de potassium (ions $\mathrm{K^+}$ et $\mathrm{I^-}$) et une solution de nitrate de plomb (ions $\mathrm{Pb^{2+}}$ et $\mathrm{NO_3^-}$) : un solide jaune d'iodure de plomb $\mathrm{PbI_2}$ apparaît, et les quantités d'ions potassium et d'ions nitrate ne changent pas (figure). Quelles espèces sont spectatrices ?",
        "figure": "a1_enonce",
        "choix": [
            "les ions potassium et les ions nitrate",
            "les ions plomb et les ions iodure",
            "l'iodure de plomb",
            "les ions iodure et les ions potassium",
        ],
        "bonne": 0,
        "explication": r"""1. **Comparer les deux états** : les ions plomb et iodure disparaissent en partie, l'iodure de plomb apparaît, les ions potassium et nitrate gardent la même quantité (figure).
2. **Classer** : réactifs $\mathrm{Pb^{2+}}$ et $\mathrm{I^-}$ ; produit $\mathrm{PbI_2}$ ; espèces spectatrices $\mathrm{K^+}$ et $\mathrm{NO_3^-}$.
3. **Écrire** : l'équation $\mathrm{Pb^{2+}(aq) + 2\,I^-(aq) \rightarrow PbI_2(s)}$ ne contient pas les espèces spectatrices.

::: resultat
Les espèces spectatrices sont les ions potassium et les ions nitrate.
:::

::: attention Erreur fréquente
Croire qu'une espèce spectatrice a disparu du mélange : elle est toujours là, dissoute dans l'eau, mais elle n'est pas transformée.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Des bulles dans la casserole",
        "partie": _P[0],
        "enonce": r"Dans une casserole, l'eau qui bout forme de grosses bulles : ce dégagement gazeux prouve qu'une transformation chimique a lieu.",
        "reponse": False,
        "explication": r"""1. **Identifier le gaz** : les bulles contiennent de la vapeur d'eau, $\mathrm{H_2O}$, la même espèce que l'eau liquide (figure).
2. **Classer** : aucune espèce nouvelle n'apparaît ; c'est un changement d'état, la vaporisation : une transformation physique.
3. **Retenir** : un dégagement gazeux n'est qu'un indice ; seule l'identification des espèces permet de conclure.

::: resultat
Faux : les bulles sont de la vapeur d'eau ; l'ébullition est une transformation physique.
:::

::: attention Erreur fréquente
Prendre tout dégagement gazeux pour la preuve d'une transformation chimique : il faut savoir si le gaz est une espèce nouvelle.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le chalumeau du soudeur",
        "partie": _P[1],
        "enonce": r"Dans un chalumeau, l'acétylène $\mathrm{C_2H_2}$ brûle dans le dioxygène en formant du dioxyde de carbone et de l'eau : $\ldots\,\mathrm{C_2H_2} + \ldots\,\mathrm{O_2} \rightarrow \ldots\,\mathrm{CO_2} + \ldots\,\mathrm{H_2O}$. On ajuste l'équation avec les plus petits nombres entiers. Quel est le nombre stœchiométrique du dioxygène ?",
        "nature": "nombre",
        "reponses": ["5"],
        "acceptees": ["5"],
        "refusees": ["2,5", "3", "10", "4"],
        "tolerance": 0,
        "unite": "",
        "placeholder": "nombre",
        "explication": r"""1. **Carbone et hydrogène** : pour $1\,\mathrm{C_2H_2}$, il faut $2\,\mathrm{CO_2}$ et $1\,\mathrm{H_2O}$ ; les produits contiennent alors $2 \times 2 + 1 = 5$ atomes d'oxygène, soit $\frac{5}{2}\,\mathrm{O_2}$.
2. **Passer aux entiers** : on multiplie tout par $2$ : $\mathrm{2\,C_2H_2 + 5\,O_2 \rightarrow 4\,CO_2 + 2\,H_2O}$ (figure).
3. **Vérifier** : $4$ C, $4$ H et $10$ O de chaque côté.

::: resultat
Le nombre stœchiométrique du dioxygène est $5$ : $\mathrm{2\,C_2H_2 + 5\,O_2 \rightarrow 4\,CO_2 + 2\,H_2O}$.
:::

::: attention Erreur fréquente
S'arrêter à $\frac{5}{2}$, soit $2{,}5$ : les nombres stœchiométriques sont les plus petits entiers ; on multiplie tous les nombres par $2$.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Compléter des équations",
        "partie": _P[1],
        "enonce": r"Associer chaque équation à la valeur de $x$ qui l'ajuste.",
        "gauche": [
            r"$x\,\mathrm{H_2O_2 \rightarrow 2\,H_2O + O_2}$",
            r"$\mathrm{Fe^{3+}} + x\,\mathrm{HO^- \rightarrow Fe(OH)_3}$",
            r"$\mathrm{P_4} + x\,\mathrm{O_2 \rightarrow P_4O_{10}}$",
            r"$\mathrm{2\,C_2H_6} + x\,\mathrm{O_2 \rightarrow 4\,CO_2 + 6\,H_2O}$",
        ],
        "droite": [r"$x = 2$", r"$x = 3$", r"$x = 5$", r"$x = 7$"],
        "explication": r"""1. **Compter l'élément à ajuster** : eau oxygénée, $2 \times 1 + 2 = 4$ atomes O dans les produits, donc $2\,\mathrm{H_2O_2}$ ; $\mathrm{P_4O_{10}}$, $10$ atomes O, donc $5\,\mathrm{O_2}$ (figure).
2. **L'éthane** : les produits contiennent $4 \times 2 + 6 \times 1 = 14$ atomes O, donc $7\,\mathrm{O_2}$.
3. **L'ion fer** : $3$ groupes $\mathrm{OH}$ dans $\mathrm{Fe(OH)_3}$, donc $3\,\mathrm{HO^-}$ ; charges : $+3 + 3 \times (-1) = 0$, comme le solide formé.

::: resultat
Eau oxygénée → $x = 2$ ; hydroxyde de fer → $x = 3$ ; phosphore → $x = 5$ ; éthane → $x = 7$.
:::

::: attention Erreur fréquente
Pour l'éthane, oublier l'oxygène de l'eau : on compterait $8$ atomes O seulement et l'on écrirait $4\,\mathrm{O_2}$ ; tous les produits contenant de l'oxygène comptent.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "L'arbre de Diane",
        "partie": _P[1],
        "enonce": r"On plonge un fil de cuivre dans une solution de nitrate d'argent (ions $\mathrm{Ag^+}$ et $\mathrm{NO_3^-}$). Des cristaux d'argent se déposent sur le fil et la solution bleuit : des ions $\mathrm{Cu^{2+}}$ se forment (figure). On propose l'équation $\mathrm{Cu(s) + 2\,Ag^+(aq) \rightarrow Cu^{2+}(aq) + 2\,Ag(s)}$. Cocher les affirmations vraies.",
        "figure": "a5_enonce",
        "choix": [
            "L'élément argent est conservé : $2$ de chaque côté.",
            "La charge totale vaut $+2$ de chaque côté.",
            r"L'équation $\mathrm{Cu + Ag^+ \rightarrow Cu^{2+} + Ag}$ serait aussi correcte, car les éléments y sont conservés.",
            "Les ions nitrate doivent figurer dans l'équation.",
            "Le symbole $(s)$ de l'argent annonce l'apparition d'un solide.",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **Les éléments** : $1$ Cu et $2$ Ag de chaque côté (vrai). L'écriture avec un seul $\mathrm{Ag^+}$ conserve aussi les éléments, mais sa charge passe de $+1$ à $+2$ (faux) (figure).
2. **Les charges** : $2 \times (+1) = +2$ à gauche, $+2$ à droite (vrai).
3. **Le reste** : les ions nitrate sont spectateurs, on ne les écrit pas (faux) ; $(s)$ désigne un solide, ici les cristaux d'argent (vrai).

::: resultat
Vraies : l'élément argent est conservé ; la charge vaut $+2$ de chaque côté ; le symbole $(s)$ annonce un solide.
:::

::: attention Erreur fréquente
Vérifier seulement les éléments : dès que l'équation contient des ions, il faut aussi vérifier la conservation des charges.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : équation, proportions, réactif limitant
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le cuivre qui noircit",
        "partie": _P[1],
        "enonce": r"Chauffé dans l'air, un fil de cuivre noircit : il se couvre d'oxyde de cuivre $\mathrm{CuO}$, formé avec le dioxygène de l'air. Quelle est l'équation ajustée ?",
        "choix": [
            r"$\mathrm{2\,Cu + O_2 \rightarrow 2\,CuO}$",
            r"$\mathrm{Cu + O_2 \rightarrow CuO}$",
            r"$\mathrm{Cu + O_2 \rightarrow CuO_2}$",
            r"$\mathrm{Cu + O \rightarrow CuO}$",
        ],
        "bonne": 0,
        "explication": r"""1. **Les formules** : $\mathrm{Cu}$, $\mathrm{O_2}$ et $\mathrm{CuO}$, que l'on ne modifie pas ; $\mathrm{CuO_2}$ ou $\mathrm{O}$ seul désigneraient d'autres espèces.
2. **Ajuster** : $2$ atomes d'oxygène dans $\mathrm{O_2}$, donc $2\,\mathrm{CuO}$ ; il faut alors $2\,\mathrm{Cu}$ (figure).
3. **Vérifier** : $2$ Cu et $2$ O de chaque côté.

::: resultat
$\mathrm{2\,Cu + O_2 \rightarrow 2\,CuO}$.
:::

::: attention Erreur fréquente
Écrire $\mathrm{CuO_2}$ pour conserver l'oxygène : c'est modifier une formule ; on n'ajuste que les nombres stœchiométriques.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Proportions et masses",
        "partie": _P[2],
        "enonce": r"Dans un pot catalytique, le monoxyde de carbone réagit selon $\mathrm{2\,CO + O_2 \rightarrow 2\,CO_2}$. Donc $2$ g de monoxyde de carbone réagissent avec $1$ g de dioxygène.",
        "reponse": False,
        "explication": r"""1. **Lire l'équation** : $2$ molécules de $\mathrm{CO}$ réagissent avec $1$ molécule de $\mathrm{O_2}$, soit $2$ mol de $\mathrm{CO}$ pour $1$ mol de $\mathrm{O_2}$ (figure).
2. **Les masses** : une molécule de $\mathrm{CO}$ pèse $4{,}65 \times 10^{-26}$ kg, une molécule de $\mathrm{O_2}$ $5{,}31 \times 10^{-26}$ kg ; $2$ g de $\mathrm{CO}$ réagissent en fait avec environ $1{,}1$ g de dioxygène.
3. **Conclure** : la proportion « $2$ pour $1$ » vaut pour les entités et les quantités de matière, pas pour les masses.

::: resultat
Faux : les nombres stœchiométriques donnent les proportions en entités et en moles, pas en grammes.
:::

::: attention Erreur fréquente
Lire les nombres stœchiométriques comme des masses : les entités n'ont pas toutes la même masse.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Brûler du glucose",
        "partie": _P[2],
        "enonce": r"Pour mesurer l'énergie contenue dans un sucre, on brûle $0{,}010$ mol de glucose dans $0{,}075$ mol de dioxygène : $\mathrm{C_6H_{12}O_6 + 6\,O_2 \rightarrow 6\,CO_2 + 6\,H_2O}$. La transformation est totale. Quelle quantité de dioxyde de carbone se forme, en moles ?",
        "nature": "nombre",
        "reponses": ["0,060"],
        "acceptees": ["0,060", "0,06"],
        "refusees": ["0,075", "0,010", "0,0125", "0,015"],
        "tolerance": 0.0005,
        "unite": "mol",
        "placeholder": "quantité",
        "explication": r"""1. **Les quotients** : glucose $\dfrac{0{,}010}{1} = 0{,}010$ ; dioxygène $\dfrac{0{,}075}{6} = 0{,}0125$.
2. **Le réactif limitant** : le glucose, qui a le plus petit quotient : $x = 0{,}010$ mol (figure).
3. **Le produit** : $n(\mathrm{CO_2}) = 6 \times 0{,}010 = 0{,}060$ mol ; il reste $0{,}075 - 0{,}060 = 0{,}015$ mol de dioxygène.

::: resultat
Il se forme $0{,}060$ mol de dioxyde de carbone.
:::

::: attention Erreur fréquente
Partir du dioxygène parce qu'il est plus abondant : on trouverait $6 \times 0{,}0125 = 0{,}075$ mol, plus que le glucose ne permet d'en former.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "L'état final pas à pas",
        "partie": _P[2],
        "enonce": r"Pour fabriquer de l'acide sulfurique, on fait réagir le dioxyde de soufre $\mathrm{SO_2}$ avec le dioxygène : il se forme du trioxyde de soufre $\mathrm{SO_3}$. On mélange $0{,}50$ mol de $\mathrm{SO_2}$ et $0{,}20$ mol de $\mathrm{O_2}$ ; on suppose la transformation totale. Remettre dans l'ordre les étapes de la recherche de l'état final.",
        "etapes": [
            r"Écrire l'équation ajustée : $\mathrm{2\,SO_2 + O_2 \rightarrow 2\,SO_3}$",
            r"Calculer les quotients : $0{,}50 / 2 = 0{,}25$ et $0{,}20 / 1 = 0{,}20$",
            r"Conclure : le dioxygène est limitant, $x = 0{,}20$ mol",
            r"Établir l'état final : $0{,}10$ mol de $\mathrm{SO_2}$ restant et $0{,}40$ mol de $\mathrm{SO_3}$",
            r"Vérifier : $0{,}50$ mol d'atomes de soufre avant et après",
        ],
        "explication": r"""1. **Équation et quotients** : $\mathrm{2\,SO_2 + O_2 \rightarrow 2\,SO_3}$ ; $\dfrac{0{,}50}{2} = 0{,}25$ et $\dfrac{0{,}20}{1} = 0{,}20$ : le dioxygène est limitant, $x = 0{,}20$ mol.
2. **L'état final** : il reste $0{,}50 - 2 \times 0{,}20 = 0{,}10$ mol de $\mathrm{SO_2}$ ; il se forme $2 \times 0{,}20 = 0{,}40$ mol de $\mathrm{SO_3}$ (figure).
3. **Vérifier** : soufre $0{,}50$ mol au départ, $0{,}10 + 0{,}40 = 0{,}50$ mol à la fin.

::: resultat
Écrire l'équation, calculer les quotients, conclure ($x = 0{,}20$ mol), établir l'état final, vérifier.
:::

::: attention Erreur fréquente
Retirer $0{,}20$ mol de $\mathrm{SO_2}$ au lieu de $2 \times 0{,}20 = 0{,}40$ mol : il en resterait $0{,}30$ mol et le soufre ne serait plus conservé.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Un réactif limitant qui change",
        "partie": _P[2],
        "enonce": r"Dans une série de tubes, on fait réagir $0{,}020$ mol d'aluminium avec des quantités croissantes d'ions hydrogène : $\mathrm{2\,Al + 6\,H^+ \rightarrow 2\,Al^{3+} + 3\,H_2}$. La figure donne la quantité de dihydrogène formé. Cocher les affirmations vraies.",
        "figure": "b5_enonce",
        "choix": [
            r"Avant $0{,}060$ mol d'ions $\mathrm{H^+}$, les ions $\mathrm{H^+}$ sont le réactif limitant.",
            r"Au-delà de $0{,}060$ mol, ajouter des ions $\mathrm{H^+}$ ne produit plus de dihydrogène.",
            "Le palier vaut $0{,}020$ mol, la quantité initiale d'aluminium.",
            r"Avec $0{,}060$ mol d'ions $\mathrm{H^+}$, le mélange est stœchiométrique.",
            r"Avec $0{,}080$ mol d'ions $\mathrm{H^+}$, il reste de l'aluminium.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **La montée** : tant que $n(\mathrm{H^+}) < 0{,}060$ mol, $\dfrac{n(\mathrm{H^+})}{6} < \dfrac{0{,}020}{2} = 0{,}010$ : les ions $\mathrm{H^+}$ sont limitants et $n(\mathrm{H_2})$ augmente (vrai) (figure).
2. **Le palier** : au-delà, l'aluminium est limitant et disparaît entièrement, il n'en reste pas à $0{,}080$ mol (faux) ; $n(\mathrm{H_2}) = 3 \times 0{,}010 = 0{,}030$ mol, pas $0{,}020$ (faux) ; ajouter de l'acide ne change plus rien (vrai).
3. **Le point anguleux** : à $0{,}060$ mol, les deux quotients valent $0{,}010$ : le mélange est stœchiométrique (vrai).

::: resultat
Vraies : avant $0{,}060$ mol, les ions $\mathrm{H^+}$ sont limitants ; au-delà, plus de dihydrogène supplémentaire ; à $0{,}060$ mol, le mélange est stœchiométrique.
:::

::: attention Erreur fréquente
Croire que la quantité de produit au palier égale la quantité initiale du réactif limitant : elle vaut nombre stœchiométrique × $x$, ici $3 \times 0{,}010$.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : effets thermiques, Python
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le plat auto-chauffant",
        "partie": _P[3],
        "enonce": r"Un plat auto-chauffant contient de la chaux vive $\mathrm{CaO}$ ; on y verse de l'eau : $\mathrm{CaO + H_2O \rightarrow Ca(OH)_2}$. En quelques minutes, l'eau du réservoir passe de $20$ °C à $80$ °C et réchauffe le repas. Cette transformation est :",
        "choix": [
            "exothermique : elle cède de l'énergie au milieu",
            "endothermique : elle reçoit de l'énergie du milieu",
            "exothermique : elle reçoit de l'énergie du milieu",
            "endothermique : elle cède de l'énergie au milieu",
        ],
        "bonne": 0,
        "explication": r"""1. **Mesurer** : la température du milieu passe de $20$ °C à $80$ °C ; elle augmente (figure).
2. **Appliquer la définition** : une transformation qui cède de l'énergie au milieu extérieur, dont la température augmente, est exothermique.
3. **Conclure** : la réaction de la chaux vive avec l'eau est exothermique ; l'énergie cédée réchauffe le repas.

::: resultat
Exothermique : elle cède de l'énergie au milieu.
:::

::: attention Erreur fréquente
Associer « exothermique » à une énergie reçue : « exo » signifie « vers l'extérieur » ; l'énergie sort du système chimique.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "La levure chimique",
        "partie": _P[3],
        "enonce": r"Dans le four, la levure chimique d'un gâteau se décompose en libérant du dioxyde de carbone, et la décomposition s'arrête dès qu'on cesse de chauffer. Cette transformation est exothermique.",
        "reponse": False,
        "explication": r"""1. **Observer** : la transformation n'a lieu que si le four lui fournit de l'énergie en permanence (figure).
2. **Appliquer la définition** : une transformation qui reçoit de l'énergie du milieu extérieur est endothermique.
3. **Conclure** : la décomposition de la levure est endothermique, comme celle du calcaire en chaux.

::: resultat
Faux : la décomposition de la levure chimique est endothermique ; elle reçoit de l'énergie du four.
:::

::: attention Erreur fréquente
Croire qu'une transformation qui a lieu dans un four chaud est exothermique : la chaleur vient du four, et c'est la transformation qui la reçoit.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Un mélange qui gèle",
        "partie": _P[3],
        "enonce": r"On mélange dans un bécher deux solides, de l'hydroxyde de baryum et du chlorure d'ammonium. La température du mélange passe de $21{,}0$ °C à $-8{,}5$ °C (figure). Calculer la variation de température $\theta_{\text{final}} - \theta_{\text{initial}}$, avec son signe.",
        "figure": "c3_enonce",
        "nature": "nombre",
        "reponses": ["-29,5"],
        "acceptees": ["-29,5"],
        "refusees": ["29,5", "12,5", "-12,5"],
        "tolerance": 0.05,
        "unite": "°C",
        "placeholder": "variation",
        "explication": r"""1. **Écrire la différence** : $\theta_{\text{final}} - \theta_{\text{initial}} = -8{,}5 - 21{,}0$.
2. **Calculer** : la variation vaut $-29{,}5$ °C (figure).
3. **Interpréter** : elle est négative ; le milieu se refroidit, la transformation est endothermique. Le bécher peut même geler l'eau sur laquelle il est posé.

::: resultat
La variation de température vaut $-29{,}5$ °C : la transformation est endothermique.
:::

::: attention Erreur fréquente
Oublier le signe de la température finale : $21{,}0 - 8{,}5 = 12{,}5$ ; la température descend sous $0$ °C, la baisse est de $29{,}5$ °C.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Énergie et liaisons",
        "partie": _P[3],
        "enonce": r"Pendant une transformation chimique, des liaisons sont rompues et d'autres se forment. Associer chaque étape ou chaque bilan à sa conséquence.",
        "gauche": [
            "rompre les liaisons des réactifs",
            "former les liaisons des produits",
            "l'énergie libérée l'emporte sur l'énergie demandée",
            "l'énergie demandée l'emporte sur l'énergie libérée",
        ],
        "droite": ["demande de l'énergie", "libère de l'énergie", "transformation exothermique", "transformation endothermique"],
        "explication": r"""1. **Rompre et former** : séparer des atomes liés demande de l'énergie ; former une liaison en libère (figure).
2. **Bilan exothermique** : si la formation des liaisons libère plus d'énergie que leur rupture n'en demande, le système cède le surplus au milieu.
3. **Bilan endothermique** : dans le cas contraire, le système doit recevoir de l'énergie du milieu.

::: resultat
Rompre → demande de l'énergie ; former → libère de l'énergie ; libérée l'emporte → exothermique ; demandée l'emporte → endothermique.
:::

::: attention Erreur fréquente
Croire que rompre une liaison libère de l'énergie, comme lorsqu'un objet se casse : il faut au contraire fournir de l'énergie pour séparer des atomes liés.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le sodium dans le dichlore",
        "partie": _P[4],
        "enonce": r"""Le sodium brûle dans le dichlore : $\mathrm{2\,Na + Cl_2 \rightarrow 2\,NaCl}$. Pour $0{,}30$ mol de sodium et trois quantités de dichlore, le programme suivant calcule la quantité de chlorure de sodium formé, en moles.

```python
nNa = 0.30
for nCl2 in [0.05, 0.15, 0.25]:
    x = nNa / 2
    if nCl2 < x:
        x = nCl2
    print(nCl2, round(2 * x, 2))
```

Cocher les affirmations vraies.""",
        "choix": [
            "`x` est le plus petit des deux quotients `nNa / 2` et `nCl2 / 1`.",
            "Pour `nCl2 = 0.05`, le dichlore est le réactif limitant.",
            "La dernière ligne affichée est `0.25 0.5`.",
            "Pour `nCl2 = 0.15`, le mélange est stœchiométrique.",
            "Le programme affiche la quantité de sodium restante.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Le calcul de `x`** : `x` part de `nNa / 2` $= 0{,}15$ et prend la valeur de `nCl2` si elle est plus petite : c'est le plus petit quotient (vrai). Pour $0{,}05 < 0{,}15$, le dichlore est limitant (vrai).
2. **Les affichages** : `0.05 0.1`, `0.15 0.3` et `0.25 0.3` ; au-delà de $0{,}15$ mol de dichlore, le sodium devient limitant et la quantité de chlorure de sodium plafonne à $0{,}30$ mol : la dernière ligne n'est pas `0.25 0.5` (faux) (figure).
3. **Le cas $0{,}15$ mol** : les deux quotients valent $0{,}15$, le mélange est stœchiométrique (vrai). Le nombre affiché, `2 * x`, est la quantité de chlorure de sodium formé, pas celle du sodium restant (faux).

::: resultat
Vraies : `x` est le plus petit des deux quotients ; pour `nCl2 = 0.05`, le dichlore est limitant ; pour `nCl2 = 0.15`, le mélange est stœchiométrique.
:::

::: attention Erreur fréquente
Calculer $2 \times 0{,}25 = 0{,}5$ sans voir que le sodium devient limitant : la quantité de produit ne peut pas dépasser $2 \times 0{,}15 = 0{,}30$ mol.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Système chimique et équation de réaction",
        "intro": "Réactifs, produits et espèces spectatrices ; ajuster une équation en conservant les éléments et les charges.",
        "duree": 7,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Équation et réactif limitant",
        "intro": "Choisir l'équation ajustée, lire les proportions, trouver le réactif limitant et décrire l'état final.",
        "duree": 7,
        "parties": _P[1:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Effets thermiques et Python",
        "intro": "Exothermique ou endothermique, énergie des liaisons, et un programme qui cherche le réactif limitant.",
        "duree": 7,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
