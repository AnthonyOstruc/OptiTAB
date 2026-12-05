# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Théorème de Pythagore » (4e, notion 283).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py.
Parties = les cinq sections du cours ; quiz _P[0:2] (triangle rectangle, théorème), _P[2:3] (calculer une
longueur), _P[3:5] (rectangle ou non, situations concrètes).
Données différentes du cours, des exercices et de la fiche : PQR rectangle en Q ; TUV et XYZ ; carrés de 25 et
144 cm² ; côtés 6 et 8 (carré de 100 cm²) ; JKL (10 ; 24 ; 26) ; NPQ (6 ; 10 ; 8) ; ABD (33 ; 56 ; 65 mm) ;
HUV (4 ; 6 ; √52) ; 2 et 7 cm (√53) ; 1,1 ; 6 ; 6,1 ; RSU (1,2 ; 3,5 ; 3,7), (4,8 ; 5,5 ; 7,3), (1,3 ; 8,4 ; 8,5),
(6 ; 9 ; 11) ; cerf-volant (85 m ; 36 m ; 77 m) ; quadrillage 6 et 8 ; terrain 30 m × 40 m.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_283", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 283,
    "titre": "Théorème de Pythagore",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : triangle rectangle et théorème
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Repérer l'hypoténuse",
        "partie": _P[0],
        "enonce": r"Le triangle $PQR$ ci-dessous est rectangle en $Q$. Quelle est son hypoténuse ?",
        "figure": "a1",
        "choix": [
            r"$[PR]$",
            r"$[PQ]$",
            r"$[QR]$",
            r"Le côté horizontal du dessin.",
        ],
        "bonne": 0,
        "explication": r"""1. **Repérer l'angle droit** : le codage est en $Q$ (figure).
2. **Prendre le côté opposé** : l'hypoténuse est le seul côté qui ne passe pas par $Q$, soit $[PR]$.
3. **Contrôler** : $[PR]$ est le plus long des trois côtés, quelle que soit la position du dessin.

::: resultat
L'hypoténuse est $[PR]$.
:::

::: attention Erreur fréquente
Choisir le côté horizontal ou celui du bas : la position du dessin ne compte pas, seul l'angle droit décide.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le plus long côté",
        "partie": _P[0],
        "enonce": r"Dans un triangle rectangle, un côté de l'angle droit peut être plus long que l'hypoténuse.",
        "reponse": False,
        "explication": r"""1. **Rappeler la propriété** : dans un triangle rectangle, l'hypoténuse est le plus long des trois côtés (figure).
2. **Le justifier** : le carré de l'hypoténuse est la somme des carrés des deux autres côtés ; il est donc plus grand que chacun d'eux.
3. **Conclure** : aucun côté de l'angle droit ne dépasse l'hypoténuse. L'affirmation est fausse.

::: resultat
Faux : l'hypoténuse est toujours le plus long côté d'un triangle rectangle.
:::

