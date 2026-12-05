# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Puissance et énergie électriques » (physique-chimie 3e, notion 530).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Parties = les six sections du cours ; quiz _P[0:2] (la puissance, P = U × I),
_P[2:4] (l'énergie, le compteur et la facture), _P[4:6] (économiser, bien choisir ses unités).
Données différentes du cours (bouilloire de 2 200 W, aspirateur de 800 W, lampe de 8 W, radiateur de 1,5 kW,
sèche-cheveux de 1 800 W, relevés 4 512 / 4 824 kWh, 0,20 € le kWh…), des exercices et de la fiche : four de
3,4 kW, cafetière de 1 380 W, puissances 0,65 kW / 1 350 W / 85 W / 0,07 kW, radiateur soufflant et fer à
repasser sur 16 A, box de 11 W, chauffe-eau de 2,8 kW, quatre calculs d'énergie, relevés 18 347 / 18 706 kWh à
0,25 €, halogène de 42 W et DEL de 7 W, imprimante en veille (2 W), four de 2 400 W pendant 12 min.
Épreuve : la piscine de Mathéo (exercice.py).
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_530", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 530,
    "titre": "Puissance et énergie électriques",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : la puissance, P = U × I
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "L’unité de puissance",
        "partie": _P[0],
        "enonce": r"Quelle est l’unité de la puissance électrique ?",
        "choix": [
            r"Le watt (W).",
            r"Le kilowattheure (kWh).",
            r"Le volt (V).",
            r"Le joule (J).",
        ],
        "bonne": 0,
        "explication": r"""1. **La grandeur** : la puissance $P$ mesure la rapidité avec laquelle un appareil reçoit et convertit l’énergie électrique (figure).
2. **Son unité** : le watt (W) ; on utilise aussi le kilowatt, $1$ kW $= 1\,000$ W.
3. **Les autres unités** : le volt est l’unité de la tension ; le joule et le kilowattheure sont des unités d’énergie.

::: resultat
La puissance s’exprime en watts (W).
:::

::: attention Erreur fréquente
Confondre le kilowatt (kW), unité de puissance, et le kilowattheure (kWh), unité d’énergie.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Puissance ou énergie ?",
        "partie": _P[0],
        "enonce": r"Affirmation : « Un four de $3{,}4$ kW consomme $3{,}4$ kWh à chaque cuisson, quelle que soit sa durée. »",
        "reponse": False,
        "explication": r"""1. **Ce qu’indique le four** : $3{,}4$ kW est sa puissance, pas une énergie (figure).
2. **L’énergie** : elle dépend aussi de la durée de fonctionnement, $E = P \times t$.
3. **Des exemples** : en $30$ min, $E = 3{,}4 \times 0{,}5 = 1{,}7$ kWh ; en $1$ h $30$ min, $E = 3{,}4 \times 1{,}5 = 5{,}1$ kWh ; l’affirmation est fausse.

::: resultat
Faux : $3{,}4$ kW est une puissance ; l’énergie consommée dépend de la durée de la cuisson.
:::

::: attention Erreur fréquente
Confondre W et Wh : le kilowatt mesure une puissance, le kilowattheure une énergie ; on ne passe de l’un à l’autre qu’en multipliant par une durée.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "L’intensité d’une cafetière",
        "partie": _P[1],
        "enonce": r"Une cafetière de $1\,380$ W fonctionne sous $230$ V. Calculer l’intensité du courant qui la traverse, en A.",
        "nature": "nombre",
        "reponses": ["6"],
        "acceptees": ["6"],
        "refusees": ["317400", "0,17", "1,38"],
        "placeholder": "intensité en A",
        "explication": r"""1. **La relation** : $P = U \times I$, donc $I = \dfrac{P}{U}$ (figure).
2. **Les unités** : $P = 1\,380$ W et $U = 230$ V, déjà en watts et en volts.
3. **Calculer** : $I = 1\,380 \div 230 = 6$ A.

::: resultat
L’intensité vaut $6$ A.
:::

::: attention Erreur fréquente
Multiplier la puissance par la tension ($1\,380 \times 230$) : pour trouver l’intensité, on divise la puissance par la tension.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Comparer des puissances",
        "partie": _P[0],
        "enonce": r"Ranger ces puissances de la plus petite à la plus grande : $0{,}65$ kW ; $1\,350$ W ; $85$ W ; $0{,}07$ kW.",
        "etapes": [r"0,07 kW", r"85 W", r"0,65 kW", r"1 350 W"],
        "explication": r"""1. **Une seule unité** : tout convertir en watts, avec $1$ kW $= 1\,000$ W (figure).
2. **Convertir** : $0{,}65$ kW $= 650$ W et $0{,}07$ kW $= 70$ W.
3. **Ranger** : $70 < 85 < 650 < 1\,350$.

::: resultat
$0{,}07$ kW, $85$ W, $0{,}65$ kW, $1\,350$ W.
:::

::: attention Erreur fréquente
Comparer les nombres sans regarder l’unité : $0{,}07$ kW semble minuscule, mais il vaut $70$ W, à peine moins que $85$ W.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le disjoncteur va-t-il couper ?",
        "partie": _P[1],
        "enonce": r"Sur un circuit de prises protégé par un disjoncteur de $16$ A, Inès branche en même temps un radiateur soufflant de $1\,750$ W et un fer à repasser de $2\,100$ W (figure). Cocher les affirmations justes.",
        "figure": "a5_enonce",
        "choix": [
            r"L’intensité totale dans le circuit vaut environ $16{,}7$ A.",
            r"Le disjoncteur ne coupe pas, car chaque appareil demande moins de $16$ A.",
            r"Les puissances ne s’additionnent pas : seule la plus grande compte.",
            r"Le disjoncteur coupe le courant.",
            r"Avec le radiateur seul, l’intensité serait d’environ $7{,}6$ A.",
        ],
        "bonnes": [0, 3, 4],
        "explication": r"""1. **Chaque appareil** : $I = \dfrac{P}{U}$ ; le radiateur demande $1\,750 \div 230 \approx 7{,}6$ A et le fer $2\,100 \div 230 \approx 9{,}1$ A (figure).
2. **Le circuit** : les appareils sont en dérivation, les intensités s’additionnent : $I \approx 7{,}6 + 9{,}1 = 16{,}7$ A. On trouve le même résultat avec la puissance totale : $3\,850 \div 230 \approx 16{,}7$ A.
3. **Le disjoncteur** : $16{,}7$ A $> 16$ A : il coupe le courant, même si chaque appareil seul demande moins de $16$ A.

::: resultat
Vraies : l’intensité totale vaut environ $16{,}7$ A ; le disjoncteur coupe le courant ; avec le radiateur seul, l’intensité serait d’environ $7{,}6$ A.
:::

::: attention Erreur fréquente
Comparer au calibre l’intensité d’un seul appareil : c’est l’intensité totale du circuit, somme de celles des appareils branchés, qui compte.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : l'énergie, le compteur et la facture
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La relation de l’énergie",
        "partie": _P[2],
        "enonce": r"Quelle relation donne l’énergie $E$ reçue par un appareil de puissance $P$ qui fonctionne pendant une durée $t$ ?",
        "choix": [
            r"$E = P \times t$",
            r"$E = \dfrac{P}{t}$",
            r"$E = P + t$",
            r"$E = \dfrac{t}{P}$",
        ],
        "bonne": 0,
        "explication": r"""1. **Ce que mesure l’énergie** : la quantité d’énergie électrique reçue par l’appareil pendant son fonctionnement (figure).
2. **La relation** : $E = P \times t$ ; plus l’appareil est puissant, ou plus il fonctionne longtemps, plus il reçoit d’énergie.
3. **Les unités** : $P$ en W et $t$ en s donnent des joules ; $P$ en kW et $t$ en h donnent des kilowattheures.

::: resultat
$E = P \times t$.
:::

::: attention Erreur fréquente
Diviser la puissance par la durée : l’énergie augmente avec la durée de fonctionnement, c’est donc un produit.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "La box et le four",
        "partie": _P[2],
        "enonce": r"Affirmation : « Une box internet de $11$ W allumée $24$ h consomme plus d’énergie qu’un four de $2{,}7$ kW utilisé $5$ min. »",
        "reponse": True,
        "explication": r"""1. **La box** : $E = 11 \times 24 = 264$ Wh (figure).
2. **Le four** : $2{,}7$ kW $= 2\,700$ W et $5$ min $= \dfrac{5}{60}$ h ; $E = 2\,700 \times \dfrac{5}{60} = 225$ Wh.
3. **Comparer** : $264$ Wh $> 225$ Wh ; la box, peu puissante mais allumée longtemps, consomme plus : l’affirmation est vraie.

::: resultat
Vrai : $264$ Wh pour la box, $225$ Wh pour le four.
:::

::: attention Erreur fréquente
Comparer les puissances au lieu des énergies : l’énergie dépend de la puissance et de la durée de fonctionnement.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le chauffe-eau",
        "partie": _P[2],
        "enonce": r"Un chauffe-eau de $2{,}8$ kW fonctionne $3$ h $30$ min. Calculer l’énergie qu’il reçoit, en kWh.",
        "nature": "nombre",
        "reponses": ["9,8"],
        "acceptees": ["9,8"],
        "refusees": ["9,24", "84", "9800"],
        "placeholder": "énergie en kWh",
        "explication": r"""1. **La durée en heures** : $30$ min $= \dfrac{30}{60}$ h $= 0{,}5$ h, donc $3$ h $30$ min $= 3{,}5$ h (figure).
2. **La relation** : $E = P \times t$, avec $P$ en kW et $t$ en h pour une énergie en kWh.
3. **Calculer** : $E = 2{,}8 \times 3{,}5 = 9{,}8$ kWh.

::: resultat
Le chauffe-eau reçoit $9{,}8$ kWh.
:::

::: attention Erreur fréquente
Écrire $3$ h $30$ min $= 3{,}30$ h ($2{,}8 \times 3{,}3 = 9{,}24$) : une demi-heure vaut $0{,}5$ h, pas $0{,}30$ h.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Quatre appareils, quatre énergies",
        "partie": _P[2],
        "enonce": r"Associer chaque appareil à l’énergie qu’il reçoit.",
        "gauche": [
            r"Un ventilateur de $35$ W pendant $8$ h",
            r"Une plaque de cuisson de $2{,}1$ kW pendant $20$ min",
            r"Un gaufrier de $850$ W pendant $240$ s",
            r"Un déshumidificateur de $750$ W pendant $1$ h $30$ min",
        ],
        "droite": [r"$280$ Wh", r"$0{,}7$ kWh", r"$204\,000$ J", r"$1{,}125$ kWh"],
        "explication": r"""1. **Choisir les unités** : W et h donnent des Wh ; kW et h donnent des kWh ; W et s donnent des joules (figure).
2. **Convertir les durées** : $20$ min $= \dfrac{20}{60}$ h ; $1$ h $30$ min $= 1{,}5$ h ; $750$ W $= 0{,}75$ kW.
3. **Calculer** : $35 \times 8 = 280$ Wh ; $2{,}1 \times \dfrac{20}{60} = 0{,}7$ kWh ; $850 \times 240 = 204\,000$ J ; $0{,}75 \times 1{,}5 = 1{,}125$ kWh.

::: resultat
Ventilateur : $280$ Wh ; plaque : $0{,}7$ kWh ; gaufrier : $204\,000$ J ; déshumidificateur : $1{,}125$ kWh.
:::

::: attention Erreur fréquente
Multiplier par des minutes sans les convertir : $2{,}1 \times 20 = 42$ n’est pas une énergie en kWh ; la durée doit être en heures (ou en secondes pour des joules).
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Les relevés du compteur",
        "partie": _P[3],
        "enonce": r"La famille de Lou relève son compteur électrique le $1^{\text{er}}$ mars et le $1^{\text{er}}$ avril (figure). Le kilowattheure coûte $0{,}25$ €. Cocher les affirmations justes.",
        "figure": "b5_enonce",
        "choix": [
            r"Le compteur mesure la puissance des appareils branchés.",
            r"En mars, la famille a consommé $359$ kWh.",
            r"Programmer le lave-linge en heures creuses diminue l’énergie consommée.",
            r"La consommation de mars coûte environ $90$ €.",
            r"Un radiateur de $1{,}4$ kW utilisé $5$ h par jour pendant les $31$ jours de mars consomme $217$ kWh, plus de la moitié de cette consommation.",
        ],
        "bonnes": [1, 3, 4],
        "explication": r"""1. **Le compteur** : il mesure l’énergie consommée, en kWh ; la différence de deux relevés donne l’énergie consommée entre ces dates : $18\,706 - 18\,347 = 359$ kWh (figure).
2. **Le coût** : $359 \times 0{,}25 = 89{,}75$ €, environ $90$ €. Les heures creuses baissent le prix du kWh, pas l’énergie consommée.
3. **Le radiateur** : $E = 1{,}4 \times 5 \times 31 = 217$ kWh, plus que $359 \div 2 \approx 179{,}5$ kWh : plus de la moitié de la consommation.

::: resultat
Vraies : en mars, la famille a consommé $359$ kWh ; cela coûte environ $90$ € ; le radiateur consomme $217$ kWh, plus de la moitié de cette consommation.
:::

::: attention Erreur fréquente
Croire que le compteur mesure une puissance : il cumule l’énergie consommée, en kilowattheures, et c’est cette énergie que l’on paie.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : économiser, bien choisir ses unités
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Deux façons d’économiser",
        "partie": _P[4],
        "enonce": r"Pour un même service rendu, comment économiser l’énergie électrique ?",
        "choix": [
            r"Utiliser un appareil moins puissant, ou le faire fonctionner moins longtemps.",
            r"Laisser les appareils en veille plutôt que les éteindre.",
            r"Choisir toujours l’appareil le plus puissant.",
            r"Brancher les appareils sur une multiprise.",
        ],
        "bonne": 0,
        "explication": r"""1. **La relation** : $E = P \times t$ (figure).
2. **Deux leviers** : diminuer la puissance $P$, par exemple avec des lampes à DEL, ou diminuer la durée $t$, en éteignant les appareils inutiles.
3. **Les autres propositions** : la veille consomme encore ; un appareil plus puissant consomme plus pour la même durée ; une multiprise ne change rien à l’énergie consommée.

::: resultat
Utiliser un appareil moins puissant ou le faire fonctionner moins longtemps.
:::

::: attention Erreur fréquente
Penser qu’un appareil en veille ne consomme rien : sa puissance est faible, mais il consomme jour et nuit.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Remplacer une lampe halogène",
        "partie": _P[4],
        "enonce": r"Une lampe halogène de $42$ W est remplacée par une lampe à DEL de $7$ W, qui éclaire autant. Chacune est allumée $3$ h par jour. Calculer l’énergie économisée en $30$ jours, en kWh.",
        "nature": "nombre",
        "reponses": ["3,15"],
        "acceptees": ["3,15"],
        "refusees": ["3150", "3,78", "0,105"],
        "placeholder": "énergie en kWh",
        "explication": r"""1. **Chaque lampe** : en $30$ jours, elle fonctionne $3 \times 30 = 90$ h ; halogène : $42 \times 90 = 3\,780$ Wh ; DEL : $7 \times 90 = 630$ Wh (figure).
2. **L’économie** : $3\,780 - 630 = 3\,150$ Wh.
3. **En kWh** : $3\,150$ Wh $= 3{,}15$ kWh.

::: resultat
L’économie est de $3{,}15$ kWh en $30$ jours.
:::

::: attention Erreur fréquente
Répondre la consommation de la lampe halogène ($3{,}78$ kWh) au lieu de la différence, ou oublier de convertir les Wh en kWh.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Une imprimante en veille",
        "partie": _P[4],
        "enonce": r"Affirmation : « Une imprimante laissée en veille toute l’année, avec une puissance de $2$ W, consomme moins de $10$ kWh par an. »",
        "reponse": False,
        "explication": r"""1. **La durée** : une année compte $24 \times 365 = 8\,760$ h (figure).
2. **L’énergie** : $E = 2 \times 8\,760 = 17\,520$ Wh, soit environ $17{,}5$ kWh.
3. **Comparer** : $17{,}5$ kWh $> 10$ kWh ; l’affirmation est fausse.

::: resultat
Faux : la veille consomme environ $17{,}5$ kWh par an.
:::

::: attention Erreur fréquente
Négliger les petites puissances : $2$ W semble peu, mais jour et nuit pendant un an, l’énergie consommée n’est pas négligeable.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Obtenir des joules",
        "partie": _P[5],
        "enonce": r"Dans $E = P \times t$, quelles unités faut-il utiliser pour obtenir directement une énergie en joules ?",
        "choix": [
            r"$P$ en watts et $t$ en secondes.",
            r"$P$ en kilowatts et $t$ en heures.",
            r"$P$ en watts et $t$ en heures.",
            r"$P$ en kilowatts et $t$ en minutes.",
        ],
        "bonne": 0,
        "explication": r"""1. **Le joule** : c’est l’unité légale de l’énergie ; il correspond aux unités légales de la puissance (le watt) et de la durée (la seconde) (figure).
2. **Les autres associations** : W et h donnent des wattheures, kW et h des kilowattheures.
3. **Le lien** : $1$ Wh $= 3\,600$ J, car une heure dure $3\,600$ s.

::: resultat
$P$ en watts et $t$ en secondes.
:::

::: attention Erreur fréquente
Mélanger des kW et des secondes, ou des W et des heures, en croyant obtenir des joules : le résultat est faux d’un facteur $1\,000$ ou $3\,600$.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le four de douze minutes",
        "partie": _P[5],
        "enonce": r"Un four de $2\,400$ W fonctionne $12$ min. Cocher les calculs justes de l’énergie qu’il reçoit.",
        "choix": [
            r"$E = 2\,400 \times 720 = 1\,728\,000$ J",
            r"$E = 2\,400 \times 12 = 28\,800$ J",
            r"$E = 2{,}4 \times 0{,}2 = 0{,}48$ kWh",
            r"$E = 2{,}4 \times 0{,}12 = 0{,}288$ kWh",
            r"$0{,}48$ kWh $= 0{,}48 \times 3{,}6 \times 10^{6}$ J $= 1\,728\,000$ J",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Convertir la durée** : $12$ min $= 12 \times 60 = 720$ s, et $12$ min $= \dfrac{12}{60}$ h $= 0{,}2$ h (figure).
2. **En joules** : $E = 2\,400 \times 720 = 1\,728\,000$ J ; multiplier par $12$ (des minutes) ne donne pas des joules.
3. **En kWh** : $E = 2{,}4 \times 0{,}2 = 0{,}48$ kWh, et non $2{,}4 \times 0{,}12$ ; on vérifie que $0{,}48 \times 3{,}6 \times 10^{6} = 1\,728\,000$ J.

::: resultat
Vraies : $E = 2\,400 \times 720 = 1\,728\,000$ J ; $E = 2{,}4 \times 0{,}2 = 0{,}48$ kWh ; $0{,}48$ kWh $= 1\,728\,000$ J.
:::

::: attention Erreur fréquente
Écrire $12$ min $= 0{,}12$ h, ou multiplier des watts par des minutes : on convertit d’abord la durée en secondes ou en heures.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "La puissance et l’intensité",
        "intro": "Unité de puissance, puissance ou énergie, plaque signalétique, calcul d’une intensité, choix et rôle du disjoncteur.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "L’énergie, le compteur et la facture",
        "intro": "La relation E = P × t, conversions des durées, Wh, kWh et joules, relevés du compteur et coût d’une consommation.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Économiser l’énergie et choisir ses unités",
        "intro": "Agir sur la puissance ou la durée, lampes à DEL, veilles, joules, wattheures et kilowattheures.",
        "duree": 8,
        "parties": _P[4:6],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
