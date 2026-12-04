# -*- coding: utf-8 -*-
"""Quiz 4 « Épreuve de synthèse » du chapitre « Transferts thermiques et bilans » (notion 451).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Refuge de montagne : R_th = 2,5 × 10⁻³ K/W, C = 2,9 × 10⁷ J/K, 18 °C à 22 h, −10 °C dehors, poêle éteint.
Φ(22 h) = 28 / 2,5 × 10⁻³ = 11 200 W ; τ = R C = 72 500 s ≈ 20,1 h ; T(7 h) = −10 + 28 e^(−9/20,14) ≈ 7,9 °C ;
énergie cédée pendant la nuit C (18 − 7,91) ≈ 2,93 × 10⁸ J ≈ 81,3 kWh ; neige du toit (A = 0,85, 600 W/m²) :
90 W/m² absorbés ; toit à −15 °C : σ T⁴ ≈ 252 W/m². Vérifications : verif_quiz.py.
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : une nuit au refuge",
    "intro": "Une épreuve type bac en 8 questions : modes de transfert, albédo, résistance thermique, constante de temps, équation différentielle, refroidissement nocturne et rayonnement.",
    "duree": 25,
    "parties": [
        "Les trois modes de transfert thermique",
        "Flux thermique et résistance thermique",
        "Évolution de la température d’un système",
        "Bilan d’énergie de la Terre",
    ],
    "contexte": r"""Un refuge de montagne en pierre est chauffé par un poêle à bois. À $22\ \mathrm{h}$, l'air intérieur est à $18\ ^\circ\mathrm{C}$ et l'extérieur à $-10\ ^\circ\mathrm{C}$ ; on éteint alors le poêle pour la nuit (figure).

On modélise le refuge (air, murs, mobilier) par un système de température uniforme $T$ et de capacité thermique $C = 2{,}9 \times 10^{7}\ \mathrm{J\cdot K^{-1}}$. Il échange de l'énergie avec l'extérieur à travers ses parois, de résistance thermique totale $R_{\mathrm{th}} = 2{,}5 \times 10^{-3}\ \mathrm{K\cdot W^{-1}}$. La température extérieure reste égale à $-10\ ^\circ\mathrm{C}$ toute la nuit.

- Constante de Stefan-Boltzmann : $\sigma = 5{,}67 \times 10^{-8}\ \mathrm{W\cdot m^{-2}\cdot K^{-4}}$.
- $1\ \mathrm{kWh} = 3{,}6 \times 10^{6}\ \mathrm{J}$.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "associer",
            "niveau": "Découverte",
            "theme": "Les trois modes dans le refuge",
            "partie": "Les trois modes de transfert thermique",
            "enonce": r"Avant 22 h, le poêle chauffe le refuge. Associer chaque transfert à son mode principal.",
            "gauche": [
                r"L'énergie qui traverse les murs de pierre vers l'extérieur",
                r"L'air chaud qui monte au-dessus du poêle",
                r"La chaleur ressentie sur le visage face à la vitre du poêle",
            ],
            "droite": [
                r"Conduction",
                r"Convection",
                r"Rayonnement",
            ],
            "explication": r"""1. **Murs** : l'énergie traverse un solide de proche en proche, sans déplacement de matière : **conduction**.
2. **Air au-dessus du poêle** : l'air chauffé, moins dense, s'élève et emporte l'énergie en se déplaçant : **convection**.
3. **Visage** : l'énergie arrive à distance, sans contact, sous forme d'ondes électromagnétiques (infrarouge et un peu de visible) : **rayonnement** (figure).

::: resultat
Murs : conduction ; air chaud : convection ; visage face à la vitre : rayonnement.
:::

::: attention Erreur fréquente
Attribuer la chaleur ressentie sur le visage à l'air chaud : l'air chaud monte au-dessus du poêle ; ce qui chauffe le visage, en face, c'est le rayonnement.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "La neige du toit au soleil",
            "partie": "Bilan d’énergie de la Terre",
            "enonce": r"L'après-midi, le Soleil éclaire le toit, couvert de neige d'albédo $A = 0{,}85$, avec une puissance de $600\ \mathrm{W}$ par mètre carré. Quelle puissance la neige absorbe-t-elle par mètre carré ?",
            "choix": [
                r"$90\ \mathrm{W\cdot m^{-2}}$",
                r"$510\ \mathrm{W\cdot m^{-2}}$",
                r"$600\ \mathrm{W\cdot m^{-2}}$",
                r"$0\ \mathrm{W\cdot m^{-2}}$, car la neige est blanche",
            ],
            "bonne": 0,
            "explication": r"""1. **Albédo** : la neige **réfléchit** la fraction $A = 0{,}85$ de la puissance reçue, soit $0{,}85 \times 600 = 510\ \mathrm{W\cdot m^{-2}}$.
