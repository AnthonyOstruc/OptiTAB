# -*- coding: utf-8 -*-
"""Quiz 4 « Épreuve de synthèse » du chapitre « Lunette astronomique » (notion 455).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Lunette du club : L_A 1,25 δ (f'_1 = 800 mm, D = 64 mm), L_B 80 δ (f'_2 = 12,5 mm) ; O1O2 = 81,25 cm ; G = 64 ;
anneaux de Saturne 2,0e-4 rad → 1,28e-2 rad ≈ 0,73° ; cercle oculaire 64/64 = 1,0 mm ; Lune 9,6e-3 rad et champ
0,96 rad → G ≤ 100, f'_2 ≥ 8,0 mm ; oculaire de 5,0 mm : G = 160 > 2D = 128, d = 0,40 mm, oculaire rapproché de 7,5 mm.
Vérifications : verif_quiz.py.
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la lunette du club d'astronomie",
    "intro": "Une épreuve type bac en 8 questions : rôle des lentilles et réglage afocal, marche du faisceau, grossissement, angle apparent, cercle oculaire, sécurité, champ de l'oculaire et choix d'un oculaire.",
    "duree": 25,
    "parties": [
        "La lunette afocale",
        "Le grossissement",
        "Exploiter les données d’une lunette commerciale",
    ],
    "contexte": r"""Un club d'astronomie construit une lunette afocale avec deux lentilles minces convergentes (figure).

- **Lentille $L_{\mathrm{A}}$** : vergence $C_{\mathrm{A}} = 1{,}25\ \delta$, diamètre $D = 64\ \mathrm{mm}$.
- **Lentille $L_{\mathrm{B}}$** : vergence $C_{\mathrm{B}} = 80\ \delta$.
- **Données** : ce soir-là, la Lune, proche de la Terre, est vue à l'œil nu sous l'angle $9{,}6 \times 10^{-3}\ \mathrm{rad}$ ; les anneaux de Saturne sont vus sous $2{,}0 \times 10^{-4}\ \mathrm{rad}$.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Objectif et réglage",
            "partie": "La lunette afocale",
            "enonce": r"Quelle lentille sert d'objectif, et à quelle distance l'une de l'autre faut-il placer les deux lentilles pour que la lunette soit afocale ?",
            "choix": [
                r"L'objectif est $L_{\mathrm{A}}$ ; les lentilles sont à $81{,}25\ \mathrm{cm}$ l'une de l'autre.",
                r"L'objectif est $L_{\mathrm{B}}$ ; les lentilles sont à $81{,}25\ \mathrm{cm}$ l'une de l'autre.",
                r"L'objectif est $L_{\mathrm{A}}$ ; les lentilles sont à $78{,}75\ \mathrm{cm}$ l'une de l'autre.",
                r"L'objectif est $L_{\mathrm{A}}$ ; les lentilles sont à $80\ \mathrm{cm}$ l'une de l'autre.",
            ],
            "bonne": 0,
            "explication": r"""1. **Distances focales** : $f'_{\mathrm{A}} = \dfrac{1}{1{,}25} = 0{,}800\ \mathrm{m} = 80\ \mathrm{cm}$ ; $f'_{\mathrm{B}} = \dfrac{1}{80} = 0{,}0125\ \mathrm{m} = 1{,}25\ \mathrm{cm}$.
2. **Rôles** : l'objectif a la grande focale : c'est $L_{\mathrm{A}}$ ; $L_{\mathrm{B}}$ sert d'oculaire.
3. **Réglage afocal** : $F'_1 = F_2$, donc $O_1O_2 = f'_1 + f'_2 = 80 + 1{,}25 = 81{,}25\ \mathrm{cm}$ (figure).

::: resultat
Objectif $L_{\mathrm{A}}$ ; lentilles écartées de $81{,}25\ \mathrm{cm}$.
:::

::: attention Erreur fréquente
Prendre la lentille la plus convergente ($80\ \delta$) comme objectif, ou écarter les lentilles de $f'_1$ seulement ($80\ \mathrm{cm}$) : le foyer image de l'objectif doit coïncider avec le foyer **objet** de l'oculaire, situé $1{,}25\ \mathrm{cm}$ avant lui.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Le faisceau à la sortie",
            "partie": "La lunette afocale",
            "enonce": r"On pointe la lunette réglée vers un astre dont la lumière arrive inclinée sur l'axe. Les quatre schémas (angles exagérés) montrent la même marche du faisceau jusqu'à l'image intermédiaire, mais diffèrent à la sortie. Lequel est correct ?",
            "choix_figures": ["x2_a", "x2_b", "x2_c", "x2_d"],
            "bonne": 0,
            "explication": r"""1. **Avant l'oculaire** : le faisceau parallèle converge en $B_1$, dans le plan focal image de l'objectif, donc dans le plan focal objet de l'oculaire, puisque $F'_1 = F_2$.