::: attention Erreur fréquente
Accepter un résultat où un côté de l'angle droit dépasse l'hypoténuse : c'est le signe d'une erreur de calcul.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Écrire l'égalité de Pythagore",
        "partie": _P[1],
        "enonce": r"Associer chaque triangle rectangle à l'égalité de Pythagore qui lui correspond.",
        "gauche": [
            r"$TUV$ rectangle en $U$",
            r"$TUV$ rectangle en $T$",
            r"$TUV$ rectangle en $V$",
            r"$XYZ$ rectangle en $Z$",
        ],
        "droite": [r"$TV^2 = TU^2 + UV^2$", r"$UV^2 = TU^2 + TV^2$", r"$TU^2 = TV^2 + UV^2$", r"$XY^2 = XZ^2 + YZ^2$"],
        "explication": r"""1. **Repérer l'hypoténuse**, en face de l'angle droit : en $U$, c'est $[TV]$ ; en $T$, $[UV]$ ; en $V$, $[TU]$ (figure).
2. **Écrire l'égalité** : le carré de l'hypoténuse d'un côté, la somme des carrés des deux autres côtés de l'autre.
3. **Pour $XYZ$ rectangle en $Z$** : l'hypoténuse est $[XY]$, donc $XY^2 = XZ^2 + YZ^2$.

::: resultat
En $U$ : $TV^2 = TU^2 + UV^2$ ; en $T$ : $UV^2 = TU^2 + TV^2$ ; en $V$ : $TU^2 = TV^2 + UV^2$ ; $XYZ$ : $XY^2 = XZ^2 + YZ^2$.
:::

::: attention Erreur fréquente
Isoler le carré d'un côté qui passe par l'angle droit : seul le carré de l'**hypoténuse** est égal à la somme des deux autres.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le théorème avec des aires",
        "partie": _P[1],
        "enonce": r"Dans un triangle rectangle, les carrés construits sur les deux côtés de l'angle droit ont pour aires $25$ cm² et $144$ cm². Quelle est l'aire du carré construit sur l'hypoténuse, en cm² ?",
        "nature": "nombre",
        "reponses": ["169"],
        "acceptees": ["169"],
        "refusees": ["119", "13", "17"],
        "unite": "cm²",
        "placeholder": "une aire en cm²",
        "explication": r"""1. **Traduire le théorème avec des aires** : l'aire du carré sur l'hypoténuse est la somme des aires des deux autres carrés (figure).
2. **Additionner** : $25 + 144 = 169$ cm².
3. **Contrôler** : les côtés de l'angle droit mesurent $5$ cm et $12$ cm, et l'hypoténuse $\sqrt{169} = 13$ cm.

::: resultat
Le carré construit sur l'hypoténuse a une aire de $169$ cm².
:::

::: attention Erreur fréquente
Soustraire les aires ($144 - 25 = 119$) ou répondre par une longueur : on additionne les aires des deux petits carrés.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le théorème et ses conditions",
        "partie": _P[1],
        "enonce": r"Cocher les affirmations vraies.",
        "choix": [
            r"Le théorème de Pythagore s'applique à n'importe quel triangle.",
            r"Si $ABC$ est rectangle en $C$, alors $AB^2 = AC^2 + BC^2$.",
            r"Dans un triangle rectangle, l'hypoténuse est le plus long côté.",
            r"Si les côtés de l'angle droit mesurent $6$ cm et $8$ cm, le carré construit sur l'hypoténuse a une aire de $100$ cm².",
            r"Si $ABC$ est rectangle en $A$, son hypoténuse est $[AB]$.",
        ],
        "bonnes": [1, 2, 3],
        "explication": r"""1. **L'hypothèse** : le théorème ne s'applique qu'à un triangle **rectangle** (figure).
2. **L'hypoténuse** : le côté opposé à l'angle droit, le plus long ; rectangle en $C$ : $[AB]$, d'où $AB^2 = AC^2 + BC^2$ ; rectangle en $A$ : $[BC]$, pas $[AB]$.
3. **Avec des aires** : $6^2 + 8^2 = 36 + 64 = 100$ cm².

::: resultat
Vraies : $AB^2 = AC^2 + BC^2$ pour $ABC$ rectangle en $C$ ; l'hypoténuse est le plus long côté ; le carré sur l'hypoténuse a une aire de $100$ cm².
:::

::: attention Erreur fréquente
Appliquer le théorème sans angle droit : sans triangle rectangle, l'égalité n'a aucune raison d'être vraie.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : calculer une longueur
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Calculer l'hypoténuse",
        "partie": _P[2],
        "enonce": r"Le triangle $JKL$ est rectangle en $K$, avec $JK = 10$ cm et $KL = 24$ cm. Que vaut $JL$ ?",
        "choix": [
            r"$26$ cm",
            r"$34$ cm",
            r"$\sqrt{476} \approx 21{,}8$ cm",
            r"$676$ cm",
        ],
        "bonne": 0,
        "explication": r"""1. **Repérer l'hypoténuse** : en face de l'angle droit en $K$, c'est $[JL]$ (figure).
2. **Additionner les carrés** : $JL^2 = 10^2 + 24^2$, soit $100 + 576 = 676$.
3. **Prendre la racine carrée** : $JL = \sqrt{676} = 26$ cm.

::: resultat
$JL = 26$ cm.
:::

