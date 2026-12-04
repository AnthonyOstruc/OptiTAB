# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Composition d'un système chimique » (physique-chimie Première, notion 478).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (verrerie reprise du cours). Vérifications : verif_quiz.py (fractions exactes, formules lues
atome par atome avec outils/quiz_chimie.py).
Parties = sections I à V du cours (cours_480.txt).
Données différentes du cours (goutte de 0,050 g, vitamine C, CuSO4,5H2O, sucre 10,0 g, eau 10,0 mL, O2 1,0 L,
NaCl 5,85 g / 500,0 mL, glucose 50 g/L, CaCl2 0,10, dilution 0,500 → 2,50 × 10⁻² (F = 20), laiton 63/37, air 21 %,
caféine 80 mg) et des exercices (sucre, hélium 6,0 L, éthanol, dissolution, diluer dix fois, air d'une salle,
paracétamol en Python, comprimé effervescent, sérum physiologique 9,0 g/L, caféine, butane) :
fer 3,01 × 10²³ atomes ; urée CO(NH2)2 ; 27 g d'eau, 4,4 g de CO2, 0,80 g de CH4, 4,6 g de Na ; Ca(OH)2, ibuprofène ;
CO2 3,6 L ; H2 et CO2 ; NaOH 3,00 g / 250,0 mL ; Na2SO4 0,050 mol/L ; diluer 25 fois vers 250,0 mL ;
0,80 mol/L, 5,0 mL → 200,0 mL ; poudre fer-soufre 50/50 ; mélange 4,8 L de CO2 et N2 ; épreuve : permanganate.
"""

_CHAPITRE = {
    "notion": 478,
    "titre": "Composition d’un système chimique",
    "parties": [
        "La quantité de matière",
        "Masse molaire et quantité de matière",
        "Le volume molaire d’un gaz",
        "Les espèces dissoutes",
        "La composition d’un mélange",
    ],
}
_P = _CHAPITRE["parties"]
_U = r"\ \mathrm{g\cdot mol^{-1}}"
_C = r"\ \mathrm{mol\cdot L^{-1}}"

_LISTE = [
    # ================================================================ quiz 1 : mole et masse molaire
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Du nombre d'entités à la mole",
        "partie": _P[0],
        "enonce": r"Un clou contient $3{,}01 \times 10^{23}$ atomes de fer. Donnée : $N_{\mathrm{A}} = 6{,}02 \times 10^{23}\ \mathrm{mol^{-1}}$. La quantité de matière de fer vaut :",
        "choix": [r"$0{,}500\ \mathrm{mol}$", r"$1{,}81 \times 10^{47}\ \mathrm{mol}$", r"$2{,}00\ \mathrm{mol}$", r"$3{,}01 \times 10^{23}\ \mathrm{mol}$"],
        "bonne": 0,
        "explication": r"""1. **Relation** : $N = n \times N_{\mathrm{A}}$, donc $n = \dfrac{N}{N_{\mathrm{A}}}$.
2. **Calcul** : $n = \dfrac{3{,}01 \times 10^{23}}{6{,}02 \times 10^{23}} = 0{,}500\ \mathrm{mol}$ (figure).
3. **Contrôle** : $3{,}01$ est la moitié de $6{,}02$ : le clou contient un demi-paquet d'Avogadro, un nombre « à taille humaine ».

::: resultat
$n = 0{,}500\ \mathrm{mol}$ de fer.
:::