2. **Après l'oculaire** : des rayons issus d'un même point du plan focal objet émergent **parallèles** entre eux, et parallèles au rayon $B_1O_2$, qui n'est pas dévié (figure).
3. **Sens** : $B_1$ est sous l'axe, donc le rayon $B_1O_2$ remonte : le faisceau sort incliné vers le haut, de l'autre côté de l'axe par rapport à la lumière incidente. L'image est renversée et $\alpha' \gt \alpha$.
4. **Les autres schémas** : un faisceau de sortie parallèle à l'axe, ou incliné vers le bas, n'est pas parallèle à $B_1O_2$ ; un faisceau qui converge après l'oculaire supposerait une lunette non afocale.

::: resultat
Le faisceau sort parallèle, dans la direction de $B_1O_2$, plus incliné qu'à l'entrée.
:::

::: attention Erreur fréquente
Croire que la lunette ramène la lumière parallèlement à l'axe. Le faisceau de sortie reste incliné, et son inclinaison est multipliée par le grossissement : c'est justement ce qui agrandit l'angle apparent.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Le grossissement de la lunette",
            "partie": "Le grossissement",
            "enonce": r"Calculer le grossissement $G$ de la lunette du club.",
            "nature": "nombre",
            "reponses": ["64"],
            "placeholder": "sans unité",
            "tolerance": 0.2,
            "acceptees": ["64", "64,0", "64.0"],
            "refusees": ["65", "6.4", "0.0156"],
            "explication": r"""1. **Expression** : $G = \dfrac{f'_1}{f'_2}$, avec les deux focales dans la même unité.
2. **Calcul** : $G = \dfrac{80\ \mathrm{cm}}{1{,}25\ \mathrm{cm}} = 64$, ou $\dfrac{800\ \mathrm{mm}}{12{,}5\ \mathrm{mm}} = 64$ ; c'est aussi $\dfrac{C_{\mathrm{B}}}{C_{\mathrm{A}}} = \dfrac{80}{1{,}25}$.
3. **Sens** : un astre est vu dans la lunette sous un angle $64$ fois plus grand qu'à l'œil nu.

::: resultat
$G = 64$.
:::

::: attention Erreur fréquente
Mélanger les unités : $\dfrac{80\ \mathrm{cm}}{12{,}5\ \mathrm{mm}}$ calculé « tel quel » donne $6{,}4$. Prendre la longueur de la lunette au lieu de $f'_1$ donne $\dfrac{81{,}25}{1{,}25} = 65$.
:::""",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Les anneaux de Saturne",
            "partie": "Le grossissement",
            "enonce": r"Sous quel angle $\alpha'$ voit-on les anneaux de Saturne dans la lunette ? Donner $\alpha'$ en degrés.",
            "nature": "nombre",
            "reponses": ["0.73"],
            "placeholder": "en degrés",
            "tolerance": 0.01,
            "acceptees": ["0.73", "0,73", "0,733"],
            "refusees": ["0.0128", "0.0115", "1.28"],
            "explication": r"""1. **Angle apparent** : $\alpha' = G\,\alpha = 64 \times 2{,}0 \times 10^{-4} = 1{,}28 \times 10^{-2}\ \mathrm{rad}$.
2. **Conversion** : $\alpha' = 1{,}28 \times 10^{-2} \times \dfrac{180}{\pi} \approx 0{,}73^\circ$.
3. **Comparaison** (figure) : la Lune est vue à l'œil nu sous $9{,}6 \times 10^{-3}\ \mathrm{rad} \approx 0{,}55^\circ$ : dans la lunette, les anneaux paraissent plus grands que la Lune à l'œil nu.

::: resultat
$\alpha' \approx 0{,}73^\circ$, soit $1{,}28 \times 10^{-2}\ \mathrm{rad}$.
:::

::: attention Erreur fréquente
Donner la valeur en radians ($0{,}0128$) alors que l'énoncé demande des degrés, ou convertir l'angle vu à l'œil nu ($0{,}0115^\circ$) en oubliant de le multiplier par le grossissement.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Le cercle oculaire",
            "partie": "Exploiter les données d’une lunette commerciale",
            "enonce": r"Calculer le diamètre $d$ du cercle oculaire de la lunette, en millimètres.",
            "nature": "nombre",
            "reponses": ["1"],
            "placeholder": "en mm",
            "tolerance": 0.05,
            "acceptees": ["1", "1,0", "1.0"],
            "refusees": ["64", "4096", "0.0156"],
            "explication": r"""1. **Expression** : $d = \dfrac{D}{G}$ : la largeur du faisceau est divisée par le grossissement (figure).
