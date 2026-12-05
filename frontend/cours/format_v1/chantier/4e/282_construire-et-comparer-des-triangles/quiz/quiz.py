# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Construire et comparer des triangles » (4e, notion 282).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py.
Parties = les sept sections du cours ; quiz _P[0:2] (existence, angles), _P[2:4] (constructions, médiatrices et
hauteurs), _P[4:7] (triangles égaux, semblables, démonstration).
Données différentes du cours, des exercices et de la fiche : 5/7/10, 3/5/9, 2/4/6, 4/6/11 cm ; isocèle d'angle
au sommet 36° ; rectangle avec 28° ; isocèle d'angle au sommet 34° ; 6/8/14 et 3/4/9 cm ; UVW avec 7 cm, 48° et
62° ; aire d'un triangle obtus LMN (base 9 cm, hauteur 6 cm) ; XYZ ; EFH et STU ; GHI et MNP ; côtés 6, 8, 9 cm et
22,5 cm (coefficient 2,5).
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_282", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 282,
    "titre": "Construire et comparer des triangles",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : existence et angles
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Trois longueurs pour un triangle",
        "partie": _P[0],
        "enonce": r"Avec quelles longueurs peut-on construire un triangle (non aplati) ?",
        "choix": [
            r"$5$ cm, $7$ cm et $10$ cm",
            r"$3$ cm, $5$ cm et $9$ cm",
            r"$2$ cm, $4$ cm et $6$ cm",
            r"$4$ cm, $6$ cm et $11$ cm",
        ],
        "bonne": 0,
        "explication": r"""1. **Repérer la plus grande longueur** de chaque triplet : $10$, $9$, $6$ et $11$ cm (figure).
2. **La comparer à la somme des deux autres** : $10 < 5 + 7 = 12$ ; $9 > 3 + 5 = 8$ ; $6 = 2 + 4$ ; $11 > 4 + 6 = 10$.
3. **Conclure** : seul le premier triplet vérifie « plus grande longueur $<$ somme des deux autres » ; $2$, $4$, $6$ donne un triangle aplati.

::: resultat
On peut construire un triangle avec $5$ cm, $7$ cm et $10$ cm.
:::

::: attention Erreur fréquente
Accepter $2$, $4$ et $6$ cm : quand la plus grande longueur est **égale** à la somme des deux autres, les points sont alignés, le triangle est aplati.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Deux angles obtus ?",
        "partie": _P[1],
        "enonce": r"Un triangle peut avoir deux angles obtus.",
        "reponse": False,
        "explication": r"""1. **Rappeler** : un angle obtus mesure plus de $90°$ (figure).
2. **Additionner** : deux angles obtus mesureraient ensemble plus de $90° + 90° = 180°$.
3. **Conclure** : la somme des trois angles d'un triangle vaut exactement $180°$ ; c'est impossible. L'affirmation est fausse.

::: resultat
Faux : un triangle a au plus un angle obtus.
:::

