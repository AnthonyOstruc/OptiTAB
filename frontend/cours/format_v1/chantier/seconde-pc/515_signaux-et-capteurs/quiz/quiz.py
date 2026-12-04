# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Signaux et capteurs » (physique-chimie Seconde, notion 515).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py.
Parties = les quatre sections du cours ; quiz _P[0:2] (mesures, lois des circuits), _P[2:3] (caractéristique),
_P[3:4] (capteurs).
Données différentes du cours, des exercices et de la fiche : moteur de ventilateur ; 0,085 A = 85 mA ; nœud à
0,84 A, 0,26 A et 0,35 A (0,23 A) ; maille G, moteur, lampe, R à 7,5 V, 4,1 V, 2,1 V (1,3 V) ; caractéristiques (a),
(b), (c) ; 330 Ω et 21 mA (6,9 V) ; droite de 1,5 kΩ lue à 6 mA et 9 V ; pile de 8,0 V et R = 18 Ω (0,40 A ; 7,2 V) ;
lampe de bureau ; congélateur à −18 °C et cuisine à 23 °C ; thermomètre de bain pour bébé, CTN de 22 kΩ et B = 3 800 K
(13,4 kΩ → 37 °C ; seuils 12,9 et 14,5 kΩ ; R = 15.0) ; sonde d'humidité d'un pot de fleurs.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_515", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 515,
    "titre": "Signaux et capteurs",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : mesures, loi des nœuds et loi des mailles
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Mesurer le courant d'un moteur",
        "partie": _P[0],
        "enonce": r"Pour mesurer l'intensité du courant qui traverse le moteur d'un ventilateur de bureau, on utilise un ampèremètre. Il faut le brancher :",
        "choix": [
            "en série avec le moteur, le courant entrant par la borne A (ou mA)",
            "en dérivation aux bornes du moteur",
            "en série avec le moteur, le courant entrant par la borne COM",
            "en dérivation aux bornes du générateur",
        ],
        "bonne": 0,
        "explication": r"""1. **En série** : l'ampèremètre mesure le courant qui le traverse ; on ouvre le circuit et on l'insère sur le même fil que le moteur (figure).
2. **Le sens de branchement** : le courant doit entrer par la borne A (ou mA) et ressortir par la borne COM ; branché à l'envers, l'appareil affiche une valeur négative.
3. **Pourquoi pas en dérivation** : l'ampèremètre a une résistance presque nulle ; en dérivation, il créerait un court-circuit.

::: resultat
En série avec le moteur, le courant entrant par la borne A (ou mA).
:::

::: attention Erreur fréquente
Brancher l'ampèremètre comme un voltmètre, en dérivation : on crée un court-circuit, l'intensité devient très grande et l'appareil peut être détruit.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Convertir une intensité",
        "partie": _P[0],
        "enonce": r"Un ampèremètre affiche $0{,}085$ A. Cette intensité vaut $8{,}5$ mA.",
        "reponse": False,
        "explication": r"""1. **La conversion** : $1$ A $= 1\,000$ mA (figure).
2. **Calculer** : $0{,}085$ A $= 0{,}085 \times 1\,000$ mA $= 85$ mA.
3. **Conclure** : l'affirmation est fausse ; $8{,}5$ mA ne vaut que $0{,}0085$ A, dix fois moins que la mesure.

::: resultat
Faux : $0{,}085$ A $= 85$ mA.
:::

