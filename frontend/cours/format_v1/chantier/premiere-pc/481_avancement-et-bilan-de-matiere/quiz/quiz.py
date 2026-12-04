# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Avancement et bilan de matière » (physique-chimie Première, notion 481).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py (équations contrôlées élément par élément et charge par
charge, avancements et états finaux recalculés en fractions exactes, programmes Python exécutés). Parties = sections
I à V du cours (cours_483.txt).
Données différentes du cours (méthane, magnésium 2,43 g, Fe³⁺ + HO⁻, Mg + H⁺, estérification) et des exercices
(Zn + H⁺, ammoniac N2 + 3 H2, Fe + S, calcaire, propane, éthanol, Ag⁺ + Cl⁻, airbag, CO, thermite, Al + Cu²⁺,
Na + KNO3) : fusée H2/O2 (6 et 2 molécules) ; précipité de sulfate de baryum (ions spectateurs, 0,467 g) ;
photosynthèse ; oxydation de l'ammoniac (Ostwald) ; hydroxyde de cuivre en millimoles ; aluminium 0,60/0,60 ;
cuivre chauffé (mélange stœchiométrique) ; combustion du butane 5,8 g ; H2 + I2 non totale ; fer dans l'acide (36 mL) ;
programmes Python ; N2O4 ; épreuve : la pluie d'or (iodure de plomb).
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_481", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 481,
    "titre": "Avancement et bilan de matière",
    "parties": [
        "Décrire l’évolution d’un système",
        "L’avancement d’une réaction",
        "Avancement maximal et réactif limitant",
        "Avancement final : transformation totale ou non totale",
        "Prévoir l’état final avec Python",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : état initial, état final, avancement
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Des molécules qui réagissent",
        "partie": _P[0],
        "enonce": r"Dans un moteur de fusée, le dihydrogène brûle dans le dioxygène : $\ce{2 H2 + O2 -> 2 H2O}$. Un système initial contient $6$ molécules de dihydrogène et $2$ molécules de dioxygène (figure). Que contient-il dans l'état final ?",
        "figure": "a1_enonce",
        "choix": [
            r"$2$ molécules de dihydrogène et $4$ molécules d'eau",
            r"$4$ molécules d'eau seulement",
            r"$4$ molécules de dihydrogène et $2$ molécules d'eau",
            r"$2$ molécules de dioxygène et $6$ molécules d'eau",
        ],
        "bonne": 0,
        "explication": r"""1. **Proportions** : l'équation indique qu'une molécule de dioxygène réagit avec **deux** molécules de dihydrogène.
2. **Le dioxygène s'épuise** : les $2$ molécules de dioxygène consomment $2 \times 2 = 4$ molécules de dihydrogène ; il en reste $6 - 4 = 2$.
3. **Produit** : chaque molécule de dioxygène donne deux molécules d'eau : $2 \times 2 = 4$ molécules d'eau (figure).
4. **Contrôle** : $12$ atomes d'hydrogène et $4$ atomes d'oxygène avant comme après.

::: resultat
État final : $2$ molécules de dihydrogène et $4$ molécules d'eau ; il ne reste plus de dioxygène.
:::

::: attention Erreur fréquente
Faire réagir les molécules « une pour une » : ce sont les nombres stœchiométriques qui fixent les proportions, ici deux $\ce{H2}$ pour un $\ce{O2}$.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Ions spectateurs",
        "partie": _P[0],
        "enonce": r"On mélange une solution de chlorure de baryum ($\ce{Ba^2+}$, $\ce{Cl-}$) et une solution de sulfate de sodium ($\ce{Na+}$, $\ce{SO4^2-}$). Un précipité blanc de sulfate de baryum se forme : $\ce{Ba^2+ + SO4^2- -> BaSO4}$. Les ions chlorure et les ions sodium sont des réactifs de cette transformation.",
        "reponse": False,
        "explication": r"""1. **Équation** : seuls $\ce{Ba^2+}$ et $\ce{SO4^2-}$ y figurent ; ce sont les réactifs.
2. **Ions chlorure et sodium** : ils sont présents avant et après, en même quantité (figure) : ils ne réagissent pas.
3. **Nom** : ce sont des espèces **spectatrices** ; elles n'apparaissent pas dans l'équation.

::: resultat
Faux : $\ce{Cl-}$ et $\ce{Na+}$ sont des ions **spectateurs** ; ils ne sont pas consommés.
:::

::: attention Erreur fréquente
Penser que toutes les espèces versées réagissent : on ne garde dans l'équation que celles dont la quantité change.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Quantité consommée",
        "partie": _P[1],
        "enonce": r"Dans une serre, la photosynthèse transforme le dioxyde de carbone : $\ce{6 CO2 + 6 H2O -> C6H12O6 + 6 O2}$. Quelle quantité de dioxyde de carbone a été consommée quand l'avancement vaut $x = 0{,}050\ \mathrm{mol}$ ?",
        "nature": "nombre",
        "reponses": ["0,30"],
        "acceptees": ["0,30", "0,3", "6*0,05"],
        "refusees": ["0,05", "0,050", "0,0083", "0,008"],
        "tolerance": 0.005,
        "unite": "mol",
        "placeholder": "quantité de CO2",
        "explication": r"""1. **Définition** : quand l'avancement vaut $x$, il a disparu $a\,x$ mole d'un réactif de nombre stœchiométrique $a$.
2. **Nombre stœchiométrique** : $a = 6$ pour $\ce{CO2}$.
3. **Calcul** : $6\,x = 6 \times 0{,}050 = 0{,}30\ \mathrm{mol}$ (figure).

::: resultat
$0{,}30\ \mathrm{mol}$ de dioxyde de carbone ont été consommées.
:::

::: attention Erreur fréquente
Répondre $0{,}050\ \mathrm{mol}$ : l'avancement n'est égal à la quantité consommée que pour un nombre stœchiométrique égal à $1$.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Quantités en cours de transformation",
        "partie": _P[1],
        "enonce": r"Pour fabriquer l'acide nitrique, on oxyde l'ammoniac : $\ce{4 NH3 + 5 O2 -> 4 NO + 6 H2O}$. On part de $2{,}0\ \mathrm{mol}$ d'ammoniac et de $3{,}0\ \mathrm{mol}$ de dioxygène, sans produit. Associer chaque espèce à sa quantité de matière (en mol) quand l'avancement vaut $x$.",
        "gauche": [r"$\ce{NH3}$", r"$\ce{O2}$", r"$\ce{NO}$", r"$\ce{H2O}$"],
        "droite": [r"$2{,}0 - 4x$", r"$3{,}0 - 5x$", r"$4x$", r"$6x$"],
        "explication": r"""1. **Réactifs** : on retire $a\,x$ à la quantité initiale : $n(\ce{NH3}) = 2{,}0 - 4x$ et $n(\ce{O2}) = 3{,}0 - 5x$.
2. **Produits** : absents au départ, on ajoute $c\,x$ : $n(\ce{NO}) = 4x$ et $n(\ce{H2O}) = 6x$.
3. **Tableau** : une ligne par espèce, la colonne « en cours » regroupe ces expressions (figure).

::: resultat
$\ce{NH3}$ : $2{,}0 - 4x$ ; $\ce{O2}$ : $3{,}0 - 5x$ ; $\ce{NO}$ : $4x$ ; $\ce{H2O}$ : $6x$.
:::

::: attention Erreur fréquente
Oublier le nombre stœchiométrique devant $x$ et écrire $3{,}0 - x$ : le dioxygène disparaît cinq fois plus vite que l'avancement ne progresse.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Un tableau en millimoles",
        "partie": _P[1],
        "enonce": r"On verse $10{,}0\ \mathrm{mL}$ de soude ($\ce{HO-}$ à $0{,}50\ \mathrm{mol\cdot L^{-1}}$) dans $15{,}0\ \mathrm{mL}$ de sulfate de cuivre ($\ce{Cu^2+}$ à $0{,}20\ \mathrm{mol\cdot L^{-1}}$). Un précipité bleu se forme : $\ce{Cu^2+ + 2 HO- -> Cu(OH)2}$. Quelles affirmations sont justes ?",
        "choix": [
            r"$n_0(\ce{Cu^2+}) = 3{,}0\ \mathrm{mmol}$",
            r"Quand $x = 1{,}0\ \mathrm{mmol}$, il reste $3{,}0\ \mathrm{mmol}$ d'ions hydroxyde",
            r"En cours de transformation, $n(\ce{HO-}) = 5{,}0 - x$ (en mmol)",
            r"Quand $x = 2{,}0\ \mathrm{mmol}$, il s'est formé $2{,}0\ \mathrm{mmol}$ d'hydroxyde de cuivre",
            r"Avec $c$ en $\mathrm{mol\cdot L^{-1}}$ et $V$ en $\mathrm{mL}$, le produit $c \times V$ donne $n$ en moles",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Ions cuivre(II)** : $0{,}20 \times 15{,}0 = 3{,}0\ \mathrm{mmol}$ : juste.
2. **Ions hydroxyde à $x = 1{,}0$** : $n_0 = 0{,}50 \times 10{,}0 = 5{,}0\ \mathrm{mmol}$, puis $5{,}0 - 2 \times 1{,}0 = 3{,}0\ \mathrm{mmol}$ : juste.
3. **Expression** : le nombre stœchiométrique de $\ce{HO-}$ vaut $2$ : $n(\ce{HO-}) = 5{,}0 - 2x$, pas $5{,}0 - x$ : faux.
4. **Produit** : $n(\ce{Cu(OH)2}) = x = 2{,}0\ \mathrm{mmol}$ : juste (tableau en figure).
5. **Unités** : $\mathrm{mol\cdot L^{-1}} \times \mathrm{mL}$ donne des **millimoles** : faux.

::: resultat
Justes : $n_0(\ce{Cu^2+}) = 3{,}0\ \mathrm{mmol}$ ; il reste $3{,}0\ \mathrm{mmol}$ de $\ce{HO-}$ à $x = 1{,}0\ \mathrm{mmol}$ ; $2{,}0\ \mathrm{mmol}$ de précipité à $x = 2{,}0\ \mathrm{mmol}$.
:::

::: attention Erreur fréquente
Mélanger moles et millimoles dans un même tableau : on choisit une unité, ici la millimole, et on la garde pour toutes les espèces.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : réactif limitant et état final
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Trouver le réactif limitant",
        "partie": _P[2],
        "enonce": r"L'aluminium brûle dans le dioxygène : $\ce{4 Al + 3 O2 -> 2 Al2O3}$. On part de $0{,}60\ \mathrm{mol}$ d'aluminium et de $0{,}60\ \mathrm{mol}$ de dioxygène ; la transformation est totale. Réactif limitant et avancement maximal :",
        "choix": [
            r"l'aluminium ; $x_{\max} = 0{,}15\ \mathrm{mol}$",
            r"le dioxygène ; $x_{\max} = 0{,}20\ \mathrm{mol}$",
            r"aucun : les quantités sont égales, le mélange est stœchiométrique",
            r"l'aluminium ; $x_{\max} = 0{,}60\ \mathrm{mol}$",
        ],
        "bonne": 0,
        "explication": r"""1. **Aluminium** : $0{,}60 - 4x = 0$ donne $x = 0{,}15\ \mathrm{mol}$.
2. **Dioxygène** : $0{,}60 - 3x = 0$ donne $x = 0{,}20\ \mathrm{mol}$.
3. **Comparaison** : la plus petite valeur est $0{,}15\ \mathrm{mol}$ ; l'aluminium s'épuise le premier (figure).

::: resultat
L'aluminium est limitant : $x_{\max} = 0{,}15\ \mathrm{mol}$ ; il reste $0{,}60 - 3 \times 0{,}15 = 0{,}15\ \mathrm{mol}$ de dioxygène.
:::

::: attention Erreur fréquente
Conclure à un mélange stœchiométrique parce que les quantités sont égales : il faut comparer $\dfrac{n_0}{a}$, ici $\dfrac{0{,}60}{4}$ et $\dfrac{0{,}60}{3}$.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Mélange stœchiométrique",
        "partie": _P[2],
        "enonce": r"Le cuivre chauffé à l'air noircit : $\ce{2 Cu + O2 -> 2 CuO}$. On chauffe $0{,}40\ \mathrm{mol}$ de cuivre avec $0{,}20\ \mathrm{mol}$ de dioxygène ; la transformation est totale. Le cuivre, deux fois plus abondant, est en excès dans l'état final.",
        "reponse": False,
        "explication": r"""1. **Cuivre** : $0{,}40 - 2x = 0$ donne $x = 0{,}20\ \mathrm{mol}$.
2. **Dioxygène** : $0{,}20 - x = 0$ donne aussi $x = 0{,}20\ \mathrm{mol}$.
3. **Conclusion** : $\dfrac{0{,}40}{2} = \dfrac{0{,}20}{1}$ : les deux réactifs disparaissent en même temps ; il ne reste que $0{,}40\ \mathrm{mol}$ d'oxyde de cuivre (figure).

::: resultat
Faux : le mélange est **stœchiométrique** ; aucun réactif n'est en excès.
:::

::: attention Erreur fréquente
Croire que le réactif le plus abondant est forcément en excès : l'équation demande justement deux atomes de cuivre pour une molécule de dioxygène.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Masse de précipité",
        "partie": _P[2],
        "enonce": r"On mélange $25{,}0\ \mathrm{mL}$ de chlorure de baryum ($\ce{Ba^2+}$ à $0{,}10\ \mathrm{mol\cdot L^{-1}}$) et $10{,}0\ \mathrm{mL}$ de sulfate de sodium ($\ce{SO4^2-}$ à $0{,}20\ \mathrm{mol\cdot L^{-1}}$). La précipitation $\ce{Ba^2+ + SO4^2- -> BaSO4}$ est totale. Quelle masse de sulfate de baryum obtient-on ? Donnée : $M(\ce{BaSO4}) = 233{,}4\ \mathrm{g\cdot mol^{-1}}$.",
        "nature": "nombre",
        "reponses": ["0,467"],
        "acceptees": ["0,467", "0,47", "0,4668", "0,002*233,4"],
        "refusees": ["0,584", "0,5835", "467", "0,233"],
        "tolerance": 0.004,
        "unite": "g",
        "placeholder": "masse de précipité",
        "explication": r"""1. **Quantités initiales** (en mmol) : $n_0(\ce{Ba^2+}) = 0{,}10 \times 25{,}0 = 2{,}5$ et $n_0(\ce{SO4^2-}) = 0{,}20 \times 10{,}0 = 2{,}0$.
2. **Hypothèses** : $2{,}5 - x = 0$ donne $2{,}5$ ; $2{,}0 - x = 0$ donne $2{,}0$ : $x_{\max} = 2{,}0\ \mathrm{mmol}$, les ions sulfate sont limitants.
3. **Précipité** : $n(\ce{BaSO4}) = x_{\max} = 2{,}0 \times 10^{-3}\ \mathrm{mol}$ (figure).
4. **Masse** : $m = n \times M = 2{,}0 \times 10^{-3} \times 233{,}4 \approx 0{,}467\ \mathrm{g}$.

::: resultat
On obtient environ $0{,}467\ \mathrm{g}$ de sulfate de baryum.
:::

::: attention Erreur fréquente
Prendre la quantité d'ions baryum, $2{,}5\ \mathrm{mmol}$ (et trouver $0{,}584\ \mathrm{g}$) : la masse de précipité est fixée par le réactif **limitant**.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Prévoir l'état final pas à pas",
        "partie": _P[1],
        "enonce": r"On veut prévoir l'état final de la combustion du butane d'une cartouche de gaz. Remettre les étapes dans l'ordre.",
        "etapes": [
            r"Écrire l'équation ajustée : $\ce{2 C4H10 + 13 O2 -> 8 CO2 + 10 H2O}$",
            r"Calculer les quantités initiales des réactifs",
            r"Dresser le tableau : $n_0 - a\,x$ pour un réactif, $c\,x$ pour un produit",
            r"Résoudre $n_0 - a\,x = 0$ pour chaque réactif et garder la plus petite valeur : $x_{\max}$",
            r"Remplacer $x$ par $x_{\max}$ dans chaque ligne du tableau",
        ],
        "explication": r"""1. **Équation** : sans équation ajustée, on ne connaît pas les proportions.
2. **Quantités initiales** : à partir des masses, des volumes ou des concentrations.
3. **Tableau** : il exprime chaque quantité en fonction de $x$.
4. **Avancement maximal** : la plus petite des valeurs $\dfrac{n_0}{a}$ (figure).
5. **État final** : on remplace $x$ par $x_{\max}$.

::: resultat
Ordre : équation, quantités initiales, tableau, $x_{\max}$, état final.
:::

::: attention Erreur fréquente
Chercher le réactif limitant avant d'avoir ajusté l'équation : avec de mauvais nombres stœchiométriques, les rapports $\dfrac{n_0}{a}$ sont faux.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "La cartouche de butane",
        "partie": _P[2],
        "enonce": r"Une cartouche de gaz contient du butane. On brûle $m = 5{,}8\ \mathrm{g}$ de butane $\ce{C4H10}$ ($M = 58{,}0\ \mathrm{g\cdot mol^{-1}}$) avec $0{,}78\ \mathrm{mol}$ de dioxygène : $\ce{2 C4H10 + 13 O2 -> 8 CO2 + 10 H2O}$. La transformation est totale. Quelles affirmations sont justes ?",
        "choix": [
            r"Le dioxygène est limitant, car $\dfrac{0{,}78}{13} \lt 0{,}10$",
            r"$n_0(\ce{C4H10}) = 0{,}10\ \mathrm{mol}$",
            r"$x_{\max} = 0{,}050\ \mathrm{mol}$",
            r"Il se forme $0{,}050\ \mathrm{mol}$ de dioxyde de carbone",
            r"Il reste $0{,}13\ \mathrm{mol}$ de dioxygène dans l'état final",
        ],
        "bonnes": [1, 2, 4],
        "explication": r"""1. **Comparaison** : il faut comparer $\dfrac{0{,}78}{13} = 0{,}060$ à $\dfrac{0{,}10}{2} = 0{,}050$, pas à $0{,}10$ : le dioxygène n'est pas limitant : faux.
2. **Butane** : $n_0 = \dfrac{5{,}8}{58{,}0} = 0{,}10\ \mathrm{mol}$ : juste.
3. **Avancement maximal** : la plus petite valeur, $0{,}050\ \mathrm{mol}$ ; le butane est limitant : juste.
4. **Dioxyde de carbone** : $8\,x_{\max} = 0{,}40\ \mathrm{mol}$, pas $0{,}050$ : faux.
5. **Dioxygène restant** : $0{,}78 - 13 \times 0{,}050 = 0{,}13\ \mathrm{mol}$ : juste (état final en figure).

::: resultat
Justes : $n_0(\ce{C4H10}) = 0{,}10\ \mathrm{mol}$ ; $x_{\max} = 0{,}050\ \mathrm{mol}$ ; il reste $0{,}13\ \mathrm{mol}$ de dioxygène.
:::

::: attention Erreur fréquente
Comparer $\dfrac{n_0}{a}$ pour un réactif à $n_0$ pour l'autre : on divise **chaque** quantité initiale par **son** nombre stœchiométrique.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : avancement final et Python
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Totale ou non totale ?",
        "partie": _P[3],
        "enonce": r"À haute température, $\ce{H2 + I2 -> 2 HI}$. On part de $1{,}0\ \mathrm{mol}$ de dihydrogène et de $1{,}0\ \mathrm{mol}$ de diiode : $x_{\max} = 1{,}0\ \mathrm{mol}$. Dans l'état final, on mesure $n(\ce{HI}) = 1{,}56\ \mathrm{mol}$. Conclusion :",
        "choix": [
            r"$x_{\mathrm{f}} = 0{,}78\ \mathrm{mol} \lt x_{\max}$ : la transformation est non totale",
            r"$x_{\mathrm{f}} = 1{,}56\ \mathrm{mol} \gt x_{\max}$ : la transformation est totale",
            r"$x_{\mathrm{f}} = 0{,}78\ \mathrm{mol}$ : la transformation est totale",
            r"$x_{\mathrm{f}} = 0{,}22\ \mathrm{mol}$ : la transformation est non totale",
        ],
        "bonne": 0,
        "explication": r"""1. **Relation** : le tableau donne $n_{\mathrm{f}}(\ce{HI}) = 2\,x_{\mathrm{f}}$.
2. **Avancement final** : $x_{\mathrm{f}} = \dfrac{1{,}56}{2} = 0{,}78\ \mathrm{mol}$.
3. **Comparaison** : $0{,}78 \lt 1{,}0$ : il reste $1{,}0 - 0{,}78 = 0{,}22\ \mathrm{mol}$ de chaque réactif (figure).

::: resultat
$x_{\mathrm{f}} = 0{,}78\ \mathrm{mol} \lt x_{\max}$ : la transformation est **non totale**.
:::

::: attention Erreur fréquente
Prendre $x_{\mathrm{f}} = n(\ce{HI})$ en oubliant le nombre stœchiométrique $2$ : on trouverait un avancement supérieur à $x_{\max}$, ce qui est impossible.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "saisie",
        "niveau": "Découverte",
        "theme": "Avancement final et volume de gaz",
        "partie": _P[3],
        "enonce": r"On plonge $1{,}5\ \mathrm{mmol}$ de fer en poudre dans de l'acide chlorhydrique en excès : $\ce{Fe + 2 H+ -> Fe^2+ + H2}$. On recueille $36\ \mathrm{mL}$ de dihydrogène (figure). Avec $V_{\mathrm{m}} = 24{,}0\ \mathrm{L\cdot mol^{-1}}$, quel est l'avancement final ?",
        "figure": "c2_enonce",
        "nature": "nombre",
        "reponses": ["1,5"],
        "acceptees": ["1,5", "1,50", "36/24"],
        "refusees": ["36", "0,75", "3", "864"],
        "tolerance": 0.05,
        "unite": "mmol",
        "placeholder": "avancement final",
        "explication": r"""1. **Quantité de gaz** : $n(\ce{H2}) = \dfrac{V}{V_{\mathrm{m}}} = \dfrac{0{,}036}{24{,}0} = 1{,}5 \times 10^{-3}\ \mathrm{mol} = 1{,}5\ \mathrm{mmol}$.
2. **Relation** : le dihydrogène a pour nombre stœchiométrique $1$ : $n_{\mathrm{f}}(\ce{H2}) = x_{\mathrm{f}}$.
3. **Comparaison** : le fer est limitant, $x_{\max} = 1{,}5\ \mathrm{mmol}$ ; donc $x_{\mathrm{f}} = x_{\max}$ (figure).

::: resultat
$x_{\mathrm{f}} = 1{,}5\ \mathrm{mmol}$ : c'est $x_{\max}$, la transformation est totale.
:::

::: attention Erreur fréquente
Diviser $36$ par $24{,}0$ sans convertir et croire obtenir des moles : $36\ \mathrm{mL} = 0{,}036\ \mathrm{L}$, ce qui donne $1{,}5 \times 10^{-3}\ \mathrm{mol}$, soit $1{,}5$ millimole.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Lire un programme",
        "partie": _P[4],
        "enonce": r"""On reprend la combustion de l'aluminium, $\ce{4 Al + 3 O2 -> 2 Al2O3}$, avec le programme suivant.

```python
nA, nB = 0.60, 0.60   # Al, O2
a, b = 4, 3
xmax = min(nA / a, nB / b)
print(round(xmax, 2))
```

Ce programme affiche `0.2`.""",
        "reponse": False,
        "explication": r"""1. **Rapports** : `nA / a` vaut $\dfrac{0{,}60}{4} = 0{,}15$ et `nB / b` vaut $\dfrac{0{,}60}{3} = 0{,}20$.
2. **Fonction `min`** : elle renvoie la plus petite des deux valeurs, $0{,}15$ (figure).
3. **Affichage** : `round(xmax, 2)` arrondit à deux décimales : le programme affiche `0.15`.

::: resultat
Faux : le programme affiche `0.15`, l'avancement maximal ; `0.2` serait la valeur donnée par `max`.
:::

::: attention Erreur fréquente
Retenir la plus grande valeur : le premier réactif épuisé arrête la réaction, c'est donc la **plus petite** qui compte.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Le rôle de chaque ligne",
        "partie": _P[4],
        "enonce": r"Dans un programme qui prévoit l'état final de $\ce{4 Al + 3 O2 -> 2 Al2O3}$, `nA` est la quantité initiale d'aluminium et `a` son nombre stœchiométrique. Associer chaque expression à ce qu'elle calcule.",
        "gauche": [r"`min(nA / a, nB / b)`", r"`nA - a * xmax`", r"`2 * xmax`", r"`round(r, 2)`"],
        "droite": [
            "l'avancement maximal",
            "l'aluminium restant dans l'état final",
            "l'oxyde d'aluminium formé",
            "la valeur de r arrondie à deux décimales",
        ],
        "explication": r"""1. **`min(nA / a, nB / b)`** : la plus petite des valeurs $\dfrac{n_0}{a}$, c'est-à-dire $x_{\max}$.
2. **`nA - a * xmax`** : l'expression $n_0 - a\,x$ du tableau, évaluée à $x_{\max}$ : le réactif restant.
3. **`2 * xmax`** : un produit de nombre stœchiométrique $2$, absent au départ : $2\,x_{\max}$ d'oxyde formé.
4. **`round(r, 2)`** : arrondit à deux décimales pour éviter un affichage comme `0.15000000000000002` (figure).

::: resultat
`min` : avancement maximal ; `nA - a * xmax` : aluminium restant ; `2 * xmax` : oxyde formé ; `round` : arrondi.
:::

::: attention Erreur fréquente
Écrire `nA - xmax` pour le réactif restant : comme dans le tableau, il faut multiplier l'avancement par le nombre stœchiométrique.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Une seringue de gaz roux",
        "partie": _P[3],
        "enonce": r"Dans une seringue fermée, le tétraoxyde de diazote, incolore, donne du dioxyde d'azote, roux : $\ce{N2O4 -> 2 NO2}$. On part de $0{,}50\ \mathrm{mmol}$ de $\ce{N2O4}$ ; dans l'état final, une mesure de la couleur donne $n(\ce{NO2}) = 0{,}40\ \mathrm{mmol}$. Quelles affirmations sont justes ?",
        "choix": [
            r"$x_{\max} = 0{,}50\ \mathrm{mmol}$",
            r"$x_{\mathrm{f}} = 0{,}40\ \mathrm{mmol}$",
            r"La transformation est non totale",
            r"Il reste $0{,}30\ \mathrm{mmol}$ de $\ce{N2O4}$ dans l'état final",
            r"Dans l'état final, il ne reste plus de $\ce{N2O4}$",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Avancement maximal** : $0{,}50 - x = 0$ donne $x_{\max} = 0{,}50\ \mathrm{mmol}$ : juste.
2. **Avancement final** : $n_{\mathrm{f}}(\ce{NO2}) = 2\,x_{\mathrm{f}}$, donc $x_{\mathrm{f}} = \dfrac{0{,}40}{2} = 0{,}20\ \mathrm{mmol}$, pas $0{,}40$ : faux.
3. **Conclusion** : $0{,}20 \lt 0{,}50$ : la transformation est non totale : juste.
4. **Réactif restant** : $0{,}50 - 0{,}20 = 0{,}30\ \mathrm{mmol}$ de $\ce{N2O4}$ : juste (figure).
5. **Réactif épuisé ?** Non : dans une transformation non totale, le réactif est encore présent : faux.

::: resultat
Justes : $x_{\max} = 0{,}50\ \mathrm{mmol}$ ; transformation non totale ; il reste $0{,}30\ \mathrm{mmol}$ de $\ce{N2O4}$.
:::

::: attention Erreur fréquente
Confondre la quantité de produit mesurée et l'avancement : on passe de l'une à l'autre en divisant par le nombre stœchiométrique du produit.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "État initial, état final et avancement",
        "intro": "Des molécules qui réagissent, les ions spectateurs, quantités consommées et formées, un tableau d'avancement en millimoles.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Réactif limitant et état final",
        "intro": "Trouver le réactif limitant, reconnaître un mélange stœchiométrique, masse de précipité, la méthode pas à pas, la cartouche de butane.",
        "duree": 8,
        "parties": _P[1:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Avancement final et programme Python",
        "intro": "Transformation totale ou non totale, avancement final à partir d'une mesure, lire et comprendre un programme Python.",
        "duree": 8,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
