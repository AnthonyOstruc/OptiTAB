# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Théorème de Pythagore » (3e, notion 244).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py.
Parties = les quatre sections du cours ; quiz _P[0:1] (le théorème), _P[1:2] (calculer une longueur),
_P[2:4] (réciproque et situations).
Données différentes du cours (6-8-10, 5-12-13, 4-7-√65, 9-12-15, 5-7-9, A(1 ; 2) B(7 ; 10)), des exercices et de la
fiche : triangle KLM ; carrés de 11 et 25 cm² ; preuve par les aires avec 2 et 5 cm ; UVW d'hypoténuse 11 cm ;
20-21-29 ; 12-35-37 ; 12 et 7 → √95 ; 3,9-8-8,9 ; 13-84-85 ; 11-60-61 ; 7-8-11 ; A(−2 ; 1) B(1 ; 7) → √45 ;
pavé 3 × 2 × 6 → 7 ; randonnée 1,6 km et 6,3 km → 6,5 km.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_244", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 244,
    "titre": "Théorème de Pythagore",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : le théorème
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Écrire l'égalité de Pythagore",
        "partie": _P[0],
        "enonce": r"Le triangle $KLM$ est rectangle en $L$. Quelle égalité est vraie ?",
        "choix": [r"$KM^2 = KL^2 + LM^2$", r"$KL^2 = KM^2 + LM^2$", r"$LM^2 = KL^2 + KM^2$", r"$KM = KL + LM$"],
        "bonne": 0,
        "explication": r"""1. **L'angle droit** : il est en $L$ (figure).
2. **L'hypoténuse** : c'est le côté opposé à l'angle droit, celui qui ne passe pas par $L$ : $[KM]$.
3. **L'égalité** : le carré de l'hypoténuse est égal à la somme des carrés des deux autres côtés : $KM^2 = KL^2 + LM^2$.

::: resultat
$KM^2 = KL^2 + LM^2$.
:::

::: attention Erreur fréquente
Isoler à gauche un côté qui passe par le sommet de l'angle droit : $[KL]$ et $[LM]$ forment l'angle droit, ce ne sont pas des hypoténuses.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le plus long côté",
        "partie": _P[0],
        "enonce": r"Affirmation : « Dans un triangle rectangle, l'hypoténuse est toujours le plus long des trois côtés. »",
        "reponse": True,
        "explication": r"""1. **L'égalité de Pythagore** : $\text{hypoténuse}^2 = \text{côté}_1^2 + \text{côté}_2^2$ ; le carré de l'hypoténuse dépasse donc chacun des deux autres carrés (figure).
2. **Les longueurs** : des longueurs positives sont rangées dans le même ordre que leurs carrés ; l'hypoténuse est plus longue que chacun des deux autres côtés.
3. **Conclure** : l'affirmation est vraie ; c'est un contrôle utile après chaque calcul.

::: resultat
Vrai : l'hypoténuse est le plus long côté d'un triangle rectangle.
:::

::: attention Erreur fréquente
Trouver une hypoténuse plus courte qu'un côté de l'angle droit sans réagir : c'est le signe d'une erreur, souvent une soustraction à la place d'une addition.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Les carrés construits sur les côtés",
        "partie": _P[0],
        "enonce": r"Sur la figure, les carrés construits sur les deux côtés de l'angle droit d'un triangle rectangle ont pour aires $11$ cm² et $25$ cm². Quelle est la longueur de l'hypoténuse ?",
        "figure": "a3_enonce",
        "nature": "nombre",
        "reponses": ["6"],
        "acceptees": ["6"],
        "refusees": ["36", "8,3", "5"],
        "unite": "cm",
        "placeholder": "longueur",
        "explication": r"""1. **L'interprétation par les aires** : l'aire du carré construit sur l'hypoténuse est égale à la somme des aires des deux autres carrés (figure).
2. **L'aire du grand carré** : $11 + 25 = 36$ cm².
3. **Son côté** : l'hypoténuse est le côté de ce carré : $\sqrt{36} = 6$ cm.

::: resultat
L'hypoténuse mesure $6$ cm.
:::

::: attention Erreur fréquente
Répondre $36$ : c'est l'aire du grand carré, en cm² ; la longueur cherchée est son côté, $\sqrt{36} = 6$ cm.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "La preuve par les aires",
        "partie": _P[0],
        "enonce": r"Quatre triangles rectangles identiques, de côtés de l'angle droit $2$ cm et $5$ cm, sont placés dans un carré de côté $7$ cm ; ils délimitent au centre un carré dont le côté est leur hypoténuse $c$. Associer chaque partie de la figure à son aire.",
        "gauche": [
            r"le grand carré, de côté $7$ cm",
            r"un des quatre triangles",
            r"les quatre triangles ensemble",
            r"le carré central, de côté $c$",
        ],
        "droite": [r"$49$ cm²", r"$5$ cm²", r"$20$ cm²", r"$29$ cm²"],
        "explication": r"""1. **Deux façons de voir le grand carré** : son aire vaut $7^2 = 49$ cm², ou quatre triangles plus le carré central (figure).
