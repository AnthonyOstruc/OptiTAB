# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Lumière : ondes et photons » (physique-chimie Première, notion 497).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py (λ = c/ν, E = hc/λ, conversions J ↔ eV, N = P/E,
écarts entre niveaux « haut moins bas », domaines, programmes Python EXÉCUTÉS). Parties = sections I à V du cours
(cours_499.txt) ; 5 parties → quiz _P[0:2], _P[2:4], _P[3:5].
Situations différentes du cours et des exercices : Wi-Fi à 5,0 GHz, puissance d'un laser et énergie des photons,
balise de détresse à 406 MHz, quatre radiations (300, 450, 700 et 1 550 nm), laser Blu-ray de 405 nm et 5,0 mW,
niveaux simplifiés du lithium (−5,39 ; −3,54 ; −2,02 ; −1,51 eV), raies du lithium dans une flamme de feu
d'artifice, enseigne au néon, quatre spectres, programmes (énergie en joules à 1,31 µm, néon à 1,94 eV, UV et
liaison de 3,6 eV) ; épreuve : les aurores polaires (oxygène).
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_497", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 497,
    "titre": "Lumière : ondes et photons",
    "parties": [
        "La lumière, une onde électromagnétique",
        "Le photon",
        "Les niveaux d’énergie d’un atome",
        "Spectres de raies",
        "Calculer des énergies de photons avec Python",
    ],
}
_P = _CHAPITRE["parties"]

_DONNEES = r"Données : $h = 6{,}63 \times 10^{-34}$ J$\cdot$s ; $c = 3{,}00 \times 10^{8}\ \text{m}\cdot\text{s}^{-1}$ ; $1$ eV $= 1{,}60 \times 10^{-19}$ J."
_LITHIUM = r"Niveaux d'énergie simplifiés de l'atome de lithium : $E_1 = -5{,}39$ eV (fondamental), $E_2 = -3{,}54$ eV, $E_3 = -2{,}02$ eV et $E_4 = -1{,}51$ eV."

