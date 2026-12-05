# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Trigonométrie du triangle rectangle » (3e, notion 245).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py.
Parties = les cinq sections du cours ; quiz _P[0:2] (vocabulaire et rapports), _P[2:3] (calculer une longueur),
_P[3:5] (calculer un angle, problèmes concrets).
Données différentes du cours (35°, 40°, 50°, 53,1°, 6-8-10, arbre à 20 m), des exercices (ABC, DEF, IJK, KLM, RST…,
angles 8° à 82°) et de la fiche : MNP ; 7-24-25 ; XYZ ; PQR ; 33° et 12 cm ; 41° et 6 cm ; 54° et 5 cm ; 64° et 3,8 cm ;
27° et 9 cm ; 4 et 9 cm ; 28,6° ; 3 et 7 cm ; tour à 24 m sous 42°, yeux à 1,7 m ; pente de 15 %.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_245", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 245,
    "titre": "Trigonométrie du triangle rectangle",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : vocabulaire et rapports
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le côté adjacent",
        "partie": _P[0],
        "enonce": r"Le triangle $MNP$ est rectangle en $N$. Pour l'angle $\widehat{MPN}$, quel est le côté adjacent ?",
        "choix": [r"$[NP]$", r"$[MN]$", r"$[MP]$", r"Il n'y en a pas."],
        "bonne": 0,
        "explication": r"""1. **L'hypoténuse** : le côté opposé à l'angle droit $N$ est $[MP]$ (figure).
2. **Le côté adjacent** : c'est le côté de l'angle droit qui touche le sommet $P$ de l'angle : $[NP]$.
3. **Le côté opposé** : $[MN]$ ne passe pas par $P$ : il est en face de l'angle $\widehat{MPN}$.

::: resultat
Pour l'angle $\widehat{MPN}$, le côté adjacent est $[NP]$.
:::

::: attention Erreur fréquente
Prendre l'hypoténuse $[MP]$ parce qu'elle touche aussi $P$ : le côté adjacent est toujours un côté de l'angle droit.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Une tangente plus grande que 1",
        "partie": _P[1],
        "enonce": r"Affirmation : « La tangente d'un angle aigu peut être plus grande que $1$. »",
        "reponse": True,
        "explication": r"""1. **La définition** : $\tan = \dfrac{\text{côté opposé}}{\text{côté adjacent}}$ ; ces deux côtés de l'angle droit peuvent être rangés dans n'importe quel ordre (figure).
2. **Un exemple** : avec un côté opposé de $9$ cm et un côté adjacent de $5$ cm, $\tan = \dfrac{9}{5} = 1{,}8$.
3. **Conclure** : l'affirmation est vraie ; seuls le cosinus et le sinus, qui divisent par l'hypoténuse, restent entre $0$ et $1$.

::: resultat
Vrai : la tangente d'un angle aigu dépasse $1$ dès que le côté opposé est plus long que le côté adjacent.
:::

::: attention Erreur fréquente
Appliquer à la tangente la règle du cosinus et du sinus : seuls ces deux rapports ont l'hypoténuse, le plus long côté, au dénominateur.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Calculer un sinus",
        "partie": _P[1],
        "enonce": r"Le triangle $GHK$ est rectangle en $H$, avec $GH = 7$ cm, $HK = 24$ cm et $GK = 25$ cm. Calculer $\sin \widehat{HGK}$ (valeur exacte, en écriture décimale).",
        "nature": "nombre",
        "reponses": ["0,96"],
        "acceptees": ["0,96", "24/25"],
        "refusees": ["0,28", "3,43", "1,04"],
        "unite": "",
        "placeholder": "écriture décimale",
        "explication": r"""1. **Nommer les côtés pour l'angle en $G$** : hypoténuse $[GK]$, côté adjacent $[GH]$, côté opposé $[HK]$ (figure).
2. **Le sinus** : $\sin \widehat{HGK} = \dfrac{\text{opposé}}{\text{hypoténuse}} = \dfrac{HK}{GK} = \dfrac{24}{25}$.
3. **L'écriture décimale** : $\dfrac{24}{25} = 0{,}96$, bien compris entre $0$ et $1$.

::: resultat
$\sin \widehat{HGK} = \dfrac{24}{25} = 0{,}96$.
:::

::: attention Erreur fréquente
Prendre le côté adjacent ($\dfrac{7}{25} = 0{,}28$, c'est le cosinus) ou diviser par le côté adjacent ($\dfrac{24}{7}$, c'est la tangente).
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Les rapports dans XYZ",
        "partie": _P[1],
        "enonce": r"Le triangle $XYZ$ est rectangle en $Y$. Associer chaque rapport trigonométrique à son quotient de longueurs.",
        "gauche": [r"$\cos \widehat{X}$", r"$\sin \widehat{X}$", r"$\tan \widehat{X}$", r"$\tan \widehat{Z}$"],
        "droite": [r"$\dfrac{XY}{XZ}$", r"$\dfrac{YZ}{XZ}$", r"$\dfrac{YZ}{XY}$", r"$\dfrac{XY}{YZ}$"],
        "explication": r"""1. **Pour l'angle $\widehat{X}$** : hypoténuse $[XZ]$, côté adjacent $[XY]$, côté opposé $[YZ]$ (figure).
