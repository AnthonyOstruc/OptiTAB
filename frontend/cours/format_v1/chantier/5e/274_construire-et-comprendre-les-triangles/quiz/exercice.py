# -*- coding: utf-8 -*-
r"""Épreuve de synthèse du chapitre « Construire et comprendre les triangles » (5e, notion 274).

Consigne du 2026-12-05 : en 5e, 2 quiz de cours + l'épreuve (8 questions, 25 min, parties dans l'ordre du cours).
Le terrain de la kermesse (figure) : triangle PQR avec QR = 36 m, PQ = 25 m, PR = 29 m ; hauteur issue de P :
PH = 20 m (QH = 15 m). 25 + 29 = 54 > 36 ; fanion isocèle 42° → 69° ; plan à 1 cm pour 5 m : arc de 5 cm ;
point d'eau = point commun aux médiatrices ; [PM] médiane, pas hauteur ; aire 360 m², hauteur issue de R :
720 ÷ 25 = 28,8 m ; médiane : 180 m² + 180 m² ; quatre stands de 9 m de base : 90 m².
Six parties du cours, dans l'ordre. Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Le triangle existe-t-il ?",
    "Les angles d'un triangle",
    "Construire un triangle",
    "Médiatrices et cercle circonscrit",
    "Hauteurs et aire",
    "Médianes",
]
_EXI, _ANG, _CON, _MED, _HAU, _MDN = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le terrain de la kermesse",
    "intro": "Une épreuve en 8 questions : vérifier qu’un triangle existe, calculer des angles, construire un plan, placer un point d’eau, calculer des hauteurs et partager un terrain en parts de même aire.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Pour la kermesse de l’école, le terrain est un triangle $PQR$ (figure) : $QR = 36$ m, $PQ = 25$ m et $PR = 29$ m. La hauteur issue de $P$ mesure $20$ m. Des fanions triangulaires décorent la clôture.""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Le terrain existe-t-il ?",
            "partie": _EXI,
            "enonce": r"Avant de tracer le plan, Elio vérifie que les longueurs $25$ m, $29$ m et $36$ m donnent bien un triangle. Quel calcul suffit ?",
            "choix": [r"$25 + 29 = 54$ et $36 < 54$", r"$29 + 36 = 65$ et $25 < 65$", r"$25 + 29 + 36 = 90$", r"$36 - 25 = 11$ et $29 > 11$"],
            "bonne": 0,
            "explication": r"""1. **Repérer le plus grand côté** : c’est $QR = 36$ m (figure).
2. **Le comparer à la somme des deux autres** : $25 + 29 = 54$ et $36 < 54$.
3. **Conclure** : le plus grand côté est plus court que la somme des deux autres, donc le triangle existe ; ce n’est pas un triangle aplati, car $36 \neq 54$.

::: resultat
$25 + 29 = 54$ et $36 < 54$ : le triangle existe.
:::

::: attention Erreur fréquente
Tester un petit côté : $25 < 29 + 36$ ne prouve rien ; seule la comparaison du **plus grand** côté à la somme des deux autres permet de conclure.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Les fanions",
            "partie": _ANG,
            "enonce": r"Chaque fanion est un triangle $STU$ isocèle en $S$, avec $\widehat{S} = 42^\circ$ (figure). Mia affirme que l’angle $\widehat{T}$ mesure $69^\circ$.",
            "figure": "x2_enonce",
            "reponse": True,
            "explication": r"""1. **Les angles à la base** : le triangle est isocèle en $S$, donc les angles à la base $\widehat{T}$ et $\widehat{U}$ sont égaux (figure).
2. **La somme des angles** : $\widehat{T} + \widehat{U} = 180^\circ - 42^\circ = 138^\circ$.
3. **Partager en deux** : $138^\circ \div 2 = 69^\circ$ ; on obtient $\widehat{T} = \widehat{U} = 69^\circ$, et $69^\circ + 69^\circ + 42^\circ = 180^\circ$.

::: resultat
Vrai : $\widehat{T} = (180^\circ - 42^\circ) \div 2 = 69^\circ$.
:::

::: attention Erreur fréquente
Oublier de partager en deux : $180^\circ - 42^\circ = 138^\circ$ est la somme des deux angles à la base, pas la mesure de l’un d’eux.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Le plan au compas",
            "partie": _CON,
            "enonce": r"Elio trace le plan du terrain à l’échelle : $1$ cm sur le plan représente $5$ m. Il trace d’abord $[QR]$. Quel rayon, en cm, doit-il prendre au compas pour l’arc de centre $Q$ qui donne le point $P$ ?",
            "reponses": ["5"],
            "nature": "nombre",
            "unite": "cm",
            "acceptees": ["5"],
            "refusees": ["7,2", "5,8", "125"],
            "explication": r"""1. **Choisir la longueur** : l’arc de centre $Q$ passe par $P$, donc son rayon est $QP$, qui mesure $25$ m en vrai (figure).
