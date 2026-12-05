# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Cosinus dans le triangle rectangle » (4e, notion 287).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
L'antenne et ses haubans : mât vertical [MH], sol horizontal ; hauban [MA] de 30 m à 50° du sol
(AH = 30 cos 50° ≈ 19,28 m, MH ≈ 22,98 m) ; calculatrice en radians (30 cos 50 ≈ 28,9) ; hauban [NB] ancré à
HB = 12 m, à 54° du sol (NB = 12 / cos 54° ≈ 20,4 m) ; hauban [PC] de 11 m ancré à HC = 3 m
(angle ≈ 74°) ; angle avec le mât 40°.
Les six parties du cours dans l'ordre : I, II, III, IV, IV, V, VI, VI.
"""
PARTIES = [
    "Vocabulaire du triangle rectangle",
    "Le cosinus d'un angle aigu",
    "Le cosinus avec la calculatrice",
    "Calculer une longueur",
    "Calculer un angle",
    "Problèmes concrets",
]
_VOC, _COS, _CALC, _LONG, _ANG, _PB = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : l'antenne et ses haubans",
    "intro": "Une épreuve en 8 questions : vocabulaire, définition du cosinus, calculatrice, longueurs, angle, puis des questions de synthèse sur la situation.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Une antenne verticale $[MH]$ est plantée sur un terrain horizontal ; $H$ est son pied. Elle est maintenue par des **haubans**, des câbles tendus entre un point du mât et un point d'ancrage au sol :

- le hauban $[MA]$, fixé au sommet $M$, mesure $30$ m et fait avec le sol un angle $\widehat{MAH} = 50^\circ$ ;
- deux autres haubans, $[NB]$ et $[PC]$, sont fixés plus bas sur le mât, en $N$ et en $P$.

La figure ci-dessous est un schéma de la situation.""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Le côté adjacent",
            "partie": _VOC,
            "enonce": r"Le triangle $MHA$ est rectangle en $H$. Quel est le côté adjacent à l'angle $\widehat{MAH}$ ?",
            "choix": [r"$[AH]$, au sol", r"$[MA]$, le hauban", r"$[MH]$, le mât", r"Il n'y en a pas : $\widehat{MAH}$ n'est pas droit."],
            "bonne": 0,
            "explication": r"""1. **Repérer l'angle droit** : le mât vertical et le sol horizontal sont perpendiculaires, l'angle droit est en $H$ (figure).
2. **Repérer l'hypoténuse** : le côté opposé à l'angle droit, le hauban $[MA]$.
3. **Choisir le côté adjacent** : parmi les deux côtés qui partent de $A$, celui qui n'est pas l'hypoténuse, soit $[AH]$.

::: resultat
Le côté adjacent à $\widehat{MAH}$ est $[AH]$, au sol.
:::

::: attention Erreur fréquente
Prendre le hauban $[MA]$ parce qu'il « touche » $A$ : c'est l'hypoténuse, jamais un côté adjacent.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Écrire le cosinus",
            "partie": _COS,
            "enonce": r"Dans le triangle $MHA$ rectangle en $H$, $\cos \widehat{MAH} = \dfrac{AH}{MA}$.",
            "reponse": True,
            "explication": r"""1. **Rappeler la définition** : le cosinus d'un angle aigu est le côté adjacent divisé par l'hypoténuse (figure).
2. **Nommer les côtés** : côté adjacent à $\widehat{MAH}$ : $[AH]$ ; hypoténuse : $[MA]$.
3. **Écrire le quotient** : $\cos \widehat{MAH} = \dfrac{AH}{MA}$ ; c'est l'égalité proposée.

::: resultat
Vrai : $\cos \widehat{MAH} = \dfrac{AH}{MA}$.
:::

::: attention Erreur fréquente
Écrire $\dfrac{MA}{AH}$ : l'hypoténuse va au dénominateur ; sinon on obtient un nombre plus grand que $1$, impossible pour un cosinus.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Un résultat étrange",
            "partie": _CALC,
            "enonce": r"Pour calculer $AH$, Léo tape $30 \times \cos(50)$ sur sa calculatrice et obtient $28{,}94\ldots$ Que faut-il en conclure ?",
            "choix": [
                r"Sa calculatrice est en mode radians : il faut la passer en mode degrés.",
                r"Le résultat est juste : $AH \approx 28{,}9$ m.",
                r"Il fallait diviser $30$ par $\cos(50)$.",
                r"Il fallait utiliser la touche $\cos^{-1}$.",
            ],
            "bonne": 0,
            "explication": r"""1. **Contrôler l'ordre de grandeur** : le côté adjacent est plus court que l'hypoténuse, mais avec un angle de $50^\circ$ il ne peut pas être presque aussi long que le hauban (figure).
