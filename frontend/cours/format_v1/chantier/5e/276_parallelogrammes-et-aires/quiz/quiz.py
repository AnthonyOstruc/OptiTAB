# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Parallélogrammes et aires » (5e, notion 276).

Format : format_v1/QUIZ.md ; en 5e, 2 quiz de 5 questions qui couvrent ensemble tout le cours, puis l'épreuve de
synthèse (exercice.py) — consigne du 2026-12-05.
Figures : figures/figures.py (parallélogrammes en vraie grandeur réduite, angles, diagonales, croquis et trapèze,
plaque et hauteur, losange, pizza, construction par les diagonales, vitrail, cerf-volant d'Inès).
Vérifications : verif_quiz.py (côtés, angles, milieux, perpendiculaires recalculés sur les coordonnées ; aires,
périmètres, disques et conversions ; égalités des corrigés recalculées ; données absentes des sources).
Parties = sections I à V du cours (cours_271.txt) ; quiz _P[0:2] et _P[2:5].
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_276", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 276,
    "titre": "Parallélogrammes et aires",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : propriétés et démonstration
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le côté opposé",
        "partie": _P[0],
        "enonce": r"Le parallélogramme $JKLM$ a pour côtés $JK = 7{,}5$ cm et $KL = 4{,}2$ cm (figure). Combien mesure le côté $[LM]$ ?",
        "figure": "a1_enonce",
        "choix": [r"$7{,}5$ cm", r"$4{,}2$ cm", r"$11{,}7$ cm", r"$3{,}3$ cm"],
        "bonne": 0,
        "explication": r"""1. **Repérer les côtés opposés** : dans $JKLM$, le côté $[LM]$ est opposé à $[JK]$, et $[MJ]$ est opposé à $[KL]$ (figure).
2. **La propriété** : dans un parallélogramme, les côtés opposés ont la même longueur.
3. **Conclure** : on obtient $LM = JK = 7{,}5$ cm.

::: resultat
$LM = 7{,}5$ cm.
:::

::: attention Erreur fréquente
Prendre le côté voisin : $[KL]$ et $[LM]$ ont le sommet $L$ en commun, ils sont consécutifs ; seuls les côtés opposés ont la même longueur.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Les angles de Théo",
        "partie": _P[0],
        "enonce": r"Dans le parallélogramme $QRST$, l’angle $\widehat{Q}$ mesure $72^\circ$ (figure). Théo affirme : « L’angle $\widehat{R}$ mesure aussi $72^\circ$, car les angles d’un parallélogramme sont égaux deux à deux. »",
        "figure": "a2_enonce",
        "reponse": False,
        "explication": r"""1. **Opposés ou consécutifs** : $\widehat{Q}$ et $\widehat{R}$ sont aux deux bouts du côté $[QR]$ : ils sont consécutifs ; l’angle opposé à $\widehat{Q}$ est $\widehat{S}$ (figure).
2. **Les propriétés** : les angles opposés sont égaux, donc $\widehat{S} = 72^\circ$ ; deux angles consécutifs sont supplémentaires, donc $\widehat{R} = 180^\circ - 72^\circ$.
3. **Calculer** : on obtient $\widehat{R} = 108^\circ$, et non $72^\circ$.

::: resultat
Faux : $\widehat{R} = 108^\circ$ ; c’est l’angle opposé $\widehat{S}$ qui mesure $72^\circ$.
:::

::: attention Erreur fréquente
Appliquer « égaux deux à deux » à deux angles voisins : seuls les angles opposés sont égaux ; deux angles consécutifs ont pour somme $180^\circ$.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "L’autre diagonale",
        "partie": _P[0],
        "enonce": r"Les diagonales du parallélogramme $PQRS$ se coupent en $O$ ; $PR = 11{,}4$ cm et $OQ = 3{,}8$ cm (figure). Combien mesure la diagonale $[QS]$, en cm ?",
        "figure": "a3_enonce",
        "reponses": ["7,6"],
        "nature": "nombre",
        "unite": "cm",
        "acceptees": ["7,6"],
        "refusees": ["3,8", "5,7", "11,4"],
        "explication": r"""1. **La propriété** : les diagonales d’un parallélogramme ont le même milieu, ici le point $O$ (figure).
2. **La moitié connue** : $O$ est le milieu de $[QS]$, donc $OS = OQ = 3{,}8$ cm.
3. **Calculer** : $QS = 2 \times 3{,}8$ ; on obtient $QS = 7{,}6$ cm.

::: resultat
$QS = 7{,}6$ cm.
:::

::: attention Erreur fréquente
Croire que les deux diagonales ont la même longueur ($11{,}4$ cm) : elles ont le même milieu, mais pas forcément la même longueur. Et $3{,}8$ cm n’est que la moitié de $[QS]$.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "multi",
        "niveau": "Entraînement",
        "theme": "Ce qui suffit pour démontrer",
        "partie": _P[1],
        "enonce": r"On veut démontrer que le quadrilatère non croisé $GHIJ$ (croquis) est un parallélogramme. Cocher toutes les informations qui suffisent, chacune à elle seule.",
        "figure": "a4_enonce",
        "choix": [
            r"$(GH) \parallel (IJ)$ et $(HI) \parallel (JG)$.",
            r"$GH = IJ$.",
            r"Les diagonales $[GI]$ et $[HJ]$ ont le même milieu.",
            r"$(GH) \parallel (IJ)$ et $GH = IJ$.",
            r"Les diagonales $[GI]$ et $[HJ]$ ont la même longueur.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Les propriétés caractéristiques** : un quadrilatère non croisé est un parallélogramme si ses côtés opposés sont parallèles deux à deux, si ses diagonales ont le même milieu, ou si deux côtés opposés sont à la fois parallèles et de même longueur.
2. **Une seule égalité de longueurs** : $GH = IJ$ ne suffit pas : le trapèze de la figure a deux côtés opposés de même longueur sans être un parallélogramme (figure).
3. **Des diagonales de même longueur** : ce même trapèze a aussi des diagonales de même longueur ; on obtient trois informations qui suffisent, et deux qui ne suffisent pas.

::: resultat
Vraies : $(GH) \parallel (IJ)$ et $(HI) \parallel (JG)$ ; les diagonales ont le même milieu ; $(GH) \parallel (IJ)$ et $GH = IJ$.
:::

::: attention Erreur fréquente
Conclure parce que « cela se voit » sur le croquis, ou avec une seule paire de côtés de même longueur : on cite toujours une propriété caractéristique.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "associer",
        "niveau": "Approfondissement",
        "theme": "Tout le parallélogramme TUVW",
        "partie": _P[0],
        "enonce": r"Dans le parallélogramme $TUVW$, $\widehat{T} = 64^\circ$, $TU = 9$ cm et $UV = 5$ cm (figure). Associer chaque mesure à sa valeur.",
        "figure": "a5_enonce",
        "gauche": [r"L’angle $\widehat{V}$", r"L’angle $\widehat{W}$", r"Le côté $[VW]$", r"Le périmètre de $TUVW$"],
        "droite": [r"$64^\circ$", r"$116^\circ$", r"$9$ cm", r"$28$ cm"],
        "explication": r"""1. **Les angles** : $\widehat{V}$ est opposé à $\widehat{T}$, donc $\widehat{V} = 64^\circ$ ; $\widehat{W}$ est consécutif à $\widehat{T}$, donc $\widehat{W} = 180^\circ - 64^\circ = 116^\circ$ (figure).
2. **Les côtés** : $[VW]$ est opposé à $[TU]$, donc $VW = TU = 9$ cm ; de même, $WT = UV = 5$ cm.
3. **Le périmètre** : $2 \times (9 + 5) = 2 \times 14$ ; on obtient $28$ cm.

::: resultat
$\widehat{V} = 64^\circ$ ; $\widehat{W} = 116^\circ$ ; $VW = 9$ cm ; périmètre : $28$ cm.
:::

::: attention Erreur fréquente
Additionner seulement les deux côtés donnés : $9 + 5 = 14$ cm, ce n’est que la moitié du tour ; le parallélogramme a quatre côtés.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : construire, figures particulières, aires
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "L’aire d’une plaque",
        "partie": _P[4],
        "enonce": r"Une plaque de métal a la forme d’un parallélogramme : sa base mesure $8{,}5$ cm, son côté oblique $5$ cm, et la hauteur relative à cette base $4$ cm (figure). Quelle est son aire ?",
        "figure": "b1_enonce",
        "choix": [r"$34$ cm$^2$", r"$42{,}5$ cm$^2$", r"$17$ cm$^2$", r"$27$ cm$^2$"],
        "bonne": 0,
        "explication": r"""1. **La formule** : l’aire d’un parallélogramme est $\mathcal{A} = b \times h$, où $h$ est la hauteur, perpendiculaire à la base (figure).
2. **Les bonnes longueurs** : $b = 8{,}5$ cm et $h = 4$ cm ; le côté de $5$ cm est oblique, ce n’est pas une hauteur.
3. **Calculer** : $\mathcal{A} = 8{,}5 \times 4$ ; on obtient $34$ cm$^2$.

::: resultat
L’aire de la plaque est $34$ cm$^2$.
:::

::: attention Erreur fréquente
Multiplier les deux côtés : $8{,}5 \times 5 = 42{,}5$ cm$^2$ est faux, car le côté oblique n’est pas une hauteur. Diviser par $2$ ($17$ cm$^2$), c’est la formule du triangle.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le parallélogramme de Nina",
        "partie": _P[3],
        "enonce": r"$LMNP$ est un parallélogramme dont les diagonales $[LN]$ et $[MP]$ sont perpendiculaires ; elles mesurent $6{,}4$ cm et $3{,}6$ cm (figure). Nina affirme : « $LMNP$ est un rectangle. »",
        "figure": "b2_enonce",
        "reponse": False,
        "explication": r"""1. **La propriété** : un parallélogramme dont les diagonales sont perpendiculaires est un losange (figure).
2. **Le rectangle** : un parallélogramme est un rectangle si ses diagonales ont la même longueur ; ici, $6{,}4 \neq 3{,}6$.
3. **Conclure** : on obtient un losange qui n’est pas un rectangle, donc pas non plus un carré.

::: resultat
Faux : $LMNP$ est un losange, pas un rectangle.
:::

::: attention Erreur fréquente
Confondre les deux propriétés : diagonales perpendiculaires, c’est un losange ; diagonales de même longueur, c’est un rectangle.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "L’aire d’une pizza",
        "partie": _P[4],
        "enonce": r"Une pizza ronde a un diamètre de $32$ cm (figure). Quelle est son aire, en cm$^2$, arrondie à l’unité ?",
        "figure": "b3_enonce",
        "reponses": ["804"],
        "nature": "nombre",
        "unite": "cm²",
        "acceptees": ["804"],
        "refusees": ["3217", "101", "50"],
        "explication": r"""1. **Le rayon** : $r = 32 \div 2 = 16$ cm (figure).
2. **La formule** : $\mathcal{A} = \pi \times r^2 = \pi \times 16^2 = 256\pi$.
3. **Calculer** : avec la touche $\pi$ de la calculatrice, $256\pi \approx 804{,}25$ ; on obtient $804$ cm$^2$, arrondi à l’unité.

::: resultat
L’aire de la pizza est d’environ $804$ cm$^2$.
:::

::: attention Erreur fréquente
Prendre le diamètre à la place du rayon : $\pi \times 32^2 \approx 3\,217$ cm$^2$, quatre fois trop. Et $2 \times \pi \times 16 \approx 101$ cm est la longueur du bord, pas l’aire.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Placer le quatrième sommet",
        "partie": _P[2],
        "enonce": r"On connaît trois sommets $E$, $F$ et $G$ du parallélogramme $EFGH$ (figure). Remettre dans l’ordre les étapes pour placer $H$ à l’aide des diagonales.",
        "figure": "b4_enonce",
        "etapes": [
            r"Tracer la diagonale qui joint les deux sommets opposés connus : le segment $[EG].$",
            r"Placer $O$, le milieu du segment $[EG].$",
            r"Placer $H$ sur la demi-droite $[FO)$, au-delà de $O$, tel que $OH = OF.$",
            r"Tracer les côtés $[GH]$ et $[HE]$ du parallélogramme $EFGH.$",
        ],
        "explication": r"""1. **La diagonale connue** : $E$ et $G$ sont deux sommets opposés de $EFGH$, donc $[EG]$ est une diagonale (figure).
2. **Le milieu commun** : les diagonales d’un parallélogramme ont le même milieu ; le milieu $O$ de $[EG]$ est donc aussi celui de $[FH]$.
3. **Placer $H$** : $H$ est le symétrique de $F$ par rapport à $O$ ; on obtient $H$ sur $[FO)$ avec $OH = OF$, puis on trace $[GH]$ et $[HE]$.

::: resultat
La diagonale $[EG]$, son milieu $O$, le point $H$ tel que $OH = OF$, puis les côtés $[GH]$ et $[HE]$.
:::

::: attention Erreur fréquente
Prendre le milieu de $[EF]$ : $E$ et $F$ sont consécutifs, $[EF]$ est un côté et non une diagonale.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le vitrail",
        "partie": _P[4],
        "enonce": r"Un vitrail est formé d’un carré de $6$ dm de côté, surmonté d’un demi-disque de diamètre $6$ dm (figure). Cocher toutes les affirmations justes.",
        "figure": "b5_enonce",
        "choix": [
            r"L’aire du carré est $36$ dm$^2$.",
            r"Le rayon du demi-disque est $3$ dm.",
            r"L’aire du demi-disque est environ $14{,}1$ dm$^2$.",
            r"L’aire totale du vitrail est environ $64{,}3$ dm$^2$.",
            r"L’aire totale du vitrail est environ $5{,}01$ m$^2$.",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Découper** : le vitrail est formé d’un carré et d’un demi-disque (figure). Le carré a pour aire $6 \times 6 = 36$ dm$^2$.
2. **Le demi-disque** : son rayon est $6 \div 2 = 3$ dm, et son aire $\dfrac{\pi \times 3^2}{2} \approx 14{,}1$ dm$^2$. Avec le disque entier ($\approx 28{,}3$ dm$^2$), on trouverait à tort environ $64{,}3$ dm$^2$ au total.
3. **Additionner et convertir** : $36 + 14{,}1 \approx 50{,}1$ dm$^2$ ; comme $1$ m$^2 = 100$ dm$^2$, on obtient environ $0{,}50$ m$^2$, et non $5{,}01$ m$^2$.

::: resultat
Vraies : l’aire du carré est $36$ dm$^2$ ; le rayon est $3$ dm ; l’aire du demi-disque est environ $14{,}1$ dm$^2$.
:::

::: attention Erreur fréquente
Compter le disque entier au lieu du demi-disque, ou diviser par $10$ au lieu de $100$ pour passer des dm$^2$ aux m$^2$.
:::""",
        "figure_corrige": "b5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Le parallélogramme : propriétés et démonstration",
        "intro": "Utiliser les côtés, les angles et les diagonales d’un parallélogramme, puis choisir la bonne propriété pour démontrer.",
        "duree": 6,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Constructions, figures particulières et aires",
        "intro": "Construire un parallélogramme, reconnaître rectangle, losange et carré, et calculer des aires de parallélogrammes, de disques et de figures composées.",
        "duree": 6,
        "parties": _P[2:5],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    EXERCICE,
]}