::: attention Erreur fréquente
S'arrêter à $676$ : c'est $JL^2$ ; la longueur $JL$ est sa racine carrée.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Additionner ou soustraire ?",
        "partie": _P[2],
        "enonce": r"Le triangle $NPQ$ est rectangle en $N$, avec $NP = 6$ cm et $PQ = 10$ cm. Alors $NQ = \sqrt{6^2 + 10^2} = \sqrt{136}$ cm.",
        "reponse": False,
        "explication": r"""1. **Repérer l'hypoténuse** : l'angle droit est en $N$, l'hypoténuse est $[PQ]$, de $10$ cm (figure).
2. **Soustraire les carrés** : on cherche un côté de l'angle droit, $NQ^2 = 10^2 - 6^2 = 100 - 36 = 64$.
3. **Conclure** : $NQ = 8$ cm, et non $\sqrt{136}$ cm. L'affirmation est fausse.

::: resultat
Faux : $NQ = \sqrt{64} = 8$ cm.
:::

::: attention Erreur fréquente
Additionner les carrés par habitude : on additionne seulement quand on cherche l'**hypoténuse**.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Calculer un côté de l'angle droit",
        "partie": _P[2],
        "enonce": r"Le triangle $ABD$ est rectangle en $B$, avec $AD = 65$ mm et $AB = 33$ mm. Calculer $BD$, en mm.",
        "nature": "nombre",
        "reponses": ["56"],
        "acceptees": ["56"],
        "refusees": ["32", "98", "73", "3136"],
        "unite": "mm",
        "placeholder": "une longueur en mm",
        "explication": r"""1. **Repérer l'hypoténuse** : $[AD]$, en face de l'angle droit en $B$ (figure).
2. **Soustraire les carrés** : $BD^2 = 65^2 - 33^2$, soit $4\,225 - 1\,089 = 3\,136$.
3. **Prendre la racine carrée** : $BD = \sqrt{3\,136} = 56$ mm ; contrôle : $56 < 65$.

::: resultat
$BD = 56$ mm.
:::

::: attention Erreur fréquente
Soustraire les longueurs ($65 - 33 = 32$ mm) : on soustrait les **carrés**, puis on prend la racine.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Valeur exacte, puis arrondi",
        "partie": _P[2],
        "enonce": r"Le triangle $HUV$ est rectangle en $H$, avec $HU = 4$ cm et $HV = 6$ cm. Ranger les étapes du calcul de $UV$, arrondie au dixième.",
        "etapes": [
            r"$HUV$ est rectangle en $H$ : son hypoténuse est $[UV]$.",
            r"D'après le théorème de Pythagore : $UV^2 = HU^2 + HV^2$.",
            r"$UV^2 = 16 + 36 = 52$.",
            r"$UV = \sqrt{52}$ cm, soit $UV \approx 7{,}2$ cm.",
        ],
        "explication": r"""1. **Justifier et nommer** : le triangle est rectangle en $H$, son hypoténuse est $[UV]$ (figure).
2. **Écrire l'égalité, puis remplacer** : $UV^2 = HU^2 + HV^2 = 4^2 + 6^2 = 52$.
3. **Racine, puis arrondi à la fin** : $UV = \sqrt{52} \approx 7{,}21$, soit $7{,}2$ cm au dixième.

::: resultat
Ordre : hypoténuse $[UV]$ ; égalité de Pythagore ; $UV^2 = 52$ ; $UV = \sqrt{52} \approx 7{,}2$ cm.
:::

::: attention Erreur fréquente
Écrire $UV = 52$ ou arrondir trop tôt : on garde $\sqrt{52}$ et on arrondit seulement le résultat final.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Une racine qui ne tombe pas juste",
        "partie": _P[2],
        "enonce": r"Les côtés de l'angle droit d'un triangle rectangle mesurent $2$ cm et $7$ cm. Cocher les affirmations vraies.",
        "choix": [
            r"La valeur exacte de l'hypoténuse est $\sqrt{53}$ cm.",
            r"L'hypoténuse mesure entre $7$ cm et $8$ cm, car $49 < 53 < 64$.",
            r"L'hypoténuse mesure $9$ cm.",
            r"L'hypoténuse mesure $\sqrt{45}$ cm.",
            r"Arrondie au dixième, l'hypoténuse mesure $7{,}3$ cm.",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **Additionner les carrés** : on cherche l'hypoténuse, $2^2 + 7^2 = 4 + 49 = 53$ (figure).
2. **Valeur exacte et encadrement** : l'hypoténuse mesure $\sqrt{53}$ cm ; $49 < 53 < 64$, donc $7 < \sqrt{53} < 8$.
3. **Arrondir à la fin** : $\sqrt{53} \approx 7{,}28$, soit $7{,}3$ cm au dixième.

::: resultat
Vraies : valeur exacte $\sqrt{53}$ cm ; entre $7$ et $8$ cm ; $7{,}3$ cm au dixième.
:::

::: attention Erreur fréquente
Additionner les longueurs ($9$ cm) ou soustraire les carrés ($\sqrt{45}$ cm) : on cherche l'hypoténuse, on additionne les **carrés**.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : rectangle ou non, situations
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Quelle propriété citer ?",
        "partie": _P[3],
        "enonce": r"On connaît les trois longueurs d'un triangle. Pour démontrer qu'il est rectangle, on utilise :",
        "choix": [
            r"la réciproque du théorème de Pythagore.",
            r"le théorème de Pythagore.",
            r"la contraposée du théorème de Pythagore.",
            r"une mesure de l'angle au rapporteur sur le dessin.",
        ],
        "bonne": 0,
        "explication": r"""1. **Distinguer les énoncés** : le théorème **calcule** une longueur dans un triangle déjà rectangle (figure).
