# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Translations, agrandissements et réductions » (4e, notion 288).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py.
Parties = les sept sections du cours ; quiz _P[0:2] (translation, parallélogramme), _P[2:4] (conservation,
frises et pavages), _P[4:7] (agrandissement, échelle, aires).
Données différentes du cours, des exercices et de la fiche (lettres N, S, T, U, V, W, X, Y, Z ; aucune lettre
du cours ni des exercices) : N(0 ; 0) → N'(5 ; 1) et W(3 ; 2) ; S(−1 ; 2) → S'(3 ; 0) ; NN' = 6,5 cm, NW = 4,2 cm ;
frise de 9 motifs, pas de 2,8 cm ; pavage 4 vers la droite / 2 vers la droite et 3 vers le haut ; coefficient
1,4 ; pentagone de 17 cm réduit à 0,6 ; carte au 1/25 000, 7 cm ; triangle de 3,25 cm² agrandi à 4 ;
maquette au 1/87.
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_288", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 288,
    "titre": "Translations, agrandissements et réductions",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : translation, parallélogramme
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "L'image d'un point",
        "partie": _P[0],
        "enonce": r"Sur le quadrillage ci-dessous, une translation transforme le point $N$ en $N'$. Quel point est l'image du point $W$ ?",
        "figure": "a1",
        "choix": [r"$X$", r"$Y$", r"$Z$", r"$U$"],
        "bonne": 0,
        "explication": r"""1. **Lire le déplacement de $N$ à $N'$** : $5$ carreaux vers la droite et $1$ vers le haut (figure).
2. **L'appliquer à partir de $W$** : $5$ carreaux vers la droite, puis $1$ vers le haut.
3. **Contrôler** : la flèche de $W$ à son image est identique à celle de $N$ à $N'$ : même direction, même sens, même longueur.

::: resultat
L'image du point $W$ est le point $X$.
:::

::: attention Erreur fréquente
Oublier le déplacement vertical (point $Z$) ou le compter vers le bas (point $Y$) : on applique **tout** le déplacement.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "L'ordre des lettres",
        "partie": _P[1],
        "enonce": r"Si la translation qui transforme $V$ en $V'$ transforme $T$ en $T'$, alors $VV'TT'$ est un parallélogramme.",
        "reponse": False,
        "explication": r"""1. **Rappeler la propriété** : si la translation transforme $V$ en $V'$ et $T$ en $T'$, alors $VV'T'T$ est un parallélogramme (figure).
