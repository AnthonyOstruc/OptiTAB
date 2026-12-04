# -*- coding: utf-8 -*-
"""Quiz 4 « Épreuve de synthèse » du chapitre « Photons et effet photoélectrique » (notion 456).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Détecteur de flamme UV à cathode de nickel : W_ext = 5,0 eV → λ_s ≈ 249 nm ; Soleil au sol λ > 290 nm, soit au plus
4,29 eV ; radiations 185/220/240 nm détectées, 260/310 nm non ; à 220 nm : E ≈ 5,65 eV, E_c,max ≈ 0,65 eV ;
2,0 nW → 2,2e9 photons/s ; 10 % → 2,2e8 électrons/s, I ≈ 35 pA ; cathode de baryum (2,5 eV, λ_s ≈ 497 nm) : fausses
alarmes ; flamme deux fois plus intense : nombre d'électrons et courant doublés, E_c,max inchangée.
Vérifications : verif_quiz.py.
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le détecteur de flamme",
    "intro": "Une épreuve type bac en 8 questions : insensibilité au Soleil, longueur d'onde seuil, radiations détectées, énergie des électrons, nombre de photons, courant détecté, choix de la cathode et effet de l'intensité.",
    "duree": 25,
    "parties": [
        "Le photon",
        "L’effet photoélectrique",
        "La cellule photoélectrique",
    ],
    "contexte": r"""Dans une chaufferie, un détecteur surveille la flamme d'un brûleur à gaz (figure). C'est une cellule photoélectrique dont la cathode est en **nickel** : tant que la flamme brille, un courant circule ; s'il s'annule, l'alarme coupe l'arrivée de gaz.

- **Cathode** : travail d'extraction du nickel $W_{\mathrm{ext}} = 5{,}0\ \mathrm{eV}$.
- **Flamme** : elle émet notamment un rayonnement ultraviolet de longueur d'onde $220\ \mathrm{nm}$ ; le détecteur en reçoit une puissance $P = 2{,}0\ \mathrm{nW}$ ($1\ \mathrm{nW} = 10^{-9}\ \mathrm{W}$).
- **Lumière ambiante** : le rayonnement solaire qui atteint le sol, comme celui des lampes de la pièce, ne contient que des longueurs d'onde supérieures à $290\ \mathrm{nm}$.
- **Données** : $h = 6{,}63 \times 10^{-34}\ \mathrm{J\cdot s}$ ; $c = 3{,}00 \times 10^{8}\ \mathrm{m\cdot s^{-1}}$ ; $1\ \mathrm{eV} = 1{,}60 \times 10^{-19}\ \mathrm{J}$ ; charge élémentaire $e = 1{,}60 \times 10^{-19}\ \mathrm{C}$.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Insensibilité au Soleil",
            "partie": "L’effet photoélectrique",
            "enonce": r"Pourquoi la lumière du Soleil, même très intense, ne déclenche-t-elle pas ce détecteur ?",
            "choix": [
                r"Chacun de ses photons transporte au plus $4{,}3\ \mathrm{eV}$ environ, moins que le travail d'extraction du nickel : aucun ne peut arracher d'électron.",
                r"Sa lumière n'est pas assez intense : il faudrait davantage de photons par seconde.",
                r"Ses photons ont une fréquence trop grande pour être absorbés par le nickel.",
                r"L'énergie de la lumière solaire doit s'accumuler plusieurs minutes avant d'arracher un électron.",
            ],
            "bonne": 0,
            "explication": r"""1. **Photon solaire le plus énergétique** : celui de plus courte longueur d'onde, $290\ \mathrm{nm}$ : $E = \dfrac{h\,c}{\lambda} = \dfrac{6{,}63 \times 10^{-34} \times 3{,}00 \times 10^{8}}{290 \times 10^{-9}} \approx 6{,}86 \times 10^{-19}\ \mathrm{J}$, soit $4{,}29\ \mathrm{eV}$.
2. **Comparaison** : $4{,}29\ \mathrm{eV} < 5{,}0\ \mathrm{eV}$ ; aucun photon solaire n'apporte l'énergie nécessaire (figure).
3. **Rôle de l'intensité** : un électron n'absorbe qu'un seul photon ; plus de photons ne compense pas une énergie insuffisante, et l'énergie ne s'accumule pas.
4. **Les autres propositions** : la fréquence des photons solaires est trop **petite**, pas trop grande ; l'intensité et la durée n'interviennent pas dans le seuil.

::: resultat
Les photons solaires ont au plus $4{,}29\ \mathrm{eV} < W_{\mathrm{ext}} = 5{,}0\ \mathrm{eV}$ : aucun électron n'est arraché, quelle que soit l'intensité.
:::

::: attention Erreur fréquente
Penser qu'une lumière très intense finit toujours par arracher des électrons. Le seuil photoélectrique porte sur l'énergie de **chaque** photon, donc sur la fréquence.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Longueur d'onde seuil",
            "partie": "L’effet photoélectrique",
            "enonce": r"Calculer la longueur d'onde seuil $\lambda_{\mathrm{s}}$ de la cathode de nickel, en nanomètres.",
            "nature": "nombre",
            "reponses": ["249"],
            "placeholder": "en nm",
            "tolerance": 2,
            "acceptees": ["249", "248,6", "248.6", "250"],
            "refusees": ["2.49", "0.249", "24.9"],
            "explication": r"""1. **Condition de seuil** : à $\lambda = \lambda_{\mathrm{s}}$, le photon apporte tout juste $W_{\mathrm{ext}}$ : $\dfrac{h\,c}{\lambda_{\mathrm{s}}} = W_{\mathrm{ext}}$, donc $\lambda_{\mathrm{s}} = \dfrac{h\,c}{W_{\mathrm{ext}}}$.