::: attention Erreur fréquente
Décaler la virgule d'un seul rang : passer des ampères aux milliampères, c'est multiplier par $1\,000$, donc décaler la virgule de trois rangs vers la droite.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La loi des nœuds",
        "partie": _P[1],
        "enonce": r"Un courant de $0{,}84$ A arrive au nœud N (figure) ; il repart dans trois branches. Dans deux d'entre elles, on mesure $0{,}26$ A et $0{,}35$ A. Calculer l'intensité $I_3$ du courant dans la troisième branche, en ampères.",
        "figure": "a3_enonce",
        "nature": "nombre",
        "reponses": ["0,23"],
        "acceptees": ["0,23", "0,230"],
        "refusees": ["1,45", "0,58", "0,49"],
        "tolerance": 0.005,
        "unite": "A",
        "placeholder": "I_3",
        "explication": r"""1. **La loi des nœuds** : la somme des intensités des courants qui arrivent en N est égale à la somme des intensités de ceux qui en repartent (figure).
2. **L'écrire** : $0{,}84 = 0{,}26 + 0{,}35 + I_3$.
3. **Calculer** : $I_3 = 0{,}84 - 0{,}26 - 0{,}35 = 0{,}23$ A.

::: resultat
$I_3 = 0{,}23$ A.
:::

::: attention Erreur fréquente
Additionner toutes les intensités ($1{,}45$ A), ou ne retirer qu'une seule des deux mesures : le courant qui arrive se partage entre les trois branches qui repartent.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Le vocabulaire des circuits",
        "partie": _P[1],
        "enonce": r"Associer chaque élément d'un circuit électrique à sa propriété.",
        "gauche": [
            "un nœud",
            "une maille",
            "deux dipôles en série",
            "deux dipôles en dérivation",
        ],
        "droite": [
            "un point relié à au moins trois fils",
            "un chemin fermé du circuit",
            "ils sont traversés par le même courant",
            "ils ont la même tension à leurs bornes",
        ],
        "explication": r"""1. **Nœud et maille** : un nœud est un point relié à au moins trois fils ; une maille est un chemin fermé du circuit, qui revient à son point de départ (figure).
2. **En série** : sans nœud entre eux, deux dipôles sont traversés par le même courant.
3. **En dérivation** : branchés entre les deux mêmes nœuds, deux dipôles ont la même tension à leurs bornes.

::: resultat
Nœud : un point relié à au moins trois fils ; maille : un chemin fermé ; en série : le même courant ; en dérivation : la même tension.
:::