2. **Calcul** : $d = \dfrac{64}{64} = 1{,}0\ \mathrm{mm}$.
3. **Interprétation** : toute la lumière collectée par l'objectif de $64\ \mathrm{mm}$ ressort par un disque de $1{,}0\ \mathrm{mm}$, plus petit que la pupille : elle entre entièrement dans l'œil.

::: resultat
$d = 1{,}0\ \mathrm{mm}$.
:::

::: attention Erreur fréquente
Multiplier au lieu de diviser ($64 \times 64$) : le faisceau de sortie est plus **étroit** que l'objectif, pas plus large.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "Observer le Soleil ?",
            "partie": "Exploiter les données d’une lunette commerciale",
            "enonce": r"Pour observer les taches du Soleil sans danger avec cette lunette, il suffit de visser un filtre très sombre contre l'oculaire.",
            "reponse": False,
            "explication": r"""1. **Concentration** : l'objectif concentre toute la lumière solaire qu'il reçoit dans le cercle oculaire, de $1{,}0\ \mathrm{mm}$ de diamètre seulement.
2. **Filtre contre l'oculaire** : il reçoit cette énergie concentrée, chauffe et peut se fendre ; la lumière atteint alors l'œil en une fraction de seconde (figure).
3. **Bonne pratique** : un filtre solaire spécial, placé **devant l'objectif**, arrête la lumière avant qu'elle ne soit concentrée.

::: resultat
Faux : le filtre solaire doit couvrir l'objectif, jamais être placé contre l'oculaire.
:::

::: attention Erreur fréquente
Croire qu'un verre sombre protège quelle que soit sa position. Près de l'oculaire, la lumière est déjà concentrée : la moindre défaillance du filtre brûle la rétine de façon irréversible.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "La Lune en entier",
            "partie": "Exploiter les données d’une lunette commerciale",
            "enonce": r"Le club veut voir la Lune en entier. Ses oculaires ont un champ apparent de $0{,}96\ \mathrm{rad}$. Quelle est la plus petite distance focale d'oculaire qui le permet, avec l'objectif $L_{\mathrm{A}}$ ? Donner $f'_2$ en millimètres.",
            "nature": "nombre",
            "reponses": ["8"],
            "placeholder": "en mm",
            "tolerance": 0.05,
            "acceptees": ["8", "8,0", "8.0"],
            "refusees": ["12.5", "100", "0.8"],
            "explication": r"""1. **Condition** : la Lune est vue en entier si $G\,\alpha \le 0{,}96\ \mathrm{rad}$, soit $G \le \dfrac{0{,}96}{9{,}6 \times 10^{-3}} = 100$.