2. **Travail d'extraction en joules** : $W_{\mathrm{ext}} = 5{,}0 \times 1{,}60 \times 10^{-19} = 8{,}0 \times 10^{-19}\ \mathrm{J}$.
3. **Calcul** : $\lambda_{\mathrm{s}} = \dfrac{6{,}63 \times 10^{-34} \times 3{,}00 \times 10^{8}}{8{,}0 \times 10^{-19}} \approx 2{,}49 \times 10^{-7}\ \mathrm{m}$, soit $249\ \mathrm{nm}$.
4. **Cohérence** : $249\ \mathrm{nm} < 290\ \mathrm{nm}$ ; la lumière ambiante, de longueurs d'onde supérieures, reste sous le seuil.

::: resultat
$\lambda_{\mathrm{s}} \approx 249\ \mathrm{nm}$.
:::

::: attention Erreur fréquente
Garder $W_{\mathrm{ext}}$ en électronvolts avec $h$ en $\mathrm{J\cdot s}$ : les unités doivent être cohérentes. Seules les radiations de longueur d'onde **inférieure** à $\lambda_{\mathrm{s}}$ arrachent des électrons.
:::""",
        },
        {
            "id": "x3",
            "type": "multi",
            "niveau": "Entraînement",
            "theme": "Radiations détectées",
            "partie": "L’effet photoélectrique",
            "enonce": r"Parmi les radiations ultraviolettes suivantes, lesquelles peuvent déclencher un courant dans le détecteur ?",
            "choix": [
                r"$185\ \mathrm{nm}$",
                r"$220\ \mathrm{nm}$",
                r"$240\ \mathrm{nm}$",
                r"$260\ \mathrm{nm}$",
                r"$310\ \mathrm{nm}$",
            ],
            "bonnes": [0, 1, 2],
            "explication": r"""1. **Condition** : il y a émission si $\lambda \le \lambda_{\mathrm{s}} \approx 249\ \mathrm{nm}$, c'est-à-dire si l'énergie du photon atteint $5{,}0\ \mathrm{eV}$.
2. **Énergies** ($E = \dfrac{h\,c}{\lambda}$) : $185\ \mathrm{nm}$ → $6{,}72\ \mathrm{eV}$ ; $220\ \mathrm{nm}$ → $5{,}65\ \mathrm{eV}$ ; $240\ \mathrm{nm}$ → $5{,}18\ \mathrm{eV}$ : au-dessus du seuil.
3. **Sous le seuil** : $260\ \mathrm{nm}$ → $4{,}78\ \mathrm{eV}$ et $310\ \mathrm{nm}$ → $4{,}01\ \mathrm{eV}$ : aucun électron (figure).

::: resultat
$185$, $220$ et $240\ \mathrm{nm}$ déclenchent le détecteur ; $260$ et $310\ \mathrm{nm}$ non.
:::