_LISTE = [
    # ================================================================ quiz 1 : ondes électromagnétiques et photons
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le domaine du Wi-Fi",
        "partie": _P[0],
        "enonce": r"Une box internet émet son signal Wi-Fi à la fréquence $\nu = 5{,}0$ GHz. Dans quel domaine des ondes électromagnétiques se situe cette onde ? Donnée : $c = 3{,}00 \times 10^{8}\ \text{m}\cdot\text{s}^{-1}$.",
        "choix": ["Les rayons X", "L'ultraviolet", "L'infrarouge", "Les micro-ondes"],
        "bonne": 3,
        "explication": r"""1. **Conversion** : $\nu = 5{,}0$ GHz $= 5{,}0 \times 10^{9}$ Hz.
2. **Longueur d'onde** : $\lambda = \dfrac{c}{\nu} = \dfrac{3{,}00 \times 10^{8}}{5{,}0 \times 10^{9}} = 6{,}0 \times 10^{-2}$ m, soit $6{,}0$ cm.
3. **Domaine** : entre $1$ mm et $1$ m, on est dans les micro-ondes (figure), comme pour un four à micro-ondes.

::: resultat
$\lambda = 6{,}0$ cm : le Wi-Fi utilise des micro-ondes.
:::

::: attention Erreur fréquente
Oublier de convertir les gigahertz en hertz : avec $\nu = 5{,}0$, on trouve $6 \times 10^{7}$ m, une valeur absurde.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Puissance d'un laser et énergie des photons",
        "partie": _P[1],
        "enonce": r"On remplace un laser par un laser de même couleur deux fois plus puissant. Chacun des photons émis transporte alors deux fois plus d'énergie.",
        "reponse": False,
        "explication": r"""1. **Énergie d'un photon** : $E = \dfrac{h \times c}{\lambda}$ ne dépend que de la longueur d'onde ; même couleur, même $\lambda$, donc même $E$.
2. **Puissance** : $P = N \times E$ ; si $P$ double et $E$ ne change pas, c'est le nombre $N$ de photons émis par seconde qui double (figure).
3. **Conclusion** : un faisceau plus puissant contient plus de photons, pas des photons plus énergétiques.

::: resultat
Faux : chaque photon garde la même énergie ; le laser émet deux fois plus de photons par seconde.
:::

::: attention Erreur fréquente
Confondre l'énergie d'un photon et l'énergie transportée par tout le faisceau : seule la seconde augmente avec la puissance.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La balise de détresse",
        "partie": _P[0],
        "enonce": r"En cas de naufrage, une balise de détresse émet un signal vers des satellites à la fréquence $\nu = 406$ MHz. Quelle est la longueur d'onde de ce signal dans le vide, en centimètres ? Donnée : $c = 3{,}00 \times 10^{8}\ \text{m}\cdot\text{s}^{-1}$.",
        "nature": "nombre",
        "reponses": ["73,9"],
        "acceptees": ["73,9", "74", "73,89"],
        "refusees": ["0,739", "7,39", "1,35"],
        "tolerance": 0.2,
        "unite": "cm",
        "placeholder": "longueur d'onde",
        "explication": r"""1. **Conversion** : $\nu = 406$ MHz $= 4{,}06 \times 10^{8}$ Hz.
2. **Calcul** : $\lambda = \dfrac{c}{\nu} = \dfrac{3{,}00 \times 10^{8}}{4{,}06 \times 10^{8}} = 0{,}739$ m (figure).
3. **En centimètres** : $0{,}739$ m $= 73{,}9$ cm.

::: resultat
$\lambda \approx 73{,}9$ cm.
:::

::: attention Erreur fréquente
Donner $0{,}739$ sans changer d'unité : la relation donne des mètres, il faut multiplier par $100$ pour des centimètres.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Quatre radiations, quatre énergies",
        "partie": _P[1],
        "enonce": r"Associer chaque radiation à l'énergie de ses photons. " + _DONNEES,
        "gauche": [
            r"Ultraviolet du Soleil, $\lambda = 300$ nm",
            r"Diode bleue d'un écran, $\lambda = 450$ nm",
            r"Diode rouge d'un feu de vélo, $\lambda = 700$ nm",
            r"Infrarouge d'une fibre optique, $\lambda = 1\,550$ nm",
        ],
        "droite": [r"$4{,}14$ eV", r"$2{,}76$ eV", r"$1{,}78$ eV", r"$0{,}802$ eV"],
        "explication": r"""1. **Relation** : $E = \dfrac{h \times c}{\lambda}$, avec $h \times c = 1{,}989 \times 10^{-25}$ J$\cdot$m et $\lambda$ en mètres ; puis on divise par $1{,}60 \times 10^{-19}$ pour avoir des eV.
2. **Exemple** : pour $300$ nm, $E = \dfrac{1{,}989 \times 10^{-25}}{3{,}00 \times 10^{-7}} = 6{,}63 \times 10^{-19}$ J $= 4{,}14$ eV.
3. **Sans tout recalculer** : $E$ est inversement proportionnelle à $\lambda$ : la plus courte longueur d'onde a la plus grande énergie (figure) ; $450$ nm donne $2{,}76$ eV, $700$ nm $1{,}78$ eV, $1\,550$ nm $0{,}802$ eV.

::: resultat
$300$ nm : $4{,}14$ eV ; $450$ nm : $2{,}76$ eV ; $700$ nm : $1{,}78$ eV ; $1\,550$ nm : $0{,}802$ eV.
:::

::: attention Erreur fréquente
Penser que l'énergie augmente avec la longueur d'onde : c'est l'inverse, l'ultraviolet est plus énergétique que l'infrarouge.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le laser d'un lecteur Blu-ray",
        "partie": _P[1],
        "enonce": r"Un lecteur Blu-ray lit les disques avec un laser violet de longueur d'onde $\lambda = 405$ nm et de puissance $P = 5{,}0$ mW. Cocher les affirmations justes. " + _DONNEES,
        "choix": [
            r"Chaque photon transporte environ $4{,}9 \times 10^{-19}$ J",
            r"Si l'on doublait la puissance, chaque photon transporterait $9{,}8 \times 10^{-19}$ J",
            r"Le laser émet environ $1{,}0 \times 10^{16}$ photons par seconde",
            "Un laser rouge de même puissance émettrait moins de photons par seconde",
            "Les photons de ce laser sont plus énergétiques que ceux d'un laser rouge",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Énergie d'un photon** : $E = \dfrac{h \times c}{\lambda} = \dfrac{1{,}989 \times 10^{-25}}{4{,}05 \times 10^{-7}} = 4{,}91 \times 10^{-19}$ J, soit $3{,}07$ eV : juste. Elle ne dépend pas de la puissance : l'affirmation « en doublant la puissance, chaque photon transporterait $9{,}8 \times 10^{-19}$ J » est fausse.
2. **Nombre de photons** : $N = \dfrac{P}{E} = \dfrac{5{,}0 \times 10^{-3}}{4{,}91 \times 10^{-19}} = 1{,}0 \times 10^{16}$ photons par seconde : juste (figure).
3. **Laser rouge** : ses photons ont une plus grande longueur d'onde, donc moins d'énergie ; pour la même puissance, il en faut **plus** chaque seconde : faux. Les photons violets sont plus énergétiques : juste.

::: resultat
Justes : $4{,}9 \times 10^{-19}$ J par photon, $1{,}0 \times 10^{16}$ photons par seconde, photons plus énergétiques que ceux d'un laser rouge.
:::

::: attention Erreur fréquente
Oublier de convertir les milliwatts en watts : $N = \dfrac{5{,}0}{4{,}91 \times 10^{-19}}$ donne un résultat mille fois trop grand.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : niveaux d'énergie et spectres
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Un atome de lithium qui se désexcite",
        "partie": _P[2],
        "enonce": _LITHIUM + r" Un atome de lithium passe du niveau $E_2$ au niveau $E_1$. Que se passe-t-il ?",
        "choix": [
            r"Il absorbe un photon de $1{,}85$ eV",
            r"Il émet un photon de $1{,}85$ eV",
            r"Il émet un photon de $8{,}93$ eV",
            r"Il émet un photon de $3{,}54$ eV",
        ],
        "bonne": 1,
        "explication": r"""1. **Sens de la transition** : l'atome descend d'un niveau haut ($E_2$) vers un niveau bas ($E_1$) : il perd de l'énergie, il **émet** un photon.
2. **Énergie du photon** : écart « haut moins bas » : $E_2 - E_1 = -3{,}54 - (-5{,}39) = 1{,}85$ eV (figure).
3. **Contrôle** : un écart entre niveaux est toujours positif ; $8{,}93$ eV viendrait d'une addition des deux valeurs, sans signification.

::: resultat
L'atome émet un photon de $1{,}85$ eV.
:::

::: attention Erreur fréquente
Additionner les valeurs absolues des niveaux ($3{,}54 + 5{,}39$) : il faut faire la différence $E_2 - E_1$ en gardant les signes.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Émission et absorption du lithium",
        "partie": _P[3],
        "enonce": r"Dans une flamme, des atomes de lithium émettent une raie rouge. De la vapeur de lithium froide, éclairée en lumière blanche, absorbe cette radiation rouge à une longueur d'onde différente de celle de la raie d'émission.",
        "reponse": False,
        "explication": r"""1. **Origine des raies** : une raie correspond à un écart entre deux niveaux d'énergie de l'atome.
2. **Même écart** : l'émission (de $E_2$ vers $E_1$) et l'absorption (de $E_1$ vers $E_2$) mettent en jeu le même écart, donc des photons de même énergie et de même longueur d'onde (figure).
3. **Conséquence** : la raie noire du spectre d'absorption se trouve exactement à la place de la raie colorée du spectre d'émission.

::: resultat
Faux : la raie d'absorption du lithium est à la même longueur d'onde que sa raie d'émission.
:::

::: attention Erreur fréquente
Croire que l'absorption « décale » la raie : c'est le même saut d'énergie, parcouru dans l'autre sens.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La raie orangée du lithium",
        "partie": _P[2],
        "enonce": _LITHIUM + r" Calculer, en nanomètres, la longueur d'onde du photon émis lors de la transition de $E_4$ à $E_2$. " + _DONNEES,
        "nature": "nombre",
        "reponses": ["612"],
        "acceptees": ["612", "612,4", "611", "613"],
        "refusees": ["246", "6,12", "0,612"],
        "tolerance": 1.5,
        "unite": "nm",
        "placeholder": "longueur d'onde",
        "explication": r"""1. **Écart** : $\Delta E = E_4 - E_2 = -1{,}51 - (-3{,}54) = 2{,}03$ eV $= 2{,}03 \times 1{,}60 \times 10^{-19} = 3{,}248 \times 10^{-19}$ J.
2. **Longueur d'onde** : $\lambda = \dfrac{h \times c}{\Delta E} = \dfrac{1{,}989 \times 10^{-25}}{3{,}248 \times 10^{-19}} = 6{,}12 \times 10^{-7}$ m (figure).
3. **En nanomètres** : $612$ nm, une radiation visible orangée ; la valeur mesurée, $610$ nm, en diffère peu à cause des arrondis.

::: resultat
$\lambda \approx 612$ nm.
:::

::: attention Erreur fréquente
Additionner $1{,}51$ et $3{,}54$ : on trouve $5{,}05$ eV et $246$ nm, faux ; l'écart se calcule « niveau haut moins niveau bas ».
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "La lumière d'une enseigne au néon",
        "partie": _P[3],
        "enonce": r"Une enseigne lumineuse est un tube de verre rempli de néon sous faible pression, soumis à une décharge électrique. Remettre dans l'ordre les étapes qui expliquent son spectre de raies.",
        "etapes": [
            "La décharge électrique fournit de l'énergie aux atomes de néon",
            "Les atomes passent de leur état fondamental à des états excités",
            "Ils redescendent vers des niveaux d'énergie plus bas",
            "Chaque descente émet un photon d'énergie égale à l'écart entre les deux niveaux",
            "Seules quelques longueurs d'onde sont émises : raies colorées sur fond noir",
        ],
        "explication": r"""1. **Excitation** : la décharge apporte de l'énergie ; les atomes montent vers des niveaux excités.
2. **Désexcitation** : un état excité est instable ; l'atome redescend vers un niveau plus bas en émettant un photon.
3. **Quantification** : l'énergie du photon vaut exactement l'écart entre deux niveaux ; comme les niveaux sont fixés, seules certaines longueurs d'onde sont possibles (figure).
4. **Spectre** : on observe un spectre d'émission de raies, dont les raies rouges donnent sa couleur à l'enseigne.

::: resultat
Décharge, excitation, désexcitation, émission de photons d'énergies précises, spectre de raies.
:::

::: attention Erreur fréquente
Penser que le gaz émet toutes les couleurs comme un filament chaud : un gaz sous faible pression n'émet que les radiations qui correspondent aux écarts entre ses niveaux.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le rouge d'un feu d'artifice",
        "partie": _P[3],
        "enonce": r"Des sels de lithium colorent en rouge certaines fusées de feu d'artifice. La figure donne le spectre de la lumière de la flamme. Données : raies d'émission du lithium dans le visible : $610$ nm et $671$ nm. Cocher les affirmations justes.",
        "figure": "b5_enonce",
        "choix": [
            "C'est un spectre d'émission de raies",
            "La flamme émet un spectre continu, car elle est très chaude",
            "Les deux raies montrent que la flamme contient du lithium",
            "De la vapeur de lithium froide éclairée en lumière blanche donnerait une raie noire à 671 nm",
            "Les photons de 671 nm sont plus énergétiques que ceux de 610 nm",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Type de spectre** : quelques raies colorées sur fond noir : spectre d'émission de raies, émis par un gaz excité : juste ; il n'est pas continu : faux.
2. **Identification** : les raies sont exactement aux longueurs d'onde du lithium, sa signature : juste.
3. **Absorption** : la raie de $671$ nm correspond à la transition entre le niveau fondamental et le premier niveau excité ; des atomes froids, dans l'état fondamental, absorbent ce même photon : raie noire à $671$ nm : juste (figure).
4. **Énergies** : $E = \dfrac{h \times c}{\lambda}$ : la plus grande longueur d'onde ($671$ nm) correspond aux photons les **moins** énergétiques : faux.

::: resultat
Justes : spectre d'émission de raies, présence de lithium, raie noire à $671$ nm en absorption.
:::

::: attention Erreur fréquente
Confondre « très chaud » et « spectre continu » : c'est un corps dense (filament, surface d'étoile) qui donne un spectre continu ; un gaz donne des raies.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : spectres et programmes
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Quelle source donne un spectre continu ?",
        "partie": _P[3],
        "enonce": r"Laquelle de ces sources de lumière donne un spectre continu ?",
        "choix": [
            "Une enseigne au néon",
            "Le filament d'une ampoule à incandescence",
            "Une lampe à vapeur de mercure",
            "Une flamme colorée par des sels de lithium",
        ],
        "bonne": 1,
        "explication": r"""1. **Spectre continu** : il est émis par un corps chaud et **dense**, solide ou liquide, comme un filament ou la surface d'une étoile.
2. **Spectres de raies** : un **gaz** excité (néon, vapeur de mercure, lithium dans une flamme) n'émet que certaines radiations (figure).
3. **Conclusion** : seul le filament, un métal solide porté à haute température, donne un spectre continu.

::: resultat
Le filament d'une ampoule à incandescence.
:::

::: attention Erreur fréquente
Croire que toute source très lumineuse donne un spectre continu : c'est la nature de la source (dense ou gazeuse) qui compte.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "L'unité affichée par un programme",
        "partie": _P[4],
        "enonce": r"""On considère le programme suivant, pour une radiation infrarouge de longueur d'onde $1{,}31\ \mu$m.

```python
h = 6.63e-34
c = 3.00e8
lam = 1.31e-6
E = h * c / lam
print(E)
```

Ce programme affiche l'énergie d'un photon en électronvolts.""",
        "reponse": False,
        "explication": r"""1. **Unités du calcul** : `h` est en J$\cdot$s, `c` en m$\cdot$s$^{-1}$ et `lam` en mètres : `h * c / lam` est en **joules**.
2. **Valeur** : le programme affiche environ $1{,}52 \times 10^{-19}$ J (figure).
3. **Pour des eV** : il faudrait diviser par $1{,}60 \times 10^{-19}$, par exemple `print(E / 1.60e-19)`, qui donnerait $0{,}949$ eV.

::: resultat
Faux : le programme affiche l'énergie en joules.
:::

::: attention Erreur fréquente
Oublier la conversion en électronvolts : un résultat de l'ordre de $10^{-19}$ est forcément en joules.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La raie rouge du néon",
        "partie": _P[4],
        "enonce": r"""Une raie rouge du néon correspond à un écart de $1{,}94$ eV entre deux niveaux. Quel nombre affiche ce programme ?

```python
h = 6.63e-34
c = 3.00e8
e = 1.60e-19
dE = 1.94
lam = h * c / (dE * e)
print(round(lam * 1e9))
```""",
        "nature": "nombre",
        "reponses": ["641"],
        "acceptees": ["641"],
        "refusees": ["6,41", "0,641", "1,94"],
        "tolerance": 0.4,
        "unite": "",
        "placeholder": "nombre affiché",
        "explication": r"""1. **Conversion** : `dE * e` est l'écart en joules : $1{,}94 \times 1{,}60 \times 10^{-19} = 3{,}104 \times 10^{-19}$ J.
2. **Longueur d'onde** : `lam` $= \dfrac{6{,}63 \times 10^{-34} \times 3{,}00 \times 10^{8}}{3{,}104 \times 10^{-19}} = 6{,}408 \times 10^{-7}$ m (figure).
3. **Affichage** : `lam * 1e9` la convertit en nanomètres ($640{,}8$) et `round` arrondit à l'entier : $641$.

::: resultat
Le programme affiche $641$ (en nanomètres).
:::

::: attention Erreur fréquente
Oublier que `lam * 1e9` convertit en nanomètres et répondre $6{,}41$ : le programme affiche bien un nombre de nanomètres, arrondi à l'unité.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Quatre sources, quatre spectres",
        "partie": _P[3],
        "enonce": r"La figure montre quatre spectres numérotés de 1 à 4, à la même échelle. Associer chaque source au spectre qu'elle donne.",
        "figure": "c4_enonce",
        "gauche": [
            "Filament d'une lampe halogène",
            "Tube d'hélium soumis à une décharge",
            "Lumière blanche après traversée de vapeur d'hélium froide",
            "Pointeur laser vert",
        ],
        "droite": [
            "Spectre 1 : bande continue de toutes les couleurs",
            "Spectre 2 : quelques raies colorées sur fond noir",
            "Spectre 3 : raies noires sur fond coloré",
            "Spectre 4 : une seule raie verte",
        ],
        "explication": r"""1. **Corps chaud et dense** : le filament donne un spectre continu : spectre 1.
2. **Gaz excité** : l'hélium du tube émet seulement certaines radiations : spectre d'émission de raies : spectre 2.
3. **Gaz froid traversé par de la lumière blanche** : il absorbe ces mêmes radiations : raies noires aux mêmes places : spectre 3 (figure).
4. **Laser** : sa lumière est monochromatique : une seule radiation, une seule raie : spectre 4.

::: resultat
Filament : spectre 1 ; tube d'hélium : spectre 2 ; vapeur froide : spectre 3 ; laser : spectre 4.
:::

::: attention Erreur fréquente
Confondre émission et absorption : raies colorées sur fond noir pour un gaz qui émet, raies noires sur fond coloré pour un gaz qui absorbe.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Les UV et les liaisons chimiques",
        "partie": _P[4],
        "enonce": r"""Pour casser une liaison carbone-carbone, il faut fournir environ $3{,}6$ eV. Ce programme compare à cette valeur l'énergie des photons de quatre radiations.

```python
h, c, e = 6.63e-34, 3.00e8, 1.60e-19
for nm in [280, 315, 400, 700]:
    E = h * c / (nm * 1e-9) / e
    print(nm, round(E, 2), E > 3.6)
```

Il affiche `280 4.44 True`, `315 3.95 True`, `400 3.11 False` et `700 1.78 False`. Cocher les affirmations justes.""",
        "choix": [
            "Les photons de 280 nm et de 315 nm peuvent casser cette liaison",
            "Le programme affiche les énergies en joules",
            "Un photon de 700 nm ne peut pas casser cette liaison, même dans une lumière rouge très intense",
            "Plus la longueur d'onde est grande, plus le photon est énergétique",
            "La dernière valeur de chaque ligne indique si l'énergie du photon dépasse 3,6 eV",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Le calcul** : `h * c / (nm * 1e-9)` est l'énergie en joules ($\lambda$ converti en mètres) ; la division par `e` la donne en **eV** : l'affirmation « le programme affiche les énergies en joules » est fausse.
2. **La comparaison** : `E > 3.6` vaut `True` si le photon apporte plus de $3{,}6$ eV : juste ; c'est le cas pour $280$ nm ($4{,}44$ eV) et $315$ nm ($3{,}95$ eV) : juste (figure).
3. **Intensité** : chaque photon de $700$ nm n'apporte que $1{,}78$ eV ; une lumière plus intense contient plus de photons, mais chacun reste insuffisant : juste.
4. **Sens de variation** : l'énergie diminue quand la longueur d'onde augmente : faux.

::: resultat
Justes : $280$ et $315$ nm cassent la liaison, $700$ nm jamais, le dernier nombre est la comparaison à $3{,}6$ eV.
:::

::: attention Erreur fréquente
Croire qu'une lumière très intense peut tout faire : c'est l'énergie de **chaque** photon qui décide s'il peut casser une liaison.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Ondes électromagnétiques et photons",
        "intro": "Le Wi-Fi, un laser plus puissant, une balise de détresse, quatre radiations, le laser d'un lecteur Blu-ray.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Niveaux d'énergie et spectres",
        "intro": "L'atome de lithium, émission et absorption, une raie orangée, une enseigne au néon, le rouge d'un feu d'artifice.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Spectres et programmes",
        "intro": "Le spectre d'un filament, l'unité d'un résultat, la raie rouge du néon, quatre spectres, les UV et les liaisons chimiques.",
        "duree": 8,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
