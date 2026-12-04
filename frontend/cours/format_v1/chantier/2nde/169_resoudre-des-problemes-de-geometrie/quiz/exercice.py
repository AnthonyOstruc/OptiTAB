# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Résoudre des problèmes de géométrie » (notion 169).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Une tente a la forme d'un prisme droit de longueur 2,4 m ; sa face avant ABC est isocèle en A, de base BC = 1,6 m
et de hauteur AH = 1,5 m (H milieu de [BC]) : AB = 1,7 m (triplet 8-15-17), aire 1,2 m², volume 2,88 m³, angle
ABC ≈ 62°, distance de H au pan (AB) = 12/17 ≈ 0,71 m, barre horizontale à 0,9 m du sol de 0,64 m (et non 0,96),
porte rectangulaire d'aire maximale 0,6 m² pour une hauteur de 0,75 m, affirmations à trier.
Vérifications : verif_quiz.py.
"""

_I = "Projeté orthogonal et distance d’un point à une droite"
_II = "Le triangle rectangle"
_III = "Configurations utiles"
_IV = "Aires et volumes"
_V = "Problèmes d’optimisation"
_VI = "Démarche de résolution"
_VII = "Méthodes et erreurs fréquentes"

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la tente",
    "intro": "Une épreuve en 8 questions : Pythagore, aire et volume, angle, distance à une droite, Thalès, optimisation, affirmations à trier.",
    "duree": 30,
    "parties": [_I, _II, _III, _IV, _V, _VI, _VII],
    "contexte": r"""Une tente a la forme d'un prisme droit de longueur $2{,}4$ m, posé sur un sol horizontal. Sa face avant est le triangle $ABC$, isocèle en $A$, avec $BC = 1{,}6$ m ; le point $H$ est le milieu de $[BC]$ et la hauteur $AH$ mesure $1{,}5$ m (figure). Les pans de toile sont les rectangles $ABB'A'$ et $ACC'A'$.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "La largeur d'un pan de toile",
            "partie": _VI,
            "enonce": r"Combien mesure $AB$ ?",
            "choix": [r"$1{,}7$ m", r"$2{,}3$ m", r"$\sqrt{4{,}81} \approx 2{,}19$ m", r"$\sqrt{1{,}61} \approx 1{,}27$ m"],
            "bonne": 0,
            "explication": r"""1. **Repérer la configuration** : dans le triangle isocèle $ABC$, la hauteur $[AH]$ tombe au milieu de $[BC]$ ; le triangle $ABH$ est rectangle en $H$, avec $BH = \dfrac{1{,}6}{2} = 0{,}8$ m.
2. **Pythagore** : $AB^{2} = AH^{2} + BH^{2} = 1{,}5^{2} + 0{,}8^{2} = 2{,}25 + 0{,}64 = 2{,}89$.
3. **Racine** : $AB = \sqrt{2{,}89} = 1{,}7$ m (figure).

::: resultat
$AB = 1{,}7$ m.
:::

::: attention Erreur fréquente
Additionner les longueurs ($1{,}5 + 0{,}8 = 2{,}3$) au lieu des carrés, ou prendre $BC = 1{,}6$ au lieu de la moitié $BH = 0{,}8$ ($\sqrt{4{,}81}$).
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "L'aire de la face avant",
            "partie": _IV,
            "enonce": r"L'aire du triangle $ABC$ est égale à $1{,}2$ m².",
            "reponse": True,
            "explication": r"""1. **Formule** : $\mathcal{A} = \dfrac{\text{base} \times \text{hauteur}}{2}$, avec la base $[BC]$ et la hauteur $[AH]$ qui lui est perpendiculaire.
2. **Calcul** : $\mathcal{A} = \dfrac{1{,}6 \times 1{,}5}{2} = \dfrac{2{,}4}{2} = 1{,}2$ m² (figure).
3. **Contrôle** : c'est la moitié du rectangle de $1{,}6$ m sur $1{,}5$ m dans lequel le triangle s'inscrit.

::: resultat
Vrai : $\mathcal{A} = 1{,}2$ m².
:::