::: attention Erreur fréquente
Retenir les longueurs d'onde **supérieures** au seuil : c'est l'inverse, car l'énergie du photon diminue quand $\lambda$ augmente. Retenir aussi $260\ \mathrm{nm}$ « parce que c'est proche » : il manque environ $0{,}2\ \mathrm{eV}$.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Énergie des électrons émis",
            "partie": "L’effet photoélectrique",
            "enonce": r"Calculer l'énergie cinétique maximale des électrons arrachés par le rayonnement de $220\ \mathrm{nm}$ de la flamme, en électronvolts, arrondie au centième.",
            "nature": "nombre",
            "reponses": ["0.65"],
            "placeholder": "en eV",
            "tolerance": 0.02,
            "acceptees": ["0,65", "0.65", "0,651"],
            "refusees": ["5.65", "1.04", "10.65"],
            "explication": r"""1. **Énergie d'un photon** : $E = \dfrac{h\,c}{\lambda} = \dfrac{6{,}63 \times 10^{-34} \times 3{,}00 \times 10^{8}}{220 \times 10^{-9}} \approx 9{,}04 \times 10^{-19}\ \mathrm{J}$, soit $5{,}65\ \mathrm{eV}$.
2. **Bilan d'énergie** : $h\,\nu = W_{\mathrm{ext}} + E_{\mathrm{c,max}}$ (figure).
3. **Calcul** : $E_{\mathrm{c,max}} = 5{,}65 - 5{,}0 = 0{,}65\ \mathrm{eV}$, soit $1{,}04 \times 10^{-19}\ \mathrm{J}$.

::: resultat
$E_{\mathrm{c,max}} \approx 0{,}65\ \mathrm{eV}$.
:::

::: attention Erreur fréquente
Donner l'énergie du photon ($5{,}65\ \mathrm{eV}$) sans retirer le travail d'extraction, ou ajouter les deux. Une partie de l'énergie du photon sert à **extraire** l'électron ; seul le reste devient énergie cinétique.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Nombre de photons reçus",
            "partie": "Le photon",
            "enonce": r"Combien de photons de $220\ \mathrm{nm}$ le détecteur reçoit-il chaque seconde ?",
            "choix": [
                r"$2{,}2 \times 10^{9}$",
                r"$2{,}2 \times 10^{18}$",
                r"$2{,}2 \times 10^{12}$",
                r"$4{,}5 \times 10^{-10}$",
            ],
            "bonne": 0,
            "explication": r"""1. **Énergie d'un photon** : $E \approx 9{,}04 \times 10^{-19}\ \mathrm{J}$ (question précédente).
2. **Puissance en watts** : $P = 2{,}0\ \mathrm{nW} = 2{,}0 \times 10^{-9}\ \mathrm{W}$.
3. **Nombre de photons par seconde** : $N = \dfrac{P}{E} = \dfrac{2{,}0 \times 10^{-9}}{9{,}04 \times 10^{-19}} \approx 2{,}2 \times 10^{9}$.
4. **Les autres valeurs** : $10^{18}$ vient de $\lambda$ laissée en nanomètres, $10^{12}$ d'une puissance lue en microwatts, $4{,}5 \times 10^{-10}$ du rapport inversé $\dfrac{E}{P}$.

::: resultat
$N \approx 2{,}2 \times 10^{9}$ photons par seconde.
:::

::: attention Erreur fréquente
Se tromper de préfixe : $1\ \mathrm{nW} = 10^{-9}\ \mathrm{W}$ (nano), à ne pas confondre avec le micro ($10^{-6}$). Un flux très faible, mais encore de l'ordre du milliard de photons par seconde.
:::""",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Courant détecté",
            "partie": "La cellule photoélectrique",
            "enonce": r"Seuls $10\ \%$ des photons de $220\ \mathrm{nm}$ reçus arrachent un électron collecté par l'anode. Calculer l'intensité du courant détecté, en picoampères ($1\ \mathrm{pA} = 10^{-12}\ \mathrm{A}$).",
            "nature": "nombre",
            "reponses": ["35"],
            "placeholder": "en pA",
            "tolerance": 0.6,
            "acceptees": ["35", "35,4", "35.4"],
            "refusees": ["354", "3.5", "0.035"],
            "explication": r"""1. **Électrons collectés par seconde** : $N_{\mathrm{e}} = 0{,}10 \times 2{,}2 \times 10^{9} = 2{,}2 \times 10^{8}$.
