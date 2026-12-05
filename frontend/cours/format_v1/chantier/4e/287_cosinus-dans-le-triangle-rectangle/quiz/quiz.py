# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Cosinus dans le triangle rectangle » (4e, notion 287).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py.
Parties = les six sections du cours ; quiz _P[0:2] (vocabulaire, cosinus), _P[2:4] (calculatrice, longueur),
_P[4:6] (angle, problèmes concrets).
Données différentes du cours, des exercices et de la fiche : KLM rectangle en L ; XYZ rectangle en Y ; GHK
(2,8 ; 8 → 0,35) ; cos 72° ≈ 0,309 ; PQR (12 cm, 38° → 9,5 cm) ; EFG (7 cm, 48° → 10,5 cm) ; STU (10 cm, 36° →
8,1 cm et 5,9 cm) ; LMN (6 ; 11 → 57°) ; BCD (4,8 ; 6 → 37°) ; escalator 15 m à 34° ; avion 3 km à 15° ;
piste de ski 800 m à 20°.
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_287", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 287,
    "titre": "Cosinus dans le triangle rectangle",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : vocabulaire et cosinus
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Repérer le côté adjacent",
        "partie": _P[0],
        "enonce": r"Le triangle $KLM$ ci-dessous est rectangle en $L$. Quel est le côté adjacent à l'angle $\widehat{LKM}$ ?",
        "figure": "a1",
        "choix": [r"$[KL]$", r"$[KM]$", r"$[LM]$", r"Il n'y en a pas."],
        "bonne": 0,
        "explication": r"""1. **Repérer l'hypoténuse** : en face de l'angle droit en $L$, c'est $[KM]$ (figure).
2. **Lister les côtés qui partent de $K$** : $[KL]$ et $[KM]$.
3. **Écarter l'hypoténuse** : le côté adjacent à $\widehat{LKM}$ est l'autre, $[KL]$ ; $[LM]$ est le côté opposé.

::: resultat
Le côté adjacent à $\widehat{LKM}$ est $[KL]$.
:::

::: attention Erreur fréquente
Choisir $[KM]$ parce qu'il part aussi de $K$ : c'est l'hypoténuse, elle n'est jamais le côté adjacent.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Un cosinus plus grand que 1 ?",
        "partie": _P[1],
        "enonce": r"Le cosinus d'un angle aigu d'un triangle rectangle peut être plus grand que $1$.",
        "reponse": False,
        "explication": r"""1. **Rappeler la définition** : $\cos = \dfrac{\text{côté adjacent}}{\text{hypoténuse}}$ (figure).
2. **Comparer les longueurs** : l'hypoténuse est le plus long côté, donc le côté adjacent est plus court qu'elle.
3. **Conclure** : un quotient d'un nombre par un nombre plus grand est inférieur à $1$ ; le cosinus est compris entre $0$ et $1$.

::: resultat
Faux : le cosinus d'un angle aigu est toujours compris entre $0$ et $1$.
:::

::: attention Erreur fréquente
Trouver un cosinus plus grand que $1$ sans réagir : c'est le signe que l'hypoténuse a été mise au numérateur.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Hypoténuse et côtés adjacents",
        "partie": _P[0],
        "enonce": r"Le triangle $XYZ$ est rectangle en $Y$. Associer chaque élément à ce qui lui correspond.",
        "gauche": [
            r"l'hypoténuse",
            r"le côté adjacent à $\widehat{YXZ}$",
            r"le côté adjacent à $\widehat{YZX}$",
            r"$\cos \widehat{YXZ}$",
        ],
        "droite": [r"$[XZ]$", r"$[XY]$", r"$[YZ]$", r"$\dfrac{XY}{XZ}$"],
        "explication": r"""1. **L'hypoténuse** : en face de l'angle droit en $Y$, c'est $[XZ]$ ; elle ne change pas d'un angle à l'autre (figure).
2. **Les côtés adjacents** : pour l'angle en $X$, le côté de l'angle droit qui part de $X$ est $[XY]$ ; pour l'angle en $Z$, c'est $[YZ]$.
3. **Le cosinus** : côté adjacent sur hypoténuse, soit $\cos \widehat{YXZ} = \dfrac{XY}{XZ}$.

::: resultat
Hypoténuse : $[XZ]$ ; adjacent à $\widehat{YXZ}$ : $[XY]$ ; adjacent à $\widehat{YZX}$ : $[YZ]$ ; $\cos \widehat{YXZ} = \dfrac{XY}{XZ}$.
:::

::: attention Erreur fréquente
Garder le même côté adjacent pour les deux angles aigus : il change avec l'angle choisi.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Calculer un cosinus",
        "partie": _P[1],
        "enonce": r"Le triangle $GHK$ est rectangle en $H$, avec $GH = 2{,}8$ cm et $GK = 8$ cm. Calculer $\cos \widehat{HGK}$ (valeur exacte, en écriture décimale).",
        "nature": "nombre",
        "reponses": ["0,35"],
        "acceptees": ["0,35", "0.35"],
        "refusees": ["2,86", "2,857", "0,3", "0,4", "35"],
        "unite": "",
        "placeholder": "un nombre décimal",
        "explication": r"""1. **Nommer les côtés** : l'hypoténuse est $[GK]$, en face de l'angle droit ; le côté adjacent à $\widehat{HGK}$ est $[GH]$ (figure).