2. **Absorbé** : le reste, $(1 - A) \times 600 = 0{,}15 \times 600 = 90\ \mathrm{W\cdot m^{-2}}$ (figure, barre à l'échelle).
3. **Interpréter** : la neige absorbe peu, ce qui explique qu'elle fonde lentement même en plein soleil.

::: resultat
$90\ \mathrm{W\cdot m^{-2}}$.
:::

::: attention Erreur fréquente
Répondre $510\ \mathrm{W\cdot m^{-2}}$ : c'est la puissance réfléchie ; l'albédo mesure ce qui est renvoyé, pas ce qui est absorbé.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Les pertes à 22 h",
            "partie": "Flux thermique et résistance thermique",
            "enonce": r"Calculer le flux thermique perdu à travers les parois à $22\ \mathrm{h}$, en kilowatts.",
            "nature": "nombre",
            "reponses": ["11.2"],
            "placeholder": "en kW",
            "tolerance": 0.05,
            "acceptees": ["11,2", "11.2"],
            "refusees": ["3.2", "11200", "0.07"],
            "explication": r"""1. **Écart de température** : $T_1 - T_2 = 18 - (-10) = 28\ \mathrm{K}$.
2. **Flux** : $\Phi = \dfrac{T_1 - T_2}{R_{\mathrm{th}}} = \dfrac{28}{2{,}5 \times 10^{-3}} = 1{,}12 \times 10^{4}\ \mathrm{W}$, de l'intérieur vers l'extérieur (figure).
3. **Conversion** : $\Phi = 11{,}2\ \mathrm{kW}$ : c'est la puissance que le poêle devait fournir pour maintenir $18\ ^\circ\mathrm{C}$.

::: resultat
$\Phi = 11{,}2\ \mathrm{kW}$.
:::

::: attention Erreur fréquente
Calculer l'écart $18 - 10 = 8\ \mathrm{K}$ ($3{,}2\ \mathrm{kW}$) : la température extérieure est négative, l'écart vaut $18 - (-10) = 28\ \mathrm{K}$.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La constante de temps du refuge",
            "partie": "Évolution de la température d’un système",
            "enonce": r"Le flux reçu par le refuge s'écrit $\Phi = \dfrac{T_{\mathrm{ext}} - T}{R_{\mathrm{th}}}$ : c'est la loi de Newton avec $h\,S = \dfrac{1}{R_{\mathrm{th}}}$. La constante de temps vaut donc $\tau = R_{\mathrm{th}}\,C$. Calculer $\tau$, en heures.",
            "nature": "nombre",
            "reponses": ["20.1"],
            "placeholder": "en h",
            "tolerance": 0.15,
            "acceptees": ["20,1", "20.14", "20"],
            "refusees": ["72500", "1208"],
            "explication": r"""1. **Analogie** : pour un système incompressible, $\tau = \dfrac{m\,c}{h\,S}$ ; ici $m\,c$ devient la capacité thermique $C$ du refuge et $h\,S$ devient $\dfrac{1}{R_{\mathrm{th}}}$, d'où $\tau = R_{\mathrm{th}}\,C$.
2. **Calcul** : $\tau = 2{,}5 \times 10^{-3} \times 2{,}9 \times 10^{7} = 7{,}25 \times 10^{4}\ \mathrm{s}$.
3. **Conversion** : $\tau = \dfrac{72\,500}{3\,600} \approx 20{,}1\ \mathrm{h}$.
4. **Interpréter** : $\tau$ est bien plus long qu'une nuit : le refuge, très massif, refroidit lentement.

::: resultat
$\tau \approx 20\ \mathrm{h}$ ($72\,500\ \mathrm{s}$).
:::

::: attention Erreur fréquente
Laisser le résultat en secondes ($72\,500$) ou le convertir en minutes ($1\,208$) : la question demande des heures.
:::""",
        },
        {
            "id": "x5",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "La démarche pour trouver T(t)",
            "partie": "Évolution de la température d’un système",
            "enonce": r"Remettre dans l'ordre les étapes qui donnent la température du refuge après l'extinction du poêle.",
            "etapes": [
                r"Appliquer le premier principe au refuge entre $t$ et $t + \mathrm{d}t$ : $C\,\mathrm{d}T = \Phi\,\mathrm{d}t$",
                r"Exprimer le flux reçu à travers les parois : $\Phi = \dfrac{T_{\mathrm{ext}} - T}{R_{\mathrm{th}}}$",
                r"En déduire l'équation différentielle $\dfrac{\mathrm{d}T}{\mathrm{d}t} + \dfrac{T}{\tau} = \dfrac{T_{\mathrm{ext}}}{\tau}$, avec $\tau = R_{\mathrm{th}}\,C$",
                r"Écrire les solutions $T(t) = K\,\mathrm{e}^{-t/\tau} + T_{\mathrm{ext}}$",
                r"Utiliser la condition initiale $T(0) = 18\ ^\circ\mathrm{C}$ : $K = 28\ \mathrm{K}$",
            ],
            "explication": r"""1. **Bilan d'énergie** : le premier principe, appliqué pendant $\mathrm{d}t$ à un système sans travail, donne $\mathrm{d}U = C\,\mathrm{d}T = \Phi\,\mathrm{d}t$.
2. **Loi d'échange** : à travers les parois, $\Phi = \dfrac{T_{\mathrm{ext}} - T}{R_{\mathrm{th}}}$ (négatif tant que $T \gt T_{\mathrm{ext}}$ : le refuge cède de l'énergie).
3. **Équation différentielle** : en divisant par $C\,\mathrm{d}t$, on obtient $\dfrac{\mathrm{d}T}{\mathrm{d}t} = \dfrac{T_{\mathrm{ext}} - T}{R_{\mathrm{th}}\,C}$.
4. **Solutions** : forme $y' = a\,y + b$ avec $a = -\dfrac{1}{\tau}$, d'où $T(t) = K\,\mathrm{e}^{-t/\tau} + T_{\mathrm{ext}}$.
5. **Constante** : $T(0) = K + T_{\mathrm{ext}} = 18$, donc $K = 18 - (-10) = 28\ \mathrm{K}$.

