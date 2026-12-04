# -*- coding: utf-8 -*-
"""Quiz du chapitre « Intensité sonore et atténuation » (physique-chimie Terminale, notion 452).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (courbes L(r) calculées, échelle logarithmique, barres d'intensité à l'échelle,
durées d'exposition calculées, éolienne à l'échelle). Vérifications : verif_quiz.py. Parties = sections du cours
(cours_453.txt).
Données différentes du cours (haut-parleur 1 W à 3 m, conversation, 70 + 75 dB, trente élèves, 90 dB à 2 m,
90 dB à 1 m derrière une cloison de 30 dB, machine à 10 m, 94 et 100 dB, 40 + 40 dB) et des exercices (tondeuse,
réfrigérateur, scooters, haut-parleur 0,5 W, marteau-piqueur, concert et bouchons, panneau 78 / 52 dB, scie et
ponceuse, route et mur anti-bruit, sirène, casque d'avion, enceintes de concert) : source à 3 et 6 m, échelle des
intensités, trois ventilateurs, alarme, bibliothèque, porte coupe-feu, groupe électrogène, studio, feu
d'artifice, 91 et 97 dB, ventilateur et bruit de fond, cloison testée, éolienne.
"""

_CHAPITRE = {
    "notion": 452,
    "titre": "Intensité sonore et atténuation",
    "parties": [
        "Intensité sonore",
        "Niveau d’intensité sonore",
        "Atténuation",
        "Protéger son audition",
        "Mesurer un niveau sonore",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : intensité et niveau
    {
        "id": "a1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Distance doublée",
        "partie": "Intensité sonore",
        "enonce": r"Une source sonore ponctuelle émet de la même façon dans toutes les directions. À $6{,}0\ \mathrm{m}$ de la source, l'intensité sonore est deux fois plus faible qu'à $3{,}0\ \mathrm{m}$.",
        "reponse": False,
        "explication": r"""1. **Répartition de la puissance** : sans absorption, toute la puissance $P$ traverse chaque sphère centrée sur la source, de surface $4\pi r^2$ ; donc $I = \dfrac{P}{4\pi r^2}$.
2. **Distance doublée** : la surface est multipliée par $2^2 = 4$ (figure : côté $\times 2$, surface $\times 4$).
3. **Conclusion** : $\dfrac{I(6{,}0\ \mathrm{m})}{I(3{,}0\ \mathrm{m})} = \left(\dfrac{3{,}0}{6{,}0}\right)^2 = \dfrac{1}{4}$.

::: resultat
Faux : l'intensité est divisée par $4$ quand la distance double.
:::

::: attention Erreur fréquente
Croire que l'intensité est inversement proportionnelle à $r$ : elle l'est à $r^2$, car la puissance se répartit sur une **surface**.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "associer",
        "niveau": "Découverte",
        "theme": "Des intensités aux décibels",
        "partie": "Niveau d’intensité sonore",
        "enonce": r"Associer chaque intensité sonore à son niveau d'intensité sonore ($I_0 = 1{,}0 \times 10^{-12}\ \mathrm{W\cdot m^{-2}}$).",
        "gauche": [
            r"$I = 1{,}0 \times 10^{-10}\ \mathrm{W\cdot m^{-2}}$",
            r"$I = 1{,}0 \times 10^{-7}\ \mathrm{W\cdot m^{-2}}$",
            r"$I = 1{,}0 \times 10^{-3}\ \mathrm{W\cdot m^{-2}}$",
            r"$I = 1{,}0 \times 10^{-1}\ \mathrm{W\cdot m^{-2}}$",
        ],
        "droite": [
            r"$20\ \mathrm{dB}$",
            r"$50\ \mathrm{dB}$",
            r"$90\ \mathrm{dB}$",
            r"$110\ \mathrm{dB}$",
        ],
        "explication": r"""1. **Définition** : $L = 10\,\log\left(\dfrac{I}{I_0}\right)$.
2. **Rapport** : pour $I = 1{,}0 \times 10^{-10}$, $\dfrac{I}{I_0} = 10^{2}$, donc $L = 10 \times 2 = 20\ \mathrm{dB}$.
3. **Même calcul** : $10^{-7}$ donne $10^{5}$, soit $50\ \mathrm{dB}$ ; $10^{-3}$ donne $10^{9}$, soit $90\ \mathrm{dB}$ ; $10^{-1}$ donne $10^{11}$, soit $110\ \mathrm{dB}$.
4. **Contrôle** : chaque facteur $10$ sur l'intensité ajoute $10\ \mathrm{dB}$ (figure).

::: resultat
$10^{-10} \to 20\ \mathrm{dB}$ ; $10^{-7} \to 50\ \mathrm{dB}$ ; $10^{-3} \to 90\ \mathrm{dB}$ ; $10^{-1} \to 110\ \mathrm{dB}$.
:::

::: attention Erreur fréquente
Calculer $10\,\log I$ sans diviser par $I_0$ : on trouve des niveaux négatifs ($-100\ \mathrm{dB}$ pour $10^{-10}$). Le niveau compare toujours $I$ au seuil d'audibilité $I_0$.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Trois ventilateurs",
        "partie": "Niveau d’intensité sonore",
        "enonce": r"Dans un bureau, un ventilateur seul produit un niveau de $58\ \mathrm{dB}$ au poste de travail. Quel niveau mesure-t-on au même poste quand trois ventilateurs identiques fonctionnent ?",
        "choix": [
            r"$63\ \mathrm{dB}$",
            r"$174\ \mathrm{dB}$",
            r"$68\ \mathrm{dB}$",
            r"$61\ \mathrm{dB}$",
        ],
        "bonne": 0,
        "explication": r"""1. **Sources indépendantes** : on additionne les **intensités**, pas les niveaux : $I = 3\,I_1$.
2. **Niveau** : $L = 10\,\log\left(\dfrac{3\,I_1}{I_0}\right) = 10\,\log\left(\dfrac{I_1}{I_0}\right) + 10\,\log 3$.
3. **Calcul** : $L = 58 + 10\,\log 3 \approx 58 + 4{,}8 \approx 63\ \mathrm{dB}$.

::: resultat
$L \approx 63\ \mathrm{dB}$ : tripler l'intensité n'ajoute qu'environ $5\ \mathrm{dB}$.
:::

::: attention Erreur fréquente
Additionner les niveaux ($3 \times 58 = 174\ \mathrm{dB}$, plus que le seuil de douleur) : les décibels ne s'additionnent pas, on repasse par les intensités.
:::""",
    },
    {
        "id": "a4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La puissance d'une alarme",
        "partie": "Intensité sonore",
        "enonce": r"Une alarme, assimilée à une source ponctuelle qui émet de la même façon dans toutes les directions, produit à $2{,}0\ \mathrm{m}$ une intensité sonore de $5{,}0 \times 10^{-3}\ \mathrm{W\cdot m^{-2}}$ (figure). Calculer la puissance sonore de l'alarme, en watts.",
        "figure": "a4_enonce",
        "nature": "nombre",
        "reponses": ["0.25"],
        "placeholder": "en W",
        "tolerance": 0.005,
        "acceptees": ["0,25", "0.251"],
        "refusees": ["0.02", "0.126", "0.0628"],
        "explication": r"""1. **Relation** : $I = \dfrac{P}{4\pi r^2}$, donc $P = I \times 4\pi r^2$.
2. **Surface de la sphère** : $4\pi r^2 = 4\pi \times 2{,}0^2 \approx 50{,}3\ \mathrm{m^2}$.
3. **Puissance** : $P = 5{,}0 \times 10^{-3} \times 50{,}3 \approx 0{,}25\ \mathrm{W}$ (figure).
4. **Interpréter** : un quart de watt de puissance **sonore** suffit pour un son très fort ($97\ \mathrm{dB}$ à $2\ \mathrm{m}$).

::: resultat
$P \approx 0{,}25\ \mathrm{W}$.
:::

::: attention Erreur fréquente
Oublier le facteur $4\pi$ ($P = I\,r^2 = 0{,}02\ \mathrm{W}$) ou utiliser $4\pi r$ ($0{,}126\ \mathrm{W}$) : la puissance traverse toute la **surface** de la sphère, $4\pi r^2$.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Les chuchotements de la bibliothèque",
        "partie": "Niveau d’intensité sonore",
        "enonce": r"Dans une bibliothèque, le bruit de fond est de $35\ \mathrm{dB}$. Chaque lecteur qui chuchote produit seul $30\ \mathrm{dB}$ au bureau du bibliothécaire. À partir de combien de lecteurs chuchotant en même temps le niveau atteint-il $45\ \mathrm{dB}$ à ce bureau ?",
        "nature": "nombre",
        "reponses": ["29"],
        "placeholder": "nombre de lecteurs",
        "tolerance": 0,
        "acceptees": ["29"],
        "refusees": ["28", "32", "10"],
        "explication": r"""1. **Intensités en jeu** ($I = I_0 \times 10^{L/10}$) : bruit de fond $10^{3{,}5}\,I_0 \approx 3{,}16 \times 10^{-9}\ \mathrm{W\cdot m^{-2}}$ ; un lecteur $10^{3}\,I_0 = 1{,}0 \times 10^{-9}\ \mathrm{W\cdot m^{-2}}$ ; objectif $10^{4{,}5}\,I_0 \approx 3{,}16 \times 10^{-8}\ \mathrm{W\cdot m^{-2}}$.
2. **Condition** : on additionne les intensités, $3{,}16 \times 10^{-9} + n \times 1{,}0 \times 10^{-9} \geq 3{,}16 \times 10^{-8}$.
3. **Résolution** : $n \geq \dfrac{3{,}162 \times 10^{-8} - 3{,}16 \times 10^{-9}}{1{,}0 \times 10^{-9}} \approx 28{,}5$.
4. **Nombre entier** : il faut au moins $29$ lecteurs ; avec $28$, on n'obtient que $44{,}9\ \mathrm{dB}$ (figure).

::: resultat
$29$ lecteurs.
:::

::: attention Erreur fréquente
Oublier le bruit de fond ($32$ lecteurs) ou arrondir $28{,}5$ à $28$ : le bruit de fond ajoute son intensité à celle des lecteurs, et le nombre cherché est le premier entier qui **atteint** $45\ \mathrm{dB}$.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : atténuation
    {
        "id": "b1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Six décibels par mètre ?",
        "partie": "Atténuation",
        "enonce": r"En s'éloignant d'une source ponctuelle, en plein air, le niveau d'intensité sonore diminue de $6\ \mathrm{dB}$ à chaque mètre parcouru.",
        "reponse": False,
        "explication": r"""1. **Atténuation géométrique** : entre $r_1$ et $r_2$, $A = 20\,\log\left(\dfrac{r_2}{r_1}\right)$ ; elle dépend du **rapport** des distances, pas de leur différence.
2. **Doublement** : $A = 20\,\log 2 \approx 6\ \mathrm{dB}$ quand la distance double, par exemple de $2{,}5$ à $5\ \mathrm{m}$ ou de $10$ à $20\ \mathrm{m}$ (figure).
3. **Un mètre de plus** : de $10$ à $11\ \mathrm{m}$, $A = 20\,\log 1{,}1 \approx 0{,}8\ \mathrm{dB}$ seulement.

::: resultat
Faux : le niveau baisse de $6\ \mathrm{dB}$ à chaque **doublement** de la distance.
:::

::: attention Erreur fréquente
Raisonner comme si l'atténuation était proportionnelle à la distance : loin de la source, faire quelques mètres de plus ne change presque rien.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La porte coupe-feu",
        "partie": "Atténuation",
        "enonce": r"Une porte coupe-feu atténue de $30\ \mathrm{dB}$ le bruit d'un atelier. Par combien divise-t-elle l'intensité sonore ?",
        "choix": [
            r"Par $1\,000$",
            r"Par $30$",
            r"Par $3$",
            r"Par $300$",
        ],
        "bonne": 0,
        "explication": r"""1. **Atténuation et intensités** : $A = L_1 - L_2 = 10\,\log\left(\dfrac{I_1}{I_2}\right)$.
2. **Inverser** : $\dfrac{I_1}{I_2} = 10^{A/10} = 10^{30/10} = 10^{3}$.
3. **Contrôle** : chaque tranche de $10\ \mathrm{dB}$ divise l'intensité par $10$ ; trois tranches la divisent par $10 \times 10 \times 10$.

::: resultat
L'intensité est divisée par $1\,000$.
:::

::: attention Erreur fréquente
Diviser par $30$ ou par $300$ : l'échelle des décibels est logarithmique ; $30\ \mathrm{dB}$ correspondent à un facteur $10^{3}$.
:::""",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "S'éloigner du groupe électrogène",
        "partie": "Atténuation",
        "enonce": r"À $4{,}0\ \mathrm{m}$ d'un groupe électrogène, assimilé à une source ponctuelle, un sonomètre indique $84\ \mathrm{dB}$ (figure). On néglige l'absorption par l'air et les réflexions. Calculer le niveau à $12\ \mathrm{m}$, en décibels.",
        "figure": "b3_enonce",
        "nature": "nombre",
        "reponses": ["74.5"],
        "placeholder": "en dB",
        "tolerance": 0.1,
        "acceptees": ["74,5", "74.46"],
        "refusees": ["79.2", "28", "78"],
        "explication": r"""1. **Rapport des distances** : $\dfrac{r_2}{r_1} = \dfrac{12}{4{,}0} = 3$.
2. **Atténuation géométrique** : $A = 20\,\log 3 \approx 9{,}5\ \mathrm{dB}$.
3. **Niveau** : $L_2 = L_1 - A = 84 - 9{,}5 \approx 74{,}5\ \mathrm{dB}$ (figure).

::: resultat
$L \approx 74{,}5\ \mathrm{dB}$ à $12\ \mathrm{m}$.
:::

::: attention Erreur fréquente
Écrire $10\,\log 3$ ($79{,}2\ \mathrm{dB}$) : l'intensité varie comme $\dfrac{1}{r^2}$, d'où le facteur $20$ dans l'atténuation géométrique.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Derrière la vitre du studio",
        "partie": "Atténuation",
        "enonce": r"Dans un studio d'enregistrement, le niveau vaut $98\ \mathrm{dB}$ à $1{,}0\ \mathrm{m}$ de la batterie, assimilée à une source ponctuelle. L'ingénieur du son se trouve à $4{,}0\ \mathrm{m}$, derrière une vitre qui atténue le son de $35\ \mathrm{dB}$ (figure). Calculer le niveau qui lui parvient, en décibels.",
        "figure": "b4_enonce",
        "nature": "nombre",
        "reponses": ["51"],
        "placeholder": "en dB",
        "tolerance": 0.2,
        "acceptees": ["51,0", "50.96", "51"],
        "refusees": ["63", "57", "74"],
        "explication": r"""1. **Atténuation géométrique** : la distance est multipliée par $4$, $A_1 = 20\,\log 4 \approx 12{,}0\ \mathrm{dB}$.
2. **Atténuation par absorption** : la vitre apporte $A_2 = 35\ \mathrm{dB}$.
3. **Atténuation totale** : les atténuations successives s'additionnent, $A = 12{,}0 + 35 = 47\ \mathrm{dB}$.
4. **Niveau** : $L = 98 - 47 \approx 51\ \mathrm{dB}$ (figure : décroissance douce avec la distance, chute brutale à la vitre).

::: resultat
$L \approx 51\ \mathrm{dB}$, le niveau d'une conversation calme.
:::

::: attention Erreur fréquente
Oublier l'une des deux atténuations ($63\ \mathrm{dB}$ sans la distance) ou utiliser $10\,\log 4$ ($57\ \mathrm{dB}$) : en s'éloignant d'une source ponctuelle, l'atténuation vaut $20\,\log\dfrac{r_2}{r_1}$.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Le feu d'artifice",
        "partie": "Atténuation",
        "enonce": r"Lors d'un feu d'artifice, le bouquet final produit en moyenne $125\ \mathrm{dB}$ à $15\ \mathrm{m}$ du pas de tir, assimilé à une source ponctuelle. À quelle distance minimale du pas de tir le public doit-il se tenir pour ne pas dépasser $100\ \mathrm{dB}$ ? (On néglige l'absorption par l'air.)",
        "nature": "nombre",
        "reponses": ["267"],
        "placeholder": "en m",
        "tolerance": 3,
        "acceptees": ["267", "266.7", "269"],
        "refusees": ["4743", "62.5", "375"],
        "explication": r"""1. **Atténuation nécessaire** : $A = 125 - 100 = 25\ \mathrm{dB}$.
2. **Équation** : $20\,\log\left(\dfrac{r}{15}\right) = 25$, donc $\log\left(\dfrac{r}{15}\right) = 1{,}25$.
3. **Inverser le logarithme** : $\dfrac{r}{15} = 10^{1{,}25} \approx 17{,}8$, d'où $r \approx 15 \times 17{,}8 \approx 267\ \mathrm{m}$.
4. **Contrôle** : quatre doublements ($15 \to 240\ \mathrm{m}$) font perdre $24\ \mathrm{dB}$ ; il faut un peu plus de $240\ \mathrm{m}$. En échelle logarithmique, $L(r)$ est une droite (figure).

::: resultat
$r \approx 267\ \mathrm{m}$, soit plus d'un quart de kilomètre.
:::

::: attention Erreur fréquente
Écrire $10^{25/10}$ au lieu de $10^{25/20}$ : on trouve $4\,743\ \mathrm{m}$, beaucoup trop. Dans l'atténuation géométrique, le facteur est $20$, donc on divise par $20$.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : protéger son audition, mesurer
    {
        "id": "c1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Même dose pour l'oreille",
        "partie": "Protéger son audition",
        "enonce": r"Avec la règle « $8\ \mathrm{h}$ par jour au plus à $85\ \mathrm{dB}$, durée divisée par $2$ tous les $3\ \mathrm{dB}$ », une exposition de $2\ \mathrm{h}$ à $91\ \mathrm{dB}$ correspond à la même dose qu'une exposition de $8\ \mathrm{h}$ à $85\ \mathrm{dB}$.",
        "reponse": True,
        "explication": r"""1. **Écart** : $91 - 85 = 6\ \mathrm{dB}$, soit $n = \dfrac{6}{3} = 2$ divisions par deux.
2. **Durée maximale à $91\ \mathrm{dB}$** : $\dfrac{8\ \mathrm{h}}{2^{2}} = 2\ \mathrm{h}$ (figure).
3. **Interprétation énergétique** : $+6\ \mathrm{dB}$ multiplie l'intensité par $4$ ; en divisant la durée par $4$, l'énergie reçue par l'oreille reste la même.

::: resultat
Vrai : $2\ \mathrm{h}$ à $91\ \mathrm{dB}$ et $8\ \mathrm{h}$ à $85\ \mathrm{dB}$ représentent la même dose sonore.
:::

::: attention Erreur fréquente
Penser que $6\ \mathrm{dB}$ de plus « ne changent presque rien » : c'est une intensité quatre fois plus grande, donc une durée permise quatre fois plus courte.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "multi",
        "niveau": "Découverte",
        "theme": "Bien se protéger en concert",
        "partie": "Protéger son audition",
        "enonce": r"Lors d'un concert, quelles attitudes protègent efficacement l'audition ?",
        "choix": [
            r"Porter des bouchons d'oreille",
            r"Se placer loin des enceintes",
            r"Monter le volume de ses écouteurs pour couvrir le bruit de la salle",
            r"Faire des pauses dans un endroit calme",
            r"Attendre que les sifflements disparaissent, car l'oreille se répare toujours",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Bouchons** : ils atténuent le son par absorption, souvent de $15$ à $25\ \mathrm{dB}$.
2. **S'éloigner** : l'atténuation géométrique fait perdre $6\ \mathrm{dB}$ à chaque doublement de la distance.
3. **Pauses** : elles réduisent la durée d'exposition, donc la dose reçue.
4. **Fausses** : monter le volume **ajoute** de l'énergie sonore ; les sifflements (acouphènes) signalent une fatigue ou une lésion, et les lésions de l'oreille interne sont **irréversibles**.

::: resultat
Bouchons, distance aux enceintes et pauses au calme.
:::

::: attention Erreur fréquente
Croire que l'oreille récupère toujours : les cellules ciliées de l'oreille interne détruites ne se régénèrent pas ; une perte d'audition est définitive.
:::""",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Durée d'exposition dans un atelier",
        "partie": "Protéger son audition",
        "enonce": r"Le niveau sonore d'un atelier de chaudronnerie est de $97\ \mathrm{dB}$. Avec la règle « $8\ \mathrm{h}$ à $85\ \mathrm{dB}$, durée divisée par $2$ tous les $3\ \mathrm{dB}$ », calculer la durée maximale d'exposition quotidienne sans protection, en minutes.",
        "nature": "nombre",
        "reponses": ["30"],
        "placeholder": "en min",
        "tolerance": 0,
        "acceptees": ["30"],
        "refusees": ["0.5", "60", "40", "120"],
        "explication": r"""1. **Écart au niveau de référence** : $\Delta L = 97 - 85 = 12\ \mathrm{dB}$.
2. **Nombre de divisions par deux** : $n = \dfrac{12}{3} = 4$.
3. **Durée** : $\Delta t = \dfrac{8\ \mathrm{h}}{2^{4}} = \dfrac{8}{16}\ \mathrm{h} = 0{,}5\ \mathrm{h} = 30\ \mathrm{min}$ (figure).

::: resultat
$30\ \mathrm{min}$ par jour : au-delà, le port d'un casque antibruit est indispensable.
:::

::: attention Erreur fréquente
Diviser par $2 \times 4 = 8$ au lieu de $2^{4} = 16$ ($60\ \mathrm{min}$), ou diviser $8\ \mathrm{h}$ par $12$ ($40\ \mathrm{min}$) : la durée est divisée par deux **à chaque** tranche de $3\ \mathrm{dB}$.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Un ventilateur à peine audible",
        "partie": "Mesurer un niveau sonore",
        "enonce": r"Dans une pièce, un sonomètre indique $52\ \mathrm{dB}$ quand un ventilateur fonctionne, et $49\ \mathrm{dB}$ quand on l'arrête (bruit de fond). Quel niveau le ventilateur produirait-il seul à cet endroit ?",
        "choix": [
            r"Environ $49\ \mathrm{dB}$",
            r"$3\ \mathrm{dB}$",
            r"$52\ \mathrm{dB}$",
            r"$50{,}5\ \mathrm{dB}$",
        ],
        "bonne": 0,
        "explication": r"""1. **Intensités mesurées** : $I_{\text{total}} = 10^{-12} \times 10^{5{,}2} \approx 1{,}58 \times 10^{-7}\ \mathrm{W\cdot m^{-2}}$ ; $I_{\text{fond}} = 10^{-12} \times 10^{4{,}9} \approx 7{,}9 \times 10^{-8}\ \mathrm{W\cdot m^{-2}}$.
2. **Soustraire les intensités** : $I_{\text{ventilateur}} = I_{\text{total}} - I_{\text{fond}} \approx 7{,}9 \times 10^{-8}\ \mathrm{W\cdot m^{-2}}$.
3. **Niveau** : $L = 10\,\log(7{,}9 \times 10^{4}) \approx 49\ \mathrm{dB}$ (figure) : le ventilateur produit autant que le bruit de fond, d'où les $+3\ \mathrm{dB}$.

::: resultat
Environ $49\ \mathrm{dB}$.
:::

::: attention Erreur fréquente
Soustraire les niveaux ($52 - 49 = 3\ \mathrm{dB}$) : comme pour une somme, on repasse par les intensités avant de soustraire.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Tester une cloison malgré le bruit de fond",
        "partie": "Mesurer un niveau sonore",
        "enonce": r"Pour tester une cloison, on garde fixes un haut-parleur et un sonomètre (figure). Sans la cloison, le sonomètre indique $92{,}0\ \mathrm{dB}$ ; avec la cloison, $66{,}5\ \mathrm{dB}$. Haut-parleur éteint, le bruit de fond de la salle vaut $60{,}0\ \mathrm{dB}$. Calculer l'atténuation réelle due à la cloison, en décibels, en tenant compte du bruit de fond.",
        "figure": "c5_enonce",
        "nature": "nombre",
        "reponses": ["26.6"],
        "placeholder": "en dB",
        "tolerance": 0.1,
        "acceptees": ["26,6", "26.6"],
        "refusees": ["25.5", "32", "6.5"],
        "explication": r"""1. **Le bruit de fond fausse-t-il la mesure ?** Avec la cloison, $66{,}5\ \mathrm{dB}$ ne dépassent le bruit de fond que de $6{,}5\ \mathrm{dB}$, moins que les $10\ \mathrm{dB}$ conseillés : il faut le retirer. Sans la cloison ($92\ \mathrm{dB}$), il est négligeable.
2. **Intensité due au haut-parleur derrière la cloison** : $I = 10^{-12} \times (10^{6{,}65} - 10^{6{,}00}) \approx 4{,}47 \times 10^{-6} - 1{,}00 \times 10^{-6} \approx 3{,}47 \times 10^{-6}\ \mathrm{W\cdot m^{-2}}$ (figure).
3. **Niveau correspondant** : $L_2 = 10\,\log(3{,}47 \times 10^{6}) \approx 65{,}4\ \mathrm{dB}$.
4. **Atténuation** : $A = L_1 - L_2 = 92{,}0 - 65{,}4 \approx 26{,}6\ \mathrm{dB}$.

::: resultat
$A \approx 26{,}6\ \mathrm{dB}$ (et non $25{,}5\ \mathrm{dB}$ comme la lecture brute le laisserait croire).
:::

::: attention Erreur fréquente
Faire directement $92{,}0 - 66{,}5 = 25{,}5\ \mathrm{dB}$ : le sonomètre mesure **tous** les sons ; quand le signal dépasse à peine le bruit de fond, il faut retirer l'intensité du bruit de fond avant de calculer l'atténuation.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

import importlib.util as _ilu  # noqa: E402
from pathlib import Path as _Path  # noqa: E402

_spec = _ilu.spec_from_file_location("exercice452", _Path(__file__).with_name("exercice.py"))
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Intensité et niveau sonore",
        "intro": "Intensité d'une source ponctuelle, décibels, sources qui s'ajoutent et bruit de fond.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Atténuation",
        "intro": "Atténuation géométrique et par absorption, atténuations successives, échelle logarithmique.",
        "duree": 8,
        "parties": _P[2:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Protéger son audition et mesurer",
        "intro": "Durées d'exposition, protections, sonomètre et bruit de fond.",
        "duree": 8,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