2. **Oculaire** : $G = \dfrac{800}{f'_2} \le 100$, soit $f'_2 \ge \dfrac{800}{100} = 8{,}0\ \mathrm{mm}$.
3. **Vérification** (figure) : avec l'oculaire de $12{,}5\ \mathrm{mm}$ ($G = 64$), $G\,\alpha \approx 0{,}61\ \mathrm{rad}$ : la Lune est entière ; avec $8{,}0\ \mathrm{mm}$ ($G = 100$), elle remplit tout juste le champ ; avec $5{,}0\ \mathrm{mm}$ ($G = 160$), elle est coupée.

::: resultat
$f'_2 = 8{,}0\ \mathrm{mm}$ au minimum.
:::

::: attention Erreur fréquente
Garder la focale de l'objectif en centimètres ($\dfrac{80}{100} = 0{,}8$) alors que la réponse est attendue en millimètres, ou chercher une focale **maximale** : plus la focale de l'oculaire est petite, plus le grossissement est fort et plus la portion de ciel visible est étroite.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Un oculaire de 5,0 mm ?",
            "partie": "Exploiter les données d’une lunette commerciale",
            "enonce": r"Le club hésite à acheter un oculaire de $5{,}0\ \mathrm{mm}$, de même champ apparent que les autres. Quelles affirmations sont exactes ?",
            "choix": [
                r"Le grossissement obtenu, $160$, dépasse le grossissement maximal utile de la lunette, d'environ $128$.",
                r"Le cercle oculaire ne mesure plus que $0{,}40\ \mathrm{mm}$ : l'image est plus sombre.",
                r"La portion de ciel visible est plus petite qu'avec l'oculaire de $12{,}5\ \mathrm{mm}$.",
                r"Les détails visibles sont plus fins, puisque le grossissement est plus fort.",
                r"Pour garder la lunette afocale, il faut éloigner l'oculaire de l'objectif de $7{,}5\ \mathrm{mm}$.",
            ],
            "bonnes": [0, 1, 2],
            "explication": r"""1. **Grossissement** : $G = \dfrac{800}{5{,}0} = 160$ ; le maximum utile vaut environ $2D = 2 \times 64 = 128$ : il est dépassé.
2. **Cercle oculaire** : $d = \dfrac{64}{160} = 0{,}40\ \mathrm{mm}$ : la même lumière est étalée sur une image plus grande, donc plus sombre.
3. **Champ** : à champ apparent égal, la portion de ciel visible vaut $\dfrac{0{,}96}{G}$ : elle diminue quand $G$ augmente.
4. **Détails** : leur finesse est limitée par la diffraction, donc par le diamètre $D$ ; au-delà de $128$, l'image grossit sans montrer de détails nouveaux.
5. **Réglage** (figure) : le foyer objet du nouvel oculaire doit rester en $F'_1$, à $5{,}0\ \mathrm{mm}$ de lui au lieu de $12{,}5\ \mathrm{mm}$ : on **rapproche** l'oculaire de $7{,}5\ \mathrm{mm}$ ($O_1O_2$ passe de $81{,}25$ à $80{,}50\ \mathrm{cm}$).

::: resultat
Affirmations exactes : grossissement au-delà du maximum utile, image plus sombre (cercle oculaire de $0{,}40\ \mathrm{mm}$), portion de ciel plus petite.
:::

::: attention Erreur fréquente
Penser qu'un grossissement plus fort montre toujours plus de détails. Au-delà de $2D$, l'image est seulement plus grande, plus sombre et plus floue ; elle tremble aussi davantage.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