::: attention Erreur fréquente
Penser qu'un triangle « très ouvert » peut avoir deux grands angles : dès qu'un angle est obtus, les deux autres sont aigus.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Les angles des triangles particuliers",
        "partie": _P[1],
        "enonce": r"Associer chaque triangle $ABC$ à la mesure de l'angle demandé.",
        "gauche": [
            r"isocèle en $A$ avec $\widehat{A} = 36°$ : mesure de $\widehat{B}$",
            r"rectangle en $A$ avec $\widehat{B} = 28°$ : mesure de $\widehat{C}$",
            r"équilatéral : mesure de $\widehat{A}$",
            r"rectangle isocèle en $A$ : mesure de $\widehat{B}$",
        ],
        "droite": [r"$72°$", r"$62°$", r"$60°$", r"$45°$"],
        "explication": r"""1. **Isocèle en $A$** : $\widehat{B} = \widehat{C}$, donc $\widehat{B} = \dfrac{180° - 36°}{2} = 72°$ (figure).
2. **Rectangle en $A$** : $\widehat{B} + \widehat{C} = 90°$, donc $\widehat{C} = 90° - 28° = 62°$.
3. **Équilatéral et rectangle isocèle** : trois angles de $60°$ ; $90°$, puis deux angles égaux de $\dfrac{90°}{2} = 45°$.

::: resultat
Isocèle : $72°$ ; rectangle : $62°$ ; équilatéral : $60°$ ; rectangle isocèle : $45°$.
:::

::: attention Erreur fréquente
Dans le triangle isocèle, oublier de diviser par $2$ ($180 - 36 = 144°$) : les $144°$ se partagent entre les **deux** angles à la base.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Un angle à la base",
        "partie": _P[1],
        "enonce": r"Le triangle $XYZ$ est isocèle en $Y$, et l'angle $\widehat{XYZ}$ mesure $34°$. Quelle est la mesure de l'angle $\widehat{YXZ}$ ?",
        "nature": "nombre",
        "reponses": ["73"],
        "acceptees": ["73"],
        "refusees": ["146", "34", "56", "112"],
        "unite": "°",
        "placeholder": "un angle en degrés",
        "explication": r"""1. **Repérer les angles** : $Y$ est le sommet principal ; les angles à la base $\widehat{YXZ}$ et $\widehat{YZX}$ sont égaux (figure).
2. **Utiliser la somme des angles** : $\widehat{YXZ} + \widehat{YZX} = 180° - 34°$, soit $146°$.
3. **Partager en deux** : $\widehat{YXZ} = 146° \div 2 = 73°$.

::: resultat
$\widehat{YXZ} = 73°$.
:::

::: attention Erreur fréquente
Donner $146°$ : c'est la somme des **deux** angles à la base ; chacun en vaut la moitié.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Longueurs et angles possibles",
        "partie": _P[0],
        "enonce": r"Cocher les affirmations vraies.",
        "choix": [
            r"Un triangle peut avoir des angles de $90°$, $60°$ et $40°$.",
            r"Avec $6$ cm, $8$ cm et $14$ cm, on obtient un triangle aplati.",
            r"Un triangle qui a deux angles de $50°$ est isocèle.",
            r"Comme $3 < 4 + 9$, on peut construire un triangle de côtés $3$ cm, $4$ cm et $9$ cm.",
            r"Dans un triangle rectangle, la somme des deux angles aigus vaut $90°$.",
        ],
        "bonnes": [1, 2, 4],
        "explication": r"""1. **Les longueurs** : $14 = 6 + 8$, triangle aplati ; avec $3$, $4$ et $9$, il faut tester la plus grande : $9 > 3 + 4 = 7$, pas de triangle (figure).
2. **Les angles** : $90 + 60 + 40 = 190 \neq 180$, impossible ; dans un triangle rectangle, les deux angles aigus font $180° - 90° = 90°$.
3. **Deux angles égaux** : un triangle qui a deux angles égaux est isocèle.

::: resultat
Vraies : $6$, $8$, $14$ cm donnent un triangle aplati ; deux angles de $50°$ font un triangle isocèle ; les angles aigus d'un triangle rectangle font $90°$.
:::

::: attention Erreur fréquente
Tester la plus petite longueur ($3 < 4 + 9$) : ce test passe toujours ; seule la plus grande longueur décide.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : constructions, médiatrices et hauteurs
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Les bons instruments",
        "partie": _P[2],
        "enonce": r"On veut construire un triangle dont on connaît les longueurs des trois côtés. Quels instruments utilise-t-on ?",
        "choix": [
            r"La règle graduée et le compas.",
            r"Le rapporteur et la règle graduée.",
            r"L'équerre seulement.",
            r"Le compas seulement.",
        ],
        "bonne": 0,
        "explication": r"""1. **Tracer un premier côté** avec la règle graduée (figure).
2. **Reporter les deux autres longueurs** avec le compas : deux arcs de cercle centrés aux extrémités du premier côté.
3. **Placer le troisième sommet** à l'intersection des arcs, puis tracer les côtés à la règle ; le rapporteur ne sert que si l'on connaît un angle.