::: attention Erreur fréquente
Multiplier par $N_{\mathrm{A}}$ ($1{,}81 \times 10^{47}$) : pour passer du nombre d'entités aux moles, on **divise** par $N_{\mathrm{A}}$.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Les unités de n et de N",
        "partie": _P[0],
        "enonce": r"Le nombre d'entités $N$ d'un échantillon s'exprime en moles.",
        "reponse": False,
        "explication": r"""1. **Quantité de matière** : $n$ compte des **paquets** de $6{,}02 \times 10^{23}$ entités ; elle s'exprime en $\mathrm{mol}$.
2. **Nombre d'entités** : $N$ compte les atomes, molécules ou ions **un par un** ; c'est un nombre pur, sans unité (figure).
3. **Lien** : $N = n \times N_{\mathrm{A}}$ ; l'unité $\mathrm{mol^{-1}}$ de $N_{\mathrm{A}}$ « annule » les moles.

::: resultat
Faux : $N$ est sans unité ; c'est $n$ qui s'exprime en moles.
:::

::: attention Erreur fréquente
Confondre $n$ et $N$ : $N$ est toujours gigantesque (de l'ordre de $10^{20}$ ou plus), $n$ est un nombre « à taille humaine ».
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Une masse molaire avec parenthèses",
        "partie": _P[1],
        "enonce": r"Calculer la masse molaire de l'urée $\ce{CO(NH2)2}$. Données : $M(\ce{H}) = 1{,}0$ ; $M(\ce{C}) = 12{,}0$ ; $M(\ce{N}) = 14{,}0$ ; $M(\ce{O}) = 16{,}0" + _U + "$.",
        "nature": "nombre",
        "reponses": ["60"],
        "placeholder": "une masse molaire",
        "unite": "g/mol",
        "tolerance": 0.05,
        "acceptees": ["60", "60,0", "12+16+2*(14+2)"],
        "refusees": ["44", "46", "58", "30"],
        "explication": r"""1. **Compter les atomes** : la parenthèse $\ce{(NH2)2}$ multiplie tout son contenu par $2$ : $1$ C, $1$ O, $2$ N et $4$ H (figure).
2. **Multiplier** : $1 \times 12{,}0 + 1 \times 16{,}0 + 2 \times 14{,}0 + 4 \times 1{,}0$.
3. **Additionner** : $12{,}0 + 16{,}0 + 28{,}0 + 4{,}0 = 60{,}0\ \mathrm{g\cdot mol^{-1}}$.

::: resultat
$M(\ce{CO(NH2)2}) = 60{,}0\ \mathrm{g\cdot mol^{-1}}$.
:::

