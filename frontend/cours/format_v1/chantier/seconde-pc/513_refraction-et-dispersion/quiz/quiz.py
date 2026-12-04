# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Réfraction et dispersion » (physique-chimie Seconde, notion 513).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py.
Le cours n'a que deux grandes sections ; les parties sont ses six sous-parties (titres « 1. … » à « 5. … » de la
section I, puis la section II), pour un bilan de fin plus précis ; quiz _P[0:3], _P[3:5], _P[5:6].
Données différentes du cours, des exercices et de la fiche : surface d'un lac ; miroir à 20° de la surface ;
glycérine (2,04 × 10⁸ m/s) ; glace, saphir, moissanite ; deux miroirs en angle droit (28°) ; quartz (1,54) ;
air → eau sous 70° ; hublot verre 1,52 → eau de mer 1,34 sous 40° ; fontaine (eau → air sous 40°) ; huile de silicone
(pente 0,71) ; verre crown (1,514 et 1,532, 60°) ; lustre, jet d'arrosage, route brûlante, spectroscope ; plaque de verre.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_513", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 513,
    "titre": "Réfraction et dispersion",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : vocabulaire, réflexion, indice
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Un rayon perpendiculaire",
        "partie": _P[0],
        "enonce": r"Un rayon de soleil arrive perpendiculairement à la surface calme d'un lac. Son angle d'incidence vaut :",
        "choix": [
            r"$0°$",
            r"$90°$",
            r"$45°$",
            r"$180°$",
        ],
        "bonne": 0,
        "explication": r"""1. **La référence** : l'angle d'incidence se mesure entre le rayon incident et la normale, la droite perpendiculaire à la surface au point d'incidence (figure).
2. **Le rayon** : il arrive perpendiculairement à la surface : il est confondu avec la normale.
3. **Conclure** : l'angle entre le rayon et la normale est nul : $i_1 = 0°$ ; le rayon entre dans l'eau sans être dévié.

::: resultat
$i_1 = 0°$.
:::

::: attention Erreur fréquente
Répondre $90°$ en mesurant l'angle à partir de la surface : les angles se mesurent toujours à partir de la normale.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Un rayon rasant sur un miroir",
        "partie": _P[1],
        "enonce": r"Un rayon laser arrive sur un miroir plan en faisant un angle de $20°$ avec la surface du miroir (figure). L'angle de réflexion vaut $20°$.",
        "figure": "a2_enonce",
        "reponse": False,
        "explication": r"""1. **L'angle d'incidence** : il se mesure à partir de la normale : $i_1 = 90° - 20° = 70°$ (figure).
2. **La loi de la réflexion** : $r = i_1 = 70°$.
3. **Conclure** : le rayon réfléchi fait $70°$ avec la normale, et $20°$ avec la surface du miroir. L'affirmation est fausse.

::: resultat
Faux : l'angle de réflexion vaut $70°$.
:::

::: attention Erreur fréquente
Prendre l'angle avec le miroir pour l'angle d'incidence : on trace d'abord la normale, puis on mesure à partir d'elle.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "L'indice de la glycérine",
        "partie": _P[2],
        "enonce": r"Dans la glycérine, la lumière se propage à $2{,}04 \times 10^{8}$ m/s. Avec $c = 3{,}00 \times 10^{8}$ m/s, calculer l'indice de réfraction de la glycérine, à $0{,}01$ près.",
        "nature": "nombre",
        "reponses": ["1,47"],
        "acceptees": ["1,47", "1,470"],
        "refusees": ["0,68", "6,12", "0,96"],
        "tolerance": 0.01,
        "unite": "",
        "placeholder": "indice",
        "explication": r"""1. **La définition** : $n = \dfrac{c}{v}$, quotient de la vitesse dans le vide par la vitesse dans le milieu (figure).
2. **Calculer** : $n = \dfrac{3{,}00 \times 10^{8}}{2{,}04 \times 10^{8}} \approx 1{,}47$.
3. **Vérifier** : $n > 1$ et sans unité : la lumière est $1{,}47$ fois plus lente dans la glycérine que dans le vide.

::: resultat
$n \approx 1{,}47$.
:::

::: attention Erreur fréquente
Calculer $\dfrac{v}{c} \approx 0{,}68$ : un indice est toujours supérieur ou égal à $1$ ; c'est $c$ que l'on divise par $v$.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Indice et vitesse",
        "partie": _P[2],
        "enonce": r"Associer chaque milieu à la vitesse de la lumière dans ce milieu ($c = 3{,}00 \times 10^{8}$ m/s).",
        "gauche": [
            r"air ($n = 1{,}00$)",
            r"glace ($n = 1{,}31$)",
            r"saphir ($n = 1{,}77$)",
            r"moissanite ($n = 2{,}65$)",
        ],
        "droite": [
            r"$3{,}00 \times 10^{8}$ m/s",
            r"$2{,}29 \times 10^{8}$ m/s",
            r"$1{,}69 \times 10^{8}$ m/s",
            r"$1{,}13 \times 10^{8}$ m/s",
        ],
        "explication": r"""1. **La relation** : $v = \dfrac{c}{n}$ : plus l'indice est grand, plus la lumière est lente (figure).
