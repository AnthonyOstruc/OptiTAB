# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Transformations du plan » (3e, notion 246).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py.
Parties = les neuf sections du cours ; quiz _P[0:4] (symétries et translation), _P[4:7] (rotation, conservation,
homothétie), _P[7:9] (agrandissement-réduction, frises, pavages, rosaces).
Données différentes du cours (k = 3, -2, -0,5 ; rosace de 6 ; pyramide coupée à mi-hauteur), des exercices (k = 2,
2,5, -2,5, 1/3, 4, 0,5, -0,25, 8 ; rosace de 8 ; logo 3-4-5 ; maquette 1/100 ; pyramide) et de la fiche : EFGH ; droite (l) ;
2,7 cm ; LMN et 5 carreaux à droite, 2 vers le bas ; UVRS ; rotation horaire de (2 ; 3) ; angle d'environ 72° ;
k = -1,5 et 4,2 cm ; k = 0,7 / -3 / 1,2 / -0,6 ; 70° et 3 cm ; aire 8 cm² et k = 5 ; rosace de 5 ; cône de 875 cm³
coupé aux 2/5 ; frise de 9 motifs de 3,5 cm ; pavage de triangles équilatéraux.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_246", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 246,
    "titre": "Transformations du plan",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : symétries et translation
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "L'image d'un polygone",
        "partie": _P[0],
        "enonce": r"Pour construire l'image du quadrilatère $EFGH$ par une transformation, que suffit-il de faire ?",
        "choix": [
            r"Construire les images $E'$, $F'$, $G'$, $H'$ des sommets, puis les relier dans le même ordre.",
            r"Construire l'image du seul point $E$, puis recopier la figure à partir de $E'$.",
            r"Construire les images des sommets, puis les relier dans n'importe quel ordre.",
            r"Construire seulement l'image du milieu de la diagonale $[EG]$.",
        ],
        "bonne": 0,
        "explication": r"""1. **L'image d'une figure** : c'est l'ensemble des images de tous ses points ; pour un polygone, les sommets suffisent (figure).
2. **Construire** : on construit $E'$, $F'$, $G'$, $H'$, images des sommets $E$, $F$, $G$, $H$ (ici par une translation).
3. **Relier dans le même ordre** : $[E'F']$, $[F'G']$, $[G'H']$ et $[H'E']$ sont les images des côtés $[EF]$, $[FG]$, $[GH]$ et $[HE]$.

::: resultat
On construit les images des quatre sommets, puis on les relie dans le même ordre : on obtient $E'F'G'H'$.
:::

::: attention Erreur fréquente
Relier les images dans un autre ordre : on obtient un autre polygone, dont les côtés se croisent parfois.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "L'image d'une droite",
        "partie": _P[2],
        "enonce": r"Affirmation : « Par la symétrie de centre $O$, l'image d'une droite $(\ell)$ qui ne passe pas par $O$ est une droite parallèle à $(\ell)$. »",
        "reponse": True,
        "explication": r"""1. **Deux points de la droite** : on prend $M$ et $N$ sur $(\ell)$ ; leurs symétriques $M'$ et $N'$ vérifient : $O$ est le milieu de $[MM']$ et de $[NN']$ (figure).
2. **Un parallélogramme** : les diagonales $[MM']$ et $[NN']$ du quadrilatère $MNM'N'$ ont le même milieu $O$ : c'est un parallélogramme, donc $(M'N')$ est parallèle à $(MN)$.
3. **Conclure** : l'image de $(\ell)$ est la droite $(M'N')$, parallèle à $(\ell)$ ; l'affirmation est vraie.

::: resultat
Vrai : l'image d'une droite par une symétrie centrale est une droite parallèle.
:::