::: attention Erreur fréquente
Oublier que l'indice $2$ après la parenthèse porte sur **tout** le groupe $\ce{NH2}$ : on trouverait $44{,}0\ \mathrm{g\cdot mol^{-1}}$ au lieu de $60{,}0$.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Masse et quantité de matière",
        "partie": _P[1],
        "enonce": r"Associer chaque échantillon à sa quantité de matière. Données : $M(\ce{H}) = 1{,}0$ ; $M(\ce{C}) = 12{,}0$ ; $M(\ce{O}) = 16{,}0$ ; $M(\ce{Na}) = 23{,}0" + _U + "$.",
        "gauche": [r"$27\ \mathrm{g}$ d'eau $\ce{H2O}$", r"$4{,}4\ \mathrm{g}$ de dioxyde de carbone $\ce{CO2}$",
                   r"$0{,}80\ \mathrm{g}$ de méthane $\ce{CH4}$", r"$4{,}6\ \mathrm{g}$ de sodium $\ce{Na}$"],
        "droite": [r"$1{,}5\ \mathrm{mol}$", r"$0{,}10\ \mathrm{mol}$", r"$0{,}050\ \mathrm{mol}$", r"$0{,}20\ \mathrm{mol}$"],
        "explication": r"""1. **Masses molaires** : $M(\ce{H2O}) = 18{,}0$ ; $M(\ce{CO2}) = 44{,}0$ ; $M(\ce{CH4}) = 16{,}0$ ; $M(\ce{Na}) = 23{,}0\ \mathrm{g\cdot mol^{-1}}$.
2. **Relation** : $n = \dfrac{m}{M}$, avec $m$ en grammes (figure).
3. **Calculs** : $\dfrac{27}{18{,}0} = 1{,}5$ ; $\dfrac{4{,}4}{44{,}0} = 0{,}10$ ; $\dfrac{0{,}80}{16{,}0} = 0{,}050$ ; $\dfrac{4{,}6}{23{,}0} = 0{,}20\ \mathrm{mol}$.

::: resultat
Eau : $1{,}5\ \mathrm{mol}$ ; dioxyde de carbone : $0{,}10\ \mathrm{mol}$ ; méthane : $0{,}050\ \mathrm{mol}$ ; sodium : $0{,}20\ \mathrm{mol}$.
:::

::: attention Erreur fréquente
Croire que la plus grande masse donne toujours le plus de moles : $4{,}6\ \mathrm{g}$ de sodium font $0{,}20\ \mathrm{mol}$, plus que $4{,}4\ \mathrm{g}$ de $\ce{CO2}$ ($0{,}10\ \mathrm{mol}$), car $M(\ce{Na})$ est plus petite.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Masses molaires et unités",
        "partie": _P[1],
        "enonce": r"Cocher les affirmations justes. Données : $M(\ce{H}) = 1{,}0$ ; $M(\ce{O}) = 16{,}0$ ; $M(\ce{Na}) = 23{,}0$ ; $M(\ce{Ca}) = 40{,}1$ ; $M(\ce{Cu}) = 63{,}5" + _U + "$.",
        "choix": [
            r"$M(\ce{Na+}) = M(\ce{Na}) = 23{,}0" + _U + "$",
            r"Pour $400\ \mathrm{mg}$ d'ibuprofène ($M = 206{,}0\ \mathrm{g\cdot mol^{-1}}$) : $n = \dfrac{400}{206{,}0}\ \mathrm{mol}$",
            r"$M(\ce{Ca(OH)2}) = 40{,}1 + 2 \times 17{,}0 = 74{,}1" + _U + "$",
            r"Une mole de dihydrogène $\ce{H2}$ a une masse de $1{,}0\ \mathrm{g}$",
            r"Une mole d'atomes de cuivre a une masse de $63{,}5\ \mathrm{g}$",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Ion** : la masse des électrons est négligeable : $M(\ce{Na+}) = M(\ce{Na})$ : juste.
2. **Unités** : $M$ est en $\mathrm{g\cdot mol^{-1}}$, donc $m$ doit être en grammes : $400\ \mathrm{mg} = 0{,}400\ \mathrm{g}$ et $n = \dfrac{0{,}400}{206{,}0} \approx 1{,}94 \times 10^{-3}\ \mathrm{mol}$ : faux (figure).
3. **Parenthèse** : $\ce{(OH)2}$ apporte $2 \times (16{,}0 + 1{,}0) = 34{,}0$ : $M = 74{,}1\ \mathrm{g\cdot mol^{-1}}$ : juste.
4. **Dihydrogène** : $\ce{H2}$ compte deux atomes : $M = 2{,}0\ \mathrm{g\cdot mol^{-1}}$, une mole pèse $2{,}0\ \mathrm{g}$ : faux.
5. **Définition** : la masse molaire atomique est la masse d'une mole d'atomes : $63{,}5\ \mathrm{g}$ : juste.

::: resultat
Justes : $M(\ce{Na+}) = 23{,}0\ \mathrm{g\cdot mol^{-1}}$ ; $M(\ce{Ca(OH)2}) = 74{,}1\ \mathrm{g\cdot mol^{-1}}$ ; une mole de cuivre pèse $63{,}5\ \mathrm{g}$.
:::

::: attention Erreur fréquente
Garder une masse en milligrammes avec $M$ en $\mathrm{g\cdot mol^{-1}}$ : le résultat est mille fois trop grand.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : gaz et solutions
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Volume molaire",
        "partie": _P[2],
        "enonce": r"À $20\ ^\circ\mathrm{C}$ et $1\,013\ \mathrm{hPa}$ ($V_{\mathrm{m}} = 24{,}0\ \mathrm{L\cdot mol^{-1}}$), $3{,}6\ \mathrm{L}$ de dioxyde de carbone contiennent :",
        "choix": [r"$0{,}15\ \mathrm{mol}$", r"$86\ \mathrm{mol}$", r"$0{,}16\ \mathrm{mol}$", r"$6{,}7\ \mathrm{mol}$"],
        "bonne": 0,
        "explication": r"""1. **Relation** : pour un gaz, $n = \dfrac{V}{V_{\mathrm{m}}}$, avec $V$ en litres.
2. **Calcul** : $n = \dfrac{3{,}6}{24{,}0} = 0{,}15\ \mathrm{mol}$ (figure).
3. **Conditions** : à $20\ ^\circ\mathrm{C}$, on prend $24{,}0\ \mathrm{L\cdot mol^{-1}}$ ; $22{,}4$ ne vaut qu'à $0\ ^\circ\mathrm{C}$ (il donnerait $0{,}16\ \mathrm{mol}$).

