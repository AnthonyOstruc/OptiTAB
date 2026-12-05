# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Théorème de Pythagore » (3e, notion 244).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
Le terrain ABCD : angle droit en B, AB = 28 m, BC = 45 m, CD = 35 m, DA = 39 m ; allée AC = 53 m (784 + 2 025 = 2 809) ;
ACD n'est pas rectangle (2 809 ≠ 1 521 + 1 225 = 2 746, angle en D d'environ 91°) ; repère d'origine B : A(0 ; 28),
fontaine F(40 ; 19), AF = 41 m ; coffre 0,8 m × 0,9 m × 1,2 m, grande diagonale 1,7 m (1,45 + 1,44 = 2,89).
Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Le théorème de Pythagore",
    "Calculer une longueur",
    "Démontrer qu'un triangle est rectangle ou non",
    "Utiliser le théorème dans des situations variées",
]
_THEO, _CALC, _RECI, _SIT = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le terrain de la commune",
    "intro": "Une épreuve en 8 questions : hypoténuse, calcul d'une allée, triangle rectangle ou non, repère, coffre en pavé droit et trajets.",
    "duree": 25,
    "parties": [_THEO, _CALC, _RECI, _SIT],
    "contexte": r"""Une commune aménage un terrain $ABCD$ (figure, longueurs en mètres). L'angle $\widehat{ABC}$ est droit, $AB = 28$ m, $BC = 45$ m, $CD = 35$ m et $DA = 39$ m.

Une allée rectiligne relie l'entrée $A$ au point $C$.""",
    "contexte_figure": "x_terrain",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "L'hypoténuse de l'allée",
            "partie": _THEO,
            "enonce": r"Dans le triangle $ABC$, rectangle en $B$, quel côté est l'hypoténuse ?",
            "choix": [r"$[AC]$", r"$[AB]$", r"$[BC]$", r"$[AD]$"],
            "bonne": 0,
            "explication": r"""1. **L'angle droit** : le triangle $ABC$ est rectangle en $B$, comme l'indique le codage du plan (figure).
2. **Le côté opposé** : l'hypoténuse est le côté qui ne passe pas par le sommet de l'angle droit, ici $[AC]$.
3. **Le contrôle** : $[AB]$ et $[BC]$ forment l'angle droit ; $[AD]$ n'est pas un côté du triangle $ABC$.

::: resultat
L'hypoténuse du triangle $ABC$ est $[AC]$, le côté opposé à l'angle droit.
:::

::: attention Erreur fréquente
Choisir le plus long côté du dessin, $[BC]$ : l'hypoténuse se repère par l'angle droit, c'est le côté en face de lui.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Le triangle ACD",
            "partie": _THEO,
            "enonce": r"Affirmation : « Dans le triangle $ACD$, le théorème de Pythagore permet d'écrire $AC^2 = AD^2 + CD^2$. »",
            "reponse": False,
            "explication": r"""1. **La condition du théorème** : le théorème de Pythagore ne s'applique qu'à un triangle **rectangle** (figure).
2. **Le triangle $ACD$** : aucun angle droit n'est donné ; l'angle en $D$ a l'air droit sur le plan, mais l'aspect d'un dessin ne prouve rien.
3. **Conclure** : on ne peut pas écrire cette égalité ; l'affirmation est fausse (la question 4 montre même que l'égalité n'a pas lieu).

::: resultat
Faux : le triangle $ACD$ n'est pas donné rectangle, le théorème de Pythagore ne s'y applique pas.
:::