2. **Écrire le quotient** : $\cos \widehat{HGK} = \dfrac{GH}{GK} = \dfrac{2{,}8}{8}$.
3. **Calculer et contrôler** : $\dfrac{2{,}8}{8} = 0{,}35$, compris entre $0$ et $1$.

::: resultat
$\cos \widehat{HGK} = 0{,}35$.
:::

::: attention Erreur fréquente
Calculer $\dfrac{8}{2{,}8} \approx 2{,}86$ : un cosinus ne dépasse jamais $1$ ; l'hypoténuse va au dénominateur.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Propriétés du cosinus",
        "partie": _P[1],
        "enonce": r"Cocher les affirmations vraies.",
        "choix": [
            r"Plus un angle aigu est grand, plus son cosinus est grand.",
            r"Le cosinus d'un angle aigu ne dépend que de l'angle, pas de la taille du triangle rectangle.",
            r"Dans le triangle $XYZ$ rectangle en $Y$, $\cos \widehat{YXZ} = \dfrac{YZ}{XZ}$.",
            r"Un cosinus de $1{,}25$ est possible si l'hypoténuse est très longue.",
            r"En 4e, on utilise le cosinus seulement dans un triangle rectangle.",
        ],
        "bonnes": [1, 4],
        "explication": r"""1. **Le quotient ne dépend que de l'angle** : deux triangles rectangles qui ont le même angle aigu sont emboîtés, et la propriété de Thalès donne le même quotient (figure).
2. **Le sens de variation** : pour une même hypoténuse, quand l'angle grandit, le côté adjacent raccourcit ; le cosinus diminue.
3. **La définition** : côté **adjacent** sur hypoténuse, dans un triangle rectangle ; $[YZ]$ est le côté opposé à $\widehat{YXZ}$, et un cosinus reste inférieur à $1$.

::: resultat
Vraies : le cosinus ne dépend que de l'angle ; on l'utilise dans un triangle rectangle.
:::

::: attention Erreur fréquente
Croire que le cosinus grandit avec l'angle : c'est l'inverse, $\cos 10^\circ \approx 0{,}98$ et $\cos 80^\circ \approx 0{,}17$.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : calculatrice, longueur
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La bonne touche",
        "partie": _P[2],
        "enonce": r"On connaît le cosinus d'un angle aigu et on cherche la mesure de l'angle. Quelle touche de la calculatrice utiliser ?",
        "choix": [r"$\cos^{-1}$ (Arccos)", r"$\cos$", r"$\sqrt{\phantom{x}}$", r"$x^2$"],
        "bonne": 0,
        "explication": r"""1. **Le sens du calcul** : on part d'un cosinus pour revenir à l'angle (figure).
2. **La touche $\cos$** fait l'inverse : d'un angle, elle donne son cosinus.
3. **La touche $\cos^{-1}$** (souvent « seconde » puis $\cos$) fait le chemin retour, en mode degrés.

::: resultat
La touche $\cos^{-1}$ (Arccos).
:::