::: attention Erreur fréquente
Inverser série et dérivation : en série, c'est le courant qui est le même ; en dérivation, c'est la tension.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Une maille à quatre dipôles",
        "partie": _P[1],
        "enonce": r"Un générateur alimente un moteur, une lampe et un conducteur ohmique, branchés en série (figure). On mesure $U_G = 7{,}5$ V, $U_M = 4{,}1$ V et $U_L = 2{,}1$ V. Cocher les affirmations vraies.",
        "figure": "a5_enonce",
        "choix": [
            "Le moteur, la lampe et le conducteur ohmique sont traversés par le même courant.",
            r"La tension aux bornes du conducteur ohmique vaut $U_R = 1{,}3$ V.",
            r"La loi des mailles s'écrit $U_G + U_M + U_L + U_R = 0$.",
            r"En parcourant la maille dans l'autre sens, on trouverait $U_R = -1{,}3$ V.",
            r"Les tensions vérifient $U_G = U_M + U_L + U_R$.",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **Le circuit** : une seule maille, sans nœud : le même courant traverse les quatre dipôles (vrai) (figure).
2. **La loi des mailles** : dans le sens du courant, $U_G$ compte positivement, les trois autres tensions négativement : $U_G - U_M - U_L - U_R = 0$, soit $U_G = U_M + U_L + U_R$ (vrai) ; tout additionner est faux.
3. **Calculer** : $U_R = 7{,}5 - 4{,}1 - 2{,}1 = 1{,}3$ V (vrai). Dans l'autre sens, tous les signes changent, mais on obtient la même tension, $1{,}3$ V (faux).

::: resultat
Vraies : le moteur, la lampe et le conducteur ohmique sont traversés par le même courant ; $U_R = 1{,}3$ V ; $U_G = U_M + U_L + U_R$.
:::

::: attention Erreur fréquente
Additionner toutes les tensions sans regarder le sens des flèches : la loi des mailles est une somme algébrique, avec des signes.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : caractéristique d'un dipôle et loi d'Ohm
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Reconnaître un conducteur ohmique",
        "partie": _P[2],
        "enonce": r"La figure donne les caractéristiques $U = f(I)$ de trois dipôles, notées (a), (b) et (c). Laquelle est celle d'un conducteur ohmique ?",
        "figure": "b1_enonce",
        "choix": [
            "la caractéristique (b) : une droite qui passe par l'origine",
            "la caractéristique (a) : une droite qui ne passe pas par l'origine",
            "la caractéristique (c) : une courbe qui passe par l'origine",
            "aucune : un conducteur ohmique n'a pas de caractéristique",
        ],
        "bonne": 0,
        "explication": r"""1. **La loi d'Ohm** : pour un conducteur ohmique, $U = R \times I$ ; sa caractéristique est une droite qui passe par l'origine : c'est (b) (figure).
2. **La droite (a)** : elle ne passe pas par l'origine et $U$ diminue quand $I$ augmente : c'est la caractéristique d'une pile.
3. **La courbe (c)** : elle passe par l'origine, mais ce n'est pas une droite : c'est celle d'une lampe, dont la résistance change avec le courant.

::: resultat
La caractéristique (b) : une droite qui passe par l'origine.
:::

::: attention Erreur fréquente
Retenir toutes les droites : une droite qui ne passe pas par l'origine, comme celle d'une pile, ne suit pas la loi d'Ohm.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Appliquer la loi d'Ohm",
        "partie": _P[2],
        "enonce": r"Un conducteur ohmique de résistance $330\ \Omega$ est traversé par un courant de $21$ mA. La tension à ses bornes vaut environ $6{,}9$ V.",
        "reponse": True,
        "explication": r"""1. **Les unités** : $R$ en ohms et $I$ en ampères donnent $U$ en volts ; $21$ mA $= 0{,}021$ A (figure).
2. **La loi d'Ohm** : $U = R \times I = 330 \times 0{,}021 = 6{,}93$ V.
3. **Conclure** : $6{,}93$ V, soit environ $6{,}9$ V : l'affirmation est vraie.

::: resultat
Vrai : $U = 330 \times 0{,}021 \approx 6{,}9$ V.
:::

::: attention Erreur fréquente
Calculer $330 \times 21$ avec l'intensité en milliampères : on trouve $6\,930$, mille fois trop.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Résistance lue sur une caractéristique",
        "partie": _P[2],
        "enonce": r"La figure donne la caractéristique d'un conducteur ohmique. Déterminer sa résistance $R$, en ohms.",
        "figure": "b3_enonce",
        "nature": "nombre",
        "reponses": ["1500"],
        "acceptees": ["1500", "1 500"],
        "refusees": ["1,5", "0,67", "9"],
        "tolerance": 50,
        "unite": "Ω",
        "placeholder": "R",
        "explication": r"""1. **Choisir un point de la droite** : loin de l'origine et sur un croisement du quadrillage : $I = 6$ mA et $U = 9$ V (figure).
2. **Convertir** : $I = 6$ mA $= 0{,}006$ A.
3. **Calculer** : $R = \dfrac{U}{I} = \dfrac{9}{0{,}006} = 1\,500\ \Omega$.

::: resultat
$R = 1\,500\ \Omega$, soit $1{,}5$ k$\Omega$.
:::

::: attention Erreur fréquente
Diviser par l'intensité laissée en milliampères : $\dfrac{9}{6} = 1{,}5$ donne la résistance en kilohms, pas en ohms.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Tracer une caractéristique",
        "partie": _P[2],
        "enonce": r"Ranger dans l'ordre les étapes pour déterminer la résistance d'un conducteur ohmique à partir de sa caractéristique.",
        "etapes": [
            "brancher l'ampèremètre en série et le voltmètre en dérivation",
            r"faire varier la tension du générateur et relever plusieurs couples $(I ; U)$",
            r"placer les points, $I$ en abscisse et $U$ en ordonnée",
            "tracer la droite qui passe par l'origine et au plus près des points",
            r"calculer la pente de la droite : c'est la résistance $R$",
        ],
        "explication": r"""1. **Mesurer** : on branche les deux appareils, puis on relève plusieurs couples $(I ; U)$ en faisant varier le réglage du générateur (figure).
2. **Tracer** : on place les points, puis une seule droite moyenne, qui passe par l'origine pour un conducteur ohmique.
3. **Exploiter** : la pente $\dfrac{\Delta U}{\Delta I}$ de cette droite est la résistance $R$.

::: resultat
Brancher les appareils → relever les couples $(I ; U)$ → placer les points → tracer la droite → calculer la pente.
:::

::: attention Erreur fréquente
Relier les points un à un par une ligne brisée : chaque mesure a une incertitude ; on trace une seule droite, au plus près de tous les points.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le point de fonctionnement",
        "partie": _P[2],
        "enonce": r"Un conducteur ohmique est branché aux bornes d'une pile. La figure donne, dans le même repère, la caractéristique de la pile et celle du conducteur ohmique. Cocher les affirmations vraies.",
        "figure": "b5_enonce",
        "choix": [
            "Le point de fonctionnement est l'intersection des deux caractéristiques.",
            r"Au point de fonctionnement, on lit $I \approx 0{,}40$ A et $U \approx 7{,}2$ V.",
            "La caractéristique de la pile passe par l'origine.",
            r"La résistance du conducteur ohmique vaut $18\ \Omega$.",
            r"La tension aux bornes du conducteur ohmique vaut $8{,}0$ V.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Le point de fonctionnement** : la pile et le conducteur ohmique ont la même tension et le même courant : c'est le point commun aux deux caractéristiques (vrai) (figure).
2. **Lire** : à l'intersection, $I \approx 0{,}40$ A et $U \approx 7{,}2$ V (vrai). La droite de la pile coupe l'axe vertical à $8{,}0$ V, pas à l'origine (faux) ; $8{,}0$ V est la tension de la pile quand aucun courant ne passe, pas celle du conducteur ohmique (faux).
3. **La résistance** : $R = \dfrac{U}{I} = \dfrac{7{,}2}{0{,}40} = 18\ \Omega$ (vrai).

::: resultat
Vraies : le point de fonctionnement est l'intersection des deux caractéristiques ; on y lit $I \approx 0{,}40$ A et $U \approx 7{,}2$ V ; $R = 18\ \Omega$.
:::

::: attention Erreur fréquente
Prendre la tension de la pile sans courant, $8{,}0$ V, comme tension de fonctionnement : dès que le courant passe, la tension aux bornes de la pile diminue.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : les capteurs
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La photorésistance",
        "partie": _P[3],
        "enonce": r"Une photorésistance est posée sur un bureau. On allume la lampe de bureau placée au-dessus d'elle. Sa résistance :",
        "choix": [
            "diminue, car l'éclairement augmente",
            "augmente, car l'éclairement augmente",
            "ne change pas : seule la température agit sur une résistance",
            "s'annule : le courant passe alors sans aucune résistance",
        ],
        "bonne": 0,
        "explication": r"""1. **Le capteur** : une photorésistance est un capteur résistif ; sa résistance dépend de l'éclairement qu'elle reçoit (figure).
2. **Le sens de variation** : plus elle reçoit de lumière, plus sa résistance est faible.
3. **Conclure** : la lampe allumée augmente l'éclairement ; la résistance diminue, sans jamais devenir nulle.

::: resultat
Sa résistance diminue, car l'éclairement augmente.
:::

::: attention Erreur fréquente
Croire que plus de lumière donne plus de résistance : c'est l'inverse, la lumière rend la photorésistance plus conductrice.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Une thermistance au froid",
        "partie": _P[3],
        "enonce": r"Une thermistance CTN est placée dans un congélateur à $-18$ °C, puis dans une cuisine à $23$ °C. Sa résistance est plus faible dans le congélateur.",
        "reponse": False,
        "explication": r"""1. **Une CTN** : sa résistance diminue quand la température augmente, et augmente quand la température baisse (figure).
2. **Comparer** : $-18$ °C est bien plus froid que $23$ °C ; la résistance est donc plus grande dans le congélateur.
3. **Un ordre de grandeur** : pour la thermistance de la figure, environ $190$ k$\Omega$ au congélateur, contre $24$ k$\Omega$ dans la cuisine.

::: resultat
Faux : la résistance est plus grande dans le congélateur.
:::

::: attention Erreur fréquente
Penser que « froid » veut dire « résistance faible » : pour une CTN, la résistance varie en sens inverse de la température.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Lire une courbe d'étalonnage",
        "partie": _P[3],
        "enonce": r"Un thermomètre de bain pour bébé contient une thermistance CTN, dont la courbe d'étalonnage est donnée (figure). Dans l'eau du bain, sa résistance vaut $13{,}4$ k$\Omega$. Déterminer la température de l'eau, en degrés Celsius.",
        "figure": "c3_enonce",
        "nature": "nombre",
        "reponses": ["37"],
        "acceptees": ["37", "37,0"],
        "refusees": ["13,4"],
        "tolerance": 0.6,
        "unite": "°C",
        "placeholder": "θ",
        "explication": r"""1. **Partir de la mesure** : on place $13{,}4$ k$\Omega$ sur l'axe vertical, celui des résistances (figure).
2. **Rejoindre la courbe** : on trace l'horizontale jusqu'à la courbe, puis la verticale jusqu'à l'axe des températures.
3. **Lire** : $\theta \approx 37$ °C, la bonne température pour le bain d'un bébé.

::: resultat
$\theta \approx 37$ °C.
:::

::: attention Erreur fréquente
Recopier la résistance comme une température : la courbe d'étalonnage sert justement à passer de la résistance mesurée à la température.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Étalonner une sonde d'humidité",
        "partie": _P[3],
        "enonce": r"La résistance d'une sonde plantée dans la terre d'un pot de fleurs dépend de l'humidité de la terre. Ranger dans l'ordre les étapes de son étalonnage, puis de son utilisation.",
        "etapes": [
            "préparer des échantillons de terre d'humidité connue",
            "mesurer la résistance de la sonde dans chaque échantillon",
            "tracer la courbe d'étalonnage : la résistance en fonction de l'humidité",
            "planter la sonde dans le pot et mesurer sa résistance",
            "lire l'humidité de la terre sur la courbe d'étalonnage",
        ],
        "explication": r"""1. **Étalonner** : on mesure la résistance de la sonde dans des conditions connues, des échantillons d'humidité connue (figure).
2. **Tracer** : la courbe d'étalonnage associe une humidité à chaque résistance.
3. **Utiliser** : dans le pot, on mesure la résistance, puis on lit l'humidité sur la courbe.

::: resultat
Échantillons connus → résistances mesurées → courbe d'étalonnage → mesure dans le pot → lecture de l'humidité.
:::

::: attention Erreur fréquente
Utiliser le capteur avant de l'avoir étalonné : sans courbe d'étalonnage, une résistance ne dit rien de l'humidité.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le programme du thermomètre de bain",
        "partie": _P[3],
        "enonce": r"""Un thermomètre de bain pour bébé mesure la résistance $R$ d'une thermistance CTN : $12{,}9$ k$\Omega$ correspond à environ $38$ °C et $14{,}5$ k$\Omega$ à environ $35$ °C. Son microcontrôleur exécute le programme suivant.

```python
R = 15.0  # résistance (kΩ)
if R < 12.9:
    print("trop chaud")
elif R > 14.5:
    print("trop froid")
else:
    print("bain prêt")
```

Cocher les affirmations vraies.""",
        "choix": [
            "Avec R = 15.0, le programme affiche « trop froid ».",
            "Une résistance plus petite correspond à une eau plus chaude.",
            r"Le programme déclare le bain prêt entre environ $35$ °C et $38$ °C.",
            "Le programme mesure directement la température de l'eau.",
            "Si l'on ajoute de l'eau chaude, la résistance de la thermistance augmente.",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Exécuter** : $15{,}0$ n'est pas inférieur à $12{,}9$, mais il est supérieur à $14{,}5$ : le programme affiche « trop froid » (vrai) (figure).
2. **La CTN** : sa résistance diminue quand la température augmente : une résistance plus petite correspond à une eau plus chaude (vrai) ; ajouter de l'eau chaude fait donc diminuer la résistance (faux).
3. **Les seuils** : entre $12{,}9$ et $14{,}5$ k$\Omega$, c'est-à-dire entre $38$ °C et $35$ °C, le programme affiche « bain prêt » (vrai) ; il ne connaît que la résistance, la température vient de l'étalonnage (faux).

::: resultat
Vraies : avec R = 15.0, le programme affiche « trop froid » ; une résistance plus petite correspond à une eau plus chaude ; le bain est déclaré prêt entre environ $35$ °C et $38$ °C.
:::

::: attention Erreur fréquente
Inverser les tests : pour une CTN, « trop chaud » correspond à une résistance trop petite, et non trop grande.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Mesures et lois des circuits",
        "intro": "Brancher un ampèremètre et un voltmètre, convertir une intensité, appliquer la loi des nœuds et la loi des mailles.",
        "duree": 7,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Caractéristique et loi d'Ohm",
        "intro": "Reconnaître la caractéristique d'un conducteur ohmique, appliquer la loi d'Ohm, lire une résistance et un point de fonctionnement.",
        "duree": 8,
        "parties": _P[2:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Les capteurs",
        "intro": "Photorésistance et thermistance CTN, courbe d'étalonnage, chaîne de mesure et programme d'un microcontrôleur.",
        "duree": 7,
        "parties": _P[3:4],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