::: attention Erreur fréquente
Oublier de diviser par $2$ ($2{,}4$ m²), ou multiplier $BC$ par le côté oblique $AB$ au lieu de la hauteur $AH$.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Le volume de la tente",
            "partie": _IV,
            "enonce": r"Quel est le volume de la tente, en m³ ?",
            "nature": "nombre",
            "reponses": ["2,88"],
            "acceptees": ["2,88", "2.88"],
            "refusees": ["0,96", "5,76", "1,2", "3,84"],
            "tolerance": 0.001,
            "unite": "m³",
            "placeholder": "volume de la tente",
            "explication": r"""1. **Formule du prisme** : $V = \mathcal{B} \times h$, où $\mathcal{B}$ est l'aire de la base (la face avant triangulaire) et $h$ la longueur de la tente.
2. **Calcul** : $V = 1{,}2 \times 2{,}4 = 2{,}88$ m³.
3. **Ordre de grandeur** : un pavé de $1{,}6 \times 1{,}5 \times 2{,}4 = 5{,}76$ m³ contiendrait la tente, qui en occupe la moitié (figure).

::: resultat
$V = 2{,}88$ m³.
:::

::: attention Erreur fréquente
Prendre $\dfrac{1}{3} \times \mathcal{B} \times h$ ($0{,}96$ m³) : le tiers concerne les pyramides et les cônes, pas les prismes.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "L'inclinaison de la toile",
            "partie": _II,
            "enonce": r"Quelle est la mesure de l'angle $\widehat{ABC}$ entre la toile et le sol, en degrés, arrondie à l'unité ?",
            "nature": "nombre",
            "reponses": ["62"],
            "acceptees": ["62"],
            "refusees": ["28", "61", "1,875", "56"],
            "tolerance": 0,
            "unite": "°",
            "placeholder": "angle en degrés",
            "explication": r"""1. **Triangle rectangle** : dans $ABH$, rectangle en $H$, l'angle $\widehat{ABH}$ est celui de la toile avec le sol ; le côté opposé est $AH = 1{,}5$ et le côté adjacent $BH = 0{,}8$.
2. **Tangente** : $\tan\widehat{ABH} = \dfrac{1{,}5}{0{,}8} = 1{,}875$.
3. **Calculatrice** (mode degrés) : $\widehat{ABH} = \arctan(1{,}875) \approx 61{,}9°$, soit $62°$ à l'unité (figure).

::: resultat
$\widehat{ABC} \approx 62°$.
:::

::: attention Erreur fréquente
Inverser les côtés : $\dfrac{0{,}8}{1{,}5}$ donne $28°$, l'angle $\widehat{BAH}$ au sommet de la tente. Autre piège : donner $1{,}875$, la tangente, au lieu de l'angle.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "La distance du milieu du sol à la toile",
            "partie": _I,
            "enonce": r"$K$ est le projeté orthogonal de $H$ sur la droite $(AB)$ : la longueur $HK$ est la distance du point $H$ au pan de toile. Remettre dans l'ordre les étapes de son calcul.",
            "etapes": [
                r"Le triangle $ABH$ est rectangle en $H$ : son aire vaut $\dfrac{0{,}8 \times 1{,}5}{2} = 0{,}6$ m²",
                r"Avec la base $[AB]$ et la hauteur $[HK]$, cette aire vaut aussi $\dfrac{1{,}7 \times HK}{2}$",
                r"On en déduit $1{,}7 \times HK = 1{,}2$",
                r"Donc $HK = \dfrac{12}{17} \approx 0{,}71$ m",
            ],
            "explication": r"""1. **Première aire** : dans $ABH$, rectangle en $H$, les côtés de l'angle droit $[BH]$ et $[AH]$ sont base et hauteur : $\mathcal{A} = \dfrac{0{,}8 \times 1{,}5}{2} = 0{,}6$ m².
2. **Seconde aire** : $[HK]$ est la hauteur relative à l'hypoténuse $[AB]$, donc $\mathcal{A} = \dfrac{AB \times HK}{2} = \dfrac{1{,}7 \times HK}{2}$.
3. **Égalité** : $\dfrac{1{,}7 \times HK}{2} = 0{,}6$, d'où $1{,}7 \times HK = 1{,}2$ et $HK = \dfrac{1{,}2}{1{,}7} = \dfrac{12}{17} \approx 0{,}71$ m (figure).

::: resultat
$HK = \dfrac{12}{17} \approx 0{,}71$ m.
:::

::: attention Erreur fréquente
Prendre $HB = 0{,}8$ m ou $HA = 1{,}5$ m pour la distance de $H$ à $(AB)$ : la distance se mesure perpendiculairement à la toile, et elle est plus courte que ces deux segments.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "vf",
            "niveau": "Approfondissement",
            "theme": "Une barre horizontale",
            "partie": _III,
            "enonce": r"On fixe une barre horizontale $[DE]$ à $0{,}9$ m du sol, avec $D$ sur $[AB]$ et $E$ sur $[AC]$. Affirmation : la barre mesure $0{,}96$ m.",
            "reponse": False,
            "explication": r"""1. **Distance au sommet** : la barre coupe la hauteur $[AH]$ en $M$, avec $HM = 0{,}9$ m ; donc $AM = 1{,}5 - 0{,}9 = 0{,}6$ m.