2. **CAH SOH TOA** : $\cos \widehat{X} = \dfrac{XY}{XZ}$, $\sin \widehat{X} = \dfrac{YZ}{XZ}$, $\tan \widehat{X} = \dfrac{YZ}{XY}$.
3. **Pour l'angle $\widehat{Z}$** : les rôles s'échangent : le côté opposé est $[XY]$ et le côté adjacent $[YZ]$, donc $\tan \widehat{Z} = \dfrac{XY}{YZ}$.

::: resultat
$\cos \widehat{X} = \dfrac{XY}{XZ}$ ; $\sin \widehat{X} = \dfrac{YZ}{XZ}$ ; $\tan \widehat{X} = \dfrac{YZ}{XY}$ ; $\tan \widehat{Z} = \dfrac{XY}{YZ}$.
:::

::: attention Erreur fréquente
Garder les mêmes noms de côtés pour les deux angles aigus : « adjacent » et « opposé » se lisent toujours par rapport à l'angle choisi.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Les côtés dans PQR",
        "partie": _P[0],
        "enonce": r"Le triangle $PQR$ est rectangle en $Q$. Cocher les affirmations vraies.",
        "choix": [
            r"$[PR]$ est l'hypoténuse.",
            r"Pour l'angle $\widehat{P}$, le côté adjacent est $[PQ]$.",
            r"Pour l'angle $\widehat{R}$, le côté opposé est $[QR]$.",
            r"Pour l'angle $\widehat{R}$, le côté adjacent est $[QR]$.",
            r"Les angles $\widehat{P}$ et $\widehat{R}$ ont pour somme $180^\circ$.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **L'hypoténuse** : $[PR]$, opposée à l'angle droit en $Q$ (vrai) (figure).
2. **Pour $\widehat{P}$** : $[PQ]$ touche $P$, c'est le côté adjacent (vrai). **Pour $\widehat{R}$** : $[QR]$ touche $R$, c'est son côté adjacent (vrai) ; son côté opposé est $[PQ]$ (faux pour $[QR]$).
3. **Les angles aigus** : la somme des trois angles vaut $180^\circ$ et l'angle droit en prend $90^\circ$ : $\widehat{P} + \widehat{R} = 90^\circ$ (faux pour $180^\circ$).

::: resultat
Vraies : $[PR]$ est l'hypoténuse ; pour $\widehat{P}$, le côté adjacent est $[PQ]$ ; pour $\widehat{R}$, le côté adjacent est $[QR]$.
:::

::: attention Erreur fréquente
Oublier que les deux angles aigus d'un triangle rectangle sont complémentaires : leur somme vaut $90^\circ$, pas $180^\circ$.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : calculer une longueur
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Choisir la bonne égalité",
        "partie": _P[2],
        "enonce": r"Le triangle $UVW$ est rectangle en $V$, avec $\widehat{VUW} = 33^\circ$ et $UW = 12$ cm. Quelle égalité donne $VW$ ?",
        "choix": [r"$VW = 12 \times \sin 33^\circ$", r"$VW = 12 \times \cos 33^\circ$", r"$VW = \dfrac{12}{\sin 33^\circ}$", r"$VW = \dfrac{\sin 33^\circ}{12}$"],
        "bonne": 0,
        "explication": r"""1. **Nommer les côtés pour l'angle en $U$** : $[UW]$ est l'hypoténuse, $[VW]$ le côté opposé (figure).
2. **Choisir le rapport** : opposé et hypoténuse : sinus, $\sin 33^\circ = \dfrac{VW}{12}$.
3. **Isoler $VW$** : la longueur cherchée est au numérateur, on multiplie : $VW = 12 \times \sin 33^\circ \approx 6{,}5$ cm.

::: resultat
$VW = 12 \times \sin 33^\circ \approx 6{,}5$ cm.
:::

::: attention Erreur fréquente
Utiliser le cosinus : $12 \times \cos 33^\circ \approx 10{,}1$ cm est la longueur $UV$, le côté adjacent.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Multiplier ou diviser",
        "partie": _P[2],
        "enonce": r"Le triangle $RSU$ est rectangle en $S$, avec $\widehat{SRU} = 41^\circ$ et $RS = 6$ cm. Affirmation : « $RU = 6 \times \cos 41^\circ \approx 4{,}5$ cm. »",
        "reponse": False,
        "explication": r"""1. **Choisir le rapport** : pour l'angle en $R$, $[RS]$ est le côté adjacent et $[RU]$ l'hypoténuse : cosinus (figure).
2. **Écrire l'égalité** : $\cos 41^\circ = \dfrac{6}{RU}$ ; $RU$ est au dénominateur, donc $RU = \dfrac{6}{\cos 41^\circ} \approx 8{,}0$ cm.
3. **Conclure** : $4{,}5$ cm serait plus court que le côté $RS = 6$ cm, alors que l'hypoténuse est le plus long côté ; l'affirmation est fausse.

::: resultat
Faux : $RU = \dfrac{6}{\cos 41^\circ} \approx 8{,}0$ cm.
:::

::: attention Erreur fréquente
Multiplier par le cosinus quand la longueur cherchée est au dénominateur : on divise, et l'on contrôle que l'hypoténuse reste le plus long côté.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Avec la tangente",
        "partie": _P[2],
        "enonce": r"Le triangle $TUV$ est rectangle en $U$, avec $\widehat{UTV} = 54^\circ$ et $TU = 5$ cm. Calculer $UV$, arrondie au millimètre.",
        "nature": "nombre",
        "reponses": ["6,9"],
        "acceptees": ["6,9"],
        "refusees": ["4", "2,9", "3,6"],
        "unite": "cm",
        "placeholder": "au millimètre",
        "explication": r"""1. **Nommer les côtés pour l'angle en $T$** : $[TU]$ est le côté adjacent (connu), $[UV]$ le côté opposé (cherché) (figure).
2. **Choisir le rapport** : opposé et adjacent : tangente, $\tan 54^\circ = \dfrac{UV}{5}$.
3. **Isoler $UV$** : $UV = 5 \times \tan 54^\circ \approx 6{,}88$, soit $6{,}9$ cm au millimètre.

::: resultat
$UV = 5 \times \tan 54^\circ \approx 6{,}9$ cm.
:::

::: attention Erreur fréquente
Prendre le sinus ou le cosinus ($5 \times \sin 54^\circ \approx 4{,}0$ ; $5 \times \cos 54^\circ \approx 2{,}9$) : ils font intervenir l'hypoténuse, qui n'est ni connue ni cherchée.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "La longueur au dénominateur",
        "partie": _P[2],
        "enonce": r"Le triangle $NPQ$ est rectangle en $P$, avec $\widehat{PNQ} = 64^\circ$ et $NP = 3{,}8$ cm. Ranger dans l'ordre les étapes du calcul de $NQ$.",
        "etapes": [
            r"$[NP]$ est le côté adjacent à l'angle en $N$ et $[NQ]$ l'hypoténuse : on utilise le cosinus.",
            r"$\cos 64^\circ = \dfrac{3{,}8}{NQ}$.",
            r"$NQ \times \cos 64^\circ = 3{,}8$.",
            r"$NQ = \dfrac{3{,}8}{\cos 64^\circ} \approx 8{,}7$ cm.",
            r"Contrôle : $8{,}7 > 3{,}8$, l'hypoténuse est bien le plus long côté.",
        ],
        "explication": r"""1. **Repérer** : pour l'angle en $N$, $[NP]$ est le côté adjacent et $[NQ]$ l'hypoténuse : cosinus (figure).
2. **Écrire, puis isoler** : $\cos 64^\circ = \dfrac{3{,}8}{NQ}$ donne $NQ \times \cos 64^\circ = 3{,}8$, puis $NQ = \dfrac{3{,}8}{\cos 64^\circ}$.
3. **Calculer et contrôler** : $NQ \approx 8{,}67$, soit $8{,}7$ cm, plus long que $NP = 3{,}8$ cm.

::: resultat
$NQ = \dfrac{3{,}8}{\cos 64^\circ} \approx 8{,}7$ cm.
:::

::: attention Erreur fréquente
Écrire $NQ = 3{,}8 \times \cos 64^\circ \approx 1{,}7$ cm : une hypoténuse plus courte qu'un côté de l'angle droit est impossible.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Deux longueurs et un angle",
        "partie": _P[2],
        "enonce": r"Le triangle $HJK$ est rectangle en $J$, avec $\widehat{JHK} = 27^\circ$ et $HK = 9$ cm. Cocher les affirmations vraies.",
        "choix": [
            r"$JK = 9 \times \sin 27^\circ \approx 4{,}1$ cm.",
            r"$HJ = 9 \times \cos 27^\circ \approx 8{,}0$ cm.",
            r"$HJ = \dfrac{9}{\cos 27^\circ} \approx 10{,}1$ cm.",
            r"L'angle $\widehat{HKJ}$ mesure $63^\circ$.",
            r"Le côté $[JK]$ est plus long que $[HK]$.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Le côté opposé** : $\sin 27^\circ = \dfrac{JK}{9}$, donc $JK = 9 \times \sin 27^\circ \approx 4{,}1$ cm (vrai) (figure).
2. **Le côté adjacent** : $\cos 27^\circ = \dfrac{HJ}{9}$, donc $HJ = 9 \times \cos 27^\circ \approx 8{,}0$ cm (vrai) ; la longueur cherchée est au numérateur, on ne divise pas (faux pour $10{,}1$ cm).
3. **Contrôles** : $\widehat{HKJ} = 90^\circ - 27^\circ = 63^\circ$ (vrai) ; $[HK]$ est l'hypoténuse, le plus long côté (faux pour $[JK]$).

::: resultat
Vraies : $JK = 9 \times \sin 27^\circ \approx 4{,}1$ cm ; $HJ = 9 \times \cos 27^\circ \approx 8{,}0$ cm ; l'angle $\widehat{HKJ}$ mesure $63^\circ$.
:::

::: attention Erreur fréquente
Diviser par le cosinus alors que l'hypoténuse est connue : on ne divise que si la longueur cherchée est au dénominateur.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : angle et problèmes
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Retrouver un angle",
        "partie": _P[3],
        "enonce": r"Le triangle $DFG$ est rectangle en $F$, avec $DF = 4$ cm et $DG = 9$ cm. Quelle est la mesure de l'angle $\widehat{FDG}$, arrondie au degré ?",
        "choix": [r"$64^\circ$", r"$26^\circ$", r"$24^\circ$", r"$0{,}44^\circ$"],
        "bonne": 0,
        "explication": r"""1. **Choisir le rapport** : pour l'angle en $D$, on connaît le côté adjacent $DF$ et l'hypoténuse $DG$ : cosinus (figure).
2. **Calculer le rapport** : $\cos \widehat{FDG} = \dfrac{4}{9} \approx 0{,}444$.
3. **Retrouver l'angle** : $\widehat{FDG} = \cos^{-1}\left(\dfrac{4}{9}\right) \approx 63{,}6^\circ$, soit $64^\circ$ au degré.

::: resultat
$\widehat{FDG} \approx 64^\circ$.
:::

::: attention Erreur fréquente
Utiliser $\sin^{-1}$ ($26^\circ$, c'est l'autre angle aigu) ou $\tan^{-1}$ ($24^\circ$), ou donner le rapport $0{,}44$ comme mesure d'angle.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "L'autre angle aigu",
        "partie": _P[3],
        "enonce": r"Un triangle rectangle a un angle aigu de $28{,}6^\circ$. Affirmation : « L'autre angle aigu mesure $61{,}4^\circ$. »",
        "reponse": True,
        "explication": r"""1. **Les angles d'un triangle** : leur somme vaut $180^\circ$ ; l'angle droit en prend $90^\circ$ (figure).
2. **Les deux angles aigus** : ils sont complémentaires, leur somme vaut $90^\circ$.
3. **Le calcul** : $90^\circ - 28{,}6^\circ = 61{,}4^\circ$ ; l'affirmation est vraie.

::: resultat
Vrai : $90^\circ - 28{,}6^\circ = 61{,}4^\circ$.
:::

::: attention Erreur fréquente
Calculer $180^\circ - 28{,}6^\circ = 151{,}4^\circ$ en oubliant l'angle droit.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Avec la tangente inverse",
        "partie": _P[3],
        "enonce": r"Le triangle $WXZ$ est rectangle en $X$, avec $WX = 7$ cm et $XZ = 3$ cm. Calculer la mesure de l'angle $\widehat{XWZ}$, arrondie au dixième de degré.",
        "nature": "nombre",
        "reponses": ["23,2"],
        "acceptees": ["23,2"],
        "refusees": ["66,8", "25,4", "64,6"],
        "unite": "°",
        "placeholder": "au dixième de degré",
        "explication": r"""1. **Choisir le rapport** : pour l'angle en $W$, $[WX]$ est le côté adjacent ($7$ cm) et $[XZ]$ le côté opposé ($3$ cm) : tangente (figure).
2. **Calculer le rapport** : $\tan \widehat{XWZ} = \dfrac{3}{7}$.
3. **Retrouver l'angle** : $\widehat{XWZ} = \tan^{-1}\left(\dfrac{3}{7}\right) \approx 23{,}2^\circ$.

::: resultat
$\widehat{XWZ} \approx 23{,}2^\circ$.
:::

::: attention Erreur fréquente
Inverser le quotient ($\tan^{-1}\left(\dfrac{7}{3}\right) \approx 66{,}8^\circ$, c'est l'angle en $Z$) ou utiliser $\sin^{-1}$ alors que l'hypoténuse n'est pas connue.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "La hauteur d'une tour",
        "partie": _P[4],
        "enonce": r"Une personne dont les yeux sont à $1{,}7$ m du sol se tient à $24$ m du pied d'une tour. Elle voit le sommet sous un angle d'élévation de $42^\circ$ (figure). Ranger dans l'ordre les étapes du calcul de la hauteur de la tour.",
        "figure": "c4_enonce",
        "etapes": [
            r"L'horizontale des yeux, la tour et la ligne de visée forment un triangle rectangle.",
            r"Pour l'angle de $42^\circ$, le côté adjacent mesure $24$ m et l'on cherche le côté opposé $h$ : tangente.",
            r"$\tan 42^\circ = \dfrac{h}{24}$, donc $h = 24 \times \tan 42^\circ \approx 21{,}6$ m.",
            r"On ajoute la hauteur des yeux : $21{,}6 + 1{,}7 = 23{,}3$ m.",
        ],
        "explication": r"""1. **Le triangle rectangle** : l'horizontale des yeux est perpendiculaire à la tour (figure).
2. **La tangente** : $h = 24 \times \tan 42^\circ \approx 21{,}61$ m ; c'est la hauteur au-dessus des yeux.
3. **La hauteur totale** : $21{,}61 + 1{,}7 \approx 23{,}3$ m.

::: resultat
La tour mesure environ $23{,}3$ m.
:::

::: attention Erreur fréquente
Oublier d'ajouter la hauteur des yeux : la tangente donne seulement la hauteur au-dessus de l'horizontale du regard.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Une route de pente 15 %",
        "partie": _P[4],
        "enonce": r"Une route a une pente de $15\ \%$. On note $\alpha$ l'angle qu'elle fait avec l'horizontale. Cocher les affirmations vraies.",
        "choix": [
            r"$\tan \alpha = 0{,}15$.",
            r"$\alpha \approx 8{,}5^\circ$.",
            r"$\alpha = 15^\circ$.",
            r"Pour $200$ m parcourus à l'horizontale, on monte de $30$ m.",
            r"Une pente de $100\ \%$ correspond à un angle de $90^\circ$.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **La pente** : $15\ \%$ signifie que l'on monte de $15$ m pour $100$ m à l'horizontale : $\tan \alpha = \dfrac{15}{100} = 0{,}15$ (vrai) (figure).
2. **L'angle** : $\alpha = \tan^{-1}(0{,}15) \approx 8{,}5^\circ$ (vrai, et non $15^\circ$) ; pour $200$ m à l'horizontale : $200 \times 0{,}15 = 30$ m (vrai).
3. **Pente de $100\ \%$** : $\tan \alpha = 1$, donc $\alpha = 45^\circ$ : on monte autant qu'on avance (faux pour $90^\circ$).

::: resultat
Vraies : $\tan \alpha = 0{,}15$ ; $\alpha \approx 8{,}5^\circ$ ; pour $200$ m à l'horizontale, on monte de $30$ m.
:::

::: attention Erreur fréquente
Prendre le pourcentage de pente pour un angle en degrés : la pente est $100 \times \tan \alpha$.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Les côtés et les rapports",
        "intro": "Nommer l'hypoténuse, le côté adjacent et le côté opposé ; écrire cosinus, sinus et tangente.",
        "duree": 7,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Calculer une longueur",
        "intro": "Choisir le rapport, écrire l'égalité, multiplier ou diviser, arrondir à la fin.",
        "duree": 8,
        "parties": _P[2:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Calculer un angle, problèmes concrets",
        "intro": "Retrouver un angle avec la calculatrice, puis résoudre des problèmes d'élévation et de pente.",
        "duree": 8,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
