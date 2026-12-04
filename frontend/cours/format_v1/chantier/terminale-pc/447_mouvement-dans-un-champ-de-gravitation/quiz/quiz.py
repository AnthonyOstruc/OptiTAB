# -*- coding: utf-8 -*-
"""Quiz du chapitre « Mouvement dans un champ de gravitation » (physique-chimie Terminale, notion 447).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (champs et vitesses à l'échelle, orbites à l'échelle, ellipses par l'équation de Kepler).
Vérifications : verif_quiz.py. Parties = sections du cours (cours_448.txt).
Données différentes du cours (ISS, Lune, Terre, Mars en UA, Soleil) et des exercices (Lune, satellite à 800 km, Io,
Europe, Halley, GPS, Phobos, Deimos, Hubble, TRAPPIST-1) : Mars en surface, Jason-3, orbites de 10 000 et 40 000 km,
comète 67P, Titan et Saturne, orbite de 6 h, erreur des 24 h, exoplanète 51 Pegasi b.
"""

_CHAPITRE = {
    "notion": 447,
    "titre": "Mouvement dans un champ de gravitation",
    "parties": [
        "La force de gravitation",
        "Mouvement circulaire d’un satellite",
        "Les lois de Kepler",
        "Le satellite géostationnaire",
    ],
}
_P = _CHAPITRE["parties"]

_DONNEES_T = r"$G = 6{,}67 \times 10^{-11}\ \mathrm{N\cdot m^2\cdot kg^{-2}}$ ; $M_{\mathrm{T}} = 5{,}97 \times 10^{24}\ \mathrm{kg}$ ; $R_{\mathrm{T}} = 6\,370\ \mathrm{km}$"