2. **Intensité** : $I = N_{\mathrm{e}}\,e = 2{,}2 \times 10^{8} \times 1{,}60 \times 10^{-19} \approx 3{,}5 \times 10^{-11}\ \mathrm{A}$ (figure).
3. **Conversion** : $3{,}5 \times 10^{-11}\ \mathrm{A} = 35 \times 10^{-12}\ \mathrm{A} = 35\ \mathrm{pA}$ : un courant minuscule, que l'électronique du détecteur amplifie.

::: resultat
$I \approx 35\ \mathrm{pA}$ (soit $3{,}5 \times 10^{-11}\ \mathrm{A}$).
:::

::: attention Erreur fréquente
Oublier les $10\ \%$ ($354\ \mathrm{pA}$) ou se tromper d'une puissance de dix en convertissant : $10^{-11}\ \mathrm{A} = 10\ \mathrm{pA}$.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "vf",
            "niveau": "Approfondissement",
            "theme": "Choisir la cathode",
            "partie": "L’effet photoélectrique",
            "enonce": r"Un technicien propose de remplacer la cathode de nickel par une cathode de baryum ($W_{\mathrm{ext}} = 2{,}5\ \mathrm{eV}$), qui émet des électrons bien plus facilement. Le détecteur serait alors plus fiable.",
            "reponse": False,
            "explication": r"""1. **Seuil du baryum** : $\lambda_{\mathrm{s}} = \dfrac{h\,c}{W_{\mathrm{ext}}} = \dfrac{6{,}63 \times 10^{-34} \times 3{,}00 \times 10^{8}}{2{,}5 \times 1{,}60 \times 10^{-19}} \approx 4{,}97 \times 10^{-7}\ \mathrm{m}$, soit $497\ \mathrm{nm}$.
2. **Conséquence** : toutes les radiations de longueur d'onde inférieure à $497\ \mathrm{nm}$ arracheraient des électrons, dont le violet et le bleu de la lumière du jour et des lampes (figure).
3. **Fiabilité** : le courant circulerait même flamme éteinte, dès que la pièce est éclairée : l'alarme ne détecterait plus l'extinction, ou se déclencherait à tort.
4. **Intérêt du nickel** : son seuil, $249\ \mathrm{nm}$, est **sous** les $290\ \mathrm{nm}$ de la lumière ambiante : seule la flamme le déclenche.

::: resultat
Faux : avec le baryum, la lumière visible ambiante ferait aussi circuler un courant ; le détecteur ne distinguerait plus la flamme.
:::

::: attention Erreur fréquente
Croire qu'un détecteur plus « sensible » est forcément meilleur. Ici, le seuil élevé du nickel est voulu : il rend le détecteur aveugle à la lumière ambiante.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Effet de l'intensité de la flamme",
            "partie": "La cellule photoélectrique",
            "enonce": r"La flamme devient deux fois plus intense, sans changer de spectre. Quelles sont les conséquences pour le détecteur ?",
            "choix": [
                r"Le nombre d'électrons émis par seconde double.",
                r"L'intensité du courant détecté double.",
                r"L'énergie cinétique maximale des électrons reste égale à $0{,}65\ \mathrm{eV}$.",
                r"La vitesse maximale des électrons double.",
                r"La longueur d'onde seuil du détecteur augmente.",
            ],
            "bonnes": [0, 1, 2],
            "explication": r"""1. **Nombre de photons** : à spectre inchangé, une flamme deux fois plus intense envoie deux fois plus de photons de $220\ \mathrm{nm}$ par seconde, donc deux fois plus d'électrons sont arrachés (figure).
2. **Courant** : $I = N_{\mathrm{e}}\,e$ double, de $35$ à environ $71\ \mathrm{pA}$.
3. **Énergie des électrons** : chaque photon garde $5{,}65\ \mathrm{eV}$ ; $E_{\mathrm{c,max}} = 5{,}65 - 5{,}0 = 0{,}65\ \mathrm{eV}$ ne change pas, ni la vitesse maximale.
4. **Seuil** : $\lambda_{\mathrm{s}} = \dfrac{h\,c}{W_{\mathrm{ext}}}$ ne dépend que du métal de la cathode, pas de la lumière reçue.

::: resultat
Le nombre d'électrons et le courant doublent ; l'énergie cinétique maximale ($0{,}65\ \mathrm{eV}$), la vitesse maximale et le seuil sont inchangés.
:::

::: attention Erreur fréquente
Penser que l'intensité lumineuse augmente l'énergie ou la vitesse des électrons : elle n'agit que sur leur **nombre**. Seule la fréquence agit sur l'énergie de chaque électron.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