::: attention Erreur fréquente
Croire que l'image est une droite perpendiculaire : un demi-tour ne change pas la direction d'une droite.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Un point et son symétrique",
        "partie": _P[1],
        "enonce": r"Le point $K$ est à $2{,}7$ cm de la droite $(\Delta)$. On note $K'$ son symétrique par rapport à $(\Delta)$. Calculer la longueur $KK'$.",
        "nature": "nombre",
        "reponses": ["5,4"],
        "acceptees": ["5,4"],
        "refusees": ["2,7", "1,35"],
        "unite": "cm",
        "placeholder": "longueur en cm",
        "explication": r"""1. **La définition** : $(\Delta)$ est la médiatrice de $[KK']$ : elle coupe $[KK']$ perpendiculairement en son milieu $H$ (figure).
2. **Les deux moitiés** : $KH = HK' = 2{,}7$ cm.
3. **Additionner** : $KK' = 2 \times 2{,}7 = 5{,}4$ cm.

::: resultat
$KK' = 5{,}4$ cm.
:::

::: attention Erreur fréquente
Répondre $2{,}7$ cm : c'est la distance de $K$ à l'axe, qui n'est que la moitié de $KK'$.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Construire l'image par une translation",
        "partie": _P[3],
        "enonce": r"Sur le quadrillage (figure), on construit l'image du triangle $LMN$ par la translation qui transforme $P$ en $Q$. Ranger dans l'ordre les étapes de la construction.",
        "figure": "a4_enonce",
        "etapes": [
            r"Lire le déplacement de $P$ à $Q$ : $5$ carreaux vers la droite et $2$ vers le bas.",
            r"À partir de $L$, faire ce déplacement : on obtient $L'$.",
            r"Faire de même à partir de $M$ et de $N$ : on obtient $M'$ et $N'$.",
            r"Relier $L'$, $M'$ et $N'$ dans le même ordre que $L$, $M$ et $N$.",
            r"Contrôle : $LMM'L'$ est un parallélogramme et $L'M'N'$ est superposable à $LMN$.",
        ],
        "explication": r"""1. **Le déplacement** : de $P$ à $Q$, on compte $5$ carreaux vers la droite et $2$ vers le bas (figure).
2. **Les sommets** : on applique ce déplacement à $L$, à $M$ et à $N$, puis on relie $L'$, $M'$, $N'$ dans le même ordre.
3. **Le contrôle** : $LMM'L'$ est un parallélogramme ; le triangle image a glissé sans tourner ni se retourner.

::: resultat
$L'M'N'$ est l'image de $LMN$ : chaque sommet a glissé de $5$ carreaux vers la droite et $2$ vers le bas.
:::

::: attention Erreur fréquente
Faire le déplacement de $Q$ vers $P$ : la translation qui transforme $P$ en $Q$ va de $P$ vers $Q$.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Translation et parallélogramme",
        "partie": _P[3],
        "enonce": r"La translation qui transforme $U$ en $V$ transforme $R$ en $R'$ et $S$ en $S'$. Cocher les affirmations vraies.",
        "choix": [
            r"$UVR'R$ est un parallélogramme (éventuellement aplati).",
            r"$R'S' = RS$.",
            r"La droite $(R'S')$ est parallèle à $(RS)$.",
            r"$RR' = 2 \times UV$.",
            r"$S'$ est le symétrique de $S$ par rapport à $V$.",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Le même déplacement** : $R$ glisse comme $U$ : $RR' = UV$, même direction et même sens ; donc $UVR'R$ est un parallélogramme (vrai), et $RR' = 2 \times UV$ est faux (figure).
2. **Longueurs et directions** : une translation conserve les longueurs, $R'S' = RS$ (vrai), et l'image d'une droite est une droite parallèle : $(R'S')$ est parallèle à $(RS)$ (vrai).
3. **Pas une symétrie** : $S'$ s'obtient en faisant glisser $S$ ; le point $V$ n'est pas le milieu de $[SS']$ (faux).

::: resultat
Vraies : $UVR'R$ est un parallélogramme ; $R'S' = RS$ ; $(R'S')$ est parallèle à $(RS)$.
:::