::: resultat
$n = 0{,}15\ \mathrm{mol}$ de dioxyde de carbone.
:::

::: attention Erreur fréquente
Multiplier par $V_{\mathrm{m}}$ ($86\ \mathrm{mol}$) ou diviser $V_{\mathrm{m}}$ par $V$ : $n = \dfrac{V}{V_{\mathrm{m}}}$, contrôle des unités : $\dfrac{\mathrm{L}}{\mathrm{L\cdot mol^{-1}}} = \mathrm{mol}$.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Même volume, mêmes conditions",
        "partie": _P[2],
        "enonce": r"À la même température et sous la même pression, $1{,}0\ \mathrm{L}$ de dihydrogène et $1{,}0\ \mathrm{L}$ de dioxyde de carbone contiennent le même nombre de molécules.",
        "reponse": True,
        "explication": r"""1. **Volume molaire** : dans les mêmes conditions, une mole de **n'importe quel gaz** occupe le même volume $V_{\mathrm{m}}$.
2. **Conséquence** : $n = \dfrac{V}{V_{\mathrm{m}}}$ est le même pour les deux gaz, donc $N = n \times N_{\mathrm{A}}$ aussi (figure).
3. **Pourquoi** : les molécules d'un gaz sont très éloignées ; leur taille ne compte pas, seul leur nombre compte.

::: resultat
Vrai : même volume, même température, même pression : même nombre de molécules (mais pas la même masse).
:::

::: attention Erreur fréquente
Penser que les grosses molécules de $\ce{CO2}$ prennent plus de place : dans un gaz, le volume propre des molécules est négligeable.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Concentration en quantité de matière",
        "partie": _P[3],
        "enonce": r"On dissout $3{,}00\ \mathrm{g}$ d'hydroxyde de sodium $\ce{NaOH}$ ($M = 40{,}0\ \mathrm{g\cdot mol^{-1}}$) dans une fiole jaugée de $250{,}0\ \mathrm{mL}$. Calculer la concentration en quantité de matière de la solution.",
        "nature": "nombre",
        "reponses": ["0,3"],
        "placeholder": "une concentration",
        "unite": "mol/L",
        "tolerance": 0.001,
        "acceptees": ["0,3", "0,300", "3/40/0,25"],
        "refusees": ["0,0003", "0,075", "12", "0,012"],
        "explication": r"""1. **Quantité de soluté** : $n = \dfrac{m}{M} = \dfrac{3{,}00}{40{,}0} = 7{,}50 \times 10^{-2}\ \mathrm{mol}$.
2. **Volume en litres** : $V = 250{,}0\ \mathrm{mL} = 0{,}2500\ \mathrm{L}$ (figure).
3. **Concentration** : $c = \dfrac{n}{V} = \dfrac{7{,}50 \times 10^{-2}}{0{,}2500} = 0{,}300\ \mathrm{mol\cdot L^{-1}}$.

::: resultat
$c = 0{,}300\ \mathrm{mol\cdot L^{-1}}$.
:::