::: resultat
On utilise la règle graduée et le compas.
:::

::: attention Erreur fréquente
Prendre le rapporteur : il mesure des angles, inutiles quand on connaît les trois côtés.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Où est le centre du cercle circonscrit ?",
        "partie": _P[3],
        "enonce": r"Le centre du cercle circonscrit à un triangle est toujours à l'intérieur du triangle.",
        "reponse": False,
        "explication": r"""1. **Rappeler** : le centre $O$ est le point de rencontre des médiatrices des côtés, avec $OA = OB = OC$ (figure).
2. **Prendre un triangle qui a un angle obtus** : les médiatrices se coupent à l'extérieur du triangle, du côté du plus grand côté.
3. **Conclure** : le centre n'est pas toujours à l'intérieur (il est sur un côté pour un triangle rectangle). L'affirmation est fausse.

::: resultat
Faux : pour un triangle qui a un angle obtus, le centre est à l'extérieur.
:::

::: attention Erreur fréquente
Généraliser à partir d'une figure : un seul contre-exemple suffit à montrer qu'une affirmation est fausse.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "L'aire avec une hauteur extérieure",
        "partie": _P[3],
        "enonce": r"Dans le triangle $LMN$, l'angle $\widehat{LMN}$ est obtus, $LM = 9$ cm, et la hauteur issue de $N$, qui tombe sur le prolongement de $[LM]$, mesure $6$ cm. Calculer l'aire du triangle $LMN$, en cm².",
        "nature": "nombre",
        "reponses": ["27"],
        "acceptees": ["27", "27,0"],
        "refusees": ["54", "15", "7,5"],
        "unite": "cm²",
        "placeholder": "une aire en cm²",
        "explication": r"""1. **Repérer la base et sa hauteur** : la base $[LM]$ mesure $9$ cm ; la hauteur issue de $N$, perpendiculaire à $(LM)$, mesure $6$ cm, même si son pied est hors du segment (figure).
2. **Appliquer la formule** : $\mathcal{A} = \dfrac{9 \times 6}{2}$.
3. **Calculer** : $9 \times 6 = 54$, et $54 \div 2 = 27$ cm².

::: resultat
L'aire du triangle $LMN$ est $27$ cm².
:::