_LISTE = [
    # ================================================================ quiz 1 : gravitation et satellites
    {
        "id": "a1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le champ de gravitation en altitude",
        "partie": "La force de gravitation",
        "enonce": r"Le point A est au sol, le point B à l'altitude $h = R_{\mathrm{T}}$, égale au rayon de la Terre (figure). En B, le champ de gravitation terrestre vaut la moitié de sa valeur en A.",
        "figure": "a1_enonce",
        "reponse": False,
        "explication": r"""1. **Distances au centre** de la Terre : $r_{\mathrm{A}} = R_{\mathrm{T}}$ et $r_{\mathrm{B}} = R_{\mathrm{T}} + h = 2\,R_{\mathrm{T}}$.
2. **Champ** : $g = \dfrac{G\,M_{\mathrm{T}}}{r^2}$ varie comme $\dfrac{1}{r^2}$. Doubler la distance au centre divise donc le champ par $2^2 = 4$.
3. **Valeurs** : $g_{\mathrm{A}} \approx 9{,}81\ \mathrm{N\cdot kg^{-1}}$ et $g_{\mathrm{B}} \approx 2{,}45\ \mathrm{N\cdot kg^{-1}}$ (figure, vecteurs à l'échelle).

::: resultat
Faux : en B, le champ vaut le **quart** de sa valeur au sol, environ $2{,}45\ \mathrm{N\cdot kg^{-1}}$.
:::

::: attention Erreur fréquente
Raisonner sur l'altitude au lieu de la distance au centre, ou oublier le carré : le champ n'est pas proportionnel à $\dfrac{1}{r}$.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "saisie",
        "niveau": "Découverte",
        "theme": "La pesanteur sur Mars",
        "partie": "La force de gravitation",
        "enonce": r"Mars a pour masse $M = 6{,}42 \times 10^{23}\ \mathrm{kg}$ et pour rayon $R = 3\,390\ \mathrm{km}$ (figure). Calculer la valeur du champ de gravitation à sa surface, en $\mathrm{N\cdot kg^{-1}}$ ($G = 6{,}67 \times 10^{-11}\ \mathrm{N\cdot m^2\cdot kg^{-2}}$).",
        "figure": "a2_enonce",
        "nature": "nombre",
        "reponses": ["3.73"],
        "placeholder": "en N/kg",
        "tolerance": 0.03,
        "acceptees": ["3,73", "3,7", "3.726"],
        "refusees": ["9.81", "1.6", "3726000"],
        "explication": r"""1. **Formule** : $g = \dfrac{G\,M}{R^2}$, avec $R$ en mètres : $R = 3{,}39 \times 10^{6}\ \mathrm{m}$.
2. **Calcul** : $g = \dfrac{6{,}67 \times 10^{-11} \times 6{,}42 \times 10^{23}}{(3{,}39 \times 10^{6})^2} = \dfrac{4{,}28 \times 10^{13}}{1{,}15 \times 10^{13}} \approx 3{,}73\ \mathrm{N\cdot kg^{-1}}$.
3. **Contrôle** : c'est $2{,}6$ fois moins que sur Terre (figure) : un astronaute y pèse $2{,}6$ fois moins, alors que sa masse n'a pas changé.

::: resultat
$g \approx 3{,}73\ \mathrm{N\cdot kg^{-1}}$.
:::

::: attention Erreur fréquente
Laisser $R$ en kilomètres : on trouve $3{,}73 \times 10^{6}\ \mathrm{N\cdot kg^{-1}}$, absurde. Oublier le carré de $R$ donne aussi une valeur aberrante.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Vitesse et accélération d'un satellite",
        "partie": "Mouvement circulaire d’un satellite",
        "enonce": r"Un satellite décrit une orbite circulaire autour de la Terre (disque au centre), dans le sens direct, dans le référentiel géocentrique. Quel schéma représente correctement son vecteur vitesse $\vec{v}$ et son vecteur accélération $\vec{a}$ ?",
        "choix_figures": ["a3_a", "a3_b", "a3_c", "a3_d"],
        "bonne": 0,
        "explication": r"""1. **Vitesse** : elle est toujours **tangente** à la trajectoire, donc perpendiculaire au rayon de l'orbite, dans le sens du mouvement.
2. **Accélération** : la seule force est la gravitation, dirigée vers le centre de la Terre. D'après la deuxième loi de Newton, $\vec{a} = \dfrac{\vec{F}}{m}$ a la même direction et le même sens : elle est **centripète**.
3. **Uniforme ne veut pas dire $\vec{a} = \vec{0}$** : la valeur de la vitesse est constante, mais sa direction change sans cesse (figure).

::: resultat
Le schéma où $\vec{v}$ est tangente à l'orbite et $\vec{a}$ dirigée vers le centre de la Terre.
:::

::: attention Erreur fréquente
Croire l'accélération nulle parce que le mouvement est uniforme, ou l'imaginer tournée vers l'extérieur (« force centrifuge ») : dans le référentiel géocentrique, seule la gravitation agit, vers le centre.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Vitesse d'un satellite",
        "partie": "Mouvement circulaire d’un satellite",
        "enonce": r"Le satellite océanographique Jason-3 tourne autour de la Terre sur une orbite circulaire, à l'altitude $h = 1\,336\ \mathrm{km}$ (figure). Calculer sa vitesse dans le référentiel géocentrique, en $\mathrm{km\cdot s^{-1}}$. Données : " + _DONNEES_T + ".",
        "figure": "a4_enonce",
        "nature": "nombre",
        "reponses": ["7.19"],
        "placeholder": "en km/s",
        "tolerance": 0.03,
        "acceptees": ["7,19", "7,2", "7.188"],
        "refusees": ["17.3", "7.91", "7188"],
        "explication": r"""1. **Rayon de l'orbite** : $r = R_{\mathrm{T}} + h = 6\,370 + 1\,336 = 7\,706\ \mathrm{km} = 7{,}706 \times 10^{6}\ \mathrm{m}$.
2. **Deuxième loi de Newton**, composante normale dans le repère de Frenet : $\dfrac{v^2}{r} = \dfrac{G\,M_{\mathrm{T}}}{r^2}$, donc $v = \sqrt{\dfrac{G\,M_{\mathrm{T}}}{r}}$.
3. **Calcul** : $v = \sqrt{\dfrac{6{,}67 \times 10^{-11} \times 5{,}97 \times 10^{24}}{7{,}706 \times 10^{6}}} \approx 7{,}19 \times 10^{3}\ \mathrm{m\cdot s^{-1}}$ (figure).

::: resultat
$v \approx 7{,}19\ \mathrm{km\cdot s^{-1}}$, soit près de $26\,000\ \mathrm{km\cdot h^{-1}}$.
:::

::: attention Erreur fréquente
Prendre $r = h$ ($17{,}3\ \mathrm{km\cdot s^{-1}}$) ou $r = R_{\mathrm{T}}$ ($7{,}91\ \mathrm{km\cdot s^{-1}}$) : $r$ se mesure depuis le **centre** de la Terre.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "qcm",
        "niveau": "Approfondissement",
        "theme": "Comparer deux satellites",
        "partie": "Mouvement circulaire d’un satellite",
        "enonce": r"Deux satellites A et B tournent autour de la Terre sur des orbites circulaires de rayons $r_{\mathrm{A}} = 10\,000\ \mathrm{km}$ et $r_{\mathrm{B}} = 40\,000\ \mathrm{km} = 4\,r_{\mathrm{A}}$ (figure). Sans calculer de valeur, comparer leurs vitesses et leurs périodes.",
        "figure": "a5_enonce",
        "choix": [
            r"$v_{\mathrm{B}} = \dfrac{v_{\mathrm{A}}}{2}$ et $T_{\mathrm{B}} = 8\,T_{\mathrm{A}}$",
            r"$v_{\mathrm{B}} = \dfrac{v_{\mathrm{A}}}{4}$ et $T_{\mathrm{B}} = 16\,T_{\mathrm{A}}$",
            r"$v_{\mathrm{B}} = \dfrac{v_{\mathrm{A}}}{2}$ et $T_{\mathrm{B}} = 2\,T_{\mathrm{A}}$",
            r"$v_{\mathrm{B}} = 2\,v_{\mathrm{A}}$ et $T_{\mathrm{B}} = 2\,T_{\mathrm{A}}$",
        ],
        "bonne": 0,
        "explication": r"""1. **Vitesses** : $v = \sqrt{\dfrac{G\,M_{\mathrm{T}}}{r}}$, donc $\dfrac{v_{\mathrm{B}}}{v_{\mathrm{A}}} = \sqrt{\dfrac{r_{\mathrm{A}}}{r_{\mathrm{B}}}} = \sqrt{\dfrac{1}{4}} = \dfrac{1}{2}$ : $G$ et $M_{\mathrm{T}}$ se simplifient.
2. **Périodes** : $T = \dfrac{2\pi r}{v}$. B a un tour $4$ fois plus long à parcourir, $2$ fois moins vite : $\dfrac{T_{\mathrm{B}}}{T_{\mathrm{A}}} = 4 \times 2 = 8$. La troisième loi de Kepler le confirme : $\left(\dfrac{T_{\mathrm{B}}}{T_{\mathrm{A}}}\right)^2 = 4^3 = 64$.
3. **Contrôle** : $v_{\mathrm{A}} \approx 6{,}3\ \mathrm{km\cdot s^{-1}}$ et $v_{\mathrm{B}} \approx 3{,}2\ \mathrm{km\cdot s^{-1}}$ ; $T_{\mathrm{A}} \approx 2{,}8\ \mathrm{h}$ et $T_{\mathrm{B}} \approx 22\ \mathrm{h}$ (figure).

::: resultat
$v_{\mathrm{B}} = \dfrac{v_{\mathrm{A}}}{2}$ et $T_{\mathrm{B}} = 8\,T_{\mathrm{A}}$ : plus loin, plus lent.
:::

::: attention Erreur fréquente
Oublier la racine carrée (vitesse divisée par $4$), ou oublier que le tour de B est $4$ fois plus long (période multipliée par $2$ seulement). Croire que « plus loin » veut dire « plus vite » est l'erreur inverse.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : les lois de Kepler
    {
        "id": "b1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "La loi des orbites",
        "partie": "Les lois de Kepler",
        "enonce": r"Dans le référentiel héliocentrique, une planète décrit une ellipse de centre O et de foyers F et F$'$ (figure, ellipse volontairement très allongée). Le Soleil occupe le centre O de cette ellipse.",
        "figure": "b1_enonce",
        "reponse": False,
        "explication": r"""D'après la **première loi de Kepler** (loi des orbites), le Soleil occupe **un des foyers** de l'ellipse, jamais son centre : le centre O est un point vide de l'espace (figure). La distance au Soleil varie donc au cours de l'orbite : minimale au périhélie, maximale à l'aphélie.

::: resultat
Faux : le Soleil est à un **foyer** de l'ellipse. Le cercle est le cas particulier où les deux foyers sont confondus avec le centre.
:::

::: attention Erreur fréquente
Confondre le centre de l'ellipse et le foyer occupé par le Soleil : pour une orbite très allongée, comme celle d'une comète, ils sont très éloignés.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "associer",
        "niveau": "Découverte",
        "theme": "Les trois lois de Kepler",
        "partie": "Les lois de Kepler",
        "enonce": r"Associer chaque loi ou chaque grandeur à son énoncé (planètes du Soleil, référentiel héliocentrique).",
        "gauche": ["Première loi de Kepler", "Deuxième loi de Kepler", "Troisième loi de Kepler", r"Demi-grand axe $a$"],
        "droite": [
            r"l'orbite est une ellipse dont le Soleil occupe un foyer",
            r"le segment Soleil-planète balaie des aires égales pendant des durées égales",
            r"$\dfrac{T^2}{a^3}$ a la même valeur pour toutes les planètes",
            r"moitié de la somme des distances au Soleil au périhélie et à l'aphélie",
        ],
        "explication": r"""- **Loi des orbites** : ellipse, Soleil à un foyer.
- **Loi des aires** : aires égales en des durées égales ; la planète va plus vite près du Soleil.
- **Loi des périodes** : $\dfrac{T^2}{a^3}$ est la même constante pour toutes les planètes du Soleil ; elle ne dépend que de la masse du Soleil, $\dfrac{4\pi^2}{G\,M_{\mathrm{S}}}$.
- **Demi-grand axe** : $d_{\mathrm{P}} + d_{\mathrm{A}} = 2a$, donc $a = \dfrac{d_{\mathrm{P}} + d_{\mathrm{A}}}{2}$.

::: resultat
Première loi : ellipse, Soleil à un foyer ; deuxième : aires égales ; troisième : $\dfrac{T^2}{a^3}$ constant ; $a$ : demi-somme des distances au périhélie et à l'aphélie.
:::

::: attention Erreur fréquente
Confondre la deuxième loi, qui décrit la vitesse variable d'**une** planète sur son orbite, et la troisième, qui compare les périodes de planètes **différentes**.
:::""",
    },
    {
        "id": "b3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "La loi des aires",
        "partie": "Les lois de Kepler",
        "enonce": r"Une comète décrit l'orbite elliptique représentée ; le Soleil S occupe un foyer (figure). En lequel des quatre points sa vitesse est-elle la plus faible ?",
        "figure": "b3_enonce",
        "choix": [r"en $M_1$", r"en $M_2$", r"en $M_3$", r"en $M_4$"],
        "bonne": 2,
        "explication": r"""1. **Loi des aires** : le segment Soleil-comète balaie des aires égales pendant des durées égales.
2. **Loin du Soleil**, ce segment est long : pour balayer la même aire, la comète ne parcourt qu'un petit arc, elle va lentement. **Près du Soleil**, le segment est court : elle doit parcourir un grand arc, elle va vite (figure : secteurs de même aire, vitesses à l'échelle).
3. **Conclusion** : la vitesse est minimale au point le plus éloigné de S, l'aphélie $M_3$, et maximale au périhélie $M_1$.

::: resultat
En $M_3$, l'aphélie, le point le plus éloigné du Soleil.
:::

::: attention Erreur fréquente
Choisir $M_1$ en pensant que la comète « ralentit » près du Soleil : c'est l'inverse, elle y va le plus vite. Le mouvement sur une ellipse n'est pas uniforme.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Période d'une comète",
        "partie": "Les lois de Kepler",
        "enonce": r"La comète 67P/Tchourioumov-Guérassimenko, visitée par la sonde Rosetta, passe à $1{,}24\ \mathrm{UA}$ du Soleil au périhélie et à $5{,}68\ \mathrm{UA}$ à l'aphélie (figure). En prenant la Terre comme référence pour la troisième loi de Kepler ($T = 1$ an pour $a = 1\ \mathrm{UA}$), calculer la période de révolution de la comète, en années.",
        "figure": "b4_enonce",
        "nature": "nombre",
        "reponses": ["6.44"],
        "placeholder": "en années",
        "tolerance": 0.04,
        "acceptees": ["6,44", "6,4", "3.46^1.5", "3,46^(3/2)", "sqrt(3.46^3)"],
        "refusees": ["13.5", "18.2", "2.29", "6.92"],
        "explication": r"""1. **Demi-grand axe** : $2a = d_{\mathrm{P}} + d_{\mathrm{A}} = 1{,}24 + 5{,}68 = 6{,}92\ \mathrm{UA}$, donc $a = 3{,}46\ \mathrm{UA}$.
2. **Troisième loi** pour les corps qui tournent autour du Soleil : $\dfrac{T^2}{a^3}$ a la même valeur que pour la Terre, $1\ \mathrm{an^2\cdot UA^{-3}}$. Donc $T^2 = a^3$, en années et en UA.
3. **Calcul** : $T = a^{1{,}5} = 3{,}46^{1{,}5} \approx 6{,}44$ ans (figure).

::: resultat
$T \approx 6{,}44$ ans.
:::

::: attention Erreur fréquente
Utiliser la distance à l'aphélie ($5{,}68^{1{,}5} \approx 13{,}5$ ans) ou le grand axe $2a$ ($18{,}2$ ans) au lieu du **demi**-grand axe ; ou écrire $T = a^{2/3}$ ($2{,}29$ ans) en inversant la loi.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "qcm",
        "niveau": "Approfondissement",
        "theme": "Vitesses au périhélie et à l'aphélie",
        "partie": "Les lois de Kepler",
        "enonce": r"Au périhélie, à $d_{\mathrm{P}} = 1{,}24\ \mathrm{UA}$ du Soleil, la comète 67P va à $v_{\mathrm{P}} = 34{,}3\ \mathrm{km\cdot s^{-1}}$. À l'aphélie, elle est à $d_{\mathrm{A}} = 5{,}68\ \mathrm{UA}$. En ces deux points, sa vitesse est perpendiculaire au rayon Soleil-comète. Quelle est sa vitesse à l'aphélie ?",
        "choix": [
            r"$7{,}5\ \mathrm{km\cdot s^{-1}}$",
            r"$157\ \mathrm{km\cdot s^{-1}}$",
            r"$34{,}3\ \mathrm{km\cdot s^{-1}}$",
            r"$1{,}6\ \mathrm{km\cdot s^{-1}}$",
        ],
        "bonne": 0,
        "explication": r"""1. **Aire balayée** pendant une courte durée $\Delta t$ au périhélie : un triangle très fin, de base $d_{\mathrm{P}}$ et de hauteur $v_{\mathrm{P}}\,\Delta t$ (la vitesse est perpendiculaire au rayon), d'aire $\tfrac{1}{2}\,d_{\mathrm{P}}\,v_{\mathrm{P}}\,\Delta t$. De même à l'aphélie.
2. **Loi des aires** : même durée, même aire, donc $d_{\mathrm{P}}\,v_{\mathrm{P}} = d_{\mathrm{A}}\,v_{\mathrm{A}}$.
3. **Calcul** : $v_{\mathrm{A}} = v_{\mathrm{P}} \times \dfrac{d_{\mathrm{P}}}{d_{\mathrm{A}}} = 34{,}3 \times \dfrac{1{,}24}{5{,}68} \approx 7{,}5\ \mathrm{km\cdot s^{-1}}$ (figure).

::: resultat
$v_{\mathrm{A}} \approx 7{,}5\ \mathrm{km\cdot s^{-1}}$ : la comète va $4{,}6$ fois moins vite à l'aphélie qu'au périhélie.
:::

::: attention Erreur fréquente
Inverser le rapport ($157\ \mathrm{km\cdot s^{-1}}$ : plus vite loin du Soleil, absurde), garder la même vitesse (le mouvement n'est pas uniforme) ou élever le rapport au carré ($1{,}6\ \mathrm{km\cdot s^{-1}}$).
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : troisième loi et satellites géostationnaires
    {
        "id": "c1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Immobile, mais dans quel référentiel ?",
        "partie": "Le satellite géostationnaire",
        "enonce": r"Un satellite géostationnaire S reste à la verticale du point G de l'équateur (figure, vue depuis le pôle Nord). S est immobile dans le référentiel géocentrique.",
        "figure": "c1_enonce",
        "reponse": False,
        "explication": r"""Le référentiel géocentrique est lié au centre de la Terre et à des étoiles lointaines : la Terre y **tourne** sur elle-même, en $23\ \mathrm{h}\ 56\ \mathrm{min}$. Pour rester au-dessus de G, le satellite doit tourner avec elle, à la même vitesse angulaire : il parcourt son orbite à environ $3{,}07\ \mathrm{km\cdot s^{-1}}$ (figure). Il n'est immobile que dans le référentiel **terrestre**, lié au sol.

::: resultat
Faux : S est immobile par rapport au sol, mais il tourne dans le référentiel géocentrique.
:::

::: attention Erreur fréquente
Croire qu'un satellite géostationnaire « flotte » immobile dans l'espace : immobile, il tomberait sur la Terre. C'est sa vitesse qui le maintient sur son orbite.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "multi",
        "niveau": "Entraînement",
        "theme": "Conditions d'un satellite géostationnaire",
        "partie": "Le satellite géostationnaire",
        "enonce": r"Parmi ces affirmations sur les satellites géostationnaires, lesquelles sont justes ?",
        "choix": [
            r"Leur orbite est dans le plan de l'équateur.",
            r"Leur période de révolution est exactement de $24\ \mathrm{h}$.",
            r"Ils sont tous à la même altitude, environ $35\,800\ \mathrm{km}$.",
            r"On peut en placer un à la verticale permanente de Paris.",
        ],
        "bonnes": [0, 2],
        "explication": r"""1. **Plan de l'équateur** : la force de gravitation vise le centre de la Terre, donc toute orbite est centrée sur ce centre. Une orbite qui resterait au-dessus de Paris serait centrée sur l'axe des pôles, au-dessus du centre de la Terre : c'est impossible (figure). Seule l'orbite équatoriale convient.
2. **Période** : celle de la rotation de la Terre par rapport aux étoiles, $23\ \mathrm{h}\ 56\ \mathrm{min}$, et non $24\ \mathrm{h}$.
3. **Altitude** : la troisième loi relie $T$ et $r$ ; une période imposée fixe le rayon, $r \approx 42\,100\ \mathrm{km}$, soit $h \approx 35\,800\ \mathrm{km}$ pour tous ces satellites.

::: resultat
Justes : l'orbite dans le plan de l'équateur ; la même altitude pour tous, environ $35\,800\ \mathrm{km}$.
:::

::: attention Erreur fréquente
Prendre $T = 24\ \mathrm{h}$ (jour solaire) au lieu du jour sidéral, ou croire qu'un satellite peut « stationner » au-dessus de n'importe quel lieu.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "« Peser » Saturne",
        "partie": "Les lois de Kepler",
        "enonce": r"Titan, le plus gros satellite de Saturne, décrit une orbite quasi circulaire de rayon $r = 1{,}22 \times 10^{6}\ \mathrm{km}$ en $T = 15{,}9$ jours (figure). Que vaut la masse $M$ de Saturne ($G = 6{,}67 \times 10^{-11}\ \mathrm{N\cdot m^2\cdot kg^{-2}}$) ?",
        "figure": "c3_enonce",
        "choix": [
            r"$5{,}7 \times 10^{26}\ \mathrm{kg}$",
            r"$1{,}4 \times 10^{25}\ \mathrm{kg}$",
            r"$4{,}3 \times 10^{36}\ \mathrm{kg}$",
            r"$5{,}7 \times 10^{17}\ \mathrm{kg}$",
        ],
        "bonne": 0,
        "explication": r"""1. **Troisième loi**, établie pour une orbite circulaire, dans un référentiel centré sur Saturne : $\dfrac{T^2}{r^3} = \dfrac{4\pi^2}{G\,M}$, donc $M = \dfrac{4\pi^2\,r^3}{G\,T^2}$.
2. **Unités SI** : $r = 1{,}22 \times 10^{9}\ \mathrm{m}$ et $T = 15{,}9 \times 86\,400 \approx 1{,}374 \times 10^{6}\ \mathrm{s}$.
3. **Calcul** : $M = \dfrac{4\pi^2 \times (1{,}22 \times 10^{9})^3}{6{,}67 \times 10^{-11} \times (1{,}374 \times 10^{6})^2} \approx 5{,}7 \times 10^{26}\ \mathrm{kg}$, environ $95$ masses terrestres (figure).

::: resultat
$M \approx 5{,}7 \times 10^{26}\ \mathrm{kg}$.
:::

::: attention Erreur fréquente
Laisser $T$ en jours ($4{,}3 \times 10^{36}\ \mathrm{kg}$, plus que le Soleil : absurde), $r$ en kilomètres ($5{,}7 \times 10^{17}\ \mathrm{kg}$) ou oublier le facteur $4\pi^2$ ($1{,}4 \times 10^{25}\ \mathrm{kg}$).
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Rayon d'une orbite avec Python",
        "partie": "Le satellite géostationnaire",
        "enonce": r"""Le programme suivant calcule le rayon et l'altitude, en kilomètres, de l'orbite circulaire d'un satellite terrestre de période $6{,}0\ \mathrm{h}$ (`R` : rayon de la Terre ; toutes les données en unités SI). Qu'affiche-t-il ?

```python
from math import pi
G, M = 6.67e-11, 5.97e24
R = 6.37e6
T = 6.0 * 3600
r = (G*M*T**2/(4*pi**2))**(1/3)
print(round(r/1e3),
      round((r-R)/1e3))
```""",
        "choix": [r"`16758 10388`", r"`10388 16758`", r"`10566 4196`", r"`42150 35780`"],
        "bonne": 0,
        "explication": r"""1. **Ligne 5** : c'est la troisième loi résolue en $r$ : $r^3 = \dfrac{G\,M\,T^2}{4\pi^2}$, puis la racine cubique (puissance $\tfrac{1}{3}$).
2. **Calcul** : $r^3 = \dfrac{6{,}67 \times 10^{-11} \times 5{,}97 \times 10^{24} \times 21\,600^2}{4\pi^2} \approx 4{,}71 \times 10^{21}\ \mathrm{m^3}$, donc $r \approx 1{,}676 \times 10^{7}\ \mathrm{m}$.
3. **Affichage** : le rayon en kilomètres, $16\,758$, puis l'altitude $r - R$, $10\,388$ (figure).

::: resultat
Le programme affiche `16758 10388`.
:::

::: attention Erreur fréquente
Croire $r$ proportionnel à $T$ : on prendrait le quart du rayon géostationnaire (`10566`). C'est $r^3$ qui est proportionnel à $T^2$. Le rayon, compté depuis le centre de la Terre, est toujours plus grand que l'altitude.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "L'erreur des 24 heures",
        "partie": "Le satellite géostationnaire",
        "enonce": r"Pour calculer le rayon de l'orbite géostationnaire, un élève prend $T = 24\ \mathrm{h}$ au lieu de la vraie période, $23\ \mathrm{h}\ 56\ \mathrm{min}\ 4\ \mathrm{s}$, soit $86\,164\ \mathrm{s}$. De combien de kilomètres son orbite est-elle trop haute ? Données : $G = 6{,}67 \times 10^{-11}\ \mathrm{N\cdot m^2\cdot kg^{-2}}$ ; $M_{\mathrm{T}} = 5{,}97 \times 10^{24}\ \mathrm{kg}$.",
        "nature": "nombre",
        "reponses": ["77"],
        "placeholder": "en km",
        "tolerance": 1.5,
        "acceptees": ["76,9", "76.93", "77,0"],
        "refusees": ["115", "236", "0"],
        "explication": r"""1. **Rayon en fonction de la période** : $r = \left(\dfrac{G\,M_{\mathrm{T}}\,T^2}{4\pi^2}\right)^{1/3}$, proportionnel à $T^{2/3}$.
2. **Les deux rayons** : avec $T = 86\,164\ \mathrm{s}$, $r \approx 42\,150\ \mathrm{km}$ ; avec $T = 86\,400\ \mathrm{s}$, $r' \approx 42\,227\ \mathrm{km}$.
3. **Écart** : $r' - r \approx 77\ \mathrm{km}$. Par le rapport : $r' = r \times \left(\dfrac{86\,400}{86\,164}\right)^{2/3}$, soit $0{,}18\ \%$ de plus (figure).

::: resultat
L'orbite serait trop haute d'environ $77\ \mathrm{km}$ : le satellite, trop lent, prendrait du retard sur la Terre et dériverait vers l'ouest de près de $1^\circ$ par jour.
:::

::: attention Erreur fréquente
Croire le rayon proportionnel à la période : on trouve $115\ \mathrm{km}$. C'est $r^3$ qui est proportionnel à $T^2$ : l'écart relatif sur $r$ vaut les deux tiers de celui sur $T$.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

# Quiz 4 « Épreuve de synthèse » (consigne du 2026-12-02) : fichier exercice.py, dans le même dossier
import importlib.util as _ilu
from pathlib import Path as _Path
_spec = _ilu.spec_from_file_location("exercice447", _Path(__file__).with_name("exercice.py"))
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Gravitation et satellites",
        "intro": "Champ de gravitation, vecteurs vitesse et accélération, vitesse d'un satellite, comparaison de deux orbites.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Les lois de Kepler",
        "intro": "Loi des orbites, loi des aires, demi-grand axe, période et vitesses d'une comète.",
        "duree": 8,
        "parties": _P[2:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Troisième loi et satellites géostationnaires",
        "intro": "Satellite géostationnaire, masse de Saturne, programme Python, période et altitude d'une orbite.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
