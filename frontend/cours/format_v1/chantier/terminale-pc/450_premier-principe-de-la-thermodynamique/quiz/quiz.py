# -*- coding: utf-8 -*-
"""Quiz du chapitre « Premier principe de la thermodynamique » (physique-chimie Terminale, notion 450).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (molécules comme le cours, transferts reçus en vert et cédés en orange, barres d'énergie
à l'échelle, courbes de température calculées). Vérifications : verif_quiz.py. Parties = sections du cours
(cours_451.txt).
Données différentes du cours (bouilloire 1,5 kg, radiateur 1 500 W, gaz 150 J / 50 J, cascade de 100 m, 500 g de
glace, mélange 200 g / 100 g, fer 100 g dans 300 g d'eau) et des exercices (pompe, café, ballon de football,
eau et cuivre 250 g, bouilloire 2 200 W, calorimètre, métal à identifier, chauffe-eau, freins, Joule, glaçons dans
un soda, bain) : glaçon qui fond, avion, bougie chauffe-plat, pâte à modeler, granit et bille d'acier, moteur à
gaz 900 J / 350 J, perceuse, cycliste, friteuse, aluminium dans 400 g d'eau, bac à glaçons, fer à cheval,
casserole oubliée sur le feu.
"""

_CHAPITRE = {
    "notion": 450,
    "titre": "Premier principe de la thermodynamique",
    "parties": [
        "L’énergie d’un système",
        "Le premier principe",
        "Système incompressible et capacité thermique",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : l'énergie d'un système
    {
        "id": "a1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Fusion et énergie interne",
        "partie": "L’énergie d’un système",
        "enonce": r"Un glaçon flotte dans un verre d'eau à $0\ ^\circ\mathrm{C}$ ; dix minutes plus tard, il a en partie fondu et le thermomètre indique toujours $0\ ^\circ\mathrm{C}$ (figure). Pendant ces dix minutes, l'énergie interne du système {eau + glace} a augmenté.",
        "figure": "a1_enonce",
        "reponse": True,
        "explication": r"""1. **Deux contributions** : l'énergie interne $U$ est la somme des énergies cinétiques d'agitation des molécules et de leurs énergies potentielles d'interaction.
2. **Agitation** : la température reste $0\ ^\circ\mathrm{C}$, l'agitation thermique moyenne ne change pas (figure : flèches de même longueur).
3. **Interactions** : en fondant, la glace perd sa structure ordonnée ; des liaisons entre molécules se rompent, ce qui demande de l'énergie, reçue de l'air de la pièce par transfert thermique. L'énergie potentielle d'interaction augmente, donc $U$ augmente.

::: resultat
Vrai : pendant une fusion, la température reste constante mais l'énergie interne augmente.
:::

::: attention Erreur fréquente
Croire que l'énergie interne ne dépend que de la température : lors d'un changement d'état, elle varie à température constante.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "associer",
        "niveau": "Découverte",
        "theme": "Énergie mécanique et énergie interne",
        "partie": "L’énergie d’un système",
        "enonce": r"Un avion de ligne vole à haute altitude. Associer chaque caractéristique du système {avion + passagers + air de la cabine + kérosène} à la forme d'énergie qu'elle traduit.",
        "gauche": [
            r"La vitesse de l'avion",
            r"L'altitude de l'avion",
            r"L'agitation des molécules d'air de la cabine",
            r"Les liaisons chimiques du kérosène",
        ],
        "droite": [
            r"Énergie cinétique macroscopique (dans $E_{\mathrm{m}}$)",
            r"Énergie potentielle de pesanteur (dans $E_{\mathrm{m}}$)",
            r"Énergie cinétique microscopique (dans $U$)",
            r"Énergie potentielle d'interaction (dans $U$)",
        ],
        "explication": r"""1. **Échelle macroscopique** : le mouvement d'ensemble (vitesse $v$) et la position (altitude $h$) de l'avion donnent son énergie mécanique $E_{\mathrm{m}} = E_{\mathrm{c}} + E_{\mathrm{pp}}$.
2. **Échelle microscopique** : l'agitation désordonnée des molécules donne les énergies cinétiques microscopiques ; les liaisons et attractions entre particules donnent les énergies potentielles d'interaction. Leur somme est l'énergie interne $U$.
3. **Bilan** : l'énergie totale du système est $E = E_{\mathrm{m}} + U$ (figure).

::: resultat
Vitesse : énergie cinétique macroscopique ; altitude : énergie potentielle de pesanteur ; agitation : énergie cinétique microscopique ; liaisons : énergie potentielle d'interaction.
:::

::: attention Erreur fréquente
Compter la vitesse de l'avion dans l'énergie interne : les molécules de l'avion vont toutes à la même vitesse d'ensemble, qui relève de l'énergie mécanique ; seule l'agitation désordonnée compte dans $U$.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "multi",
        "niveau": "Entraînement",
        "theme": "Quand l'énergie interne augmente-t-elle ?",
        "partie": "L’énergie d’un système",
        "enonce": r"Dans quelles situations l'énergie interne du système indiqué augmente-t-elle ?",
        "choix": [
            r"{eau d'une casserole} chauffée de $20$ à $60\ ^\circ\mathrm{C}$",
            r"{skieur} qui accélère dans une descente, sa température restant constante",
            r"{eau} qui bout à $100\ ^\circ\mathrm{C}$ et se transforme en vapeur",
            r"{canette de soda} sortie du réfrigérateur et posée au soleil",
            r"{thé} qui refroidit dans une tasse",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Température qui monte** (casserole, canette au soleil) : l'agitation thermique augmente, donc $U$ augmente.
2. **Vaporisation** à $100\ ^\circ\mathrm{C}$ : la température ne change pas, mais les molécules se séparent ; leurs énergies d'interaction augmentent, donc $U$ augmente.
3. **Skieur** : sa vitesse d'ensemble augmente, c'est son énergie **cinétique macroscopique**, donc $E_{\mathrm{m}}$, qui change ; à température constante, son énergie interne ne change pas.
4. **Thé qui refroidit** : l'agitation diminue, $U$ diminue.

::: resultat
L'énergie interne augmente pour l'eau chauffée, l'eau qui se vaporise et la canette au soleil.
:::

::: attention Erreur fréquente
Écarter la vaporisation parce que la température reste à $100\ ^\circ\mathrm{C}$ : un changement d'état modifie les énergies d'interaction, donc $U$.
:::""",
    },
    {
        "id": "a4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "L'énergie des liaisons : une bougie",
        "partie": "L’énergie d’un système",
        "enonce": r"Une bougie chauffe-plat contient $12\ \mathrm{g}$ de paraffine, qui brûle entièrement en $4{,}0\ \mathrm{h}$ (figure). La combustion d'un gramme de paraffine libère $42\ \mathrm{kJ}$, prélevés sur l'énergie des liaisons chimiques. Calculer la puissance moyenne transférée à la pièce, en watts.",
        "figure": "a4_enonce",
        "nature": "nombre",
        "reponses": ["35"],
        "placeholder": "en W",
        "tolerance": 0.5,
        "acceptees": ["35,0", "35"],
        "refusees": ["504", "2100", "0.035", "126"],
        "explication": r"""1. **Origine de l'énergie** : lors de la combustion, les atomes de la paraffine et du dioxygène se réarrangent en molécules plus stables ($\mathrm{CO_2}$, $\mathrm{H_2O}$) ; l'énergie libérée provient des énergies potentielles d'interaction, c'est-à-dire de l'énergie interne.
2. **Énergie libérée** : $E = 12 \times 42 = 504\ \mathrm{kJ} = 5{,}04 \times 10^{5}\ \mathrm{J}$.
3. **Durée en secondes** : $\Delta t = 4{,}0 \times 3\,600 = 14\,400\ \mathrm{s}$.
4. **Puissance** : $P = \dfrac{E}{\Delta t} = \dfrac{5{,}04 \times 10^{5}}{14\,400} \approx 35\ \mathrm{W}$ (figure).

::: resultat
$P \approx 35\ \mathrm{W}$ : une petite bougie chauffe la pièce comme une ampoule à incandescence de faible puissance.
:::

::: attention Erreur fréquente
Diviser par la durée en heures ($126$) ou en minutes ($2\,100$) : une puissance en watts s'obtient avec une énergie en joules et une durée en secondes.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "qcm",
        "niveau": "Approfondissement",
        "theme": "Énergie totale d'un système isolé",
        "partie": "L’énergie d’un système",
        "enonce": r"Une boule de pâte à modeler est lâchée sans vitesse et s'écrase au sol sans rebondir. Le système {boule + sol + air voisin} n'échange pas d'énergie avec l'extérieur. Quel diagramme représente correctement son énergie mécanique $E_{\mathrm{m}}$ (sol pris comme référence) et son énergie interne $U$, avant le lâcher et après l'arrêt ?",
        "choix_figures": ["a5_a", "a5_b", "a5_c", "a5_d"],
        "bonne": 2,
        "explication": r"""1. **Énergie totale** : $E = E_{\mathrm{m}} + U$. Le système n'échange ni travail ni transfert thermique avec l'extérieur : son énergie totale $E$ reste **constante**.
2. **Énergie mécanique** : au départ, la boule a une énergie potentielle de pesanteur ; à l'arrêt au sol, sa vitesse et sa hauteur sont nulles : $E_{\mathrm{m}} = 0$.
3. **Énergie interne** : l'énergie mécanique perdue n'a pas disparu, elle est devenue énergie interne (boule déformée et plus chaude, sol et air un peu plus chauds) : $\Delta U = -\Delta E_{\mathrm{m}}$, et la hauteur totale de la barre ne change pas (figure).

::: resultat
Le bon diagramme montre, après l'arrêt, $E_{\mathrm{m}} = 0$ et une énergie interne plus grande de la valeur exacte de l'énergie mécanique perdue.
:::

::: attention Erreur fréquente
Dire que l'énergie « se perd » au choc : elle change de forme (de mécanique en interne), mais l'énergie totale d'un système isolé se conserve.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : le premier principe
    {
        "id": "b1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Sens du transfert thermique",
        "partie": "Le premier principe",
        "enonce": r"Une petite bille d'acier à $60\ ^\circ\mathrm{C}$ est posée sur un gros bloc de granit à $10\ ^\circ\mathrm{C}$ (figure). Comme le bloc contient bien plus d'énergie interne que la bille, le transfert thermique se fait du bloc vers la bille.",
        "figure": "b1_enonce",
        "reponse": False,
        "explication": r"""1. **Règle** : spontanément, un transfert thermique a toujours lieu du corps le plus **chaud** vers le corps le plus **froid**. C'est la température qui décide du sens, pas la quantité d'énergie interne.
2. **Ici** : la bille ($60\ ^\circ\mathrm{C}$) cède de l'énergie au bloc ($10\ ^\circ\mathrm{C}$) : elle refroidit, le bloc se réchauffe un tout petit peu (figure).
3. **Fin** : le transfert cesse à l'équilibre thermique, quand les deux corps ont la même température.

::: resultat
Faux : le transfert thermique va de la bille, plus chaude, vers le bloc, plus froid, bien que le bloc ait plus d'énergie interne.
:::

::: attention Erreur fréquente
Confondre énergie interne et température : un gros objet tiède contient plus d'énergie qu'un petit objet chaud, mais c'est le petit objet chaud qui lui cède de l'énergie.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "associer",
        "niveau": "Découverte",
        "theme": "Mode et signe du transfert",
        "partie": "Le premier principe",
        "enonce": r"Pour chaque système, associer le transfert d'énergie qu'il échange avec l'extérieur, avec son signe.",
        "gauche": [
            r"{résistance d'un grille-pain}, traversée par un courant",
            r"{eau d'un aquarium}, chauffée par une résistance plus chaude plongée dedans",
            r"{lait chaud} laissé dans une cuisine plus froide",
            r"{gaz brûlé d'un moteur}, qui repousse le piston",
        ],
        "droite": [
            r"$W > 0$",
            r"$Q > 0$",
            r"$Q < 0$",
            r"$W < 0$",
        ],
        "explication": r"""1. **Travail** : il est dû à des forces macroscopiques ou à un courant électrique. La résistance du grille-pain **reçoit** un travail électrique ($W > 0$) ; le gaz qui pousse le piston **fournit** un travail ($W < 0$).
2. **Transfert thermique** : il est dû à une différence de température. L'eau de l'aquarium **reçoit** de l'énergie de la résistance, plus chaude ($Q > 0$) ; le lait **cède** de l'énergie à l'air, plus froid ($Q < 0$).
3. **Convention** : un transfert est compté positivement s'il est reçu par le système, négativement s'il est cédé.

::: resultat
Grille-pain : $W > 0$ ; aquarium : $Q > 0$ ; lait : $Q < 0$ ; gaz du moteur : $W < 0$.
:::

::: attention Erreur fréquente
Penser que l'eau de l'aquarium reçoit un travail électrique : c'est la **résistance** qui reçoit ce travail ; l'eau, elle, ne reçoit qu'un transfert thermique de la résistance. Tout dépend du système choisi.
:::""",
    },
    {
        "id": "b3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Appliquer le premier principe",
        "partie": "Le premier principe",
        "enonce": r"Pendant une étape de fonctionnement d'un moteur, le gaz enfermé dans un cylindre reçoit $900\ \mathrm{J}$ par transfert thermique et fournit un travail de $350\ \mathrm{J}$ au piston (figure). Le cylindre est immobile. Que vaut la variation d'énergie interne du gaz ?",
        "figure": "b3_enonce",
        "choix": [
            r"$\Delta U = +550\ \mathrm{J}$",
            r"$\Delta U = +1\,250\ \mathrm{J}$",
            r"$\Delta U = -550\ \mathrm{J}$",
            r"$\Delta U = -1\,250\ \mathrm{J}$",
        ],
        "bonne": 0,
        "explication": r"""1. **Système au repos** : $\Delta E_{\mathrm{m}} = 0$, donc le premier principe s'écrit $\Delta U = W + Q$.
2. **Signes** : le gaz **reçoit** $900\ \mathrm{J}$, donc $Q = +900\ \mathrm{J}$ ; il **fournit** un travail, donc $W = -350\ \mathrm{J}$.
3. **Calcul** : $\Delta U = -350 + 900 = +550\ \mathrm{J}$ (figure).

::: resultat
$\Delta U = +550\ \mathrm{J}$ : le gaz garde $550\ \mathrm{J}$ de l'énergie reçue, sa température augmente.
:::

::: attention Erreur fréquente
Compter positivement le travail fourni ($+1\,250\ \mathrm{J}$) : un transfert cédé par le système est négatif.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Régime permanent : le moteur d'une perceuse",
        "partie": "Le premier principe",
        "enonce": r"Le moteur d'une perceuse reçoit une puissance électrique de $600\ \mathrm{W}$ et fournit une puissance mécanique de $450\ \mathrm{W}$ au foret (figure). Sa température reste constante. Calculer le transfert thermique $Q$ échangé par le moteur avec l'air ambiant en $1{,}0\ \mathrm{min}$, en kilojoules, avec son signe.",
        "figure": "b4_enonce",
        "nature": "nombre",
        "reponses": ["-9"],
        "placeholder": "en kJ",
        "tolerance": 0.1,
        "acceptees": ["-9,0", "-9.0"],
        "refusees": ["9", "63", "-63", "-2.5"],
        "explication": r"""1. **Système** : {moteur}, immobile, à température constante : $\Delta E_{\mathrm{m}} = 0$ et $\Delta U = 0$ (régime permanent).
2. **Travaux en $1{,}0\ \mathrm{min} = 60\ \mathrm{s}$** : travail électrique reçu $W_{\mathrm{e}} = 600 \times 60 = +36\ \mathrm{kJ}$ ; travail mécanique fourni $W_{\mathrm{m}} = -450 \times 60 = -27\ \mathrm{kJ}$.
3. **Premier principe** : $\Delta U = W_{\mathrm{e}} + W_{\mathrm{m}} + Q = 0$, donc $Q = -(36 - 27) = -9{,}0\ \mathrm{kJ}$ (figure).

::: resultat
$Q = -9{,}0\ \mathrm{kJ}$ : le moteur cède $9{,}0\ \mathrm{kJ}$ par minute à l'air ; c'est pourquoi une perceuse tiédit et possède des ouïes d'aération.
:::

::: attention Erreur fréquente
Oublier le signe ($9{,}0$) ou additionner les deux puissances ($63$) : l'énergie électrique reçue ressort en partie en travail mécanique, le reste est cédé à l'air, donc $Q < 0$.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Premier principe avec variation d'énergie mécanique",
        "partie": "Le premier principe",
        "enonce": r"Un cycliste et son vélo ($85\ \mathrm{kg}$ au total) descendent une route de $120\ \mathrm{m}$ de dénivelé sans pédaler, en freinant : leur vitesse passe de $5{,}0$ à $15\ \mathrm{m\cdot s^{-1}}$ (figure). On admet que le système {cycliste + vélo} n'échange aucune énergie avec l'extérieur pendant la descente. Calculer l'augmentation de son énergie interne (freins, pneus), en kilojoules. Donnée : $g = 9{,}81\ \mathrm{N\cdot kg^{-1}}$.",
        "figure": "b5_enonce",
        "nature": "nombre",
        "reponses": ["91.6"],
        "placeholder": "en kJ",
        "tolerance": 0.6,
        "acceptees": ["91,6", "91,56", "92"],
        "refusees": ["100", "108.6", "8.5", "91562"],
        "explication": r"""1. **Premier principe** : $W = Q = 0$, donc $\Delta E_{\mathrm{m}} + \Delta U = 0$, soit $\Delta U = -\Delta E_{\mathrm{m}}$.
2. **Énergie cinétique** : $\Delta E_{\mathrm{c}} = \dfrac{1}{2}\,m\,(v_2^2 - v_1^2) = \dfrac{1}{2} \times 85 \times (15^2 - 5{,}0^2) = +8\,500\ \mathrm{J}$.
3. **Énergie potentielle** : $\Delta E_{\mathrm{pp}} = -m\,g\,h = -85 \times 9{,}81 \times 120 \approx -1{,}001 \times 10^{5}\ \mathrm{J}$.
4. **Bilan** : $\Delta E_{\mathrm{m}} = 8\,500 - 100\,062 \approx -91\,560\ \mathrm{J}$, donc $\Delta U \approx +91{,}6\ \mathrm{kJ}$ (figure).

::: resultat
$\Delta U \approx +91{,}6\ \mathrm{kJ}$ : l'énergie mécanique perdue a chauffé les freins et les pneus.
:::

::: attention Erreur fréquente
Ne compter que l'énergie potentielle ($100\ \mathrm{kJ}$) : le vélo a aussi gagné de l'énergie cinétique, qui ne s'est pas transformée en énergie interne.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : capacité thermique
    {
        "id": "c1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Écart de température en °C et en K",
        "partie": "Système incompressible et capacité thermique",
        "enonce": r"De l'eau passe de $20\ ^\circ\mathrm{C}$ à $35\ ^\circ\mathrm{C}$. Pour calculer $\Delta U = m\,c\,\Delta T$, il faut prendre $\Delta T = 288\ \mathrm{K}$, car $15\ ^\circ\mathrm{C}$ correspondent à $288\ \mathrm{K}$.",
        "reponse": False,
        "explication": r"""1. **Conversion d'une température** : $T = \theta + 273{,}15$ ; ainsi $20\ ^\circ\mathrm{C} = 293{,}15\ \mathrm{K}$ et $35\ ^\circ\mathrm{C} = 308{,}15\ \mathrm{K}$.
2. **Écart** : $\Delta T = 308{,}15 - 293{,}15 = 15\ \mathrm{K}$ : le $273{,}15$ s'élimine dans la différence (figure).
3. **Conclusion** : un écart de température a la même valeur en kelvins et en degrés Celsius, $\Delta T = \Delta\theta = 15\ \mathrm{K}$.

::: resultat
Faux : $\Delta T = 15\ \mathrm{K}$, et non $288\ \mathrm{K}$ ; on peut calculer $m\,c\,\Delta\theta$ directement en degrés Celsius.
:::

::: attention Erreur fréquente
Convertir un **écart** de température comme une température : on n'ajoute $273{,}15$ qu'à une température, jamais à une différence.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Calculer une variation d'énergie interne",
        "partie": "Système incompressible et capacité thermique",
        "enonce": r"Une friteuse contient $1{,}2\ \mathrm{kg}$ d'huile ($c = 2\,000\ \mathrm{J\cdot kg^{-1}\cdot K^{-1}}$), chauffée de $18\ ^\circ\mathrm{C}$ à $170\ ^\circ\mathrm{C}$. Que vaut la variation d'énergie interne de l'huile ?",
        "choix": [
            r"$3{,}65 \times 10^{5}\ \mathrm{J}$",
            r"$3{,}65 \times 10^{8}\ \mathrm{J}$",
            r"$4{,}08 \times 10^{5}\ \mathrm{J}$",
            r"$7{,}62 \times 10^{5}\ \mathrm{J}$",
        ],
        "bonne": 0,
        "explication": r"""1. **Système incompressible** : l'huile est un liquide, donc $\Delta U = m\,c\,\Delta\theta$.
2. **Écart de température** : $\Delta\theta = 170 - 18 = 152\ ^\circ\mathrm{C}$, soit $152\ \mathrm{K}$.
3. **Calcul** : $\Delta U = 1{,}2 \times 2\,000 \times 152 \approx 3{,}65 \times 10^{5}\ \mathrm{J}$.

::: resultat
$\Delta U \approx 3{,}65 \times 10^{5}\ \mathrm{J}$, soit environ $0{,}10\ \mathrm{kWh}$.
:::

::: attention Erreur fréquente
Multiplier par la température finale ($4{,}08 \times 10^{5}\ \mathrm{J}$) au lieu de l'écart, prendre la masse en grammes ($10^{8}$) ou la capacité thermique massique de l'eau ($7{,}62 \times 10^{5}\ \mathrm{J}$).
:::""",
    },
    {
        "id": "c3",
        "type": "multi",
        "niveau": "Entraînement",
        "theme": "Bilan qualitatif dans un calorimètre",
        "partie": "Système incompressible et capacité thermique",
        "enonce": r"Un bloc d'aluminium de $250\ \mathrm{g}$ à $75\ ^\circ\mathrm{C}$ est plongé dans $400\ \mathrm{g}$ d'eau à $15\ ^\circ\mathrm{C}$, dans un calorimètre de capacité thermique négligeable (figure). Quelles affirmations sont exactes ?",
        "figure": "c3_enonce",
        "choix": [
            r"La variation d'énergie interne de l'aluminium est négative.",
            r"$\Delta U_{\mathrm{alu}} + \Delta U_{\mathrm{eau}} = 0$.",
            r"La température finale est $45\ ^\circ\mathrm{C}$, moyenne des deux températures.",
            r"Le transfert thermique cesse quand l'aluminium et l'eau ont la même température.",
            r"La température de l'aluminium baisse d'autant de degrés que celle de l'eau monte.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Calorimètre** : le système {aluminium + eau} n'échange pas d'énergie avec l'extérieur : $\Delta U_{\mathrm{alu}} + \Delta U_{\mathrm{eau}} = 0$. L'aluminium, plus chaud, cède de l'énergie : $\Delta U_{\mathrm{alu}} < 0$.
2. **Équilibre** : le transfert cesse quand les deux corps ont la même température $\theta_{\mathrm{f}}$.
3. **Température finale** : $0{,}400 \times 4\,180\,(\theta_{\mathrm{f}} - 15) + 0{,}250 \times 897\,(\theta_{\mathrm{f}} - 75) = 0$, d'où $\theta_{\mathrm{f}} = \dfrac{1\,672 \times 15 + 224 \times 75}{1\,896} \approx 22{,}1\ ^\circ\mathrm{C}$, loin de la moyenne.
4. **Écarts** : l'aluminium perd $52{,}9\ ^\circ\mathrm{C}$, l'eau gagne $7{,}1\ ^\circ\mathrm{C}$ : la même énergie change beaucoup moins la température de l'eau, de capacité thermique $7{,}5$ fois plus grande (figure).

::: resultat
Exactes : $\Delta U_{\mathrm{alu}} < 0$, somme des variations nulle, fin du transfert à l'égalité des températures.
:::

::: attention Erreur fréquente
Prendre la moyenne des températures : elle n'est valable que pour deux corps de même capacité thermique ; ici l'eau impose presque sa température.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Changement d'état : un bac à glaçons",
        "partie": "Système incompressible et capacité thermique",
        "enonce": r"On place au congélateur un bac contenant $320\ \mathrm{g}$ d'eau à $22\ ^\circ\mathrm{C}$. Calculer le transfert thermique $Q$ reçu par l'eau pour qu'elle devienne de la glace à $0\ ^\circ\mathrm{C}$, en kilojoules, avec son signe. Données : $c_{\text{eau}} = 4\,180\ \mathrm{J\cdot kg^{-1}\cdot K^{-1}}$ ; $L_{\mathrm{f}} = 334\ \mathrm{kJ\cdot kg^{-1}}$.",
        "nature": "nombre",
        "reponses": ["-136"],
        "placeholder": "en kJ",
        "tolerance": 1,
        "acceptees": ["-136,3", "-136"],
        "refusees": ["136", "-107", "-29.4", "-77.5"],
        "explication": r"""1. **Refroidissement** de l'eau liquide de $22$ à $0\ ^\circ\mathrm{C}$ : $Q_1 = m\,c\,(\theta_{\mathrm{f}} - \theta_{\mathrm{i}}) = 0{,}320 \times 4\,180 \times (0 - 22) \approx -29{,}4\ \mathrm{kJ}$.
2. **Solidification** à $0\ ^\circ\mathrm{C}$ : c'est l'inverse d'une fusion, l'eau **cède** l'énergie $m\,L_{\mathrm{f}}$ : $Q_2 = -0{,}320 \times 334 = -106{,}9\ \mathrm{kJ}$.
3. **Total** : $Q = Q_1 + Q_2 \approx -136\ \mathrm{kJ}$ (figure : le palier de solidification est bien plus long que le refroidissement).

::: resultat
$Q \approx -136\ \mathrm{kJ}$ : l'eau cède $136\ \mathrm{kJ}$ au congélateur, dont près de $80\ \%$ pour se solidifier.
:::

::: attention Erreur fréquente
Oublier la solidification ($-29{,}4\ \mathrm{kJ}$) ou le signe ($+136$) : un corps qui refroidit puis se solidifie **cède** de l'énergie, $Q < 0$.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Température d'équilibre : le fer à cheval",
        "partie": "Système incompressible et capacité thermique",
        "enonce": r"Un forgeron plonge un fer à cheval de $400\ \mathrm{g}$ à $850\ ^\circ\mathrm{C}$ dans un seau contenant $5{,}0\ \mathrm{L}$ d'eau à $16\ ^\circ\mathrm{C}$ (figure). On néglige les échanges avec le seau et l'air, ainsi que la petite quantité d'eau vaporisée. Calculer la température finale, en degrés Celsius. Données : $c_{\text{fer}} = 444\ \mathrm{J\cdot kg^{-1}\cdot K^{-1}}$ ; $c_{\text{eau}} = 4\,180\ \mathrm{J\cdot kg^{-1}\cdot K^{-1}}$ ; $1\ \mathrm{L}$ d'eau a une masse de $1\ \mathrm{kg}$.",
        "figure": "c5_enonce",
        "nature": "nombre",
        "reponses": ["23.0"],
        "placeholder": "en °C",
        "tolerance": 0.3,
        "acceptees": ["23,0", "23", "23,03"],
        "refusees": ["433", "8.85", "77.8", "850"],
        "explication": r"""1. **Bilan** : le système {fer + eau} n'échange pas d'énergie avec l'extérieur : $\Delta U_{\mathrm{fer}} + \Delta U_{\mathrm{eau}} = 0$, avec « final moins initial » pour chacun.
2. **Équation** : $0{,}400 \times 444\,(\theta_{\mathrm{f}} - 850) + 5{,}0 \times 4\,180\,(\theta_{\mathrm{f}} - 16) = 0$, soit $177{,}6\,(\theta_{\mathrm{f}} - 850) + 20\,900\,(\theta_{\mathrm{f}} - 16) = 0$.
3. **Résolution** : $\theta_{\mathrm{f}} = \dfrac{177{,}6 \times 850 + 20\,900 \times 16}{21\,077{,}6} \approx 23{,}0\ ^\circ\mathrm{C}$.
4. **Vérification** : $23{,}0\ ^\circ\mathrm{C}$ est bien entre $16$ et $850\ ^\circ\mathrm{C}$, très près de $16$ : l'eau, de capacité thermique près de $120$ fois plus grande, impose presque sa température (figure).

::: resultat
$\theta_{\mathrm{f}} \approx 23{,}0\ ^\circ\mathrm{C}$ ; le fer cède environ $147\ \mathrm{kJ}$, reçus par l'eau.
:::

::: attention Erreur fréquente
Écrire « initial moins final » pour le fer : on trouve alors $8{,}9\ ^\circ\mathrm{C}$, une température plus basse que celle de l'eau froide, donc absurde.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

import importlib.util as _ilu  # noqa: E402
from pathlib import Path as _Path  # noqa: E402

_spec = _ilu.spec_from_file_location("exercice450", _Path(__file__).with_name("exercice.py"))
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "L'énergie d'un système",
        "intro": "Énergie mécanique et énergie interne, agitation et interactions, énergie des liaisons, énergie totale.",
        "duree": 8,
        "parties": _P[0:1],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Le premier principe",
        "intro": "Travail et transfert thermique, sens du transfert, conventions de signe, bilans ΔU = W + Q.",
        "duree": 8,
        "parties": _P[1:2],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Capacité thermique et calorimétrie",
        "intro": "ΔU = m c ΔT, écarts en kelvins, changements d'état, température d'équilibre dans un calorimètre.",
        "duree": 8,
        "parties": _P[2:3],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