::: attention Erreur fréquente
Taper $\cos$ du cosinus : on obtient un nombre sans rapport avec l'angle cherché.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Une valeur à la calculatrice",
        "partie": _P[2],
        "enonce": r"En mode degrés, $\cos 72^\circ \approx 0{,}309$.",
        "reponse": True,
        "explication": r"""1. **Vérifier le mode** : D ou DEG à l'écran ; test : $\cos 60^\circ = 0{,}5$ (figure).
2. **Calculer** : la calculatrice affiche $\cos 72^\circ = 0{,}309\,016\ldots$
3. **Arrondir et contrôler** : au millième, $0{,}309$ ; c'est petit, ce qui est normal pour un grand angle.

::: resultat
Vrai : $\cos 72^\circ \approx 0{,}309$.
:::

::: attention Erreur fréquente
Rester en mode radians : $\cos(72)$ y affiche $-0{,}967$, une valeur négative impossible pour un angle aigu.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Calculer le côté adjacent",
        "partie": _P[3],
        "enonce": r"Le triangle $PQR$ est rectangle en $Q$, avec $PR = 12$ cm et $\widehat{QPR} = 38^\circ$. Calculer $PQ$, en cm, arrondie au dixième.",
        "nature": "nombre",
        "reponses": ["9,5"],
        "acceptees": ["9,5", "9.5"],
        "refusees": ["15,2", "7,4", "9,4", "9"],
        "unite": "cm",
        "placeholder": "une longueur en cm",
        "explication": r"""1. **Nommer les côtés** : $[PR]$ est l'hypoténuse, $[PQ]$ le côté adjacent à $\widehat{QPR}$ (figure).
2. **Écrire et remplacer** : $\cos 38^\circ = \dfrac{PQ}{12}$.
3. **Multiplier** : $PQ = 12 \times \cos 38^\circ = 9{,}456\ldots$, soit $PQ \approx 9{,}5$ cm.

::: resultat
$PQ \approx 9{,}5$ cm.
:::

::: attention Erreur fréquente
Diviser ($12 \div \cos 38^\circ \approx 15{,}2$ cm) : le côté adjacent serait plus long que l'hypoténuse.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Calculer l'hypoténuse",
        "partie": _P[3],
        "enonce": r"Le triangle $EFG$ est rectangle en $F$, avec $EF = 7$ cm et $\widehat{FEG} = 48^\circ$. Quelle est la longueur $EG$, arrondie au dixième ?",
        "choix": [r"$10{,}5$ cm", r"$4{,}7$ cm", r"$5{,}2$ cm", r"$9{,}4$ cm"],
        "bonne": 0,
        "explication": r"""1. **Nommer les côtés** : $[EF]$ est le côté adjacent à $\widehat{FEG}$ et $[EG]$ l'hypoténuse, cherchée (figure).
2. **Écrire et remplacer** : $\cos 48^\circ = \dfrac{7}{EG}$ ; l'inconnue est au dénominateur.
3. **Diviser** : $EG = \dfrac{7}{\cos 48^\circ} = 10{,}46\ldots$, soit environ $10{,}5$ cm ; contrôle : $10{,}5 > 7$.

::: resultat
$EG \approx 10{,}5$ cm.
:::

::: attention Erreur fréquente
Multiplier ($7 \times \cos 48^\circ \approx 4{,}7$ cm) : on cherche l'hypoténuse, on **divise** le côté adjacent par le cosinus.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Un calcul bien mené",
        "partie": _P[3],
        "enonce": r"Le triangle $STU$ est rectangle en $T$, avec $SU = 10$ cm et $\widehat{TSU} = 36^\circ$. Cocher les affirmations vraies.",
        "choix": [
            r"$ST = 10 \times \cos 36^\circ \approx 8{,}1$ cm.",
            r"$ST = \dfrac{10}{\cos 36^\circ}$.",
            r"On peut arrondir $\cos 36^\circ$ à $0{,}8$ avant de multiplier : on trouve le même $ST$ au dixième.",
            r"$TU$ se calcule ensuite avec le théorème de Pythagore.",
            r"$ST$ est plus long que $SU$.",
        ],
        "bonnes": [0, 3],
        "explication": r"""1. **Côté adjacent cherché** : $[ST]$ est adjacent à $\widehat{TSU}$ et $[SU]$ est l'hypoténuse ; on multiplie : $ST = 10 \times \cos 36^\circ$, soit $ST = 8{,}09\ldots$, environ $8{,}1$ cm (figure).