::: attention Erreur fréquente
Croire qu'une hauteur extérieure ne compte pas : la formule « base $\times$ hauteur $\div 2$ » s'applique avec la hauteur relative à la base choisie.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Un côté et deux angles",
        "partie": _P[2],
        "enonce": r"On veut construire le triangle $UVW$ avec $UV = 7$ cm, $\widehat{WUV} = 48°$ et $\widehat{UVW} = 62°$. Ranger les étapes dans l'ordre.",
        "etapes": [
            r"Vérifier que $48° + 62° = 110°$ est inférieur à $180°$.",
            r"Tracer le segment $[UV]$ de $7$ cm.",
            r"Tracer en $U$ une demi-droite à $48°$ de $[UV]$, et en $V$ une demi-droite à $62°$, du même côté.",
            r"Placer $W$ à l'intersection des deux demi-droites.",
        ],
        "explication": r"""1. **Vérifier que c'est possible** : $48° + 62° = 110° < 180°$, le troisième angle mesure $70°$ (figure).
2. **Tracer le côté connu**, $[UV]$ de $7$ cm, puis les deux demi-droites au rapporteur, **du même côté** de $(UV)$.
3. **Placer $W$** à leur intersection et repasser les côtés $[UW]$ et $[VW]$.

::: resultat
Ordre : vérifier $110° < 180°$ ; $[UV]$ de $7$ cm ; les deux demi-droites ; $W$ à l'intersection.
:::

::: attention Erreur fréquente
Tracer les deux demi-droites de part et d'autre de $(UV)$ : elles ne se coupent pas, ou pas au bon endroit.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Médiatrices et hauteurs",
        "partie": _P[3],
        "enonce": r"Dans un triangle $ABC$, cocher les affirmations vraies.",
        "choix": [
            r"Le centre du cercle circonscrit est à égale distance des trois sommets.",
            r"La hauteur issue de $A$ passe toujours par le milieu de $[BC]$.",
            r"Si le triangle a un angle obtus, deux de ses hauteurs sont à l'extérieur du triangle.",
            r"Il faut obligatoirement tracer les trois médiatrices pour trouver le centre du cercle circonscrit.",
            r"La hauteur issue de $A$ est perpendiculaire à la droite $(BC)$.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Le centre du cercle circonscrit** : sur les trois médiatrices, il vérifie $OA = OB = OC$ ; deux médiatrices suffisent à le trouver, la troisième sert de contrôle (figure).
2. **La hauteur issue de $A$** : elle passe par $A$ et est perpendiculaire à $(BC)$ ; elle ne passe par le milieu de $[BC]$ que si $AB = AC$.
3. **Angle obtus** : les hauteurs issues des deux autres sommets ont leur pied sur le prolongement d'un côté, à l'extérieur.

::: resultat
Vraies : le centre est à égale distance des sommets ; avec un angle obtus, deux hauteurs sont extérieures ; la hauteur issue de $A$ est perpendiculaire à $(BC)$.
:::

::: attention Erreur fréquente
Confondre hauteur et médiatrice : la hauteur passe par un **sommet**, la médiatrice par le **milieu** d'un côté.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : triangles égaux, semblables, démonstration
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Les côtés correspondants",
        "partie": _P[4],
        "enonce": r"Les triangles $EFH$ et $STU$ sont égaux, les sommets étant écrits dans l'ordre de la correspondance. Quelle égalité est sûre ?",
        "choix": [
            r"$FH = TU$",
            r"$EF = TU$",
            r"$EH = ST$",
            r"$FH = SU$",
        ],
        "bonne": 0,
        "explication": r"""1. **Lire la correspondance** : $E \to S$, $F \to T$ et $H \to U$ (figure).
2. **En déduire les côtés correspondants** : $[EF] \to [ST]$, $[FH] \to [TU]$ et $[EH] \to [SU]$.
3. **Conclure** : des triangles égaux ont leurs côtés correspondants égaux, donc $FH = TU$.

::: resultat
$FH = TU$.
:::

::: attention Erreur fréquente
Associer les côtés au hasard : on suit l'ordre des lettres, sommet par sommet.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Angles égaux et côtés proportionnels",
        "partie": _P[5],
        "enonce": r"Deux triangles qui ont leurs angles égaux deux à deux ont leurs côtés correspondants proportionnels.",
        "reponse": True,
        "explication": r"""1. **Reconnaître la définition** : des triangles qui ont leurs angles égaux deux à deux sont semblables (figure).
2. **Appliquer la propriété** : les longueurs des côtés correspondants de deux triangles semblables sont proportionnelles.
3. **Conclure** : un même coefficient fait passer de chaque côté du premier au côté correspondant du second. L'affirmation est vraie.

::: resultat
Vrai : les triangles sont semblables, leurs côtés correspondants sont proportionnels.
:::

::: attention Erreur fréquente
Conclure que les triangles sont **égaux** : avec seulement des angles égaux, ils ont la même forme, pas forcément la même taille.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Quel cas d'égalité ?",
        "partie": _P[4],
        "enonce": r"On compare deux triangles $GHI$ et $MNP$. Associer chaque série de données à la conclusion qu'elle permet.",
        "gauche": [
            r"$GH = MN$, $HI = NP$ et $GI = MP$",
            r"$GH = MN$, $GI = MP$ et $\widehat{HGI} = \widehat{NMP}$",
            r"$HI = NP$, $\widehat{GHI} = \widehat{MNP}$ et $\widehat{GIH} = \widehat{MPN}$",
            r"$\widehat{G} = \widehat{M}$, $\widehat{H} = \widehat{N}$ et $\widehat{I} = \widehat{P}$",
        ],
        "droite": [
            r"égaux : les trois côtés",
            r"égaux : deux côtés et l'angle compris",
            r"égaux : un côté et les deux angles adjacents",
            r"semblables, pas forcément égaux",
        ],
        "explication": r"""1. **Trois côtés égaux** : premier cas d'égalité (figure).