::: attention Erreur fréquente
Utiliser le théorème parce qu'un angle « a l'air » droit : il faut un angle droit donné dans l'énoncé ou démontré.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La longueur de l'allée",
            "partie": _CALC,
            "enonce": r"Calculer la longueur $AC$ de l'allée.",
            "nature": "nombre",
            "reponses": ["53"],
            "acceptees": ["53"],
            "refusees": ["73", "2809", "35,2"],
            "unite": "m",
            "placeholder": "longueur",
            "explication": r"""1. **Le théorème** : $ABC$ est rectangle en $B$ et $[AC]$ est son hypoténuse ; d'après le théorème de Pythagore, $AC^2 = AB^2 + BC^2$ (figure).
2. **Remplacer** : $AC^2 = 28^2 + 45^2 = 784 + 2\,025 = 2\,809$.
3. **La racine carrée** : $AC = \sqrt{2\,809} = 53$ m, car $53^2 = 2\,809$ ; $53$ m est bien plus long que $45$ m.

::: resultat
$AC = 53$ m.
:::

::: attention Erreur fréquente
Additionner les longueurs ($28 + 45 = 73$) au lieu des carrés, ou oublier la racine carrée ($2\,809$).
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Le triangle ACD est-il rectangle ?",
            "partie": _RECI,
            "enonce": r"Ranger dans l'ordre les étapes qui permettent de savoir si le triangle $ACD$ est rectangle.",
            "etapes": [
                r"Le plus grand côté du triangle $ACD$ est $[AC]$, avec $AC = 53$ m.",
                r"On calcule son carré : $AC^2 = 53^2 = 2\,809$.",
                r"On calcule séparément : $AD^2 + CD^2 = 39^2 + 35^2 = 1\,521 + 1\,225 = 2\,746$.",
                r"On compare : $2\,809 \neq 2\,746$, donc le triangle $ACD$ n'est pas rectangle.",
            ],
            "explication": r"""1. **Le plus grand côté** : seul l'angle opposé au plus grand côté pourrait être droit ; ici $[AC]$, $53$ m (figure).
2. **Deux calculs séparés** : $AC^2 = 2\,809$ d'un côté, $AD^2 + CD^2 = 1\,521 + 1\,225 = 2\,746$ de l'autre.
3. **Conclure** : l'égalité n'a pas lieu ; si $ACD$ était rectangle, le théorème de Pythagore la donnerait : $ACD$ n'est donc pas rectangle.

::: resultat
$AC^2 = 2\,809$ et $AD^2 + CD^2 = 2\,746$ : le triangle $ACD$ n'est pas rectangle.
:::

::: attention Erreur fréquente
Écrire $AC^2 = AD^2 + CD^2$ dès le début, puis « vérifier » : on calcule les deux membres séparément avant de comparer.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "La fontaine dans un repère",
            "partie": _SIT,
            "enonce": r"Sur le plan, on utilise un repère orthonormé d'origine $B$ et d'unité $1$ m : $A(0\ ;\ 28)$ et $C(45\ ;\ 0)$. Une fontaine est placée en $F(40\ ;\ 19)$. Quelle est la distance $AF$ ?",
            "choix": [r"$41$ m", r"$49$ m", r"$1\,681$ m", r"environ $39$ m"],
            "bonne": 0,
            "explication": r"""1. **Le triangle rectangle** : avec le point $K(0\ ;\ 19)$ de $[AB]$, le triangle $AKF$ est rectangle en $K$ : un déplacement vertical, puis un déplacement horizontal (figure).
2. **Les côtés de l'angle droit** : $AK = 28 - 19 = 9$ et $KF = 40 - 0 = 40$.
3. **Le théorème de Pythagore** : $AF^2 = 9^2 + 40^2 = 81 + 1\,600 = 1\,681$, donc $AF = \sqrt{1\,681} = 41$ m.

::: resultat
$AF = 41$ m.
:::

::: attention Erreur fréquente
Additionner les deux déplacements ($9 + 40 = 49$) : la distance à vol d'oiseau est plus courte que le trajet horizontal puis vertical.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "L'angle en D",
            "partie": _RECI,
            "enonce": r"Sur le plan, l'angle en $D$ a l'air droit. Cocher les affirmations vraies.",
            "choix": [
                r"Le triangle $ACD$ n'est pas rectangle.",
                r"L'angle $\widehat{ADC}$ est droit, car il en a l'air sur le plan.",
                r"Avec $AD = 45$ m et $CD = 28$ m, le triangle $ACD$ serait rectangle en $D$.",
                r"Pour que $ACD$ soit rectangle en $D$ avec $AD = 39$ m, il faudrait $CD \approx 35{,}9$ m.",
                r"Pour savoir si $ACD$ est rectangle, on compare $53$ et $39 + 35$.",
            ],
            "bonnes": [0, 2, 3],
            "explication": r"""1. **Le calcul de la question 4** : $2\,809 \neq 2\,746$, donc $ACD$ n'est pas rectangle (vrai) ; l'aspect du plan ne prouve rien (faux) (figure).
