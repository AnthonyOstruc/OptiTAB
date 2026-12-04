# -*- coding: utf-8 -*-
"""Quiz 4 « Épreuve de synthèse » du chapitre « Intensité sonore et atténuation » (notion 452).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Éolienne : nacelle à 120 m, maison à 500 m du pied du mât, P = 0,050 W ; r = √(120² + 500²) ≈ 514 m ;
I ≈ 1,50 × 10⁻⁸ W/m², L ≈ 41,8 dB ; bruit de fond 36 dB : total ≈ 42,8 dB, émergence ≈ 6,8 dB > 3 dB ;
éolienne seule à 36 dB vers 1 000 m ; bridage : P_max ≈ 0,013 W. Règle réelle (arrêté du 26 août 2011) :
émergence nocturne limitée à 3 dB(A) quand le bruit ambiant dépasse 35 dB(A). Vérifications : verif_quiz.py.
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : l'éolienne et la maison voisine",
    "intro": "Une épreuve type bac en 8 questions : intensité d'une source ponctuelle, décibels, bruit de fond, émergence réglementaire, atténuation avec la distance et bridage.",
    "duree": 25,
    "parties": [
        "Intensité sonore",
        "Niveau d’intensité sonore",
        "Atténuation",
        "Mesurer un niveau sonore",
    ],
    "contexte": r"""Une maison se trouve à $d = 500\ \mathrm{m}$ du pied du mât d'une éolienne dont la nacelle est à $h = 120\ \mathrm{m}$ de hauteur (figure). La nacelle, où naît l'essentiel du bruit, est assimilée à une source ponctuelle de puissance sonore $P = 0{,}050\ \mathrm{W}$ qui émet de la même façon dans toutes les directions. On néglige l'absorption par l'air et les réflexions sur le sol.

