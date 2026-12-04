# -*- coding: utf-8 -*-
"""Quiz du chapitre « Photons et effet photoélectrique » (physique-chimie Terminale, notion 456).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (spectres à l'échelle et en couleurs, courbe E(λ), droite E_c,max(ν) du rubidium,
barres d'énergie à l'échelle, cellule photoélectrique avec sens des électrons, bilan de puissance d'un panneau).
Vérifications : verif_quiz.py. Parties = sections du cours (cours_457.txt).
Données différentes du cours (laser 650 nm 1,0 mW, Soleil 550 nm, zinc, césium, potassium, cuivre, 1,0 µA, panneau
1,6 m² et 320 W, gap 1,1 eV) et des exercices (700/400/250 nm, laser 532 nm, mercure 254 nm, potassium, panneau
1,65 m², DEL, hydrogène) : photons de 410 et 680 nm, laser 405 nm, laser vert 520 nm de 3,0 mW, source de 2,0 mW et
5,92e15 photons/s, magnésium 3,7 eV et lumière de 690 nm, lithium 2,9 eV, rubidium 2,2 eV, aluminium 4,1 eV et
200 nm, cellule à 530 nm, 3,0e13 photons/s et 40 %, panneau 1,2 m² sous 800 W/m² (30 V, 5,6 A), GaAs 1,42 eV,
détecteur de flamme à cathode de nickel (5,0 eV, 220 nm, 2,0 nW, 10 %, Soleil au sol > 290 nm, baryum 2,5 eV).
"""

_CHAPITRE = {
    "notion": 456,
    "titre": "Photons et effet photoélectrique",
    "parties": [
        "Le photon",
        "L’effet photoélectrique",
        "La cellule photoélectrique",
        "Interaction photon-matière : des applications",
    ],
}
_P = _CHAPITRE["parties"]

_DONNEES = r"Données : $h = 6{,}63 \times 10^{-34}\ \mathrm{J\cdot s}$ ; $c = 3{,}00 \times 10^{8}\ \mathrm{m\cdot s^{-1}}$ ; $1\ \mathrm{eV} = 1{,}60 \times 10^{-19}\ \mathrm{J}$."