2. **D'autres longueurs** : $45^2 + 28^2 = 2\,025 + 784 = 2\,809 = 53^2$ : d'après la réciproque, l'angle en $D$ serait droit (vrai) ; avec $AD = 39$ m, il faudrait $CD^2 = 2\,809 - 1\,521 = 1\,288$, soit $CD \approx 35{,}9$ m (vrai).
3. **Comparer des carrés** : on compare $AC^2$ et $AD^2 + CD^2$, jamais $AC$ et $AD + CD$ (faux).

::: resultat
Vraies : le triangle $ACD$ n'est pas rectangle ; avec $AD = 45$ m et $CD = 28$ m, il serait rectangle en $D$ ; avec $AD = 39$ m, il faudrait $CD \approx 35{,}9$ m.
:::

::: attention Erreur fréquente
Conclure d'après le dessin : l'angle en $D$ mesure environ $91^\circ$, ce qu'on ne distingue pas d'un angle droit à l'œil.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Le coffre de rangement",
            "partie": _SIT,
            "enonce": r"Un coffre de rangement du terrain a la forme d'un pavé droit : fond de $0{,}9$ m sur $0{,}8$ m et hauteur $1{,}2$ m. Calculer la longueur de sa grande diagonale (du coin bas avant gauche au coin haut arrière droit).",
            "nature": "nombre",
            "reponses": ["1,7"],
            "acceptees": ["1,7"],
            "refusees": ["2,9", "1,2", "2,89"],
            "unite": "m",
            "placeholder": "longueur",
            "explication": r"""1. **La diagonale du fond** : le fond est un rectangle ; la diagonale $d$ et deux côtés forment un triangle rectangle : $d^2 = 0{,}9^2 + 0{,}8^2 = 0{,}81 + 0{,}64 = 1{,}45$ (figure).
2. **La grande diagonale** : l'arête verticale est perpendiculaire à la diagonale du fond ; dans ce second triangle rectangle, $D^2 = d^2 + 1{,}2^2 = 1{,}45 + 1{,}44 = 2{,}89$.
3. **La racine carrée** : $D = \sqrt{2{,}89} = 1{,}7$ m, car $1{,}7^2 = 2{,}89$ ; on a gardé $d^2 = 1{,}45$ sans arrondir.

::: resultat
La grande diagonale du coffre mesure $1{,}7$ m.
:::

::: attention Erreur fréquente
S'arrêter à la diagonale du fond (environ $1{,}2$ m) : dans l'espace, on applique le théorème deux fois.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Trajets, aire et périmètre",
            "partie": _SIT,
            "enonce": r"Cocher les affirmations vraies.",
            "choix": [
                r"Par l'allée, on va de $A$ à $C$ en $20$ m de moins qu'en passant par $B$.",
                r"Le trajet $A \to D \to C$ est plus court que le trajet $A \to B \to C$.",
                r"L'aire du triangle $ABC$ est $630$ m².",
                r"Une perche de $1{,}75$ m peut être rangée dans le coffre.",
                r"Le périmètre du terrain $ABCD$ est $147$ m.",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""1. **Les trajets** : $A \to B \to C$ mesure $28 + 45 = 73$ m, l'allée $53$ m, soit $20$ m de moins (vrai) ; $A \to D \to C$ mesure $39 + 35 = 74$ m, plus que $73$ m (faux) (figure).
2. **Aire et périmètre** : $ABC$ est rectangle en $B$, son aire est $\dfrac{28 \times 45}{2} = 630$ m² (vrai) ; le tour du terrain mesure $28 + 45 + 35 + 39 = 147$ m (vrai).
3. **Le coffre** : la plus grande longueur qu'il peut contenir est sa grande diagonale, $1{,}7$ m, et $1{,}75 > 1{,}7$ : la perche ne rentre pas (faux).

::: resultat
Vraies : par l'allée, on gagne $20$ m ; l'aire du triangle $ABC$ est $630$ m² ; le périmètre du terrain est $147$ m.
:::

::: attention Erreur fréquente
Compter l'allée $[AC]$ dans le périmètre : le périmètre est le tour du terrain, $AB + BC + CD + DA$.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