::: resultat
Premier principe, loi d'échange, équation différentielle, solutions générales, condition initiale : $T(t) = -10 + 28\,\mathrm{e}^{-t/\tau}$.
:::

::: attention Erreur fréquente
Utiliser la condition initiale avant d'avoir écrit les solutions générales : la constante $K$ n'apparaît qu'une fois la forme $K\,\mathrm{e}^{-t/\tau} + T_{\mathrm{ext}}$ écrite.
:::""",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "La température au réveil",
            "partie": "Évolution de la température d’un système",
            "enonce": r"Calculer la température du refuge à $7\ \mathrm{h}$ du matin, en degrés Celsius.",
            "nature": "nombre",
            "reponses": ["7.9"],
            "placeholder": "en °C",
            "tolerance": 0.2,
            "acceptees": ["7,9", "7.91", "8"],
            "refusees": ["11.5", "18", "5.5"],
            "explication": r"""1. **Durée** : de $22\ \mathrm{h}$ à $7\ \mathrm{h}$, $t = 9{,}0\ \mathrm{h}$ ; on garde $\tau = 20{,}14\ \mathrm{h}$, dans la même unité.
2. **Loi** : $T(t) = T_{\mathrm{ext}} + (T_0 - T_{\mathrm{ext}})\,\mathrm{e}^{-t/\tau} = -10 + 28\,\mathrm{e}^{-t/\tau}$.
3. **Calcul** : $\mathrm{e}^{-9{,}0/20{,}14} \approx 0{,}640$, donc $T \approx -10 + 28 \times 0{,}640 \approx 7{,}9\ ^\circ\mathrm{C}$ (figure).
4. **Interpréter** : la nuit ($9\ \mathrm{h}$) est plus courte que $\tau$ ; le refuge a perdu un peu plus du tiers de son écart avec l'extérieur.

