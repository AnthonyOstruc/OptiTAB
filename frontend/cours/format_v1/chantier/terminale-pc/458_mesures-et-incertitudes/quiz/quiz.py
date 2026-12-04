# -*- coding: utf-8 -*-
"""Quiz du chapitre « Mesures et incertitudes » (physique-chimie Terminale, notion 458).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (pesées décalées, histogramme des portées, intervalles ± s et ± s/√n, balances, triangle
des incertitudes, barres d'incertitudes relatives, intervalles x ± 2u, courbe 1/√n, fentes d'Young).
Vérifications : verif_quiz.py. Parties = sections du cours (cours_459.txt).
Données différentes du cours (chronométrages 2,31-2,35 s, règle, burette 0,1 mL, g = 9,7854, v = 342,46, L = 1,50 m,
d = 2,0 mm, 12,3 + 8,6 cm, disque de 20,0 mm, vitesse 1,000 m en 0,452 s, g = 9,62 / 9,79 / 9,75) et des exercices
(pendule, concentration, célérité de la lumière, masse volumique, épaisseur d'une feuille, thermomètre, pipette) :
balance décalée de 0,4 g, 20 portées de 41 à 46 cm, 16 titrages (14,62 mL ; s = 0,24 mL), éprouvette de 2 mL, pied à
coulisse ± 0,05 mm, 25 durées (s = 0,40 s), pesées 52,37 g et 77,42 g (± 0,05 g), ℓ = 12,437 cm, U = 1,2846 V,
températures 18,4 et 31,7 °C (u = 0,12 °C), R = U/I (6,12 V ; 48,5 mA), capacité thermique 4,05 / 4,18, focales
20,4 / 19,6 cm, énergie cinétique simulée, ultrasons 337,2 / 343,2 m/s, épreuve sur un pointeur laser de 650 nm.
"""