_LISTE = [
    # ================================================================ quiz 1 : le photon
    {
        "id": "a1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Énergie et longueur d'onde",
        "partie": "Le photon",
        "enonce": r"Un photon de lumière rouge ($\lambda = 680\ \mathrm{nm}$) transporte plus d'énergie qu'un photon de lumière violette ($\lambda = 410\ \mathrm{nm}$), puisque sa longueur d'onde est plus grande.",
        "reponse": False,
        "explication": r"""1. **Relation** : $E = \dfrac{h\,c}{\lambda}$ ; l'énergie d'un photon est **inversement** proportionnelle à sa longueur d'onde.
2. **Photon violet** : $E = \dfrac{1{,}99 \times 10^{-25}}{410 \times 10^{-9}} \approx 4{,}85 \times 10^{-19}\ \mathrm{J}$, soit $\dfrac{4{,}85 \times 10^{-19}}{1{,}60 \times 10^{-19}} \approx 3{,}03\ \mathrm{eV}$.
3. **Photon rouge** : $E = \dfrac{1{,}99 \times 10^{-25}}{680 \times 10^{-9}} \approx 2{,}93 \times 10^{-19}\ \mathrm{J}$, soit $1{,}83\ \mathrm{eV}$.
4. **Comparaison** : le photon violet transporte environ $1{,}66$ fois plus d'énergie que le rouge ; la courbe $E = \dfrac{h\,c}{\lambda}$ décroît (figure).

::: resultat
Faux : $E_{\text{rouge}} \approx 1{,}83\ \mathrm{eV} < E_{\text{violet}} \approx 3{,}03\ \mathrm{eV}$.
:::

::: attention Erreur fréquente
Croire qu'une « grande » longueur d'onde transporte plus d'énergie. C'est la **fréquence** qui est proportionnelle à l'énergie ($E = h\,\nu$) ; la longueur d'onde varie en sens inverse.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Énergie d'un photon en électronvolts",
        "partie": "Le photon",
        "enonce": r"Un pointeur laser violet émet une radiation de longueur d'onde $\lambda = 405\ \mathrm{nm}$. Calculer l'énergie d'un de ses photons, en électronvolts, arrondie au centième. " + _DONNEES,
        "nature": "nombre",
        "reponses": ["3.07"],
        "placeholder": "en eV",
        "tolerance": 0.02,
        "acceptees": ["3,07", "3.07", "3,069"],
        "refusees": ["4.91", "0.326", "7.86"],
        "explication": r"""1. **Convertir** la longueur d'onde : $\lambda = 405\ \mathrm{nm} = 4{,}05 \times 10^{-7}\ \mathrm{m}$.
2. **Énergie en joules** : $E = \dfrac{h\,c}{\lambda} = \dfrac{6{,}63 \times 10^{-34} \times 3{,}00 \times 10^{8}}{4{,}05 \times 10^{-7}} \approx 4{,}91 \times 10^{-19}\ \mathrm{J}$.
3. **En électronvolts** : on **divise** par $1{,}60 \times 10^{-19}$ : $E = \dfrac{4{,}91 \times 10^{-19}}{1{,}60 \times 10^{-19}} \approx 3{,}07\ \mathrm{eV}$.
4. **Contrôle** : un photon visible transporte de $1{,}6$ à $3{,}1\ \mathrm{eV}$ ; $405\ \mathrm{nm}$ est tout au bord violet du spectre, d'où une valeur proche de $3{,}1\ \mathrm{eV}$ (figure).

::: resultat
$E \approx 3{,}07\ \mathrm{eV}$ (soit $4{,}91 \times 10^{-19}\ \mathrm{J}$).
:::

::: attention Erreur fréquente
S'arrêter à $4{,}91$ (la valeur en $10^{-19}\ \mathrm{J}$, pas en eV), ou **multiplier** par $1{,}60 \times 10^{-19}$ au lieu de diviser pour passer des joules aux électronvolts.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Flux de photons d'un laser",
        "partie": "Le photon",
        "enonce": r"Un pointeur laser vert de puissance $P = 3{,}0\ \mathrm{mW}$ émet une radiation de longueur d'onde $\lambda = 520\ \mathrm{nm}$. Combien de photons émet-il chaque seconde ? On prendra $h\,c = 1{,}99 \times 10^{-25}\ \mathrm{J\cdot m}$.",
        "choix": [
            r"$7{,}8 \times 10^{15}$",
            r"$7{,}8 \times 10^{24}$",
            r"$7{,}8 \times 10^{18}$",
            r"$1{,}3 \times 10^{-16}$",
        ],
        "bonne": 0,
        "explication": r"""1. **Énergie d'un photon** : $E = \dfrac{h\,c}{\lambda} = \dfrac{1{,}99 \times 10^{-25}}{520 \times 10^{-9}} \approx 3{,}83 \times 10^{-19}\ \mathrm{J}$.
2. **Puissance en watts** : $P = 3{,}0\ \mathrm{mW} = 3{,}0 \times 10^{-3}\ \mathrm{W}$, soit $3{,}0 \times 10^{-3}$ joules émis chaque seconde.
3. **Nombre de photons par seconde** : $N = \dfrac{P}{E} = \dfrac{3{,}0 \times 10^{-3}}{3{,}83 \times 10^{-19}} \approx 7{,}8 \times 10^{15}$.
4. **Les autres valeurs** : $10^{24}$ vient de $\lambda$ laissée en nanomètres, $10^{18}$ d'une puissance prise égale à $3{,}0\ \mathrm{W}$, $1{,}3 \times 10^{-16}$ du rapport inversé $\dfrac{E}{P}$.

::: resultat
$N \approx 7{,}8 \times 10^{15}$ photons par seconde.
:::

::: attention Erreur fréquente
Oublier une conversion : les milliwatts en watts ($\times 10^{-3}$) ou les nanomètres en mètres ($\times 10^{-9}$). Contrôle utile : un petit laser envoie de l'ordre de $10^{15}$ à $10^{16}$ photons par seconde.
:::""",
    },
    {
        "id": "a4",
        "type": "multi",
        "niveau": "Entraînement",
        "theme": "Propriétés du photon",
        "partie": "Le photon",
        "enonce": r"Parmi les affirmations suivantes sur le photon et la lumière, lesquelles sont exactes ?",
        "choix": [
            r"Dans le vide, tous les photons se déplacent à la même vitesse $c$, quelle que soit leur couleur.",
            r"Un photon a une masse d'autant plus grande que son énergie est grande.",
            r"Si la fréquence d'une radiation double, l'énergie de chacun de ses photons double.",
            r"Un photon infrarouge de $1\,200\ \mathrm{nm}$ transporte plus d'énergie qu'un photon ultraviolet de $300\ \mathrm{nm}$.",
            r"La lumière se comporte comme une onde lors de sa propagation et comme un flux de photons lors des échanges d'énergie avec la matière.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Vitesse** : exact ; dans le vide, tout photon se déplace à $c = 3{,}00 \times 10^{8}\ \mathrm{m\cdot s^{-1}}$, quelle que soit sa fréquence.
2. **Masse** : faux ; le photon a une masse **nulle**, quelle que soit son énergie.
3. **Fréquence** : exact ; $E = h\,\nu$ est proportionnelle à $\nu$ : si $\nu$ double, $E$ double.
4. **Infrarouge contre ultraviolet** : faux ; $E$ varie comme $\dfrac{1}{\lambda}$ : le photon de $300\ \mathrm{nm}$ transporte $4$ fois plus d'énergie que celui de $1\,200\ \mathrm{nm}$ ($4{,}14\ \mathrm{eV}$ contre $1{,}04\ \mathrm{eV}$).
5. **Dualité onde-particule** : exact ; diffraction et interférences relèvent du modèle ondulatoire, l'effet photoélectrique du modèle du photon (figure).

::: resultat
Affirmations exactes : vitesse $c$ pour tous les photons ; énergie proportionnelle à la fréquence ; comportement d'onde à la propagation et de particule lors des échanges d'énergie.
:::

::: attention Erreur fréquente
Attribuer une masse au photon parce qu'il transporte de l'énergie, ou croire que les deux descriptions s'opposent : elles sont **complémentaires** et reliées par $E = h\,\nu$.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Retrouver une longueur d'onde",
        "partie": "Le photon",
        "enonce": r"Une lampe spectrale munie d'un filtre émet une puissance lumineuse $P = 2{,}0\ \mathrm{mW}$ sous forme de $N = 5{,}92 \times 10^{15}$ photons par seconde, tous identiques. Déterminer la longueur d'onde de cette radiation, en nanomètres. On prendra $h\,c = 1{,}99 \times 10^{-25}\ \mathrm{J\cdot m}$.",
        "nature": "nombre",
        "reponses": ["589"],
        "placeholder": "en nm",
        "tolerance": 2,
        "acceptees": ["589", "588,7", "588.7", "590"],
        "refusees": ["5.89", "58.9", "5890", "3.38"],
        "explication": r"""1. **Énergie d'un photon** : $N = \dfrac{P}{E}$ donne $E = \dfrac{P}{N} = \dfrac{2{,}0 \times 10^{-3}}{5{,}92 \times 10^{15}} \approx 3{,}38 \times 10^{-19}\ \mathrm{J}$.
2. **Longueur d'onde** : $E = \dfrac{h\,c}{\lambda}$ donne $\lambda = \dfrac{h\,c}{E} = \dfrac{1{,}99 \times 10^{-25}}{3{,}38 \times 10^{-19}} \approx 5{,}89 \times 10^{-7}\ \mathrm{m}$.
3. **En nanomètres** : $5{,}89 \times 10^{-7}\ \mathrm{m} = 589\ \mathrm{nm}$, une radiation jaune orangé (figure).
4. **Contrôle** : $E \approx 2{,}11\ \mathrm{eV}$, bien entre $1{,}6$ et $3{,}1\ \mathrm{eV}$ : la radiation est visible.

::: resultat
$\lambda \approx 589\ \mathrm{nm}$.
:::

::: attention Erreur fréquente
Écrire $E = \dfrac{N}{P}$ ou $E = P \times N$ : l'énergie d'**un** photon est la puissance (joules par seconde) divisée par le nombre de photons par seconde. Penser aussi à convertir les mètres en nanomètres.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : l'effet photoélectrique
    {
        "id": "b1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le seuil photoélectrique",
        "partie": "L’effet photoélectrique",
        "enonce": r"Une plaque de magnésium, de travail d'extraction $W_{\mathrm{ext}} = 3{,}7\ \mathrm{eV}$, est éclairée par une lampe rouge très puissante ($\lambda = 690\ \mathrm{nm}$) (figure). En augmentant suffisamment l'intensité lumineuse, on finit par arracher des électrons à la plaque. On prendra $h\,c = 1{,}99 \times 10^{-25}\ \mathrm{J\cdot m}$ et $1\ \mathrm{eV} = 1{,}60 \times 10^{-19}\ \mathrm{J}$.",
        "figure": "b1_enonce",
        "reponse": False,
        "explication": r"""1. **Énergie d'un photon rouge** : $E = \dfrac{h\,c}{\lambda} = \dfrac{1{,}99 \times 10^{-25}}{690 \times 10^{-9}} \approx 2{,}88 \times 10^{-19}\ \mathrm{J}$, soit $1{,}80\ \mathrm{eV}$.
2. **Comparaison** : $1{,}80\ \mathrm{eV} < 3{,}7\ \mathrm{eV}$ ; un photon n'apporte pas assez d'énergie pour extraire un électron (figure).
3. **Rôle de l'intensité** : un électron n'absorbe qu'**un seul** photon ; une lumière plus intense apporte plus de photons, mais chacun garde $1{,}80\ \mathrm{eV}$.
4. **Conclusion** : aucun électron n'est émis, quelle que soit l'intensité ; il faudrait $\lambda \le \dfrac{h\,c}{W_{\mathrm{ext}}} \approx 336\ \mathrm{nm}$ (ultraviolet).

::: resultat
Faux : $h\,\nu \approx 1{,}80\ \mathrm{eV} < W_{\mathrm{ext}} = 3{,}7\ \mathrm{eV}$, aucun électron n'est émis, même sous une lumière très intense.
:::

::: attention Erreur fréquente
Raisonner comme si l'énergie lumineuse s'accumulait dans l'électron. Le seuil porte sur la **fréquence** de la lumière, pas sur son intensité : c'est l'observation que le modèle ondulatoire n'explique pas.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "associer",
        "niveau": "Découverte",
        "theme": "Observations et modèle du photon",
        "partie": "L’effet photoélectrique",
        "enonce": r"Associer chaque observation expérimentale de l'effet photoélectrique à son interprétation par le modèle du photon.",
        "gauche": [
            r"Aucun électron n'est émis en dessous d'une fréquence seuil, même sous une lumière très intense",
            r"L'émission commence dès l'éclairement, sans délai, même sous une lumière très faible",
            r"Le nombre d'électrons émis par seconde augmente avec l'intensité lumineuse",
            r"L'énergie cinétique maximale des électrons augmente avec la fréquence de la lumière",
        ],
        "droite": [
            r"Chaque électron absorbe un seul photon, dont l'énergie $h\,\nu$ doit atteindre $W_{\mathrm{ext}}$",
            r"L'énergie est livrée d'un coup, par paquets : pas besoin d'attendre qu'elle s'accumule",
            r"Une lumière plus intense apporte plus de photons par seconde",
            r"$E_{\mathrm{c,max}} = h\,\nu - W_{\mathrm{ext}}$ : l'excédent d'énergie du photon devient énergie cinétique",
        ],
        "explication": r"""1. **Seuil** : un électron n'absorbe qu'un photon ; si $h\,\nu < W_{\mathrm{ext}}$, il ne peut pas sortir, quel que soit le nombre de photons.
2. **Instantanéité** : chaque photon apporte toute son énergie d'un coup ; il n'y a pas de temps d'accumulation, même si les photons sont rares.
3. **Nombre d'électrons** : intensité plus grande = plus de photons par seconde = plus d'électrons arrachés.
4. **Énergie cinétique** : le bilan $h\,\nu = W_{\mathrm{ext}} + E_{\mathrm{c,max}}$ montre que $E_{\mathrm{c,max}}$ croît avec $\nu$.

::: resultat
Seuil → un seul photon par électron, $h\,\nu \ge W_{\mathrm{ext}}$ ; sans délai → énergie par paquets ; nombre d'électrons → nombre de photons ; $E_{\mathrm{c,max}}$ → $h\,\nu - W_{\mathrm{ext}}$.
:::

::: attention Erreur fréquente
Relier l'intensité lumineuse à l'énergie des électrons. L'intensité fixe le **nombre** de photons, donc d'électrons ; la fréquence fixe l'**énergie** de chaque photon, donc celle des électrons.
:::""",
    },
    {
        "id": "b3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Tester le seuil en Python",
        "partie": "L’effet photoélectrique",
        "enonce": r"""Le programme calcule l'énergie cinétique maximale (en eV) des électrons arrachés à une cathode de lithium par trois radiations ultraviolettes ou visibles. Quelle est la dernière ligne affichée ?

```python
h, c, e = 6.63e-34, 3.00e8, 1.60e-19
W = 2.9   # lithium (eV)
for lam in [300, 380, 460]:
    E = h * c / (lam * 1e-9) / e
    Ec = round(E - W, 2)
    if Ec > 0:
        print(lam, Ec)
    else:
        print(lam, "pas d'effet")
```""",
        "choix": [
            r"`460 pas d'effet`",
            r"`460 -0.2`",
            r"`460 2.7`",
            r"`300 1.24`",
        ],
        "bonne": 0,
        "explication": r"""1. **Boucle** : `lam` prend les valeurs $300$, $380$ puis $460$ ; la dernière ligne correspond à `lam = 460`.
2. **Énergie du photon** : $E = \dfrac{6{,}63 \times 10^{-34} \times 3{,}00 \times 10^{8}}{460 \times 10^{-9} \times 1{,}60 \times 10^{-19}} \approx 2{,}70\ \mathrm{eV}$.
3. **Test** : `Ec = round(2.70 - 2.9, 2)` vaut $-0{,}2$ ; la condition `Ec > 0` est fausse, le programme affiche `460 pas d'effet`.
4. **Affichage complet** : `300 1.24`, puis `380 0.37`, puis `460 pas d'effet` ; le seuil du lithium est $\lambda_{\mathrm{s}} = \dfrac{h\,c}{W_{\mathrm{ext}}} \approx 429\ \mathrm{nm}$.

::: resultat
`460 pas d'effet`
:::

::: attention Erreur fréquente
Afficher `460 -0.2` en oubliant le test : une énergie cinétique négative n'a pas de sens, elle signale simplement que le photon est **sous le seuil**. Autre piège : donner la première ligne au lieu de la dernière.
:::""",
    },
    {
        "id": "b4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Lire la droite de l'énergie cinétique",
        "partie": "L’effet photoélectrique",
        "enonce": r"On éclaire une cathode de rubidium avec des radiations de fréquences différentes et l'on mesure l'énergie cinétique maximale des électrons émis (figure). Déterminer graphiquement le travail d'extraction $W_{\mathrm{ext}}$ du rubidium, en électronvolts. " + _DONNEES,
        "figure": "b4_enonce",
        "nature": "nombre",
        "reponses": ["2.2"],
        "placeholder": "en eV",
        "tolerance": 0.06,
        "acceptees": ["2,2", "2.2", "2,20", "2,19"],
        "refusees": ["5.3", "-2.2", "0.41", "3.5"],
        "explication": r"""1. **Modèle** : $E_{\mathrm{c,max}} = h\,\nu - W_{\mathrm{ext}}$ est une droite de pente $h$ ; elle coupe l'axe des fréquences en $\nu_{\mathrm{s}}$ et l'axe des ordonnées en $-W_{\mathrm{ext}}$.
2. **Lecture** : la droite coupe l'axe des fréquences en $\nu_{\mathrm{s}} \approx 5{,}3 \times 10^{14}\ \mathrm{Hz}$ (figure).
3. **Calcul** : $W_{\mathrm{ext}} = h\,\nu_{\mathrm{s}} = 6{,}63 \times 10^{-34} \times 5{,}3 \times 10^{14} \approx 3{,}5 \times 10^{-19}\ \mathrm{J}$, soit $\dfrac{3{,}5 \times 10^{-19}}{1{,}60 \times 10^{-19}} \approx 2{,}2\ \mathrm{eV}$.
4. **Contrôles** : prolongée jusqu'à $\nu = 0$, la droite coupe l'axe vertical en $-2{,}2\ \mathrm{eV}$ ; sa pente, $\dfrac{1{,}53 - 0{,}29}{(9 - 6) \times 10^{14}} \approx 4{,}1 \times 10^{-15}\ \mathrm{eV\cdot s}$, soit $6{,}6 \times 10^{-34}\ \mathrm{J\cdot s}$, redonne bien $h$.

::: resultat
$W_{\mathrm{ext}} \approx 2{,}2\ \mathrm{eV}$ (fréquence seuil $\nu_{\mathrm{s}} \approx 5{,}3 \times 10^{14}\ \mathrm{Hz}$).
:::

::: attention Erreur fréquente
Répondre $5{,}3$ (la fréquence seuil lue, pas le travail d'extraction), ou donner $-2{,}2\ \mathrm{eV}$ : l'ordonnée à l'origine vaut $-W_{\mathrm{ext}}$, et un travail d'extraction est toujours positif.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Vitesse des électrons arrachés",
        "partie": "L’effet photoélectrique",
        "enonce": r"Une lampe émet un rayonnement ultraviolet de longueur d'onde $200\ \mathrm{nm}$ sur une plaque d'aluminium de travail d'extraction $W_{\mathrm{ext}} = 4{,}1\ \mathrm{eV}$ (figure). Calculer la vitesse maximale des électrons arrachés, en $\mathrm{km\cdot s^{-1}}$. " + _DONNEES + r" Masse de l'électron : $m = 9{,}11 \times 10^{-31}\ \mathrm{kg}$.",
        "figure": "b5_enonce",
        "nature": "nombre",
        "reponses": ["862"],
        "placeholder": "en km/s",
        "tolerance": 6,
        "acceptees": ["862", "860", "862,1"],
        "refusees": ["1478", "610", "862000", "1200"],
        "explication": r"""1. **Énergie du photon** : $E = \dfrac{h\,c}{\lambda} = \dfrac{6{,}63 \times 10^{-34} \times 3{,}00 \times 10^{8}}{200 \times 10^{-9}} = 9{,}945 \times 10^{-19}\ \mathrm{J}$, soit $6{,}22\ \mathrm{eV}$.
2. **Bilan** : $E_{\mathrm{c,max}} = h\,\nu - W_{\mathrm{ext}} = 6{,}22 - 4{,}1 \approx 2{,}12\ \mathrm{eV}$ (figure), soit $2{,}12 \times 1{,}60 \times 10^{-19} \approx 3{,}39 \times 10^{-19}\ \mathrm{J}$.
3. **Vitesse** : $\dfrac{1}{2}\,m\,v^2 = E_{\mathrm{c,max}}$ donne $v = \sqrt{\dfrac{2\,E_{\mathrm{c,max}}}{m}} = \sqrt{\dfrac{2 \times 3{,}39 \times 10^{-19}}{9{,}11 \times 10^{-31}}} \approx 8{,}62 \times 10^{5}\ \mathrm{m\cdot s^{-1}}$.
4. **Conversion** : $8{,}62 \times 10^{5}\ \mathrm{m\cdot s^{-1}} = 862\ \mathrm{km\cdot s^{-1}}$.

::: resultat
$v_{\max} \approx 862\ \mathrm{km\cdot s^{-1}}$ (soit $8{,}6 \times 10^{5}\ \mathrm{m\cdot s^{-1}}$).
:::

::: attention Erreur fréquente
Garder $E_{\mathrm{c,max}}$ en électronvolts dans $v = \sqrt{\dfrac{2\,E_{\mathrm{c,max}}}{m}}$ (il faut des joules), oublier le facteur $2$ ($610\ \mathrm{km\cdot s^{-1}}$) ou utiliser toute l'énergie du photon sans retirer $W_{\mathrm{ext}}$ ($1\,478\ \mathrm{km\cdot s^{-1}}$).
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : cellules photoélectriques et photovoltaïques
    {
        "id": "c1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Intensité lumineuse et courant",
        "partie": "La cellule photoélectrique",
        "enonce": r"Une cellule photoélectrique à cathode de rubidium ($W_{\mathrm{ext}} = 2{,}2\ \mathrm{eV}$) est éclairée en lumière verte ($\lambda = 530\ \mathrm{nm}$) ; le microampèremètre indique un courant (figure). Si l'on double l'intensité de cette lumière, sans changer sa couleur, l'intensité du courant double.",
        "figure": "c1_enonce",
        "reponse": True,
        "explication": r"""1. **Seuil** : $E = \dfrac{h\,c}{\lambda} = \dfrac{1{,}99 \times 10^{-25}}{530 \times 10^{-9}} \approx 3{,}75 \times 10^{-19}\ \mathrm{J}$, soit $2{,}35\ \mathrm{eV} > 2{,}2\ \mathrm{eV}$ : chaque photon peut arracher un électron.
2. **Lumière deux fois plus intense** : à couleur fixée, deux fois plus de photons par seconde, donc deux fois plus d'électrons émis puis collectés par l'anode (figure).
3. **Courant** : $I = N_{\mathrm{e}}\,e$ est proportionnelle au nombre $N_{\mathrm{e}}$ d'électrons collectés par seconde : elle double.
4. **Ce qui ne change pas** : l'énergie cinétique maximale de chaque électron reste $2{,}35 - 2{,}2 \approx 0{,}15\ \mathrm{eV}$.

::: resultat
Vrai : deux fois plus de photons par seconde, deux fois plus d'électrons, donc un courant deux fois plus intense.
:::

::: attention Erreur fréquente
Penser qu'une lumière plus intense donne des électrons plus **rapides**. L'intensité agit sur le nombre d'électrons (le courant), pas sur leur énergie. Le courant ne double que si la radiation est au-dessus du seuil.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Fonctionnement d'une cellule",
        "partie": "La cellule photoélectrique",
        "enonce": r"Remettre dans l'ordre les étapes du fonctionnement d'une cellule photoélectrique (figure), de l'arrivée de la lumière jusqu'à la mesure.",
        "figure": "c2_enonce",
        "etapes": [
            r"Un photon d'énergie suffisante est absorbé par la cathode et lui arrache un électron",
            r"L'anode, reliée au pôle positif du générateur, attire l'électron émis",
            r"L'électron rejoint l'anode, puis revient vers la cathode par le circuit extérieur",
            r"Le microampèremètre mesure $I = N_{\mathrm{e}}\,e$, proportionnelle au nombre de photons reçus par seconde",
        ],
        "explication": r"""1. **Absorption** : un photon tel que $h\,\nu \ge W_{\mathrm{ext}}$ arrache un électron à la cathode, la plaque éclairée.
2. **Collecte** : l'anode, reliée au pôle $+$ du générateur, attire les électrons émis à travers l'ampoule vide d'air.
3. **Circulation** : les électrons parcourent le circuit extérieur, de l'anode vers le microampèremètre puis le générateur, et reviennent à la cathode (figure).
4. **Mesure** : $I = N_{\mathrm{e}}\,e$ est proportionnelle au nombre d'électrons collectés par seconde, donc au nombre de photons reçus : la cellule mesure la lumière.

::: resultat
Photon absorbé par la cathode → électron attiré par l'anode → retour par le circuit extérieur → mesure de $I = N_{\mathrm{e}}\,e$.
:::

::: attention Erreur fréquente
Croire que les électrons partent de l'anode, ou relier l'anode au pôle $-$ : c'est la cathode **éclairée** qui émet, et l'anode doit être **positive** pour attirer les électrons.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Courant d'une cellule",
        "partie": "La cellule photoélectrique",
        "enonce": r"Une cellule photoélectrique reçoit $3{,}0 \times 10^{13}$ photons par seconde, tous d'énergie suffisante. Seuls $40\ \%$ d'entre eux arrachent un électron qui est collecté par l'anode. Calculer l'intensité du courant, en microampères. Charge élémentaire : $e = 1{,}60 \times 10^{-19}\ \mathrm{C}$.",
        "nature": "nombre",
        "reponses": ["1.92"],
        "placeholder": "en µA",
        "tolerance": 0.02,
        "acceptees": ["1,92", "1.92", "1,9"],
        "refusees": ["4.8", "1.2", "1920", "0.77"],
        "explication": r"""1. **Électrons collectés par seconde** : $N_{\mathrm{e}} = 0{,}40 \times 3{,}0 \times 10^{13} = 1{,}2 \times 10^{13}$.
2. **Intensité** : chaque électron porte la charge $e$, donc $I = N_{\mathrm{e}}\,e = 1{,}2 \times 10^{13} \times 1{,}60 \times 10^{-19} = 1{,}92 \times 10^{-6}\ \mathrm{A}$ (figure).
3. **Conversion** : $1{,}92 \times 10^{-6}\ \mathrm{A} = 1{,}92\ \mu\mathrm{A}$.

::: resultat
$I \approx 1{,}92\ \mu\mathrm{A}$.
:::

::: attention Erreur fréquente
Oublier les $40\ \%$ et compter tous les photons ($4{,}8\ \mu\mathrm{A}$) : un photon reçu n'arrache pas toujours un électron collecté. Ne pas confondre non plus le nombre d'électrons par seconde ($1{,}2 \times 10^{13}$) avec l'intensité.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Rendement d'un panneau",
        "partie": "Interaction photon-matière : des applications",
        "enonce": r"Un panneau photovoltaïque de surface $S = 1{,}2\ \mathrm{m^2}$ reçoit un éclairement de $800\ \mathrm{W\cdot m^{-2}}$. En fonctionnement, il délivre un courant $I = 5{,}6\ \mathrm{A}$ sous une tension $U = 30\ \mathrm{V}$ (figure). Quel est son rendement ?",
        "figure": "c4_enonce",
        "choix": [
            r"$17{,}5\ \%$",
            r"$21\ \%$",
            r"$14\ \%$",
            r"$82{,}5\ \%$",
        ],
        "bonne": 0,
        "explication": r"""1. **Puissance reçue** : $P_{\text{lum}} = \text{éclairement} \times S = 800 \times 1{,}2 = 960\ \mathrm{W}$.
2. **Puissance électrique** : $P_{\text{él}} = U\,I = 30 \times 5{,}6 = 168\ \mathrm{W}$.
3. **Rendement** : $\eta = \dfrac{P_{\text{él}}}{P_{\text{lum}}} = \dfrac{168}{960} = 0{,}175$, soit $17{,}5\ \%$ ; les $792\ \mathrm{W}$ restants chauffent le panneau (figure).
4. **Les autres valeurs** : $21\ \%$ oublie la surface ($\dfrac{168}{800}$), $14\ \%$ suppose un éclairement de $1\,000\ \mathrm{W\cdot m^{-2}}$, $82{,}5\ \%$ est la part perdue.

::: resultat
$\eta = 0{,}175$, soit $17{,}5\ \%$.
:::

::: attention Erreur fréquente
Diviser par l'éclairement sans le multiplier par la surface : $800\ \mathrm{W\cdot m^{-2}}$ n'est pas une puissance. Contrôle : un rendement est toujours inférieur à $1$.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Gap et photons utiles",
        "partie": "Interaction photon-matière : des applications",
        "enonce": r"Une cellule photovoltaïque à l'arséniure de gallium (GaAs) a un gap $E_{\mathrm{g}} = 1{,}42\ \mathrm{eV}$ : seuls les photons d'énergie au moins égale à ce gap sont utiles. Calculer la longueur d'onde maximale des photons utiles, en nanomètres. " + _DONNEES,
        "nature": "nombre",
        "reponses": ["875"],
        "placeholder": "en nm",
        "tolerance": 3,
        "acceptees": ["875", "874", "876", "873"],
        "refusees": ["8.75", "0.875", "1.42"],
        "explication": r"""1. **Condition** : un photon est utile si $\dfrac{h\,c}{\lambda} \ge E_{\mathrm{g}}$, soit $\lambda \le \lambda_{\max} = \dfrac{h\,c}{E_{\mathrm{g}}}$.
2. **Gap en joules** : $E_{\mathrm{g}} = 1{,}42 \times 1{,}60 \times 10^{-19} \approx 2{,}27 \times 10^{-19}\ \mathrm{J}$.
3. **Calcul** : $\lambda_{\max} = \dfrac{6{,}63 \times 10^{-34} \times 3{,}00 \times 10^{8}}{2{,}27 \times 10^{-19}} \approx 8{,}75 \times 10^{-7}\ \mathrm{m}$, soit $875\ \mathrm{nm}$, dans le proche infrarouge (figure).
4. **Interprétation** : tout le visible et une partie de l'infrarouge sont utiles ; au-delà de $875\ \mathrm{nm}$, les photons traversent la cellule sans effet.

::: resultat
$\lambda_{\max} \approx 875\ \mathrm{nm}$.
:::

::: attention Erreur fréquente
Inverser le sens de la condition : les photons utiles ont une longueur d'onde **inférieure** à $\lambda_{\max}$ (énergie plus grande). Ne pas oublier de convertir le gap en joules avant de calculer.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

# ------------------------------------------------------------------ quiz 4 : l'épreuve de synthèse (exercice.py)
import importlib.util as _ilu  # noqa: E402
from pathlib import Path as _Path  # noqa: E402

_spec = _ilu.spec_from_file_location("exercice_456", _Path(__file__).resolve().parent / "exercice.py")
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Le photon",
        "intro": "Énergie E = hν = hc/λ, conversion en électronvolts, nombre de photons par seconde N = P/E et dualité onde-particule.",
        "duree": 8,
        "parties": _P[0:1],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "L'effet photoélectrique",
        "intro": "Seuil photoélectrique, bilan d'énergie du photon, lecture de la droite de l'énergie cinétique, test en Python et vitesse des électrons.",
        "duree": 8,
        "parties": _P[1:2],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Cellules photoélectriques et photovoltaïques",
        "intro": "Fonctionnement d'une cellule, intensité du courant, rendement d'un panneau solaire et gap d'un semi-conducteur.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