2. **Passer à l’échelle** : $1$ cm représente $5$ m, donc $25$ m deviennent $25 \div 5 = 5$ cm sur le plan.
3. **Finir la construction** : l’arc de centre $R$ a pour rayon $29 \div 5 = 5{,}8$ cm ; les deux arcs se coupent en $P$.

::: resultat
Un rayon de $5$ cm.
:::

::: attention Erreur fréquente
Multiplier par l’échelle : $25 \times 5 = 125$ cm donnerait un plan bien trop grand ; pour passer du vrai au plan, on divise par $5$.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Le point d’eau",
            "partie": _MED,
            "enonce": r"Le comité veut installer un point d’eau $O$ à la même distance des trois coins $P$, $Q$ et $R$ du terrain. Où faut-il le placer ?",
            "choix": [r"Au point commun aux médiatrices des côtés", r"Au point commun aux hauteurs du triangle",
                      r"Au point commun aux médianes du triangle", r"Au milieu du plus grand côté $[QR]$"],
            "bonne": 0,
            "explication": r"""1. **Deux coins à la fois** : les points à égale distance de $Q$ et de $R$ sont sur la médiatrice de $[QR]$ ; de même pour $P$ et $Q$ avec la médiatrice de $[PQ]$ (figure).
2. **Les trois coins** : le point commun à ces deux médiatrices vérifie $OP = OQ = OR$ ; la troisième médiatrice passe aussi par ce point.
3. **Conclure** : $O$ est le centre du cercle circonscrit au triangle $PQR$, qui passe par les trois coins.

::: resultat
Au point commun aux médiatrices : le centre du cercle circonscrit.
:::

::: attention Erreur fréquente
Choisir le milieu du plus grand côté : c’est le centre du cercle circonscrit seulement pour un triangle rectangle, ce qui n’est pas le cas du terrain.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "La hauteur issue de P",
            "partie": _HAU,
            "enonce": r"On note $M$ le milieu de $[QR]$. Noah affirme que le segment $[PM]$ est la hauteur issue de $P$ du triangle $PQR$.",
            "reponse": False,
            "explication": r"""1. **Les définitions** : la hauteur issue de $P$ est **perpendiculaire** à $(QR)$ ; le segment qui joint $P$ au **milieu** de $[QR]$ est la médiane issue de $P$ (figure).
2. **Un triangle non isocèle** : $PQ = 25$ m et $PR = 29$ m, donc le triangle n’est pas isocèle en $P$ : la médiane et la hauteur issues de $P$ ne se confondent pas.
3. **Sur le plan** : le pied de la hauteur est $H$, avec $QH = 15$ m, alors que $QM = 36 \div 2 = 18$ m ; $[PM]$ n’est pas perpendiculaire à $(QR)$.

::: resultat
Faux : $[PM]$ est la médiane issue de $P$ ; la hauteur est $[PH]$.
:::