::: attention Erreur fréquente
Diviser par $250$ au lieu de $0{,}2500$ : le volume doit être en litres ; on trouverait $3 \times 10^{-4}\ \mathrm{mol\cdot L^{-1}}$, mille fois trop peu.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Préparer une solution par dissolution",
        "partie": _P[3],
        "enonce": r"Remettre dans l'ordre les étapes de la préparation d'une solution par dissolution d'un solide.",
        "etapes": [
            r"Calculer la masse à peser : $m = c \times V \times M$",
            r"Peser cette masse dans une coupelle, sur une balance tarée",
            r"Introduire le solide dans la fiole jaugée avec un entonnoir, puis rincer coupelle et entonnoir",
            r"Remplir la fiole aux trois quarts, boucher et agiter jusqu'à dissolution",
            r"Compléter au trait de jauge, boucher et homogénéiser",
        ],
        "explication": r"""1. **Calculer** : $n = c \times V$, puis $m = n \times M$.
2. **Peser** : sur une balance tarée, dans une coupelle.
3. **Introduire** : tout le solide doit arriver dans la fiole ; l'eau de rinçage y est recueillie (figure).
4. **Dissoudre puis ajuster** : on dissout d'abord dans un volume plus petit, puis on complète jusqu'au trait de jauge et on homogénéise.

::: resultat
Calculer, peser, introduire et rincer, dissoudre aux trois quarts, compléter au trait de jauge et homogénéiser.
:::

::: attention Erreur fréquente
Compléter au trait de jauge avant que le solide soit dissous : on ne peut plus agiter efficacement, et le volume final peut varier pendant la dissolution.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Concentrations des ions",
        "partie": _P[3],
        "enonce": r"Une solution de sulfate de sodium $\ce{Na2SO4}$ a une concentration en soluté apporté $c = 0{,}050\ \mathrm{mol\cdot L^{-1}}$. Données : $M(\ce{Na}) = 23{,}0$ ; $M(\ce{S}) = 32{,}1$ ; $M(\ce{O}) = 16{,}0\ \mathrm{g\cdot mol^{-1}}$. Cocher les affirmations justes.",
        "choix": [
            r"$[\ce{Na+}] = 0{,}10" + _C + "$",
            r"$[\ce{SO4^{2-}}] = 0{,}050" + _C + "$",
            r"$[\ce{Na+}] = 0{,}050" + _C + "$",
            r"Sa concentration en masse vaut environ $7{,}1\ \mathrm{g\cdot L^{-1}}$",
            r"Sa concentration en masse est la masse volumique de la solution",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Dissolution** : $\ce{Na2SO4 -> 2 Na+ + SO4^{2-}}$ : chaque unité libère **deux** ions sodium et **un** ion sulfate (figure).
2. **Ions** : $[\ce{Na+}] = 2 \times 0{,}050 = 0{,}10\ \mathrm{mol\cdot L^{-1}}$ (et non $0{,}050$) ; $[\ce{SO4^{2-}}] = 0{,}050\ \mathrm{mol\cdot L^{-1}}$.
3. **Masse molaire** : $M = 2 \times 23{,}0 + 32{,}1 + 4 \times 16{,}0 = 142{,}1\ \mathrm{g\cdot mol^{-1}}$.
4. **Concentration en masse** : $t = c \times M = 0{,}050 \times 142{,}1 \approx 7{,}1\ \mathrm{g\cdot L^{-1}}$ : juste.
5. **Masse volumique** : $\rho$ est la masse de la solution entière par litre (environ $1\,000\ \mathrm{g\cdot L^{-1}}$), pas celle du soluté : faux.

::: resultat
Justes : $[\ce{Na+}] = 0{,}10\ \mathrm{mol\cdot L^{-1}}$ ; $[\ce{SO4^{2-}}] = 0{,}050\ \mathrm{mol\cdot L^{-1}}$ ; $t \approx 7{,}1\ \mathrm{g\cdot L^{-1}}$.
:::

::: attention Erreur fréquente
Donner à chaque ion la concentration du soluté : on lit les coefficients de l'équation de dissolution, ici $2$ pour $\ce{Na+}$.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : dilution et mélanges
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Volume à prélever",
        "partie": _P[3],
        "enonce": r"On veut diluer $25$ fois une solution mère pour préparer $250{,}0\ \mathrm{mL}$ de solution fille. Le volume de solution mère à prélever est :",
        "choix": [r"$10{,}0\ \mathrm{mL}$", r"$25{,}0\ \mathrm{mL}$", r"$6\,250\ \mathrm{mL}$", r"$225{,}0\ \mathrm{mL}$"],
        "bonne": 0,
        "explication": r"""1. **Facteur de dilution** : $F = \dfrac{V_1}{V_0} = 25$.
2. **Volume prélevé** : $V_0 = \dfrac{V_1}{F} = \dfrac{250{,}0}{25} = 10{,}0\ \mathrm{mL}$.
3. **Verrerie** : pipette jaugée de $10{,}0\ \mathrm{mL}$, fiole jaugée de $250{,}0\ \mathrm{mL}$ complétée au trait de jauge (figure).

::: resultat
On prélève $V_0 = 10{,}0\ \mathrm{mL}$ de solution mère.
:::