2. **Les triangles** : chacun a pour aire $\dfrac{2 \times 5}{2} = 5$ cm², les quatre ensemble $4 \times 5 = 20$ cm² ; le carré central a donc une aire de $49 - 20 = 29$ cm².
3. **Le lien avec le théorème** : $c^2 = 29 = 2^2 + 5^2$ : c'est l'égalité de Pythagore ; $c = \sqrt{29} \approx 5{,}4$ cm.

::: resultat
Grand carré : $49$ cm² ; un triangle : $5$ cm² ; les quatre triangles : $20$ cm² ; carré central : $29$ cm², et $c^2 = 29 = 2^2 + 5^2$.
:::

::: attention Erreur fréquente
Oublier de diviser par $2$ l'aire d'un triangle rectangle ($2 \times 5 = 10$ cm²) : on trouverait $49 - 40 = 9$, ce qui est faux.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le triangle UVW",
        "partie": _P[0],
        "enonce": r"Le triangle $UVW$ est rectangle en $V$ et $UW = 11$ cm. Cocher les affirmations vraies.",
        "choix": [
            r"$[UW]$ est l'hypoténuse.",
            r"$UV^2 + VW^2 = 121$.",
            r"$UV + VW = 11$ cm.",
            r"Le carré construit sur $[UW]$ a une aire de $121$ cm².",
            r"$VW$ peut mesurer $12$ cm.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **L'hypoténuse** : le côté opposé à l'angle droit en $V$ est $[UW]$ (vrai) (figure).
2. **L'égalité** : $UV^2 + VW^2 = UW^2 = 11^2 = 121$ (vrai) ; c'est aussi l'aire du carré construit sur $[UW]$, $121$ cm² (vrai).
3. **Les pièges** : la somme des longueurs $UV + VW$ est plus grande que $11$ cm (inégalité triangulaire), pas égale (faux) ; $VW$, côté de l'angle droit, est plus court que l'hypoténuse, donc moins de $11$ cm (faux).

::: resultat
Vraies : $[UW]$ est l'hypoténuse ; $UV^2 + VW^2 = 121$ ; le carré construit sur $[UW]$ a une aire de $121$ cm².
:::

::: attention Erreur fréquente
Confondre la somme des carrés et la somme des longueurs : $UV^2 + VW^2 = 121$, mais $UV + VW > 11$.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : calculer une longueur
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Calculer l'hypoténuse",
        "partie": _P[1],
        "enonce": r"Le triangle $GHI$ est rectangle en $H$, avec $GH = 20$ cm et $HI = 21$ cm. Combien mesure $GI$ ?",
        "choix": [r"$29$ cm", r"$41$ cm", r"$841$ cm", r"$\sqrt{41}$ cm"],
        "bonne": 0,
        "explication": r"""1. **L'hypoténuse** : $GHI$ est rectangle en $H$, donc $[GI]$ est l'hypoténuse : on additionne les carrés (figure).
2. **Le théorème de Pythagore** : $GI^2 = GH^2 + HI^2 = 20^2 + 21^2 = 400 + 441 = 841$.
3. **La racine carrée** : $GI = \sqrt{841} = 29$ cm, car $29^2 = 841$.

::: resultat
$GI = 29$ cm.
:::

::: attention Erreur fréquente
Additionner les longueurs ($20 + 21 = 41$) ou oublier la racine carrée ($841$) ; $\sqrt{41}$ vient d'une soustraction, réservée au calcul d'un côté de l'angle droit.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Un côté de l'angle droit",
        "partie": _P[1],
        "enonce": r"Le triangle $NOP$ est rectangle en $O$, avec $NP = 37$ cm et $NO = 12$ cm. Affirmation : « $OP = 35$ cm. »",
        "reponse": True,
        "explication": r"""1. **Ce que l'on cherche** : $[NP]$ est l'hypoténuse (en face de $O$) ; $OP$ est un côté de l'angle droit : on soustrait les carrés (figure).
2. **Le calcul** : $NP^2 = NO^2 + OP^2$, donc $OP^2 = 37^2 - 12^2 = 1\,369 - 144 = 1\,225$.
3. **La racine carrée** : $OP = \sqrt{1\,225} = 35$ cm ; l'affirmation est vraie.

::: resultat
Vrai : $OP = 35$ cm.
:::

::: attention Erreur fréquente
Additionner les carrés : $\sqrt{1\,369 + 144} \approx 38{,}9$ cm, plus long que l'hypoténuse, ce qui est impossible.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Valeur exacte et arrondi",
        "partie": _P[1],
        "enonce": r"Le triangle $JKL$ est rectangle en $K$, avec $JL = 12$ cm et $JK = 7$ cm. Calculer $KL$, arrondie au dixième de centimètre.",
        "nature": "nombre",
        "reponses": ["9,7"],
        "acceptees": ["9,7"],
        "refusees": ["13,9", "95", "5"],
        "unite": "cm",
        "placeholder": "arrondi au dixième",
        "explication": r"""1. **Repérer** : $JKL$ est rectangle en $K$, son hypoténuse est $[JL]$ ; on cherche un côté de l'angle droit (figure).
2. **Soustraire les carrés** : $JL^2 = JK^2 + KL^2$, donc $KL^2 = 12^2 - 7^2 = 144 - 49 = 95$.
3. **Valeur exacte, puis arrondi** : $KL = \sqrt{95}$ cm (valeur exacte), soit $KL \approx 9{,}7$ cm ($\sqrt{95} = 9{,}746\ldots$).

::: resultat
$KL = \sqrt{95} \approx 9{,}7$ cm.
:::

::: attention Erreur fréquente
Additionner les carrés ($\sqrt{193} \approx 13{,}9$ cm) : un côté de l'angle droit plus long que l'hypoténuse est impossible.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Rédiger le calcul",
        "partie": _P[1],
        "enonce": r"Le triangle $STU$ est rectangle en $S$, avec $ST = 3{,}9$ cm et $SU = 8$ cm. Ranger dans l'ordre les étapes du calcul de $TU$.",
        "etapes": [
            r"Le triangle $STU$ est rectangle en $S$ : son hypoténuse est $[TU]$.",
            r"D'après le théorème de Pythagore : $TU^2 = ST^2 + SU^2$.",
            r"On remplace : $TU^2 = 3{,}9^2 + 8^2 = 15{,}21 + 64 = 79{,}21$.",
            r"On prend la racine carrée : $TU = \sqrt{79{,}21} = 8{,}9$ cm.",
            r"On contrôle : $8{,}9 > 8$, l'hypoténuse est bien le plus long côté.",
        ],
        "explication": r"""1. **Justifier et repérer** : l'angle droit est donné en $S$ ; l'hypoténuse est le côté opposé, $[TU]$ (figure).
2. **Écrire, puis remplacer** : $TU^2 = ST^2 + SU^2 = 15{,}21 + 64 = 79{,}21$.
3. **Conclure et contrôler** : $TU = \sqrt{79{,}21} = 8{,}9$ cm, car $8{,}9^2 = 79{,}21$ ; $8{,}9$ cm dépasse $8$ cm et $3{,}9$ cm.

::: resultat
$TU = 8{,}9$ cm.
:::

::: attention Erreur fréquente
Calculer $3{,}9^2$ comme $3{,}9 \times 2 = 7{,}8$ : le carré est $3{,}9 \times 3{,}9 = 15{,}21$.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le triangle XYZ",
        "partie": _P[1],
        "enonce": r"Le triangle $XYZ$ est rectangle en $Y$, avec $XY = 13$ cm et $YZ = 84$ cm. Cocher les affirmations vraies.",
        "choix": [
            r"$XZ^2 = 7\,225$.",
            r"$XZ = 85$ cm.",
            r"$XZ = 97$ cm.",
            r"$XZ^2 = 84^2 - 13^2$.",
            r"$[XZ]$ est le plus long côté du triangle.",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **Le calcul** : $[XZ]$ est l'hypoténuse, donc $XZ^2 = 13^2 + 84^2 = 169 + 7\,056 = 7\,225$ (vrai) (figure).
2. **La racine carrée** : $XZ = \sqrt{7\,225} = 85$ cm (vrai) ; $13 + 84 = 97$ additionne les longueurs (faux).
3. **Les contrôles** : on soustrait seulement pour un côté de l'angle droit (faux) ; $85$ cm dépasse $84$ cm et $13$ cm (vrai).

::: resultat
Vraies : $XZ^2 = 7\,225$ ; $XZ = 85$ cm ; $[XZ]$ est le plus long côté du triangle.
:::

::: attention Erreur fréquente
Remplacer $\sqrt{13^2 + 84^2}$ par $13 + 84$ : la racine carrée d'une somme de carrés n'est pas la somme des longueurs.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : réciproque et situations
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Où est l'angle droit ?",
        "partie": _P[2],
        "enonce": r"Le triangle $PQR$ a pour côtés $PQ = 11$ cm, $QR = 60$ cm et $PR = 61$ cm. Ce triangle est :",
        "choix": [r"rectangle en $Q$.", r"rectangle en $R$.", r"rectangle en $P$.", r"pas rectangle."],
        "bonne": 0,
        "explication": r"""1. **Le plus grand côté** : $[PR]$, $61$ cm (figure).
2. **Deux calculs séparés** : $PR^2 = 61^2 = 3\,721$ et $PQ^2 + QR^2 = 11^2 + 60^2 = 121 + 3\,600 = 3\,721$.
3. **Conclure** : $PR^2 = PQ^2 + QR^2$ ; d'après la réciproque du théorème de Pythagore, $PQR$ est rectangle en $Q$, le sommet opposé à $[PR]$.

::: resultat
Le triangle $PQR$ est rectangle en $Q$.
:::

::: attention Erreur fréquente
Placer l'angle droit à une extrémité du plus grand côté ($P$ ou $R$) : il est au sommet opposé à ce côté.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Un triangle presque rectangle",
        "partie": _P[2],
        "enonce": r"Un triangle a des côtés de $7$ cm, $8$ cm et $11$ cm. Affirmation : « Ce triangle est rectangle. »",
        "reponse": False,
        "explication": r"""1. **Le plus grand côté** : $11$ cm (figure).
2. **Calculer séparément** : $11^2 = 121$ et $7^2 + 8^2 = 49 + 64 = 113$.
3. **Conclure** : $121 \neq 113$ ; si le triangle était rectangle, le théorème de Pythagore donnerait l'égalité : il n'est pas rectangle, l'affirmation est fausse.

::: resultat
Faux : $121 \neq 113$, le triangle n'est pas rectangle.
:::

::: attention Erreur fréquente
Tester un autre côté que le plus grand : seul le plus grand côté peut être l'hypoténuse.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Une distance dans un repère",
        "partie": _P[3],
        "enonce": r"Dans un repère orthonormé, on donne $A(-2\ ;\ 1)$ et $B(1\ ;\ 7)$ (figure). Calculer la distance $AB$, arrondie au dixième.",
        "figure": "c3_enonce",
        "nature": "nombre",
        "reponses": ["6,7"],
        "acceptees": ["6,7"],
        "refusees": ["9", "45", "5,2"],
        "unite": "",
        "placeholder": "arrondi au dixième",
        "explication": r"""1. **Le triangle rectangle** : avec $C(1\ ;\ 1)$, le triangle $ACB$ est rectangle en $C$ : un déplacement horizontal, puis un déplacement vertical (figure).
2. **Les côtés de l'angle droit** : $AC = 1 - (-2) = 3$ et $CB = 7 - 1 = 6$.
3. **Le théorème de Pythagore** : $AB^2 = 3^2 + 6^2 = 9 + 36 = 45$, donc $AB = \sqrt{45} \approx 6{,}7$.

::: resultat
$AB = \sqrt{45} \approx 6{,}7$.
:::

::: attention Erreur fréquente
Calculer $1 - 2 = -1$ au lieu de $1 - (-2) = 3$ : on soustrait l'abscisse de $A$ avec son signe.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "La grande diagonale d'un pavé",
        "partie": _P[3],
        "enonce": r"Le pavé droit $ABCDEFGH$ a pour dimensions $AB = 3$ cm, $BC = 2$ cm et $CG = 6$ cm (figure). Ranger dans l'ordre les étapes du calcul de la grande diagonale $AG$.",
        "figure": "c4_enonce",
        "etapes": [
            r"Dans le rectangle $ABCD$, le triangle $ABC$ est rectangle en $B$.",
            r"$AC^2 = AB^2 + BC^2 = 9 + 4 = 13$.",
            r"L'arête $[CG]$ est perpendiculaire au fond $ABCD$ : le triangle $ACG$ est rectangle en $C$.",
            r"$AG^2 = AC^2 + CG^2 = 13 + 36 = 49$, donc $AG = 7$ cm.",
        ],
        "explication": r"""1. **La diagonale du fond** : $ABC$ est rectangle en $B$, donc $AC^2 = 3^2 + 2^2 = 13$ ; on garde la valeur exacte $AC = \sqrt{13}$ (figure).
2. **Le second triangle** : l'arête $[CG]$ est perpendiculaire à toute droite du fond, donc à $[AC]$ : $ACG$ est rectangle en $C$.
3. **La grande diagonale** : $AG^2 = 13 + 6^2 = 49$, donc $AG = \sqrt{49} = 7$ cm.

::: resultat
$AG = 7$ cm.
:::

::: attention Erreur fréquente
Arrondir $AC \approx 3{,}6$ trop tôt : $3{,}6^2 + 36 = 48{,}96$ donne $AG \approx 6{,}997$ au lieu de $7$ exactement.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "La randonnée",
        "partie": _P[3],
        "enonce": r"Une randonneuse marche $1{,}6$ km vers l'est, puis $6{,}3$ km vers le nord. Cocher les affirmations vraies.",
        "choix": [
            r"Les deux parties du trajet forment un angle droit.",
            r"Elle se trouve à $6{,}5$ km à vol d'oiseau de son point de départ.",
            r"Elle se trouve à $7{,}9$ km à vol d'oiseau de son point de départ.",
            r"Le carré de la distance à vol d'oiseau vaut $42{,}25$.",
            r"Elle a parcouru $6{,}5$ km au total.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **L'angle droit** : les directions est et nord sont perpendiculaires ; le départ, le point où elle tourne et l'arrivée forment un triangle rectangle (vrai) (figure).
2. **Le théorème de Pythagore** : $d^2 = 1{,}6^2 + 6{,}3^2 = 2{,}56 + 39{,}69 = 42{,}25$ (vrai), donc $d = \sqrt{42{,}25} = 6{,}5$ km (vrai).
3. **Trajet et distance** : elle a marché $1{,}6 + 6{,}3 = 7{,}9$ km ; ce n'est pas la distance à vol d'oiseau (faux), et elle n'a pas parcouru $6{,}5$ km (faux).

::: resultat
Vraies : les deux parties du trajet forment un angle droit ; elle est à $6{,}5$ km de son départ à vol d'oiseau ; le carré de cette distance vaut $42{,}25$.
:::

::: attention Erreur fréquente
Confondre la distance parcourue ($7{,}9$ km) et la distance à vol d'oiseau ($6{,}5$ km), toujours plus courte.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Le théorème de Pythagore",
        "intro": "Repérer l'hypoténuse, écrire l'égalité de Pythagore, la lire avec des aires de carrés.",
        "duree": 7,
        "parties": _P[0:1],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Calculer une longueur",
        "intro": "Calculer l'hypoténuse ou un côté de l'angle droit, en valeur exacte et en valeur arrondie.",
        "duree": 8,
        "parties": _P[1:2],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Triangle rectangle ou non, situations",
        "intro": "Utiliser la réciproque, puis le théorème dans un repère, dans un pavé droit et sur le terrain.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