2. **Pas d'arrondi intermédiaire** : avec $0{,}8$, on trouverait $8{,}0$ cm, un résultat faux au dixième.
3. **Le troisième côté** : $TU^2 = SU^2 - ST^2$, soit $TU^2 \approx 100 - 65{,}45 = 34{,}55$ et $TU \approx 5{,}9$ cm ; $ST < SU$, l'hypoténuse restant le plus long côté.

::: resultat
Vraies : $ST = 10 \times \cos 36^\circ \approx 8{,}1$ cm ; $TU$ se calcule avec le théorème de Pythagore.
:::

::: attention Erreur fréquente
Arrondir le cosinus avant de multiplier : on garde la valeur de la calculatrice jusqu'au résultat final.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : angle, problèmes concrets
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Écrire le calcul d'un angle",
        "partie": _P[4],
        "enonce": r"Le triangle $LMN$ est rectangle en $M$, avec $LM = 6$ cm et $LN = 11$ cm. Quelle écriture donne la mesure de $\widehat{MLN}$ ?",
        "choix": [
            r"$\cos^{-1}\left(\dfrac{6}{11}\right)$",
            r"$\cos^{-1}\left(\dfrac{11}{6}\right)$",
            r"$\cos\left(\dfrac{6}{11}\right)$",
            r"$\dfrac{6}{11} \times 90^\circ$",
        ],
        "bonne": 0,
        "explication": r"""1. **Nommer les côtés** : $[LM]$ est le côté adjacent à $\widehat{MLN}$, $[LN]$ l'hypoténuse (figure).
2. **Écrire le cosinus** : $\cos \widehat{MLN} = \dfrac{LM}{LN} = \dfrac{6}{11}$.
3. **Revenir à l'angle** avec la touche $\cos^{-1}$ : $\widehat{MLN} = \cos^{-1}\left(\dfrac{6}{11}\right) \approx 57^\circ$.

::: resultat
$\widehat{MLN} = \cos^{-1}\left(\dfrac{6}{11}\right) \approx 57^\circ$.
:::

::: attention Erreur fréquente
Écrire $\cos^{-1}\left(\dfrac{11}{6}\right)$ : la calculatrice affiche une erreur, car un cosinus ne dépasse pas $1$.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Calculer un angle",
        "partie": _P[4],
        "enonce": r"Le triangle $BCD$ est rectangle en $C$, avec $BC = 4{,}8$ cm et $BD = 6$ cm. Calculer $\widehat{CBD}$, en degrés, arrondi à l'unité.",
        "nature": "nombre",
        "reponses": ["37"],
        "acceptees": ["37"],
        "refusees": ["53", "0,8", "0,64", "36"],
        "unite": "°",
        "placeholder": "un angle en degrés",
        "explication": r"""1. **Nommer les côtés** : $[BC]$ est le côté adjacent à $\widehat{CBD}$, $[BD]$ l'hypoténuse (figure).
2. **Calculer le cosinus** : $\cos \widehat{CBD} = \dfrac{4{,}8}{6} = 0{,}8$.
3. **Touche $\cos^{-1}$**, en mode degrés : $\widehat{CBD} = \cos^{-1}(0{,}8) = 36{,}86\ldots$, soit environ $37^\circ$.

::: resultat
$\widehat{CBD} \approx 37^\circ$.
:::