- $I_0 = 1{,}0 \times 10^{-12}\ \mathrm{W\cdot m^{-2}}$.
- **Document** : la nuit, le bruit de fond mesuré devant la maison, éolienne arrêtée, est de $36{,}0\ \mathrm{dB}$. La réglementation limite l'**émergence**, différence entre le niveau mesuré éolienne en marche et le bruit de fond, à $3\ \mathrm{dB}$ la nuit (on assimile ici les dBA à des dB).""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Une puissance qui se conserve",
            "partie": "Intensité sonore",
            "enonce": r"La puissance sonore émise par la nacelle se conserve en se propageant. L'intensité sonore à la maison est donc la même qu'à $10\ \mathrm{m}$ de la nacelle.",
            "reponse": False,
            "explication": r"""1. **Conservation** : sans absorption, toute la puissance $P$ traverse chaque sphère centrée sur la nacelle ; c'est la puissance **totale** qui se conserve.
2. **Répartition** : cette puissance se répartit sur une surface $4\pi r^2$ de plus en plus grande, donc $I = \dfrac{P}{4\pi r^2}$ diminue.
3. **Ordre de grandeur** : la maison est environ $51$ fois plus loin que le point à $10\ \mathrm{m}$, l'intensité y est environ $51^2 \approx 2\,600$ fois plus faible.

::: resultat
Faux : la puissance totale se conserve, mais l'intensité, puissance par mètre carré, diminue comme $\dfrac{1}{r^2}$.
:::

::: attention Erreur fréquente
Confondre puissance ($\mathrm{W}$) et intensité ($\mathrm{W\cdot m^{-2}}$) : c'est l'intensité, et non la puissance, que perçoit l'oreille.
:::""",
        },
        {
            "id": "x2",
            "type": "saisie",
            "niveau": "Découverte",
            "theme": "La distance de la nacelle à la maison",
            "partie": "Intensité sonore",
            "enonce": r"Calculer la distance $r$ entre la nacelle et la maison, en mètres.",
            "nature": "nombre",
            "reponses": ["514"],
            "placeholder": "en m",
            "tolerance": 1,
            "acceptees": ["514", "514.2"],
            "refusees": ["620", "500", "485"],
            "explication": r"""1. **Triangle rectangle** : le mât est vertical et le sol horizontal ; la nacelle, le pied du mât et la maison forment un triangle rectangle au pied du mât (figure).
2. **Pythagore** : $r^2 = h^2 + d^2 = 120^2 + 500^2 = 14\,400 + 250\,000 = 264\,400\ \mathrm{m^2}$.
3. **Distance** : $r = \sqrt{264\,400} \approx 514\ \mathrm{m}$.

::: resultat
$r \approx 514\ \mathrm{m}$.
:::

::: attention Erreur fréquente
Additionner les longueurs ($620\ \mathrm{m}$) ou garder la distance au sol ($500\ \mathrm{m}$) : le son part de la nacelle, en hauteur ; la distance utile est l'hypoténuse.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "La démarche pour calculer le niveau",
            "partie": "Niveau d’intensité sonore",
            "enonce": r"Remettre dans l'ordre les étapes du calcul du niveau d'intensité sonore dû à l'éolienne devant la maison.",
            "etapes": [
                r"Calculer la distance $r$ entre la nacelle et la maison",
                r"Calculer la surface de la sphère de rayon $r$ : $S = 4\pi r^2$",
                r"En déduire l'intensité sonore $I = \dfrac{P}{S}$",
                r"Calculer le rapport $\dfrac{I}{I_0}$",
                r"Prendre le logarithme décimal et multiplier par $10$ : $L = 10\,\log\left(\dfrac{I}{I_0}\right)$",
            ],
            "explication": r"""1. **Géométrie** : la distance $r$ fixe la sphère sur laquelle la puissance est répartie.
2. **Surface** puis **intensité** : $S = 4\pi r^2$ et $I = \dfrac{P}{S}$, en $\mathrm{W\cdot m^{-2}}$.
3. **Niveau** : on compare $I$ au seuil d'audibilité, puis on passe à l'échelle logarithmique, $L = 10\,\log\left(\dfrac{I}{I_0}\right)$.

::: resultat
Distance, surface, intensité, rapport à $I_0$, logarithme.
:::

::: attention Erreur fréquente
Prendre le logarithme de la puissance $P$ au lieu de l'intensité : le niveau mesuré en un point dépend de l'intensité **en ce point**, donc de la distance.
:::""",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Le niveau dû à l'éolienne",
            "partie": "Niveau d’intensité sonore",
            "enonce": r"Calculer le niveau d'intensité sonore dû à l'éolienne seule devant la maison, en décibels.",
            "nature": "nombre",
            "reponses": ["41.8"],
            "placeholder": "en dB",
            "tolerance": 0.25,
            "acceptees": ["41,8", "41.78", "42"],
            "refusees": ["107", "68.9", "47.8"],
            "explication": r"""1. **Surface** : $S = 4\pi r^2 = 4\pi \times 264\,400 \approx 3{,}32 \times 10^{6}\ \mathrm{m^2}$.
2. **Intensité** : $I = \dfrac{0{,}050}{3{,}32 \times 10^{6}} \approx 1{,}50 \times 10^{-8}\ \mathrm{W\cdot m^{-2}}$.
3. **Niveau** : $L = 10\,\log\left(\dfrac{1{,}50 \times 10^{-8}}{1{,}0 \times 10^{-12}}\right) = 10\,\log(1{,}50 \times 10^{4}) \approx 41{,}8\ \mathrm{dB}$.

::: resultat
$L \approx 41{,}8\ \mathrm{dB}$, le niveau d'une pièce calme.
:::

::: attention Erreur fréquente
Calculer $10\,\log\left(\dfrac{P}{I_0}\right) = 107\ \mathrm{dB}$ : c'est le niveau de **puissance** de la source, pas le niveau perçu à $514\ \mathrm{m}$ ; il faut d'abord diviser la puissance par $4\pi r^2$.
:::""",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Le niveau mesuré la nuit",
            "partie": "Niveau d’intensité sonore",
            "enonce": r"La nuit, le bruit de fond est de $36{,}0\ \mathrm{dB}$. Quel niveau mesure-t-on devant la maison quand l'éolienne tourne ?",
            "choix": [
                r"$42{,}8\ \mathrm{dB}$",
                r"$77{,}8\ \mathrm{dB}$",
                r"$41{,}8\ \mathrm{dB}$",
                r"$38{,}9\ \mathrm{dB}$",
            ],
            "bonne": 0,
            "explication": r"""1. **Intensité du bruit de fond** : $I_{\text{f}} = 10^{-12} \times 10^{3{,}6} \approx 4{,}0 \times 10^{-9}\ \mathrm{W\cdot m^{-2}}$.
2. **Sources indépendantes** : on additionne les intensités, $I = 1{,}50 \times 10^{-8} + 0{,}40 \times 10^{-8} \approx 1{,}90 \times 10^{-8}\ \mathrm{W\cdot m^{-2}}$ (figure).
3. **Niveau** : $L = 10\,\log(1{,}90 \times 10^{4}) \approx 42{,}8\ \mathrm{dB}$.

::: resultat
$L \approx 42{,}8\ \mathrm{dB}$ : un peu plus que l'éolienne seule.
:::

::: attention Erreur fréquente
Additionner les niveaux ($77{,}8\ \mathrm{dB}$) ou en faire la moyenne ($38{,}9\ \mathrm{dB}$) : seules les intensités s'additionnent.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "L'émergence la nuit",
            "partie": "Mesurer un niveau sonore",
            "enonce": r"Calculer l'émergence la nuit, en décibels. L'installation respecte-t-elle la réglementation ?",
            "nature": "nombre",
            "reponses": ["6.8"],
            "placeholder": "en dB",
            "tolerance": 0.1,
            "acceptees": ["6,8", "6.79"],
            "refusees": ["5.8", "41.8", "3"],
            "explication": r"""1. **Définition (document)** : émergence $=$ niveau mesuré éolienne en marche $-$ bruit de fond.
2. **Calcul** : $42{,}8 - 36{,}0 \approx 6{,}8\ \mathrm{dB}$ (figure).
3. **Comparer** : $6{,}8\ \mathrm{dB} > 3\ \mathrm{dB}$ ; la limite nocturne est dépassée.

::: resultat
Émergence $\approx 6{,}8\ \mathrm{dB}$ : la réglementation n'est pas respectée la nuit.
:::

::: attention Erreur fréquente
Retrancher le bruit de fond au niveau de l'éolienne seule ($41{,}8 - 36{,}0 = 5{,}8\ \mathrm{dB}$) : l'émergence se calcule avec ce que mesure réellement le sonomètre, éolienne **et** bruit de fond ensemble.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Jusqu'où entend-on l'éolienne ?",
            "partie": "Atténuation",
            "enonce": r"À quelle distance de la nacelle le niveau dû à l'éolienne seule tomberait-il à $36\ \mathrm{dB}$, la valeur du bruit de fond ? Répondre en mètres.",
            "nature": "nombre",
            "reponses": ["1000"],
            "placeholder": "en m",
            "tolerance": 10,
            "acceptees": ["1000", "999.7", "1002"],
            "refusees": ["1944", "1954", "1028"],
            "explication": r"""1. **Atténuation nécessaire** : $A = 41{,}8 - 36 = 5{,}8\ \mathrm{dB}$.
2. **Atténuation géométrique** : $20\,\log\left(\dfrac{r'}{514}\right) = 5{,}8$, donc $\dfrac{r'}{514} = 10^{5{,}8/20} \approx 1{,}95$.
3. **Distance** : $r' \approx 514 \times 1{,}95 \approx 1\,000\ \mathrm{m}$ (figure, échelle logarithmique).
4. **Contrôle** : $5{,}8\ \mathrm{dB}$, c'est presque $6\ \mathrm{dB}$, donc presque un doublement de la distance.

::: resultat
$r' \approx 1\,000\ \mathrm{m}$ : à $1\ \mathrm{km}$, l'éolienne seule ne produit pas plus que le bruit de fond.
:::

::: attention Erreur fréquente
Utiliser $10^{5{,}8/10}$ (on trouverait près de $1\,950\ \mathrm{m}$) : l'atténuation géométrique s'écrit $20\,\log\dfrac{r_2}{r_1}$, il faut diviser par $20$.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Brider l'éolienne",
            "partie": "Niveau d’intensité sonore",
            "enonce": r"La nuit, l'exploitant « bride » l'éolienne : il réduit sa puissance sonore. Quelle puissance sonore maximale $P_{\max}$ permet de respecter l'émergence de $3\ \mathrm{dB}$ devant la maison ? Répondre en watts.",
            "nature": "nombre",
            "reponses": ["0.0132"],
            "placeholder": "en W",
            "tolerance": 0.0005,
            "acceptees": ["0,013", "0.0131", "0.0132"],
            "refusees": ["0.025", "0.05", "0.5"],
            "explication": r"""1. **Niveau maximal mesuré** : $36{,}0 + 3 = 39{,}0\ \mathrm{dB}$, soit $I_{\max} = 10^{-12} \times 10^{3{,}9} \approx 7{,}94 \times 10^{-9}\ \mathrm{W\cdot m^{-2}}$ au total.
2. **Part permise à l'éolienne** : on retire le bruit de fond, $7{,}94 \times 10^{-9} - 3{,}98 \times 10^{-9} \approx 3{,}96 \times 10^{-9}\ \mathrm{W\cdot m^{-2}}$ (figure).
3. **Proportionnalité** : à distance fixe, $I$ est proportionnelle à $P$ ; il faut diviser l'intensité par $\dfrac{1{,}50 \times 10^{-8}}{3{,}96 \times 10^{-9}} \approx 3{,}8$.
4. **Puissance** : $P_{\max} \approx \dfrac{0{,}050}{3{,}8} \approx 0{,}013\ \mathrm{W}$.

::: resultat
$P_{\max} \approx 0{,}013\ \mathrm{W}$, presque quatre fois moins qu'en fonctionnement normal.
:::

::: attention Erreur fréquente
Croire qu'il suffit de diviser la puissance par $2$ ($0{,}025\ \mathrm{W}$, soit $-3\ \mathrm{dB}$ sur l'éolienne) : l'émergence porte sur le niveau total ; l'éolienne doit descendre à peu près au niveau du bruit de fond.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