_CHAPITRE = {
    "notion": 458,
    "titre": "Mesures et incertitudes",
    "parties": [
        "La variabilité de la mesure",
        "L’incertitude-type",
        "Écrire un résultat",
        "Incertitude-type composée",
        "Comparer à une valeur de référence",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : série de mesures et incertitude-type
    {
        "id": "a1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Erreur systématique",
        "partie": "La variabilité de la mesure",
        "enonce": r"Le zéro d'une balance est mal réglé : elle affiche toutes les masses $0{,}4\ \mathrm{g}$ trop grandes. Un élève pèse $20$ fois le même objet et calcule la moyenne de ses mesures : ce décalage disparaît dans la moyenne.",
        "reponse": False,
        "explication": r"""1. **Nature de l'erreur** : le décalage de $0{,}4\ \mathrm{g}$ est le même, dans le même sens, à chaque pesée : c'est une **erreur systématique**.
2. **Effet de la moyenne** : moyenner compense en partie les erreurs **aléatoires**, qui tombent tantôt d'un côté, tantôt de l'autre. Un décalage identique pour toutes les mesures se retrouve tel quel dans la moyenne.
3. **Conséquence** : les $20$ pesées se regroupent autour de $25{,}4\ \mathrm{g}$ pour un objet de $25{,}0\ \mathrm{g}$ (figure) ; leur moyenne garde l'erreur de $0{,}4\ \mathrm{g}$.
4. **Remède** : régler le zéro (tarer) ou étalonner la balance avec une masse connue.

::: resultat
Faux : la répétition réduit la dispersion, pas une erreur systématique ; la moyenne reste décalée de $0{,}4\ \mathrm{g}$.
:::

::: attention Erreur fréquente
Croire que répéter les mesures corrige toutes les erreurs. Une erreur systématique se repère en comparant à une référence ou en changeant de méthode ; elle se corrige en modifiant le protocole ou en étalonnant l'appareil.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Moyenne d'après un histogramme",
        "partie": "La variabilité de la mesure",
        "enonce": r"Un lanceur à ressort projette une bille sur le sol ; on mesure la portée de $20$ lancers, arrondie au centimètre. L'histogramme donne le nombre de lancers pour chaque portée (figure). Calculer la portée moyenne, en centimètres.",
        "figure": "a2_enonce",
        "nature": "nombre",
        "reponses": ["43.6"],
        "placeholder": "en cm",
        "tolerance": 0.05,
        "acceptees": ["43,6", "43.6", "43,60"],
        "refusees": ["43", "145.3", "43.5", "6"],
        "explication": r"""1. **Effectif total** : $1 + 3 + 6 + 5 + 3 + 2 = 20$ lancers.
2. **Somme des portées** : chaque valeur compte autant de fois que son effectif : $41 \times 1 + 42 \times 3 + 43 \times 6 + 44 \times 5 + 45 \times 3 + 46 \times 2 = 872\ \mathrm{cm}$.
3. **Moyenne** : $\bar{x} = \dfrac{872}{20} = 43{,}6\ \mathrm{cm}$.
4. **Contrôle** : la moyenne tombe entre $43$ et $44\ \mathrm{cm}$, là où se trouvent les barres les plus hautes (figure).

::: resultat
$\bar{x} = 43{,}6\ \mathrm{cm}$.
:::

::: attention Erreur fréquente
Diviser par le nombre de barres ($\dfrac{872}{6} \approx 145$) au lieu du nombre de mesures, ou répondre la valeur la plus fréquente ($43\ \mathrm{cm}$), qui n'est pas la moyenne.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Incertitude-type de type A",
        "partie": "L’incertitude-type",
        "enonce": r"Seize titrages indépendants d'une même solution donnent un volume équivalent moyen $\bar{V}_E = 14{,}62\ \mathrm{mL}$ ; la calculatrice indique un écart-type $s = 0{,}24\ \mathrm{mL}$. Quelle est l'incertitude-type sur $\bar{V}_E$ ?",
        "choix": [
            r"$0{,}06\ \mathrm{mL}$",
            r"$0{,}24\ \mathrm{mL}$",
            r"$0{,}015\ \mathrm{mL}$",
            r"$0{,}96\ \mathrm{mL}$",
        ],
        "bonne": 0,
        "explication": r"""1. **Type d'évaluation** : $n = 16$ mesures indépendantes, donc évaluation de type A.
2. **Relation** : $u(\bar{V}_E) = \dfrac{s}{\sqrt{n}} = \dfrac{0{,}24}{\sqrt{16}}$.
3. **Calcul** : $\sqrt{16} = 4$, donc $u(\bar{V}_E) = \dfrac{0{,}24}{4} = 0{,}06\ \mathrm{mL}$.
4. **Interprétation** : une mesure isolée est dispersée de $\pm\, 0{,}24\ \mathrm{mL}$ ; la moyenne de $16$ mesures est quatre fois plus précise (figure).

::: resultat
$u(\bar{V}_E) = \dfrac{0{,}24}{\sqrt{16}} = 0{,}06\ \mathrm{mL}$.
:::

::: attention Erreur fréquente
Prendre l'écart-type $s$ comme incertitude sur la moyenne ($0{,}24$), diviser par $n$ au lieu de $\sqrt{n}$ ($0{,}015$) ou multiplier par $\sqrt{n}$ ($0{,}96$).
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Choisir l'évaluation",
        "partie": "L’incertitude-type",
        "enonce": r"Associer chaque situation de mesure à l'incertitude-type qui lui correspond.",
        "gauche": [
            r"Une seule lecture sur une éprouvette graduée tous les $2\ \mathrm{mL}$",
            r"Une seule mesure au pied à coulisse, de précision $\pm\, 0{,}05\ \mathrm{mm}$ indiquée par le fabricant",
            r"$25$ mesures indépendantes d'une durée, d'écart-type $s = 0{,}40\ \mathrm{s}$",
            r"Un chronométrage déclenché à la main, sur un chronomètre qui affiche le centième de seconde",
        ],
        "droite": [
            r"$u = \dfrac{2}{\sqrt{12}} \approx 0{,}58\ \mathrm{mL}$",
            r"$u = \dfrac{0{,}05}{\sqrt{3}} \approx 0{,}029\ \mathrm{mm}$",
            r"$u = \dfrac{0{,}40}{\sqrt{25}} = 0{,}08\ \mathrm{s}$",
            r"$u$ fixée par le temps de réaction, de l'ordre de $0{,}1\ \mathrm{s}$",
        ],
        "explication": r"""1. **Éprouvette** : une seule lecture sur un appareil gradué : type B, $u = \dfrac{\text{graduation}}{\sqrt{12}} = \dfrac{2}{\sqrt{12}} \approx 0{,}58\ \mathrm{mL}$.
2. **Pied à coulisse** : une précision $\pm\, a$ donnée par le fabricant : type B, $u = \dfrac{a}{\sqrt{3}} = \dfrac{0{,}05}{\sqrt{3}} \approx 0{,}029\ \mathrm{mm}$.
3. **Série de 25 durées** : mesures répétées : type A, $u = \dfrac{s}{\sqrt{n}} = \dfrac{0{,}40}{5} = 0{,}08\ \mathrm{s}$.
4. **Chronométrage manuel** : l'affichage au centième ne donne que $\dfrac{0{,}01}{\sqrt{12}} \approx 0{,}003\ \mathrm{s}$ ; le temps de réaction, de l'ordre de $0{,}1\ \mathrm{s}$, est la source dominante.

::: resultat
Éprouvette → $\dfrac{2}{\sqrt{12}}$ ; pied à coulisse → $\dfrac{0{,}05}{\sqrt{3}}$ ; série de $25$ → $\dfrac{0{,}40}{\sqrt{25}}$ ; chronométrage manuel → temps de réaction.
:::

::: attention Erreur fréquente
Confondre les deux formules de type B : $\sqrt{12}$ pour une **graduation**, $\sqrt{3}$ pour une précision $\pm\, a$ donnée par le fabricant. Et ne pas oublier d'identifier la source dominante.
:::""",
    },
    {
        "id": "a5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Masse obtenue par différence",
        "partie": "L’incertitude-type",
        "enonce": r"Pour connaître la masse d'eau versée dans un bécher, on pèse le bécher vide puis plein, sur une balance dont le fabricant indique une précision de $\pm\, 0{,}05\ \mathrm{g}$ (figure). On admet que les deux pesées sont indépendantes. Calculer l'incertitude-type sur la masse d'eau $m = m_2 - m_1$, en grammes. Donnée : $u(m) = \sqrt{u(m_1)^2 + u(m_2)^2}$.",
        "figure": "a5_enonce",
        "nature": "nombre",
        "reponses": ["0.041"],
        "placeholder": "en g",
        "tolerance": 0.003,
        "acceptees": ["0,041", "0.041", "0,04"],
        "refusees": ["0.029", "0.1", "0.058", "0.05"],
        "explication": r"""1. **Chaque pesée** : une précision $\pm\, a$ du fabricant donne $u = \dfrac{a}{\sqrt{3}} = \dfrac{0{,}05}{\sqrt{3}} \approx 0{,}029\ \mathrm{g}$, pour $m_1$ comme pour $m_2$.
2. **Masse d'eau** : $m = 77{,}42 - 52{,}37 = 25{,}05\ \mathrm{g}$, différence de deux mesures indépendantes.
3. **Combinaison** : $u(m) = \sqrt{0{,}029^2 + 0{,}029^2} = 0{,}029 \times \sqrt{2} \approx 0{,}041\ \mathrm{g}$ (figure).

::: resultat
$u(m) \approx 0{,}041\ \mathrm{g}$, pour $m = 25{,}05\ \mathrm{g}$.
:::

::: attention Erreur fréquente
Additionner les incertitudes ($0{,}029 + 0{,}029 \approx 0{,}058$) ou prendre la précision elle-même ($0{,}05$) : les incertitudes indépendantes se combinent quadratiquement, et une précision $\pm\, a$ se divise par $\sqrt{3}$.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : écrire et composer
    {
        "id": "b1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Chiffres significatifs",
        "partie": "Écrire un résultat",
        "enonce": r"Un élève écrit le résultat de sa mesure : $\ell = (12{,}437 \pm 0{,}2)\ \mathrm{cm}$. Cette écriture est correcte.",
        "reponse": False,
        "explication": r"""1. **Incertitude** : $0{,}2\ \mathrm{cm}$ porte sur le chiffre des **dixièmes**.
2. **Règle** : la valeur s'arrête à la même décimale que l'incertitude ; les centièmes et les millièmes de $12{,}437$ ne sont pas significatifs.
3. **Arrondi** : $12{,}437 \approx 12{,}4$.

::: resultat
Faux : on écrit $\ell = (12{,}4 \pm 0{,}2)\ \mathrm{cm}$.
:::

::: attention Erreur fréquente
Recopier tous les chiffres de la calculatrice : ils donnent une fausse impression de précision. C'est l'incertitude qui fixe le dernier chiffre écrit.
:::""",
    },
    {
        "id": "b2",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Arrondir l'incertitude",
        "partie": "Écrire un résultat",
        "enonce": r"Une série de mesures de tension donne une moyenne $\bar{U} = 1{,}2846\ \mathrm{V}$ et une incertitude-type calculée $u = 0{,}0172\ \mathrm{V}$. On garde un seul chiffre significatif pour l'incertitude. Quelle écriture est correcte ?",
        "choix": [
            r"$U = (1{,}28 \pm 0{,}02)\ \mathrm{V}$",
            r"$U = (1{,}2846 \pm 0{,}02)\ \mathrm{V}$",
            r"$U = (1{,}28 \pm 0{,}01)\ \mathrm{V}$",
            r"$U = (1{,}3 \pm 0{,}02)\ \mathrm{V}$",
        ],
        "bonne": 0,
        "explication": r"""1. **Incertitude** : avec un chiffre significatif, arrondie **par excès** : $0{,}0172 \to 0{,}02\ \mathrm{V}$.
2. **Valeur** : arrondie à la même décimale, les centièmes : $1{,}2846 \to 1{,}28\ \mathrm{V}$.
3. **Écriture** : $U = (1{,}28 \pm 0{,}02)\ \mathrm{V}$.

::: resultat
$U = (1{,}28 \pm 0{,}02)\ \mathrm{V}$.
:::

::: attention Erreur fréquente
Arrondir l'incertitude au plus proche ($0{,}01$) : cela la sous-estime. Garder trop de chiffres sur la valeur ($1{,}2846$) ou trop peu ($1{,}3$) rompt l'accord entre la valeur et son incertitude.
:::""",
    },
    {
        "id": "b3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Du tableau de mesures au résultat",
        "partie": "Écrire un résultat",
        "enonce": r"Remettre dans l'ordre les étapes qui mènent d'une série de mesures répétées à l'écriture du résultat.",
        "etapes": [
            r"Repérer une éventuelle valeur aberrante et l'écarter en le justifiant",
            r"Calculer la moyenne $\bar{x}$ et l'écart-type $s$ de la série",
            r"Calculer l'incertitude-type $u = \dfrac{s}{\sqrt{n}}$",
            r"Arrondir $u$ par excès à un ou deux chiffres significatifs",
            r"Arrondir $\bar{x}$ à la même décimale que $u$ et écrire le résultat avec son unité",
        ],
        "explication": r"""1. **Vérifier la série** : une erreur de lecture ou de saisie fausserait la moyenne et l'écart-type ; on l'écarte d'abord, avec une justification.
2. **Résumer la série** : $\bar{x}$ estime la valeur, $s$ mesure la dispersion.
3. **Incertitude-type** : évaluation de type A, $u = \dfrac{s}{\sqrt{n}}$.
4. **Arrondir l'incertitude** : un ou deux chiffres significatifs, par excès.
5. **Écrire** : la valeur s'arrête à la même décimale que $u$, puis l'unité : $x = (\bar{x} \pm u)$ unité.

::: resultat
Valeur aberrante → $\bar{x}$ et $s$ → $u = \dfrac{s}{\sqrt{n}}$ → arrondi de $u$ → arrondi de $\bar{x}$ et écriture.
:::

::: attention Erreur fréquente
Arrondir la moyenne **avant** de connaître l'incertitude : c'est $u$ qui décide du nombre de décimales à garder.
:::""",
    },
    {
        "id": "b4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Incertitude sur une différence",
        "partie": "Incertitude-type composée",
        "enonce": r"Lors d'une expérience de calorimétrie, la température passe de $\theta_1 = 18{,}4\ ^\circ\mathrm{C}$ à $\theta_2 = 31{,}7\ ^\circ\mathrm{C}$. Chaque température est connue avec une incertitude-type de $0{,}12\ ^\circ\mathrm{C}$, les deux mesures étant indépendantes. Calculer l'incertitude-type sur l'élévation de température $\Delta\theta = \theta_2 - \theta_1$, en °C.",
        "nature": "nombre",
        "reponses": ["0.17"],
        "placeholder": "en °C",
        "tolerance": 0.03,
        "acceptees": ["0,17", "0.17", "0,18"],
        "refusees": ["0.24", "0.0288", "0.12", "13.3"],
        "explication": r"""1. **Relation** : pour une différence, $u(\Delta\theta) = \sqrt{u(\theta_1)^2 + u(\theta_2)^2}$.
2. **Calcul** : $u(\Delta\theta) = \sqrt{0{,}12^2 + 0{,}12^2} = 0{,}12 \times \sqrt{2} \approx 0{,}17\ ^\circ\mathrm{C}$.
3. **Image** : les deux incertitudes s'ajoutent comme les côtés d'un angle droit ; le résultat est l'hypoténuse, plus courte que la somme $0{,}24\ ^\circ\mathrm{C}$ (figure).
4. **Résultat** : $\Delta\theta = 31{,}7 - 18{,}4 = 13{,}3\ ^\circ\mathrm{C}$, avec $u \approx 0{,}17\ ^\circ\mathrm{C}$ (ou $0{,}2\ ^\circ\mathrm{C}$ avec un seul chiffre, par excès).

::: resultat
$u(\Delta\theta) \approx 0{,}17\ ^\circ\mathrm{C}$, pour $\Delta\theta = 13{,}3\ ^\circ\mathrm{C}$.
:::

::: attention Erreur fréquente
Additionner directement les incertitudes ($0{,}24$) ou oublier la racine ($0{,}12^2 + 0{,}12^2 \approx 0{,}029$). Pour une **différence**, les incertitudes ne se soustraient jamais : elles se combinent quadratiquement.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Incertitude sur un quotient",
        "partie": "Incertitude-type composée",
        "enonce": r"On détermine la résistance d'un conducteur ohmique par $R = \dfrac{U}{I}$, avec $U = 6{,}12\ \mathrm{V}$ ($u(U) = 0{,}03\ \mathrm{V}$) et $I = 48{,}5\ \mathrm{mA}$ ($u(I) = 0{,}6\ \mathrm{mA}$). Calculer l'incertitude-type $u(R)$, en ohms. Donnée : $\dfrac{u(R)}{R} = \sqrt{\left(\dfrac{u(U)}{U}\right)^2 + \left(\dfrac{u(I)}{I}\right)^2}$.",
        "nature": "nombre",
        "reponses": ["1.7"],
        "placeholder": "en Ω",
        "tolerance": 0.1,
        "acceptees": ["1,7", "1.7", "1,68"],
        "refusees": ["0.013", "2.2", "126", "0.6"],
        "explication": r"""1. **Valeur** : $R = \dfrac{6{,}12}{48{,}5 \times 10^{-3}} \approx 126{,}2\ \Omega$.
2. **Incertitudes relatives** : $\dfrac{0{,}03}{6{,}12} \approx 0{,}49\ \%$ et $\dfrac{0{,}6}{48{,}5} \approx 1{,}24\ \%$ (même unité au numérateur et au dénominateur).
3. **Combinaison** : $\dfrac{u(R)}{R} = \sqrt{0{,}0049^2 + 0{,}0124^2} \approx 1{,}33\ \%$ ; celle de $I$ domine (figure).
4. **Incertitude absolue** : $u(R) \approx 0{,}0133 \times 126{,}2 \approx 1{,}7\ \Omega$, d'où $R = (126{,}2 \pm 1{,}7)\ \Omega$.

::: resultat
$u(R) \approx 1{,}7\ \Omega$ : $R = (126{,}2 \pm 1{,}7)\ \Omega$.
:::

::: attention Erreur fréquente
Répondre l'incertitude **relative** ($0{,}013$) au lieu de l'incertitude-type en ohms, ou additionner les incertitudes relatives ($1{,}73\ \%$, soit $2{,}2\ \Omega$). Pour améliorer la mesure, c'est l'ampèremètre qu'il faut changer.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : simulation et comparaison
    {
        "id": "c1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Compatible ou non ?",
        "partie": "Comparer à une valeur de référence",
        "enonce": r"Un groupe mesure la capacité thermique massique de l'eau : $c = 4{,}05\ \mathrm{kJ\cdot kg^{-1}\cdot K^{-1}}$, avec une incertitude-type $u(c) = 0{,}08\ \mathrm{kJ\cdot kg^{-1}\cdot K^{-1}}$. La valeur de référence est $4{,}18\ \mathrm{kJ\cdot kg^{-1}\cdot K^{-1}}$. Ce résultat est compatible avec la référence.",
        "reponse": True,
        "explication": r"""1. **Écart** : $|4{,}05 - 4{,}18| = 0{,}13\ \mathrm{kJ\cdot kg^{-1}\cdot K^{-1}}$.
2. **Écart normalisé** : $z = \dfrac{0{,}13}{0{,}08} \approx 1{,}6$.
3. **Conclusion** : $z \le 2$ : la référence se trouve dans l'intervalle $4{,}05 \pm 2 \times 0{,}08 = [3{,}89 \,;\, 4{,}21]$ (figure).

::: resultat
Vrai : $z \approx 1{,}6 \le 2$, le résultat est compatible avec la référence.
:::

::: attention Erreur fréquente
Comparer l'écart $0{,}13$ directement à $u = 0{,}08$ et conclure à tort « non compatible » : le critère porte sur $z = \dfrac{|x - x_{\text{réf}}|}{u(x)}$, comparé à $2$.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "multi",
        "niveau": "Entraînement",
        "theme": "Interpréter et améliorer",
        "partie": "Comparer à une valeur de référence",
        "enonce": r"Parmi les affirmations suivantes, lesquelles sont exactes ?",
        "choix": [
            r"Un écart normalisé $z \le 2$ prouve que la mesure est exacte.",
            r"Faire quatre fois plus de mesures divise par $2$ l'incertitude-type de type A.",
            r"Répéter les mesures corrige une erreur systématique.",
            r"Si $z > 2$, on recherche une erreur systématique ou une incertitude sous-estimée.",
            r"Une mesure très imprécise est compatible avec presque toutes les valeurs de référence.",
        ],
        "bonnes": [1, 3, 4],
        "explication": r"""1. **$z \le 2$** : faux ; cela indique seulement que l'écart peut s'expliquer par les incertitudes, pas que la mesure ou le modèle sont justes.
2. **Nombre de mesures** : exact ; $u = \dfrac{s}{\sqrt{n}}$ : avec $4n$ mesures, $\sqrt{4n} = 2\sqrt{n}$, l'incertitude est divisée par $2$ (figure).
3. **Erreur systématique** : faux ; elle décale toutes les mesures dans le même sens, la répétition ne la fait pas disparaître.
4. **$z > 2$** : exact ; on vérifie le protocole, l'étalonnage, le modèle et l'évaluation de l'incertitude.
5. **Mesure imprécise** : exact ; si $u$ est très grande, $z$ est petit pour presque toute référence : la compatibilité n'apprend alors presque rien.

::: resultat
Affirmations exactes : quatre fois plus de mesures divisent $u$ par $2$ ; $z > 2$ impose de chercher une erreur ; une mesure imprécise est compatible avec presque tout.
:::

::: attention Erreur fréquente
Penser que l'incertitude diminue proportionnellement au nombre de mesures : elle ne diminue que comme $\dfrac{1}{\sqrt{n}}$. Il faut $100$ fois plus de mesures pour la diviser par $10$.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Comparer deux méthodes",
        "partie": "Comparer à une valeur de référence",
        "enonce": r"La distance focale d'une même lentille est mesurée par deux méthodes indépendantes : $f'_1 = (20{,}4 \pm 0{,}3)\ \mathrm{cm}$ et $f'_2 = (19{,}6 \pm 0{,}4)\ \mathrm{cm}$ (figure). Calculer l'écart normalisé $z = \dfrac{|f'_1 - f'_2|}{\sqrt{u_1^2 + u_2^2}}$ (relation fournie).",
        "figure": "c3_enonce",
        "nature": "nombre",
        "reponses": ["1.6"],
        "placeholder": "sans unité",
        "tolerance": 0.05,
        "acceptees": ["1,6", "1.6", "1,60"],
        "refusees": ["2", "2.7", "1.1", "0.8"],
        "explication": r"""1. **Écart** : $|20{,}4 - 19{,}6| = 0{,}8\ \mathrm{cm}$.
2. **Incertitude combinée** : $\sqrt{0{,}3^2 + 0{,}4^2} = \sqrt{0{,}25} = 0{,}5\ \mathrm{cm}$.
3. **Écart normalisé** : $z = \dfrac{0{,}8}{0{,}5} = 1{,}6$ (figure).
4. **Conclusion** : $z \le 2$ : les deux mesures sont compatibles entre elles.

::: resultat
$z = 1{,}6$ : les deux méthodes donnent des résultats compatibles.
:::

::: attention Erreur fréquente
Diviser par une seule incertitude ($\dfrac{0{,}8}{0{,}4} = 2{,}0$ ou $\dfrac{0{,}8}{0{,}3} \approx 2{,}7$) ou par leur somme ($\dfrac{0{,}8}{0{,}7} \approx 1{,}1$) : les deux résultats sont incertains, leurs incertitudes se combinent quadratiquement.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "qcm",
        "niveau": "Approfondissement",
        "theme": "Simulation de Monte-Carlo",
        "partie": "Incertitude-type composée",
        "enonce": r"""On mesure la masse d'un chariot, $m = 0{,}250\ \mathrm{kg}$ ($u = 0{,}001\ \mathrm{kg}$), et sa vitesse, $v = 3{,}20\ \mathrm{m\cdot s^{-1}}$ ($u = 0{,}05\ \mathrm{m\cdot s^{-1}}$). Le programme simule l'énergie cinétique $E_c = \frac{1}{2}\,m\,v^2$ et affiche la moyenne et l'écart-type des valeurs obtenues. Quelle ligne affiche-t-il ?

```python
import random
from statistics import mean, stdev
random.seed(7)
E = []
for k in range(50000):
    m = random.gauss(0.250, 0.001)
    v = random.gauss(3.20, 0.05)
    E.append(0.5 * m * v ** 2)
print(round(mean(E), 2), round(stdev(E), 2))
```""",
        "choix": [
            r"`1.28 0.04`",
            r"`1.28 0.02`",
            r"`1.28 0.05`",
            r"`0.04 1.28`",
        ],
        "bonne": 0,
        "explication": r"""1. **Moyenne** : $E_c = \frac{1}{2} \times 0{,}250 \times 3{,}20^2 = 1{,}28\ \mathrm{J}$ ; la moyenne des valeurs simulées en est très proche.
2. **Incertitudes relatives** : $\dfrac{0{,}001}{0{,}250} = 0{,}4\ \%$ pour $m$ ; $\dfrac{0{,}05}{3{,}20} \approx 1{,}6\ \%$ pour $v$, qui compte **double** car $v$ est au carré : $3{,}1\ \%$.
3. **Écart-type attendu** : $\sqrt{0{,}4^2 + 3{,}1^2} \approx 3{,}2\ \%$ de $1{,}28\ \mathrm{J}$, soit $0{,}04\ \mathrm{J}$ : c'est l'incertitude-type sur $E_c$ que donne la simulation.
4. **Ordre d'affichage** : `mean` d'abord, `stdev` ensuite : `1.28 0.04`.

::: resultat
`1.28 0.04` : $E_c = (1{,}28 \pm 0{,}04)\ \mathrm{J}$.
:::

::: attention Erreur fréquente
Oublier que la vitesse au carré double son incertitude relative (`0.02`), ou additionner les incertitudes relatives (`0.05`). La simulation, elle, ne fait aucune de ces erreurs : elle n'a besoin que de la formule de $E_c$.
:::""",
    },
    {
        "id": "c5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Écart-type ou incertitude-type ?",
        "partie": "Comparer à une valeur de référence",
        "enonce": r"Neuf mesures indépendantes de la célérité des ultrasons dans l'air donnent une moyenne de $337{,}2\ \mathrm{m\cdot s^{-1}}$ et un écart-type $s = 3{,}0\ \mathrm{m\cdot s^{-1}}$. La valeur de référence, à la température de la salle, est $343{,}2\ \mathrm{m\cdot s^{-1}}$. Calculer l'écart normalisé $z$.",
        "nature": "nombre",
        "reponses": ["6.0"],
        "placeholder": "sans unité",
        "tolerance": 0.1,
        "acceptees": ["6", "6,0", "6.0"],
        "refusees": ["2", "18", "0.67", "2.0"],
        "explication": r"""1. **Incertitude-type sur la moyenne** : $u = \dfrac{s}{\sqrt{n}} = \dfrac{3{,}0}{\sqrt{9}} = 1{,}0\ \mathrm{m\cdot s^{-1}}$.
2. **Écart** : $|337{,}2 - 343{,}2| = 6{,}0\ \mathrm{m\cdot s^{-1}}$.
3. **Écart normalisé** : $z = \dfrac{6{,}0}{1{,}0} = 6{,}0 > 2$ : le résultat n'est **pas** compatible (figure).
4. **Suite** : chercher une erreur systématique (distance émetteur-récepteur mal repérée, température différente de celle supposée).

::: resultat
$z = 6{,}0$ : résultat non compatible avec la référence.
:::

::: attention Erreur fréquente
Diviser par l'écart-type $s$ au lieu de $\dfrac{s}{\sqrt{n}}$ : on trouverait $z = 2{,}0$ et l'on conclurait à tort que le résultat est compatible.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

# ------------------------------------------------------------------ quiz 4 : l'épreuve de synthèse (exercice.py)
import importlib.util as _ilu  # noqa: E402
from pathlib import Path as _Path  # noqa: E402

_spec = _ilu.spec_from_file_location("exercice_458", _Path(__file__).resolve().parent / "exercice.py")
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Série de mesures et incertitude-type",
        "intro": "Erreur systématique, moyenne d'après un histogramme, incertitudes-types de type A et de type B, mesure obtenue par différence.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Écrire un résultat, composer des incertitudes",
        "intro": "Chiffres significatifs, arrondi de l'incertitude, étapes de l'écriture d'un résultat, incertitude sur une différence et sur un quotient.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Simulation et comparaison à une référence",
        "intro": "Écart normalisé, effet du nombre de mesures, comparaison de deux méthodes, simulation de Monte-Carlo et piège de l'écart-type.",
        "duree": 8,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