2. **Pour montrer qu'il est rectangle** : on vérifie l'égalité, puis on cite la **réciproque**.
3. **Les autres choix** : la contraposée démontre qu'un triangle n'est **pas** rectangle ; une mesure n'est pas une preuve.

::: resultat
On utilise la réciproque du théorème de Pythagore.
:::

::: attention Erreur fréquente
Citer « le théorème de Pythagore » pour conclure qu'un triangle est rectangle : le théorème suppose déjà l'angle droit.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Un triangle très allongé",
        "partie": _P[3],
        "enonce": r"Le triangle de côtés $1{,}1$ cm, $6$ cm et $6{,}1$ cm est rectangle.",
        "reponse": True,
        "explication": r"""1. **Repérer le plus long côté** : $6{,}1$ cm (figure).
2. **Calculer séparément** : $6{,}1^2 = 37{,}21$ et $1{,}1^2 + 6^2 = 1{,}21 + 36 = 37{,}21$.
3. **Conclure** : l'égalité est vérifiée ; d'après la réciproque du théorème de Pythagore, le triangle est rectangle, en face du côté de $6{,}1$ cm. L'affirmation est vraie.

::: resultat
Vrai : $6{,}1^2 = 1{,}1^2 + 6^2 = 37{,}21$, le triangle est rectangle.
:::

::: attention Erreur fréquente
Croire qu'un triangle très allongé ne peut pas être rectangle : seul le calcul décide.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Où est l'angle droit ?",
        "partie": _P[3],
        "enonce": r"On donne les longueurs (en cm) des côtés d'un triangle $RSU$. Associer chaque cas à la bonne conclusion.",
        "gauche": [
            r"$RS = 1{,}2$ ; $SU = 3{,}5$ ; $RU = 3{,}7$",
            r"$RS = 4{,}8$ ; $RU = 5{,}5$ ; $SU = 7{,}3$",
            r"$RU = 1{,}3$ ; $SU = 8{,}4$ ; $RS = 8{,}5$",
            r"$RS = 6$ ; $SU = 9$ ; $RU = 11$",
        ],
        "droite": [r"rectangle en $S$", r"rectangle en $R$", r"rectangle en $U$", r"pas rectangle"],
        "explication": r"""1. **Repérer le plus long côté** de chaque cas et comparer son carré à la somme des carrés des deux autres (figure).