::: attention Erreur fréquente
Donner $53^\circ$ : c'est l'autre angle aigu, $\widehat{CDB} \approx 90^\circ - 37^\circ$ ; le cosinus $\dfrac{4{,}8}{6}$ est celui de l'angle en $B$.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "L'escalator",
        "partie": _P[5],
        "enonce": r"Un escalator de $15$ m de long monte avec un angle de $34^\circ$ par rapport au sol horizontal. La distance horizontale qu'il couvre est d'environ $8{,}4$ m.",
        "reponse": False,
        "explication": r"""1. **Repérer le triangle rectangle** : l'escalator est l'hypoténuse ; la distance horizontale est le côté adjacent à l'angle de $34^\circ$ (figure).
2. **Multiplier** : $15 \times \cos 34^\circ = 12{,}43\ldots$, soit environ $12{,}4$ m.
3. **Comprendre le piège** : $8{,}4$ m est la hauteur montée, le côté opposé à l'angle ; le théorème de Pythagore la donne : $15^2 - 12{,}43\ldots^2 \approx 70{,}4$, soit environ $8{,}4$ m.

::: resultat
Faux : la distance horizontale est d'environ $12{,}4$ m.
:::

::: attention Erreur fréquente
Confondre côté adjacent et côté opposé : la distance au sol part du sommet de l'angle de $34^\circ$, c'est le côté adjacent.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Le décollage d'un avion",
        "partie": _P[5],
        "enonce": r"Un avion monte en ligne droite avec un angle de $15^\circ$ par rapport au sol horizontal. Quand il a parcouru $3$ km à l'horizontale, quelle distance a-t-il parcourue en vol ?",
        "choix": [r"environ $3{,}11$ km", r"environ $2{,}90$ km", r"exactement $3$ km", r"environ $11{,}6$ km"],
        "bonne": 0,
        "explication": r"""1. **Repérer le triangle rectangle** : la trajectoire est l'hypoténuse, la distance horizontale de $3$ km le côté adjacent à l'angle de $15^\circ$ (figure).
2. **Écrire et remplacer** : $\cos 15^\circ = \dfrac{3}{d}$, avec $d$ la distance en vol.
3. **Diviser** : $d = \dfrac{3}{\cos 15^\circ} = 3{,}105\ldots$, soit environ $3{,}11$ km ; contrôle : un peu plus que $3$ km.

::: resultat
L'avion a parcouru environ $3{,}11$ km en vol.
:::

::: attention Erreur fréquente
Multiplier ($3 \times \cos 15^\circ \approx 2{,}90$ km) : la distance en vol, hypoténuse, ne peut pas être plus courte que la distance au sol.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "La piste de ski",
        "partie": _P[5],
        "enonce": r"Une piste de ski rectiligne de $800$ m descend avec une pente de $20^\circ$ par rapport à l'horizontale. Cocher les affirmations vraies.",
        "choix": [
            r"La distance horizontale parcourue vaut $800 \times \cos 20^\circ \approx 752$ m.",
            r"Le dénivelé se calcule ensuite avec le théorème de Pythagore : environ $274$ m.",
            r"Le dénivelé vaut $800 - 752 = 48$ m.",
            r"Avec une pente plus forte, de $30^\circ$, la distance horizontale serait plus grande.",
            r"Arrondir la distance horizontale à $752$ m avant d'appliquer le théorème de Pythagore ne change pas le dénivelé arrondi au mètre.",
        ],
        "bonnes": [0, 1],
        "explication": r"""1. **La distance horizontale** : côté adjacent à l'angle de $20^\circ$, hypoténuse $800$ m : $800 \times \cos 20^\circ = 751{,}75\ldots \approx 752$ m (figure).
2. **Le dénivelé** : avec la valeur non arrondie, $\sqrt{800^2 - 751{,}75\ldots^2} \approx 273{,}6$, soit environ $274$ m ; avec $752$, on trouverait $\sqrt{74\,496} \approx 272{,}9$, soit $273$ m. Une différence $800 - 752$ n'est pas une longueur du triangle.
3. **La pente** : plus l'angle est grand, plus le cosinus est petit : $800 \times \cos 30^\circ \approx 693$ m, une distance horizontale plus petite.

::: resultat
Vraies : la distance horizontale vaut environ $752$ m ; le dénivelé, par le théorème de Pythagore, environ $274$ m.
:::

::: attention Erreur fréquente
Arrondir un résultat intermédiaire : on garde la valeur de la calculatrice jusqu'au bout, sinon le dernier chiffre peut changer.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Vocabulaire et définition du cosinus",
        "intro": "Hypoténuse, côté adjacent selon l'angle choisi, puis le quotient qui définit le cosinus et ses propriétés.",
        "duree": 7,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Calculatrice et calcul d'une longueur",
        "intro": "Mode degrés, touches cos et cos⁻¹, puis côté adjacent (on multiplie) ou hypoténuse (on divise).",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Calculer un angle, problèmes concrets",
        "intro": "La touche cos⁻¹ pour retrouver un angle, puis des situations : escalator, avion, piste de ski.",
        "duree": 8,
        "parties": _P[4:6],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