2. **Deux côtés et un angle** : l'angle $\widehat{HGI}$ est **compris** entre $[GH]$ et $[GI]$, c'est le deuxième cas ; un côté et les angles $\widehat{GHI}$, $\widehat{GIH}$ **adjacents** à $[HI]$ : troisième cas.
3. **Trois angles égaux** : même forme, mais la taille peut changer ; les triangles sont semblables.

::: resultat
Trois côtés ; deux côtés et l'angle compris ; un côté et les deux angles adjacents ; trois angles : semblables seulement.
:::

::: attention Erreur fréquente
Croire que trois angles égaux suffisent pour des triangles égaux : un agrandissement a les mêmes angles.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Un côté d'un triangle semblable",
        "partie": _P[5],
        "enonce": r"Un triangle a des côtés de $6$ cm, $8$ cm et $9$ cm. Un triangle semblable a pour plus grand côté $22{,}5$ cm. Quelle est la longueur de son côté qui correspond au côté de $8$ cm ?",
        "nature": "nombre",
        "reponses": ["20"],
        "acceptees": ["20", "20,0"],
        "refusees": ["21,5", "13,5", "15", "2,5"],
        "unite": "cm",
        "placeholder": "une longueur en cm",
        "explication": r"""1. **Associer les plus grands côtés** : $9$ cm correspond à $22{,}5$ cm (figure).
2. **Calculer le coefficient** : $\dfrac{22{,}5}{9} = 2{,}5$.
3. **Appliquer** : $8 \times 2{,}5 = 20$ cm.

::: resultat
Le côté correspondant mesure $20$ cm.
:::

::: attention Erreur fréquente
Ajouter l'écart ($22{,}5 - 9 = 13{,}5$, puis $8 + 13{,}5 = 21{,}5$) : les longueurs sont **proportionnelles**, on multiplie par le coefficient.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Bien rédiger une démonstration",
        "partie": _P[6],
        "enonce": r"Cocher les affirmations vraies.",
        "choix": [
            r"Dans une démonstration, le « Or » cite une définition ou une propriété du cours.",
            r"Une conclusion déjà démontrée peut servir de « On sait que » à l'étape suivante.",
            r"Une mesure faite sur la figure suffit à démontrer que deux longueurs sont égales.",
            r"Pour démontrer que $M$ est sur la médiatrice de $[AB]$, on peut démontrer que $MA = MB$.",
            r"Deux triangles qui ont deux côtés égaux et un angle égal, quel qu'il soit, sont égaux.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Les trois temps** : « On sait que » (données ou résultats déjà démontrés), « Or » (une propriété du cours), « Donc » (la conclusion, réutilisable ensuite) (figure).
2. **Médiatrice** : la propriété « si $MA = MB$, alors $M$ est sur la médiatrice de $[AB]$ » permet de conclure.
3. **Les pièges** : une mesure sur la figure n'est pas une preuve ; et l'angle doit être **compris** entre les deux côtés égaux.

::: resultat
Vraies : le « Or » cite une propriété ; une conclusion peut resservir ; $MA = MB$ suffit pour la médiatrice.
:::

::: attention Erreur fréquente
Oublier le « Or » et passer directement des données à la conclusion : sans propriété citée, ce n'est pas une démonstration.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Existence d'un triangle et angles",
        "intro": "Tester si trois longueurs forment un triangle, utiliser la somme des angles et les angles des triangles particuliers.",
        "duree": 7,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Constructions, médiatrices et hauteurs",
        "intro": "Choisir les instruments et l'ordre d'une construction, situer le centre du cercle circonscrit, utiliser une hauteur pour une aire.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Triangles égaux, semblables et démonstration",
        "intro": "Lire une correspondance, reconnaître un cas d'égalité, utiliser des triangles semblables et rédiger une démonstration.",
        "duree": 8,
        "parties": _P[4:7],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