2. **Les égalités** : $3{,}7^2 = 13{,}69 = 1{,}44 + 12{,}25$ ; $7{,}3^2 = 53{,}29 = 23{,}04 + 30{,}25$ ; $8{,}5^2 = 72{,}25 = 1{,}69 + 70{,}56$. L'angle droit est au sommet opposé au plus long côté : $S$, puis $R$, puis $U$.
3. **Le dernier cas** : $11^2 = 121$ et $6^2 + 9^2 = 117$ ; pas d'égalité, le triangle n'est pas rectangle (contraposée).

::: resultat
Rectangle en $S$ ; rectangle en $R$ ; rectangle en $U$ ; pas rectangle.
:::

::: attention Erreur fréquente
Placer l'angle droit à une extrémité du plus long côté : il est au sommet **opposé** au plus long côté.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La hauteur du cerf-volant",
        "partie": _P[4],
        "enonce": r"Un cerf-volant est retenu par un fil tendu de $85$ m. Il se trouve à la verticale d'un point du sol situé à $36$ m de l'enfant qui tient le fil. À quelle hauteur vole-t-il, en m ? (On néglige la taille de l'enfant.)",
        "nature": "nombre",
        "reponses": ["77"],
        "acceptees": ["77"],
        "refusees": ["49", "121", "92", "5929"],
        "unite": "m",
        "placeholder": "une hauteur en m",
        "explication": r"""1. **Trouver l'angle droit** : la verticale du cerf-volant et le sol horizontal sont perpendiculaires ; le fil est l'hypoténuse (figure).
2. **Soustraire les carrés** : $h^2 = 85^2 - 36^2$, soit $7\,225 - 1\,296 = 5\,929$.
3. **Prendre la racine carrée** : $h = \sqrt{5\,929} = 77$ m.

::: resultat
Le cerf-volant vole à $77$ m de hauteur.
:::

::: attention Erreur fréquente
Additionner les carrés : le fil, le plus long côté, est l'hypoténuse ; on cherche un côté de l'angle droit, on soustrait.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Trouver l'angle droit dans une situation",
        "partie": _P[4],
        "enonce": r"Cocher les affirmations vraies.",
        "choix": [
            r"Sur un quadrillage, après $6$ carreaux vers la droite puis $8$ vers le haut, on est à $10$ carreaux du départ en ligne droite.",
            r"Les diagonales d'un losange se coupent à angle droit, en leur milieu.",
            r"Une échelle appuyée contre un mur vertical est un côté de l'angle droit du triangle formé avec le mur et le sol.",
            r"Dans un triangle isocèle, la hauteur issue du sommet principal coupe la base en son milieu, à angle droit.",
            r"La diagonale d'un terrain rectangulaire de $30$ m sur $40$ m mesure $70$ m.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Repérer les angles droits** : horizontal et vertical sur un quadrillage, diagonales d'un losange, hauteur d'un triangle isocèle, mur et sol (figure).
2. **Repérer l'hypoténuse** : en face de l'angle droit ; pour l'échelle, c'est l'échelle elle-même.
3. **Calculer** : $\sqrt{6^2 + 8^2} = \sqrt{100} = 10$ ; $\sqrt{30^2 + 40^2} = \sqrt{2\,500} = 50$ m, et non $70$ m.

::: resultat
Vraies : $10$ carreaux sur le quadrillage ; les diagonales du losange sont perpendiculaires ; la hauteur du triangle isocèle coupe la base en son milieu, à angle droit.
:::

::: attention Erreur fréquente
Additionner les côtés du rectangle ($30 + 40 = 70$ m) : la diagonale se calcule avec les carrés.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Le triangle rectangle et le théorème",
        "intro": "Repérer l'hypoténuse, écrire l'égalité de Pythagore et l'utiliser avec des aires.",
        "duree": 7,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Calculer une longueur",
        "intro": "Additionner ou soustraire les carrés, prendre la racine, donner la valeur exacte puis l'arrondi.",
        "duree": 8,
        "parties": _P[2:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Triangle rectangle ou non, situations concrètes",
        "intro": "Choisir la réciproque ou la contraposée, placer l'angle droit, puis trouver un triangle rectangle dans une situation.",
        "duree": 8,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