::: attention Erreur fréquente
Confondre hauteur et médiane : la médiane va au **milieu** du côté opposé, la hauteur lui est **perpendiculaire** ; elles ne se confondent que dans un triangle isocèle en $P$.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "La hauteur issue de R",
            "partie": _HAU,
            "enonce": r"La hauteur issue de $P$ mesure $20$ m. Quelle est la longueur, en m, de la hauteur $[RK]$ issue de $R$, perpendiculaire à $(PQ)$ ?",
            "reponses": ["28,8"],
            "nature": "nombre",
            "unite": "m",
            "acceptees": ["28,8", "28.8"],
            "refusees": ["14,4", "20", "29", "57,6"],
            "explication": r"""1. **L’aire avec la base $[QR]$** : $\mathcal{A} = \dfrac{36 \times 20}{2} = 360$ m$^2$ (figure).
2. **La même aire avec la base $[PQ]$** : la hauteur correspondante est $[RK]$, donc $\dfrac{25 \times RK}{2} = 360$, puis $25 \times RK = 720$.
3. **Calculer** : $RK = 720 \div 25 = 28{,}8$ m ; contrôle : $\dfrac{25 \times 28{,}8}{2} = 360$.

::: resultat
$RK = 28{,}8$ m.
:::

::: attention Erreur fréquente
Oublier de multiplier l’aire par $2$ : $360 \div 25 = 14{,}4$ m est la moitié de la hauteur cherchée.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Deux parcelles",
            "partie": _MDN,
            "enonce": r"On partage le terrain par le segment $[PM]$, où $M$ est le milieu de $[QR]$ ; le pied $H$ de la hauteur issue de $P$ vérifie $QH = 15$ m. Cocher toutes les affirmations justes.",
            "choix": [
                r"$QM = MR = 18$ m.",
                r"La médiane $[PM]$ est perpendiculaire à $(QR)$.",
                r"Les parcelles $PQM$ et $PMR$ ont chacune une aire de $180$ m$^2$.",
                r"Les parcelles $PQH$ et $PHR$ ont la même aire.",
                r"Les parcelles $PQM$ et $PMR$ ont la même hauteur $[PH]$.",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""1. **Même base** : $M$ est le milieu de $[QR]$, donc $QM = MR = 36 \div 2 = 18$ m (figure).
2. **Même hauteur** : pour les bases $[QM]$ et $[MR]$, la hauteur est la même, $[PH]$ ; chaque parcelle mesure $\dfrac{18 \times 20}{2} = 180$ m$^2$, la moitié de $360$ m$^2$.
3. **Avec le point $H$** : $HR = 36 - 15 = 21$ m ; les parcelles $PQH$ et $PHR$ mesurent $\dfrac{15 \times 20}{2} = 150$ m$^2$ et $\dfrac{21 \times 20}{2} = 210$ m$^2$ ; et $[PM]$ n’est pas perpendiculaire à $(QR)$, car $M$ n’est pas en $H$.

::: resultat
Vraies : $QM = MR = 18$ m ; les parcelles $PQM$ et $PMR$ ont chacune $180$ m$^2$ ; elles ont la même hauteur $[PH]$.
:::

::: attention Erreur fréquente
Partager le terrain par la hauteur $[PH]$ : les bases $15$ m et $21$ m sont différentes, donc les aires aussi ; c’est la médiane qui donne deux parts de même aire.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Quatre stands",
            "partie": _MDN,
            "enonce": r"Pour installer quatre stands, on partage le côté $[QR]$ en quatre segments de même longueur et on relie à $P$ les trois points de partage. Quelle est l’aire de chaque stand ?",
            "choix": [r"$90$ m$^2$", r"$180$ m$^2$", r"$120$ m$^2$", r"$45$ m$^2$"],
            "bonne": 0,
            "explication": r"""1. **Même base** : chaque stand a une base de $36 \div 4 = 9$ m sur $[QR]$ (figure).
2. **Même hauteur** : les quatre triangles ont le même sommet $P$, donc la même hauteur $PH = 20$ m.
3. **Calculer** : $\dfrac{9 \times 20}{2} = 90$ m$^2$ ; contrôle : $4 \times 90 = 360$ m$^2$, l’aire du terrain.

::: resultat
Chaque stand mesure $90$ m$^2$.
:::

::: attention Erreur fréquente
Diviser par $3$ parce qu’on trace trois segments : $360 \div 3 = 120$ m$^2$ ; trois segments issus de $P$ partagent le terrain en **quatre** stands.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