2. **Calculer** : air : $\dfrac{3{,}00}{1{,}00} = 3{,}00$ ; glace : $\dfrac{3{,}00}{1{,}31} \approx 2{,}29$ (en $10^{8}$ m/s).
3. **Calculer encore** : saphir : $\dfrac{3{,}00}{1{,}77} \approx 1{,}69$ ; moissanite : $\dfrac{3{,}00}{2{,}65} \approx 1{,}13$ (en $10^{8}$ m/s).

::: resultat
Air : $3{,}00 \times 10^{8}$ m/s ; glace : $2{,}29 \times 10^{8}$ m/s ; saphir : $1{,}69 \times 10^{8}$ m/s ; moissanite : $1{,}13 \times 10^{8}$ m/s.
:::

::: attention Erreur fréquente
Associer le plus grand indice à la plus grande vitesse : l'indice mesure le ralentissement de la lumière ; plus il est grand, plus elle est lente.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Deux miroirs en angle droit",
        "partie": _P[1],
        "enonce": r"Deux miroirs plans forment un angle droit : l'un est horizontal, l'autre vertical. Un rayon frappe d'abord le miroir horizontal avec un angle d'incidence de $28°$, puis le miroir vertical (figure). Cocher les affirmations vraies.",
        "figure": "a5_enonce",
        "choix": [
            r"Sur le miroir horizontal, l'angle de réflexion vaut $28°$.",
            r"Sur le miroir vertical, l'angle d'incidence vaut aussi $28°$.",
            r"Sur le miroir vertical, l'angle d'incidence vaut $62°$.",
            "Le rayon repart parallèle au rayon incident, en sens inverse : il revient vers la source.",
            "Le rayon repart perpendiculaire au rayon incident.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Premier miroir** : $r = i_1 = 28°$ (vrai) ; le rayon réfléchi fait $28°$ avec la normale verticale, donc $62°$ avec le miroir horizontal (figure).
2. **Second miroir** : sa normale est horizontale ; le rayon fait avec elle un angle de $90° - 28° = 62°$ : c'est l'angle d'incidence (vrai), et non $28°$ (faux).
3. **Le rayon sortant** : réfléchi à $62°$, il repart parallèle au rayon incident, en sens inverse (vrai), et non perpendiculaire (faux) : c'est le principe des catadioptres des vélos.

::: resultat
Vraies : sur le miroir horizontal, l'angle de réflexion vaut 28° ; sur le miroir vertical, l'angle d'incidence vaut 62° ; le rayon repart parallèle au rayon incident, en sens inverse.
:::

::: attention Erreur fréquente
Reprendre $28°$ sur le second miroir : chaque miroir a sa propre normale ; l'angle d'incidence se mesure par rapport à la normale du miroir rencontré.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : loi de la réfraction, test de la loi
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Entrer dans le quartz",
        "partie": _P[3],
        "enonce": r"Un rayon passe de l'air dans un bloc de quartz ($n = 1{,}54$) avec un angle d'incidence de $30°$. Le rayon réfracté :",
        "choix": [
            "se rapproche de la normale",
            "s'écarte de la normale",
            "n'est pas dévié",
            "repart entièrement dans l'air",
        ],
        "bonne": 0,
        "explication": r"""1. **Identifier** : la lumière passe de l'air ($n_1 = 1{,}00$) au quartz ($n_2 = 1{,}54$) : $n_2 > n_1$ (figure).
2. **Le sens** : vers un milieu plus réfringent, le rayon se rapproche de la normale : $i_2 < i_1$.
3. **Vérifier** : $\sin i_2 = \dfrac{\sin 30°}{1{,}54} \approx 0{,}325$, d'où $i_2 \approx 18{,}9°$, bien inférieur à $30°$.

::: resultat
Il se rapproche de la normale.
:::

::: attention Erreur fréquente
Retenir le sens à l'envers : en entrant dans un milieu d'indice plus grand, le rayon se rapproche de la normale ; il ne s'en écarte qu'en passant dans un milieu d'indice plus petit.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Des sinus, pas des angles",
        "partie": _P[3],
        "enonce": r"Pour un rayon qui passe de l'air dans l'eau ($n = 1{,}33$) avec un angle d'incidence de $70°$, on peut calculer l'angle de réfraction ainsi : $i_2 = \dfrac{70°}{1{,}33} \approx 52{,}6°$.",
        "reponse": False,
        "explication": r"""1. **La loi** : elle relie les sinus des angles : $1{,}00 \times \sin 70° = 1{,}33 \times \sin i_2$ (figure).
2. **Calculer** : $\sin i_2 = \dfrac{\sin 70°}{1{,}33} \approx 0{,}707$, d'où $i_2 \approx 45{,}0°$.
3. **Conclure** : diviser l'angle par l'indice donne $52{,}6°$, une valeur fausse. L'affirmation est fausse.

::: resultat
Faux : $i_2 \approx 45{,}0°$, et non $52{,}6°$.
:::

::: attention Erreur fréquente
Appliquer la loi aux angles au lieu des sinus : ce sont $\sin i_1$ et $\sin i_2$ qui sont proportionnels, pas $i_1$ et $i_2$.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le hublot d'un sous-marin",
        "partie": _P[3],
        "enonce": r"Au hublot d'un sous-marin, un rayon passe du verre ($n_1 = 1{,}52$) dans l'eau de mer ($n_2 = 1{,}34$) avec un angle d'incidence de $40°$ (figure). Calculer l'angle de réfraction, en degrés, à $0{,}1°$ près.",
        "figure": "b3_enonce",
        "nature": "nombre",
        "reponses": ["46,8"],
        "acceptees": ["46,8", "46,80"],
        "refusees": ["34,5", "45,4", "40"],
        "tolerance": 0.2,
        "unite": "°",
        "placeholder": "angle",
        "explication": r"""1. **Identifier** : la lumière vient du verre : $n_1 = 1{,}52$, $n_2 = 1{,}34$ et $i_1 = 40°$ (figure).
2. **Calculer** : $\sin i_2 = \dfrac{1{,}52 \times \sin 40°}{1{,}34} \approx 0{,}729$, d'où $i_2 \approx 46{,}8°$.
3. **Vérifier le sens** : l'eau de mer est moins réfringente que le verre : le rayon s'écarte de la normale, $i_2 > i_1$.

::: resultat
$i_2 \approx 46{,}8°$.
:::

::: attention Erreur fréquente
Inverser $n_1$ et $n_2$ ($i_2 \approx 34{,}5°$) : $n_1$ est l'indice du milieu d'où vient la lumière, ici le verre.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Le projecteur d'une fontaine",
        "partie": _P[3],
        "enonce": r"Un projecteur placé au fond d'une fontaine éclaire la surface de l'eau ($n = 1{,}33$) avec un angle d'incidence de $35°$. Ranger les étapes du calcul de l'angle de réfraction dans l'air.",
        "etapes": [
            "tracer la normale à la surface au point d'incidence",
            r"repérer $n_1 = 1{,}33$ (l'eau, d'où vient la lumière), $n_2 = 1{,}00$ et $i_1 = 35°$",
            r"calculer $\sin i_2 = \dfrac{n_1 \sin i_1}{n_2}$",
            r"en déduire $i_2$ avec la touche $\sin^{-1}$",
            "vérifier que le rayon s'écarte de la normale",
        ],
        "explication": r"""1. **Préparer** : tracer la normale, puis identifier les indices et l'angle d'incidence, mesuré à partir de la normale (figure).
2. **Calculer** : $\sin i_2 = \dfrac{1{,}33 \times \sin 35°}{1{,}00} \approx 0{,}763$, puis $i_2 \approx 49{,}7°$ avec la touche $\sin^{-1}$.
3. **Contrôler** : l'air est moins réfringent que l'eau : le rayon doit s'écarter de la normale ; $49{,}7° > 35°$ convient.

::: resultat
Normale → indices et angle d'incidence → $\sin i_2$ → touche $\sin^{-1}$ → contrôle du sens de la déviation.
:::

::: attention Erreur fréquente
Laisser la calculatrice en radians : $\sin 35$ y vaut environ $-0{,}428$ au lieu de $0{,}574$, et l'angle trouvé est faux.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "L'indice d'une huile",
        "partie": _P[4],
        "enonce": r"Pour une huile de silicone, un élève trace $\sin i_2$ en fonction de $\sin i_1$, la lumière venant de l'air (figure). La droite obtenue passe par l'origine et par le point $(0{,}70 \,;\, 0{,}50)$. Cocher les affirmations vraies.",
        "figure": "b5_enonce",
        "choix": [
            "La loi de la réfraction est vérifiée pour cette huile.",
            r"La pente de la droite vaut environ $0{,}71$.",
            "La lumière se propage plus vite dans l'huile que dans l'air.",
            r"Le graphique de $i_2$ en fonction de $i_1$ serait lui aussi une droite passant par l'origine.",
            r"L'indice de l'huile vaut environ $1{,}40$.",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **La loi** : les points sont alignés sur une droite passant par l'origine : $\sin i_2$ est proportionnel à $\sin i_1$ ; la loi est vérifiée (vrai) (figure).
2. **La pente et l'indice** : pente $= \dfrac{0{,}50}{0{,}70} \approx 0{,}71$ (vrai) ; elle vaut $\dfrac{n_1}{n_2}$, d'où $n_2 = \dfrac{0{,}70}{0{,}50} = 1{,}40$ (vrai).
3. **Les pièges** : $n_2 > 1$ : la lumière est plus lente dans l'huile (faux) ; ce sont les sinus qui sont proportionnels, pas les angles (faux).

::: resultat
Vraies : la loi de la réfraction est vérifiée ; la pente vaut environ 0,71 ; l'indice de l'huile vaut environ 1,40.
:::

::: attention Erreur fréquente
Lire l'indice directement sur la pente ($0{,}71$) : la pente vaut $\dfrac{n_1}{n_2}$ ; l'indice de l'huile est son inverse, ici $1{,}40$.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : dispersion
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Un indice qui dépend de la couleur",
        "partie": _P[5],
        "enonce": r"Dans un verre, l'indice de réfraction est le plus grand pour la lumière :",
        "choix": [
            "violette",
            "rouge",
            "verte",
            "aucune : il est le même pour toutes les couleurs",
        ],
        "bonne": 0,
        "explication": r"""1. **La dispersion** : dans un milieu dispersif comme le verre, l'indice dépend de la longueur d'onde (figure).
2. **Le sens** : il est d'autant plus grand que la longueur d'onde est courte.
3. **Conclure** : le violet, de plus courte longueur d'onde, a l'indice le plus grand ; le rouge, le plus petit.

::: resultat
La lumière violette.
:::

::: attention Erreur fréquente
Penser que l'indice est le même pour toutes les couleurs : la différence est faible, quelques centièmes, mais c'est elle qui sépare les couleurs.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Quelle couleur est la plus déviée ?",
        "partie": _P[5],
        "enonce": r"En traversant un prisme, la lumière rouge est plus déviée que la lumière violette.",
        "reponse": False,
        "explication": r"""1. **Les indices** : l'indice du verre est plus grand pour le violet que pour le rouge (figure).
2. **La déviation** : plus l'indice est grand, plus la lumière est déviée à chaque réfraction.
3. **Conclure** : le violet est le plus dévié, le rouge le moins dévié. L'affirmation est fausse.

::: resultat
Faux : c'est le violet qui est le plus dévié.
:::

::: attention Erreur fréquente
Associer grande longueur d'onde et forte déviation : c'est l'inverse ; le rouge, de grande longueur d'onde, est le moins dévié.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le violet dans un verre crown",
        "partie": _P[5],
        "enonce": r"Un verre crown a pour indice $1{,}514$ pour le rouge et $1{,}532$ pour le violet. Un pinceau de lumière blanche arrive de l'air sur ce verre avec un angle d'incidence de $60°$. Calculer l'angle de réfraction du violet, en degrés, à $0{,}1°$ près.",
        "nature": "nombre",
        "reponses": ["34,4"],
        "acceptees": ["34,4", "34,40"],
        "refusees": ["34,9", "39,2", "25,6"],
        "tolerance": 0.2,
        "unite": "°",
        "placeholder": "angle",
        "explication": r"""1. **Identifier** : pour le violet, $n_1 = 1{,}00$, $n_2 = 1{,}532$ et $i_1 = 60°$ (figure).
2. **Calculer** : $\sin i_2 = \dfrac{\sin 60°}{1{,}532} \approx 0{,}565$, d'où $i_2 \approx 34{,}4°$.
3. **Comparer** : pour le rouge, $\dfrac{\sin 60°}{1{,}514} \approx 0{,}572$ donne $34{,}9°$ : le violet, réfracté plus près de la normale, est plus dévié.

::: resultat
$i_2 \approx 34{,}4°$ pour le violet.
:::

::: attention Erreur fréquente
Prendre l'indice du rouge ($34{,}9°$) : chaque radiation a son propre indice ; celui du violet est le plus grand.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Couleurs et mirages",
        "partie": _P[5],
        "enonce": r"Associer chaque observation à son explication.",
        "gauche": [
            "les éclats colorés d'un lustre en cristal",
            "un arc-en-ciel dans le jet d'un tuyau d'arrosage",
            "une « flaque » qui recule sur une route brûlante",
            "les couleurs étalées par un spectroscope à réseau",
        ],
        "droite": [
            "des prismes de verre taillé dispersent la lumière",
            "des gouttelettes d'eau dispersent la lumière du Soleil",
            "l'indice de l'air varie avec sa température",
            "des traits très fins et serrés décomposent la lumière",
        ],
        "explication": r"""1. **Dispersion par réfraction** : les pendeloques taillées du lustre et les gouttelettes du jet se comportent comme de petits prismes : elles séparent les radiations de la lumière blanche (figure).
2. **Le mirage** : au-dessus de la route chaude, l'indice de l'air varie avec la température : la lumière du ciel se courbe progressivement et semble venir du sol.
3. **Le réseau** : ses traits très fins et serrés décomposent la lumière par un autre phénomène que la réfraction.

::: resultat
Lustre : prismes de verre taillé ; jet d'arrosage : gouttelettes d'eau ; route brûlante : indice de l'air variable ; spectroscope : traits très fins et serrés.
:::

::: attention Erreur fréquente
Croire qu'il y a de l'eau sur la route : la « flaque » est l'image du ciel, due à la lumière courbée par l'air chaud ; elle recule quand on avance.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Pourquoi une plaque ne fait pas d'arc-en-ciel",
        "partie": _P[5],
        "enonce": r"Un pinceau de lumière blanche traverse une épaisse plaque de verre à faces parallèles (figure). Cocher les affirmations vraies.",
        "figure": "c5_enonce",
        "choix": [
            "Dans la plaque, le violet et le rouge suivent des chemins légèrement différents.",
            "En sortant, chaque radiation repart parallèle au pinceau incident.",
            "La plaque étale la lumière blanche en un large spectre, comme un prisme.",
            "Un prisme sépare mieux les couleurs : ses deux faces ne sont pas parallèles et les deux déviations s'ajoutent.",
            "Dans le vide, l'indice dépend lui aussi de la longueur d'onde.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **À l'entrée** : l'indice du verre dépend de la couleur : le violet est un peu plus dévié que le rouge et leurs chemins se séparent légèrement (vrai) (figure).
2. **À la sortie** : la face de sortie est parallèle à celle d'entrée : chaque radiation repart parallèle au pinceau incident (vrai) ; les couleurs, à peine décalées, se superposent et la lumière reste blanche (faux).
3. **Le prisme et le vide** : dans un prisme, les faces sont inclinées et les deux déviations s'ajoutent : les couleurs s'écartent de plus en plus (vrai) ; le vide n'est pas dispersif, son indice vaut exactement $1$ (faux).

::: resultat
Vraies : dans la plaque, le violet et le rouge suivent des chemins légèrement différents ; chaque radiation ressort parallèle au pinceau incident ; un prisme sépare mieux les couleurs.
:::

::: attention Erreur fréquente
Croire que tout objet transparent produit un arc-en-ciel : une plaque à faces parallèles ne sépare presque pas les couleurs ; il faut des faces inclinées, comme celles d'un prisme.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Vocabulaire, réflexion et indice",
        "intro": "Dioptre, normale et angles, loi de la réflexion, indice de réfraction et vitesse de la lumière.",
        "duree": 7,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "La loi de la réfraction",
        "intro": "Loi de Snell-Descartes, sens de la déviation, calcul d'un angle, vérification de la loi et mesure d'un indice.",
        "duree": 8,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "La dispersion de la lumière blanche",
        "intro": "Indice et longueur d'onde, déviation des couleurs, prismes, gouttes d'eau, mirages et réseaux.",
        "duree": 7,
        "parties": _P[5:6],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