::: attention Erreur fréquente
Multiplier au lieu de diviser ($6\,250\ \mathrm{mL}$) : le volume prélevé est toujours **plus petit** que le volume de la fiole.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Concentration après dilution",
        "partie": _P[3],
        "enonce": r"On prélève $5{,}0\ \mathrm{mL}$ d'une solution à $0{,}80\ \mathrm{mol\cdot L^{-1}}$ et on complète à $200{,}0\ \mathrm{mL}$ dans une fiole jaugée. Calculer la concentration de la solution fille.",
        "nature": "nombre",
        "reponses": ["0,02"],
        "placeholder": "une concentration",
        "unite": "mol/L",
        "tolerance": 0.0005,
        "acceptees": ["0,02", "0,020", "0,8*5/200"],
        "refusees": ["32", "0,2", "0,0002", "0,04"],
        "explication": r"""1. **Conservation du soluté** : la quantité prélevée se retrouve dans la fiole : $c_0 V_0 = c_1 V_1$.
2. **Quantité prélevée** : $n = 0{,}80 \times 5{,}0 \times 10^{-3} = 4{,}0 \times 10^{-3}\ \mathrm{mol}$ (figure).
3. **Concentration fille** : $c_1 = \dfrac{c_0 V_0}{V_1} = \dfrac{0{,}80 \times 5{,}0}{200{,}0} = 0{,}020\ \mathrm{mol\cdot L^{-1}}$ ; facteur de dilution $40$.

::: resultat
$c_1 = 0{,}020\ \mathrm{mol\cdot L^{-1}}$.
:::

::: attention Erreur fréquente
Inverser les volumes ($c_1 = 0{,}80 \times \dfrac{200}{5} = 32\ \mathrm{mol\cdot L^{-1}}$) : une solution fille est toujours **moins** concentrée que la solution mère.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Pourcentages massiques",
        "partie": _P[4],
        "enonce": r"Un mélange de poudres contient, en masse, $50\ \%$ de fer et $50\ \%$ de soufre. Il contient donc autant de moles de fer que de soufre. Données : $M(\ce{Fe}) = 55{,}8$ ; $M(\ce{S}) = 32{,}1" + _U + "$.",
        "reponse": False,
        "explication": r"""1. **Masses** : pour $10{,}0\ \mathrm{g}$ de mélange, $5{,}0\ \mathrm{g}$ de fer et $5{,}0\ \mathrm{g}$ de soufre.
2. **Quantités** : $n(\ce{Fe}) = \dfrac{5{,}0}{55{,}8} \approx 0{,}090\ \mathrm{mol}$ ; $n(\ce{S}) = \dfrac{5{,}0}{32{,}1} \approx 0{,}16\ \mathrm{mol}$ (figure).
3. **Comparaison** : les masses molaires diffèrent, donc des masses égales ne contiennent pas le même nombre de moles.

::: resultat
Faux : il y a environ $0{,}090\ \mathrm{mol}$ de fer pour $0{,}16\ \mathrm{mol}$ de soufre dans $10{,}0\ \mathrm{g}$ de mélange.
:::