::: resultat
$T \approx 7{,}9\ ^\circ\mathrm{C}$ à $7\ \mathrm{h}$.
:::

::: attention Erreur fréquente
Prolonger la tangente à l'origine comme si la baisse restait constante ($5{,}5\ ^\circ\mathrm{C}$) : le flux diminue à mesure que l'écart diminue, la température baisse de moins en moins vite.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "L'énergie perdue pendant la nuit",
            "partie": "Évolution de la température d’un système",
            "enonce": r"Quelle énergie le refuge a-t-il cédée à l'extérieur entre $22\ \mathrm{h}$ et $7\ \mathrm{h}$ ? Donner la valeur positive, en kilowattheures.",
            "nature": "nombre",
            "reponses": ["81.3"],
            "placeholder": "en kWh",
            "tolerance": 0.5,
            "acceptees": ["81,3", "81"],
            "refusees": ["100.8", "225.6", "292600000"],
            "explication": r"""1. **Premier principe** : sans travail, l'énergie reçue par le refuge est $Q = \Delta U = C\,(T_{\text{final}} - T_{\text{initial}})$.
2. **Calcul** : $Q = 2{,}9 \times 10^{7} \times (7{,}91 - 18) \approx -2{,}93 \times 10^{8}\ \mathrm{J}$ : $Q \lt 0$, le refuge a **cédé** $2{,}93 \times 10^{8}\ \mathrm{J}$.
3. **Conversion** : $\dfrac{2{,}93 \times 10^{8}}{3{,}6 \times 10^{6}} \approx 81{,}3\ \mathrm{kWh}$.
4. **Contrôle** : un flux resté égal à $11{,}2\ \mathrm{kW}$ pendant $9\ \mathrm{h}$ aurait donné $100{,}8\ \mathrm{kWh}$ ; le flux diminue au cours de la nuit, l'énergie cédée est donc plus faible.

::: resultat
Environ $81\ \mathrm{kWh}$ cédés pendant la nuit.
:::

::: attention Erreur fréquente
Multiplier le flux de $22\ \mathrm{h}$ par la durée ($100{,}8\ \mathrm{kWh}$) : ce flux n'est pas constant ; le bilan $C\,\Delta T$ donne directement l'énergie cédée.
:::""",
        },
        {
            "id": "x8",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Le toit rayonne vers le ciel",
            "partie": "Bilan d’énergie de la Terre",
            "enonce": r"Par nuit claire, la neige du toit est à $-15\ ^\circ\mathrm{C}$. En l'assimilant à un corps noir, calculer la puissance qu'elle émet par mètre carré, en $\mathrm{W\cdot m^{-2}}$.",
            "nature": "nombre",
            "reponses": ["252"],
            "placeholder": "en W/m²",
            "tolerance": 1,
            "acceptees": ["251.8", "251,8", "252"],
            "refusees": ["0.00287", "0.0029"],
            "explication": r"""1. **Kelvins** : $T = -15 + 273{,}15 = 258{,}15\ \mathrm{K}$.
2. **Loi de Stefan-Boltzmann par mètre carré** : $\dfrac{P}{S} = \sigma\,T^4 = 5{,}67 \times 10^{-8} \times 258{,}15^4$.
3. **Calcul** : $258{,}15^4 \approx 4{,}44 \times 10^{9}\ \mathrm{K^4}$, d'où $\sigma\,T^4 \approx 252\ \mathrm{W\cdot m^{-2}}$ (figure).
4. **Interpréter** : même à $-15\ ^\circ\mathrm{C}$, la neige rayonne dans l'infrarouge ; sans Soleil, par ciel clair, elle reçoit moins qu'elle n'émet et se refroidit encore.

::: resultat
$\sigma\,T^4 \approx 252\ \mathrm{W\cdot m^{-2}}$.
:::

::: attention Erreur fréquente
Remplacer $T$ par $-15$ : on trouve $0{,}0029\ \mathrm{W\cdot m^{-2}}$, absurde. Dans $\sigma T^4$, la température est toujours en kelvins.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