2. **Tester le mode** : en mode degrés, $\cos 50^\circ \approx 0{,}643$ ; la calculatrice de Léo donne $\cos(50) \approx 0{,}965$, le cosinus de $50$ radians.
3. **Corriger** : en mode degrés (D ou DEG à l'écran), $30 \times \cos 50^\circ \approx 19{,}3$ m. Test rapide : $\cos 60^\circ$ doit afficher $0{,}5$.

::: resultat
La calculatrice est en mode radians : il faut la passer en mode degrés.
:::

::: attention Erreur fréquente
Recopier le nombre affiché sans le contrôler : on vérifie toujours le mode de la calculatrice avant un calcul de cosinus.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Le point d'ancrage A",
            "partie": _LONG,
            "enonce": r"Calculer la distance $AH$ entre le point d'ancrage $A$ et le pied du mât, en m, arrondie au dixième.",
            "nature": "nombre",
            "reponses": ["19,3"],
            "acceptees": ["19,3", "19.3"],
            "refusees": ["46,7", "28,9", "23", "19,2", "19"],
            "unite": "m",
            "placeholder": "une longueur en m",
            "explication": r"""1. **Nommer les côtés** : $[MA]$ est l'hypoténuse, $[AH]$ le côté adjacent à $\widehat{MAH}$ (figure).
2. **Écrire et remplacer** : $\cos \widehat{MAH} = \dfrac{AH}{MA}$, soit $\cos 50^\circ = \dfrac{AH}{30}$.
3. **Multiplier** : $AH = 30 \times \cos 50^\circ = 19{,}28\ldots$, soit $AH \approx 19{,}3$ m.

::: resultat
$AH \approx 19{,}3$ m.
:::

::: attention Erreur fréquente
Diviser par le cosinus ($30 \div \cos 50^\circ \approx 46{,}7$ m) : on cherche le côté adjacent, on **multiplie** l'hypoténuse par le cosinus.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La longueur du hauban NB",
            "partie": _LONG,
            "enonce": r"Le hauban $[NB]$ est ancré en $B$, à $HB = 12$ m du pied du mât, et fait avec le sol un angle $\widehat{NBH} = 54^\circ$. Calculer sa longueur $NB$, en m, arrondie au dixième.",
            "nature": "nombre",
            "reponses": ["20,4"],
            "acceptees": ["20,4", "20.4"],
            "refusees": ["7,1", "14,8", "16,5", "20,5"],
            "unite": "m",
            "placeholder": "une longueur en m",
            "explication": r"""1. **Nommer les côtés** : dans le triangle $NHB$ rectangle en $H$, $[HB]$ est le côté adjacent à $\widehat{NBH}$ et $[NB]$ l'hypoténuse (figure).
2. **Écrire et remplacer** : $\cos 54^\circ = \dfrac{12}{NB}$ ; l'inconnue est au dénominateur.
3. **Diviser** : $NB = \dfrac{12}{\cos 54^\circ} = 20{,}41\ldots$, soit $NB \approx 20{,}4$ m ; contrôle : $20{,}4 > 12$, l'hypoténuse est le plus long côté.

::: resultat
Le hauban $[NB]$ mesure environ $20{,}4$ m.
:::

::: attention Erreur fréquente
Multiplier ($12 \times \cos 54^\circ \approx 7{,}1$ m) : on obtiendrait une hypoténuse plus courte que le côté adjacent, ce qui est impossible.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "L'angle du hauban PC",
            "partie": _ANG,
            "enonce": r"Le hauban $[PC]$ mesure $11$ m et il est ancré à $HC = 3$ m du pied du mât. Calculer l'angle $\widehat{PCH}$ qu'il fait avec le sol, en degrés, arrondi à l'unité.",
            "nature": "nombre",
            "reponses": ["74"],
            "acceptees": ["74"],
            "refusees": ["16", "0,27", "1,3", "75", "73"],
            "unite": "°",
            "placeholder": "un angle en degrés",
            "explication": r"""1. **Nommer les côtés** : dans le triangle $PHC$ rectangle en $H$, $[HC]$ est le côté adjacent à $\widehat{PCH}$ et $[PC]$ l'hypoténuse (figure).
2. **Calculer le cosinus** : $\cos \widehat{PCH} = \dfrac{HC}{PC} = \dfrac{3}{11} \approx 0{,}273$.
3. **Touche $\cos^{-1}$**, en mode degrés : $\widehat{PCH} = \cos^{-1}\left(\dfrac{3}{11}\right) = 74{,}17\ldots$, soit environ $74^\circ$.

::: resultat
$\widehat{PCH} \approx 74^\circ$ : c'est le hauban le plus raide.
:::

::: attention Erreur fréquente
Donner $16^\circ$, l'angle avec le mât : $\cos^{-1}\left(\dfrac{3}{11}\right)$ donne l'angle en $C$, dont $[HC]$ est le côté adjacent.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Raisonner sur les haubans",
            "partie": _PB,
            "enonce": r"Cocher les affirmations vraies.",
            "choix": [
                r"Le hauban $[MA]$ fait un angle de $40^\circ$ avec le mât.",
                r"Pour une même longueur de hauban, plus l'angle avec le sol est petit, plus le point d'ancrage est loin du pied du mât.",
                r"Un hauban de $30$ m qui ferait $60^\circ$ avec le sol serait ancré à $25$ m du pied du mât.",
                r"Le cosinus de l'angle entre un hauban et le sol peut dépasser $1$ si le hauban est très long.",
                r"Si l'on doublait la longueur du hauban $[MA]$ sans changer l'angle, la distance $AH$ doublerait aussi.",
            ],
            "bonnes": [0, 1, 4],
            "explication": r"""1. **Les angles aigus** : dans le triangle $MHA$, ils ont pour somme $90^\circ$, donc $\widehat{AMH} = 90^\circ - 50^\circ = 40^\circ$ (figure).
2. **Le cosinus et l'angle** : plus l'angle est petit, plus son cosinus est grand, donc plus $AH = MA \times \cos \widehat{MAH}$ est grand ; et un cosinus reste toujours inférieur à $1$.
3. **Calculer et comparer** : $30 \times \cos 60^\circ = 30 \times 0{,}5 = 15$ m, et non $25$ m ; avec $60$ m au lieu de $30$, $AH = 60 \times \cos 50^\circ$ double bien.

::: resultat
Vraies : $40^\circ$ avec le mât ; plus l'angle est petit, plus l'ancrage est loin ; $AH$ double si le hauban double.
:::

::: attention Erreur fréquente
Croire qu'un cosinus peut dépasser $1$ : le côté adjacent est toujours plus court que l'hypoténuse.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "ordre",
            "niveau": "Approfondissement",
            "theme": "La hauteur du mât",
            "partie": _PB,
            "enonce": r"Ranger dans l'ordre les étapes du calcul de la hauteur $MH$ du mât, au dixième de mètre.",
            "etapes": [
                r"Le mât est vertical et le sol horizontal : le triangle $MHA$ est rectangle en $H$.",
                r"$AH = 30 \times \cos 50^\circ$ ; on garde la valeur affichée, $19{,}283\ldots$",
                r"D'après le théorème de Pythagore : $MH^2 = MA^2 - AH^2$.",
                r"$MH \approx 23{,}0$ m : on arrondit seulement à la fin.",
            ],
            "explication": r"""1. **Justifier l'angle droit** : mât vertical, sol horizontal ; le triangle $MHA$ est rectangle en $H$ (figure).
2. **Calculer le côté adjacent avec le cosinus** sans l'arrondir : $AH = 30 \times \cos 50^\circ = 19{,}283\ldots$
3. **Compléter avec le théorème de Pythagore** : $MH^2 = 30^2 - AH^2 \approx 528{,}1$, soit $MH \approx 23{,}0$ m.

::: resultat
Ordre : l'angle droit ; le côté adjacent par le cosinus ; le théorème de Pythagore ; l'arrondi final.
:::

::: attention Erreur fréquente
Arrondir $AH$ trop tôt, ou calculer $MH$ avec le cosinus de $50^\circ$ : $[MH]$ est le côté opposé à $\widehat{MAH}$ ; on passe par le théorème de Pythagore.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