::: attention Erreur fréquente
Lire des pourcentages en masse comme des pourcentages en quantité de matière : on calcule chaque masse, puis $n = \dfrac{m}{M}$ avec la masse molaire de **chaque** constituant.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Approfondissement",
        "theme": "La bonne relation pour chaque espèce",
        "partie": _P[4],
        "enonce": r"Pour décrire un système chimique, associer chaque espèce à la relation qui donne sa quantité de matière.",
        "gauche": [r"Un solide pesé", r"Un liquide mesuré à l'éprouvette", r"Un gaz recueilli", r"Un soluté dans une solution"],
        "droite": [r"$n = \dfrac{m}{M}$", r"$n = \dfrac{\rho \times V}{M}$", r"$n = \dfrac{V}{V_{\mathrm{m}}}$", r"$n = c \times V$"],
        "explication": r"""1. **Solide** : on connaît sa masse : $n = \dfrac{m}{M}$.
2. **Liquide** : on connaît son volume ; on calcule d'abord sa masse $m = \rho V$, puis $n = \dfrac{m}{M}$ (figure).
3. **Gaz** : on connaît son volume : $n = \dfrac{V}{V_{\mathrm{m}}}$, avec le volume molaire des conditions de l'expérience.
4. **Soluté** : on connaît la concentration et le volume de solution : $n = c \times V$.

::: resultat
Solide : $n = \frac{m}{M}$ ; liquide : $n = \frac{\rho V}{M}$ ; gaz : $n = \frac{V}{V_{\mathrm{m}}}$ ; soluté : $n = cV$.
:::

::: attention Erreur fréquente
Utiliser le volume molaire pour un liquide : $V_{\mathrm{m}}$ ne s'applique qu'aux **gaz** ; pour un liquide, on passe par la masse.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Un mélange gazeux",
        "partie": _P[4],
        "enonce": r"Un flacon contient $4{,}8\ \mathrm{L}$ d'un mélange gazeux à $20\ ^\circ\mathrm{C}$ et $1\,013\ \mathrm{hPa}$ ($V_{\mathrm{m}} = 24{,}0\ \mathrm{L\cdot mol^{-1}}$) : $25\ \%$ de dioxyde de carbone et $75\ \%$ de diazote, en volume. Données : $M(\ce{C}) = 12{,}0$ ; $M(\ce{N}) = 14{,}0$ ; $M(\ce{O}) = 16{,}0\ \mathrm{g\cdot mol^{-1}}$. Cocher les affirmations justes.",
        "choix": [
            r"Le flacon contient $0{,}20\ \mathrm{mol}$ de gaz",
            r"$n(\ce{CO2}) = 0{,}050\ \mathrm{mol}$",
            r"En masse aussi, le mélange contient $25\ \%$ de $\ce{CO2}$",
            r"La masse de diazote vaut $4{,}2\ \mathrm{g}$",
            r"$n(\ce{CO2}) = \dfrac{0{,}25 \times 4{,}8}{22{,}4}\ \mathrm{mol}$",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Gaz total** : $n = \dfrac{4{,}8}{24{,}0} = 0{,}20\ \mathrm{mol}$ : juste.
2. **Pourcentages en volume** : tous les gaz ont le même $V_{\mathrm{m}}$, donc ce sont aussi des pourcentages en quantité : $n(\ce{CO2}) = 0{,}25 \times 0{,}20 = 0{,}050\ \mathrm{mol}$ : juste ; $n(\ce{N2}) = 0{,}15\ \mathrm{mol}$.
3. **Masses** : $m(\ce{CO2}) = 0{,}050 \times 44{,}0 = 2{,}2\ \mathrm{g}$ ; $m(\ce{N2}) = 0{,}15 \times 28{,}0 = 4{,}2\ \mathrm{g}$ : juste (figure).
4. **Pourcentage en masse** : $\dfrac{2{,}2}{2{,}2 + 4{,}2} \approx 34\ \%$, pas $25\ \%$ : faux.
5. **Volume molaire** : à $20\ ^\circ\mathrm{C}$, c'est $24{,}0\ \mathrm{L\cdot mol^{-1}}$ et non $22{,}4$ : faux.

::: resultat
Justes : $0{,}20\ \mathrm{mol}$ de gaz ; $n(\ce{CO2}) = 0{,}050\ \mathrm{mol}$ ; $4{,}2\ \mathrm{g}$ de diazote.
:::

::: attention Erreur fréquente
Garder les pourcentages en volume pour les masses : les molécules n'ont pas la même masse molaire ($44{,}0$ contre $28{,}0\ \mathrm{g\cdot mol^{-1}}$).
:::""",
        "figure_corrige": "c5_corrige",
    },
]

import importlib.util as _ilu  # noqa: E402
from pathlib import Path as _Path  # noqa: E402

_spec = _ilu.spec_from_file_location("exercice_478", _Path(__file__).resolve().parent / "exercice.py")
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "La mole et la masse molaire",
        "intro": "Compter des entités, unités de n et de N, masse molaire avec parenthèses, passer de la masse aux moles.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Gaz et solutions",
        "intro": "Volume molaire, loi des gaz à volume égal, concentration, préparer une solution, concentrations des ions.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Dilution et mélanges",
        "intro": "Volume à prélever, concentration après dilution, pourcentages massiques, la bonne relation, un mélange de gaz.",
        "duree": 8,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