::: attention Erreur fréquente
Nommer le parallélogramme dans le désordre ($UVRR'$) : on relie chaque point à son image, $U$ à $V$ et $R$ à $R'$ ; ce sont deux côtés opposés.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : rotation, conservation, homothétie
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Un quart de tour",
        "partie": _P[4],
        "enonce": r"Sur le quadrillage (figure), quel point est l'image de $A$ par la rotation de centre $O$, d'angle $90^\circ$, dans le sens des aiguilles d'une montre ?",
        "figure": "b1_enonce",
        "choix": [r"$E$", r"$F$", r"$G$", r"$H$"],
        "bonne": 0,
        "explication": r"""1. **Le déplacement de $O$ à $A$** : $2$ carreaux vers la droite, $3$ vers le haut (figure).
2. **Le quart de tour** : tourné d'un quart de tour dans le sens des aiguilles d'une montre, il devient $3$ carreaux vers la droite et $2$ vers le bas : on arrive en $E$.
3. **Contrôle** : $OE = OA$ et $\widehat{AOE} = 90^\circ$ ; $F$ correspond au sens inverse, $G$ au demi-tour, et $\widehat{AOH}$ ne mesure pas $90^\circ$.

::: resultat
L'image de $A$ est le point $E$.
:::

::: attention Erreur fréquente
Tourner dans le mauvais sens (point $F$) : le sens des aiguilles d'une montre va du haut vers la droite, puis vers le bas.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Retourner n'est pas déformer",
        "partie": _P[5],
        "enonce": r"Affirmation : « Une symétrie axiale ne conserve pas les angles, puisqu'elle retourne la figure. »",
        "reponse": False,
        "explication": r"""1. **Retourner n'est pas déformer** : la symétrie axiale retourne la figure, mais la figure image est superposable à la figure de départ (figure).
2. **Les angles** : un angle et son image ont la même mesure : l'angle en $I$ et l'angle en $I'$ mesurent tous les deux environ $72^\circ$.
3. **Conclure** : la symétrie axiale conserve les longueurs, les angles et les aires ; l'affirmation est fausse.

::: resultat
Faux : une symétrie axiale conserve les angles ; seul le sens de parcours de la figure est inversé.
:::

::: attention Erreur fréquente
Confondre « retourner » et « déformer » : une figure retournée garde exactement les mêmes longueurs et les mêmes angles.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Un rapport négatif",
        "partie": _P[6],
        "enonce": r"L'homothétie de centre $O$ et de rapport $-1{,}5$ transforme le point $A$ en $A'$. On sait que $OA = 4{,}2$ cm. Calculer la longueur $AA'$.",
        "nature": "nombre",
        "reponses": ["10,5"],
        "acceptees": ["10,5"],
        "refusees": ["6,3", "2,1"],
        "unite": "cm",
        "placeholder": "longueur en cm",
        "explication": r"""1. **La distance au centre** : $OA' = |-1{,}5| \times OA = 1{,}5 \times 4{,}2 = 6{,}3$ cm (figure).
2. **Le côté** : le rapport est négatif, donc $A'$ est de l'autre côté de $O$ : le centre $O$ est entre $A$ et $A'$.
3. **Additionner** : $AA' = OA + OA' = 4{,}2 + 6{,}3 = 10{,}5$ cm.

::: resultat
$AA' = 10{,}5$ cm.
:::

::: attention Erreur fréquente
Soustraire ($6{,}3 - 4{,}2 = 2{,}1$ cm) comme si $A'$ était du même côté que $A$ : avec $k < 0$, le centre est entre les deux points.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Lire le rapport d'une homothétie",
        "partie": _P[6],
        "enonce": r"L'homothétie de centre $O$ et de rapport $k$ transforme un point $A$ en $A'$. Associer chaque rapport à la bonne description.",
        "gauche": [r"$k = 0{,}7$", r"$k = -3$", r"$k = 1{,}2$", r"$k = -0{,}6$"],
        "droite": [
            r"réduction, $A'$ du même côté que $A$",
            r"agrandissement, $A'$ de l'autre côté de $O$",
            r"agrandissement, $A'$ du même côté que $A$",
            r"réduction, $A'$ de l'autre côté de $O$",
        ],
        "explication": r"""1. **La taille** : on regarde $|k|$ : $|k| > 1$ donne un agrandissement ($-3$ et $1{,}2$), $|k| < 1$ une réduction ($0{,}7$ et $-0{,}6$) (figure).
2. **Le côté** : si $k > 0$, $A'$ est du même côté que $A$ ($0{,}7$ et $1{,}2$) ; si $k < 0$, il est de l'autre côté de $O$ ($-3$ et $-0{,}6$).
3. **Associer** : on croise les deux critères pour chaque rapport.

::: resultat
$k = 0{,}7$ : réduction, même côté ; $k = -3$ : agrandissement, autre côté ; $k = 1{,}2$ : agrandissement, même côté ; $k = -0{,}6$ : réduction, autre côté.
:::

::: attention Erreur fréquente
Croire qu'un rapport négatif donne toujours une réduction : c'est $|k|$ qui décide de la taille ; le signe ne donne que le côté.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Tourner de 70°",
        "partie": _P[4],
        "enonce": r"La rotation de centre $O$, d'angle $70^\circ$, dans le sens inverse des aiguilles d'une montre, transforme le triangle $KLM$ en $K'L'M'$. On sait que $OK = 3$ cm. Cocher les affirmations vraies.",
        "choix": [
            r"$OK' = 3$ cm.",
            r"$\widehat{KOK'} = 70^\circ$.",
            r"$K'L' = KL$.",
            r"Le triangle $K'L'M'$ est retourné par rapport au triangle $KLM$.",
            r"$\widehat{LOL'} = 140^\circ$.",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **La définition** : $K'$ est sur le cercle de centre $O$ passant par $K$, donc $OK' = OK = 3$ cm (vrai), et $\widehat{KOK'} = 70^\circ$ (vrai) (figure).
2. **Tous les points tournent du même angle** : $\widehat{LOL'} = 70^\circ$ aussi, et non $140^\circ$ (faux).
3. **Ce qui est conservé** : la rotation conserve les longueurs, $K'L' = KL$ (vrai) ; elle fait tourner la figure sans la retourner (faux).

::: resultat
Vraies : $OK' = 3$ cm ; $\widehat{KOK'} = 70^\circ$ ; $K'L' = KL$.
:::

::: attention Erreur fréquente
Croire que les points éloignés du centre tournent d'un plus grand angle : ils parcourent un plus grand arc, mais l'angle est le même, $70^\circ$.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : agrandissement, frises, pavages, rosaces
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "L'aire d'un triangle agrandi",
        "partie": _P[7],
        "enonce": r"Un triangle d'aire $8$ cm² est agrandi avec le rapport $k = 5$. Quelle est l'aire du triangle agrandi ?",
        "choix": [r"$200$ cm²", r"$40$ cm²", r"$1\,000$ cm²", r"$13$ cm²"],
        "bonne": 0,
        "explication": r"""1. **La règle** : un agrandissement de rapport $k$ multiplie les longueurs par $k$ et les aires par $k^2$ (figure).
2. **Le coefficient** : $5^2 = 25$ : le triangle agrandi se découpe en $25$ copies du triangle de départ.
3. **L'aire** : $8 \times 25 = 200$ cm².

::: resultat
L'aire du triangle agrandi est $200$ cm².
:::

::: attention Erreur fréquente
Multiplier l'aire par $k$ ($40$ cm²) ou par $k^3$ ($1\,000$ cm², c'est la règle des volumes).
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Une rosace de 5 motifs",
        "partie": _P[8],
        "enonce": r"Affirmation : « Une rosace de $5$ motifs régulièrement répartis s'obtient par des rotations de $72^\circ$. »",
        "reponse": True,
        "explication": r"""1. **La rosace** : on répète le motif par des rotations de même centre ; les $5$ motifs se partagent le tour complet, $360^\circ$ (figure).
2. **Le calcul** : $\alpha = \dfrac{360^\circ}{5} = 72^\circ$.
3. **Conclure** : l'affirmation est vraie ; le 2e motif s'obtient par la rotation de $72^\circ$, le 3e par celle de $144^\circ$, et ainsi de suite.

::: resultat
Vrai : $\dfrac{360^\circ}{5} = 72^\circ$.
:::

::: attention Erreur fréquente
Diviser $180^\circ$ par le nombre de motifs ($36^\circ$) : les motifs font le tour complet, soit $360^\circ$.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le volume d'un petit cône",
        "partie": _P[7],
        "enonce": r"Un cône de révolution a un volume de $875$ cm³. Un plan parallèle à sa base le coupe aux $\dfrac{2}{5}$ de sa hauteur en partant du sommet : le petit cône du haut est une réduction du grand de rapport $k = 0{,}4$. Calculer le volume du petit cône.",
        "nature": "nombre",
        "reponses": ["56"],
        "acceptees": ["56"],
        "refusees": ["350", "140", "819"],
        "unite": "cm³",
        "placeholder": "volume en cm³",
        "explication": r"""1. **La réduction** : le petit cône est une réduction du grand de rapport $k = \dfrac{2}{5} = 0{,}4$ (figure).
2. **La règle des volumes** : les volumes sont multipliés par $k^3 = 0{,}4^3 = 0{,}064$.
3. **Le calcul** : $875 \times 0{,}064 = 56$ cm³.

::: resultat
Le petit cône a un volume de $56$ cm³.
:::

::: attention Erreur fréquente
Multiplier par $k$ ($350$ cm³) ou par $k^2$ ($140$ cm³, c'est la règle des aires), ou donner le volume du tronc de cône ($875 - 56 = 819$ cm³).
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Du premier au dernier motif",
        "partie": _P[8],
        "enonce": r"Une frise est formée de $9$ motifs identiques ; on passe d'un motif au suivant par une translation de $3{,}5$ cm vers la droite (figure). Ranger dans l'ordre les étapes pour trouver la translation qui transforme le motif $1$ en motif $9$.",
        "figure": "c4_enonce",
        "etapes": [
            r"Une frise répète un motif par une translation, toujours dans la même direction.",
            r"D'un motif au suivant, le décalage est de $3{,}5$ cm vers la droite.",
            r"Du motif $1$ au motif $9$, on compte $9 - 1 = 8$ décalages.",
            r"Le motif $9$ est l'image du motif $1$ par une translation de $8 \times 3{,}5 = 28$ cm vers la droite.",
        ],
        "explication": r"""1. **La frise** : chaque motif est l'image du précédent par la même translation (figure).
2. **Compter les décalages** : entre le motif $1$ et le motif $9$, il y a $8$ décalages, pas $9$.
3. **Enchaîner** : $8$ translations de $3{,}5$ cm vers la droite donnent une translation de $8 \times 3{,}5 = 28$ cm vers la droite.

::: resultat
Le motif $9$ est l'image du motif $1$ par la translation de $28$ cm vers la droite.
:::

::: attention Erreur fréquente
Compter $9$ décalages ($9 \times 3{,}5 = 31{,}5$ cm) : il y a un décalage de moins que de motifs.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Un pavage de triangles",
        "partie": _P[8],
        "enonce": r"Un carreleur pose des carreaux en forme de triangles équilatéraux identiques, sans trou ni chevauchement (figure). Cocher les affirmations vraies.",
        "figure": "c5_enonce",
        "choix": [
            r"Autour de chaque sommet intérieur, $6$ triangles se rejoignent.",
            r"On passe d'un triangle à son voisin par la symétrie d'axe leur côté commun.",
            r"On passe d'un triangle « pointe en haut » à un autre triangle « pointe en haut » par une translation.",
            r"On passe d'un triangle « pointe en haut » à son voisin « pointe en bas » par une translation.",
            r"Ce pavage laisse des trous entre les carreaux.",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Autour d'un sommet** : chaque angle d'un triangle équilatéral mesure $60^\circ$ et $6 \times 60^\circ = 360^\circ$ : $6$ triangles se rejoignent et ne laissent aucun trou (vrai ; faux pour les trous) (figure).
2. **Deux voisins** : un triangle et son voisin sont symétriques par rapport à leur côté commun (vrai) ; l'un a la pointe en haut, l'autre en bas : une translation, qui fait seulement glisser, ne peut pas passer de l'un à l'autre (faux).
3. **Même orientation** : deux triangles « pointe en haut » se déduisent l'un de l'autre par une translation (vrai).

::: resultat
Vraies : $6$ triangles autour de chaque sommet intérieur ; la symétrie d'axe le côté commun ; la translation entre deux triangles « pointe en haut ».
:::

::: attention Erreur fréquente
Croire qu'une translation peut retourner un carreau : elle le fait glisser sans changer son orientation.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Symétries et translation",
        "intro": "Construire l'image d'une figure, symétrie axiale, symétrie centrale et translation.",
        "duree": 8,
        "parties": _P[0:4],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Rotation, ce qui est conservé, homothétie",
        "intro": "Tourner autour d'un point, reconnaître ce qui ne change pas, lire le rapport d'une homothétie.",
        "duree": 8,
        "parties": _P[4:7],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Agrandir, réduire, répéter un motif",
        "intro": "Aires et volumes après un agrandissement ou une réduction ; frises, rosaces et pavages.",
        "duree": 8,
        "parties": _P[7:9],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