2. **Suivre l'ordre proposé** : $VV'TT'$ relie $V'$ à $T$, puis $T$ à $T'$ ; les côtés $[V'T]$ et $[T'V]$ se croisent.
3. **Conclure** : $VV'TT'$ est un quadrilatère croisé ; le parallélogramme se nomme $VV'T'T$.

::: resultat
Faux : c'est $VV'T'T$ qui est un parallélogramme.
:::

::: attention Erreur fréquente
Écrire les points dans l'ordre « départ, image, départ, image » : on fait le tour de la figure, $V$, $V'$, $T'$, $T$.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Translation dans un repère",
        "partie": _P[0],
        "enonce": r"Dans un repère, la translation $t$ transforme le point $S(-1 ; 2)$ en $S'(3 ; 0)$. Associer chaque point à son image par $t$.",
        "gauche": [r"$N(2 ; 5)$", r"$U(0 ; -1)$", r"$W(-3 ; 1)$", r"$Z(5 ; 2)$"],
        "droite": [r"$(6 ; 3)$", r"$(4 ; -3)$", r"$(1 ; -1)$", r"$(9 ; 0)$"],
        "explication": r"""1. **Lire le déplacement** de $S$ à $S'$ : l'abscisse passe de $-1$ à $3$, soit $+4$ ; l'ordonnée passe de $2$ à $0$, soit $-2$ (figure).
2. **L'appliquer à chaque point** : on ajoute $4$ à l'abscisse et on retire $2$ à l'ordonnée.
3. **Calculer** : $N(2 ; 5)$ donne $(6 ; 3)$ ; $U(0 ; -1)$ donne $(4 ; -3)$ ; $W(-3 ; 1)$ donne $(1 ; -1)$ ; $Z(5 ; 2)$ donne $(9 ; 0)$.

::: resultat
$N \to (6 ; 3)$ ; $U \to (4 ; -3)$ ; $W \to (1 ; -1)$ ; $Z \to (9 ; 0)$.
:::

::: attention Erreur fréquente
Échanger les deux déplacements : le déplacement horizontal change l'abscisse, le déplacement vertical change l'ordonnée.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Un côté du parallélogramme",
        "partie": _P[1],
        "enonce": r"La translation qui transforme $N$ en $N'$ transforme $W$ en $W'$. On sait que $NN' = 6{,}5$ cm et $NW = 4{,}2$ cm. Combien mesure $N'W'$, en cm ?",
        "nature": "nombre",
        "reponses": ["4,2"],
        "acceptees": ["4,2", "4.2"],
        "refusees": ["6,5", "10,7", "2,3", "13"],
        "unite": "cm",
        "placeholder": "une longueur en cm",
        "explication": r"""1. **Le parallélogramme** : la translation transforme $N$ en $N'$ et $W$ en $W'$, donc $NN'W'W$ est un parallélogramme (figure).
2. **Repérer les côtés opposés** : $[N'W']$ est opposé à $[NW]$, et $[WW']$ est opposé à $[NN']$.
3. **Conclure** : des côtés opposés ont la même longueur, donc $N'W' = NW = 4{,}2$ cm, et $WW' = NN' = 6{,}5$ cm.

::: resultat
$N'W' = 4{,}2$ cm.
:::

::: attention Erreur fréquente
Répondre $6{,}5$ cm : c'est la longueur du déplacement, celle de $[WW']$, pas celle de $[N'W']$.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le parallélogramme associé",
        "partie": _P[1],
        "enonce": r"La translation qui transforme $V$ en $V'$ transforme $X$ en $X'$ ; le point $X$ n'est pas sur la droite $(VV')$. Cocher les affirmations vraies.",
        "choix": [
            r"$VV'X'X$ est un parallélogramme.",
            r"$XX' = VV'$ et $(XX') \parallel (VV')$.",
            r"Les segments $[VX']$ et $[V'X]$ ont le même milieu.",
            r"Pour construire $X'$ au compas, on trace l'arc de cercle de centre $X$ et de rayon $VX$.",
            r"Si $X$ était sur la droite $(VV')$, le point $X'$ n'existerait pas.",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **La propriété du cours** : $VV'X'X$ est un parallélogramme, donc ses côtés opposés sont parallèles et de même longueur : $XX' = VV'$ et $(XX') \parallel (VV')$ (figure).
2. **Les diagonales** : celles du parallélogramme $VV'X'X$ sont $[VX']$ et $[V'X]$ ; elles se coupent en leur milieu.
3. **La construction et le cas aligné** : l'arc de centre $X$ a pour rayon $VV'$, et non $VX$ ; si $X$ est sur $(VV')$, $X'$ existe toujours, le parallélogramme est « aplati ».

::: resultat
Vraies : $VV'X'X$ est un parallélogramme ; $XX' = VV'$ et $(XX') \parallel (VV')$ ; $[VX']$ et $[V'X]$ ont le même milieu.
:::

::: attention Erreur fréquente
Prendre $VX$ comme rayon de l'arc de centre $X$ : de $X$ à $X'$, on reporte la longueur du déplacement, $VV'$.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : conservation, frises et pavages
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "L'effet miroir",
        "partie": _P[2],
        "enonce": r"Quelle transformation **retourne** la figure, comme un miroir ?",
        "choix": [r"la symétrie axiale", r"la symétrie centrale", r"la translation", r"l'agrandissement"],
        "bonne": 0,
        "explication": r"""1. **La symétrie axiale** : la figure est retournée de l'autre côté de l'axe, comme dans un miroir (figure).
2. **La symétrie centrale** : la figure fait un demi-tour autour du centre, sans être retournée.
3. **La translation et l'agrandissement** : la translation fait glisser la figure ; l'agrandissement change sa taille, pas son sens.

::: resultat
C'est la symétrie axiale.
:::

::: attention Erreur fréquente
Confondre demi-tour et retournement : après un demi-tour, on retrouve la figure en la faisant tourner dans le plan ; après une symétrie axiale, il faudrait la retourner.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Symétrie centrale et orientation",
        "partie": _P[2],
        "enonce": r"Comme une translation, une symétrie centrale garde l'orientation de la figure : la figure n'a pas tourné.",
        "reponse": False,
        "explication": r"""1. **La translation** : chaque point glisse du même déplacement ; la figure garde la même orientation (figure).
2. **La symétrie centrale** : le centre est le milieu de chaque segment qui joint un point à son image ; la figure fait un **demi-tour**.
3. **Conclure** : après une symétrie centrale, la figure est tournée d'un demi-tour, même si ses longueurs, ses angles et son aire sont conservés.

::: resultat
Faux : une symétrie centrale fait faire un demi-tour à la figure.
:::

::: attention Erreur fréquente
Croire que conserver les longueurs et les aires suffit pour avoir une translation : il faut aussi garder la même orientation.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le dernier motif d'une frise",
        "partie": _P[3],
        "enonce": r"Une frise est faite de $9$ motifs identiques ; chaque motif s'obtient en faisant glisser le précédent de $2{,}8$ cm vers la droite. De combien de centimètres le motif $1$ a-t-il glissé pour arriver sur le motif $9$ ?",
        "nature": "nombre",
        "reponses": ["22,4"],
        "acceptees": ["22,4", "22.4"],
        "refusees": ["25,2", "2,8", "9", "11,8"],
        "unite": "cm",
        "placeholder": "une longueur en cm",
        "explication": r"""1. **Compter les décalages** : du motif $1$ au motif $9$, on applique $9 - 1 = 8$ fois la translation (figure).
2. **Chaque décalage** mesure $2{,}8$ cm vers la droite.
3. **Multiplier** : $8 \times 2{,}8 = 22{,}4$ cm.

::: resultat
Le motif $1$ a glissé de $22{,}4$ cm vers la droite.
:::

::: attention Erreur fréquente
Calculer $9 \times 2{,}8 = 25{,}2$ cm : il y a un décalage de moins que de motifs.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Deux translations à la suite",
        "partie": _P[3],
        "enonce": r"Dans ce pavage, on passe d'une pièce à sa voisine de droite par la translation de $4$ carreaux vers la droite, et à sa voisine du dessus par la translation de $2$ carreaux vers la droite et $3$ vers le haut. Quelle translation unique fait passer de la pièce $1$ à la pièce $2$ ?",
        "figure": "b4",
        "choix": [
            r"$6$ carreaux vers la droite et $3$ vers le haut",
            r"$4$ carreaux vers la droite et $3$ vers le haut",
            r"$2$ carreaux vers la droite et $3$ vers le haut",
            r"$6$ carreaux vers la droite, sans monter",
        ],
        "bonne": 0,
        "explication": r"""1. **Décomposer le trajet** : de la pièce $1$, on passe à sa voisine de droite, puis à la voisine du dessus de celle-ci, qui est la pièce $2$ (figure).
2. **Additionner les déplacements horizontaux** : $4 + 2 = 6$ carreaux vers la droite.
3. **Additionner les déplacements verticaux** : $0 + 3 = 3$ carreaux vers le haut.

::: resultat
$6$ carreaux vers la droite et $3$ vers le haut.
:::

::: attention Erreur fréquente
Oublier que la translation vers la pièce du dessus décale aussi de $2$ carreaux vers la droite.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Translation et symétries",
        "partie": _P[2],
        "enonce": r"Cocher les affirmations vraies.",
        "choix": [
            r"Une symétrie axiale, une symétrie centrale et une translation conservent toutes les longueurs.",
            r"Seule la translation conserve les aires.",
            r"Dans une symétrie de centre $Z$, le point $Z$ est le milieu du segment qui joint un point à son image.",
            r"Par une translation, l'image d'une droite peut lui être perpendiculaire.",
            r"Une figure et son image ont la même taille, la même orientation, et tous leurs points ont glissé du même déplacement : c'est une translation.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Ce que conservent les trois transformations** : les longueurs, les angles et les aires ; aucune ne les modifie (figure).
2. **Ce qui les distingue** : la symétrie axiale retourne la figure ; la symétrie centrale lui fait faire un demi-tour autour de son centre, milieu de chaque segment qui joint un point à son image ; la translation la fait glisser.
3. **Droites et reconnaissance** : par une translation, l'image d'une droite lui est parallèle ; même taille, même orientation et même déplacement pour tous les points : c'est une translation.

::: resultat
Vraies : les trois transformations conservent les longueurs ; le centre est le milieu ; même taille, même orientation et même déplacement : translation.
:::

::: attention Erreur fréquente
Croire que seule la translation conserve les aires : les deux symétries les conservent aussi.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : agrandissement, échelle, aires
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Les angles d'un agrandissement",
        "partie": _P[4],
        "enonce": r"Un triangle est agrandi avec le coefficient $1{,}4$. Que deviennent ses angles ?",
        "choix": [r"Ils ne changent pas.", r"Ils sont multipliés par $1{,}4$.", r"Ils augmentent de $1{,}4^\circ$.",
                  r"Ils sont multipliés par $1{,}4 \times 1{,}4$."],
        "bonne": 0,
        "explication": r"""1. **Ce que fait un agrandissement** : toutes les longueurs sont multipliées par $1{,}4$ (figure).
2. **La forme est conservée** : la figure agrandie a les mêmes angles que la figure de départ.
3. **Contrôler avec la somme des angles** : multipliés par $1{,}4$, ils donneraient $180^\circ \times 1{,}4 = 252^\circ$, impossible dans un triangle.

::: resultat
Les angles ne changent pas.
:::

::: attention Erreur fréquente
Multiplier les angles par $k$ : seules les longueurs sont multipliées par $k$.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le périmètre d'une réduction",
        "partie": _P[4],
        "enonce": r"Un pentagone de périmètre $17$ cm est réduit avec le coefficient $0{,}6$. Quel est le périmètre de la réduction, en cm ?",
        "nature": "nombre",
        "reponses": ["10,2"],
        "acceptees": ["10,2", "10.2"],
        "refusees": ["28,3", "16,4", "6,12", "10"],
        "unite": "cm",
        "placeholder": "une longueur en cm",
        "explication": r"""1. **Chaque côté est multiplié par $0{,}6$** (figure).
2. **Le périmètre aussi** : c'est la somme des côtés, il est donc multiplié par $0{,}6$.
3. **Calculer** : $17 \times 0{,}6 = 10{,}2$ cm ; contrôle : $0{,}6 < 1$, le périmètre diminue.

::: resultat
Le périmètre de la réduction est $10{,}2$ cm.
:::

::: attention Erreur fréquente
Diviser par $0{,}6$ (environ $28{,}3$ cm) : réduire avec le coefficient $0{,}6$, c'est **multiplier** par $0{,}6$.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Une distance sur une carte",
        "partie": _P[5],
        "enonce": r"Sur une carte à l'échelle $\dfrac{1}{25\,000}$, deux villages sont à $7$ cm l'un de l'autre. Quelle est la distance réelle entre ces villages, en km ?",
        "nature": "nombre",
        "reponses": ["1,75"],
        "acceptees": ["1,75", "1.75"],
        "refusees": ["175000", "17,5", "0,175", "1750", "175"],
        "unite": "km",
        "placeholder": "une distance en km",
        "explication": r"""1. **Lire l'échelle** : $1$ cm sur la carte représente $25\,000$ cm en réalité (figure).
2. **Multiplier** : $7 \times 25\,000 = 175\,000$ cm.
3. **Convertir** : $175\,000$ cm $= 1\,750$ m $= 1{,}75$ km.

::: resultat
Les deux villages sont à $1{,}75$ km l'un de l'autre.
:::

::: attention Erreur fréquente
S'arrêter à $175\,000$ : c'est une distance en centimètres, et la question demande des kilomètres.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "L'aire d'un triangle agrandi",
        "partie": _P[6],
        "enonce": r"Un triangle d'aire $3{,}25$ cm² est agrandi avec le coefficient $4$. Son aire devient $52$ cm².",
        "reponse": True,
        "explication": r"""1. **Effet sur les longueurs** : elles sont multipliées par $4$ (figure).
2. **Effet sur les aires** : elles sont multipliées par $4 \times 4 = 16$.
3. **Calculer** : $3{,}25 \times 16 = 52$ cm².

::: resultat
Vrai : l'aire devient $52$ cm².
:::

::: attention Erreur fréquente
Multiplier l'aire par $4$ ($13$ cm²) : les aires sont multipliées par $k^2$.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "La maquette de locomotive",
        "partie": _P[5],
        "enonce": r"La maquette d'une locomotive est à l'échelle $\dfrac{1}{87}$. Cocher les affirmations vraies.",
        "choix": [
            r"La maquette est une réduction de coefficient $\dfrac{1}{87}$.",
            r"Une locomotive de $20$ m de long mesure environ $23$ cm sur la maquette.",
            r"Une porte de $2{,}1$ cm sur la maquette mesure $2{,}1 \times 87 = 182{,}7$ m en réalité.",
            r"Les angles de la maquette sont $87$ fois plus petits que ceux de la locomotive.",
            r"Une vitre de la maquette a une aire $87$ fois plus petite que celle de la vraie vitre.",
        ],
        "bonnes": [0, 1],
        "explication": r"""1. **L'échelle** : $\dfrac{1}{87}$ est le coefficient de réduction ; $1$ cm sur la maquette représente $87$ cm en réalité (figure).
2. **Les longueurs** : $20$ m $= 2\,000$ cm et $2\,000 \div 87 \approx 23$ cm ; pour la porte, $2{,}1 \times 87 = 182{,}7$ **cm**, soit environ $1{,}8$ m.
3. **Angles et aires** : les angles sont conservés ; les aires sont divisées par $87 \times 87 = 7\,569$, et non par $87$.

::: resultat
Vraies : c'est une réduction de coefficient $\dfrac{1}{87}$ ; la locomotive mesure environ $23$ cm sur la maquette.
:::

::: attention Erreur fréquente
Changer d'unité sans le voir : $2{,}1$ cm $\times 87$ donne des **centimètres**, pas des mètres.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Translation et parallélogramme",
        "intro": "Le glissement d'une translation, sur quadrillage et dans un repère, puis le parallélogramme associé.",
        "duree": 7,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Conservation, frises et pavages",
        "intro": "Ce que conserve une translation, la comparaison avec les symétries, puis les frises et les pavages.",
        "duree": 7,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Agrandir, réduire, utiliser une échelle",
        "intro": "Coefficient k, périmètre, échelle d'une carte ou d'une maquette, effet sur les aires.",
        "duree": 8,
        "parties": _P[4:7],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