2. **Thalès** : la barre est horizontale, donc $(DE) \parallel (BC)$ et $\dfrac{DE}{BC} = \dfrac{AM}{AH} = \dfrac{0{,}6}{1{,}5} = 0{,}4$ (les hauteurs des triangles $ADE$ et $ABC$ sont dans le même rapport que leurs côtés).
3. **Calcul** : $DE = 0{,}4 \times 1{,}6 = 0{,}64$ m (figure).

::: resultat
Faux : la barre mesure $0{,}64$ m.
:::

::: attention Erreur fréquente
Prendre le rapport $\dfrac{0{,}9}{1{,}5} = 0{,}6$, ce qui donne $0{,}96$ m : le rapport de Thalès se calcule depuis le sommet $A$, pas depuis le sol.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "La plus grande porte",
            "partie": _V,
            "enonce": r"On découpe dans la face avant une porte rectangulaire $PQRS$, avec $P$ et $Q$ sur $[BC]$, $R$ sur $[AC]$ et $S$ sur $[AB]$. On note $x$ sa hauteur, en m. On admet que son aire vaut $\mathcal{A}(x) = 0{,}6 - \dfrac{16}{15}(x - 0{,}75)^{2}$. Quelle est l'aire maximale de la porte, en m² ?",
            "nature": "nombre",
            "reponses": ["0,6"],
            "acceptees": ["0,6", "0.6", "0,60"],
            "refusees": ["0,75", "1,2", "0,8", "1,6"],
            "tolerance": 0.001,
            "unite": "m²",
            "placeholder": "aire maximale",
            "explication": r"""1. **D'où vient la formule** : par Thalès, la largeur $SR$ vérifie $\dfrac{SR}{1{,}6} = \dfrac{1{,}5 - x}{1{,}5}$, donc $\mathcal{A}(x) = x \times \dfrac{16}{15}(1{,}5 - x)$, qui se développe en $0{,}6 - \dfrac{16}{15}(x - 0{,}75)^{2}$.
2. **Maximum** : $\dfrac{16}{15}(x - 0{,}75)^{2} \geq 0$, donc $\mathcal{A}(x) \leq 0{,}6$, avec égalité pour $x = 0{,}75$, qui est bien entre $0$ et $1{,}5$.
3. **La porte** : hauteur $0{,}75$ m et largeur $\dfrac{16}{15} \times 0{,}75 = 0{,}8$ m, soit $0{,}6$ m², la moitié de la face avant (figure).

::: resultat
L'aire maximale vaut $0{,}6$ m², pour une porte de $0{,}75$ m de haut et $0{,}8$ m de large.
:::

::: attention Erreur fréquente
Donner $x = 0{,}75$, la hauteur qui réalise le maximum, au lieu de l'aire maximale demandée.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Bilan sur la tente",
            "partie": _VII,
            "enonce": r"Cocher les affirmations vraies.",
            "choix": [
                r"Les deux pans de toile ont une aire totale de $8{,}16$ m²",
                r"Le triangle $ABC$ est rectangle en $A$",
                r"L'angle au sommet $\widehat{BAC}$ mesure environ $56°$",
                r"Une maquette dont toutes les longueurs sont divisées par $2$ a un volume de $1{,}44$ m³",
                r"Le sol de la tente a une aire de $3{,}84$ m²",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""1. **Toile** : deux rectangles de $1{,}7$ m sur $2{,}4$ m : $2 \times 1{,}7 \times 2{,}4 = 8{,}16$ m² : vrai.
2. **Angle droit en $A$ ?** Le plus grand côté est $[BC]$ ; $BC^{2} = 2{,}56$ alors que $AB^{2} + AC^{2} = 2{,}89 + 2{,}89 = 5{,}78$ : ce n'est pas égal, le triangle n'est pas rectangle : faux.
3. **Angle au sommet** : $\tan\widehat{BAH} = \dfrac{0{,}8}{1{,}5}$, donc $\widehat{BAH} \approx 28{,}1°$ et $\widehat{BAC} = 2\widehat{BAH} \approx 56°$ : vrai.
4. **Maquette** : les volumes sont multipliés par $\left(\dfrac{1}{2}\right)^{3} = \dfrac{1}{8}$ : $\dfrac{2{,}88}{8} = 0{,}36$ m³, et non $1{,}44$ : faux.
5. **Sol** : un rectangle de $1{,}6$ m sur $2{,}4$ m : $3{,}84$ m² : vrai (figure).

::: resultat
Vraies : toile de $8{,}16$ m² ; angle au sommet d'environ $56°$ ; sol de $3{,}84$ m².
:::

::: attention Erreur fréquente
Diviser le volume par $2$ comme les longueurs : pour un agrandissement ou une réduction de rapport $k$, les volumes sont multipliés par $k^{3}$.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
